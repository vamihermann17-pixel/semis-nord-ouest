"""
Tests de tendance plus stricts sur les paramètres saisonniers annuels (1983–2024, 25 points).

Pour chaque source (chirps, tamsat si présent) et chaque paramètre :
  1. Mann-Kendall classique (avec correction des ex-æquo) et Mann-Kendall modifié de
     Hamed & Rao (1998) : la variance de S est corrigée par l'autocorrélation significative
     (|r_k| > 1,96/√n) des rangs de la série sans tendance (pente de Sen retirée).
     Le facteur de correction est borné à 1 : une autocorrélation négative ne rend pas le test
     plus permissif (sinon le facteur peut devenir très petit ou négatif).
     Appliqués à la série moyenne de la zone et à chaque point.
  2. Correction des tests multiples sur les 25 points : Benjamini-Hochberg (FDR), avec
     α_FDR = 0,10 comme le conseille Wilks (2016) pour des champs fortement corrélés
     (contrôle d'un risque global ≈ 0,05).
  3. Significativité de champ (Livezey & Chen 1983) : on compte les points où |z| MK > 1,96,
     puis on refait le calcul après 2 000 permutations des années, appliquées à tous les points
     à la fois (la corrélation spatiale est gardée, la tendance est détruite). Deux variantes :
     permutation des années une à une, et permutation de blocs de 5 ans (garde en partie
     l'autocorrélation d'une année à l'autre, test plus prudent).

Sorties : ../analyse_saison/tendances_robustes.json, VALIDATION_tendances.txt
"""
import json
import os
import sys

import numpy as np
import pandas as pd
from scipy import stats

for _s in (sys.stdout, sys.stderr):
    try:
        _s.reconfigure(encoding="utf-8", errors="replace")
    except (AttributeError, ValueError):
        pass

HERE = os.path.dirname(os.path.abspath(__file__))
A = os.path.join(HERE, "..", "analyse_saison")
PARAMS = ["demarrage", "fin", "longueur", "faux_departs", "jours_pluie_saison", "pluie_saison",
          "pluie_annuelle", "contribution", "pauses_7", "pauses_10", "pauses_15", "pause_max", "intensite"]
NPERM, BLOC, SEED = 2000, 5, 2024


def var_s(x):
    n = len(x)
    _, c = np.unique(x, return_counts=True)
    return (n * (n - 1) * (2 * n + 5) - np.sum(c * (c - 1) * (2 * c + 5))) / 18.0


def s_stat(X):
    """S de Mann-Kendall pour chaque colonne de X (années × séries)."""
    n = X.shape[0]
    i, j = np.triu_indices(n, 1)
    return np.sign(X[j] - X[i]).sum(axis=0)


def z_from(S, V):
    return np.where(S > 0, (S - 1) / np.sqrt(V), np.where(S < 0, (S + 1) / np.sqrt(V), 0.0))


def sen_slope(t, x):
    i, j = np.triu_indices(len(x), 1)
    return float(np.median((x[j] - x[i]) / (t[j] - t[i])))


def acf(x, nlags):
    y = x - x.mean()
    n = len(x)
    ac = np.correlate(y, y, "full")[n - 1:] / n
    return ac[:nlags + 1] / ac[0]


def mk_hamed_rao(t, x):
    n = len(x)
    S = float(s_stat(x[:, None])[0])
    V = var_s(x)
    if V <= 0:
        return dict(z=0.0, p=1.0, z_hr=0.0, p_hr=1.0, n_ns=1.0, sen=0.0)  # série constante
    z = float(z_from(S, V))
    b = sen_slope(t, x)
    rk = stats.rankdata(x - b * t)
    r = acf(rk, n - 1)
    lim = 1.96 / np.sqrt(n)
    sni = sum((n - k) * (n - k - 1) * (n - k - 2) * r[k] for k in range(1, n - 2) if abs(r[k]) > lim)
    n_ns = 1 + 2.0 / (n * (n - 1) * (n - 2)) * sni
    n_ns_brut = n_ns
    n_ns = max(n_ns, 1.0)  # autocorrélation négative : pas de correction (test prudent)
    zh = float(z_from(S, V * n_ns))
    return dict(z=z, p=float(2 * stats.norm.sf(abs(z))), z_hr=zh, p_hr=float(2 * stats.norm.sf(abs(zh))),
                n_ns=float(n_ns_brut), sen=b * 10)


def bh(p, q):
    """Benjamini-Hochberg : masque des tests rejetés au taux q."""
    p = np.asarray(p)
    m = len(p)
    o = np.argsort(p)
    ok = p[o] <= q * np.arange(1, m + 1) / m
    k = np.max(np.where(ok)[0]) + 1 if ok.any() else 0
    rej = np.zeros(m, bool)
    rej[o[:k]] = True
    return rej


def champ(X, rng):
    """Significativité de champ par permutation des années (simples et par blocs)."""
    V = np.array([var_s(X[:, k]) for k in range(X.shape[1])])
    V[V <= 0] = np.inf
    obs = int((np.abs(z_from(s_stat(X), V)) > 1.96).sum())
    n = X.shape[0]
    blocs = [np.arange(a, min(a + BLOC, n)) for a in range(0, n, BLOC)]
    c1 = c2 = 0
    for _ in range(NPERM):
        c1 += (np.abs(z_from(s_stat(X[rng.permutation(n)]), V)) > 1.96).sum() >= obs
        idx = np.concatenate([blocs[k] for k in rng.permutation(len(blocs))])
        c2 += (np.abs(z_from(s_stat(X[idx]), V)) > 1.96).sum() >= obs
    return obs, (c1 + 1) / (NPERM + 1), (c2 + 1) / (NPERM + 1)


def analyse(src, rng):
    d = pd.read_csv(os.path.join(A, f"parametres_annuels_{src}.csv"), sep=";", decimal=",", encoding="utf-8-sig")
    ans = np.sort(d.annee.unique()).astype(float)
    out = {}
    for k in PARAMS:
        W = d.pivot(index="annee", columns="point", values=k).sort_index()
        X = W.to_numpy(float)
        zone = mk_hamed_rao(ans, X.mean(axis=1))
        pts = {p: mk_hamed_rao(ans, X[:, c]) for c, p in enumerate(W.columns)}
        p_cl = [v["p"] for v in pts.values()]
        p_hr = [v["p_hr"] for v in pts.values()]
        obs, pf, pfb = champ(X, rng)
        out[k] = {"zone": zone, "points": pts,
                  "n_sig_mk": int(sum(np.array(p_cl) < 0.05)),
                  "n_sig_hr": int(sum(np.array(p_hr) < 0.05)),
                  "sig_fdr_hr": [p for p, r in zip(pts, bh(p_hr, 0.10)) if r],
                  "n_hausse": int(sum(v["sen"] > 0 for v in pts.values())),
                  "n_baisse": int(sum(v["sen"] < 0 for v in pts.values())),
                  "champ_obs": obs, "p_champ": float(pf), "p_champ_blocs": float(pfb)}
    return out


def main():
    rng = np.random.default_rng(SEED)
    sources = [s for s in ("chirps", "tamsat") if os.path.exists(os.path.join(A, f"parametres_annuels_{s}.csv"))]
    res = {s: analyse(s, rng) for s in sources}
    res["methode"] = {"permutations": NPERM, "bloc_ans": BLOC, "fdr_q": 0.10, "graine": SEED}
    json.dump(res, open(os.path.join(A, "tendances_robustes.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    L = []
    for s in sources:
        L += [f"=== {s.upper()} 1983–2024 ===",
              f"{'paramètre':20} {'Sen/déc':>8} {'p MK':>6} {'p HR':>6} | pts p<0,05 MK/HR  FDR  hausse/baisse | champ obs  p_perm  p_blocs"]
        for k, v in res[s].items():
            z = v["zone"]
            L.append(f"{k:20} {z['sen']:+8.2f} {z['p']:6.3f} {z['p_hr']:6.3f} | {v['n_sig_mk']:5d} / {v['n_sig_hr']:<5d} "
                     f"{len(v['sig_fdr_hr']):3d}   {v['n_hausse']:3d} / {v['n_baisse']:<3d}    | {v['champ_obs']:5d}  "
                     f"{v['p_champ']:6.3f}  {v['p_champ_blocs']:6.3f}"
                     + (f"   FDR : {','.join(v['sig_fdr_hr'])}" if v["sig_fdr_hr"] else ""))
        L.append("")
    txt = "\n".join(L)
    print(txt)
    open(os.path.join(HERE, "VALIDATION_tendances.txt"), "w", encoding="utf-8").write(txt)


if __name__ == "__main__":
    main()

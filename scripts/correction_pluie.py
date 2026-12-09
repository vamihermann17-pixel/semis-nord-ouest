"""
Correction des pluies journalières meteoblue (1940–2024) par CHIRPS (1983–2024),
aux 25 points du nord-ouest ivoirien.

Méthode, pour chaque point et chaque mois calendaire (fenêtre glissante de 3 mois
pour avoir assez de jours de pluie) :
  1. Fréquence (LOCI, Schmidli et al. 2006) : seuil s tel que la fréquence des jours
     meteoblue >= s égale la fréquence des jours CHIRPS >= 1 mm ; en dessous de s → 0.
  2. Intensité (quantile mapping empirique, Gudmundsson et al. 2012) : les pluies
     meteoblue >= s sont ramenées sur la distribution des pluies CHIRPS >= 1 mm
     (99 quantiles, interpolation linéaire ; au-delà du dernier quantile, rapport constant).

Validation croisée : calage 1983–2003, test 2004–2024 (et l'inverse), comparaison à
CHIRPS des indicateurs utilisés par l'application (cumuls, jours de pluie, fortes pluies,
démarrage, fin, longueur de saison, faux départs, séquence sèche).

Sorties :
  pluie_corrigee_25pts.csv  (point;date;RAIN_BRUTE;RAIN_CORR;ETO) 1940–2024, calage 1983–2024
  validation_correction.json et VALIDATION_correction.txt
"""
import json
import os
import sys

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import indicateurs_semis as ind  # noqa: E402

for _s in (sys.stdout, sys.stderr):
    try:
        _s.reconfigure(encoding="utf-8", errors="replace")
    except (AttributeError, ValueError):
        pass

HERE = os.path.dirname(os.path.abspath(__file__))
SEUIL_CHIRPS = 1.0
NQ = 99
MIN_HUMIDES = 30


def caler(mb, ch, mois_mb, mois_ch):
    """Paramètres par mois : seuil, quantiles meteoblue, quantiles CHIRPS."""
    par = {}
    qs = np.linspace(0.01, 0.99, NQ)
    for m in range(1, 13):
        fen = {(m - 2) % 12 + 1, m, m % 12 + 1}
        x = mb[np.isin(mois_mb, list(fen))]
        y = ch[np.isin(mois_ch, list(fen))]
        x, y = x[~np.isnan(x)], y[~np.isnan(y)]
        f = (y >= SEUIL_CHIRPS).mean()
        if f <= 0:
            par[m] = (np.inf, None, None)
            continue
        s = np.quantile(x, 1 - f)
        s = max(s, 0.05)
        xw, yw = x[x >= s], y[y >= SEUIL_CHIRPS]
        if len(xw) < MIN_HUMIDES or len(yw) < MIN_HUMIDES:  # trop peu : simple rapport des moyennes
            par[m] = (s, None, (yw.mean() / xw.mean()) if len(xw) and len(yw) else 1.0)
            continue
        par[m] = (s, np.quantile(xw, qs), np.quantile(yw, qs))
    return par


def appliquer(mb, mois, par):
    out = np.zeros_like(mb)
    for m in range(1, 13):
        k = mois == m
        s, qx, qy = par[m]
        x = mb[k]
        o = np.zeros_like(x)
        w = x >= s
        if qx is None:
            o[w] = x[w] * (qy if qy is not None else 1.0)
        else:
            o[w] = np.interp(x[w], qx, qy)
            hi = x > qx[-1]
            o[w & hi] = x[w & hi] * qy[-1] / qx[-1]
            lo = x < qx[0]
            o[w & lo] = np.maximum(SEUIL_CHIRPS, x[w & lo] * qy[0] / qx[0])
        out[k] = o
    return out


def indicateurs(p, e, dates):
    """Indicateurs annuels (fonction de l'application) pour une série complète."""
    yrs = pd.DatetimeIndex(dates).year.to_numpy()
    res = {}
    for y in np.unique(yrs):
        idx = np.where(yrs == y)[0]
        a, b = idx[0], idx[-1] + 1
        ext = min(b + 60, len(p))
        d = ind.annee(np.nan_to_num(p[a:ext]), e[a:ext], int(y))
        d["j20"] = int((p[a:b] >= 20).sum())
        res[int(y)] = d
    return res


def stats_val(obs, sim, annees):
    out = {}
    for k in ["pluie_annuelle", "jours_pluie", "j20", "demarrage", "fin", "longueur", "faux_departs", "seq_seche_50j"]:
        o = np.array([obs[y][k] if obs[y][k] is not None else np.nan for y in annees], float)
        s = np.array([sim[y][k] if sim[y][k] is not None else np.nan for y in annees], float)
        ok = ~np.isnan(o) & ~np.isnan(s)
        out[k] = {"moy_chirps": float(np.mean(o[ok])), "moy_meteoblue": float(np.mean(s[ok])),
                  "biais": float(np.mean(s[ok] - o[ok])),
                  "eam": float(np.mean(np.abs(s[ok] - o[ok]))),
                  "r": float(np.corrcoef(o[ok], s[ok])[0, 1]) if ok.sum() > 3 and np.std(s[ok]) > 0 else None}
    return out


def main():
    mbdf = pd.read_csv(ind.SOURCE, sep=";", decimal=",", encoding="utf-8-sig",
                       usecols=["STATIONS", "ANNEES", "MOIS", "JOURS", "RAIN", "ETO"])
    mbdf["date"] = pd.to_datetime(dict(year=mbdf.ANNEES, month=mbdf.MOIS, day=mbdf.JOURS))
    ch = pd.read_csv(os.path.join(HERE, "chirps_25pts.csv"), sep=";", parse_dates=["date"])
    VARCH = os.environ.get("VARIANTE_CHIRPS", "cellule")
    periodes = {"A": ((1983, 2003), (2004, 2024)), "B": ((2004, 2024), (1983, 2003))}
    agg = {"brut": {}, "corrige": {}}
    final = []
    for pt in mbdf.STATIONS.unique():
        g = mbdf[mbdf.STATIONS == pt].sort_values("date").reset_index(drop=True)
        c = ch[ch.point == pt].set_index("date")[VARCH]
        m = g.merge(c.rename("CH"), left_on="date", right_index=True, how="left")
        P, E, D = m.RAIN.to_numpy(float), m.ETO.to_numpy(float), m.date
        mois = m.MOIS.to_numpy()
        CH = m.CH.to_numpy(float)
        # validation croisée
        for nom, ((c0, c1), (t0, t1)) in periodes.items():
            kc = (m.ANNEES >= c0) & (m.ANNEES <= c1) & ~np.isnan(CH)
            par = caler(P[kc], CH[kc], mois[kc], mois[kc])
            kt = ((m.ANNEES >= t0 - 1) & (m.ANNEES <= t1 + 1)).to_numpy()  # marge pour la fin de saison
            sub = m[kt].reset_index(drop=True)
            pc = appliquer(P[kt], mois[kt], par)
            chs = np.where(np.isnan(CH[kt]), 0.0, CH[kt])  # rares jours CHIRPS absents → 0
            io = indicateurs(chs, E[kt], sub.date)
            ib = indicateurs(P[kt], E[kt], sub.date)
            ic = indicateurs(pc, E[kt], sub.date)
            ann = list(range(t0, t1 + 1))
            agg["brut"].setdefault(nom, []).append(stats_val(io, ib, ann))
            agg["corrige"].setdefault(nom, []).append(stats_val(io, ic, ann))
        # correction finale, calée sur 1983–2024, appliquée à 1940–2024
        kc = ~np.isnan(CH)
        par = caler(P[kc], CH[kc], mois[kc], mois[kc])
        pc = appliquer(P, mois, par)
        final.append(pd.DataFrame({"point": pt, "date": D.dt.strftime("%Y-%m-%d"), "RAIN_BRUTE": P,
                                   "RAIN_CORR": np.round(pc, 2), "ETO": E}))
        print(pt, "ok", flush=True)
    pd.concat(final).to_csv(os.path.join(HERE, "pluie_corrigee_25pts.csv"), sep=";", index=False)
    # moyenne des 25 points
    resume = {}
    lignes = ["Validation croisée de la correction des pluies meteoblue par CHIRPS (moyenne des 25 points)",
              f"Variante CHIRPS : {VARCH} ; A = calage 1983–2003 / test 2004–2024 ; B = l'inverse", ""]
    for nom in periodes:
        resume[nom] = {}
        lignes.append(f"== Période de test {nom}")
        lignes.append(f"{'indicateur':16}{'CHIRPS':>9}{'brut':>9}{'corrigé':>9}{'biais brut':>12}{'biais corr':>12}{'r brut':>8}{'r corr':>8}")
        for k in agg["brut"][nom][0]:
            row = {}
            for v in ("brut", "corrige"):
                L = agg[v][nom]
                row[v] = {s: float(np.nanmean([x[k][s] if x[k][s] is not None else np.nan for x in L]))
                          for s in ("moy_chirps", "moy_meteoblue", "biais", "eam", "r")}
            resume[nom][k] = row
            lignes.append(f"{k:16}{row['brut']['moy_chirps']:9.1f}{row['brut']['moy_meteoblue']:9.1f}"
                          f"{row['corrige']['moy_meteoblue']:9.1f}{row['brut']['biais']:12.1f}{row['corrige']['biais']:12.1f}"
                          f"{row['brut']['r']:8.2f}{row['corrige']['r']:8.2f}")
        lignes.append("")
    txt = "\n".join(lignes)
    print(txt)
    open(os.path.join(HERE, "VALIDATION_correction.txt"), "w", encoding="utf-8").write(txt)
    json.dump({"variante_chirps": VARCH, "resume": resume}, open(os.path.join(HERE, "validation_correction.json"), "w",
                                                                     encoding="utf-8"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()

"""
Sensibilité des fenêtres de semis au produit de pluie : mêmes règles que preparer_app.py et que
la page (fonction fenetre de docs/index.html), calculées avec CHIRPS puis avec TAMSAT v3.1.

Pour chaque culture (maïs, riz pluvial, coton), chaque profil de démarrage (15, 20, 25, 30 mm)
et chaque lieu (25 points + moyenne de la zone) : probabilité de réussite lissée, part des années
où la saison a démarré, fenêtre conseillée (ou période la moins risquée).

Sorties : ../analyse_saison/fenetres_chirps_tamsat.json, VALIDATION_fenetres.txt,
          figures/fig10_fenetres_chirps_tamsat.png
"""
import datetime as dt
import json
import os
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import analyse_saison as A  # noqa: E402
import preparer_app as PA  # noqa: E402

for _s in (sys.stdout, sys.stderr):
    try:
        _s.reconfigure(encoding="utf-8", errors="replace")
    except (AttributeError, ValueError):
        pass

OUT = os.path.join(HERE, "..", "analyse_saison")
s0, s1 = PA.SEMIS
SEM = list(range(A.doy(2001, s0), A.doy(2001, s1) + 1))
LAB = [(dt.date(2001, 1, 1) + dt.timedelta(k)).strftime("%d/%m") for k in SEM]


CREUX_J = 15      # creux toléré à l'intérieur d'une fenêtre (= largeur du lissage)
CREUX_TOL = 0.05  # réussite minimale dans le creux : seuil − 5 points


def _segments(ok):
    r, cur = [], None
    for i, v in enumerate(ok):
        if v:
            cur = i if cur is None else cur
        elif cur is not None:
            r.append([cur, i - 1])
            cur = None
    if cur is not None:
        r.append([cur, len(ok) - 1])
    return r


def fenetre(p, dm, s=PA.SEUIL):
    """Copie de fenetre() de docs/index.html.

    Périodes où réussite ≥ s et saison installée ≥ s ; deux périodes séparées par un creux
    d'au plus CREUX_J jours où la réussite reste ≥ s − CREUX_TOL sont fusionnées. La fenêtre
    conseillée est la plus longue ; les autres sont rendues dans « autres ».
    """
    p, dm = np.round(p, 3), np.round(dm, 3)
    seg = _segments((p >= s) & (dm >= s))
    if seg:
        m = [seg[0]]
        for a, b in seg[1:]:
            if a - m[-1][1] - 1 <= CREUX_J and p[m[-1][1] + 1:a].min() >= s - CREUX_TOL:
                m[-1][1] = b
            else:
                m.append([a, b])
        k = max(range(len(m)), key=lambda j: (m[j][1] - m[j][0], -j))
        i0, i1 = m[k]
        return {"ok": True, "i0": i0, "i1": i1, "pmax": float(p[i0:i1 + 1].max()),
                "pmin": float(p[i0:i1 + 1].min()), "autres": [x for j, x in enumerate(m) if j != k]}
    ok = dm >= 0.5
    if not ok.any():
        return {"ok": False, "i0": None, "i1": None, "pmax": None, "pmin": None, "autres": []}
    m = float(p[ok].max())
    seg = _segments((p >= m - 0.05) & (dm >= 0.5))
    k = max(range(len(seg)), key=lambda j: (seg[j][1] - seg[j][0], -j))
    i0, i1 = seg[k]
    return {"ok": False, "i0": i0, "i1": i1, "pmax": m, "pmin": float(p[i0:i1 + 1].min()), "autres": []}


def calcul(df, col):
    res = {}
    for pt, g in df.groupby("point"):
        g = g.sort_values("date").reset_index(drop=True)
        P, E = g[col].to_numpy(float), g.ETO.to_numpy(float)
        yrs = g.date.dt.year.to_numpy()
        ru = A.SOL[pt]["ru_mm"]
        succ = {c: np.full((len(A.ANNEES), len(SEM)), np.nan) for c in PA.CULTURES}
        onset = {p: [] for p in PA.PROFILS}
        for iy, y in enumerate(A.ANNEES):
            idx = np.where(yrs == y)[0]
            a, b = idx[0], idx[-1] + 1
            p, e = P[a:min(b + 60, len(P))], E[a:min(b + 60, len(P))]
            fin = None
            for prof, x in PA.PROFILS.items():
                A.PLUIE_DEM = x
                rr = A.saison(p, e, y, b - a, ru)
                onset[prof].append(rr["demarrage"])
                if prof == "standard":
                    fin = rr["fin"]
            A.PLUIE_DEM = 20.0
            bis = 1 if y % 4 == 0 else 0
            for c, cult in PA.CULTURES.items():
                for j, sd in enumerate(SEM):
                    dd = sd + bis
                    if dd + cult["cycle"] + 8 <= len(p):
                        succ[c][iy, j] = PA.reussite(p, fin, dd, cult)
        proba = {c: PA.lisser(np.nanmean(succ[c], axis=0)) for c in PA.CULTURES}
        dem = {}
        for prof in PA.PROFILS:
            o = np.array([np.nan if v is None else v - (1 if (y % 4 == 0 and v >= 59) else 0)
                          for v, y in zip(onset[prof], A.ANNEES)], float)
            dem[prof] = np.array([np.mean(o <= d) for d in SEM])
        res[pt] = {"proba": proba, "dem": dem}
    res["zone"] = {"proba": {c: np.mean([res[p]["proba"][c] for p in list(res)], axis=0) for c in PA.CULTURES},
                   "dem": {pr: np.mean([res[p]["dem"][pr] for p in list(res) if p != "zone"], axis=0) for pr in PA.PROFILS}}
    return res


def main():
    e = A.eto_journaliere()
    ch = pd.read_csv(os.path.join(HERE, "chirps_25pts.csv"), sep=";", parse_dates=["date"], usecols=["point", "date", "cellule"])
    ta = pd.read_csv(os.path.join(HERE, "tamsat_25pts.csv"), sep=";", parse_dates=["date"]).rename(columns={"cellule": "tamsat"})
    m = e.merge(ch, on=["point", "date"], how="left").merge(ta, on=["point", "date"], how="left")
    m[["cellule", "tamsat"]] = m[["cellule", "tamsat"]].fillna(0.0)
    R = {"chirps": calcul(m, "cellule"), "tamsat": calcul(m, "tamsat")}

    out, L = {"lieux": {}}, ["Fenêtres de semis CHIRPS vs TAMSAT (mêmes règles que la page), 1983–2024", ""]
    lieux = ["zone"] + sorted([p for p in R["chirps"] if p != "zone"], key=lambda s: int(s[1:]))
    resume = {c: {pr: {"d0": [], "d1": [], "dpmax": [], "ok_ch": 0, "ok_ta": 0, "mad": []} for pr in PA.PROFILS} for c in PA.CULTURES}
    for lieu in lieux:
        out["lieux"][lieu] = {}
        for c in PA.CULTURES:
            for pr in PA.PROFILS:
                f = {s: fenetre(R[s][lieu]["proba"][c], R[s][lieu]["dem"][pr]) for s in R}
                mad = float(np.nanmean(np.abs(R["chirps"][lieu]["proba"][c] - R["tamsat"][lieu]["proba"][c])))
                out["lieux"][lieu][f"{c}_{pr}"] = {s: {"ok": f[s]["ok"],
                                                       "debut": LAB[f[s]["i0"]] if f[s]["i0"] is not None else None,
                                                       "fin": LAB[f[s]["i1"]] if f[s]["i1"] is not None else None,
                                                       "pmax": f[s]["pmax"], "pmin": f[s]["pmin"],
                                                       "i0": f[s]["i0"], "i1": f[s]["i1"],
                                                       "autres": [[LAB[a], LAB[b]] for a, b in f[s]["autres"]]}
                                                   for s in f} | {"ecart_moyen_proba": mad}
                if lieu != "zone" and f["chirps"]["i0"] is not None and f["tamsat"]["i0"] is not None:
                    r = resume[c][pr]
                    r["d0"].append(f["tamsat"]["i0"] - f["chirps"]["i0"])
                    r["d1"].append(f["tamsat"]["i1"] - f["chirps"]["i1"])
                    r["dpmax"].append(100 * (f["tamsat"]["pmax"] - f["chirps"]["pmax"]))
                    r["ok_ch"] += f["chirps"]["ok"]
                    r["ok_ta"] += f["tamsat"]["ok"]
                    r["mad"].append(mad)
    L.append("Zone (moyenne des 25 points) :")
    for c in PA.CULTURES:
        for pr in PA.PROFILS:
            z = out["lieux"]["zone"][f"{c}_{pr}"]
            fmt = lambda v: (f"{'fenêtre' if v['ok'] else 'moins risquée'} {v['debut']}→{v['fin']} max {100 * v['pmax']:.0f} %"
                             if v["debut"] else "aucune")
            L.append(f"  {c:6} {pr:13} CHIRPS {fmt(z['chirps']):42} TAMSAT {fmt(z['tamsat']):42} écart moyen proba {100 * z['ecart_moyen_proba']:.1f} pts")
    L += ["", "25 points — écarts TAMSAT − CHIRPS (médiane [min ; max]) :"]
    for c in PA.CULTURES:
        for pr in PA.PROFILS:
            r = resume[c][pr]
            q = lambda v: f"{np.median(v):+.0f} [{min(v):+.0f} ; {max(v):+.0f}]"
            L.append(f"  {c:6} {pr:13} début {q(r['d0']):18} j  fin {q(r['d1']):18} j  réussite max {q(r['dpmax']):18} pts  "
                     f"fenêtre ≥ 80 % : CHIRPS {r['ok_ch']}/25, TAMSAT {r['ok_ta']}/25  écart moyen proba {100 * np.mean(r['mad']):.1f} pts")
            out.setdefault("resume", {}).setdefault(c, {})[pr] = {
                "ecart_debut_med": float(np.median(r["d0"])), "ecart_fin_med": float(np.median(r["d1"])),
                "ecart_debut_abs_moy": float(np.mean(np.abs(r["d0"]))), "ecart_fin_abs_moy": float(np.mean(np.abs(r["d1"]))),
                "ecart_pmax_med": float(np.median(r["dpmax"])), "ok_chirps": r["ok_ch"], "ok_tamsat": r["ok_ta"],
                "ecart_moyen_proba": float(np.mean(r["mad"]))}
    txt = "\n".join(L)
    print(txt)
    open(os.path.join(HERE, "VALIDATION_fenetres.txt"), "w", encoding="utf-8").write(txt)
    json.dump(out, open(os.path.join(OUT, "fenetres_chirps_tamsat.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)

    # figure : zone, profil standard, 3 cultures
    fig, axs = plt.subplots(1, 3, figsize=(14, 4.2), sharey=True)
    x = np.arange(len(SEM))
    tk = [i for i, l in enumerate(LAB) if l.startswith("01/") or l.startswith("15/")]
    for ax, c in zip(axs, PA.CULTURES):
        for s, ls, lab in (("chirps", "-", "CHIRPS"), ("tamsat", "--", "TAMSAT")):
            ax.plot(x, 100 * R[s]["zone"]["proba"][c], ls, color="black", lw=1.6, label=f"success, {lab}")
            ax.plot(x, 100 * R[s]["zone"]["dem"]["standard"], ls, color="0.55", lw=1.2, label=f"onset reached, {lab}")
            f = fenetre(R[s]["zone"]["proba"][c], R[s]["zone"]["dem"]["standard"])
            if f["ok"]:
                y0 = 4 if s == "chirps" else 9
                ax.plot([f["i0"], f["i1"]], [y0, y0], ls, color="black", lw=4, solid_capstyle="butt")
        ax.axhline(80, color="0.7", lw=0.8, ls=":")
        ax.set_title(PA.CULTURES[c]["nom"].replace("Maïs", "Maize").replace("Riz pluvial", "Upland rice").replace("Coton", "Cotton").replace(" j)", " days)"), fontsize=10)
        ax.set_xticks(tk)
        ax.set_xticklabels([LAB[i] for i in tk], rotation=90, fontsize=7)
        ax.spines[["top", "right"]].set_visible(False)
    axs[0].set_ylabel("Probability (%)")
    axs[0].legend(fontsize=7, frameon=False, loc="center left")
    fig.suptitle("Regional mean, onset threshold 20 mm / 3 days; thick bars = recommended window", fontsize=10)
    fig.tight_layout()
    fig.savefig(os.path.join(OUT, "figures", "fig10_fenetres_chirps_tamsat.png"), dpi=300)
    fig.savefig(os.path.join(HERE, "..", "article", "figures", "fig9_sowing_windows.pdf"))


if __name__ == "__main__":
    main()

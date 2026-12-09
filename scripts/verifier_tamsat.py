"""
Vérification des résultats CHIRPS avec un second produit de pluie indépendant : TAMSAT v3.1
(tamsat_points.py). Même configuration que l'analyse principale : ETo NASA POWER, RU SoilGrids,
démarrage 20 mm / 3 j, 1983–2024.

  1. Pluie journalière : cumul annuel, jours >= 1 mm et >= 20 mm, rapport TAMSAT/CHIRPS par
     décennie (dérive éventuelle), corrélation interannuelle.
  2. Paramètres saisonniers recalculés avec TAMSAT : moyennes, corrélation interannuelle avec
     CHIRPS (série de la zone), tendances (Sen, Mann-Kendall).

Sorties : ../analyse_saison/parametres_annuels_tamsat.csv, verification_tamsat.json,
          VALIDATION_tamsat.txt, figures/fig8_chirps_tamsat.png
"""
import json
import os
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

for _s in (sys.stdout, sys.stderr):
    try:
        _s.reconfigure(encoding="utf-8", errors="replace")
    except (AttributeError, ValueError):
        pass

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import analyse_saison as A  # noqa: E402
import indicateurs_semis as ind  # noqa: E402

OUT = os.path.join(HERE, "..", "analyse_saison")
CLES = ["demarrage", "fin", "longueur", "faux_departs", "jours_pluie_saison", "pluie_saison", "pluie_annuelle",
        "contribution", "pauses_7", "pause_max", "intensite"]


def tend(v):
    lst = [float(a) for a in v]
    z, p = ind.mann_kendall(lst)
    return {"sen_decennie": ind.sen(A.ANNEES, lst), "p": p}


def main():
    ch = pd.read_csv(os.path.join(HERE, "chirps_25pts.csv"), sep=";", parse_dates=["date"], usecols=["point", "date", "cellule"])
    ta = pd.read_csv(os.path.join(HERE, "tamsat_25pts.csv"), sep=";", parse_dates=["date"]).rename(columns={"cellule": "tamsat"})
    e = A.eto_journaliere()
    m = e.merge(ch, on=["point", "date"], how="left").merge(ta, on=["point", "date"], how="left")
    res = {"manquants_tamsat": int(m.tamsat.isna().sum()), "manquants_chirps": int(m.cellule.isna().sum())}
    m[["cellule", "tamsat"]] = m[["cellule", "tamsat"]].fillna(0.0)

    # 1. pluie journalière
    m["an"] = m.date.dt.year
    g = m.groupby(["point", "an"])
    an = pd.DataFrame({
        "c_tot": g.cellule.sum(), "t_tot": g.tamsat.sum(),
        "c_j1": g.cellule.apply(lambda x: (x >= 1).sum()), "t_j1": g.tamsat.apply(lambda x: (x >= 1).sum()),
        "c_j20": g.cellule.apply(lambda x: (x >= 20).sum()), "t_j20": g.tamsat.apply(lambda x: (x >= 20).sum())})
    z = an.groupby("an").mean()
    res["pluie"] = {k: float(z[k].mean()) for k in z.columns}
    res["pluie"]["r_interannuel_cumul"] = float(np.corrcoef(z.c_tot, z.t_tot)[0, 1])
    res["pluie"]["r_journalier"] = float(np.corrcoef(m.cellule, m.tamsat)[0, 1])
    rap = z.t_tot / z.c_tot
    res["pluie"]["rapport_par_decennie"] = {str(int(d)): float(v) for d, v in rap.groupby((z.index // 10) * 10).mean().items()}
    res["pluie"]["tendance_rapport"] = tend(rap.values)
    res["pluie"]["tendance_cumul"] = {"chirps": tend(z.c_tot.values), "tamsat": tend(z.t_tot.values)}

    # 2. paramètres saisonniers
    lig = []
    for pt, gg in m.groupby("point"):
        gg = gg.sort_values("date").reset_index(drop=True)
        for r in A.series_point(gg.tamsat.to_numpy(float), gg.ETO.to_numpy(float), pd.DatetimeIndex(gg.date),
                                A.SOL[pt]["ru_mm"]):
            r["point"] = pt
            lig.append(r)
    dt_ = pd.DataFrame(lig)[["point", "annee"] + list(A.PARAMS)]
    dt_.to_csv(os.path.join(OUT, "parametres_annuels_tamsat.csv"), sep=";", decimal=",", index=False, encoding="utf-8-sig")
    dc = pd.read_csv(os.path.join(OUT, "parametres_annuels_chirps.csv"), sep=";", decimal=",", encoding="utf-8-sig")
    zc, zt = dc.groupby("annee")[CLES].mean(), dt_.groupby("annee")[CLES].mean()
    res["saison"] = {}
    for k in CLES:
        res["saison"][k] = {"chirps": float(zc[k].mean()), "tamsat": float(zt[k].mean()),
                            "r_interannuel": float(np.corrcoef(zc[k], zt[k])[0, 1]),
                            "tend_chirps": tend(zc[k].values), "tend_tamsat": tend(zt[k].values)}
    # accord par point sur le sens de la tendance
    for k in ("fin", "pluie_saison", "demarrage", "pauses_7"):
        acc = 0
        for pt in dc.point.unique():
            a = ind.sen(A.ANNEES, list(dc[dc.point == pt][k].astype(float)))
            b = ind.sen(A.ANNEES, list(dt_[dt_.point == pt][k].astype(float)))
            acc += int(np.sign(a) == np.sign(b))
        res["saison"][k]["points_meme_sens"] = acc
    json.dump(res, open(os.path.join(OUT, "verification_tamsat.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)

    # texte
    p = res["pluie"]
    L = ["CHIRPS v2 vs TAMSAT v3.1 (0,25°, cellule du point), 25 points, 1983–2024", "",
         f"Cumul annuel : CHIRPS {p['c_tot']:.0f} mm, TAMSAT {p['t_tot']:.0f} mm ; r interannuel {p['r_interannuel_cumul']:.2f} ; r journalier {p['r_journalier']:.2f}",
         f"Jours >= 1 mm : {p['c_j1']:.0f} / {p['t_j1']:.0f} ; jours >= 20 mm : {p['c_j20']:.1f} / {p['t_j20']:.1f}",
         "Rapport TAMSAT/CHIRPS par décennie : " + ", ".join(f"{d}s {v:.3f}" for d, v in p["rapport_par_decennie"].items())
         + f" ; tendance du rapport p = {p['tendance_rapport']['p']:.3f}",
         f"Tendance du cumul annuel : CHIRPS {p['tendance_cumul']['chirps']['sen_decennie']:+.1f} mm/déc (p {p['tendance_cumul']['chirps']['p']:.3f}), "
         f"TAMSAT {p['tendance_cumul']['tamsat']['sen_decennie']:+.1f} mm/déc (p {p['tendance_cumul']['tamsat']['p']:.3f})", "",
         f"{'paramètre':20} {'CHIRPS':>8} {'TAMSAT':>8} {'r':>5} | {'Sen CHIRPS (p)':>17} {'Sen TAMSAT (p)':>17} | pts même sens"]
    for k, v in res["saison"].items():
        L.append(f"{k:20} {v['chirps']:8.1f} {v['tamsat']:8.1f} {v['r_interannuel']:5.2f} | "
                 f"{v['tend_chirps']['sen_decennie']:+8.2f} ({v['tend_chirps']['p']:.3f}) {v['tend_tamsat']['sen_decennie']:+8.2f} ({v['tend_tamsat']['p']:.3f}) | "
                 + (str(v["points_meme_sens"]) + "/25" if "points_meme_sens" in v else ""))
    txt = "\n".join(L)
    print(txt)
    open(os.path.join(HERE, "VALIDATION_tamsat.txt"), "w", encoding="utf-8").write(txt)

    # figure
    fig, axs = plt.subplots(2, 2, figsize=(12, 7.5))
    for ax, k, tit in zip(axs.flat, ["pluie_saison", "fin", "demarrage", "pauses_7"],
                          ["a) Pluie de la saison (mm)", "b) Fin de saison (jour de l'année)",
                           "c) Démarrage (jour de l'année)", "d) Pauses ≥ 7 j par saison"]):
        for src, s, mk in (("CHIRPS", zc[k], "o"), ("TAMSAT", zt[k], "s")):
            v = res["saison"][k]["tend_" + src.lower()]
            ax.plot(A.ANNEES, s, "-" + mk, ms=3, label=f"{src} (Sen {v['sen_decennie']:+.1f}/déc, p = {v['p']:.2f})")
        ax.set_title(tit, fontsize=11)
        ax.legend(fontsize=8, frameon=False)
        ax.spines[["top", "right"]].set_visible(False)
    fig.suptitle(f"CHIRPS et TAMSAT v3.1, moyenne des 25 points, 1983–2024", fontsize=12)
    fig.tight_layout()
    fig.savefig(os.path.join(OUT, "figures", "fig8_chirps_tamsat.png"), dpi=200)


if __name__ == "__main__":
    main()

"""
Analyse de sensibilité des paramètres saisonniers (un facteur à la fois autour de la
configuration de référence d'analyse_saison.py), 25 points, 1983–2024.

Facteurs testés :
  PLUIE_DEM      cumul de démarrage sur 3 j : 15, 20 (réf.), 25, 30 mm
  DRY_MAX        séquence sèche tolérée après démarrage : 7 (réf.), 10, 14 j
  DEB_RECHERCHE  début de recherche du démarrage : 01/03 (réf.), 01/04, 15/04
  RU             réserve utile : SoilGrids par point (réf.), 100 mm fixe, SoilGrids x 0,5 / x 1,5
  WET            seuil de jour de pluie : 0,5, 1 (réf.), 2,5 mm
  ETo            ETo POWER x 0,9 / x 1,1 (écart meteoblue–POWER ≈ -8 %)
  CHIRPS         cellule (réf.) / interpolation bilinéaire

Pour chaque scénario : moyennes de la zone, pente de Sen et p de Mann-Kendall de la zone,
nombre de points à tendance significative (p < 0,05).
Sorties : ../analyse_saison/sensibilite.csv, sensibilite.json, figures/fig6_sensibilite.png
"""
import json
import os
import sys

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import analyse_saison as A  # noqa: E402
import indicateurs_semis as ind  # noqa: E402

for _s in (sys.stdout, sys.stderr):
    try:
        _s.reconfigure(encoding="utf-8", errors="replace")
    except (AttributeError, ValueError):
        pass

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "analyse_saison")
REF = {"PLUIE_DEM": 20.0, "DRY_MAX": 7, "DEB_RECHERCHE": (3, 1), "RU": "sol", "WET": 1.0, "ETO": 1.0, "CHIRPS": "cellule"}
SCEN = [("Référence", {})]
SCEN += [(f"Démarrage {v:g} mm/3 j", {"PLUIE_DEM": v}) for v in (15.0, 25.0, 30.0)]
SCEN += [(f"Séq. sèche tolérée {v} j", {"DRY_MAX": v}) for v in (10, 14)]
SCEN += [("Recherche dès 01/04", {"DEB_RECHERCHE": (4, 1)}), ("Recherche dès 15/04", {"DEB_RECHERCHE": (4, 15)})]
SCEN += [("RU fixe 100 mm", {"RU": 100.0}), ("RU sol × 0,5", {"RU": 0.5}), ("RU sol × 1,5", {"RU": 1.5})]
SCEN += [(f"Jour de pluie ≥ {v:g} mm", {"WET": v}) for v in (0.5, 2.5)]
SCEN += [("ETo × 0,9", {"ETO": 0.9}), ("ETo × 1,1", {"ETO": 1.1})]
SCEN += [("CHIRPS bilinéaire", {"CHIRPS": "bilineaire"})]
CLES = ["demarrage", "fin", "longueur", "faux_departs", "jours_pluie_saison", "pluie_saison", "pauses_7",
        "pause_max", "contribution"]
TEND = ["demarrage", "fin", "longueur", "pluie_saison", "jours_pluie_saison", "pauses_7"]


def main():
    mb = A.eto_journaliere()
    ch = pd.read_csv(os.path.join(HERE, "chirps_25pts.csv"), sep=";", parse_dates=["date"])
    mb = mb[mb.date >= "1983-01-01"].merge(ch, on=["point", "date"], how="left")
    mb[["cellule", "bilineaire"]] = mb[["cellule", "bilineaire"]].fillna(0.0)
    data = {pt: g.sort_values("date").reset_index(drop=True) for pt, g in mb.groupby("point")}
    rows, js = [], {}
    for nom, ov in SCEN:
        cfg = {**REF, **ov}
        A.PLUIE_DEM, A.DRY_MAX, A.DEB_RECHERCHE, A.WET = cfg["PLUIE_DEM"], cfg["DRY_MAX"], cfg["DEB_RECHERCHE"], cfg["WET"]
        lig = []
        for pt, g in data.items():
            sol = A.SOL[pt]["ru_mm"]
            ru = sol if cfg["RU"] == "sol" else (cfg["RU"] if cfg["RU"] > 10 else sol * cfg["RU"])
            for r in A.series_point(g[cfg["CHIRPS"]].to_numpy(float), g.ETO.to_numpy(float) * cfg["ETO"],
                                    pd.DatetimeIndex(g.date), ru):
                r["point"] = pt
                lig.append(r)
        df = pd.DataFrame(lig)
        z = df.groupby("annee")[CLES].mean()
        res = {"scenario": nom}
        for k in CLES:
            res[k] = float(z[k].mean())
        for k in TEND:
            x = [None if np.isnan(v) else float(v) for v in z[k].values]
            mk = ind.mann_kendall(x)
            res[f"sen_{k}"] = ind.sen(A.ANNEES, x)
            res[f"p_{k}"] = mk[1]
            nsig = 0
            for pt in df.point.unique():
                xs = [None if (v is None or (isinstance(v, float) and np.isnan(v))) else float(v)
                      for v in df[df.point == pt][k].values]
                m = ind.mann_kendall(xs)
                if m and m[1] < 0.05:
                    nsig += 1
            res[f"nsig_{k}"] = nsig
        res["annees_sans_demarrage"] = int(df.demarrage.isna().sum())
        rows.append(res)
        js[nom] = res
        print(f"{nom:24} dém {A.jour_mois(res['demarrage'])} fin {A.jour_mois(res['fin'])} long {res['longueur']:.0f}"
              f" faux {res['faux_departs']:.2f} jp {res['jours_pluie_saison']:.0f} ps {res['pluie_saison']:.0f}"
              f" p7 {res['pauses_7']:.2f} | Sen dém {res['sen_demarrage']:+.2f} (p {res['p_demarrage']:.2f})"
              f" fin {res['sen_fin']:+.2f} (p {res['p_fin']:.2f}) ps {res['sen_pluie_saison']:+.1f} (p {res['p_pluie_saison']:.2f})",
              flush=True)
    pd.DataFrame(rows).to_csv(os.path.join(OUT, "sensibilite.csv"), sep=";", decimal=",", index=False,
                              encoding="utf-8-sig")
    json.dump(js, open(os.path.join(OUT, "sensibilite.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()

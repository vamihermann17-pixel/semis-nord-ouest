"""
Compare l'ETo meteoblue à l'ETo FAO-56 calculée avec NASA POWER (eto_power.py), 25 points,
1984–2024 : niveaux, cycle mensuel, corrélation, dérive (Sen, rapport par décennie), variables
explicatives (température, humidité, rayonnement), et effet sur la fin de saison (CHIRPS +
RU SoilGrids, même définition qu'analyse_saison.py).

Sorties : ../analyse_saison/comparaison_eto.json, VALIDATION_eto.txt, figures/fig7_eto_meteoblue_power.png
"""
import json
import os
import sys

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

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
AN = list(range(1984, 2025))


def tend(years, x):
    x = [None if (v is None or np.isnan(v)) else float(v) for v in x]
    mk = ind.mann_kendall(x)
    return {"sen_decennie": ind.sen(years, x), "p": mk[1]}


def main():
    mb = pd.read_csv(ind.SOURCE, sep=";", decimal=",", encoding="utf-8-sig",
                     usecols=["STATIONS", "ANNEES", "MOIS", "JOURS", "TEMP", "HR", "RS", "V_VENT", "ETO"])
    mb["date"] = pd.to_datetime(dict(year=mb.ANNEES, month=mb.MOIS, day=mb.JOURS))
    mb = mb.rename(columns={"STATIONS": "point"})
    pw = pd.read_csv(os.path.join(HERE, "eto_power_25pts.csv"), sep=";", parse_dates=["date"])
    ch = pd.read_csv(os.path.join(HERE, "chirps_25pts.csv"), sep=";", parse_dates=["date"], usecols=["point", "date", "cellule"])
    m = mb.merge(pw, on=["point", "date"], how="inner").merge(ch, on=["point", "date"], how="left")
    m["cellule"] = m.cellule.fillna(0.0)
    m = m[(m.date.dt.year >= AN[0]) & (m.date.dt.year <= AN[-1])].sort_values(["point", "date"])
    m["RS_MB_MJ"] = m.RS * 0.0036  # Wh/m²/j → MJ/m²/j (hypothèse d'unité)
    m["an"] = m.date.dt.year
    ok = m.ETO_POWER.notna()
    res = {"periode": [AN[0], AN[-1]], "n_jours": int(ok.sum())}
    # niveaux et corrélations (journalier, tous points)
    for a, b, nom in [("ETO", "ETO_POWER", "eto"), ("TEMP", "T2M", "temperature"), ("HR", "RH2M", "humidite"),
                      ("RS_MB_MJ", "RS_MJ", "rayonnement")]:
        k = m[a].notna() & m[b].notna()
        res[nom] = {"moy_meteoblue": float(m.loc[k, a].mean()), "moy_power": float(m.loc[k, b].mean()),
                    "biais": float((m.loc[k, a] - m.loc[k, b]).mean()),
                    "r_journalier": float(np.corrcoef(m.loc[k, a], m.loc[k, b])[0, 1]),
                    "eqm": float(np.sqrt(((m.loc[k, a] - m.loc[k, b]) ** 2).mean()))}
    # zone : séries annuelles
    z = m.groupby("an").agg(eto_mb=("ETO", "sum"), eto_pw=("ETO_POWER", "sum"), t_mb=("TEMP", "mean"), t_pw=("T2M", "mean"),
                            hr_mb=("HR", "mean"), hr_pw=("RH2M", "mean"), rs_mb=("RS_MB_MJ", "mean"), rs_pw=("RS_MJ", "mean"))
    z[["eto_mb", "eto_pw"]] /= m.point.nunique()
    res["annuel_zone"] = {"eto_meteoblue_mm": float(z.eto_mb.mean()), "eto_power_mm": float(z.eto_pw.mean()),
                          "r_interannuel": float(np.corrcoef(z.eto_mb, z.eto_pw)[0, 1]),
                          "rapport_par_decennie": {int(k): round(float(v), 3) for k, v in
                                                   (z.eto_mb / z.eto_pw).groupby((z.index // 10) * 10).mean().items()}}
    res["tendances"] = {c: tend(AN, z[c].values) for c in z.columns}
    res["tendances"]["rapport_eto"] = tend(AN, (z.eto_mb / z.eto_pw).values)
    mens = m.groupby(m.date.dt.month)[["ETO", "ETO_POWER"]].mean()
    res["mensuel_mm_j"] = {"meteoblue": [round(float(v), 2) for v in mens.ETO], "power": [round(float(v), 2) for v in mens.ETO_POWER]}
    # effet sur la fin de saison
    fins = {"meteoblue": [], "power": []}
    for pt, g in m.groupby("point"):
        g = g.reset_index(drop=True)
        P = g.cellule.to_numpy(float)
        yrs = g.an.to_numpy()
        for src, col in (("meteoblue", "ETO"), ("power", "ETO_POWER")):
            E = g[col].to_numpy(float)
            E = np.where(np.isnan(E), np.nanmean(E), E)
            for y in AN:
                idx = np.where(yrs == y)[0]
                a, b = idx[0], idx[-1] + 1
                ext = min(b + 60, len(P))
                r = A.saison(P[a:ext], E[a:ext], int(y), b - a, A.SOL[pt]["ru_mm"])
                fins[src].append({"point": pt, "an": int(y), "fin": r["fin"], "longueur": r["longueur"], "pauses_7": r["pauses_7"]})
    eff = {}
    for src in fins:
        f = pd.DataFrame(fins[src])
        zz = f.groupby("an")[["fin", "longueur", "pauses_7"]].mean()
        eff[src] = {"fin_moy": float(zz.fin.mean()), "fin_date": A.jour_mois(zz.fin.mean()),
                    "longueur_moy": float(zz.longueur.mean()), "pauses_7": float(zz.pauses_7.mean()),
                    "tendance_fin": tend(AN, zz.fin.values), "tendance_longueur": tend(AN, zz.longueur.values),
                    "fin_par_an": [round(float(v), 1) for v in zz.fin.values]}
    a_, b_ = pd.DataFrame(fins["meteoblue"]), pd.DataFrame(fins["power"])
    dfin = (a_.fin - b_.fin)
    eff["ecart_fin_j"] = {"moyen": float(dfin.mean()), "eam": float(dfin.abs().mean()),
                          "r_interannuel": float(np.corrcoef(eff["meteoblue"]["fin_par_an"], eff["power"]["fin_par_an"])[0, 1])}
    res["effet_fin_de_saison"] = eff
    json.dump(res, open(os.path.join(OUT, "comparaison_eto.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    # texte
    L = [f"ETo meteoblue vs ETo FAO-56 NASA POWER, 25 points, {AN[0]}–{AN[-1]} ({res['n_jours']} jours)", ""]
    for nom in ("eto", "temperature", "humidite", "rayonnement"):
        v = res[nom]
        L.append(f"{nom:12} meteoblue {v['moy_meteoblue']:7.2f}  POWER {v['moy_power']:7.2f}  biais {v['biais']:+6.2f}  "
                 f"r journalier {v['r_journalier']:.2f}  EQM {v['eqm']:.2f}")
    az = res["annuel_zone"]
    L += ["", f"ETo annuelle (zone) : meteoblue {az['eto_meteoblue_mm']:.0f} mm, POWER {az['eto_power_mm']:.0f} mm, "
              f"r interannuel {az['r_interannuel']:.2f}", f"Rapport meteoblue/POWER par décennie : {az['rapport_par_decennie']}", "",
          "Tendances (Sen par décennie, p Mann-Kendall) :"]
    for c, t in res["tendances"].items():
        L.append(f"  {c:12} {t['sen_decennie']:+8.3f}  p={t['p']:.3f}")
    L += ["", "Cycle mensuel ETo (mm/j) meteoblue : " + str(res["mensuel_mm_j"]["meteoblue"]),
          "Cycle mensuel ETo (mm/j) POWER     : " + str(res["mensuel_mm_j"]["power"]), "",
          "Effet sur la fin de saison (pluie CHIRPS, RU SoilGrids) :"]
    for src in ("meteoblue", "power"):
        e = eff[src]
        L.append(f"  ETo {src:9} fin {e['fin_date']}  longueur {e['longueur_moy']:.1f} j  pauses≥7 {e['pauses_7']:.2f}  "
                 f"tendance fin {e['tendance_fin']['sen_decennie']:+.2f} j/déc (p={e['tendance_fin']['p']:.3f})")
    L.append(f"  écart de fin (meteoblue − POWER) : moyen {eff['ecart_fin_j']['moyen']:+.1f} j, absolu moyen "
             f"{eff['ecart_fin_j']['eam']:.1f} j, r interannuel (zone) {eff['ecart_fin_j']['r_interannuel']:.2f}")
    txt = "\n".join(L)
    print(txt)
    open(os.path.join(HERE, "VALIDATION_eto.txt"), "w", encoding="utf-8").write(txt)
    # figure
    plt.rcParams.update({"font.size": 9, "axes.spines.top": False, "axes.spines.right": False})
    fig, axs = plt.subplots(1, 3, figsize=(14, 3.9))
    mo = np.arange(1, 13)
    axs[0].plot(mo, res["mensuel_mm_j"]["meteoblue"], "-o", label="meteoblue")
    axs[0].plot(mo, res["mensuel_mm_j"]["power"], "-s", label="NASA POWER (FAO-56)")
    axs[0].set_xticks(mo, list("JFMAMJJASOND"))
    axs[0].set_ylabel("ETo (mm/j)")
    axs[0].set_title("a) Cycle mensuel")
    axs[0].legend(frameon=False)
    axs[1].plot(AN, z.eto_mb, "-o", ms=3, label="meteoblue")
    axs[1].plot(AN, z.eto_pw, "-s", ms=3, label="NASA POWER")
    axs[1].set_ylabel("ETo annuelle (mm)")
    axs[1].set_title("b) ETo annuelle, moyenne des 25 points")
    axs[2].plot(AN, eff["meteoblue"]["fin_par_an"], "-o", ms=3, label="ETo meteoblue")
    axs[2].plot(AN, eff["power"]["fin_par_an"], "-s", ms=3, label="ETo POWER")
    axs[2].set_yticks(axs[2].get_yticks(), [A.jour_mois(t) for t in axs[2].get_yticks()])
    axs[2].set_title("c) Fin de saison (pluie CHIRPS)")
    axs[2].legend(frameon=False)
    fig.tight_layout()
    fig.savefig(os.path.join(OUT, "figures", "fig7_eto_meteoblue_power.png"), dpi=200)


if __name__ == "__main__":
    main()

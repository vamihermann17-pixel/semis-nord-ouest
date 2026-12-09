"""
Vérification de la hausse des pluies avec GPCC Full Data Monthly v2022 (0,5°), produit construit
uniquement à partir de pluviomètres (pas de satellite), 1983–2020 (fin du produit).

  - pluie mensuelle de la maille 0,5° de chaque point et nombre de stations (numgauge) ;
  - nombre de stations dans un cadre élargi (7–12,5° N, 10–4,5° O), car l'interpolation GPCC
    utilise les stations voisines ;
  - cumuls annuels et de mai à octobre, moyenne des 25 points, comparés à CHIRPS et TAMSAT
    sur la même période 1983–2020 ; tendances (Sen, Mann-Kendall classique et Hamed-Rao) ;
  - comparaison par période : 1983–2000 (réseau GPCC dense) et 2001–2020 (réseau quasi vide
    dans le nord ivoirien pendant et après la crise de 2002–2011).

Fichiers décennaux (≈ 72 Mo .gz) téléchargés, réduits au cadre (cache_gpcc/gpcc_AAAA.npz), supprimés.
Sorties : ../analyse_saison/verification_gpcc.json, VALIDATION_gpcc.txt, figures/fig9_gpcc.png
"""
import gzip
import json
import os
import shutil
import subprocess
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402
from scipy.io import netcdf_file  # noqa: E402

for _s in (sys.stdout, sys.stderr):
    try:
        _s.reconfigure(encoding="utf-8", errors="replace")
    except (AttributeError, ValueError):
        pass

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import tendances_robustes as T  # noqa: E402

URL = ("https://opendata.dwd.de/climate_environment/GPCC/full_data_monthly_v2022/05/"
       "full_data_monthly_v2022_{a}_{b}_05.nc.gz")
CACHE = os.path.join(HERE, "cache_gpcc")
OUT = os.path.join(HERE, "..", "analyse_saison")
LAT0, LAT1, LON0, LON1 = 7.0, 12.5, -10.0, -4.5
DECENNIES = [1981, 1991, 2001, 2011]
AN0, AN1 = 1983, 2020


def lire_decennie(a):
    os.makedirs(CACHE, exist_ok=True)
    cf = os.path.join(CACHE, f"gpcc_{a}.npz")
    if os.path.exists(cf):
        return dict(np.load(cf))
    gz, nc = os.path.join(CACHE, f"g{a}.nc.gz"), os.path.join(CACHE, f"g{a}.nc")
    if not os.path.exists(gz) or os.path.getsize(gz) < 1e7:
        subprocess.run(["curl", "-s", "-f", "--retry", "3", "-o", gz, URL.format(a=a, b=a + 9)], check=True)
    if not os.path.exists(nc):
        with gzip.open(gz) as f, open(nc, "wb") as o:
            shutil.copyfileobj(f, o)
    f = netcdf_file(nc, "r", mmap=False)
    lat, lon = f.variables["lat"][:].copy(), f.variables["lon"][:].copy()
    r = np.where((lat >= LAT0) & (lat <= LAT1))[0]
    c = np.where((lon >= LON0) & (lon <= LON1))[0]
    sl = (slice(None), slice(r.min(), r.max() + 1), slice(c.min(), c.max() + 1))
    d = {k: f.variables[k][sl].astype(np.float32).copy() for k in ("precip", "numgauge", "infilled_numgauges")}
    for v in d.values():
        v[v < -9999] = np.nan
    d["lat"], d["lon"] = lat[r.min():r.max() + 1].copy(), lon[c.min():c.max() + 1].copy()
    d["mois"] = np.array([f"{y}-{m:02d}" for y in range(a, a + 10) for m in range(1, 13)])
    f.close()
    np.savez_compressed(cf, **d)
    os.remove(nc)
    os.remove(gz)
    return d


def tend(an, v):
    r = T.mk_hamed_rao(np.asarray(an, float), np.asarray(v, float))
    return {"sen_decennie": r["sen"], "p": r["p"], "p_hr": r["p_hr"]}


def main():
    ds = [lire_decennie(a) for a in DECENNIES]
    lat, lon = ds[0]["lat"], ds[0]["lon"]
    pr = np.concatenate([d["precip"] for d in ds])
    ng = np.concatenate([d["numgauge"] for d in ds])
    mois = pd.to_datetime(np.concatenate([d["mois"] for d in ds]))
    pts = json.load(open(os.path.join(HERE, "meteoblue_brut", "donnees_semis.json"), encoding="utf-8"))["points"]

    # maille 0,5° de chaque point
    cel = {p: (int(np.argmin(np.abs(lat - d["lat"]))), int(np.argmin(np.abs(lon - d["lon"])))) for p, d in pts.items()}
    rows = []
    for p, (i, j) in cel.items():
        for k, m in enumerate(mois):
            rows.append((p, m.year, m.month, float(pr[k, i, j]), float(ng[k, i, j])))
    g = pd.DataFrame(rows, columns=["point", "an", "mois", "gpcc", "stations"])
    g = g[(g.an >= AN0) & (g.an <= AN1)]

    # CHIRPS et TAMSAT mensuels aux points
    def mensuel(fic, col):
        d = pd.read_csv(os.path.join(HERE, fic), sep=";", parse_dates=["date"], usecols=["point", "date", "cellule"])
        d = d[(d.date.dt.year >= AN0) & (d.date.dt.year <= AN1)]
        return d.groupby(["point", d.date.dt.year.rename("an"), d.date.dt.month.rename("mois")]).cellule.sum().rename(col)
    m = g.set_index(["point", "an", "mois"]).join(mensuel("chirps_25pts.csv", "chirps")).join(
        mensuel("tamsat_25pts.csv", "tamsat")).reset_index()
    # 26–31 déc. absents de CHIRPS en 2020 : décembre 2020 sous-estimé de quelques mm au plus (saison sèche)

    res = {"periode": [AN0, AN1], "cellules_gpcc_distinctes": len(set(cel.values()))}
    an = m.groupby(["an", "point"])[["gpcc", "chirps", "tamsat"]].sum().groupby("an").mean()
    mo = m[m.mois.between(5, 10)].groupby(["an", "point"])[["gpcc", "chirps", "tamsat"]].sum().groupby("an").mean()
    # réseau : stations des mailles des points (distinctes) et du cadre élargi, moyenne annuelle
    cells = sorted(set(cel.values()))
    ng_pts = pd.Series([np.nansum([ng[k, i, j] for i, j in cells]) for k in range(len(mois))], index=mois)
    ng_box = pd.Series(np.nansum(ng, axis=(1, 2)), index=mois)
    st = pd.DataFrame({"mailles_points": ng_pts.groupby(ng_pts.index.year).mean(),
                       "cadre": ng_box.groupby(ng_box.index.year).mean()}).loc[AN0:AN1]
    res["stations"] = {str(int(y)): {"mailles_points": round(float(r.mailles_points), 1), "cadre": round(float(r.cadre), 1)}
                       for y, r in st.iterrows()}
    yrs = list(an.index)
    for nom, df in (("annuel", an), ("mai_octobre", mo)):
        res[nom] = {s: {"moyenne": float(df[s].mean()), **tend(yrs, df[s].values)} for s in ("gpcc", "chirps", "tamsat")}
        res[nom]["r_gpcc_chirps"] = float(np.corrcoef(df.gpcc, df.chirps)[0, 1])
        res[nom]["r_gpcc_tamsat"] = float(np.corrcoef(df.gpcc, df.tamsat)[0, 1])
        rap = (df.chirps / df.gpcc)
        res[nom]["rapport_chirps_gpcc_decennie"] = {str(int(d)): float(v) for d, v in rap.groupby((rap.index // 10) * 10).mean().items()}
        res[nom]["tendance_rapport_chirps_gpcc"] = tend(yrs, rap.values)
    # par période : réseau GPCC dense (1983–2000) puis quasi vide (2001–2020, crise ivoirienne)
    res["periodes"] = {}
    for a0, a1 in ((1983, 2000), (2001, 2020)):
        sub = an.loc[a0:a1]
        ys = list(sub.index)
        res["periodes"][f"{a0}-{a1}"] = {
            "stations_cadre": float(st.cadre.loc[a0:a1].mean()),
            "r_gpcc_chirps": float(np.corrcoef(sub.gpcc, sub.chirps)[0, 1]),
            "r_gpcc_tamsat": float(np.corrcoef(sub.gpcc, sub.tamsat)[0, 1]),
            "r_chirps_tamsat": float(np.corrcoef(sub.chirps, sub.tamsat)[0, 1]),
            **{s: {"moyenne": float(sub[s].mean()), **tend(ys, sub[s].values)} for s in ("gpcc", "chirps", "tamsat")}}
    # tendance par point (maille GPCC)
    pp = m.groupby(["point", "an"]).gpcc.sum().unstack(0)
    sp = {p: tend(yrs, pp[p].values) for p in pp.columns}
    res["points_gpcc"] = {"hausse": sum(v["sen_decennie"] > 0 for v in sp.values()),
                          "baisse": sum(v["sen_decennie"] < 0 for v in sp.values()),
                          "p_inf_005": sum(v["p_hr"] < 0.05 for v in sp.values())}
    json.dump(res, open(os.path.join(OUT, "verification_gpcc.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)

    L = [f"GPCC Full Data Monthly v2022 (0,5°, pluviomètres seuls) vs CHIRPS et TAMSAT, moyenne des 25 points, {AN0}–{AN1}",
         f"{res['cellules_gpcc_distinctes']} mailles GPCC distinctes pour les 25 points", ""]
    for nom in ("annuel", "mai_octobre"):
        v = res[nom]
        L.append(f"[{nom}] r GPCC–CHIRPS {v['r_gpcc_chirps']:.2f}, r GPCC–TAMSAT {v['r_gpcc_tamsat']:.2f}")
        for s in ("gpcc", "chirps", "tamsat"):
            L.append(f"   {s:7} moyenne {v[s]['moyenne']:7.0f} mm   Sen {v[s]['sen_decennie']:+6.1f} mm/déc   p MK {v[s]['p']:.3f}   p HR {v[s]['p_hr']:.3f}")
        L.append("   rapport CHIRPS/GPCC par décennie : " + ", ".join(f"{d}s {x:.3f}" for d, x in v["rapport_chirps_gpcc_decennie"].items())
                 + f" ; tendance du rapport p = {v['tendance_rapport_chirps_gpcc']['p']:.3f}")
    L.append("")
    for k, v in res["periodes"].items():
        L.append(f"[{k}] stations dans le cadre {v['stations_cadre']:.0f} ; r GPCC–CHIRPS {v['r_gpcc_chirps']:.2f}, "
                 f"GPCC–TAMSAT {v['r_gpcc_tamsat']:.2f}, CHIRPS–TAMSAT {v['r_chirps_tamsat']:.2f}")
        for s_ in ("gpcc", "chirps", "tamsat"):
            L.append(f"   {s_:7} moyenne {v[s_]['moyenne']:7.0f} mm   Sen {v[s_]['sen_decennie']:+7.1f} mm/déc   p {v[s_]['p']:.3f}")
    L += ["",
          f"Points (maille GPCC) : hausse {res['points_gpcc']['hausse']}, baisse {res['points_gpcc']['baisse']}, p HR < 0,05 : {res['points_gpcc']['p_inf_005']}",
          "", "Stations GPCC (moyenne mensuelle) : année  mailles des points  cadre 7–12,5N 10–4,5O"]
    L += [f"   {y}  {s['mailles_points']:5.1f}  {s['cadre']:5.1f}" for y, s in res["stations"].items()]
    txt = "\n".join(L)
    print(txt)
    open(os.path.join(HERE, "VALIDATION_gpcc.txt"), "w", encoding="utf-8").write(txt)

    fig, axs = plt.subplots(1, 2, figsize=(13, 4.5), gridspec_kw={"width_ratios": [2, 1]})
    for s, mk, lab in (("chirps", "o", "CHIRPS"), ("tamsat", "s", "TAMSAT"), ("gpcc", "^", "GPCC (pluviomètres)")):
        v = res["annuel"][s]
        axs[0].plot(yrs, an[s], "-" + mk, ms=3, label=f"{lab} (Sen {v['sen_decennie']:+.0f} mm/déc, p = {v['p']:.2f})")
    axs[0].set_ylabel("Pluie annuelle (mm)")
    axs[0].set_title(f"a) Pluie annuelle, moyenne des 25 points, {AN0}–{AN1}")
    axs[0].legend(fontsize=8, frameon=False)
    axs[1].bar(st.index, st.cadre, color="#888")
    axs[1].set_title("b) Stations GPCC, cadre 7–12,5° N / 10–4,5° O", fontsize=10)
    axs[1].set_ylabel("stations (moyenne mensuelle)")
    for ax in axs:
        ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    fig.savefig(os.path.join(OUT, "figures", "fig9_gpcc.png"), dpi=200)


if __name__ == "__main__":
    main()

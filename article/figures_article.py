"""
Figures and supplementary table of the manuscript, in English and legible in black and white.

Reads the project outputs (../analyse_saison, ../scripts); recomputes nothing except the GPCC
annual series (same code as scripts/verifier_gpcc.py) and the Sen slopes drawn on the series.

Outputs (article/figures/): fig1_location, fig3_weather_model, fig4_climatology,
fig5_chirps_tamsat, fig6_sensitivity, fig7_trends, fig8_gpcc, figS1_eto, figS2_point_trends,
figS3_regime (.png 300 dpi and .pdf); article/tableS1_strict_tests.md.
Fig. 2 (workflow) is made by figure_workflow.py; Fig. 9 (sowing windows) by
scripts/fenetres_tamsat.py and copied here.
"""
import datetime as dt
import json
import os
import shutil
import sys

import geopandas as gpd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..")
SCR = os.path.join(ROOT, "scripts")
AS = os.path.join(ROOT, "analyse_saison")
OUT = os.path.join(HERE, "figures")
ADM_DIR = os.path.join(ROOT, "..", "marahoue_semis", "donnees_limites")
sys.path.insert(0, SCR)
import tendances_robustes as T  # noqa: E402

for _s in (sys.stdout, sys.stderr):
    try:
        _s.reconfigure(encoding="utf-8", errors="replace")
    except (AttributeError, ValueError):
        pass

plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 8.5, "axes.spines.top": False,
                     "axes.spines.right": False, "axes.titlesize": 9, "legend.fontsize": 7.5,
                     "legend.frameon": False, "savefig.dpi": 300})
K, G = "black", "0.55"   # black and mid-grey only
YRS = np.arange(1983, 2025)


def save(fig, name):
    for ext in ("png", "pdf"):
        fig.savefig(os.path.join(OUT, f"{name}.{ext}"), bbox_inches="tight")
    plt.close(fig)
    print("written", name)


def lire(src):
    return pd.read_csv(os.path.join(AS, f"parametres_annuels_{src}.csv"), sep=";", decimal=",", encoding="utf-8-sig")


def zone(df):
    return df.groupby("annee").mean(numeric_only=True)


def date_label(doy):
    """Day-of-year as used in the project (0 = 1 January) → '2 May'."""
    d = dt.date(2001, 1, 1) + dt.timedelta(int(round(doy)))
    return f"{d.day} {d.strftime('%b')}"


def sen_line(ax, x, y, **kw):
    r = T.mk_hamed_rao(np.asarray(x, float), np.asarray(y, float))
    s = r["sen"] / 10.0
    b = np.median(np.asarray(y) - s * np.asarray(x))
    ax.plot([x[0], x[-1]], [b + s * x[0], b + s * x[-1]], lw=1, **kw)
    return r


def points_meta():
    res = json.load(open(os.path.join(AS, "resume_saison.json"), encoding="utf-8"))
    return res, pd.DataFrame({p: {"lat": v["lat"], "lon": v["lon"], "region": v["region"]} for p, v in res["points"].items()}).T


def lon_aspect(ax, lat=9.8):
    ax.set_aspect(1 / np.cos(np.radians(lat)))


def degree_axes(ax):
    ax.xaxis.set_major_formatter(plt.FuncFormatter(lambda v, _: f"{abs(v):.1f}° W"))
    ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda v, _: f"{v:.1f}° N"))


# ---------------------------------------------------------------- Fig. 1 location map
def fig1(res, pm):
    adm2 = gpd.read_file(os.path.join(ADM_DIR, "civ_ADM2.geojson"))
    adm0 = gpd.read_file(os.path.join(ADM_DIR, "civ_ADM0.geojson"))
    rain = pd.Series({p: v["pluie_annuelle"]["moyenne"] for p, v in res["points"].items()})
    fig, ax = plt.subplots(figsize=(6.6, 6.4))
    x0, x1, y0, y1 = -8.35, -5.85, 8.6, 11.1
    adm2.cx[x0:x1, y0:y1].boundary.plot(ax=ax, color=G, lw=0.6)
    adm0.boundary.plot(ax=ax, color=K, lw=1.3)
    from shapely.geometry import box as sbox
    clip = gpd.clip(adm2, sbox(x0, y0, x1, y1))
    nudge = {"Kabadougou": (0.0, -0.12), "Bagoue": (0.0, -0.05)}
    for _, r in clip.iterrows():
        if r.geometry.area < 0.05:
            continue
        c = r.geometry.representative_point()
        dx, dy = nudge.get(r["shapeName"], (0, 0))
        nom = r["shapeName"].replace("Bagoue", "Bagoué")
        ax.text(c.x + dx, c.y + dy, nom, fontsize=7, style="italic", color="0.35", ha="center")
    sc = ax.scatter(pm.lon.astype(float), pm.lat.astype(float), c=rain[pm.index], cmap="Greys", vmin=1000, vmax=1550,
                    s=70, edgecolor=K, lw=0.8, zorder=3)
    for p, r in pm.iterrows():
        ax.annotate(p, (float(r.lon), float(r.lat)), xytext=(4, 4), textcoords="offset points", fontsize=6.5, zorder=4)
    ax.text(-6.9, 10.95, "MALI", fontsize=8, color="0.3")
    ax.text(-8.28, 9.35, "GUINEA", fontsize=8, color="0.3", rotation=90)
    ax.text(-6.45, 8.75, "CÔTE D'IVOIRE", fontsize=8, color="0.3")
    ax.set_xlim(x0, x1)
    ax.set_ylim(y0, y1)
    lon_aspect(ax)
    degree_axes(ax)
    cb = fig.colorbar(sc, ax=ax, shrink=0.55, pad=0.02)
    cb.set_label("Mean annual rainfall, CHIRPS 1983–2024 (mm)")
    # north arrow and scale bar
    ax.annotate("N", xy=(-5.98, 11.03), xytext=(-5.98, 10.83), ha="center", fontsize=10, weight="bold",
                arrowprops=dict(arrowstyle="-|>", color=K, lw=1.2))
    km = 111.32 * np.cos(np.radians(8.75))
    xs = -8.25
    for i, c in enumerate((K, "white")):
        ax.add_patch(plt.Rectangle((xs + i * 25 / km, 8.68), 25 / km, 0.03, facecolor=c, edgecolor=K, lw=0.6, zorder=5))
    for v in (0, 25, 50):
        ax.text(xs + v / km, 8.73, f"{v}", fontsize=6.5, ha="center")
    ax.text(xs + 50 / km + 0.12, 8.73, "km", fontsize=6.5, ha="center")
    ax.set_xlabel("Geographic coordinates, WGS 84 (EPSG:4326)")
    ax.set_ylabel("")
    # inset: Côte d'Ivoire
    ins = ax.inset_axes([0.0, 0.66, 0.30, 0.34])
    adm0.plot(ax=ins, facecolor="0.92", edgecolor=K, lw=0.6)
    ins.add_patch(plt.Rectangle((x0, y0), x1 - x0, y1 - y0, fill=False, edgecolor=K, lw=1))
    ins.set_xlim(-8.8, -2.3)
    ins.set_ylim(4.2, 11.3)
    ins.set_xticks([])
    ins.set_yticks([])
    ins.set_xlabel("")
    ins.set_ylabel("")
    for s in ins.spines.values():
        s.set_visible(True)
        s.set_linewidth(0.6)
    lon_aspect(ins, 7.5)
    save(fig, "fig1_location")


# ---------------------------------------------------------------- Fig. 3 weather model vs CHIRPS
def fig3(zc, zm):
    fig, axs = plt.subplots(1, 3, figsize=(11, 3.1))
    for ax, k, t in zip(axs, ["pluie_annuelle", "jours_pluie_saison", "pauses_7"],
                        ["(a) Annual rainfall (mm)", "(b) Rainy days in the season", "(c) Dry spells ≥ 7 days per season"]):
        ax.plot(YRS, zc.loc[YRS, k], "-o", color=K, ms=2.5, lw=1, label="CHIRPS")
        ax.plot(YRS, zm.loc[YRS, k], "--s", color=G, ms=2.5, lw=1, mfc="white", label="Weather-model dataset")
        ax.set_title(t, loc="left")
    axs[0].legend(loc="upper left")
    fig.tight_layout()
    save(fig, "fig3_weather_model")


# ---------------------------------------------------------------- Fig. 4 climatology maps
def fig4(res, pm):
    adm2 = gpd.read_file(os.path.join(ADM_DIR, "civ_ADM2.geojson"))
    adm0 = gpd.read_file(os.path.join(ADM_DIR, "civ_ADM0.geojson"))
    P = res["points"]
    items = [("demarrage", "(a) Onset (mean date)", True), ("fin", "(b) End (mean date)", True),
             ("longueur", "(c) Season length (days)", False), ("pluie_saison", "(d) Seasonal rainfall (mm)", False),
             ("jours_pluie_saison", "(e) Rainy days in the season", False), ("faux_departs", "(f) False starts (per year)", False),
             ("pauses_7", "(g) Dry spells ≥ 7 days (per season)", False), ("pause_max", "(h) Longest dry spell (days)", False),
             ("contribution", "(i) Seasonal contribution (%)", False)]
    fig, axs = plt.subplots(3, 3, figsize=(10, 10.2))
    for ax, (k, t, isdate) in zip(axs.flat, items):
        v = pd.Series({p: P[p][k]["moyenne"] for p in P})[pm.index]
        adm2.cx[-8.2:-5.9, 8.7:11.0].boundary.plot(ax=ax, color="0.75", lw=0.4)
        adm0.boundary.plot(ax=ax, color=G, lw=0.8)
        sc = ax.scatter(pm.lon.astype(float), pm.lat.astype(float), c=v, cmap="Greys", s=60, edgecolor=K, lw=0.6, zorder=3)
        ax.set_xlim(-8.1, -5.95)
        ax.set_ylim(8.75, 11.0)
        lon_aspect(ax)
        ax.set_xticks([-8, -7, -6])
        ax.set_yticks([9, 10, 11])
        degree_axes(ax)
        ax.tick_params(labelsize=6.5)
        ax.set_title(t, loc="left")
        ax.set_xlabel("")
        ax.set_ylabel("")
        cb = fig.colorbar(sc, ax=ax, shrink=0.75, pad=0.02)
        cb.ax.tick_params(labelsize=6.5)
        if isdate:
            tk = [t for t in cb.get_ticks() if v.min() <= t <= v.max()]
            cb.set_ticks(tk)
            cb.set_ticklabels([date_label(x) for x in tk])
    fig.tight_layout()
    save(fig, "fig4_climatology")


# ---------------------------------------------------------------- Fig. 5 CHIRPS vs TAMSAT
def fig5():
    v = json.load(open(os.path.join(AS, "verification_tamsat.json"), encoding="utf-8"))["pluie"]
    pc = lire("chirps").groupby("point").mean(numeric_only=True)
    pt = lire("tamsat").groupby("point").mean(numeric_only=True).loc[pc.index]
    fig, axs = plt.subplots(2, 3, figsize=(10, 6.4))
    ax = axs[0, 0]
    x = np.arange(2)
    ax.bar(x - 0.18, [v["c_j1"], v["c_j20"]], 0.36, color=K, label="CHIRPS")
    ax.bar(x + 0.18, [v["t_j1"], v["t_j20"]], 0.36, color="white", edgecolor=K, hatch="///", label="TAMSAT")
    for i, (c, t) in enumerate(((v["c_j1"], v["t_j1"]), (v["c_j20"], v["t_j20"]))):
        ax.text(i - 0.18, c + 2, f"{c:.0f}", ha="center", fontsize=7)
        ax.text(i + 0.18, t + 2, f"{t:.0f}", ha="center", fontsize=7)
    ax.set_xticks(x, ["Days ≥ 1 mm", "Days ≥ 20 mm"])
    ax.set_ylabel("Days per year")
    ax.set_title("(a) Rain-day frequency, regional mean", loc="left")
    ax.legend(loc="upper right")
    items = [(axs[0, 1], "demarrage", "(b) Mean onset at each point", True),
             (axs[0, 2], "fin", "(c) Mean end at each point", True),
             (axs[1, 0], "pluie_saison", "(d) Seasonal rainfall (mm)", False),
             (axs[1, 1], "jours_pluie_saison", "(e) Rainy days in the season", False),
             (axs[1, 2], "pauses_7", "(f) Dry spells ≥ 7 days per season", False)]
    for ax, k, t, isdate in items:
        lo, hi = min(pc[k].min(), pt[k].min()), max(pc[k].max(), pt[k].max())
        pad = 0.06 * (hi - lo)
        ax.plot([lo - pad, hi + pad], [lo - pad, hi + pad], color=G, lw=0.8, ls="--")
        ax.scatter(pc[k], pt[k], s=22, facecolor="white", edgecolor=K, lw=0.8, zorder=3)
        ax.set_xlim(lo - pad, hi + pad)
        ax.set_ylim(lo - pad, hi + pad)
        ax.set_aspect("equal")
        ax.set_xlabel("CHIRPS")
        ax.set_ylabel("TAMSAT")
        ax.set_title(t, loc="left")
        if isdate:
            tk = np.arange(np.ceil((lo - pad) / 10) * 10, hi + pad, 10)
            ax.set_xticks(tk, [date_label(q) for q in tk], rotation=45, ha="right")
            ax.set_yticks(tk, [date_label(q) for q in tk])
        r = np.corrcoef(pc[k], pt[k])[0, 1]
        bias = (pt[k] - pc[k]).mean()
        unit = " d" if isdate else ""
        pos = (0.96, 0.04, "right", "bottom") if k == "jours_pluie_saison" else (0.04, 0.96, "left", "top")
        ax.text(pos[0], pos[1], f"mean difference {bias:+.{0 if abs(bias) >= 10 else 1}f}{unit}\nspatial r = {r:.2f}",
                transform=ax.transAxes, ha=pos[2], va=pos[3], fontsize=7)
    fig.text(0.5, 0.0, "Points (b–f): means of the 25 points over 1983–2024; dashed line: 1:1.", ha="center", fontsize=7.5)
    fig.tight_layout(rect=(0, 0.02, 1, 1))
    save(fig, "fig5_chirps_tamsat")


# ---------------------------------------------------------------- Fig. 6 sensitivity
NOMS = {"Référence": "Reference", "Démarrage 15 mm/3 j": "Onset 15 mm / 3 d", "Démarrage 25 mm/3 j": "Onset 25 mm / 3 d",
        "Démarrage 30 mm/3 j": "Onset 30 mm / 3 d", "Séq. sèche tolérée 10 j": "Dry spell tolerated 10 d",
        "Séq. sèche tolérée 14 j": "Dry spell tolerated 14 d", "Recherche dès 01/04": "Onset search from 1 Apr",
        "Recherche dès 15/04": "Onset search from 15 Apr", "RU fixe 100 mm": "AWC 100 mm everywhere",
        "RU sol × 0,5": "AWC × 0.5", "RU sol × 1,5": "AWC × 1.5", "Jour de pluie ≥ 0.5 mm": "Rainy day ≥ 0.5 mm",
        "Jour de pluie ≥ 2.5 mm": "Rainy day ≥ 2.5 mm", "ETo × 0,9": "ETo × 0.9", "ETo × 1,1": "ETo × 1.1",
        "CHIRPS bilinéaire": "Bilinear extraction"}


def fig6():
    d = pd.read_csv(os.path.join(AS, "sensibilite.csv"), sep=";", decimal=",", encoding="utf-8-sig")
    ref = d.iloc[0]
    y = np.arange(len(d))[::-1]
    fig, axs = plt.subplots(1, 3, figsize=(11, 4.8), sharey=True, gridspec_kw={"width_ratios": [1.2, 1, 1.2]})
    for k, lab, mk in [("demarrage", "Onset", "o"), ("fin", "End", "s"), ("longueur", "Length", "^"),
                       ("jours_pluie_saison", "Rainy days", "x")]:
        axs[0].plot(d[k] - ref[k], y, mk, color=K, mfc="white" if mk != "x" else K, ms=5, label=lab)
    axs[0].axvline(0, color=G, lw=0.8)
    axs[0].set_xlabel("Difference from reference (days)")
    axs[0].set_title("(a) Regional means, 1983–2024", loc="left")
    axs[0].legend(loc="upper center", bbox_to_anchor=(0.5, -0.12), ncol=4)
    for k, lab, mk in [("pauses_7", "Dry spells ≥ 7 d (per season)", "D"), ("faux_departs", "False starts (per year)", "v")]:
        axs[1].plot(d[k], y, mk, color=K, mfc="white", ms=5, label=lab)
    axs[1].set_xlabel("Value")
    axs[1].set_title("(b) Dry spells and false starts", loc="left")
    axs[1].legend(loc="upper center", bbox_to_anchor=(0.5, -0.12), ncol=1)
    for k, lab, mk, off in [("demarrage", "Onset (d per decade)", "o", -0.22), ("fin", "End (d per decade)", "s", 0.0),
                            ("pluie_saison", "Seasonal rainfall (10 mm per decade)", "^", 0.22)]:
        s = d[f"sen_{k}"] / (10 if k == "pluie_saison" else 1)
        sig = (d[f"p_{k}"] < 0.05).values
        axs[2].scatter(s[~sig], (y + off)[~sig], marker=mk, facecolor="white", edgecolor=K, s=28, zorder=3, label=lab)
        axs[2].scatter(s[sig], (y + off)[sig], marker=mk, facecolor=K, edgecolor=K, s=28, zorder=3)
    axs[2].axvline(0, color=G, lw=0.8)
    axs[2].set_xlabel("Sen slope of the regional series")
    axs[2].set_title("(c) Regional trends (filled: p < 0.05)", loc="left")
    axs[2].legend(loc="upper center", bbox_to_anchor=(0.5, -0.12), ncol=1)
    axs[0].set_yticks(y)
    axs[0].set_yticklabels([NOMS.get(s, s) for s in d.scenario])
    for ax in axs:
        ax.axhspan(y[0] - 0.5, y[0] + 0.5, color="0.9", zorder=0)
    fig.tight_layout()
    save(fig, "fig6_sensitivity")


# ---------------------------------------------------------------- Fig. 7 regional series and trends
def fig7(zc, zt):
    items = [("pluie_annuelle", "(a) Annual rainfall (mm)", "mm"), ("pluie_saison", "(b) Seasonal rainfall (mm)", "mm"),
             ("fin", "(c) End of season", "d"), ("demarrage", "(d) Onset", "d"),
             ("longueur", "(e) Season length (days)", "d"), ("pauses_7", "(f) Dry spells ≥ 7 days per season", "")]
    fig, axs = plt.subplots(3, 2, figsize=(10, 8.4), sharex=True)
    for ax, (k, t, u) in zip(axs.flat, items):
        for z, lab, st, c in ((zc, "CHIRPS", "-o", K), (zt, "TAMSAT", "--s", G)):
            ax.plot(YRS, z.loc[YRS, k], st, color=c, ms=2.2, lw=0.9, mfc="white" if c == G else c)
            r = sen_line(ax, YRS, z.loc[YRS, k].values, color=c, ls=":" if c == K else (0, (6, 2)))
            ax.plot([], [], st, color=c, ms=2.5, mfc="white" if c == G else c,
                    label=f"{lab}: {r['sen']:+.{1 if u else 2}f}{(' ' + u) if u else ''} per decade (p = {r['p_hr']:.3f})")
        if k in ("fin", "demarrage"):
            ax.set_yticks(ax.get_yticks())
            ax.set_yticklabels([date_label(x) for x in ax.get_yticks()])
        ax.set_title(t, loc="left")
        ax.legend(loc="upper right" if k == "pauses_7" else "upper left")
        if k == "pauses_7":
            ax.set_ylim(top=ax.get_ylim()[1] * 1.15)
    fig.tight_layout()
    save(fig, "fig7_trends")


# ---------------------------------------------------------------- Fig. 8 GPCC
def fig8():
    import verifier_gpcc as V
    ds = [V.lire_decennie(a) for a in V.DECENNIES]
    lat, lon = ds[0]["lat"], ds[0]["lon"]
    pr = np.concatenate([d["precip"] for d in ds])
    ng = np.concatenate([d["numgauge"] for d in ds])
    mois = pd.to_datetime(np.concatenate([d["mois"] for d in ds]))
    pts = json.load(open(os.path.join(SCR, "meteoblue_brut", "donnees_semis.json"), encoding="utf-8"))["points"]
    cel = {p: (int(np.argmin(np.abs(lat - d["lat"]))), int(np.argmin(np.abs(lon - d["lon"])))) for p, d in pts.items()}
    g = pd.DataFrame([(p, m.year, float(pr[k, i, j])) for p, (i, j) in cel.items() for k, m in enumerate(mois)],
                     columns=["point", "an", "gpcc"])
    g = g[(g.an >= V.AN0) & (g.an <= V.AN1)].groupby(["an", "point"]).gpcc.sum().groupby("an").mean()

    def an(fic):
        d = pd.read_csv(os.path.join(SCR, fic), sep=";", parse_dates=["date"], usecols=["point", "date", "cellule"])
        d = d[(d.date.dt.year >= V.AN0) & (d.date.dt.year <= V.AN1)]
        return d.groupby([d.date.dt.year.rename("an"), "point"]).cellule.sum().groupby("an").mean()
    s = {"GPCC (gauges only)": g, "CHIRPS": an("chirps_25pts.csv"), "TAMSAT": an("tamsat_25pts.csv")}
    st = json.load(open(os.path.join(AS, "verification_gpcc.json"), encoding="utf-8"))
    per = st["periodes"]
    fig, axs = plt.subplots(1, 2, figsize=(11, 3.6), gridspec_kw={"width_ratios": [2, 1]})
    sty = {"GPCC (gauges only)": ("-^", K, K), "CHIRPS": ("-o", "0.35", "0.35"), "TAMSAT": ("--s", G, "white")}
    key = {"GPCC (gauges only)": "gpcc", "CHIRPS": "chirps", "TAMSAT": "tamsat"}
    for lab, ser in s.items():
        m, c, f = sty[lab]
        a, b = per["1983-2000"][key[lab]], per["2001-2020"][key[lab]]
        axs[0].plot(ser.index, ser.values, m, color=c, mfc=f, ms=3, lw=1,
                    label=f"{lab}: {a['sen_decennie']:+.0f} (p = {a['p']:.3f}) / {b['sen_decennie']:+.0f} (p = {b['p']:.2f}) mm per decade")
    axs[0].axvline(2000.5, color=G, lw=0.8, ls=":")
    axs[0].set_ylabel("Annual rainfall (mm)")
    axs[0].set_title("(a) Annual rainfall, mean of the 25 points; trends 1983–2000 / 2001–2020", loc="left")
    axs[0].legend(loc="upper center", bbox_to_anchor=(0.5, -0.1), ncol=1, fontsize=7)
    yy = [int(y) for y in st["stations"]]
    axs[1].bar(yy, [st["stations"][str(y)]["cadre"] for y in yy], color="0.6", edgecolor=K, lw=0.3, label="7–12.5° N, 10–4.5° W box")
    axs[1].bar(yy, [st["stations"][str(y)]["mailles_points"] for y in yy], color=K, label="Cells of the 25 points")
    axs[1].set_ylabel("Gauges (monthly mean)")
    axs[1].set_title("(b) Gauges used by GPCC", loc="left")
    axs[1].legend(loc="upper right")
    fig.tight_layout()
    save(fig, "fig8_gpcc")


# ---------------------------------------------------------------- Supplementary
def figS1():
    e = json.load(open(os.path.join(AS, "comparaison_eto.json"), encoding="utf-8"))
    fig, axs = plt.subplots(1, 2, figsize=(9, 3.2))
    mo = np.arange(1, 13)
    axs[0].plot(mo, e["mensuel_mm_j"]["power"], "-o", color=K, ms=3, label="NASA POWER (FAO-56)")
    axs[0].plot(mo, e["mensuel_mm_j"]["meteoblue"], "--s", color=G, mfc="white", ms=3, label="Weather-model dataset")
    axs[0].set_xticks(mo, list("JFMAMJJASOND"))
    axs[0].set_ylabel("ETo (mm day⁻¹)")
    axs[0].set_title("(a) Mean annual cycle of ETo, 1984–2024", loc="left")
    axs[0].legend()
    f = e["effet_fin_de_saison"]
    yrs = np.arange(2025 - len(f["power"]["fin_par_an"]), 2025)
    axs[1].plot(yrs, f["power"]["fin_par_an"], "-o", color=K, ms=3, label="ETo POWER")
    axs[1].plot(yrs, f["meteoblue"]["fin_par_an"], "--s", color=G, mfc="white", ms=3, label="ETo weather model")
    axs[1].set_yticks(axs[1].get_yticks())
    axs[1].set_yticklabels([date_label(x) for x in axs[1].get_yticks()])
    axs[1].set_title("(b) End of season with each ETo (CHIRPS rainfall)", loc="left")
    axs[1].legend()
    fig.tight_layout()
    save(fig, "figS1_eto")


def figS2(res, pm):
    adm0 = gpd.read_file(os.path.join(ADM_DIR, "civ_ADM0.geojson"))
    P = res["points"]
    items = [("pluie_annuelle", "(a) Annual rainfall", "mm", 30), ("pluie_saison", "(b) Seasonal rainfall", "mm", 30),
             ("fin", "(c) End of season", "d", 2), ("demarrage", "(d) Onset", "d", 3),
             ("longueur", "(e) Season length", "d", 3), ("pauses_7", "(f) Dry spells ≥ 7 days", "", 0.2)]
    fig, axs = plt.subplots(2, 3, figsize=(10, 6.8))
    for ax, (k, t, u, ref) in zip(axs.flat, items):
        adm0.boundary.plot(ax=ax, color=G, lw=0.8)
        for p, r in pm.iterrows():
            s, pv = P[p][k]["sen_decennie"], P[p][k]["mk_p"]
            mk = "^" if s > 0 else ("v" if s < 0 else "o")
            ax.scatter(float(r.lon), float(r.lat), marker=mk, s=20 + 120 * min(abs(s) / ref, 1.5),
                       facecolor=K if pv < 0.05 else "white", edgecolor=K, lw=0.7, zorder=3)
        ax.set_xlim(-8.1, -5.95)
        ax.set_ylim(8.75, 11.0)
        lon_aspect(ax)
        ax.set_xticks([-8, -7, -6])
        ax.set_yticks([9, 10, 11])
        degree_axes(ax)
        ax.tick_params(labelsize=6.5)
        ax.set_xlabel("")
        ax.set_ylabel("")
        ax.set_title(f"{t} (reference size: {ref} {u} per decade)".replace("  ", " "), loc="left", fontsize=8)
    fig.text(0.5, 0.005, "▲ increase, ▼ decrease, ● zero slope; filled: Mann–Kendall p < 0.05 (no FDR correction); "
             "CHIRPS 1983–2024", ha="center", fontsize=7.5)
    fig.tight_layout(rect=(0, 0.02, 1, 1))
    save(fig, "figS2_point_trends")


def figS3(res):
    m = res["pluie_mensuelle_mm"]
    fig, ax = plt.subplots(figsize=(5.5, 3))
    mo = np.arange(1, 13)
    v = [m[str(i)] for i in mo]
    ax.bar(mo, v, color="0.6", edgecolor=K, lw=0.5)
    for i, x in zip(mo, v):
        ax.text(i, x + 4, f"{x:.0f}", ha="center", fontsize=6.5)
    ax.set_xticks(mo, list("JFMAMJJASOND"))
    ax.set_ylabel("Mean monthly rainfall (mm)")
    ax.set_title("Monthly rainfall, CHIRPS 1983–2024, mean of the 25 points", loc="left")
    fig.tight_layout()
    save(fig, "figS3_regime")


# ---------------------------------------------------------------- Table S1
NOMS_P = {"demarrage": "Onset (d)", "fin": "End (d)", "longueur": "Length (d)", "faux_departs": "False starts",
          "jours_pluie_saison": "Rainy days in season", "pluie_saison": "Seasonal rainfall (mm)",
          "pluie_annuelle": "Annual rainfall (mm)", "contribution": "Contribution (%)", "pauses_7": "Dry spells ≥ 7 d",
          "pauses_10": "Dry spells ≥ 10 d", "pauses_15": "Dry spells ≥ 15 d", "pause_max": "Longest dry spell (d)",
          "intensite": "Intensity (mm per rainy day)"}


def tableS1():
    d = json.load(open(os.path.join(AS, "tendances_robustes.json"), encoding="utf-8"))
    L = ["**Table S1.** Strict trend tests for the thirteen parameters, 1983–2024, CHIRPS and TAMSAT. Sen slope of the "
         "regional series per decade; Mann–Kendall p-value, original (MK) and modified (Hamed–Rao, HR); number of points "
         "with p < 0.05 (MK / HR) and after Benjamini–Hochberg FDR correction (q = 0.10); points with a positive / "
         "negative Sen slope; field-significance p-value with simple and 5-year block permutation (2,000 permutations).",
         "", "| Parameter | Dataset | Sen | p MK | p HR | Points p < 0.05 (MK / HR) | After FDR | + / − | Field p (simple / blocks) |",
         "|---|---|---|---|---|---|---|---|---|"]
    for k, nom in NOMS_P.items():
        for i, src in enumerate(("chirps", "tamsat")):
            v = d[src][k]
            z = v["zone"]
            L.append(f"| {nom if i == 0 else ''} | {src.upper()} | {z['sen']:+.2f} | {z['p']:.3f} | {z['p_hr']:.3f} | "
                     f"{v['n_sig_mk']} / {v['n_sig_hr']} | {len(v['sig_fdr_hr'])} | {v['n_hausse']} / {v['n_baisse']} | "
                     f"{v['p_champ']:.3f} / {v['p_champ_blocs']:.3f} |")
    L += ["", "*Counts of dry spells and false starts are small integers: the Sen slope is zero at most points, "
          "which is why the numbers of positive and negative slopes do not add up to 25.*"]
    open(os.path.join(HERE, "tableS1_strict_tests.md"), "w", encoding="utf-8").write("\n".join(L) + "\n")
    print("written tableS1_strict_tests.md")


def main():
    os.makedirs(OUT, exist_ok=True)
    res, pm = points_meta()
    zc, zt, zm = zone(lire("chirps")), zone(lire("tamsat")), zone(lire("meteoblue"))
    fig1(res, pm)
    fig3(zc, zm)
    fig4(res, pm)
    fig5()
    fig6()
    fig7(zc, zt)
    fig8()
    figS1()
    figS2(res, pm)
    figS3(res)
    tableS1()
    src = os.path.join(AS, "figures", "fig10_fenetres_chirps_tamsat.png")
    if os.path.exists(src):
        shutil.copy(src, os.path.join(OUT, "fig9_sowing_windows.png"))
        print("copied fig9_sowing_windows.png")


if __name__ == "__main__":
    main()

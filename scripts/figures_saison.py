"""Cartes et graphiques des paramètres saisonniers (lit ../analyse_saison/)."""
import datetime as dt
import json
import os

import geopandas as gpd
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
A = os.path.join(HERE, "..", "analyse_saison")
FIG = os.path.join(A, "figures")
ADM = os.path.join(HERE, "..", "..", "marahoue_semis", "donnees_limites", "civ_ADM2.geojson")
R = json.load(open(os.path.join(A, "resume_saison.json"), encoding="utf-8"))
ANNEES = list(range(R["periode"][0], R["periode"][1] + 1))
plt.rcParams.update({"font.size": 9, "axes.spines.top": False, "axes.spines.right": False})

CARTES = [("demarrage", "Démarrage (date moyenne)", "date"), ("fin", "Fin (date moyenne)", "date"),
          ("longueur", "Longueur de saison (j)", ""), ("pluie_saison", "Pluie de la saison (mm)", ""),
          ("jours_pluie_saison", "Jours de pluie en saison", ""), ("faux_departs", "Faux départs (nb/an)", ""),
          ("pauses_7", "Pauses ≥ 7 j (nb/saison)", ""), ("pause_max", "Plus longue pause (j)", ""),
          ("contribution", "Contribution saisonnière (%)", "")]


def jm(j):
    return (dt.date(2001, 1, 1) + dt.timedelta(int(round(j)))).strftime("%d/%m")


def fond(ax, adm, pts):
    adm.boundary.plot(ax=ax, color="#9a9a9a", lw=0.6)
    ax.set_xlim(pts.lon.min() - 0.35, pts.lon.max() + 0.35)
    ax.set_ylim(pts.lat.min() - 0.3, pts.lat.max() + 0.3)
    ax.set_aspect("equal")
    ax.tick_params(labelsize=7)


def main():
    os.makedirs(FIG, exist_ok=True)
    adm = gpd.read_file(ADM)
    P = R["points"]
    pts = pd.DataFrame([{"point": k, "lat": v["lat"], "lon": v["lon"]} for k, v in P.items()])
    reg = adm.cx[pts.lon.min() - 1:pts.lon.max() + 1, pts.lat.min() - 1:pts.lat.max() + 1]
    lab = reg.copy()
    lab["c"] = lab.representative_point()

    # Figure 1 : climatologie spatiale
    fig, axs = plt.subplots(3, 3, figsize=(11, 11))
    for ax, (k, titre, typ) in zip(axs.flat, CARTES):
        v = np.array([P[p][k]["moyenne"] for p in pts.point])
        fond(ax, reg, pts)
        sc = ax.scatter(pts.lon, pts.lat, c=v, s=170, cmap="viridis_r" if k in ("demarrage", "faux_departs", "pauses_7", "pause_max") else "viridis",
                        edgecolor="k", lw=0.5, zorder=3)
        cb = fig.colorbar(sc, ax=ax, shrink=0.75)
        if typ == "date":
            cb.set_ticks(cb.get_ticks()); cb.set_ticklabels([jm(t) for t in cb.get_ticks()])
        ax.set_title(titre, fontsize=10)
    for _, r in lab.iterrows():
        axs.flat[0].annotate(r["shapeName"], (r["c"].x, r["c"].y), fontsize=7, color="#555", ha="center")
    fig.suptitle("Paramètres saisonniers moyens 1983–2024 (pluie CHIRPS, ETo NASA POWER)", fontsize=12)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "fig1_climatologie_spatiale.png"), dpi=200)
    plt.close(fig)

    # Figure 2 : séries de la zone avec pente de Sen
    fig, axs = plt.subplots(3, 3, figsize=(12, 9), sharex=True)
    for ax, (k, titre, typ) in zip(axs.flat, CARTES):
        z = R["zone"][k]
        y = np.array([np.nan if v is None else v for v in z["serie"]], float)
        ax.plot(ANNEES, y, "-o", ms=2.5, lw=1, color="#1f5f8b")
        if "sen_decennie" in z:
            yy = np.array(ANNEES)
            med = np.nanmedian(y)
            ax.plot(yy, med + z["sen_decennie"] / 10 * (yy - np.median(yy)), "--", color="#c0392b", lw=1.2)
            sig = "*" if z["mk_p"] < 0.05 else ""
            ax.text(0.02, 0.93, f"Sen {z['sen_decennie']:+.2f}/déc{sig}  p={z['mk_p']:.2f}", transform=ax.transAxes,
                    fontsize=8, color="#c0392b")
        if typ == "date":
            ax.set_yticks(ax.get_yticks()); ax.set_yticklabels([jm(t) for t in ax.get_yticks()])
        ax.set_title(titre, fontsize=10)
    fig.suptitle("Évolution 1983–2024, moyenne des 25 points (Mann-Kendall, * p < 0,05)", fontsize=12)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "fig2_series_tendances.png"), dpi=200)
    plt.close(fig)

    # Figure 3 : tendances par point
    TT = [("demarrage", "Démarrage (j/déc)"), ("fin", "Fin (j/déc)"), ("longueur", "Longueur (j/déc)"),
          ("pluie_saison", "Pluie saison (mm/déc)"), ("jours_pluie_saison", "Jours de pluie (j/déc)"),
          ("pauses_7", "Pauses ≥ 7 j (nb/déc)")]
    fig, axs = plt.subplots(2, 3, figsize=(12, 8))
    for ax, (k, titre) in zip(axs.flat, TT):
        s = np.array([P[p][k].get("sen_decennie", 0.0) for p in pts.point])
        pv = np.array([P[p][k].get("mk_p", 1.0) for p in pts.point])
        lim = max(abs(s).max(), 1e-6)
        fond(ax, reg, pts)
        sc = ax.scatter(pts.lon, pts.lat, c=s, cmap="RdBu_r" if k in ("demarrage", "pauses_7") else "RdBu",
                        vmin=-lim, vmax=lim, s=np.where(pv < 0.05, 230, 90), edgecolor="k",
                        lw=np.where(pv < 0.05, 1.6, 0.4), zorder=3)
        fig.colorbar(sc, ax=ax, shrink=0.75)
        ax.set_title(f"{titre} — {int((pv < 0.05).sum())}/25 significatifs", fontsize=10)
    fig.suptitle("Pente de Sen par point, 1983–2024 (gros cercles cerclés : p < 0,05 ; bleu = favorable)", fontsize=12)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "fig3_tendances_par_point.png"), dpi=200)
    plt.close(fig)

    # Figure 4 : régime mensuel et contribution
    mois = ["J", "F", "M", "A", "M", "J", "J", "A", "S", "O", "N", "D"]
    pm = [R["pluie_mensuelle_mm"][str(m)] for m in range(1, 13)]
    cm = [R["contribution_mensuelle_pct"][str(m)] for m in range(1, 13)]
    fig, ax = plt.subplots(figsize=(7, 3.8))
    b = ax.bar(mois, pm, color="#2e86c1")
    for r_, c in zip(b, cm):
        ax.text(r_.get_x() + r_.get_width() / 2, r_.get_height() + 3, f"{c:.0f} %", ha="center", fontsize=8)
    d0, d1 = R["zone"]["demarrage"]["moyenne"], R["zone"]["fin"]["moyenne"]
    ax.axvspan(d0 / 30.44 - 0.5, d1 / 30.44 - 0.5, color="#f5b041", alpha=0.18,
               label=f"saison moyenne {jm(d0)} – {jm(d1)} ({R['zone']['contribution']['moyenne']:.0f} % de la pluie annuelle)")
    ax.set_ylabel("Pluie mensuelle (mm)")
    ax.set_title("Régime pluviométrique et contribution mensuelle (CHIRPS 1983–2024, 25 points)")
    ax.legend(fontsize=8, loc="upper left", frameon=False)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "fig4_regime_contribution.png"), dpi=200)
    plt.close(fig)

    # Figure 5 : meteoblue brut vs CHIRPS
    mb = pd.read_csv(os.path.join(A, "parametres_annuels_meteoblue.csv"), sep=";", decimal=",", encoding="utf-8-sig")
    ch = pd.read_csv(os.path.join(A, "parametres_annuels_chirps.csv"), sep=";", decimal=",", encoding="utf-8-sig")
    fig, axs = plt.subplots(1, 3, figsize=(13, 3.8))
    for ax, (k, t) in zip(axs, [("pluie_annuelle", "Pluie annuelle (mm)"), ("jours_pluie_saison", "Jours de pluie en saison"),
                                ("pauses_7", "Pauses ≥ 7 j par saison")]):
        ax.plot(ANNEES, ch.groupby("annee")[k].mean(), "-o", ms=2.5, label="CHIRPS")
        ax.plot(ANNEES, mb.groupby("annee")[k].mean(), "-s", ms=2.5, label="meteoblue (brut)")
        ax.set_title(t, fontsize=10)
    axs[0].legend(frameon=False, fontsize=8)
    fig.suptitle("Pluie journalière meteoblue comparée à CHIRPS, moyenne des 25 points", fontsize=11)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "fig5_meteoblue_vs_chirps.png"), dpi=200)
    plt.close(fig)
    print("figures écrites dans", FIG)


if __name__ == "__main__":
    main()

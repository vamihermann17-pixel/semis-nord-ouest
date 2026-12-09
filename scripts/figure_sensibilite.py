"""Figure de synthèse de l'analyse de sensibilité (lit ../analyse_saison/sensibilite.csv)."""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
A = os.path.join(HERE, "..", "analyse_saison")
d = pd.read_csv(os.path.join(A, "sensibilite.csv"), sep=";", decimal=",", encoding="utf-8-sig")
ref = d.iloc[0]
y = np.arange(len(d))[::-1]
plt.rcParams.update({"font.size": 8.5, "axes.spines.top": False, "axes.spines.right": False})
fig, axs = plt.subplots(1, 3, figsize=(14, 6), sharey=True, gridspec_kw={"width_ratios": [1.3, 1, 1.3]})
for k, lab, c in [("demarrage", "Démarrage (j)", "#1f77b4"), ("fin", "Fin (j)", "#2ca02c"),
                  ("longueur", "Longueur (j)", "#d62728"), ("jours_pluie_saison", "Jours de pluie", "#9467bd")]:
    axs[0].plot(d[k] - ref[k], y, "o", color=c, label=lab, ms=5)
axs[0].axvline(0, color="k", lw=0.8)
axs[0].set_xlabel("Écart à la référence (jours)")
axs[0].set_title("a) Moyennes 1983–2024")
axs[0].legend(frameon=False, fontsize=8)
for k, lab, c in [("pauses_7", "Pauses ≥ 7 j (nb)", "#8c564b"), ("faux_departs", "Faux départs (nb/an)", "#e377c2")]:
    axs[1].plot(d[k], y, "o", color=c, label=lab, ms=5)
axs[1].set_title("b) Pauses et faux départs (valeurs)")
axs[1].legend(frameon=False, fontsize=8)
for k, lab, c, off in [("demarrage", "Démarrage (j/déc)", "#1f77b4", -0.2), ("fin", "Fin (j/déc)", "#2ca02c", 0.0),
                       ("pluie_saison", "Pluie saison (mm/déc ÷ 10)", "#ff7f0e", 0.2)]:
    s = d[f"sen_{k}"] / (10 if k == "pluie_saison" else 1)
    sig = d[f"p_{k}"] < 0.05
    axs[2].scatter(s, y + off, color=c, s=np.where(sig, 70, 25), edgecolor=np.where(sig, "k", c), label=lab, zorder=3)
axs[2].axvline(0, color="k", lw=0.8)
axs[2].set_title("c) Tendances de la zone (gros points : p < 0,05)")
axs[2].legend(frameon=False, fontsize=8)
axs[0].set_yticks(y)
axs[0].set_yticklabels(d.scenario)
for ax in axs:
    ax.axhspan(y[0] - 0.5, y[0] + 0.5, color="#f5b041", alpha=0.2)
fig.suptitle("Sensibilité des paramètres saisonniers aux choix de définition (moyenne des 25 points, CHIRPS 1983–2024)", fontsize=11)
fig.tight_layout()
fig.savefig(os.path.join(A, "figures", "fig6_sensibilite.png"), dpi=200)
print("ok")

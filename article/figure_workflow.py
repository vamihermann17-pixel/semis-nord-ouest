"""Figure 2 du manuscrit : schéma du déroulement (lisible en noir et blanc)."""
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch  # noqa: E402

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "figures")
os.makedirs(OUT, exist_ok=True)

fig, ax = plt.subplots(figsize=(10, 7.2))
ax.set_xlim(0, 100)
ax.set_ylim(0, 72)
ax.axis("off")


def box(x, y, w, h, title, body, fill="white", lw=1.0, ls="-"):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.4,rounding_size=1.2",
                                fc=fill, ec="black", lw=lw, ls=ls))
    ax.text(x + w / 2, y + h - 1.6, title, ha="center", va="top", fontsize=9, weight="bold")
    ax.text(x + w / 2, y + h - 4.6, body, ha="center", va="top", fontsize=7.6, linespacing=1.35)


def arrow(x0, y0, x1, y1):
    ax.add_patch(FancyArrowPatch((x0, y0), (x1, y1), arrowstyle="-|>", mutation_scale=11, lw=1.0, color="black"))


# données
box(1, 56, 22, 14, "Rainfall (daily)", "CHIRPS v2.0 0.25° (reference)\nTAMSAT v3.1 0.25°\nWeather model [meteoblue]\n1983–2024", fill="#eeeeee")
box(26, 56, 22, 14, "Rainfall (monthly)", "GPCC Full Data v2022 0.5°\ngauges only, 1983–2020\n+ number of gauges", fill="#eeeeee")
box(51, 56, 22, 14, "Evapotranspiration", "FAO-56 Penman–Monteith\nfrom NASA POWER\n(weather-model ETo\nfor comparison)", fill="#eeeeee")
box(76, 56, 22, 14, "Soil", "SoilGrids 2.0, 0–100 cm\nSaxton & Rawls (2006)\nAWC 118–131 mm", fill="#eeeeee")

# paramètres
box(20, 40, 60, 11, "13 seasonal parameters × 25 points × 42 years",
    "onset (Sivakumar) · end (water balance) · length · false starts · rainy days · seasonal and annual rainfall\n"
    "contribution · dry spells ≥ 7, 10, 15 days · longest dry spell · intensity · Mann–Kendall, Sen, Pettitt")
for x in (12, 37, 62, 87):
    arrow(x, 55.6, 50 + (x - 50) * 0.45, 51.4)

# contrôles
ctr = [("1. Dataset", "weather model vs CHIRPS\n(+ LOCI/QM correction)\nTAMSAT · GPCC gauged\nperiod · ETo source"),
       ("2. Definitions", "15 one-at-a-time\nvariants: thresholds,\ndry spell, search start,\nAWC, ETo, extraction"),
       ("3. Strict trend tests", "modified Mann–Kendall\n(Hamed–Rao) · FDR\nfield significance\n(permutations, blocks)"),
       ("4. Start year", "series starting in\n1983, 1986, 1990,\n1995, 2000, 2005")]
for i, (t, b) in enumerate(ctr):
    x = 1 + i * 25
    box(x, 20, 22, 14.5, t, b, ls="--")
    arrow(50, 39.6, x + 11, 34.9)

# classification et produits
box(8, 2, 40, 12.5, "Classification", "climatology: robust / dataset-dependent\ntrends: robust / indicative / unreliable\n(explicit criteria, Section 3.6.5)", lw=1.6)
box(56, 2, 38, 12.5, "Sowing windows and web app", "maize · upland rice · cotton\nsuccess ≥ 80 % and onset reached ≥ 80 %\nCHIRPS, checked with TAMSAT", lw=1.6)
for i in range(4):
    arrow(12 + i * 25, 19.6, 28, 14.9)
arrow(48.4, 8, 55.6, 8)

fig.tight_layout()
for ext in ("png", "pdf"):
    fig.savefig(os.path.join(OUT, f"fig2_workflow.{ext}"), dpi=300)
print("ok")

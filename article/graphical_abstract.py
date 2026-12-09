"""Graphical abstract for IJOC: one image fitting 50 mm x 60 mm, legible at that size, grey only.

Output: article/figures/graphical_abstract.png (600 dpi) and .pdf. Numbers are those of the
Results section.
"""
import os

import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "figures")
MM = 1 / 25.4

plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 5.6})
fig = plt.figure(figsize=(50 * MM, 60 * MM))
ax = fig.add_axes([0, 0, 1, 1])
ax.set_xlim(0, 50)
ax.set_ylim(0, 60)
ax.axis("off")

ax.text(25, 57.3, "Which indicators hold?", ha="center", va="center", fontsize=7, weight="bold")
ax.text(25, 54.0, "2 satellite products · gauges · weather model\n15 definitions · field significance",
        ha="center", va="center", fontsize=4.6, color="0.25", linespacing=1.2)

BLOCS = [
    ("ROBUST", "0.15", "white",
     "Mean onset & end, season length,\nrainfall totals\nTrend: annual rainfall +26 to +35\nmm/decade (recovery, pre-2000)"),
    ("DATASET-DEPENDENT", "0.45", "white",
     "Rainy days (+30 %), dry spells\n(−47 %), intensity: CHIRPS vs TAMSAT"),
    ("INDICATIVE / UNRELIABLE", "0.80", "black",
     "Later end, fewer dry spells: indicative\nOnset trend: sign changes with threshold"),
]
y = 49.6
hauteurs = [14.0, 9.6, 9.6]
for (titre, fond, coul, txt), h in zip(BLOCS, hauteurs):
    ax.add_patch(FancyBboxPatch((1.5, y - h), 47, h, boxstyle="round,pad=0,rounding_size=1.2",
                                fc=fond, ec="black", lw=0.5))
    ax.text(3.2, y - 2.0, titre, ha="left", va="center", fontsize=5.6, weight="bold", color=coul)
    ax.text(3.2, y - 3.9, txt, ha="left", va="top", fontsize=5.0, color=coul, linespacing=1.25)
    y -= h + 1.4

ax.text(25, 8.6, "Sowing windows (maize, rice, cotton)", ha="center", va="center", fontsize=5.6,
        weight="bold")
ax.text(25, 5.2, "regional: from late May · uncertain at 7–9 of 25 points",
        ha="center", va="center", fontsize=5.0)

for ext, dpi in (("png", 600), ("pdf", None)):
    fig.savefig(os.path.join(OUT, f"graphical_abstract.{ext}"), dpi=dpi)
print("written graphical_abstract")

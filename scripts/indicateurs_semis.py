"""
Indicateurs agro-climatiques de semis, nord-ouest de la Côte d'Ivoire (Bagoué,
Kabadougou, Folon), 25 points meteoblue, données historiques journalières 1940–2024.

Entrée : Historique_journalier_25pts.csv (dossier HISTORIQUE_25_POINTS_COMPLETS),
         colonnes STATIONS;LAT;LONG;ANNEES;MOIS;JOURS;TEMP;RAIN;HR;RS;V_VENT;ETO.

Définitions (mêmes critères que l'application semis Marahoué, paramètres en tête) :
  Démarrage (Sivakumar 1988) : premier jour à partir du 1er mars où la pluie cumulée
      sur 3 jours atteint 20 mm, sans séquence sèche (pluie < 1 mm) de plus de 7 jours
      dans les 30 jours suivants.
  Faux départ : pluie de démarrage (>= 20 mm en 3 j) avant le vrai démarrage, suivie
      d'une séquence sèche de plus de 7 jours dans les 30 jours.
  Fin de saison (bilan hydrique) : réserve utile RU = 100 mm,
      S(t) = min(RU, max(0, S(t-1) + P - ETo)) ; fin = premier jour après le
      1er septembre où S retombe à 0.
  Longueur de saison = fin - démarrage.
  Plus longue séquence sèche dans les 50 jours après le démarrage.

Réussite d'un semis à la date d (culture de cycle C jours, floraison à d + F) :
  1. levée     : pas de séquence sèche > 7 j dans les 30 j suivant le semis ;
  2. floraison : pas de séquence sèche > 7 j entre floraison - 14 j et floraison + 7 j ;
  3. cycle     : la maturité (d + C) arrive avant la fin de saison (bilan hydrique).
Probabilité de réussite = part des années réussies, sur 1940–2024 et sur la normale
1991–2020. Fenêtre conseillée = dates où la probabilité >= SEUIL_FENETRE.

Tendances : Mann-Kendall (avec correction des ex aequo), pente de Sen (par décennie),
test de rupture de Pettitt ; comparaison des normales 1961–1990 et 1991–2020.

Sortie : meteoblue_brut/donnees_semis.json et indicateurs_annuels.csv. Première analyse avec la
pluie meteoblue brute, abandonnée (voir VALIDATION.md) ; le JSON sert de liste des points.
"""
import datetime as dt
import json
import math
import os
import sys

import numpy as np
import pandas as pd
from scipy import stats

for _s in (sys.stdout, sys.stderr):
    try:
        _s.reconfigure(encoding="utf-8", errors="replace")
    except (AttributeError, ValueError):
        pass

HERE = os.path.dirname(os.path.abspath(__file__))
DOCS = os.path.join(HERE, "meteoblue_brut")  # première analyse (pluie meteoblue brute), non publiée
SOURCE = os.environ.get(
    "SOURCE_HISTORIQUE",
    r"C:/Users/HP/Desktop/meteoblue Decembre 2026/GLOBAL_JOURNALIERE_MENSUELLE_ANNUELLE/"
    r"GLOBAL_JOURNALIERE_MENSUELLE_ANNUELLE/HISTORIQUE/HISTORIQUE_25_POINTS_COMPLETS/"
    r"Historique_journalier_25pts.csv")

WET = 1.0            # mm : jour pluvieux
DRY_MAX = 7          # j : séquence sèche tolérée
PLUIE_DEM = 20.0     # mm en 3 jours
DEB_RECHERCHE = (3, 1)
RU = 100.0           # mm : réserve utile du sol
DEB_FIN = (9, 1)
SEUIL_FENETRE = 0.80
SEMIS = ((4, 1), (7, 31))   # dates de semis testées
CULTURES = {          # cycle (j), floraison (j après semis)
    "mais": {"nom": "Maïs (100 j)", "cycle": 100, "floraison": 55},
    "riz": {"nom": "Riz pluvial (110 j)", "cycle": 110, "floraison": 75},
    "coton": {"nom": "Coton (150 j)", "cycle": 150, "floraison": 70},
}
NORMALE = (1991, 2020)
ANCIENNE = (1961, 1990)

REGIONS = {  # région administrative (geoBoundaries ADM2) de chaque point
    "P1": "Bagoué", "P2": "Bagoué", "P3": "Kabadougou", "P4": "Folon", "P5": "Kabadougou",
    "P6": "Folon", "P7": "Folon", "P8": "Mali (frontière)", "P9": "Mali (frontière)",
    "P10": "Bagoué", "P11": "Folon", "P12": "Bagoué", "P25": "Bagoué", "P26": "Poro",
    "P27": "Folon", "P28": "Kabadougou", "P29": "Kabadougou", "P30": "Worodougou",
    "P31": "Kabadougou", "P32": "Folon", "P33": "Kabadougou", "P34": "Bagoué",
    "P35": "Bagoué", "P36": "Bagoué", "P37": "Kabadougou",
}


def runs_dry(x):
    """Longueur de la séquence sèche (pluie < WET) se terminant à chaque jour."""
    out = np.zeros(len(x), dtype=int)
    c = 0
    for i, v in enumerate(x):
        c = c + 1 if v < WET else 0
        out[i] = c
    return out


def max_dry(x):
    m = c = 0
    for v in x:
        c = c + 1 if v < WET else 0
        m = max(m, c)
    return m


def doy(y, md):
    return (dt.date(y, *md) - dt.date(y, 1, 1)).days


def annee(p, et, y):
    """Indicateurs d'une année (p, et : pluie et ETo de l'année y, puis 60 j de l'année suivante)."""
    n = 366 if y % 4 == 0 else 365
    i0 = doy(y, DEB_RECHERCHE)
    c3 = np.convolve(p, np.ones(3), "valid")  # c3[t] = p[t] + p[t+1] + p[t+2]
    onset = None
    faux = 0
    t = i0
    while t < doy(y, (8, 31)):
        if c3[t] >= PLUIE_DEM:
            if max_dry(p[t + 3:t + 33]) <= DRY_MAX:
                onset = t
                break
            faux += 1
            # sauter jusqu'à la fin de la séquence sèche qui a fait échouer ce départ
            r = runs_dry(p[t + 3:t + 33])
            t = t + 3 + int(np.argmax(r > DRY_MAX)) + 1
            continue
        t += 1
    # bilan hydrique
    s = 0.0
    fin = None
    i_sep = doy(y, DEB_FIN)
    for k in range(len(p)):
        s = min(RU, max(0.0, s + p[k] - et[k]))
        if k >= i_sep and s <= 0.0:
            fin = k
            break
    if fin is None:
        fin = len(p) - 1
    d = {
        "pluie_annuelle": float(p[:n].sum()),
        "jours_pluie": int((p[:n] >= WET).sum()),
        "demarrage": onset,
        "fin": fin,
        "longueur": (fin - onset) if onset is not None else None,
        "faux_departs": faux,
        "seq_seche_50j": max_dry(p[onset:onset + 50]) if onset is not None else None,
        "pluie_saison": float(p[onset:fin + 1].sum()) if onset is not None else None,
        "eto_annuelle": float(et[:n].sum()),
    }
    return d


def reussite(p, fin, d, cult):
    c, f = cult["cycle"], cult["floraison"]
    if max_dry(p[d:d + 30]) > DRY_MAX:
        return 0
    fl = d + f
    if max_dry(p[fl - 14:fl + 8]) > DRY_MAX:
        return 0
    return int(d + c <= fin)


def mann_kendall(x):
    x = np.asarray([v for v in x if v is not None and not (isinstance(v, float) and math.isnan(v))], float)
    n = len(x)
    if n < 10:
        return None
    s = 0
    for k in range(n - 1):
        s += np.sign(x[k + 1:] - x[k]).sum()
    _, cnt = np.unique(x, return_counts=True)
    var = (n * (n - 1) * (2 * n + 5) - (cnt * (cnt - 1) * (2 * cnt + 5)).sum()) / 18.0
    z = (s - np.sign(s)) / math.sqrt(var) if s != 0 else 0.0
    pval = 2 * (1 - stats.norm.cdf(abs(z)))
    return float(z), float(pval)


def sen(years, x):
    pairs = [(a, b) for a, b in zip(years, x) if b is not None]
    yy = np.array([a for a, _ in pairs], float)
    xx = np.array([b for _, b in pairs], float)
    res = stats.theilslopes(xx, yy)
    return float(res[0]) * 10.0  # par décennie


def pettitt(years, x):
    pairs = [(a, b) for a, b in zip(years, x) if b is not None]
    yy = [a for a, _ in pairs]
    xx = np.array([b for _, b in pairs], float)
    n = len(xx)
    r = stats.rankdata(xx)
    u = np.array([2 * r[:k + 1].sum() - (k + 1) * (n + 1) for k in range(n - 1)])
    k = int(np.argmax(np.abs(u)))
    kmax = abs(u[k])
    pval = min(1.0, 2 * math.exp(-6 * kmax ** 2 / (n ** 3 + n ** 2)))
    return int(yy[k + 1]), float(pval)  # première année de la nouvelle période


def r(v, nd=1):
    return None if v is None else round(float(v), nd)


def main():
    print("Lecture :", SOURCE)
    df = pd.read_csv(SOURCE, sep=";", decimal=",", encoding="utf-8-sig")
    df["date"] = pd.to_datetime(dict(year=df.ANNEES, month=df.MOIS, day=df.JOURS))
    pts = list(dict.fromkeys(df.STATIONS))
    years = list(range(int(df.ANNEES.min()), int(df.ANNEES.max()) + 1))
    s0, s1 = SEMIS
    sem_doys = list(range(doy(2001, s0), doy(2001, s1) + 1))  # année non bissextile de référence
    sem_lab = [(dt.date(2001, 1, 1) + dt.timedelta(k)).strftime("%d/%m") for k in sem_doys]
    ind_noms = ["pluie_annuelle", "pluie_saison", "jours_pluie", "demarrage", "fin", "longueur",
                "faux_departs", "seq_seche_50j", "eto_annuelle", "temp_moy"]
    sortie = {"meta": {
        "source": "meteoblue, historique journalier 1940–2024 (25 points complets)",
        "annees": years, "dates_semis": sem_lab, "seuil_fenetre": SEUIL_FENETRE,
        "normale": NORMALE, "ancienne_normale": ANCIENNE,
        "cultures": {k: v["nom"] for k, v in CULTURES.items()},
        "parametres": {"pluie_jour_mm": WET, "seq_seche_max_j": DRY_MAX, "pluie_demarrage_mm_3j": PLUIE_DEM,
                       "recherche_demarrage": "01/03", "reserve_utile_mm": RU, "recherche_fin": "01/09"},
        "genere_le": dt.date.today().isoformat()}, "points": {}}
    lignes = []
    tout = {k: [] for k in ind_noms}
    proba_all = {c: [] for c in CULTURES}
    for pt in pts:
        g = df[df.STATIONS == pt].sort_values("date")
        P = g.RAIN.to_numpy(float)
        E = g.ETO.to_numpy(float)
        T = g.TEMP.to_numpy(float)
        Y = g.ANNEES.to_numpy(int)
        serie = {k: [] for k in ind_noms}
        succ = {c: np.full((len(years), len(sem_doys)), np.nan) for c in CULTURES}
        for iy, y in enumerate(years):
            idx = np.where(Y == y)[0]
            a, b = idx[0], idx[-1] + 1
            ext = min(b + 60, len(P))  # 60 j de l'année suivante pour la fin de saison
            p, e = P[a:ext], E[a:ext]
            d = annee(p, e, y)
            d["temp_moy"] = float(T[a:b].mean())
            for k in ind_noms:
                serie[k].append(d[k])
            lignes.append({"point": pt, "annee": y, **d})
            bis = 1 if (y % 4 == 0 and y % 100 != 0) or y % 400 == 0 else 0
            for c, cult in CULTURES.items():
                for j, sd in enumerate(sem_doys):
                    dd = sd + bis
                    if dd + cult["cycle"] + 8 > len(p):
                        continue
                    succ[c][iy, j] = reussite(p, d["fin"], dd, cult)
        yarr = np.array(years)
        mN = (yarr >= NORMALE[0]) & (yarr <= NORMALE[1])
        proba = {}
        for c in CULTURES:
            pa = np.nanmean(succ[c], axis=0)
            pn = np.nanmean(succ[c][mN], axis=0)
            proba_all[c].append(pn)
            fen = [sem_lab[j] for j in range(len(sem_doys)) if pn[j] >= SEUIL_FENETRE]
            proba[c] = {"tout": [r(v, 3) for v in pa], "normale": [r(v, 3) for v in pn],
                        "fenetre_normale": [fen[0], fen[-1]] if fen else None,
                        "proba_max_normale": r(pn.max(), 3),
                        "meilleure_date": sem_lab[int(np.nanargmax(pn))]}
        tend = {}
        for k in ind_noms:
            x = serie[k]
            mk = mann_kendall(x)
            if mk is None:
                continue
            py, pp = pettitt(years, x)
            mo = lambda lo, hi: np.nanmean([v for yy, v in zip(years, x) if lo <= yy <= hi and v is not None])
            tend[k] = {"z": r(mk[0], 2), "p": r(mk[1], 4), "sen_decennie": r(sen(years, x), 2),
                       "rupture": py, "p_rupture": r(pp, 4),
                       "moy_1961_1990": r(mo(*ANCIENNE), 1), "moy_1991_2020": r(mo(*NORMALE), 1)}
            tout[k].append(x)
        sortie["points"][pt] = {
            "lat": float(g.LAT.iloc[0]), "lon": float(g.LONG.iloc[0]), "region": REGIONS.get(pt, ""),
            "series": {k: [r(v, 1) for v in serie[k]] for k in ind_noms},
            "proba": proba, "tendances": tend}
        print(pt, "démarrage médian (normale):",
              np.nanmedian([v for yy, v in zip(years, serie["demarrage"]) if NORMALE[0] <= yy <= NORMALE[1] and v is not None]),
              "| fenêtres maïs:", proba["mais"]["fenetre_normale"], "riz:", proba["riz"]["fenetre_normale"],
              "coton:", proba["coton"]["fenetre_normale"])
    # zone entière : moyenne des points
    serie_z = {k: [r(np.nanmean([s[i] if s[i] is not None else np.nan for s in tout[k]]), 1) for i in range(len(years))]
               for k in ind_noms}
    tend_z, proba_z = {}, {}
    for k in ind_noms:
        x = serie_z[k]
        mk = mann_kendall(x)
        py, pp = pettitt(years, x)
        mo = lambda lo, hi: np.nanmean([v for yy, v in zip(years, x) if lo <= yy <= hi])
        tend_z[k] = {"z": r(mk[0], 2), "p": r(mk[1], 4), "sen_decennie": r(sen(years, x), 2),
                     "rupture": py, "p_rupture": r(pp, 4),
                     "moy_1961_1990": r(mo(*ANCIENNE), 1), "moy_1991_2020": r(mo(*NORMALE), 1)}
    for c in CULTURES:
        pn = np.nanmean(np.vstack(proba_all[c]), axis=0)
        fen = [sem_lab[j] for j in range(len(sem_doys)) if pn[j] >= SEUIL_FENETRE]
        proba_z[c] = {"normale": [r(v, 3) for v in pn], "fenetre_normale": [fen[0], fen[-1]] if fen else None,
                      "proba_max_normale": r(pn.max(), 3), "meilleure_date": sem_lab[int(np.nanargmax(pn))]}
    sortie["zone"] = {"series": serie_z, "tendances": tend_z, "proba": proba_z}
    os.makedirs(DOCS, exist_ok=True)
    with open(os.path.join(DOCS, "donnees_semis.json"), "w", encoding="utf-8") as h:
        json.dump(sortie, h, ensure_ascii=False, separators=(",", ":"))
    pd.DataFrame(lignes).to_csv(os.path.join(DOCS, "indicateurs_annuels.csv"), sep=";", decimal=",",
                                index=False, encoding="utf-8-sig")
    print("\nZONE — tendances (Sen/décennie, p Mann-Kendall, rupture Pettitt) :")
    for k, t in tend_z.items():
        print(f"  {k:15} {t['moy_1961_1990']:>8} -> {t['moy_1991_2020']:>8} | Sen {t['sen_decennie']:>7}/déc p={t['p']:.4f} | rupture {t['rupture']} p={t['p_rupture']:.4f}")
    for c, v in proba_z.items():
        print(f"  {c:6} fenêtre (P>={SEUIL_FENETRE}) {v['fenetre_normale']} max {v['proba_max_normale']} le {v['meilleure_date']}")


if __name__ == "__main__":
    main()

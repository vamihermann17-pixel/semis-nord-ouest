"""
Prépare les données de la page web (docs/donnees_app.json).

Configuration recommandée (analyse de sensibilité) : pluie CHIRPS v2 (cellule 0,25°,
1983–2024), ETo FAO-56 NASA POWER, RU SoilGrids par point (sol_25pts.json), démarrage de
Sivakumar (X mm en 3 j, pas de séquence sèche > 7 j dans les 30 j, recherche dès le 01/03),
fin par bilan hydrique (dès le 01/09), jour de pluie >= 1 mm.

Profils de démarrage proposés à l'utilisateur : X = 15 (précoce), 20 (standard),
25 (prudent), 30 mm (très prudent).

Réussite d'un semis à la date d (culture de cycle C, floraison à d + F) :
  levée      pas de séquence sèche > 7 j dans les 30 j suivant le semis ;
  floraison  pas de séquence sèche > 7 j entre floraison − 14 j et floraison + 7 j ;
  cycle      maturité (d + C) avant la fin de saison (bilan hydrique).
Probabilités lissées par moyenne mobile centrée sur 15 j.
Fenêtre conseillée = plus longue période continue où la réussite >= 80 % ET où la saison
a démarré (selon le profil) dans au moins 80 % des années.
"""
import datetime as dt
import json
import os
import sys

import geopandas as gpd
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
DOCS = os.path.join(HERE, "..", "docs")
ADM = os.path.join(HERE, "..", "..", "marahoue_semis", "donnees_limites", "civ_ADM2.geojson")
PROFILS = {"precoce": 15.0, "standard": 20.0, "prudent": 25.0, "tres_prudent": 30.0}
CULTURES = {"mais": {"nom": "Maïs (100 j)", "cycle": 100, "floraison": 55},
            "riz": {"nom": "Riz pluvial (110 j)", "cycle": 110, "floraison": 75},
            "coton": {"nom": "Coton (150 j)", "cycle": 150, "floraison": 70}}
SEMIS = ((4, 1), (8, 31))
SEUIL = 0.80
LISSAGE = 15  # j : moyenne mobile centrée des probabilités de réussite
PARAMS = list(A.PARAMS)


def r(v, nd=1):
    return None if v is None or (isinstance(v, float) and np.isnan(v)) else round(float(v), nd)


def lisser(x, w=LISSAGE):
    """Moyenne mobile centrée (fenêtre raccourcie aux bords)."""
    h = w // 2
    return np.array([np.nanmean(x[max(0, i - h):i + h + 1]) for i in range(len(x))])


def reussite(p, fin, d, cult):
    if A.max_sec(p[d:d + 30]) > A.DRY_MAX:
        return 0
    fl = d + cult["floraison"]
    if A.max_sec(p[fl - 14:fl + 8]) > A.DRY_MAX:
        return 0
    return int(d + cult["cycle"] <= fin)


def stats(x, est_date):
    v = np.array([np.nan if a is None else a for a in x], float)
    yy = np.array(A.ANNEES)
    lst = [None if np.isnan(a) else float(a) for a in v]
    d = {"moy": r(np.nanmean(v), 2), "q1": r(np.nanpercentile(v, 25), 2), "med": r(np.nanmedian(v), 2),
         "q3": r(np.nanpercentile(v, 75), 2), "et": r(np.nanstd(v, ddof=1), 2),
         "p1": r(np.nanmean(v[yy <= 2003]), 2), "p2": r(np.nanmean(v[yy >= 2004]), 2)}
    mk = ind.mann_kendall(lst)
    if mk and np.nanstd(v) > 0:
        d["sen"] = r(ind.sen(A.ANNEES, lst), 2)
        d["p"] = r(mk[1], 3)
        d["rupture"], pr = ind.pettitt(A.ANNEES, lst)
        d["p_rupture"] = r(pr, 3)
    return d


def contours(pts):
    adm = gpd.read_file(ADM)
    box = adm.cx[pts.lon.min() - 0.6:pts.lon.max() + 0.6, pts.lat.min() - 0.6:pts.lat.max() + 0.6]
    out = []
    for _, row in box.iterrows():
        g = row.geometry.simplify(0.01)
        polys = [g] if g.geom_type == "Polygon" else list(g.geoms)
        out.append({"nom": row["shapeName"],
                    "anneaux": [[[round(x, 3), round(y, 3)] for x, y in p.exterior.coords] for p in polys],
                    "centre": [round(row.geometry.representative_point().x, 3),
                               round(row.geometry.representative_point().y, 3)]})
    return out


def main():
    mb = A.eto_journaliere()
    ch = pd.read_csv(os.path.join(HERE, "chirps_25pts.csv"), sep=";", parse_dates=["date"],
                     usecols=["point", "date", "cellule"])
    mb = mb[mb.date >= "1983-01-01"].merge(ch, on=["point", "date"], how="left")
    mb["cellule"] = mb.cellule.fillna(0.0)
    meta_pts = json.load(open(os.path.join(HERE, "meteoblue_brut", "donnees_semis.json"), encoding="utf-8"))["points"]
    s0, s1 = SEMIS
    sem = list(range(A.doy(2001, s0), A.doy(2001, s1) + 1))
    lab = [(dt.date(2001, 1, 1) + dt.timedelta(k)).strftime("%d/%m") for k in sem]
    out = {"meta": {
        "titre": "Saison des pluies et dates de semis — nord-ouest de la Côte d'Ivoire",
        "periode": [A.ANNEES[0], A.ANNEES[-1]], "annees": A.ANNEES, "dates_semis": lab, "doy_semis": sem,
        "seuil_fenetre": SEUIL, "profils": PROFILS,
        "cultures": {k: v["nom"] for k, v in CULTURES.items()},
        "parametres": {k: {"nom": v[0], "unite": v[1]} for k, v in A.PARAMS.items()},
        "sources": {"pluie": "CHIRPS v2.0 (UCSB-CHC), régrillé 0,25° par TAMSAT, cellule du point",
                    "eto": "FAO-56 Penman-Monteith, NASA POWER (1983 : climatologie 1984–2024)", "sol": "SoilGrids 2.0 (ISRIC), Saxton & Rawls (2006), 0–100 cm",
                    "limites": "geoBoundaries ADM2"},
        "genere_le": dt.date.today().isoformat()}, "points": {}}
    zone_acc = {"params": {k: [] for k in PARAMS}, "onset": {p: [] for p in PROFILS},
                "faux": {p: [] for p in PROFILS}, "proba": {c: [] for c in CULTURES},
                "demarree": {p: [] for p in PROFILS}, "mens": []}
    for pt, g in mb.groupby("point"):
        g = g.sort_values("date").reset_index(drop=True)
        P, E = g.cellule.to_numpy(float), g.ETO.to_numpy(float)
        yrs = g.date.dt.year.to_numpy()
        ru = A.SOL[pt]["ru_mm"]
        series = {k: [] for k in PARAMS}
        onset = {p: [] for p in PROFILS}
        faux = {p: [] for p in PROFILS}
        succ = {c: np.full((len(A.ANNEES), len(sem)), np.nan) for c in CULTURES}
        for iy, y in enumerate(A.ANNEES):
            idx = np.where(yrs == y)[0]
            a, b = idx[0], idx[-1] + 1
            ext = min(b + 60, len(P))
            p, e = P[a:ext], E[a:ext]
            for prof, x in PROFILS.items():
                A.PLUIE_DEM = x
                rr = A.saison(p, e, y, b - a, ru)
                onset[prof].append(rr["demarrage"])
                faux[prof].append(rr["faux_departs"])
                if prof == "standard":
                    for k in PARAMS:
                        series[k].append(rr[k])
                    fin = rr["fin"]
            A.PLUIE_DEM = 20.0
            bis = 1 if y % 4 == 0 else 0
            for c, cult in CULTURES.items():
                for j, sd in enumerate(sem):
                    dd = sd + bis
                    if dd + cult["cycle"] + 8 <= len(p):
                        succ[c][iy, j] = reussite(p, fin, dd, cult)
        proba = {c: lisser(np.nanmean(succ[c], axis=0)) for c in CULTURES}
        demarree = {}
        for prof in PROFILS:
            o = np.array([np.nan if v is None else v for v in onset[prof]], float)
            # part des années où la saison a démarré au plus tard à la date d (o en jour de l'année réel → ramené)
            o_ref = np.array([v - (1 if (y % 4 == 0 and v >= 59) else 0) if not np.isnan(v) else np.nan
                              for v, y in zip(o, A.ANNEES)])
            demarree[prof] = np.array([np.mean(o_ref <= d) for d in sem])
        gg = g[g.date.dt.year <= 2024]
        mens = (gg.groupby(gg.date.dt.month).cellule.sum() / gg.date.dt.year.nunique()).reindex(range(1, 13)).fillna(0)
        st = {k: stats(series[k], A.PARAMS[k][1] == "date") for k in PARAMS}
        out["points"][pt] = {
            "lat": meta_pts[pt]["lat"], "lon": meta_pts[pt]["lon"], "region": meta_pts[pt]["region"], "sol": A.SOL[pt],
            "series": {k: [r(v, 1) for v in series[k]] for k in PARAMS},
            "stats": st,
            "onset": {p: [r(v, 0) for v in onset[p]] for p in PROFILS},
            "faux": {p: faux[p] for p in PROFILS},
            "proba": {c: [r(v, 3) for v in proba[c]] for c in CULTURES},
            "demarree": {p: [r(v, 3) for v in demarree[p]] for p in PROFILS},
            "mensuel": [r(v, 1) for v in mens.values]}
        for k in PARAMS:
            zone_acc["params"][k].append([np.nan if v is None else v for v in series[k]])
        for p in PROFILS:
            zone_acc["onset"][p].append([np.nan if v is None else v for v in onset[p]])
            zone_acc["faux"][p].append(faux[p])
            zone_acc["demarree"][p].append(demarree[p])
        for c in CULTURES:
            zone_acc["proba"][c].append(proba[c])
        zone_acc["mens"].append(mens.values)
        print(pt, "RU", ru, "| fenêtre maïs (standard) :",
              [lab[j] for j in range(len(sem)) if proba["mais"][j] >= SEUIL and demarree["standard"][j] >= SEUIL][:1],
              "→", [lab[j] for j in range(len(sem)) if proba["mais"][j] >= SEUIL][-1:], flush=True)
    zs = {k: list(np.nanmean(np.array(v), axis=0)) for k, v in zone_acc["params"].items()}
    out["zone"] = {
        "series": {k: [r(v, 1) for v in zs[k]] for k in PARAMS},
        "stats": {k: stats([None if np.isnan(v) else v for v in zs[k]], A.PARAMS[k][1] == "date") for k in PARAMS},
        "onset": {p: [r(v, 0) for v in np.nanmean(np.array(v), axis=0)] for p, v in zone_acc["onset"].items()},
        "faux": {p: [r(v, 2) for v in np.mean(np.array(v), axis=0)] for p, v in zone_acc["faux"].items()},
        "proba": {c: [r(v, 3) for v in np.mean(np.array(v), axis=0)] for c, v in zone_acc["proba"].items()},
        "demarree": {p: [r(v, 3) for v in np.mean(np.array(v), axis=0)] for p, v in zone_acc["demarree"].items()},
        "mensuel": [r(v, 1) for v in np.mean(np.array(zone_acc["mens"]), axis=0)],
        "sol": {"ru_mm": r(np.mean([A.SOL[p]["ru_mm"] for p in out["points"]]), 1)}}
    pts = pd.DataFrame([{"lat": v["lat"], "lon": v["lon"]} for v in out["points"].values()])
    out["contours"] = contours(pts)
    # fenêtres recalculées avec TAMSAT (fenetres_tamsat.py, à lancer avant) : [début, fin] en indices
    ft = os.path.join(HERE, "..", "analyse_saison", "fenetres_chirps_tamsat.json")
    if os.path.exists(ft):
        lieux = json.load(open(ft, encoding="utf-8"))["lieux"]
        for lieu, d in lieux.items():
            cible = out["zone"] if lieu == "zone" else out["points"].get(lieu)
            if cible is not None:
                cible["tamsat"] = {k: ([v["tamsat"]["i0"], v["tamsat"]["i1"]] if v["tamsat"]["ok"] else None)
                                   for k, v in d.items()}
        out["meta"]["sources"]["controle_fenetre"] = "TAMSAT v3.1 (même règle que CHIRPS)"
    with open(os.path.join(DOCS, "donnees_app.json"), "w", encoding="utf-8") as h:
        json.dump(out, h, ensure_ascii=False, separators=(",", ":"))
    print("écrit docs/donnees_app.json", os.path.getsize(os.path.join(DOCS, "donnees_app.json")) // 1024, "Ko")


if __name__ == "__main__":
    main()

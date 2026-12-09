"""
Paramètres agro-climatiques saisonniers, nord-ouest de la Côte d'Ivoire, 25 points,
1983–2024. Pluie : CHIRPS v2 (cellule 0,25°) ; ETo : FAO-56 NASA POWER (eto_power.py ;
1983, sans rayonnement POWER, = climatologie journalière 1984–2024 du point).
Comparaison : mêmes paramètres calculés avec la pluie brute meteoblue.

Paramètres par point et par année :
  demarrage     Sivakumar (1988) : 1er jour >= 01/03 avec >= 20 mm en 3 j, sans séquence
                sèche > 7 j dans les 30 j suivants (jour de l'année)
  fin           bilan hydrique, RU de chaque point (SoilGrids 2.0, Saxton & Rawls 2006,
                0–100 cm ; sol_25pts.json), S = min(RU, max(0, S + P - ETo)) ;
                1er jour >= 01/09 où S = 0
  longueur      fin - demarrage (j)
  faux_departs  nombre de pluies de démarrage (>= 20 mm / 3 j) avant le vrai démarrage,
                suivies d'une séquence sèche > 7 j
  jours_pluie_saison   jours >= 1 mm entre démarrage et fin
  pluie_saison  cumul entre démarrage et fin (mm)
  pluie_annuelle cumul du 1er janvier au 31 décembre (mm)
  contribution  100 * pluie_saison / pluie_annuelle (%)
  pauses_7 / pauses_10 / pauses_15   nombre de séquences sèches (< 1 mm) d'au moins 7,
                10, 15 j à l'intérieur de la saison (l'assèchement final, qui touche la
                fin de saison, est exclu)
  pause_max     plus longue séquence sèche à l'intérieur de la saison (j)
  intensite     pluie_saison / jours_pluie_saison (mm/j de pluie)

Statistiques : moyenne, écart-type, CV, quartiles ; Mann-Kendall, pente de Sen (par
décennie), rupture de Pettitt ; comparaison 1983–2003 / 2004–2024.
Sorties : ../analyse_saison/ (CSV, JSON, figures PNG).
"""
import datetime as dt
import json
import os
import sys

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import indicateurs_semis as ind  # noqa: E402  (Mann-Kendall, Sen, Pettitt, constantes)

for _s in (sys.stdout, sys.stderr):
    try:
        _s.reconfigure(encoding="utf-8", errors="replace")
    except (AttributeError, ValueError):
        pass

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "analyse_saison")
WET, DRY_MAX, PLUIE_DEM, RU = 1.0, 7, 20.0, 100.0  # RU : valeur de secours si le sol manque
RU_SOL = True  # réserve utile de chaque point (SoilGrids)
SOL = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "sol_25pts.json"), encoding="utf-8"))
DEB_RECHERCHE, DEB_FIN = (3, 1), (9, 1)
PAUSES = (7, 10, 15)
ANNEES = list(range(1983, 2025))
P1, P2 = (1983, 2003), (2004, 2024)
PARAMS = {  # nom, unité, type (date = jour de l'année)
    "demarrage": ("Démarrage de la saison", "date"),
    "fin": ("Fin de la saison", "date"),
    "longueur": ("Longueur de la saison", "j"),
    "faux_departs": ("Faux départs", "nb/an"),
    "jours_pluie_saison": ("Jours de pluie en saison", "j"),
    "pluie_saison": ("Pluie de la saison", "mm"),
    "pluie_annuelle": ("Pluie annuelle", "mm"),
    "contribution": ("Contribution saisonnière", "%"),
    "pauses_7": ("Pauses >= 7 j", "nb/saison"),
    "pauses_10": ("Pauses >= 10 j", "nb/saison"),
    "pauses_15": ("Pauses >= 15 j", "nb/saison"),
    "pause_max": ("Plus longue pause", "j"),
    "intensite": ("Intensité moyenne", "mm/j"),
}


def eto_journaliere():
    """ETo FAO-56 NASA POWER (eto_power_25pts.csv), point;date;ETO, 1983–2024.
    1983 (pas de rayonnement POWER journalier) = moyenne 1984–2024 du même jour de l'année."""
    pw = pd.read_csv(os.path.join(HERE, "eto_power_25pts.csv"), sep=";", parse_dates=["date"],
                     usecols=["point", "date", "ETO_POWER"]).rename(columns={"ETO_POWER": "ETO"})
    pw["j"] = pw.date.dt.strftime("%m-%d")
    clim = pw.groupby(["point", "j"]).ETO.mean()
    d83 = pd.date_range("1983-01-01", "1983-12-31")
    add = []
    for pt in pw.point.unique():
        add.append(pd.DataFrame({"point": pt, "date": d83,
                                 "ETO": clim.loc[pt].reindex(d83.strftime("%m-%d")).to_numpy()}))
    return pd.concat(add + [pw[["point", "date", "ETO"]]]).sort_values(["point", "date"]).reset_index(drop=True)


def doy(y, md):
    return (dt.date(y, *md) - dt.date(y, 1, 1)).days


def jour_mois(j):
    return (dt.date(2001, 1, 1) + dt.timedelta(int(round(j)))).strftime("%d/%m")


def sequences_seches(x):
    """Liste (début, longueur) des séquences de jours < WET."""
    out, c, d = [], 0, 0
    for i, v in enumerate(x):
        if v < WET:
            if c == 0:
                d = i
            c += 1
        else:
            if c:
                out.append((d, c))
            c = 0
    if c:
        out.append((d, c))
    return out


def max_sec(x):
    s = sequences_seches(x)
    return max((l for _, l in s), default=0)


def saison(p, e, y, n, ru=None):
    """p, e : pluie et ETo de l'année y suivie de 60 j ; n = nb de jours de l'année y."""
    c3 = np.convolve(p, np.ones(3), "valid")
    onset, faux, t = None, 0, doy(y, DEB_RECHERCHE)
    while t < doy(y, (8, 31)):
        if c3[t] >= PLUIE_DEM:
            seg = p[t + 3:t + 33]
            if max_sec(seg) <= DRY_MAX:
                onset = t
                break
            faux += 1
            s = [d0 + l for d0, l in sequences_seches(seg) if l > DRY_MAX][0]
            t = t + 3 + s
            continue
        t += 1
    s, fin = 0.0, None
    for k in range(len(p)):
        s = min(ru or RU, max(0.0, s + p[k] - e[k]))
        if k >= doy(y, DEB_FIN) and s <= 0.0:
            fin = k
            break
    if fin is None:
        fin = len(p) - 1
    pa = float(p[:n].sum())
    r = {"demarrage": onset, "fin": fin, "faux_departs": faux, "pluie_annuelle": pa}
    if onset is None:
        r.update({k: None for k in ("longueur", "jours_pluie_saison", "pluie_saison", "contribution",
                                    "pauses_7", "pauses_10", "pauses_15", "pause_max", "intensite")})
        return r
    seg = p[onset:fin + 1]
    seqs = [(d0, l) for d0, l in sequences_seches(seg) if d0 + l < len(seg)]  # exclut l'assèchement final
    ps = float(seg.sum())
    jp = int((seg >= WET).sum())
    r.update({"longueur": fin - onset, "jours_pluie_saison": jp, "pluie_saison": ps,
              "contribution": 100.0 * min(ps, pa) / pa if pa > 0 else None,
              "pause_max": max((l for _, l in seqs), default=0),
              "intensite": ps / jp if jp else None})
    for k in PAUSES:
        r[f"pauses_{k}"] = sum(1 for _, l in seqs if l >= k)
    return r


def series_point(P, E, dates, ru=None):
    yrs = dates.year.to_numpy()
    res = []
    for y in ANNEES:
        idx = np.where(yrs == y)[0]
        a, b = idx[0], idx[-1] + 1
        ext = min(b + 60, len(P))
        r = saison(P[a:ext], E[a:ext], y, b - a, ru)
        r["annee"] = y
        res.append(r)
    return res


def stats_serie(x, est_date):
    v = np.array([np.nan if a is None else a for a in x], float)
    ok = ~np.isnan(v)
    yy = np.array(ANNEES)
    d = {"n": int(ok.sum()), "moyenne": float(np.nanmean(v)), "ecart_type": float(np.nanstd(v, ddof=1)),
         "q1": float(np.nanpercentile(v, 25)), "mediane": float(np.nanmedian(v)), "q3": float(np.nanpercentile(v, 75)),
         "min": float(np.nanmin(v)), "max": float(np.nanmax(v)),
         "moy_1983_2003": float(np.nanmean(v[(yy >= P1[0]) & (yy <= P1[1])])),
         "moy_2004_2024": float(np.nanmean(v[(yy >= P2[0]) & (yy <= P2[1])]))}
    d["cv"] = None if est_date or d["moyenne"] == 0 else 100 * d["ecart_type"] / d["moyenne"]
    lst = [None if np.isnan(a) else float(a) for a in v]
    mk = ind.mann_kendall(lst)
    if mk and np.nanstd(v) > 0:
        d["mk_z"], d["mk_p"] = mk
        d["sen_decennie"] = ind.sen(ANNEES, lst)
        d["rupture"], d["p_rupture"] = ind.pettitt(ANNEES, lst)
    if est_date:
        for k in ("moyenne", "q1", "mediane", "q3", "min", "max", "moy_1983_2003", "moy_2004_2024"):
            d[k + "_date"] = jour_mois(d[k])
    return d


def main():
    os.makedirs(OUT, exist_ok=True)
    mb = pd.read_csv(os.path.join(HERE, "pluie_corrigee_25pts.csv"), sep=";", parse_dates=["date"],
                     usecols=["point", "date", "RAIN_BRUTE"])
    mb = mb[mb.date >= "1983-01-01"].merge(eto_journaliere(), on=["point", "date"], how="inner")
    ch = pd.read_csv(os.path.join(HERE, "chirps_25pts.csv"), sep=";", parse_dates=["date"],
                     usecols=["point", "date", "cellule"])
    pts = json.load(open(os.path.join(HERE, "meteoblue_brut", "donnees_semis.json"), encoding="utf-8"))["points"]
    lignes = {"chirps": [], "meteoblue": []}
    mens = []
    for pt in mb.point.unique():
        g = mb[(mb.point == pt) & (mb.date >= "1983-01-01")].merge(
            ch[ch.point == pt][["date", "cellule"]], on="date", how="left").sort_values("date").reset_index(drop=True)
        g["cellule"] = g.cellule.fillna(0.0)  # 26–31 déc. 2020, 2022–2024 absents de CHIRPS (saison sèche)
        E = g.ETO.to_numpy(float)
        for src, col in (("chirps", "cellule"), ("meteoblue", "RAIN_BRUTE")):
            ru = SOL[pt]["ru_mm"] if RU_SOL else None
            for r in series_point(g[col].to_numpy(float), E, pd.DatetimeIndex(g.date), ru):
                r["point"] = pt
                lignes[src].append(r)
        gg = g[g.date.dt.year <= 2024]
        m = gg.groupby(gg.date.dt.month).cellule.sum() / gg.date.dt.year.nunique()
        mens.append({"point": pt, **{int(k): float(v) for k, v in m.items()}})
        print(pt, "ok", flush=True)
    resume = {"definitions": {k: v[0] for k, v in PARAMS.items()},
              "parametres": {"pluie_jour_mm": WET, "seq_seche_demarrage_j": DRY_MAX, "pluie_demarrage_mm_3j": PLUIE_DEM,
                             "reserve_utile_mm": "SoilGrids par point (0–100 cm)" if RU_SOL else RU, "recherche_demarrage": "01/03", "recherche_fin": "01/09",
                             "pauses_j": PAUSES},
              "periode": [ANNEES[0], ANNEES[-1]], "points": {}, "zone": {}, "comparaison_meteoblue": {}}
    tab = []
    for src in ("chirps", "meteoblue"):
        df = pd.DataFrame(lignes[src])
        cols = ["point", "annee"] + list(PARAMS)
        df = df[cols]
        df.to_csv(os.path.join(OUT, f"parametres_annuels_{src}.csv"), sep=";", decimal=",", index=False,
                  encoding="utf-8-sig")
        z = df.groupby("annee")[list(PARAMS)].mean()
        for k, (nom, unite) in PARAMS.items():
            sz = stats_serie(list(z[k].values), unite == "date")
            if src == "chirps":
                resume["zone"][k] = sz
                resume["zone"][k]["serie"] = [None if np.isnan(v) else round(float(v), 2) for v in z[k].values]
                for pt in df.point.unique():
                    sp = stats_serie(list(df[df.point == pt][k].values), unite == "date")
                    resume["points"].setdefault(pt, {"lat": pts[pt]["lat"], "lon": pts[pt]["lon"],
                                                     "region": pts[pt]["region"], "sol": SOL[pt]})[k] = sp
                    tab.append({"point": pt, "parametre": k, **{a: b for a, b in sp.items() if not a.endswith("_date")}})
            else:
                zc = pd.DataFrame(lignes["chirps"]).groupby("annee")[k].mean()
                o, s = zc.values.astype(float), z[k].values.astype(float)
                ok = ~np.isnan(o) & ~np.isnan(s)
                resume["comparaison_meteoblue"][k] = {
                    "moy_chirps": float(np.mean(o[ok])), "moy_meteoblue": float(np.mean(s[ok])),
                    "r_interannuel": float(np.corrcoef(o[ok], s[ok])[0, 1]) if np.std(s[ok]) > 0 else None,
                    "sen_chirps": resume["zone"][k].get("sen_decennie"), "sen_meteoblue": sz.get("sen_decennie"),
                    "p_chirps": resume["zone"][k].get("mk_p"), "p_meteoblue": sz.get("mk_p")}
    pd.DataFrame(tab).to_csv(os.path.join(OUT, "statistiques_par_point.csv"), sep=";", decimal=",", index=False,
                             encoding="utf-8-sig")
    mdf = pd.DataFrame(mens).set_index("point")
    resume["contribution_mensuelle_pct"] = {int(m): float(v) for m, v in
                                            (100 * mdf.sum() / mdf.sum().sum()).round(1).items()}
    resume["pluie_mensuelle_mm"] = {int(m): float(v) for m, v in mdf.mean().round(1).items()}
    json.dump(resume, open(os.path.join(OUT, "resume_saison.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    # ---- impression du résumé (zone) ----
    print("\nZONE (moyenne des 25 points), CHIRPS 1983–2024")
    print(f"{'paramètre':26}{'moyenne':>10}{'σ':>7}{'CV%':>6}{'83-03':>9}{'04-24':>9}{'Sen/déc':>9}{'p MK':>7}{'rupture':>9}")
    for k, (nom, unite) in PARAMS.items():
        s = resume["zone"][k]
        f = (lambda v: jour_mois(v)) if unite == "date" else (lambda v: f"{v:.1f}")
        cv = "" if s["cv"] is None else f"{s['cv']:.0f}"
        rup = f"{s.get('rupture', '')}{'*' if s.get('p_rupture', 1) < 0.05 else ''}"
        print(f"{nom:26}{f(s['moyenne']):>10}{s['ecart_type']:7.1f}{cv:>6}{f(s['moy_1983_2003']):>9}"
              f"{f(s['moy_2004_2024']):>9}{s.get('sen_decennie', float('nan')):9.2f}{s.get('mk_p', float('nan')):7.3f}{rup:>9}")
    print("\nContribution mensuelle (%) :", resume["contribution_mensuelle_pct"])
    print("\nComparaison meteoblue brut / CHIRPS (zone) :")
    for k, c in resume["comparaison_meteoblue"].items():
        r = "" if c["r_interannuel"] is None else f"{c['r_interannuel']:.2f}"
        print(f"  {k:20} CHIRPS {c['moy_chirps']:8.1f}  meteoblue {c['moy_meteoblue']:8.1f}  r={r:>5}  "
              f"Sen {c['sen_chirps'] if c['sen_chirps'] is None else round(c['sen_chirps'], 2)} / "
              f"{c['sen_meteoblue'] if c['sen_meteoblue'] is None else round(c['sen_meteoblue'], 2)}")


if __name__ == "__main__":
    main()

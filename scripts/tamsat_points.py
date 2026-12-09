"""
Extrait les pluies journalières TAMSAT v3.1 (régrillées 0,25°, variable rfe_filled, mm/j),
1983–2024, aux 25 points, pour vérifier les résultats CHIRPS avec un produit indépendant
(TAMSAT : infrarouge thermique Meteosat calé sur pluviomètres ; CHIRPS : infrarouge + climatologie
+ stations interpolées).

Même règle de cellule que chirps_points.py (cellule la plus proche, à égalité nord-est).
Les fichiers annuels (≈ 19 Mo, compressés) sont téléchargés en entier, réduits à la zone,
mis en cache (cache_tamsat/tamsat_AAAA.npz) puis supprimés.

Sortie : tamsat_25pts.csv (point;date;cellule)
"""
import json
import os
import subprocess
import sys
import time

import h5py
import numpy as np
import pandas as pd

for _s in (sys.stdout, sys.stderr):
    try:
        _s.reconfigure(encoding="utf-8", errors="replace")
    except (AttributeError, ValueError):
        pass

HERE = os.path.dirname(os.path.abspath(__file__))
BASE = ("https://gws-access.jasmin.ac.uk/public/tamsat/tamsat_alert_forcing_data/subset/"
        "Africa/0.25/yearly_files_v3.1/{y}/prate_tamsat_{y}_sub.v3.1.nc")
CACHE = os.path.join(HERE, "cache_tamsat")
OUT = os.path.join(HERE, "tamsat_25pts.csv")
LAT_MIN, LAT_MAX, LON_MIN, LON_MAX = 8.5, 11.25, -8.75, -5.75
ANNEES = range(1983, 2025)


def read_year(y):
    os.makedirs(CACHE, exist_ok=True)
    cf = os.path.join(CACHE, f"tamsat_{y}.npz")
    if os.path.exists(cf):
        z = np.load(cf)
        return z["pr"], list(z["dates"]), z["lat"], z["lon"]
    nc = os.path.join(CACHE, f"t{y}.nc")
    for attempt in range(5):
        try:
            if not os.path.exists(nc) or os.path.getsize(nc) < 1e6:
                subprocess.run(["curl", "-s", "-f", "--retry", "3", "-o", nc, BASE.format(y=y)], check=True)
            with h5py.File(nc, "r") as h:
                lat, lon = h["lat"][:], h["lon"][:]
                r = np.where((lat >= LAT_MIN) & (lat <= LAT_MAX))[0]
                c = np.where((lon >= LON_MIN) & (lon <= LON_MAX))[0]
                pr = h["rfe_filled"][:, r.min():r.max() + 1, c.min():c.max() + 1].astype(np.float32)
                la, lo = lat[r.min():r.max() + 1], lon[c.min():c.max() + 1]
                t = h["time"][:]
            pr[(pr < 0) | (pr > 1000)] = np.nan
            if la[0] > la[-1]:
                pr, la = pr[:, ::-1], la[::-1]
            dates = (np.datetime64(f"{y}-01-01") + t.astype("timedelta64[D]")).astype(str).tolist()
            np.savez_compressed(cf, pr=pr, dates=np.array(dates), lat=la, lon=lo)
            os.remove(nc)
            return pr, dates, la, lo
        except Exception as e:  # noqa: BLE001
            print(f"{y} essai {attempt + 1} : {e}", flush=True)
            if os.path.exists(nc):
                os.remove(nc)
            time.sleep(10 * (attempt + 1))
    return None


def main():
    pts = json.load(open(os.path.join(HERE, "meteoblue_brut", "donnees_semis.json"), encoding="utf-8"))["points"]
    rows = []
    for y in ANNEES:
        res = read_year(y)
        if res is None:
            print(y, "ÉCHEC")
            continue
        pr, dates, la, lo = res
        for p, d in pts.items():
            i = int(np.argmin(np.abs(la - (d["lat"] + 1e-6))))
            j = int(np.argmin(np.abs(lo - (d["lon"] + 1e-6))))
            for k, ds in enumerate(dates):
                rows.append((p, ds, float(pr[k, i, j])))
        print(y, len(dates), "jours", flush=True)
    df = pd.DataFrame(rows, columns=["point", "date", "cellule"])
    df.to_csv(OUT, sep=";", index=False)
    print("écrit", OUT, len(df), "lignes ; manquants :", int(df.cellule.isna().sum()))


if __name__ == "__main__":
    main()

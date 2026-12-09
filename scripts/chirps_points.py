"""
Extrait les pluies journalières CHIRPS v2 (régrillées 0,25° par TAMSAT, 1983–2024)
aux 25 points meteoblue du nord-ouest ivoirien, par lectures HTTP partielles.

Deux extractions par point :
  - "cellule"   : cellule CHIRPS 0,25° la plus proche (à égalité, celle au nord-est) ;
  - "bilineaire": interpolation bilinéaire des 4 cellules voisines (test de sensibilité).

Sortie : chirps_25pts.csv (point;date;cellule;bilineaire), cache annuel dans cache_chirps/.
"""
import datetime as dt
import json
import os
import sys
import time

import fsspec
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
        "Africa/0.25/yearly_files/{y}/chirps-v2.sub.{y}.nc")
CACHE = os.path.join(HERE, "cache_chirps")
OUT = os.path.join(HERE, "chirps_25pts.csv")
LAT_MIN, LAT_MAX, LON_MIN, LON_MAX = 8.5, 11.25, -8.75, -5.75
ANNEES = range(1983, 2025)


def fetch_ranges(fs, url, starts, ends, batch=200, tries=6):
    out = [None] * len(starts)
    todo = list(range(len(starts)))
    for attempt in range(tries):
        failed = []
        for b in range(0, len(todo), batch):
            idx = todo[b:b + batch]
            res = fs.cat_ranges([url] * len(idx), [starts[i] for i in idx], [ends[i] for i in idx],
                                on_error="return")
            for i, r in zip(idx, res):
                if isinstance(r, (bytes, bytearray)):
                    out[i] = r
                else:
                    failed.append(i)
        if not failed:
            return out
        todo = failed
        time.sleep(3 * (attempt + 1))
    raise RuntimeError(f"{len(todo)} lectures partielles ont échoué")


def read_year(y):
    os.makedirs(CACHE, exist_ok=True)
    cf = os.path.join(CACHE, f"chirps_{y}.npz")
    if os.path.exists(cf):
        z = np.load(cf)
        return z["pr"], list(z["dates"]), z["lat"], z["lon"]
    url = BASE.format(y=y)
    last = None
    for attempt in range(5):
        try:
            fs = fsspec.filesystem("https", skip_instance_cache=True)
            h = h5py.File(fs.open(url, block_size=2 ** 16), "r")
            v = h["precip"]
            off = v.id.get_offset()
            lat, lon = h["latitude"][:], h["longitude"][:]
            r = np.where((lat >= LAT_MIN) & (lat <= LAT_MAX))[0]
            c = np.where((lon >= LON_MIN) & (lon <= LON_MAX))[0]
            r0, r1, c0, c1 = r.min(), r.max() + 1, c.min(), c.max() + 1
            nt, nlat, nlon = v.shape
            isz = v.dtype.itemsize
            starts = [off + (t * nlat + r0) * nlon * isz for t in range(nt)]
            ends = [s + (r1 - r0) * nlon * isz for s in starts]
            blobs = fetch_ranges(fs, url, starts, ends)
            pr = np.stack([np.frombuffer(b, dtype=v.dtype).reshape(r1 - r0, nlon)[:, c0:c1]
                           for b in blobs]).astype(np.float32)
            pr[(pr < 0) | (pr > 1000)] = np.nan
            la, lo = lat[r0:r1], lon[c0:c1]
            if la[0] > la[-1]:
                pr, la = pr[:, ::-1], la[::-1]
            units = h["time"].attrs["units"]
            units = units.decode() if hasattr(units, "decode") else units
            y0, m0, d0 = [int(x) for x in units.split("since ")[1].split(" ")[0].split("-")]
            t0 = dt.date(y0, m0, d0)
            dates = [(t0 + dt.timedelta(days=float(x))).isoformat() for x in h["time"][:]]
            np.savez_compressed(cf, pr=pr, dates=np.array(dates), lat=la, lon=lo)
            return pr, dates, la, lo
        except Exception as e:  # noqa: BLE001
            last = e
            time.sleep(10 * (attempt + 1))
    print(f"{y} : échec ({last})")
    return None


def poids(lat, lon, la, lo):
    """Indices et poids : cellule la plus proche, et bilinéaire."""
    i = int(np.argmin(np.abs(la - (lat + 1e-6))))
    j = int(np.argmin(np.abs(lo - (lon + 1e-6))))
    i0 = int(np.searchsorted(la, lat) - 1)
    j0 = int(np.searchsorted(lo, lon) - 1)
    fy = (lat - la[i0]) / (la[i0 + 1] - la[i0])
    fx = (lon - lo[j0]) / (lo[j0 + 1] - lo[j0])
    bil = [(i0, j0, (1 - fy) * (1 - fx)), (i0 + 1, j0, fy * (1 - fx)),
           (i0, j0 + 1, (1 - fy) * fx), (i0 + 1, j0 + 1, fy * fx)]
    return (i, j), bil


def main():
    pts = json.load(open(os.path.join(HERE, "meteoblue_brut", "donnees_semis.json"), encoding="utf-8"))["points"]
    rows = []
    for y in ANNEES:
        res = read_year(y)
        if res is None:
            continue
        pr, dates, la, lo = res
        for p, d in pts.items():
            (i, j), bil = poids(d["lat"], d["lon"], la, lo)
            cel = pr[:, i, j]
            b = sum(w * pr[:, ii, jj] for ii, jj, w in bil)
            for k, ds in enumerate(dates):
                rows.append((p, ds, float(cel[k]), float(b[k])))
        print(y, len(dates), "jours", flush=True)
    df = pd.DataFrame(rows, columns=["point", "date", "cellule", "bilineaire"])
    df.to_csv(OUT, sep=";", index=False)
    print("écrit", OUT, len(df), "lignes ; manquants :", int(df.cellule.isna().sum()))


if __name__ == "__main__":
    main()

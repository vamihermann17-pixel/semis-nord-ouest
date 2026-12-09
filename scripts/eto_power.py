"""
Comparaison de l'ETo meteoblue avec une ETo FAO-56 Penman-Monteith calculée à partir de
NASA POWER (communauté AG : T2M_MAX, T2M_MIN, T2MDEW, WS2M, ALLSKY_SFC_SW_DWN, PS, T2M, RH2M),
aux 25 points, 1984–2024 (le rayonnement POWER journalier commence en 1984).

Sorties :
  cache_power/Pxx.json       réponses POWER (cache)
  eto_power_25pts.csv        point;date;ETO_POWER;T2M;RH2M;RS_MJ;WS2M
  ../analyse_saison/comparaison_eto.json et VALIDATION_eto.txt
"""
import datetime as dt
import json
import os
import sys
import time
import urllib.request

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import indicateurs_semis as ind  # noqa: E402

for _s in (sys.stdout, sys.stderr):
    try:
        _s.reconfigure(encoding="utf-8", errors="replace")
    except (AttributeError, ValueError):
        pass

HERE = os.path.dirname(os.path.abspath(__file__))
CACHE = os.path.join(HERE, "cache_power")
POWER = ("https://power.larc.nasa.gov/api/temporal/daily/point?parameters="
         "T2M_MAX,T2M_MIN,T2MDEW,WS2M,ALLSKY_SFC_SW_DWN,PS,T2M,RH2M&community=AG"
         "&longitude={lon}&latitude={lat}&start=19840101&end=20241231&format=JSON&time-standard=LST")


def et0_fao56(tmax, tmin, tdew, u2, rs, ps_kpa, lat_deg, doy, z):
    """ET0 FAO-56 Penman-Monteith journalière (mm/j) — même code que l'application semis Marahoué."""
    tmean = (tmax + tmin) / 2
    es = lambda t: 0.6108 * np.exp(17.27 * t / (t + 237.3))  # noqa: E731
    ea = es(tdew)
    es_m = (es(tmax) + es(tmin)) / 2
    delta = 4098 * es(tmean) / (tmean + 237.3) ** 2
    gamma = 0.000665 * ps_kpa
    phi = np.radians(lat_deg)
    dr = 1 + 0.033 * np.cos(2 * np.pi * doy / 365)
    dec = 0.409 * np.sin(2 * np.pi * doy / 365 - 1.39)
    ws = np.arccos(np.clip(-np.tan(phi) * np.tan(dec), -1, 1))
    ra = 24 * 60 / np.pi * 0.082 * dr * (ws * np.sin(phi) * np.sin(dec) + np.cos(phi) * np.cos(dec) * np.sin(ws))
    rso = (0.75 + 2e-5 * z) * ra
    rns = 0.77 * rs
    sig = 4.903e-9
    rnl = sig * ((tmax + 273.16) ** 4 + (tmin + 273.16) ** 4) / 2 * (0.34 - 0.14 * np.sqrt(np.maximum(ea, 0))) \
        * (1.35 * np.clip(rs / np.maximum(rso, 1e-6), 0.25, 1.0) - 0.35)
    rn = rns - rnl
    et0 = (0.408 * delta * rn + gamma * 900 / (tmean + 273) * u2 * (es_m - ea)) / (delta + gamma * (1 + 0.34 * u2))
    return np.maximum(et0, 0)


def power_point(pt, lat, lon):
    os.makedirs(CACHE, exist_ok=True)
    f = os.path.join(CACHE, f"{pt}.json")
    if os.path.exists(f):
        return json.load(open(f, encoding="utf-8"))
    url = POWER.format(lat=round(lat, 4), lon=round(lon, 4))
    for essai in range(6):
        try:
            with urllib.request.urlopen(url, timeout=180) as r:
                js = json.load(r)
            json.dump(js, open(f, "w", encoding="utf-8"))
            return js
        except Exception as e:  # noqa: BLE001
            print(f"  POWER {pt}: {type(e).__name__}, nouvel essai", flush=True)
            time.sleep(15 * (essai + 1))
    raise RuntimeError(f"NASA POWER indisponible pour {pt}")


def main():
    pts = json.load(open(os.path.join(HERE, "meteoblue_brut", "donnees_semis.json"), encoding="utf-8"))["points"]
    rows = []
    for pt, d in pts.items():
        js = power_point(pt, d["lat"], d["lon"])
        p = js["properties"]["parameter"]
        z = js["geometry"]["coordinates"][2] if len(js["geometry"]["coordinates"]) > 2 else 400.0
        jours = sorted(p["T2M_MAX"].keys())
        g = lambda k: np.array([p[k][j] for j in jours], float)  # noqa: E731
        v = {k: g(k) for k in ("T2M_MAX", "T2M_MIN", "T2MDEW", "WS2M", "ALLSKY_SFC_SW_DWN", "PS", "T2M", "RH2M")}
        bad = np.zeros(len(jours), bool)
        for k in v:
            bad |= v[k] < -900
        doy = np.array([dt.date(int(j[:4]), int(j[4:6]), int(j[6:])).timetuple().tm_yday for j in jours])
        e = et0_fao56(v["T2M_MAX"], v["T2M_MIN"], v["T2MDEW"], v["WS2M"], v["ALLSKY_SFC_SW_DWN"], v["PS"], d["lat"], doy, z)
        e[bad] = np.nan
        for i, j in enumerate(jours):
            rows.append((pt, f"{j[:4]}-{j[4:6]}-{j[6:]}", e[i], v["T2M"][i], v["RH2M"][i],
                         v["ALLSKY_SFC_SW_DWN"][i], v["WS2M"][i]))
        print(pt, "altitude", z, "manquants", int(bad.sum()), flush=True)
    df = pd.DataFrame(rows, columns=["point", "date", "ETO_POWER", "T2M", "RH2M", "RS_MJ", "WS2M"])
    for c in ["T2M", "RH2M", "RS_MJ", "WS2M"]:
        df.loc[df[c] < -900, c] = np.nan
    df.to_csv(os.path.join(HERE, "eto_power_25pts.csv"), sep=";", index=False)
    print("écrit eto_power_25pts.csv", len(df))


if __name__ == "__main__":
    main()

"""
Réserve utile (RU) du sol aux 25 points, à partir de SoilGrids 2.0 (ISRIC, API REST) :
sable, argile, carbone organique sur 0–5, 5–15, 15–30, 30–60, 60–100 cm ;
eau utile = θ33 − θ1500 par Saxton & Rawls (2006), comme l'application semis Marahoué.
RU (mm) = somme sur 0–100 cm (profondeur racinaire de 1 m pour la fin de saison).

Sortie : sol_25pts.json  {point: {ru_mm, sable_pct, argile_pct, mo_pct}}
"""
import json
import os
import sys
import time
import urllib.request

for _s in (sys.stdout, sys.stderr):
    try:
        _s.reconfigure(encoding="utf-8", errors="replace")
    except (AttributeError, ValueError):
        pass

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "sol_25pts.json")
SG = ("https://rest.isric.org/soilgrids/v2.0/properties/query?lon={lon}&lat={lat}"
      "&property=sand&property=clay&property=soc&depth=0-5cm&depth=5-15cm&depth=15-30cm"
      "&depth=30-60cm&depth=60-100cm&value=mean")
EP = {"0-5cm": 50, "5-15cm": 100, "15-30cm": 150, "30-60cm": 300, "60-100cm": 400}  # mm


def saxton_rawls(sand, clay, om):
    """Eau utile (m3/m3) θ33 − θ1500 ; sand, clay en fraction, om en %."""
    t1500t = -0.024 * sand + 0.487 * clay + 0.006 * om + 0.005 * sand * om - 0.013 * clay * om + 0.068 * sand * clay + 0.031
    t1500 = t1500t + (0.14 * t1500t - 0.02)
    t33t = -0.251 * sand + 0.195 * clay + 0.011 * om + 0.006 * sand * om - 0.027 * clay * om + 0.452 * sand * clay + 0.299
    t33 = t33t + (1.283 * t33t ** 2 - 0.374 * t33t - 0.015)
    return max(t33 - t1500, 0.03)


def sol_point(lat, lon):
    for essai in range(6):
        try:
            with urllib.request.urlopen(SG.format(lat=lat, lon=lon), timeout=90) as r:
                layers = json.load(r)["properties"]["layers"]
            break
        except Exception as e:  # noqa: BLE001
            print(f"  {lat},{lon}: {type(e).__name__}, nouvel essai", flush=True)
            time.sleep(15 * (essai + 1))
    else:
        return None
    v = {L["name"]: {d["label"]: d["values"]["mean"] for d in L["depths"]} for L in layers}
    ru = sa = ar = mo = 0.0
    for d, e in EP.items():
        s, c, o = v["sand"][d], v["clay"][d], v["soc"][d]
        if s is None or c is None or o is None:
            return None
        om = o / 100 * 1.724  # soc dg/kg → % matière organique
        ru += saxton_rawls(s / 1000, c / 1000, om) * e
        sa += s / 10 * e
        ar += c / 10 * e
        mo += om * e
    tot = sum(EP.values())
    return {"ru_mm": round(ru, 1), "sable_pct": round(sa / tot, 1), "argile_pct": round(ar / tot, 1),
            "mo_pct": round(mo / tot, 2)}


def main():
    pts = json.load(open(os.path.join(HERE, "meteoblue_brut", "donnees_semis.json"), encoding="utf-8"))["points"]
    out = json.load(open(OUT, encoding="utf-8")) if os.path.exists(OUT) else {}
    for p, d in pts.items():
        if p in out and out[p]:
            continue
        out[p] = sol_point(round(d["lat"], 4), round(d["lon"], 4))
        print(p, out[p], flush=True)
        json.dump(out, open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        time.sleep(2)
    manq = [p for p, v in out.items() if not v]
    print("manquants :", manq)


if __name__ == "__main__":
    main()

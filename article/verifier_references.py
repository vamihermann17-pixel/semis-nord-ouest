"""
Recherche / vérification de références candidates via l'API publique Crossref.
Usage : python verifier_references.py candidats.txt  (une référence « auteur année titre » par ligne)
Sortie : tableau TSV (requête, DOI, année, revue, titre, notices) sur la sortie standard.
"""
import json
import sys
import time
import urllib.parse
import urllib.request

UA = "reference-check-script/1.0"


def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    for k in range(4):
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                return json.load(r)
        except Exception:  # noqa: BLE001
            time.sleep(2 * (k + 1))
    return None


def chercher(q):
    url = "https://api.crossref.org/works?rows=1&query.bibliographic=" + urllib.parse.quote(q)
    d = get(url)
    if not d or not d["message"]["items"]:
        return None
    it = d["message"]["items"][0]
    an = (it.get("issued", {}).get("date-parts") or [[None]])[0][0]
    notes = []
    for u in it.get("updated-by", []) + it.get("update-to", []):
        notes.append(u.get("type", "?"))
    rel = it.get("relation", {})
    for k in ("is-retracted-by", "has-retraction", "is-corrected-by"):
        if k in rel:
            notes.append(k)
    return {"doi": it.get("DOI"), "annee": an, "revue": (it.get("container-title") or [""])[0],
            "titre": (it.get("title") or [""])[0], "auteur": (it.get("author") or [{}])[0].get("family", ""),
            "notes": ",".join(notes)}


def main():
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    for ligne in open(sys.argv[1], encoding="utf-8"):
        q = ligne.strip()
        if not q or q.startswith("#"):
            continue
        r = chercher(q)
        if r is None:
            print(f"{q}\tINTROUVABLE")
        else:
            print(f"{q}\t{r['doi']}\t{r['annee']}\t{r['auteur']}\t{r['revue']}\t{r['titre'][:110]}\t{r['notes']}")
        sys.stdout.flush()
        time.sleep(0.3)


if __name__ == "__main__":
    main()

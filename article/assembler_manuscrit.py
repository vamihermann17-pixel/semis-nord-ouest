"""Assemble the full manuscript (manuscript_IJOC.md) from the section drafts.

Drops the draft headers and the author notes of each section, appends the declarations, the
reference list (refs_crossref.json, built by refs_ijoc.py, plus manual corrections), the figure
captions and the supplementary tables. Run: python article/assembler_manuscrit.py
"""
import io
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))


def lire(nom):
    return io.open(os.path.join(HERE, nom), encoding="utf-8").read()


def corps(nom, debut):
    s = lire(nom)
    s = s[s.index(debut):]
    s = re.split(r"\n---\n\n### (?:Verification note|Notes for the author)", s)[0]
    s = re.split(r"\n\*\*Figures referred to in this section", s)[0]
    s = re.sub(r"\n\*\(≈[^\n]*\)\*\n", "\n", s)                 # word-count notes
    s = re.sub(r"\n---\s*$", "\n", s.rstrip()) + "\n"
    return s.strip() + "\n"


# --- front matter ---------------------------------------------------------------------------
ab = lire("manuscrit_0_abstract.md")
titre = re.search(r"\*\*Title[^*]*\*\*\s*(.+?)\n\n", ab, re.S).group(1).replace("\n", " ").strip()
resume = ab[ab.index("## Abstract") + len("## Abstract"):ab.index("**Keywords")].strip()
mots = re.search(r"\*\*Keywords:\*\*\s*(.+?)\n\n", ab, re.S).group(1).replace("\n", " ").strip()

front = f"""# {titre}

**Running title:** Robust rainy-season indicators where gauges are scarce

Bi Vami Hermann N'Guessan¹ ∗, Kouadio Justin Konan¹, Djaha Levix Nadir Koffi¹, Mahaman Bachir Saley¹

¹ Centre Universitaire de Recherche et d'Application en Télédétection (CURAT), Université Félix
Houphouët-Boigny, Abidjan, Côte d'Ivoire

**Corresponding author (∗):** Bi Vami Hermann N'Guessan, CURAT, Université Félix Houphouët-Boigny,
Abidjan, Côte d'Ivoire. E-mail: vami.nguessan@ufhb.edu.ci. ORCID: 0009-0002-5388-2353



## Abstract

{resume}

**Keywords:** {mots}
"""

# --- body -----------------------------------------------------------------------------------
corps_txt = "\n".join([
    corps("manuscrit_1_introduction.md", "## 1. Introduction"),
    corps("manuscrit_2_3_study_area_methods.md", "## 2. Study area"),
    corps("manuscrit_4_results.md", "## 4. Results"),
    corps("manuscrit_5_discussion.md", "## 5. Discussion"),
    corps("manuscrit_6_conclusion.md", "## 6. Conclusion"),
])
corps_txt = corps_txt.replace("†", "")

# --- declarations ---------------------------------------------------------------------------
decl = """## Acknowledgements

We thank the Climate Hazards Center (CHIRPS), the TAMSAT group at the University of Reading
(TAMSAT v3.1 and the regridded CHIRPS series), the Global Precipitation Climatology Centre of the
Deutscher Wetterdienst (GPCC), the NASA Langley Research Center POWER project, ISRIC – World Soil
Information (SoilGrids) and the geoBoundaries project (administrative boundaries, CC BY 4.0) for
making their data openly available. During the preparation of this work the authors used Claude (Anthropic) to write and run the
processing and analysis code, search and verify the literature, produce the figures and draft the
manuscript text in English. The authors checked the code outputs, verified every reference against its
source and revised the text; they take full responsibility for the content of the article.

## Conflict of interest statement

The authors declare no conflict of interest.

## Funding statement

This research did not receive any specific grant from funding agencies in the public, commercial
or not-for-profit sectors.

## Permission to reproduce material from other sources

No material is reproduced from other sources. Administrative boundaries in Figure 1 are from
geoBoundaries (CC BY 4.0).

## Author contributions

**Bi Vami Hermann N'Guessan**: Conceptualization; Methodology; Software; Formal analysis;
Investigation; Data curation; Visualization; Writing – original draft; Writing – review & editing.
**Kouadio Justin Konan**: Validation; Writing – review & editing. **Djaha Levix Nadir Koffi**:
Visualization; Writing – review & editing. **Mahaman Bachir Saley**: Writing – review & editing.

## Data availability statement

CHIRPS v2.0 and TAMSAT v3.1 daily rainfall regridded to 0.25° were obtained from the TAMSAT
data server (https://gws-access.jasmin.ac.uk/public/tamsat/). GPCC Full Data Monthly v2022 is
available at https://doi.org/10.5676/DWD_GPCC/FD_M_V2022_050. NASA POWER daily data were obtained
from https://power.larc.nasa.gov and SoilGrids 2.0 from https://soilgrids.org. The meteoblue weather-model data are commercial and cannot be redistributed under the provider's
licence; they can be purchased from meteoblue AG (https://www.meteoblue.com).
The analysis scripts, the derived seasonal parameters for the 25 points and the web application
are archived on Zenodo (version 1.0.1, https://doi.org/10.5281/zenodo.25014096) and maintained at
https://github.com/vamihermann17-pixel/semis-nord-ouest.

## Supporting information

Additional supporting information can be found online in the Supporting Information section at
the end of this article. **Table S1.** Strict trend tests for the thirteen parameters, CHIRPS and
TAMSAT. **Table S2.** Cross-validation of the statistical correction of weather-model rainfall.
**Table S3.** Trends by start year. **Figure S1.** ETo from the weather-model dataset and from
NASA POWER. **Figure S2.** Sen slopes of six parameters at each point. **Figure S3.** Mean monthly
rainfall.
"""

# --- references -----------------------------------------------------------------------------
refs = json.load(io.open(os.path.join(HERE, "refs_crossref.json"), encoding="utf-8"))
CORR = {
    "Hamed, K.H. and Ramachandra Rao, A.": "Hamed, K.H. and Rao, A.R.",
    "B. Senay, G.": "Senay, G.B.",
    "Gettelmen, A.": "Gettelman, A.",
    "Konate, D.": "Konaté, D.",
    "*Econometrica*, 13(3), 245.": "*Econometrica*, 13(3), 245–259.",
    "*Applied Statistics*, 28(2), 126.": "*Applied Statistics*, 28(2), 126–135.",
    "Nicholson, S. (2005)": "Nicholson, S.E. (2005)",
    "Sivakumar, M. (1988)": "Sivakumar, M.V.K. (1988)",
    "(1-4)": "(1–4)", "(1-2)": "(1–2)",
}
lignes = []
for nom, an, s, typ, maj in refs:
    if "nasapower" in s:                                   # Sparks (2018): no longer cited
        continue
    for a, b in CORR.items():
        s = s.replace(a, b)
    if "Challenges with availability and quality of climate data in Africa" in s:
        s = s.replace("*Extreme Hydrology and Climate Variability*, 71–80.",
                      "In: Melesse, A.M., Abtew, W. and Senay, G. (Eds.) *Extreme Hydrology and Climate Variability*. "
                      "Amsterdam: Elsevier, pp. 71–80.")
    lignes.append((nom.lower(), an, s))
lignes.append(("allen", 1998, "Allen, R.G., Pereira, L.S., Raes, D. and Smith, M. (1998) *Crop "
               "evapotranspiration: guidelines for computing crop water requirements*. FAO Irrigation "
               "and Drainage Paper 56. Rome: FAO."))
lignes.sort(key=lambda x: (x[0].replace("é", "e"), x[1]))
refs_txt = "## References\n\n" + "\n\n".join(l[2] for l in lignes) + "\n"

# --- captions and supplementary -------------------------------------------------------------
leg = lire("figure_captions.md")
leg = "## Figure captions\n\n" + leg[leg.index("**Fig. 1.**"):leg.index("## Supplementary material")].strip() + "\n"
sup = lire("supplementary_tables.md").replace("# Supplementary tables", "# Supporting information\n\n" + titre)
s1 = lire("tableS1_strict_tests.md")
sup = sup.replace("**Table S1.** Strict trend tests for the thirteen parameters — see `tableS1_strict_tests.md`\n"
                  "(generated by `figures_article.py`).", s1.strip())
capS = lire("figure_captions.md")
capS = capS[capS.index("**Fig. S1.**"):capS.index("**Tables S1–S3.**")].strip()
sup += "\n\n---\n\n" + capS + "\n"
sup = re.sub(r"\s*Source: `[^`]+`\.", "", sup)
sup = sup.replace(" (`scripts/indicateurs_semis.py`)", "")

doc = "\n\n".join([front, corps_txt, decl, refs_txt, leg])
doc = re.sub(r"\bFigs?\. ", "Figure ", doc)        # Wiley numbering: Figure 1, Figure S1
sup = re.sub(r"\bFigs?\. ", "Figure ", sup)
io.open(os.path.join(HERE, "manuscript_IJOC.md"), "w", encoding="utf-8").write(doc)
io.open(os.path.join(HERE, "supporting_information_IJOC.md"), "w", encoding="utf-8").write(sup)

# --- checks ---------------------------------------------------------------------------------
cites = set(re.findall(r"([A-Z][\wÀ-ÿ\-]+)(?: et\s+al\.| and [A-Z][\wÀ-ÿ\-]+)?,?\s\(?(\d{4})[a-z]?[);,]", corps_txt))
noms_refs = {(l[2].split(",")[0].split(" (")[0], str(l[1])) for l in lignes}
manque = sorted(c for c in cites if c not in noms_refs and c[0] not in ("Section", "Table", "Fig"))
inutile = sorted(r for r in noms_refs if r not in cites)
mots_corps = len(re.sub(r"^\|.*$", "", corps_txt, flags=re.M).split())
print("body words (excl. table rows):", mots_corps)
print("references:", len(lignes))
print("cited but not in list:", manque)
print("listed but not cited:", inutile)
print("[AUTHOR] tags:", doc.count("[AUTHOR"))

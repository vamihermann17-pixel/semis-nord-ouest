"""Convert the assembled Markdown (manuscript_IJOC.md, supporting_information_IJOC.md) to Word.

Handles what the manuscript uses: headings (#, ##, ###, ####), paragraphs (hard-wrapped lines are
joined), **bold**, *italic*, bullet lists, pipe tables, '---' rules (dropped), and in the
Supporting Information the Figure S1–S3 images inserted above their captions. Double line
spacing and line numbers for review. Run after assembler_manuscrit.py.
"""
import io
import os
import re

from docx import Document
from docx.enum.text import WD_LINE_SPACING
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt

HERE = os.path.dirname(os.path.abspath(__file__))
FIG = os.path.join(HERE, "figures")
IMAGES_SI = {"Figure S1.": "figS1_eto.png", "Figure S2.": "figS2_point_trends.png",
             "Figure S3.": "figS3_regime.png"}


def runs(par, texte):
    """Add text with **bold** and *italic* markup as runs."""
    for morceau in re.split(r"(\*\*[^*]+\*\*|\*[^*\s][^*]*\*)", texte):
        if not morceau:
            continue
        if morceau.startswith("**") and morceau.endswith("**"):
            par.add_run(morceau[2:-2]).bold = True
        elif morceau.startswith("*") and morceau.endswith("*") and len(morceau) > 2:
            par.add_run(morceau[1:-1]).italic = True
        else:
            par.add_run(morceau.replace("`", ""))


def numeros_de_ligne(doc):
    sect = doc.sections[0]._sectPr
    ln = OxmlElement("w:lnNumType")
    ln.set(qn("w:countBy"), "1")
    ln.set(qn("w:restart"), "continuous")
    sect.append(ln)


def convertir(src, dst, images=False, lignes=True):
    md = io.open(os.path.join(HERE, src), encoding="utf-8").read()
    doc = Document()
    st = doc.styles["Normal"]
    st.font.name = "Times New Roman"
    st.font.size = Pt(12)
    st.paragraph_format.line_spacing_rule = WD_LINE_SPACING.DOUBLE
    for s in doc.sections:
        s.left_margin = s.right_margin = Cm(2.5)
    if lignes:
        numeros_de_ligne(doc)

    blocs = re.split(r"\n\s*\n", md)
    for b in blocs:
        b = b.strip("\n")
        if not b.strip() or b.strip() == "---":
            continue
        if b.lstrip().startswith("|"):                               # table
            rows = [r for r in b.strip().splitlines() if not re.match(r"^\|\s*-", r)]
            cells = [[c.strip() for c in r.strip().strip("|").split("|")] for r in rows]
            n = max(len(r) for r in cells)
            t = doc.add_table(rows=len(cells), cols=n)
            t.style = "Table Grid"
            for i, r in enumerate(cells):
                for j in range(n):
                    p = t.cell(i, j).paragraphs[0]
                    p.paragraph_format.line_spacing_rule = WD_LINE_SPACING.SINGLE
                    runs(p, r[j] if j < len(r) else "")
                    for run in p.runs:
                        run.font.size = Pt(9)
                        if i == 0:
                            run.bold = True
            doc.add_paragraph()
            continue
        m = re.match(r"^(#{1,4})\s+(.*)", b)
        if m and "\n" not in b.strip():
            doc.add_heading(m.group(2).strip(), level=0 if len(m.group(1)) == 1 else len(m.group(1)) - 1)
            continue
        lignes_b = b.splitlines()
        if all(l.lstrip().startswith("- ") or l.startswith("  ") for l in lignes_b):   # bullet list
            items, cur = [], ""
            for l in lignes_b:
                if l.lstrip().startswith("- "):
                    if cur:
                        items.append(cur)
                    cur = l.lstrip()[2:]
                else:
                    cur += " " + l.strip()
            items.append(cur)
            for it in items:
                runs(doc.add_paragraph(style="List Bullet"), it)
            continue
        texte = " ".join(l.strip() for l in lignes_b)
        if images:
            for cle, img in IMAGES_SI.items():
                if texte.startswith(f"**{cle}**"):
                    doc.add_picture(os.path.join(FIG, img), width=Cm(16))
        runs(doc.add_paragraph(), texte)
    doc.save(os.path.join(HERE, dst))
    print("written", dst)


if __name__ == "__main__":
    convertir("manuscript_IJOC.md", "manuscript_IJOC.docx")
    convertir("supporting_information_IJOC.md", "supporting_information_IJOC.docx", images=True,
              lignes=False)

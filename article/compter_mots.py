"""Word count as IJOC defines it: main text (Introduction to Conclusion), excluding figure/table
captions, table notes and bibliography. Run after assembler_manuscrit.py."""
import io
import os
import re

s = io.open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "manuscript_IJOC.md"),
            encoding="utf-8").read()
fin = min(s.index(h) for h in ("## Acknowledgements", "## Author contributions", "## Supporting information")
          if h in s)
body = s[s.index("## 1. Introduction"):fin]
garde = []
for q in re.split(r"\n\s*\n", body):
    q = q.strip()
    if q.startswith("|") or q.startswith("**Table "):
        continue                                    # table rows and table captions
    if q.startswith("*") and not q.startswith("**") and q.endswith("*"):
        continue                                    # italic table notes
    garde.append(q)
print(len(" ".join(garde).split()))

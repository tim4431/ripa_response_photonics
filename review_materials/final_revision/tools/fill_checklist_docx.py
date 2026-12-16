"""Write the responses of author_checklist.md into the editor's Author Checklist .docx.

usage (vipa env python, from the repository root):
    python review_materials/final_revision/tools/fill_checklist_docx.py [--out FILE] [--allow-placeholders]

Input: the editor's file `35553_1_attach_9_26071 (1).docx` (repository root, left unchanged) and
review_materials/final_revision/author_checklist.md. Each item heading there ends with
'(docx row N)' or '(docx rows N-M)': N is the 0-based row of the second table in the docx (the large
guidance/response table), and the item's '- Response:' text goes into the last cell ('Your response') of
row N. Output (default): review_materials/final_revision/Author_Checklist_NPHOT-2026-07-01753A.docx.
The script stops if a response still contains a placeholder such as '[Zenodo DOI]' or '[N]', unless
--allow-placeholders is given (then the placeholders are listed).
"""
import argparse, re, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import latex_word as lw  # noqa: E402

REPO = Path(__file__).resolve().parents[3]
ap = argparse.ArgumentParser()
ap.add_argument("--src", default=str(REPO / "35553_1_attach_9_26071 (1).docx"))
ap.add_argument("--md", default=str(REPO / "review_materials/final_revision/author_checklist.md"))
ap.add_argument("--out", default=str(REPO / "review_materials/final_revision/Author_Checklist_NPHOT-2026-07-01753A.docx"))
ap.add_argument("--allow-placeholders", action="store_true")
a = ap.parse_args()

docx = lw.import_docx()
from docx.shared import Pt  # noqa: E402  (found by lw.import_docx, e.g. in .pylib)
md = Path(a.md).read_text(encoding="utf-8")
items = []
for m in re.finditer(r"^### ([A-Z]\d+)\. (.*?) \(docx rows? (\d+)(?:-\d+)?\)\n(.*?)(?=^### |^## )", md, re.M | re.S):
    iid, title, row, body = m.groups()
    resp = re.search(r"^- Response: (.*)$", body, re.M)
    if not resp or not resp.group(1).strip():
        sys.exit("%s: no response" % iid)
    text = resp.group(1).strip().replace("`", "")
    items.append((iid, int(row), text))

PLACEHOLDER = re.compile(r"\[(?:[A-Z][^\]]*|N)\]")
held = [(i, PLACEHOLDER.findall(t)) for i, _, t in items if PLACEHOLDER.search(t)]
if held and not a.allow_placeholders:
    sys.exit("placeholders left (fill them in author_checklist.md or pass --allow-placeholders): %s" % held)

d = docx.Document(a.src)
table = d.tables[1]
rows_used = {}
for iid, row, text in items:
    if row in rows_used:
        sys.exit("row %d used by %s and %s" % (row, rows_used[row], iid))
    rows_used[row] = iid
    cell = table.rows[row].cells[-1]
    if cell.text.strip():
        sys.exit("row %d (%s): the response cell is not empty in the editor's file" % (row, iid))
    para = cell.paragraphs[0]
    para.text = text
    # the empty cell's 10 pt size sits only on the paragraph mark; give the run the table's size explicitly
    para.runs[0].font.size = Pt(10)
    for extra in cell.paragraphs[1:]:  # keep one paragraph
        extra._p.getparent().remove(extra._p)
d.save(a.out)
print("wrote %s: %d responses (rows %s)" % (a.out, len(items), ", ".join(str(r) for _, r, _ in items)))
for iid, ph in held:
    print("  placeholder in %s: %s" % (iid, ", ".join(ph)))

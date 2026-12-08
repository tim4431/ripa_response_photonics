"""Fill Nature's Third Party Rights Table (thirdpartyrights-origres.docx) for the ComponentLibrary symbols.

usage: python make_third_party_table.py <template.docx> <out.docx>
(python-docx needed; the template is https://www.nature.com/documents/thirdpartyrights-origres.docx. The
filled table can also serve as the template: every filled cell is overwritten.)

Only the author columns 1-6 are filled. The corresponding author is read from \\email in main.tex. The figures
are those whose SVG shares path geometry with the ComponentLibrary files in the drawing folder (checked
2026-12-04, see author_checklist.md J7).
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import latex_word as lw  # noqa: E402

docx = lw.import_docx()

template, out = sys.argv[1:3]
meta = lw.main_tex_metadata(lw.read_tex(lw.PAPER / "main.tex"))
if not meta["corresponding_author"]:
    sys.exit("main.tex: no \\author{...}\\email{...} found")
d = docx.Document(template)
head, table = d.tables[1], d.tables[2]
head.rows[0].cells[1].text = meta["corresponding_author"]
head.rows[1].cells[1].text = "NPHOT-2026-07-01753A"

HOLDER = ("Alvise Vianello (ComponentLibrary, https://github.com/amv213/ComponentLibrary), based on the gwoptics "
          "ComponentLibrary by Alexander Franzen (http://www.gwoptics.org/ComponentLibrary/; contact: "
          "http://www.gwoptics.org/contact/)")
SOURCE = ("ComponentLibrary (vector symbols for optics diagrams), A. Vianello, https://github.com/amv213/ComponentLibrary, "
          "licensed CC BY-NC 4.0 (https://creativecommons.org/licenses/by-nc/4.0/); derived from the gwoptics "
          "ComponentLibrary, A. Franzen, http://www.gwoptics.org/ComponentLibrary/, licensed CC BY-NC 3.0 "
          "(https://creativecommons.org/licenses/by-nc/3.0/). The library authors waive the attribution requirement "
          "for a small number of illustrations in a research paper (statement on both library pages); we credit "
          "the library in the Acknowledgements.")
ADAPT = "Adapting: individual optics symbols (lenses, mirrors, beam splitters, ...) resized/recoloured and combined with our own drawing"
ITEMS = [
    "Extended Data Fig. 2b (optics symbols in the schematic)",
    "Extended Data Fig. 3 (optics symbols in the setup schematic)",
    "Supplementary Fig. 1 (optics symbols)",
    "Supplementary Fig. 2 (optics symbols)",
    "Supplementary Fig. 13 (optics symbols)",
    "Supplementary Fig. 14 (optics symbols)",
]
first = 3  # rows 0-2 are headers
if len(table.rows) - first < len(ITEMS):
    sys.exit("template has only %d empty rows" % (len(table.rows) - first))
for k, item in enumerate(ITEMS):
    cells = table.rows[first + k].cells
    for c, text in zip(cells[:6], [item, ADAPT, HOLDER, SOURCE, "not cited (credited in the Acknowledgements)",
                                   "n/a (individual drawing symbols from a library)"]):
        c.text = text
d.save(out)
print("wrote", out, "with", len(ITEMS), "rows")

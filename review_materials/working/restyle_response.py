"""One-time conversion to the original Nature letter template.

The editable deliverable is ripa_response_Nature_photonics/response_draft.tex.
Do not rerun this conversion after editing that TeX file.
"""
from pathlib import Path
import ast
import re
import shutil
import subprocess

ROOT = Path(__file__).resolve().parents[2]
MATERIALS = ROOT / "review_materials"
DEST = ROOT / "ripa_response_Nature_photonics"
OLD = ROOT / "ripa_response_Nature"

# Reuse only the Markdown inline parser, without executing the retired builder.
parsed = ast.parse((MATERIALS / "working/build_response_annotated.py").read_text(encoding="utf-8"))
helpers = [node for node in parsed.body if isinstance(node, ast.FunctionDef)
           and node.name in {"escape", "inline"}]
exec(compile(ast.Module(body=helpers, type_ignores=[]), "inline_parser", "exec"))
plain_escape = escape
def escape(text):
    return re.sub(r'"([^"\n]+)"', lambda match: "``" + match[1] + "''", plain_escape(text))

FIGURES = {
    "existing_dynamic_operation.png": ROOT / "vipa_paper/figs/fig4.pdf",
    "existing_crosstalk_uniformity.png": ROOT / "vipa_paper/figs/fig3.pdf",
    "existing_scaling_design.png": ROOT / "vipa_paper/figs_supplement/scaling_up_ripa_demo.pdf",
    "existing_lensfree_design.png": ROOT / "vipa_paper/figs_supplement/lensfree_demo.pdf",
}
for name, source in FIGURES.items():
    shutil.copy2(source, DEST / "figs" / Path(name).with_suffix(".pdf"))

template = (OLD / "RIPA_revised_060423.tex").read_text(encoding="utf-8")
prefix = template.split(r"\textbf{Reviewer 1}:", 1)[0]
prefix = prefix.replace("Michela Picardi", "Anastasiia Vasylchenkova")
prefix = prefix.replace(r"\emph{Nature}", r"\emph{Nature Photonics}")
prefix = prefix.replace("2026-01-01535", "NPHOT-2026-07-01753")
prefix = prefix.replace(r"\begin{document}", r"""% Only additional packages needed by the new comparison table and pagination.
\usepackage{booktabs,tabularx,needspace}
\begin{document}""")
prefix = prefix.replace("Thank you for the opportunity", "% COVER TEMPLATE: copied from the previous Nature response at the user's request.\n"
                        "% Existing completed-revision/attachment statements and headline bullets are\n"
                        "% retained as template text; finalize for this round before submission.\n"
                        "Thank you for the opportunity", 1)
prefix = prefix.replace("along with the corresponding changes incorporated in the manuscript",
                        "along with the corresponding proposed changes to the manuscript")
prefix = prefix.replace("All line numbers refer to the revised manuscript file.",
                        "The proposed changes have not yet been applied. Internal drafting notes and source references are retained in the TeX comments and accompanying author notes.")

text = (MATERIALS / "response_draft.md").read_text(encoding="utf-8")
text = text[text.index("## Reviewer 1"):text.index("## Status of the draft")]
text = text.replace("as explained in response 3.5", "as explained in our reply below about the LCoS correction")
text = text.replace("As detailed in response 3.7", "As detailed in our reply to Reviewer 3's efficiency question")
text = text.replace("see response 3.4", "see the crosstalk discussion below")
lines = text.splitlines()
out = []
i = 0
point = ""
annotations = []

def comment(paragraph):
    return "\n".join("% " + line for line in paragraph.splitlines())

while i < len(lines):
    line = lines[i].strip()
    if not line:
        i += 1
        continue
    if line.startswith("## "):
        reviewer = line[3:]
        if reviewer != "Reviewer 1":
            out.append(r"\clearpage")
        out.append(r"\textbf{" + reviewer + r"}:")
        i += 1
    elif line.startswith("### "):
        point = line[4:].split(" ", 1)[0].rstrip(".")
        out.append(comment("Internal navigation only: " + line[4:]))
        # No topic headings or topic summaries in the rendered response.
        i += 1
    elif line == "$$":
        eq = []
        i += 1
        while i < len(lines) and lines[i].strip() != "$$":
            eq.append(lines[i])
            i += 1
        out.append("\\reply{\n\\[\n" + "\n".join(eq) + "\n\\]\n}")
        i += 1
    elif line.startswith("!["):
        m = re.fullmatch(r"!\[[^\]]*\]\(([^)]+)\)", line)
        name = Path(m[1]).name
        target = "figs/" + (str(Path(name).with_suffix(".pdf")) if name in FIGURES else name)
        i += 1
        while i < len(lines) and not lines[i].strip():
            i += 1
        caption = []
        while i < len(lines) and lines[i].strip():
            caption.append(lines[i].strip())
            i += 1
        width = "100mm" if "lensfree" in target else "160mm"
        out.append(r"\begin{center}" + "\n" +
                   r"\begin{minipage}{160mm}\centering" + "\n" +
                   r"\includegraphics[width=" + width + r",height=.40\textheight,keepaspectratio]{" + target + "}\n" +
                   r"\par\raggedright " + inline(" ".join(caption)) + "\n" +
                   r"\end{minipage}" + "\n" + r"\end{center}")
    elif line.startswith("|"):
        rows = []
        while i < len(lines) and lines[i].strip().startswith("|"):
            cells = [c.strip() for c in lines[i].strip().strip("|").split("|")]
            if not all(re.fullmatch(r":?-+:?", c) for c in cells):
                rows.append(cells)
            i += 1
        spec = "@{}" + ">{\\raggedright\\arraybackslash}X" * len(rows[0]) + "@{}"
        table = [r"\begin{center}", r"\small\renewcommand{\arraystretch}{1.2}",
                 r"\begin{tabularx}{\textwidth}{" + spec + "}", r"\toprule"]
        for n, row in enumerate(rows):
            table.append(" & ".join((r"\textbf{" + inline(c) + "}") if n == 0 else inline(c)
                                    for c in row) + r" \\")
            if n == 0:
                table.append(r"\midrule")
        table += [r"\bottomrule", r"\end{tabularx}", r"\end{center}"]
        out.append("\n".join(table))
    elif line.startswith("> "):
        para = []
        while i < len(lines) and lines[i].strip().startswith("> "):
            para.append(lines[i].strip()[2:])
            i += 1
        out.append(r"\changes{\review{" + inline(" ".join(para)) + "}}")
    else:
        para = []
        while i < len(lines) and lines[i].strip():
            para.append(lines[i].strip())
            i += 1
        p = " ".join(para)
        following = i
        while following < len(lines) and not lines[following].strip():
            following += 1
        if following < len(lines) and lines[following].strip() == "$$":
            out.append(r"\Needspace{10\baselineskip}")
        if p.startswith("**Reviewer:"):
            q = p[len("**Reviewer:**"):].strip().strip('“”"')
            out.append(r"\Needspace{8\baselineskip}")
            out.append(r"\beginreferee \point{" + inline(q) + "}")
        elif p.startswith("**Drafting note"):
            annotations.append((point, p))
            out.append(comment(p))
            # Use the original letter's compact purple internal-note convention.
            if "NEW" in p and point:
                kind = "Adapted from our previous response, with newly drafted material." if "ADAPTED" in p else "Newly drafted response."
                out.append(r"\textcolor{purple}{For internal reference (later delete). " + kind + "}")
        elif p.startswith(("**Required completion", "**Author check", "**Internal note")):
            annotations.append((point, p))
            out.append(comment(p))
            short = ("Author data required: insert image SNR values and their measurement definitions before submission."
                     if p.startswith("**Required completion") else
                     "Author check: confirm the efficiency reference planes and uncertainty before submission.")
            out.append(r"\notdone{" + short + "}")
        elif p.startswith("**Proposed"):
            out.append(r"\Needspace{8\baselineskip}")
            lead = p.replace("**", "").rstrip(":")
            out.append(r"\reply{" + inline(lead) + ":}")
        elif p.startswith("**Table R"):
            out.append(r"\Needspace{.5\textheight}")
            out.append(inline(p))
        else:
            rendered = r"\reply{" + inline(p) + "}"
            if p.startswith("The proposed improvements include"):
                rendered = r"\begin{sloppypar}" + rendered + r"\end{sloppypar}"
            out.append(rendered)

tex = prefix + "\n\n" + "\n\n".join(out) + "\n\n\\end{letter}\n\\end{document}\n"
(DEST / "response_draft.tex").write_text(tex, encoding="utf-8")
(MATERIALS / "draft_annotations.md").write_text(
    "# Detailed drafting annotations\n\nMoved out of the typeset letter; retained as comments in the TeX. "
    "The point numbers below are internal navigation labels, not printed section headings.\n\n" +
    "\n\n".join("## " + (key or "Reviewer 1") + "\n\n" + body for key, body in annotations), encoding="utf-8")

build = MATERIALS / "tmp_pdf" / "letter_build"
build.mkdir(exist_ok=True)
for _ in range(2):
    command = ["pdflatex", "-interaction=nonstopmode", "-halt-on-error", f"-output-directory={build}", "response_draft.tex"]
    proc = subprocess.run(command, cwd=DEST, capture_output=True, text=True, errors="replace")
    if proc.returncode:
        print(proc.stdout[-11000:])
        raise SystemExit(proc.returncode)
shutil.copy2(build / "response_draft.pdf", DEST / "response_draft.pdf")
print("Original StanfordLetterhead template restored; no topic-summary headings.")
for line in proc.stdout.splitlines():
    if any(word in line for word in ["Overfull", "Underfull", "Warning", "Output written"]):
        print(line)

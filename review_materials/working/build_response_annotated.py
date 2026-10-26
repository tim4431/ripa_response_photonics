"""Build the annotated response from Markdown; never edit manuscript sources."""
from pathlib import Path
import re
import subprocess

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

ROOT = Path(__file__).resolve().parent
FIGURES = ROOT / "figures"
FIGURES.mkdir(exist_ok=True)


def schematic():
    plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10,
                         "svg.fonttype": "none"})
    fig, ax = plt.subplots(figsize=(10.8, 4.0))
    fig.patch.set_facecolor("white")
    ax.set(xlim=(-.12, 11.08), ylim=(0, 4))
    ax.axis("off")
    blue, purple, green = "#16628c", "#77519b", "#38745b"

    def box(x, y, w, h, label, color):
        ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.07",
                                  lw=1.2, edgecolor=color, facecolor="white"))
        ax.text(x+w/2, y+h/2, label, ha="center", va="center", color=color,
                fontsize=10, linespacing=1.4)

    def arrow(a, b, color=blue, style="-"):
        ax.add_patch(FancyArrowPatch(a, b, arrowstyle="-|>", mutation_scale=12,
                                    lw=1.5, color=color, linestyle=style))

    ax.text(0.05, 3.82, "FAST PATTERN CONTROL", color=blue, weight="bold", fontsize=11)
    box(.05, 2.2, 1.6, .88, "RF waveform\n(amplitude / phase)", blue)
    box(2.0, 2.2, 2.1, .88, "EOM + amplifier\nand optical filter", blue)
    box(4.48, 2.2, 1.75, .88, "Two RIPAs\nfrequency mapping", blue)
    box(6.63, 2.2, 1.8, .88, "Static LCoS\nphase correction", purple)
    box(8.85, 2.2, 2.0, .88, "Focusing lens\naddressed spots", blue)
    for start, stop in [(1.65, 2.0), (4.1, 4.48), (6.23, 6.63), (8.43, 8.85)]:
        arrow((start, 2.64), (stop, 2.64))
    ax.text(3.05, 3.38, "Programmed optical tones", color=blue, ha="center", fontsize=10)
    ax.text(7.53, 3.38, "Mask held fixed", color=purple, ha="center", fontsize=10)
    ax.text(.05, 1.52, "SEPARATE STABILIZATION", color=green, weight="bold", fontsize=11)
    box(2.0, .46, 4.23, .78, "Auxiliary reference + fringe detector\nfeedback to piezo in the long RIPA", green)
    arrow((5.36, 1.24), (5.36, 2.18), green, "--")
    ax.text(6.73, .88, "Calibration / drift control\ndoes not require LCoS frame updates",
            ha="left", va="center", fontsize=10, color="#555555", linespacing=1.5)
    fig.subplots_adjust(left=.025, right=.985, bottom=.025, top=.98)
    fig.savefig(FIGURES / "new_control_schematic.png", dpi=220)
    fig.savefig(FIGURES / "new_control_schematic.svg")
    plt.close(fig)


def escape(text):
    text = text.translate(str.maketrans({"“": '"', "”": '"', "‘": "'", "’": "'",
                                      "—": "---", "–": "--", "×": r"\(\times\)",
                                      "μ": r"\(\mu\)"}))
    # Protect the few math replacements before ordinary character escaping.
    text = text.replace(r"\(\times\)", "QQTIMESQQ").replace(r"\(\mu\)", "QQMUQQ")
    conversion = {"\\": r"\textbackslash{}", "&": r"\&", "%": r"\%", "$": r"\$",
                  "#": r"\#", "_": r"\_", "{": r"\{", "}": r"\}",
                  "~": r"\textasciitilde{}", "^": r"\textasciicircum{}"}
    text = "".join(conversion.get(c, c) for c in text)
    return text.replace("QQTIMESQQ", r"\(\times\)").replace("QQMUQQ", r"\(\mu\)")


def inline(text):
    """Render the deliberately small Markdown subset used by response_draft.md."""
    pattern = re.compile(r"(\$[^$]+\$|`[^`]+`|\*\*.+?\*\*|\[[^\]]+\]\([^\s)]+\))")
    out = []
    pos = 0
    for m in pattern.finditer(text):
        out.append(escape(text[pos:m.start()]))
        token = m.group()
        if token.startswith("$"):
            out.append(token)
        elif token.startswith("`"):
            out.append(r"\texttt{" + escape(token[1:-1]) + "}")
        elif token.startswith("**"):
            out.append(r"\textbf{" + inline(token[2:-2]) + "}")
        else:
            link = re.fullmatch(r"\[([^\]]+)\]\(([^)]+)\)", token)
            out.append(r"\href{" + link[2] + "}{" + inline(link[1]) + "}")
        pos = m.end()
    out.append(escape(text[pos:]))
    return "".join(out)


VECTOR_FIGURES = {
    "figures/existing_dynamic_operation.png": "../vipa_paper/figs/fig4.pdf",
    "figures/existing_crosstalk_uniformity.png": "../vipa_paper/figs/fig3.pdf",
    "figures/existing_scaling_design.png": "../vipa_paper/figs_supplement/scaling_up_ripa_demo.pdf",
    "figures/existing_lensfree_design.png": "../vipa_paper/figs_supplement/lensfree_demo.pdf",
}


def render_markdown():
    lines = (ROOT / "response_draft.md").read_text(encoding="utf-8").splitlines()
    result, i = [], 0
    while i < len(lines):
        line = lines[i].strip()
        if not line:
            i += 1
            continue
        if line.startswith("# "):
            result.append(r"\begin{center}{\Large\bfseries " + inline(line[2:]) +
                          r"}\end{center}")
            i += 1
        elif line.startswith("## "):
            title = line[3:]
            if title in ("Reviewer 1", "Reviewer 3", "Reviewer 4"):
                result.append(r"\clearpage")
            result.append(r"\section*{" + inline(title) + "}")
            i += 1
        elif line.startswith("### "):
            result.append(r"\Needspace{8\baselineskip}")
            result.append(r"\subsection*{" + inline(line[4:]) + "}")
            i += 1
        elif line == "$$":
            eq = []
            i += 1
            while i < len(lines) and lines[i].strip() != "$$":
                eq.append(lines[i])
                i += 1
            result.append("{\\color{RoyalBlue}\n\\[\n" + "\n".join(eq) + "\n\\]\n}")
            i += 1
        elif line.startswith("!["):
            m = re.fullmatch(r"!\[([^\]]*)\]\(([^)]+)\)", line)
            target = VECTOR_FIGURES.get(m[2], m[2])
            i += 1
            while i < len(lines) and not lines[i].strip():
                i += 1
            cap = []
            if i < len(lines) and lines[i].startswith("**Figure R"):
                while i < len(lines) and lines[i].strip():
                    cap.append(lines[i].strip())
                    i += 1
            result.append(r"\begin{figure}[H]\centering" + "\n" +
                          r"\includegraphics[width=\linewidth,height=.39\textheight,keepaspectratio]{" + target + "}\n" +
                          r"\caption*{" + inline(" ".join(cap)) + "}\n" + r"\end{figure}")
        elif line.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                cells = [c.strip() for c in lines[i].strip().strip("|").split("|")]
                if not all(re.fullmatch(r":?-+:?", c) for c in cells):
                    rows.append(cells)
                i += 1
            count = len(rows[0])
            spec = "@{}" + ">{\\raggedright\\arraybackslash}X"*count + "@{}"
            text = [r"\begin{table}[H]\centering\color{black}",
                    r"\footnotesize\renewcommand{\arraystretch}{1.2}\setlength{\tabcolsep}{4pt}",
                    r"\begin{tabularx}{\linewidth}{" + spec + "}", r"\toprule"]
            for k, cells in enumerate(rows):
                text.append(" & ".join((r"\textbf{" + inline(c) + "}") if k == 0 else inline(c)
                                       for c in cells) + r" \\")
                if k == 0:
                    text.append(r"\midrule")
            text += [r"\bottomrule\end{tabularx}", r"\end{table}"]
            result.append("\n".join(text))
        elif line.startswith("> "):
            para = []
            while i < len(lines) and lines[i].strip().startswith("> "):
                para.append(lines[i].strip()[2:])
                i += 1
            result.append(r"\begin{quote}\color{reviewcolor}" + inline(" ".join(para)) + r"\end{quote}")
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
                result.append(r"\Needspace{11\baselineskip}")
            if p.startswith("**Proposed"):
                result.append(r"\Needspace{9\baselineskip}")
            elif p.startswith("**Table R"):
                result.append(r"\Needspace{.47\textheight}")
            if p.startswith(("**Drafting note", "**Internal note", "**Required completion", "**Author check")):
                result.append(r"\begin{quote}\small\color{notecolor}" + inline(p) + r"\end{quote}")
            elif p.startswith("**Manuscript"):
                result.append("{\\color{black}" + r"\\ ".join(inline(item) for item in para) + "\\par}\n")
            elif p.startswith(("**Reviewer:", "**Proposed", "**Table R", "This draft", "All Reviewer")):
                result.append("{\\color{black}" + inline(p) + "\\par}\n")
            else:
                result.append("{\\color{RoyalBlue}" + inline(p) + "\\par}\n")
    return "\n\n".join(result)


PREAMBLE = r"""\documentclass[11pt,letterpaper]{article}
\usepackage[T1]{fontenc}
\usepackage[utf8]{inputenc}
\usepackage{newtxtext,newtxmath}
\usepackage[margin=.78in,headheight=14pt]{geometry}
\usepackage[dvipsnames]{xcolor}
\usepackage{graphicx,float,caption,booktabs,tabularx,array}
\usepackage{amsmath}
\usepackage{microtype,fancyhdr,needspace}
\usepackage[hypertexnames=false]{hyperref}
\definecolor{reviewcolor}{HTML}{7445A1}
\definecolor{notecolor}{HTML}{555555}
\hypersetup{colorlinks=true,urlcolor=RoyalBlue,linkcolor=RoyalBlue,
pdftitle={Nature Photonics response draft NPHOT-2026-07-01753},pdfauthor={Author working draft}}
\setlength{\parindent}{0pt}
\setlength{\parskip}{.55em}
\setlength{\emergencystretch}{2em}
\captionsetup{font=small,justification=raggedright,singlelinecheck=false}
\pagestyle{fancy}\fancyhf{}
\fancyhead[L]{\small NPHOT-2026-07-01753}
\fancyhead[R]{\small INTERNAL RESPONSE DRAFT}
\fancyfoot[C]{\small\thepage}
\renewcommand{\headrulewidth}{.3pt}
\clubpenalty=10000\widowpenalty=10000
\begin{document}
"""


def main():
    schematic()
    tex = ROOT / "response_draft.tex"
    tex.write_text(PREAMBLE + render_markdown() + "\n\\end{document}\n", encoding="utf-8")
    for _ in range(2):
        proc = subprocess.run(["pdflatex", "-interaction=nonstopmode", "-halt-on-error", tex.name],
                              cwd=ROOT, capture_output=True, text=True, errors="replace")
        if proc.returncode:
            print(proc.stdout[-8000:])
            raise SystemExit(proc.returncode)
    print("Built response_draft.tex, response_draft.pdf and new schematic.")
    for line in proc.stdout.splitlines():
        if any(term in line for term in ["Overfull", "Underfull", "Warning", "Output written"]):
            print(line)


if __name__ == "__main__":
    main()

#!/usr/bin/env python
"""Build the Nature Photonics final-submission package (author checklist C5, D2, G2, J2-J5, K2).

The working files vipa_paper/main.tex and vipa_paper/supplement.tex stay as they are (purple \\review
marks, line numbers, Extended Data floats inside main.tex). This script derives the upload files from
them and writes submission/ (git-ignored). Everything in submission/upload/ is uploaded; nothing else is:

  upload/main.tex                single-file manuscript for upload: no \\review colour, no line numbers,
                                 no comments; sections in the journal's order (main text, end matter,
                                 figure legends, references, Methods, Data/Code Availability,
                                 Methods-only references); Extended Data floats removed (uploaded as
                                 separate files, legends in the Inventory); bibliography pasted from the
                                 .bbl as two lists (main text; Methods and Extended Data)
  upload/Fig1.pdf ... Fig4.pdf   main figures (vector PDF with embedded fonts)
  upload/Extended_Data_Fig1.pdf ... Extended_Data_Fig7.pdf
  upload/Supplementary_Information.pdf  the SI without colour marks and line numbers
  upload/Supplementary_Video_1.mp4, upload/Source_Data_*.zip   copied from the data repository
  upload/Extended_Data_Table1.docx, Extended_Data_Table2.docx, Inventory_of_Supporting_Information.docx
                                 written by make_extended_data_tables.py and make_inventory.py (--docs)
  main_check.pdf                 upload/main.tex compiled, for checking only (not uploaded)
  PACKAGE.md                     the file list with sizes and md5, and the build report
  build/                         intermediate files and LaTeX logs

Usage (from anywhere):
    python review_materials/final_revision/tools/build_submission.py
        [--figures legends|embedded] [--data-repo D:/Codes/Github/ripa_data_and_code]
        [--docs] [--pylib DIR]

--figures legends   (default) the main figures appear as a "Figure legends" section (text only); the
                    images are the separate Fig1-4.pdf files.
--figures embedded  the main figure floats (image + legend) are kept, at the same position.
--docs              also rebuild the Extended Data table .docx files and the Inventory (needs python-docx,
                    e.g. --pylib pointing to a folder where it is installed).
"""
from __future__ import annotations

import argparse
import hashlib
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[3]
PAPER = REPO / "vipa_paper"
TOOLS = Path(__file__).resolve().parent
OUT = REPO / "submission"
UPLOAD = OUT / "upload"
BUILD = OUT / "build"
DATA_REPO = Path("D:/Codes/Github/ripa_data_and_code")

# Printed Extended Data numbers <- labels (CLAUDE.md, "Final revision").
ED_FIG = {"efig:fige7": 1, "efig:fige6": 2, "efig:fige1": 3, "efig:fige2": 4,
          "efig:fige3": 5, "efig:fige4": 6, "efig:fige5": 7}
ED_TAB = {"tab:comparison": 1, "tab:tabe1": 2}
MAIN_FIG = {"fig:fig1": 1, "fig:fig2": 2, "fig:fig3": 3, "fig:fig4": 4}
SOURCE_DATA = ["Source_Data_Fig2.zip", "Source_Data_Fig3.zip", "Source_Data_Fig4.zip",
               "Source_Data_Extended_Data_Fig4.zip", "Source_Data_Extended_Data_Fig5.zip",
               "Source_Data_Extended_Data_Fig6.zip", "Source_Data_Extended_Data_Fig7.zip"]
MAX_UPLOAD_MB = 30.0


def die(msg):
    sys.exit("build_submission: " + msg)


# --------------------------------------------------------------------------- LaTeX text helpers
def _comment_pos(line):
    """Index of the first % that starts a comment (not escaped as \\%), or -1."""
    i = line.find("%")
    while i != -1:
        k, n = i - 1, 0
        while k >= 0 and line[k] == "\\":
            n, k = n + 1, k - 1
        if n % 2 == 0:
            return i
        i = line.find("%", i + 1)
    return -1


def strip_comments(text):
    """Drop comment-only lines; cut end-of-line comments but keep the % (it suppresses the line-end
    space, so the typeset result is unchanged). Runs of blank lines become one blank line."""
    out = []
    for line in text.split("\n"):
        if line.lstrip().startswith("%"):
            continue
        p = _comment_pos(line)
        out.append(line if p < 0 else line[:p + 1])
    return re.sub(r"\n(?:[ \t]*\n){2,}", "\n\n", "\n".join(out))


def find_group(s, i):
    """s[i] == '{'; return the index just past the matching '}'."""
    if s[i] != "{":
        raise ValueError("no group at %d" % i)
    depth, j = 0, i
    while j < len(s):
        c = s[j]
        if c == "\\":
            j += 2
            continue
        if c == "{":
            depth += 1
        elif c == "}":
            depth -= 1
            if depth == 0:
                return j + 1
        j += 1
    raise ValueError("unbalanced braces from %d" % i)


def unwrap(s, macro):
    """Replace every \\macro{X} by X (nested uses included). Returns (text, count)."""
    pat = re.compile(r"\\" + macro + r"(?![A-Za-z@])\s*\{")
    n = 0
    while True:
        m = pat.search(s)
        if not m:
            return s, n
        b = m.end() - 1
        e = find_group(s, b)
        s = s[:m.start()] + s[b + 1:e - 1] + s[e:]
        n += 1


def remove_review_definition(s):
    """Drop the \\review colour definition if it is still there (removed from main.tex on 2026-12-12)."""
    for pat in (r"\\definecolor\{reviewcolor\}\{HTML\}\{[0-9A-Fa-f]+\}[ \t]*\n",
                r"\\newcommand\{\\review\}\[1\]\{\\textcolor\{reviewcolor\}\{#1\}\}[ \t]*\n"):
        s, k = re.subn(pat, "", s)
        if k > 1:
            die("expected at most one match of %r in the preamble, found %d" % (pat, k))
    return s


def take(s, start, end, what):
    """Split s at the unique markers: returns (before, s[start:end-marker], after_end_marker_start)."""
    i = s.find(start)
    if i < 0 or s.find(start, i + 1) >= 0:
        die("marker for %s must occur exactly once: %r" % (what, start))
    j = s.find(end, i + len(start)) if end else len(s)
    if j < 0:
        die("end marker for %s not found: %r" % (what, end))
    return s[:i], s[i:j], s[j:]


def environments(s, names):
    """Yield (start, end, body) of every \\begin{name}...\\end{name} for name in names (no nesting)."""
    pat = re.compile(r"\\begin\{(%s)\}" % "|".join(re.escape(n) for n in names))
    pos = 0
    while True:
        m = pat.search(s, pos)
        if not m:
            return
        endtag = "\\end{%s}" % m.group(1)
        e = s.find(endtag, m.end())
        if e < 0:
            die("unterminated %s" % m.group(0))
        yield m.start(), e + len(endtag), s[m.start():e + len(endtag)]
        pos = e + len(endtag)


def group_after(s, cmd):
    """Content of the first {group} after \\cmd (skipping an optional [..] argument), or None."""
    m = re.search(re.escape(cmd) + r"\s*(?:\[[^\]]*\])?\s*\{", s)
    if not m:
        return None
    e = find_group(s, m.end() - 1)
    return s[m.end():e - 1]


CITE_RE = re.compile(r"\\(?:no)?cite[a-zA-Z]*\*?(?:\[[^\]]*\])*\{([^}]*)\}")


def cite_keys(s):
    keys = []
    for m in CITE_RE.finditer(s):
        for k in m.group(1).split(","):
            k = k.strip()
            if k and k not in keys:
                keys.append(k)
    return keys


# --------------------------------------------------------------------------- main manuscript
def split_main(tex):
    """Cut the cleaned working main.tex into its parts."""
    parts = {}
    pre, rest, _ = take(tex, "\\begin{document}", None, "document")
    parts["preamble"] = pre
    _, front, body = take(rest, "\\begin{document}", "\\maketitle", "front matter")
    parts["front"] = front + "\\maketitle\n"
    body = body[len("\\maketitle"):]
    i = body.find("\\section*{Acknowledgements}")
    j = body.find("\\bibliographystyle{naturemag}")
    k = body.find("\\subsection*{Data Availability}")
    ed0 = body.find("\\section*{Extended Data Figures and Table}")
    m0 = body.find("\\section*{Methods}")
    e0 = body.find("\\end{document}")
    if not (0 < i < j < k < ed0 < m0 < e0):
        die("unexpected section order in main.tex: %s" % [i, j, k, ed0, m0, e0])
    parts["main_text"] = body[:i]
    parts["end_matter"] = body[i:j]
    if not re.match(r"\\bibliographystyle\{naturemag\}\s*\\bibliography\{references\}", body[j:k]):
        die("bibliography block not as expected: %r" % body[j:k][:200])
    # Data / Code Availability run up to the Extended Data counter block
    cnt = body.find("\\renewcommand{\\theequation}{\\arabic{equation}}", k)
    if not (k < cnt < ed0):
        die("Extended Data counter block not found after the availability statements")
    avail = body[k:cnt]
    parts["availability"] = re.sub(r"(\\clearpage|\\newpage|\s)+$", "", avail) + "\n"
    parts["ed_block"] = body[cnt:m0]
    methods = body[m0:e0]
    parts["methods"] = re.sub(r"(\\clearpage|\\newpage|\s)+$", "", methods) + "\n"
    return parts


def main_figures(main_text):
    """Remove the four main figure floats from the main text; return (text, [(n, label, float, caption, path)])."""
    figs, out, pos = [], [], 0
    for a, b, env in environments(main_text, ["figure*", "figure"]):
        label = group_after(env, "\\label")
        cap = group_after(env, "\\caption")
        path = group_after(env, "\\includegraphics")
        if label not in MAIN_FIG or cap is None or path is None:
            die("unexpected float in the main text: label %r" % label)
        figs.append((MAIN_FIG[label], label, env, cap, path))
        out.append(main_text[pos:a])
        pos = b
    out.append(main_text[pos:])
    if sorted(f[0] for f in figs) != [1, 2, 3, 4]:
        die("expected Figs. 1-4 in the main text, found %s" % [f[1] for f in figs])
    return re.sub(r"\n(?:[ \t]*\n){2,}", "\n\n", "".join(out)), sorted(figs)


def ed_items(ed_block, methods):
    """Extended Data floats: [(kind, number, label, path, cite_keys)] in printed order; Table 2 lives in Methods."""
    items = []
    for _, _, env in environments(ed_block, ["figure*", "figure", "table*", "table"]):
        label = group_after(env, "\\label")
        path = group_after(env, "\\includegraphics")
        kind = "table" if env.startswith("\\begin{table") else "figure"
        num = (ED_TAB if kind == "table" else ED_FIG).get(label)
        if num is None:
            die("unknown Extended Data label %r" % label)
        items.append((kind, num, label, path, cite_keys(env)))
    # The block is dropped from the upload file except for its floats: refuse to lose anything else.
    rest = ed_block
    for _, _, env in environments(ed_block, ["figure*", "figure", "table*", "table"]):
        rest = rest.replace(env, "")
    layout = re.compile(r"(\\renewcommand\{\\[a-z]+\}\{.*\}|\\setcounter\{[a-z]+\}\{0\}|\\onecolumngrid|"
                        r"\\twocolumngrid|\\newpage|\\clearpage|\\phantomsection|\\FloatBarrier|"
                        r"\\section\*\{Extended Data Figures and Table\})%?")
    left = [ln.strip() for ln in rest.split("\n") if ln.strip() and not layout.fullmatch(ln.strip())]
    if left:
        die("text outside the floats of the Extended Data block would be lost: %r" % left[:5])
    figs = [it for it in items if it[0] == "figure"]
    if [it[1] for it in figs] != list(range(1, 8)):
        die("Extended Data figures are not in printed order 1-7: %s" % [(it[2], it[1]) for it in figs])
    tab2 = [env for _, _, env in environments(methods, ["table*", "table"]) if "\\label{tab:tabe1}" in env]
    if len(tab2) != 1:
        die("Extended Data Table 2 (tab:tabe1) not found in Methods")
    items.append(("table", 2, "tab:tabe1", None, cite_keys(tab2[0])))
    return items, tab2[0]


def hardcode_ed_refs(s):
    """\\ref{efig:..}/\\ref{tab:..} -> printed numbers (the floats are not in the upload file)."""
    def rep(m):
        lab = m.group(1)
        if lab in ED_FIG:
            return str(ED_FIG[lab])
        if lab in ED_TAB:
            return str(ED_TAB[lab])
        return m.group(0)
    bad = [m.group(0) for m in re.finditer(r"\\ref\{((?:efig|tab):[^}]*)\}", s)
           if not re.search(r"Extended Data (Fig\.|Table)~?\s*$", s[max(0, m.start() - 25):m.start()])]
    if bad:
        die("Extended Data references without 'Extended Data Fig./Table' before them: %s" % bad)
    return re.sub(r"\\ref\{((?:efig|tab):[^}]*)\}", rep, s)


def legend_block(figs, mode):
    if mode == "embedded":
        return "\\section*{Figure legends}\n\n" + "\n\n".join(f[2] for f in figs) + "\n\n"
    out = ["\\section*{Figure legends}", ""]
    for n, label, _, cap, _ in figs:
        cap = cap.strip()
        if not cap.startswith("\\textbf{"):
            die("caption of %s does not start with a bold title" % label)
        e = find_group(cap, len("\\textbf"))
        title, rest = cap[len("\\textbf{"):e - 1].strip(), cap[e:].strip()
        out += ["\\refstepcounter{figure}\\label{%s}%%" % label,
                "\\noindent\\textbf{Fig.~\\thefigure\\ $\\vert$ %s}" % title,
                rest, "\\par\\bigskip", ""]
    return "\n".join(out) + "\n"


def assemble(parts, figs_text, legends, methods_no_tab2, bib_main, bib_methods, nocite):
    pre = parts["preamble"]
    pre = re.sub(r"\\documentclass\[([^\]]*)\]", lambda m: "\\documentclass[%s]" % ",".join(
        o for o in m.group(1).split(",") if o.strip() != "linenumbers"), pre, count=1)
    # Upload file only: revtex4-1 warns about the float package ("Repair the float package", stuck
    # floats) and about hyperref/nameref ("definition of \label has changed"); neither is needed once
    # the floats are out of the file and the journal re-typesets it. url.sty keeps \url line-breakable.
    for pat, rep, what in [(r"(?m)^\\usepackage\{float\}[^\n]*\n", "", "float"),
                           (r"(?m)^\\usepackage\{placeins\}[^\n]*\n", "", "placeins"),
                           (r"(?m)^\\usepackage\[hypertexnames=false\]\{hyperref\}[^\n]*\n", "\\\\usepackage{url}\n", "hyperref"),
                           (r"(?m)^\\hypersetup\{colorlinks=true[^\n]*\n", "", "hypersetup"),
                           (r"(?m)^\\newcommand\{\\Figref\}[^\n]*\n", "", "Figref")]:
        pre, k = re.subn(pat, rep, pre)
        if k != 1:
            die("preamble: expected one %s line, found %d" % (what, k))
    front = parts["front"][len("\\begin{document}"):]
    front, k = re.subn(r"\\date\{\\today\}", r"\\date{}", front)
    if k != 1:
        die("\\date{\\today} not found in the front matter")
    counters = ("\\renewcommand{\\theequation}{\\arabic{equation}}\n"
                "\\renewcommand{\\thetable}{\\arabic{table}}\n\\setcounter{equation}{0}\n")
    doc = [pre, "\\begin{document}", front, figs_text, parts["end_matter"],
           legends, "\\section*{References}\n" + bib_main if bib_main.startswith("\\begin{thebibliography}") else bib_main,
           "\\clearpage\n", counters, methods_no_tab2, parts["availability"]]
    if nocite:
        doc.append("\\nocite{%s}\n" % ",".join(nocite))
    doc += [bib_methods, "\\end{document}\n"]
    s = "\n".join(x.strip("\n") + "\n" for x in doc if x)
    return re.sub(r"\n(?:[ \t]*\n){2,}", "\n\n", s)


# --------------------------------------------------------------------------- LaTeX runs
def run(cmd, cwd, env_extra=None, check=True):
    env = dict(os.environ)
    env.update(env_extra or {})
    p = subprocess.run(cmd, cwd=cwd, env=env, capture_output=True, text=True, errors="replace")
    if check and p.returncode != 0:
        tail = "\n".join((p.stdout + p.stderr).splitlines()[-25:])
        die("%s failed in %s:\n%s" % (" ".join(cmd), cwd, tail))
    return p


def tex_env():
    sep = ";" if os.name == "nt" else ":"
    # "." first: the build folders must never pick up vipa_paper/main.tex or supplement.tex
    return {"TEXINPUTS": "." + sep + str(PAPER) + "//" + sep, "BIBINPUTS": "." + sep + str(PAPER) + sep}


def pdflatex(name, cwd, times=1):
    for _ in range(times):
        run(["pdflatex", "-interaction=nonstopmode", "-halt-on-error", name + ".tex"], cwd, tex_env())


def log_warnings(log_path):
    text = Path(log_path).read_text(encoding="latin-1")
    text = re.sub(r"\n(?=[a-z(])", " ", text)  # re-join wrapped warning lines roughly
    warns = re.findall(r"((?:LaTeX|Package|Class) [^\n]*?Warning[^\n]*)", text)
    over = re.findall(r"(Overfull \\hbox[^\n]*)", text)
    return warns, over


def parse_bbl(bbl):
    head, _, rest = bbl.partition("\\bibitem")
    head = head.replace("\\begin{thebibliography}{", "\\begin{thebibliography}{", 1)
    m = re.match(r"\\begin\{thebibliography\}\{[^}]*\}\n?", head)
    if not m:
        die("unexpected .bbl header")
    preamble = head[m.end():]
    items = []
    for chunk in ("\\bibitem" + rest).split("\\bibitem")[1:]:
        chunk = chunk.replace("\\end{thebibliography}", "").rstrip()
        km = re.match(r"(?:\[[^\]]*\])?\{([^}]*)\}", chunk)
        items.append((km.group(1), "\\bibitem" + chunk))
    return preamble, items


# --------------------------------------------------------------------------- supplement
def build_supplement():
    src = strip_comments((PAPER / "supplement.tex").read_text(encoding="utf-8"))
    src, n = unwrap(src, "review")
    src = re.sub(r"\\usepackage\[mathlines\]\{lineno\}[ \t]*\n", "", src)
    src = re.sub(r"(?m)^\\linenumbers[ \t]*\n", "", src)
    if "\\linenumbers" in src or "lineno" in src or "\\review{" in src:
        die("supplement: line numbers or \\review left")
    d = BUILD / "si"
    d.mkdir(parents=True, exist_ok=True)
    (d / "si_clean.tex").write_text(src, encoding="utf-8", newline="\n")
    pdflatex("si_clean", d)
    run(["bibtex", "si_clean"], d, tex_env())
    pdflatex("si_clean", d, 2)
    shutil.copy2(d / "si_clean.pdf", UPLOAD / "Supplementary_Information.pdf")
    return n, log_warnings(d / "si_clean.log")


# --------------------------------------------------------------------------- package
def md5(p):
    return hashlib.md5(Path(p).read_bytes()).hexdigest()


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--figures", choices=("legends", "embedded"), default="legends")
    ap.add_argument("--data-repo", type=Path, default=DATA_REPO)
    ap.add_argument("--docs", action="store_true", help="also rebuild the Extended Data tables and the Inventory")
    ap.add_argument("--pylib", help="folder that provides python-docx (passed to the docs scripts)")
    args = ap.parse_args()

    BUILD.mkdir(parents=True, exist_ok=True)
    report = []

    # 1. clean the working manuscript
    raw = (PAPER / "main.tex").read_text(encoding="utf-8")
    tex = strip_comments(raw)
    tex, n_review = unwrap(tex, "review")
    tex = remove_review_definition(tex)
    if re.search(r"\\review(?![A-Za-z])", tex):
        die("\\review left after unwrapping")
    report.append("main.tex: %d \\review marks removed, comments removed, line numbers off" % n_review)

    parts = split_main(tex)
    text_wo_figs, figs = main_figures(parts["main_text"])
    items, tab2_env = ed_items(parts["ed_block"], parts["methods"])
    methods = parts["methods"].replace(tab2_env, "")
    for k in ("front", "end_matter", "availability"):
        parts[k] = hardcode_ed_refs(parts[k])
    text_wo_figs, methods = hardcode_ed_refs(text_wo_figs), hardcode_ed_refs(methods)
    figs = [(n, lab, hardcode_ed_refs(env), hardcode_ed_refs(cap), path) for n, lab, env, cap, path in figs]
    legends = legend_block(figs, args.figures)

    # references cited only in the Extended Data items go to the end of the Methods list
    body_keys = cite_keys(parts["front"] + text_wo_figs + parts["end_matter"] + legends + methods + parts["availability"])
    nocite = []
    for it in items:
        nocite += [k for k in it[4] if k not in body_keys and k not in nocite]
    report.append("references cited only in Extended Data items (end of the Methods list): %s" % (nocite or "none"))

    # 2. first pass with BibTeX to get the .bbl in citation order
    pass1 = assemble(parts, text_wo_figs, legends, methods,
                     "\\bibliographystyle{naturemag}\n\\bibliography{references}\n", "", nocite)
    (BUILD / "nphot_main.tex").write_text(pass1, encoding="utf-8", newline="\n")
    pdflatex("nphot_main", BUILD)
    run(["bibtex", "nphot_main"], BUILD, tex_env())
    preamble, bib = parse_bbl((BUILD / "nphot_main.bbl").read_text(encoding="utf-8"))
    main_keys = cite_keys(parts["front"] + text_wo_figs + parts["end_matter"] + legends)
    if [k for k, _ in bib[:len(main_keys)]] != main_keys:
        die("the first .bbl entries are not the main-text citations in order")
    n_main = len(main_keys)
    report.append("references: %d main text + %d Methods/Extended Data (numbered %d-%d)"
                  % (n_main, len(bib) - n_main, n_main + 1, len(bib)))

    # 3. final file with the bibliography pasted in (two lists, continuous numbering)
    bib_main = ("\\begin{thebibliography}{%d}\n%s\n%s\n\\end{thebibliography}\n"
                % (len(bib), preamble.strip("\n"), "\n\n".join(t for _, t in bib[:n_main])))
    # second list: numbering continues (NAT@ctr); the group stops revtex from writing a second
    # \label{LastBibItem} (duplicate-label warning). The .bbl preamble (\urlprefix, \bibinfo, ...) is
    # local to each list, so it is repeated.
    bib_meth = ("\\section*{Methods references}\n\\begingroup\\renewcommand{\\label}[1]{}\n"
                "\\begin{thebibliography}{%d}\n\\setcounter{NAT@ctr}{%d}\n%s\n%s\n\\end{thebibliography}\n\\endgroup\n"
                % (len(bib), n_main, preamble.strip("\n"), "\n\n".join(t for _, t in bib[n_main:])))
    final = assemble(parts, text_wo_figs, legends, methods, bib_main, bib_meth, [])
    for bad in ("\\bibliography{", "\\bibliographystyle", "\\review", "linenumbers", "efig:", "\\input{", "\\include{"):
        if bad in final:
            die("final main.tex still contains %r" % bad)
    if UPLOAD.exists():
        shutil.rmtree(UPLOAD)
    UPLOAD.mkdir(parents=True)
    for f in OUT.glob("main*.*"):
        f.unlink()
    (BUILD / "final").mkdir(exist_ok=True)
    (BUILD / "final" / "nphot_main.tex").write_text(final, encoding="utf-8", newline="\n")
    pdflatex("nphot_main", BUILD / "final", 3)
    shutil.copy2(BUILD / "final" / "nphot_main.tex", UPLOAD / "main.tex")
    shutil.copy2(BUILD / "final" / "nphot_main.pdf", OUT / "main_check.pdf")
    warns, over = log_warnings(BUILD / "final" / "nphot_main.log")
    report.append("main.tex compiled (pdflatex x3, no BibTeX): %d warnings, %d overfull boxes" % (len(warns), len(over)))
    report += ["    " + w for w in warns]

    # citation numbers of the final file must match the BibTeX order
    aux = (BUILD / "final" / "nphot_main.aux").read_text(encoding="latin-1")
    nums = dict(re.findall(r"\\bibcite\{([^}]*)\}\{(?:\{)?(\d+)", aux))
    wrong = [(k, nums.get(k)) for i, (k, _) in enumerate(bib) if nums.get(k) != str(i + 1)]
    if wrong:
        die("reference numbering differs from the BibTeX order: %s" % wrong[:10])
    report.append("reference numbers 1-%d verified against the BibTeX order" % len(bib))

    # 4. figures
    for n, lab, _, _, path in figs:
        src = PAPER / path
        shutil.copy2(src if src.suffix else src.with_suffix(".pdf"), UPLOAD / ("Fig%d.pdf" % n))
    for kind, n, lab, path, _ in items:
        if kind == "figure":
            src = PAPER / path
            shutil.copy2(src if src.suffix else src.with_suffix(".pdf"), UPLOAD / ("Extended_Data_Fig%d.pdf" % n))

    # 5. Supplementary Information
    n_si, (si_warn, si_over) = build_supplement()
    report.append("Supplementary_Information.pdf: %d \\review marks removed, line numbers off; %d warnings"
                  % (n_si, len(si_warn)))
    report += ["    " + w for w in si_warn]

    # 6. files from the data repository
    for name in SOURCE_DATA:
        shutil.copy2(args.data_repo / "source_data" / name, UPLOAD / name)
    shutil.copy2(args.data_repo / "supplementary_video_1" / "Supplementary_Video_1.mp4", UPLOAD / "Supplementary_Video_1.mp4")

    # 7. Extended Data tables and Inventory
    if args.docs:
        extra = ["--pylib", args.pylib] if args.pylib else []
        py = [sys.executable, "-I"]
        run(py + [str(TOOLS / "make_extended_data_tables.py"), "--aux", str(BUILD / "final" / "nphot_main.aux"),
                  "--out", str(UPLOAD)] + extra, REPO)
        run(py + [str(TOOLS / "make_inventory.py")] + extra, REPO)
        report.append("Extended Data tables and Inventory rebuilt (Table 1 citation numbers from the final main.aux)")

    # 7b. Third Party Rights Table (filled by make_third_party_table.py from Nature's template; checklist J7)
    tprt = REPO / "review_materials" / "final_revision" / "Third_Party_Rights_Table.docx"
    if tprt.exists():
        shutil.copy2(tprt, UPLOAD / tprt.name)
        report.append("Third Party Rights Table copied (%s)" % tprt.name)

    # 8. inventory of the package
    rows = []
    for f in sorted(UPLOAD.iterdir()):
        if f.is_file():
            mb = f.stat().st_size / 1e6
            flag = "  > %.0f MB!" % MAX_UPLOAD_MB if mb > MAX_UPLOAD_MB else ""
            rows.append("| `%s` | %.2f MB%s | `%s` |" % (f.name, mb, flag, md5(f)))
    (OUT / "PACKAGE.md").write_text(
        "# Submission package (generated by build_submission.py)\n\n"
        "Built from vipa_paper/main.tex and supplement.tex; do not edit these files by hand, rerun the script.\n"
        "Upload every file in `upload/` and nothing else; `main_check.pdf` is upload/main.tex compiled, for checking.\n\n"
        "## Build report\n\n```\n" + "\n".join(report) +
        "\n```\n\n## Files in upload/\n\n| File | Size | md5 |\n| --- | --- | --- |\n" + "\n".join(rows) + "\n",
        encoding="utf-8", newline="\n")
    print("\n".join(report))
    print("\nwrote %s" % OUT)


if __name__ == "__main__":
    main()

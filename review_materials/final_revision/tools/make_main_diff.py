"""PDF diff (latexdiff) of vipa_paper/main.tex between a base commit and the working file.

usage (vipa env python, from the repository root):
    python review_materials/final_revision/tools/make_main_diff.py [--base 52aae5a] [--out DIR]

Default base 52aae5a (2026-11-09) is the manuscript as revised for the referees, i.e. the last state
before the final revision started (a38b32d, 2026-12-04). Both versions are comment-stripped and the
base's \\review{} marks are unwrapped, so the diff shows only the final-revision changes (green =
added, light red struck-through = removed; no wavy underline). Writes DIR/old.tex, DIR/new.tex,
DIR/main_diff.tex and
DIR/main_diff_<base>_to_<head>.pdf (default DIR: review_materials/final_revision/diff).
The PDF is compiled with the working figures and references.bib from vipa_paper/.
"""
import argparse, os, re, subprocess, sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_submission as bs  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("--base", default="52aae5a")
ap.add_argument("--out", default=str(REPO / "review_materials/final_revision/diff"))
a = ap.parse_args()
out = Path(a.out)
out.mkdir(parents=True, exist_ok=True)


def git(*args):
    return subprocess.run(["git", "-C", str(REPO)] + list(args), capture_output=True, text=True,
                          encoding="utf-8", check=True).stdout


old = bs.strip_comments(git("show", "%s:vipa_paper/main.tex" % a.base))
old, n = bs.unwrap(old, "review")
old = bs.remove_review_definition(old)
new = bs.strip_comments((REPO / "vipa_paper/main.tex").read_text(encoding="utf-8"))


def defs_to_preamble(s):
    """Move \\def / \\newcommand lines that sit after \\begin{document} into the preamble: latexdiff
    otherwise marks them up as text (it garbled \\def\\ripa, which moved between the versions).
    \\renewcommand lines stay where they are: they are position-dependent (e.g. the switch to
    'Extended Data Fig.' before the Extended Data section; moving it labelled the main figures too)."""
    i = s.index("\\begin{document}")
    pre, body = s[:i], s[i:]
    moved = re.findall(r"^[ \t]*\\(?:def\\[A-Za-z@]+|newcommand\{?\\[A-Za-z@]+\}?)[^\n]*\n", body, re.M)
    for m in moved:
        body = body.replace(m, "", 1)
    return pre + "".join(m.strip() + "\n" for m in moved) + body


old, new = defs_to_preamble(old), defs_to_preamble(new)
head = git("rev-parse", "--short", "HEAD").strip()
dirty = bool(git("status", "--porcelain", "--", "vipa_paper/main.tex").strip())
(out / "old.tex").write_text(old, encoding="utf-8", newline="\n")
(out / "new.tex").write_text(new, encoding="utf-8", newline="\n")
print("base %s: %d \\review marks unwrapped; new = working main.tex (HEAD %s%s)" % (a.base, n, head, ", modified" if dirty else ""))

# latexdiff: whole-formula math markup and no markup inside the bibliography/labels keeps revtex happy
cmd = ["latexdiff", "--encoding=utf8", "--math-markup=whole", "--disable-citation-markup",
       "--append-safecmd=ripa,equalcontrib", "--exclude-textcmd=footnotetext,thanks", "old.tex", "new.tex"]
res = subprocess.run(cmd, cwd=out, capture_output=True, text=True, encoding="utf-8")
if res.returncode != 0:
    sys.exit("latexdiff failed:\n" + res.stderr[-2000:])


def recolor(tex):
    """Author's style (2026-12-14): added text in green, removed text in light red with a straight
    strike-through; no wavy underline. Only the %DIF PREAMBLE lines are changed."""
    lines = tex.split("\n")
    for k, ln in enumerate(lines):
        if not ln.rstrip().endswith("%DIF PREAMBLE"):
            continue
        ln = ln.replace(r"\color{blue}\uwave{#1}", r"\color{DIFaddcolor}#1")
        ln = ln.replace(r"[\color{blue}\uwave]", r"[\color{DIFaddcolor}]")
        ln = ln.replace(r"\color{blue}", r"\color{DIFaddcolor}")
        ln = ln.replace(r"\color{red}", r"\color{DIFdelcolor}")
        ln = ln.replace(r"\color[rgb]{1,0,0}", r"\color{DIFdelcolor}")
        if r"\definecolor{BLUE}" in ln:
            # revtex uppercases section titles, colour names included: define both spellings
            for c in (ADD_COLOR, DEL_COLOR, ADD_COLOR.replace("DIFaddcolor", "DIFADDCOLOR"),
                      DEL_COLOR.replace("DIFdelcolor", "DIFDELCOLOR")):
                ln += "\n" + c + " %DIF PREAMBLE"
        lines[k] = ln
    out = "\n".join(lines)
    if "DIFaddcolor}{rgb}" not in out or r"\uwave{#1}" in out:
        sys.exit("recolor: latexdiff preamble not as expected")
    return out


ADD_COLOR = r"\definecolor{DIFaddcolor}{rgb}{0.10,0.60,0.25}"   # green
DEL_COLOR = r"\definecolor{DIFdelcolor}{rgb}{0.93,0.42,0.42}"   # light red
(out / "main_diff.tex").write_text(recolor(res.stdout), encoding="utf-8", newline="\n")

env = dict(os.environ)
paper = str(REPO / "vipa_paper")
env["TEXINPUTS"] = paper + "//;" + env.get("TEXINPUTS", "")
env["BIBINPUTS"] = paper + ";" + env.get("BIBINPUTS", "")
env["BSTINPUTS"] = paper + ";" + env.get("BSTINPUTS", "")
r = subprocess.run(["latexmk", "-pdf", "-interaction=nonstopmode", "-f", "main_diff.tex"], cwd=out, env=env,
                   capture_output=True, text=True, encoding="utf-8", errors="replace")
log = (out / "main_diff.log").read_text(encoding="utf-8", errors="replace") if (out / "main_diff.log").exists() else ""
errors = re.findall(r"^! .*", log, re.M)
pdf = out / "main_diff.pdf"
if not pdf.exists():
    sys.exit("no PDF; first errors:\n" + "\n".join(errors[:10]))
final = out / ("main_diff_%s_to_%s%s.pdf" % (a.base, head, "-dirty" if dirty else ""))
os.replace(pdf, final)  # one copy only (the PDF is ~22 MB with the figures)
pages = re.search(r"Output written on .*?\((\d+) pages", log)
print("wrote %s (%s pages); LaTeX errors: %d" % (final, pages.group(1) if pages else "?", len(errors)))
for e in errors[:10]:
    print("  ", e)

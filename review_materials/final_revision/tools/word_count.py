"""Word count of the main manuscript (vipa_paper/main.tex), part by part.

usage (repository root, vipa env python):
    python review_materials/final_revision/tools/word_count.py [--tex FILE] [--texcount] [--pdf [FILE]]
                                                                [--show PART] [--json]

The editor's checklist (C4) asks that the revised manuscript does not exceed 3000 words. Nature Photonics
defines the Article limit as "Main text - up to 3,000 words, excluding abstract, Methods, references and
figure legends" (https://www.nature.com/nphoton/content), i.e. Introduction + Results + Discussion. This
script counts every part of main.tex separately:

    title, abstract, main text (Introduction + Results + Discussion; headings reported apart),
    main figure legends, end matter (Acknowledgements ... Competing Interests),
    Data/Code Availability, Methods, Extended Data legends and table captions.

Counting rules (the "Word" count, meant to match Microsoft Word on the typeset text):
  * comments and the \\review marks are removed; argument-free text macros defined with \\def or
    \\newcommand anywhere in the file (e.g. \\ripa) are expanded; footnote texts set with \\footnotetext
    (the equal-contribution note) are not counted;
  * figure and table floats are taken out of the running text; their captions are counted as legends;
  * citations count 0 words (the superscript numbers stick to the preceding word);
  * \\ref and \\eqref count as a number ("Fig.~\\ref{fig:fig2}\\textbf{a}" -> "Fig. Na" = 2 words);
  * each inline formula counts as one word, glued to adjacent text as typeset ("$80\\times80$~array" ->
    2 words); display equations count 0 words (their number is reported);
  * a word is a whitespace-separated token with at least one letter or digit: hyphenated and
    slash-joined words count once, a lone dash or bracket does not count.
--show PART prints the text that was counted (references appear as N, formulas as M).

Cross-checks:
  --texcount  runs TeXcount (TeX Live) on the same, macro-expanded parts. TeXcount counts formulas apart and
              does not count \\ref numbers; a panel letter after a reference ("Fig. 2a") and formulas glued to
              text make its text + formula sum differ from the Word count by a few tens of words.
  --pdf       counts the main-text words in the compiled upload check PDF (default submission/main_check.pdf,
              written by build_submission.py): from below the end of the abstract to the Acknowledgements
              heading, body-size text only (headings, footnotes, sub- and superscripts left out), bracketed
              citation numbers removed, line-end hyphenation rejoined. Typeset formulas break into several
              tokens ("phi = j x T"), so this count runs about 1% above the Word count. In the upload file the
              figure legends sit in their own section, so the region holds the main text only. Rebuild the
              package first if main.tex changed.
"""
from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
import tempfile
from collections import Counter
from pathlib import Path

TOOLS = Path(__file__).resolve().parent
sys.path.insert(0, str(TOOLS))
import build_submission as bs  # noqa: E402  (split_main, main_figures, strip_comments, unwrap, ...)

REPO = bs.REPO
TEXCOUNT_RE = {
    "text": r"Words in text:\s*(\d+)",
    "headers": r"Words in headers:\s*(\d+)",
    "captions": r"Words outside text \(captions, etc\.\):\s*(\d+)",
    "inline_math": r"Number of math inlines:\s*(\d+)",
    "display_math": r"Number of math displayed:\s*(\d+)",
}

UNWRAP = ["textbf", "textit", "emph", "textrm", "textsf", "texttt", "textsc", "textup", "textnormal",
          "text", "mbox", "hbox", "textsuperscript", "textsubscript", "uline", "underline", "mathrm"]
DROP_WITH_ARG = ["label", "nocite", "vspace", "vspace*", "hspace", "hspace*", "includegraphics",
                 "bibliographystyle", "bibliography", "hypertarget", "phantom", "footnotetext"]
SECTION = r"\\(?:section|subsection|subsubsection|paragraph)\*?"
DISPLAY_ENVS = ["equation", "equation*", "align", "align*", "eqnarray", "eqnarray*", "gather", "gather*",
                "multline", "multline*", "displaymath"]


# ----------------------------------------------------------------------------------------------- LaTeX
def text_macros(src: str) -> dict:
    """Argument-free text macros: \\def\\name{...} and \\newcommand{\\name}{...} (anywhere in the file)."""
    macros = {}
    for m in re.finditer(r"\\def\\([A-Za-z]+)\s*\{", src):
        e = bs.find_group(src, m.end() - 1)
        macros[m.group(1)] = src[m.end():e - 1]
    for m in re.finditer(r"\\(?:re)?newcommand\*?\s*\{?\\([A-Za-z]+)\}?\s*\{", src):
        e = bs.find_group(src, m.end() - 1)
        macros[m.group(1)] = src[m.end():e - 1]
    # keep only plain-text macros (no #1 arguments, no commands inside)
    return {k: v for k, v in macros.items() if "#" not in v and "\\" not in v and len(v) < 200}


def expand_macros(s: str, macros: dict) -> str:
    for name, val in macros.items():
        s = re.sub(r"\\" + name + r"(?![A-Za-z])(\s*\{\})?", lambda _m: val, s)
    return s


def drop_group_cmd(s: str, cmd: str, repl: str = "", nargs: int = 1) -> str:
    """Remove \\cmd[opt]{arg}...{arg} (nargs mandatory groups)."""
    pat = re.compile(r"\\" + re.escape(cmd) + r"(?![A-Za-z])\s*(\[[^\]]*\])?\s*\{")
    while True:
        m = pat.search(s)
        if not m:
            return s
        e = bs.find_group(s, m.end() - 1)
        for _ in range(nargs - 1):
            n = re.match(r"\s*\{", s[e:])
            if not n:
                break
            e = bs.find_group(s, e + n.end() - 1)
        s = s[:m.start()] + repl + s[e:]


def take_display_math(s: str):
    n = 0
    for env in DISPLAY_ENVS:
        pat = re.compile(r"\\begin\{" + re.escape(env) + r"\}.*?\\end\{" + re.escape(env) + r"\}", re.S)
        s, k = pat.subn(" ", s)
        n += k
    s, k = re.subn(r"\\\[.*?\\\]", " ", s, flags=re.S)
    n += k
    s, k = re.subn(r"\$\$.*?\$\$", " ", s, flags=re.S)
    n += k
    return s, n


def headings(s: str):
    """Remove sectioning commands; return (text, [heading texts])."""
    out = []
    pat = re.compile(SECTION + r"\s*\{")
    while True:
        m = pat.search(s)
        if not m:
            return s, out
        e = bs.find_group(s, m.end() - 1)
        out.append(s[m.end():e - 1])
        s = s[:m.start()] + "\n\n" + s[e:]


def to_plain(s: str):
    """LaTeX -> plain text for counting. Returns (text, n_inline_math, n_display_math, n_refs)."""
    s, n_disp = take_display_math(s)
    s = drop_group_cmd(s, "renewcommand", nargs=2)
    for c in DROP_WITH_ARG:
        s = drop_group_cmd(s, c)
    # citations: the superscript sticks to the preceding word, so the tie/space before it goes too
    s = re.sub(r"(?:~|[ \t]+)?\\cite[pt]?\s*(\[[^\]]*\])?\s*\{[^}]*\}", "", s)
    n_ref = len(re.findall(r"\\(?:eq|auto|c|C)?ref\s*\{", s))
    s = re.sub(r"\\(?:eq|auto|c|C)?ref\s*\{[^}]*\}", "N", s)
    # inline math -> one letter (keeps the gluing to neighbouring characters)
    n_inl = 0

    def inl(_m):
        nonlocal n_inl
        n_inl += 1
        return "M"
    s = re.sub(r"(?<!\\)\$(?!\$)(.+?)(?<!\\)\$", inl, s, flags=re.S)
    s = re.sub(r"\\\((.+?)\\\)", inl, s, flags=re.S)
    for c in UNWRAP:
        s, _ = bs.unwrap(s, c)
    s = re.sub(r"\\footnote\s*\{", " {", s)                   # footnote text counts as text
    s = re.sub(r"\\begin\{[^}]*\}(\[[^\]]*\])?|\\end\{[^}]*\}", " ", s)
    s = re.sub(r"\\item\s*(\[[^\]]*\])?", " ", s)
    s = re.sub(r"\\(?:,|;|:|!| |quad|qquad|newline|linebreak|par|noindent|centering|clearpage|newpage|\\)(?![A-Za-z])", " ", s)
    # accents: symbol accents, or a one-letter accent command that is not the start of a longer name
    s = re.sub(r"\\(?:[`'^\"~=.]|[uvHtcdbrk](?![A-Za-z]))\s*\{?([A-Za-z])\}?", r"\1", s)
    s = re.sub(r"\\([&%#_$])", r"\1", s)                      # escaped symbols are characters
    s = re.sub(r"\\[A-Za-z@]+\*?", "", s)                     # any remaining command name
    s = s.replace("~", " ").replace("{", "").replace("}", "").replace("``", "").replace("''", "")
    return s, n_inl, n_disp, n_ref


def count_words(plain: str) -> int:
    return sum(1 for tok in plain.split() if re.search(r"[A-Za-z0-9]", tok))


# ----------------------------------------------------------------------------------------------- parts
def parts_of(tex_path: Path):
    raw = tex_path.read_text(encoding="utf-8")
    src, _ = bs.unwrap(raw, "review")
    src = bs.remove_review_definition(bs.strip_comments(src))
    macros = text_macros(src)              # whole file: \ripa is defined after \begin{document}
    p = bs.split_main(src)
    out = {}
    out["title"] = bs.group_after(p["front"], "\\title") or ""
    a = re.search(r"\\begin\{abstract\}(.*?)\\end\{abstract\}", p["front"], re.S)
    out["abstract"] = a.group(1) if a else ""
    body, figs = bs.main_figures(p["main_text"])
    for env in ("table", "table*"):                          # no tables expected in the main text
        if "\\begin{%s}" % env in body:
            raise SystemExit("unexpected table float in the main text")
    out["main_text"] = body
    out["figure_legends"] = "\n\n".join(f[3] for f in figs)
    out["end_matter"] = p["end_matter"]
    out["availability"] = p["availability"]
    methods = p["methods"]
    m_caps = [bs.group_after(env, "\\caption") or "" for _a, _b, env in bs.environments(methods, ["table", "table*"])]
    m_body = methods
    for a0, b0, _env in reversed(list(bs.environments(methods, ["table", "table*", "figure", "figure*"]))):
        m_body = m_body[:a0] + m_body[b0:]
    out["methods"] = m_body
    ed_caps = [bs.group_after(env, "\\caption") or ""
               for _a, _b, env in bs.environments(p["ed_block"], ["figure", "figure*", "table", "table*"])]
    out["extended_data_legends"] = "\n\n".join(ed_caps + m_caps)
    return {k: expand_macros(v, macros) for k, v in out.items()}


def word_counts(parts: dict) -> dict:
    res = {}
    for name, tex in parts.items():
        text, heads = headings(tex)
        plain, n_inl, n_disp, n_ref = to_plain(text)
        h_plain = " ".join(to_plain(h)[0] for h in heads)
        res[name] = {"words": count_words(plain), "heading_words": count_words(h_plain), "headings": len(heads),
                     "inline_math": n_inl, "display_math": n_disp, "refs": n_ref, "plain": plain}
    return res


# ----------------------------------------------------------------------------------------------- TeXcount
def texcount(tex: str) -> dict:
    with tempfile.TemporaryDirectory() as d:
        f = Path(d) / "part.tex"
        f.write_text("\\documentclass{article}\n\\begin{document}\n" + tex + "\n\\end{document}\n", encoding="utf-8")
        r = subprocess.run(["texcount", "-q", "-utf8", str(f)], capture_output=True, text=True, encoding="utf-8")
    out = {}
    for k, pat in TEXCOUNT_RE.items():
        m = re.search(pat, r.stdout)
        out[k] = int(m.group(1)) if m else None
    return out


# ----------------------------------------------------------------------------------------------- PDF
def pdf_main_text_words(pdf: Path, abstract_plain: str):
    """Main-text words of the compiled upload PDF. Returns (words, excluded small-font words)."""
    import fitz  # PyMuPDF
    doc = fitz.open(str(pdf))
    # body font size = most common span size by character count over the document
    sizes = Counter()
    for page in doc:
        for b in page.get_text("dict")["blocks"]:
            for ln in b.get("lines", []):
                for sp in ln["spans"]:
                    sizes[round(sp["size"], 1)] += len(sp["text"].strip())
    body = sizes.most_common(1)[0][0]

    seq = []                       # (page, y0, y1, raw line text, body-size text) in reading order
    for pno, page in enumerate(doc):
        mid = page.rect.width / 2
        lines = []
        for b in page.get_text("dict")["blocks"]:
            for ln in b.get("lines", []):
                raw = "".join(sp["text"] for sp in ln["spans"])
                if not raw.strip():
                    continue
                parts, prev_x1 = [], None
                for sp in ln["spans"]:
                    if sp["size"] < body - 0.5 or not sp["text"]:
                        continue                     # sub/superscripts, footnotes, 9 pt headings
                    if prev_x1 is not None and sp["bbox"][0] - prev_x1 > 1.0 and not parts[-1].endswith(" ") \
                            and not sp["text"].startswith(" "):
                        parts.append(" ")            # a dropped span or a gap separates the neighbours
                    parts.append(sp["text"])
                    prev_x1 = sp["bbox"][2]
                x0, y0, x1, y1 = ln["bbox"]
                full = x1 - x0 > 0.6 * page.rect.width
                col = -1 if full else (0 if x0 < mid else 1)
                lines.append((max(col, 0), y0, y1, raw, "".join(parts)))
        lines.sort(key=lambda t: (t[0], t[1]))
        seq.extend((pno, y0, y1, raw, txt) for _c, y0, y1, raw, txt in lines)

    # start: below the line on which the abstract ends (letters and digits only, so that line breaks and
    # hyphenation inside the last words do not matter); on that page only lines below it count
    def key(s):
        return re.sub(r"[^a-z0-9]", "", s.lower())
    tail = key(" ".join([w for w in abstract_plain.split() if re.search(r"[A-Za-z]", w)][-8:]))
    flat, owner = [], []
    for i, t in enumerate(seq):
        k = key(t[3])
        flat.append(k)
        owner.extend([i] * len(k))
    pos = "".join(flat).find(tail)
    if pos < 0:
        raise SystemExit("PDF: end of the abstract not found")
    i_abs = owner[pos + len(tail) - 1]
    p_abs, y_abs = seq[i_abs][0], seq[i_abs][2]
    last = next((i for i in range(i_abs + 1, len(seq)) if re.match(r"^\s*acknowledge?ments\s*$", seq[i][3].strip(), re.I)), None)
    if last is None:
        raise SystemExit("PDF: Acknowledgements heading not found after the abstract")
    region = [t for t in seq[i_abs + 1:last] if not (t[0] == p_abs and t[1] < y_abs)]
    small = sum(count_words(t[3]) for t in region if not t[4].strip())
    text_lines = [t[4] for t in region if t[4].strip() and not re.fullmatch(r"\s*\d+\s*", t[4])]
    # rejoin line-end hyphenation, then drop bracketed citation groups ([1], [2-4], [5, 6], across line breaks)
    joined = ""
    for ln in text_lines:
        ln = ln.strip()
        if joined.endswith("-") and re.search(r"[A-Za-z]-$", joined) and ln[:1].isalpha():
            joined = joined[:-1] + ln if ln[:1].islower() else joined + ln
        else:
            joined = (joined + " " + ln) if joined else ln
    joined = re.sub(r"\[\s*\d+(?:\s*[,\u2013\u2014-]\s*\d+)*\s*\]", "", joined)
    return count_words(joined), small


# ----------------------------------------------------------------------------------------------- main
ORDER = ["title", "abstract", "main_text", "figure_legends", "end_matter", "availability", "methods",
         "extended_data_legends"]
LABEL = {"title": "Title", "abstract": "Abstract", "main_text": "Main text (Introduction, Results, Discussion)",
         "figure_legends": "Main figure legends (Figs. 1-4)", "end_matter": "End matter (Acknowledgements ... Competing Interests)",
         "availability": "Data and Code Availability", "methods": "Methods (text, without Extended Data Table 2)",
         "extended_data_legends": "Extended Data legends + table captions"}


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--tex", type=Path, default=REPO / "vipa_paper" / "main.tex")
    ap.add_argument("--texcount", action="store_true", help="cross-check with TeXcount")
    ap.add_argument("--pdf", nargs="?", const=REPO / "submission" / "main_check.pdf", type=Path,
                    help="cross-check on the compiled upload check PDF")
    ap.add_argument("--show", choices=ORDER, help="print the plain text that was counted for one part")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()

    parts = parts_of(args.tex)
    wc = word_counts(parts)
    if args.show:
        print(wc[args.show]["plain"])
        return
    tc = {k: texcount(parts[k]) for k in ORDER} if args.texcount else {}
    pdf = pdf_main_text_words(args.pdf, wc["abstract"]["plain"]) if args.pdf else None
    if args.json:
        print(json.dumps({"word": {k: {kk: vv for kk, vv in v.items() if kk != "plain"} for k, v in wc.items()},
                          "texcount": tc, "pdf_main_text": pdf}, indent=1))
        return

    try:
        shown = args.tex.resolve().relative_to(REPO)
    except ValueError:
        shown = args.tex
    print("Word count of %s\n" % shown)
    hdr = "%-56s %7s %9s %7s %7s" % ("Part", "words", "headings", "inline", "display")
    print(hdr + ("   TeXcount: text  head  inline" if tc else ""))
    print("-" * len(hdr) + ("-" * 32 if tc else ""))
    for k in ORDER:
        v = wc[k]
        line = "%-56s %7d %9s %7d %7d" % (LABEL[k], v["words"], v["heading_words"] or "", v["inline_math"], v["display_math"])
        if tc:
            t = tc[k]
            line += "   %14s %5s %7s" % (t["text"], t["headers"], t["inline_math"])
        print(line)
    mt = wc["main_text"]
    print("\nMain text (the journal's 3,000-word count): %d words; with the %d headings: %d." % (
        mt["words"], mt["headings"], mt["words"] + mt["heading_words"]))
    print("For reference: + abstract %d;  + figure legends %d;  + abstract + legends %d." % (
        mt["words"] + wc["abstract"]["words"], mt["words"] + wc["figure_legends"]["words"],
        mt["words"] + wc["abstract"]["words"] + wc["figure_legends"]["words"]))
    if tc:
        t = tc["main_text"]
        print("TeXcount main text: %d text words + %d inline formulas (formulas and \\ref numbers counted apart)." % (
            t["text"], t["inline_math"]))
    if pdf:
        print("PDF main text (%s): %d words (typeset formulas split into several tokens); %d words in "
              "headings and other small-font lines left out." % (args.pdf.name, pdf[0], pdf[1]))


if __name__ == "__main__":
    main()

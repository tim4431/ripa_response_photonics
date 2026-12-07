#!/usr/bin/env python
"""Self-check of the generated Extended Data tables and the Inventory.

Reopens submission/Extended_Data_Table{1,2}.docx and
submission/Inventory_of_Supporting_Information.docx, prints their text and
compares it with
  (a) an independent regex de-TeX of the LaTeX source (table cells, bold), and
  (b) the rendered vipa_paper/main.pdf (captions and table cells, via PyMuPDF).
Comparison ignores whitespace and hyphen/minus characters (line-break
hyphenation in the PDF).  Exit status 1 if anything does not match.

    python review_materials/final_revision/tools/check_submission_docs.py [--pylib DIR]
"""
from __future__ import annotations

import argparse
import difflib
import re
import sys
import unicodedata
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))  # also under python -I
import latex_word as lw  # noqa: E402
import make_extended_data_tables as mt  # noqa: E402

W = lw.W_NS
PROBLEMS: list[str] = []


def norm(s: str) -> str:
    s = unicodedata.normalize('NFKC', s)
    for a, b in (('∼', '~'), ('⋅', '·'), ('“', '"'), ('”', '"'), ('‘', "'"), ('’', "'"),
                 ('µ', 'μ'), ('ϕ', 'φ'), ('◦', '°')):
        s = s.replace(a, b)
    return re.sub(r'[\s\-‐−]', '', s)


def detex(s: str, labels, cites, macros) -> str:
    """Deliberately simple, independent LaTeX -> text (for cross-checking)."""
    s = re.sub(r'\\cite\{([^}]*)\}', lambda m: '[' + lw.compress_numbers(
        sorted(int(cites[k.strip()]) for k in m.group(1).split(','))) + ']', s)
    s = re.sub(r'\\ref\{([^}]*)\}', lambda m: labels[m.group(1)], s)
    for name, val in macros.items():
        s = re.sub(r'\\%s(?![A-Za-z])' % name, lambda m: val, s)
    for a, b in (('^\\circ', '°'), ('\\times', '×'), ('\\sim', '∼'), ('\\mu', 'μ'),
                 ('\\rightarrow', '→'), ('\\%', '%'), ('---', '—'), ('--', '–'), ('~', ' '),
                 ('\\kappa', 'κ'), ('\\eta', 'η'), ('\\sum', '∑'), ('\\cdot', '·'),
                 ('\\lambda', 'λ'), ('\\varphi', 'φ'), ('\\theta', 'θ'), ('\\prime', '′'),
                 ('``', '“'), ("''", '”'), ('\\quad', ' ')):
        s = s.replace(a, b)
    s = re.sub(r'\\(textbf|review|raggedright|bf|mathrm|text|emph|textit|footnotesize)(?![A-Za-z])', '', s)
    s = re.sub(r'[${}^_]', '', s)
    if '\\' in s:
        PROBLEMS.append('detex left a command in %r' % s)
    return s


def bold_pieces_latex(s: str, labels, cites, macros) -> list[str]:
    out = []
    for m in re.finditer(r'\\(?:textbf|bf)\s*\{', s):
        content, _ = lw.read_group(s, m.end() - 1)
        content = re.sub(r'\\cite\{[^}]*\}', '', content)
        out.append(norm(detex(content, labels, cites, macros)).strip('.'))
    return [x for x in out if x]


def bold_pieces_docx(runs: list[lw.Run]) -> list[str]:
    out, cur = [], ''
    for r in runs:
        if r.bold:
            cur += r.text
        elif cur and not r.text.strip():
            cur += r.text  # plain space inside a bold phrase
        else:
            if cur.strip():
                out.append(cur)
            cur = ''
    if cur.strip():
        out.append(cur)
    return [norm(x).strip('.') for x in out if norm(x).strip('.')]


def explain(expected: str, found_in: str, what: str):
    sm = difflib.SequenceMatcher(None, expected, found_in, autojunk=False)
    blocks = [b for b in sm.get_matching_blocks() if b.size]
    PROBLEMS.append(what)
    print('   !! %s' % what)
    if blocks:
        b = max(blocks, key=lambda b: b.size)
        print('      longest common run %d/%d chars; doc after it: %r; pdf after it: %r'
              % (b.size, len(expected), expected[b.a + b.size:b.a + b.size + 60],
                 found_in[b.b + b.size:b.b + b.size + 60]))


# ------------------------------------------------------------------ PDF

def pdf_caption_region(pdf, marker: str) -> str:
    """Text of the caption that starts with `marker` (same column, until the
    next 'Extended Data' caption)."""
    for page in pdf:
        blocks = sorted(page.get_text('blocks'), key=lambda b: (b[1], b[0]))
        for k, b in enumerate(blocks):
            if b[4].lstrip().startswith(marker):
                x0 = b[0]
                parts = [b[4]]
                for c in blocks[k + 1:]:
                    if abs(c[0] - x0) > 6:
                        continue
                    if c[4].lstrip().startswith('Extended Data'):
                        break
                    parts.append(c[4])
                return '\n'.join(parts)
    return ''


def pdf_page_text_with(pdf, marker: str) -> str:
    for page in pdf:
        t = page.get_text()
        if marker in t:
            return t
    return ''


# ------------------------------------------------------------------ main

def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--pdf', type=Path, default=lw.PAPER / 'main.pdf')
    ap.add_argument('--tex', action='append', type=Path)
    ap.add_argument('--aux', type=Path, default=lw.PAPER / 'main.aux')
    ap.add_argument('--dir', type=Path, default=lw.SUBMISSION)
    ap.add_argument('--pylib')
    args = ap.parse_args(argv)
    if hasattr(sys.stdout, 'reconfigure'):
        sys.stdout.reconfigure(encoding='utf-8')
    docx = lw.import_docx(args.pylib)
    import fitz
    pdf = fitz.open(str(args.pdf))

    tex_paths = args.tex or [lw.PAPER / 'main.tex']
    sources = [(p, lw.read_tex(p)) for p in tex_paths]
    macros = {}
    for _, text in sources:
        macros.update(lw.simple_macros(text))
    aux_labels, cites = lw.parse_aux(args.aux)
    labels = lw.label_numbers(aux_labels)

    # ---------------------------------------------------------- tables
    for label, fname, omml_cols, _ in mt.TABLES:
        num = lw.ED_TABLE_NUMBERS[label]
        print('=' * 100)
        print('%s  (Extended Data Table %d, %s)' % (fname, num, label))
        d = docx.Document(str(args.dir / fname))
        _, env = lw.find_float_in(sources, label)
        rows, _ = mt.parse_tabular(env)
        page_text = norm(pdf_page_text_with(pdf, 'Extended Data Table %d.' % num))
        tbl = d.tables[0]
        if len(tbl.rows) != len(rows):
            PROBLEMS.append('%s: %d rows in docx, %d in LaTeX' % (fname, len(tbl.rows), len(rows)))
        for ri, (wrow, row) in enumerate(zip(tbl.rows, rows)):
            texts = []
            for ci, (cell, latex) in enumerate(zip(wrow.cells, row['cells'])):
                src = latex
                for old, new in mt.SOURCE_FIXES:
                    src = src.replace(old, new)
                got = lw.element_text(cell._tc)
                texts.append(got)
                exp = detex(src, labels, cites, macros)
                if norm(got) != norm(exp):
                    explain(norm(exp), norm(got), '%s r%d c%d: docx %r vs LaTeX %r' % (fname, ri, ci, got, exp))
                if ci in omml_cols and '∑' in got:
                    # the PDF text layer prints the cmex sum as 'P' with its limits
                    # in another order; this cell is checked against LaTeX only
                    pass
                elif norm(got) and norm(got) not in page_text:
                    explain(norm(got), page_text, '%s r%d c%d: %r not found on the PDF page' % (fname, ri, ci, got))
                runs = [r for p in cell._tc.iter('{%s}p' % W) for r in lw.paragraph_runs(p)]
                bl, bd = bold_pieces_latex(src, labels, cites, macros), bold_pieces_docx(runs)
                if ci not in omml_cols and bl != bd:
                    PROBLEMS.append('%s r%d c%d bold: LaTeX %s vs docx %s' % (fname, ri, ci, bl, bd))
                    print('   !! bold r%d c%d: LaTeX %s vs docx %s' % (ri, ci, bl, bd))
            print('  ' + ' | '.join(texts))
        notes_src = mt.table_footnotes(env)
        paras = [p for p in d.paragraphs if p.text.strip()]
        for note, p in zip(notes_src, paras):
            got = lw.element_text(p._p)
            print('  note: ' + got)
            exp = detex(note, labels, cites, macros)
            if norm(got) != norm(exp):
                explain(norm(exp), norm(got), '%s footnote: docx vs LaTeX differ' % fname)
            if norm(got) not in page_text:
                explain(norm(got), page_text, '%s footnote not found on the PDF page' % fname)
        if len(paras) != len(notes_src):
            PROBLEMS.append('%s: %d footnotes in docx, %d in LaTeX' % (fname, len(paras), len(notes_src)))

    # ---------------------------------------------------------- inventory
    inv_path = args.dir / 'Inventory_of_Supporting_Information.docx'
    print('=' * 100)
    print(inv_path.name)
    d = docx.Document(str(inv_path))
    for p in d.paragraphs[:8]:
        if p.text.strip():
            print('  ' + p.text)
    body = d.element.body
    tables = [el for el in body if el.tag == '{%s}tbl' % W]
    import make_inventory as mi
    ed = mi.find_table(d, 'Figure or Table #')
    for tr in ed.findall('{%s}tr' % W)[1:]:
        cells = mi.row_cells(tr)
        item = lw.element_text(cells[0]).strip()
        if item == 'Choose an item.':
            continue
        title = lw.element_text(cells[1]).strip()
        fname = lw.element_text(cells[2]).strip()
        legend_runs = [r for p in cells[3].iter('{%s}p' % W) for r in lw.paragraph_runs(p)]
        legend = ''.join(r.text for r in legend_runs)
        print('-' * 100)
        print('  %s | %s | %s' % (item, fname, title))
        print('  ' + legend)
        m = re.match(r'Extended Data (Fig|Table)\.? (\d+)', item)
        marker = 'Extended Data %s %s.' % ('Fig.' if m.group(1) == 'Fig' else 'Table', m.group(2))
        region = norm(pdf_caption_region(pdf, marker))
        expected = norm(marker + title + '.' + legend)
        if not region:
            explain(expected, '', '%s: caption not found in the PDF' % item)
        elif expected not in region:
            explain(expected, region, '%s: legend differs from the PDF caption' % item)
        else:
            print('  [matches main.pdf]')
        # bold: title + bold phrases of the legend vs \textbf of the caption
        label = [lab for lab, n in (lw.ED_FIG_NUMBERS if m.group(1) == 'Fig' else lw.ED_TABLE_NUMBERS).items()
                 if n == int(m.group(2))][0]
        _, env = lw.find_float_in(sources, label)
        cap = lw.float_caption(env)
        bl = bold_pieces_latex(cap, labels, cites, macros)
        title_runs = [r for p in cells[1].iter('{%s}p' % W) for r in lw.paragraph_runs(p)]
        bd = bold_pieces_docx(title_runs) + bold_pieces_docx(legend_runs)
        if bl != bd:
            PROBLEMS.append('%s bold: LaTeX %s vs docx %s' % (item, bl, bd))
            print('   !! bold: LaTeX %s\n            docx  %s' % (bl, bd))
        it = [r.text for r in legend_runs if r.italic]
        if it:
            print('  italic: %s' % it)
        sv = [(r.text, r.vert) for r in legend_runs if r.vert]
        if sv:
            print('  sub/sup: %s' % sv)
        if '\\' in legend or '$' in legend or '~' in legend:
            PROBLEMS.append('%s: LaTeX residue in legend' % item)
    for prefix in ('Item', 'Type', 'Parent Figure or Table'):
        tbl = mi.find_table(d, prefix)
        print('-' * 100)
        for tr in tbl.findall('{%s}tr' % W)[1:]:
            cells = [lw.element_text(tc).strip() for tc in mi.row_cells(tr)]
            if any(c and c != 'Choose an item.' for c in cells[1:]):
                print('  ' + ' | '.join(cells))
    print('=' * 100)
    if PROBLEMS:
        print('%d PROBLEM(S):' % len(PROBLEMS))
        for p in PROBLEMS:
            print('  - ' + p[:300])
        sys.exit(1)
    print('all checks passed')


if __name__ == '__main__':
    main()

#!/usr/bin/env python
"""Build Extended_Data_Table1.docx and Extended_Data_Table2.docx from main.tex.

Nature Photonics wants each Extended Data table as its own .docx/.xlsx/.csv
file, without caption (the legend goes into the Inventory of Supporting
Information, see make_inventory.py).  This script reads the two tabulars
(labels tab:comparison and tab:tabe1) from vipa_paper/main.tex, converts every
cell (bold, sub/superscripts, Unicode symbols; the Symbol column of Table 2 as
Word equations because of the nested limits of the sums), keeps the table
footnotes a-c under Table 1 and writes the files into submission/.

Citation numbers inside Table 1 come from vipa_paper/main.aux: rebuild
main.tex first whenever the reference order may have changed.

Usage (repo root or anywhere):
    python review_materials/final_revision/tools/make_extended_data_tables.py
        [--tex vipa_paper/main.tex ...] [--aux vipa_paper/main.aux]
        [--out submission] [--cite-style brackets|superscript] [--pylib DIR]
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))  # also under python -I
import latex_word as lw  # noqa: E402

TABLES = [
    # label, output file, columns typeset as Word equations, column widths (mm)
    ('tab:comparison', 'Extended_Data_Table1.docx', set(), [22, 34, 34, 34, 46]),
    ('tab:tabe1', 'Extended_Data_Table2.docx', {1}, [52, 68, 26]),
]
FONT = 'Arial'
BODY_PT = 9
NOTE_PT = 8

# Source inconsistencies normalised here (reported when they apply; they become
# no-ops once main.tex is fixed).
SOURCE_FIXES = [
    # Table 2, total row: every other subscript of eta is upright (\mathrm{im}).
    (r'\eta_{im}', r'\eta_{\mathrm{im}}'),
]

RULE_CMDS = ('\\toprule', '\\midrule', '\\bottomrule', '\\hline')


def parse_tabular(env: str):
    """Rows of the (single) tabular in a table float.

    Returns (rows, bottom_rule) where every row is a dict with keys
    cells (LaTeX strings), rule_above (None|'top'|'mid'), extra_after_pt.
    """
    k = env.index('\\begin{tabular}')
    i = k + len('\\begin{tabular}')
    _, i = lw.read_group(env, lw.skip_ws(env, i))  # column spec
    end = env.index('\\end{tabular}', i)
    body = env[i:end]
    pieces = re.split(r'(\\\\(?:\s*\[[^\]]*\])?|\\tabularnewline)', body)
    rows = []
    pending_rule = None
    for idx in range(0, len(pieces), 2):
        chunk = pieces[idx]
        term = pieces[idx + 1] if idx + 1 < len(pieces) else ''
        chunk = chunk.strip()
        while True:
            for rc in RULE_CMDS:
                if chunk.startswith(rc):
                    pending_rule = 'top' if rc == '\\toprule' else ('bottom' if rc == '\\bottomrule' else 'mid')
                    chunk = chunk[len(rc):].strip()
                    break
            else:
                break
        if not chunk:
            continue
        extra = 0.0
        m = re.search(r'\[([\d.]+)pt\]', term)
        if m:
            extra = float(m.group(1))
        rows.append({'cells': split_cells(chunk), 'rule_above': pending_rule, 'extra_after_pt': extra})
        pending_rule = None
    return rows, pending_rule == 'bottom'


def split_cells(row: str) -> list[str]:
    cells, depth, cur, i = [], 0, [], 0
    while i < len(row):
        c = row[i]
        if c == '\\':
            cur.append(row[i:i + 2])
            i += 2
            continue
        if c == '{':
            depth += 1
        elif c == '}':
            depth -= 1
        if c == '&' and depth == 0:
            cells.append(''.join(cur).strip())
            cur = []
        else:
            cur.append(c)
        i += 1
    cells.append(''.join(cur).strip())
    return cells


def table_footnotes(env: str) -> list[str]:
    m = re.search(r'\\begin\{flushleft\}(.*?)\\end\{flushleft\}', env, re.S)
    if not m:
        return []
    text = m.group(1).replace('\\footnotesize', '')
    return [part.strip() for part in re.split(r'\\\\', text) if part.strip()]


def is_pure_math(cell: str) -> bool:
    return bool(re.fullmatch(r'\$[^$]*\$', cell.strip()))


def set_cell_borders(cell, **edges):
    from docx.oxml import OxmlElement
    from docx.oxml.ns import qn
    if not any(edges.values()):
        return
    tcpr = cell._tc.get_or_add_tcPr()
    borders = tcpr.find(qn('w:tcBorders'))
    if borders is None:
        borders = OxmlElement('w:tcBorders')
        tcpr.append(borders)
    for edge in ('top', 'bottom'):
        if edge in edges and edges[edge]:
            el = OxmlElement('w:%s' % edge)
            el.set(qn('w:val'), 'single')
            el.set(qn('w:sz'), str(edges[edge]))  # eighths of a point
            el.set(qn('w:space'), '0')
            el.set(qn('w:color'), '000000')
            borders.append(el)


def set_repeat_header(row):
    from docx.oxml import OxmlElement
    from docx.oxml.ns import qn
    trpr = row._tr.get_or_add_trPr()
    el = OxmlElement('w:tblHeader')
    el.set(qn('w:val'), 'true')
    trpr.append(el)


def new_document(docx, title: str):
    from docx.enum.section import WD_ORIENT
    from docx.oxml.ns import qn
    from docx.shared import Mm, Pt
    doc = docx.Document()
    sec = doc.sections[0]
    sec.orientation = WD_ORIENT.PORTRAIT
    sec.page_width, sec.page_height = Mm(210), Mm(297)
    for side in ('left_margin', 'right_margin', 'top_margin', 'bottom_margin'):
        setattr(sec, side, Mm(20))
    normal = doc.styles['Normal']
    normal.font.name = FONT
    normal.font.size = Pt(BODY_PT)
    rfonts = normal.element.get_or_add_rPr().find(qn('w:rFonts'))
    for attr in ('w:ascii', 'w:hAnsi', 'w:cs', 'w:eastAsia'):
        rfonts.set(qn(attr), FONT)
    # document defaults point at the theme font (Calibri); make them Arial too
    for el in doc.styles.element.iter(qn('w:rFonts')):
        if el.getparent().getparent().tag == qn('w:rPrDefault'):
            for attr in ('w:asciiTheme', 'w:hAnsiTheme', 'w:eastAsiaTheme', 'w:cstheme'):
                el.attrib.pop(qn(attr), None)
            for attr in ('w:ascii', 'w:hAnsi', 'w:cs', 'w:eastAsia'):
                el.set(qn(attr), FONT)
    pf = normal.paragraph_format
    pf.space_before = Pt(0)
    pf.space_after = Pt(0)
    pf.line_spacing = 1.0
    cp = doc.core_properties
    cp.title = title
    cp.author = ''
    cp.last_modified_by = ''
    cp.comments = 'Generated from vipa_paper/main.tex by make_extended_data_tables.py'
    return doc


def build_table(docx, conv: lw.Converter, env: str, omml_cols: set[int], widths_mm: list[float],
                title: str, warn=print):
    from docx.enum.table import WD_TABLE_ALIGNMENT
    from docx.oxml import parse_xml
    from docx.shared import Mm, Pt
    rows, bottom_rule = parse_tabular(env)
    ncols = len(rows[0]['cells'])
    if len(widths_mm) != ncols:
        raise SystemExit('%s: %d columns, %d widths' % (title, ncols, len(widths_mm)))
    doc = new_document(docx, title)
    table = doc.add_table(rows=len(rows), cols=ncols)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False
    record = []  # (row, col, latex, docx text) for the self-check
    for ri, row in enumerate(rows):
        cells = row['cells']
        if len(cells) != ncols:
            raise SystemExit('%s row %d has %d cells' % (title, ri, len(cells)))
        wrow = table.rows[ri]
        if ri == 0:
            set_repeat_header(wrow)
        for ci, latex in enumerate(cells):
            cell = wrow.cells[ci]
            cell.width = Mm(widths_mm[ci])
            p = cell.paragraphs[0]
            pf = p.paragraph_format
            pf.space_before = Pt(1.5)
            pf.space_after = Pt(1.5 + row['extra_after_pt'])
            src = latex
            if src.startswith('\\quad'):
                src = src[len('\\quad'):].strip()
                pf.left_indent = Mm(3)
            for old, new in SOURCE_FIXES:
                if old in src:
                    warn('NOTE %s: source %r normalised to %r' % (title, old, new))
                    src = src.replace(old, new)
            if ci in omml_cols and is_pure_math(src):
                atoms = conv.math_atoms(src.strip()[1:-1])
                p._p.append(parse_xml(lw.omml(atoms, BODY_PT)))
            else:
                lw.add_runs(p, conv.runs(src))
            # borders (booktabs style)
            edges = {}
            if ri == 0:
                edges['top'] = 8           # \toprule, 1 pt
                edges['bottom'] = 4        # \midrule under the header, 0.5 pt
            elif row['rule_above'] == 'mid' and ri > 1:  # ri == 1: rule already under the header
                edges['top'] = 4
            if ri == len(rows) - 1 and bottom_rule:
                edges['bottom'] = 8        # \bottomrule
            set_cell_borders(cell, **edges)
            record.append((ri, ci, latex, lw.element_text(cell._tc)))
    # column widths also on the grid (Word uses tblGrid for fixed layout)
    for ci, col in enumerate(table.columns):
        col.width = Mm(widths_mm[ci])
    notes = table_footnotes(env)
    if notes:
        doc.add_paragraph().paragraph_format.space_after = Pt(2)
    for note in notes:
        p = doc.add_paragraph()
        p.paragraph_format.space_after = Pt(2)
        lw.add_runs(p, conv.runs(note), size_pt=NOTE_PT)
        record.append(('note', None, note, lw.element_text(p._p)))
    return doc, record


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--tex', action='append', type=Path,
                    help='LaTeX file(s) to search for the table floats (default vipa_paper/main.tex)')
    ap.add_argument('--aux', type=Path, default=lw.PAPER / 'main.aux')
    ap.add_argument('--out', type=Path, default=lw.SUBMISSION)
    ap.add_argument('--cite-style', choices=('brackets', 'superscript'), default='brackets',
                    help='citation numbers as in the PDF ([68]) or as Nature superscripts')
    ap.add_argument('--pylib', help='extra sys.path entry that provides python-docx')
    args = ap.parse_args(argv)
    if hasattr(sys.stdout, 'reconfigure'):
        sys.stdout.reconfigure(encoding='utf-8')
    docx = lw.import_docx(args.pylib)

    tex_paths = args.tex or [lw.PAPER / 'main.tex']
    sources = [(p, lw.read_tex(p)) for p in tex_paths]
    macros = {}
    for _, text in sources:
        macros.update(lw.simple_macros(text))
    aux_labels, cites = lw.parse_aux(args.aux)
    labels = lw.label_numbers(aux_labels)
    args.out.mkdir(parents=True, exist_ok=True)

    for label, fname, omml_cols, widths in TABLES:
        num = lw.ED_TABLE_NUMBERS[label]
        title = 'Extended Data Table %d' % num
        path, env = lw.find_float_in(sources, label)
        conv = lw.Converter(labels, cites, macros, cite_style=args.cite_style)
        doc, record = build_table(docx, conv, env, omml_cols, widths, title)
        out = args.out / fname
        doc.save(out)
        print('wrote %s  (%s, label %s, from %s)' % (out, title, label, path.name))
        if conv.cited_keys:
            used = sorted(set(conv.cited_keys), key=lambda k: int(cites[k]))
            print('  citations: ' + ', '.join('%s=[%s]' % (k, cites[k]) for k in used))
        for ri, ci, latex, text in record:
            print('  %-6s %-4s %s' % (ri, '' if ci is None else ci, text))


if __name__ == '__main__':
    main()

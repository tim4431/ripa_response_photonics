#!/usr/bin/env python
"""Fill Nature's Inventory of Supporting Information for the final submission.

Template: templates/Inventory_of_Supporting_Information_2021.docx (downloaded
unchanged from http://www.nature.com/documents/Inventory_of_Supporting_Information_2021.docx).
Output:   submission/Inventory_of_Supporting_Information.docx

Filled in, following the template's own instructions:
  * header: manuscript number, title and corresponding author (from main.tex);
  * Extended Data: one row per item (Figs. 1-7, then Tables 1-2), with the
    item chosen in the template's drop-down, a one-sentence title (the bold
    caption title), the file name and the legend (rest of the caption);
    legends are converted from the captions in main.tex (bold panel letters,
    italics, Unicode symbols, sub/superscripts, \\ref -> printed numbers);
  * Supplementary Information PDF: present, file name, numerical description
    (counted from the clean SI build, submission/build/si, or from supplement.toc/.aux/.bbl); Reporting Summary: No;
  * Additional Supplementary Files: Supplementary Video 1 with the description
    of the SI section "Supplementary Video 1";
  * Source Data: one row per Source Data file.

Rerun after any change of the captions, the SI or the file list:
    python review_materials/final_revision/tools/make_inventory.py [--pylib DIR]
"""
from __future__ import annotations

import argparse
import copy
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))  # also under python -I
import latex_word as lw  # noqa: E402

MANUSCRIPT_NUMBER = 'NPHOT-2026-07-01753A'
TEMPLATE = Path(__file__).resolve().parent / 'templates' / 'Inventory_of_Supporting_Information_2021.docx'
OUT_NAME = 'Inventory_of_Supporting_Information.docx'

SI_FILE = 'Supplementary_Information.pdf'
VIDEO_FILE = 'Supplementary_Video_1.mp4'
VIDEO_TITLE = 'Measured dynamics of the RIPA-SLM'  # phrase of the SI section's first sentence
VIDEO_ABBREVIATIONS = 'RIPA-SLM, Re-Imaging Phased Array spatial light modulator.'

# (template row label, label to print, file name, data description)
SOURCE_DATA = [
    ('Source Data Fig. 2', 'Source Data Fig. 2', 'Source_Data_Fig2.zip',
     'Numerical source data for Fig. 2b,c: measured focal-plane intensity distribution, '
     'line-cut and Gaussian envelope (b); line-cut intensity profiles for increasing laser frequency (c).'),
    ('Source Data Fig. 3', 'Source Data Fig. 3', 'Source_Data_Fig3.zip',
     'Numerical source data for Fig. 3b–h: measured intensity distributions of the single spot (b) '
     'and of the “S” pattern (c); tone assignment of the 11 spots (d); measured and predicted '
     'crosstalk versus separation (e); uniformity maps of integrated spot intensity and fitted beam waists (f–h).'),
    ('Source Data Fig. 4', 'Source Data Fig. 4', 'Source_Data_Fig4.zip',
     'Numerical source data for Fig. 4b–e: scanning-photodetector line-cuts and reconstructed '
     'intensity distributions for random-access addressing (b), the 1 μs pulse (c), two sweeping '
     'spots (d) and splitting and merging (e).'),
    ('Source Data Extended Data Fig./Table 4', 'Source Data Extended Data Fig. 4',
     'Source_Data_Extended_Data_Fig4.zip',
     'Numerical source data for Extended Data Fig. 4b–d: calibrated SLM phase mask (b); '
     'interference fringes (c); line-cut with sinusoidal fit (d).'),
    ('Source Data Extended Data Fig./Table 5', 'Source Data Extended Data Fig. 5',
     'Source_Data_Extended_Data_Fig5.zip',
     'Numerical source data for Extended Data Fig. 5b,c: spatio-temporal reconstruction from the '
     'scanning photodetector (b); reconstructed one-dimensional spot trajectories (c).'),
    ('Source Data Extended Data Fig./Table 6', 'Source Data Extended Data Fig. 6',
     'Source_Data_Extended_Data_Fig6.zip',
     'Numerical source data for Extended Data Fig. 6a–f: measured and simulated focal-plane '
     'intensity distributions (a,b); measured and simulated pulse response (c); simulated xz beam '
     'profiles (d,f); simulated axial focal shift during frequency chirping (e).'),
    ('Source Data Extended Data Fig./Table 7', 'Source Data Extended Data Fig. 7',
     'Source_Data_Extended_Data_Fig7.zip',
     'Numerical source data for Extended Data Fig. 7: calculated power efficiency and interference '
     'linewidth broadening factor versus out-coupling ratio for the three configurations.'),
]

W = lw.W_NS


def q(tag: str) -> str:
    prefix, name = tag.split(':')
    assert prefix == 'w'
    return '{%s}%s' % (W, name)


# ------------------------------------------------------------- XML helpers

def body_tables(doc):
    return [el for el in doc.element.body if el.tag == q('w:tbl')]


def row_cells(tr):
    """w:tc elements of a row, also those wrapped in a cell-level w:sdt."""
    cells = []
    for child in tr:
        if child.tag == q('w:tc'):
            cells.append(child)
        elif child.tag == q('w:sdt'):
            cells.extend(child.findall('%s/%s' % (q('w:sdtContent'), q('w:tc'))))
    return cells


def tc_text(tc) -> str:
    return lw.element_text(tc).strip()


def find_table(doc, first_cell_prefix: str):
    for tbl in body_tables(doc):
        first = row_cells(tbl.find(q('w:tr')))[0]
        if tc_text(first).startswith(first_cell_prefix):
            return tbl
    raise SystemExit('template table starting with %r not found' % first_cell_prefix)


def find_row(tbl, first_cell_text: str):
    for tr in tbl.findall(q('w:tr')):
        cells = row_cells(tr)
        if cells and tc_text(cells[0]) == first_cell_text:
            return tr
    raise SystemExit('row %r not found' % first_cell_text)


def set_sdt_choice(sdt, value: str):
    """Select `value` in a drop-down/combo-box content control."""
    pr = sdt.find(q('w:sdtPr'))
    items = [li.get(q('w:displayText')) or li.get(q('w:value')) for li in pr.iter(q('w:listItem'))]
    if value not in items:
        raise SystemExit('%r is not an item of the drop-down %r' % (value, items))
    ph = pr.find(q('w:showingPlcHdr'))
    if ph is not None:
        pr.remove(ph)
    for lst in (pr.find(q('w:dropDownList')), pr.find(q('w:comboBox'))):
        if lst is not None:
            lst.set(q('w:lastValue'), value)
    runs = list(sdt.find(q('w:sdtContent')).iter(q('w:r')))
    first = runs[0]
    for r in runs[1:]:
        r.getparent().remove(r)
    rpr = first.find(q('w:rPr'))
    if rpr is not None:
        for tag in ('w:rStyle', 'w:color'):
            el = rpr.find(q(tag))
            if el is not None:
                rpr.remove(el)
    ts = first.findall(q('w:t'))
    ts[0].text = value
    for t in ts[1:]:
        first.remove(t)


def clear_paragraph(p_el):
    for child in list(p_el):
        if child.tag != q('w:pPr'):
            p_el.remove(child)


def fill_cell(tc, paragraphs: list[list[lw.Run]], parent, bold: bool = False):
    """Write paragraphs of runs into a table cell (keeps the first paragraph's
    properties; extra paragraphs copy them)."""
    from docx.text.paragraph import Paragraph
    ps = tc.findall(q('w:p'))
    first = ps[0]
    for p in ps[1:]:
        tc.remove(p)
    clear_paragraph(first)
    targets = [first]
    for _ in paragraphs[1:]:
        new = copy.deepcopy(first)
        targets[-1].addnext(new)
        targets.append(new)
    for p_el, runs in zip(targets, paragraphs):
        lw.add_runs(Paragraph(p_el, parent), runs, force_bold=bold)


def fill_placeholder(doc, label_prefix: str, value: str):
    """'Manuscript #: Click here to enter text.' -> value (plain black text)."""
    for p in doc.paragraphs:
        if p.text.startswith(label_prefix):
            for r in p.runs:
                if 'Click here to enter text.' in r.text:
                    r.text = value
                    rpr = r._r.find(q('w:rPr'))
                    if rpr is not None:
                        for tag in ('w:color', 'w:u'):
                            el = rpr.find(q(tag))
                            if el is not None:
                                rpr.remove(el)
                    return p
            raise SystemExit('placeholder run not found after %r' % label_prefix)
    raise SystemExit('paragraph %r not found' % label_prefix)


# ------------------------------------------------------------- content

def ed_items(sources, conv: lw.Converter, warn=print):
    items = []
    for label, num in sorted(lw.ED_FIG_NUMBERS.items(), key=lambda kv: kv[1]):
        items.append(('Extended Data Fig. %d' % num, label, 'Extended_Data_Fig%d.pdf' % num))
    for label, num in sorted(lw.ED_TABLE_NUMBERS.items(), key=lambda kv: kv[1]):
        # the template's drop-down spells the tables 'Extended Data Table. N'
        items.append(('Extended Data Table. %d' % num, label, 'Extended_Data_Table%d.docx' % num))
    out = []
    for choice, label, fname in items:
        path, env = lw.find_float_in(sources, label)
        caption = lw.float_caption(env)
        n_cite = len(conv.cited_keys)
        runs = conv.runs(caption)
        cites = conv.cited_keys[n_cite:]
        title, body = lw.split_title(runs)
        if not title:
            raise SystemExit('%s: caption does not start with a bold title' % label)
        words = lw.word_count(lw.runs_text(title) + '. ' + lw.runs_text(body))
        out.append(dict(choice=choice, label=label, file=fname, title=title, body=body,
                        words=words, cites=cites, source=path.name))
    return out


def video_legend(supp_tex: str, conv: lw.Converter):
    start = None
    for m in re.finditer(r'\\section\*?(?=\{)', supp_tex):
        heading, end = lw.read_group(supp_tex, m.end())
        if 'Supplementary Video 1' in heading:
            start = end
            break
    if start is None:
        raise SystemExit('SI section "Supplementary Video 1" not found in supplement.tex')
    nxt = re.search(r'\\section\*?\{', supp_tex[start:])
    sec = supp_tex[start:start + nxt.start()] if nxt else supp_tex[start:]
    paragraphs: list[list[lw.Run]] = []
    head, _, rest = sec.partition('\\begin{enumerate}')
    first = conv.runs(head)
    title = [lw.Run(VIDEO_TITLE + '.', bold=True), lw.Run(' ')]
    paragraphs.append(title + first)
    if rest:
        items_src = rest.split('\\end{enumerate}')[0]
        items_src = re.sub(r'^\s*\[[^\]]*\]', '', items_src)  # [label=...]
        for k, item in enumerate(re.split(r'\\item\b', items_src)[1:], start=1):
            paragraphs.append([lw.Run('%d. ' % k)] + conv.runs(item))
        tail = rest.split('\\end{enumerate}', 1)[1] if '\\end{enumerate}' in rest else ''
        if tail.strip():
            paragraphs.append(conv.runs(tail))
    paragraphs.append([lw.Run(VIDEO_ABBREVIATIONS)])
    return paragraphs


def si_description(paper: Path) -> str:
    # the clean SI compiled by build_submission.py (always fresh when the build calls this script); otherwise
    # the auxiliary files of a compile of the working supplement.tex
    build = paper.parent / 'submission' / 'build' / 'si'
    d, stem = (build, 'si_clean') if (build / 'si_clean.toc').exists() else (paper, 'supplement')
    for ext in ('toc', 'aux', 'bbl'):
        if not (d / ('%s.%s' % (stem, ext))).exists():
            raise SystemExit('%s.%s not found in %s: compile the supplement (or run build_submission.py) first'
                             % (stem, ext, d))
    toc = (d / ('%s.toc' % stem)).read_text(encoding='utf-8')
    secs = re.findall(r'\\contentsline \{section\}\{\\numberline \{(\d+)\}', toc)
    video = re.search(r'\\numberline \{(\d+)\}[^\n]*Supplementary Video 1', toc)
    aux = (d / ('%s.aux' % stem)).read_text(encoding='utf-8')
    figs = sorted({int(n) for lab, n in re.findall(r'\\newlabel\{(sfig:[^}]*)\}\{\{(\d+)\}', aux)})
    tabs = sorted({int(n) for lab, n in re.findall(r'\\newlabel\{(stab:[^}]*)\}\{\{(\d+)\}', aux)})
    bbl = (d / ('%s.bbl' % stem)).read_text(encoding='utf-8')
    nref = len(re.findall(r'\\bibitem', bbl))
    parts = ['Supplementary Sections %s–%s' % (secs[0], secs[-1])]
    if video:
        parts[0] += ' (Supplementary Section %s describes Supplementary Video 1)' % video.group(1)
    if figs:
        parts.append('Supplementary Figs. %d–%d' % (figs[0], figs[-1]))
    if tabs:
        parts.append('Supplementary Tables %d–%d' % (tabs[0], tabs[-1]))
    if nref:
        parts.append('Supplementary References')
    return ', '.join(parts[:-1]) + ' and ' + parts[-1] + '.'


# ------------------------------------------------------------- main

def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--template', type=Path, default=TEMPLATE)
    ap.add_argument('--tex', action='append', type=Path,
                    help='LaTeX file(s) holding the Extended Data floats (default vipa_paper/main.tex)')
    ap.add_argument('--supplement', type=Path, default=lw.PAPER / 'supplement.tex')
    ap.add_argument('--aux', type=Path, default=lw.PAPER / 'main.aux')
    ap.add_argument('--out', type=Path, default=lw.SUBMISSION / OUT_NAME)
    ap.add_argument('--manuscript-number', default=MANUSCRIPT_NUMBER)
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
    conv = lw.Converter(labels, cites, macros)
    meta = lw.main_tex_metadata(lw.read_tex(lw.PAPER / 'main.tex'))

    doc = docx.Document(str(args.template))

    # header
    p_ms = fill_placeholder(doc, 'Manuscript #:', args.manuscript_number)
    p_title = copy.deepcopy(p_ms._p)
    p_ms._p.addnext(p_title)
    from docx.text.paragraph import Paragraph
    tp = Paragraph(p_title, p_ms._parent)
    tp.runs[0].text = 'Manuscript title:'
    tp.runs[-1].text = meta['title']
    fill_placeholder(doc, 'Corresponding author name(s):', meta['corresponding_author'])

    # Extended Data
    tbl = find_table(doc, 'Figure or Table #')
    rows = tbl.findall(q('w:tr'))[1:]
    items = ed_items(sources, conv)
    if len(items) > len(rows):
        raise SystemExit('more Extended Data items (%d) than template rows (%d)' % (len(items), len(rows)))
    for item, tr in zip(items, rows):
        cells = row_cells(tr)
        set_sdt_choice(cells[0].find('.//' + q('w:sdt')), item['choice'])
        fill_cell(cells[1], [item['title']], doc._body, bold=True)
        fill_cell(cells[2], [[lw.Run(item['file'])]], doc._body)
        fill_cell(cells[3], [item['body']], doc._body)

    # Supplementary Information PDF
    tbl = find_table(doc, 'Item')
    tr = find_row(tbl, 'Supplementary Information')
    sdt = next(child for child in tr if child.tag == q('w:sdt'))
    set_sdt_choice(sdt, 'Yes')
    cells = row_cells(tr)
    si_desc = si_description(lw.PAPER)
    fill_cell(cells[2], [[lw.Run(SI_FILE)]], doc._body)
    fill_cell(cells[3], [[lw.Run(si_desc)]], doc._body)
    tr = find_row(tbl, 'Reporting Summary')
    set_sdt_choice(next(child for child in tr if child.tag == q('w:sdt')), 'No')

    # Additional Supplementary Files: Supplementary Video 1
    tbl = find_table(doc, 'Type')
    tr = tbl.findall(q('w:tr'))[1]
    cells = row_cells(tr)
    set_sdt_choice(cells[0].find('.//' + q('w:sdt')), 'Supplementary Video')
    vconv = lw.Converter(labels, cites, macros)
    supp = lw.read_tex(args.supplement)
    vparas = video_legend(supp, vconv)
    fill_cell(cells[1], [[lw.Run('Supplementary Video 1')]], doc._body)
    fill_cell(cells[2], [[lw.Run(VIDEO_FILE)]], doc._body)
    fill_cell(cells[3], vparas, doc._body)

    # Source Data
    tbl = find_table(doc, 'Parent Figure or Table')
    for row_label, new_label, fname, desc in SOURCE_DATA:
        tr = find_row(tbl, row_label)
        cells = row_cells(tr)
        if new_label != row_label:
            fill_cell(cells[0], [[lw.Run(new_label)]], doc._body)
        fill_cell(cells[1], [[lw.Run(fname)]], doc._body)
        fill_cell(cells[2], [[lw.Run(desc)]], doc._body)

    args.out.parent.mkdir(parents=True, exist_ok=True)
    doc.save(str(args.out))

    # report
    print('wrote %s' % args.out)
    print('manuscript %s | %s | corresponding author: %s'
          % (args.manuscript_number, meta['title'], meta['corresponding_author']))
    for it in items:
        flag = '  > 300 words!' if it['words'] > 300 else ''
        print('%-24s %-34s %3d words%s  [%s, %s]' % (it['choice'], it['file'], it['words'], flag,
                                                     it['label'], it['source']))
        if it['cites']:
            print('    cites in legend: ' + ', '.join('%s=[%s]' % (k, cites[k]) for k in it['cites']))
    print('Supplementary Information: ' + si_desc)
    print('Supplementary Video 1 legend: %d words'
          % lw.word_count(' '.join(lw.runs_text(p) for p in vparas)))
    missing = [f for f in ([it['file'] for it in items] + [SI_FILE, VIDEO_FILE] + [s[2] for s in SOURCE_DATA])
               if not (lw.SUBMISSION / f).exists()]
    if missing:
        print('not (yet) in %s: %s' % (lw.SUBMISSION, ', '.join(missing)))


if __name__ == '__main__':
    main()

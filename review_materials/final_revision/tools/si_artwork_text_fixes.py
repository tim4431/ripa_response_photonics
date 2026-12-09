"""Text fixes in two Supplementary Information figures, made in the PDF itself (no Inkscape re-export).

usage: python si_artwork_text_fixes.py <fig8_in.pdf> <fig8_out.pdf> <fig14_in.pdf> <fig14_out.pdf>
       python si_artwork_text_fixes.py --svg <sfig08.svg> <sfig14.svg>   (edits the two SVGs in place)

Inputs: the versions before this change (git show 26b1189:vipa_paper/figs_supplement/crosstalk_demo_2.pdf
and .../scaling_up_ripa_demo.pdf).

Supplementary Fig. 8 (crosstalk_demo_2.pdf), panel b legend: 'AOD traps' -> 'moving traps' (the moving trap is
an AOD or a RIPA trap, author decision 2026-12-08). The label is 9.2 pt longer, so the grey legend box and the
page grow by the same amount to the right (the SI includes the figure 2 % wider, so that nothing changes size).

Supplementary Fig. 14 (scaling_up_ripa_demo.pdf): '1d'/'2d phased array' -> '1D'/'2D', '(no abbr.)' ->
'(no aberr.)' (the full word does not fit before the beam fan), 'elminates' -> 'eliminates',
'footprint !' -> 'footprint.', 'rot 90' + superscript 'o' -> 'rot 90°'.

Only the affected text operators change. Glyphs the embedded subset font lacks ('v' in Fig. 8, 'degree' in
Fig. 14) are added by re-subsetting the installed Myriad Pro Regular with the old glyph set plus the new glyphs;
the script first checks that every old glyph has the same outline and advance in the installed font.
Kerning of new text comes from the font's GPOS 'kern' pairs (the same values Inkscape wrote, checked below).
"""
import io
import re
import sys

import fitz
from fontTools import subset
from fontTools.cffLib import CFFFontSet
from fontTools.pens.recordingPen import DecomposingRecordingPen
from fontTools.ttLib import TTFont

MYRIAD = "C:/Windows/Fonts/MYRIADPRO-REGULAR.OTF"
SYS = TTFont(MYRIAD)
CMAP = SYS.getBestCmap()


# ---------------------------------------------------------------- kerning (GPOS PairPos, font units)
def _kern_lookups(font):
    gpos = font["GPOS"].table
    idx = set()
    for fr in gpos.FeatureList.FeatureRecord:
        if fr.FeatureTag == "kern":
            idx.update(fr.Feature.LookupListIndex)
    out = []
    for i in sorted(idx):
        lk = gpos.LookupList.Lookup[i]
        subs = [st.ExtSubTable if lk.LookupType == 9 else st for st in lk.SubTable]
        out.append([st for st in subs if getattr(st, "LookupType", lk.LookupType) == 2 or st.__class__.__name__ == "PairPos"])
    return out


LOOKUPS = _kern_lookups(SYS)


def kern(a, b):
    ga, gb = CMAP[ord(a)], CMAP[ord(b)]
    total = 0
    for subs in LOOKUPS:
        for st in subs:
            if ga not in st.Coverage.glyphs:
                continue
            if st.Format == 1:
                ps = st.PairSet[st.Coverage.glyphs.index(ga)]
                rec = [r for r in ps.PairValueRecord if r.SecondGlyph == gb]
                if not rec:
                    continue
                total += getattr(rec[0].Value1, "XAdvance", 0) or 0
                break
            c1 = st.ClassDef1.classDefs.get(ga, 0)
            c2 = st.ClassDef2.classDefs.get(gb, 0)
            total += getattr(st.Class1Record[c1].Class2Record[c2].Value1, "XAdvance", 0) or 0
            break
    return total


def pdf_str(s):
    out = []
    for ch in s:
        c = ord(ch.encode("cp1252"))
        if ch in "()\\":
            out.append("\\" + ch)
        elif 32 <= c < 127:
            out.append(ch)
        else:
            out.append("\\%03o" % c)
    return "".join(out)


def tj(text):
    """TJ array for text with GPOS kerning, as Inkscape/cairo writes it ([(ab)15(c)]TJ)."""
    parts, cur = [], text[0]
    for a, b in zip(text, text[1:]):
        k = kern(a, b)
        if k:
            parts.append("(%s)%d" % (pdf_str(cur), -k))
            cur = b
        else:
            cur += b
    parts.append("(%s)" % pdf_str(cur))
    return "[" + "".join(parts) + "]TJ"


def advance(text):
    hmtx = SYS["hmtx"]
    w = sum(hmtx[CMAP[ord(c)]][0] for c in text)
    return w + sum(kern(a, b) for a, b in zip(text, text[1:]))


# ---------------------------------------------------------------- font subset extension
def outline(cs):
    pen = DecomposingRecordingPen(None)
    cs.draw(pen)
    return pen.value


def extend_subset(doc, font_xref, new_chars):
    """Add the glyphs of new_chars to an embedded WinAnsi Type1C subset (FontFile3)."""
    fobj = doc.xref_object(font_xref)
    assert "/WinAnsiEncoding" in fobj and "/Type1" in fobj, fobj
    fd = int(re.search(r"/FontDescriptor (\d+) 0 R", fobj).group(1))
    ff = int(re.search(r"/FontFile3 (\d+) 0 R", doc.xref_object(fd)).group(1))
    old = CFFFontSet()
    old.decompile(io.BytesIO(doc.xref_stream(ff)), None)
    otop = old[old.fontNames[0]]
    names = list(otop.charset)

    sysfont = TTFont(MYRIAD)
    stop = sysfont["CFF "].cff.topDictIndex[0]
    for g in names:
        assert outline(otop.CharStrings[g]) == outline(stop.CharStrings[g]), "outline differs: " + g
    new = [CMAP[ord(c)] for c in new_chars]

    opts = subset.Options()
    opts.glyph_names = True
    opts.notdef_outline = True
    opts.hinting = True
    opts.layout_features = []
    opts.name_IDs = []
    ss = subset.Subsetter(opts)
    ss.populate(glyphs=names + new)
    ss.subset(sysfont)
    cff = sysfont["CFF "].cff
    cff.fontNames = [old.fontNames[0]]
    ntop = cff.topDictIndex[0]
    for g in names:
        assert outline(ntop.CharStrings[g]) == outline(otop.CharStrings[g]), g
    buf = io.BytesIO()
    cff.compile(buf, sysfont, isCFF2=False)
    doc.update_stream(ff, buf.getvalue())

    # Widths / LastChar
    first = int(re.search(r"/FirstChar (\d+)", fobj).group(1))
    last = int(re.search(r"/LastChar (\d+)", fobj).group(1))
    widths = [int(v) for v in re.search(r"/Widths \[([^\]]*)\]", fobj).group(1).split()]
    hmtx = sysfont["hmtx"]
    for c in new_chars:
        code = ord(c.encode("cp1252"))
        while first + len(widths) <= code:
            widths.append(0)
        widths[code - first] = hmtx[CMAP[ord(c)]][0]
    last = max(last, first + len(widths) - 1)
    doc.xref_set_key(font_xref, "LastChar", str(last))
    doc.xref_set_key(font_xref, "Widths", "[" + " ".join(map(str, widths)) + "]")
    # ToUnicode
    tu = int(re.search(r"/ToUnicode (\d+) 0 R", fobj).group(1))
    cm = doc.xref_stream(tu).decode("latin-1")
    add = "".join("<%02x> <%04x>\n" % (ord(c.encode("cp1252")), ord(c)) for c in new_chars)
    cm = cm.replace("endcmap", "%d beginbfchar\n%sendbfchar\nendcmap" % (len(new_chars), add), 1)
    doc.update_stream(tu, cm.encode("latin-1"))


def replace_once(s, old, new):
    assert s.count(old) == 1, (old, s.count(old))
    return s.replace(old, new)


# ---------------------------------------------------------------- Supplementary Fig. 8
def fix_fig8(src, dst):
    doc = fitz.open(src)
    page = doc[0]
    (cx,) = page.get_contents()
    s = doc.xref_stream(cx).decode("latin-1")
    # the kerning Inkscape wrote must match ours
    assert tj("AOD traps") == "[(A)15(OD tr)5(aps)]TJ" and tj("atoms") == "[(a)4(t)6(oms)]TJ", tj("AOD traps")
    blk = re.search(r"BT\n7\.51534 0 0 -7\.528887 406\.268678 63\.326809 Tm\n.*?\nET", s, re.S).group(0)
    size, x0 = 7.51534, 406.268678
    old_end = x0 + advance("AOD traps") * size / 1000
    new_end = x0 + advance("moving traps") * size / 1000
    dx = round(new_end - old_end, 3)
    s = replace_once(s, blk, blk.replace(tj("AOD traps"), tj("moving traps")))
    doc.update_stream(cx, s.encode("latin-1"))
    extend_subset(doc, 9, "v")

    # legend box (form x17): move its right side by dx
    fx = 17
    f = doc.xref_stream(fx).decode("latin-1")
    assert "0.901961 0.901961 0.901961 rg" in f and f.count(" 443 ") >= 2

    path = re.search(r"rg /a0 gs\n(.*?) f\n", f, re.S).group(1)
    nums = re.findall(r"-?[\d.]+|[a-zA-Z]+", path)
    out, xy = [], []
    for t in nums:
        if re.match(r"-?[\d.]+$", t):
            xy.append(float(t))
            continue
        for i, v in enumerate(xy):
            if i % 2 == 0 and v > 430:
                v += dx
            out.append(("%.3f" % v).rstrip("0").rstrip("."))
        xy = []
        out.append(t)
    newpath = " ".join(out)
    f = f.replace(path, newpath)
    doc.update_stream(fx, f.encode("latin-1"))
    W = 443 + dx
    doc.xref_set_key(fx, "BBox", "[0 0 %s 256]" % ("%.3f" % W).rstrip("0").rstrip("."))
    page.set_mediabox(fitz.Rect(0, 0, W, 256))
    doc.save(dst, deflate=True, garbage=1)
    print("Fig. 8: dx = %.3f pt, page width %.3f pt (was 443), text end %.2f -> %.2f" % (dx, W, old_end, new_end))
    return dx


# ---------------------------------------------------------------- Supplementary Fig. 14
def fix_fig14(src, dst):
    doc = fitz.open(src)
    page = doc[0]
    (cx,) = page.get_contents()
    s = doc.xref_stream(cx).decode("latin-1")
    assert tj("rot 90") == "[(r)10(ot 90)]TJ", tj("rot 90")
    s = replace_once(s, "[(r)10(ot 90)]TJ\n4.877842 0 0 -4.905999 113.776253 59.458419 Tm\n(o)Tj\n7.504372 0 0 -7.547691 53.894191 35.065667 Tm",
                     tj("rot 90\u00b0") + "\n7.504372 0 0 -7.547691 53.894191 35.065667 Tm")
    s = replace_once(s, "(1d phased)Tj", "(1D phased)Tj")
    s = replace_once(s, "(2d phased)Tj", "(2D phased)Tj")
    s = replace_once(s, "elmina)\n4(t)6(es scaling", "elimina)\n4(t)6(es scaling")
    s = replace_once(s, "(in)4(t !)]TJ", "(in)4" + tj("t.")[1:-3] + "]TJ")
    assert tj("abbr.") == "[(abbr)53(.)]TJ" and tj("aberr.") == "[(aber)-4(r)53(.)]TJ", tj("aberr.")
    s = replace_once(s, "[(\\(no abbr)53(.\\))]TJ", "[(\\(no aber)-4(r)53(.\\))]TJ")
    doc.update_stream(cx, s.encode("latin-1"))
    extend_subset(doc, 24, "\u00b0")
    doc.save(dst, deflate=True, garbage=1)
    print("Fig. 14: text fixed")


# ---------------------------------------------------------------- SVG sources (data repo)
def fix_svgs(svg8, svg14, dx):
    t = open(svg8, encoding="utf-8").read()
    t = replace_once(t, 'y="48.98531">AOD traps</tspan>', 'y="48.98531">moving traps</tspan>')
    dmm = dx * 25.4 / 72
    old_rect = 'id="rect13-1"\n           width="8.2818832"'
    t = replace_once(t, old_rect, 'id="rect13-1"\n           width="%.7f"' % (8.2818832 + dmm / 2.5082553))
    t = replace_once(t, 'width="155.96155mm"', 'width="%.5fmm"' % (155.96155 + dmm))
    t = replace_once(t, 'viewBox="0 0 155.96155 89.964597"', 'viewBox="0 0 %.5f 89.964597"' % (155.96155 + dmm))
    open(svg8, "w", encoding="utf-8", newline="").write(t)

    t = open(svg14, encoding="utf-8").read()
    t = replace_once(t, ">1d phased</tspan>", ">1D phased</tspan>")
    t = replace_once(t, ">2d phased</tspan>", ">2D phased</tspan>")
    t = replace_once(t, "elminates scaling", "eliminates scaling")
    t = replace_once(t, "larger footprint !</tspan>", "larger footprint.</tspan>")
    t = replace_once(t, ">(no abbr.)</tspan>", ">(no aberr.)</tspan>")
    m = re.search(r'>rot 90<tspan.*?</tspan>', t, re.S)
    assert m and m.group(0).count("</tspan>") == 1 and re.search(r">o</tspan>$", m.group(0)), m and m.group(0)
    t = t.replace(m.group(0), ">rot 90\u00b0")
    open(svg14, "w", encoding="utf-8", newline="").write(t)
    print("SVGs edited")


if __name__ == "__main__":
    if sys.argv[1] == "--svg":
        fix_svgs(sys.argv[2], sys.argv[3], float(sys.argv[4]) if len(sys.argv) > 4 else 9.15)
    else:
        fix_fig8(sys.argv[1], sys.argv[2])
        fix_fig14(sys.argv[3], sys.argv[4])

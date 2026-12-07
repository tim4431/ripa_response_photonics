"""Make Matplotlib 'Type 42' fonts in a PDF valid: convert CFF outlines embedded as TrueType to real TrueType.

usage: python fix_cff_fonts.py <in.pdf> <out.pdf>      (in place: give the same path twice)

Matplotlib (pdf.fonttype 42) embeds OpenType fonts with CFF outlines, such as Myriad Pro, as
CIDFontType2 with a /FontFile2 stream that holds the OpenType ('OTTO') font. The PDF specification
reserves FontFile2 for TrueType (glyf) fonts; poppler reports 'Mismatch between font type and embedded
font file' and Adobe software may refuse the font. This tool converts each such embedded font subset
to TrueType outlines (cubic -> quadratic; outlines move by less than 2 font units = 0.2 % of the em) with fontTools.
Glyph order, glyph IDs, advance widths and every other PDF object stay as they are, so the text and
its positions are unchanged.
"""
import io
import sys

import fitz
from fontTools.pens.cu2quPen import Cu2QuPen
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.ttLib import TTFont, newTable


def _quadratic_glyphs(glyph_set, max_err=1.0):
    out = {}
    for name in glyph_set.keys():
        tt_pen = TTGlyphPen(glyph_set)
        glyph_set[name].draw(Cu2QuPen(tt_pen, max_err, reverse_direction=True))
        out[name] = tt_pen.glyph()
    return out


def otf_to_ttf(data):
    """fontTools' otf2ttf recipe, on bytes."""
    f = TTFont(io.BytesIO(data))
    assert f.sfntVersion == "OTTO" and "CFF " in f
    order = f.getGlyphOrder()
    f["loca"] = newTable("loca")
    f["glyf"] = glyf = newTable("glyf")
    glyf.glyphOrder = order
    glyf.glyphs = _quadratic_glyphs(f.getGlyphSet())
    del f["CFF "]
    if "VORG" in f:
        del f["VORG"]
    glyf.compile(f)
    hmtx = f["hmtx"]
    for name, g in glyf.glyphs.items():
        if hasattr(g, "xMin"):
            hmtx[name] = (hmtx[name][0], g.xMin)
    f["maxp"] = maxp = newTable("maxp")
    maxp.tableVersion = 0x00010000
    maxp.maxZones = 1
    maxp.maxTwilightPoints = maxp.maxStorage = maxp.maxFunctionDefs = 0
    maxp.maxInstructionDefs = maxp.maxStackElements = maxp.maxSizeOfInstructions = 0
    maxp.maxComponentElements = max((len(getattr(g, "components", []) or []) for g in glyf.glyphs.values()), default=0)
    maxp.compile(f)
    post = f["post"]
    post.formatType, post.extraNames, post.mapping, post.glyphOrder = 2.0, [], {}, order
    try:
        post.compile(f)
    except OverflowError:
        post.formatType = 3.0
    f.sfntVersion = "\000\001\000\000"
    buf = io.BytesIO()
    f.save(buf)
    check = TTFont(io.BytesIO(buf.getvalue()))
    assert check.getGlyphOrder() == order, "glyph order changed"
    return buf.getvalue(), len(order)


def fix(src, dst):
    doc = fitz.open(src)
    done = {}
    for x in range(1, doc.xref_length()):
        t, v = doc.xref_get_key(x, "FontFile2")
        if t != "xref":
            continue
        ff = int(v.split()[0])
        if ff in done:
            continue
        data = doc.xref_stream(ff)
        if data[:4] != b"OTTO":
            continue
        new, n = otf_to_ttf(data)
        doc.update_stream(ff, new)
        doc.xref_set_key(ff, "Length1", str(len(new)))
        done[ff] = (doc.xref_get_key(x, "FontName")[1], n)
    if not done:
        print("%s: nothing to fix" % src)
        doc.close()
        return 0
    if dst == src:
        doc.saveIncr()
    else:
        doc.save(dst)
    for ff, (name, n) in done.items():
        print("%s: font stream %d %s (%d glyphs) -> TrueType" % (src, ff, name, n))
    return len(done)


if __name__ == "__main__":
    fix(sys.argv[1], sys.argv[2])

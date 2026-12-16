"""Remove the manufacturer's brand marks from the CAD render in Extended Data Fig. 5a (figs/fige3.pdf).

usage: python ed_fig5_hide_brand.py <in.pdf> <out.pdf> [--svg <in.svg> <out.svg>] [--preview <dir>]
(in place: give the same path twice; vector_panels/make_vector_figures.py calls it for fige3.pdf)

The render of the scanning photodetector (embedded 3036 x 1676 RGB image, 620 ppi) shows four Thorlabs
marks: the THORLABS logo and 'www.thorlabs.com' on the detector's label plate, the THORLABS logo on the
pinhole cap and 'THORLABS' engraved on the left of the cap's rim; and three part numbers: 'APD130A2' on
the label plate, 'P5K' on the pinhole cap face and 'SM1M05' engraved on the right of the rim. All seven
are removed (author requests of 2026-12-07), and so is the product marking '(2)5 SERIES' engraved on the
translation stage at the lower left (author request of 2026-12-15; see _stage: that face is shaded, so it is
repainted from a plane fit of its shading, and only the engraving's pixels change). The rest of the label text ('Si Avalanche Photodetector',
'UV Enhanced', '200 - 1000 nm'), the CE mark, the pinhole size '5 um' and the '8-32' thread marks stay.

Six of the marks sit on flat-shaded faces (one RGB value each), so they are painted with that face's
colour inside a region that contains only the mark:
  * label plate and cap face: polygons whose whole boundary lies on the flat face (checked; the script
    aborts if a boundary pixel deviates), so the fill is seamless and nothing outside is touched;
  * left rim: a 14 px band between two concentric arcs; per row, the fill runs between the two arc
    lines, whose positions are fitted from the rows above and below the engraving and snapped to the
    dark line pixels, so the arcs stay.
The right rim band (SM1M05) is shaded: a 4 px gradient next to its inner line, a fall-off at its outer
line, and a plateau that darkens by one level from above to below the engraving. It is therefore rebuilt
row by row: the two lines are fitted from the clean rows and snapped as on the left; the band between
them is interpolated from the clean rows just above and below (aligned on the inner line for the left
half and on the outer line for the right half, weighted by row); and only the engraving's pixels (those
that differ from the rebuilt band, plus a 1 px margin) take the rebuilt values. The lines' own pixels stay.
Only these RGB samples change; the alpha mask, image size, transform and every other PDF object stay.
With --svg the same pixels are patched in the matching image embedded in the Inkscape SVG.
"""
import base64
import io
import os
import re
import sys

import fitz
import numpy as np
from PIL import Image, ImageDraw

W, H = 3036, 1676
LABEL = [(1988, 634), (2044, 621), (2044, 806), (1988, 806)]  # logo + web address on the label plate
CAP = [(1610, 874), (1741, 843), (1741, 868), (1610, 897)]      # logo on the pinhole cap face ...
# ... cut on the left by the cap's inner ring line, which the 'T' touches: right edge of that line
# (y, x) in rows where it is free; the region keeps only pixels to its right.
CAP_LINE = [(850, 1659), (856, 1649), (860, 1643), (864, 1638), (868, 1633), (870, 1631), (872, 1629),
            (880, 1621), (884, 1618), (888, 1614), (892, 1611)]
RIM_ROWS = (943, 1016)                                           # rows of the rim engraving
# Inner edges of the two arcs that bound the rim band, read off rows without engraving (and, for the
# middle, from the continuous line pixels): (y, x_left_line, x_right_line).
RIM_ARCS = [(924, 1562, 1576), (930, 1560, 1574), (936, 1558, 1572), (940, 1557, 1571), (944, 1556, 1570),
            (960, 1553, 1567), (970, 1552, 1566), (980, 1551, 1566), (990, 1551, 1566), (1000, 1552, 1567),
            (1016, 1555, 1572), (1020, 1556, 1573), (1024, 1558, 1575), (1030, 1560, 1578)]
DARK = 35  # line pixels; a line split over two columns has ~27/28 in each
CORE = 10  # core pixels of a line
MODEL = [(1960, 760), (1986, 760), (1986, 917), (1960, 917)]   # 'APD130A2' on the label plate
PINHOLE_NO = [(1659, 989), (1704, 989), (1704, 1010), (1686, 1013), (1678, 1015), (1659, 1015)]
# ^ 'P5K' on the cap face, below the pinhole; the lower edge slants to pass between the 'K' and the
#   'm' of '5 um' (which stays)
STAGE = [(667, 1305), (695, 1305), (752, 1352), (752, 1374), (688, 1374), (688, 1338), (667, 1338)]
# ^ '(2)5 SERIES' engraved on a shaded face of the translation stage (lower left; author request 2026-12-15).
#   The diagonal side runs 4 px inside the face's upper edge line (inner boundary x = 700 + 1.233 (y - 1306);
#   its dark fringe covers the 1-2 px next to it, the engraving keeps >= 5 px away); the region stays left of
#   the vertical line at x = 760, above and right of the screw hole (y >= 1342, x <= 684) and below the
#   block edge line (rows 1301-1304; the top of the 5 touches it in row 1305). Measured glyph extent: rows 1305-1370.
RIM2_ROWS = (884, 943)                           # rows of the 'SM1M05' engraving (right rim band)
RIM2_FIT = ((860, 883, 1809), (944, 974, 1817))  # clean rows that fit the two lines: (first, last, seed x in the band)
RIM2_REF = ((878, 883), (944, 949))              # clean rows the band is interpolated from (above, below)
RIM2_DEV = 8                                     # an engraving pixel differs from the rebuilt band by more


def _poly_mask(poly):
    m = Image.new("L", (W, H), 0)
    ImageDraw.Draw(m).polygon(poly, fill=1, outline=1)
    return np.asarray(m, bool)


def _ring(mask):
    """Pixels just outside the mask (8-neighbourhood)."""
    g = np.zeros_like(mask)
    for dy in (-1, 0, 1):
        for dx in (-1, 0, 1):
            g |= np.roll(np.roll(mask, dy, 0), dx, 1)
    return g & ~mask


def _flat_colour(rgb, where):
    vals, counts = np.unique(rgb[where].reshape(-1, 3), axis=0, return_counts=True)
    return vals[np.argmax(counts)]


def _snap(lum, y, fit, what):
    """Dark line pixel in row y nearest the fitted position."""
    c = [x for x in range(int(round(fit)) - 1, int(round(fit)) + 2) if lum[y, x] < DARK]
    if not c:
        sys.exit("%s: no arc line near the fit in row %d (x %.1f)" % (what, y, fit))
    return min(c, key=lambda x: abs(x - fit))


def _rim2(rgb, lum):
    """Right rim band: rebuild the shaded band under 'SM1M05' -> (mask of pixels to paint, rebuilt image)."""
    lines = {}
    for y0, y1, seed in RIM2_FIT:  # clean rows: scan from inside the band out to the two lines
        for y in range(y0, y1 + 1):
            l = r = int(round(seed))
            while lum[y, l] >= DARK:
                l -= 1
            while lum[y, r] >= DARK:
                r += 1
            lines[y] = (l, r)
            seed = (l + r) / 2
    ys = np.array(sorted(lines), float)
    fl = np.polyfit(ys, [lines[y][0] for y in ys], 2)
    fr = np.polyfit(ys, [lines[y][1] for y in ys], 2)
    resid = max(max(abs(np.polyval(fl, y) - lines[y][0]), abs(np.polyval(fr, y) - lines[y][1])) for y in lines)
    if resid > 1.5:
        sys.exit("right rim: the line fit misses the clean rows by %.1f px" % resid)
    for y in range(RIM2_ROWS[0], RIM2_ROWS[1] + 1):
        lines[y] = (_snap(lum, y, np.polyval(fl, y), "right rim"), _snap(lum, y, np.polyval(fr, y), "right rim"))

    def profile(rows, n):
        # mean band of the reference rows, resampled to n pixels: left half aligned on the inner line,
        # right half on the outer line
        acc = np.zeros((n, 3))
        for ry in rows:
            l, r = lines[ry]
            p = rgb[ry, l + 1:r].astype(float)
            for i in range(n):
                acc[i] += p[i] if i < n / 2 else p[len(p) - (n - i)]
        return acc / len(rows)

    (a0, a1), (b0, b1) = RIM2_REF
    rebuilt = rgb.astype(float)
    inside = np.zeros(rgb.shape[:2], bool)
    seed = np.zeros_like(inside)
    for y in range(RIM2_ROWS[0], RIM2_ROWS[1] + 1):
        l, r = lines[y]
        n = r - l - 1
        w = (y - a1) / (b0 - a1)
        band = (1 - w) * profile(range(a0, a1 + 1), n) + w * profile(range(b0, b1 + 1), n)
        rebuilt[y, l + 1:r] = band
        inside[y, l + 1:r] = True
        s = np.abs(rgb[y, l + 1:r] - band).max(1) > RIM2_DEV
        s[0] = s[-1] = False  # the lines' own edge pixels: their anti-aliasing varies from row to row
        seed[y, l + 1:r] = s
    return (seed | _ring(seed)) & inside, np.round(rebuilt).astype(np.uint8)


def _stage(rgb, lum):
    """'(2)5 SERIES' on the stage: the face is shaded (a smooth gradient), so it is modelled per channel as a
    plane a + b x + c y fitted to the face pixels of the region's outer ring (line and glyph pixels, which
    deviate by more than 6 levels from the ring's median, are left out). The fit must reproduce those face
    pixels within 3 levels, else the script stops. Inside the region only the engraving is painted: pixels
    deviating from the plane by more than 4 levels, grown by 1 px for the anti-aliased rim."""
    m = _poly_mask(STAGE)
    ring = _ring(m)
    face = ring & (np.abs(lum - np.median(lum[ring])) < 6)
    ys, xs = np.nonzero(face)
    A = np.column_stack([np.ones(len(xs)), xs, ys])
    yy, xx = np.nonzero(m)
    plane = np.zeros_like(rgb)
    worst = 0
    for ch in range(3):
        coef, *_ = np.linalg.lstsq(A, rgb[ys, xs, ch].astype(float), rcond=None)
        worst = max(worst, np.abs(A @ coef - rgb[ys, xs, ch]).max())
        plane[yy, xx, ch] = np.clip(np.round(coef[0] + coef[1] * xx + coef[2] * yy), 0, 255).astype(np.uint8)
    if worst > 3:
        sys.exit("stage engraving: the plane fit misses the face by %.1f levels" % worst)
    dev = np.zeros(m.shape, bool)
    dev[m] = np.abs(rgb[m].astype(int) - plane[m].astype(int)).max(1) > 4
    grown = dev.copy()
    grown[1:] |= dev[:-1]; grown[:-1] |= dev[1:]; grown[:, 1:] |= dev[:, :-1]; grown[:, :-1] |= dev[:, 1:]
    grown &= m
    return grown, plane, "%d of %d ring pixels on the face, fit within %.1f levels" % (face.sum(), ring.sum(), worst)


def patch(rgb):
    """rgb: H x W x 3 uint8 (modified copy returned) -> (patched, changed-pixel mask, report)."""
    out = rgb.copy()
    lum = rgb.astype(int).mean(2)
    report = []
    yy, xx = np.mgrid[0:H, 0:W]
    fc = np.polyfit([p[0] for p in CAP_LINE], [p[1] for p in CAP_LINE], 2)
    line_right = np.polyval(fc, yy)
    for name, poly, cut in (("label plate: logo", LABEL, None), ("cap face: logo", CAP, line_right),
                            ("label plate: model number", MODEL, None), ("cap face: part number", PINHOLE_NO, None)):
        m = _poly_mask(poly)
        ring = _ring(m)
        if cut is not None:
            m &= xx > np.round(cut)
            ring = _ring(m) & (xx > np.round(cut) + 1)  # the line side is not checked
        col = _flat_colour(rgb, ring)
        dev = np.abs(rgb[ring].astype(int) - col).max()
        if dev > 3:
            ys, xs = np.nonzero(ring & (np.abs(rgb.astype(int) - col).max(2) > 3))
            sys.exit("%s: boundary leaves the flat face (max deviation %d, e.g. x=%d y=%d)" % (name, dev, xs[0], ys[0]))
        out[m] = col
        report.append("%s: colour %s, %d px painted, boundary max deviation %d" % (name, tuple(int(c) for c in col), m.sum(), dev))
    # rim band
    ys = np.array([a[0] for a in RIM_ARCS], float)
    fl = np.polyfit(ys, [a[1] for a in RIM_ARCS], 2)
    fr = np.polyfit(ys, [a[2] for a in RIM_ARCS], 2)
    band = np.zeros((H, W), bool)
    for y in range(RIM_ROWS[0], RIM_ROWS[1] + 1):
        # The engraving's outline touches the lines in some rows, so the darkest pixel is not always the
        # line: take the dark pixel nearest the fitted position, then step inwards only onto a second core
        # pixel (very dark and still within 1 px of the fit).
        fy_l, fy_r = np.polyval(fl, y), np.polyval(fr, y)
        xl = min((x for x in range(int(round(fy_l)) - 1, int(round(fy_l)) + 2) if lum[y, x] < DARK),
                 key=lambda x: abs(x - fy_l), default=None)
        xr = min((x for x in range(int(round(fy_r)) - 1, int(round(fy_r)) + 2) if lum[y, x] < DARK),
                 key=lambda x: abs(x - fy_r), default=None)
        if xl is None or xr is None:
            sys.exit("rim: no arc line near the fit in row %d (x %.1f / %.1f)" % (y, fy_l, fy_r))
        if lum[y, xl + 1] < CORE and abs(xl + 1 - fy_l) < 1:
            xl += 1
        if lum[y, xr - 1] < CORE and abs(xr - 1 - fy_r) < 1:
            xr -= 1
        band[y, xl + 1:xr] = True
    clean = np.zeros_like(band)
    clean[RIM_ROWS[0] - 3:RIM_ROWS[0], 1559:1569] = True  # band rows just above the engraving
    col = _flat_colour(rgb, clean)
    out[band] = col
    report.append("left rim band: colour %s, %d px painted, rows %d-%d" % (tuple(int(c) for c in col), band.sum(), *RIM_ROWS))
    m2, rebuilt = _rim2(rgb, lum)
    out[m2] = rebuilt[m2]
    report.append("right rim band: rebuilt from rows %d-%d and %d-%d, %d px painted, rows %d-%d"
                  % (*RIM2_REF[0], *RIM2_REF[1], m2.sum(), *RIM2_ROWS))
    m3, plane, info = _stage(rgb, lum)
    out[m3] = plane[m3]
    report.append("stage engraving: %d px painted from a plane fit (%s)" % (m3.sum(), info))
    changed = np.any(out != rgb, axis=2)
    return out, changed, report


def _find_image(doc):
    hits = []
    for x in range(1, doc.xref_length()):
        if doc.xref_get_key(x, "Subtype")[1] == "/Image" and doc.xref_get_key(x, "Width")[1] == str(W) \
                and doc.xref_get_key(x, "Height")[1] == str(H) and doc.xref_get_key(x, "ColorSpace")[1] == "/DeviceRGB":
            hits.append(x)
    if len(hits) != 1:
        sys.exit("expected one %dx%d RGB image, found %s" % (W, H, hits))
    return hits[0]


def patch_pdf(src, dst):
    doc = fitz.open(src)
    x = _find_image(doc)
    pm = fitz.Pixmap(doc, x)
    if pm.n != 3 or pm.alpha:
        sys.exit("unexpected pixmap layout")
    rgb = np.frombuffer(pm.samples, np.uint8).reshape(H, W, 3)
    new, changed, report = patch(rgb)
    doc.update_stream(x, new.tobytes(), compress=True)
    tmp = dst + ".tmp"
    doc.save(tmp, garbage=3, deflate=True)
    doc.close()
    os.replace(tmp, dst)  # also works in place
    return rgb, new, changed, report


def patch_svg(src, dst, old_rgb, new_rgb, changed):
    """Patch every copy of the render in the SVG (the Inkscape file holds two). The SVG PNGs are RGBA and
    differ from the PDF image only under partly transparent pixels; the patched pixels are all opaque."""
    text = open(src, encoding="utf-8").read()
    n = 0

    def repl(m):
        nonlocal n
        data = re.sub(r"[\s]+|&#10;|&#13;", "", m.group(2))
        im = Image.open(io.BytesIO(base64.b64decode(data)))
        if im.size != (W, H):
            return m.group(0)
        arr = np.asarray(im.convert("RGBA")).copy()
        opaque = arr[..., 3] == 255
        if not opaque[changed].all():
            sys.exit("SVG image: a patched pixel is not opaque")
        if not np.array_equal(arr[..., :3][opaque], old_rgb[opaque]):
            sys.exit("SVG image %dx%d does not match the PDF image on its opaque pixels" % (W, H))
        arr[changed, :3] = new_rgb[changed]
        buf = io.BytesIO()
        Image.fromarray(arr).save(buf, "PNG", optimize=True)
        n += 1
        return m.group(1) + base64.b64encode(buf.getvalue()).decode("ascii")

    text = re.sub(r'(xlink:href="data:image/png;base64,)([^"]+)', repl, text)
    if n == 0:
        sys.exit("SVG: no matching image")
    open(dst, "w", encoding="utf-8", newline="").write(text)
    return n


def previews(old, new, changed, outdir):
    os.makedirs(outdir, exist_ok=True)
    for name, (x0, y0, x1, y1) in {"label": (1930, 600, 2060, 930), "cap": (1530, 830, 1760, 1040),
                                   "rim_right": (1780, 860, 1850, 970), "stage": (655, 1290, 770, 1380)}.items():
        a = Image.fromarray(old[y0:y1, x0:x1]); b = Image.fromarray(new[y0:y1, x0:x1])
        s = 3
        canvas = Image.new("RGB", ((x1 - x0) * s * 2 + 10, (y1 - y0) * s), "white")
        canvas.paste(a.resize(((x1 - x0) * s, (y1 - y0) * s), Image.NEAREST), (0, 0))
        canvas.paste(b.resize(((x1 - x0) * s, (y1 - y0) * s), Image.NEAREST), ((x1 - x0) * s + 10, 0))
        canvas.save(os.path.join(outdir, "before_after_%s.png" % name))
    ys, xs = np.nonzero(changed)
    return (xs.min(), ys.min(), xs.max(), ys.max())


if __name__ == "__main__":
    args = sys.argv[1:]
    svg = preview = None
    if "--svg" in args:
        i = args.index("--svg"); svg = args[i + 1:i + 3]; del args[i:i + 3]
    if "--preview" in args:
        i = args.index("--preview"); preview = args[i + 1]; del args[i:i + 2]
    src, dst = args
    old, new, changed, report = patch_pdf(src, dst)
    print("\n".join(report))
    print("changed pixels: %d" % changed.sum())
    if svg:
        print("SVG: %d copies of the render patched -> %s" % (patch_svg(svg[0], svg[1], old, new, changed), svg[1]))
    if preview:
        print("changed bbox (x0, y0, x1, y1):", previews(old, new, changed, preview))

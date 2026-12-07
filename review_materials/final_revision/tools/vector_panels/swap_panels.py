"""Replace raster plot panels inside a figure PDF by vector PDFs of the same panels.

usage: python swap_panels.py <figure.pdf> <figure.svg> <out.pdf> <svg_image_id>=<panel.pdf> [...]

<figure.pdf> must still contain the PNG panels (a plain Inkscape export of <figure.svg>).

For each pair, the PNG embedded in the SVG under <svg_image_id> identifies the image XObject in the
figure PDF (same pixel size and same pixels). Its 'Do' operator is replaced, in place, by a Form
XObject made from <panel.pdf>, scaled from the panel's page box onto the image's unit square. The
drawing order, clipping and position therefore stay exactly as they were; nothing else in the
figure is touched. The replaced image data are dropped from the file.
"""
import base64
import io
import re
import sys

import fitz
import numpy as np
from PIL import Image

fig_pdf, svg_path, out_pdf = sys.argv[1:4]
pairs = [a.split("=", 1) for a in sys.argv[4:]]
svg = open(svg_path, encoding="utf-8").read()


def svg_png(img_id):
    for m in re.finditer(r"<image\b[^>]*?>", svg, re.S):
        attrs = dict(re.findall(r'([\w:-]+)="([^"]*)"', m.group(0)))
        if attrs.get("id") == img_id:
            href = attrs.get("xlink:href") or attrs.get("href")
            data = base64.b64decode(re.sub(r"[\s]+|&#10;|&#13;", "", href.split(",", 1)[1]))
            return np.asarray(Image.open(io.BytesIO(data)).convert("RGBA")).astype(int)
    raise SystemExit("image id %s not in SVG" % img_id)


doc = fitz.open(fig_pdf)
page = doc[0]
images = page.get_images(full=True)  # (xref, smask, w, h, bpc, cs, alt, name, filter, referencer)


def find_xobject(png):
    h, w = png.shape[:2]
    best = None
    for im in images:
        if (im[2], im[3]) != (w, h):
            continue
        pix = fitz.Pixmap(doc, im[0])
        if pix.n - pix.alpha != 3:
            pix = fitz.Pixmap(fitz.csRGB, pix)
        rgb = np.frombuffer(pix.samples, np.uint8).reshape(pix.h, pix.w, pix.n)[..., :3].astype(int)
        mask = png[..., 3] > 200
        err = np.abs(rgb[mask] - png[..., :3][mask]).mean() if mask.any() else 0.0
        if best is None or err < best[0]:
            best = (err, im)
    if best is None:
        raise SystemExit("no image of size %dx%d in the PDF" % (w, h))
    return best


def owner_streams(referencer):
    """(xref of the object owning the Resources, list of content-stream xrefs)"""
    if referencer == 0:
        p = doc[0]  # re-fetch: inserting/deleting the temporary page invalidates page objects
        return p.xref, p.get_contents()
    return referencer, [referencer]


def resources_xobject_dict(owner):
    """Return (xref, key-path prefix) where the XObject dictionary of 'owner' can be edited."""
    t, v = doc.xref_get_key(owner, "Resources")
    if t == "xref":
        owner, prefix = int(v.split()[0]), ""
    else:
        prefix = "Resources/"
    t, v = doc.xref_get_key(owner, prefix + "XObject")
    if t == "xref":
        return int(v.split()[0]), ""
    return owner, prefix + "XObject/"


def form_from_pdf(path):
    """Copy page 1 of 'path' into doc and turn it into a Form XObject; returns (xref, bbox)."""
    src = fitz.open(path)
    n0 = doc.page_count
    doc.insert_pdf(src, from_page=0, to_page=0)
    tmp = doc[n0]
    content = tmp.read_contents()
    t, res = doc.xref_get_key(tmp.xref, "Resources")
    mb = src[0].mediabox
    x = doc.get_new_xref()
    doc.update_object(x, "<< /Type /XObject /Subtype /Form /FormType 1 /BBox [%g %g %g %g] /Resources %s >>" % (
        mb.x0, mb.y0, mb.x1, mb.y1, res))
    doc.update_stream(x, content)
    doc.delete_page(n0)
    return x, (mb.x0, mb.y0, mb.width, mb.height)


report = []
for k, (img_id, panel) in enumerate(pairs):
    png = svg_png(img_id)
    err, im = find_xobject(png)
    xref, name, referencer = im[0], im[7], im[9]
    owner, cstreams = owner_streams(referencer)
    fx, (x0, y0, W, H) = form_from_pdf(panel)
    fname = "vp%d" % k
    dx, prefix = resources_xobject_dict(owner)
    doc.xref_set_key(dx, prefix + fname, "%d 0 R" % fx)
    doc.xref_set_key(dx, prefix + name, "null")
    hits = 0
    for cs in cstreams:
        s = doc.xref_stream(cs)
        pat = re.compile(rb"/" + re.escape(name.encode()) + rb"\s+Do\b")
        n = len(pat.findall(s))
        if n:
            rep = ("q %.9g 0 0 %.9g %.9g %.9g cm /%s Do Q" % (1 / W, 1 / H, -x0 / W, -y0 / H, fname)).encode()
            s = pat.sub(lambda m: rep, s)
            doc.update_stream(cs, s)
            hits += n
    if hits != 1:
        raise SystemExit("%s: expected one 'Do' of /%s, found %d" % (img_id, name, hits))
    report.append("%-10s -> image /%s (xref %d, %dx%d px, pixel match error %.2f) replaced by %s (%.1f x %.1f pt)" % (
        img_id, name, xref, im[2], im[3], err, panel.split("/")[-1].split("\\")[-1], W, H))

doc.save(out_pdf, garbage=3, deflate=True)
print("\n".join(report))

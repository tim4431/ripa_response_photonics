"""Render old and new figure PDFs at 600 dpi and report how much changed.

usage: python verify.py <old.pdf> <new.pdf> <tag> <outdir>
"""
import sys

import fitz
import numpy as np
from PIL import Image

old, new, tag, outdir = sys.argv[1:5]
o, n = fitz.open(old)[0], fitz.open(new)[0]
print("== %s: page %s -> %s, images %d -> %d" % (tag, tuple(round(v, 2) for v in o.rect), tuple(round(v, 2) for v in n.rect),
                                               len(o.get_images()), len(n.get_images())))
fonts = sorted(set((f[3].split("+")[-1], f[1]) for f in n.get_fonts(full=True)))
print("   fonts in new:", fonts)
unembedded = [f for f in n.get_fonts(full=True) if f[1] in ("", "n/a")]
print("   unembedded fonts:", unembedded)
wo, wn = o.get_text("words"), n.get_text("words")
print("   words: %d -> %d" % (len(wo), len(wn)))


def render(p, dpi=600):
    pm = p.get_pixmap(dpi=dpi, alpha=False)
    return np.frombuffer(pm.samples, np.uint8).reshape(pm.h, pm.w, 3).astype(int)


a, b = render(o), render(n)
d = np.abs(a - b).max(axis=2)
print("   600 dpi: pixels differing at all %.2f%%, by >64 levels %.3f%%, by >128 levels %.3f%%" % (
    100 * (d > 0).mean(), 100 * (d > 64).mean(), 100 * (d > 128).mean()))
# shift test: compare blurred images (anti-aliasing differences vanish, real displacements remain)
from scipy.ndimage import gaussian_filter
ga, gb = gaussian_filter(a.mean(axis=2), 3), gaussian_filter(b.mean(axis=2), 3)
gd = np.abs(ga - gb)
print("   after 3-px blur (0.13 mm): max diff %.1f levels, pixels >32 levels: %.4f%%" % (gd.max(), 100 * (gd > 32).mean()))
img = (a * 0.35 + 165).astype(np.uint8)
img[d > 64] = [255, 0, 0]
Image.fromarray(img).resize((img.shape[1] // 3, img.shape[0] // 3)).save("%s/%s_diffmap.png" % (outdir, tag))

"""Annotate two reproduced manuscript figures for the response letter.

* existing_crosstalk_uniformity.pdf (manuscript Fig. 3): dim every panel except
  b and c with a semi-transparent gray overlay -> *_bc.pdf.
* existing_efficiency_tradeoff.pdf (Extended Data Fig. 5): mark kappa = 0.035 on
  the efficiency and linewidth curves of the 80x80 panel with stars -> *_star.pdf.
  The star positions are read from the vector curves, so they lie on the plotted
  data; the values there are printed (eta ~ 0.76, R_w ~ 1.19).

Run from the repository root. The original PDFs are not modified.
"""
from pathlib import Path

import numpy as np
import pymupdf

FIGS = Path("ripa_response_Nature_photonics/figs")
GRAY = (0.80, 0.80, 0.80)

# ----------------------------------------------------------------- Fig. 3: keep b, c
doc = pymupdf.open(FIGS / "existing_crosstalk_uniformity.pdf")
page = doc[0]
W, H = page.rect.width, page.rect.height
# Panels b, c and their colour bar fill one embedded image (x 92-257 pt); panel d's
# gray card starts at y = 79.7 pt and panel a's frame ends at x = 72 pt.
keep = pymupdf.Rect(88.0, 0.0, 257.2, 79.7)
for r in (pymupdf.Rect(0, 0, keep.x0, H),
          pymupdf.Rect(keep.x1, 0, W, H),
          pymupdf.Rect(keep.x0, keep.y1, keep.x1, H)):
    page.draw_rect(r, color=None, fill=GRAY, fill_opacity=0.72, overlay=True)
doc.save(FIGS / "existing_crosstalk_uniformity_bc.pdf", garbage=3, deflate=True)

# ----------------------------------------------------------------- Ext. Data Fig. 5: star
KAPPA = 0.035
doc = pymupdf.open(FIGS / "existing_efficiency_tradeoff.pdf")
page = doc[0]
paths = page.get_drawings()


def ticks(axis, lo, hi):
    """Positions of short tick marks along one axis of the right panel."""
    out = []
    for d in paths:
        for it in d["items"]:
            if it[0] != "l":
                continue
            a, b = it[1], it[2]
            if axis == "x" and abs(a.x - b.x) < 1e-3 and abs(a.y - b.y) < 5 and lo < a.x < hi and a.y > 140:
                out.append(a.x)
            if axis == "y" and abs(a.y - b.y) < 1e-3 and abs(a.x - b.x) < 5 and lo < a.x < hi:
                out.append(a.y)
    return sorted(set(round(v, 3) for v in out))


def curve(rgb):
    """Points of the right-panel curve with the given stroke colour, sorted in x."""
    for d in paths:
        pts = [(q.x, q.y) for it in d["items"] for q in it[1:] if hasattr(q, "x")]
        if (d.get("color") and np.allclose(d["color"], rgb, atol=0.01)
                and len(pts) > 20 and min(p[0] for p in pts) > 350):
            a = np.array(pts)
            return a[np.argsort(a[:, 0])]
    raise RuntimeError("curve not found")


xt = ticks("x", 350, 510)              # kappa = 0.00, 0.02, ..., 0.10
yt = ticks("y", 500, 510)              # right axis: eta = 1.0 ... 0.0 (top to bottom)
x0, x1 = xt[0], xt[-1]
y_top, y_bot = yt[0], yt[-1]
red = curve((0.980, 0.200, 0.102))     # power efficiency
blue = curve((0.145, 0.337, 0.682))    # linewidth broadening
x = x0 + KAPPA / 0.10 * (x1 - x0)
for pts, name in ((red, "eta"), (blue, "R_w")):
    y = float(np.interp(x, pts[:, 0], pts[:, 1]))
    frac = (y_bot - y) / (y_bot - y_top)
    print(f"kappa = {KAPPA}: {name} = {frac if name == 'eta' else 1 + 2 * frac:.3f}")
    ang = np.pi / 2 + np.arange(10) * np.pi / 5
    rad = np.where(np.arange(10) % 2 == 0, 4.6, 1.9)
    star = [pymupdf.Point(x + r * np.cos(t), y - r * np.sin(t)) for r, t in zip(rad, ang)]
    shape = page.new_shape()
    shape.draw_polyline(star + [star[0]])
    shape.finish(color=(1, 1, 1), fill=(0, 0, 0), width=0.4, closePath=True)
    shape.commit(overlay=True)
doc.save(FIGS / "existing_efficiency_tradeoff_star.pdf", garbage=3, deflate=True)

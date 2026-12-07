"""Run a panel script and write, for every PNG it saves, a vector PDF that looks the same.

usage: python export_vector_panel.py <script.py> <out_dir>

Nothing is written next to the script: every PNG the script saves goes to out_dir, together with
<stem>.pdf. The PNG lets you check that the script still reproduces the panel placed in the figure.

To make the PDF a drop-in replacement for the 600-dpi PNG:
* a 'tight' bounding box is replaced by the exact box Matplotlib computed for the PNG;
* the PDF is laid out with the text metrics of the Agg renderer at the PNG resolution (the PDF
  backend measures text at 72 dpi with hinting, which moves axes and legend rows by up to ~1 mm);
* math text is laid out at the PNG resolution too (at 72 dpi Matplotlib rounds each expression box
  up to whole points, which moves sub/superscripts by up to 1 pt);
* text, axes, ticks and ordinary lines stay vector (fonts embedded, pdf.fonttype 42 from pubstyle);
  the data artists of axes with very many of them (waterfall polygons) and collections with more
  than 100 elements are rasterized at the PNG resolution, so the data look exactly as in the PNG
  and the file stays small. Images (imshow) are raster in any case.
"""
import os
import runpy
import sys

sys.dont_write_bytecode = True  # no __pycache__ next to the panel scripts and their local modules

import matplotlib  # noqa: E402

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.backends.backend_agg import RendererAgg  # noqa: E402
from matplotlib.backends.backend_pdf import RendererPdf  # noqa: E402
from matplotlib.collections import Collection  # noqa: E402
from matplotlib.figure import Figure  # noqa: E402
from matplotlib.image import AxesImage  # noqa: E402

_AGG = {}


def _agg_metrics(self, s, prop, ismath):
    dpi = _AGG.get("dpi", 600)
    r = _AGG.setdefault(dpi, RendererAgg(10, 10, dpi))
    w, h, d = r.get_text_width_height_descent(s, prop, ismath)
    k = 72.0 / dpi
    return w * k, h * k, d * k


RendererPdf.get_text_width_height_descent = _agg_metrics
_orig_draw_math = RendererPdf.draw_mathtext


def _draw_math_hi(self, gc, x, y, s, prop, angle):
    parser = self._text2path.mathtext_parser
    orig_parse = parser.parse
    D = _AGG.get("dpi", 600)
    k = 72.0 / D

    def parse_hi(s_, dpi, prop_, **kw):
        r = orig_parse(s_, D, prop_, **kw)
        glyphs = [(f, fs, num, ox * k, oy * k) for f, fs, num, ox, oy in r.glyphs]
        rects = [(a * k, b * k, c * k, d * k) for a, b, c, d in r.rects]
        return type(r)(r.width * k, r.height * k, r.depth * k, glyphs, rects)

    parser.parse = parse_hi
    try:
        return _orig_draw_math(self, gc, x, y, s, prop, angle)
    finally:
        del parser.parse


RendererPdf.draw_mathtext = _draw_math_hi

script = os.path.abspath(sys.argv[1])
out = os.path.abspath(sys.argv[2])
os.makedirs(out, exist_ok=True)
orig_save = Figure.savefig
orig_tight = Figure.get_tightbbox
last = {}


def rec_tight(self, *a, **k):
    bb = orig_tight(self, *a, **k)
    last["bbox"] = bb
    return bb


Figure.get_tightbbox = rec_tight


def rasterize_heavy(fig):
    n = 0
    for ax in fig.axes:
        data = list(ax.lines) + list(ax.patches) + list(ax.collections) + list(ax.images)
        heavy_axes = len(data) > 200
        for art in data:
            big = isinstance(art, Collection) and len(art.get_paths()) > 100
            if (heavy_axes or big or isinstance(art, AxesImage)) and not art.get_rasterized():
                art.set_rasterized(True)
                n += 1
    return n


def patched(self, fname, *a, **kw):
    base = os.path.basename(str(fname))
    stem, ext = os.path.splitext(base)
    if ext.lower() != ".png":
        print("skipped", base)
        return
    last.clear()
    orig_save(self, os.path.join(out, base), *a, **kw)
    kw2 = dict(kw)
    if kw.get("bbox_inches") == "tight":
        pad = kw.get("pad_inches", matplotlib.rcParams["savefig.pad_inches"])
        kw2["bbox_inches"] = last["bbox"].padded(pad)
        kw2.pop("pad_inches", None)
    n = rasterize_heavy(self)
    _AGG["dpi"] = kw.get("dpi", matplotlib.rcParams["savefig.dpi"])
    orig_save(self, os.path.join(out, stem + ".pdf"), *a, **kw2)
    print("saved", base, "+ vector pdf (%d data artists rasterized)" % n)


Figure.savefig = patched
plt.show = lambda *a, **k: None
os.chdir(os.path.dirname(script))
sys.path.insert(0, os.path.dirname(script))
sys.argv = [script]
runpy.run_path(script, run_name="__main__")

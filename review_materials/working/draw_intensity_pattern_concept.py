"""Draw the conceptual figure requested in PDF annotation P3.1.

This is a diagram of the encoding principles, not a simulation or measurement.
Run from the repository root. It does not modify the response TeX.
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyArrowPatch
import numpy as np

plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10,
                     "pdf.fonttype": 42, "svg.fonttype": "none"})
fig = plt.figure(figsize=(10.5, 4.7), facecolor="white")
canvas = fig.add_axes([0, 0, 1, 1])
canvas.set(xlim=(0, 1), ylim=(0, 1))
canvas.axis("off")
ink = "#222222"
colors = ["#126893", "#B35426", "#7A4CA1"]

def label(x, y, s, **kw):
    canvas.text(x, y, s, color=ink, va="center", **kw)

def arrow(x0, x1, y):
    canvas.add_patch(FancyArrowPatch((x0, y), (x1, y), arrowstyle="-|>",
                                   mutation_scale=14, lw=1.4, color=ink))

def phase_tile(left, bottom, phase, title):
    ax = fig.add_axes([left, bottom, .135, .23])
    ax.imshow(np.mod(phase, 2*np.pi), cmap="twilight", vmin=0, vmax=2*np.pi,
              interpolation="nearest", origin="lower")
    ax.set_xticks(np.arange(-.5, 6, 1), minor=True)
    ax.set_yticks(np.arange(-.5, 6, 1), minor=True)
    ax.grid(which="minor", color="white", linewidth=1.4)
    ax.tick_params(which="both", bottom=False, left=False,
                   labelbottom=False, labelleft=False)
    for spine in ax.spines.values():
        spine.set_visible(False)
    ax.set_title(title, pad=5, fontsize=10)

def output(left, bottom, freq_colors=False):
    ax = fig.add_axes([left, bottom, .18, .30])
    ax.set(xlim=(0, 1), ylim=(0, 1), aspect="equal")
    ax.set_xticks([]); ax.set_yticks([])
    for spine in ax.spines.values():
        spine.set_color("#888888"); spine.set_linewidth(.7)
    points = [(0.30, .72), (.30, .28), (.74, .28)]
    for k, (x, y) in enumerate(points):
        c = colors[k] if freq_colors else colors[0]
        ax.add_patch(Circle((x,y), .065, facecolor=c, edgecolor="none"))
        if freq_colors:
            ax.text(x+.09,y+.06,rf"$\nu_{k+1}$", fontsize=10, color=c)
    ax.set_xlabel("Image plane", labelpad=5, fontsize=10)

x, y = np.meshgrid(np.arange(6), np.arange(6))
label(.015, .94, "a   Conventional SLM", weight="bold", fontsize=12)
label(.015, .46, "b   RIPA-SLM", weight="bold", fontsize=12)
label(.04, .67, "Programmed\namplitude / phase", ha="left", linespacing=1.5)
phase_tile(.27, .555, .7*x*x+.9*y*y+.4*x*y, r"One optical frequency")
arrow(.445, .745, .67)
label(.595, .735, "Imaging / Fourier optics", ha="center")
label(.84, .92, "Target intensity pattern", ha="center", fontsize=11)
output(.75, .53)
canvas.plot([.015,.97], [.43,.43], color="#CCCCCC", lw=.8)
phase_tile(.03, .14, .65*x+.45*y, r"$\nu_1$")
phase_tile(.225, .14, -.60*x+.45*y, r"$\nu_2$")
phase_tile(.42, .14, -.60*x-.55*y, r"$\nu_3$")
label(.195,.255,"+", ha="center", fontsize=18)
label(.39,.255,"+", ha="center", fontsize=18)
label(.285,.068,"Same beamlet aperture; frequency-dependent phase gradients", ha="center", fontsize=9)
arrow(.575,.745,.255)
label(.66,.335,"Fourier lens", ha="center")
output(.75,.115,True)
label(.845,.025,r"$\overline{I}(x,y)=\sum_k I_k(x,y)$",ha="center",fontsize=11)

out = Path("ripa_response_Nature_photonics/figs")
fig.savefig(out / "intensity_pattern_concept.pdf", bbox_inches="tight", pad_inches=.025)
preview = Path("review_materials/tmp_pdf/annotated_guidance")
preview.mkdir(parents=True, exist_ok=True)
fig.savefig(preview / "intensity_pattern_concept.png", dpi=160, bbox_inches="tight", pad_inches=.025)
plt.close(fig)

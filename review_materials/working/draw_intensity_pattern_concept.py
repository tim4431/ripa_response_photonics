"""Draw the conceptual figure requested in PDF annotation P3.1.

This is a diagram of the encoding principles, not a simulation or measurement.
Run from the repository root. It does not modify the response TeX.
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyArrowPatch, FancyBboxPatch
from matplotlib.colors import LinearSegmentedColormap
from matplotlib import font_manager
import numpy as np

font = "Myriad Pro" if any(f.name == "Myriad Pro" for f in font_manager.fontManager.ttflist) else "DejaVu Sans"
plt.rcParams.update({"font.family": font, "font.size": 10,
                     "pdf.fonttype": 42, "svg.fonttype": "none"})
fig = plt.figure(figsize=(10.5, 4.7), facecolor="white")
canvas = fig.add_axes([0, 0, 1, 1])
canvas.set(xlim=(0, 1), ylim=(0, 1))
canvas.axis("off")
ink = "#222222"
GRID_SIZE = 12
colors = ["#FF633B", "#F52620", "#D70912", "#AE0914", "#790B13"]
# One source of truth for both panels and all five Fourier phase ramps.
# Coordinates use x rightwards and y upwards, relative to the optical axis.
points = np.array([(.25, .75), (.25, .50), (.25, .25), (.50, .25), (.75, .25)])

FIG_ASPECT = 10.5/4.7  # canvas units are anisotropic; keep corners circular

def card(left, bottom, width, height):
    canvas.add_patch(FancyBboxPatch((left, bottom), width, height,
                     boxstyle="round,pad=0.012,rounding_size=0.022",
                     mutation_aspect=FIG_ASPECT,
                     facecolor="#F2F2F2", edgecolor="none", zorder=-1))

def label(x, y, s, **kw):
    canvas.text(x, y, s, color=ink, va="center", **kw)

def arrow(x0, x1, y):
    canvas.add_patch(FancyArrowPatch((x0, y), (x1, y), arrowstyle="-|>",
                                   mutation_scale=14, lw=1.4, color=ink))

def phase_tile(left, bottom, phase, title, width=.09, cmap="gray", direction=None):
    ax = fig.add_axes([left, bottom, width, width*10.5/4.7])
    ax.imshow(np.mod(phase, 2*np.pi), cmap=cmap, vmin=0, vmax=2*np.pi,
              interpolation="nearest", origin="lower", extent=(-.5,.5,-.5,.5))
    ax.set_xticks(np.linspace(-.5,.5,GRID_SIZE+1), minor=True)
    ax.set_yticks(np.linspace(-.5,.5,GRID_SIZE+1), minor=True)
    ax.grid(which="minor", color="white", linewidth=.45, alpha=.65)
    ax.set_xticks([]); ax.set_yticks([])
    ax.tick_params(which="both", bottom=False, left=False,
                   labelbottom=False, labelleft=False)
    for spine in ax.spines.values():
        spine.set_visible(False)
    ax.set_title(title, pad=5, fontsize=10)
    if direction is not None:
        direction = np.asarray(direction) / np.linalg.norm(direction) * .30
        ax.annotate("", xy=direction, xytext=-direction,
                    arrowprops=dict(arrowstyle="-|>", color="#192B35", lw=1.1))

def output(left, bottom, freq_colors=False):
    ax = fig.add_axes([left, bottom, .18, .30])
    ax.set(xlim=(0, 1), ylim=(0, 1), aspect="equal")
    ax.set_xticks([]); ax.set_yticks([])
    ax.set_facecolor("none")  # the rounded card behind provides the background
    for spine in ax.spines.values():
        spine.set_visible(False)
    for k, (x, y) in enumerate(points):
        c = colors[k] if freq_colors else "#42AFD5"
        ax.add_patch(Circle((x,y), .055, facecolor=c, edgecolor="#12303D", linewidth=1.5))
        if freq_colors:
            ax.text(x+.075,y+.055,rf"$\nu_{k+1}$", fontsize=9, color=c)
    ax.set_xlabel("Image plane", labelpad=9, fontsize=10)

# Panel a card encloses the label, the phase tile and its title.
card(.02,.535,.575,.325)
card(.02,.14,.575,.23)
card(.745,.542,.20,.276)
card(.745,.132,.20,.266)
label(.015, .94, "a   Conventional SLM", weight="bold", fontsize=12)
label(.015, .46, "b   RIPA-SLM", weight="bold", fontsize=12)
label(.04, .67, "Programmed\namplitude / phase", ha="left", linespacing=1.5)
phase_tile(.36, .555, np.random.default_rng(7).uniform(0,2*np.pi,(GRID_SIZE,GRID_SIZE)),
           "One optical frequency", width=.12)
arrow(.615, .735, .67)
label(.675, .765, "Fourier\noptics", ha="center")
label(.84, .92, "Target intensity pattern", ha="center", fontsize=11)
output(.75, .53)
canvas.plot([.015,.97], [.43,.43], color="#CCCCCC", lw=.8)
# Sample the phase once at each beamlet center: each visible grid cell
# represents one beamlet with a single, uniform phase color.
cell_centers = (np.arange(GRID_SIZE) + .5) / GRID_SIZE - .5
x, y = np.meshgrid(cell_centers, cell_centers)
for k, (px, py) in enumerate(points):
    # With the Fourier kernel exp[-i(kx*x + ky*y)], a positive phase
    # slope maps to a positive image-plane displacement (no axis inversion).
    dx, dy = np.array([px, py]) - .5
    phase = 2*np.pi*8*(dx*x + dy*y)
    cmap = LinearSegmentedColormap.from_list(f"phase_{k}", ["#FFFFFF",colors[k]])
    phase_tile(.03+.115*k, .15, phase, rf"$\nu_{k+1}$", cmap=cmap, direction=(dx,dy))
    if k < 4:
        label(.132+.115*k,.25,"+",ha="center",fontsize=13)
label(.31,.075,"Same beamlet aperture; arrows show increasing phase", ha="center", fontsize=9)
arrow(.615,.735,.255)
label(.675,.35,"Fourier\nlens",ha="center")
output(.75,.115,True)
label(.845,.008,r"$\overline{I}(x,y)=\sum_k I_k(x,y)$",ha="center",fontsize=11)

out = Path("ripa_response_Nature_photonics/figs")
fig.savefig(out / "intensity_pattern_concept.pdf", bbox_inches="tight", pad_inches=.025)
preview = Path("review_materials/tmp_pdf/annotated_guidance")
preview.mkdir(parents=True, exist_ok=True)
fig.savefig(preview / "intensity_pattern_concept.png", dpi=160, bbox_inches="tight", pad_inches=.025)
plt.close(fig)

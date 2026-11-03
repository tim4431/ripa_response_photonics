"""Draw Figure R1, requested in PDF annotation P3.1.

This is a diagram of the encoding principles, not a measurement. The phase masks
are computed: panel a is a weighted Gerchberg-Saxton solution for the five spots
and panel b uses their phase ramps. The spot profiles are schematic Gaussians.
Run from the repository root. It does not modify the response TeX.

Requires XeLaTeX and Myriad Pro. The pgf backend embeds the OpenType (CFF) font
correctly; matplotlib's pdf backend mislabels it as TrueType at pdf.fonttype 42.
"""
from pathlib import Path

import matplotlib
matplotlib.use("pgf")
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap, to_rgb
from matplotlib.patches import FancyArrowPatch, Rectangle
from matplotlib import patheffects
import numpy as np

# Text is set in text mode so that every glyph, including Greek, is Myriad Pro.
plt.rcParams.update({"pgf.texsystem": "xelatex", "pgf.rcfonts": False,
                     "pgf.preamble": r"\usepackage{fontspec}\setsansfont{Myriad Pro}[Numbers=Lining,"
                                     r"BoldFont={Myriad Pro Bold}]\pagestyle{empty}",
                     "font.family": "sans-serif", "font.size": 7.5, "savefig.dpi": 600})
WIDTH, HEIGHT = 160, 60.4  # mm; included at width=160mm, so it prints 1:1
TILE, GAP, PANEL_GAP = 18.2, 3.2, 12.0
LEFT = 4.0  # room for the row headers
PHASE_TOP, IMAGE_TOP = 10.0, 37.2
BOTTOM_LABEL = IMAGE_TOP + TILE + 3.6
TWO_PI = 2*np.pi
GRID_SIZE = 12
WAIST = .075  # 1/e^2 radius in image-panel widths
ink = "#222222"
gray = "#8C8C8C"
blue = "#2F9CC4"
# The manuscript's frequency ramp (Fig. 3a), widened so that neighbours separate.
colors = ["#FFA23F", "#F2662B", "#D9261F", "#A5121F", "#6A0D1A"]
# One source of truth for both panels and all five Fourier phase ramps.
# Coordinates use x rightwards and y upwards, relative to the optical axis.
points = np.array([(.25, .75), (.25, .50), (.25, .25), (.50, .25), (.75, .25)])

fig = plt.figure(figsize=(WIDTH/25.4, HEIGHT/25.4), facecolor="white")
canvas = fig.add_axes([0, 0, 1, 1])  # all canvas coordinates are mm from top left
canvas.set(xlim=(0, WIDTH), ylim=(HEIGHT, 0))
canvas.axis("off")

def subscript(symbol, index):
    return rf"\textit{{{symbol}}}\textsubscript{{{index}}}"

def label(x, y, s, ha="center", **kw):
    canvas.text(x, y, s, color=ink, ha=ha, va="baseline", **kw)

def tile_axes(left, top, width=TILE, height=TILE):
    ax = fig.add_axes([left/WIDTH, 1 - (top + height)/HEIGHT, width/WIDTH, height/HEIGHT])
    ax.set_xticks([]); ax.set_yticks([])
    for spine in ax.spines.values():
        spine.set_linewidth(.5)
        spine.set_color(ink)
    return ax

def arrow(ax, start, end, color, lw, head, halo=False):
    patch = FancyArrowPatch(start, end, arrowstyle=f"-|>,head_length={head},head_width={head/2.4}",
                            mutation_scale=1, lw=lw, color=color, shrinkA=0, shrinkB=0)
    if halo:
        patch.set_path_effects([patheffects.withStroke(linewidth=lw + 1.3, foreground="white")])
    ax.add_patch(patch)

def phase_map(color):
    """Color marks the frequency bin; shading runs from white (0) to full color (2 pi)."""
    return LinearSegmentedColormap.from_list("phase", ["#FFFFFF", color])

def phase_tile(left, top, phase, color, direction=None):
    ax = tile_axes(left, top)
    edges = np.linspace(-.5, .5, GRID_SIZE + 1)
    ax.pcolormesh(edges, edges, np.mod(phase, TWO_PI), cmap=phase_map(color), vmin=0, vmax=TWO_PI,
                  edgecolors="white", linewidth=.25)
    if direction is not None:
        tip = np.asarray(direction) / np.linalg.norm(direction) * .30
        arrow(ax, -tip, tip, ink, lw=.8, head=3.4, halo=True)

def image_tile(left, top, spots, displacement=None, spot_labels=()):
    """Gaussian spots, given as (x, y, color), on a white image plane."""
    ax = tile_axes(left, top)
    ax.set(xlim=(0, 1), ylim=(0, 1))
    axis = (np.arange(400) + .5) / 400
    x, y = np.meshgrid(axis, axis)
    rgb = np.ones((*x.shape, 3))
    for px, py, c in spots:
        spot = np.exp(-2*((x - px)**2 + (y - py)**2) / WAIST**2)[..., None]
        spot[spot < .01] = 0  # keep the plane paper-white between spots
        rgb -= spot * (1 - np.array(to_rgb(c)))
    ax.imshow(rgb, origin="lower", extent=(0, 1, 0, 1), interpolation="none", aspect="auto")
    ax.plot([.46, .54, np.nan, .5, .5], [.5, .5, np.nan, .46, .54], color=gray, lw=.4)
    if displacement is not None:
        end = np.array(displacement)
        stop = .5 + (end - .5) * (1 - WAIST/np.linalg.norm(end - .5))
        arrow(ax, (.5, .5), tuple(stop), ink, lw=.6, head=3)
    for x_text, y_text, s in spot_labels:
        ax.text(x_text, y_text, s, color=ink, ha="center", va="baseline")

def hologram(ramps, iterations=40):
    """Weighted Gerchberg-Saxton phase mask that sends equal power to each ramp."""
    rng = np.random.default_rng(7)
    theta, weights = rng.uniform(0, TWO_PI, len(ramps)), np.ones(len(ramps))
    for _ in range(iterations):
        mask = np.angle(sum(w*np.exp(1j*(r + t)) for w, r, t in zip(weights, ramps, theta)))
        overlap = np.array([np.mean(np.exp(1j*(mask - r))) for r in ramps])
        theta, weights = np.angle(overlap), weights * np.abs(overlap).mean() / np.abs(overlap)
    return mask

# Sample the phase once at each beamlet center: each visible grid cell
# represents one beamlet with a single, uniform phase.
cell_centers = (np.arange(GRID_SIZE) + .5) / GRID_SIZE - .5
x, y = np.meshgrid(cell_centers, cell_centers)
# With the Fourier kernel exp[-i(kx*x + ky*y)], a positive phase
# slope maps to a positive image-plane displacement (no axis inversion).
ramps = [TWO_PI*8*((px - .5)*x + (py - .5)*y) for px, py in points]
target_spots = [(px, py, c) for (px, py), c in zip(points, colors)]

# Panel a
label(0, 2.8, r"\textbf{a}", ha="left", fontsize=8)
label(LEFT, 2.8, r"\textbf{Conventional SLM}", ha="left", fontsize=8)
label(LEFT, 6.2, "One optical frequency", ha="left")
label(LEFT + TILE/2, 9.2, subscript("ν", 0))
phase_tile(LEFT, PHASE_TOP, hologram(ramps), blue)
image_tile(LEFT, IMAGE_TOP, [(px, py, blue) for px, py in points])
label(LEFT + TILE/2, BOTTOM_LABEL, r"Target \textit{I}(\textit{x}, \textit{y})")
middle = (PHASE_TOP + TILE + IMAGE_TOP) / 2
arrow(canvas, (LEFT + TILE/2, PHASE_TOP + TILE + 1.2), (LEFT + TILE/2, IMAGE_TOP - 1.2), ink, lw=.6, head=3.4)
label(LEFT + TILE/2 + 1.6, middle + .9, "Fourier lens", ha="left")

# Panel b
b_left = LEFT + TILE + PANEL_GAP
step = TILE + GAP
label(b_left - 4, 2.8, r"\textbf{b}", ha="left", fontsize=8)
label(b_left, 2.8, r"\textbf{RIPA-SLM}", ha="left", fontsize=8)
label(b_left, 6.2, "Five optical frequencies, one beamlet aperture", ha="left")
for k, ((px, py), ramp, c) in enumerate(zip(points, ramps, colors)):
    left = b_left + step*k
    center = left + TILE/2
    label(center, 9.2, subscript("ν", k + 1))
    phase_tile(left, PHASE_TOP, ramp, c, direction=(px - .5, py - .5))
    image_tile(left, IMAGE_TOP, [(px, py, c)], displacement=(px, py))
    label(center, BOTTOM_LABEL, subscript("I", k + 1))
    arrow(canvas, (center, PHASE_TOP + TILE + 1.2), (center, IMAGE_TOP - 1.2), ink, lw=.6, head=3.4)
    canvas.text(left + TILE + GAP/2, IMAGE_TOP + TILE/2, "=" if k == 4 else "+", fontsize=9,
                color=ink, ha="center", va="center")
label(b_left + step*4 + TILE/2 + 1.6, middle + .9, "Fourier lens", ha="left")

# The sum: same target as panel a, with each spot labelled by its frequency.
sum_left = b_left + step*5
image_tile(sum_left, IMAGE_TOP, target_spots,
           spot_labels=[(.09, .715, subscript("ν", 1)), (.09, .465, subscript("ν", 2)),
                        (.25, .06, subscript("ν", 3)), (.50, .06, subscript("ν", 4)),
                        (.75, .06, subscript("ν", 5))])
label(sum_left + TILE/2, BOTTOM_LABEL, r"\textit{Ī} = ∑\textsubscript{\textit{k}} \textit{I}\textsubscript{\textit{k}}")

# Legends share the free cell above the sum.
bar = tile_axes(sum_left, PHASE_TOP + 3.0, height=1.8)
bar.imshow(np.linspace(0, 1, 256)[None, :], cmap=phase_map(ink), aspect="auto", interpolation="none")
label(sum_left + TILE/2, PHASE_TOP + 1.9, "Phase")
label(sum_left, PHASE_TOP + 7.9, "0", ha="left")
label(sum_left + TILE, PHASE_TOP + 7.9, "2π", ha="right")
chip_gap = .3
chip_width = (TILE - 4*chip_gap) / 5
for k, c in enumerate(colors):
    canvas.add_patch(Rectangle((sum_left + (chip_width + chip_gap)*k, PHASE_TOP + 13.2),
                               chip_width, 1.8, facecolor=c, edgecolor="none"))
label(sum_left + TILE/2, PHASE_TOP + 12.1, "Frequency")
label(sum_left, PHASE_TOP + 17.9, subscript("ν", 1), ha="left")
label(sum_left + TILE, PHASE_TOP + 17.9, subscript("ν", 5), ha="right")

# Row headers
for top, s in [(PHASE_TOP, "Phase profile"), (IMAGE_TOP, "Image plane")]:
    canvas.text(1.4, top + TILE/2, s, color=ink, rotation=90, ha="center", va="center")

out = Path("ripa_response_Nature_photonics/figs")
fig.savefig(out / "intensity_pattern_concept.pdf")
plt.close(fig)

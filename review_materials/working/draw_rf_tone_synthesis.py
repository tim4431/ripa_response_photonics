"""Draw the RF tone-synthesis schematic for the speed / frame-rate response.

Schematic only (no data). Panel c reflects the "comb" overlay of the
author's ZCU216 repository (github.com/tim4431/ripa_rfsoc):
  gateware/comb/README.md, gateware/comb/rtl/comb_spectrum.sv,
  gateware/comb/rtl/ifft4096_ssr16.sv, python/ripa/profiles.py,
  python/ripa/drivers.py (class Comb), docs/HISTORY.md.
The frequency translation to the 9-13 GHz EOM band in panel d is NOT in
that repository and is labelled as proposed. The waveform in panel b is an
illustrative sum of the panel-a tones with random phases.

Run from the repository root. It does not modify the response TeX.
The figure is drawn at its printed size (160 mm wide), in mm coordinates
with aspect 1, so rounded corners stay circular.
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.patches import Circle, FancyArrowPatch, FancyBboxPatch
import numpy as np

font = "Myriad Pro" if any(f.name == "Myriad Pro" for f in font_manager.fontManager.ttflist) else "DejaVu Sans"
plt.rcParams.update({"font.family": font, "font.size": 7,
                     "pdf.fonttype": 42, "svg.fonttype": "none"})

W, H = 160.0, 116.0                      # mm
fig = plt.figure(figsize=(W / 25.4, H / 25.4), facecolor="white")
ax = fig.add_axes([0, 0, 1, 1])
ax.set(xlim=(0, W), ylim=(0, H))
ax.set_aspect("equal")
ax.axis("off")

ink = "#222222"
mid = "#8C8C8C"
card_gray = "#F2F2F2"
spot_blue = "#42AFD5"
spot_edge = "#12303D"
reds = ["#FF633B", "#F52620", "#D70912", "#AE0914", "#790B13"]
red_map = LinearSegmentedColormap.from_list("reds", reds)

# One source of truth for the target pattern used in panels a, b and d.
N = 4
pattern = np.array([[1, 0, 1, 1],
                    [1, 1, 0, 1],
                    [0, 1, 1, 0],
                    [1, 0, 1, 1]])
rng = np.random.default_rng(11)
amps = pattern * rng.uniform(.72, 1.0, (N, N))      # A_m per site (illustrative)
phases = rng.uniform(0, 2 * np.pi, (N, N))         # phi_m per site
HI = (2, 1)                                        # highlighted site, m = N*i + j
m_hi = N * HI[0] + HI[1]


def card(x, y, w, h, fc=card_gray, ec="none", lw=0.0, ls="-", r=2.2, z=-2):
    ax.add_patch(FancyBboxPatch((x, y), w, h,
                 boxstyle=f"round,pad=0,rounding_size={r}",
                 facecolor=fc, edgecolor=ec, linewidth=lw, linestyle=ls,
                 zorder=z))


def text(x, y, s, size=7, **kw):
    kw.setdefault("color", ink)
    kw.setdefault("va", "center")
    ax.text(x, y, s, fontsize=size, **kw)


def arrow(p0, p1, lw=1.0, ls="-", color=ink, ms=8, **kw):
    ax.add_patch(FancyArrowPatch(p0, p1, arrowstyle="-|>", mutation_scale=ms,
                                 lw=lw, ls=ls, color=color,
                                 shrinkA=0, shrinkB=0, **kw))


def panel_title(x, y, letter, title):
    text(x, y, letter, size=9, weight="bold", ha="left")
    text(x + 4.2, y, title, size=8, weight="bold", ha="left")


def block(x, y, w, h, title, lines, dashed=False, tag=None):
    card(x, y, w, h, fc="white", ec=ink, lw=0.6, ls=(0, (3, 2)) if dashed else "-",
         r=1.6, z=-1)
    cx = x + w / 2
    n = len(lines)
    top = y + h / 2 + 2.0 * n / 2 + 0.6
    text(cx, top, title, size=7, weight="bold", ha="center")
    for k, s in enumerate(lines):
        text(cx, top - 3.1 - 2.9 * k, s, size=6.3, ha="center")
    if tag is not None:
        text(cx, y + h + 1.6, tag, size=6, ha="center", style="italic", color="#555555")


def spot_grid(x0, y0, pitch, radius, lw=0.9, highlight=False, off_style=True):
    """Draw the target pattern; (x0, y0) is the centre of site (0, 0)."""
    for i in range(N):
        for j in range(N):
            cx, cy = x0 + pitch * j, y0 - pitch * i
            if pattern[i, j]:
                ax.add_patch(Circle((cx, cy), radius, facecolor=spot_blue,
                                    edgecolor=spot_edge, linewidth=lw, zorder=2))
            elif off_style:
                ax.add_patch(Circle((cx, cy), radius, facecolor="none",
                                    edgecolor="#BDBDBD", linewidth=0.6, zorder=2))
            if highlight and (i, j) == HI:
                ax.add_patch(Circle((cx, cy), radius + 1.0, facecolor="none",
                                    edgecolor=ink, linewidth=0.8, zorder=3))


# ----------------------------------------------------------------- panel a
oy = 4.0                                            # vertical offset of panels a, b
card(1, 61 + oy, 76, 44)
panel_title(1.5, 108.8 + oy, "a", "Ordered pattern = tones on a \u03b4\u03bd grid")

gx, gy, gp = 9.5, 96.0 + oy, 6.2
spot_grid(gx, gy, gp, 2.0, highlight=True)
text(gx + 1.5 * gp, gy + 5.3, "target sites (i, j)", size=6.3, ha="center")
arrow((gx - 4.6, gy + 1.5), (gx - 4.6, gy - 3 * gp - 1.5), lw=0.6, ms=5)
text(gx - 5.9, gy - 1.5 * gp, "i", size=6.5, ha="center", style="italic")
jy = gy - 3 * gp - 4.4
arrow((gx - 1.5, jy), (gx + 3 * gp + 1.5, jy), lw=0.6, ms=5)
text(gx + 1.5 * gp, jy - 1.9, "j", size=6.5, ha="center", style="italic")

# Spectrum: one bin per site, m = N i + j.
sx0, dx, base, hmax = 37.0, 2.45, 71.5 + oy, 17.0
xs = sx0 + dx * np.arange(N * N)
flat_a = amps.ravel()
for m, (x, a) in enumerate(zip(xs, flat_a)):
    if a > 0:
        ax.plot([x, x], [base, base + hmax * a], color=ink, lw=1.0,
                solid_capstyle="butt")
        ax.add_patch(Circle((x, base + hmax * a), .45, color=ink, zorder=3))
    else:
        ax.plot([x, x], [base, base + .9], color=mid, lw=0.6)
arrow((sx0 - 2.0, base), (xs[-1] + 3.6, base), lw=0.7, ms=6)
text(xs[-1] + 3.6, base - 2.4, r"$\nu_{\mathrm{mod}}$", size=7, ha="center")
# delta-nu bracket between bins 0 and 1
by = base - 2.1
ax.plot([xs[0], xs[0], xs[1], xs[1]], [by + .6, by, by, by + .6], color=ink, lw=0.5)
text((xs[0] + xs[1]) / 2, by - 2.0, r"$\delta\nu$", size=7, ha="center")
text(60.0, base - 6.6, r"$\nu_{\mathrm{mod}} = (m_0 + m)\,\delta\nu,\ \ m = N i + j$",
     size=6.8, ha="center")
# highlighted tone (same site as the ringed spot)
xh, ah = xs[m_hi], flat_a[m_hi]
ax.add_patch(Circle((xh, base + hmax * ah), 1.05, facecolor="none",
                    edgecolor=ink, linewidth=0.8, zorder=4))
ax.plot([xh, xh], [base + hmax * ah + 1.2, base + hmax + 1.3], color=ink, lw=0.5)
text(xh, base + hmax + 4.3, f"site ({HI[0]}, {HI[1]})\nm = {N}\u00b7{HI[0]} + {HI[1]} = {m_hi}",
     size=6.3, ha="center", linespacing=1.2)
text(xs[7] + 1.0, 101.0 + oy, r"one tone per site: amplitude $A_m$, phase $\varphi_m$",
     size=6.3, ha="center")
arrow((30.0, 87.0 + oy), (34.4, 87.0 + oy), lw=0.9, ms=7)

# ----------------------------------------------------------------- panel b
card(84, 61 + oy, 75, 44)
panel_title(84.5, 108.8 + oy, "b", "The whole drive is one period, 1/\u03b4\u03bd long")
arrow((77.6, 84.0 + oy), (83.4, 84.0 + oy), lw=1.1, ms=8)
text(80.5, 87.4 + oy, "IFFT", size=6.5, ha="center", weight="bold")

tx0, T, base_b, amp_b = 89.0, 26.0, 82.0 + oy, 9.0
t = np.linspace(0, 2.55, 4000)                       # in units of T = 1/dnu
mvals = 1 + np.arange(N * N)                         # m0 = 1 for display
V = np.zeros_like(t)
for m, a, p in zip(mvals, flat_a, phases.ravel()):
    V += a * np.cos(2 * np.pi * m * t + p)
V *= amp_b / np.abs(V).max()
xt = tx0 + T * t
first = t <= 1.0
card(tx0 - 1.0, base_b - amp_b - 2.0, T + 2.0, 2 * amp_b + 4.0, fc="white", r=1.4, z=-1)
ax.plot(xt[~first], base_b + V[~first], color="#A0A0A0", lw=0.55)
ax.plot(xt[first], base_b + V[first], color=ink, lw=0.65)
ya = base_b - amp_b - 3.4
arrow((tx0 - 1.0, ya), (tx0 + 2.55 * T + 2.0, ya), lw=0.7, ms=6)
text(tx0 + 2.55 * T + 2.0, ya - 2.2, "t", size=7, ha="center", style="italic")
yb = base_b + amp_b + 3.6
ax.add_patch(FancyArrowPatch((tx0, yb), (tx0 + T, yb), arrowstyle="<|-|>",
                             mutation_scale=5, lw=0.6, color=ink, shrinkA=0, shrinkB=0))
text(tx0 + T / 2, yb + 2.3, r"$T = 1/\delta\nu$  (one frame)", size=6.5, ha="center")
for k in (1, 2):
    ax.plot([tx0 + k * T] * 2, [base_b - amp_b - 1.2, base_b + amp_b + 1.2],
            color=mid, lw=0.5, ls=(0, (2, 1.5)))
text(tx0 + 1.75 * T, yb + 2.3, "replayed: V(t + T) = V(t)", size=6.5, ha="center",
     color="#555555")
text(121.5, 100.4 + oy, r"$V(t)=\Sigma_m\, A_m \cos(2\pi m\,\delta\nu\, t+\varphi_m)$",
     size=7, ha="center")
text(121.5, 64.9 + oy, "every tone fits an integer number of cycles in T,\n"
     "so looping one frame is seamless and phase-continuous",
     size=6.3, ha="center", linespacing=1.25)

# ----------------------------------------------------------------- panel c
card(1, 32.5, 158, 24.5)
panel_title(1.5, 60.6, "c", "ZCU216 RFSoC synthesis chain (implemented and bench-tested)")
bw, bh, by0 = 33.5, 14.0, 40.0
bx = [4.0, 43.0, 82.0, 121.5]
block(bx[0], by0, bw, bh, "ARM host (Python)",
      [r"writes $A_m e^{i\varphi_m}$ per bin", "4096 bins \u00d7 {I16, Q16}"])
block(bx[1], by0, bw, bh, "Spectrum RAM (BRAM)",
      ["two 4096-bin buffers", "swap at next frame boundary"])
block(bx[2], by0, bw, bh, "Streaming IFFT-4096",
      ["recomputed every 0.833 \u00b5s frame", "16 samples/clock, 307.2 MHz"])
block(bx[3], by0, bw, bh, "RF-DAC",
      ["2\u00d7 interpolation, 2.4576 GHz NCO", "9.8304 GS/s, output 0\u20134.9 GHz"])
for k in range(3):
    x0, x1 = bx[k] + bw + 0.4, bx[k + 1] - 0.4
    arrow((x0, by0 + bh / 2), (x1, by0 + bh / 2), lw=1.0, ms=7)
notes = ["full-map load \u2248 0.3 ms (measured)",
         "glitch-free, phase-continuous switch",
         "frame = 4096 samples = 1/(1.2 MHz)",
         "8 channels per board"]
for x, s in zip(bx, notes):
    text(x + bw / 2, 36.4, s, size=6.1, ha="center", color="#444444")

# ----------------------------------------------------------------- panel d
card(1, 1, 158, 23.5)
panel_title(1.5, 28.2, "d", "RF tones to spots (frequency translation proposed; optics as in the experiment)")
dy0, dh = 4.5, 14.0
block(4.0, dy0, 33.0, dh, "Frequency translation",
      ["0–4.9 GHz to 9–13 GHz", "mixer + LO (proposed)"], dashed=True)
block(42.0, dy0, 31.0, dh, "RF amp + EOM",
      ["Thorlabs LNY7810A", "+1-sideband optical filter"])
arrow((37.4, dy0 + dh / 2), (41.6, dy0 + dh / 2), lw=1.0, ms=7)
arrow((73.4, dy0 + dh / 2), (77.6, dy0 + dh / 2), lw=1.0, ms=7)

# optical tones, coloured with the optical reds
ox0, odx, obase, oh = 80.0, 1.45, 8.0, 10.0
oxs = ox0 + odx * np.arange(N * N)
for m, (x, a) in enumerate(zip(oxs, flat_a)):
    if a > 0:
        ax.plot([x, x], [obase, obase + oh * a], color=red_map(m / (N * N - 1)),
                lw=1.1, solid_capstyle="butt")
ax.plot([ox0 - 1.2, oxs[-1] + 1.2], [obase, obase], color=ink, lw=0.6)
text((ox0 + oxs[-1]) / 2, obase - 2.3, r"optical tones $\nu_L+\nu_{\mathrm{mod}}$",
     size=6.3, ha="center")
arrow((oxs[-1] + 2.4, dy0 + dh / 2), (106.6, dy0 + dh / 2), lw=1.0, ms=7)
block(107.0, dy0, 24.0, dh, "RIPA-SLM", ["frequency", "to position"])
arrow((131.4, dy0 + dh / 2), (135.6, dy0 + dh / 2), lw=1.0, ms=7)
spot_grid(139.5, 18.0, 3.9, 1.25, lw=0.6, off_style=False)
text(145.35, 2.9, "spots", size=6.3, ha="center")

out = Path("ripa_response_Nature_photonics/figs")
fig.savefig(out / "rf_tone_synthesis.pdf", bbox_inches="tight", pad_inches=.02)
preview = Path("review_materials/tmp_pdf/annotated_guidance")
preview.mkdir(parents=True, exist_ok=True)
fig.savefig(preview / "rf_tone_synthesis.png", dpi=220, bbox_inches="tight", pad_inches=.02)
plt.close(fig)

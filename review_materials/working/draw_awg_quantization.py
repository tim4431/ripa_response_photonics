"""Check whether 8-bit AWG quantization can explain the background in Fig. 3c.

Simulation and illustration, not a measurement (except panel c rows 1-2, which
re-analyse the published Fig. 3b,c images). Run from the repository root.
It does not modify the response TeX.

Model (representative, not the exact experimental frequency list):
  * 11 equal-amplitude tones on the RIPA grid nu = (2i + j/N) FSR2, N = 11,
    FSR2 = FSR1/R, arranged as the "S" of Fig. 3c (3 columns j = 0, 2, 4;
    5 rows i), centred near 11 GHz.
  * Keysight M8195A at 65 GSa/s, segment length 5504 samples (a multiple of the
    128-sample granularity) so the waveform is exactly periodic and the grid
    spacing is fs/5504 = 11.81 MHz (close to FSR2/11 = 11.79 MHz).
  * V(t) = sum_k cos(2 pi nu_k t + phi_k) / sum_k A_k, quantized to 8 bits
    (and 14 bits for comparison). Phases: zero, Schroeder, random.
  * EOM: field exp(i beta_FS V(t)) with beta_FS = 1.34 rad at AWG full scale,
    from a J1(beta)^2 fit to the measured +1-order response (Supp. Fig. S3b).
  * RF chain: memoryless cubic matched to OIP3 of ZX60-10223G+ (+18 dBm,
    10-12 GHz, Mini-Circuits data sheet), MGA-22-13 (+32 dBm, third-party
    listing), and the M8195A two-tone IMD (-42 dBc, data sheet v1.0).
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager
from matplotlib.colors import LinearSegmentedColormap, Normalize, to_rgb
from matplotlib.lines import Line2D
from matplotlib.patches import FancyBboxPatch, Rectangle
import numpy as np
from scipy.ndimage import shift as nd_shift
from scipy.optimize import least_squares
from scipy.special import j1

# ----------------------------------------------------------------- style
font = "Myriad Pro" if any(f.name == "Myriad Pro" for f in font_manager.fontManager.ttflist) else "DejaVu Sans"
plt.rcParams.update({"font.family": font, "font.size": 8, "axes.labelsize": 8,
                     "xtick.labelsize": 7, "ytick.labelsize": 7, "legend.fontsize": 7,
                     "axes.linewidth": 0.6, "xtick.major.width": 0.6, "ytick.major.width": 0.6,
                     "xtick.minor.width": 0.4, "ytick.minor.width": 0.4,
                     "pdf.fonttype": 42, "svg.fonttype": "none", "mathtext.fontset": "custom",
                     "mathtext.rm": font, "mathtext.it": f"{font}:italic"})
ink = "#222222"
reds = ["#FF633B", "#F52620", "#D70912", "#AE0914", "#790B13"]
blue = "#42AFD5"
slate = "#192B35"
gray = "#8C8C8C"
for key in ("axes.edgecolor", "axes.labelcolor", "xtick.color", "ytick.color", "text.color"):
    plt.rcParams[key] = ink

# ----------------------------------------------------------------- model
FS = 65e9
L0 = 5504
DNU = FS / L0
FSR1 = 3.19e9
R = 24.6
NCOL = 11
X_PERIOD = 156.0                       # f*lambda/p in um (d_x = 14.2 um = X/11, d_y = 12.7 um = 2X/R)
S_SITES = [(0, 4), (1, 4), (2, 4), (0, 3), (0, 2), (1, 2), (2, 2), (2, 1), (0, 0), (1, 0), (2, 0)]
M_TONES = np.array(sorted(880 + 22 * r + 2 * c for c, r in S_SITES))
K = len(M_TONES)
BAND = (9e9, 13e9)
M_BAND = np.arange(int(np.ceil(BAND[0] / DNU)), int(np.floor(BAND[1] / DNU)) + 1)
M_SPUR = np.setdiff1d(M_BAND, M_TONES)
BETA_FS = 1.34
SEED = 35                              # random-phase draw closest to the median of 40 draws
N_RANDOM = 40
OS = 8
n = np.arange(L0)


def phases(kind, seed=SEED):
    k = np.arange(K)
    if kind == "zero":
        return np.zeros(K)
    if kind == "schroeder":
        return -np.pi * k * (k + 1) / K
    return np.random.default_rng(seed).uniform(0, 2 * np.pi, K)


def waveform(ph):
    v = np.cos(2 * np.pi * np.outer(M_TONES, n) / L0 + ph[:, None]).sum(0)
    return v / K                        # 1/sum(A_k) normalisation, equal A_k


def quantize(v, bits):
    q = 2 ** bits - 1
    return np.round((v + 1) / 2 * q) / q * 2 - 1


def rf_power(v):
    return 2 * np.abs(np.fft.fft(v)[: L0 // 2] / L0) ** 2


def upsample(v):
    """Band-limited reconstruction of one DAC period (images above fs/2 removed)."""
    X = np.fft.fft(v)
    Y = np.zeros(L0 * OS, complex)
    Y[: L0 // 2] = X[: L0 // 2]
    Y[-L0 // 2:] = X[-L0 // 2:]
    return np.real(np.fft.ifft(Y)) * OS


def optical_power(v, beta=BETA_FS):
    E = np.exp(1j * beta * upsample(v))
    return np.abs(np.fft.fft(E) / E.size) ** 2      # bin m = carrier + m*DNU


A3 = (4 / 3 * 10 ** ((16 - 32) / 10)            # MGA-22-13, +16 dBm out at full scale
      + 4 / 3 * 10 ** ((2 - 18) / 10)           # ZX60-10223G+, ~+2 dBm out (assumed 14 dB 2nd-stage gain)
      + 4 / 3 * 10 ** (-42 / 20) / 0.25)        # M8195A two-tone IMD -42 dBc at half scale per tone


def rf_chain_power(v):
    u = upsample(v)
    y = u - A3 * u ** 3
    return 2 * np.abs(np.fft.fft(y)[: u.size // 2] / u.size) ** 2


def stats(P):
    pt = P[M_TONES].mean()
    s = P[M_SPUR]
    return s.max() / pt, s.sum() / pt


def mechanism(fun):
    """Largest in-band ghost and summed in-band ghost power, relative to one tone."""
    out = {kind: stats(fun(waveform(phases(kind)))) for kind in ("zero", "schroeder")}
    rnd = np.array([stats(fun(waveform(phases("rand", s)))) for s in range(N_RANDOM)])
    out["rand_max"] = np.percentile(rnd[:, 0], [10, 50, 90])
    out["rand_sum"] = np.median(rnd[:, 1])
    vals = [out["zero"][0], out["schroeder"][0], *out["rand_max"][[0, 2]]]
    out["range"] = (min(vals), max(vals))
    return out


mech = {
    "eom": mechanism(lambda v: optical_power(v)),
    "chain": mechanism(rf_chain_power),
    "q8": mechanism(lambda v: rf_power(quantize(v, 8))),
    "q14": mechanism(lambda v: rf_power(quantize(v, 14))),
}

# Representative spectra for panels a and b: equal tone phases, as used for Fig. 3c (confirmed by the author)
v_rep = waveform(phases("zero"))
P_ideal = rf_power(v_rep)
P_q8 = rf_power(quantize(v_rep, 8))
P_eom = optical_power(v_rep)
p_tone_rf = P_ideal[M_TONES].mean()
p_tone_opt = P_eom[M_TONES].mean()
dB_q8 = 10 * np.log10(np.maximum(P_q8, 1e-30) / p_tone_rf)
dB_eom = 10 * np.log10(np.maximum(P_eom, 1e-30) / p_tone_opt)
q14_max_dB = 10 * np.log10(stats(rf_power(quantize(v_rep, 14)))[0])
per_tone_dBFS = 10 * np.log10(p_tone_rf / 0.5)

# ----------------------------------------------------------------- Fig. 3b,c re-analysis
def fig3_tail_sum():
    """Model Fig. 3c as an incoherent sum of 11 shifted copies of Fig. 3b."""
    import pymupdf
    doc = pymupdf.open("vipa_paper/figs/fig3.pdf")
    xref = next(img[0] for img in doc[0].get_images(full=True) if (img[2], img[3]) == (1318, 708))
    pix = pymupdf.Pixmap(doc, xref)
    im = np.frombuffer(pix.samples, np.uint8).reshape(pix.height, pix.width, pix.n)[..., :3] / 255
    cbar = im[84:512, 1180:1192].mean(axis=1)                  # top = 1, bottom = 0
    levels = np.linspace(1, 0, len(cbar))

    def invert(px):
        d = ((px[..., None, :] - cbar[None, None]) ** 2).sum(-1)
        out = levels[d.argmin(-1)].astype(float)
        out[d.min(-1) > 0.01] = np.nan                         # frame lines, ticks
        return out

    B = invert(im[80:516, 186:626])[6:-6, 6:-6]
    C = invert(im[80:516, 712:1152])[6:-6, 6:-6]
    ppu = 3.57                                                  # pixels per um (ticks 50 um apart)
    H, W = B.shape
    yy, xx = np.indices(C.shape)
    xu, yu = (xx - (W - 1) / 2) / ppu, ((H - 1) / 2 - yy) / ppu
    valid = ~np.isnan(C)
    Cn = np.nan_to_num(C)
    background = (Cn < 0.12) & valid & ~((xu < -45) & (np.abs(yu) < 15))   # exclude the edge feature
    regions = [(xu < -40) & (yu > 40), (xu > 40) & (yu > 40), (xu < -40) & (yu < -40),
               (xu > 40) & (yu < -40), yu > 50, xu > 48, (xu < -48) & (np.abs(yu) > 20)]
    region_means = [Cn[r & valid].mean() for r in regions]
    results = {}
    for floor in (0.0, 0.0023):                                # kernel floor = lowest colour-bar level
        Bk = np.nan_to_num(B, nan=0.0023)
        Bk = np.where(Bk <= 0.0024, floor, Bk)
        pad = 300
        Kp = np.full((H + 2 * pad, W + 2 * pad), floor)
        Kp[pad:pad + H, pad:pad + W] = Bk
        cy, cx = np.unravel_index(np.argmax(Bk), Bk.shape)

        def place(x, y):
            dy = (H - 1) / 2 - y * ppu - (cy + pad)
            dx = (W - 1) / 2 + x * ppu - (cx + pad)
            iy, ix = int(np.floor(dy)), int(np.floor(dx))
            win = Kp[-iy - 1:-iy + H, -ix - 1:-ix + W]
            return nd_shift(win, (dy - iy, dx - ix), order=1, cval=floor)[1:, 1:]

        def model(p):
            return sum(p[3 * k + 2] * place(p[3 * k], p[3 * k + 1]) for k in range(11))

        p0 = np.ravel([(x, y, 0.8) for x, y in [(-25, 31), (0, 31), (25, 31), (-25, 15.5), (-25, 0), (0, 0),
                                                  (25, 0), (25, -15.5), (-25, -31), (0, -31), (25, -31)]])
        core = (Cn > 0.25) & valid
        fit = least_squares(lambda p: (model(p) - Cn)[core], p0, diff_step=1e-3, max_nfev=60)
        results[floor] = model(fit.x)[background].mean()
        p0 = fit.x
    return dict(measured=Cn[background].mean(), region_range=(min(region_means), max(region_means)),
                model=(results[0.0], results[0.0023]))


tail = fig3_tail_sum()

# ----------------------------------------------------------------- figure
fig = plt.figure(figsize=(6.3, 5.15), facecolor="white")
canvas = fig.add_axes([0, 0, 1, 1])
canvas.set(xlim=(0, 1), ylim=(0, 1))
canvas.axis("off")


def card(left, bottom, width, height):
    canvas.add_patch(FancyBboxPatch((left, bottom), width, height,
                                    boxstyle="round,pad=0.006,rounding_size=0.016",
                                    facecolor="#F2F2F2", edgecolor="none", zorder=-1))


def letter(x, y, s, title):
    canvas.text(x, y, s, weight="bold", fontsize=10, color=ink, va="center")
    canvas.text(x + 0.03, y, title, fontsize=8, color=ink, va="center")


def style(ax):
    ax.set_facecolor("white")
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)
    ax.tick_params(direction="out", length=2.5, pad=2)


tone_cmap = LinearSegmentedColormap.from_list("tones", reds)
tone_colors = [tone_cmap(x) for x in np.linspace(0, 1, K)]

# ---- a: spectrum
card(0.012, 0.565, 0.976, 0.425)
letter(0.022, 0.968, "a", "Ideal tones, 8-bit quantization spurs and EOM intermodulation (simulation)")
ax = fig.add_axes([0.085, 0.632, 0.885, 0.305])
style(ax)
f_axis = np.arange(L0 // 2) * DNU / 1e9
YMIN, YMAX = -105, 38
sel = (f_axis > 8.0) & (f_axis < 14.0)
ax.axvspan(BAND[0] / 1e9, BAND[1] / 1e9, ymax=(5 - YMIN) / (YMAX - YMIN), color=blue, alpha=0.10,
           lw=0, zorder=0)
ax.text(12.3, -9, "optical filter passband\n(+1 order, ~4 GHz)", ha="center", va="top",
        fontsize=6.8, color="#1C6F8C", linespacing=1.1)
spur_bins = np.nonzero(sel)[0]
spur_bins = spur_bins[~np.isin(spur_bins, M_TONES)]
ax.plot(f_axis[spur_bins], dB_q8[spur_bins], "o", ms=1.6, mfc=gray, mec="none", zorder=2)
ax.plot(f_axis[spur_bins], dB_eom[spur_bins], "o", ms=1.9, mfc=blue, mec="none", zorder=3)
for m, c in zip(M_TONES, tone_colors):
    ax.vlines(m * DNU / 1e9, YMIN, 0, color=c, lw=1.1, zorder=4)
ax.axhline(q14_max_dB, color="#9A9A9A", lw=0.8, ls=(0, (4, 2)), zorder=1)
def num(x):
    return f"{x:.0f}".replace("-", "−")


ax.text(8.05, q14_max_dB + 1.2, f"14-bit DAC: largest spur {num(q14_max_dB)} dBc",
        ha="left", va="bottom", fontsize=6.5, color="#666666",
        bbox=dict(boxstyle="square,pad=0.1", fc="white", ec="none", alpha=0.85), zorder=5)
q8 = mech["q8"]
eom = mech["eom"]
mant, expo = f"{q8['zero'][1]:.1e}".split("e")
sum_txt = f"{mant}×10$^{{{int(expo)}}}$".replace("-", "−")
ax.text(8.08, 15, f"11 tones, equal phases, {num(per_tone_dBFS)} dBFS each",
        fontsize=7, va="center")
ax.text(13.92, 15,
        f"8-bit, in passband: largest spur {num(10*np.log10(q8['zero'][0]))} dBc;"
        f" all spurs together {sum_txt} of one tone",
        fontsize=7, va="center", ha="right", color="#444444")
ax.set(xlim=(8.0, 14.0), ylim=(YMIN, YMAX), xlabel="RF frequency = optical offset from carrier (GHz)",
       ylabel="Power re one tone (dB)")
ax.set_yticks([-100, -80, -60, -40, -20, 0])
ax.xaxis.labelpad = 2
handles = [Line2D([], [], color=reds[2], lw=1.2, label="tones"),
           Line2D([], [], marker="o", ls="none", ms=3, mfc=gray, mec="none",
                  label="8-bit quantization spurs (RF)"),
           Line2D([], [], marker="o", ls="none", ms=3, mfc=blue, mec="none",
                  label=f"EOM intermodulation (optical, ideal DAC, β$_{{FS}}$ = {BETA_FS} rad)")]
ax.legend(handles=handles, loc="upper left", ncol=3, frameon=False, handlelength=1.2,
          borderaxespad=0.15, columnspacing=1.2, handletextpad=0.4)

# ---- b: ghost-site map
card(0.012, 0.012, 0.395, 0.535)
letter(0.022, 0.525, "b", "Where the spurs land (image plane)")
canvas.text(0.03, 0.490, "Each frequency maps to its own site. A periodic\n"
            "segment keeps every spur on the frequency grid,\n"
            "so 8-bit ghosts sit on lattice sites.",
            fontsize=6.6, va="top", color="#444444", linespacing=1.2)
map_w = 0.25
map_h = map_w * 6.3 / 5.15
axb = fig.add_axes([0.075, 0.072, map_w, map_h])
style(axb)
for side in ("top", "right"):
    axb.spines[side].set_visible(True)
m_rel = M_BAND - 926                                   # 926: centre site of the "S"
x_um = X_PERIOD / NCOL * (((m_rel + 5) % NCOL) - 5)
y_um = X_PERIOD * (((m_rel / (NCOL * R)) + 0.5) % 1.0 - 0.5)
lvl = dB_q8[M_BAND]
is_tone = np.isin(M_BAND, M_TONES)
norm = Normalize(-80, -50)
gcmap = LinearSegmentedColormap.from_list("spur", ["#E3E3E3", "#3A3A3A"])
order = np.argsort(lvl)
weak = (~is_tone) & (lvl < -80)
axb.scatter(x_um[weak], y_um[weak], s=2.5, c="#E0E0E0", lw=0, zorder=1)
strong = np.array([i for i in order if (not is_tone[i]) and lvl[i] >= -80])
sc = axb.scatter(x_um[strong], y_um[strong], s=3 + 13 * norm(lvl[strong]).clip(0, 1),
                 c=lvl[strong], cmap=gcmap, norm=norm, lw=0, zorder=2)
tone_idx = np.nonzero(is_tone)[0]
axb.scatter(x_um[tone_idx], y_um[tone_idx], s=30,
            c=[tone_colors[list(M_TONES).index(M_BAND[i])] for i in tone_idx],
            edgecolors="#4A0A0E", linewidths=0.5, zorder=3)
axb.add_patch(Rectangle((-60, -60), 120, 120, fill=False, ec=ink, lw=0.6, ls=(0, (3, 2)), zorder=4))
lim = X_PERIOD / 2
axb.set(xlim=(-lim, lim), ylim=(-lim, lim), aspect="equal", xlabel="x (µm)", ylabel="y (µm)")
axb.set_xticks([-60, 0, 60]); axb.set_yticks([-60, 0, 60])
axb.xaxis.labelpad = 1; axb.yaxis.labelpad = 0
cax = fig.add_axes([0.338, 0.072, 0.011, map_h])
cb = fig.colorbar(sc, cax=cax, ticks=[-80, -70, -60, -50])
cb.outline.set_linewidth(0.4)
cb.ax.tick_params(length=2, pad=1.5, labelsize=6.5)
cb.set_label("8-bit spur re one tone (dB)", fontsize=6.8, labelpad=2)
canvas.text(0.03, 0.407, "Dashed: camera field of Fig. 3c; panel: one RIPA zone (156 µm)",
            fontsize=6.2, va="center", color="#666666")

# ---- c: budget
card(0.425, 0.012, 0.563, 0.535)
letter(0.435, 0.525, "c", "Intensity at an unaddressed site, re one spot")
axc = fig.add_axes([0.700, 0.085, 0.272, 0.335])
style(axc)
rows = [
    ("Fig. 3c, measured background", ink, None),
    ("Tail sum of 11 Fig. 3b spots", reds[2], None),
    ("EOM intermodulation", blue, eom),
    ("RF amps + AWG IMD3 (spec)", slate, mech["chain"]),
    ("M8195A in-band SFDR (spec)", "#9A9A9A", None),
    ("Ideal 8-bit quantization", gray, q8),
    ("Ideal 14-bit quantization", "#BDBDBD", mech["q14"]),
]
ypos = np.arange(len(rows))[::-1]
for (label, color, data), y in zip(rows, ypos):
    if label.startswith("Fig. 3c"):
        lo, hi = tail["region_range"]
        axc.plot([lo, hi], [y, y], color=color, lw=2.2, alpha=0.30, solid_capstyle="butt")
        axc.plot(tail["measured"], y, "o", ms=4, color=color)
        axc.text(lo / 1.6, y, f"{100*tail['measured']:.1f}% mean", fontsize=6.3, va="center", ha="right",
                 bbox=dict(boxstyle="square,pad=0.05", fc="white", ec="none"))
    elif label.startswith("Tail sum"):
        lo, hi = tail["model"]
        axc.plot([lo, hi], [y, y], color=color, lw=2.2, alpha=0.55, solid_capstyle="butt")
        axc.plot(np.sqrt(lo * hi), y, "o", ms=4, color=color)
        axc.text(lo / 1.9, y, f"{100*lo:.1f}–{100*hi:.1f}%", fontsize=6.3, va="center", ha="right",
                 bbox=dict(boxstyle="square,pad=0.05", fc="white", ec="none"))
    elif label.startswith("M8195A"):
        # -46 dBc re a full-scale tone; per tone either unchanged (spur scales with signal)
        # or 20.8 dB higher (spur fixed in absolute power)
        lo, hi = 10 ** (-46 / 10), 10 ** ((-46 - per_tone_dBFS) / 10)
        axc.plot([lo, hi], [y, y], color=color, lw=2.2, alpha=0.55, solid_capstyle="butt")
    else:
        lo, hi = data["range"]
        axc.plot([lo, hi], [y, y], color=color, lw=2.2, alpha=0.55, solid_capstyle="butt")
        axc.plot(data["zero"][0], y, "o", ms=4, color=color)
        axc.plot(data["zero"][1], y, "o", ms=4, mfc="white", mec=color, mew=0.9)
axc.axvline(1e-3, color="#B5B5B5", lw=0.7, ls=(0, (3, 2)), zorder=0)
axc.text(1.3e-3, -0.2, "single-spot\nfloor (Fig. 3e)", fontsize=6.2, color="#7A7A7A",
         va="center", ha="left", linespacing=1.1)
axc.set_xscale("log")
axc.set_xlim(1e-10, 0.3)
axc.set_ylim(-0.7, len(rows) - 0.4)
axc.set_yticks(ypos)
axc.set_yticklabels([r[0] for r in rows], fontsize=7)
axc.tick_params(axis="y", length=0, pad=3)
axc.set_xticks([1e-9, 1e-7, 1e-5, 1e-3, 1e-1])
axc.set_xlabel("Relative intensity", labelpad=1)
axc.spines["left"].set_visible(False)
leg = [Line2D([], [], marker="o", ls="none", ms=4, color=ink,
              label="largest single ghost (equal phases, as in Fig. 3c)"),
       Line2D([], [], marker="o", ls="none", ms=4, mfc="white", mec=ink,
              label="all in-band ghosts summed (equal phases)"),
       Line2D([], [], color=ink, lw=2.2, alpha=0.4, label="range over zero / Schroeder / random phases")]
canvas.legend(handles=leg, loc="upper left", bbox_to_anchor=(0.440, 0.497), frameon=False,
              fontsize=6.5, handlelength=1.3, labelspacing=0.2, borderaxespad=0)

out = Path("ripa_response_Nature_photonics/figs")
fig.savefig(out / "awg_quantization_spurs.pdf", bbox_inches="tight", pad_inches=0.02)
preview = Path("review_materials/tmp_pdf/annotated_guidance")
preview.mkdir(parents=True, exist_ok=True)
fig.savefig(preview / "awg_quantization_spurs.png", dpi=220, bbox_inches="tight", pad_inches=0.02)
plt.close(fig)

# ----------------------------------------------------------------- numbers for the text
def dB(x):
    return 10 * np.log10(x)


print(f"grid {DNU/1e6:.3f} MHz; tones {M_TONES[0]*DNU/1e9:.3f}-{M_TONES[-1]*DNU/1e9:.3f} GHz; "
      f"per tone {per_tone_dBFS:.1f} dBFS; in-band bins {M_BAND.size}")
for key, d in mech.items():
    print(f"{key:6s} largest ghost dBc: zero {dB(d['zero'][0]):6.1f}, Schroeder {dB(d['schroeder'][0]):6.1f}, "
          f"random 10/50/90% {dB(d['rand_max'][0]):6.1f}/{dB(d['rand_max'][1]):6.1f}/{dB(d['rand_max'][2]):6.1f}; "
          f"sum re one tone: zero {d['zero'][1]:.2e}, Schroeder {d['schroeder'][1]:.2e}, random median {d['rand_sum']:.2e} "
          f"(re all tones {d['rand_sum']/K:.2e})")
print(f"Fig. 3c background (off-pattern pixels): measured {tail['measured']:.4f}, region means "
      f"{tail['region_range'][0]:.4f}-{tail['region_range'][1]:.4f}; tail-sum model {tail['model'][0]:.4f}-{tail['model'][1]:.4f}")
print(f"carrier/spot single tone at full scale ~ {0.3846/(48.5*j1(BETA_FS)**2):.3f}; "
      f"11 tones (1/sum A) ~ {0.92/(48.5*j1(BETA_FS/K)**2):.2f}")

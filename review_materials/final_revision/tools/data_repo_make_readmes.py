"""Write README.md into every figure folder of the data repository (panel table + file list from MANIFEST)."""
import csv
import os

OUT = r"D:/Codes/Github/ripa_data_and_code"
rows = list(csv.DictReader(open(os.path.join(OUT, "MANIFEST.csv"), encoding="utf-8")))

SCHEM = "schematic (drawn in Inkscape; no numerical data)"
INFO = {
    "figures/main/fig1_operating_principle": ("Fig. 1", "Operation of a 10-million-frames-per-second spatial light modulator", [
        ("a, c", SCHEM, "`fig1.svg`", "-"),
        ("b", "optical layout drawn to scale from ray tracing (components and traced rays; ray tracing done with optable, github.com/tim4431/optable)", "`fig1.svg`", "`layout_panel_b/vipa_components.csv`, `layout_panel_b/vipa_rays_traced.csv`"),
        ("a (phased-array tiles)", "phase tiles of the phased array", "`phased_array/phased_array_1.py`", "-")]),
    "figures/main/fig2_1d_frequency_to_position": ("Fig. 2", "One-dimensional phased-array frequency-to-position mapping", [
        ("a", SCHEM, "`fig2.svg`", "-"),
        ("b", "measured focal-plane intensity of the 1D RIPA and line-cut with Gaussian envelope", "`fig2b_3.py`", "`1d_col6_gt7.npy`"),
        ("c", "line-cuts for increasing laser frequency", "`fig2cd_1.py`", "`camera_data_1d_cont200_col4_gt4_processed.npz`")]),
    "figures/main/fig3_2d_image_synthesis": ("Fig. 3", "Spectrally programmed two-dimensional image synthesis and static characterization", [
        ("a", SCHEM, "`fig3.svg`", "-"),
        ("b, c", "measured single spot and 'S' pattern (camera images)", "`fig3cd_1.py`", "`camera_data_2d_11x11_6_processed.npz`, `small_s_2.npy`"),
        ("d (inset)", "the 11 spots of the 'S' pattern and their tone indices", "`fig3b_1.py`", "`small_s.npy`"),
        ("e-h", "crosstalk vs separation (measured and theory, 8x9 and 80x80) and uniformity maps", "`panels_e-h/fig4_9.py`", "files in `panels_e-h/` (crosstalk maps, fitted waists)")]),
    "figures/main/fig4_dynamic_operation": ("Fig. 4", "Dynamic operation of the RIPA-SLM and time-resolved characterization", [
        ("a", SCHEM, "`fig4.svg`", "-"),
        ("b", "random-access pulsing of four sites (scanning photodetector line-cuts)", "`fig5d_2.py`", "`data12_random_access_1_column_linecuts.npz`"),
        ("c", "1 us pulse: integrated intensity and reconstructed frames", "`fig5c_3.py`", "`data1_blink_1.npz` (scanning-photodetector movie), `sequences_pd_output.npz`"),
        ("d", "two independently sweeping spots (stacked frames)", "`fig5b_3.py`", "`fig5_data4_crossing_2.npz`"),
        ("e", "splitting and merging of a spot", "`fig5d_1.py`", "`data5_split_3_column_linecuts_0.npz`"),
        ("d, e (insets)", "frequency-trajectory insets", "`fig5a_5.py` (writes into `fig5a_5/`)", "-")]),
    "figures/extended_data/ed_fig1_device_comparison": ("Extended Data Fig. 1", "Schematic comparison of local optical addressing approaches", [
        ("all", SCHEM, "`ed_fig1.svg`", "-")]),
    "figures/extended_data/ed_fig2_ripa_quantum_computer": ("Extended Data Fig. 2", "A RIPA-controlled quantum computer", [
        ("all", SCHEM, "`ed_fig2.svg`", "-")]),
    "figures/extended_data/ed_fig3_setup_schematic": ("Extended Data Fig. 3", "Detailed schematic of the RIPA system", [
        ("all", SCHEM + "; optics symbols derived from ComponentLibrary (CC BY-NC, see LICENSE-DATA.md)", "`ed_fig3.svg`", "-")]),
    "figures/extended_data/ed_fig4_slm_phase_calibration": ("Extended Data Fig. 4", "Interferometric calibration of the spatial light modulator phase mask", [
        ("a", SCHEM, "`ed_fig4.svg`", "-"),
        ("b", "calibrated phase mask", "`fige2a_0.py`", "`slm_cal_phase_6.npz`"),
        ("c, d", "interference fringes and line-cut with sinusoidal fit", "`fige2cd_0.py`", "`demo_data/slm_cal_phase_fit_demo_(7, 5).npz`")]),
    "figures/extended_data/ed_fig5_scanning_photodetector": ("Extended Data Fig. 5", "Scanning photodetector for resolving nanosecond beam dynamics", [
        ("a", "CAD render of the scanning photodetector (Autodesk Fusion), annotated in Inkscape; no numerical data", "`ed_fig5.svg`", "-"),
        ("b", "spatio-temporal reconstruction", "`fige3b_2.py`", "`fig5_data4_crossing_2_dense.npz`"),
        ("c", "reconstructed 1D trajectories", "`fige3cd_0.py`", "`data8_zigzag_2_column_linecuts.npz`")]),
    "figures/extended_data/ed_fig6_simulations": ("Extended Data Fig. 6", "Simulated interference patterns and experimental validation", [
        ("all", "assembled by `fige4_2.py`, which imports the panel modules below", "`fige4_2.py`", ""),
        ("a, b", "measured vs simulated focal-plane intensity", "`fige4_a.py`", "`camera_data_2d_11x11_6_processed.npz`, `vipa_focus_demo.npy`"),
        ("c", "measured vs simulated pulse response", "`fige4_b.py`", "`../../main/fig4_dynamic_operation/data1_blink_1.npz` (shared with Fig. 4c), `sequences_pd_output_1.npz`"),
        ("d, f", "simulated xz profiles (8x9 and 80x80)", "`fige4_c_2.py`", "`ripa_params_10_xa.npz` (8x9 device of this work), `ripa_params_80_xa.npz` (80x80)"),
        ("e", "transient focal shift during chirping", "`fige4_d.py`", "`data_lensing/sequences_lensing_T=200.0.npz`, `..._T=500.0.npz`, `..._T=2000.0.npz`")]),
    "figures/extended_data/ed_fig7_efficiency_linewidth_tradeoff": ("Extended Data Fig. 7", "Tradeoff between power efficiency and interference linewidth", [
        ("all", "analytic calculation (no data files)", "`fige6_0.py`", "-")]),
    "figures/supplementary/sfig06_single_spot_crosstalk_camera": ("Supplementary Fig. 6", "Crosstalk pattern of a single addressed spot", [
        ("all", "log-scale camera frames; produced with the camera-analysis code of the experiment (section 4 of `load_processed_data_2d.py`), which is not part of this repository", "-", "-")]),
}
for d, desc in [("sfig01_alignment_toolbox", "Alignment toolbox"), ("sfig02_ripa_alignment", "Alignment of the RIPA"),
                ("sfig08_crosstalk_spectator_qubits", "Crosstalk and spectator qubits (panels c, d from the linked PNG; Monte Carlo code: github.com/tim4431/atom_classical_mc)"),
                ("sfig10_transient_beating", "Transient beating dynamics (replotted from Fig. 4b,e data)"),
                ("sfig11_high_na_polarization", "High-NA focusing"), ("sfig12_high_na_focus_simulation", "Polarization components for high-NA focusing (simulation)"),
                ("sfig13_polarization_phase_correction", "Independent phase correction for both polarizations"),
                ("sfig14_scaling_up", "Scaling up the RIPA"), ("sfig15_lens_free_design", "Lens-free design"),
                ("sfig17_ripa_atom_transport", "RIPA-enabled atom transport (transport comparison code: github.com/tim4431/aod_vs_ripa)"),
                ("sfig18_flying_qubits", "RIPA-controlled flying qubits")]:
    n = int(d[4:6])
    INFO["figures/supplementary/" + d] = ("Supplementary Fig. %d" % n, desc, [("all", "assembled in Inkscape", "`sfig%02d.svg`" % n, "-")])
for d, n, desc, script in [("sfig03_grating_gaussian", 3, "Multi-beam interference pattern and its local Gaussian approximation", "fit_grating.py"),
                           ("sfig04_rf_eom_filter_calibration", 4, "Calibration of the RF-EOM-filter system", "rf_cal.py"),
                           ("sfig05_pattern_formation_concept", 5, "Two approaches to programmable intensity patterns", "draw_intensity_pattern_concept.py"),
                           ("sfig07_crosstalk_directions", 7, "Anisotropic scaling of crosstalk", "figs4.py"),
                           ("sfig09_lattice_configurations", 9, "Lattice configurations under various tone inputs", "figs5.py"),
                           ("sfig16_rf_tone_synthesis", 16, "Synthesizing thousands of tones with a single RFSoC", "draw_rf_tone_synthesis.py")]:
    INFO["figures/supplementary/" + d] = ("Supplementary Fig. %d" % n, desc, [("all", "Matplotlib figure", "`%s`" % script, "see file list")])
INFO["analysis/intermodulation_check"] = ("Supplementary Section 5", "Intermodulation background of the multi-tone drive (numerical check)", [
    ("-", "prints the background levels quoted in the Supplementary Information (N = 64 tones, random phases)", "`imd_scaling_check.py`", "-")])

# figure folders whose SVG contains ComponentLibrary geometry (checked 2026-12-04 by path comparison)
THIRD_PARTY = {"figures/extended_data/ed_fig2_ripa_quantum_computer", "figures/extended_data/ed_fig3_setup_schematic",
               "figures/supplementary/sfig01_alignment_toolbox", "figures/supplementary/sfig02_ripa_alignment",
               "figures/supplementary/sfig13_polarization_phase_correction", "figures/supplementary/sfig14_scaling_up"}

# files changed for a reason other than the path adjustment (default note below)
CHANGE_NOTE = {
    "figures/extended_data/ed_fig7_efficiency_linewidth_tradeoff/fige6_0.py":
        "2026-12-07: saves the tight bounding box without Matplotlib's 0.1 in white margin, so that "
        "the figure is 183 mm wide; the plot itself is unchanged",
    "figures/extended_data/ed_fig5_scanning_photodetector/ed_fig5.svg":
        "2026-12-07: the manufacturer's logos, web address and part numbers were painted over in both "
        "copies of the embedded CAD render, as in `ed_fig5.pdf`; 2026-12-08: the PNG panels b and c replaced by the "
        "re-exported panels with the corrected x and y scales; 2026-12-15: the product marking engraved on the "
        "translation stage painted over as well",
    "figures/main/fig4_dynamic_operation/fig4.svg":
        "2026-12-08: the PNG panel b replaced by the re-exported panel with the corrected x scale",
    "figures/main/fig4_dynamic_operation/fig5d_2.py":
        "2026-12-08: the x axis uses the measured photodetector scan step, 2.521 um per point, "
        "instead of 2.0 um; the curves and the panel layout are drawn as before, only the tick values change",
    "figures/extended_data/ed_fig5_scanning_photodetector/fige3cd_0.py":
        "2026-12-08: the x axis of panel c uses the measured photodetector scan step, 2.526 um per "
        "point, instead of 2.0 um; the curves and the panel layout are drawn as before, only the tick values change",
    "figures/extended_data/ed_fig5_scanning_photodetector/fige3b_2.py":
        "2026-12-08: the pixels of panel b are 2 x 2 bins of the 2.526 um scan grid and are now "
        "drawn 5.05 um apart instead of 2.5 um (trace height scaled by the same factor, ticks every 50 um); the "
        "drawing is otherwise unchanged",
    "figures/supplementary/sfig07_crosstalk_directions/figs4.py":
        "2026-12-08: the power laws are fitted over the whole 100x100 theory curves (as for the -3.1 quoted in the "
        "main text) instead of skipping the first five points, so the labels read -2.0 / -3.1 / -4.0 instead of "
        "-1.9 / -3.0 / -3.8, and the y axis reads Crosstalk instead of Crosstalk (Azimuthal Avg.), since the panel also "
        "shows the diagonal and x-axis cuts; the curves are unchanged",
    "figures/extended_data/ed_fig6_simulations/fige4_d.py":
        "2026-12-08: panel e is coloured by the time since the start of the chirp, (t - T/2)/T "
        "clipped to 0-1 (the chirp runs from T/2 to 3T/2 in the simulated window 0-2T; before, the colour spanned the "
        "whole window), and the colour map starts at a visible red instead of white",
    "figures/supplementary/sfig05_pattern_formation_concept/draw_intensity_pattern_concept.py":
        "the output path was adjusted and the header comment rewritten for this repository",
    "figures/supplementary/sfig16_rf_tone_synthesis/draw_rf_tone_synthesis.py":
        "the output path was adjusted and the header comment rewritten for this repository",
    "analysis/intermodulation_check/imd_scaling_check.py":
        "the header comment was rewritten for this repository; the calculation is unchanged",
    "figures/extended_data/ed_fig1_device_comparison/ed_fig1.svg":
        "2026-12-07: a leftover document title from an earlier slide was removed from the metadata, "
        "as in `ed_fig1.pdf`; the drawing is unchanged",
    "figures/supplementary/sfig08_crosstalk_spectator_qubits/sfig08.svg":
        "2026-12-08: the panel b legend reads moving traps instead of AOD traps (the moving trap is an AOD or a "
        "RIPA trap), and the legend box and the page are 3.3 mm wider for the longer label, as in `sfig08.pdf`",
    "figures/supplementary/sfig14_scaling_up/sfig14.svg":
        "2026-12-08: text fixes, as in `sfig14.pdf`: 1D/2D phased array (was 1d/2d), (no aberr.) (was (no abbr.)), "
        "eliminates (was elminates), footprint. (was footprint !) and rot 90° (was a superscript o)",
}
_VEC = ("The plot panels ({panels}) were exported from the scripts as 600-dpi PNGs and placed in the Inkscape file. "
        "For the final version of the paper the PNG panels inside `{pdf}` were replaced by vector PDFs of the same panels "
        "(editable text), made from the same scripts; position, size and appearance are unchanged (checked at 600 dpi). "
        "The `.svg` still contains the PNG panels. To redo this step, export the `.svg` to PDF in Inkscape and run "
        "`tools/vector_panels/vectorize_figures.py` (instructions in that file).")
_FONT = ("The Myriad Pro fonts that Matplotlib embedded in `{pdf}` were converted to TrueType outlines with "
         "`tools/fix_cff_fonts.py` (text and positions unchanged); a fresh script output differs from `{pdf}` only in this "
         "font encoding.")
# how the final PDF differs from a plain Inkscape export of the .svg / from the script output
FINAL_PDF_NOTE = {
    "figures/main/fig3_2d_image_synthesis": _VEC.format(pdf="fig3.pdf", panels="b, c and e-h"),
    "figures/main/fig4_dynamic_operation": _VEC.format(pdf="fig4.pdf", panels="b-e"),
    "figures/extended_data/ed_fig5_scanning_photodetector": _VEC.format(pdf="ed_fig5.pdf", panels="b and c"),
    "figures/extended_data/ed_fig2_ripa_quantum_computer":
        "For the final version of the paper, text smaller than 5 pt in `ed_fig2.pdf` was enlarged in the PDF itself: "
        "atom numbers, kets and subscripts to 5 pt in place; in e^{i Delta_ac t} the exponent to 6 pt and its subscript "
        "'ac' to 5 pt, with the expression and the following |e><e| re-centred in their box (moved by less than 1 mm). "
        "Nothing else moved. The `.svg` keeps the original sizes.",
    "figures/extended_data/ed_fig6_simulations": _FONT.format(pdf="ed_fig6.pdf"),
    "figures/extended_data/ed_fig7_efficiency_linewidth_tradeoff": _FONT.format(pdf="ed_fig7.pdf"),
    "figures/supplementary/sfig03_grating_gaussian": _FONT.format(pdf="sfig03.pdf"),
    "figures/supplementary/sfig04_rf_eom_filter_calibration": _FONT.format(pdf="sfig04.pdf"),
    "figures/supplementary/sfig07_crosstalk_directions": _FONT.format(pdf="sfig07.pdf"),
    "figures/supplementary/sfig09_lattice_configurations": _FONT.format(pdf="sfig09.pdf"),
    "figures/supplementary/sfig16_rf_tone_synthesis": _FONT.format(pdf="sfig16.pdf"),
}
_TXT = ("For the final version of the paper, the text changes listed below were made in `{pdf}` itself (only the "
        "affected text changed; glyphs missing from the embedded font subset were added from Myriad Pro) and repeated "
        "in the `.svg`, so an Inkscape export of the `.svg` gives the same drawing.")
FINAL_PDF_NOTE["figures/supplementary/sfig08_crosstalk_spectator_qubits"] = _TXT.format(pdf="sfig08.pdf")
FINAL_PDF_NOTE["figures/supplementary/sfig14_scaling_up"] = _TXT.format(pdf="sfig14.pdf")
for _f, _p in [("figures/main/fig3_2d_image_synthesis", "fig3.pdf"), ("figures/main/fig4_dynamic_operation", "fig4.pdf"),
               ("figures/extended_data/ed_fig5_scanning_photodetector", "ed_fig5.pdf")]:
    FINAL_PDF_NOTE[_f] += " " + _FONT.format(pdf=_p).replace("a fresh script output differs from `%s` only in this "
                                                              "font encoding." % _p, "this is part of `vectorize_figures.py`.")
FINAL_PDF_NOTE["figures/extended_data/ed_fig5_scanning_photodetector"] += (
    " In the CAD render of panel a, the manufacturer's logos and web address (on the photodetector's label and on the "
    "pinhole cap and its rim) and the part numbers (on the label, below the pinhole and on the rim) were painted over "
    "with the colour of the surface they sit on (on the shaded right part of the rim, with the shading of the rows "
    "above and below), and the product marking engraved on the translation stage was painted with a smooth fit of that face's shading; nothing else in the render changed. The `.svg` carries the same change, so an export of it "
    "needs no further step for this.")

# data files that only feed alternative plotting functions which the published figure does not call
ALT_NOTE = {
    "figures/main/fig3_2d_image_synthesis":
        "Not used for the published figure (kept for the alternative plotting code still in the scripts): `s08.npy` "
        "(`plot_fig3cd_2` in `fig3cd_1.py`, call commented out) and `panels_e-h/camera_data_sites_gt5_processed.npz` "
        "(branch `DATAFROM == 1` in `fig4_9.py`; the figure uses `DATAFROM = 0`).",
    "figures/extended_data/ed_fig5_scanning_photodetector":
        "Not used for the published figure (kept for the alternative plotting functions `plot_fige3d_0` and "
        "`plot_fige3d_1` in `fige3cd_0.py`, which are not called): `data12_random_access_1_column_linecuts.npz` "
        "(identical to the copy used by Fig. 4b) and `data3_cont_0_column_linecuts.npz`.",
    "figures/extended_data/ed_fig6_simulations":
        "Not used for the published figure: `linecut_animation.npy` (read only by `plot_exp_data` in `fige4_c_2.py`, "
        "which is not called).",
}
# software needed beyond requirements.txt
REQUIRES = {
    "figures/supplementary/sfig05_pattern_formation_concept":
        "**Requirements.** This script uses Matplotlib's pgf backend: it needs XeLaTeX (with `fontspec`) and the Myriad "
        "Pro font installed as a system font. The published `sfig05.pdf` was written with Matplotlib 3.11.0.",
    "figures/supplementary/sfig16_rf_tone_synthesis":
        "The script uses Myriad Pro if it is installed as a system font and DejaVu Sans otherwise. The published "
        "`sfig16.pdf` was written with Matplotlib 3.11.0.",
}

for folder, (label, title, panels) in INFO.items():
    files = [r for r in rows if r["path"].startswith(folder + "/")]
    lines = ["# %s: %s" % (label, title), ""]
    paper = [r for r in files if r["role"].startswith("paper figure")]
    if paper:
        lines += ["`%s` is the final figure file as submitted with the paper (the typeset version in the journal may differ in layout details)." % os.path.basename(paper[0]["path"]), ""]
    lines += ["| Panel | Content | Made by | Data |", "| --- | --- | --- | --- |"]
    lines += ["| %s | %s | %s | %s |" % p for p in panels]
    scripts = [r for r in files if r["role"] == "panel script"]
    if scripts:
        lines += ["", "## Reproduce", "", "Run each script from its own folder (scripts read their data with paths relative to that folder; Python environment: see the top-level README):", "", "```"]
        lines += [("(cd %s && python %s)" % (os.path.dirname(x), os.path.basename(x)) if os.path.dirname(x) else "python %s" % x) for x in [os.path.relpath(r["path"], folder).replace("\\", "/") for r in scripts]]
        lines += ["```", ""]
        lines += ["The script prints the numbers quoted in the Supplementary Information; it writes no file."
                  if folder.startswith("analysis/") else
                  "Each script writes its panel next to itself; the panels were then assembled into the final figure in Inkscape (`.svg`) where applicable."]
    if folder in REQUIRES:
        lines += ["", REQUIRES[folder]]
    if folder in ALT_NOTE:
        lines += ["", ALT_NOTE[folder]]
    if folder in FINAL_PDF_NOTE:
        lines += ["", FINAL_PDF_NOTE[folder]]
    mod = [r for r in files if r["modified_from_source"] == "yes"]
    if mod:
        lines += ["", "**Changed from the original working copy:** " + "; ".join(
            "`%s` (%s)" % (os.path.basename(r["path"]), CHANGE_NOTE.get(r["path"], "only the input/output path was adjusted for this repository"))
            for r in mod) + "."]
    lines += ["", "## Files", "", "| File | Role | Size |", "| --- | --- | --- |"]
    for r in files:
        size = int(r["bytes"])
        s = "%.1f MB" % (size / 1e6) if size > 1e5 else "%.0f kB" % (size / 1e3)
        lines += ["| `%s` | %s | %s |" % (os.path.relpath(r["path"], folder).replace("\\", "/"), r["role"], s)]
    if folder in THIRD_PARTY:
        lines += ["", "## Third-party material", "",
                  "Some optics symbols in the `.svg` and `.pdf` are taken from the ComponentLibrary by Alvise Vianello (CC BY-NC 4.0), "
                  "derived from the gwoptics ComponentLibrary by Alexander Franzen (CC BY-NC 3.0); see `LICENSE-DATA.md`."]
    open(os.path.join(OUT, folder, "README.md"), "w", encoding="utf-8").write("\n".join(lines) + "\n")
print("wrote", len(INFO), "READMEs")
missing = sorted({os.path.dirname(r["path"]) for r in rows if r["path"].startswith(("figures/", "analysis/"))} - set(INFO))
print("folders without README spec:", [m for m in missing if not any(m.startswith(k) for k in INFO)])

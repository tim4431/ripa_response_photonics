"""Make Fig. 3, Fig. 4 and Extended Data Fig. 5 with vector plot panels (checklist J3).

The paper figures were assembled in Inkscape from 600-dpi PNG panels, so their axis labels are not
editable text. This script re-runs the panel scripts of the data repository, exports each panel as a
vector PDF that matches the PNG (export_vector_panel.py), swaps the PNGs inside the paper PDFs for
those panels (swap_panels.py), converts the fonts (fix_cff_fonts.py), removes the Thorlabs logos from
the render in fige3.pdf (ed_fig5_hide_brand.py) and compares old and new at 600 dpi (compare_figures.py).
Everything else in the figure PDFs (schematics, photos, layout) is left as it is.

usage: python make_vector_figures.py <out_dir> [--data-repo D:/Codes/Github/ripa_data_and_code]
Writes <out_dir>/fig3.pdf, fig4.pdf, fige3.pdf (+ panels/ and diff maps); the paper files are not
touched -- copy the results to vipa_paper/figs/ (and the data repository) after checking them.
"""
import argparse
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[3]
FIGS = REPO / "vipa_paper" / "figs"

# figure file -> (folder in the data repo, svg, [(svg <image> id, panel script, png the script saves)])
FIGURES = {
    "fig3": ("figures/main/fig3_2d_image_synthesis", "fig3.svg", [
        ("image1-8", "fig3cd_1.py", "fig3cd_1"),
        ("image1-82", "panels_e-h/fig4_9.py", "fig4_9"),
    ]),
    "fig4": ("figures/main/fig4_dynamic_operation", "fig4.svg", [
        ("image1-4", "fig5d_2.py", "fig5d_2"),
        ("image1-8", "fig5c_3.py", "fig5c_3"),
        ("image1-9", "fig5b_3.py", "fig5b_3"),
        ("image1-42", "fig5b_3.py", "fig5b_3_colorbar"),
        ("image1", "fig5d_1.py", "fig5d_1"),
        ("image1-1", "fig5a_5.py", "fig4d0"),
        ("image1-7", "fig5a_5.py", "fig4e0"),
    ]),
    "fige3": ("figures/extended_data/ed_fig5_scanning_photodetector", "ed_fig5.svg", [
        ("image1-55", "fige3b_2.py", "fige3b_2"),
        ("image1", "fige3cd_0.py", "fige3cd_0"),
    ]),
}


def run(cmd):
    print(">", " ".join(str(c) for c in cmd))
    subprocess.run([str(c) for c in cmd], check=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("out", type=Path)
    ap.add_argument("--data-repo", type=Path, default=Path("D:/Codes/Github/ripa_data_and_code"))
    ap.add_argument("--figs", type=Path, default=FIGS,
                    help="folder with the RASTER-panel figure PDFs (installed 2026-12-07, so the current "
                         "vipa_paper/figs files are already vector: extract the old ones with "
                         "git show 2fff403:vipa_paper/figs/<name>.pdf)")
    a = ap.parse_args()
    py = sys.executable
    FIGS_IN = a.figs
    for fig, (folder, svg, panels) in FIGURES.items():
        d = a.data_repo / folder
        pdir = a.out / "panels" / fig
        for script in dict.fromkeys(p[1] for p in panels):
            run([py, "-I", HERE / "export_vector_panel.py", d / script, pdir])
        pairs = ["%s=%s" % (img, pdir / (png + ".pdf")) for img, _, png in panels]
        run([py, "-I", HERE / "swap_panels.py", FIGS_IN / (fig + ".pdf"), d / svg, a.out / (fig + ".pdf")] + pairs)
        # Matplotlib embeds the CFF-based Myriad Pro as a TrueType font; make it valid (see fix_cff_fonts.py)
        run([py, "-I", HERE.parent / "fix_cff_fonts.py", a.out / (fig + ".pdf"), a.out / (fig + ".pdf")])
        if fig == "fige3":  # Extended Data Fig. 5a: remove the manufacturer's logos from the CAD render
            run([py, "-I", HERE.parent / "ed_fig5_hide_brand.py", a.out / "fige3.pdf", a.out / "fige3.pdf"])
        run([py, "-I", HERE / "compare_figures.py", FIGS_IN / (fig + ".pdf"), a.out / (fig + ".pdf"), fig, a.out])


if __name__ == "__main__":
    main()

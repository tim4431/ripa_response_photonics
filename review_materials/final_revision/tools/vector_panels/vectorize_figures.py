"""Redo the vector-panel step for Fig. 3, Fig. 4 and Extended Data Fig. 5 (data-repository version).

The plot panels of these figures were made as 600-dpi PNGs and placed in Inkscape. For the final
version of the paper they were replaced, inside the figure PDFs, by vector PDFs of the same panels
(editable text, same position and appearance). To redo this:

  1. In Inkscape, export figures/main/fig3_2d_image_synthesis/fig3.svg, figures/main/fig4_dynamic_operation/fig4.svg
     and figures/extended_data/ed_fig5_scanning_photodetector/ed_fig5.svg to PDF (File > Save a Copy > PDF)
     as fig3.pdf, fig4.pdf, ed_fig5.pdf in one folder <raster_dir>.
  2. python tools/vector_panels/vectorize_figures.py <raster_dir> <out_dir>

This re-runs the panel scripts (export_vector_panel.py), swaps the PNGs for the vector panels
(swap_panels.py) and converts the Matplotlib fonts to TrueType outlines (tools/fix_cff_fonts.py).
Run from the repository root. Nothing inside the repository is written.
"""
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TOOLS = ROOT / "tools"

# output name -> (figure folder, svg, [(svg <image> id, panel script, png the script saves)])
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
    "ed_fig5": ("figures/extended_data/ed_fig5_scanning_photodetector", "ed_fig5.svg", [
        ("image1-55", "fige3b_2.py", "fige3b_2"),
        ("image1", "fige3cd_0.py", "fige3cd_0"),
    ]),
}


def run(cmd):
    print(">", " ".join(str(c) for c in cmd))
    subprocess.run([str(c) for c in cmd], check=True)


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    raster, out = Path(sys.argv[1]), Path(sys.argv[2])
    py = sys.executable
    for name, (folder, svg, panels) in FIGURES.items():
        d = ROOT / folder
        pdir = out / "panels" / name
        for script in dict.fromkeys(p[1] for p in panels):
            run([py, "-I", TOOLS / "vector_panels" / "export_vector_panel.py", d / script, pdir])
        pairs = ["%s=%s" % (img, pdir / (png + ".pdf")) for img, _, png in panels]
        run([py, "-I", TOOLS / "vector_panels" / "swap_panels.py", raster / (name + ".pdf"), d / svg, out / (name + ".pdf")] + pairs)
        run([py, "-I", TOOLS / "fix_cff_fonts.py", out / (name + ".pdf"), out / (name + ".pdf")])


if __name__ == "__main__":
    main()

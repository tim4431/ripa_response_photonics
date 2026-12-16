# Final revision: how the upload package is made and kept up to date

This folder holds everything for the final (post-acceptance) revision of the Nature Photonics paper
NPHOT-2026-07-01753A: the editor's checklist, the forms, and the scripts that turn the working
manuscript into the files that are uploaded.

## The three places

| Place | What it is | Edit it? |
| --- | --- | --- |
| `vipa_paper/` (this repo) | **The working manuscript**: `main.tex`, `supplement.tex`, `references.bib`, `figs/`, `figs_supplement/`. The single source of truth for text, captions, references and figure files. | Yes, this is where every change is made. |
| `submission/` (this repo, git-ignored) | **The upload package for the journal**, generated from `vipa_paper/` by `tools/build_submission.py`. `submission/upload/` contains exactly the files to upload, and nothing else. | Never by hand: every build empties `upload/` and writes it again. |
| `D:\Codes\Github\ripa_data_and_code` (separate folder, no git) | **The public data-and-code archive** for readers (to be deposited on Zenodo). Per figure: the final PDF, the Inkscape SVG, the plotting scripts, the plotted data, a README. It is not sent to the journal. | Only when figures, plotted data or the paper's title change (see below). |

The package build reads from the data repo in one place only: the **Source Data zips** (`source_data/`) and
**Supplementary Video 1** (`supplementary_video_1/Supplementary_Video_1.mp4`) are copied from there.

```
vipa_paper/main.tex, supplement.tex, references.bib, figs/, figs_supplement/ ─┐
ripa_data_and_code/source_data/*.zip, supplementary_video_1/*.mp4 ──────────────┼─> build_submission.py ─> submission/upload/
review_materials/final_revision/Third_Party_Rights_Table.docx ──────────────────┘
```

## Rebuilding the upload package

Nothing updates automatically. After **any** change to `main.tex`, `supplement.tex`, `references.bib`, a
figure file, a Source Data zip or the video, rebuild the package from the repository root:

```
C:\Users\Tim\anaconda3\envs\vipa\python.exe review_materials\final_revision\tools\build_submission.py --docs
```

It takes about two minutes and needs:

* the `vipa` conda environment (Python 3.10, PyMuPDF);
* TeX Live 2024 (`pdflatex` on the PATH);
* python-docx for the `.docx` files. It is looked up in the environment first, then in the git-ignored
  folder `.pylib/` at the repository root. If `.pylib/` is missing (fresh clone), create it once with
  `python -m pip install --target .pylib python-docx`. `--pylib DIR` points to another folder.

Leave out `--docs` to skip the Word files (faster; the Extended Data tables, the Inventory and the rights
table in `upload/` are then not refreshed).

### What the build does

1. **Manuscript.** Makes a single clean `upload/main.tex` from `vipa_paper/main.tex`:
   - removes the purple `\review{}` marks, the comments and the line numbers;
   - puts the sections in the journal's order: main text, end matter, figure legends, references,
     Methods, Data/Code Availability, Methods-only references;
   - removes the Extended Data floats (they are uploaded as separate files; their legends go into the
     Inventory) and hard-codes their numbers in `\ref`s;
   - pastes the bibliography from the `.bbl` as two lists with continued numbering.

   It compiles that file alone with `pdflatex` (it must give 0 warnings) and checks the reference
   numbering. The compiled result is `submission/main_check.pdf`.
2. **Figures.** Copies each figure file named in an `\includegraphics` of `main.tex` to
   `upload/Fig1.pdf` ... `Fig4.pdf` and `upload/Extended_Data_Fig1.pdf` ... `Extended_Data_Fig7.pdf`. The
   Extended Data numbers are printed numbers, not file names; for example, `figs/device_comparison.pdf` is
   Extended Data Fig. 1 (map in `ED_FIG` at the top of `build_submission.py`).
3. **Supplementary Information.** Compiles `supplement.tex` without colour marks and line numbers to
   `upload/Supplementary_Information.pdf` (0 warnings required).
4. **Source Data and video.** Copies them from the data repo.
5. **Word files** (`--docs`):
   - `Extended_Data_Table1.docx` and `Table2.docx` are built from the tables in `main.tex`; citation
     numbers come from the final `.aux`;
   - `Inventory_of_Supporting_Information.docx` takes the title, the corresponding author and every
     Extended Data and video legend from the `.tex` files;
   - `Third_Party_Rights_Table.docx` is copied from this folder.
6. **Report.** Writes `submission/PACKAGE.md` (file list with sizes and md5, and the build report).

### Checking the result

1. Read the build report at the end of the run (or in `submission/PACKAGE.md`). It should say
   `0 warnings` for both `main.tex` and the Supplementary Information. Two overfull boxes in `main.tex` are
   known and harmless.
2. Open `submission/main_check.pdf` and look at what you changed.
3. Optional: run the self-check of the Word files:
   ```
   python review_materials\final_revision\tools\check_submission_docs.py --aux submission\build\final\nphot_main.aux --dir submission\upload
   ```
   Ten notices "not found on the PDF page" for the citation cells of Extended Data Table 1 are expected.
   The check PDF numbers its citations differently from the upload file.

### Uploading

Upload every file in `submission/upload/` and nothing else, plus two files made separately:

1. The completed author checklist. Write the responses of `author_checklist.md` into the editor's file:
   ```
   python review_materials\final_revision\tools\fill_checklist_docx.py
   ```
   It writes `review_materials\final_revision\Author_Checklist_NPHOT-2026-07-01753A.docx` (the editor's
   original in the repository root stays unchanged). It stops while a response still contains a placeholder
   such as `[Zenodo DOI]`; `--allow-placeholders` makes a draft anyway.
2. The letter to the editor, `review_materials\final_revision\editor_letter\Letter_to_Editor.pdf`. Text in red
   brackets (`\fillin{}`) must be completed first. To recompile after an edit, run in that folder:
   ```
   set TEXINPUTS=..\..\..\ripa_response_Nature_photonics//;
   latexmk -pdf Letter_to_Editor.tex
   ```
   (the letterhead class and the signatures come from the referee-round letter's folder).

## What to do for common changes

| Change | Edit | Then |
| --- | --- | --- |
| Text, captions, Methods, declarations | `vipa_paper/main.tex` | rebuild |
| Supplementary text or figure captions | `vipa_paper/supplement.tex` | rebuild |
| A reference | `vipa_paper/references.bib` (house rules: see `CLAUDE.md`) | rebuild |
| Title or corresponding author | `\title{}` / `\email{}` in `main.tex` | `python review_materials\final_revision\tools\make_third_party_table.py review_materials\final_revision\Third_Party_Rights_Table.docx review_materials\final_revision\Third_Party_Rights_Table.docx` (updates the name in the rights table), rebuild with `--docs` (the Inventory reads both). New title: also update `README.md` and `CITATION.cff` in the data repo. |
| Extended Data table content | the table in `main.tex` | rebuild with `--docs` |
| Figure artwork (a fixed label, a moved panel) | the PDF in `vipa_paper/figs/` (or `figs_supplement/`) | copy the same PDF over the figure's `.pdf` in the data repo, update its `bytes` and `md5` in the data repo's `MANIFEST.csv`, run `tools/data_repo_make_readmes.py`, rebuild. Keep `vipa_paper/figs/device_comparison.pdf` identical to the copy in `ripa_response_Nature_photonics/figs/`. |
| Plotted data or a plotting script | the script/data in the data repo | regenerate the panel there, redo the figure PDF (see "Figure files" below), then `python tools/make_source_data.py` in the data repo to rebuild the Source Data zips, then rebuild here |
| Supplementary Video 1 | `ripa_data_and_code/supplementary_video_1/` (`make_supplementary_video_1.py`) | rebuild |
| Third-party material | `tools/make_third_party_table.py` (list `ITEMS`) | run it as in the title row above, rebuild with `--docs` |

## Figure files: post-processing that a re-export would undo

Several figure PDFs in `vipa_paper/figs/` are not plain exports any more. **Do not re-export these figures from
the Inkscape SVGs.** Edit the PDFs, or redo the steps below in order:

* **Fig. 3, Fig. 4, Extended Data Fig. 5** (`fig3.pdf`, `fig4.pdf`, `fige3.pdf`): the 600-dpi PNG plot
  panels were replaced by vector panels. Run `tools/vector_panels/make_vector_figures.py <out>`, starting from
  the raster versions in git (`git show 2fff403:vipa_paper/figs/fig3.pdf` etc.). For `fige3.pdf` it also
  runs `ed_fig5_hide_brand.py`.
* **Extended Data Fig. 5a** (`fige3.pdf`): manufacturer logos and part numbers were painted out of the CAD
  render by `tools/ed_fig5_hide_brand.py <in.pdf> <out.pdf> [--svg <in.svg> <out.svg>] [--preview <dir>]`.
  It must start from the version with the logos still in (commit `b19763b`).
* **Extended Data Fig. 2** (`fige6.pdf`): text raised to at least 5 pt by `tools/ed_fig2_min5pt.py`. Start
  from the `2fff403` version.
* **Every Matplotlib PDF** (Fig. 3, Fig. 4, Extended Data Figs. 5-7, Supplementary `figs2-5.pdf`,
  `rf_tone_synthesis.pdf`): run `tools/fix_cff_fonts.py <pdf> <pdf>` after each re-export. Otherwise the
  Myriad Pro font is embedded in a form Adobe software may reject. Check with `pdffonts`.
* **Extended Data Fig. 1** (`device_comparison.pdf`): a leftover document title was removed from the PDF
  metadata. A new Inkscape export from the drawing folder brings it back.

`CLAUDE.md` (repository root) records the details and the reasons for each of these steps.

## The checklist

`author_checklist.md` is the working copy of the editor's Author Checklist:
- every item has its ID, type, status, notes and draft response, plus the docx row index for copying the
  response back into the editor's file;
- the change log at the end lists every final-revision edit;
- the "Open author questions" section collects the questions for the authors.

To set an item's status and response from the command line, run
`python review_materials\final_revision\tools\checklist_update.py review_materials\final_revision\author_checklist.md <ID> "<status>" "<response>" ["<note to append>"]`.

## Updating the data repository

The data repo has no version control, so keep a copy of any file before changing it. After changing files there:

1. Update `bytes` and `md5` of the changed files in its `MANIFEST.csv`. Set `modified_from_source` to `yes` if
   the file now differs from the authors' working copy, and say why in `CHANGE_NOTE` in
   `tools/data_repo_make_readmes.py`.
2. Run `python review_materials\final_revision\tools\data_repo_make_readmes.py` to rewrite the figure READMEs.
3. Check that every `md5` in `MANIFEST.csv` matches its file.

## Tools in `tools/`

| Script | Purpose |
| --- | --- |
| `build_submission.py` | builds `submission/` (see above) |
| `make_extended_data_tables.py`, `make_inventory.py`, `make_third_party_table.py` | the Word files (called by the build, except the rights table) |
| `check_submission_docs.py` | self-check of the Word files against the compiled PDF |
| `latex_word.py` | shared LaTeX-to-Word helpers (title/author metadata, captions) |
| `checklist_update.py` | sets one checklist item's status/response |
| `word_count.py` | word count of `main.tex` part by part (main text, abstract, legends, Methods, ...); `--texcount` and `--pdf` cross-checks |
| `make_main_diff.py` | latexdiff PDF of `main.tex` against a base commit (default 52aae5a, the manuscript as revised for the referees, before the final revision); base `\review` marks unwrapped; writes `review_materials/final_revision/diff/` (git-ignored) |
| `data_repo_make_readmes.py` | writes the figure READMEs of the data repo from its `MANIFEST.csv` |
| `vector_panels/` | vector plot panels for Figs. 3, 4 and Extended Data Fig. 5 |
| `fix_cff_fonts.py`, `ed_fig2_min5pt.py`, `ed_fig5_hide_brand.py` | figure post-processing (see above) |
| `templates/` | Nature's Inventory template |

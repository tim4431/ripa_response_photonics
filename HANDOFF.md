# Agent handoff: moving to another PC (2026-12-12)

For the next agent (and the author) continuing the final revision of NPHOT-2026-07-01753A,
"A 10 Megahertz Spatial Light Modulator via a Re-Imaging Phased Array", on a new machine.
`CLAUDE.md` (loaded automatically) holds the project rules and the history; this file adds the current
state, the decisions that are still open, and what has to be set up again because git does not carry it.

## 1. Where things stand

- Branch `main`, working tree clean after the handoff commit. Last content commit `538cfb2` ("clean SI
  (review marks out, new title, audit fixes), SI artwork text"), pushed together with this file.
- Phase: final revision after acceptance. Working copy of the editor's checklist:
  `review_materials/final_revision/author_checklist.md` (status per item + change log at the end).
- Last package build (2026-12-08, at `538cfb2`): upload `main.tex` 0 warnings and 2 overfull boxes
  (known), reference numbers 1-86 checked; Supplementary Information 0 warnings, 0 overfull boxes, 20 pages.
- Recent commits: `538cfb2` (clean SI, SI title via `\ripa`, bold panel letters after figure references
  in SI and main text, Supplementary Fig. 8 'moving traps', Supplementary Fig. 14 text fixes),
  `26b1189` (author decisions of 2026-12-08: axis corrections Fig. 4b / Extended Data Fig. 5b,c,
  Extended Data Fig. 6e colours, Methods numbers, corresponding author = Xin Wei),
  `a9f3eef` (new title and abstract, brand-free Extended Data Fig. 5a),
  `b19763b` (vector figure panels, valid fonts, 5 pt Extended Data Fig. 2, declarations).
- The working manuscript is `vipa_paper/` in **this** repository. The separate repository
  `tim4431/vipa_paper` (local `D:\Codes\Github\vipa_paper`, last commit 2026-11-05, Overleaf-synced) is
  stale; do not edit it. An Overleaf project has pushed into this repository before (branch
  `overleaf-2026-11-09-0639`), so `git pull` before editing.

## 2. Waiting for the author (ask; do not act without an answer)

The author's standing instruction is "keep whats left, I will confirm later": do not work through the
lists below on your own. Bring them up when the author asks what is open.

### 2a. Questions from the last session, not yet answered

1. **Abbreviation lists in SI captions.** Checklist C2 requires acronym definitions in the captions of
   the main and Extended Data figures only; the SI item (I1) does not ask for them. Closing abbreviation
   lists in SI captions:
   - added in `538cfb2`: Supplementary Fig. 2 (MLA), Fig. 5 (SLM, RIPA-SLM), Fig. 14 (HR, MMA, SLM, M),
     Fig. 15 (MMA), Fig. 16 (ARM, BRAM, NCO, RF-DAC, LO, I16/Q16), Fig. 17 (H);
   - older (2026-12-04, `a38b32d`): Fig. 4 (RF, EOM, AWG).

   In-sentence definitions such as "acousto-optic deflector (AOD)" or "controlled-NOT (CNOT)"
   (Fig. 18) are a separate matter. Recommendation given to the author: drop the closing lists whose
   acronyms are all defined in the SI text next to the figure, keep the in-sentence definitions, and then
   soften the I1 reply ("acronyms are defined in the captions"). Figs. 16 and 17 must keep their lists
   (ARM, BRAM, NCO, LO, RF-DAC, I16/Q16 and H are not defined in the text). Alternatives: keep everything,
   or revert all SI caption acronym edits. Main/Extended Data captions stay as they are. Note: the reply
   to the author named Fig. 18 (CNOT) as a closing list and left out Fig. 17 (H), Fig. 4, RIPA-SLM and
   I16/Q16; use the corrected list above when the author answers.
2. **"high-reflective (HR)"** (SI text, list item C of "Scaling the RIPA to 80x80", and the
   Supplementary Fig. 14 caption): change to "high-reflectivity (HR)"? Not changed so far.
3. **`\review{}` marks in `vipa_paper/main.tex`** (23 left in the working file; the upload build strips
   them anyway): remove them in the working file too?
4. **Supplementary Fig. 2** still says "4f connect" (text: "4f relay"). The author did not address it in
   the Q28 answer, so it was kept.

### 2b. Open checklist items (`author_checklist.md`)

| ID | Status | What is open |
| --- | --- | --- |
| B1 | needs author | Co-authors to confirm names and affiliations; is Jonathan Simon also a corresponding author (one line)? |
| C4 | on hold | Main text about 3,440 words against 3,000 (content cut, author's call). |
| C7 | needs author | Reply wording on Source Data. |
| E3 | in progress | Fig. 2b needs an in-image key (red = measured line-cut, dashed black = Gaussian envelope); `fig2b_3.py` / `fig2.svg` in the data repo (`figures/main/fig2_1d_frequency_to_position`). |
| F1 | needs author | Reply wording on the public repository (Zenodo). Its note "Remaining: git init + push to GitHub" is superseded: the author said not to `git init` the data repository for now; ask before any git or GitHub step there. |
| G1 | needs author | `opencv_library` lacks volume/pages; arXiv-only entries (dudinets2025all, zhao2025integrated, decruyenaere2026fast, sahay2025fold, bytyqi and deters preprints): published since? |
| K2 | todo | Upload list; the completed checklist .docx still has to be added by hand. |
| Q12 | open | Inventory: Reporting Summary "No" correct? Video legend title "Measured dynamics of the RIPA-SLM" OK? |

### 2c. Before upload and around publication

- Copy the responses into the editor's checklist .docx (`35553_1_attach_9_26071 (1).docx`, repo root):
  each item in `author_checklist.md` gives its "docx row N". No script does this yet (by hand, or write a
  small python-docx script); `tools/checklist_update.py` only updates `author_checklist.md`.
- Note to the editor listing the content changes (new title/abstract, Q1, Q3, Q4, Q6, Q17, Q18, ...).
- Check the competing-interests statement. Then upload (`submission/upload/` = exactly the files).
- Zenodo: reserve the DOI in a draft, swap the Data Availability statement, publish on the article's
  publication date (`tools/make_zenodo_zip.py <out.zip>` in the data repo, written outside that folder).
- pubstyle: the drawing-folder clone (`drawing\lib\pubstyle`) is at `b3981cb` with an uncommitted
  `core.py`; the version used for the figures was pushed to GitHub as `c92c19d` from elsewhere, so that
  clone still has to be synced. Also decide about the Myriad Pro files that the public pubstyle
  repository ships (licensed Adobe font).

## 3. What git does not carry

**Syncthing.** `D:\Codes` is a Syncthing send-receive folder ("Codes", shared with the NAS). If the new PC
joins that share, both repositories (including `.git`, `.pylib`, `submission/` and the private editor
PDF) and the backups below arrive by themselves: then do not `git clone` into the same path, pause the
share on the old PC (or stop working there) so that git never runs on the same synced `.git` from two
machines at once, and remember that deleting a folder there deletes it everywhere. If the new PC does
not join it, the NAS copy is the easiest source for the data repository. (`D:\Codes\vipa_exp1` is a
separate share, "vipa_exp".)

| Item | Path on the old PC | Size | On the new PC |
| --- | --- | --- | --- |
| Data/code repository (no git; the author said **do not `git init` it**) | `D:\Codes\Github\ripa_data_and_code` | 426 MB | Syncthing / NAS, or copy the folder by hand. The package build takes the Source Data zips and the video from it. |
| Pre-change backups (no history exists for the data repo or the drawing folder) | `D:\Codes\Github\ripa_revision_backups` (`README.txt` lists them) | 28 MB | Comes with the "Codes" share; otherwise copy. Keep it outside `ripa_data_and_code` (the Zenodo zip would pick it up). |
| python-docx for the tools | `<repo>\.pylib` (git-ignored; lxml inside is built for CPython 3.10) | 13 MB | `<vipa python> -m pip install --target .pylib python-docx` from the repo root (must be the vipa Python 3.10), or simply `pip install python-docx` into the vipa env (the tools try the env first) |
| Upload package | `<repo>\submission` (git-ignored, generated) | 44 MB | Rebuild (section 5); never edit by hand |
| Editor's email PDF | `<repo>\ripa_photonic_editor.pdf` (git-ignored: it contains a private submission access link) | - | Copy only if needed; never commit it |
| Drawing folder (read-only) | `D:\OneDrive\OneDrive - Stanford\Physics\Simon\vipa\paper\drawing` | - | Comes with OneDrive sync |
| Raw scanning-PD data | `D:\Codes\vipa_exp1\exp\250812_scan_pd` | - | Only needed to re-export the video frames; `make_supplementary_video_1.py` renders from `supplementary_video_1_frames.npz` in the data repo |
| Myriad Pro (system install) | `C:\Windows\Fonts\MYRIADPRO-REGULAR.OTF` (+ other weights) | - | pubstyle ships Regular and Bold itself, so the Matplotlib figure scripts do not need it. Needed by `si_artwork_text_fixes.py` (exact file: md5 `d75d7f70aa160104a45a743eae7a8a7e`, same as `drawing\lib\pubstyle\pubstyle\MYRIADPRO-REGULAR.OTF`; the tool checks the outlines) and by XeLaTeX for Supplementary Fig. 5. Install "for all users" so it lands in `C:\Windows\Fonts`. |
| Session scratchpad and transcript | `%LOCALAPPDATA%\Temp\claude\...\scratchpad`, `%USERPROFILE%\.claude\projects\d--Codes-Github-ripa-response-photonics\` | - | Not needed: the backups worth keeping are in `ripa_revision_backups`. CLAUDE.md's `scratchpad/tabler2_scan.py` (Table R2 scanner) is gone; rewrite it if Table R2 needs re-validation. |

**Hard-coded paths.** Keep the same locations on the new PC (`D:\Codes\Github\...`, `C:\texlive\2024`,
`C:\Windows\Fonts`) and nothing needs editing. Otherwise:

- `review_materials/final_revision/tools/build_submission.py` (`DATA_REPO`, line 52; or pass `--data-repo DIR`)
- `review_materials/final_revision/tools/vector_panels/make_vector_figures.py` (`--data-repo DIR`)
- `review_materials/final_revision/tools/data_repo_make_readmes.py` (`OUT`, line 5; no flag, edit it)
- `review_materials/final_revision/tools/si_artwork_text_fixes.py` (`C:/Windows/Fonts/MYRIADPRO-REGULAR.OTF`)
- Notes only (no script depends on them): `review_materials/final_revision/README.md` names
  `C:\Users\Tim\anaconda3\envs\vipa\python.exe`; `CLAUDE.md` names `C:/texlive/2024/bin/windows/pdffonts`.

## 4. Setting up the new PC

1. GitHub access first: SSH key added to GitHub, or `gh auth login`.
2. Repository: from Syncthing (section 3; then `git pull`), or
   `git clone git@github.com:tim4431/ripa_response_photonics.git D:\Codes\Github\ripa_response_photonics`.
3. Data repository to `D:\Codes\Github\ripa_data_and_code` and backups to
   `D:\Codes\Github\ripa_revision_backups` (section 3).
4. Conda env `vipa`, Python 3.10.16: `pip install -r D:\Codes\Github\ripa_data_and_code\requirements.txt`.
   Tested pins: numpy 2.2.6, scipy 1.15.1, matplotlib 3.10.0, pillow 11.1.0, pymupdf 1.27.2.3,
   fonttools 4.55.8, imageio 2.37.0 + imageio-ffmpeg 0.8.1, opencv 4.12, pandas, tqdm, colorspacious, and
   `pubstyle @ git+https://github.com/tim4431/pubstyle.git@c92c19d` (use this pin; the editable install
   from the drawing folder used on the old PC writes `build/` and egg-info into the read-only drawing
   folder, and that clone is not at `c92c19d`).
5. python-docx (section 3).
6. TeX Live with `pdflatex`, `latexmk`, `bibtex`, `pdffonts`, revtex4-1 and the `nature` bibliography style
   (a full scheme has them). The numbers in sections 1 and 5 were measured with TeX Live 2024
   (`C:\texlive\2024`; available from the TeX Live historic archive). With a newer release, warnings,
   page breaks and overfull boxes may differ: re-check them rather than treating them as a regression.
   CLAUDE.md's revtex/tabularx notes also refer to TL 2024.
7. Myriad Pro (section 3) if `si_artwork_text_fixes.py` or Supplementary Fig. 5 has to be re-run.
8. Inkscape is optional: only for opening the `.svg` assemblies. Do **not** export SVG -> PDF for the
   paper (CLAUDE.md: edit the paper PDFs instead).

## 5. Smoke test after the move

1. From the repo root:
   `<vipa python> review_materials\final_revision\tools\build_submission.py --docs` (about 2 min).
   Expect in `submission/PACKAGE.md`: upload `main.tex` 0 warnings and 2 overfull boxes (the build counts
   only `\hbox`; `submission/build/final/nphot_main.log` also has two known 6.6 pt overfull `\vbox`),
   reference numbers 1-86 verified, Supplementary Information 0 warnings. PACKAGE.md does not report the
   SI page count: check 20 pages on `submission/upload/Supplementary_Information.pdf`. The SI log also
   has two old, harmless pdfTeX "multiple pdfs with page group" notes (high_na_focus.pdf, lensfree_demo.pdf).
2. Letter: `latexmk -pdf response_draft.tex` in `ripa_response_Nature_photonics/`.
3. Data repo integrity: `python tools\make_zenodo_zip.py <somewhere outside>\test.zip` checks every
   MANIFEST md5 and stops on a mismatch (delete the test zip afterwards).
4. Fonts: `pdffonts vipa_paper\figs\fig3.pdf` should list no "Mismatch between font type" line.

## 6. Notes for the agent

- Ask the author when unsure; styling changes only unless asked; commit only when asked; do not put the
  data repository on GitHub or under git without the author's go-ahead.
- `ripa_rfsoc` is a private repository: do not name it in the data repository, the paper or any public
  text (`review_materials/working/draw_rf_tone_synthesis.py` still mentions it; strip that if the script
  is ever copied into the data repository).
- Final-revision edits are not wrapped in `\review{}`; log them in the change log of `author_checklist.md`.
- After any manuscript, figure, Source Data or video change: rebuild the package (section 5, step 1).
- Run the build with the `vipa` python. On the old PC the bare `python` was the `claude` env
  (Python 3.14), which cannot load the cp310 lxml in `.pylib` and fails with "python-docx is required".
- In the Bash tool, heredocs mangled backslashes (LaTeX, regexes); a 2026-12-07 change-log row of
  `author_checklist.md` was damaged that way (`\r`, `\t` turned into control characters; repaired on
  2026-12-12). Write Python helpers to a file with the Write tool and run them, and check edited files
  for stray control characters. `grep -P` was not available.
- Do not put the authors' email addresses or the editor-PDF link into any request to an outside service.

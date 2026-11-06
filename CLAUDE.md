# RIPA Nature Photonics revision: working notes

## Repository layout

| Path | Role |
| --- | --- |
| `ripa_response_Nature_photonics/response_draft.tex` | Point-by-point response letter (current round). Proposed manuscript wording lives in `\changes{...}` blocks; new text inside them is wrapped in `\review{}`. Compile with `latexmk -pdf response_draft.tex` from that folder. |
| `vipa_paper/main.tex` | Main text + Extended Data + Methods (revtex4-1). |
| `vipa_paper/supplement.tex` | Supplementary Information (article class). |
| `vipa_paper/references.bib` | Shared bibliography of main text and supplement. |
| `review_materials/` | Reviewer reports, revision plan, working scripts (e.g. `working/imd_scaling_check.py`) and draft figures. |
| `ripa_response_Nature/` | Previous (Nature) round, read-only reference. |

## Sync rule: letter <-> manuscript

Every manuscript change promised in the letter must exist in `main.tex`/`supplement.tex`, and every change made in the manuscript must be quoted or described in the letter and listed in the revision log (Table R2 at the end of the letter).

1. Find what changed in the letter with `git diff <last-synced-commit> -- ripa_response_Nature_photonics/response_draft.tex` (look at `\changes{...}` blocks and sentences like "We add ... to the Supplementary Information").
2. Port the text verbatim into the manuscript. New or modified wording is wrapped in `\review{...}` (purple, `reviewcolor` 9381FF). Deletions cannot be marked; note them here and in Table R2.
3. If the manuscript wording has to differ from the letter (anchor sentence, placement, cross-reference names), update the `\changes{}` block in the letter in the same commit.
4. Update the sync log below and Table R2 in the letter.

Last synced commit of the letter: `61b3852` (letter state on 2026-11-03), ported on 2026-11-03.

## Mark-up conventions

- `main.tex`: `\review{}` = this round only (purple). The marks of the previous Nature round were unwrapped to plain text on 2026-11-03 (their wording is unchanged; see git history before that date if the old marks are needed). For the clean version switch to the commented plain `\review` definition in the preamble and drop the `linenumbers` class option (line 2).
- `supplement.tex`: `\review{}` purple; all marks in the supplement belong to this round. Line numbers come from `\usepackage[mathlines]{lineno}` + `\linenumbers`; remove both for the clean version.
- Letter: `\reply{}` blue, `\changes{}` grey quote of manuscript text, `\review{}` purple additions, `\point{}` referee text, `\notdone{}` purple underline for open items.

## Build notes

- `vipa_paper/main.tex` must NOT load `tabularx`/`array`: revtex4-1 (and 4-2 in TeX Live 2024) throws `Extra \or` on any `>{...}` or `X` column. Table 1 therefore uses plain `p{}` columns and `\tabularnewline`. The old `\usepackage{tabularx}` line is commented out.
- Power-efficiency table (`tab:tabe1`, now Ext. Data Table 2): `\label` was moved after `\caption` so that `\ref` resolves.
- Do not wrap text in `\review{}` inside `\section` titles: revtex uppercases the title and turns the colour name into `REVIEWCOLOR` (undefined colour error).
- Pre-existing: `\cite{Tim_basler}` in the supplement has no bib entry (undefined citation warning).
- `vipa_paper/figs/device_comparison.pdf` is a copy of `ripa_response_Nature_photonics/figs/device_comparison.pdf` (Table 1 schematic). Keep them identical.
- `review_materials/working/imd_scaling_check.py` produces the numbers quoted in the supplement section "Intermodulation background of the multi-tone drive" (N = 64, random phases, beta_rms = 0.25/0.5/1 rad -> 4e-5 / 6e-4 / 1.2e-2).

## Sync log (letter item -> manuscript location)

| Letter item | main.tex | supplement.tex | Note |
| --- | --- | --- | --- |
| R3 SLM terminology (Fig. R1) | Principle of Operation, after "arbitrary intensity patterns (Fig. 1c)": "Unlike a conventional SLM ..." | - | |
| R3 phase / holography (Benton) | New Methods section (`\subsection`) "Comparison to other devices", placed after "Characterization of RIPA" and before "Properties of RIPA round trips": four paragraphs built from the Reviewer 3 replies, physics first and the table last: (1) pattern formation by phased arrays in frequency bins, (2) no arbitrary hologram, same number of control parameters, direct RF-to-spot mapping without phase retrieval (cites gerchberg1972practical, dileonardo2007computer, kim2019large, lin2025aiarrays), (3) cost/benefit: crosstalk adds in intensity (epsilon vs 2 sqrt(epsilon)), (4) closing pointer: Ext. Data Table 1 compares the devices beyond speed | - | Section created at the author's request (2026-11-04) and then hand-edited by the author; the letter therefore only names and summarizes the section instead of quoting it verbatim (do not re-sync the wording). The Principle of Operation sentence points to it. `dileonardo2007computer` and `kim2019large` added to the paper bib. |
| R3 frame rate | Dynamic Operation, after the f_res = 16 MHz sentence: one sentence defining a "frame" (author wording, 2026-11-04); the main text no longer points to the video | New section "Supplementary Video 1" (description only) | The video file itself still has to be rendered from the scanning-PD data of Fig. 4b,d,e and Ext. Data Fig. 3c; the letter still promises it. |
| R3 / R4 comparison table | Ext. Data Table 1 (`tab:comparison`), placed after the last Extended Data figure (section heading now "Extended Data Figures and Table"); cited as "Ext. Data Table 1" in the Introduction only (end of the survey of existing devices; the Outlook citation was removed at the author's request) | - | Author decision 2026-11-04: Extended Data, not main text. The power-efficiency table is therefore Ext. Data Table 2 (letter updated). Six bib entries added to `vipa_paper/references.bib`. revtex numbers Ext. Data tables in Roman (I, II) in the PDF. |
| R3 spatial resolution | Cascaded-RIPA: "(8x9 here, which sets the spatial resolution; see Methods)"; Methods "Electric field in the focal plane", directly after the "grating-limited" sentence and before the holography paragraph: L/w0' ~ 1.3N resolvable positions | - | Methods sentence is new (letter's "see Methods" needed a target); quoted in the letter. Position set by the author on 2026-11-04. |
| R3 stability / intermodulation | - | New subsection "Intermodulation background of the multi-tone drive" (Optical crosstalk) | Analytic N^2 beta^4 ~ eta^2 argument from the letter footnote + numerical check. |
| R3 SNR, single spot (carrier) / R4 carrier leakage | Cascaded-RIPA crosstalk paragraph: one sentence, carrier leakage contributes most of the 1e-3 floor, pointer to SI | New subsection "Carrier leakage: implications and suppression" (Optical crosstalk, before "Generating square lattice"): FBG filtering `\cite{oeland2025unlfbg}`, impedance-matched FP cavity, transport/addressing implications, null placement, crosstalk-robust control `\cite{wang2025individual}` | Shortened in the main text at the author's request (2026-11-04); `wang2025individual` added to the paper bib. |
| R3 SNR, multi spot | Methods "Frequency-domain (static) characterization", end of the crosstalk discussion: two reasons for the higher background in Fig. 3c (moved out of the main text at the author's request, 2026-11-04) | Background-sum formula added after the single-spot crosstalk paragraph (Anisotropic crosstalk scaling) | Camera crosstalk figure (`sfig:camera_crosstalk`) was already added in commit 402c54e. |
| R3 LCoS role | Cascaded-RIPA, after the static phase mask sentence | - | |
| R3 practicality / footprint | Discussion (formerly Outlook), after the 1/N_{x,y} sentence: lens-free 10 cm x 10 cm | (RF tone synthesis subsection already added in 890232d) | |
| R3 / R4 efficiency | Cascaded-RIPA, end of uniformity paragraph: 3.7(1)% with pointer to Methods | - | Methods ">75%" (`\review`) from 890232d kept. |
| R4 timeline | Methods "Footprint scaling": "in the near term" deleted; fabrication route + components under test added | - | Deletion not visible in purple. |
| Note added in proof | Discussion: arXiv:2608.18071 (Deters et al.) added as a second key, `deters2026ultrafast`, inside the existing `\cite{}` of the note; no new text | - | Added 2026-11-04 at the author's request; listed in Table R2. A `\review{}` cannot be placed inside `\cite{}` (breaks the build), so this addition is not coloured. |
| R4 code availability | Code Availability: sentence citing `Tim_aod_vs_ripa` (github.com/tim4431/aod_vs_ripa) for the AOD versus RIPA-SLM transport comparison | - | Added 2026-11-04 at the author's request; the two code-repository bib entries were also copied into the letter's references.bib. |
| Journal format (section headings) | `\section*{Results}` added before Principle of Operation; the four results headings demoted to `\subsection*`; `\section*{Outlook}` -> `\section*{Discussion}` (label `sec:discussion`, unreferenced) | - | Nature Photonics Article format (Introduction without heading, Results with topical subheadings, Discussion without subheadings, Methods); done 2026-11-05. Headings are not `\review`-coloured (revtex uppercases section titles). Letter: footprint reply now says "Discussion (formerly Outlook)"; new "Section headings" row in Table R2; Table R2 lines re-validated (Principle of Operation +1, everything after it -1, pages unchanged). |
| Consistency | `tab:tabe1` label order | "0.4 FSR_1" -> "0.4 FSR_2" (= 52 MHz) in Transient beating dynamics | Listed in `review_materials/author_notes_and_revision_plan.md`. |

## Open items (not done here)

- Table R2 "Page, line" column validated on 2026-11-04 against the line-numbered main.pdf (23 pages; script `scratchpad/validate_lines.py` plus a visual check of page 20). Re-validate after any further edit of main.tex: rebuild, `pdftotext -layout main.pdf`, and read the margin numbers around each `\review{}` passage (inline math shifts the numbers in the text dump, so check those lines in the rendered PDF).
- Supplementary Video 1 has been rendered (`D:\Codes\vipa_exp1\exp\250812_scan_pd\movies\SupplementaryVideo1.mp4`, four parts: pulsing Fig. 4c, random access Fig. 4b, sweeping Fig. 4d, split/merge Fig. 4e; 2 ns per movie frame, 25 fps). A `_paperstyle` render with 8 ns per frame also exists; the SI text states 2 ns per frame, so adjust if the other render is submitted. The file still has to be added to the submission package.
- Supplement figures were reordered on 2026-11-04 so that every figure environment follows the paragraph that first cites it (placement `[!htbp]`); re-check after further edits.
- Title wording (R3.2) undecided.
- `Tim_basler` bib entry missing.

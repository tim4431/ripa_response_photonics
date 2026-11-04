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
- `Ext. Data Table 1`: `\label{tab:tabe1}` was moved after `\caption` so that `\ref` resolves.
- Pre-existing: `\cite{Tim_basler}` in the supplement has no bib entry (undefined citation warning).
- `vipa_paper/figs/device_comparison.pdf` is a copy of `ripa_response_Nature_photonics/figs/device_comparison.pdf` (Table 1 schematic). Keep them identical.
- `review_materials/working/imd_scaling_check.py` produces the numbers quoted in the supplement section "Intermodulation background of the multi-tone drive" (N = 64, random phases, beta_rms = 0.25/0.5/1 rad -> 4e-5 / 6e-4 / 1.2e-2).

## Sync log (letter item -> manuscript location)

| Letter item | main.tex | supplement.tex | Note |
| --- | --- | --- | --- |
| R3 SLM terminology (Fig. R1) | Principle of Operation, after "arbitrary intensity patterns (Fig. 1c)": "Unlike a conventional SLM ..." | - | |
| R3 phase / holography (Benton) | Methods "Electric field in the focal plane", after the "grating-limited" sentence: direct RF-to-spot mapping, no 3D field, crosstalk adds in intensity | - | Placement confirmed by the author (2026-11-04): Methods, as in the letter. |
| R3 frame rate | Dynamic Operation, after the f_res = 16 MHz sentence: frame definition + Supplementary Video 1 | New section "Supplementary Video 1" (description only) | The video file itself still has to be rendered from the scanning-PD data of Fig. 4b,d,e and Ext. Data Fig. 3c. |
| R3 / R4 comparison table | Table 1 (`tab:comparison`) after Fig. 1; cited in Introduction and Outlook | - | Six bib entries added to `vipa_paper/references.bib`. |
| R3 spatial resolution | Cascaded-RIPA: "(8x9 here, which sets the spatial resolution; see Methods)"; Methods "Electric field in the focal plane": L/w0' ~ 1.3N resolvable positions | - | Methods sentence is new (letter's "see Methods" needed a target); quoted in the letter. |
| R3 stability / intermodulation | - | New subsection "Intermodulation background of the multi-tone drive" (Optical crosstalk) | Analytic N^2 beta^4 ~ eta^2 argument from the letter footnote + numerical check. |
| R3 SNR, single spot (carrier) / R4 carrier leakage | Cascaded-RIPA crosstalk paragraph: 1e-3 carrier floor, stronger filtering `\cite{oeland2025unlfbg}` or Fabry-Perot cavity, pointer to SI | - | |
| R3 SNR, multi spot | Cascaded-RIPA, after "distinct optical frequency nu_k": two reasons for higher background in Fig. 3c | Background-sum formula added after the single-spot crosstalk paragraph (Anisotropic crosstalk scaling) | Camera crosstalk figure (`sfig:camera_crosstalk`) was already added in commit 402c54e. |
| R3 LCoS role | Cascaded-RIPA, after the static phase mask sentence | - | |
| R3 practicality / footprint | Outlook, after the 1/N_{x,y} sentence: lens-free 10 cm x 10 cm | (RF tone synthesis subsection already added in 890232d) | |
| R3 / R4 efficiency | Cascaded-RIPA, end of uniformity paragraph: 3.7(1)% with pointer to Methods | - | Methods ">75%" (`\review`) from 890232d kept. |
| R4 timeline | Methods "Footprint scaling": "in the near term" deleted; fabrication route + components under test added | - | Deletion not visible in purple. |
| Consistency | `tab:tabe1` label order | "0.4 FSR_1" -> "0.4 FSR_2" (= 52 MHz) in Transient beating dynamics | Listed in `review_materials/author_notes_and_revision_plan.md`. |

## Open items (not done here)

- Fill the "Page, line" column of Table R2 in the letter from the line-numbered PDFs once the text is final.
- Produce Supplementary Video 1.
- Title wording (R3.2) undecided.
- `Tim_basler` bib entry missing.

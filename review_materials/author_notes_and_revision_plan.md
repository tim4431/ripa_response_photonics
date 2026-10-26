# Author notes and proposed revision plan

**Internal, 26 October 2026. No changes have been made to `vipa_paper/` or the earlier Nature response.**

Start with the [current LaTeX response](../ripa_response_Nature_photonics/response_draft.tex) or its [PDF](../ripa_response_Nature_photonics/response_draft.pdf). It copies the previous letter's class, letterhead, cover template, signature block, reply macros and colors, and has no topic-summary headings. The numbered response references below are internal navigation labels from the [earlier working text](response_draft.md), not printed sections. **ADAPTED** identifies reused passages; **NEW** identifies new synthesis, argument, or proposed wording. All proposed manuscript quotations are suggestions, not completed edits.

The copied cover retains the previous letter's headline-change list and submission boilerplate. These are template text to finalize for the present round; the main manuscript and supplementary text have not been edited. Detailed drafting annotations are now [outside the typeset letter](draft_annotations.md), and also preserved as TeX comments.

## Decisions and evidence needed before submission

1. **Image SNR (R3.4):** obtain raw Fig. 3b frames, dark/background frames, Fig. 4b traces and repeated acquisitions. Report statistical SNR and optical signal-to-background separately, with ROI, integration, bandwidth, power normalization and uncertainty. The figure PDFs cannot supply these statistics. The supplied files have crosstalk and uniformity results, not the requested SNR values.
2. **10 MHz interpretation (R3.2):** decide whether the claim concerns local optical response or a full-field pattern-update benchmark. Existing evidence: 44(1) ns 10%–90% pulse edges, a 200 ns addressing sequence, and a nominal 16 MHz spectral-resolution scale. If claiming arbitrary full patterns every 100 ns, provide the corresponding measurement and settling/crosstalk criterion. Do not infer frame rate from the inverse rise time or apply a single-pole bandwidth formula to the multipath response without justification.
3. **Array size and stability (R3.3):** distinguish $8\times9$ beamlets, eleven simultaneous spots, and the sequential $11\times11$ uniformity scan. Resolution is approximately a 14 μm $1/e^2$ radius across a 156 μm field per axis with the 20 cm Fourier lens. The draft newly derives the order-of-magnitude tolerance $|\delta L_{\mathrm{rt}}|\ll\lambda/N$; this is not a measured stability specification. A numerical maximum stable site count needs residual lock/frequency-noise data and a spatial-crosstalk criterion.
4. **Efficiency reference planes (R3.7, R4.3):** confirm exactly where 3.7(1)% was measured, which diffraction orders were collected, and whether the first Brillouin-zone useful power is included. The table has no explicit EOM/filter efficiency term. Preserve “single stage” for the >80% calculation. The displayed stage values multiply to 3.72%; independent propagation of their listed uncertainties gives about 0.23 percentage points, rather than 0.1. The total may have been independently measured or errors may be correlated; clarify rather than silently changing the published uncertainty.
5. **Scaling consistency (R3.3, R3.6, R4.5):** the main text's proposed 1 MHz/site design uses a 6.8 GHz aggregate span. The lens-free caption sets $\mathrm{FSR}_2=6.8$ GHz and uses $5\mathrm{FSR}_2$ across the full FOV, implying 34 GHz. These should not be presented as one design with the same bandwidth. Clarify which values apply to each layout.
6. **Code repair (R4.1):** repair the missing demo reference, document dependencies and run from a clean checkout. No repair or execution was performed as part of drafting this response. Cite a verified release/commit after completion.
7. **Phase control / Benton (R3.8):** no independent output-phase-fidelity or holographic-reconstruction dataset was supplied. The phase-control explanation is based on the RF/optical architecture. The 1989 Benton paper is a relevant historical example; the referee did not specify a unique paper.
8. **Comparison table (R3.1, R4.6):** Table R1 now follows the supplied slide and includes numerical benchmarks for named, cited configurations. The [source notes](comparison_sources.md) document the references and definitions. Native pixels, resolved positions and beamlets are labeled separately; digital frame payload and RF/optical spans use different units. Efficiency and crosstalk values state their measurement boundaries and conditions. The proposed main-text table remains pending, and the RIPA efficiency reference planes still require the check in item 4.

## Source inconsistencies worth correcting in the next manuscript revision

| Source | Issue | Proposed correction/check |
| --- | --- | --- |
| Old response line 151 | Calls $c/(NL_{\mathrm{rt}})$ a rise time | It has frequency units; the draft uses bandwidth. The associated propagation time scales as $NL_{\mathrm{rt}}/c$. |
| Main lines 891, 893; old response line 479 | Coating damage threshold uses kW/cm or kW cm$^{-1}$ | Check the intended intensity units, likely kW/cm$^2$, and the manufacturer-specific assumption. Do not claim tested 30 W operation. |
| Old response lines 482–483 | 30 W input is associated with about 5 W output | This presupposes a different efficiency from the measured 3.7%; at 3.7%, 30 W gives about 1.1 W before further losses. Identify the proposed design budget. |
| Supplement line 216 | Crosstalk caption says $100\times100$ | Main text and proposed response use $80\times80$. Verify the actual simulated parameters before relabeling any curve. |
| Main lines 898–899; supplement line 413 | Different scaling bandwidths and path lengths | Keep the separate designs distinct; a round-trip length is not a packaged physical footprint. The $1/N$ argument assumes fixed per-site bandwidth. |
| Main lines 913–916 | >80% phrasing can sound like full-system throughput | Specify calculated single-stage efficiency; include both stages and relay/correction optics in a full budget. |
| Supplement lines 196–218 | Carrier suppression, radial minimum and diagonal floor may be conflated | Approx. 50 suppression, radial $2.8\times10^{-3}$ at 6.1 waists, and diagonal floor near $10^{-3}$ are distinct quantities. |
| Supplement transient-beating paragraph, line 317 | Text writes $0.4\mathrm{FSR}_1=52$ MHz, while the caption uses $\mathrm{FSR}_2$ | Check and correct the subscript: the old response and figure caption use $0.4\mathrm{FSR}_2=52$ MHz. The response quotes the 52 MHz / 20 ns values without copying the inconsistent subscript. |
| Old response line 550 | “Stable for at least weeks” occurs only in a commented line | Do not promote it into measured stability evidence. |
| Main lines 302 / 301 vicinity | Number of spots versus spatial resolution | State the approximately 14 μm radius and 156 μm field explicitly; report low-crosstalk capacity with a separation criterion. |

## Provenance of the response

Line numbers refer to the supplied TeX sources, not manuscript page/line numbering. They are internal navigation aids and should be replaced with final typeset references for submission.

| Response | Reused or adapted source | Newly drafted content |
| --- | --- | --- |
| Cover / R1 | Previous Nature letter opening, lines 99–103 | Journal/editor, current scope, acknowledgment |
| R3.1 | [Old response](../ripa_response_Nature/RIPA_revised_060423.tex), lines 403–406 | Scope and Table R1 adapted from the supplied slide, with cited numerical comparisons |
| R3.2 | [Main](../vipa_paper/main.tex), lines 354–379, 677–696 | Separating response, update interval and full-frame benchmark; title option |
| R3.3 | Old response lines 495–515, 550–559; main lines 301, 338, 653–673, 784 | Beamlet/spot distinctions, bandwidth allocation, derived stability tolerance |
| R3.4 | Old response lines 270–294, 312–324; [supplement](../vipa_paper/supplement.tex), lines 196–218, 313–330 | SNR requirements, background categories, multi-spot sum model |
| R3.5 | Main lines 615–639; old response lines 550–559 | Direct fast-control versus static-mask answer; new schematic |
| R3.6 | Old response lines 151–172, 452–453, 487; supplement lines 383–415 | Footprint boundary and status of deployment robustness |
| R3.7 | Main lines 851–917; old response lines 452–453 | Full loss-budget answer, 14.3 dB conversion, measurement-boundary clarification |
| R3.8 | Main lines 339, 354, 592; old response lines 336–344 | Per-tone phase, time averaging, holography distinction and historical comparison |
| R4.1–4.6 | Current R4 report; old response crosstalk/scaling material | All direct replies, proposed revision log and code issue verification |

## Proposed section-by-section revision log

**Every row is pending.** This is the working list requested by Reviewer 4, not a claim that edits have been applied.

| Manuscript location | Proposed change | Response point |
| --- | --- | --- |
| Title / Abstract | Decide wording consistent with local response versus demonstrated full-pattern updates | R3.2 |
| Introduction | Define frequency-encoded spatial control and add matched capability comparison | R3.1; R4.6 |
| Principle of Operation / Cascaded-RIPA section | Give spot radius and FOV; separate beamlets, active spots and sampled grid | R3.3 |
| First LCoS mention | State that its phase mask is fixed during fast operation; distinguish piezo loop | R3.5 |
| Dynamic Operation / Fig. 4 caption | Identify 44 ns edges, 200 ns programmed interval, and repeated scanning-PD acquisition | R3.2 |
| Fig. 3 / Methods characterization | Define SNR and supply data; identify sidelobes, leakage, and directional crosstalk | R3.4 |
| Fig. 4 / Supplement beatnote discussion | Identify deterministic inter-tone beating in displayed signals | R3.4 |
| Main performance summary / loss budget | State 3.7(1)% prominently, define boundaries and distinguish stage projection | R3.7; R4.3 |
| Dynamic Operation / phase discussion | Explain RF-controlled tone phase and limits of monochromatic holography | R3.8 |
| Introduction or discussion references | Add relevant historical electronic holography citation after author check | R3.8 |
| Outlook / scaling supplement | Label projections, distinguish design bandwidths, list fabrication/validation steps | R3.3; R3.6; R4.5 |
| Crosstalk / atom-processor Methods | Separate optical leakage from an application-specific gate-error estimate | R4.4 |
| Code Availability / public code package | Correct missing demo reference, document and test a clean release | R4.1 |
| Resubmission cover note | Add actual change log, format changes, counts and figure/table sizes | Editor; R4.2 |

## Figures

| Draft figure | Origin | Status |
| --- | --- | --- |
| R1, dynamic operation | `vipa_paper/figs/fig4.pdf` | Existing figure, unchanged data; new explanatory caption |
| R2, spatial characterization | `vipa_paper/figs/fig3.pdf` | Existing figure, unchanged data; new explanatory caption |
| R3, fast control / static calibration | `figures/new_control_schematic.png` and `.svg` | **NEW schematic**, generated from existing Methods; no experimental data |
| R4, scaling design | `vipa_paper/figs_supplement/scaling_up_ripa_demo.pdf` | Existing proposal, reused from prior response |
| R5, lens-free geometry | `vipa_paper/figs_supplement/lensfree_demo.pdf` | Existing proposal, reused from prior response |

The PNGs of existing figures are rendered previews of the source PDFs. The LaTeX/PDF draft uses the original vector PDFs. SNR-versus-active-site-count and phase-fidelity figures are suggested analyses, **not** fabricated plots. The existing beatnote replot can also be included from `vipa_paper/figs_supplement/fig4_beatnote.pdf` if more detail is desired.

## External checks and references

**Historical holography:** J. S. Kollin, S. A. Benton, and M. L. Jepsen, “Real-Time Display of 3-D Computed Holograms by Scanning the Image of an Acousto-Optic Modulator,” in *Holographic Optics II: Principles and Applications*, Proc. SPIE **1136** (1989), paper 1136-60. Metadata verified in the group's [primary publication list](https://www.media.mit.edu/spi/pubs.html). The scanned-AOM architecture is described in the group's [primary holographic-video account](https://www.media.mit.edu/spi/scrap_holovideo/holovideo.html). Final publisher citation formatting should be checked when adding the reference to the manuscript bibliography.

**Code inspection:** On 26 October 2026, a read-only inspection of `tim4431/aod_vs_ripa` at commit `d8d004c63e9a24e1f676e823bb2d4e3b0ec10144` found that the fourth `DEMOS` entry in the [pinned demo runner](https://github.com/tim4431/aod_vs_ripa/blob/d8d004c63e9a24e1f676e823bb2d4e3b0ec10144/script/generate_demo.py) calls `example/random_routing_tones_demo.py`. That path is absent from the [complete pinned repository tree](https://api.github.com/repos/tim4431/aod_vs_ripa/git/trees/d8d004c63e9a24e1f676e823bb2d4e3b0ec10144?recursive=1). No simulation was run and no repository was changed. The repository is cited through `Tim_aod_vs_ripa` in supplement line 426 and references.bib line 1020.

**Editorial requirements:** The supplied decision letter requests a point-by-point response, marked editable manuscript, format-change list, cover-note counts/sizes, and corresponding-author ORCID linking before acceptance. It encourages data deposition and gives no explicit revision deadline. This is a summary of the supplied letter; a fresh journal-format compliance review has not been performed.

## Build and source preservation

Edit `../ripa_response_Nature_photonics/response_draft.tex` directly and compile it with `pdflatex` from that directory. The PDF uses the previous letter's blue replies, purple proposed changes, and original internal-note convention. Remove the short internal markers only after the open items have been resolved. The earlier Markdown and one-time conversion scripts are retained as working history and must not overwrite subsequent TeX edits.

The original main manuscript, supplement, bibliography, and Nature response were hashed before drafting and are checked unchanged during validation. Intermediate peer-review working files and PDF previews are kept under `working/` and `tmp_pdf/`.

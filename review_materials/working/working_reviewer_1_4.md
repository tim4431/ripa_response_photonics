# Working response material: Reviewers 1 and 4

**Internal draft, 26 October 2026.** No manuscript edits, repository repairs, or new measurements have been made. Text below is newly drafted unless marked **ADAPTED**. Future-tense proposals must be replaced with accurate completed-change descriptions and final locations before submission. Source line numbers refer to the local LaTeX files, not a compiled manuscript.

## Do these referees need replies?

**Reviewer 1:** yes, a short acknowledgment; the report explicitly says there are no further questions. No new scientific work is requested by this report.

**Reviewer 4:** yes. The recommendation is “Accept without reservation,” but the editor requests a point-by-point response to the referees. Answer the five optional revisions and the separately reported code-reproducibility defect. The optional status permits reasoned alternatives, but the positive recommendation is not a reason to ignore these points.

## Reviewer 1: acknowledgment

We thank the referee for reviewing the revised manuscript and our previous response, and for their supportive assessment. We are pleased that the revisions have addressed their questions, and we appreciate their comments on the relevance of this work to optical engineering for neutral-atom quantum computing.

## Reviewer 4: introductory acknowledgment

We thank the referee for their detailed assessment of the optical architecture, experimental characterization, and potential applications, and for recommending the manuscript for publication. We also appreciate the suggestions for making the performance tradeoffs and scaling assumptions easier to assess, and for identifying a problem in the demonstration-code package. We address these points below.

## R4.1: explicit revision log

**Comment:** “I found it very hard to follow the changes made by just reading the answers to the reviewers, it would be nice to have an explicit revision log enumerating all manuscript changes (section-by-section)”

**Draft response:** We agree that a section-by-section revision log will help readers distinguish the changes made following the original Nature review from those proposed in the present round. We propose to include a consolidated log with the affected section or figure, a brief description of the change, the motivating referee comment, and the final manuscript page and line numbers. The log will identify the earlier revisions to the principle of operation, crosstalk analysis, power and scaling analysis, and neutral-atom applications, followed by the additional clarifications on response speed, spatial resolution, phase control, efficiency, and reproducibility requested in this round.

**Pending author action:** Populate the log from the actual differences between submitted versions. Current local files show earlier revision markup but do not prove which exact PDF the new referees saw. Do not present the proposed changes below as already implemented. The editor also asks for a separate account of format changes.

## R4.2: prominence of 3.7% efficiency and scaling pathway

**Comment:** “Acknowledge the 3.7% system efficiency limitation more prominently in the main text while clearly stating the scaling pathway”

**Draft response:** We agree that the measured throughput should be stated prominently alongside the response speed and spatial performance. The measured efficiency is 3.7(1)% over the optical chain tabulated in Methods: the first RIPA, relay, second RIPA, and LCoS-SLM/imaging optics. We propose to add this value to the main-text discussion and explicitly identify the corresponding measurement boundary. Improvements require reducing internal round-trip losses and losses in the locking path, together with an appropriate choice of out-coupling. The efficiency and linewidth must be optimized together. We will also clarify that the greater-than-80% efficiency discussed in the scaling analysis describes a modeled single RIPA stage under low-loss assumptions, rather than a demonstrated end-to-end system efficiency.

**Suggested main-text addition, not applied:** “The present optical system has a measured throughput of 3.7(1)% from the input of the first RIPA through the relay, second RIPA, and phase-correction/imaging optics (Methods, ‘Power efficiency and loss budget’). This throughput excludes the upstream EOM and spectral-filter chain. Reducing internal and locking-path losses would improve efficiency, subject to the tradeoff between out-coupling and spectral linewidth. The high-efficiency scaling results are projections for individual RIPA stages.”

**Provenance:** `vipa_paper/main.tex:854-887` (loss budget); `main.tex:906-917` (single-stage efficiency/linewidth projection). The upstream exclusion follows the factors in the reported budget; authors should confirm that the experimental power-meter reference planes match this interpretation before submission.

## R4.3: carrier leakage and implications for gate fidelity

**Comment:** “Discuss the carrier leakage–limited crosstalk floor (suppression factor ~50) and its implications for quantum gate fidelity”

**Draft response, first paragraph ADAPTED from the prior Nature response:** Optical crosstalk is an important figure of merit because it quantifies the unwanted optical exposure experienced by non-targeted (spectator) qubits, which directly contributes to both idling errors and atom heating in neutral-atom processors. Residual light during local addressing can drive unintended spectator-qubit rotations, induce AC Stark shifts, and cause atom loss. The Supplementary Information section “Optical crosstalk” discusses these effects and presents Monte Carlo calculations of transport-induced heating.

**Draft response, NEW clarification:** We propose to make the carrier-leakage limitation explicit in the main text and distinguish it from the diffraction tails. The approximately 50-fold carrier suppression is the filter estimate in the RF-calibration discussion. In the directional crosstalk data, carrier leakage limits the large-distance diagonal measurement at approximately $10^{-3}$. The $2.8\times10^{-3}$ value in Fig. 3e is instead the measured azimuthally averaged crosstalk at $d/w_0'=6.1$; it should not be identified as a universal carrier-limited floor. Improving carrier rejection would lower the technical background, while the power-law diffraction tails remain part of the RIPA point-spread function. Quantifying the resulting gate infidelity requires the specific addressing scheme, detuning, pulse area, and spectator geometry. Our optical measurements do not by themselves establish a universal gate-error number, and atom-gate fidelity has not been measured in this work.

**Suggested main-text addition, not applied:** “In addition to the diffraction tails, imperfect rejection of the optical carrier produces a technical background: the large-distance diagonal crosstalk reaches a floor of approximately $10^{-3}$ in the present implementation (Supplementary Information, ‘Optical crosstalk’). Its effect on a spectator qubit depends on the addressing transition and pulse sequence; stronger spectral filtering would reduce this contribution.”

**Provenance:** Prior response `RIPA_revised_060423.tex:277-295`; current `supplement.tex:196,203-225`; `main.tex:343-346`. Reuse figure `vipa_paper/figs_supplement/figs4.pdf` for directional crosstalk, and `figs_supplement/crosstalk_demo_2.pdf` for applications and simulation. The referee's summary conflates the radial minimum with the diagonal floor; the response should clarify gently.

## R4.4: feasibility and timeline for scaling components

**Comment:** “The readership will find a clarification of the timeline and feasibility for key components of the 80×80 scaling pathway (micro-mirror arrays, nano-textured optics) very useful.”

**Draft response, ADAPTED opening:** We believe that scaling the phased-array size to $80\times80$ is feasible with customized optics and co-designed aspheric lenses. We have a concrete optical-design proposal to reduce the impact of loss and lens aberration; the Supplementary Information section “Scaling RIPA to $80\times80$” presents the design and ray-tracing results.

**Draft response, NEW status clarification:** We agree that the design study should be distinguished more clearly from completed hardware. The proposed changes include a retro-reflecting relay geometry, an HR-coated micromirror array, reduced locking-path extraction loss through an auxiliary standing-wave cavity, and improved surface treatments. The modeled performance depends on achieving the specified round-trip loss and wavefront quality after these elements are integrated. The compact lens-free layout is also a proposal. We propose to replace the unqualified “near term” language with a statement of the components and validation milestones required: component fabrication and coating characterization, single-stage loss and wavefront measurements, and validation of the assembled two-stage device. The available results do not establish a completion date.

**Suggested main-text replacement, not applied:** “An $80\times80$ design is supported by the optical-design analysis in the Supplementary Information. Realizing its predicted performance requires custom micromirror arrays and low-loss optics, followed by experimental validation of round-trip loss, wavefront quality, and stability. The proposed compact layout and its projected performance have not yet been demonstrated.”

**Pending author action:** Add confirmed fabrication/procurement status and a timeline only if the team can substantiate them. Do not invent vendor readiness, an order placement, manufacturing yield, environmental robustness, or a completion date.

**Provenance:** Prior response `RIPA_revised_060423.tex:492-509`; `main.tex:896-902`; `supplement.tex:381-421`.

## R4.5: comparison table

**Comment:** “Please Consider adding a brief comparison table in the main text summarizing RIPA-SLM vs. AODs vs. LCoS-SLMs vs. DMDs across key metrics (speed, pixel count, efficiency, crosstalk). As an extensive SLM user for biology and quantum optics, that will be extremely useful.”

**Draft response:** We agree that a comparison across several metrics is more informative than response speed alone. We propose a table comparing demonstrated response time or modulation bandwidth, independently addressable spatial modes, amplitude and phase control, optical efficiency with an explicit measurement boundary, and crosstalk under a stated definition and geometry. For RIPA-SLM, the table will separate the present prototype from the $80\times80$ projection. For the other technologies, it will identify the specific cited devices and operating modes, since nominal physical pixel count, independently addressable focused spots, and holographic diffraction efficiency are different quantities. The table will also state that distinct RIPA output sites carry different optical frequencies, which affects applications requiring a common-frequency wavefront.

**Pending author action:** Use the comparison drafted in the Reviewer 3 response; add measured data for named comparison devices only where supported by primary sources. Do not fill a numerical table with unspecified “typical” values or compare raw panel transmission with end-to-end holographic efficiency.

## R4.6: code availability and missing demonstration file

**Comment:** The editor's letter reports missing files. The attached report identifies `random_routing_tones_demo.py` and states that some GIFs could nevertheless be regenerated.

**Draft response:** We thank the referee for testing the code and identifying this problem. The demonstration runner currently refers to `example/random_routing_tones_demo.py`, but that file is absent from the repository snapshot we checked. This is a packaging inconsistency and should be corrected in the shared code. We propose to restore the missing example, or remove the obsolete runner entry and update the associated documentation if the example has been retired, then test the documented demonstration commands from a clean checkout. The final code-availability statement should identify the tested release or commit, its dependencies, and the mapping between the reproducible examples and the corresponding manuscript figures.

**Internal verification, completed read-only on 26 October 2026:** The connected GitHub tool returned the complete recursive tree of `tim4431/aod_vs_ripa`, default branch `master`, at commit `d8d004c63e9a24e1f676e823bb2d4e3b0ec10144` with `truncated=false`. No `random_routing_tones_demo.py` exists in that tree. The fourth entry in `DEMOS` in `script/generate_demo.py` points to precisely that missing path, and `subprocess.run(..., check=True)` would fail when that entry is reached. No code was executed, and no remote or local copy of that repository was modified.

**Evidence:** [Pinned demo runner](https://github.com/tim4431/aod_vs_ripa/blob/d8d004c63e9a24e1f676e823bb2d4e3b0ec10144/script/generate_demo.py), [pinned complete repository tree](https://api.github.com/repos/tim4431/aod_vs_ripa/git/trees/d8d004c63e9a24e1f676e823bb2d4e3b0ec10144?recursive=1), and [repository README](https://github.com/tim4431/aod_vs_ripa/blob/d8d004c63e9a24e1f676e823bb2d4e3b0ec10144/README.md). This repository is cited in `vipa_paper/supplement.tex:426` through `Tim_aod_vs_ripa`, whose URL is in `vipa_paper/references.bib:1020`. `main.tex:442-443` lists other simulation code through citations and otherwise says code is available on request; the final statement should explicitly include all repositories needed to reproduce the included simulations.

**Pending author action:** Repair and test the public code package before claiming this issue is resolved. This response-drafting task did not authorize or perform a public code change. Full clean-environment reproducibility remains untested. Replace this paragraph with a completed-action description only after the repair and verification.

## Suggested consolidated revision log: proposals only

| Location | Proposed action | Referee point | Status |
|---|---|---|---|
| Opening/contribution and performance summary | Define the SLM capability and qualify the 10 MHz claim with the measured response and experiment | R3 terminology/speed | Proposed |
| Principle of operation and Fig. 3 | Separate phased-array beamlets, displayed spots, spatial resolution and low-crosstalk site count | R3 resolution | Proposed |
| Dynamic characterization and figure captions | State the acquisition method and distinguish optical response from camera frame rate | R3 speed | Proposed |
| Main-text crosstalk discussion | Report image-SNR analysis when available; distinguish diffraction tails and carrier leakage | R3 SNR; R4.3 | Requires data/analysis |
| Principle of operation/Methods stabilization | Explain static LCoS calibration and active path-length stabilization | R3 LCoS/stability | Proposed |
| Main-text performance summary and Methods loss budget | State 3.7(1)% efficiency and its boundary; distinguish projected single-stage efficiency | R3 efficiency; R4.2 | Proposed |
| Outlook and scaling supplement | Label $80\times80$ and compact design as projections; list component validation milestones | R3 practicality; R4.4 | Proposed |
| Main-text comparison table | Compare speed, addressability, optical frequency/phase, efficiency and crosstalk with named references | R3 comparison; R4.5 | Proposed |
| Phase-control discussion | Explain per-tone phase and limits of common-frequency holography | R3 phase/Benton | Proposed |
| Code Availability and code release | Repair missing demo reference and test clean-checkout examples | R4.6 | Pending code repair/testing |

For submission, add the verified earlier-round changes and replace each proposal with the actual revised location and status.

# Revisions from the annotated response PDF

Applied on 27 October 2026 to the response letter only. Source: `response_draft.pdf-GKq3qGvfaOAA-notes.pdf`, supplied by the author. IDs below use the source PDF page and annotation order. The main manuscript remains unchanged; purple passages in the letter are proposed manuscript revisions.

| Annotation | Guidance | Implementation |
| --- | --- | --- |
| P3.1 | Explain intensity-pattern generation through frequency-resolved phased arrays; include applications and a figure | Rewrote R3.1 and its proposed Introduction passage; added the new conceptual Figure R1. Applications follow the manuscript: atom trapping/addressing and spatially selective biological imaging. |
| P6.1 | Delete the sequential 11×11-grid qualification | Removed from the resolution reply and its proposed manuscript passage. |
| P6.2 | Bold 8×9 | Bolded the prototype array size. |
| P6.3 | Explain how array size determines resolution | Added field-of-view and interference-width scaling, giving approximately Nx×Ny resolvable positions subject to the chosen crosstalk. |
| P6.4 | Delete the demagnification/spot-size paragraph | Removed the full paragraph. |
| P7.1 | Delete the long crosstalk definition and qubit-error motivation | Removed from the opening of R3.4. |
| P7.2 | Focus on imperfect carrier rejection and reuse R4 filtering text | Added the measured diagonal-floor explanation; defined `\paraCarrierMitigation` once and invoked it in R3.4 and R4.4. |
| P8.1 | Delete the detailed 20 ns / 52 MHz beating paragraph | Removed. |
| P8.2 | Delete the introductory detector-averaging qualification | Rephrased directly in terms of time-averaged intensity. |
| P8.3 | Explain that single-tone backgrounds add; cite supplementary beating and multi-FSR mitigation | Rewrote the sum and its interpretation. Single-tone spatial responses predict the time-averaged optical background for specified positions and powers; statistical detector noise remains a separate quantity. |
| P9.1 | Bold the need for constant phase compensation across 3 GHz | Added bold explanation, the calculated 0.006 nm span at 780 nm, and a manufacturer reference for the broad optical operating range. |
| P9.2 | Delete the stabilization-loop sentence here | Removed from R3.5 and its proposed manuscript passage; the separate mechanical-stability answer remains in R3.3. |
| P9.3 | Bold the statement that liquid-crystal switching does not limit the response | Applied. |
| P9.4 | Remove residual path-length noise from the SLM answer | Removed. |
| P9.5 | State 8-bit operation, no observed digitization issue, and the advantage of square phase patches; include the appendix figure | Added the author-reported observation, one constant phase per beamlet, and unchanged Extended Data Fig. 2 as Figure R4. Finite phase-setting precision is distinguished from spatial steps between patches. |
| P11.1 | Delete the 14.3 dB conversion | Removed. |
| P11.2 | Explain prototype priorities and favorable efficiency–linewidth tradeoff; include appendix figure | Added the author-supplied exploration/alignment rationale and the unchanged Extended Data Fig. 5 as Figure R7. Preserved the calculated **single-stage** >80% / <20% result. |
| P11.3 | Discuss efficiency, not power handling | Removed the amplifier/power-handling paragraph from R3.7. |
| P16.1 | Update custom-optics progress and intended later paper | Replaced the generic timeline reply with the author-supplied status: most design finalized; testing of custom optics from PowerPhotonic and Asphera beginning; technical details intended for a subsequent paper. Added proposed manuscript wording. |

## New drafting and reused material

- **New:** intensity-pattern schematic and associated explanation; the explicit array-size/resolution derivation; narrow-band static-phase explanation; prose incorporating the author's prototype priorities, digitization observation, and component-development update.
- **Reused:** original vector Extended Data Figs. 2 and 5, unchanged; carrier-mitigation text shared between reviewers; multi-FSR explanation adapted from the previous Nature response.
- Figure numbers now run R1–R7. The previously removed fast-control/stabilization schematic remains excluded.
- The [Meadowlark E-/S-Series datasheet](https://www.meadowlark.com/wp-content/uploads/2024/02/SLM-19x12-Data-Sheet-1223.pdf) documents 8-bit E-Series control and broad optical ranges. It is not evidence of constant phase across hundreds of nanometres; the response's same-mask argument concerns only the approximately 0.006 nm RIPA span.
- Numerical image SNR and the efficiency reference-plane/uncertainty check remain open. No new experimental data were generated.

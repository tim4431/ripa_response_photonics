# Detailed drafting annotations

Moved out of the typeset letter; retained as comments in the TeX. The point numbers below are internal navigation labels, not printed section headings.

## Reviewer 1

**Drafting note — NEW:** A short acknowledgment is sufficient; this report raises no new question. The complete report is preserved in the structured editor letter.

## 3.1

**Drafting note — ADAPTED + NEW:** The first paragraph closely follows the previous response to Reviewer 1, point 8 (old response lines 403–406). Table R1 is newly assembled from the supplied comparison slide, the manuscript and primary device references; see [comparison sources](comparison_sources.md). The phase distinction is developed in response 3.8.

## 3.2

**Drafting note — NEW, based on existing measurements:** This is a new answer to a question not directly addressed in the previous response. Sources: main manuscript lines 354–379 and 677–696. No new 10 MHz full-pattern measurement has been supplied. If retaining the title's full-frame interpretation, add a repeated 100 ns pattern-update experiment with a stated site count, settling criterion, and off-site leakage. Otherwise, a more directly evidenced title is **“A nanosecond-response frequency-encoded spatial light modulator.”** This is a suggestion, not an implemented title change.

## 3.3

**Drafting note — ADAPTED + NEW:** The spot-size paragraph reuses old response line 515; the scaling paragraph reuses lines 495–499; the mechanical-stability paragraph reuses lines 550–552. Definitions of pixel count and bandwidth allocation are new. The stability tolerance is a new scaling argument derived from the phase-step relation, not a measured residual. The supplied files contain no quantitative residual-lock noise spectrum from which to infer a maximum array size.

## 3.4

**Drafting note — ADAPTED + NEW; NUMERICAL ANSWER PENDING:** The first two paragraphs substantially reuse old response lines 270–279 and existing crosstalk results. The SNR distinction and scaling model are newly drafted. Raw camera frames, dark frames and repeated detector traces were not supplied. Do not insert a numerical SNR inferred from the rendered images, $1/c$, the 2.6% spatial uniformity, or the 0.68% pulse-plateau variation.

## 3.4

**Required completion before submission:** For Fig. 3b, report the background-subtracted spot signal and repeated-frame noise with a fixed spot ROI, off-spot ROI, camera exposure, gain, averaging, and saturation check. For Fig. 4b, use the corresponding on-site temporal bins and off-state baseline from repeated scans, specifying detector bandwidth and averaging. One explicit definition is $\mathrm{SNR}_j=(\langle S_{\mathrm{on},j}\rangle-\langle S_{\mathrm{off},j}\rangle)/\sigma(S_{\mathrm{on},j}-S_{\mathrm{off},j})$ for repeated paired measurements. Report the mean off-site illumination separately as signal-to-background or crosstalk. State whether the result describes individual acquisitions or an averaged estimate. Add measurements versus active-site count at fixed total useful power and fixed geometry, or explicitly retain the scaling discussion as a model.

## 3.5

**Drafting note — NEW synthesis of existing explanation:** The static-mask sentences closely follow main manuscript lines 622–625; the separate lock is described at lines 615–618 and in the old mechanical-stability response. This direct answer is newly drafted. The explanatory schematic was removed at the author's request. No correction-recalibration interval or feedback bandwidth is claimed.

## 3.6

**Drafting note — ADAPTED + NEW:** Reuses old response lines 151–172, 452–453, and 487. The footprint boundary and robustness qualification are new. The earlier response calls $c/(NL_{\mathrm{rt}})$ a “rise-time”; it is a frequency and is corrected here to bandwidth. The lens-free design and the separate 6.8 GHz / 1 MHz scaling target must not be merged without checking their frequency maps.

## 3.7

**Drafting note — NEW + ADAPTED:** The full efficiency answer is newly synthesized from main manuscript lines 851–917; the amplifier paragraph reuses old response lines 452–453. The 14.3 dB value is calculated from the reported 3.7%. The quoted uncertainties above are transcribed from the existing table and need the reconciliation below.

## 3.7

**Author check required:** The tabulated product starts at the first RIPA; it does not explicitly budget the EOM, carrier/sideband selection, amplifier, or application-objective losses. Confirm the input and output power reference planes, whether the useful first-Brillouin-zone fraction is included, and the uncertainty calculation. Report laser-to-useful-pattern efficiency separately if “overall system efficiency” is intended to include the complete instrument.

## 3.8

**Drafting note — NEW + ADAPTED:** The direct phase/holography answer is newly drafted from the RF waveform and the frequency-resolved field model; the multi-FSR passage adapts old response lines 336–344. The intended Benton work is unconfirmed: electronic holography (1989), rainbow holography, and reflection/alcove stereograms (1986–1988) are distinct possible interpretations. The reply retains the 1989 comparison conditionally; see the author notes for sources. An output-phase/heterodyne characterization would be needed to substantiate a quantitative phase-control performance claim.

## 4.1

**Drafting note — NEW; CODE FIX PENDING:** A read-only repository inspection verified the missing-file reference; no external repository was modified and no clean-install execution is claimed. The precise repository, commit, file, and evidence are recorded in the author notes. Replace the proposed-action wording with the actual fix and validation only after completion.

## 4.2

**Drafting note — NEW:** The accompanying plan is a proposed-change log, not a record of completed manuscript edits.

## 4.3

**Drafting note — NEW synthesis:** Uses the same proposed addition as response 3.7; no additional measurement is implied.

## 4.4

**Drafting note — NEW, following the author's guidance:** The reply focuses on avoiding the fixed carrier spot and its tails, together with stronger filtering. The supplied [O/E Land OEFBG-UNL-100 datasheet](https://www.o-eland.com/FiberGratingProducts/OEFBG-UNL-100%20Ultra%20Narrow%20Linewidth%20Passband%20FBG%20Filter.pdf), September 2025, specifies >30 dB isolation and shows a spectrum near 1531.6 nm. The draft cites this as a commercial filtering example; applying it requires matching the wavelength and multi-tone passband. Reduced gate error remains an anticipated benefit. The proposed addition follows the main-text Fig. 3e discussion. The approximately 50 suppression factor and approximately $10^{-3}$ diagonal floor refer to the current prototype (supplement lines 196, 205, 218).

## 4.5

**Drafting note — NEW, with scaling language adapted from the old response:** No vendor commitments, fabrication results, or development dates were supplied. The author notes identify the bandwidth inconsistency in the lens-free variant that should be resolved before finalizing this answer.

## 4.6

**Drafting note — NEW:** Table R1 follows the author's comparison slide, with quantitative examples checked against primary papers and manufacturer specifications. Detailed provenance and metric definitions are in [comparison sources](comparison_sources.md). The main manuscript has not been edited.

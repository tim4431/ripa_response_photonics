# Response to the referees: Nature Photonics

**Manuscript NPHOT-2026-07-01753**  
**A 10 Megahertz Spatial Light Modulator**  
**Internal working draft | 26 October 2026**

This draft follows the wording and structure of the previous Nature response. In the PDF, reviewer comments appear in black, responses in blue, proposed manuscript additions in purple, and internal drafting notes in gray. Drafting notes identify reused material and newly written material. Proposed manuscript additions have **not** been applied. The numerical image-SNR answer and several author checks remain open; this document is not yet ready for submission.

## Cover note to the editor

Dear Dr. Vasylchenkova,

Thank you for the opportunity to submit a revised draft of our manuscript, “A 10 Megahertz Spatial Light Modulator,” for publication in Nature Photonics. We appreciate the effort that you and the reviewers dedicated to providing feedback on our manuscript and are grateful for the careful reading and valuable suggestions.

Please find below our point-by-point responses to the reviewers' individual comments. The principal issues concern the definition of the modulation speed and spatial resolution, the distinction between measured and projected performance, and the practical capabilities of frequency-encoded spatial light modulation. We also address the code-availability issue and the suggestions made by Reviewer 4.

**Internal note — finalize after revision:** Replace this note with a concise list of completed changes. Supply the text, Methods and legend word counts; reference count; figure and table counts and estimated final sizes; and a list of format changes, as requested by the editor. All correspondence should include NPHOT-2026-07-01753. Do not state that manuscript or code changes have been made until they are complete.

Sincerely,  
Xin Wei and Jonathan Simon, on behalf of the authors

## Reviewer 1

**Reviewer:** “I have no further questions and encourage the editors to consider this manuscript as suitable for Nature Photonics.”

We thank the referee for the careful reading of our revised manuscript and previous response, and for the positive assessment of the changes. We are particularly grateful for the referee's perspective on the impact of this work on optical engineering for neutral-atom quantum computers.

**Drafting note — NEW:** A short acknowledgment is sufficient; this report raises no new question. The complete report is preserved in the structured editor letter.

## Reviewer 3

We thank the referee for the interest in our work and for the questions about the capabilities and practical limitations of the RIPA-SLM. We agree that a useful comparison of spatial light modulators should address spatial resolution, optical efficiency, crosstalk, phase control, and implementation complexity, together with modulation speed. Below, we address these points individually and propose clarifications to make the measured performance and the scope of the device more explicit.

### 3.1. Meaning of spatial light modulation and comparison with other devices

**Reviewer:** “This is an interesting paper, based on a complex system that modulates light both spatially and temporally. There is perhaps from confusion in the title with the term 'spatial light modulator', which implies a 2D image, but is also a term used to describe a much wider system of spatial light modulation. The system the propose does indeed modulate the light, but only in a very limited way.”

We thank the referee for pointing out this ambiguity in our terminology. We use **LCoS-SLM** when specifically referring to liquid-crystal-on-silicon spatial light modulators, and reserve **SLM** for the broader class of devices that modulate the spatial profile of an optical field, including liquid-crystal arrays, mirror arrays, acousto-optic deflectors, and our RIPA-SLM system.

The RIPA-SLM generates a two-dimensional distribution of optical spots by encoding the desired pattern into optical frequency tones. Each tone is mapped to a particular position, and the tones can be modulated independently. Fig. 3c demonstrates an eleven-spot “S” pattern, while Fig. 4 demonstrates independent pulsing, motion, splitting, and recombination. The resulting patterns need not be the outer product of two one-dimensional patterns, as in a conventional crossed-AOD arrangement. This independent, rapidly reconfigurable control is the capability that motivates the comparison.

We agree that these devices offer different combinations of capabilities. In particular, a RIPA addressing site carries a different optical frequency from neighboring sites, whereas a conventional LCoS phase hologram controls the spatial phase of a common optical carrier. The present RIPA prototype also has a much smaller spatial capacity and lower throughput than would be suggested by comparing only its switching speed with that of a high-pixel-count display. We therefore propose to make these distinctions explicit and to include a comparison organized by the optical task, as outlined in Table R1 below.

**Drafting note — ADAPTED + NEW:** The first paragraph closely follows the previous response to Reviewer 1, point 8 (old response lines 403–406). The device-specific comparison and Table R1 are newly drafted from the manuscript. The phase distinction is developed in response 3.8.

**Proposed main-text addition — Introduction, after the comparison of existing modulators:**

> Here, spatial light modulation denotes programmable control of a two-dimensional distribution of optical spots. In the RIPA-SLM, each addressed position is associated with an optical frequency, enabling independent temporal control of non-outer-product patterns. The relevant tradeoffs include the number of resolvable sites, per-site bandwidth, optical throughput, crosstalk, and the frequency and phase relationship between sites.

**Table R1. Proposed comparison by capability.** This is a qualitative comparison with the configurations discussed in the manuscript. Device-specific numerical benchmarks should be added with matched definitions and references before submission; hardware pixel count, resolvable optical sites, and simultaneously illuminated spots are different quantities.

| Metric | Present RIPA-SLM | Crossed AODs | LCoS-SLM | DMD |
| --- | --- | --- | --- | --- |
| Spatial control | Independent frequency-addressed spots; eleven-spot example | Outer-product pattern in conventional multitone operation | 2D pixel array; holographic or imaged output | 2D mirror array; imaged or diffracted output |
| Speed evidence | 44(1) ns edge; 200 ns addressing sequence | Acoustic transit and aperture dependent | Liquid-crystal response dependent | Mirror switching and bit depth dependent |
| Spatial capacity | $8\times9$ beamlets; site count depends on crosstalk | Time-bandwidth product and geometry dependent | Hardware pixels differ from resolved optical sites | Hardware mirrors differ from resolved optical sites |
| Efficiency | 3.7(1)% for the reported optical chain | Diffraction and stage dependent | Modulation mode and diffraction order dependent | Fill factor, diffraction order and layout dependent |
| Crosstalk | Spatial tails and carrier leakage | Aperture, sidelobes and tones | Diffraction and calibration | Diffraction and pattern encoding |
| Phase / frequency | RF tone phase; different carrier at each site | Frequency shifts accompany deflection | Direct phase modulation of a common carrier | Binary mirrors; phase encoding through diffraction is possible |

### 3.2. What the speed measurement demonstrates

**Reviewer:** “The key claim is the speed of modulation, however the results in the paper do not demonstate an overall frame rate of 10MHz as clearly as would be liked for a given application. To compare this system to SLMs such as the DMD and LCoS devices is not strictly accurate. Speed is one aspect of their performance, but there are many other aspects of performance that are overlooked.”

We thank the referee for pointing out that the relation between the measured temporal response and the quoted frame rate needs to be made clearer. In Fig. 4c, we drive the EOM with a $1~\mu\mathrm{s}$ pulse and measure the 10%–90% rise and fall times to be 44(1) ns. Separately, Fig. 4b demonstrates random-access addressing across four sites with a 200 ns switching interval, and Figs. 4d–e demonstrate independent spot motion, splitting, and recombination. These are measurements of site-resolved optical dynamics.

The spatiotemporal images are reconstructed by translating a pinhole photodetector across the image plane and repeating the programmed waveform at each position. They therefore characterize repeatable optical dynamics, rather than recording a complete two-dimensional movie in a single shot. The measured response includes the RF system, tapered amplifier, optical propagation through the RIPAs, and the 50 MHz photodetector response.

The frequency-bin architecture permits parallel modulation of the addressed sites, with the usable bandwidth set by spectral resolution and channel separation. For the present geometry, the nominal spectral-resolution scale is $f_{\mathrm{res}}=c/(N_xL_{\mathrm{rt,2}})=16~\mathrm{MHz}$. A rise time alone does not specify the settling accuracy and crosstalk of a sequence of arbitrary full-field patterns. We therefore propose to distinguish the measured 44(1) ns response, the demonstrated 200 ns addressing sequence, and the bandwidth supported by the frequency-bin architecture wherever the manuscript refers to “frame rate.”

**Drafting note — NEW, based on existing measurements:** This is a new answer to a question not directly addressed in the previous response. Sources: main manuscript lines 354–379 and 677–696. No new 10 MHz full-pattern measurement has been supplied. If retaining the title's full-frame interpretation, add a repeated 100 ns pattern-update experiment with a stated site count, settling criterion, and off-site leakage. Otherwise, a more directly evidenced title is **“A nanosecond-response frequency-encoded spatial light modulator.”** This is a suggestion, not an implemented title change.

**Proposed main-text replacement — Abstract and Dynamic Operation:**

> We demonstrate site-resolved optical pulsing with a 44(1) ns 10%–90% rise time, together with independent addressing on a 200 ns timescale and continuous motion, splitting, and recombination of optical spots. These measurements characterize the local temporal response and programmable multi-site dynamics; the bandwidth available to each frequency-addressed site is set by the RIPA spectral resolution and the separation of neighboring frequency channels.

![Existing dynamic-operation measurements](../ripa_response_Nature_photonics/figs/existing_dynamic_operation.png)

**Figure R1. Existing measurements of the temporal response and independently controlled spots.** Reproduced without data changes from manuscript Fig. 4. **a,** Frequency-bin encoding of static, modulated, and swept tones. **b,** Four-site random-access addressing with 200 ns switching. **c,** Response to a $1~\mu\mathrm{s}$ pulse, with 44(1) ns 10%–90% edges. **d–e,** Independent motion and splitting/recombination. The time-dependent images use repeated scanning-photodetector acquisition. This figure is reused evidence, not a new full-frame-rate measurement.

### 3.3. Spatial resolution, pixel count, and instability

**Reviewer:** “An important parameter of an SLM is its spatial resolution. This does not appear to be mentioned clearly in the paper, with the experiments showing images with quite limited numbers of pixels. What would the limit be? How does the instability in the complex combination of temporal and frequency modulation that are used in the RIPA system limit the overall 2D array of pixels possible”

We thank the referee for raising this important point. The present device generates an $8\times9$ phased array of interfering beamlets. These beamlets form the aperture from which the final image is produced; they should be distinguished from the spots in that image. We demonstrate eleven simultaneously illuminated spots in Fig. 3c. The $11\times11$ grid used for the uniformity measurement in Figs. 3f–h is sampled sequentially with a single tone and is not a demonstration of 121 simultaneously resolved independent spots.

The size of the image-plane features is set by the phased-array aperture and the final imaging system. With the $f=20~\mathrm{cm}$ Fourier lens used here, the first Brillouin zone spans $156~\mu\mathrm{m}$ along each axis and the characteristic $1/e^2$ intensity radius is approximately $14~\mu\mathrm{m}$. If we reduce the focal length of the final lens, or re-image afterwards through a high-NA objective, we can achieve the appropriate demagnification for sub-$\mu\mathrm{m}$ tweezers. In the present work, given the camera resolution of $2.5~\mu\mathrm{m}$, we intentionally used a larger focused waist to enable direct camera-based characterization of the generated tweezer patterns. Demagnification reduces both the spot size and the field of view; it does not increase the number of independent spatial modes.

Regarding the challenges in realizing a larger phased array, we believe that scaling the phased array size to $80\times80$ and beyond is feasible with customized optics and co-designed aspheric lenses. The $80\times80$ array size is a design choice rather than a fundamental limit. The proposed optical design and ray-tracing results are described in the Supplementary Information section “Scaling RIPA to 80 × 80.” This is a scaling proposal, not a demonstrated array. The number of usable addressing sites additionally depends on the required spacing and crosstalk: the projected $10^{-4}$ crosstalk at 13.5 waists does not imply that all 6400 sites fit at that separation within one field of view.

There are two principal constraints on scaling. First, optical loss and aberrations limit the number of beamlets that contribute effectively to interference. Second, the aggregate modulation bandwidth must support the required number of independent frequency channels. For $M$ channels separated by $\Delta\nu$, the required optical span is of order $M\Delta\nu$, with additional margin set by the modulation spectrum and filter response. Increasing spatial capacity at a fixed usable bandwidth therefore requires reducing the per-site bandwidth or changing the modulation architecture. The 1 MHz-per-site target discussed for the proposed $80\times80$ design should be distinguished from the response measured in the current prototype.

Because the system is large, it is, indeed, susceptible to low-frequency mechanical vibration, which alters the round-trip length and thus translates the RIPA-SLM output image. We have mounted a piezo actuator on one of our round-trip steering mirrors to stabilize the round-trip path length. In the current setup, the locking loop feeds back on the interference fringe phase. A separate, static LCoS correction compensates the residual phase errors of the individual beamlets, as explained in response 3.5. A round-trip length fluctuation produces a phase-step error $\delta\varphi=2\pi\delta L_{\mathrm{rt}}/\lambda$, while the interference-feature phase width scales as $1/N$. Maintaining motion well below one resolution element therefore requires $|\delta L_{\mathrm{rt}}|\ll\lambda/N$, up to the chosen resolution criterion: larger apertures tighten the path-length stability tolerance. A quantitative stability-limited maximum pixel count would require the residual noise spectrum and a specified crosstalk criterion.

**Drafting note — ADAPTED + NEW:** The spot-size paragraph reuses old response line 515; the scaling paragraph reuses lines 495–499; the mechanical-stability paragraph reuses lines 550–552. Definitions of pixel count and bandwidth allocation are new. The stability tolerance is a new scaling argument derived from the phase-step relation, not a measured residual. The supplied files contain no quantitative residual-lock noise spectrum from which to infer a maximum array size.

**Proposed main-text addition — following the first description of the 2D array:**

> The prototype contains $8\times9$ interfering beamlets and demonstrates eleven simultaneous image-plane spots. Spatial capacity is determined by the field of view relative to the interference-feature width, together with the separation needed to meet the chosen crosstalk requirement. The $11\times11$ uniformity map samples a single spot sequentially. The $80\times80$ array discussed below is a proposed larger aperture whose usable site count, temporal bandwidth, and optical efficiency depend on the chosen operating conditions.

### 3.4. Image SNR, background, and scaling with the number of spots

**Reviewer:** “What is the real capability of this system as an SLM? What is the SNR od images shown as in Fig 3b and 4b? There seems to be a lot of background noise and how does this scale with the number of pixels produced?”

We thank the referee for pointing out that the background and image quality need a more explicit characterization. In Fig. 3e, we characterize system crosstalk in the image plane where the optical spots are formed, by measuring the weighted optical power located at a transverse distance $d$ from a generated spot. Under the choice of different imaging systems, the transverse distance $d$ simultaneously scales with the spot waist $w_0'$ ($1/e^2$ intensity radius), thus the crosstalk naturally depends on the normalized transverse distance $d/w_0'$.

Optical crosstalk is an important figure of merit because it quantifies the unwanted optical exposure experienced by non-targeted (spectator) qubits, which contributes to both idling errors and atom heating in neutral-atom processors. The measured azimuthally averaged crosstalk reaches $2.8\times10^{-3}$ at $d/w_0'=6.1$. The Supplementary Information also identifies a carrier-leakage contribution that limits the large-distance diagonal measurement near $10^{-3}$. These measurements quantify unwanted spatial illumination. A statistical image SNR additionally requires the detector background and its fluctuations, which are not specified by the crosstalk curve.

The optical background has several contributions. Finite-array diffraction produces deterministic sidelobes. Imperfect rejection of the carrier and unwanted modulation products produces additional illumination. Detector offset and readout fluctuations contribute to the displayed image background. The relative importance of these contributions can differ between the camera image in Fig. 3b and the scanning-photodetector reconstruction in Fig. 4b.

As discussed in our previous response, these beatnotes do exist: when two spots are close together, their optical fields overlap, and we observe beating at the frequency difference between the two optical tones. The existing supplementary replot of Fig. 4b shows a beat period of approximately 20 ns for tones separated by 52 MHz. Thus, some temporal structure is deterministic beating, whose observed amplitude also depends on the 50 MHz detector response. This should be distinguished from random detector noise when analyzing the SNR.

For several simultaneously illuminated spots, and for a detector or physical response that averages the inter-tone beat notes, the unwanted intensity is the sum of the individual spatial responses. Writing $h(\mathbf r;\nu_k)$ for the intensity response per unit power of tone $k$, the background at a target location $\mathbf r_j$ contains

$$
I_{\mathrm{bg},j}=\sum_{k\ne j}P_k h(\mathbf r_j;\nu_k)+I_{\mathrm{leak},j}+I_{\mathrm{det},j}.
$$

Thus, the scaling depends on the arrangement of the illuminated sites, their powers, and the detected bandwidth, as well as on their number. If the total useful optical power is fixed, adding equally bright sites reduces the power available per site. The measured single-spot crosstalk is therefore useful input to a multi-spot calculation, but does not by itself establish a universal SNR-versus-pixel-count law. Where the detector resolves inter-tone beating, the corresponding field cross terms must also be retained.

**Drafting note — ADAPTED + NEW; NUMERICAL ANSWER PENDING:** The first two paragraphs substantially reuse old response lines 270–279 and existing crosstalk results. The SNR distinction and scaling model are newly drafted. Raw camera frames, dark frames and repeated detector traces were not supplied. Do not insert a numerical SNR inferred from the rendered images, $1/c$, the 2.6% spatial uniformity, or the 0.68% pulse-plateau variation.

**Required completion before submission:** For Fig. 3b, report the background-subtracted spot signal and repeated-frame noise with a fixed spot ROI, off-spot ROI, camera exposure, gain, averaging, and saturation check. For Fig. 4b, use the corresponding on-site temporal bins and off-state baseline from repeated scans, specifying detector bandwidth and averaging. One explicit definition is $\mathrm{SNR}_j=(\langle S_{\mathrm{on},j}\rangle-\langle S_{\mathrm{off},j}\rangle)/\sigma(S_{\mathrm{on},j}-S_{\mathrm{off},j})$ for repeated paired measurements. Report the mean off-site illumination separately as signal-to-background or crosstalk. State whether the result describes individual acquisitions or an averaged estimate. Add measurements versus active-site count at fixed total useful power and fixed geometry, or explicitly retain the scaling discussion as a model.

**Proposed main-text addition — Crosstalk paragraph / Fig. 3 caption:**

> We distinguish deterministic optical crosstalk from detector noise. The finite phased array produces sidelobes, while residual carrier transmission adds a separate optical background. Fig. 3e reports Gaussian-weighted off-site optical power, normalized to the addressed spot, rather than a statistical image signal-to-noise ratio. For multiple active sites, the off-site intensity depends on their geometry and relative powers.

![Existing spatial characterization](../ripa_response_Nature_photonics/figs/existing_crosstalk_uniformity.png)

**Figure R2. Existing spatial-pattern and crosstalk measurements.** Reproduced from manuscript Fig. 3. **b,** A single spot. **c,** Eleven simultaneous spots. **e,** Measured and calculated crosstalk, with the larger-array curve representing a projection. **f–h,** Sequential single-tone measurements of intensity and waist uniformity. These maps do not supply the repeated-acquisition statistics needed for an image SNR.

### 3.5. Does the LCoS correction limit the response?

**Reviewer:** “There is mention of using an LCoS SLM to remove phase errors and drift. Is this the limiting factor in the performance and response of the proposed SLM?”

We thank the referee for pointing out that the roles of phase correction and dynamical control were not sufficiently distinguished. The LCoS-SLM applies a **static** phase mask to compensate the residual phase errors across the output beamlets. Once calibrated, this mask works for all operating frequencies and remains fixed during operation of the RIPA-SLM. It is not refreshed to generate each optical addressing pattern.

The rapid modulation is encoded in the RF waveform driving the EOM. Slow path-length drift in the second RIPA is suppressed by a separate feedback loop using the auxiliary laser, an interference signal, and a piezo-translated mirror. Consequently, the liquid-crystal switching time does not set the measured 44 ns optical response. The accuracy of the static correction and the residual path-length noise affect the spatial contrast and pointing stability, and therefore remain relevant to the practical performance of the device.

**Drafting note — NEW synthesis of existing explanation:** The static-mask sentences closely follow main manuscript lines 622–625; the separate lock is described at lines 615–618 and in the old mechanical-stability response. This direct answer and the schematic below are newly drafted. No correction-recalibration interval or feedback bandwidth is claimed.

**Proposed main-text addition — immediately after the first mention of the LCoS-SLM:**

> The LCoS phase mask is held fixed during dynamic operation. Pattern updates are encoded by the EOM, while a separate piezo feedback loop suppresses slow round-trip path-length drift. The liquid-crystal response time therefore does not limit the pattern-update speed.

![New schematic of fast control and calibration](../ripa_response_Nature_photonics/figs/new_control_schematic.png)

**Figure R3. Newly drafted explanatory schematic: dynamic control and static calibration perform different tasks.** The fast RF waveform determines the optical tones sent through the RIPA frequency-to-position mapper. The LCoS mask corrects beamlet phases and is held fixed during operation. An auxiliary optical reference and piezo loop stabilize the long RIPA path. This is a schematic based on the existing Methods, not a new measurement or a replacement for the detailed optical layout. Amplification and filtering are grouped here; see Extended Data Fig. 1 for their experimental arrangement.

### 3.6. Practicality, miniaturization, and robustness

**Reviewer:** “The overall system is physically quite complicated and has a lot of different parts, some of which will also be a physical limit on the perfromance of the SLM as well as its physical size. How pratical would this SLM be as part of a bigger application? Can it be miniatursed and be made robust compared to a slower SLM such as a DMD.”

We thank the referee for raising this question. We were initially also very concerned about the footprint. At fixed per-site modulation bandwidth, $f_{\mathrm{res}}=c/(NL_{\mathrm{rt}})$, the round-trip path length that dominates the optical footprint decreases as $1/N$ as the array size increases. Increasing the pixel count at fixed per-site bandwidth, of course, necessitates increasing the aggregate EOM bandwidth. This scaling provides an opportunity to reduce the optical footprint; it does not remove the bandwidth, loss, and alignment requirements.

We have also proposed a way to further fold the long optical path in a **lens-free** manner, which would shrink the RIPA optical footprint to about **10 cm × 10 cm**, as shown below. The design is described in the Supplementary Information section “Scaling RIPA to 80 × 80.” The $80\times80$ array size is a design choice rather than a fundamental limit. The proposed footprint refers to the RIPA optics and does not include the laser, RF electronics, amplifier, filter, feedback electronics, or downstream application optics.

The RIPA is a dynamic addressing device that can work together with static traps generated by an LCoS-SLM or metasurface. Therefore, it is not required to turn all pixels on simultaneously. Besides generating movable traps, it can provide addressing light for single-qubit rotations over a selected set of qubits, as detailed in Methods, “Building a neutral atom processor around the RIPA-SLM.” In our current setup, we used a tapered amplifier after the EOM; the dynamics data in Fig. 4 were obtained with this amplifier, directly demonstrating its compatibility with the measured fast optical modulation.

We agree that a compact instrument also needs reproducible alignment and stable operation. The current work establishes the laboratory optical performance and a proposed route to miniaturization. A packaged design would still require validation of loss, residual aberration, thermal drift, vibration sensitivity, and alignment reproducibility. We therefore do not claim that the current prototype has demonstrated the environmental robustness of a packaged DMD-based instrument.

**Drafting note — ADAPTED + NEW:** Reuses old response lines 151–172, 452–453, and 487. The footprint boundary and robustness qualification are new. The earlier response calls $c/(NL_{\mathrm{rt}})$ a “rise-time”; it is a frequency and is corrected here to bandwidth. The lens-free design and the separate 6.8 GHz / 1 MHz scaling target must not be merged without checking their frequency maps.

**Proposed main-text addition — Outlook / Footprint scaling:**

> The proposed lens-free geometry reduces the RIPA optical footprint to approximately 10 cm × 10 cm; the modulation, laser, filtering, and control hardware are external to this footprint. This design has not yet been implemented. Its practical realization requires validation of optical loss, aberration correction, and environmental stability.

![Existing scaling design](../ripa_response_Nature_photonics/figs/existing_scaling_design.png)

**Figure R4. Proposed larger-array optical design, reused from the previous response and Supplementary Information.** The labeled changes address optical loss, aberration, and array geometry. This is an optical-design proposal supported by the analyses described in the paper, not a measured $80\times80$ implementation.

![Existing compact lens-free design](../ripa_response_Nature_photonics/figs/existing_lensfree_design.png)

**Figure R5. Proposed compact lens-free geometry, reused from the previous response and Supplementary Information.** The long path is folded in an auxiliary dimension to reduce the footprint of the RIPA optical subsystem. The drawing does not represent a complete packaged instrument. Its total frequency span and per-site bandwidth require the consistency check listed in the author notes.

### 3.7. Optical efficiency and overall loss

**Reviewer:** “How efficient is the SLM? What is the overall loss of the system? Is this tenable for a non-lab based application?”

We thank the referee for pointing out that the optical efficiency should be stated more prominently. The measured efficiency reported in Extended Data Table 1 is **3.7(1)%**, corresponding to approximately **14.3 dB** attenuation. The reported budget comprises the first RIPA, the inter-stage relay, the second RIPA, and the LCoS correction and imaging optics:

$$
\eta=\eta_1\eta_{\mathrm{rel}}\eta_2\eta_{\mathrm{im}}=0.219\times0.706\times0.283\times0.85\simeq0.037.
$$

| Stage | Measured efficiency |
| --- | --- |
| First RIPA | 21.9(2)% |
| Inter-stage relay | 70.6(4)% |
| Second RIPA | 28.3(5)% |
| LCoS correction and imaging | 85(5)% |
| Reported product | 3.7(1)% |

The low efficiency is a practical limitation of the present prototype. The first and second RIPAs use low out-coupling fractions to retain many interfering beamlets. Internal optical losses, the finite number of passes, and the additional locking-path extraction in the second RIPA reduce the collected output power. The existing Methods section “Tradeoff between power efficiency and linewidth” quantifies the tradeoff: increasing out-coupling improves power recovery but reduces the effective interfering aperture and broadens the optical features.

The proposed improvements include reducing internal loss, replacing transmissive microlens arrays with high-reflectivity micromirror arrays, and reducing the loss associated with the present locking geometry. The calculation in Extended Data Fig. 5 treats **a single stage** of the proposed larger device; the quoted efficiency above 80% is therefore not a measured or projected end-to-end efficiency for the complete two-stage instrument. Its overall efficiency must include both stages and the intervening optics.

While the EOM itself has a finite power-handling limit, we can place an optical amplifier afterwards to boost the optical power before sending it into the RIPA-SLM. In our current setup, we indeed used a tapered amplifier, and the dynamics data in Fig. 4 were obtained with the TA. Amplification addresses the available optical power; the transmission efficiency and associated thermal and electrical requirements remain relevant to a non-laboratory implementation. Whether this efficiency is acceptable depends on the application's power requirement and the value of the high-speed independent addressing. We propose to state the measured efficiency and its limitations in the main text, alongside the route to improvement.

**Drafting note — NEW + ADAPTED:** The full efficiency answer is newly synthesized from main manuscript lines 851–917; the amplifier paragraph reuses old response lines 452–453. The 14.3 dB value is calculated from the reported 3.7%. The quoted uncertainties above are transcribed from the existing table and need the reconciliation below.

**Author check required:** The tabulated product starts at the first RIPA; it does not explicitly budget the EOM, carrier/sideband selection, amplifier, or application-objective losses. Confirm the input and output power reference planes, whether the useful first-Brillouin-zone fraction is included, and the uncertainty calculation. Report laser-to-useful-pattern efficiency separately if “overall system efficiency” is intended to include the complete instrument.

**Proposed main-text addition — first device-performance summary:**

> The measured efficiency of the RIPA, relay, phase-correction, and imaging chain is 3.7(1)% (Extended Data Table 1). This low throughput is a limitation of the present prototype. Lower-loss optics and optimized out-coupling offer a route to improvement, subject to the tradeoff between recovered power and interference-feature width; the larger-array efficiency calculation describes one RIPA stage.

### 3.8. Phase modulation and the relation to holography

**Reviewer:** “A significant advantage of SLMs such as LCoS is that they can also modualate the phase of the light. Is this possible? Such devices are ideal for holography, is this system? How would is differ from the hologams from Benton in the 1980s?”

We thank the referee for raising this question. The RF waveform used to drive the EOM contains independently specified amplitudes and phases, $A_k$ and $\phi_k$, for the constituent tones. In the regime where the desired first-order optical sidebands are selected, changing an RF tone's phase changes the phase of the corresponding optical tone. Propagation through the RIPA adds a deterministic frequency-dependent transfer phase. This is the basis for the amplitude- and phase-modulation capability described at the beginning of “Dynamic Operation and Characterization.” The measurements presented here characterize intensity and spot dynamics; a quantitative measurement of independent output-phase control is not included.

The distinction from conventional phase holography is that different addressed spots carry different optical frequencies. Writing the output field as

$$
E(\mathbf r,t)=\sum_k a_k u_k(\mathbf r)e^{i[2\pi\nu_k t+\phi_k]},
$$

the interference terms between different tones oscillate at their difference frequencies. For observation times that average these beat notes, the measured intensity is the sum of the tone intensities. Thus, specifying the individual tone phases does not produce the same stationary interference pattern as applying an arbitrary spatial phase mask to a common monochromatic carrier. This frequency distinction is useful for reducing unwanted low-frequency interference in optical addressing, but limits the direct correspondence with conventional LCoS holography.

The manuscript already discusses the residual beating when spots split or overlap. As described in our previous response, the instrument operating across several multiples of its total free spectral range naturally enables operation with larger frequency differences between overlapping beams, reducing low-frequency beating. This does not convert the device into an arbitrary monochromatic phase screen; it is a means of controlling the frequency relationships relevant to the application.

If the referee is referring to Benton's early electronic holographic displays, a relevant example is Kollin, Benton, and Jepsen's 1989 paper, “Real-Time Display of 3-D Computed Holograms by Scanning the Image of an Acousto-Optic Modulator.” Benton's group's account describes encoding computed holographic fringes with a scanned acousto-optic modulator. Here, the two RIPA stages map optical frequency tones directly to independently controlled image-plane spots. The present work demonstrates fast programmable illumination and addressing rather than a reconstructed three-dimensional holographic image. We propose to clarify this scope and acknowledge the earlier work. The comparison is supported by the [MIT publication record](https://www.media.mit.edu/spi/pubs.html) and the group's [holographic-video architecture description](https://www.media.mit.edu/spi/scrap_holovideo/holovideo.html).

**Drafting note — NEW + ADAPTED:** The direct phase/holography answer is newly drafted from the RF waveform and the frequency-resolved field model; the multi-FSR passage adapts old response lines 336–344. The exact Benton work intended by the referee is unspecified; the 1989 paper is a relevant example. An output-phase/heterodyne characterization would be needed to substantiate a quantitative phase-control performance claim.

**Proposed main-text addition — Principle of Operation or Dynamic Operation:**

> The phase of each optical tone is set by the RF drive together with the optical transfer phase. Because different image-plane sites generally carry different optical frequencies, the RIPA-SLM is not equivalent to a monochromatic phase-only hologram: inter-site interference evolves at the corresponding beat frequencies. The demonstrations here establish intensity control and spot dynamics, while quantitative phase-control fidelity and three-dimensional holographic reconstruction remain to be characterized.

## Reviewer 4

We thank the referee for the detailed evaluation, the positive assessment of the manuscript and previous response, and the useful suggestions. We address the reproducibility issue and each suggested revision below.

### 4.1. Code availability and reproducibility

**Reviewer:** “I found that some files were missing such as ‘random_routing_tones_demo.py’ but I was able to ignore the missing files and generate a few of the GIF that are in the DEMO folder.”

We thank the referee for testing the code and for identifying this issue. The demo-generation script references `example/random_routing_tones_demo.py`, which is absent from the repository version inspected. This is a code-package issue and should be corrected. We propose to supply the missing example or update the demo driver to match the supported examples, document the dependencies and exact execution commands, and verify those commands from a clean checkout. The corrected release and its commit identifier should then be recorded in the Code Availability statement.

**Drafting note — NEW; CODE FIX PENDING:** A read-only repository inspection verified the missing-file reference; no external repository was modified and no clean-install execution is claimed. The precise repository, commit, file, and evidence are recorded in the author notes. Replace the proposed-action wording with the actual fix and validation only after completion.

### 4.2. A section-by-section revision log

**Reviewer:** “I found it very hard to follow the changes made by just reading the answers to the reviewers, it would be nice to have an explicit revision log enumerating all manuscript changes (section-by-section)”

We thank the referee for this suggestion. A section-by-section revision log will make the revisions easier to follow. We propose to include a table listing the affected section or figure, the change, and the reviewer comment it addresses, with page and line references to the final revised manuscript. The proposed changes are assembled in the accompanying revision plan and will be updated to reflect the edits actually made.

**Drafting note — NEW:** The accompanying plan is a proposed-change log, not a record of completed manuscript edits.

### 4.3. State the present efficiency more prominently

**Reviewer:** “Acknowledge the 3.7% system efficiency limitation more prominently in the main text while clearly stating the scaling pathway”

We agree with the referee and propose to state the measured 3.7(1)% efficiency in the main-text performance summary. As detailed in response 3.7, the present loss budget and the out-coupling/linewidth tradeoff provide the basis for discussing improvements. We will also distinguish the single-stage efficiency calculation from the overall efficiency of the two-stage instrument, and define the power reference planes explicitly.

**Drafting note — NEW synthesis:** Uses the same proposed addition as response 3.7; no additional measurement is implied.

### 4.4. Carrier leakage and implications for gate fidelity

**Reviewer:** “Discuss the carrier leakage–limited crosstalk floor (suppression factor ~50) and its implications for quantum gate fidelity”

We thank the referee for pointing this out. The Supplementary Information reports a carrier-suppression factor of approximately 50 and identifies residual carrier leakage as a limitation of the large-distance diagonal crosstalk measurement near $10^{-3}$. The measured azimuthally averaged value of $2.8\times10^{-3}$ at 6.1 waists is a separate quantity, which includes the spatial interference tails. We propose to distinguish these contributions explicitly in the main text and figure caption.

As discussed in our previous response, residual light during local addressing can unintentionally rotate spectator qubits, while during transport it can cause heating and additional AC Stark shifts. The conversion from an optical leakage ratio to a gate error depends on the transition, detuning, pulse duration, and addressing geometry. The present work characterizes optical crosstalk rather than a measured gate infidelity. Improving carrier rejection addresses the leakage contribution; it does not eliminate the sidelobes of the finite phased array.

**Drafting note — ADAPTED + NEW:** The physical consequences reuse old response lines 279–290. The distinction between the radial minimum, diagonal floor and gate error is new and prevents conflating the numbers in the report. The manuscript's “Building a neutral atom processor” discussion can be used to specify an application-dependent error estimate if desired.

### 4.5. Feasibility and timeline of the scaling components

**Reviewer:** “The readership will find a clarification of the timeline and feasibility for key components of the 80×80 scaling pathway (micro-mirror arrays, nano-textured optics) very useful.”

We thank the referee for this suggestion. The $80\times80$ device is a proposed optical design, supported by the calculations and ray-tracing analysis in the Supplementary Information. We propose to distinguish the performance already measured with the prototype from the component specifications required for this design: low round-trip loss, suitable micromirror-array pitch and surface quality, and control of aberrations across the larger aperture. The assembled loss and phase performance must be established experimentally before the scaled device can be regarded as demonstrated.

We do not yet have a verified fabrication and integration timeline for the complete device. We therefore propose to replace “in the near term” with a component-based description of what remains to be fabricated and tested, rather than assigning an unsupported completion date.

**Drafting note — NEW, with scaling language adapted from the old response:** No vendor commitments, fabrication results, or development dates were supplied. The author notes identify the bandwidth inconsistency in the lens-free variant that should be resolved before finalizing this answer.

### 4.6. Comparison table

**Reviewer:** “Please Consider adding a brief comparison table in the main text summarizing RIPA-SLM vs. AODs vs. LCoS-SLMs vs. DMDs across key metrics (speed, pixel count, efficiency, crosstalk).”

We thank the referee for this constructive suggestion. We propose to add a comparison table covering these metrics, together with phase control and the relation between optical frequency and position. Table R1 above gives the proposed structure. For the quantitative version, we will specify representative devices and operating conditions, distinguish hardware pixels from resolved addressing sites, and use the same definitions of temporal response, throughput and crosstalk throughout. This will make the tradeoffs clearer without implying that one device is preferable for every application.

**Drafting note — NEW:** Table R1 is ready for discussion as a qualitative table. Numerical LCoS/DMD/AOD entries require matched device references and should not be populated from generic speed or pixel-count ranges.

## Status of the draft

All Reviewer 3 questions are addressed above, with explicit placeholders where a numerical answer requires additional data. Reviewer 1 has an acknowledgment; Reviewer 4 has replies to the reproducibility issue and all five suggested revisions. Proposed manuscript edits have not been applied. The accompanying author notes identify the provenance of reused passages, newly drafted material, unresolved measurements, and source inconsistencies that should be checked before submission.

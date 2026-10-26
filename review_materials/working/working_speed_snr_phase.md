# Working draft: Reviewer 3, speed, image quality, phase, and terminology

Internal drafting fragment, 26 October 2026. The manuscript has not been edited. Labels below distinguish reused response text from newly drafted interpretation. Source line numbers refer to the supplied TeX files, not typeset manuscript line numbers.

## 1. Terminology, scope, and comparison with conventional SLMs

**Reuse status:** First paragraph closely adapted from the previous Nature response, `RIPA_revised_060423.tex:403–407` (Reviewer 1, item 8). Remaining paragraphs newly drafted from `main.tex:169–178, 214–250, 328–340`.

**Draft response:**

We thank the referee for pointing out this ambiguity in our terminology. We use **LCoS-SLM** when specifically referring to liquid-crystal-on-silicon spatial light modulators, and reserve **SLM** for the broader class of devices that modulate the spatial profile of an optical field, including the RIPA-SLM. We agree that the comparison should identify the capabilities and limitations of each implementation, rather than use switching speed alone as a measure of performance.

The demonstrated RIPA-SLM synthesizes two-dimensional intensity patterns by independently programming the amplitudes of multiple optical frequency tones. Each tone is mapped to a particular image-plane location; several tones therefore generate several spots simultaneously, as illustrated by the 11-spot pattern in Fig. 3c. The experimentally demonstrated dynamic functions are independent amplitude modulation, continuous motion, splitting, and recombination of spots. These functions address the need for rapid, independently controlled optical illumination, including patterns that cannot be expressed as the outer product of two one-dimensional addressing patterns. The present prototype has a much smaller number of spatial degrees of freedom than a conventional high-resolution LCoS-SLM or DMD, and its assignment of different optical frequencies to different positions introduces application-specific constraints.

We therefore propose to add a comparison table that separates switching response, spatial degrees of freedom, optical throughput, measured crosstalk, and optical phase capability. It will distinguish the demonstrated prototype from the proposed scaled device. In particular, the restriction to separable patterns describes conventional crossed-AOD addressing; it should not be read as a claim about every architecture that uses acousto-optic modulation.

**Proposed main-text insertion**, after the frequency-encoding description in Principle of Operation:

> The RIPA-SLM generates a two-dimensional intensity pattern by assigning independently programmed optical tones to different image-plane positions. Its demonstrated role is rapid control of multiple diffraction-limited spots. Its spatial degrees of freedom, optical efficiency, and frequency-dependent output differ from those of a high-resolution DMD or LCoS-SLM; these quantities are compared separately in Table [new].

**Author action:** Populate conventional-device table entries from specific cited configurations; a device's physical mirror/liquid-crystal pixel count is not automatically the number of independently addressable diffraction-limited output spots. Avoid a table that compares those different quantities without explicit definitions. No numerical competitor table has been invented here.

## 2. Meaning and evidence for the 10 MHz claim

**Reuse status:** Newly drafted; this precise criticism was not answered in the previous response. The experimental description comes from `main.tex:316–321, 353–378, 677–694`. Reuse Fig. 4 and Extended Data Fig. 3; no new measurement is available in the supplied files.

**Draft response:**

We agree that the temporal response measurement and the demonstrated addressing sequences should be stated separately. In Fig. 4c, we apply a 1 μs pulse to one frequency channel and measure symmetric 10–90% intensity rise and fall times of 44(1) ns. This response is measured through the full experimental chain, including the RF electronics, electro-optic modulator, tapered amplifier, optical filter, RIPAs, and photodetector. It is consistent with the propagation delay of the second RIPA and the 50 MHz detector bandwidth. The spectrometer's characteristic frequency resolution is (f_{\mathrm{res}}=c/(N_xL_{\mathrm{rt,2}})=16\,\mathrm{MHz}), which sets the scale of the available per-channel modulation bandwidth.

The application-oriented demonstrations in Fig. 4 establish independent four-site addressing with a 200 ns switching interval, independent motion of two spots over 200 ns, and programmable splitting and recombination. These measurements show that the fast response is usable for spatially selective control. The spatiotemporal images are reconstructed by repeating the programmed sequence while scanning a photodetector; they are not single-shot camera movies. We propose to make this acquisition method explicit in the caption and to identify the 44(1) ns result as a switching-response measurement. A demonstration of arbitrary complete two-dimensional patterns updated every 100 ns is a distinct benchmark, and that dataset is not presented in the current manuscript.

**Proposed main-text replacement**, abstract and Dynamic Operation section:

> We demonstrate site-resolved optical pulsing with a 44(1) ns 10–90% rise time, four-site random-access addressing with a 200 ns switching interval, and independently controlled motion, splitting, and recombination of optical spots.

**Proposed Fig. 4 caption addition:**

> The spatiotemporal distributions are reconstructed from repeated, triggered measurements with a scanning photodetector. The sampling interval, transition rise time, and programmed addressing interval are distinct quantities.

**Author decision / evidence still needed:** Retaining “10 MHz” as a formal frame-rate claim requires defining the frame, settling/contrast criterion, number of independently modulated sites, and demonstrated sequence. Do not calculate (1/(44\,\mathrm{ns})) and present it as an achieved frame rate. Do not automatically convert the rise time to a −3 dB bandwidth using a single-pole formula: the manuscript describes a finite multi-path response, not a measured single-pole transfer function. A 100 ns full-pattern switching measurement with specified spatial contrast would directly close this concern. If no such dataset exists, use switching-time language consistently, and consider a title such as “A frequency-encoded spatial light modulator with nanosecond switching.” This is a suggestion, not a change already made.

**Figure proposal:** Reuse Fig. 4b–d with labels “200 ns programmed addressing,” “44(1) ns 10–90% edge,” and “repeated scanning-PD reconstruction.” A new schematic showing separate RF control, passive optical response, and slow stabilization would clarify operation without implying a new experimental result.

## 3. SNR, visible background, and scaling with the number of illuminated sites

**Reuse status:** First paragraph closely adapted from the previous response `RIPA_revised_060423.tex:268–294`. Numerical characterization from `main.tex:343–350, 666–673`; carrier leakage from `supplement.tex:172–218`; beating discussion adapted from the previous response `RIPA_revised_060423.tex:312–324` and `supplement.tex:313–330`. SNR definitions and scaling discussion are newly drafted.

**Draft response:**

Optical crosstalk is an important figure of merit because it quantifies the unwanted optical exposure experienced by non-targeted sites. In Fig. 3e, we characterize crosstalk in the image plane where the spots are formed, by measuring the weighted optical power located at a transverse distance (d) from a generated spot. Under a change of imaging magnification, the transverse distance (d) scales with the spot waist (w'_0), the (1/e^2) intensity radius; the crosstalk therefore naturally depends on the normalized distance (d/w'_0). The measured azimuthal average reaches (2.8\times10^{-3}) at a separation of 6.1 waists.

The background includes reproducible optical structure. The finite phased array produces sidelobes and anisotropic power-law tails; these are part of the optical point-spread function. In addition, the calibration in Supplementary Information, “Calibration of the RF-EOM-Filter response,” identifies residual carrier transmission with an estimated suppression factor of approximately 50. The supplementary crosstalk analysis shows that carrier leakage sets a floor near (10^{-3}) for the diagonal measurement at large separations. These two observations should not be conflated: the measured minimum of the azimuthally averaged curve is not itself an independently measured universal carrier-leakage floor.

Fig. 4b also contains deterministic beating where the spatial tails of distinct frequency components overlap. As explained in our previous response, these beatnotes do exist. The supplementary replot of Fig. 4b shows a beat period of approximately 20 ns for a two-tone separation of 52 MHz. The detector has a bandwidth of 50 MHz, so its response must be considered when interpreting this modulation. We propose to make clear which visible features are optical sidelobes, residual-carrier background, or inter-tone beating, instead of describing all off-target signal as noise.

An image SNR requires a separate specification of the signal region, background subtraction, detector noise, and repeated-measurement statistics. Neither the peak-intensity uniformity across the field of view nor the spatial crosstalk curve supplies that statistic. **[AUTHOR DATA REQUIRED: report the SNR and signal-to-background ratio of Fig. 3b and Fig. 4b, using the raw camera images and photodetector traces, with the estimator, dark/background procedure, bandwidth or exposure, number of repeats, and uncertainty stated.]**

For the scaling question, the off-target optical intensity depends on both the number and placement of the illuminated spots. In the regime where the detector or target averages over inter-tone beats, the background at a spectator position is a sum of the individual point-spread-function contributions,

\[
 I_{\mathrm{off}}(\mathbf r)\simeq
 \sum_{k\in\mathrm{on}}P_k\,|h(\mathbf r;\nu_k)|^2
 +I_{\mathrm{carrier}}(\mathbf r),
\]

where (P_k) is the input power in tone (k) and (h) is the calibrated field transfer function. Consequently there is no universal SNR-versus-pixel-count law without specifying the pattern, separations, power normalization, and detector statistics. At fixed total useful optical power, dividing the light among more simultaneously illuminated sites also reduces the signal per site. Scaling the phased-array aperture changes the point-spread function and is a separate change from increasing the number of active frequency tones in the existing device. The existing (80\times80) crosstalk curves describe the proposed optical design, not an SNR measurement of a many-pixel image.

**Proposed main-text insertion**, following the Fig. 3e crosstalk result:

> The measured crosstalk describes off-target optical exposure, not temporal detector noise. Its tails arise from the finite phased array; residual carrier transmission additionally limits the diagonal measurement near (10^{-3}) at large separations. For multiple simultaneously illuminated sites, the total off-target intensity depends on the sum of their spatial tails, together with inter-tone beating on timescales resolved by the detector or target.

**Proposed Methods addition / data analysis plan:** Define a reproducible image metric before supplying values. One option is an ROI-integrated signal (S\) after subtraction of a laser-off baseline, an RMS uncertainty (\sigma_S\) from repeated acquisitions at the same settings, and (\mathrm{SNR}=S/\sigma_S\). Report the optical signal-to-background ratio separately using equal-area on-target and off-target ROIs. Preserve reproducible optical background in that second statistic rather than subtracting it as though it were detector dark noise. At different spot counts, specify whether total optical power or power per spot is fixed. Report a 2D spatial map or worst-case directional value in addition to an azimuthal average if the intended application requires a crosstalk bound.

**Figure proposal:** Reuse the single-tone spatial map, the existing anisotropic crosstalk figure (`figs_supplement/figs4.pdf`), and the prior response's `figs/fig4_beatnote.pdf`. A new SNR-vs-number-of-active-sites panel should remain an explicit requested measurement, not be synthesized from the manuscript illustrations. The existing supplementary caption still says (100\times100) at `supplement.tex:216` while the main text uses (80\times80); this must be reconciled before reusing it as the projected (80\times80) result.

## 4. Why the LCoS correction does not set the fast switching rate

**Reuse status:** Paragraph 2 closely adapted from the previous Nature response, `RIPA_revised_060423.tex:548–559`. Paragraph 1 follows current Methods almost verbatim (`main.tex:620–639`). Additional qualification newly drafted.

**Draft response:**

The LCoS-SLM applies a static correction mask to the phased array before the final focusing lens. The phase mask compensates the residual phase errors associated with optical aberrations and surface roughness. Once calibrated, this mask works for all operating frequencies and remains fixed during operation of the RIPA-SLM. The desired time-dependent addressing pattern is encoded by the RF waveform driving the EOM; it does not require an update of the LCoS mask. The liquid-crystal response time therefore does not set the nanosecond optical switching response reported in Fig. 4.

The round-trip path length is stabilized separately. Because the system is large, it is susceptible to low-frequency mechanical vibration, which alters the round-trip length and translates the output image. We have mounted a piezo actuator on one of the round-trip steering mirrors to stabilize this path length. In the current setup, the locking loop feeds back on the interference fringe phase of an auxiliary laser. The first RIPA is passively stabilized; the longer second RIPA uses the active lock. We propose to distinguish these two functions explicitly: static LCoS wavefront correction maintains image quality, while piezo stabilization suppresses drift of the frequency-to-position mapping.

The quality of the static correction and residual path-length noise can still limit spot contrast and position stability. The supplied measurements establish operation with these corrections in place, but they do not quantify a maximum stable array size or a long-term recalibration interval. We therefore separate the demonstrated fast switching response from those stability specifications.

**Proposed main-text insertion**, at first mention of the LCoS in the Cascaded-RIPA section:

> The LCoS mask remains fixed during all fast addressing sequences. The RF waveform drives the time-dependent pattern, while a separate piezo feedback loop stabilizes the long RIPA's round-trip phase. Residual phase error and path-length noise affect image quality and position stability, rather than setting a liquid-crystal-limited refresh rate.

**Author check:** The old response contains a commented-out statement that the phase calibration remains stable for weeks (`RIPA_revised_060423.tex:550`). Do not promote that comment into an experimental claim. No lock bandwidth, residual phase-noise spectrum, position-jitter statistic, or environmental robustness measurement is supplied. A measured drift/jitter trace would strengthen the answer; it cannot be produced from the existing figure PDFs.

## 5. Optical phase control, holography, and Benton's earlier work

**Reuse status:** Newly drafted. The RF waveform, phase variables, and phase-modulation statement are in `main.tex:339, 354, 592`; site-selective Raman-phase control is a proposed application in `main.tex:952–957`, not a measured phase-control demonstration. The earlier response discusses inter-tone beating and phase-dependent polarization synthesis, but does not directly answer the holography comparison.

**Draft response:**

The RF waveform specifies the phase as well as the amplitude of each frequency tone. Within the calibrated sideband-generation regime, the phase of a selected optical sideband follows the corresponding RF phase, together with a fixed optical transfer phase. The passive RIPA optics preserve this phase relation while routing that frequency component to its image-plane position. This is the sense in which the manuscript describes phase modulation of an addressed spot. The present experiments characterize spatial intensity and its dynamics; they do not include an independent interferometric measurement of arbitrary phase patterns or a three-dimensional holographic reconstruction.

The output nevertheless differs from a conventional monochromatic phase mask. In a linear transfer description, the field is

\[
 E(\mathbf r,t)=\sum_k a_k h(\mathbf r;\nu_k)
 e^{i[2\pi\nu_k t+\phi_k]},
\]

so fields assigned to different positions generally have different optical frequencies. Their cross terms oscillate at (\nu_k-\nu_l); over integration times long compared with those beat periods, these cross terms average away. Thus control of the phases (\phi_k) is useful for frequency-resolved coherent operations, but the present frequency-to-position architecture does not implement an arbitrary, stationary, single-frequency phase profile of the kind commonly used for coherent holographic wavefront reconstruction. This distinction also explains why the intensity patterns can be less sensitive to stationary coherent interference between different addressed spots.

We also agree that earlier acousto-optic holographic displays should be acknowledged. One relevant example is Kollin, Benton, and Jepsen's 1989 work, *Real-Time Display of 3-D Computed Holograms by Scanning the Image of an Acousto-Optic Modulator*. Benton's group's own account describes converting a computed three-dimensional scene into holographic fringes and transferring those fringes with a time-multiplexed, scanned acousto-optic modulator. The present experiment instead encodes independently controlled tones in one optical channel and maps those tones to two-dimensional positions using re-imaging, multi-pass interferometers. Its demonstrated output is rapid spatially selective illumination. We do not claim that this experiment realizes the same holographic-display function or establishes priority for high-speed optical modulation in general. [MIT Spatial Imaging Group publication record](https://www.media.mit.edu/spi/pubs.html); [MIT's description of its holographic-video architecture](https://www.media.mit.edu/spi/scrap_holovideo/holovideo.html).

**Proposed main-text insertion**, after the amplitude/phase-modulation sentence in Dynamic Operation:

> Each frequency channel supports RF-programmed optical amplitude and phase. Because distinct addressed positions generally carry different optical frequencies, this capability differs from imposing an arbitrary monochromatic phase mask across a continuous aperture. The measurements here demonstrate intensity-pattern control; coherent holographic reconstruction is outside their scope.

**Optional proposed relation-to-prior-work sentence**, introduction or discussion:

> Earlier acousto-optic holographic displays synthesized and scanned holographic fringe patterns [Kollin, Benton, and Jepsen, 1989]. Here, an electro-optic frequency encoder and a passive re-imaging spectrometer directly control the positions and intensities of multiple illumination spots.

**Author checks / figure proposal:** The reviewer did not identify a specific Benton publication. The 1989 paper is a defensible concrete example, not a verified identification of the intended reference. Citation metadata are supported by the MIT group's primary publication list: authors Joel S. Kollin, Stephen A. Benton, Mary Lou Jepsen; SPIE vol. 1136; 1989; paper 1136-60. The DOI `10.1117/12.961683` was found in bibliographic search results, but the publisher page did not open, so verify the final bibliographic entry before submission. A new conceptual two-panel field diagram can contrast frequency-resolved spot control with same-frequency phase-mask reconstruction; label it “schematic,” and do not present it as a newly measured phase-control or holography result.

## Cross-cutting cautions for the integrated letter

- Treat all proposed revisions as proposed; do not reuse the old letter's “we have revised” language unless the relevant revision is already present in the supplied manuscript and is being described as part of the previous revision.
- The `11×11` grid in `main.tex:653` is a set of sequential characterization locations, not a demonstrated 121-independent-pixel simultaneous image.
- The (2.6\%\) intensity uniformity, (0.68\%\) plateau settling, (2.8\times10^{-3}\) azimuthal crosstalk, and image SNR are different measurements.
- The approximately 50 carrier-suppression factor should be reported as stated, without converting to decibels or equating it to a fractional image background until its normalization is confirmed.
- The supplied data do not establish a quantitative full-frame rate, arbitrary optical phase fidelity, an SNR-vs-active-site-count curve, or environment-qualified stability. The draft can answer the architecture and reuse its existing evidence while clearly retaining these as author tasks.

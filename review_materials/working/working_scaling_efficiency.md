# Working response fragments: resolution, stability, practicality and efficiency

Internal working material for integration into the Nature Photonics response. No manuscript edits have been made. Line numbers below are source-file line numbers, not typeset manuscript line numbers. **REUSED/ADAPTED** identifies substantial reuse of the earlier Nature response; **NEW DRAFT** identifies newly written reasoning or synthesis. Proposed revisions below must remain in future/conditional tense until implemented.

## Reviewer 3: spatial resolution, number of pixels and limits on array size

### Proposed response

**NEW DRAFT — current performance and definitions.** We thank the reviewer for asking us to make the spatial resolution and scaling limits explicit. The demonstrated device contains an $N_x\times N_y=8\times9$ array of mutually coherent beamlets before the Fourier lens. These beamlets interfere to form each addressed spot; they should be distinguished from the independently programmed spots in the output image. Figure 3c demonstrates 11 simultaneously addressed spots, and Fig. 3f–h characterizes the output at 121 positions sampled sequentially on an $11\times11$ grid. The latter is a uniformity measurement, rather than a demonstration of 121 simultaneously resolved pixels. In the camera plane, the first Brillouin zone has an extent $L=f\lambda/p=156~\mu\mathrm{m}$ along each direction, and the characteristic focused $1/e^2$ intensity radius is approximately $14~\mu\mathrm{m}$. The appropriate number of usable image sites depends on the site spacing and permitted crosstalk, rather than on a pixel count alone.

**REUSED/ADAPTED — optical spot size.** If we reduce the focal length of the final lens, or re-image afterwards through a high-NA objective, we can achieve the appropriate demagnification for sub-$\mu$m tweezers. In the present work, given the camera resolution of $2.5~\mu\mathrm{m}$, we intentionally used a larger focused waist to enable direct camera-based characterization of the generated tweezer patterns. [Internal: nearly verbatim from the earlier Nature response, line 515; retain the existing citations `zhang2024scaled`, `huang2023metasurface`, `holman2026trapping` if desired.] **NEW DRAFT:** Demagnification reduces the field of view together with the spot size; it does not increase the number of resolvable spatial modes.

**REUSED/ADAPTED — proposed larger array.** Scaling the phased array size to $80\times80$ and beyond is feasible in the proposed design with customized optics and co-designed aspheric lenses. The $80\times80$ array size is a design choice, rather than a fundamental limit. We have a concrete plan to reduce the impact of optical loss and lens aberration through an optimized optical design. The Supplementary Information, “Scaling RIPA to $80\times80$,” describes the proposed device and provides ray-tracing results. [Internal: adapted from earlier Nature response, lines 495–499. Replace its old statement “we now include” with “the Supplementary Information describes,” because this material already exists.]

**NEW DRAFT — limits and demonstration status.** Two constraints must be satisfied together: enough interfering beamlets are needed to resolve the desired spatial pattern, and enough usable optical/RF bandwidth is needed to address the corresponding frequency channels with the required temporal bandwidth. Round-trip internal losses reduce the effective number of interfering beamlets, while aberrations and phase errors degrade their interference. Increasing the outcoupling improves efficiency but also reduces the effective aperture and broadens the spots, as quantified in Extended Data Fig. 5. The $80\times80$ array is a design projection supported by optical modeling; it has not been experimentally demonstrated here. The separate Methods example specifies a target of $1~\mathrm{MHz}$ per-site bandwidth and $6.8~\mathrm{GHz}$ aggregate bandwidth. It must not be presented as a demonstrated $80\times80$ device operating at the present prototype's nominal $10~\mathrm{MHz}$ rate.

### Proposed manuscript clarification

Add a compact paragraph in “Cascaded-RIPA Modulator Characterization,” immediately after the description of the $8\times9$ beamlet array and before the arbitrary-pattern demonstration:

> “The present phased array contains $8\times9$ beamlets, which together determine the spatial resolution of each addressed output spot. With the $20~\mathrm{cm}$ Fourier lens used for camera characterization, the field spans $156~\mu\mathrm{m}$ per Brillouin zone and the characteristic spot radius is approximately $14~\mu\mathrm{m}$. Figure 3c shows 11 simultaneously addressed spots; the $11\times11$ uniformity maps are measured by sequentially scanning one spot. The number of simultaneously usable sites depends on their spacing and the tolerated crosstalk. Optical demagnification reduces both the spot size and the field of view.”

Move the demonstrated-versus-projected distinction into the Outlook, and describe the $80\times80$ target together with its assumed internal loss and bandwidth. Avoid treating phased-array beamlet count, calibration-grid size, and simultaneous usable image-site count as interchangeable.

### Evidence and reusable figures

- Earlier response `ripa_response_Nature/RIPA_revised_060423.tex`: lines 495–509 (scaling plan and reused scaling figure); 512–525 (spot size and camera choice).
- `vipa_paper/main.tex`: 301–307 (waist, field of view, focal length, FSR); 326–340 (coherent array and 11-spot pattern); 650–668 (sequential calibration, grid spacings, uniformity and crosstalk); 784–800 (beamlet count and resolution model); 897–916 (design bandwidth, loss and linewidth tradeoff).
- `vipa_paper/supplement.tex`: 383–421 (proposed upgrades and two alternative scaling layouts).
- Reuse `vipa_paper/figs_supplement/scaling_up_ripa_demo.pdf` with the caption: **“Proposed optical changes for an $80\times80$ phased array.** The schematic and ray tracing reproduce the existing scaling design; they are design calculations, not measurements of a fabricated $80\times80$ device. The labeled changes comprise a retro-reflecting relay, co-designed aspheric optics, high-reflectivity micromirror arrays, and a locking arrangement that avoids the present lossy locking outcoupler.”

## Reviewer 3: instability and the LCoS calibration device

### Proposed response

**REUSED/ADAPTED.** Because the system is large, it is susceptible to low-frequency mechanical vibration, which alters the round-trip length and thus translates the RIPA-SLM output image. We have mounted a piezo actuator on one of our round-trip steering mirrors to stabilize the round-trip path length. The RIPA is a relatively low-finesse device, with the effective finesse set by the number of round trips. In the current setup, the locking loop feeds back on the interference fringe phase; the proposed scaled design instead uses an auxiliary standing-wave cavity resonance signal. [Internal: reused with light editing from the earlier Nature response, lines 550–559.]

**NEW DRAFT — answer the role of LCoS explicitly.** The LCoS-SLM applies a static phase mask to compensate residual wavefront errors across the beamlet array. The high-speed image is generated by changing the RF tones driving the EOM while holding this mask fixed. Low-frequency path-length drift is suppressed separately by a piezo-based lock using an auxiliary $785~\mathrm{nm}$ beam. The first, shorter RIPA is passively stabilized. Thus, the LCoS refresh rate does not set the demonstrated $44(1)~\mathrm{ns}$ optical switching time. Wavefront calibration and path-length stability remain important for image quality and long-term reproducibility.

**NEW DRAFT — physical scaling argument, not an additional measurement.** The relevant stability condition is that frequency and path-length fluctuations move each spot by much less than its width. For a RIPA with round-trip length $L_{\rm rt}$ and $N$ interfering beamlets, the spectral resolution is of order $c/(N L_{\rm rt})$. A small path-length fluctuation gives a phase-step error $\delta\varphi=2\pi\delta L_{\rm rt}/\lambda$, so maintaining motion well below one resolution element requires approximately $|\delta L_{\rm rt}|\ll\lambda/N$. Increasing $N$ therefore tightens the required phase stability. The manuscript establishes stable operation of the present device, but it does not report a residual phase-noise spectrum or locked image-position Allan deviation from which a numerical stability-limited maximum array size can be inferred.

### Proposed manuscript clarification

Add after the static-mask sentence in “Cascaded-RIPA Modulator Characterization”:

> “This LCoS mask remains fixed during high-speed operation. The RF-driven EOM updates the addressing pattern, while a separate piezo feedback loop suppresses slow round-trip path-length drift.”

In “Stabilization of RIPA,” state the measured lock residual or pointing stability if available, including the observation interval and measurement bandwidth. If no such data exist, describe the demonstrated operation without claiming quantified environmental robustness or a measured stability ceiling on future pixel count.

### Evidence

- Earlier response: 550–559 (mechanical stability); the claim that a calibrated mask remains good for weeks occurs only in a commented-out line 550 and must not be reused as established evidence.
- `vipa_paper/main.tex`: 245 (piezo suppression of path drift), 329 (static LCoS mask), 365–367 (measured switching), 615–639 (auxiliary lock and calibration), 699–725 (lens-guide suppression of slowly varying transverse perturbations).
- The stability-tolerance paragraph is newly derived from the manuscript's phase-step and diffraction formulas, not copied from the earlier response and not an experimental result.

## Reviewer 3: practicality, miniaturization and robustness

### Proposed response

**REUSED/ADAPTED.** When keeping the per-site modulation bandwidth fixed, $c/(N L_{\rm rt})$, the round-trip path length that dominates the footprint decreases as $1/N$ as the array size increases. Increasing the pixel count at fixed per-site bandwidth requires increasing the aggregate EOM bandwidth. We also propose folding the optical path in a lens-free configuration to shrink the RIPA optical assembly to approximately $10~\mathrm{cm}\times10~\mathrm{cm}$, as illustrated in the Supplementary Information. The lens-free design uses micromirror-array guides to fold the long path, reducing reliance on relay lenses. [Internal: adapted from earlier response lines 151–165; the original incorrectly calls $c/(N L_{\rm rt})$ a “rise-time.” It is a frequency; the associated propagation time is $N L_{\rm rt}/c$.]

**NEW DRAFT — integration and qualification.** The present apparatus is a laboratory prototype containing the modulator and RF source, amplifier, spectral filter, cascaded RIPAs, calibration optics, and path-length lock. The quoted $10~\mathrm{cm}\times10~\mathrm{cm}$ is a proposed footprint for the RIPA optical layout, rather than a demonstrated package for this complete system. A compact common optical base, lower-loss micromirror arrays and an optimized stabilization arrangement provide a route toward integration, but vibration tolerance, temperature dependence and recalibration intervals would need to be measured to establish robustness for deployment outside the laboratory. We therefore do not claim the present prototype matches the packaging maturity or environmental robustness of a commercial DMD. Its demonstrated advantage is independent high-speed control of the addressed optical spots.

**REUSED/ADAPTED — practical optical power.** While the EOM itself has a finite power-handling limit, an optical amplifier can be placed afterwards, before sending the light into the RIPA-SLM. In our current setup we used a tapered amplifier, and the dynamics data in Fig. 4 were obtained with that amplifier. [Internal: close reuse of earlier response 452–453.] **NEW DRAFT:** This demonstrates compatibility of the measured switching dynamics with the amplifier; it does not by itself establish high-power lifetime or deployment readiness of the complete system.

### Proposed manuscript clarification and figure

Label the lens-free layout “proposed optical assembly,” retain its design status in the caption, and identify the RF, laser and stabilization hardware that is outside the quoted optical footprint. Replace “in the near term” with the concrete fabrication and validation steps required; the supplied documents do not provide a procurement or fabrication timeline.

Reuse `vipa_paper/figs_supplement/lensfree_demo.pdf` with a carefully qualified caption: **“Proposed folding of the RIPA optical path.** A micromirror-array guide folds the long path in an auxiliary dimension; its output feeds a second RIPA. This is the existing design concept for a roughly $10~\mathrm{cm}\times10~\mathrm{cm}$ RIPA optical assembly. The amplifier, RF electronics, laser, and stabilization hardware are not included in this footprint. Performance and environmental robustness have not yet been measured for this design.” Do not repeat the existing caption's absolute claim of “no aberration”; eliminating relay lenses does not establish zero fabrication or alignment aberrations.

## Reviewer 3: efficiency, total loss and use outside the laboratory

### Proposed response

**NEW DRAFT — assembled from existing manuscript evidence; not previously given as a direct response paragraph.** The measured throughput reported in Extended Data Table 1 is $3.7(1)\%$. The measured stage efficiencies are $21.9(2)\%$ for the first RIPA, $70.6(4)\%$ for the relay, $28.3(5)\%$ for the second RIPA, and $85(5)\%$ for the LCoS plus imaging optics. Their product is approximately $3.7\%$, corresponding to about $14.3~\mathrm{dB}$ loss. This low efficiency is a limitation of the prototype. The table describes the cascade from the first-RIPA input through the imaging optics; it contains no separate term for conversion into the selected EOM sideband or for transmission through the upstream spectral filter. The fraction of the transmitted power collected in the useful output field of view is an additional application-dependent quantity, because the discrete array produces replicated diffraction orders.

**NEW DRAFT — loss mechanism and improvements.** In the present device, the first RIPA has $2.9\%$ useful outcoupling and $2.2\%$ internal loss per round trip. The second RIPA has $6.8\%$ useful outcoupling, $9.7\%$ diversion into the locking path, and $3.3\%$ internal loss per round trip. The scaling design removes the present locking outcoupler and uses high-reflectivity micromirror arrays to reduce internal loss. Increasing useful outcoupling also improves throughput, but broadens the interference spot by reducing the effective number of contributing passes. Extended Data Fig. 5 explicitly quantifies that tradeoff for individual RIPA stages. Its proposed high-efficiency operating points are calculated single-stage efficiencies; they are not measurements of a complete $>80\%$-efficient system.

**REUSED/ADAPTED with a necessary qualification.** RIPA is a dynamic addressing device that can work together with static traps generated by an LCoS-SLM or metasurface, so it need not illuminate every possible site simultaneously. [Internal: close reuse of earlier response line 487.] **NEW DRAFT:** Amplification before the RIPA can provide more optical power, but does not remove the throughput penalty. Whether the present efficiency is acceptable outside the laboratory depends on the required output power, number of simultaneous sites, thermal budget, and available laser power. The current study establishes optical operation; it does not establish a deployment-ready wall-plug efficiency or cost/power budget.

### Proposed manuscript clarification

Add to the main characterization or Outlook paragraph:

> “The prototype's measured throughput from the first-RIPA input through the LCoS and imaging optics is $3.7(1)\%$ (Extended Data Table 1), which is an important practical limitation. Reduced internal loss and removal of the present locking outcoupler are proposed routes to improvement; the single-stage efficiency–linewidth tradeoff is quantified in Extended Data Fig. 5.”

Before adopting this wording, confirm the exact input/output power measurement planes and whether the reported output integrates all diffraction orders. Add separate definitions for EOM/filter conversion efficiency, RIPA throughput, and useful power delivered to the desired field of view. Do not relabel $3.7\%$ as laser-to-useful-image or wall-plug efficiency without this information.

### Figure proposal

A newly drawn loss-budget diagram can show the existing measured values only:

| Reference plane / stage | Fraction of power at first-RIPA input remaining |
| --- | ---: |
| First-RIPA input | 100% |
| After first RIPA | 21.9% |
| After relay | 15.5% |
| After second RIPA | 4.38% |
| After LCoS and imaging optics | 3.72% |

Caption: **“Measured prototype throughput budget.** Stage transmissions are reproduced from Extended Data Table 1. Cumulative values are their products and are normalized to the first-RIPA input. EOM conversion, the upstream filter, and collection into a selected diffraction order are not assigned values here because those efficiencies are not separately supplied. The final value agrees with the reported $3.7(1)\%$ within rounding.” This would be a **new presentation of existing numbers**, not new measured data. The parent should confirm measurement planes before finalizing it.

## Author checks that must remain visible in the draft

1. **Different scaling variants have different bandwidths.** Main-text line 898 gives $6.8~\mathrm{GHz}$ aggregate bandwidth and $1~\mathrm{MHz}$ per-site bandwidth for one proposed $80\times80$ design. The lens-free caption in SI line 413 instead sets $\mathrm{FSR}_2=6.8~\mathrm{GHz}$ and requires $5\mathrm{FSR}_2$ across the full FOV, implying $34~\mathrm{GHz}$ total span. Do not combine these numbers as one design without reconciliation.
2. **Path length is not a physical footprint.** Main-text line 898 calls $L_{\rm rt}\sim3.7~\mathrm m$ a meter-scale footprint, while the current long round trip is $2.31~\mathrm m$. The $1/N$ statement holds at fixed per-site bandwidth; the proposed $1~\mathrm{MHz}$ device and the faster current device are not directly compared under identical conditions.
3. **Power-threshold units need correction.** Earlier response line 479 uses $10~\mathrm{kW/cm}$; main 891 and 893 use $\mathrm{kW\,cm^{-1}}$. A coating intensity threshold requires area units (likely $\mathrm{kW/cm^2}$). The source does not justify silently promoting the $30~\mathrm W$ estimate to a tested rating.
4. **Do not copy the earlier projected $30~\mathrm W\to5~\mathrm W$ claim without defining its assumed loss budget.** At the measured $3.7\%$ throughput, $30~\mathrm W$ would yield only approximately $1.1~\mathrm W$ before any additional selected-order penalty. Earlier response 482–483 therefore presupposes an improved design, rather than the present device.
5. **Clarify single-stage high efficiency.** The $>80\%$ figure belongs to the calculated single-stage tradeoff (main 557 and 913–916). Neither the full two-stage throughput nor useful-image efficiency follows from it alone.
6. **Stability data are missing for a numerical maximum size.** No residual path-phase noise, Allan deviation, environment test, or quantified recalibration interval is supplied. The earlier “stable for at least weeks” sentence at reply line 550 is commented out.
7. **Pixel count needs a criterion.** The $11\times11$ grid is sequentially sampled with spacings $14.2$ and $12.7~\mu\mathrm m$, comparable to a spot radius, and is not proof of 121 simultaneous low-crosstalk image channels. Avoid advertising a single maximum pixel count without specifying spacing and crosstalk.


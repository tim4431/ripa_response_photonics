# Reviewer 4: attached report

Source: [4_reviewer_attachment_1_1792967368_convrt.pdf](../4_reviewer_attachment_1_1792967368_convrt.pdf), four pages. Substantive wording is preserved, including grammatical errors and scientific assessments. Headings, line wraps, and list formatting are normalized. This transcription does not endorse every numerical interpretation in the report; see the response draft for clarifications.

## My Review for “A 10 Megahertz Spatial Light Modulator” for Nature Photonics

### Summary (PDF page 1)

The manuscript “A 10 Megahertz Spatial Light Modulator” introduces the Re-Imaging Phased Array (RIPA), a novel optical architecture that encodes spatial pixel information into optical frequency bins via a broadband electro-optic modulator and decodes them using cascaded high-resolution 2D spectrometers. The device demonstrates a 44 ns rise time exceeding 10 MHz frame rate; this is two to three orders of magnitude faster than any SLMs I’ve ever used or available to scientist. For this reason, this work represents a genuine architectural innovation over conventional device. The use of intra-path microlens arrays and self-imaging relays to suppress diffractive beam expansion, fundamentally changing the device’s scaling law. The simultaneous and independent emergence of frequency-bin SLM approaches from Stanford, MIT (Bytyqi et al.), and Harvard (Deters et al.) strongly validates both the timeliness and significance of this concept for the photonics and quantum computing communities.

The experimental evidence is convincing, with thorough crosstalk characterization, Monte Carlo simulations connecting device performance to neutral-atom quantum computing requirements, and compelling demonstrations of independent 2D beam steering at MHz rates. The primary application impact lies in enabling asymptotically good quantum error-correcting codes (qLDPC) that are fundamentally incompatible with conventional crossed acousto-optic deflectors. This is my opinion is a qualitative rather than merely quantitative advance.

Recommended steps from editor, since the manuscript was already reviewed for Nature:

1. the novelty and significance of the major claims;
2. the strength of experimental evidence and statistical rigor;
3. the adequacy of the author rebuttal to the first round of reviews;
4. code availability and reproducibility; and
5. the potential impact on the photonics and quantum computing communities.

The review draws on the manuscript, supplementary materials, and author response document, supplemented by a modest survey of the relevant literature.

### Assessment of Novelty and Significance (PDF page 2)

- This is a genuinely new class of photonic device; this definitely not an incremental improvement
- Proven two orders of magnitude speed improvement over available SLMs: AODs/DMDs/LCoS-SLMs
- The frequency-encoding paradigm is elegant and opens fundamentally new operational regimes
- Cross-disciplinary impact: quantum computing, microscopy, optogenetics, LiDAR, free-space communication
- The interference-resilient trap patterning (distinct frequency per site, beat notes far above atomic motional response) is a notable advantage over AOD-based systems

### Technical Evaluation (PDF page 2)

#### Strengths

- Rigorous experimental characterization with excellent agreement to simulation
- Uniformity across first Brillouin zone (σ = 2.6% intensity, 3.1%/1.9% waist)
- Honest and thorough crosstalk analysis with power-law scaling (d⁻³ azimuthal average)
- Lensing effect 27× smaller than AODs; this is a quantitatively demonstrated
- Comprehensive 12-section supplementary material covering alignment, calibration, crosstalk, polarization, scaling, and transport
- Active path-length stabilization for the meter-long second RIPA

#### Limitations but not concerning

- System efficiency: Current total efficiency of 3.7% is low, though the pathway to >80% via reduced outcoupling losses is credible
- Array scale: the 80×80 pathway remains theoretical with several untested components (micro-mirror arrays, nano-textured optics)
- No trapped-atom demonstration: The paper characterizes the device optically but does not demonstrate actual atom trapping or manipulation… this has been mentioned by both reviewers but okay for Nat. Phot.
- Crosstalk floor: Measured minimum of 2.8×10⁻³ is limited by carrier leakage (suppression factor ~50); may need improvement for quantum computing fidelity requirements
- Power efficiency budget: Multiple lossy stages compound (1st RIPA 21.9%, relay 70.6%, 2nd RIPA 28.3%)

### Assessment of the Rebuttal and Revised Manuscript (PDF page 3)

1. Reviewers found the original manuscript challenging to follow maybe for general readership of nature. I think the authors have addressed this well but adopting the reviewers’ suggestions.
2. Practical Applicability for Neutral-Atom Quantum Computing was also a concern: the author make an good argument that they will be using the device in the future, and they anticipate and I agree that “many researchers will leverage their tool for biology, chemistry, and trapped atom”.
3. Demonstration with Trapped Atoms was also a concern: I accept the authors’ justification for a camera-based characterization, which makes it ideal/acceptable for a photonics-focused venue
4. Power Handling and Scalability: This too was well addressed with the AR coating damage threshold ~10 kW/cm², yielding 30 W capability and the potential Lens-free 80×80 design with ~10 cm × 10 cm footprint.

### code availability and reproducibility (PDF page 3)

The codes were easily accessible on GitHub; I however had trouble running them but that might be due to my ineptitude in coding and unfamiliarity with Python. I found that some files were missing such as “random_routing_tones_demo.py” but I was able to ignore the missing files and generate a few of the GIF that are in the DEMO folder. I am guessing someone more verse in Python3 will not have any issues.

### Fit for Nature Photonics (PDF page 3)

I believe this work represents a paradigm shift in photonic device architecture, with its core contribution rooted firmly in optics and photonics. The two-order-of-magnitude improvement achieved is transformative rather than incremental, and I am convinced the innovation will have broad applicability across multiple fields.

This work aligns well with recent Nature Photonics content, which favors device- and technique-oriented papers with broad impact. Moreover, the photonics-centric nature of the innovation, particularly its architecture, fits squarely within the journal's scope.

### Suggested optional minor revisions (PDF pages 3-4)

1. I found it very hard to follow the changes made by just reading the answers to the reviewers, it would be nice to have an explicit revision log enumerating all manuscript changes (section-by-section)
2. Acknowledge the 3.7% system efficiency limitation more prominently in the main text while clearly stating the scaling pathway
3. Discuss the carrier leakage–limited crosstalk floor (suppression factor ~50) and its implications for quantum gate fidelity
4. The readership will find a clarification of the timeline and feasibility for key components of the 80×80 scaling pathway (micro-mirror arrays, nano-textured optics) very useful.
5. Please Consider adding a brief comparison table in the main text summarizing RIPA-SLM vs. AODs vs. LCoS-SLMs vs. DMDs across key metrics (speed, pixel count, efficiency, crosstalk). As an extensive SLM user for biology and quantum optics, that will be extremely useful.

### Final Recommendation: Accept without reservation (PDF page 4)

This manuscript presents a genuinely novel photonic architecture: the RIPA SLM, that achieves frame rates exceeding 10 MHz, representing a two to three-order-of-magnitude improvement over the state of the art. The frequency-encoding paradigm is elegant, the experimental characterization is rigorous, and the supplementary material is quite thorough.

The authors have largely addressed prior reviewer concerns, particularly regarding practical applicability and transport capabilities for neutral-atom quantum computing.

The absence of a trapped-atom demonstration is the most notable gap, but for a photonics-focused venue this is acceptable given the strength of the optical characterization and the compelling scaling analysis.

The current system efficiency of 3.7% is low but the pathway to improvement is credible and clearly articulated.

I believe this work sits squarely within Nature Photonics' scope as a breakthrough photonic device with cross-disciplinary impact and recommend acceptance.

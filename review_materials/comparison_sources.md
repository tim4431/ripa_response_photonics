# Comparison-table sources and definitions

Updated 26 October 2026 using the author's supplied comparison slide. The authoritative table is in [response_draft.tex](../ripa_response_Nature_photonics/response_draft.tex), with citations in its bibliography. The previous letter style and reviewer-comment/reply sequence are retained. No main-manuscript edits were made.

The table adopts the slide's LCoS-SLM/DMD, crossed-AOD and RIPA columns and its spatial scale, response, encoding, pattern and control-bandwidth rows. Efficiency, crosstalk and phase rows are retained to address the referees. Values represent identified configurations, not universal technology limits.

## Primary sources

1. [Meadowlark 1024×1024 data sheet, Rev.0822](https://www.meadowlark.com/wp-content/uploads/2022/03/SLM-HSP-UHSP-1024-x-1024-Data-Sheet-Rev.0822.pdf): native pixel count; specified high-speed liquid-crystal response ≤1.8 ms at 785 nm for the 488–850 nm coating range; 8-bit input and 1436.1 Hz controller refresh. Faster models are also listed. The slide's approximate 10 ms is therefore not used as a universal LCoS limit.
2. [Texas Instruments DLP7000 specifications](https://www.ti.com/product/DLP7000): 1024×768 mirrors. The standard specified binary rate is 32,552 Hz; the table's 23 μs / 43 kHz benchmark instead belongs to the particular hybrid implementation below.
3. [AA Opto-Electronic DTSX/DTSXY data sheet](https://aaoptoelectronic.com/wp-content/uploads/2024/05/DTSxx-d124.pdf): the 532 nm example specifies a 7.5 mm aperture, 50 MHz tuning span and 450 resolved positions per axis. At 780–820 nm, the example specifies 36 MHz and 324 positions per axis. Rise/fall time is 1 μs/mm of optical beam diameter; two-axis diffraction efficiency is >40%, nominally 50%. Full-aperture spatial resolution and the response of a small beam cannot be selected independently.
4. Zhang, Peng, Paul and Thompson, *Scaled local gate controller for optically addressed qubits*, Optica **11**, 227–233 (2024), [DOI](https://doi.org/10.1364/OPTICA.512155), [author manuscript](https://arxiv.org/pdf/2310.08539): 10,005 spots, a 23 μs pattern interval (approximately 43 kHz), about 13% power efficiency for the LCoS/DMD portion, and −44 dB nearest-neighbor crosstalk at 4.6 waists. The paper distinguishes its combined diffraction efficiency from total power efficiency. These are hybrid-system results, not general standalone DMD specifications.
5. Lin et al., *AI-Enabled Rapid Assembly of Thousands of Defect-Free Neutral Atom Arrays with Constant-Time Overhead*, Phys. Rev. Lett. **135**, 060602 (2025), [primary record](https://arxiv.org/abs/2412.14647), [DOI](https://doi.org/10.1103/2ym8-vs82): supports the neural-network hologram-generation example. It is a relevant reference for the slide's AI category; the image itself did not identify its numbered references.

## Definitions used in the table

- **Spatial scale:** native SLM pixels, DMD mirrors, AOD resolution positions and RIPA beamlets are explicitly labeled. The current RIPA has 8×9 interfering beamlets and an eleven-spot simultaneous demonstration. The 80×80 aperture is proposed.
- **Temporal metric:** LCoS material response, a DMD/hybrid pattern interval, an AOD transit response and RIPA's measured 10%–90% pulse edge are distinguished. The present 44(1) ns RIPA result is not attributed to the proposed 80×80 design.
- **Control bandwidth:** the slide's approximate 10 Gbit/s is expressed as a calculated frame-payload rate: 1024² × 8 bits × 1436.1/s = 12.05 Gbit/s, rounded to 12.0. It is not a measured optical bandwidth or a required live bus rate when patterns are preloaded. AOD tuning spans and RIPA optical spans are in Hz and quantify a different resource.
- **RIPA spectral span:** current first-stage FSR is 3.19 GHz. The proposed 1 MHz/site design uses 6.8 GHz (approximately the slide's 7 GHz). The distinct lens-free design's frequency-span consistency check remains open.
- **Efficiency/crosstalk:** the table states subsystem boundaries and separations. These numbers are not a comparison under matched wavelengths, normalization or spatial weighting. The manufacturer's AOD efficiency is not a verified many-tone array efficiency.
- **Speed mechanism:** the RIPA entry identifies the optical multipath-delay scale NLrt/c, rather than giving the speed of light alone.

The table and its citations are newly assembled from the supplied slide and the sources above. Existing manuscript results are reused; no new experimental measurement is claimed.

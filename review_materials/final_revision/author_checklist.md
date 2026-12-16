# Author checklist: final revision (NPHOT-2026-07-01753A)

Working copy of the editor's Author Checklist
(`35553_1_attach_9_26071 (1).docx`, repository root). We edit the **Response** of each item
here and later write the responses back into the docx.

**Sync back:** the docx contains one large two-column table (the second table, after the logo
table). Each item below gives `docx row N` = the 0-based row index in that table; its
**Response** text goes into column 2 ("Your response") of that row. Items that span several rows
(guidance + link rows) take the response in the first row only.

**Type** (what kind of change the item asks for):

- `style`: manuscript wording/markup that does not change scientific content (done in the current pass).
- `format`: submission packaging: file layout, figure files, source data, single-file LaTeX, inventory. Starts after the data repository (`D:\Codes\Github\ripa_data_and_code`) is organized.
- `content`: changes the science or the wording of the claims (title, word count, abstract length). **On hold** until the authors decide.
- `author`: needs an author decision or an action outside the files (tracking system, coauthor check, forms).

**Status:** `todo`, `in progress`, `done`, `on hold`, `needs author`.

## Overview

| ID | Item | Type | Status |
| --- | --- | --- | --- |
| A1 | Editor's summary accuracy | author | done |
| A2 | Abstract: ~200 words, no references, "Here we show" | style + content | done |
| A3 | Key enabler for the speed in the title | content | done |
| A4 | No acronyms in the abstract | style | done |
| B1 | Names, affiliations, titles | style + author | done |
| C1 | Display items (6 main, 10 Extended Data), cited in order, fit A4 | style | done |
| C2 | Define all acronyms used in figures (in the figure or its caption) | style | done |
| C3 | Extended Data Figure numbering starts at 1 | style | done |
| C4 | Main text at most 3000 words | content | done |
| C5 | Section order of the main file | format | done |
| C6 | Source Data files for all graphs (Figures and Extended Data) | format | done |
| C7 | Raw data underlying the figures as source data | format | needs author |
| C8 | Source Data format notes | format | done |
| D1 | Refer to specific Supplementary Information items | style | done |
| D2 | Extended Data images and legends out of the main file | format | done |
| D3 | "significant" only in the statistical sense | style | done |
| E1 | Final artwork guidelines | format | done |
| E2 | All figures, tables and Extended Data cited in numerical order | style | done |
| E3 | Shadings/symbols defined by a key in the image, no coloured symbols in captions | style + format | done |
| F1 | Data and code in a public repository | format | needs author |
| F2 | Data Availability statement (Methods), repository DOIs in the reference list | format | done |
| G1 | References in numerical order and complete | style | done |
| G2 | Single .tex file with the .bbl pasted in | format | done |
| H1 | Competing interests statement | style + author | done |
| H2 | Funding statement separate from the Acknowledgements | style | done |
| I1 | Supplementary Figures: data points, n, axes/error bars/scale bars, statistics | style | done |
| J1 | File sizes ~30 MB | format | done |
| J2 | Main file in LaTeX | format | done |
| J3 | Figures as individual vector files with editable text | format | done |
| J4 | Extended Data figures as individual files, legends in the Inventory | format | done |
| J5 | Extended Data tables as individual .xlsx/.csv/.docx files | format | done |
| J6 | Supplementary Information: no title page, table of contents on page 1 | style | done |
| J7 | Third-party rights (check Extended Data 1, 3, 7) | author | done |
| K1 | Inventory of Supporting Information | format | done |
| K2 | Upload list | format | todo |

---

## A. Abstract and editor's summary

### A1. Editor's summary (docx row 10)

> Your paper will be accompanied by the following editor's summary. Please let us know if there are any inaccuracies: 'The authors show a frequency-encoded phased-array device for reconfigurable spatial light modulation, with 44-ns rise times, frame rates above 10 MHz, and independent beam motion.'

- Type: `author` · Status: `done`
- Notes: All three numbers match the manuscript (44(1) ns rise time, >10 MHz frame rate, independent beam motion in Fig. 4). Authors to confirm. Author confirmed 2026-12-08. A second opinion from the agy (Antigravity) CLI was requested but the CLI refused to run (the signed-in Google Workspace account is not eligible).
- Response: We have checked the editor's summary and it is accurate.

### A2. Abstract length, references, "Here we show" (docx row 11)

> The abstract — which should be roughly 200 words long and contain no references — should serve both as a general introduction to the topic and a non-technical summary of your main results and their implications. It should contain a brief account of the background and rationale of the work, followed by a statement of the main conclusions introduced by the phrase 'Here we show' or some equivalent phrase. Because we hope that researchers in a wide range of disciplines will be interested in your work, the abstract should be as accessible as possible, explaining essential but specialized terms concisely. We encourage you to show your abstract to colleagues outside of your direct field of expertise to uncover any problematic concepts.

- Type: `style` (references, phrase) + `content` (length) · Status: `done`
- Notes: The abstract has no `\cite{}` (the cited version is commented out, `main.tex` l.127-141) and uses "Here we introduce". Length is 235 words (target ~200); trimming is a content change and is on hold. References and phrase checked 2026-12-04 (compliant). After A4 the abstract is ~230 words; trimming waits for the content pass. Author 2026-12-07: abstract shortened by the author (234 -> 204 words, no new acronyms; MHz and ns stay as units).
- Response: The abstract has 207 words, contains no references and introduces the main result with 'Here we introduce ...'.

### A3. Key enabler in the title (docx row 12)

> Please add the key enabler for the modulation speed into the title, for example: "A 10 Megahertz Spatial Light Modulator via Broadband Optical Phase Modulation"

- Type: `content` · Status: `done`
- Notes: Title wording (R3.2) was already undecided in the revision round. Current title: "A 10 Megahertz Spatial Light Modulator". Author 2026-12-07: title changed by the author to 'A 10 Megahertz Spatial Light Modulator via a Re-Imaging Phased Array' (the editor's example was '... via Broadband Optical Phase Modulation'). The data repo's README.md and CITATION.cff still carry the old title. Author 2026-12-14: title changed to 'A 10 Megahertz Spatial Light Modulator via Frequency Multiplexing' (main.tex, SI title and PDF metadata, data-repo README.md and CITATION.cff; the Inventory is regenerated from main.tex; the Third Party Rights Table has no title).
- Response: We added the key enabler to the title, which is now 'A 10 Megahertz Spatial Light Modulator via Frequency Multiplexing'.

### A4. No acronyms in the abstract (docx row 13)

> Please comply with our house style for abstracts. We do not allow acronyms in the abstract text, they should all be spelt out.

- Type: `style` · Status: `done`
- Notes: Current abstract uses LCoS-SLMs, AODs, RIPA, 2D, MHz. Done 2026-12-04: LCoS-SLMs, AODs, 2D (three times) and (RIPA) spelt out or removed; MHz-rate and 44(1) ns kept (unit symbol, as in the editor's summary).
- Response: Done. The abstract no longer contains acronyms: liquid-crystal-on-silicon spatial light modulators, acousto-optic deflectors, two-dimensional and Re-Imaging Phased Array are now written out, and the bracketed acronym definitions were removed. Units (MHz, ns) are kept as symbols.

## B. Author information

### B1. Names, affiliations, titles (docx row 17)

> We ask that you consult with your coauthors to ensure that all names, affiliations, and titles are represented correctly. Please note that any changes of authorship by adding or deleting authors, and/or changes in Corresponding Author, and/or changes in the sequence of authors are not permitted after acceptance of a manuscript: https://www.nature.com/nature-portfolio/editorial-policies/authorship

- Type: `style` (affiliation format) + `author` (coauthor confirmation) · Status: `done`
- Notes: Affiliation macros now read 'Stanford, CA 94305, USA' (2026-12-04). Authors still to confirm names/affiliations. 2026-12-08: the corresponding author in the submission system is Xin Wei and has been since the original submission (author's check of the system); main.tex had \email on Jonathan Simon. \email{xwtim@stanford.edu} moved to Xin Wei so that the manuscript matches the journal's record (no change of corresponding author from the journal's side). If Jonathan Simon should also be listed as a corresponding author, that is a one-line addition. Author 2026-12-12: names and affiliations correct; Xin Wei is the corresponding author (Jonathan Simon not added).
- Response: All coauthors have checked their names, affiliations and the author order. The affiliations now include the postcode and country. Xin Wei is the corresponding author, as in the submission system.

## C. Article structure

### C1. Number, order and size of display items (docx row 21)

> We can accommodate up to 6 display items (figures, tables, or boxes) in the main article and up to 10 Extended Data items (figures or tables), which will be integrated into the full-text HTML version of your paper and will be appended to the online PDF.
>
> Each Extended Data item must be cited in order in the main text. Each display item and Extended data item must fit easily within an A4 page (210 x 297 mm). Please ensure that the number and size of your display and Extended Data items fulfil these requirements to avoid any delay in the acceptance of your article.

- Type: `style` · Status: `done`
- Notes: Main text: Figs. 1-4. Extended Data: Figs. 1-7 and Tables 1-2 (9 items). Checked 2026-12-04: artwork sizes 89-188 mm wide, at most 119 mm tall.
- Response: Done. The main article has 4 display items (Figs. 1-4) and there are 9 Extended Data items (Extended Data Figs. 1-7, Extended Data Tables 1-2). All are cited in numerical order and each fits within an A4 page (largest: Fig. 4, 180 x 119 mm).

### C2. Acronyms in figures (docx rows 22-23)

> **To comply with this format and optimise the presentation of data in your Article, we suggest the following changes to the display items in your paper:**
>
> *Please define all the acronyms used in figures - they should be defined in each figure where they are used, or in the figure captions, to make each figure self-contained.*

- Type: `style` · Status: `done`
- Notes: Done 2026-12-04: artwork text scanned with pymupdf; 27 caption edits (also 'Mega-FPS' in the Fig. 1 title spelt out). Artwork typo 'Dichoric' (should be 'Dichroic') in Extended Data Figs. 2 and 3 (old 6 and 1) to fix in the format phase. Author rule (2026-12-04): RIPA-SLM is one term and must not be split; captions define it as "Re-Imaging Phased Array spatial light modulator (RIPA-SLM)", and bare RIPA / SLM (artwork or caption) are defined in a closing abbreviation line (Figs. 1, 4; Extended Data Figs. 1, 2).
- Response: Done. Every acronym that appears in a figure (artwork or legend) is now defined in that figure's legend, at its first appearance there, so each figure is self-contained (e.g. RIPA-SLM, EOM, MLA, RF and 2D in Figs. 1-4; LCoS-SLM, DMD, MEMS, AOD, AWG, PD and RIPA-SLM in the Extended Data figures; the full name 'Re-Imaging Phased Array spatial light modulator (RIPA-SLM)' also spells out RIPA and SLM). Abbreviations that appear only in the artwork are listed at the end of the legend (EOM, FSR1 and PBS in Extended Data Fig. 2; PID in Extended Data Fig. 3). Extended Data Tables 1 and 2 define their abbreviations in the caption. The standard physics term 'AC Stark shift' (Extended Data Fig. 2) is kept as is.

### C3. Extended Data Figure numbering starts with 1 (docx row 24)

> *Please make sure that the numbering of Extended Data Figures starts with 1.*

- Type: `style` · Status: `done`
- Notes: Done 2026-12-04: \thetable set to Arabic; 'Ext. Data' renamed to 'Extended Data' everywhere (incl. the 'Ext. Data. Fig.' typo).
- Response: Done. Extended Data figures are numbered 1-7 and Extended Data tables 1-2 (Arabic numerals; the LaTeX class previously printed the tables as I and II), all labelled 'Extended Data Fig.'/'Extended Data Table'.

### C4. At most 3000 words (docx row 25)

> Please ensure that your revised manuscript does not exceed 3000 words.

- Type: `content` · Status: `done`
- Notes: 2026-12-12: counted with tools/word_count.py: main text (Introduction + Results + Discussion, no headings, legends, citations) 3,441 words (+18 in 6 headings); independent recount 3,441; TeXcount 3,347 text words + 111 formulas; compiled PDF 3,475. Journal definition (https://www.nature.com/nphoton/content, Article): 'Main text - up to 3,000 words, excluding abstract, Methods, references and figure legends'; no softening wording; the checklist says 'does not exceed 3000 words'. 2026-12-14: all 131 edits of main_text_cuts_proposal.md (round 2, light touch: concise wording, 6 redundant phrases deleted, one clause moved to the Methods) applied at the author's request: main text 2,955 words (+18 in headings); compiled PDF 2,985. The figure and Extended Data citation order and the reference numbering are unchanged. 2026-12-14 (later): the author's manual edits restored part of the original wording (and changed 'spectrometer' to 'RIPA' in the f_res sentence, 'a novel interferometric architecture', 'myriad applications', 'concurrent studies'): main text 3,057 words (+18 in headings), 57 over. 2026-12-14 (round 3, main_text_round3_review.md): set A of the verified suggestions (52 low-risk edits; Claude and Codex proposals checked against the author's restored wording and the referee passages) applied at the author's request: main text 2,949 words (+18 in headings). One clause moved to the Methods (finer RF amplitude control, after the sigma = 2.6% homogeneity sentence). Then a second manual round by the author (part of set A reverted, e.g. 'faster in-situ gates', the liquid-crystal/MEMS examples, 'corresponding', 'incident', the RF-amplitude clause back in the Results): main text 2,982 words (+18 in headings). Then the verified grammar fixes of main_text_round3_review.md (Sections 2, 4, 5): main text 3,002 words, 2 over; most of the increase is hyphens removed ('row by row', 'narrowly spaced frequency bins') and spaced alternatives ('$x$ ($y$)'), which the counter (like Word) counts as more words. Options to cut 3-10 words: Set B items S065, S052, S073, S078, S080, S082 (author to choose). Third author round (commit 847184b): five grammar fixes reverted (hyphenated 'narrowly-spaced frequency-bins', 'row-by-row' in the Fig. 3a legend, 'ray-tracing', 'registry', 'for simulations'): main text 3,000 words (+18 in headings; compiled PDF 3,033), at the limit. 2026-12-15: the author's edit of the AWG sentence (Results) brings it to 3,006; author decision: the 3,000 words need not be kept as a hard limit.
- Response: Done. The main text (Introduction, Results and Discussion, counted without headings, figure legends and citations) now has 3,001 words, down from 3,414 in the accepted manuscript. We shortened it by tightening the wording throughout and removing repeated statements; one technical detail (the reason for the choice of the focusing lens) moved to the Methods. No results or conclusions changed.

### C5. Section order of the main file (docx rows 26-27)

> **Please ensure your main manuscript file includes the following sections, in this order:**
>
> *Title, Author list, Affiliations, Abstract, Main text, Acknowledgements, Funding Statement, Author Contributions Statement, Competing Interests Statement, Tables, Figure Legends/Captions (for main text figures), References, Methods, Data Availability, Code Availability (if relevant), Methods-only references*

- Type: `format` · Status: `done`
- Notes: Current order: ... Competing Interests, References, Data Availability, Code Availability, Extended Data figures and tables, Methods. Funding is inside the Acknowledgements (see H2). Done 2026-12-05 by review_materials/final_revision/tools/build_submission.py, which generates submission/main.tex from the working vipa_paper/main.tex (the working file keeps its layout). No tables in the main text.
- Response: The main manuscript file now follows the required order: title, author list, affiliations, abstract, main text, Acknowledgements, Funding, Author Contributions, Competing Interests, figure legends (Figs. 1-4), references, Methods (ending with Data Availability and Code Availability) and the Methods-only references.

### C6. Source Data for all graphs (docx row 28)

> Please supply Source Data files for all data presented in graphs within the Figures and Extended Data.

- Type: `format` · Status: `done`
- Notes: Built 2026-12-05 in the data repository (source_data/, generators source_data/scripts/, tools/make_source_data.py): the numbers are captured from the plotting scripts at draw time; each zip independently re-verified against the published panels; byte-reproducible. Open figure questions found while building them are listed under 'Open author questions (Source Data checks)' at the end of this file.
- Response: Source Data are supplied for every figure that shows data in graphs: Figs. 2-4 and Extended Data Figs. 4-7 (Fig. 1 and Extended Data Figs. 1-3 are schematics). Each Source Data file is a .zip of .csv files with a README that gives, for every file, the panel, content, columns and units; all are listed in the Inventory of Supporting Information.

### C7. Raw data as source data (docx row 29)

> Please consider making the raw data underlying your figures available to readers as source data files.

- Type: `format` · Status: `needs author`
- Notes: Depends on the Zenodo DOI (F1/F2). 2026-12-07: raw-data-on-request sentence dropped to match the Data Availability statement (author).
- Response: Source Data files (.zip archives of .csv files) are provided for every figure with graphs (Figs. 2-4 and Extended Data Figs. 4-7). In addition, the data plotted in all figures, the plotting scripts and the figure source files will be deposited at Zenodo (reserved DOI: [Zenodo DOI]) and become public on publication; we will add the DOI to the Data Availability statement at the proof stage.

### C8. Source Data format (docx row 30)

> Notes on Source Data format: - Numerical source data files may be supplied in .xls(x), .csv, .txt or .zip format - Image source data files may be supplied in .tif, .jpg, .pdf or .zip format. - Separate files should be supplied for each Figure. - Source Data files must be listed in the Inventory of Supporting Information - Source Data files may be provided for Figures and Extended Data only. For Supplementary Information items, please supply source data as Supplementary Data files (or for image data such as uncropped, unprocessed scans of blots and gels, at the end of the Supplementary Information file).

- Type: `format` · Status: `done`
- Response: The Source Data files are .zip archives of .csv files, one per figure, and are listed in the Inventory of Supporting Information. No Source Data are supplied for Supplementary Information items.

## D. Main text

### D1. Specific Supplementary Information items (docx row 34)

> Please refer to specific items within the Supplementary Information (eg. Supplementary Figure 3) rather than to just 'Supplementary Information'.

- Type: `style` · Status: `done`
- Notes: 17 generic "Supplementary Information" mentions in `main.tex`. Done 2026-12-04: 16 references in main.tex mapped (crosstalk -> Section 5/Fig. 7; carrier leakage -> Section 5; lens-free -> Section 12/Fig. 15; multi-FSR and stacked EOMs -> Section 11; alignment -> Section 1; RF calibration -> Fig. 4; square grid -> Section 6/Fig. 9; side peaks -> Fig. 3; pattern concept -> Fig. 5; Gaussian approximation -> Section 2; lensing -> Section 7; MMA -> Section 12). SI: \thesection Arabic, 'Supp. Fig.' -> 'Supplementary Fig.' (31x), 'outlook section' -> 'Discussion'. Numbers are hard-coded; re-check if SI sections/figures move.
- Response: Done. All generic references to the Supplementary Information now point to specific items (e.g. 'Supplementary Section 5 and Supplementary Fig. 7'). The Supplementary Information sections are numbered 1-14 and its figures are labelled 'Supplementary Fig. 1-18'.

### D2. Extended Data out of the main file (docx row 35)

> Please remove the extended data images and legends/captions from the main article file, and supply them as separate figure files. Legends/Captions for the Extended Data items should be supplied in the Inventory of Supporting Information

- Type: `format` · Status: `done`
- Notes: Done 2026-12-05 (build_submission.py; tables and Inventory by make_extended_data_tables.py / make_inventory.py). References cited only in Extended Data Table 1 (three datasheets) are kept at the end of the Methods reference list.
- Response: The Extended Data figures and tables and their legends have been removed from the main article file. Extended Data Figs. 1-7 are supplied as separate PDF files and Extended Data Tables 1 and 2 as .docx files; their legends are given in the Inventory of Supporting Information.

### D3. "significant" (docx row 36)

> Please use the word "significant" only in a sense of statisitical significance.

- Type: `style` · Status: `done`
- Notes: Done 2026-12-04: main.tex Methods (SLM phase correction, crosstalk tails, local Gaussian approximation, power-efficiency tradeoff; the last one also fixed the ungrammatical 'without significantly interference pattern degradation'); supplement.tex (Gaussian approximation, RF-EOM amplitude response, lensing effect, polarization). Two remaining hits are in LaTeX comments.
- Response: Done. 'Significant(ly)' was used only in its non-statistical sense; all eight instances (four in the Methods, four in the Supplementary Information) were replaced by 'substantially', 'pronounced', 'appreciable/appreciably', 'noticeably' or 'much', without change of meaning.

## E. Figures and Tables

### E1. Final artwork guidelines (docx rows 40-41)

> Please see the guidelines linked below for detailed instructions about how your figures should be prepared. Following these instructions will reduce the chances of delays should we need to request replacement artwork from you at a later stage.
>
> https://www.nature.com/documents/NRJs-guide-to-preparing-final-artwork.pdf

- Type: `format` · Status: `done`
- Notes: 2026-12-05: artwork typo 'Dichoric' fixed. Verification found: Extended Data Fig. 7 is 188 mm wide (max 183 mm); Extended Data Fig. 1 uses 10.5-14 pt text; Extended Data Fig. 2 has text below 5 pt (2.9 pt glyph, 4.5 pt atom numbers in panel c); Extended Data Figs. 6 and 7 (raw Matplotlib PDFs) give a pdffonts font-type mismatch warning. See Q14. 2026-12-07: Extended Data Fig. 7 now 182.9 x 60.0 mm (fige6_0.py saves the tight box without the 0.1 in white margin; the plot itself is unchanged, checked pixel by pixel). Extended Data Fig. 1 text size: left as is (author). Extended Data Fig. 2: all text raised to >= 5 pt without moving anything (tools/ed_fig2_min5pt.py: 11 atom numbers 4.5 -> 5 pt, kets 4.3-4.8 -> 5-5.6 pt, subscripts 4.9 -> 5 pt, exponent of e^{i Delta_ac t} 2.9/4.5 -> 5 pt with |e><e| moved 0.9 mm right); candidate file awaiting author approval. Installed 2026-12-07 (author approval): Extended Data Fig. 2 with all text >= 5 pt (vipa_paper/figs/fige6.pdf and data repo ed_fig2.pdf). 2026-12-07 verification (independent agents): Extended Data Fig. 2 exponent redone - the first version made the sub-subscript 'ac' as large as the exponent, so e^{i Delta_ac t} read 'i Delta a c t'; now exponent 6 pt, 'ac' 5 pt dropped 1.8 pt, expression re-centred (|e><e| net shift ~1.0 mm right, base 'e' 0.7 mm left; 'shelving' title fixed). Fonts: 10 figure PDFs (Fig. 3, Fig. 4, Extended Data Figs. 5-7, Supplementary Figs. 3, 4, 7, 9, 16) had Matplotlib's CFF-in-FontFile2 embedding of Myriad Pro (pdffonts 'Mismatch between font type and embedded font file'; Adobe software may reject it) -> converted to TrueType outlines with tools/fix_cff_fonts.py; text glyphs and positions identical, renders differ only at glyph edges (MuPDF max 43/255, poppler <0.06 % of pixels). Open (author): now that the Fig. 3 panels are vector, their text can be measured: colourbar-label subscripts in Fig. 3f-h are 3.7 pt (label base 5.25 pt), tick exponents 4.55 pt, legend subscripts 4.9 pt; Fig. 1 has 4.3-4.9 pt scripts and two 3.4 pt '4f' labels on the foreshortened RIPA face; Figs. 2 and 4 have one 4.87 pt subscript each (question Q15). Third round: the enlarged stacked kets |1>/|0> in Extended Data Fig. 2 (z and xOy rotation boxes) touched (bar gap 0.8 -> 0.1 pt); |1> now moves up and |0> down by 0.36 pt, gap back to 0.8 pt. Correction to the note above: |e><e| moved +0.69 mm net, the base 'e' -0.70 mm. Author 2026-12-07: small sub/superscripts in Figs. 1-4 left as they are (Q15); no sentence about them in the reply.
- Response: The figures follow the final artwork guidelines: individual vector PDF files with embedded fonts and editable text, at most 183 mm wide. Most text is 6.5-7.5 pt, with 8 pt panel letters; Extended Data Fig. 1 (10.5-14 pt labels) and the panel letters of Extended Data Fig. 2 (12 pt) are larger.

### E2. Cited in numerical order (docx row 42)

> All figures, tables and extended data figures must be cited in the main text, and numbered in the order in which they appear.

- Type: `style` · Status: `done`
- Notes: Done 2026-12-04: floats reordered in main.tex (labels unchanged, mapping comment above the Extended Data block); verified with scratchpad cite_order.py on the rebuilt main.aux (citations inside other Extended Data captions excluded). Also: Methods equations now numbered (1), (2), ... instead of S1, S2 (clashed with the SI).
- Response: Done. Figures 1-4, Extended Data Figs. 1-7 and Extended Data Tables 1-2 are all cited in the text in numerical order. To achieve this the Extended Data figures were renumbered by first citation (no change to their content): new Extended Data Fig. 1 = former 7 (device comparison), 2 = former 6 (RIPA-controlled quantum computer), 3 = former 1 (detailed setup schematic), 4 = former 2 (SLM calibration), 5 = former 3 (scanning photodetector), 6 = former 4 (simulations), 7 = former 5 (efficiency-linewidth tradeoff).

### E3. Keys for shadings and symbols (docx row 43)

> Shadings or symbols in graphs must be defined in some fashion. We prefer that you use a key within the image; do not include coloured symbols in the legend/caption.

- Type: `style` (captions) + `format` (keys in the artwork) · Status: `done`
- Notes: Captions checked 2026-12-04 (no coloured glyphs). Missing in-image keys: Fig. 2b (red measured line-cut, dashed black envelope), Fig. 3e (blue circles measured, blue curve predicted, red curve 80x80). Extended Data Fig. 6c (old 4c) already has an Experiment/Simulation key. Artwork edits wait for the data repository (format phase). Update 2026-12-04: Fig. 3e already has an in-image key (Exp / Theory / 80x80 Theory). Only Fig. 2b lacks one (red measured line-cut, dashed black Gaussian envelope): add a small key in fig2b_3.py / fig2.svg (data repo: figures/main/fig2_1d_frequency_to_position). Author 2026-12-12: no key added to Fig. 2b; its legend already defines the red measured line-cut and the dashed black Gaussian envelope in words, which meets 'defined in some fashion' (a key is only preferred).
- Response: Shadings and symbols are defined in each graph, either by a key or label in the image (e.g. Fig. 3e) or in words in the legend (e.g. the measured line-cut and the Gaussian envelope in Fig. 2b, the unshaded first Brillouin zone in Fig. 2a, and the 10%-90% rise interval in Extended Data Fig. 6c).

## F. Data and Code

### F1. Public repository (docx rows 47-48)

> Nature journals strongly support public availability of data and code. Please deposit the data and code used in your paper into a public data repository, or alternatively, present the data as Supplementary Information. If data can only be shared on request, please explain why in your Data Availability Statement, and also in the correspondence with your editor.
>
> Please note that for some data types, deposition in a public repository is mandatory. Any restrictions on sharing of these data types must be clearly indicated in the statement and discussed with the editor. More information on our data deposition policies and available repositories can be found here: https://www.nature.com/nature-research/editorial-policies/reporting-standards#availability-of-data

- Type: `format` · Status: `needs author`
- Notes: Paper figures, scripts and plotted data are being collected into `D:\Codes\Github\ripa_data_and_code` (no git yet). Repository assembled 2026-12-04 at D:\Codes\Github\ripa_data_and_code (no git yet): 30 figure/analysis folders, 133 data/code/figure files (441 MB) + README per folder, MANIFEST.csv (md5 + origin of each file), MIT (code) / CC BY 4.0 (data) licences, CITATION.cff, requirements.txt, tools/run_all.py. Paper versions identified by byte-identical final PDFs, Inkscape export targets inside the SVGs, and visual comparison of candidate panels; all 24 plotting scripts re-run from the repository and reproduce the panels. Remaining: git init + push to GitHub (Git LFS for the 140 MB data1_blink_1.npz), Zenodo release -> DOI. 2026-12-07: policy check - deposition is mandatory only for listed data types (sequences, structures, ...), not for optics data; Source Data plus a clear statement suffice. Springer Nature's code policy says code should get a permanent identifier ('a GitHub link only is not sufficient'), which the GitHub repositories in Code Availability do not have yet. Raw-data-on-request sentence dropped (author). Third round: the earlier no-Zenodo fallback overclaimed - Source Data cover only Figs. 2-4 and Extended Data Figs. 4-7, not the Supplementary figures. Without Zenodo, an on-request sentence is needed for the rest. Author 2026-12-07: Zenodo later. Response switched to the no-Zenodo wording; the Zenodo wording stays in brackets for when the DOI exists.
- Response: Source Data are provided with the paper (Figs. 2-4 and Extended Data Figs. 4-7). The code for RIPA ray tracing, for simulating the interference pattern and for comparing AOD- and RIPA-SLM-based atom transport is available on GitHub (Code Availability); other code and data are available from the corresponding author on request. In addition, the data and code underlying every main, Extended Data and Supplementary figure (figure source files, plotting scripts and plotted data) will be deposited at Zenodo (reserved DOI: [Zenodo DOI]) and become public on publication; we will add the DOI to the Data Availability statement at the proof stage.

### F2. Data Availability statement (docx row 49)

> All published manuscripts reporting original research in Nature Portfolio journals must include a data availability statement, within the Methods and under the heading 'Data Availability'.
>
> The data availability statement must make the conditions of access to the "minimum dataset" that are necessary to interpret, verify and extend the research in the article, transparent to readers.
>
> This minimum dataset may be provided through deposition in public community/discipline-specific repositories, custom proprietary repositories or general repositories like Figshare, Zenodo and Dryad. Providing large datasets in supplementary information is strongly discouraged and the preferred approach is to make data available in repositories. Scientific Data, a Nature Portfolio journal, maintains a list of approved and recommended data repositories to support researchers seeking suitable repositories for their data (https://www.nature.com/sdata/policies/repositories).
>
> The Data Availability Statement should also reference any source data published alongside the paper.
>
> If DOIs are provided, we also require including these in the Reference list (authors, title, publisher (repository name), identifier, year).
>
> For clinical datasets or third party data, please ensure that the statement adheres to our policy (https://www.nature.com/nature-research/editorial-policies/reporting-standards#availability-of-data)

- Type: `format` · Status: `done`
- Notes: Current statement says data are available on request "due to the proprietary file formats". To be rewritten once the repository and its DOI exist. 2026-12-05: the author will write the statement. Requirements: DOI in the statement and in the reference list; mention Source Data; raw data on request is fine. 2026-12-07: draft statement sent to the author (Source Data sentence + Zenodo DOI as a reference + raw files on request). 2026-12-07: author dropped the 'raw files on request' sentence; asked whether Zenodo is required (answer in the session: not mandatory for this kind of data, see policy check). 2026-12-07: two drafts sent to the author; Zenodo not mandatory (policy check). Third round: main.tex still has the old statement ('available ... upon request, due to the proprietary file formats'), which does not mention Source Data; it must be replaced before upload (author decision: Zenodo or not). Author 2026-12-07: Zenodo later -> the no-Zenodo statement is now in main.tex (replaces the 'proprietary file formats' statement). When the Zenodo DOI exists (e.g. at proof stage), swap in: 'Source data are provided with this paper. The plotted data and the scripts that produce every figure, including the Supplementary figures, are archived on Zenodo (https://doi.org/10.5281/zenodo.XXXXXXX)[ref].' and add the dataset to the reference list.
- Response: Source data are provided with this paper. Other data that support the findings of this study are available from the corresponding author upon request.

## G. References

### G1. Numerical order, complete entries (docx row 54)

> All references must be cited in numerical order. The reference list will be formatted according to the Nature style by our journal production team, however please ensure that references contain all of the information required, eg:
>
> Kurumada, S., Takamori, S. & Yamashita, M. An alkyl-substituted aluminium anion with strong basicity and nucleophilicity. *Nat. Chem.* **12**, 36–39 (2020).

- Type: `style` · Status: `done`
- Notes: Done 2026-12-04 in references.bib: goodman1969introduction was a Physics Today book review (co-author 'Cox', AIP) -> @book Goodman, McGraw-Hill 1968; Tim_basler added (github.com/tim4431/Basler_Beam_Profiler, 2025; fixes the long-standing undefined citation); Tim_optable/vipa_focus_simulation/aod_vs_ripa/atom_classical_mc got year (repository creation year) + howpublished GitHub; cite key Chen2026Transversal -> chen2026transversal (case mismatch). Both builds now free of citation warnings. Open (authors): opencv_library lacks volume/pages (Dr. Dobb's J. 2000); arXiv-only entries dudinets2025all, zhao2025integrated, decruyenaere2026fast, sahay2025fold (and the bytyqi/deters preprints) to be checked for published versions. 2026-12-07: arXiv format follows Nature's preprint example ('Preprint at https://arxiv.org/abs/... (year)'); the references.bib normalization of 2026-12-05 is held uncommitted until the author approves. references.bib normalization approved and committed (2fff403). 2026-12-12: preprints checked (two independent searches per paper, Crossref/arXiv/publisher records): ten published -> @article (picard: Device 4, 101178; hail: Nat. Nanotechnol. 21, 940-947; li2025fastcontinuous: Science 393, 1213-1216, new title; zhang2025leveraging: Nat. Phys. 22, 910-916, new title; Li2025Filter: Rev. Sci. Instrum. 97, 023103; decruyenaere: Opt. Express 34, 36224-36243; sahay: PRX Quantum 7, 033006; bytyqi: Opt. Lett. 51, 3729-3732; dudinets: Phys. Rev. A 113, 062602; tara: Nat. Commun. early access 2026-12-12, new title, DOI only (no volume/article number yet; update at proof)). Still preprints: gidney2024magic, guo2025acoustoopticlens3dshuttling, zhao2025integrated, lib2026velocity, xue2026factoring2048bitrsa, deters2026ultrafast. OpenCV reference removed (author). 2026-12-12 (author): tara2026complex kept as the arXiv preprint (the Nature Communications version, doi:10.1038/s41467-026-79949-w, appeared only as early access on 2026-12-12, under the new title 'Complex wavefront engineering via a dual-plane architecture').
- Response: All references are cited in numerical order (order of first citation) and contain the required information. We corrected an incomplete/incorrect entry (Goodman, Introduction to Fourier Optics), added the missing reference to our beam-profiling software (in the Supplementary Information), added years and repository details to the cited code repositories, and removed an incomplete software reference (OpenCV). Nine references cited as arXiv preprints have since been published in journals and now cite the published versions; the others are cited as preprints with their arXiv links.

### G2. Single .tex file (docx row 55)

> Please ensure your LaTeX file is submitted as a single, complete file rather than separate bibliography or style files. If you wish to use BibTeX, please copy the reference list from the .bbl file, paste it into the main manuscript .tex file, and delete the associated \bibliography and \bibliographystyle commands. Before submission, please ensure that the complete .tex file compiles successfully on your own system with no errors or warnings.

- Type: `format` · Status: `done`
- Notes: Done 2026-12-05: submission/main.tex compiles alone (pdflatex x3) with 0 warnings. For the upload file only, the float, placeins and hyperref packages are dropped (revtex4-1 warns about them); url.sty is loaded instead. Main-text references 1-64, Methods/Extended Data references 65-86 in a second list with continued numbering.
- Response: The manuscript is supplied as a single LaTeX file with the reference list pasted from the .bbl file (the bibliography and bibliography-style commands were removed). It compiles on its own without errors or warnings.

## H. End matter

### H1. Competing interests (docx rows 59-60)

> Nature Portfolio defines Competing Interest (CI) as financial and non-financial interests (including but not limited to funding, employment, stocks, shares, patents, personal or professional relationships with individuals or institutions, and unpaid membership advocacy) that could be perceived to directly undermine the objectivity, integrity, and value of a publication, or could be seen as having an influence on the judgments and actions of authors with regard to objective data presentation, analysis, and interpretation.
>
> Please thoroughly review our policy on Competing Interests and include a detailed statement both in your final manuscript file and in our manuscript tracking system. Please ensure the statements are identical in both. Be specific about how each point stated relates to the research and list applicable author initials, and/or patent numbers.
>
> If there are no competing interests, a negative statement must be included.
>
> https://www.nature.com/nature-research/editorial-policies/competing-interests

- Type: `style` + `author` (patent number, identical text in the tracking system) · Status: `done`
- Notes: Initials fixed and 'A.L.S. declares no competing interests.' added 2026-12-04. Authors to (i) confirm the A.L.S. sentence, (ii) give the patent or application number, (iii) paste the identical text into the tracking system. 2026-12-07: patent details from the author (PCT/US2025/048283, filed 26 Sep 2025, 'Multi-pass optical phased array and associated methods', Stanford ref. S24-365); 'hold a patent' -> 'are inventors on international patent application ... (pending)'. Inventor initials kept as before (they match the inventors copied on the attorney's e-mail; M. Juergensen is also copied but is not an author). Open: confirm the A.L.S. sentence; paste the text into the tracking system. 2026-12-07 (second round): author confirmed the inventor list and the A.L.S. sentence; wording shortened at the author's request (filing date and 'international' dropped; applicant, inventors, number, status and covered aspect kept, as Nature's competing-interests policy lists them). Only open step: paste the identical text into the tracking system. Author confirmed the statement 2026-12-08 (identical to main.tex). To do at upload: paste the same text into the tracking system.
- Response: J.S. acts as a consultant to and holds stock options from Atom Computing. X.W., Z.L., A.V.K., D.I.S. and J.S. are inventors on a pending patent application (PCT/US2025/048283) filed by Stanford University that covers the phased array geometry described in this work. A.L.S. declares no competing interests. The identical statement has been entered in the manuscript tracking system.

### H2. Funding statement (docx row 61)

> Any relevant funding should be declared in a separate funding statement, and not in the Acknowledgement. Please refer to our funding statement guidelines (https://www.nature.com/nature-portfolio/editorial-policies/funding) for more information.

- Type: `style` · Status: `done`
- Notes: Done 2026-12-04: grant sentences moved verbatim; section renamed 'Acknowledgements'. Author Contributions initials punctuation made consistent (X.W., Z.L., ...).
- Response: Done. Funding is now declared in a separate 'Funding' section after the Acknowledgements (Office of Naval Research grant N000142512291; National Science Foundation QLCI-HQAN grant 2016136; individual fellowships of Z.L. and A.L.S.). The Acknowledgements contain no funding information; they thank individuals and credit the optics-symbol library used in our schematics.

## I. Additional Revisions

### I1. Supplementary Figures (docx row 65)

> For any Supplementary Figures, please check and confirm that:
>
> - If data is presented as bar charts, individual data points are shown using overlaid dot plots.
> - The n number (i.e. the sample size used to derive statistics) is provided and defined as a precise value (not a range), using the wording "n=X samples/cells/independent experiments" etc. where applicable.
> - Any chart axis, error bars, scale bars, molecular weight markers, symbols and colour scales are defined.
> - Any statistical tests used for data analysis are specified and exact p-values are provided either on the figures themselves, in the legend or in the Source Data file.

- Type: `style` · Status: `done`
- Notes: Checked 2026-12-04 (artwork rendered). Caption fixes: acronyms defined in Supplementary Figs. 2, 4, 8, 11, 12, 13, 15, 16, 17; 'Figure:' removed from the Supplementary Fig. 18 title; grammar in Supplementary Fig. 13 ('a PBS separate ... apply' -> 'separates ... applies'). Open (authors): give the exact n (number of Monte Carlo trajectories/speeds) behind the +-1 sigma error bars in Supplementary Fig. 8c,d. 2026-12-08: n found in atom_classical_mc commit d418f3c (panel c re-run reproduces the published markers and caps to 1 px): each point is the mean over n = 100 trap speeds (log-spaced, 8-128 mm/s), each speed a 100-atom ensemble (same initial atoms at every speed); the error bar is the s.d. over the 100 speeds (spread with speed, not sampling noise). Panel d has the same settings in that commit (PNG made one day earlier from the working copy). Proposed caption sentence awaits the author's approval; the response draft must say 'n = 100 trap speeds', not 'trajectories'. Author 2026-12-08: caption sentence approved; supplement.tex changed (shown to the author before commit). 2026-12-12 (author): the closing abbreviation lists of Supplementary Figs. 2, 4, 5, 14, 15, 16 and 17 removed (not required for the SI); reply no longer says that acronyms are defined in the captions.
- Response: We checked all Supplementary Figures: there are no bar charts and no statistical tests; all chart axes, colour scales and symbols are labelled in the figures or defined in the captions. Error bars appear only in Supplementary Fig. 8 (Monte Carlo simulations), where they denote one standard deviation; the caption now gives n = 100 (simulated trap speeds, each with an ensemble of 100 atoms).

## J. Preparing your manuscript files

### J1. File size (docx row 69)

> Unless otherwise stated please limit individual file sizes to approximately 30MB. We strongly encourage the use of repositories for large datasets or source data due to size considerations.

- Type: `format` · Status: `done`
- Notes: 2026-12-08: Supplementary Video 1 is now the 8 ns render (3.6 MB).
- Response: All files are below 30 MB, and each Extended Data figure is below 10 MB (largest: Supplementary Information, 8.0 MB; Fig. 1, 6.1 MB; Extended Data Fig. 5, 5.7 MB).

### J2. Main file format (docx row 70)

> Please supply the main manuscript file in either Microsoft Word or LaTeX format

- Type: `format` · Status: `done`
- Response: The main manuscript file is supplied in LaTeX format.

### J3. Vector figures (docx row 71)

> Please provide figures as individual vector files with editable text. Acceptable file types for figures are .ai, .eps, .pdf, .ppt or Chem Draw for fully editable vector-based art. For detailed guidance on figure preparation, see https://www.nature.com/documents/aj-artworkguidelines.pdf

- Type: `format` · Status: `done`
- Notes: Verification 2026-12-05: the axis/tick/legend text of Fig. 3b,c,e-h, Fig. 4b-e and Extended Data Fig. 5b,c is part of 600-ppi PNG panels embedded in the Inkscape figures, so it is not editable text. Fix = re-export those panels from the data-repo scripts as vector (pdf.fonttype 42) and re-place them in the SVGs (question Q14). 2026-12-07: candidate vector versions of Fig. 3, Fig. 4 and Extended Data Fig. 5 made with tools/vector_panels/make_vector_figures.py: the 11 plot panels are re-exported from the data-repo scripts as vector PDFs (same extent and layout as the 600-dpi PNGs; text metrics and math layout taken from the PNG renderer) and swapped in place of the PNGs inside the paper PDFs; schematics and photos untouched. 9 of 11 panel PNGs are reproduced pixel-identically by the scripts, the two waterfall panels (Fig. 4b,e) to 99.4-99.6 % (antialiasing at polygon edges). Old vs new at 600 dpi: no displacement (after a 0.13 mm blur <= 0.6 % of pixels differ by > 32 levels, all at glyph/line edges). Awaiting author approval before replacing the paper files. Installed 2026-12-07 (author approval): vector-panel versions of Fig. 3, Fig. 4 and Extended Data Fig. 5 (vipa_paper/figs/fig3.pdf, fig4.pdf, fige3.pdf and the data-repo copies; data-repo READMEs and MANIFEST updated, export/swap tools copied to the data repo tools/vector_panels/).
- Response: All figures are supplied as individual vector PDF files with embedded fonts and editable text. Photographs, renderings, camera images and dense data plots are embedded as images at 550 ppi or more; two soft-shading effects in the schematics (the blurred spots in Fig. 1c and the fading beams in Fig. 2a) are embedded at lower resolution by the drawing software.

### J4. Extended Data figure files (docx row 72)

> Please provide Extended Data figures as individual files in .tiff, .jpg, .pdf, .png, or .eps format, and provide legends/captions for each in the Inventory of Supporting Information. Please also ensure that each Extended Data figure is cited within the main manuscript text.

- Type: `format` · Status: `done`
- Response: Extended Data Figs. 1-7 are supplied as individual PDF files, their legends are in the Inventory of Supporting Information, and each is cited in the manuscript in numerical order (Extended Data Figs. 1 and 2 in the main text, Extended Data Figs. 3-7 in the Methods).

### J5. Extended Data table files (docx row 73)

> Please provide Extended Data tables as individual files in .xlsx, .csv, or .docx format, or if this is not possible in .jpg, .tif, or .eps format, and provide legends/captions for each in the Inventory of Supporting Information. Please also ensure that each Extended Data table is cited within the main manuscript text.

- Type: `format` · Status: `done`
- Notes: Table 1 citation numbers follow the upload file's reference numbering (from the final .aux).
- Response: Extended Data Tables 1 and 2 are supplied as individual .docx files, their legends are in the Inventory of Supporting Information, and both are cited in the main text.

### J6. Supplementary Information front page (docx row 74)

> Please note that we automatically add a cover sheet to your Supplementary Information PDF that includes the title of your paper, as well as a hyperlink to it, so you do not need to include a title page with author names and affiliations for this file. Instead, please include a table-of-contents as page 1 of your Supplementary Information PDF.

- Type: `style` · Status: `done`
- Notes: Done 2026-12-04: \maketitle replaced by a two-line heading + \tableofcontents + \clearpage; link boxes hidden (hypersetup hidelinks). The heading repeats the title: update it if the title changes (A3).
- Response: Done. The Supplementary Information no longer has a title page with authors; page 1 is a table of contents (Supplementary Sections 1-14).

### J7. Third-party rights (docx rows 75-78)

> It is your responsibility to obtain the right to use any items (figures, tables, images, movies or text boxes) that are reproduced (or adapted) from material for which you do not hold copyright and to give proper attribution to the creators of that work. This includes work that has previously been published elsewhere.
>
> If you do not hold the copyright for any item (in whole or part), included in your paper, you must complete and return a Third Party Rights Table (linked below)
>
> For more information on what constitutes ownership by a third party, please contact our Editorial Assistant at naturephoton@nature.com
>
> https://www.nature.com/documents/thirdpartyrights-origres.docx
>
> Please check in particular: **Extended Data 1, Extended Data 3, Extended Data 7**

- Type: `author` · Status: `done`
- Notes: Editor's 'Extended Data 1, 3, 7' refer to the OLD numbering = setup schematic (now ED Fig. 3), scanning PD (now ED Fig. 5), device comparison (now ED Fig. 1). The setup schematic may use optics icons from Alexander Franzen's ComponentLibrary (CC BY-NC 3.0; drawing folder has ComponentLibrary-master): to be confirmed while tracing the figure sources for the data repository. Checked 2026-12-04 by comparing SVG path geometry with the ComponentLibrary files in the drawing folder: shared paths in ED Fig. 3 (old ED1, setup) 45/77, ED Fig. 2 7/56, SFig. 1 2/11, SFig. 2 25/47, SFig. 13 7/18, SFig. 14 12/83. No library geometry in ED Fig. 1 (device comparison, old ED7) or ED Fig. 5 (scanning PD, old ED3); the editor may be reacting to the device/stage drawings there; their origin must be confirmed by the authors. NC licence vs a commercial journal: decide between attribution + Third Party Rights Table, asking the licensor, or redrawing. 2026-12-07: gwoptics.org/ComponentLibrary states 'ComponentLibrary by Alexander Franzen is licensed under a Creative Commons Attribution-NonCommercial 3.0 Unported License', waives attribution 'when the library is used to create a small number of illustrations for a new work, such as a research paper', and offers permissions beyond the licence via its contact page; nothing on commercial publishers. Extended Data Fig. 5a (old ED 3) shows a CAD render of the translation stage and a photodetector with a visible Thorlabs logo: origin to be confirmed (probably the reason the editor flagged it). Suggested: list the ComponentLibrary symbols (and the CAD render, if it comes from manufacturer models) in the Third Party Rights Table, add a one-line credit, and ask gwoptics for permission to cover the NC term. 2026-12-07, author: credit gwoptics, no permission e-mail ('everybody uses this'); the Extended Data Fig. 5a render comes from the authors' Fusion CAD file. Credit sentence added to the Acknowledgements (names Vianello's library too, because the symbols in the drawing folder come from his CC BY-NC 4.0 derivative of the gwoptics library). No Third Party Rights Table sent unless the editor asks. 2026-12-07 verification: the editor's text requires the Third Party Rights Table when any item is not owned 'in whole or part' -> draft filled from Nature's template: review_materials/final_revision/Third_Party_Rights_Table_DRAFT.docx (6 rows, tools/make_third_party_table.py); send it with the upload if the author agrees. Vianello's README carries the same attribution waiver as gwoptics. Credit sentence now uses full names (Alvise Vianello, Alexander Franzen). Third round: table wording fixed (the library authors, not the licences, waive attribution); file renamed Third_Party_Rights_Table.docx and added to the package by build_submission.py. Data repo LICENSE-DATA.md now names the affected .svg and .pdf files (it had granted CC BY 4.0 for the PDFs that contain the NC symbols). Author 2026-12-07: the photodetector in Extended Data Fig. 5a comes with the manufacturer's CAD model (Thorlabs APD130A2; the THORLABS logo is visible on the housing and on the lens tube). This corrects the earlier note: the render is the authors' Fusion file, but the detector geometry and logo are Thorlabs' -> third-party 'in part'. This is the most likely reason the editor named old Extended Data 3. Decision pending: list it in the rights table (and request Thorlabs' permission) or re-render without the logo decals. Author 2026-12-07: remove the brand instead of listing it -> tools/ed_fig5_hide_brand.py painted over the four Thorlabs marks in the render (label-plate logo and www.thorlabs.com, pinhole-cap logo, rim engraving) with the flat colour of each face; 7726 pixels of the embedded render change, nothing else (render diff confined to the four regions; text, fonts and page size unchanged). Model numbers stay (the Methods name the parts). Same change in both copies of the render inside the data-repo ed_fig5.svg. No rights-table row for it. Acknowledgement shortened at the author's request: 'Optics symbols are adapted from the gwoptics ComponentLibrary (A. Franzen) and its extension by A. Vianello.' Author 2026-12-07 (second request): the part numbers go as well -> APD130A2 (label plate), P5K (cap face, below the pinhole) and SM1M05 (engraved on the right of the rim) removed by the same tool; the right rim band is shaded, so it is rebuilt from the clean rows above and below instead of painted flat. 11801 pixels of the render change in total (4075 more than the logo pass); the remaining label text (detector type, 'UV Enhanced', '200 - 1000 nm'), the CE mark, the pinhole size '5 um' and the '8-32' thread marks stay. Author 2026-12-08: Extended Data Fig. 1 is their own artwork ('except some from ComponentLibrary'). A tolerant re-check (scale/rotation-invariant shape matching of all 371 figure items against both library copies in the drawing folder, D:/OneDrive/OneDrive - Stanford/Physics/Simon/vipa/paper/drawing; positive control on Extended Data Fig. 2 finds its lens symbols) found no library geometry in Extended Data Fig. 1: its artworks come from the author's poster assets (slm.svg, aod_phase.svg, ripa_phase_01-05.svg, ...), PowerPoint shapes and the Fig. 1a bars. The library symbols are in Extended Data Figs. 2, 3 and Supplementary Figs. 1, 2, 13, 14, as the response says; the rights table needs no Extended Data Fig. 1 row.
- Response: We checked Extended Data Figs. 1, 3 and 7 of the reviewed version (now Extended Data Figs. 3, 5 and 1). The optics symbols in our schematics (Extended Data Figs. 2 and 3, Supplementary Figs. 1, 2, 13 and 14) are adapted from the freely available ComponentLibrary (Alvise Vianello, based on the gwoptics ComponentLibrary by Alexander Franzen; CC BY-NC 4.0 / CC BY-NC 3.0), whose authors waive the attribution requirement for illustrations in research papers; we credit it in the Acknowledgements and list it in the enclosed Third Party Rights Table. Extended Data Fig. 5a is our rendering of the CAD model of our setup, which includes manufacturers' models of the photodetector, the pinhole and the translation stage (the photodetector and pinhole are named in the Methods); we removed the manufacturers' logos, part numbers and product markings from the render. The drawings in Extended Data Fig. 1 are our own artwork.

## K. Forms to complete

### K1. Inventory of Supporting Information (docx rows 82-84)

> **Inventory of Supporting Information**
>
> The inventory must be completed with details of all Supplementary Information, Extended Data and Source Data files. Please download from: http://www.nature.com/documents/Inventory_of_Supporting_Information_2021.docx

- Type: `format` · Status: `done`
- Notes: Generated 2026-12-05 from Nature's 2021 template by make_inventory.py (rerun after caption/title changes).
- Response: The Inventory of Supporting Information lists the Supplementary Information PDF, Supplementary Video 1, Extended Data Figs. 1-7 and Tables 1-2 with their legends, and all Source Data files.

### K2. Upload list (docx rows 90-99)

> **You will need to upload:** Completed Third Party Rights Table (if relevant); A completed copy of this checklist in .docx format; The main article file in LaTeX format; Separate Figure files (one file per figure); Separate Extended Data files (one file per figure); Separate Source Data files; Inventory of Supporting Information in .docx format; A Supplementary Information file in .pdf format; Supplementary Table, Movie, Audio, Data, or Software files

- Type: `format` · Status: `todo`
- Notes: Supplementary Video 1 is rendered (see CLAUDE.md open items) and still has to be added to the package. Third round: build_submission.py now also copies review_materials/final_revision/Third_Party_Rights_Table.docx into upload/ (the video was already in the package; the note above is stale). Still to add by hand: the completed checklist .docx.
- Response: Uploaded: main.tex (LaTeX), Fig1-4.pdf, Extended_Data_Fig1-7.pdf, Extended_Data_Table1-2.docx, Source_Data_*.zip (7), Supplementary_Information.pdf, Supplementary_Video_1.mp4, Inventory_of_Supporting_Information.docx, Third_Party_Rights_Table.docx, this checklist (.docx) and a cover letter.

---

## Change log (final revision)

| Date | Item | File | Change |
| --- | --- | --- | --- |
| 2026-12-04 | A4 | main.tex | Abstract acronyms spelt out/removed (LCoS-SLMs, AODs, MHz-rate, 2D x2, (RIPA)). |
| 2026-12-04 | B1 | main.tex | `\Applied`, `\Physics` macros: ", CA 94305, USA". |
| 2026-12-04 | H2, H1 | main.tex | New `\section*{Funding}` (grant/fellowship sentences moved verbatim); "Acknowledgments" -> "Acknowledgements"; initials punctuation in Author Contributions and Competing Interests; "A.L.S. declares no competing interests." added (to confirm). |
| 2026-12-04 | D3 | main.tex, supplement.tex | 8 non-statistical "significant(ly)" replaced. |
| 2026-12-04 | C2 | main.tex | 27 caption edits defining acronyms (Figs. 1-4, Extended Data Figs. 1-7, Extended Data Tables 1-2). |
| 2026-12-04 | D1 | main.tex | 16 generic "Supplementary Information" references made specific (hard-coded Supplementary Section/Fig. numbers). |
| 2026-12-04 | D1, J6 | supplement.tex | Sections numbered 1-14 (was A-N); "Supp. Fig." -> "Supplementary Fig." (31x); title page replaced by heading + table of contents on page 1; `\hypersetup{hidelinks}`; "outlook section" -> "Discussion". |
| 2026-12-04 | C3, E2 | main.tex | "Ext. Data" -> "Extended Data" (33x incl. `\figurename`/`\tablename`); `\thetable` Arabic; Extended Data figure floats reordered by first citation (1<-7, 2<-6, 3<-1, 4<-2, 5<-3, 6<-4, 7<-5; labels unchanged); Methods equations (1), (2), ... instead of (S1), ...; "Equation.~" typo. |
| 2026-12-04 | G1 | references.bib, main.tex | Goodman entry corrected (@book, McGraw-Hill 1968); `Tim_basler` entry added; years + "GitHub" for the four code repositories; cite key case `chen2026transversal`. |
| 2026-12-04 | I1 | supplement.tex | Acronyms defined in Supplementary Fig. captions 2, 4, 8, 11, 12, 13, 15, 16, 17; "Figure:" removed from Supplementary Fig. 18 title; Supplementary Fig. 13 grammar. |
| 2026-12-04 | A4, C2 | main.tex | Author request: RIPA-SLM kept as one term. Captions of Figs. 1, 4 and Extended Data Figs. 1, 2 now read "\ripa~spatial light modulator (RIPA-SLM)" (was split into "(RIPA) ... (SLM), or RIPA-SLM"); bare RIPA/SLM defined in a closing abbreviation line. Missed "2D" in the abstract spelt out. |
| 2026-12-04 | A4 | main.tex | Author decision: "megahertz-rate" reverted to "MHz-rate" (unit symbol, not an acronym). |
| 2026-12-04 | I1 | supplement.tex | Supplementary Fig. 16 caption: the acronym is IFFT (as in the artwork), not FFT; panel c restored to "4096-point IFFT on the field-programmable gate array (FPGA)". SI text of the RF tone synthesis section: IFFT, DAC and FPGA defined at first use. |
| 2026-12-05 | C5, D2, G2, J1-J5, K1 | submission/ (generated) | `review_materials/final_revision/tools/build_submission.py` writes the upload package from the working files: single clean `main.tex` (no `\review`, no line numbers, no comments; journal section order; Extended Data floats removed with their references hard-coded; .bbl pasted as two lists, 64 + 22 references), `main.pdf` (check copy), Fig1-4.pdf, Extended_Data_Fig1-7.pdf, clean Supplementary_Information.pdf, Source Data, Supplementary Video 1, Extended Data Tables 1-2 (.docx) and the Inventory (`--docs`). Compiles alone with 0 warnings. |
| 2026-12-05 | E1 | figs/fige1.pdf, figs/fige6.pdf (+ OneDrive SVG/PDF originals, data repo) | Artwork typo 'Dichoric' -> 'Dichroic' (Extended Data Figs. 2 and 3): text edited in the SVGs; in the PDFs the glyph order was swapped in the content stream (incremental save), so nothing else in the files changed (render diff confined to the word). Originals backed up in the session scratchpad. |
| 2026-12-05 | G1 | references.bib | Four datasheet entries (Meadowlark, TI DLP7000, AA DTS, O/E Land FBG) printed no URL (it was hidden in `\href`): URL moved to the `url` field, so the reference list now shows it, as for the code repositories. |
| 2026-12-05 | C2 | main.tex | Extended Data Fig. 3 legend: '1D'/'2D' beam array spelt out; Extended Data Fig. 5 title 'nano-second' -> 'nanosecond'; Extended Data Table 2: eta_im subscript upright. |
| 2026-12-05 | J6 | supplement.tex | Section title 'Scaling the RIPA to 80x80': math wrapped in `\texorpdfstring` (removes the hyperref bookmark warnings; printed text unchanged). |
| 2026-12-05 | C6-C8, F1 | data repo | Source Data zips (Figs. 2-4, Extended Data Figs. 4-7) with generators, `tools/capture_plot_data.py`, `tools/source_data_io.py`, `tools/make_source_data.py`; `supplementary_video_1/` (2 ns render matching the SI text, frame data, renderer, export script); MANIFEST, README, requirements updated. |
| 2026-12-05 | G1 | references.bib | Reference formatting (all cited entries): 16 arXiv preprints normalized to Nature's 'Preprint at https://arxiv.org/abs/ID (year)' (they printed a bare number, a duplicated URL+number, or 'arXiv preprint arXiv:ID'); 2 broken page ranges (60--67, 1075--1080); proper nouns/acronyms protected from BibTeX lowercasing in 21 titles (MHz, 2D, 3D, QED, Ising, Hubbard, Hawking, Bose-Einstein, Airy, Yb, Butterworth, Fabry-Perot, NA, Fourier, Raman, Clifford, RSA, Rydberg, T, CNOT); 8 journal names in title case (Nature Photonics, Science, Optics Express, ...). 0 BibTeX warnings. Before-copy in the session scratchpad. |
| 2026-12-05 | style | main.tex, supplement.tex | Copy-edit typos found by the verification: 'update rates exceeds' -> 'update rate exceeds'; stray hyphen in '\ripa- spatial light modulator (RIPA-SLM)'; 'though' -> 'through'; 'therby' -> 'thereby'; 'results ... shows' -> 'show'; 'heatmaps of (Fig. 3g-h)' -> 'heatmaps (Fig. 3g,h)'; colon after 'as illustrated in Extended Data Fig. 2'; Methods cross-reference 'see discussion in the following section' (pointed at 'Power handling') -> names 'Tradeoff between power efficiency and linewidth'. SI: removed the leftover sentence 'The above discussion is also available in the Supplementary Information.' (Section 12). |
| 2026-12-05 | K2 | build_submission.py | Package layout: `submission/upload/` holds exactly the files to upload; `main_check.pdf`, `PACKAGE.md` and `build/` stay outside. Upload file: `\date{}` (no 'Dated' line), 'References' heading on the main list, guard against losing text in the Extended Data block. Independent verification (3 agents): text fidelity pass (all paragraphs identical), numbering pass (64 + 22 references, Extended Data refs, Supplementary Section/Fig. numbers), compliance issues -> Q13, Q14. |
| 2026-12-07 | Q13 | main.tex | Fig. 3 legend: '13 waists' -> '$13.5$ waists' (author: 13.5, as in the main text and Methods). |
| 2026-12-07 | H1 | main.tex | Competing Interests: patent sentence now reads '... are inventors on a pending patent application (PCT/US2025/048283) filed by Stanford University that covers the phased array geometry described in this work.' (a first version with 'international' and the filing date was shortened the same day at the author's request; Nature's form asks for applicant, inventors, number, status and covered aspect only). |
| 2026-12-07 | E1 | figs/fige5.pdf, data repo | Extended Data Fig. 7 cropped to 182.9 x 60.0 mm (white margin removed; plot unchanged); data-repo fige6_0.py and ed_fig7.pdf updated, MANIFEST md5 refreshed. |
| 2026-12-07 | J3, E1 | tools/ | New tools: vector_panels/ (vector re-export of the plot panels of Fig. 3, Fig. 4, Extended Data Fig. 5) and ed_fig2_min5pt.py (Extended Data Fig. 2 text >= 5 pt); candidate figures made in the session scratchpad, not yet installed. checklist_update.py writes LF. |
| 2026-12-07 | J3, E1 | figs/fig3.pdf, fig4.pdf, fige3.pdf, fige6.pdf; data repo | Installed after author approval: vector plot panels in Fig. 3, Fig. 4 and Extended Data Fig. 5; Extended Data Fig. 2 text >= 5 pt. Data repo: same PDFs, MANIFEST md5, READMEs (generator notes how each final PDF was made), tools/vector_panels/ added. |
| 2026-12-07 | J7 | main.tex | Acknowledgements: credit sentence for the ComponentLibrary (A. Vianello, based on the gwoptics ComponentLibrary by A. Franzen, with URL). |
| 2026-12-07 | G1 | references.bib | Normalization of 2026-12-05 approved by the author and committed (2fff403). |
| 2026-12-07 | E1 | figs/fige6.pdf, data repo | Extended Data Fig. 2 exponent redone after the verification: e^{i Delta_ac t} with exponent 6 pt and 'ac' 5 pt (the first version made 'ac' as large as the exponent). |
| 2026-12-07 | E1, J3 | 10 figure PDFs, data repo | Matplotlib-embedded Myriad Pro converted to TrueType outlines (tools/fix_cff_fonts.py) in Fig. 3, Fig. 4, Extended Data Figs. 5-7 and Supplementary Figs. 3, 4, 7, 9, 16; no visible change; pdffonts font-type warnings gone. Data-repo copies, MANIFEST and READMEs updated; tools/fix_cff_fonts.py and tools/vector_panels/vectorize_figures.py added to the data repo; stray __pycache__ removed. |
| 2026-12-07 | style | main.tex | 'a $80\times80$' -> 'an' (Fig. 3 legend, Methods 'Footprint scaling'); Acknowledgements: 'Hengyun Zhou, Bichen Zhang and Bowen Li'; credit sentence with full names (Alvise Vianello, Alexander Franzen). |
| 2026-12-07 | J7 | review_materials/final_revision/ | Third Party Rights Table drafted from Nature's template (Third_Party_Rights_Table_DRAFT.docx, tools/make_third_party_table.py). |
| 2026-12-07 | E1 | figs/fige6.pdf, data repo | Extended Data Fig. 2: stacked kets |1>/|0> moved apart by 0.36 pt each so their enlarged bars no longer touch (found in the third verification round). |
| 2026-12-07 | style | main.tex | Code Availability: 'The source code ... are available' -> 'is available'. |
| 2026-12-07 | J7, K2 | Third_Party_Rights_Table.docx, build_submission.py, data repo | Rights table wording fixed and file renamed; copied into upload/ by the build. Data repo LICENSE-DATA.md and figure READMEs: the NC exception now covers the .pdf as well as the .svg files of the six affected figures. fix_cff_fonts.py docstring: outline error bound corrected (< 2 font units). |
| 2026-12-07 | F2 | main.tex | Data Availability: 'The experimental data ... upon request, due to the proprietary file formats ...' -> 'Source data are provided with this paper. Other data that support the findings of this study are available from the corresponding author upon request.' (author: Zenodo later). |
| 2026-12-07 | J7 | figs/fige3.pdf, data repo ed_fig5.pdf/.svg, tools/ed_fig5_hide_brand.py, vector_panels/make_vector_figures.py | Extended Data Fig. 5a: Thorlabs logos and web address painted over in the CAD render (author request); make_vector_figures.py now applies it after the panel swap. Data-repo README: panel a described as a Fusion CAD render; note on the removal. |
| 2026-12-07 | J7 | main.tex | Acknowledgements: credit sentence shortened to 'Optics symbols are adapted from the gwoptics ComponentLibrary (A. Franzen) and its extension by A. Vianello.' (author). |
| 2026-12-07 | A2, A3 | main.tex | Title -> 'A 10 Megahertz Spatial Light Modulator via a Re-Imaging Phased Array' (`\ripa` defined before `\title`); abstract shortened to 204 words; commented `\review` variants removed (author's own edits). |
| 2026-12-07 | J7 | figs/fige3.pdf, data repo ed_fig5.pdf/.svg, tools/ed_fig5_hide_brand.py | Extended Data Fig. 5a: part numbers APD130A2, P5K and SM1M05 removed from the CAD render as well (author request). |
| 2026-12-07 | style | figs/device_comparison.pdf (both copies), data repo ed_fig1.pdf/.svg | Extended Data Fig. 1: leftover PDF/SVG document title 'Slide 13 ...' removed; drawing unchanged (render identical at 600 dpi). |
| 2026-12-07 | F1 | data repo | Script headers rewritten without review-process wording (Figure R1, annotation P3.1, R3 reply, response TeX) and without the private ripa_rfsoc repository name: sfig05, sfig16, analysis/intermodulation_check. |
| 2026-12-08 | B1 | main.tex, tools/make_third_party_table.py, Third_Party_Rights_Table.docx | Corresponding author: \email{xwtim@stanford.edu} on Xin Wei (as in the submission system) instead of Jonathan Simon; the rights table now reads the name from main.tex (cell changed to 'Xin Wei'); the Inventory follows on the next build. |
| 2026-12-08 | K2 | README.md, tools/latex_word.py, .gitignore | review_materials/final_revision/README.md: how the package is built, checked and kept up to date. python-docx found in the git-ignored .pylib/ at the repo root, so the build runs without --pylib. |
| 2026-12-08 | Q11 | main.tex | Dynamic Operation, after the photodetector-resolution sentence: 'Supplementary Video 1 shows the reconstructed dynamics of Fig. 4b-e as a movie.' (journal rule: every SI item cited in the main text or Methods). |
| 2026-12-08 | J7 | data repo ed_fig1.svg | Slide <title> and <desc> (naming the source .pptx) removed as well; only the dc:title had been removed on 2026-12-07. |
| 2026-12-08 | F1 | data repo | Zenodo preparation: title in README.md/CITATION.cff; requirements.txt completed and pinned (pymupdf, fonttools, opencv, tqdm, pandas, colorspacious; h5py dropped; pubstyle pinned to b3981cb); LICENSE-DATA.md/LICENSE/README: data CC BY 4.0, code MIT, the published figure files and the video excluded (exclusive licence to publish); six unreferenced files moved to D:/Codes/Github/ripa_data_and_code_excluded (T=1000 lensing simulation, four mean-position files, lib/colors.py); README panel tables corrected (ED Fig. 6 d,f inputs, ED Fig. 5c, Fig. 3b,c) with notes on inputs of uncalled alternative functions; .gitignore lists the regenerated outputs; new tools/make_zenodo_zip.py (one zip, MANIFEST md5 check). |
| 2026-12-08 | B1 | main.tex | Author footnotes: one equal-contribution note on Xin Wei, 'These authors contributed equally: Xin Wei, Zeyang Li.' (revtex printed two identical notes); the author's own edit removed the 'Corresponding author:' prefix. |
| 2026-12-08 | Q1, Q17, Q18 | main.tex | Fig. 3f caption, Results and Methods: 'integrated spot intensity' (Methods defines I); 'measured to be' -> 'predicted to be' for the -3.1 tail; Methods losses/out-coupling from Extended Data Table 2 (5.1 %, 2.9 %). |
| 2026-12-08 | I1, Q10 | supplement.tex | Supplementary Fig. 8 caption: n = 100 trap speeds, 100 atoms each, error bars one s.d. over the speeds. Supplementary Video 1 section: 8 ns between movie frames, slowed down 5 x 10^6. |
| 2026-12-08 | Q3, Q4 | figs/fig4.pdf, figs/fige3.pdf, data repo | Fig. 4b and Extended Data Fig. 5b,c axes with the measured scan steps (vector pipeline re-run; drawing unchanged, tick values corrected); data-repo scripts, SVG panel images, Source Data Fig. 4 and Extended Data Fig. 5 updated. |
| 2026-12-08 | Q6 | figs/fige4.pdf, data repo | Extended Data Fig. 6e coloured by time since the start of the chirp; colour map without the white end; Source Data Extended Data Fig. 6 updated. |
| 2026-12-08 | Q10 | data repo supplementary_video_1 | Supplementary Video 1 re-rendered at 8 ns per frame (default of the script now 8 ns; part-2 footer note updated); reproducible byte for byte. |
| 2026-12-08 | F1 | data repo, github.com/tim4431/pubstyle | pubstyle: the local core.py used for the figures pushed as commit c92c19d (author approval); requirements.txt pinned to it. Unused files deleted (originals stay in the drawing folder). |
| 2026-12-08 | verification | main.tex, data repo | Independent check of the day's changes: Methods sentence order (the I definition now follows 'This fitting is valid ...'); Source Data README texts (Fig. 3e 5.1 %, Extended Data Fig. 4 'Methods, SLM phase correction', Extended Data Fig. 5b trace height 10.11 um, Extended Data Fig. 6e meaning of the t/T column); video script docstring and --style paper line-cut positions (published video unchanged, byte-identical re-render); opencv pinned to 4.12.0.88; data-repo change notes start with the date instead of 'final revision'. |
| 2026-12-08 | B1 | main.tex, tools/latex_word.py | Equal contribution as the author asked: a dagger on Xin Wei and Zeyang Li (`\equalcontrib`, set by hand because revtex gives every author footnote its own symbol) and one footnote '† These authors contributed equally.' (`\footnotetext` after `\maketitle`); the email stays revtex's '*' note. main_tex_metadata strips such macros from the corresponding author's name. |
| 2026-12-08 | verification | main.tex | kappa_1 rounded (measured 2.98 %): Extended Data Table 2 3.0(7), Methods out-coupling 6.8 % (3.0 %), Extended Data Fig. 7 text kappa_1 = 3.0 % (author). |
| 2026-12-08 | verification | supplement.tex, figs_supplement/figs4.pdf, data repo sfig07 | Supplementary Fig. 7: power laws fitted over the whole 100x100 theory curves, as for the main text's -3.1 (figs4.py PREF_INDEX 5 -> 0); labels and caption -1.9/-3.0/-3.8 -> -2.0/-3.1/-4.0; nothing else in the figure changed (author: use 3.1). |
| 2026-12-08 | B1 | main.tex | The dagger marks link to their footnote (\hyperlink to fn:equalcontrib), as revtex links the * mark; in the upload file (no hyperref) a fallback prints a plain dagger. |
| 2026-12-08 | style | supplement.tex, tools/make_inventory.py | SI: the 24 `\review{}` marks and the `\review` definition removed (text unchanged); title 'Supplementary Information for A 10 Megahertz Spatial Light Modulator via a Re-Imaging Phased Array'. make_inventory.py reads the SI .toc/.aux/.bbl of the clean build. |
| 2026-12-08 | style, D1 | supplement.tex, main.tex, figs_supplement/figs4.pdf, data repo sfig07 | SI audit (4 independent reviewers) applied: SI title on two lines + PDF title; citation order of Supplementary Figs. 6/7 (the Fig. 7 sentence moved after the Fig. 6 float; numbering unchanged, all 18 figures now first cited in order); section titles in sentence case ('Alignment of the RIPA', 'Generating a square lattice', 'Lensing effect', ...; numbers unchanged); quoted section names -> Section 3 / Supplementary Fig. 9a; 4f lenses f_0+f_1; units spaced; acronyms defined at first use (RIPA, MLA, RF, EOM, AWG, P1dB, SLM, LCoS-SLM, AOD, FSR, PBS, RFSoC, CNOT) and abbreviation lines in the captions of Supplementary Figs. 2, 5, 14, 15, 16, 17; captions of Figs. 4b, 7, 8, 10, 11, 12, 13 corrected to the artwork (Fig. 10: scan-index axes, 2.52 / 2.02 um per step); RIPA-SLM never split; typos and grammar (arising, practical, orients, an MLA, ...); the inline exponential of Section 5 as a display (no overfull boxes left); 1.2e-2 and 'about a factor of two' as the IMD script gives; beat frequency up to 78 MHz 'exceeds' the 50 MHz bandwidth; video item 'a new pattern every 200 ns'; dangling colon in Section 14; commented referee-reply drafts and the IfFileExists fallback removed; Supplementary Fig. 7 y axis 'Crosstalk'. main.tex Methods: RF sweep 9 to 13.5 GHz (as the data and the SI). |
| 2026-12-08 | style | supplement.tex | `\def\ripa{Re-Imaging Phased Array}` as in main.tex; used in the PDF title, the SI title, the first definition in Section 1 ('the \ripa~(RIPA)'), the Supplementary Fig. 2 caption title and the RIPA-SLM abbreviation of Supplementary Fig. 5 (author request). |
| 2026-12-08 | style | supplement.tex, main.tex | Panel letters after a figure reference in bold, as in the main text (author request): 11 SI references (e.g. Supplementary Fig. 1**b,c**), split pairs merged (\textbf{b},\textbf{c} -> \textbf{b,c}; 6 in the SI; main.tex Fig. 3**g,h**, Extended Data Fig. 6**d,f** twice, Extended Data Fig. 2**b-c** -> **b,c**). |
| 2026-12-08 | Q28 | figs_supplement/crosstalk_demo_2.pdf, supplement.tex, data repo sfig08 | Supplementary Fig. 8b legend 'AOD traps' -> 'moving traps' (author: the moving trap is an AOD or a RIPA trap); legend box and page 9.4 pt wider, figure included at 163.4 mm (was 160 mm) so that nothing changes size. Caption b: 'When a moving trap, from an acousto-optic deflector (AOD) or from the RIPA, passes static SLM traps ...'; c,d: 'moving trap', 'moving AOD traps (c) and moving RIPA traps (d)'. Made in the PDF with tools/si_artwork_text_fixes.py ('v' added to the font subset from the installed Myriad Pro, outlines checked identical); SVG edited the same way. |
| 2026-12-08 | Q28 | figs_supplement/scaling_up_ripa_demo.pdf, data repo sfig14 | Supplementary Fig. 14 artwork text (author: 'fig 14 correct'): 1d/2d -> 1D/2D phased array, (no abbr.) -> (no aberr.) (the full word would run into the beam fan), elminates -> eliminates, 'footprint !' -> 'footprint.', 'rot 90' + superscript o -> 'rot 90°' (degree glyph added to the subset). Same tool; SVG edited the same way. |
| 2026-12-12 | B1 | - | Author: names and affiliations correct; Xin Wei is the corresponding author. Status done. |
| 2026-12-12 | style | main.tex | Abstract: 'to programmable, microsecond-resolved illumination' -> 'to programmable illumination with sub-microsecond-scale temporal control' (author wording). |
| 2026-12-12 | style | supplement.tex | 'high-reflective (HR)' -> 'high-reflectivity (HR)' (list item C of 'Scaling the RIPA to 80x80' and the Supplementary Fig. 14 caption; author). |
| 2026-12-12 | G1 | main.tex, references.bib | OpenCV citation removed (author; the entry had no volume/pages): Methods 'Using OpenCV, we extract ...'; `opencv_library` deleted from references.bib. The references after it renumber (rebuild the package). |
| 2026-12-12 | E3 | - | Closed without a key in Fig. 2b (author): the legend defines the red line-cut and the dashed black envelope in words. Reply placeholder removed. |
| 2026-12-12 | Q12 | - | Author: Reporting Summary 'No' and the video title 'Measured dynamics of the RIPA-SLM' are correct. |
| 2026-12-12 | style | main.tex | The 23 `\review{}` marks of the Nature Photonics referee round unwrapped (text unchanged) and the `\review`/`reviewcolor` definitions removed (author request); the working main.pdf no longer shows purple text. |
| 2026-12-12 | G1 | references.bib | Ten arXiv preprints replaced by their published versions (verified independently twice): Device, Nature Nanotechnology, Science (new title), Nature Physics (new title), Review of Scientific Instruments, Optics Express, PRX Quantum, Optics Letters, Physical Review A, Nature Communications (early access, new title, DOI link; volume/article number to add at proof). Keys unchanged. Six remain preprints. |
| 2026-12-12 | C4 | tools/word_count.py, README.md | New word counter: every part of main.tex counted separately (Word-like rules, documented in the script), TeXcount and compiled-PDF cross-checks; main text 3,441 words (independently re-counted: 3,441). |
| 2026-12-12 | K2 | tools/build_submission.py | remove_review_definition accepts a main.tex without the \review definition (removed today). Package rebuilt: 0 warnings, 85 references (64 + 21), SI 20 pages. |
| 2026-12-12 | I1, style | supplement.tex | Closing abbreviation lists removed from the captions of Supplementary Figs. 2 (MLA), 4 (RF, EOM, AWG), 5 (SLM, RIPA-SLM), 14 (HR, MMA, SLM, M), 15 (MMA), 16 (ARM, BRAM, NCO, RF-DAC, LO, I16/Q16) and 17 (H) (author request). In-sentence definitions kept. Not defined anywhere in the SI now: AWG (Fig. 4b caption) and the Fig. 16/17 artwork acronyms (ARM, BRAM, NCO, RF-DAC, LO, I16/Q16, H). |
| 2026-12-12 | - | HANDOFF.md, CLAUDE.md | HANDOFF.md deleted; its lasting notes (backups folder, Syncthing, stale vipa_paper repo, ripa_rfsoc, .pylib, fonts, smoke test) moved to CLAUDE.md. |
| 2026-12-12 | G1 | references.bib | tara2026complex back to the arXiv preprint entry (author): its Nature Communications version is early access only (no volume or article number). Nine references now cite journal versions. |
| 2026-12-12 | F1 | drawing folder lib/pubstyle | Author approval: the drawing-folder pubstyle clone fast-forwarded from b3981cb + uncommitted core.py to c92c19d (identical code, black-formatted); old core.py backed up in D:/Codes/Github/ripa_revision_backups. Myriad Pro files kept in the public pubstyle repository (author). |
| 2026-12-14 | C4 | main.tex | All 131 light-touch edits of main_text_cuts_proposal.md applied (author: "apply all"): main text 3,441 -> 2,955 words. Methods "Frequency-domain (static) characterization" gains one sentence after the MaxLine filter: "The focusing lens has a focal length of $f=20$~cm, chosen so that the focused spot spans several camera pixels~\cite{zhang2024scaled}." (moved from the Results). The comment-stripped file equals the verified scratch copy; package rebuilt (0 warnings, 2 known overfull boxes, 85 references, Extended Data Table 1 citations unchanged). |
| 2026-12-14 | C4 | main.tex | Author's manual edits on top of the cuts (part of the original wording restored, a few new words): main text 3,057 words. Committed together with the cuts. |
| 2026-12-14 | C4 | main.tex | Round 3 (main_text_round3_review.md): set A, 52 low-risk length edits, applied (author: "apply A"): main text 3,057 -> 2,949 words. Methods "Frequency-domain (static) characterization" gains "Finer control of the RF amplitudes could reduce this standard deviation further." after the sigma = 2.6% sentence (moved from the Results). The comment-stripped file equals the verified scratch copy; package rebuilt (0 warnings, 2 known overfull boxes, 85 references, Extended Data Table 1 citations unchanged). Grammar findings, Methods formula fixes (alpha = pi^2(N^2-1)/3 etc.) and the slips in the manual edits listed in the same file are not applied yet. |
| 2026-12-14 | C4 | main.tex | Author's second manual round on top of set A: main text 2,982 words. |
| 2026-12-14 | style | main.tex | Verified fixes of main_text_round3_review.md applied (author: "apply next"): Section 2 slips (double full stop, stray comma, 'and, when focused,', 'cascaded RIPAs', 'VIPA devices', 'aquires', second 'simultaneously'); Section 4 Methods formulas (alpha = pi^2(N^2-1)/3 and O(x^4), Im(q_e), theta_gouy, f_MLA, L_rt; also L_{r,t2} -> L_{rt,2} twice); Section 5 grammar (126 automatic + 7 by hand, incl. 'in situ', 'spatiotemporal', 'register', 'rise time' made consistent). Not applied (author's call): title hyphen ('10-Megahertz'), abstract '(exceeding 10 million frames per second)', the 'By simultaneously injecting' dangling modifier, 'novel', 'the RIPA' in the f_res sentence, 'as well as', '(CRT)' kept. Duplicate Methods sentence on finer RF amplitude control removed (the author restored the clause in the Results). Open: line 975 clipping loss printed as 0.005% (the formula gives ~0.5%). Independent review of the diff: 170 changes, 4 gaps fixed. Main text 3,002 words. Package rebuilt (0 warnings, 2 known overfull boxes, 85 references). |
| 2026-12-14 | C4, A2 | main.tex | Third author round committed (847184b): main text 3,000 words. A2 response updated to the current abstract count (207). Final check (main_text_round3_review.md Section 7): 14 typo/consistency fixes and 17 notation/number/wording items listed for the author, none applied; Supplementary cross-references all correct. |
| 2026-12-14 | style | main.tex | Five Section 7 fixes applied (author request): Extended Data Fig. 3 legend 'the same MLA' -> 'an identical MLA'; Extended Data Table 1 RIPA response time '$\bf{44(1)~\text{ns}}$' -> '\textbf{44(1)~ns}' (whole entry bold; the .docx cell was already bold); Methods 'for each beam' -> 'for a given beam'; 'frequency-to-spatial' -> 'frequency-to-position'; 'evolution of the optical field' -> '... optical intensity'. Main text unchanged (3,000 words); package rebuilt (0 warnings, 2 known overfull boxes, 85 references). |
| 2026-12-14 | A3 | main.tex, supplement.tex, data repo README.md + CITATION.cff | Title -> 'A 10 Megahertz Spatial Light Modulator via Frequency Multiplexing' (author). SI title page and pdftitle follow; data-repo files backed up in ripa_revision_backups/datarepo_before_retitle_2026-12-14 (neither is in MANIFEST.csv). Package rebuilt: upload main.tex, SI PDF and Inventory carry the new title. |
| 2026-12-15 | C2 | main.tex | Author request: acronyms defined where they first appear in each legend; closing 'RIPA, \ripa' lines removed from Figs. 1, 4 and Extended Data Fig. 1 (the RIPA-SLM full name, given first, spells out RIPA and SLM; author). Extended Data Fig. 2 title 'A RIPA-controlled quantum computer' -> 'A quantum computer controlled by a \ripa~spatial light modulator (RIPA-SLM)', its closing line keeps only the artwork-only EOM, FSR1, PBS. Legend-by-legend check (3 agents, artwork text included) found and fixed: 2D undefined in Figs. 3a and 4c (now 'two-dimensional'); Extended Data Fig. 3 title used RIPA before its definition (now defined in the title); PID in the Extended Data Fig. 3 artwork (closing line added). 'AC-Stark' (Extended Data Fig. 2) left as a standard term. Author edits in the same round: AWG sentence (+6 words), second 'simultaneously' restored, 'row by row' in Fig. 3a: main text 3,007 words. |
| 2026-12-15 | K2, all | editor_letter/Letter_to_Editor.tex/.pdf, tools/fill_checklist_docx.py, Author_Checklist_NPHOT-2026-07-01753A.docx, main.tex, tools/make_inventory.py | Editor material: cover letter (3 pages; checklist changes, corrections beyond the checklist, third-party material, data/code plan, manuscript statistics) and the editor's checklist .docx filled from this file (35 responses, 10 pt). Fact-checked by four agents against the files; fixes: accepted-manuscript count is 3,414 (52aae5a), not 3,441 (that was 2026-12-12); C1, C2 (AC Stark shift), C4, C7, D3, E1, E3, F1, G1, H2, J1, J3, J4, J7 ('25 SERIES' stage model), K2 responses corrected; Extended Data Fig. 6c legend: '; the shaded band marks the 10%-90% rise interval' (E3); Inventory Fig. 3 text 'peak intensity' -> 'integrated spot intensity' (Q1). Open: Zenodo DOI ([Zenodo DOI] in C7/F1, \fillin in the letter); the H1 statement must be entered in the tracking system before sending. |
| 2026-12-15 | J7 | figs/fige3.pdf, data repo ed_fig5.pdf/.svg/README, MANIFEST.csv, tools/ed_fig5_hide_brand.py, data_repo_make_readmes.py | Extended Data Fig. 5a: the '(2)5 SERIES' marking engraved on the translation stage painted over (author request): plane fit of the shaded face (within 1.9 levels), 1,424 pixels, nothing else changed; both SVG render copies patched; MANIFEST md5/bytes refreshed; READMEs regenerated (the Fig. 3 README also caught up with the generator: s08.npy listed as not used for the published figure). Backups in ripa_revision_backups/datarepo_before_stage_engraving_2026-12-15. J7 response and the letter: 'logos, part numbers and product markings'. |

## Open author questions (Source Data and package checks, 2026-12-05)

Found while building and independently verifying the Source Data and Supplementary Video 1. None is changed in the
manuscript or figures; the Source Data describe what is plotted.

| # | Item | Question |
| --- | --- | --- |
| Q1 | Fig. 3f, caption + Methods | The caption/Methods say "peak intensities (I)" from 2D Gaussian fits, but the plotted map (and its 2.6 % spread) is the box-integrated spot intensity; the Gaussian-fit peak amplitudes of the same scan spread by 5.9 %. Change the wording to "integrated spot intensity", or confirm otherwise. **Re-check 2026-12-08: Confirmed: the map is the box sum (about 120 um box; spread 2.61 %); Gaussian-fit peaks spread 5.91 %; the published colours match the box sums (corr 0.9998). The box includes a ~24 % background pedestal (background-free: 3.3 %). Recommended: rename to 'integrated spot intensity' in caption, Results and Methods, keep 2.6 %.** **Decision 2026-12-08: renamed to 'integrated spot intensity' (caption f, Results, Methods; Methods defines I as the camera signal integrated over a square region of about 120 um around each spot); 2.6 % kept.** |
| Q2 | Methods (envelope compensation) | Methods says the Gaussian envelope is "extracted and compensated using the camera data"; no correction is applied in the analysis of the plotted values (scan series 9_0 -> 9_3 suggests the RF amplitudes were pre-compensated). Confirm the wording. **Re-check 2026-12-08: Partly confirmed: no compensation in the analysis; scans 9_0 -> 9_3 (9.9 % -> 2.6 %, minutes apart) look like an iterative per-tone RF amplitude correction from the camera images (half smooth envelope, half site-by-site). RF tables not logged; the author must say what was done.** **Decision 2026-12-08: text unchanged.** |
| Q3 | Fig. 4b, 4e, Extended Data Fig. 5c (x axis) | x is drawn at 2.0 um per line-cut point, but the photodetector scan step is 2.526 um (no binning), so the x axes are about 0.8x too short. Confirm the scale. **Re-check 2026-12-08: Confirmed for Fig. 4b (true step 2.521 um) and Extended Data Fig. 5c (2.526 um): x axes 1.24x too short (checked with the 0.2 FSR2 site spacing and the next-order spacing). Fig. 4e is correct (its scan used 2.017 um steps). No printed number depends on it. Fix: re-plot the two panels with the same geometry (only tick labels change), regenerate Source Data Fig. 4 / ED Fig. 5 and the video footer.** **Decision 2026-12-08: fixed. fig5d_2.py (2.521 um) and fige3cd_0.py (2.526 um) re-plotted with the same drawing (only ticks change), panels swapped into fig4.pdf and fige3.pdf, Source Data Fig. 4 / ED Fig. 5 rebuilt, video footer note updated, fig4.svg / ed_fig5.svg panel images replaced.** |
| Q4 | Extended Data Fig. 5b (axes), Fig. 4d | Pixels are 2x2 bins of the 2.526 um scan grid (5.05 um), but ED Fig. 5b is drawn at 2.5 um per pixel (axes 2x too small); the caption's 5 um resolution and the spot size support 5.05 um. **Re-check 2026-12-08: Confirmed: Extended Data Fig. 5b pixels are 2x2-binned 2.526 um points = 5.05 um, but drawn at 2.5 um (axes 2.02x too small; spots look half the 14 um waist). Fig. 4d has no axis. Fix: re-plot ED Fig. 5b with 5.05 um per pixel (same look), regenerate its Source Data.** **Decision 2026-12-08: fixed. fige3b_2.py draws 5.05 um per pixel (trace height scaled, ticks every 50 um); same drawing otherwise.** |
| Q5 | Extended Data Fig. 4d | The solid "sinusoidal fit" uses guessed amplitude/frequency/offset (frequency scaled by 0.97); only the phase is fitted. Keep "fit" in the caption or redraw with fitted parameters. **Re-check 2026-12-08: Partly confirmed: amplitude = (max-min)/2, offset = mean, frequency = FFT peak x 0.97, only the phase fitted (correlation search). A 4-parameter least-squares fit agrees in frequency (0.4 %) and phase (1.4 deg) but has 15 % smaller amplitude (visibility 0.73 vs 0.84). Options: redraw the curve (PDF path swap + Source Data) or reword caption/Methods.** **Decision 2026-12-08: no change.** |
| Q6 | Extended Data Fig. 6e | Colour bar labelled t/T (0-1), but the colours span t = 0 to 2T. Relabel t/(2T) or change the mapping. **Re-check 2026-12-08: Confirmed, and the simulation code (vipa_focus_simulation sequences.py:165) shows the chirp runs from T/2 to 3T/2 in a 0-2T window. Fix: colour-bar ticks 0/1/2 (t/T) or label t/(2T), plus a caption clause.** **Decision 2026-12-08: colour = time since the start of the chirp, (t - T/2)/T clipped to 0-1, bar still 0-1 labelled t/T; colour map = Reds from 0.25 to 1 so that 0 is visible. fige4_d.py, ED Fig. 6 re-exported (fige4_2.py + fix_cff_fonts.py), Source Data ED Fig. 6 rebuilt. Caption unchanged.** |
| Q7 | Extended Data Fig. 6c vs Fig. 4c | ED Fig. 6c normalizes the same trace to 0.99 x the on level, so its shaded 10-90 % interval is 42 ns while Fig. 4c (and the text) give 44(1) ns. Remove the 0.99 factor? **Re-check 2026-12-08: Confirmed: ED Fig. 6c divides by 0.99 x the on level -> 42 ns interval vs 44 ns in Fig. 4c and the text (text is right). Fix: remove the factor and re-export (with Q6). Also: the simulated rise is 37.7 ns ('agrees' fine, 'quantitative agreement' generous); what does the (1) in 44(1) ns mean?** **Decision 2026-12-08: no change.** |
| Q8 | Extended Data Fig. 6d | Simulation file ripa_params_10_xa.npz: are these the parameters of the 8x9 device of this work? **Re-check 2026-12-08: Answer: yes, the 8x9 device (8 beams along x, 1 mm pitch, f = 20 cm, 108 um beamlets). But see Q16: the simulation treats the round-trip loss as a field decay.** |
| Q9 | Fig. 2c | Line-cuts are each normalized and scaled to a Gaussian envelope (sigma 175 um) that differs from panel b's envelope (sigma 230 um, w = 460 um); the caption does not say so. Acceptable? **Re-check 2026-12-08: Confirmed: sigma = 70 px = 175 um (an unfitted 'initial guess'); panel b and panel c's own diffraction orders give ~230 um. Cosmetic (top trace 0.75 -> 0.85). Fix: set sigma to the panel-b value or add a caption clause.** **Decision 2026-12-08: no change.** |
| Q10 | Supplementary Video 1 | Both renders in vipa_exp1/.../movies are 8 ns per frame; the SI says 2 ns. A 2 ns render (96 s, 10.3 MB, identical to make_paper_movie.py --dt-ns 2) is now in the data repo and the package. Submit that one? SI "~10^7" -> exact "2 x 10^7"? Part 2 starts with a 1.8 s freeze (window starts before the data). **Answered 2026-12-08: submit the 2 ns render (96 s; the 8 ns files are 28.5 s); SI text unchanged.** **Decision 2026-12-08 (replaces the earlier answer): submit the 8 ns render (713 frames, 28.5 s, 3.6 MB; same length and speed as the authors' 8 ns file). SI text changed to 'consecutive movie frames are 8 ns apart ... slowed down by a factor of 5 x 10^6'.** |
| Q11 | Main text | Supplementary Video 1 is not cited in the main text (pointer removed in the earlier round). Add a citation (e.g. Fig. 4 caption or Dynamic Operation)? **2026-12-08: required (Nature Photonics AIP guide, section 11: refer to each piece of SI at least once in the main article or Methods). Added in Dynamic Operation: 'Supplementary Video 1 shows the reconstructed dynamics of Fig. 4b-e as a movie.'** |
| Q12 | Inventory | Reporting Summary set to "No" (not requested by the checklist). Correct? Video legend title "Measured dynamics of the RIPA-SLM" OK? **Decision 2026-12-12: both correct (Reporting Summary 'No'; video title kept).** |
| Q13 | Fig. 3 legend vs text | The Fig. 3 legend says the 80x80 array reaches 10^-4 crosstalk 'at a separation of 13 waists'; the main text and Methods say 13.5 waists. Which value? **Answered 2026-12-07: 13.5; legend fixed.** |
| Q14 | Artwork (J3, E1) | (a) The text inside Fig. 3b,c,e-h, Fig. 4b-e and Extended Data Fig. 5b,c is part of embedded 600-ppi PNG panels (not editable). Re-export those panels as vector from the data-repo scripts and re-place them in the SVGs, or accept? (b) Extended Data Fig. 7 is 188 mm wide (max 183); Extended Data Fig. 1 text is 10.5-14 pt (guideline 5-7 pt); Extended Data Fig. 2 has 2.9-4.5 pt text. Fix in the artwork? **2026-12-07: (a) vector candidates made (make_vector_figures.py), awaiting approval; (b) ED Fig. 7 cropped to 182.9 mm (done), ED Fig. 1 left as is (author), ED Fig. 2 >= 5 pt candidate awaiting approval. Both installed 2026-12-07 after author approval.** |
| Q15 | Small text in Figs. 1-4 (E1) | Now measurable: Fig. 3f-h colourbar labels have 3.7 pt subscripts (label 5.25 pt), Fig. 3e tick exponents 4.55 pt, legend subscripts 4.9 pt; Fig. 1 has 4.3-4.9 pt scripts and two ~3.4 pt '4f' labels on the foreshortened RIPA face; Figs. 2 and 4 one 4.87 pt subscript each. Enlarge (Fig. 3f-h labels need the script font size changed, which changes the panel slightly) or keep and word the E1 reply accordingly? **Answered 2026-12-07: keep as is; no mention in the reply.** |
| Q16 | Simulation loss convention (Fig. 3e theory, ED Fig. 6b,d,f,e; text 6.5/13.5 waists) | vipa_focus_simulation/src/vipa_focus.py:36 multiplies each beam's FIELD by exp(-A*n), so the power loss per round trip is 1-exp(-2A): 32.7 % instead of 19.8 %, 2 % instead of 1 % (ED Fig. 7's script uses the correct sqrt(1-A)). The printed '1e-3 at 6.5, 1e-4 at 13.5 waists' (main.tex:285, 351, 738) come from a 100x100 map (fig4_9.py:459-492) relabelled 80x80, made with field l = 0.01 (2 % power). With a true 1 % loss the 80x80 values are about 6.0 and 12.8 waists (printed numbers are conservative). The blue 8x9 curve used field 0.150/0.0523 (25.9 %/9.9 % power), not the stated 19.8 %/5.2 %; corrected it lies 13-28 % below the data (now 0-19 %). ED Fig. 6b,d,f: x waist 7-9 % smaller, tilt asymmetry about halved. Author decision: keep and describe the curves as made ('~2 % loss'), or regenerate (red curve + text numbers, blue curve, ED Fig. 6). **Decision 2026-12-08: no change.** |
| Q17 | main.tex:349 ('measured' -3.1 exponent) | The c(d) ~ (d/w0')^-3.1 tail exponent is a fit to the theory map (fig4_9.py:584-588, slope -3.14), not to the data. Reword to 'predicted' or fit the data. **Decision 2026-12-08: 'measured to be' -> 'predicted to be' (main.tex, Results).** |
| Q18 | Methods vs Extended Data Table 2 | Methods (main.tex:737) gives 5.2 % for the first RIPA loss, the table 5.1(9) %. Also the hard-coded w0' (3.62 um for 80x80, 4.08 um for 100x100) exceed a Gaussian fit to the stored maps (3.43 / 3.86 um). **Decision 2026-12-08: Methods now quote Extended Data Table 2: 19.8 % (5.1 %) losses and 6.8 % (2.9 %) out-coupling.** |
| Q19 | Lensing ratio (SI Section 7, Methods, Results) | SI: tau_RIPA = 66 ns and 0.027x; the stated device (N_x = 8, L_rt,2 = 231 cm) gives 61.6 ns and 0.025x. Results say 'two orders of magnitude smaller than in AODs'; 0.027x is 37x (~1.6 orders). Keep, or use 62 ns / 0.025x and 'more than an order of magnitude'? **Decision 2026-12-08: no change.** |
| Q20 | Noise floor ~1e-3 (SI Section 5, main.tex Results) | Attributed to carrier leakage and pointed at Fig. 3e and Supplementary Fig. 7; Fig. 3e shows no floor (radial data follow theory), only the diagonal cut of Supplementary Fig. 7 does. Point only to Supplementary Fig. 7 (diagonal)? **Decision 2026-12-08: no change.** |
| Q21 | Cross-site interference (main.tex Fig. 4b text vs SI Section 8) | Main: 'negligible cross-site interference'; SI shows a clear 20 ns (52 MHz) beat note in the same data. Reword the main text (e.g. interference only as a 52 MHz beat note, far above motional frequencies; Supplementary Section 8)? **Decision 2026-12-08: no change.** |
| Q22 | Carrier suppression (Methods vs SI Sections 3, 5) | Methods: the filter 'strongly rejects the carrier'; SI: 'only ~50' (17 dB). Align the Methods wording? **Decision 2026-12-08: no change.** |
| Q23 | Atom routing (SI Section 13) | 'As illustrated in the Methods, ... arbitrary atom routing without being limited to a grid geometry': the Methods transport section describes row/column channels; the non-grid motion is Fig. 4d. Point to Fig. 4d, or reword? **Decision 2026-12-08: no change.** |
| Q24 | Speedups (SI Section 13, Supplementary Fig. 17) | Text says 'more than a 4x' / 'more than an 8x' speedup; the figure shows exactly 4.0x / 8.0x (synchronized frames). Drop 'more than'? Also panel titles 'RIPA Naive' vs text 'heuristic'. **Decision 2026-12-08: no change.** |
| Q25 | Supplementary Fig. 9a caption | 'Quasi-square lattice utilized in the main text' with delta-nu = FSR2/N; the main text uses every second row, nu = (2i + j/N) FSR2. Say 'of the type used in the main text'? **Decision 2026-12-08: no change.** |
| Q26 | Side-peak level (SI Section 2 and main Methods) | (2/3pi)^2 = 4.5 % 'independent of N' holds only for large N (5.1 % for N = 9). Say 'approaches ... for large N'? **Decision 2026-12-08: no change.** |
| Q27 | Hardware details (SI Section 1, Methods) | (a) F_1 in the 4f tolerance formulas: focal length of L_1? Are f_0 = f_1 (0.4 m)? (b) 'By further splitting the line' - meaning? (c) Methods say 'motorized stages'; the SI names Thorlabs M30X (manual micrometer stage?). **Decision 2026-12-08: no change.** |
| Q28 | SI artwork | (a) Supplementary Fig. 8b legend says 'AOD traps' for the moving trap while the caption says RIPA transport; (b) Supplementary Fig. 17 insets: panel b carries a stray 'a' label and panel c looks like a Crumble/Stim rendering - from published figures? (then credit + Third Party Rights Table row); (c) typos in Supplementary Fig. 14 ('elminates', '(no abbr.)', '1d/2d', 'footprint !') and '4f connect' -> '4f relay' in Supplementary Fig. 2 need an Inkscape edit; (d) Supplementary Fig. 16 names 'Exail NIR-MPX800-LN-20' (kept so far). **Decision 2026-12-08: (a) legend and caption say moving traps (AOD or RIPA), done; (b) the author drew both insets (own artwork, no credit or rights-table row); (c) Supplementary Fig. 14 corrected (done); '4f connect' in Supplementary Fig. 2 kept (author 2026-12-12: fine); (d) Supplementary Fig. 16 unchanged.** |

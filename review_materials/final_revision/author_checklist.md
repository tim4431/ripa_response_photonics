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
| A1 | Editor's summary accuracy | author | needs author |
| A2 | Abstract: ~200 words, no references, "Here we show" | style + content | on hold |
| A3 | Key enabler for the speed in the title | content | on hold |
| A4 | No acronyms in the abstract | style | done |
| B1 | Names, affiliations, titles | style + author | needs author |
| C1 | Display items (6 main, 10 Extended Data), cited in order, fit A4 | style | done |
| C2 | Define all acronyms used in figures (in the figure or its caption) | style | done |
| C3 | Extended Data Figure numbering starts at 1 | style | done |
| C4 | Main text at most 3000 words | content | on hold |
| C5 | Section order of the main file | format | todo |
| C6 | Source Data files for all graphs (Figures and Extended Data) | format | todo |
| C7 | Raw data underlying the figures as source data | format | todo |
| C8 | Source Data format notes | format | todo |
| D1 | Refer to specific Supplementary Information items | style | done |
| D2 | Extended Data images and legends out of the main file | format | todo |
| D3 | "significant" only in the statistical sense | style | done |
| E1 | Final artwork guidelines | format | todo |
| E2 | All figures, tables and Extended Data cited in numerical order | style | done |
| E3 | Shadings/symbols defined by a key in the image, no coloured symbols in captions | style + format | in progress |
| F1 | Data and code in a public repository | format | in progress |
| F2 | Data Availability statement (Methods), repository DOIs in the reference list | format | todo |
| G1 | References in numerical order and complete | style | needs author |
| G2 | Single .tex file with the .bbl pasted in | format | todo |
| H1 | Competing interests statement | style + author | needs author |
| H2 | Funding statement separate from the Acknowledgements | style | done |
| I1 | Supplementary Figures: data points, n, axes/error bars/scale bars, statistics | style | needs author |
| J1 | File sizes ~30 MB | format | todo |
| J2 | Main file in LaTeX | format | todo |
| J3 | Figures as individual vector files with editable text | format | todo |
| J4 | Extended Data figures as individual files, legends in the Inventory | format | todo |
| J5 | Extended Data tables as individual .xlsx/.csv/.docx files | format | todo |
| J6 | Supplementary Information: no title page, table of contents on page 1 | style | done |
| J7 | Third-party rights (check Extended Data 1, 3, 7) | author | needs author |
| K1 | Inventory of Supporting Information | format | todo |
| K2 | Upload list | format | todo |

---

## A. Abstract and editor's summary

### A1. Editor's summary (docx row 10)

> Your paper will be accompanied by the following editor's summary. Please let us know if there are any inaccuracies: 'The authors show a frequency-encoded phased-array device for reconfigurable spatial light modulation, with 44-ns rise times, frame rates above 10 MHz, and independent beam motion.'

- Type: `author` · Status: `needs author`
- Notes: All three numbers match the manuscript (44(1) ns rise time, >10 MHz frame rate, independent beam motion in Fig. 4). Authors to confirm.
- Response: We have checked the editor's summary and it is accurate.

### A2. Abstract length, references, "Here we show" (docx row 11)

> The abstract — which should be roughly 200 words long and contain no references — should serve both as a general introduction to the topic and a non-technical summary of your main results and their implications. It should contain a brief account of the background and rationale of the work, followed by a statement of the main conclusions introduced by the phrase 'Here we show' or some equivalent phrase. Because we hope that researchers in a wide range of disciplines will be interested in your work, the abstract should be as accessible as possible, explaining essential but specialized terms concisely. We encourage you to show your abstract to colleagues outside of your direct field of expertise to uncover any problematic concepts.

- Type: `style` (references, phrase) + `content` (length) · Status: `on hold`
- Notes: The abstract has no `\cite{}` (the cited version is commented out, `main.tex` l.127-141) and uses "Here we introduce". Length is 235 words (target ~200); trimming is a content change and is on hold. References and phrase checked 2026-12-04 (compliant). After A4 the abstract is ~230 words; trimming waits for the content pass.
- Response: The abstract contains no references and introduces the main result with 'Here we introduce ...'. [Length: to be completed with the content revision (currently ~230 words).]

### A3. Key enabler in the title (docx row 12)

> Please add the key enabler for the modulation speed into the title, for example: "A 10 Megahertz Spatial Light Modulator via Broadband Optical Phase Modulation"

- Type: `content` · Status: `on hold`
- Notes: Title wording (R3.2) was already undecided in the revision round. Current title: "A 10 Megahertz Spatial Light Modulator".
- Response:

### A4. No acronyms in the abstract (docx row 13)

> Please comply with our house style for abstracts. We do not allow acronyms in the abstract text, they should all be spelt out.

- Type: `style` · Status: `done`
- Notes: Current abstract uses LCoS-SLMs, AODs, RIPA, 2D, MHz. Done 2026-12-04: LCoS-SLMs, AODs, 2D (three times) and (RIPA) spelt out or removed; MHz-rate and 44(1) ns kept (unit symbol, as in the editor's summary).
- Response: Done. The abstract no longer contains acronyms: liquid-crystal-on-silicon spatial light modulators, acousto-optic deflectors, two-dimensional and Re-Imaging Phased Array are now written out, and the bracketed acronym definitions were removed. Units (MHz, ns) are kept as symbols.

## B. Author information

### B1. Names, affiliations, titles (docx row 17)

> We ask that you consult with your coauthors to ensure that all names, affiliations, and titles are represented correctly. Please note that any changes of authorship by adding or deleting authors, and/or changes in Corresponding Author, and/or changes in the sequence of authors are not permitted after acceptance of a manuscript: https://www.nature.com/nature-portfolio/editorial-policies/authorship

- Type: `style` (affiliation format) + `author` (coauthor confirmation) · Status: `needs author`
- Notes: Affiliation macros now read 'Stanford, CA 94305, USA' (2026-12-04). Authors still to confirm names/affiliations.
- Response: All coauthors have checked their names, affiliations and the author order. The affiliations now include the postcode and country.

## C. Article structure

### C1. Number, order and size of display items (docx row 21)

> We can accommodate up to 6 display items (figures, tables, or boxes) in the main article and up to 10 Extended Data items (figures or tables), which will be integrated into the full-text HTML version of your paper and will be appended to the online PDF.
>
> Each Extended Data item must be cited in order in the main text. Each display item and Extended data item must fit easily within an A4 page (210 x 297 mm). Please ensure that the number and size of your display and Extended Data items fulfil these requirements to avoid any delay in the acceptance of your article.

- Type: `style` · Status: `done`
- Notes: Main text: Figs. 1-4. Extended Data: Figs. 1-7 and Tables 1-2 (9 items). Checked 2026-12-04: artwork sizes 89-188 mm wide, at most 119 mm tall.
- Response: Done. The main article has 4 display items (Figs. 1-4) and there are 9 Extended Data items (Extended Data Figs. 1-7, Extended Data Tables 1-2). All are cited in order (see E2) and each fits within an A4 page (largest: Fig. 4, 180 x 119 mm).

### C2. Acronyms in figures (docx rows 22-23)

> **To comply with this format and optimise the presentation of data in your Article, we suggest the following changes to the display items in your paper:**
>
> *Please define all the acronyms used in figures - they should be defined in each figure where they are used, or in the figure captions, to make each figure self-contained.*

- Type: `style` · Status: `done`
- Notes: Done 2026-12-04: artwork text scanned with pymupdf; 27 caption edits (also 'Mega-FPS' in the Fig. 1 title spelt out). Artwork typo 'Dichoric' (should be 'Dichroic') in Extended Data Figs. 2 and 3 (old 6 and 1) to fix in the format phase. Author rule (2026-12-04): RIPA-SLM is one term and must not be split; captions define it as "Re-Imaging Phased Array spatial light modulator (RIPA-SLM)", and bare RIPA / SLM (artwork or caption) are defined in a closing abbreviation line (Figs. 1, 4; Extended Data Figs. 1, 2).
- Response: Done. Every acronym that appears in a figure (artwork or caption) is now defined in that figure's caption, so each figure is self-contained: e.g. RIPA-SLM, RIPA, SLM, RF and 2D in Figs. 1-4; AWG, EOM, LCoS-SLM, DMD, MEMS, AOD and RIPA-SLM in the Extended Data figures; artwork-only abbreviations (EOM, FSR, PBS in Extended Data Fig. 2) are listed at the end of the caption; Extended Data Tables 1 and 2 define their abbreviations (LCoS-SLM, DMD, AOD, RIPA-SLM, RF; RT, SLM).

### C3. Extended Data Figure numbering starts with 1 (docx row 24)

> *Please make sure that the numbering of Extended Data Figures starts with 1.*

- Type: `style` · Status: `done`
- Notes: Done 2026-12-04: \thetable set to Arabic; 'Ext. Data' renamed to 'Extended Data' everywhere (incl. the 'Ext. Data. Fig.' typo).
- Response: Done. Extended Data figures are numbered 1-7 and Extended Data tables 1-2 (Arabic numerals; the LaTeX class previously printed the tables as I and II), all labelled 'Extended Data Fig.'/'Extended Data Table'.

### C4. At most 3000 words (docx row 25)

> Please ensure that your revised manuscript does not exceed 3000 words.

- Type: `content` · Status: `on hold`
- Response:

### C5. Section order of the main file (docx rows 26-27)

> **Please ensure your main manuscript file includes the following sections, in this order:**
>
> *Title, Author list, Affiliations, Abstract, Main text, Acknowledgements, Funding Statement, Author Contributions Statement, Competing Interests Statement, Tables, Figure Legends/Captions (for main text figures), References, Methods, Data Availability, Code Availability (if relevant), Methods-only references*

- Type: `format` · Status: `todo`
- Notes: Current order: ... Competing Interests, References, Data Availability, Code Availability, Extended Data figures and tables, Methods. Funding is inside the Acknowledgements (see H2).
- Response:

### C6. Source Data for all graphs (docx row 28)

> Please supply Source Data files for all data presented in graphs within the Figures and Extended Data.

- Type: `format` · Status: `todo`
- Response:

### C7. Raw data as source data (docx row 29)

> Please consider making the raw data underlying your figures available to readers as source data files.

- Type: `format` · Status: `todo`
- Response:

### C8. Source Data format (docx row 30)

> Notes on Source Data format: - Numerical source data files may be supplied in .xls(x), .csv, .txt or .zip format - Image source data files may be supplied in .tif, .jpg, .pdf or .zip format. - Separate files should be supplied for each Figure. - Source Data files must be listed in the Inventory of Supporting Information - Source Data files may be provided for Figures and Extended Data only. For Supplementary Information items, please supply source data as Supplementary Data files (or for image data such as uncropped, unprocessed scans of blots and gels, at the end of the Supplementary Information file).

- Type: `format` · Status: `todo`
- Response:

## D. Main text

### D1. Specific Supplementary Information items (docx row 34)

> Please refer to specific items within the Supplementary Information (eg. Supplementary Figure 3) rather than to just 'Supplementary Information'.

- Type: `style` · Status: `done`
- Notes: 17 generic "Supplementary Information" mentions in `main.tex`. Done 2026-12-04: 16 references in main.tex mapped (crosstalk -> Section 5/Fig. 7; carrier leakage -> Section 5; lens-free -> Section 12/Fig. 15; multi-FSR and stacked EOMs -> Section 11; alignment -> Section 1; RF calibration -> Fig. 4; square grid -> Section 6/Fig. 9; side peaks -> Fig. 3; pattern concept -> Fig. 5; Gaussian approximation -> Section 2; lensing -> Section 7; MMA -> Section 12). SI: \thesection Arabic, 'Supp. Fig.' -> 'Supplementary Fig.' (31x), 'outlook section' -> 'Discussion'. Numbers are hard-coded; re-check if SI sections/figures move.
- Response: Done. All generic references to the Supplementary Information now point to specific items (e.g. 'Supplementary Section 5 and Supplementary Fig. 7'). The Supplementary Information sections are numbered 1-14 and its figures are labelled 'Supplementary Fig. 1-18'.

### D2. Extended Data out of the main file (docx row 35)

> Please remove the extended data images and legends/captions from the main article file, and supply them as separate figure files. Legends/Captions for the Extended Data items should be supplied in the Inventory of Supporting Information

- Type: `format` · Status: `todo`
- Response:

### D3. "significant" (docx row 36)

> Please use the word "significant" only in a sense of statisitical significance.

- Type: `style` · Status: `done`
- Notes: Done 2026-12-04: main.tex Methods (SLM phase correction, crosstalk tails, local Gaussian approximation, power-efficiency tradeoff; the last one also fixed the ungrammatical 'without significantly interference pattern degradation'); supplement.tex (Gaussian approximation, RF-EOM amplitude response, lensing effect, polarization). Two remaining hits are in LaTeX comments.
- Response: Done. 'Significant(ly)' was used only in its non-statistical sense; all eight instances (four in the main text and Methods, four in the Supplementary Information) were replaced by 'substantially', 'pronounced', 'appreciable/appreciably', 'noticeably' or 'much', without change of meaning.

## E. Figures and Tables

### E1. Final artwork guidelines (docx rows 40-41)

> Please see the guidelines linked below for detailed instructions about how your figures should be prepared. Following these instructions will reduce the chances of delays should we need to request replacement artwork from you at a later stage.
>
> https://www.nature.com/documents/NRJs-guide-to-preparing-final-artwork.pdf

- Type: `format` · Status: `todo`
- Response:

### E2. Cited in numerical order (docx row 42)

> All figures, tables and extended data figures must be cited in the main text, and numbered in the order in which they appear.

- Type: `style` · Status: `done`
- Notes: Done 2026-12-04: floats reordered in main.tex (labels unchanged, mapping comment above the Extended Data block); verified with scratchpad cite_order.py on the rebuilt main.aux (citations inside other Extended Data captions excluded). Also: Methods equations now numbered (1), (2), ... instead of S1, S2 (clashed with the SI).
- Response: Done. Figures 1-4, Extended Data Figs. 1-7 and Extended Data Tables 1-2 are all cited in the text in numerical order. To achieve this the Extended Data figures were renumbered by first citation (no change to their content): new Extended Data Fig. 1 = former 7 (device comparison), 2 = former 6 (RIPA-controlled quantum computer), 3 = former 1 (detailed setup schematic), 4 = former 2 (SLM calibration), 5 = former 3 (scanning photodetector), 6 = former 4 (simulations), 7 = former 5 (efficiency-linewidth tradeoff).

### E3. Keys for shadings and symbols (docx row 43)

> Shadings or symbols in graphs must be defined in some fashion. We prefer that you use a key within the image; do not include coloured symbols in the legend/caption.

- Type: `style` (captions) + `format` (keys in the artwork) · Status: `in progress`
- Notes: Captions checked 2026-12-04 (no coloured glyphs). Missing in-image keys: Fig. 2b (red measured line-cut, dashed black envelope), Fig. 3e (blue circles measured, blue curve predicted, red curve 80x80). Extended Data Fig. 6c (old 4c) already has an Experiment/Simulation key. Artwork edits wait for the data repository (format phase). Update 2026-12-04: Fig. 3e already has an in-image key (Exp / Theory / 80x80 Theory). Only Fig. 2b lacks one (red measured line-cut, dashed black Gaussian envelope): add a small key in fig2b_3.py / fig2.svg (data repo: figures/main/fig2_1d_frequency_to_position).
- Response: Shadings and symbols are described in words in the captions and no coloured symbols are used in the legends; graphs carry keys in the image (e.g. Fig. 3e, Extended Data Fig. 6c). [Key added inside Fig. 2b.]

## F. Data and Code

### F1. Public repository (docx rows 47-48)

> Nature journals strongly support public availability of data and code. Please deposit the data and code used in your paper into a public data repository, or alternatively, present the data as Supplementary Information. If data can only be shared on request, please explain why in your Data Availability Statement, and also in the correspondence with your editor.
>
> Please note that for some data types, deposition in a public repository is mandatory. Any restrictions on sharing of these data types must be clearly indicated in the statement and discussed with the editor. More information on our data deposition policies and available repositories can be found here: https://www.nature.com/nature-research/editorial-policies/reporting-standards#availability-of-data

- Type: `format` · Status: `in progress`
- Notes: Paper figures, scripts and plotted data are being collected into `D:\Codes\Github\ripa_data_and_code` (no git yet). Repository assembled 2026-12-04 at D:\Codes\Github\ripa_data_and_code (no git yet): 30 figure/analysis folders, 133 data/code/figure files (441 MB) + README per folder, MANIFEST.csv (md5 + origin of each file), MIT (code) / CC BY 4.0 (data) licences, CITATION.cff, requirements.txt, tools/run_all.py. Paper versions identified by byte-identical final PDFs, Inkscape export targets inside the SVGs, and visual comparison of candidate panels; all 24 plotting scripts re-run from the repository and reproduce the panels. Remaining: git init + push to GitHub (Git LFS for the 140 MB data1_blink_1.npz), Zenodo release -> DOI.
- Response: The data and code underlying all figures are deposited in a public repository (GitHub, archived on Zenodo, DOI [to be added]): for every main, Extended Data and Supplementary figure it contains the figure as published, its source file, the plotting scripts and the plotted data. Raw instrument files are available from the corresponding author on reasonable request (proprietary formats, ~9 GB).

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

- Type: `format` · Status: `todo`
- Notes: Current statement says data are available on request "due to the proprietary file formats". To be rewritten once the repository and its DOI exist.
- Response:

## G. References

### G1. Numerical order, complete entries (docx row 54)

> All references must be cited in numerical order. The reference list will be formatted according to the Nature style by our journal production team, however please ensure that references contain all of the information required, eg:
>
> Kurumada, S., Takamori, S. & Yamashita, M. An alkyl-substituted aluminium anion with strong basicity and nucleophilicity. *Nat. Chem.* **12**, 36–39 (2020).

- Type: `style` · Status: `needs author`
- Notes: Done 2026-12-04 in references.bib: goodman1969introduction was a Physics Today book review (co-author 'Cox', AIP) -> @book Goodman, McGraw-Hill 1968; Tim_basler added (github.com/tim4431/Basler_Beam_Profiler, 2025; fixes the long-standing undefined citation); Tim_optable/vipa_focus_simulation/aod_vs_ripa/atom_classical_mc got year (repository creation year) + howpublished GitHub; cite key Chen2026Transversal -> chen2026transversal (case mismatch). Both builds now free of citation warnings. Open (authors): opencv_library lacks volume/pages (Dr. Dobb's J. 2000); arXiv-only entries dudinets2025all, zhao2025integrated, decruyenaere2026fast, sahay2025fold (and the bytyqi/deters preprints) to be checked for published versions.
- Response: All references are cited in numerical order (natural BibTeX order of first citation) and contain the required information. We corrected an incomplete/incorrect entry (Goodman, Introduction to Fourier Optics), added the missing reference to our beam-profiling software, and added years and repository details to the cited code repositories. [Preprints cited as arXiv: updated to the published versions where available.]

### G2. Single .tex file (docx row 55)

> Please ensure your LaTeX file is submitted as a single, complete file rather than separate bibliography or style files. If you wish to use BibTeX, please copy the reference list from the .bbl file, paste it into the main manuscript .tex file, and delete the associated \bibliography and \bibliographystyle commands. Before submission, please ensure that the complete .tex file compiles successfully on your own system with no errors or warnings.

- Type: `format` · Status: `todo`
- Response:

## H. End matter

### H1. Competing interests (docx rows 59-60)

> Nature Portfolio defines Competing Interest (CI) as financial and non-financial interests (including but not limited to funding, employment, stocks, shares, patents, personal or professional relationships with individuals or institutions, and unpaid membership advocacy) that could be perceived to directly undermine the objectivity, integrity, and value of a publication, or could be seen as having an influence on the judgments and actions of authors with regard to objective data presentation, analysis, and interpretation.
>
> Please thoroughly review our policy on Competing Interests and include a detailed statement both in your final manuscript file and in our manuscript tracking system. Please ensure the statements are identical in both. Be specific about how each point stated relates to the research and list applicable author initials, and/or patent numbers.
>
> If there are no competing interests, a negative statement must be included.
>
> https://www.nature.com/nature-research/editorial-policies/competing-interests

- Type: `style` + `author` (patent number, identical text in the tracking system) · Status: `needs author`
- Notes: Initials fixed and 'A.L.S. declares no competing interests.' added 2026-12-04. Authors to (i) confirm the A.L.S. sentence, (ii) give the patent or application number, (iii) paste the identical text into the tracking system.
- Response: The Competing Interests statement names every author: J.S. is a consultant to and holds stock options from Atom Computing; X.W., Z.L., A.V.K., D.I.S. and J.S. hold a patent [number to be added] on the phased-array geometry described in this work; A.L.S. declares no competing interests. The identical statement has been entered in the manuscript tracking system.

### H2. Funding statement (docx row 61)

> Any relevant funding should be declared in a separate funding statement, and not in the Acknowledgement. Please refer to our funding statement guidelines (https://www.nature.com/nature-portfolio/editorial-policies/funding) for more information.

- Type: `style` · Status: `done`
- Notes: Done 2026-12-04: grant sentences moved verbatim; section renamed 'Acknowledgements'. Author Contributions initials punctuation made consistent (X.W., Z.L., ...).
- Response: Done. Funding is now declared in a separate 'Funding' section after the Acknowledgements (Office of Naval Research grant N000142512291; National Science Foundation QLCI-HQAN grant 2016136; individual fellowships of Z.L. and A.L.S.). The Acknowledgements thank individuals only.

## I. Additional Revisions

### I1. Supplementary Figures (docx row 65)

> For any Supplementary Figures, please check and confirm that:
>
> - If data is presented as bar charts, individual data points are shown using overlaid dot plots.
> - The n number (i.e. the sample size used to derive statistics) is provided and defined as a precise value (not a range), using the wording "n=X samples/cells/independent experiments" etc. where applicable.
> - Any chart axis, error bars, scale bars, molecular weight markers, symbols and colour scales are defined.
> - Any statistical tests used for data analysis are specified and exact p-values are provided either on the figures themselves, in the legend or in the Source Data file.

- Type: `style` · Status: `needs author`
- Notes: Checked 2026-12-04 (artwork rendered). Caption fixes: acronyms defined in Supplementary Figs. 2, 4, 8, 11, 12, 13, 15, 16, 17; 'Figure:' removed from the Supplementary Fig. 18 title; grammar in Supplementary Fig. 13 ('a PBS separate ... apply' -> 'separates ... applies'). Open (authors): give the exact n (number of Monte Carlo trajectories/speeds) behind the +-1 sigma error bars in Supplementary Fig. 8c,d.
- Response: We checked all Supplementary Figures: there are no bar charts and no statistical tests; all chart axes, colour scales and symbols are labelled in the figures or defined in the captions, and acronyms are defined in the captions. Error bars appear only in Supplementary Fig. 8 (Monte Carlo simulations), where they denote one standard deviation; the number of simulated trajectories is now given as n = [N].

## J. Preparing your manuscript files

### J1. File size (docx row 69)

> Unless otherwise stated please limit individual file sizes to approximately 30MB. We strongly encourage the use of repositories for large datasets or source data due to size considerations.

- Type: `format` · Status: `todo`
- Response:

### J2. Main file format (docx row 70)

> Please supply the main manuscript file in either Microsoft Word or LaTeX format

- Type: `format` · Status: `todo`
- Response:

### J3. Vector figures (docx row 71)

> Please provide figures as individual vector files with editable text. Acceptable file types for figures are .ai, .eps, .pdf, .ppt or Chem Draw for fully editable vector-based art. For detailed guidance on figure preparation, see https://www.nature.com/documents/aj-artworkguidelines.pdf

- Type: `format` · Status: `todo`
- Response:

### J4. Extended Data figure files (docx row 72)

> Please provide Extended Data figures as individual files in .tiff, .jpg, .pdf, .png, or .eps format, and provide legends/captions for each in the Inventory of Supporting Information. Please also ensure that each Extended Data figure is cited within the main manuscript text.

- Type: `format` · Status: `todo`
- Response:

### J5. Extended Data table files (docx row 73)

> Please provide Extended Data tables as individual files in .xlsx, .csv, or .docx format, or if this is not possible in .jpg, .tif, or .eps format, and provide legends/captions for each in the Inventory of Supporting Information. Please also ensure that each Extended Data table is cited within the main manuscript text.

- Type: `format` · Status: `todo`
- Response:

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

- Type: `author` · Status: `needs author`
- Notes: Editor's 'Extended Data 1, 3, 7' refer to the OLD numbering = setup schematic (now ED Fig. 3), scanning PD (now ED Fig. 5), device comparison (now ED Fig. 1). The setup schematic may use optics icons from Alexander Franzen's ComponentLibrary (CC BY-NC 3.0; drawing folder has ComponentLibrary-master): to be confirmed while tracing the figure sources for the data repository. Checked 2026-12-04 by comparing SVG path geometry with the ComponentLibrary files in the drawing folder: shared paths in ED Fig. 3 (old ED1, setup) 45/77, ED Fig. 2 7/56, SFig. 1 2/11, SFig. 2 25/47, SFig. 13 7/18, SFig. 14 12/83. No library geometry in ED Fig. 1 (device comparison, old ED7) or ED Fig. 5 (scanning PD, old ED3); the editor may be reacting to the device/stage drawings there; their origin must be confirmed by the authors. NC licence vs a commercial journal: decide between attribution + Third Party Rights Table, asking the licensor, or redrawing.
- Response: The optics symbols in the schematics of Extended Data Figs. 2 and 3 (and Supplementary Figs. 1, 2, 13, 14) are adapted from the ComponentLibrary by Alvise Vianello (CC BY-NC 4.0, derived from A. Franzen's gwoptics ComponentLibrary, CC BY-NC 3.0); [attribution added / Third Party Rights Table enclosed / symbols redrawn]. Extended Data Figs. 1 and 5 (former 7 and 3) contain only our own artwork [authors to confirm, incl. the translation-stage drawing in Extended Data Fig. 5a].

## K. Forms to complete

### K1. Inventory of Supporting Information (docx rows 82-84)

> **Inventory of Supporting Information**
>
> The inventory must be completed with details of all Supplementary Information, Extended Data and Source Data files. Please download from: http://www.nature.com/documents/Inventory_of_Supporting_Information_2021.docx

- Type: `format` · Status: `todo`
- Response:

### K2. Upload list (docx rows 90-99)

> **You will need to upload:** Completed Third Party Rights Table (if relevant); A completed copy of this checklist in .docx format; The main article file in LaTeX format; Separate Figure files (one file per figure); Separate Extended Data files (one file per figure); Separate Source Data files; Inventory of Supporting Information in .docx format; A Supplementary Information file in .pdf format; Supplementary Table, Movie, Audio, Data, or Software files

- Type: `format` · Status: `todo`
- Notes: Supplementary Video 1 is rendered (see CLAUDE.md open items) and still has to be added to the package.
- Response:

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

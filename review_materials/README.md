# Nature Photonics response draft

Manuscript **NPHOT-2026-07-01753**, decision dated **26 October 2026**.

- [Current response PDF](../ripa_response_Nature_photonics/response_draft.pdf): the original Stanford letterhead, cover-letter template and response formatting, with each reviewer comment followed directly by its reply. There are no topic-summary headings.
- [Current editable LaTeX response](../ripa_response_Nature_photonics/response_draft.tex): edit this file for further work. The class, letterhead and signature assets were copied unchanged from the previous Nature letter.
- [Earlier annotated working text](response_draft.md): retained as research material, not the current letter or its authoritative source. Its internal point labels are used by the provenance notes.
- [Structured editor letter](editor_letter_structured.md): substantive editorial instructions and all in-email referee comments; private submission link redacted.
- [Structured Reviewer 4 attachment](reviewer_4_report_structured.md): the full attached report.
- [Author notes and revision plan](author_notes_and_revision_plan.md): provenance, unresolved data needs, consistency checks, and proposed section-by-section changes.
- [Detailed drafting annotations](draft_annotations.md): full notes moved out of the typeset letter and retained in TeX comments.
- [Annotated-PDF revision log](annotation_revision_log.md): all 19 author annotations and the corresponding response-letter changes.
- [Comparison-table sources](comparison_sources.md): primary references, numerical benchmarks and metric definitions for the table adapted from the supplied slide.

**No manuscript changes were applied.** `ADAPTED` identifies reused material; `NEW` identifies newly drafted arguments or synthesis. The letter contains six reused figures and one new conceptual intensity-pattern schematic requested in the annotated PDF. The earlier control/stabilization schematic remains excluded. No new experimental data or SNR values were generated.

The main open items are numerical image SNR, the precise interpretation/evidence for a 10 MHz full-pattern claim, efficiency measurement boundaries, scaling-design bandwidth consistency, and the missing demo-file repair. The author notes give concrete next steps.

To rebuild the current letter, run `pdflatex -interaction=nonstopmode -halt-on-error response_draft.tex`, then `bibtex response_draft`, then `pdflatex` twice more from `ripa_response_Nature_photonics/`. The template class, signature/letterhead assets, bibliography and vector figure files are included there; the bibliography uses `naturemag.bst`. The conversion scripts under `working/` record how the initial version was produced; do not rerun them after editing the TeX.

The cover-letter wording and original headline-change list are copied from the previous response as requested, with the editor, journal and manuscript identifier updated. The statements about completed revisions and attached files remain template wording to finalize for this review round. No new manuscript edits or attachments are claimed by this drafting task.

The PDF was compiled successfully and visually checked. Source hashes confirm that the supplied main manuscript, supplement, bibliography and previous Nature response remain unchanged. All extracted reviews, annotations, research fragments and rendering intermediates are kept in this `review_materials/` directory, outside the letter package.

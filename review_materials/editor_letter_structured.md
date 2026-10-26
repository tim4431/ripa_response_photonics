# Nature Photonics decision letter and referee comments

## Document metadata

- Source: [ripa_photonic_editor.pdf](../ripa_photonic_editor.pdf), 4 pages.
- Manuscript: **NPHOT-2026-07-01753**.
- Title: **A 10 Megahertz Spatial Light Modulator**.
- Editor: Anastasiia Vasylchenkova, Nature Photonics.
- Date: **26 October 2026**. Email metadata displays `Mon 2026-10-26 8:01`.
- From: `anastasiia.vasylchenkova@nature.com`.
- To: Xin Wei, `xwtim@stanford.edu`.
- Attachment: [4_reviewer_attachment_1_1792967368_convrt.pdf](../4_reviewer_attachment_1_1792967368_convrt.pdf); its full structured transcription is in [reviewer_4_report_structured.md](reviewer_4_report_structured.md).

## Editorial requirements: working summary, not a quotation

The editor invites a further revision. The three reports in this round are from Reviewers 1, 3 and 4; only Reviewer 1 carried over from the original Nature review. A revision should include a point-by-point response, clearly marked manuscript changes, and a list of format changes. The article must be editable and comply with the linked author guidance. The cover note must give text, Methods and legend lengths, reference count, and figure/table counts and estimated final sizes. Include the manuscript number in correspondence. Corresponding authors must link ORCIDs before acceptance. The letter encourages data deposition; it does not set a revision deadline.

Reviewer 1 has no further questions: a short acknowledgment is appropriate. Reviewer 3 raises substantive questions. Reviewer 4 recommends acceptance but identifies a reproducibility problem and five optional revisions; these merit point-by-point replies.

## Transcription conventions

The following sections preserve the substantive wording, including grammatical and typographical errors. Line wraps, bullet formatting and headings are normalized for Markdown. Printed Outlook headers, browser URLs, and page counters are omitted. The private resubmission URL containing an access token is deliberately redacted. Page references below refer to the source PDF, not to the original email.

## Editorial letter (PDF pages 1-2)

26th October 2026

Dear Mr Wei,

Thank you for your patience. Your manuscript entitled "A 10 Megahertz Spatial Light Modulator" has now been seen by 3 referees. Please note that only Reviewer #1 from the original review at Nature was available to assess the revised manuscript. The subsequent recruitment of additional experts, now serving as Reviewers #3 and #4, led to a delay in the evaluation process, and I sincerely apologise for this development, particularly as a faster review process was one of the original reasons for continuing the peer review with the initial referees. We now have all referee reports in hand and are pleased to invite a further revision of the manuscript in light of the reviewers' comments.

We would accordingly like you to respond to the referees' comments in a revised manuscript, accompanied by a list to explain your revisions. Please could you also take care to ensure that the paper complies with our format requirements, explained in full at www.nature.com/nphoton/authors/article_types/index.html.

For review purposes, please resubmit the revised manuscript electronically. When you are ready to submit your revised paper, please use the link below (with the changes clearly marked).

[Private resubmission URL redacted; use the link in the original email/PDF.]

When revising your manuscript please could you:

- include a point-by-point response to our referees and a list of any changes you have made to the format of the paper;
- ensure it complies with our format requirements as set out in our Guide to Authors at www.nature.com/nphoton/authors/index.html; - note that we will require your article file in an editable format.
- state in a cover note the length of the text, methods (if present) and legends; the number of references; the number and estimated final size of figures and tables.

Please ensure that all correspondence is marked with your Nature Photonics manuscript reference number in the subject line.

Nature Photonics is committed to improving transparency in authorship. As part of our efforts in this direction, we are now requesting that all authors identified as ‘corresponding author’ on published papers create and link their Open Researcher and Contributor Identifier (ORCID) with their account on the Manuscript Tracking System (MTS), prior to acceptance. This applies to primary research papers only. ORCID helps the scientific community achieve unambiguous attribution of all scholarly contributions. You can create and link your ORCID from the home page of the MTS by clicking on ‘Modify my Springer Nature account’. For more information please visit please visit www.springernature.com/orcid.

### Figshare (PDF page 2)

Nature Portfolio policies strongly encourage you to share your research data in a public repository (e.g. spreadsheets, text, images). We are partnering with the figshare repository to make this easier; you can use the figshare integration via the ‘Research Data Deposition’ tab when submitting your manuscript.

Data are stored privately until a manuscript decision is reached. You can edit/withdraw your data up to this point. Your data will be published at the same time as your article.

You will receive a data DOI, with guidance on linking your data and manuscript.

You retain rights and control over your data. In the event your manuscript is not accepted, you can keep or remove your data in figshare.

We recommend the use of discipline-specific repositories where available and for a number of data types this is mandatory. Ensure you do not submit these data types or any sensitive human data to figshare.

We look forward to hearing from you soon.

Yours sincerely,

Anastasiia Vasylchenkova  
Editor  
Nature Photonics

## Reviewers' Comments

### Reviewer #1 (Remarks to the Author; PDF pages 2-3)

I have read again through the paper, and have gone carefully through the response of the authors to the referees. I believe the authors have done a great job answering all the reviewer questions and have made many judicious changes to the main text and supplementary material. I have no further questions and encourage the editors to consider this manuscript as suitable for Nature Photonics. It's also worth mentioning that the results presented by the authors are having a very stimulating impact on the development of optical engineering solutions for neutral-atom quantum computers. Several approaches that are complementary to or build upon the results of this manuscript have appeared in talks and in the preprint literature recently. This follow through by the community highlights the impact that the Wei et al paper is having/will continue to have.

### Reviewer #3 (Remarks to the Author; PDF page 3)

This is an interesting paper, based on a complex system that modulates light both spatially and temporally. There is perhaps from confusion in the title with the term 'spatial light modulator', which implies a 2D image, but is also a term used to describe a much wider system of spatial light modulation. The system the propose does indeed modulate the light, but only in a very limited way. The key claim is the speed of modulation, however the results in the paper do not demonstate an overall frame rate of 10MHz as clearly as would be liked for a given application. To compare this system to SLMs such as the DMD and LCoS devices is not strictly accurate. Speed is one aspect of their performance, but there are many other aspects of performance that are overlooked. An important parameter of an SLM is its spatial resolution. This does not appear to be mentioned clearly in the paper, with the experiments showing images with quite limited numbers of pixels. What would the limit be? How does the instability in the complex combination of temporal and frequency modulation that are used in the RIPA system limit the overall 2D array of pixels possible

What is the real capability of this system as an SLM? What is the SNR od images shown as in Fig 3b and 4b? There seems to be a lot of background noise and how does this scale with the number of pixels produced?

There is mention of using an LCoS SLM to remove phase errors and drift. Is this the limiting factor in the performance and response of the proposed SLM?

The overall system is physically quite complicated and has a lot of different parts, some of which will also be a physical limit on the perfromance of the SLM as well as its physical size. How pratical would this SLM be as part of a bigger application? Can it be miniatursed and be made robust compared to a slower SLM such as a DMD.

How efficient is the SLM? What is the overall loss of the system? Is this tenable for a non-lab based application?

A significant advantage of SLMs such as LCoS is that they can also modualate the phase of the light. Is this possible? Such devices are ideal for holography, is this system? How would is differ from the hologams from Benton in the 1980s?

### Reviewer #4 (Remarks to the Author; PDF page 3)

please see the attached file for my review

### Reviewer #4 (Remarks on code availability; PDF page 3)

The codes were easily accessible on github. I was able to easily download them but there were some missing files so it did not run as smoothly

## Automated footer and confidentiality statement (PDF page 4)

This email has been sent through the Springer Nature Tracking System NY-610A-NPG&MTS

Confidentiality Statement:

This e-mail is confidential and subject to copyright. Any unauthorised use or disclosure of its contents is prohibited. If you have received this email in error please notify our Manuscript Tracking System Helpdesk team at https://digitalsubmissions.freshdesk.com/support/tickets/new .

Details of the confidentiality and pre-publicity policy may be found here http://www.nature.com/authors/policies/confidentiality.html

Privacy Policy | Update Profile

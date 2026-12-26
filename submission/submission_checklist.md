# Phase 11 submission checklist

**Readiness:** READY FOR AUTHOR REVIEW — **NOT READY FOR SUBMISSION**.  No manuscript has been submitted to the journal.

**Access date for the official sources below:** 2026-12-24 (UTC).

## Official sources consulted

| Source | Verified guidance |
|---|---|
| [Journal Guide for Authors](https://www.sciencedirect.com/journal/finite-fields-and-their-applications/publish/guide-for-authors) | Single anonymized review; title-page details; abstract ≤250 words; 1–7 keywords; optional highlights (3–5 bullets, each ≤85 characters); editable LaTeX source plus PDF; references and declarations; research-data Option C; submission checklist. |
| [Journal open-access information](https://www.sciencedirect.com/journal/finite-fields-and-their-applications/publish/open-access-options) | Subscription or open-access choices; listed APC **USD 3240 excluding taxes** for all articles; personalized APC may differ; license choices; 24-month subscription self-archiving embargo. |
| [Elsevier LaTeX instructions](https://www.elsevier.com/researcher/author/policies-and-guidelines/latex-instructions) | Provide editable source files and a PDF; bundle non-TeX-Live classes/packages and other source files at the same folder level; PDF is not a substitute for source. |
| [Online submission link](https://submit.elsevier.com/FFA) | The guide identifies this as the submission portal.  Portal fields and upload behavior were **not tested**. |
| [Elsevier declarations tool](https://declarations.elsevier.com/) | The guide requires completion and upload of the generated Word declaration.  The generated document was **not created or verified**. |

## Package inventory

| File | Status |
|---|---|
| `main_research_paper.tex` | Present; editable, self-contained manuscript source.  Phase 11 formatting cleanup applied through `build/assemble.py`. |
| `main_research_paper.pdf` | Present; compiled from the current source in three harness passes; 30 pages. |
| `submission/cover_letter.md` | Draft prepared; author approval and contact details required. |
| `submission/highlights.md` | Prepared; five bullets, each ≤85 characters. |
| `submission/abstract_keywords.md` | Prepared from the current manuscript; abstract and keywords checked. |
| `submission/submission_checklist.md` | This checklist. |
| `submission/FINAL_SUBMISSION_STATUS.md` | Readiness summary and remaining decisions. |
| LaTeX class/source bundle | **UNVERIFIED for upload.**  The source uses `elsarticle`; assemble all required class/package files at one folder level and confirm the upload bundle with the corresponding author. |
| Figures, tables, artwork | No `figure`, `table`, `tabular`, or `includegraphics` environments were found in the generated source; no artwork upload is currently indicated. |
| Supplementary verification material | **Author decision.**  If uploaded, cite and caption it and confirm that all referenced files are publicly accessible. |

## Targeted manuscript checks

| Check | Result |
|---|---|
| Title and journal target | Present and consistent with the requested journal. |
| Author-independent formatting review | Title page contains the existing author/affiliation block; the journal uses single-anonymized review, so no anonymized-manuscript requirement was inferred.  Author details remain **UNVERIFIED for final approval**. |
| Abstract | **PASS:** 215 whitespace-delimited words in the compiled PDF text; limit 250. |
| Keywords | **PASS:** six keywords; three MSC codes are listed separately.  Final keyword preference remains an author check. |
| Theorem numbering | **PASS:** labels resolve; compiled statements include Theorems 3.3, 3.5, 3.9, and 4.3. |
| Theorem/proof preservation | **PASS:** all theorem, lemma, proposition, corollary, definition, and proof blocks are unchanged by the Phase 11 cleanup. |
| Labels and references | **PASS:** 48 unique labels; no undefined label references. |
| Bibliography and citations | **PASS:** 29 unique bibliography entries and 29 cited keys, with no missing or uncited keys.  Full bibliographic/DOI verification remains **UNVERIFIED**; no new literature audit was performed.  Reference [1] is described as an unpublished manuscript; the authors must confirm whether to retain it or replace it with a published source. |
| Source/PDF correspondence | **PASS:** assembler reproduction and three PDF passes; root and `build/compile` PDFs are byte-identical. |
| Internal draft cleanup | **PASS:** internal Phase 9 comments and the Phase 10 audit reference were removed from the submitted manuscript text. |
| PDF text guards | **PASS:** no `??`, obsolete parameter tuples, or internal phase markers. |
| Visual inspection | **PASS for changed pages:** pages 1, 22, 27, and 28 were rendered and checked; no new encoding or layout defect was found. |
| LaTeX errors | **PASS:** three passes completed with no LaTeX error or undefined-reference diagnostic.  Hyperref and box warnings remain for final author typesetting review. |
| Spelling, grammar, and language variety | **UNVERIFIED:** final author proofread is still required. |

## Author information and declarations requiring confirmation

| Item | Status / required action |
|---|---|
| Author names, order, affiliations, full postal addresses | **UNVERIFIED.**  The manuscript contains an existing author block, but the authors must confirm it; no postal address was invented. |
| Corresponding author and current contact details | **UNVERIFIED.**  Confirm the designated person and email before submission. |
| ORCID and present/permanent addresses | **UNVERIFIED / author decision.**  The guide does not state a universal ORCID requirement; provide if applicable. |
| Authorship criteria and final approval | **UNVERIFIED.**  All authors must approve the version and accept accountability. |
| Originality and no concurrent submission | **UNVERIFIED.**  The implied submission declaration must be confirmed by the authors. |
| Funding statement | Present in the manuscript, but **author confirmation is required**; sponsor role must be disclosed if applicable. |
| Competing interests | Present in the manuscript, but **author confirmation and the declarations-tool Word document are UNVERIFIED**. |
| Generative-AI declaration | Present before the references; **author review/approval is UNVERIFIED**. |
| Research data / code — Option C | The manuscript contains a repository statement.  A stable public deposit/link, current file accessibility, and any required repository/DOI details are **UNVERIFIED**. |
| CRediT contributions and acknowledgements | **UNVERIFIED / author decision.** |
| Journal-editor/advisory-board competing interest | **UNVERIFIED; authors must confirm whether it applies.** |
| Ethics, sex/gender analysis, and image manipulation | Not applicable to the current pure-mathematics manuscript with no artwork; authors should confirm if circumstances change. |
| Copyright permissions | **UNVERIFIED if any third-party excerpt is used.**  No permission was asserted by this package. |
| Open-access choice and APC responsibility | **UNVERIFIED author decision.**  The listed APC is verified above, but the personalized amount and funding arrangement are not. |
| Submission-system metadata and file upload | **UNVERIFIED.**  The corresponding author must enter metadata and upload files at the portal. |

## Remaining actions before any submission

1. Obtain author approval of the manuscript, author block, cover letter, and all declarations.
2. Complete the declarations tool and obtain its generated Word document.
3. Assemble and verify the flat LaTeX source bundle, including required class/package files.
4. Confirm the research-data repository/link and any supplementary files.
5. Proofread spelling/grammar and review the remaining LaTeX warnings.
6. Choose subscription or open access and confirm APC/funding arrangements.
7. Enter metadata and upload files only through the authorized corresponding author.

**This checklist does not assert that any of those author-side actions has occurred.**

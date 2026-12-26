# Phase 12 submission checklist

**Verdict: READY AFTER AUTHOR REVIEW.**  No manuscript has been submitted to the journal.

## Official sources consulted

| Source | Verified guidance |
|---|---|
| [Journal Guide for Authors](https://www.sciencedirect.com/journal/finite-fields-and-their-applications/publish/guide-for-authors) | Editable LaTeX source plus PDF; title-page details and full postal addresses; abstract ≤250 words; 1–7 keywords; optional highlights (3–5 bullets, each ≤85 characters); citation/reference consistency; declarations; research-data Option C; submission checklist. |
| [Journal open-access information](https://www.sciencedirect.com/journal/finite-fields-and-their-applications/publish/open-access-options) | Subscription or open-access choices; listed APC **USD 3240 excluding taxes**; personalized APC may differ; license and funding choices. |
| [Elsevier LaTeX instructions](https://www.elsevier.com/researcher/author/policies-and-guidelines/latex-instructions) | Build a PDF and bundle all editable source files, including non-TeX-Live classes/packages and other source material, in one flat archive; no subfolders; do not upload LaTeX as supplemental material. |
| [Online submission link](https://submit.elsevier.com/FFA) | Identified by the guide as the portal.  Portal fields and upload behavior were **not tested**. |
| [Elsevier declarations tool](https://declarations.elsevier.com/) | Linked by the guide.  The generated Word declaration was **not created or verified**. |

**Access record:** official pages were fetched during Phase 12.  The sandbox clock reported **2026-12-26 UTC** at fetch time; the session brief date is **2026-12-24 UTC**.  Both timestamps are recorded because they differ; no portal access is claimed.

## Package inventory

| File | Status |
|---|---|
| `main_research_paper.tex` | Present; 1,673 lines; final generated editable source; 48 unique labels and 28 bibliography entries. |
| `main_research_paper.pdf` | Present; 30 pages; final local three-pass render. |
| `submission/main_research_paper.pdf` | Present; byte-identical to the root PDF. |
| `submission/title_page.tex` | Present; editable standalone front matter matching the manuscript. |
| `submission/cover_letter.md` | Draft present; not sent; author confirmation and postal/contact details required. |
| `submission/highlights.md` | Present; five bullets, each ≤85 characters (52/47/49/56/63). |
| `submission/abstract_keywords.md` | Present; 215-word rendered abstract and six keywords. |
| `submission/declarations.md` | Present; decision-level YES recorded separately from item-specific factual confirmations. |
| `submission/submission_checklist.md` | This checklist. |
| `submission/FINAL_SUBMISSION_STATUS.md` | Final status, hashes, verification evidence, and unresolved author actions. |
| `submission/latex_source_flat.zip` | Present; three flat members: `main_research_paper.tex`, `elsarticle.cls`, `elsarticle-num.bst`. |
| Figures, tables, artwork | None referenced by the current source; no artwork upload is indicated. |
| Supplementary verification material | **Author decision.**  If uploaded, cite/caption it and confirm public accessibility.  LaTeX source must not be uploaded as supplemental material. |

## Targeted manuscript checks

| Check | Result |
|---|---|
| Title and journal target | **PASS:** title and *Finite Fields and Their Applications* target are consistent. |
| Author details | **PASS for supplied values:** Arun Kumar Yadav and Vipin Gupta, in that order, with the supplied institutions, cities, country field, and email addresses.  Full postal addresses and corresponding-author confirmation remain **UNVERIFIED**. |
| Abstract | **PASS:** 215 whitespace-delimited words in the rendered PDF; limit 250. |
| Keywords | **PASS:** six keywords; three MSC codes are listed separately.  Final keyword/metadata preference remains an author check. |
| Highlights | **PASS:** five bullets; all at most 85 characters including spaces. |
| Theorem numbering and statements | **PASS:** labels resolve; compiled statements include Theorems 3.3, 3.5, 3.9, and 4.3. |
| Theorem/proof preservation | **PASS:** all theorem-like blocks and all 21 proof blocks are byte-identical to the Phase 11 source. |
| Labels and references | **PASS:** 48 unique labels; no undefined label references. |
| Bibliography and citations | **PASS for consistency:** 28 unique bibliography entries and 28 cited keys; no missing or uncited keys.  The removed `YSGP` entry/citation was not replaced.  Full bibliographic/DOI/preprint-status verification remains **UNVERIFIED**. |
| Removed-reference guards | **PASS:** the generated TeX and PDF contain neither the `YSGP` key nor its manuscript title.  Historical records retain legacy mentions intentionally and are not in the upload archive. |
| Assembler reproduction | **PASS:** byte-identical source on rerun. |
| Source/PDF correspondence | **PASS:** three final local passes; root, build, and submission PDF copies are byte-identical. |
| PDF text guards | **PASS:** no `??`, removed reference/title, obsolete tuples, or internal phase markers; both author emails and expected theorem statements are present. |
| Visual inspection | **PASS for pages 1, 28, 29, and 30:** title/author/email layout and reference pages rendered and inspected. |
| Standalone title-page render | **PASS for content:** both authors and emails are present; the optional MSC line flows to page 2, so author layout review remains. |
| LaTeX errors | **PASS for the documented local harness:** no final-pass LaTeX error or undefined citation/reference diagnostic.  Hyperref and box warnings remain for author typesetting review. |
| Clean flat-bundle compile | **UNVERIFIED:** the sandbox JS TeX tree lacks EC metrics; the local PDF used the documented AE workaround.  Compile the archive with full standard TeX Live before upload. |
| Spelling, grammar, and language variety | **UNVERIFIED:** final author proofread is required. |
| `git diff --check` | **PASS** before staging; staged check is repeated before commit. |

## Author information and declarations requiring confirmation

| Item | Status / required action |
|---|---|
| Author names, order, affiliations, full postal addresses | Supplied names/institutions/city/country are applied.  **Full postal addresses are UNVERIFIED; none was invented.** |
| Corresponding author and current contact details | Existing designation of Arun Kumar Yadav is retained; **confirm designation and current contact details**. |
| ORCID and present/permanent addresses | **UNVERIFIED / author decision.**  No ORCID or additional address was invented. |
| Authorship criteria, coauthor consent/signatures, and final approval | The user’s general YES records a decision, but **coauthor consent/signatures and exact-version approval remain for author confirmation**. |
| Originality and no concurrent submission | **UNVERIFIED.**  Authors must confirm. |
| Funding statement | Existing no-specific-grant sentence is retained, not newly asserted; **author confirmation required**. |
| Competing interests | Existing no-competing-interests sentence is retained; **author confirmation and declarations-tool Word document are UNVERIFIED**. |
| Generative-AI declaration | Existing disclosure is retained; **author review/approval of final wording is required**. |
| Research data / code — Option C | Existing GitHub statement is retained.  Required local scripts exist; **public link, remote accessibility, deposit/DOI details are UNVERIFIED**. |
| CRediT contributions and acknowledgements | **UNVERIFIED / author decision.**  No roles or acknowledgements were invented. |
| Journal-editor/advisory-board competing interest | **UNVERIFIED; authors must confirm whether it applies.** |
| Ethics, sex/gender analysis, and image manipulation | No ethics approval or image manipulation is claimed; authors should confirm if circumstances change. |
| Copyright permissions | **UNVERIFIED if any third-party excerpt is used.**  No permission is asserted. |
| Open-access choice and APC responsibility | **UNVERIFIED author decision.**  Listed APC is verified above; personalized amount and funding arrangement are not. |
| Submission-system metadata and file upload | **UNVERIFIED.**  The corresponding author must enter metadata and upload files at the portal. |

## Remaining actions before any submission

1. Confirm full postal addresses, corresponding-author details, coauthor consent/signatures, and exact-version approval.
2. Confirm each item-specific declaration and complete the declarations tool and its generated Word document.
3. Verify the public research-data/code link and any supplementary files after the branch is pushed.
4. Review remaining bibliography DOI/preprint status and any historical provenance/novelty wording before reuse.
5. Compile the flat archive with full standard TeX Live, proofread spelling/grammar, and review residual LaTeX warnings and the optional MSC page flow.
6. Choose subscription or open access and confirm APC/funding arrangements.
7. Enter metadata and upload files only through the authorized corresponding author.

**This checklist does not assert that any of those author-side actions has occurred.**

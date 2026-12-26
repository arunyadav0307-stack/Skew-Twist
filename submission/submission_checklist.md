# Phase 13 submission checklist

**Submission readiness verdict: READY AFTER AUTHOR REVIEW.**  No manuscript has been submitted to the journal and PR #1 has not been merged.

## Official sources consulted

| Source | Verified guidance |
|---|---|
| [Journal Guide for Authors](https://www.sciencedirect.com/journal/finite-fields-and-their-applications/publish/guide-for-authors) | Editable LaTeX source plus PDF; title-page details and full postal addresses; abstract ≤250 words; 1–7 keywords; optional separate highlights (3–5 bullets, each ≤85 characters); citation/reference consistency; declarations; research-data Option C; submission checklist. |
| [Journal open-access information](https://www.sciencedirect.com/journal/finite-fields-and-their-applications/publish/open-access-options) | Subscription/open-access choices; listed APC **USD 3240 excluding taxes**; personalized APC and funding arrangements may differ. |
| [Elsevier LaTeX instructions](https://www.elsevier.com/researcher/author/policies-and-guidelines/latex-instructions) | Build a PDF and bundle editable source, non-TeX-Live classes/packages, and other source material in one flat archive; no subfolders; do not upload LaTeX as supplemental material. |
| [Online submission link](https://submit.elsevier.com/FFA) | Identified by the guide as the portal.  Portal fields and upload behavior were **not tested**. |
| [Elsevier declarations tool](https://declarations.elsevier.com/) | Linked by the guide.  The generated Word declaration was **not created or verified**. |

**Access record:** official pages were re-fetched during Phase 13.  The sandbox clock reported **2026-12-26 UTC**; the session brief date is **2026-12-24 UTC**.  Both timestamps are recorded because they differ.

## Package inventory

| File | Phase 13 status |
|---|---|
| `main_research_paper.tex` | Present; 1,673 lines; 48 unique labels; 28 bibliography entries; assembler reproduction passed. |
| `main_research_paper.pdf` | Present; 30 pages; final local render. |
| `submission/main_research_paper.pdf` | Present; byte-identical separate tested PDF. |
| `submission/title_page.tex` | Present; supplied author details and manuscript-matching front matter.  Full postal addresses/corresponding-author confirmation remain open; optional MSC flows to page 2 in the standalone layout. |
| `submission/cover_letter.md` | Draft present; not sent; date/contact/postal and factual confirmations remain open. |
| `submission/highlights.md` | Present; five bullets, each ≤85 characters (52/47/49/56/63). |
| `submission/abstract_keywords.md` | Present; 215-word rendered abstract and six keywords. |
| `submission/declarations.md` | Present; review summary linking to the unresolved-author register. |
| `submission/author_confirmation_register.md` | Present; lists only facts/decisions still requiring actual confirmation. |
| `submission/submission_checklist.md` | This checklist. |
| `submission/FINAL_SUBMISSION_STATUS.md` | Final Phase 13 review, hashes, compile status, and remaining actions. |
| `submission/latex_source_flat.zip` | Present; three flat members: `main_research_paper.tex`, `elsarticle.cls`, `elsarticle-num.bst`. |
| Figures, tables, artwork | None referenced by the current source; no artwork upload is indicated. |
| Supplementary verification material | **Author decision.**  If uploaded, cite/caption it and confirm accessibility.  LaTeX source must not be uploaded as supplemental material. |

## Mathematical and source integrity

| Check | Result |
|---|---|
| Theorem/proof preservation | **PASS:** relative to Phase 11, all theorem-like blocks and all 21 proof blocks are byte-identical.  No Phase 13 mathematical edits were made. |
| Definitions, notation, and parameter tuples | **PASS for the Phase 13 review:** no notation edits; current explicit tuples are `[[6,4,2]]_9` and `[[6,5,1;1]]_9`, with the general `[[N,K,d_Q;c]]_q` form.  Obsolete tuples are absent. |
| Labels and references | **PASS:** 48 unique labels; 28 bibliography entries and 28 cited keys; no missing or uncited keys. |
| Removed-reference dependency | **PASS:** no `YSGP` key/title or YSGP-dependent provenance sentence remains in the generated manuscript.  Historical records are preserved and excluded from the upload archive. |
| `verify_all.py` | **PASS:** 36/36. |
| Phase 5/6/7 targeted checks | **PASS.** |
| Phase 10 conversion quotient check | **PASS:** 23 subspaces; finite evidence only. |
| `phase52/verify52.py` | Exit **0**; known non-QT `NONE` diagnostic retained. |
| Abstract/keywords/highlights | **PASS:** 215-word abstract, six keywords, five highlights within the limit. |
| PDF content/rendering | **PASS:** both author emails and expected theorem statements are present; no `??`, removed reference/title, obsolete tuples, or internal phase markers.  Pages 1, 2, and 28–30 were rendered and inspected. |
| Per-file PR content/integrity review | **PASS:** all 208 paths inspected for structure; 32 Python files compile, four JSON files parse, both ZIP CRCs and unsafe-path checks pass, all three PDF structures and the PNG signature pass, and the targeted credential-pattern scan found no hits.  Historical placeholders/local paths are preserved only in provenance/original source records. |
| Assembler portability and reproduction | **PASS:** path handling is checkout-relative; another working directory and a relocated copy both reproduce byte-identical source with 48 unique labels and no citation issues. |
| Assembler reproduction | **PASS:** byte-identical source on rerun. |
| Fresh local rebuild comparison | **PASS:** three passes produced 30 pages with extracted text identical to the separately tested PDF. |
| `git diff --check` | **PASS** before staging; staged check is repeated before commit. |

## Clean source ZIP and compile status

| Check | Result |
|---|---|
| ZIP integrity and flat layout | **PASS:** exactly three files at one folder level; no nested directories or local compile overrides. |
| Archived source/class identity | **PASS:** archived TeX matches `main_research_paper.tex`; class matches `source_paper/elsarticle.cls`. |
| Standard TeX Live availability | **UNAVAILABLE:** `pdflatex`, `latex`, `xelatex`, `lualatex`, `tectonic`, and `kpsewhich` are not installed. |
| Clean extraction test with JS harness | **NOT A VALID COMPILATION:** 64 errors and an invalid 13-page PDF despite harness exit 0.  First missing dependency: `ecrm1000.tfm`; other EC metrics are also missing.  The incomplete PDF was rejected. |
| Separately tested PDF | **PASS for the documented local AE/font workaround:** `submission/main_research_paper.pdf`, 30 pages. |
| Full standard-TeX-Live archive compile | **UNVERIFIED:** author must compile and inspect the archive with a complete TeX Live installation. |

## Author information and declarations requiring confirmation

The confirmed names, order, affiliations, and emails are applied in the manuscript/title page.  **Only unresolved facts are listed in [`author_confirmation_register.md`](author_confirmation_register.md).**  In particular:

| Item | Status / required action |
|---|---|
| Corresponding author and full contact details | **OPEN:** confirm designation and current details. |
| Full postal addresses | **OPEN:** supply complete addresses; none was invented. |
| Coauthor consent/signatures and exact-version approval | **OPEN:** obtain and record them. |
| Originality/no concurrent submission | **OPEN:** confirm the submission declaration. |
| Funding and competing interests | **OPEN:** confirm the existing wording and any sponsor/conflict details. |
| Ethics approval | **OPEN if applicable:** no approval is claimed. |
| CRediT contributions and acknowledgements | **OPEN if applicable:** no roles or acknowledgements were invented. |
| Data/code availability — Option C | **OPEN:** verify public link, file accessibility, and any repository/deposit/DOI details after push. |
| Generative-AI disclosure | **OPEN:** approve final wording and responsibility statement. |
| ORCID/present or permanent addresses | **OPEN if applicable:** none was invented. |
| Copyright permissions | **OPEN if applicable:** no permission is asserted. |
| Open access/subscription and APC | **OPEN author decision:** listed APC is USD 3240 excluding taxes; personalized amount/funding is unverified. |
| Portal metadata and upload | **NOT PERFORMED:** authorized corresponding author must complete them. |

## Remaining actions before any submission

1. Complete the unresolved author confirmation register and obtain the declarations-tool Word document.
2. Verify the public research-data/code link and any supplementary files after the branch push.
3. Compile the flat archive with full standard TeX Live, inspect the PDF, and review the optional MSC page flow.
4. Proofread spelling/grammar, review residual LaTeX warnings, and verify remaining bibliography DOI/preprint status.
5. Choose subscription/open access and confirm APC/funding arrangements.
6. Enter metadata and upload files only through the authorized corresponding author.

**This checklist does not assert that any author-side action has occurred.**

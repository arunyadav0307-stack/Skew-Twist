# Phase 16 submission checklist

> **Phase 22 status pointer:** This Phase 16 checklist is retained as historical provenance. Current status is in `../examples/phase22/PHASE22_FINAL_PDF_VISUAL_AUDIT.md`; hosted CI verified the exact PDF hash and rendered 30 pages, but Arena could not retrieve the artifact for visual inspection. Author confirmations remain open (0/14). Do not treat the historical unresolved-compilation row as the current build verdict.

**Submission readiness verdict: HOLD — TECHNICAL ISSUE.**  No manuscript has been submitted to the journal and PR #1 has not been merged.  Clean standard-TeX-Live compilation remains unresolved.  The fill-in author form is [`AUTHOR_CONFIRMATION_FORM.md`](AUTHOR_CONFIRMATION_FORM.md); the Phase 16 author status is [`examples/phase16/PHASE16_AUTHOR_REVIEW_STATUS.md`](../examples/phase16/PHASE16_AUTHOR_REVIEW_STATUS.md), and the full gate report is [`examples/phase16/PHASE16_FINAL_AUTHOR_REVIEW.md`](../examples/phase16/PHASE16_FINAL_AUTHOR_REVIEW.md).

## Official sources consulted

| Source | Verified guidance |
|---|---|
| [Journal Guide for Authors](https://www.sciencedirect.com/journal/finite-fields-and-their-applications/publish/guide-for-authors) | Editable LaTeX source plus PDF; title-page details and full postal addresses; abstract ≤250 words; 1–7 keywords; optional separate highlights (3–5 bullets, each ≤85 characters); citation/reference consistency; declarations; research-data Option C; submission checklist. |
| [Elsevier LaTeX instructions](https://www.elsevier.com/researcher/author/policies-and-guidelines/latex-instructions) | Build a PDF and bundle editable source, non-TeX-Live classes/packages, and other source material in one flat archive; no subfolders; do not upload LaTeX as supplemental material. |
| [Elsevier declarations tool](https://declarations.elsevier.com/) | The journal guide says the tool should always be completed and its Word document uploaded; author signatures are not required.  The tool was not completed here. |
| [Online submission link](https://submit.elsevier.com/FFA) | Identified by the guide as the portal.  Portal fields and upload behavior were **not tested**. |

**Access record:** the official-source requirements above are carried forward from the Phase 14 review. Phase 16 did not test portal fields or upload behavior; the Phase 16 technical verification and compilation limitation are recorded in the linked final author review.

## Package inventory

| File | Phase 16 status |
|---|---|
| `main_research_paper.tex` | Present; 1,673 lines; 48 unique labels; 28 bibliography entries; assembler reproduction passed. |
| `main_research_paper.pdf` | Present; known-good 30-page local render. |
| `submission/main_research_paper.pdf` | Present; byte-identical separate tested PDF. |
| `submission/title_page.tex` | Supplied title/authors/affiliations/emails present; historical one-page local-workaround layout check only.  Full postal addresses and corresponding-author confirmation remain **AUTHOR INPUT REQUIRED**. |
| `submission/cover_letter.md` | Draft, not sent; unresolved date/contact/postal/factual fields marked **AUTHOR INPUT REQUIRED**. |
| `submission/highlights.md` | Five bullets, each ≤85 characters (52/47/49/56/63). |
| `submission/abstract_keywords.md` | Current abstract and six keywords; rendered abstract is 215 words. |
| `submission/declarations.md` | Formal declaration draft; every unconfirmed declaration flagged **AUTHOR INPUT REQUIRED**. |
| `submission/author_confirmation_register.md` | Original Phase 14 register; every open fact/decision marked **AUTHOR INPUT REQUIRED**. |
| `submission/AUTHOR_CONFIRMATION_FORM.md` | New Phase 15 form covering all 14 items with fill-in fields and **AUTHOR TO CONFIRM** markers. |
| `submission/submission_checklist.md` | This checklist. |
| `submission/FINAL_SUBMISSION_STATUS.md` | Phase 16 status, hashes, compile limitations, and remaining actions. |
| `examples/phase15/PHASE15_FINALIZATION_REPORT.md` | Historical Phase 15 verification, artifact, repository, and author-action record. |
| `examples/phase16/PHASE16_AUTHOR_REVIEW_STATUS.md` | Phase 16 status of all 14 author-input items; all remain **AUTHOR INPUT REQUIRED**. |
| `examples/phase16/PHASE16_FINAL_AUTHOR_REVIEW.md` | Phase 16 technical results and final submission-gate verdict. |
| `submission/latex_source_flat.zip` | Three flat members: `main_research_paper.tex`, `elsarticle.cls`, `elsarticle-num.bst`. |
| Figures, tables, artwork | None referenced by the current source; no artwork upload is indicated. |
| Supplementary verification material | **AUTHOR INPUT REQUIRED — author decision.**  If uploaded, cite/caption it and confirm accessibility.  LaTeX source must not be uploaded as supplemental material. |

## Mathematical and source integrity

| Check | Result |
|---|---|
| Theorem/proof preservation | **PASS:** no Phase 16 mathematical edits; the main manuscript source and PDF are unchanged. No broad novelty audit was started. |
| Definitions, notation, and parameter tuples | **PASS:** current explicit tuples remain `[[6,4,2]]_9` and `[[6,5,1;1]]_9`, with the general `[[N,K,d_Q;c]]_q` form. |
| Labels and references | **PASS:** 48 unique labels; 28 bibliography entries and 28 cited keys; no missing or uncited keys. |
| Removed-reference dependency | **PASS:** no `YSGP` key/title or YSGP-dependent provenance sentence remains in the generated manuscript. |
| `verify_all.py` | **PASS:** 36/36. |
| Phase 5/6/7 targeted checks | **PASS.** |
| Phase 10 conversion quotient check | **PASS:** 23 subspaces; finite evidence only. |
| `phase52/verify52.py` | Exit **0**; known non-QT `NONE` diagnostic retained. |
| Assembler relocated reproduction | **PASS:** two temporary-copy runs were byte-identical to each other and the repository TeX; 1,673 lines, 48 unique labels, no undefined references or citation-key mismatches. No repository file was overwritten. |
| Abstract/keywords/highlights | **PASS:** 215-word abstract, six keywords, five highlights within the limit. |
| PDF content | **PASS:** both PDF copies strict-read as 30 pages with extractable text; both author emails are present; no `??`, removed reference/title, obsolete tuples, or internal phase markers were found. |
| Title-page layout | **Historical Phase 14 local-workaround check:** one page, zero error lines, both authors and emails present. It was not rerun as a standard TeX Live compilation in Phase 16. The title page still contains internal author-input comments. |
| `git diff --check` | **PASS** before staging; staged check is repeated before commit. |

## Clean source ZIP and compile status

| Check | Result |
|---|---|
| ZIP integrity and flat layout | **PASS:** exactly three files at one folder level; no nested directories or local compile overrides. |
| Archived source/class identity | **PASS:** archived TeX matches `main_research_paper.tex`; class matches `source_paper/elsarticle.cls`. |
| Standard TeX Live availability | **UNAVAILABLE:** native `pdflatex`, `latex`, `xelatex`, `lualatex`, `tectonic`, `kpsewhich`, and `tlmgr` are not installed; no full standard installation is available. |
| Phase 14 clean-extraction diagnostic | **NOT A VALID COMPILATION:** three harness passes returned 0, but the final log has 64 `!` errors and an invalid 13-page PDF. The output was rejected and was not supplied. Phase 16 did not attempt a standard compile because the proper toolchain/font metrics are unavailable. |
| Exact observed font limitation | **15 missing EC TFM metrics:** `ecbx1200`, `ecit1200`, `ecti0600`, `ecti0700`, `ecti0800`, `ecti1000`, `ecti1200`, `ecrm0600`, `ecrm0700`, `ecrm0800`, `ecrm1000`, `ecrm1200`, `ecrm1728`, `ectt1000`, `ectt1200` (`.tfm`). |
| Harness font-generation limitation | `kpathsea: pipe(): Function not implemented` appears in the pass logs. |
| Optional class dependencies in old JS tree | `expl3.sty`, `xparse.sty`, `etoolbox.sty`, `endfloat.sty`, and `txfonts.sty` are absent; the class references some only conditionally, and they were not the reported fatal errors. |
| Separately tested PDF | **PASS for the documented local AE/font workaround:** `submission/main_research_paper.pdf`, 30 pages. |
| Full standard-TeX-Live archive compile | **UNVERIFIED — TECHNICAL HOLD:** the authors must provide a complete TeX Live installation with required EC metrics, compile and inspect the archive, and supply valid checked output before submission. |

## Author information and declarations requiring confirmation

The supplied names, order, affiliations, and emails are applied in the manuscript/title page for review. **All 14 items remain `AUTHOR INPUT REQUIRED` in [`author_confirmation_register.md`](author_confirmation_register.md) and `AUTHOR TO CONFIRM` in [`AUTHOR_CONFIRMATION_FORM.md`](AUTHOR_CONFIRMATION_FORM.md).** See the Phase 16 [`author review status`](../examples/phase16/PHASE16_AUTHOR_REVIEW_STATUS.md) for the item-by-item assessment.

| Item | Status / required action |
|---|---|
| Corresponding author and full contact details | **AUTHOR INPUT REQUIRED:** confirm designation and current details. |
| Full postal addresses | **AUTHOR INPUT REQUIRED:** supply complete addresses; none was invented. |
| Coauthor approval and any required consent/signatures | **AUTHOR INPUT REQUIRED:** approve the exact version; no consent or signature is asserted. |
| Originality/no concurrent submission/responsible authorities | **AUTHOR INPUT REQUIRED:** confirm all submission declarations. |
| Funding and competing interests | **AUTHOR INPUT REQUIRED:** confirm or replace the existing wording and complete the declarations tool. |
| Ethics approval | **AUTHOR INPUT REQUIRED if applicable:** no approval is claimed. |
| CRediT contributions and acknowledgements | **AUTHOR INPUT REQUIRED if applicable:** no roles or acknowledgements were invented. |
| Data/code availability — Option C | **AUTHOR INPUT REQUIRED:** verify public link, file accessibility, and any repository/deposit/DOI details after final push. |
| Generative-AI disclosure | **AUTHOR INPUT REQUIRED:** approve final wording and responsibility statement. |
| ORCID/present or permanent addresses | **AUTHOR INPUT REQUIRED if applicable:** none was invented. |
| Copyright permissions | **AUTHOR INPUT REQUIRED if applicable:** no permission is asserted. |
| Declarations-tool Word document | **AUTHOR INPUT REQUIRED:** complete the tool and upload its `.doc`/`.docx` output; this draft is not a substitute. |
| Open access/subscription and APC | **AUTHOR INPUT REQUIRED:** choose and confirm funding arrangements. |
| Portal metadata and upload | **NOT PERFORMED:** authorized corresponding author must complete them. |

## Remaining actions before any submission

1. **Clear the technical hold:** provide a complete standard TeX Live installation with the required EC metrics; cleanly compile `submission/latex_source_flat.zip`; inspect the log and valid PDF; and supply checked output. Do not use the rejected 13-page diagnostic.
2. Complete all 14 items in `AUTHOR_CONFIRMATION_FORM.md` (the register retains **AUTHOR INPUT REQUIRED**) and obtain the declarations-tool Word document.
3. Verify the public research-data/code link and any supplementary files after the final branch push.
4. Finalize the title page and cover letter only after confirmation, removing internal comments/placeholders from the final upload versions.
5. Complete spelling/grammar review, residual LaTeX-warning review, final keyword/portal metadata confirmation, and remaining bibliography DOI/preprint checks.
6. Choose subscription/open access and confirm APC/funding arrangements.
7. Enter metadata and upload files only through the authorized corresponding author after the technical hold is cleared and all required confirmations are complete.

**This checklist does not assert that any author-side action has occurred.**

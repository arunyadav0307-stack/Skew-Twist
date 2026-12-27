# Phase 15 final submission status

**Submission readiness verdict: READY FOR AUTHOR CONFIRMATION.**  Phase 15 is an author-input and package-finalization review, not journal submission.  No manuscript has been submitted to the journal and PR #1 has not been merged.

The fill-in form is [`AUTHOR_CONFIRMATION_FORM.md`](AUTHOR_CONFIRMATION_FORM.md).  The complete Phase 15 verification, artifact, and author-action record is [`examples/phase15/PHASE15_FINALIZATION_REPORT.md`](../examples/phase15/PHASE15_FINALIZATION_REPORT.md).

## Phase 15 repository review

- Branch: `arena/fbca6d70-skew-twist`; the Phase 14 base was remote commit `b6f9d01378d759244dee1f928581a4811679367c`.
- PR #1: https://github.com/arunyadav0307-stack/Skew-Twist/pull/1 — open and unmerged at the start of Phase 15.
- The initial local checkout had a stale grafted HEAD and an index that did not describe the worktree.  A fetch restored the remote commit; nine missing remote-tracked files under the platform-excluded `build/` directory were restored from that commit without overwriting existing files.  A mixed HEAD/index reset then made the checkout clean.  All 208 remote-tracked files were verified byte-for-byte against the worktree; there were no extra unignored files or content mismatches.
- Phase 15 created the author form and finalization report and updated administrative submission documents.  It did not change theorem statements, proof bodies, definitions, notation, parameter claims, the main manuscript source, either PDF, or the flat source ZIP.  No broad mathematical novelty audit was started.

## Author confirmation and declarations

The supplied author names, order, affiliations, and email addresses are applied in the manuscript and title-page source for author review.  The existing corresponding-author designation is retained for review but is **AUTHOR INPUT REQUIRED**.

[`AUTHOR_CONFIRMATION_FORM.md`](AUTHOR_CONFIRMATION_FORM.md) covers all 14 Phase 14 outstanding items with exact required information, rationale, fill-in fields, and **AUTHOR TO CONFIRM** markers.  [`author_confirmation_register.md`](author_confirmation_register.md) retains the original register with every open item marked **AUTHOR INPUT REQUIRED**, including:

- corresponding-author designation/current contact details and full postal addresses;
- all-author approval of the exact version and any required consent/signatures;
- originality, no concurrent submission, responsible-authority approval, funding, competing interests, ethics, CRediT/acknowledgements, data/code Option C, generative-AI wording, conditional ORCID/addresses, copyright permissions, declarations-tool output, and publication/APC choice.

[`declarations.md`](declarations.md) is a formal **draft declaration document**, not a fabricated declaration.  It records supplied identifying information and flags every unconfirmed declaration for approval.  The official journal guide says the declarations tool should always be completed and its resulting `.doc`/`.docx` file uploaded; that tool and Word output remain **AUTHOR INPUT REQUIRED**.  This Markdown draft is not a substitute.

## Standard LaTeX source bundle

`submission/latex_source_flat.zip` passes integrity and structural checks:

- Exactly three flat members: `main_research_paper.tex`, `elsarticle.cls`, and `elsarticle-num.bst`.
- No nested folders, generated logs, local `t1cmr.fd`, or compile-modified class are included.
- The archived TeX is byte-identical to `main_research_paper.tex`; the archived class and bibliography style are byte-identical to their `source_paper/` counterparts.
- There are no external figures, tables, or input files required by the current manuscript.

**Standard compilation status: UNVERIFIED / NOT SUCCESSFUL IN THIS SANDBOX.**  Native `pdflatex`, `latex`, `xelatex`, `lualatex`, `tectonic`, `kpsewhich`, and `tlmgr` are unavailable, and no full standard TeX Live installation is available.  The current workspace contains the tracked JS harness but not the ignored full TeX tree/worker needed for a valid clean compilation run.

The Phase 14 clean-extraction diagnostic is retained as a limitation, not as a successful Phase 15 compile.  Three harness passes returned exit 0, but the final log contained **64 `!` error lines** and an invalid **13-page, 247,710-byte PDF**.  That output was rejected and is not supplied as the manuscript PDF.  The pass logs contained `kpathsea: pipe(): Function not implemented` while attempting font generation.

The exact missing EC TFM metrics observed in that diagnostic were:

```text
ecbx1200.tfm  ecit1200.tfm  ecti0600.tfm  ecti0700.tfm  ecti0800.tfm
ecti1000.tfm  ecti1200.tfm  ecrm0600.tfm  ecrm0700.tfm  ecrm0800.tfm
ecrm1000.tfm  ecrm1200.tfm  ecrm1728.tfm  ectt1000.tfm  ectt1200.tfm
```

The old JS tree also lacks `expl3.sty`, `xparse.sty`, `etoolbox.sty`, `endfloat.sty`, and `txfonts.sty`; the unmodified class references some of these only conditionally, so they were not the reported fatal errors.  A full standard TeX Live installation would normally supply the standard packages and EC fonts.  No sandbox-specific font hack was added to the upload ZIP.

The known-good PDF is preserved at `submission/main_research_paper.pdf` and is byte-identical to `main_research_paper.pdf`: **30 pages**, rendered with the repository’s documented local AE/font workaround.  It is not represented as a clean standard-TeX-Live compilation.  The Phase 14 standalone title-page test was a temporary one-page layout check only, not a standard TeX Live result; Phase 15 did not claim a new compile.

## Package inventory and requirements

| Item | Phase 15 status |
|---|---|
| `main_research_paper.tex` | Final editable source; assembler reproduction passed; 1,673 lines, 48 unique labels, 28 bibliography entries. |
| `main_research_paper.pdf` | Known-good local render; strict PDF read passed; 30 pages. |
| `submission/main_research_paper.pdf` | Byte-identical separate tested PDF for the package. |
| `submission/title_page.tex` | Supplied title/authors/affiliations/emails present; full postal addresses and corresponding-author confirmation remain **AUTHOR INPUT REQUIRED**. |
| `submission/cover_letter.md` | Draft, not sent; date, corresponding-author details, postal address, and factual confirmations are marked **AUTHOR INPUT REQUIRED**. |
| `submission/highlights.md` | Five bullets; counts 52/47/49/56/63, all ≤85 characters. |
| `submission/abstract_keywords.md` | Current manuscript abstract and six keywords; rendered abstract is 215 words. Final keyword/portal metadata remains **AUTHOR INPUT REQUIRED**. |
| `submission/declarations.md` | Formal declaration draft; unconfirmed items flagged **AUTHOR INPUT REQUIRED**. Declarations-tool Word document remains open. |
| `submission/author_confirmation_register.md` | Original Phase 14 register; every open item marked **AUTHOR INPUT REQUIRED**. |
| `submission/AUTHOR_CONFIRMATION_FORM.md` | New Phase 15 form; all 14 items have **AUTHOR TO CONFIRM** markers and fill-in fields. |
| `submission/submission_checklist.md` | Phase 15 requirements and verification checklist. |
| `examples/phase15/PHASE15_FINALIZATION_REPORT.md` | Phase 15 verification results, updates, artifact state, and exact author actions. |
| `submission/latex_source_flat.zip` | Flat structural package passed; standard compilation remains unverified as detailed above. |

No figures, tables, tabular environments, or included artwork are referenced by the current manuscript, so no artwork upload is indicated.  LaTeX source must be uploaded as source files, not as supplemental material.

## Artifact hashes

```text
main_research_paper.tex
f4a3db3ffe9954dc8b9e2293bf7c9bddf05b2d32d037d1b4f7ab8fee17c66722

main_research_paper.pdf and submission/main_research_paper.pdf
00bf6f7698e24b944531bf57db4ace43bf34840ccf32f14c0365c201a1bcd98a

submission/latex_source_flat.zip
6a15b82c329573b89645b5b9ea7ffa3adaa50fb42a9485283c8df92e54ac5aca

submission/title_page.tex
d956a5062424f597dbd4569ec526e2ed9fa75ec5efbbcf4463ab431219bea564
```

## Official journal requirements

Official sources reviewed for this package:

- [Journal Guide for Authors](https://www.sciencedirect.com/journal/finite-fields-and-their-applications/publish/guide-for-authors)
- [Elsevier LaTeX instructions](https://www.elsevier.com/researcher/author/policies-and-guidelines/latex-instructions)
- [Elsevier declarations tool](https://declarations.elsevier.com/)

| Requirement | Phase 15 status |
|---|---|
| Editable manuscript source plus PDF | **Prepared:** TeX and separate known-good PDF are present; clean standard compilation is unverified. |
| Flat LaTeX source archive with non-TeX-Live dependencies | **Structurally prepared:** three flat members and class/style included; no sandbox font hack included. |
| Title, authors/order, affiliations, corresponding-author email | **Supplied values applied; full postal addresses and corresponding-author confirmation remain open.** |
| Abstract ≤250 words; 1–7 keywords | **PASS:** 215 words and six keywords. |
| 3–5 separate highlights, each ≤85 characters | **PASS:** five bullets, all within the limit. |
| Citation/reference consistency | **PASS for internal consistency:** 28/28 keys match; external bibliographic/DOI verification was not repeated. |
| Declarations tool and Word document | **AUTHOR INPUT REQUIRED:** official guide requires the tool; it was not completed. |
| Research data — Option C | **AUTHOR INPUT REQUIRED:** confirm public repository/dataset link, accessibility, and any deposit/DOI or explanation after final push. |
| Open access/subscription and APC | **AUTHOR INPUT REQUIRED:** author choice and funding arrangement remain open. |
| Portal metadata and upload | **NOT PERFORMED:** authorized corresponding author must complete them. |

## Phase 15 verification results

- `python3 -B verify_all.py`: exit **0**, **36/36 PASS**.
- Phase 5 regime-A closure check: exit **0**, **PASS**.
- Phase 6 independent F9 check: exit **0**, **PASS**.
- Phase 7 slot-symmetry check: exit **0**, **PASS**.
- Phase 10 conversion quotient check: exit **0**, **PASS**, 23 subspaces.
- `phase52/verify52.py`: exit **0**, with the known non-QT `NONE` diagnostic retained.
- Assembler reproduction from the repository and a relocated copy: **byte-identical**, 48 unique labels, no missing/uncited keys.
- Citation/label check: 48 unique labels, 122 references with no undefined targets, 28 bibliography entries and 28 cited keys with no mismatches.
- PDF copies match; strict PDF reading found 30 pages and extractable text on every page; abstract, keywords, highlights, author emails, and flat ZIP contents checked.
- These are finite checks, not new universal proofs or claims of priority, records, optimality, or novelty.

## Remaining author actions

1. Complete every item in [`AUTHOR_CONFIRMATION_FORM.md`](AUTHOR_CONFIRMATION_FORM.md), including full postal addresses and corresponding-author/all-author approvals; the register retains **AUTHOR INPUT REQUIRED** markers.
2. Complete the Elsevier declarations tool and upload its resulting Word document; approve the declaration draft rather than treating it as confirmed.
3. Verify the public research-data/code link and any required repository/deposit/DOI details after the final branch push.
4. Compile `submission/latex_source_flat.zip` with a full standard TeX Live installation and inspect the resulting PDF; the 15 missing EC metrics above are the observed sandbox limitation.
5. Complete spelling/grammar review, residual LaTeX-warning review, final keyword/portal metadata confirmation, and remaining bibliography DOI/preprint checks.
6. Choose subscription/open access and confirm APC responsibility, then enter metadata and upload only through the authorized corresponding author.

## Git and PR record

The Phase 15 changes are based on `b6f9d01378d759244dee1f928581a4811679367c` and are limited to the intended Phase 15 administrative files.  The initial implementation commit was `5a14d61d95650b2ab44689b0fd6a952644c87c4e`; the final report-only follow-up is on the same branch.  No force-push, PR merge, or journal submission is authorized.  After the final push, local HEAD, remote HEAD, and PR #1 `headRefOid` are checked for equality; the exact final identifiers and clean-worktree result are recorded in the session completion message, while the Phase 15 report records the state relationships and the reason a commit's own hash is not embedded.

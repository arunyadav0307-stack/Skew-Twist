# Phase 21 — Author Confirmation and Final Submission Readiness

## Scope and decision

- Branch: `arena/fbca6d70-skew-twist`.
- Starting HEAD: `a1d4dc9c067229eefb57d7c415457087dc4b0e48`.
- PR #1 was **OPEN and unmerged** at the start of this phase.
- Target journal: *Finite Fields and Their Applications*.
- This phase is an administrative readiness review, not a journal submission.
- No theorem statement, proof body, manuscript source, reference PDF, or source ZIP was changed.

**Current readiness verdict: HOLD — AUTHOR CONFIRMATION AND INDEPENDENT PDF VISUAL REVIEW REQUIRED.** The Phase 18 hosted build and remote artifact recovery are successful, but the manuscript is not author-confirmed or submission-ready.

The concise author-only action list is [`AUTHOR_ACTION_REQUIRED.md`](../../AUTHOR_ACTION_REQUIRED.md). The Phase 20 recovery record is [`PHASE20_ARTIFACT_RECOVERY_AND_VISUAL_REVIEW.md`](../phase20/PHASE20_ARTIFACT_RECOVERY_AND_VISUAL_REVIEW.md).

## Verified journal and publisher requirements

Official pages fetched during this phase:

- [Journal Guide for Authors](https://www.sciencedirect.com/journal/finite-fields-and-their-applications/publish/guide-for-authors)
- [Journal open-access options and APC](https://www.sciencedirect.com/science/journal/10715797/publish/open-access-options)
- [Elsevier LaTeX instructions](https://www.elsevier.com/researcher/author/policies-and-guidelines/latex-instructions)
- [Elsevier declarations tool](https://declarations.elsevier.com/)

| Requirement | Verified official guidance | Phase 21 assessment |
|---|---|---|
| Target and scope | The journal covers finite-field theory and applications, including algebraic coding theory. The manuscript declares `\journal{Finite Fields and Their Applications}`. | Target journal and scope match the current manuscript; no submission was made. |
| Editable source and PDF | Submit editable `.tex` source and a PDF when LaTeX is used; a PDF is not an acceptable source file. Bundle source and non-TeX-Live dependencies in one flat archive without subfolders. | `submission/latex_source_flat.zip` passes structure and source-identity checks. The stale root package is excluded. |
| Title page | Provide accurate author names/order, full institutional postal addresses including country, and a clearly designated corresponding author with email. | Supplied names/order/institutional/city/country values and emails are consistent. Full postal addresses and current corresponding-author confirmation remain open. |
| Abstract | Concise factual abstract, maximum 250 words. | Current TeX abstract and `submission/abstract_keywords.md` match exactly after whitespace normalization. The earlier PDF-text count was 215 words; no new rendered-PDF count is claimed. |
| Keywords | Provide 1–7 English keywords; the current guide also says to avoid multiword keywords using “and” or “of”. | Six keywords and three MSC entries match the manuscript. The current multiword phrases require author review of the final keyword/portal metadata; no keyword text was changed. |
| Highlights | Optional separate editable file with 3–5 bullets, each at most 85 characters including spaces. | Five bullets are present; measured counts are 52, 47, 49, 56, and 63 characters, all within the limit. |
| Declarations | The guide says the declarations tool should always be completed and its resulting Word document uploaded; author signatures are not required. | No `.doc`/`.docx` tool output is present. `submission/declarations.md` remains a draft, not a substitute. |
| Research data | Option C requires deposit in a relevant repository and a dataset link, or an explanation if sharing is not possible. | The manuscript names the repository, but final accessibility, deposit/DOI/explanation, and supplementary-material decisions remain author inputs. |
| References | Cited and listed references must correspond reciprocally; sources must be real and complete, with DOIs where available. | Internal audit passed: 28 unique bibliography entries and 28 cited keys, with no missing or uncited keys. External DOI/preprint verification was not repeated. |
| Publication route/APC | Subscription and open access are options. The official page lists APC **USD 3240 excluding taxes**; personalized pricing may differ. | Author choice, taxes/personalized quote, payer/funding arrangement, and portal approval remain open. |

These are verified requirements, not assertions that any author declaration, deposit, permission, APC choice, portal entry, or upload has occurred.

## A. Confirmed complete

- Repository state was verified: branch `arena/fbca6d70-skew-twist`, clean worktree, matching local/remote HEAD at the start, and PR #1 open/unmerged.
- Current source identity: `main_research_paper.tex` SHA-256 `f4a3db3ffe9954dc8b9e2293bf7c9bddf05b2d32d037d1b4f7ab8fee17c66722`; assembler reproduction left it byte-identical.
- Internal citation/label audit: 48 unique labels, 28 unique bibliography entries, 28 cited keys, no missing/uncited keys, and no undefined reference targets.
- Flat source ZIP: SHA-256 `6a15b82c329573b89645b5b9ea7ffa3adaa50fb42a9485283c8df92e54ac5aca`; CRC passed; exactly three flat members (`main_research_paper.tex`, `elsarticle.cls`, `elsarticle-num.bst`); archived files match their sources; no temporary names were found.
- Current title, author order, supplied institutional/city affiliation values, and emails are consistent across the manuscript, title-page source, cover-letter draft, and declaration draft. Full postal addresses and corresponding-author confirmation remain open.
- Abstract source/document match, six keywords, three MSC entries, and five highlights with verified character counts were checked.
- The target journal and the official requirements above were checked against current publisher guidance.

## B. Author decisions still required

**All 14 items in `submission/AUTHOR_CONFIRMATION_FORM.md` remain open for the current exact package.** The Phase 16 review found 0/14 complete; no new author-confirmed form or declaration was supplied in Phase 21. Earlier approvals are preserved only as historical provenance and are not current exact-version approval.

The author must resolve the items in [`AUTHOR_ACTION_REQUIRED.md`](../../AUTHOR_ACTION_REQUIRED.md), including:

1. corresponding-author/contact details and both full postal addresses;
2. exact-version coauthor approval and submission/originality declarations;
3. funding, competing interests, ethics, CRediT/acknowledgements, research-data Option C, and generative-AI wording;
4. conditional ORCID/addresses and copyright permissions;
5. the official declarations-tool Word document;
6. publication/APC choice, final keyword/portal metadata, and authorized upload responsibility.

No author fact or approval has been invented.

## C. Technical and build status

- **Phase 18 hosted standard build: PASS.** Run `52040100624` completed successfully with three passes, 30 generated/reference pages, and Letter page size.
- **Exact original artifact recovered remotely:** recovery run `52041687581` downloaded original artifact `17948350824` on GitHub’s runner. Release tag `phase20-recovery-52041687581-1`, asset `main_research_paper.pdf`, has GitHub digest `sha256:663ce49a31622ec800d72880e0759b48d10a27ea8cdb1887c3e6e0f091b9ee9b`, matching the expected Phase 18 hash.
- The earlier fresh-rebuild release `phase20-recovery-52041208474-1` has digest `923813e0d598aa76c8b7f7a0e71660ab64e26d1c8f8cebae775154b024e9ea8d` and is **not** the exact Phase 18 artifact.
- The Phase 16 clean-compilation hold is therefore superseded for the archived source by the successful hosted standard build. This does not clear visual review or author confirmation.
- `Skew-Twist-final-package.zip` is a stale archival package: 138 members, older TeX/PDF content, and three build logs. Its TeX does not match the current source. **Do not use it for journal upload.** Preserve it as history; use only the verified flat source ZIP and the exact reviewed PDF after authorization.
- The build and recovery workflows do not submit the paper, merge PR #1, or commit generated output.

## D. PDF visual-review status

**PENDING — independent page-by-page visual review is not complete.** The exact recovered asset is publicly identified at:

```text
https://github.com/arunyadav0307-stack/Skew-Twist/releases/download/phase20-recovery-52041687581-1/main_research_paper.pdf
Expected SHA-256: 663ce49a31622ec800d72880e0759b48d10a27ea8cdb1887c3e6e0f091b9ee9b
```

This sandbox could not save the actual bytes or render images. The preserved PDFs at `main_research_paper.pdf` and `submission/main_research_paper.pdf` remain unchanged references and were not substituted for the current build artifact. No title-page, equation, table, font, citation, layout, or last-page visual conclusion is claimed.

## E. Submission blockers

1. All 14 author-input/declaration items remain unresolved.
2. Full postal addresses and current corresponding-author/contact confirmation are missing.
3. Exact-version coauthor approval, originality/no-concurrent-submission declarations, and responsible-authority confirmation are not recorded.
4. Funding, competing-interest, ethics, CRediT/acknowledgement, research-data, generative-AI, ORCID/address, and copyright decisions remain open.
5. The official Elsevier declarations-tool `.doc`/`.docx` output is absent; the Markdown draft is insufficient.
6. Final title-page/cover-letter placeholders and internal instructions must be resolved before upload.
7. Final keyword/portal metadata needs author review against the current multiword-keyword guidance.
8. External bibliography DOI/preprint verification was not repeated; only internal citation consistency is confirmed.
9. Research-data Option C accessibility/deposit/explanation and supplementary-material decisions remain open.
10. Subscription/open-access choice, APC/tax/personalized quote, payer arrangement, and portal approval remain open.
11. Independent 30-page PDF visual review remains pending.
12. The stale root `Skew-Twist-final-package.zip` must not be uploaded.

## F. Exact next action for the author

1. Complete `submission/AUTHOR_CONFIRMATION_FORM.md` and [`AUTHOR_ACTION_REQUIRED.md`](../../AUTHOR_ACTION_REQUIRED.md) with actual author-confirmed values, explicit not-applicable reasons, and required evidence/attachments.
2. On a network-enabled machine, retrieve and independently verify the exact recovered PDF, then inspect all 30 rendered pages:

   ```bash
   gh release download phase20-recovery-52041687581-1 \
     --pattern main_research_paper.pdf \
     --dir /path/to/an/empty-directory

   sha256sum /path/to/an/empty-directory/main_research_paper.pdf
   ```

   Expected hash: `663ce49a31622ec800d72880e0759b48d10a27ea8cdb1887c3e6e0f091b9ee9b`.
3. After both the author inputs and visual review are complete, the authorized corresponding author must finalize the title page, cover letter, declarations, and portal metadata. **Do not upload or submit the paper until those steps are complete.**

## Checks and repository scope

- `python3 -B verify_all.py`: **36/36 checks PASS**.
- Assembler reproduction, flat-ZIP CRC/structure/source matching, citation/label audit, highlight counts, and `git diff --check` were performed.
- Phase 21 changes are limited to documentation/status pointers and the declaration draft’s unconfirmed repository-value note. No generated PDF, source ZIP, theorem statement, or proof body was modified.
- The paper was not submitted, PR #1 was not merged, and `main` was not modified. Final remote HEAD and clean-worktree results are reported after the Phase 21 commit/push.

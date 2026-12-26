# Phase 13 final submission status

**Submission readiness verdict: READY AFTER AUTHOR REVIEW.**  The final repository/PR review is complete.  No manuscript has been submitted to the journal, the PR has not been merged, and Phase 14 has not been started.

## Phase 13 repository and PR review

- Review start: branch `arena/fbca6d70-skew-twist`, local and remote HEAD `790ed2d2d2a96d66d786822d19abc696e95d9e03`, clean worktree.
- PR #1: https://github.com/arunyadav0307-stack/Skew-Twist/pull/1 — open, mergeable, and not merged.
- The PR inventory contained **207 unique files** at the start of Phase 13.  There were no deleted files; `README.md` was the only file modified relative to the base, with the remaining files added by the preserved project history.  The Phase 12 commit added the expected 13 manuscript/submission files.
- All Phase 0–12 audit evidence, historical source papers, and historical submission records were preserved.  The current submission package is under `submission/`; older root-level checklists and archives are historical records, not the current upload set.
- A per-file content/integrity pass covered all **208 PR paths**: 202 UTF-8 text files, 32 Python sources compiled successfully, four JSON files parsed, two ZIPs passed CRC and unsafe-path checks, three PDFs had valid header/EOF structure, and one PNG had a valid signature.  A targeted credential-pattern scan found no hits.  Historical placeholders and sandbox paths remain only in preserved provenance records or the original `source_paper/` file; the current upload ZIP does not contain them.
- The pass found one current build-portability defect: `build/assemble.py` hardcoded `/home/user/Skew-Twist`.  It now resolves paths relative to the script.  Running from another working directory and from a relocated copy both reproduce the original manuscript byte-for-byte; this is not a mathematical edit.
- Phase 13 changes are limited to the stale current-status README, the canonical assembler's path handling, the submission review documents, and the new unresolved-author-confirmation register.  No unrelated files were reset or discarded.

## Final mathematical integrity verdict

**PASS for the Phase 13 integrity review; no mathematical issue was found and no speculative repair was made.**

- The generated manuscript is byte-identical to the reviewed Phase 12 source after rerunning `build/assemble.py` from the repository and from a relocated copy.
- A fresh three-pass local rebuild produced 30 pages with extracted text identical to the separately tested PDF; the supplied tested PDF remains the package artifact.
- Relative to the Phase 11 source, all theorem (4), lemma (6), proposition (8), corollary (1), definition (4), example (2), and proof (21) blocks are byte-identical.  No theorem statement, proof, definition, notation, or mathematical scope was rewritten in Phase 13.
- The manuscript contains 48 unique labels, 28 unique bibliography entries, and 28 unique cited keys.  There are no missing citation keys, uncited bibliography entries, or undefined label references.
- The current manuscript contains no `YSGP` key or removed manuscript title.  The removed provenance sentence was the only YSGP-dependent citation in the generated manuscript; the remaining provenance language does not rely on that deleted reference.  Historical files retain their original audit/source claims and are not part of the upload bundle.
- Parameter tuples in the current manuscript are the general `[[N,K,d_Q;c]]_q` form and the explicit `[[6,4,2]]_9` and `[[6,5,1;1]]_9` examples.  Obsolete tuples `[[6,5,2;1]]` and `[[6,4,1]]` are absent from the current manuscript and PDF.
- `python3 -B verify_all.py`: **36/36 PASS**.  Phase 5/6/7 targeted checks passed.  Phase 10 conversion quotient checks passed for **23 subspaces**.  `phase52/verify52.py` exited 0 with its known non-QT `NONE` diagnostic.  These are finite checks, not new universal proofs.

## Author and declaration status

The supplied author details are applied in the manuscript and `submission/title_page.tex`: Arun Kumar Yadav and Vipin Gupta, in that order, with the supplied affiliations and email addresses.  The existing corresponding-author designation is retained but still requires confirmation.

[`submission/author_confirmation_register.md`](author_confirmation_register.md) lists **only unresolved facts and decisions**.  It includes full postal addresses, corresponding-author confirmation, coauthor consent/signatures and exact-version approval, originality/no concurrent submission, funding, competing interests, ethics applicability, CRediT/acknowledgements, data/code link verification, generative-AI wording, conditional ORCID/addresses, copyright permissions, and the publication/APC choice.  No missing fact has been invented.  `submission/declarations.md` links to that register and retains the existing manuscript declarations only for author review.

## Clean LaTeX source ZIP

`submission/latex_source_flat.zip` passes ZIP integrity and structural checks:

- Exactly three flat members: `main_research_paper.tex`, `elsarticle.cls`, and `elsarticle-num.bst`.
- No nested folders, generated logs, local `t1cmr.fd`, or compile-modified class are included.
- The archived TeX is byte-identical to `main_research_paper.tex`; the archived class is byte-identical to `source_paper/elsarticle.cls`.
- The manuscript uses the Elsevier class and standard TeX Live packages (`fontenc`, `amsmath`, `amssymb`, `amsthm`, `hyperref`, and class dependencies); there are no external figures, tables, or input files requiring additional manuscript assets.

**Standard compilation status: UNVERIFIED / NOT SUCCESSFUL IN THIS SANDBOX.**  Standard `pdflatex`, `latex`, `xelatex`, `lualatex`, `tectonic`, and `kpsewhich` are unavailable.  A fresh extraction test using the repository’s JS harness produced **64 errors** and an invalid **13-page** PDF, despite the harness returning exit 0.  The first missing dependency is `ecrm1000.tfm` (`T1/cmr/m/n/10`); other EC metrics such as `ecrm1200.tfm`, `ecbx1200.tfm`, and `ecti1200.tfm` are also unavailable.  The resulting 13-page PDF was rejected and is not supplied as the manuscript PDF.

The separately tested PDF is **`submission/main_research_paper.pdf`** (byte-identical to `main_research_paper.pdf`): 30 pages, rendered with the repository’s documented local AE/font workaround.  A full standard TeX Live compile of the flat archive remains an author action; no successful standard compilation is claimed.

## Final package review

| Item | Phase 13 status |
|---|---|
| `main_research_paper.tex` | Final editable source; assembler reproduction passed; 1,673 lines, 48 labels, 28 bibliography entries. |
| `main_research_paper.pdf` | Final locally rendered PDF; 30 pages; content and rendering checks passed. |
| `submission/main_research_paper.pdf` | Byte-identical separate tested PDF for the submission package. |
| `submission/title_page.tex` | Supplied title/authors/affiliations/emails present; front matter matches the manuscript.  Full postal addresses and corresponding-author confirmation remain open.  The standalone class layout places the optional MSC line on page 2; author layout review remains. |
| `submission/cover_letter.md` | Draft present; not sent.  Date, corresponding-author details, postal address, and factual confirmations remain open. |
| `submission/highlights.md` | Five bullets; counts 52/47/49/56/63, all ≤85 characters. |
| `submission/abstract_keywords.md` | Manuscript abstract and six keywords; rendered abstract is 215 words. |
| `submission/declarations.md` | Review summary retained; links to the unresolved-author register. |
| `submission/author_confirmation_register.md` | New Phase 13 register containing only unresolved author facts/decisions. |
| `submission/submission_checklist.md` | Updated Phase 13 requirements and verification checklist. |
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
e6966549261cee42e1f94fa77e46062e795cd932e047f12d7fbfd9d2b5446caa
```

## Journal requirement status

Official sources re-checked during Phase 13:

- [Journal Guide for Authors](https://www.sciencedirect.com/journal/finite-fields-and-their-applications/publish/guide-for-authors)
- [Journal open-access information](https://www.sciencedirect.com/journal/finite-fields-and-their-applications/publish/open-access-options)
- [Elsevier LaTeX instructions](https://www.elsevier.com/researcher/author/policies-and-guidelines/latex-instructions)

**Access record:** the sandbox clock reported **2026-12-26 UTC** at the Phase 13 fetch; the session brief date is **2026-12-24 UTC**.  Both are recorded because they differ.  The submission portal and declarations tool were not accessed.

| Requirement | Status |
|---|---|
| Editable manuscript source plus PDF | **Prepared:** TeX and separate PDF are present. |
| Flat LaTeX source archive with required non-TeX-Live dependencies | **Structurally prepared:** three flat members and class/style included.  Full standard compilation is unverified. |
| Title, author names/order, affiliations, corresponding-author email | **Supplied values applied; confirmation and full postal addresses remain open.** |
| Abstract ≤250 words; 1–7 keywords | **PASS:** 215 words and six keywords. |
| 3–5 separate highlights, each ≤85 characters | **PASS:** five bullets, all within the limit. |
| Citation/reference consistency | **PASS for internal consistency:** 28/28 keys match.  Full external bibliographic/DOI/preprint verification was not repeated. |
| Declarations and author confirmations | **OPEN:** see the author confirmation register; declarations-tool Word output was not created or verified. |
| Research data — Option C | **OPEN:** confirm public repository/dataset link and accessibility; no deposit or DOI is asserted. |
| Open access/subscription and APC | **OPEN author decision:** listed APC is USD 3240 excluding taxes; personalized amount/funding is unverified. |
| Portal metadata and upload | **NOT PERFORMED:** authorized corresponding author must complete them. |

## Remaining author actions

1. Complete every open item in `submission/author_confirmation_register.md`, including full postal addresses and item-specific factual declarations.
2. Obtain the declarations-tool Word document and confirm coauthor consent/signatures and exact-version approval.
3. Verify the public data/code link and any required repository/DOI details after the branch push.
4. Compile `submission/latex_source_flat.zip` with a full standard TeX Live installation and inspect the resulting PDF; review the optional MSC page flow.
5. Proofread spelling/grammar, review residual LaTeX warnings, and verify remaining bibliography DOI/preprint status.
6. Choose subscription/open access and confirm APC responsibility, then enter metadata and upload only through the authorized corresponding author.

Finite computations certify explicit examples only.  They do not establish universal statements, literature priority, records, optimality, or novelty.

## Git and PR record

The review began at commit `790ed2d2d2a96d66d786822d19abc696e95d9e03`.  Phase 13 commit/push identifiers and remote verification are recorded in PR #1 and the final response.  PR #1 must remain unmerged unless separately authorized.  No journal submission is claimed.

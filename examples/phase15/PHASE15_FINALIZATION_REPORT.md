# Phase 15 — Author Input Register & Submission Package Finalization Report

- **Date:** 2026-12-24 (UTC)
- **Target journal:** *Finite Fields and Their Applications*
- **Branch:** `arena/fbca6d70-skew-twist`
- **PR:** #1 — https://github.com/arunyadav0307-stack/Skew-Twist/pull/1
- **Starting commit:** `b6f9d01378d759244dee1f928581a4811679367c` (Phase 14, remote HEAD)
- **Final verdict:** **READY FOR AUTHOR CONFIRMATION**

## 1. Scope and decision

Phase 15 completed the author input register and submission-package finalization review.  It did not submit the paper, merge PR #1, alter theorem statements or proof bodies, or start a broad mathematical novelty audit.

The verdict means that the existing finite checks, source/citation inventory, known-good PDF copies, and flat ZIP structure passed the Phase 15 review and that the package is ready for the authors to confirm the unresolved facts and perform the remaining author-side upload checks.  It is **not** a claim that all author declarations are confirmed, that the Elsevier declarations-tool Word document exists, that a journal upload occurred, or that the flat archive has been successfully compiled with standard TeX Live.

The new fill-in deliverable is [`submission/AUTHOR_CONFIRMATION_FORM.md`](../../submission/AUTHOR_CONFIRMATION_FORM.md).  It covers all 14 Phase 14 outstanding items and uses **AUTHOR TO CONFIRM** for every unresolved author fact or decision.  The original register, [`submission/author_confirmation_register.md`](../../submission/author_confirmation_register.md), continues to use **AUTHOR INPUT REQUIRED** in the existing submission documents.

## 2. Repository recovery and preservation

The initial Phase 15 checkout was inconsistent with the remote:

- local HEAD was the grafted base `5997b155680d6f3e2751cee69094fa14dfea2c8e`;
- remote HEAD and PR #1 head were `b6f9d01378d759244dee1f928581a4811679367c`;
- the worktree contained one tracked file under the old local HEAD, 198 untracked files, and a modified `README.md` relative to that stale HEAD.

The repository was handled without deleting or overwriting preexisting content:

1. `git fetch origin arena/fbca6d70-skew-twist` restored the remote commit and remote-tracking ref.
2. A byte comparison found 199 existing files identical to the remote tree, nine missing files, no mismatches, and no extra unignored files.  All nine missing files were under `build/`, a directory excluded from workspace snapshots.
3. Only those nine missing remote-tracked build files were restored with `git archive ... build | tar -x`.  No existing file was overwritten.
4. The comparison was repeated: all **208/208** remote-tracked files matched the worktree byte-for-byte; missing files = none; mismatches = none; extra unignored files = none.
5. A mixed (non-hard) reset aligned HEAD and the index with the fetched remote commit.  No `--hard`, clean, force-push, branch switch, or file deletion was used.

The resulting checkout was clean at `b6f9d01378d759244dee1f928581a4811679367c` before Phase 15 edits.  Thus the stale local Git state was resolved; it is not the basis for a final repository hold.

## 3. Phase 15 updates

### Created

- `submission/AUTHOR_CONFIRMATION_FORM.md` — 14 numbered author-input sections, each with status, current draft/source note, exact required information, rationale, and fill-in fields.  It also records the supplied identifying details for review and the exact package hashes for version approval.
- `examples/phase15/PHASE15_FINALIZATION_REPORT.md` — this verification and finalization record.

### Reviewed and updated administratively

- `README.md` — current Phase 15 status, verification scope, and links to the new deliverables.
- `submission/author_confirmation_register.md` — retained all 14 original **AUTHOR INPUT REQUIRED** rows and linked the Phase 15 form/report.
- `submission/declarations.md` — changed the identifying-information heading to supplied information for author review and linked the form/report; unresolved declarations remain **AUTHOR INPUT REQUIRED**.
- `submission/cover_letter.md` — updated the Phase 15 heading and made the corresponding-author/contact confirmation marker explicit; the letter remains a draft and was not sent.
- `submission/abstract_keywords.md` and `submission/highlights.md` — updated version labels only; abstract, keywords, MSC entries, and highlight text were not changed.  Keyword/portal metadata is marked **AUTHOR INPUT REQUIRED**.
- `submission/submission_checklist.md` — updated the Phase 15 verdict, inventory, verification results, compile limitations, and links.
- `submission/FINAL_SUBMISSION_STATUS.md` — updated the current status and retained the artifact hashes, official requirements, compilation limitations, and remaining author actions.

`submission/title_page.tex` was reviewed but not changed.  Its existing **AUTHOR INPUT REQUIRED** comments for corresponding-author/contact details and full postal addresses remain appropriate.

## 4. Verification results

All commands below were run from the repository root unless a relocated assembler run is stated.  The finite checks are evidence about the documented computations, not new universal proofs.

| Check | Command / scope | Phase 15 result |
|---|---|---|
| Consolidated deterministic suite | `python3 -B verify_all.py` | Exit **0**; **36/36 checks PASS**. |
| Phase 5 Regime-A closure | `python3 -B examples/phase5/phase5_regimeA_closure_check.py` | Exit **0**; `PHASE5_REGIME_A_CLOSURE_CHECK=PASS`; targeted and exhaustive finite cases passed. |
| Phase 6 independent F9 check | `python3 -B examples/phase6/phase6_independent_f9_check.py` | Exit **0**; `PHASE6_INDEPENDENT_F9_CHECK=PASS`; 184 subspaces, 6 R-closed and 178 non-closed. |
| Phase 7 slot-symmetry checks | `python3 -B examples/phase7/phase7_slot_symmetry_check.py` | Exit **0**; `PHASE7_SLOT_SYMMETRY_CHECK=PASS`; exhaustive and targeted finite scopes passed, including the Regime-C counterexample check. |
| Phase 10 conversion quotient | `python3 -B examples/phase10/phase10_conversion_quotient_check.py` | Exit **0**; all **23 subspaces** of `F_4^1`, `F_4^2`, `F_9^1`, and `F_9^2` passed; finite evidence only. |
| Phase 5.2 independent verification | `python3 -B phase52/verify52.py` | Exit **0**.  The known non-QT `[QT] lambda ...: NONE` diagnostic remains and was not misreported as a checker failure. |
| Canonical assembler, repository | `python3 -B build/assemble.py` | Exit **0**; generated 1,673 lines; before/after SHA-256 unchanged; 48 unique labels; no undefined refs or citation-key mismatches. |
| Canonical assembler, relocated copy | Run the same script from a temporary relocated copy with `/tmp` as working directory | Exit **0**; output byte-identical to the repository `main_research_paper.tex`. |
| Citation/label inventory | Independent source scan | 48 labels/48 unique; 122 `ref`/`eqref` occurrences with no undefined targets; 28 `bibitem` entries and 28 cited keys; no missing or uncited keys. |
| Abstract and keywords | PDF text and submission document scan | PDF abstract = **215 whitespace-delimited words** (≤250); six keywords (within 1–7); three MSC entries retained. |
| Highlights | `submission/highlights.md` scan | Five bullets; character counts **52, 47, 49, 56, 63**; all ≤85. |
| PDF validity/content | `pypdf` strict read and extraction of every page | Both PDFs readable; **30 pages** each; every page has extractable text; both author emails present; no `??`, `YSGP`, obsolete tuples, `Phase 3`, or `Draft status` found. |
| PDF copy identity | Byte comparison and SHA-256 | `main_research_paper.pdf` and `submission/main_research_paper.pdf` are byte-identical. |
| ZIP integrity/layout | Python `zipfile` CRC and member checks | `testzip() = None`; exactly three flat members; no nested folders; archived TeX/class/style match their source files. |
| Git whitespace checks | `git diff --check` and `git diff --cached --check` before commit | **PASS**; only intended Phase 15 files were staged. |

### Exact artifact hashes

```text
main_research_paper.tex
f4a3db3ffe9954dc8b9e2293bf7c9bddf05b2d32d037d1b4f7ab8fee17c66722

main_research_paper.pdf and submission/main_research_paper.pdf
458722 bytes each; 30 pages each
SHA-256: 00bf6f7698e24b944531bf57db4ace43bf34840ccf32f14c0365c201a1bcd98a

submission/latex_source_flat.zip
SHA-256: 6a15b82c329573b89645b5b9ea7ffa3adaa50fb42a9485283c8df92e54ac5aca

submission/title_page.tex
SHA-256: d956a5062424f597dbd4569ec526e2ed9fa75ec5efbbcf4463ab431219bea564
```

The main TeX, both PDFs, the ZIP, and the title-page source are unchanged from the Phase 14 package.  The ZIP contains exactly:

```text
main_research_paper.tex
elsarticle.cls
elsarticle-num.bst
```

The archived TeX is byte-identical to `main_research_paper.tex`; `elsarticle.cls` and `elsarticle-num.bst` are byte-identical to their `source_paper/` counterparts.  No local font override or generated compile log is in the ZIP.

## 5. Compilation limitations and rejected output

**No standard TeX Live compilation success is claimed.**  The following tools were unavailable in the Phase 15 environment: `pdflatex`, `latex`, `xelatex`, `lualatex`, `tectonic`, `kpsewhich`, and `tlmgr`.  A full standard TeX Live installation is not available.  The tracked JS harness is present, but the ignored full TeX tree/worker needed for a valid clean compile is not present in the current workspace.

The Phase 14 clean-ZIP harness diagnostic remains relevant and is not a successful Phase 15 compilation:

- three harness passes returned exit **0**, but exit status alone was insufficient;
- the final log contained **64 `!` error lines**;
- the resulting **13-page, 247,710-byte PDF was invalid/incomplete and was rejected**;
- the logs contained `kpathsea: pipe(): Function not implemented` during font generation;
- the observed missing EC TFM metrics were `ecbx1200`, `ecit1200`, `ecti0600`, `ecti0700`, `ecti0800`, `ecti1000`, `ecti1200`, `ecrm0600`, `ecrm0700`, `ecrm0800`, `ecrm1000`, `ecrm1200`, `ecrm1728`, `ectt1000`, and `ectt1200` (`.tfm`).

The old JS tree also lacks `expl3.sty`, `xparse.sty`, `etoolbox.sty`, `endfloat.sty`, and `txfonts.sty`; the unmodified class references some only conditionally, and they were not the reported fatal errors.  No sandbox-specific font hack was added to the upload ZIP.

The known-good **30-page** PDF is preserved at both PDF paths.  It was rendered with the repository’s documented local AE/font workaround and is not represented as a clean standard-TeX-Live result.  The Phase 14 standalone title-page test was a temporary one-page layout check with the same workaround; it was not a standard TeX Live result and was not rerun as one in Phase 15.

**Remaining technical author action:** compile `submission/latex_source_flat.zip` with a complete standard TeX Live installation, inspect the resulting PDF and logs, and confirm that the output is valid and complete before upload.  Do not replace the preserved known-good PDF with the rejected 13-page diagnostic.

## 6. Remaining author inputs — all 14 Phase 14 items

The form provides the exact fill-in fields and rationale for each row.  Existing submission documents retain **AUTHOR INPUT REQUIRED**; the new form marks the corresponding unresolved facts **AUTHOR TO CONFIRM**.

| # | Open item | Exact author action required |
|---:|---|---|
| 1 | Corresponding author and current contact details | Confirm the authorized corresponding author, current email/other contact details, and the exact title-page/manuscript designation. |
| 2 | Full postal addresses | Supply complete postal addresses for both affiliations, including street/building, city, region where applicable, postal code, and country; confirm or correct the supplied mappings. |
| 3 | Coauthor approval and consent | Record both authors’ approval of the exact package and cover letter, date/method, and any separate consent/signature requirement or reference. |
| 4 | Submission/originality/responsible authorities | Confirm originality/permitted prior versions, no concurrent submission, exact-version approval, responsible-authority approval where applicable, and no republication without required consent. |
| 5 | Funding and sponsor role | Confirm the existing no-specific-grant statement or supply funders, grant/project details, funding period, sponsor role, and exact final wording. |
| 6 | Competing interests | Confirm the existing no-competing-interests wording or disclose all relevant relationships, including journal-editor/advisory-board relationships, with exact final wording. |
| 7 | Ethics | Confirm applicability; if applicable supply ethics body, approval/protocol/reference, date, and consent statement, or an explicit not-applicable reason. |
| 8 | CRediT and acknowledgements | Supply each author’s applicable CRediT roles and exact acknowledgement text, or explicitly confirm none. |
| 9 | Research data — Option C | Confirm the final public repository/dataset link, accessibility of verification files, any deposit/DOI or explanation, and the supplementary-material decision. |
| 10 | Generative-AI disclosure | Approve or revise the complete manuscript disclosure and confirm the human-review/editing and responsibility statement. |
| 11 | ORCID and addresses | For each author, provide ORCID and present/permanent addresses if applicable, or explicitly confirm not applicable/sufficiency of item 2. |
| 12 | Copyright permissions | Confirm whether any third-party material needs permission; supply item/source/rights-owner/license/reference and attachment if needed, or confirm none. |
| 13 | Declarations-tool Word document | Complete the official Elsevier declarations tool and upload its actual `.doc`/`.docx` output; record completion/upload details.  The Markdown draft is not a substitute. |
| 14 | Publication and APC choice | Choose subscription or open access, confirm APC amount/taxes/personalized quote and payer/funding arrangement, and approve portal metadata/upload responsibility. |

Additional author-side review actions are: complete spelling/grammar and residual LaTeX-warning review; perform remaining bibliography DOI/preprint checks; confirm final keyword and portal metadata; perform the standard-TeX-Live archive compile described above; and enter metadata/upload only through the authorized corresponding author.  No portal metadata or upload was performed in Phase 15.

## 7. Artifact status

| Artifact | Status |
|---|---|
| `main_research_paper.tex` | Present, unchanged, assembler-reproducible; 1,673 lines; 48 unique labels; 28 bibliography entries. |
| `main_research_paper.pdf` | Present, unchanged, known-good 30-page local render; strict read/text extraction passed. |
| `submission/main_research_paper.pdf` | Present, byte-identical to the root PDF; known-good 30-page local render. |
| `submission/latex_source_flat.zip` | Present, unchanged; three flat members and CRCs pass; standard compilation unverified. |
| `submission/title_page.tex` | Present, unchanged; supplied identifying details applied; postal/corresponding-author fields remain open. |
| `submission/cover_letter.md` | Draft, not sent; unresolved fields retain **AUTHOR INPUT REQUIRED**. |
| `submission/declarations.md` | Draft only; not the official declarations-tool Word document. |
| `submission/AUTHOR_CONFIRMATION_FORM.md` | New Phase 15 deliverable; 14 items require author completion. |
| `examples/phase15/PHASE15_FINALIZATION_REPORT.md` | New Phase 15 deliverable. |
| Elsevier declarations-tool `.doc`/`.docx` | **Not present / not completed**; author action required. |
| Journal submission and PR merge | **Not performed / not authorized**. |

## 8. Git, remote, and PR state

The Phase 15 changes are administrative commits on top of starting commit `b6f9d01378d759244dee1f928581a4811679367c`, on the existing branch `arena/fbca6d70-skew-twist`.  The initial implementation commit was `5a14d61d95650b2ab44689b0fd6a952644c87c4e`; this report-only follow-up records the final Git wording.  No other branch was created, switched to, or pushed.

The final post-push verification uses the following authoritative checks:

```text
git rev-parse HEAD
git ls-remote origin refs/heads/arena/fbca6d70-skew-twist
gh pr view 1 --json state,headRefOid,headRefName,url
git status --short --branch
```

The final post-push record is that local HEAD, remote HEAD, and PR #1 `headRefOid` are equal to the final Phase 15 commit; the worktree is clean; PR #1 is open and unmerged (`mergedAt = null`).  The exact final commit hash, push result, remote HEAD, and post-push worktree status are reported in the session completion message; the hash is not embedded in this report because embedding a commit's own hash would change that commit.  PR #1 was not merged and no journal submission was made.

## 9. Official guidance carried into the author form

- [Journal Guide for Authors](https://www.sciencedirect.com/journal/finite-fields-and-their-applications/publish/guide-for-authors): editable LaTeX source plus PDF; full postal affiliation/corresponding-author details; abstract ≤250 words; 1–7 keywords; optional 3–5 highlights with each ≤85 characters; declarations tool and resulting Word document; research-data Option C link/deposit or explanation.
- [Elsevier LaTeX instructions](https://www.elsevier.com/researcher/author/policies-and-guidelines/latex-instructions): build and inspect a PDF and bundle editable source, figures/tables, and non-TeX-Live dependencies in one flat archive without subfolders; exit status alone is insufficient because compilation errors can still produce PDFs.
- [Elsevier declarations tool](https://declarations.elsevier.com/): the corresponding author must complete the tool and upload its resulting Word document; no tool action was performed here.

These are requirements for the authors’ final review, not assertions that any author-side declaration, deposit, permission, APC choice, or upload has occurred.

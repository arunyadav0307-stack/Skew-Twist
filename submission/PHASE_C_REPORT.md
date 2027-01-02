# Phase C completion report

**Status:** requested Phase C source and report changes are complete; this is **not** a submission-readiness claim and no visual inspection is claimed.  The branch remains `arena/fbca6d70-skew-twist`; PR #1 must remain open and unmerged.  No CI workflow was edited.

## 1. Canonical inputs and manuscript identity

- Canonical body: `build/manuscript_body.tex`.
- Canonical assembler: `build/assemble.py`.
- Generated manuscript: `main_research_paper.tex` (1,850 lines).
- Current generated TeX SHA-256: `374f1cfa0493e38086c5adaa36f16df11451e46309954617870bb8a346d97606`.
- Baseline used for protected-block comparison: `d001985c702125590d320f305596cf3a07aa5a95`.
- The assembler was run twice after the final abstract/title edits; the two outputs were byte-identical.  The generated label/citation audit reported 54 unique labels, no undefined references, no missing citation keys, and no uncited bibliography items.

## 2. Example titles and legacy-candidate disposition

Only the two permitted optional example-title arguments were changed in the protected manuscript source:

| Example | Canonical source | Generated manuscript | Result |
|---|---|---|---|
| `ex:A` | `build/manuscript_body.tex:1158` | `main_research_paper.tex:1368` | Legacy candidate-A title → `An explicit example`; label and body retained. |
| `ex:B` | `build/manuscript_body.tex:1199` | `main_research_paper.tex:1409` | Legacy candidate-B title → `A pure-$v$ example`; label and body retained. |

The titles contain no new distance, novelty, record, or optimality assertion.  Active verification wording was changed from the legacy candidate labels to `ex:A`/`ex:B` and pure-`v` terminology in:

- `verify_all.py`;
- `verify_all_output.txt`;
- `examples/phase10/PHASE10_VERIFICATION.txt`.

The current active manuscript, README, Phase A table source, table captions, verification files, and abstract copy contain no uppercase legacy candidate-A/B strings.  No README or active table/caption edit was needed.

The complete baseline/current occurrence ledger is in `submission/CANDIDATE_OCCURRENCE_REPORT.md`.  It records **150 occurrence lines in 49 tracked files** at the pre-Phase-C commit and **136 occurrence lines in 44 files** now.  Five active files were cleared; 44 historical files retain the strings, including five files under `archive/`.  Historical drafts, phase-audit programs, generated phase-24 records, old reports, and archive outputs were deliberately not bulk-rewritten.  Their line-level dispositions are listed in that ledger; they are not represented as current manuscript terminology.

## 3. Abstract rewrite

### Before (baseline `d001985c702125590d320f305596cf3a07aa5a95`)

```tex
We study $\lambda$-quasi-twisted ($\lambda$-QT) codes as $\F$-linear
$T_{\lambda}$-invariant subspaces of $M=\F^{n}\times D^{n}$ over the mixed
alphabet $\FA=\F\times D$, $D=\F[v]/\langle v^{2}\rangle$.  Writing
$R=\FA$ and $S=\F[x]/\langle x^{n}-\lambda\rangle$, such codes are
$S$-submodules of $M\cong S^{3}$ but need not be $R$-submodules, free, or
separable.  The $\FA$-valued $\kappa$-Galois pairing expands into two
coordinate forms and a coupling form, and naive field-style dual transport
fails.  We describe the dual using the $R$-closure $RC$ and the hull by a
right radical and coupling-inclusive Gram matrix.  In Regime A, where
$x^{n}-\lambda$ is irreducible, three projection bits determine a coordinate
dual and a two-value hull dichotomy; the $R$-closed profile forms and the
criterion $RC=C$ are explicit.  Within this Regime-A setting, left- and
right-slot duals and hulls coincide; no general slot-symmetry or double-dual
assertion is made.  For $\kappa=0$, the standard entanglement-assisted
stabilizer construction applied to $\Phi(C)\oplus\Phi(C)$, using the trace of
the Euclidean symplectic form, gives entanglement-assisted quantum
error-correcting codes whose parameters are determined by the Euclidean Gram
matrix.  The classical form $\Omega$ is compared separately and is not the
Pauli commutation form.  Two explicit $\F_{9}$ examples yield
$[[6,4,2]]_{9}$ and $[[6,5,1;1]]_{9}$.  The Regime-A classification is the
principal structural contribution; no priority, record, or optimality claim
is made.
```

### After (current generated manuscript)

```tex
A $\lambda$-quasi-twisted ($\lambda$-QT) code is an $\F$-linear,
$T_{\lambda}$-invariant subspace of $M=\F^{n}\times D^{n}$ over the mixed
alphabet $\FA=\F\times D$, where $D=\F[v]/\langle v^{2}\rangle$.  Write
$R=\FA$ and $S=\F[x]/\langle x^{n}-\lambda\rangle$.  These codes are
$S$-submodules of $M\cong S^{3}$, but need not be $R$-submodules, free, or
separable.  The $\FA$-valued $\kappa$-Galois pairing has two coordinate forms
and a coupling form, and naive field-style dual transport fails.  The dual is
described using the $R$-closure $RC$, and the hull by a right radical and a
coupling-inclusive Gram matrix.

Regime A means that $x^{n}-\lambda$ is irreducible.  In Regime A, three
projection bits determine a coordinate dual and a two-value hull dichotomy;
the $R$-closed profile forms and the criterion $RC=C$ are explicit.  Within
this setting, left- and right-slot duals and hulls coincide; no general
slot-symmetry or double-dual assertion is made.

For $\kappa=0$, the standard entanglement-assisted stabilizer construction
applied to $\Phi(C)\oplus\Phi(C)$, using the trace of the Euclidean symplectic
form, gives entanglement-assisted quantum error-correcting codes whose
parameters are determined by the Euclidean Gram matrix.  The classical form
$\Omega$ is compared separately and is not the Pauli commutation form.  Two
explicit $\F_{9}$ examples yield $[[6,4,2]]_{9}$ and $[[6,5,1;1]]_{9}$.  The
main result is the Regime-A classification of the dual and hull, which is the
principal structural contribution; no priority, record, or optimality claim is
made.
```

### Count and claim-preservation audit

The same counting convention was applied to both versions:

| Version | Raw TeX whitespace tokens | Normalized whitespace tokens |
|---|---:|---:|
| Before | 196 | 222 |
| After | 209 | 237 |

For the normalized count, TeX control words are replaced by spaces and `$` and braces are removed before whitespace tokenization.  The current abstract is below 250 under both source audits.  These are **not** rendered-PDF word counts; no local PDF text count is claimed.  The current abstract copy in `submission/abstract_keywords.md` matches the generated abstract exactly.

Claim-by-claim review found the following preserved content; the only organizational addition is the explicitly requested one-sentence statement of the main result:

- lambda-quasi-twisted/lambda-QT definition, the mixed alphabet, and `D`;
- definitions of `R` and `S`, the `S`-submodule/`M ≅ S³` statement, and the qualifications concerning `R`-submodules, freeness, and separability;
- the `A`-valued κ-Galois pairing, two coordinate forms, coupling form, and failure of naive field-style dual transport;
- the dual description using `RC`, the right radical, and the coupling-inclusive Gram matrix;
- Regime A irreducibility, three projection bits, coordinate dual, two-value hull dichotomy, `R`-closed profile forms, and `RC=C`;
- coincidence of left/right duals and hulls in the scoped setting, with no general slot-symmetry or double-dual assertion;
- the κ=0 entanglement-assisted stabilizer construction on `Φ(C) ⊕ Φ(C)`, the trace of the Euclidean symplectic form, and Euclidean-Gram parameter determination;
- the separate classical `Ω` form and its distinction from the Pauli commutation form;
- both explicit `F₉` examples and both tuples `[[6,4,2]]_9` and `[[6,5,1;1]]_9`;
- the Regime-A classification as the principal structural contribution, with no priority, record, or optimality claim.

## 4. Requested reports and declaration handling

| File | Content |
|---|---|
| `submission/LABEL_REPORT.md` | Lists all 17 defined-but-never-referenced labels with generated line numbers; records that `ex:A` and `ex:B` are referenced and are not orphans.  No labels were removed. |
| `submission/NOTATION_REPORT.md` | Report-only, line-numbered review of κ/σ, `F`/`F_q`, `R`/`S`, `d_A`/`d_Gray`/`d_Q`, and rank `Γ`/`Γ̃`, covering the abstract, introduction, theorems, examples, tables, and conclusion. |
| `submission/ai_declaration_proposal.md` | Marked `PROPOSAL - AUTHORS MUST CONFIRM`; quotes the current declaration, identifies statements needing confirmation, and gives a history-only proposed revision. |
| `submission/CANDIDATE_OCCURRENCE_REPORT.md` | Complete legacy-label occurrence/disposition ledger supporting item 1. |
| `build/protected_block_check.py` | Standalone read-only byte audit for the protected environments, with title normalization limited to `ex:A` and `ex:B`. |

The manuscript Declarations section and the manuscript’s generative-AI declaration were **not altered**.  Both blocks are byte-identical to the pre-Phase-C generated manuscript.  No author approval, responsibility statement, portal submission, or publication was invented.  The generated TeX contains no `AUTHOR INPUT REQUIRED` marker.

## 5. Changed files and reasons

| File | Reason |
|---|---|
| `build/assemble.py` | Rewrote only the abstract source; retained declaration wording and all other assembly logic. |
| `build/manuscript_body.tex` | Changed only the two permitted optional example titles. |
| `main_research_paper.tex` | Regenerated from the canonical fragment and assembler. |
| `verify_all.py` | Updated active legacy-candidate terminology to the neutral example labels and pure-`v` wording. |
| `verify_all_output.txt` | Updated the active root verification snapshot to match the revised verification wording (apart from its pre-existing provenance header). |
| `examples/phase10/PHASE10_VERIFICATION.txt` | Updated the Phase 10 snapshot wording; this snapshot is not regenerated by `reproduce_all.py`. |
| `submission/abstract_keywords.md` | Updated the Phase C heading, copied the generated abstract exactly, and documented both source-count conventions. |
| `build/protected_block_check.py` | Added the requested repeatable protected-block byte check. |
| `submission/CANDIDATE_OCCURRENCE_REPORT.md` | Added the complete occurrence classification and retained-history ledger. |
| `submission/LABEL_REPORT.md` | Added the requested unused-label report. |
| `submission/NOTATION_REPORT.md` | Added the requested report-only notation audit. |
| `submission/ai_declaration_proposal.md` | Added the requested unapproved AI-declaration proposal. |
| `submission/PHASE_C_REPORT.md` | Added this final Phase C report. |

No other tracked file was intentionally changed.  CI workflows, keywords, MSC entries, manuscript Declarations, historical PDFs, and the stale historical flat ZIP were left untouched.

## 6. Verification results

### Reproducibility and source audits

- `python3 -B build/assemble.py`: **PASS** twice; byte-identical output.
- `python3 -B build/protected_block_check.py d001985c702125590d320f305596cf3a07aa5a95`: **PASS** — theorem 4/4, proposition 8/8, lemma 6/6, proof 21/21, remark 6/6, example 2/2; title normalization only for `ex:A` and `ex:B`.
- Additional whole-environment audit including definitions and corollaries: **PASS** — definition 4/4 and corollary 1/1.
- Label/reference audit: **PASS** — 54 unique labels, 54 occurrences, 123 references to 37 targets, no duplicates, no undefined targets.  The 17 unreferenced labels are reported, not removed.
- Declaration byte comparison against pre-Phase-C `main_research_paper.tex`: **PASS** for both declaration blocks.
- Generated TeX author-input marker scan: **PASS** (absent).
- `git diff --check`: **PASS**.

### `python3 -B reproduce_all.py`

The entry point ran all seven scripts and returned **7/7 PASS, 0 FAIL**:

| Script | Result | Detail |
|---|---|---|
| `verify_all.py` | PASS | 36/36 checks; 0 failures |
| Phase A verifier | PASS | 35/35 rows; 0 failures |
| Phase A table generator | PASS | 25 printed cases; 35 verification rows |
| Manuscript assembler | PASS | 54 unique labels; references/citations clean |
| Tables 1–6 CSV check | PASS | 6/6 tables; 25 rows; 75 row instances; 525 cells; 216 coefficients; 0 failures |
| Phase 5.2 regression | PASS | Completion markers and independent assertions completed |
| Phase 10 quotient regression | PASS | 23/23 subspaces; 0 failures |

The final entry-point run is repeated after this report is written; the required final result is the one reported in the delivery message.  Generated Phase A section and CSV hashes remained at their prior values (`f72d739b24b8633269fefe5877415bd0d1c0f42320b6da3179a74b474fb9239e` and `566d2388ffc61d1ad758274003acaa217a7669c40d3b0199d525a1f2f99057cc`).

## 7. Exact-commit artifact identity

The authoritative final commit hash, release link, exact-commit PDF page count, and PDF SHA-256 are supplied in the final delivery message and the CI release metadata.  They are intentionally not embedded as a self-referential commit hash in this report.  The local sandbox lacks `pdflatex`, `pdfinfo`, and `pdftotext`; therefore no local native PDF build or local rendered-PDF abstract count is claimed.  Exact-commit CI evidence and a human visual review remain separate from the source checks above.

## 8. Explicitly unverified or retained items

- **Visual inspection:** NOT PERFORMED.  No table spacing, math alignment, glyph rendering, page-break, or layout review is claimed.
- **Current rendered PDF:** no local exact-commit PDF, page count, PDF hash, or PDF-text abstract count was produced in the sandbox.  Historical 30-page PDFs and their old 215-word statements are not current Phase C evidence.
- **Historical count/status documents:** `README.md`, `submission/submission_checklist.md`, `submission/FINAL_SUBMISSION_STATUS.md`, and older phase/final submission documents retain historical Phase 15/215-word or other stale status wording.  They were not rewritten as current Phase C evidence; the current abstract and source-count audit are in `submission/abstract_keywords.md` and this report.
- **Author confirmation:** declaration review, keyword/portal metadata, and author approvals remain unconfirmed.  The AI declaration file is a proposal only.
- **Historical legacy labels:** retained in the 44 historical files listed in `submission/CANDIDATE_OCCURRENCE_REPORT.md`; this is an explicit disposition, not a claim that every repository string was erased.
- **Submission status:** no “ready for submission” or “visually inspected” claim is made.  PR #1 is to remain open and unmerged, and no CI workflow was modified.

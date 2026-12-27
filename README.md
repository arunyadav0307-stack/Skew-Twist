# Skew-Twist — Research Archive and Paper Package

**Paper:** *Galois duality and hull structure for λ-quasi-twisted codes over a mixed alphabet, with an application to entanglement-assisted quantum codes.*

This repository contains the complete research record, the manuscript (LaTeX source + compiled PDF), the bibliography, the build script, and all verification programs and audit documents for the project on κ-Galois hulls of λ-quasi-twisted (λ-QT) codes over the mixed alphabet 𝔄 = 𝔽 × D, D = 𝔽[v]/⟨v²⟩, with applications to entanglement-assisted quantum error-correcting codes (EAQECCs).

## Current status (Phase A-Fix)

- **Branch/PR:** `arena/fbca6d70-skew-twist`; PR #1 remains open and unmerged. No portal or declarations-tool action and no journal submission were performed. This is not a submission-readiness or visual-inspection claim.
- **Canonical source:** `build/manuscript_body.tex` is the canonical repaired body. `build/assemble.py` inserts the generated `examples/phaseA/phaseA_section.tex` and writes `main_research_paper.tex`; never hand-edit the generated manuscript.
- **Current generated inventory:** 1,829 lines, 54 unique labels, and 28 bibliography entries. The local three-pass AE/font harness produced 34 pages with zero TeX errors and zero overfull annotations. The final CI-built PDF identity is recorded in the final release metadata; historical repository PDFs are not substitutes.
- **Printed cases:** 25 cases are printed (16 main rows plus M07–M15). All 35 verification rows, including audit-only A01–A10, remain in `examples/phaseA/phaseA_recomputed.csv` and `phaseA_verification.txt`; the ten audit rows are not printed as supplementary manuscript cases.
- **Declaration markers:** commit `aa0a590` added five marker-bearing lines in the former assembler `decls`/`ai_decl` blocks (baseline assembler lines 124, 127, 130, 135, and 141; six occurrences), propagated to baseline generated lines 1705, 1708, 1711, 1716, and 1721. The final assembler omits that unconfirmed draft; generated TeX and extracted PDF text contain no `AUTHOR INPUT REQUIRED` text. Unconfirmed items remain marked in `submission/declarations.md` and the author-input registers; no declaration or approval was invented.
- The Phase 21/22 author/readiness records are retained below for provenance, not as current approval.

## Historical status (retained for provenance; superseded by Phase A-Fix)

- **Branch:** `arena/fbca6d70-skew-twist`; the Phase 16 review is recorded in `examples/phase16/PHASE16_FINAL_AUTHOR_REVIEW.md`, with the item-by-item register in `examples/phase16/PHASE16_AUTHOR_REVIEW_STATUS.md`. The package verdict is **HOLD — TECHNICAL ISSUE** because clean standard-TeX-Live compilation remains unresolved. No journal submission has been made and PR #1 remains open and unmerged.
- **Phase 16 author/declaration review (historical):** all 14 author-input items remain **AUTHOR INPUT REQUIRED**. The Phase 15 form retains **AUTHOR TO CONFIRM** markers and fill-in fields; the existing declaration draft and register retain **AUTHOR INPUT REQUIRED**. The official declarations-tool Word document remains pending. Full postal addresses and corresponding-author confirmation remain open. The **1,673-line/48-label** inventory quoted here is historical; the current generated inventory is given above.
- **Phase 10 (audited mathematics):** the Euclidean EAQECC conversion uses the ordinary Euclidean Gram matrix and the trace-symplectic generalized-Pauli convention, with `c=rank(Γ_E)=k_E−dim h`, `K=N−2k_E+c`, and `N−K−c=2 dim h` ancillas. The verified examples are `[[6,4,2]]₉` and `[[6,5,1;1]]₉`; no record, optimality, novelty, general double-dual, or general slot-symmetry claim is made.
- **Phase 5.2 (complete):** independent verification of the general hull-dimension theorem — classification **PROOF INDEPENDENTLY CONFIRMED**. See `PHASE_5_2_INDEPENDENT_PROOF_CONFIRMATION.md`.
- **Main theorem (Theorem 3.5, `thm:dim`):** for every 𝔽-linear code C ⊆ M of 𝔽-dimension k, every κ, in Regimes A, B and C alike,
  dim_𝔽 h_κ(C) = k − rank_𝔽(Γ̃),  Γ̃ = (Γ₁ᵀ | Γ₂ᵀ | Γ₃ᵀ),
  with generator form Φ(h_κ(C)) = { Σₐ tₐ bₐ : t ∈ 𝔽^{1×k}, t^σ·Γ̃ = 0 } (right-slot hull). When σ² = id this reads k − rank_𝔽(Γ). Independently re-derived from the definitions and verified against the manuscript in Phase 5.2.
- **Verification:** `python3 -B verify_all.py` reports **36/36 PASS**; the Phase 5/6/7 targeted checkers, the Phase 10 quotient check, and `phase52/verify52.py` also pass. Finite checks are evidence, not proofs of universal statements. Phase 16 reproduction and package checks are recorded in the Phase 16 final author review; the unresolved standard compilation keeps the submission gate on technical hold.
- **PDF:** `main_research_paper.pdf` and the separately tested `submission/main_research_paper.pdf` are byte-identical, strict-readable **30-page** known-good renders using the documented local AE/font workaround. The abstract is **215 PDF-text words**. The Phase 14 clean extraction test of the flat source ZIP produced an invalid 13-page PDF with 64 error lines and was rejected; full standard TeX Live compilation remains unverified because the sandbox lacks 15 EC font metrics and has no native TeX Live installation. The known-good 30-page PDF is preserved, and no sandbox font hack was added to the upload ZIP.
- **Historical submission documents:** the Phase 6–6.2 checklists and approval records are retained for provenance only; they are not current approval for the current manuscript. Nothing has been submitted to a journal as part of this audit.

## Contents

### Manuscript and bibliography
- `build/manuscript_body.tex` — **canonical repaired body**; source-fragment edits belong here.
- `main_research_paper.tex` — generated manuscript (1,829 lines, 54 unique labels, 28 bibliography entries; references resolve). **Do not hand-edit**: regenerate it with `build/assemble.py`.
- `examples/phaseA/phaseA_section.tex` — generated Phase A table fragment inserted by the assembler.
- `main_research_paper.pdf` and `submission/main_research_paper.pdf` — preserved historical 30-page reference PDFs, **not** the final Phase A-Fix PDF.
- `build/bib.tex` — the 28 `\bibitem` entries of the manuscript bibliography.
- `VERIFIED_REFERENCES.bib` — verified reference database (BibTeX).
- `build/intro.tex`, `build/conclusion.tex` — source fragments used by the build.

### Build system
- `build/assemble.py` — canonical assembler. It reads `build/manuscript_body.tex`, inserts `examples/phaseA/phaseA_section.tex`, preserves the journal class geometry, and prints label/ref/cite inventories. Run `python3 -B build/assemble.py` from any working directory; do not hand-edit `main_research_paper.tex`.
- Regeneration order: `python3 -B examples/phaseA/phaseA_verify.py`, then `python3 -B examples/phaseA/phaseA_make_tables.py`, then `python3 -B build/assemble.py`. Repeating the generator/assembler sequence produced byte-identical TeX, table fragment, CSV, and verification log (SHA-256 checked).
- The journal class width is unchanged; the assembler uses 3 em emergency stretch. The first display uses a local `multline` break, and the second theorem has a local font group outside its protected body. No theorem/proposition/lemma/proof/remark/example body was reworded.
- For a standard clean build, use the flat-source ZIP and `submission/build_manuscript.sh` with TeX Live/Poppler on CI. The local JavaScript harness requires the full public `manuels/texlive.js` tree outside Git and the documented AE/font workaround in a temporary class copy; the two tracked harness files alone are not a complete TeX installation.
- `PACKAGE_MANIFEST.txt` records the canonical build, true inventories, printed/verified case counts, and the single final package asset. The final ZIP's exact run tag, download URL, and hashes are reported by the packaging workflow.

### Verification programs (all self-contained, Python 3, no dependencies)
- `verify_all.py` — consolidated deterministic suite, **36/36 PASS**; exact finite checks are not universal proofs.  The current Phase 10 output is in `examples/phase10/PHASE10_VERIFICATION.txt`.
- `phase51/f27.py`, `phase51/n2.py`, `phase51/ex2.py` — Phase 5.1 audit scripts (𝔽₂₇ arithmetic; n = 2 toolkit; reproduction of the λ-QT slot-asymmetry example).
- `phase52/verify52.py` — Phase 5.2 **fresh independent implementation**: 𝔽₂₇ built from scratch with brute-force inverses; rank by two independent methods (Leibniz minors and span enumeration); the counterexample hull computed by direct membership tests with the 𝔄-valued pairing of Definition 2.1; plus 58 random λ-QT codes checked against Theorem 3.5's exact index conventions. Run: `python3 -B phase52/verify52.py`.
- `examples/phase10/phase10_conversion_quotient_check.py` — standalone finite-field/linear-algebra check of the Euclidean conversion quotient on all 23 subspaces of `F_4^1`, `F_4^2`, `F_9^1`, and `F_9^2`; exact finite evidence, not a universal proof.
- Earlier verification programs and their outputs: `ct1_verification.py`, `ct2_prerequisite_check.py`, `ct2_hull_identity_adjudicator.py`, `CT2_INDEPENDENT_VERIFICATION.py`, `CT3_INDEPENDENT_VERIFICATION.py`, `CT3_PHASE2C_REAUDIT.py`, `phase1b_hostile_checks.py`, `PHASE_2D_TARGETED_CHECK.py`, `PHASE_2E_ADJUDICATION.py`, `pilot_audit.py`, `pilot_verification.py` (outputs alongside).

### Key audit documents (most recent first)
- `examples/phase10/PHASE10_AUDIT_REPORT.md` — scoped Euclidean EAQECC/trace/encoder audit, corrections, final hashes, and reproducibility results.
- `examples/phase9/PHASE9_MANUSCRIPT_STRENGTHENING.md` — scoped Regime-A contribution and manuscript-strengthening decisions.
- `PHASE_5_2_INDEPENDENT_PROOF_CONFIRMATION.md` — Phase 5.2 deliverable: full independent derivation of Theorem 3.5 from the definitions; verification of the semilinear coefficient step (t^σ; the exact linear map s ↦ s·Γ̃ : 𝔽^{1×k} → 𝔽^{1×3k}); hand + fresh-code confirmation of the 𝔽₂₇ counterexample (rank Γ = 2 ≠ 1 = rank Γ̃, dim h = 1 = k − rank Γ̃, dim L = 0 = k − rank Γ, h ≠ L); manuscript comparison; classification PROOF INDEPENDENTLY CONFIRMED.
- `PHASE_5_1_SCOPE_CLOSURE.md` — Phase 5.1: proof of Theorem 3.5 written out; the verified 𝔽₂₇ counterexample to the old Γ-form (σ² ≠ id); correction list E14a–E19; theorem status table.
- `PHASE_5_SUPERVISOR_REVIEW.md` — Phase 5 defect record (C1–C12, all applied).
- `AUTHOR_CONFIRMATION_ITEMS.md`, `SUBMISSION_READINESS_CHECKLIST.md` — historical administrative records retained for provenance, not current Phase 10 approval.
- `REFERENCE_AUDIT_PHASE4.md`, `PHASE_4_SUPERVISOR_REPORT.md`, `PHASE_4_COMPILATION_LOG.txt` — Phase 4 reference and compilation records.
- `MAIN_THEOREMS_DRAFT.md`, `CT2_FULL_PROOFS.md`, `manuscript_core_sections_2-4.tex` — historical proof drafts (dated Phase 5.1 notes appended).
- Earlier phase records: `PHASE_0*`–`PHASE_3_*`, `CT1_*`, `CT2_*`, `CT3_*`, `LITERATURE_AUDIT.md`, `NOVELTY_GATE.md`, `CONTRIBUTION_AND_NOVELTY_STATEMENT.md`, `RESEARCH_GAP_ANALYSIS.md`, and planning documents — complete provenance of the project.

### Original base paper
- `source_paper/` — the source paper this work extends: `main.tex`, `references.bib`, `main.pdf`, `elsarticle.cls`, `elsarticle-num.bst`, `code/` (its verification scripts), figures and tables.

### Historical submission documents (Phase 6–6.2; not current approval)
- `FINAL_SUBMISSION_CHECKLIST.md` — final checklist and classification (READY AFTER MINOR ADMINISTRATIVE ACTION).
- `FINAL_SUBMISSION_FILE_LIST.md` — exact list of files to upload.
- `COVER_LETTER_DRAFT.md` — cover letter draft (awaits author approval before sending).
- `FINAL_AUTHOR_TITLE_PAGE.md` — final title page with corresponding-author footnote.
- `AUTHOR_INFORMATION_AND_DECLARATIONS.md` — author data and declaration status.
- `AI_POLICY_COMPLIANCE_STATUS.md` — generative-AI declaration applied in the manuscript before the reference list (RESOLVED: APPLIED).
- `JOURNAL_REQUIREMENTS_CHECKLIST.md`, `COMPETING_INTERESTS_DECLARATION.md`, `CREDIT_AUTHOR_CONTRIBUTIONS.md` (placeholder roles for author input), `SUBMISSION_READINESS_REPORT.md`, `AUTHOR_CONFIRMATION_ITEMS.md`, `highlights.txt` (5 bullets, each ≤85 characters).

### Complete package and author-input records
- `PACKAGE_MANIFEST.txt` — current canonical-build metadata and the single final release asset, `skew_twist_paper_package.zip`.
- The final `current-paper-package` release contains exactly one asset, `skew_twist_paper_package.zip`; its run-specific tag and direct download URL are reported by the workflow. The ZIP contains the PDF compiled from the exact fix commit, not either historical reference PDF.
- `submission/latex_source_flat.zip` — historical flat editable LaTeX source archive; it is not regenerated by this fix.
- `submission/AUTHOR_CONFIRMATION_FORM.md` — Phase 15 fill-in form covering all 14 outstanding items with **AUTHOR TO CONFIRM** markers.
- `submission/author_confirmation_register.md` — the original Phase 14 register; every open item remains marked **AUTHOR INPUT REQUIRED**.
- `examples/phase15/PHASE15_FINALIZATION_REPORT.md`, `examples/phase16/PHASE16_AUTHOR_REVIEW_STATUS.md`, and `examples/phase16/PHASE16_FINAL_AUTHOR_REVIEW.md` — historical review records, not current approval.
- `submission/declarations.md` — formal declaration draft retaining **AUTHOR INPUT REQUIRED**; the official declarations-tool Word document remains an author action.
- `submission/title_page.tex` — revised standalone one-page title-page source; full postal addresses and corresponding-author confirmation remain open.
- `Skew-Twist-final-package.zip` — historical archive retained for provenance; it is not a current submission package.

### Toolchain
- `toolchain/texlivejs/harness.js`, `toolchain/texlivejs/t1cmr.fd` — the tracked compile harness and font override.  The full TeX tree is restored locally from the public `manuels/texlive.js` source and is gitignored; it is not part of the paper package archive.

## Quick start

```
python3 -B verify_all.py     # deterministic finite checks; expect 36/36 PASS
python3 -B phase52/verify52.py  # independent F₂₇ audit; exit 0 (known non-QT NONE diagnostic)
python3 -B examples/phase10/phase10_conversion_quotient_check.py  # 23-subspace conversion check
python3 -B examples/phaseA/phaseA_verify.py  # 35 rows; expect ROWS_PASS=35, ROWS_FAIL=0
python3 -B examples/phaseA/phaseA_make_tables.py  # 16 main + 9 printed supplementary rows
python3 -B build/assemble.py    # regenerate main_research_paper.tex and check inventories
```

Repository: `github.com/arunyadav0307-stack/Skew-Twist`, branch `arena/fbca6d70-skew-twist`.

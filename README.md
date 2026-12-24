# Skew-Twist — Research Archive and Paper Package

**Paper:** *Galois duality and hull structure for λ-quasi-twisted codes over a mixed alphabet, with an application to entanglement-assisted quantum codes.*

This repository contains the complete research record, the manuscript (LaTeX source + compiled PDF), the bibliography, the build script, and all verification programs and audit documents for the project on κ-Galois hulls of λ-quasi-twisted (λ-QT) codes over the mixed alphabet 𝔄 = 𝔽 × D, D = 𝔽[v]/⟨v²⟩, with applications to entanglement-assisted quantum error-correcting codes (EAQECCs).

## Current status (2026-12-24)

- **Branch:** `arena/acd50401-skew-twist`; final approved manuscript commit **`3b83f5c`** (Phase 6.2); the complete package archive `Skew-Twist-final-package.zip` is committed on top of it on this branch. Working tree clean.
- **Phase 6.2 (latest, complete):** final author approvals applied — corresponding author Arun Kumar Yadav designated and printed on the title page (asterisk marker + footnote); generative-AI declaration inserted as a new section immediately before the reference list (official Elsevier template, accurate non-minimized disclosure, authors' responsibility statement). All submission documents finalized and consistency-checked; classification **READY AFTER MINOR ADMINISTRATIVE ACTION** (see `FINAL_SUBMISSION_CHECKLIST.md`). **Not yet submitted to any journal.**
- **Phase 5.2 (complete):** independent verification of the general hull-dimension theorem — classification **PROOF INDEPENDENTLY CONFIRMED**. See `PHASE_5_2_INDEPENDENT_PROOF_CONFIRMATION.md`.
- **Main theorem (Theorem 3.5, `thm:dim`):** for every 𝔽-linear code C ⊆ M of 𝔽-dimension k, every κ, in Regimes A, B and C alike,
  dim_𝔽 h_κ(C) = k − rank_𝔽(Γ̃),  Γ̃ = (Γ₁ᵀ | Γ₂ᵀ | Γ₃ᵀ),
  with generator form Φ(h_κ(C)) = { Σₐ tₐ bₐ : t ∈ 𝔽^{1×k}, t^σ·Γ̃ = 0 } (right-slot hull). When σ² = id this reads k − rank_𝔽(Γ). Independently re-derived from the definitions and verified against the manuscript in Phase 5.2.
- **Certified EAQECC constructions:** [[6,5,2;1]]₉ (boundary case, BDH bound saturated) and [[6,4,1]]₉ over 𝔽₉.
- **PDF:** `main_research_paper.pdf` — **27 pages** (26→27 justified by the added AI-declaration section), compiles with 0 LaTeX errors (local texlivejs toolchain; see below).
- **Submission documents:** `FINAL_SUBMISSION_CHECKLIST.md` (final checklist, classification READY AFTER MINOR ADMINISTRATIVE ACTION), `FINAL_SUBMISSION_FILE_LIST.md`, `COVER_LETTER_DRAFT.md`, `FINAL_AUTHOR_TITLE_PAGE.md`, `AUTHOR_INFORMATION_AND_DECLARATIONS.md`, `AI_POLICY_COMPLIANCE_STATUS.md`, `JOURNAL_REQUIREMENTS_CHECKLIST.md`, `COMPETING_INTERESTS_DECLARATION.md`, `CREDIT_AUTHOR_CONTRIBUTIONS.md`, `SUBMISSION_READINESS_REPORT.md`, `AUTHOR_CONFIRMATION_ITEMS.md`, `highlights.txt`. Nothing has been submitted to any journal.

## Contents

### Manuscript and bibliography
- `main_research_paper.tex` — the manuscript (1,511 lines, 47 labels, all references resolve). **Do not hand-edit**: it is regenerated wholesale by `build/assemble.py`.
- `main_research_paper.pdf` — compiled paper (27 pp, 0 errors).
- `build/bib.tex` — the 26 `\bibitem` entries of the manuscript bibliography.
- `VERIFIED_REFERENCES.bib` — verified reference database (BibTeX).
- `build/intro.tex`, `build/conclusion.tex` — source fragments used by the build.

### Build system
- `build/assemble.py` — single source of the assembled manuscript (preamble + edits E1–E25: Phase 5 corrections E1–E13, Phase 5.1 repairs E14a–E19, Phase 6.1 author/abstract/declaration edits E20–E23, Phase 6.2 corresponding-author and AI-declaration edits E24–E25). Run `python3 build/assemble.py` from the repo root to regenerate `main_research_paper.tex`; it asserts each replacement occurs exactly once and prints the label/ref/cite inventory.
- Compile recipe (no TeX Live installed in the sandbox; uses the bundled JS toolchain): copy `main_research_paper.tex` and `source_paper/elsarticle.cls` into `build/compile/` (insert `\RequirePackage{ae}` before `\RequirePackage[T1]{fontenc}` in the local cls copy), copy `source_paper/elsarticle-num.bst` and `toolchain/texlivejs/t1cmr.fd`, then run `node toolchain/texlivejs/harness.js build/compile main_research_paper.tex` three times. `build/compile/` is gitignored.

### Verification programs (all self-contained, Python 3, no dependencies)
- `verify_all.py` + `verify_all_output.txt` — main verification suite (κ = 0), 30/30 PASS.
- `phase51/f27.py`, `phase51/n2.py`, `phase51/ex2.py` — Phase 5.1 audit scripts (𝔽₂₇ arithmetic; n = 2 toolkit; reproduction of the λ-QT slot-asymmetry example).
- `phase52/verify52.py` — Phase 5.2 **fresh independent implementation**: 𝔽₂₇ built from scratch with brute-force inverses; rank by two independent methods (Leibniz minors and span enumeration); the counterexample hull computed by direct membership tests with the 𝔄-valued pairing of Definition 2.1; plus 58 random λ-QT codes checked against Theorem 3.5's exact index conventions. Run: `python3 phase52/verify52.py`.
- Earlier verification programs and their outputs: `ct1_verification.py`, `ct2_prerequisite_check.py`, `ct2_hull_identity_adjudicator.py`, `CT2_INDEPENDENT_VERIFICATION.py`, `CT3_INDEPENDENT_VERIFICATION.py`, `CT3_PHASE2C_REAUDIT.py`, `phase1b_hostile_checks.py`, `PHASE_2D_TARGETED_CHECK.py`, `PHASE_2E_ADJUDICATION.py`, `pilot_audit.py`, `pilot_verification.py` (outputs alongside).

### Key audit documents (most recent first)
- `PHASE_5_2_INDEPENDENT_PROOF_CONFIRMATION.md` — Phase 5.2 deliverable: full independent derivation of Theorem 3.5 from the definitions; verification of the semilinear coefficient step (t^σ; the exact linear map s ↦ s·Γ̃ : 𝔽^{1×k} → 𝔽^{1×3k}); hand + fresh-code confirmation of the 𝔽₂₇ counterexample (rank Γ = 2 ≠ 1 = rank Γ̃, dim h = 1 = k − rank Γ̃, dim L = 0 = k − rank Γ, h ≠ L); manuscript comparison; classification PROOF INDEPENDENTLY CONFIRMED.
- `PHASE_5_1_SCOPE_CLOSURE.md` — Phase 5.1: proof of Theorem 3.5 written out; the verified 𝔽₂₇ counterexample to the old Γ-form (σ² ≠ id); correction list E14a–E19; theorem status table.
- `PHASE_5_SUPERVISOR_REVIEW.md` — Phase 5 defect record (C1–C12, all applied).
- `AUTHOR_CONFIRMATION_ITEMS.md` (17 items awaiting author answers), `SUBMISSION_READINESS_CHECKLIST.md`.
- `REFERENCE_AUDIT_PHASE4.md`, `PHASE_4_SUPERVISOR_REPORT.md`, `PHASE_4_COMPILATION_LOG.txt` — Phase 4 reference and compilation records.
- `MAIN_THEOREMS_DRAFT.md`, `CT2_FULL_PROOFS.md`, `manuscript_core_sections_2-4.tex` — historical proof drafts (dated Phase 5.1 notes appended).
- Earlier phase records: `PHASE_0*`–`PHASE_3_*`, `CT1_*`, `CT2_*`, `CT3_*`, `LITERATURE_AUDIT.md`, `NOVELTY_GATE.md`, `CONTRIBUTION_AND_NOVELTY_STATEMENT.md`, `RESEARCH_GAP_ANALYSIS.md`, and planning documents — complete provenance of the project.

### Original base paper
- `source_paper/` — the source paper this work extends: `main.tex`, `references.bib`, `main.pdf`, `elsarticle.cls`, `elsarticle-num.bst`, `code/` (its verification scripts), figures and tables.

### Submission documents (Phase 6–6.2, final)
- `FINAL_SUBMISSION_CHECKLIST.md` — final checklist and classification (READY AFTER MINOR ADMINISTRATIVE ACTION).
- `FINAL_SUBMISSION_FILE_LIST.md` — exact list of files to upload.
- `COVER_LETTER_DRAFT.md` — cover letter draft (awaits author approval before sending).
- `FINAL_AUTHOR_TITLE_PAGE.md` — final title page with corresponding-author footnote.
- `AUTHOR_INFORMATION_AND_DECLARATIONS.md` — author data and declaration status.
- `AI_POLICY_COMPLIANCE_STATUS.md` — generative-AI declaration applied in the manuscript before the reference list (RESOLVED: APPLIED).
- `JOURNAL_REQUIREMENTS_CHECKLIST.md`, `COMPETING_INTERESTS_DECLARATION.md`, `CREDIT_AUTHOR_CONTRIBUTIONS.md` (placeholder roles for author input), `SUBMISSION_READINESS_REPORT.md`, `AUTHOR_CONFIRMATION_ITEMS.md`, `highlights.txt` (5 bullets, each ≤85 characters).

### Complete package
- `Skew-Twist-final-package.zip` — archive of every tracked file of the project at the final state (this README included; the archive itself is not contained within itself). Committed on this branch for direct download.

### Toolchain
- `toolchain/texlivejs/harness.js`, `toolchain/texlivejs/t1cmr.fd` — the compile harness used to build the PDF in the sandbox (the full TeX tree lives in the repository but is not part of the paper package zip).

## Quick start

```
python3 verify_all.py        # κ = 0 verification suite, expect 30/30 PASS
python3 phase52/verify52.py  # fresh independent check of the F₂₇ counterexample and Theorem 3.5 conventions
python3 build/assemble.py    # regenerate main_research_paper.tex from the single source
```

Repository: `github.com/arunyadav0307-stack/Skew-Twist`, branch `arena/acd50401-skew-twist`.

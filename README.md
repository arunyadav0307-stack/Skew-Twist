# Skew-Twist — Research Archive and Paper Package

**Paper:** *Galois duality and hull structure for λ-quasi-twisted codes over a mixed alphabet, with an application to entanglement-assisted quantum codes.*

This repository contains the complete research record, the manuscript (LaTeX source + compiled PDF), the bibliography, the build script, and all verification programs and audit documents for the project on κ-Galois hulls of λ-quasi-twisted (λ-QT) codes over the mixed alphabet 𝔄 = 𝔽 × D, D = 𝔽[v]/⟨v²⟩, with applications to entanglement-assisted quantum error-correcting codes (EAQECCs).

## Current status (Phase D package hygiene and notation coverage)

- **Branch/PR:** `arena/fbca6d70-skew-twist`; PR #1 remains open and unmerged. No portal or declarations-tool action and no journal submission were performed. This is not a submission-readiness or visual-inspection claim.
- **Canonical source:** `build/manuscript_body.tex` is the canonical repaired body. `build/assemble.py` inserts the generated `examples/phaseA/phaseA_section.tex` and writes `main_research_paper.tex`; never hand-edit the generated manuscript.
- **Current generated inventory:** **1,850 lines**, **54 unique labels**, and **28 bibliography entries**. Generated TeX SHA-256: `429a71c66d3db6ba9b79e08d8d62326680414e713cfb82404ff0175c1751e77a`. The exact final commit, release link, page count, and PDF SHA-256 are reported by the final exact-commit packaging run; historical repository PDFs are not substitutes.
- **Reproduction entry point:** `python3 -B reproduce_all.py` uses only the Python standard library and runs **seven Python scripts plus the flat-source ZIP TeX freshness guard (8 steps total)**. It prints per-step PASS/FAIL results and exits nonzero on any failure. A representative measured run on Python 3.11.2 took **14.219 seconds** total.
- **Current check counts:** `verify_all.py` **36/36**; Phase A verifier **35/35 rows**; table generator **25 printed cases**; Tables 1–6 checker **6/6 tables**, **25 distinct cases**, **75 row instances**, **525 data cells**, and **216 generator coefficients**; Phase 5.2 **PASS** (script-level); Phase 10 quotient check **23/23 subspaces**; flat-source archived TeX byte identity **PASS**.
- **Printed cases:** 25 cases are printed (16 main rows plus M07–M15). All 35 verification rows, including audit-only A01–A10, remain in `examples/phaseA/phaseA_recomputed.csv` and `phaseA_verification.txt`; the ten audit rows are not printed as supplementary manuscript cases.
- **Clean bundle:** run `bash submission/make_clean_bundle.sh`. It creates the uncommitted `submission/clean_bundle.zip` with **22 members**, SHA-256 `b22bcbe10517f1bed22c0eb7cbcaa1ac44b9b4dfba6aaf8e3d3168eb51557603`; see `submission/CLEAN_BUNDLE.md` for the complete contents and fresh-extraction result.
- **Declaration status:** the generated manuscript retains the Declarations section, and the Data/code file list names `reproduce_all.py`. Generated TeX contains no `AUTHOR INPUT REQUIRED` marker. The current PDF-text result is supplied by the exact-commit hosted build, not by a historical PDF. Unconfirmed items remain marked in `submission/declarations.md` and the author-input registers; no declaration or approval was invented.
- **Historical outputs:** superseded early-phase logs are in `archive/`; `archive/README.md` lists every moved file still referenced by current scripts and explains that historical scripts will not run unchanged.
- The Phase 21/22 author/readiness records are retained below for provenance, not as current approval.

## Historical status (retained for provenance; not current Phase D evidence)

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
- `main_research_paper.tex` — generated manuscript (**1,850 lines**, 54 unique labels, 28 bibliography entries; references resolve). **Do not hand-edit**: regenerate it with `build/assemble.py`.
- `examples/phaseA/phaseA_section.tex` — generated Phase A table fragment inserted by the assembler.
- `main_research_paper.pdf` and `submission/main_research_paper.pdf` — preserved historical 30-page reference PDFs, **not** the current Phase D release PDF.
- `build/bib.tex` — the 28 `\bibitem` entries of the manuscript bibliography.
- `VERIFIED_REFERENCES.bib` — verified reference database (BibTeX).
- `build/intro.tex`, `build/conclusion.tex` — source fragments used by the build.

### Build system
- `build/assemble.py` — canonical assembler. It reads `build/manuscript_body.tex`, inserts `examples/phaseA/phaseA_section.tex`, preserves the journal class geometry, and prints label/ref/cite inventories. Run `python3 -B build/assemble.py` from any working directory; do not hand-edit `main_research_paper.tex`.
- Regeneration/reproduction order: `python3 -B reproduce_all.py` runs `verify_all.py`, Phase A verification, table generation, manuscript assembly, the Tables 1–6 CSV check, Phase 5.2, Phase 10, and the flat-source ZIP TeX byte-identity guard in that order. The manual manuscript sequence is `phaseA_verify.py` → `phaseA_make_tables.py` → `build/assemble.py` → `phaseA_table_check.py`. Repeating the generator/assembler sequence produced byte-identical TeX, table fragment, CSV, and verification log (SHA-256 checked).
- The journal class width is unchanged; the assembler uses 3 em emergency stretch. The first display uses a local `multline` break, and the second theorem has a local font group outside its protected body. No theorem/proposition/lemma/proof/remark body was reworded. The two prior optional example-title edits and the single authorized ex:B phrase edit are the only protected-environment exceptions.
- For a standard clean build, use the flat-source ZIP and `submission/build_manuscript.sh` with TeX Live/Poppler on CI. The local JavaScript harness requires the full public `manuels/texlive.js` tree outside Git and the documented AE/font workaround in a temporary class copy; the two tracked harness files alone are not a complete TeX installation.
- `PACKAGE_MANIFEST.txt` records the canonical build, true inventories, printed/verified case counts, and the single final package asset. The final ZIP's exact run tag, download URL, and hashes are reported by the packaging workflow.

### Verification programs (all self-contained, Python 3, no dependencies)
- `reproduce_all.py` — single documented entry point for the current reproduction sequence; prints Python version, per-script durations, PASS/FAIL counts, and total runtime.
- `examples/phaseA/phaseA_table_check.py` — standard-library checker for all six generated tables; compares every data cell and generator coefficient with `phaseA_recomputed.csv`.
- `verify_all.py` — consolidated deterministic suite, **36/36 PASS**; exact finite checks are not universal proofs.  The current Phase 10 output is in `examples/phase10/PHASE10_VERIFICATION.txt`; the current root snapshot is `verify_all_output.txt`.
- `phase51/f27.py`, `phase51/n2.py`, `phase51/ex2.py` — Phase 5.1 audit scripts (𝔽₂₇ arithmetic; n = 2 toolkit; reproduction of the λ-QT slot-asymmetry example).
- `phase52/verify52.py` — Phase 5.2 **fresh independent implementation**: 𝔽₂₇ built from scratch with brute-force inverses; rank by two independent methods (Leibniz minors and span enumeration); the counterexample hull computed by direct membership tests with the 𝔄-valued pairing of Definition 2.1; plus 58 random λ-QT codes checked against Theorem 3.5's exact index conventions. Run: `python3 -B phase52/verify52.py`.
- `examples/phase10/phase10_conversion_quotient_check.py` — standalone finite-field/linear-algebra check of the Euclidean conversion quotient on all 23 subspaces of `F_4^1`, `F_4^2`, `F_9^1`, and `F_9^2`; exact finite evidence, not a universal proof.
- Earlier verification programs and their historical outputs: `ct1_verification.py`, `ct2_prerequisite_check.py`, `ct2_hull_identity_adjudicator.py`, `CT2_INDEPENDENT_VERIFICATION.py`, `CT3_INDEPENDENT_VERIFICATION.py`, `CT3_PHASE2C_REAUDIT.py`, `phase1b_hostile_checks.py`, `PHASE_2D_TARGETED_CHECK.py`, `PHASE_2E_ADJUDICATION.py`, `pilot_audit.py`, `pilot_verification.py`. Superseded output logs are in `archive/`; see `archive/README.md`.

### Key audit documents (most recent first)
- `examples/phase10/PHASE10_AUDIT_REPORT.md` — scoped Euclidean EAQECC/trace/encoder audit, corrections, final hashes, and reproducibility results.
- `examples/phase9/PHASE9_MANUSCRIPT_STRENGTHENING.md` — scoped Regime-A contribution and manuscript-strengthening decisions.
- `PHASE_5_2_INDEPENDENT_PROOF_CONFIRMATION.md` — Phase 5.2 deliverable: full independent derivation of Theorem 3.5 from the definitions; verification of the semilinear coefficient step (t^σ; the exact linear map s ↦ s·Γ̃ : 𝔽^{1×k} → 𝔽^{1×3k}); hand + fresh-code confirmation of the 𝔽₂₇ counterexample (rank Γ = 2 ≠ 1 = rank Γ̃, dim h = 1 = k − rank Γ̃, dim L = 0 = k − rank Γ, h ≠ L); manuscript comparison; classification PROOF INDEPENDENTLY CONFIRMED.
- `PHASE_5_1_SCOPE_CLOSURE.md` — Phase 5.1: proof of Theorem 3.5 written out; the verified 𝔽₂₇ counterexample to the old Γ-form (σ² ≠ id); correction list E14a–E19; theorem status table.
- `PHASE_5_SUPERVISOR_REVIEW.md` — Phase 5 defect record (C1–C12, all applied).
- `AUTHOR_CONFIRMATION_ITEMS.md`, `SUBMISSION_READINESS_CHECKLIST.md` — historical administrative records retained for provenance, not current Phase 10 approval.
- `REFERENCE_AUDIT_PHASE4.md`, `PHASE_4_SUPERVISOR_REPORT.md`, and `archive/PHASE_4_COMPILATION_LOG.txt` — Phase 4 reference and historical compilation records.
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
- The final Phase D `current-paper-package` release is created from the final commit and contains exactly one asset, `skew_twist_paper_package.zip`; its run-specific tag and direct download URL are reported by the workflow. The ZIP contains the PDF compiled from that exact commit, not either historical reference PDF.
- `submission/latex_source_flat.zip` — current flat editable LaTeX source archive, regenerated from the current manuscript and the `source_paper/` class/BST; its three members are `main_research_paper.tex`, `elsarticle.cls`, and `elsarticle-num.bst`.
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
python3 -B reproduce_all.py  # 7 scripts + flat-ZIP guard; expect SCRIPTS_PASS=8, SCRIPTS_FAIL=0
bash submission/make_clean_bundle.sh  # create the uncommitted 22-member clean bundle
```

For individual checks, the entry point runs:

```
python3 -B verify_all.py     # 36/36 checks
python3 -B examples/phaseA/phaseA_verify.py  # 35/35 rows
python3 -B examples/phaseA/phaseA_make_tables.py  # 25 printed cases
python3 -B build/assemble.py    # regenerate manuscript and check inventories
python3 -B examples/phaseA/phaseA_table_check.py  # 6/6 tables against CSV
python3 -B phase52/verify52.py  # independent F₂₇ audit; exit 0
python3 -B examples/phase10/phase10_conversion_quotient_check.py  # 23/23 subspaces
```

Repository: `github.com/arunyadav0307-stack/Skew-Twist`, branch `arena/fbca6d70-skew-twist`.

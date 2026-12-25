# Phase 0 — Repository Audit (`REPOSITORY_AUDIT.md`)

**Audit date:** 2026-12-24 (UTC)  
**Repository:** `https://github.com/arunyadav0307-stack/Skew-Twist.git`  
**Workspace root:** `/home/user/Skew-Twist`  
**Active working branch:** `arena/fbca6d70-skew-twist`  
**Audit scope:** Phase 0 baseline inspection only. Zero existing project files, manuscript sources, compiled PDFs, scripts, or audit documents were modified, created, or deleted.

---

## 1. Branch, Commit, and GitHub Repository State

### 1.1 Initial Remote Discovery & Baseline Synchronization
Before Phase 0, the repository `arunyadav0307-stack/Skew-Twist` was inspected via `git` and `gh`:

- **Default branch (`main`):** commit `5997b155680d6f3e2751cee69094fa14dfea2c8e` (2026-12-22 07:08:59 +0000, *"Initial commit"*). Contains only a single 13-byte file: `README.md` (`# Skew-Twist\n`). Neither the manuscript nor any verification scripts are on `main`.
- **Prior active branch (`origin/arena/acd50401-skew-twist`):** commit `61155517100bd8954fdc9b5fb8f38d3d5dcee6c0` (2026-12-24 16:43:31 +0000, *"Replace paper package zip with complete final package built from the approved Phase 6.2 state..."*). Contains the complete 138-file Skew-Twist project (21 commits above `5997b155680d6f3e2751cee69094fa14dfea2c8e`).
- **Current working branch (`arena/fbca6d70-skew-twist`):** branched from `5997b155680d6f3e2751cee69094fa14dfea2c8e`. To perform the requested Phase 0 audit of the full Skew-Twist repository without switching branches or altering any existing project files, `origin/arena/acd50401-skew-twist` (`61155517100bd8954fdc9b5fb8f38d3d5dcee6c0`) was merged with `--no-ff` into `arena/fbca6d70-skew-twist`.
  - Post-sync state prior to adding `examples/phase0/`: `HEAD` tree matches `61155517100bd8954fdc9b5fb8f38d3d5dcee6c0` with **zero file modifications** (`git diff 61155517100bd8954fdc9b5fb8f38d3d5dcee6c0 --stat` is empty).
  - Note: the root `README.md` (13 B on `main`) was superseded by the full 74-line (9,038 B) `README.md` from `61155517100bd8954fdc9b5fb8f38d3d5dcee6c0`.

### 1.2 Complete Commit Provenance on `61155517100bd8954fdc9b5fb8f38d3d5dcee6c0` (21 Commits)

| # | Commit Hash (short) | Date (UTC) | Phase / Summary |
|---|---|---|---|
| 1 | `5997b155` | 2026-12-22 07:08 | Initial commit (`main`: `README.md` only) |
| 2 | `5cc9c483` | 2026-12-23 18:28 | Phase 0/0B: literature audit, gap analysis, novelty gate, feasibility, computational plan, pilot verification |
| 3 | `5731a132` | 2026-12-23 18:28 | Phase 1A/1B: frozen definitions, hull-intertwinement lemma (Lemma E), CT1 exact theorem & proofs, independent verification, hostile checks |
| 4 | `9338a19d` | 2026-12-23 18:28 | Phase 2A/2B: CT2 criteria, CT1 amendments & repair register, CT3 EAQECC feasibility & Candidate A/B |
| 5 | `696e46c9` | 2026-12-23 18:28 | Phase 2C: independent parameter re-audit & Candidate A certification `[[6,5,2;1]]_9` |
| 6 | `04f42208` | 2026-12-23 18:28 | Phase 2D: supervisor-guided finalization, source paper, S6 correction, roadmap, theorem statements |
| 7 | `fde3f1cc` | 2026-12-23 18:28 | Phase 2D: record git commit details |
| 8 | `796968b9` | 2026-12-23 23:52 | Phase 2E: consolidated theorem package, general Regime-A dichotomy proved, S7/S8/W5 corrections |
| 9 | `1618918f` | 2026-12-24 00:13 | Phase 3: manuscript core Sections 2–4 (`manuscript_core_sections_2-4.tex`), consolidated `verify_all.py` (30/30), S9/S10/S11 |
| 10 | `8295b996` | 2026-12-24 06:42 | Phase 4: complete `main_research_paper.tex` (25 pp), reference audit (26 entries), compilation log |
| 11 | `6acef9de` | 2026-12-24 06:43 | Phase 4: update git result in supervisor report |
| 12 | `eb2ce693` | 2026-12-24 07:27 | Phase 5 corrections: $\kappa$-Galois hull slot defect repaired (Thm 3.3, 3.5, Prop 3.12(a), Prop 4.1 proof), author placeholders, $\F_9$ convention |
| 13 | `1bb681e0` | 2026-12-24 07:29 | Phase 5: focused supervisor review, author confirmation items, submission readiness checklist |
| 14 | `0578b603` | 2026-12-24 08:27 | Phase 5.1: close Theorem 3.5(a) gap ($\widetilde\Gamma$ proved in full for all $\F$-linear $C$, all $\kappa$; $\F_{27}$ counterexample; scope frozen) |
| 15 | `32b52df8` | 2026-12-24 09:16 | Phase 5.2: independent verification of general hull-dimension theorem (`phase52/verify52.py`, PROOF INDEPENDENTLY CONFIRMED) |
| 16 | `fd80a5ae` | 2026-12-24 09:24 | README: project overview, manifest, build/verification instructions |
| 17 | `41b0a766` | 2026-12-24 09:35 | Add earlier paper package zip |
| 18 | `9f79ae34` | 2026-12-24 09:46 | Phase 6: journal submission readiness for *Finite Fields and Their Applications* |
| 19 | `741191fb` | 2026-12-24 16:31 | Phase 6.1: apply author decisions (Yadav & Gupta, 240-word abstract, Declarations), package zip refresh |
| 20 | `3b83f5cd` | 2026-12-24 16:36 | Phase 6.2: corresponding author (A. K. Yadav) & mandatory generative-AI declaration applied, 27-page PDF, submission package closed |
| 21 | `567cdc62` | 2026-12-24 16:43 | README refreshed to Phase 6.2 (`3b83f5c`) |
| 22 | `61155517` | 2026-12-24 16:43 | Final complete archive `Skew-Twist-final-package.zip` (138 tracked files total, 1,597,123 bytes, sha256 `a71a8d2e...`) |

---

## 2. Complete Directory Structure & File Inventory (138 Tracked Project Files)

### 2.1 Root Manuscript, Bibliography, and Build System
- **`main_research_paper.tex`** (1,511 lines, 81,211 B) — **Primary manuscript source** (Phase 6.2 approved state). Title: *"Galois duality and hull structure for $\lambda$-quasi-twisted codes over a mixed alphabet, with an application to entanglement-assisted quantum codes"*. Authors: Arun Kumar Yadav (K.R. Mangalam University, corresponding author) and Vipin Gupta (Gurugram University). Target journal: `\journal{Finite Fields and Their Applications}`.
- **`main_research_paper.pdf`** (430,877 B, 27 pages) — Compiled PDF of `main_research_paper.tex` (produced by `pdfTeX-1.40.11`, PDF 1.5, `CreationDate: Thu Dec 24 16:36:12 2026 UTC`, `Author: Arun Kumar Yadav and Vipin Gupta`, `Title: Galois duality and hull structure for lambda-quasi-twisted codes over a mixed alphabet, with an application to entanglement-assisted quantum codes`).
- **`manuscript_core_sections_2-4.tex`** (1,178 lines, 62,226 B) — Historical Phase 3 core-body draft of Sections 2–4 (used as base input to `build/assemble.py`); carries additive Phase 5/5.1 comment notes at the tail, but its mathematical text still reflects the pre-Phase-5 slot-defect formulation.
- **`VERIFIED_REFERENCES.bib`** (8,687 B) — Verified BibTeX reference database (26 entries).
- **`build/`** (7 files):
  - `build/assemble.py` (23,030 B) — Single generator script that reads `manuscript_core_sections_2-4.tex`, `build/intro.tex`, `build/conclusion.tex`, `build/bib.tex`, applies 25 surgical edits (E1–E25), and overwrites `main_research_paper.tex`. Hardcodes `root = '/home/user/Skew-Twist'` (line 3).
  - `build/intro.tex` (13,299 B) — Section 1 (Introduction).
  - `build/conclusion.tex` (5,439 B) — Section 5 (Concluding remarks and scope).
  - `build/bib.tex` (6,158 B) — 26 `\bibitem` entries of the manuscript bibliography.
  - `build/abstract_trim_draft.txt` (2,410 B) — Approved 240-word abstract text applied in Phase 6.1.
  - `build/final2_pass1.log`, `build/final2_pass2.log`, `build/final2_pass3.log` — Phase 4 texlivejs compilation logs (note: stale 25-page / 429,433-byte run from Phase 4, not updated after Phase 6.2 27-page build).
  - `build/verify_all_phase4_run.txt` — Duplicate of root `verify_all_output.txt`.

### 2.2 Separate Source-Paper Subdirectory (`source_paper/`, 19 files)
Contains an earlier, distinct manuscript (`YSGP` — Yadav, Soni, Gupta, Pruthi) on which `main_research_paper.tex` builds conceptually:
- `source_paper/main.tex` (1,937 lines, 117,726 B) — *"Joint Code-Dimension and k-Galois-Hull Enumerators for Simple-Root Constacyclic Codes over Square-Free Affine Algebras"* (`\journal{Finite Fields and Their Applications}`).
- `source_paper/main.pdf` (633,234 B, `pdfTeX-1.40.26`) — Compiled PDF of the YSGP manuscript.
- `source_paper/references.bib` (10,476 B), `source_paper/elsarticle.cls` (70,547 B), `source_paper/elsarticle-num.bst` (28,900 B), `source_paper/fig_galois_hull.png` (280,062 B).
- `source_paper/code/verify_all.py` (24,752 B) — Verification script for YSGP (writes CSV/JSON files to `source_paper/tables/`).
- `source_paper/code/generate_fig3.py` (1,964 B) — Figure 3 generator for YSGP.
- `source_paper/tables/` (9 files: `benchmark_q2_n21_joint_enumerator.csv`, `benchmark_q3_n16_joint_enumerator.csv`, `example5_1_F4x4_n5_joint_enumerator.csv`, `example5_3_F4xF16_n5_joint_enumerator.csv`, `example5_4_F32_n31_conditional_moments.csv`, `example5_4_F32_n31_joint_enumerator.csv`, `summary_results.json`, `table2_F8_n7_joint_enumerator.csv`, `table3_all_families_summary.csv`).

### 2.3 Submission & Administrative Documents (13 files)
- `FINAL_SUBMISSION_FILE_LIST.md`, `FINAL_SUBMISSION_CHECKLIST.md`, `SUBMISSION_READINESS_REPORT.md`, `SUBMISSION_READINESS_CHECKLIST.md`, `AUTHOR_INFORMATION_AND_DECLARATIONS.md`, `FINAL_AUTHOR_TITLE_PAGE.md`, `AUTHOR_CONFIRMATION_ITEMS.md`, `AI_POLICY_COMPLIANCE_STATUS.md`, `JOURNAL_REQUIREMENTS_CHECKLIST.md`, `COVER_LETTER_DRAFT.md`, `COMPETING_INTERESTS_DECLARATION.md`, `CREDIT_AUTHOR_CONTRIBUTIONS.md`, `highlights.txt`.

### 2.4 Mathematical Proofs, Adjudication, Novelty & Phase Audit Documents (37+ files)
- **Phase 0–0B planning & literature:** `COMPUTATIONAL_RESEARCH_PLAN.md`, `FEASIBILITY_ASSESSMENT.md`, `GAP_ANALYSIS.md`, `LITERATURE_AUDIT.md`, `NOVELTY_GATE.md`, `PHASE_0B_INDEPENDENT_LITERATURE_AUDIT.md`, `PHASE_0B_LITERATURE_AUDIT_UPDATE.md`, `PHASE_0B_PLAN_AUDIT.md`, `RESEARCH_GAP_ANALYSIS.md`, `THEOREM_COMPARISON.md`.
- **Phase 1A–1B (CT1):** `PHASE_1A_DEFINITIONS_LOCK.md`, `PHASE_1B_CODE_REVIEW.md`, `PHASE_1B_DIMENSION_FORMULA_AUDIT.md`, `PHASE_1B_FORMAL_THEOREMS.md`, `HULL_INTERTWINEMENT_LEMMA.md`, `CT1_EXACT_THEOREM.md`, `CT1_FULL_PROOF.md`, `CT1_INDEPENDENT_VERIFICATION.md`, `CT1_COUNTEREXAMPLES_AND_LIMITATIONS.md`, `CT1_PRIOR_WORK_COMPARISON.md`, `CT1_REPAIR_REGISTER.md`, `CT1_AMENDED_THEOREMS.md`, `CT1_AMENDMENT_PROOF.md`.
- **Phase 2A–2E (CT2 & CT3):** `CT2_COUPLING_ANALYSIS.md`, `CT2_FULL_PROOFS.md`, `CT2_COUNTEREXAMPLES_AND_LIMITATIONS.md`, `CT2_INDEPENDENT_VERIFICATION.md`, `CT3_EAQECC_FEASIBILITY.md`, `CT3_PRIOR_WORK_COMPARISON.md`, `CT3_CANDIDATE_CONSTRUCTIONS.md`, `CT3_FULL_PROOFS.md`, `CT3_INDEPENDENT_VERIFICATION.md`, `CT3_PARAMETER_CONVENTION_LOCK.md`, `CT3_QUANTUM_DIMENSION_DERIVATION.md`, `CT3_SINGLETON_CHECK.md`, `CT3_CANDIDATE_A_REAUDIT.md`, `CT3_CANDIDATE_B_REAUDIT.md`, `CT3_RESEARCH_ROADMAP.md`, `CT3_STORY_AND_THEOREMS.md`, `PHASE_2D_SUPERVISOR_REPORT.md`, `PHASE_2E_CONSOLIDATED_THEOREMS.md`, `PHASE_2E_REGIMEA_CONFIRMATION.md`, `PHASE_2E_SUPERVISOR_REPORT.md`, `MAIN_THEOREMS_DRAFT.md`.
- **Phase 3–5.2 (manuscript & proof audits):** `PHASE_3_SUPERVISOR_REPORT.md`, `CONTRIBUTION_AND_NOVELTY_STATEMENT.md`, `REFERENCE_AUDIT_PHASE4.md`, `PHASE_4_SUPERVISOR_REPORT.md`, `PHASE_4_COMPILATION_LOG.txt`, `PHASE_5_SUPERVISOR_REVIEW.md`, `PHASE_5_1_SCOPE_CLOSURE.md`, `PHASE_5_2_INDEPENDENT_PROOF_CONFIRMATION.md`.
- **Other:** `README.md`, `.gitignore`, `toolchain/texlivejs/harness.js`, `toolchain/texlivejs/t1cmr.fd`.

### 2.5 Verification Scripts & Recorded Computational Outputs (26 files)
All located in repo root (except `phase51/` and `phase52/` and `source_paper/code/`):
1. `verify_all.py` + `verify_all_output.txt` (and duplicate `build/verify_all_phase4_run.txt`)
2. `ct1_verification.py` + `CT1_VERIFICATION_OUTPUT.txt` + `CT1_VERIFICATION_OUTPUT_REPRO.txt`
3. `phase1b_hostile_checks.py` + `PHASE_1B_HOSTILE_CHECKS_OUTPUT.txt`
4. `ct2_prerequisite_check.py` + `CT2_PREREQUISITE_CHECK_OUTPUT.txt`
5. `ct2_hull_identity_adjudicator.py` + `CT2_HULL_IDENTITY_ADJUDICATOR.txt`
6. `CT2_INDEPENDENT_VERIFICATION.py` + `CT2_INDEPENDENT_VERIFICATION_OUTPUT.txt`
7. `CT3_INDEPENDENT_VERIFICATION.py` + `CT3_INDEPENDENT_VERIFICATION_OUTPUT.txt`
8. `CT3_PHASE2C_REAUDIT.py` + `CT3_PHASE2C_REAUDIT_OUTPUT.txt`
9. `PHASE_2D_TARGETED_CHECK.py` + `PHASE_2D_TARGETED_CHECK_OUTPUT.txt`
10. `PHASE_2E_ADJUDICATION.py` + `PHASE_2E_ADJUDICATION_OUTPUT.txt`, `PHASE_2E_ADJUDICATION_DEF_OUTPUT.txt`, `PHASE_2E_REGIMEA_CONFIRMATION_OUTPUT.txt`, `PHASE_2E_NU_EQ_LAMBDA_OUTPUT.txt`
11. `pilot_verification.py` + `pilot_results.txt`
12. `pilot_audit.py` + `pilot_audit_results.txt`
13. `phase51/f27.py`, `phase51/n2.py`, `phase51/ex2.py`
14. `phase52/verify52.py`
15. `source_paper/code/verify_all.py` (outputs to `source_paper/tables/`) and `source_paper/code/generate_fig3.py`

### 2.6 Archive Package (`Skew-Twist-final-package.zip`)
- **Size:** 1,597,123 bytes; **SHA-256:** `a71a8d2e4336a0e896f8268aa79f3d15cb7892aaa5673a64865c4ac69d7dd6ed`.
- **Exact comparison against repository tracked files:** Inspected via Python zipfile verification. The ZIP archive contains **137 files**, and **every single file is byte-for-byte identical** to the corresponding tracked file in commit `61155517100bd8954fdc9b5fb8f38d3d5dcee6c0` (the 138th tracked file is `Skew-Twist-final-package.zip` itself).
- **Does the ZIP contain ANY files absent from the repository?** **NO.** Zero extra files exist in `Skew-Twist-final-package.zip`.

---

## 3. External Connected Storage & Related Repositories Checked

- **GitHub account (`arunyadav0307-stack`):** Checked all repositories and branches accessible to `gh`. No other repository or branch in the account contains Article 102955 or extra Skew-Twist manuscript/example files beyond `origin/arena/acd50401-skew-twist`.
- **Connected Google Drive (`google_drive`):** Checked `list_drives` (0 shared drives), `list_files`, `search_files`, and inspected the two accessible ZIP archives (`CD 3 Copy.zip` and `CD 2 Copy.zip`). Neither contains Skew-Twist manuscript files nor Article 102955 (both are Feb 2025 thesis bundles). Temporary download directory removed cleanly.
- **Repository-wide search for Article 102955 / Chatterjee:** `grep -rn "102955\|Chatterjee"` across the entire repository returns **0 matches**. The paper *"Quasi-twisted codes and their Galois duals over finite chain rings"* (*Finite Fields and Their Applications* 120 (2027), Article 102955) is **not present anywhere in the supplied repository, ZIP, GitHub, or Google Drive** (detailed in `REFERENCE_ARTICLE_TABLE_STYLE.md`).

---

## 4. Computational Environment and Available Software

Directly inspected inside `/home/user/Skew-Twist`:

| Tool / Package | Installed Version / Status |
|---|---|
| Python | **Python 3.11.2** (`/usr/bin/python3`), **standard library only** |
| Python math libraries (`numpy`, `scipy`, `sympy`, `galois`, `matplotlib`) | **NOT installed** (absent from Python environment) |
| Node.js | **v22.22.3** (`/usr/bin/node`) |
| LaTeX / TeX Live (`pdflatex`, `xelatex`, `latexmk`, `bibtex`, `kpsewhich`) | **NOT installed** on PATH; bundled JS toolchain `toolchain/texlivejs/harness.js` exists, **but `pdftex-worker.js` is NOT present in `toolchain/texlivejs/`** (only `harness.js` and `t1cmr.fd` are tracked, so PDF recompilation is NOT currently possible in this checkout without restoring the TeX engine) |
| Computer Algebra Systems (`sage`, `gap`, `magma`, `pari`/`gp`, `singular`, `maxima`, `octave`, `R`) | **NOT installed** |
| PDF utilities (`pdftotext`, `pdfinfo`, `pdftoppm`) | **NOT installed** |

**Implication for Phase 1+:** All exact finite-field arithmetic, linear algebra over $\mathbb{F}_q$, Gram-rank verification, and exact distance searches must be implemented in pure Python 3.11 (standard library), which is entirely feasible and fast for small/moderate $q$ and $n$ (as demonstrated by `verify_all.py`, `phase52/verify52.py`, and `source_paper/code/verify_all.py`). PDF recompilation of `main_research_paper.tex` will require either installing a TeX engine or restoring `pdftex-worker.js`.

---

## 5. Missing, Duplicate, Incomplete, and Inconsistent Files

### 5.1 Missing Files
1. **Reference article full text:** Full PDF/text of Chatterjee, Islam, Prakash, *"Quasi-twisted codes and their Galois duals over finite chain rings"*, *Finite Fields and Their Applications* 120 (2027), Article 102955 — missing from repository, ZIP, GitHub, and Google Drive.
2. **TeX compilation engine binary/worker:** `toolchain/texlivejs/pdftex-worker.js` (and TeX font/package tree) referenced by `README.md` compile recipe — missing from checkout.
3. **Supplementary code deposit / figures / tables for main manuscript:** Zero `.tex` tables, zero figures, and zero explicit generator matrices exist in `main_research_paper.tex`.
4. **No `examples/` directory prior to Phase 0:** Created for Phase 0 deliverables only (`examples/phase0/`).

### 5.2 Exact Duplicate Files (Verified by SHA-256)
1. `CT1_VERIFICATION_OUTPUT.txt` == `CT1_VERIFICATION_OUTPUT_REPRO.txt` (identical).
2. `verify_all_output.txt` == `build/verify_all_phase4_run.txt` (identical).
3. `build/final2_pass2.log` == `build/final2_pass3.log` (identical, and stale — from Phase 4 25-page build, whereas `main_research_paper.pdf` is the Phase 6.2 27-page build).

### 5.3 Incomplete, Broken, or Internally Inconsistent Files
1. **`main_research_paper.tex` (line 1361) — stale pinned commit hash:** The *Data and code availability* statement points to commit `9f79ae347625d74ebf5f1fdd62eb6a7082bab750` (Phase 6, prior to Phase 6.1/6.2 and prior to any new examples on `arena/fbca6d70-skew-twist`). While `verify_all.py`, `phase51/`, and `phase52/` are identical between `9f79ae34...` and `61155517...`, any new Phase 1+ verification scripts/examples will NOT be covered by that pinned commit until updated.
2. **`AUTHOR_CONFIRMATION_ITEMS.md` — stale/contradictory vs `main_research_paper.tex`:** Lines 5–10, 17, 26, 34 still claim author/affiliation placeholders `[Author name(s) to be supplied...]`, `[Department/Institution]`, and state *"The original source manuscript's author block (YSGP) is not used or cited anywhere in the assembled manuscript."* In reality, `main_research_paper.tex` (Phase 6.2) has Arun Kumar Yadav & Vipin Gupta filled in, the 240-word abstract applied, and `\cite{YSGP}` cited explicitly in Introduction (L114, L144), Remark 2.9 (L499), Section 5 (L1316, L1342), and Bibliography (L1377).
3. **`build/assemble.py` — hardcoded workspace path and destructive overwrite behavior:** Line 3 hardcodes `root = '/home/user/Skew-Twist'`. Running `python3 build/assemble.py` directly in the repo overwrites `main_research_paper.tex`. Note also that `manuscript_core_sections_2-4.tex` is an outdated Phase 3 body that still contains pre-Phase-5 slot-defect statements, so `main_research_paper.tex` must NEVER be edited directly without synchronizing `build/assemble.py`, or vice versa.
4. **`ct2_hull_identity_adjudicator.py` vs `CT2_HULL_IDENTITY_ADJUDICATOR.txt` — BROKEN REPRODUCIBILITY:** Live execution of `python3 ct2_hull_identity_adjudicator.py` prints `13287 codes; discrepancies (merged != three-forms): 82; brute-verified small cases: 0`, contradicting the committed `CT2_HULL_IDENTITY_ADJUDICATOR.txt` (`discrepancies: 50; brute-verified small cases: 3`). Root cause identified: line 5 dynamically executes `exec(open('CT2_INDEPENDENT_VERIFICATION.py').read().split('results = []')[0])`, and `CT2_INDEPENDENT_VERIFICATION.py`'s `Amb.pair()` was later changed from returning a 2-tuple `(p1+p2, p3)` to returning a 3-tuple `(p1, p2, p3)`, silently breaking `hull_by(..., 'merged')` inside `ct2_hull_identity_adjudicator.py`.
5. **`PHASE_2E_ADJUDICATION.py` — runtime hang (>240 s) and internal `is_A0xV` bug:** Running `python3 PHASE_2E_ADJUDICATION.py` timed out at 240 s (sections A–F print in ~12 s, then hang inside section F's final $\F_9, n=2, \lambda=2$ loop); furthermore, its `is_A0xV` helper returns `False` on $C = V = 0 \times V$, printing spurious `IFF FAIL` lines that do not reflect Theorem 3.9(b).
6. **Branch/status metadata in `README.md` and historical reports:** `README.md` line 9 and line 73 still reference `arena/acd50401-skew-twist` and commit `3b83f5c`. Historical documents (`CT3_CANDIDATE_CONSTRUCTIONS.md`, `CT3_EAQECC_FEASIBILITY.md`, `CT3_CANDIDATE_A_REAUDIT.md`) contain explicit inline `[CORRECTED ...]` markers (S6, S9, S10) preserving historical errors alongside corrections — documented and intentional, though risky if read out of context.
7. **Duplicate parallel manuscripts (`main_research_paper.tex` vs `source_paper/main.tex`):** `source_paper/main.tex` is an unrelated/earlier paper (`YSGP`) containing `[DUMMY]` placeholders and 4 worked examples over $\F_4, \F_8, \F_{16}, \F_{32}$, whereas `main_research_paper.tex` cites `YSGP` as ref `[1]` and contains ZERO tables and ZERO explicit generator matrices.
8. **Uncommitted public repository landing page (`main` branch):** On GitHub, `main` still has only a 13-byte `README.md`, so unauthenticated visitors to `https://github.com/arunyadav0307-stack/Skew-Twist` do not see any manuscript or code unless they navigate to a branch or pinned commit.

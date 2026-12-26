# Phase 1A — Report 10: CT1, CT2, MAIN, and prior-audit reconciliation

**Date:** 2026-12-24
**Branch:** `arena/fbca6d70-skew-twist`
**Purpose:** reconcile the new dual-dimension result and explicit counterexamples with the existing CT1/CT2/MAIN records.
**Source rule:** this is a new audit record. No CT1, CT2, MAIN, manuscript, or Reports 01–08 file was edited by the original audit.
**Implementation status (2026-12-24):** the directly implicated current statements in `CT1_AMENDED_THEOREMS.md`, `CT2_FULL_PROOFS.md`, `CT2_EXACT_THEOREM_STATEMENTS.md`, and `MAIN_THEOREMS_DRAFT.md` have subsequently been corrected; historical notes are marked superseded where necessary.
**Historical boundary:** the no-source-change/no-commit statements below describe the original read-only audit, not the subsequent controlled-correction commit; see `PHASE1A_FINAL_REPORT.md` for the current handoff.

## 1. Reconciliation rules

The following are separate questions and must not be conflated:

1. Is a displayed statement true?
2. Is the proof supplied for it valid?
3. Does a finite computation certify only the particular finite objects tested?

An additive note in an old file does not erase an earlier false statement or make its proof valid. Conversely, a true statement does not validate the proof that was originally attached to it. Reports 09 and 11 supply the replacement proofs and exact computational scope.

## 2. Dual dimension and self-duality

### 2.1 CT2 `(L4)` is false as printed

`CT2_FULL_PROOFS.md` line 15 states:

> nondegeneracy implies `dim_F C + dim_F C^{perp_kappa}=3n`.

This is false for general F-linear `C`. The accompanying “correction S11” also incorrectly says that the statement is true and that the manuscript's Lemma 3.4 supplies a complete proof. The explicit F4 example in Report 09 has dimensions `1` and `1`, not a sum of `3`.

**Required replacement:** use the R-span theorem from Report 09:

\[
\dim C^{\perp_\kappa}=3n-\dim(RC),
\]

and, for a right dual `D` (which is R-closed),

\[
\dim D+\dim D^{\perp_\kappa}=3n.
\]

The latter is a statement about a dual `D`, not a universal raw double-dual equality for arbitrary `C`.

The same false dependency occurs in:

* `CT2_EXACT_THEOREM_STATEMENTS.md` line 46 (CT2-T3);
* `MAIN_THEOREMS_DRAFT.md` lines 147 and the corresponding Proposition E proof;
* `manuscript_core_sections_2-4.tex` and the assembled manuscript's Lemma 3.4, Corollary 3.10(c), and Proposition 3.12(c).

### 2.2 CT2-T3 / Proposition 3.12(c): statement survives, proof must change

The criterion

\[
C=C^{\perp_\kappa}\iff \Gamma=0\ \text{and}\ 2k=3n
\]

is valid for every F-linear `C` and every `kappa`. Report 09 gives a complete proof using R-closure of a right dual and the replacement dimension theorem. It does not use raw double-dual equality.

Accordingly:

* the **statement** of CT2-T3 and Proposition 3.12(c) can be retained;
* the old proof citing `(L4)`/Lemma 3.4 must be withdrawn and replaced;
* the historical double-dual clause in CT1 remains unverified and is not needed.

### 2.3 Self-orthogonality is a different criterion

The CT2-T2 statement

\[
C\subseteq C^{\perp_\kappa}\iff \Gamma=0
\]

is valid for every `kappa`: it compares basis pairs in the same left/right order used by the definition of the right dual. No left/right radical interchange is needed. The proof should describe the forms as additive/F-linear in the left slot and sigma-semilinear in the right slot, rather than calling them simply bilinear when `sigma != id`.

## 3. Gram matrices and left/right slot conventions

### 3.1 Old LCD and hull formulas need the right-slot object

The following records use the untransposed `Gamma` as a general hull/LCD formula:

* `CT2_FULL_PROOFS.md` lines 19–27 (CT2-T1);
* `CT2_EXACT_THEOREM_STATEMENTS.md` lines 18 and 33;
* `CT1_AMENDED_THEOREMS.md` lines 32 and 66;
* `MAIN_THEOREMS_DRAFT.md` Theorem C, Proposition E(a), and Proposition R4.

For general `kappa`, the correct hull formulas are

\[
\dim h_\kappa(C)=k-\operatorname{rank}\widetilde\Gamma,
\qquad
\Phi(h_\kappa(C))=\{\sum_a t_a b_a:t^\sigma\cdot\widetilde\Gamma=0\},
\]

where

\[
\widetilde\Gamma=(\Gamma_1^{\mathsf T}\mid\Gamma_2^{\mathsf T}\mid\Gamma_3^{\mathsf T}).
\]

The LCD criterion is therefore `rank(Gamma_tilde)=k`. The untransposed `Gamma` formula is valid in the `sigma^2=id` scope, not as a general identity.

Report 05 line 13's assertion that the two ranks always agree is false. The explicit F8 example in Report 09 has `rank(Gamma)=3`, `rank(Gamma_tilde)=2`, right-hull dimension `1`, and left-`L` dimension `0`. The right-slot Theorem 3.5 remains valid; Report 05's blanket rank claim does not.

### 3.2 MAIN Theorem B and Theorem C

`MAIN_THEOREMS_DRAFT.md` Theorem B defines the radical with the left slot `phi_i(z,Phi C)`. That is not the right-slot hull for general `sigma`; the appended Phase-5 note correctly identifies this problem, but the main status register still says that the file is proved and that “no false statement remains.” Both the statement and the status language need reconciliation.

Theorem C's old left-kernel/`Gamma` generators have the same scope problem. The correct right-slot formulas are those displayed above. The Phase-5 additive notes are useful evidence of the issue, but they are not a substitute for correcting the main statements and status register.

### 3.3 Report 04

Report 04's distinction between right-slot and left-slot sets is consistent with the present audit. Its conclusion that the manuscript's right-slot convention is the one to use is retained. No new left/right counterexample is needed beyond the explicit F8 rank/hull example in Report 09.

## 4. Regime A: statement versus proof

### 4.1 Theorem D / Theorem 3.9

The Regime-A coordinate-dual statement, hull dichotomy, product-form biconditional, and bi-invariance are valid. The proof in both `MAIN_THEOREMS_DRAFT.md` lines 117–119 and `main_research_paper.tex` lines 854–865 contains the false assertion that every S-subspace of `S^2` is a coordinate product.

Report 09 supplies the repair: when `h=V`, one has `e_3 in C` and zero second block; subtracting the third coordinate proves the product decomposition directly. The explicit diagonal example in Report 09 shows why the old general classification sentence cannot be used.

### 4.2 Historical “open sub-step” labels

`CT1_AMENDED_THEOREMS.md` lines 50, 55, 74, and 78 contain earlier scoped proof-status language. The general Regime-A proof in MAIN Theorem D, together with Report 09's proof repair, supersedes those labels for this audit. Finite census counts in those files remain finite evidence only; they are not the proof.

The extra hypothesis `lambda^{1+sigma^{-1}} != 1` in CT2's Structural Lemma 2b is unnecessary in Regime A, as already recognized by the later Regime-A theorem. It should not be reintroduced.

### 4.3 Regime-A self-dual nonexistence

The conclusion is valid, but the proof must not cite false Lemma 3.4. Report 09 gives the short proof: in Regime A, `k=rn` for an S-submodule over the field `S`; self-duality would imply `2r=3`, impossible.

Report 02's separate statement that `V^{perp}={y:y^3=0}` is incorrect. The correct dual is `{y:y^2=0}`, of dimension `2n`. This correction does not change the nonexistence conclusion.

## 5. Regime C and the status of self-dual existence

Report 09 §7 gives an explicit Regime-C lambda-QT self-dual code over `F_4`, `n=2`, `lambda=1`, for both `kappa=0` and `kappa=1`. It has `Gamma=0`, dimension `3`, and all 64 codewords fixed by the shift.

Therefore the following old status language must be updated:

* `CT2_FULL_PROOFS.md` line 56, “General existence: Open”;
* `CT2_EXACT_THEOREM_STATEMENTS.md` line 47;
* `CT1_AMENDED_THEOREMS.md` line 74;
* `MAIN_THEOREMS_DRAFT.md` lines 275 and 283.

The precise replacement is:

> General nonexistence outside Regime A is refuted by the explicit Regime-C witness. Existence in Regime B is not assessed by this audit. No classification of self-dual codes in Regime C is claimed.

The earlier F9 censuses and random searches used different parameter sets. Their zero self-dual findings do not contradict this F4 Regime-C witness and are not universal nonexistence proofs.

## 6. Prior Phase-1A reports and legacy checks

* **Report 02:** its numerical block-rank checks are consistent with the matrix form in Report 09 after the required sigma substitution, but its displayed dual/kernel wording and informal rank proof (including unresolved “wait” passages) should not be used as the final proof. Its statement about the dual of `V` is wrong as noted above. Report 09 is the clean replacement.
* **Report 04:** retain the right/left-slot distinction.
* **Report 05:** correct the blanket `rank(Gamma)=rank(Gamma_tilde)` assertion using the F8 counterexample.
* **Reports 03, 06, 07, and 08:** their scoped EX-01–EX-15 findings are not upgraded or cleared by this reconciliation. Previously recorded items remain open for supervisor review, including incomplete idempotent ablation coverage, ungated BDH/strict-EA flags, vacuous `or True` assertions, incomplete invariance checks, `v^2=lambda` misprints, incorrect `K=N-k_E+c` prose, and EX-07/EX-12 dual-weight mismatches.
* **Legacy `verify_all.py`:** the regression run passed 30/30 checks with exit code 0, but its scope statement calls universal statements—including false Lemma 3.4—proved. That passing count is not a certificate of those universal statements. See Report 11.

## 7. Correction register for supervisor decision

| Record | Required action | Status in this phase |
|---|---|---|
| Manuscript Lemma 3.4 and repeated `3n-k` claims | Replace with Report 09 theorem; correct abstract/introduction/conclusion and duplicate core | Not applied; source read-only |
| Manuscript Corollary 3.10(c), Proposition 3.12(c) | Replace proofs with Report 09 arguments | Not applied |
| Manuscript Theorem 3.9(b), MAIN Theorem D(b) | Replace false S² classification step with `e_3` subtraction proof | Not applied |
| CT2 `(L4)` and all dependent proofs | Withdraw false dual-dimension assertion; use R-span/dual-dimension theorem | Reconciled in this report only |
| CT1/CT2/MAIN LCD and hull formulas | Use `Gamma_tilde` generally; restrict old `Gamma` formulas to `sigma^2=id` | Reconciled in this report only |
| CT2/MAIN self-dual status register | Record Regime-C witness; leave Regime B unassessed | Reconciled in this report only |
| MAIN status line “no false statement remains” | Withdraw; the file still contains false statements/proof gaps | Reconciled in this report only |
| Prior audit items listed in §6 | Keep visible; do not infer clearance from finite passes | Open for supervisor review |

## 8. Decision boundary

This report reconciles the records mathematically; it does not modify them and does not authorize manuscript submission. No Phase-2 work, commit, or push has been performed. Explicit supervisor approval is required before any source correction or progression.

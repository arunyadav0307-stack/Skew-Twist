# Phase 1A — Report 12: Final gate and supervisor handoff

**Date:** 2026-12-24
**Branch:** `arena/fbca6d70-skew-twist`
**HEAD at final integrity check:** `5997b155680d6f3e2751cee69094fa14dfea2c8e`
**Git-state note:** The checkout contains pre-existing modifications and untracked files beyond `examples/phase1a/`; this differs from the earlier session summary and was not reset.
**Decision:** **HOLD — manuscript correction and supervisor review required.**

**Controlled-correction addendum (2026-12-24):** the HOLD decision and the “source not changed” statements below are historical. The authorized Phase 1A corrections have now been applied to the canonical manuscript and the directly implicated CT2/MAIN records, and targeted verification passed. See `PHASE1A_FINAL_REPORT.md` for the current scope, commit/push status, and remaining unrelated flags; this gate report is retained as the original audit record.

## 1. Gate verdict

| Gate | Verdict | Evidence / boundary |
|---|---|---|
| Independent Phase-1A mathematical audit | **Completed within the recorded scope** | Reports 01–12 and the independent engine/artifacts in `examples/phase1a/`. |
| Manuscript correctness | **FAIL / HOLD** | False Lemma 3.4, invalid dependent proofs, unrestricted double-dual scope errors, and a Regime-A proof gap. |
| Replacement dual theorem | **Proof supplied; source not changed** | Report 09 §3: `dim C^perp_kappa=3n-dim(RC)`. |
| Proposition 3.12(c) | **Statement valid; replacement proof supplied** | Report 09 §4.2; the old Lemma-3.4 proof is invalid. |
| Regime-A theorem | **Statement repairable; proof correction supplied** | Report 09 §6; the false general S² classification sentence must be removed. |
| CT1/CT2/MAIN reconciliation | **Documented; source records unchanged** | Report 10 itemizes every required correction and stale status label. |
| Final verifier | **PASS** | Exit 0, 159.573 s, 1,100 random cases, exhaustive F4 censuses; Report 11. |
| Verbatim supervisor questions | **UNRESOLVED** | The requested list was not recovered; the Phase-0.4 list is not a substitute. |
| Phase 2 / commit / push | **Not authorized and not performed** | Explicit supervisor approval is required. |

This is not a journal-submission approval. It is a completed audit and repair package awaiting a human decision.

## 2. Findings that block submission

1. **False dual-dimension lemma.** The manuscript's `dim C^perp_kappa=3n-k` is false for general F-linear `C`. The F4 example `C=span{(0,1,1)}` has `dim C=1`, `dim RC=2`, and `dim C^perp=1`.
2. **Invalid proof inference.** Nondegeneracy of the summed form `B=varphi_1+varphi_2+varphi_3` controls only one summed equation, not the three separate equations required by the dual.
3. **Raw double-dual overreach.** For general kappa, raw inclusion/equality of `C^{perp perp}` is not valid. The F8 non-involutory example also refutes raw equality for a dual. Only the dimension identities in Report 09 are universal.
4. **Gram slot error in older records.** `rank(Gamma)=rank(Gamma_tilde)` is not universal. The explicit F8 example has ranks `3` and `2`; general hull/LCD formulas must use `Gamma_tilde`.
5. **Regime-A proof gap.** The general assertion that S-subspaces of `S^2` are coordinate products is false. The theorem's product biconditional is repairable using `e_3 in C` and coordinate subtraction; the diagonal example does not refute the repaired biconditional.
6. **Regime-C self-dual witness.** An explicit F4, `n=2`, `lambda=1` lambda-QT code is self-dual for both kappas and has all 64 codewords fixed by the shift. Blanket nonexistence outside Regime A is therefore refuted; Regime B is not assessed.
7. **Stale CT2/MAIN status claims.** CT2's `(L4)` correction and MAIN's “no false statement remains” language are not valid. Report 10 supplies the reconciliation without editing those records.

## 3. Repair package submitted for review

The following mathematical corrections are complete in Report 09 and are ready for supervisor review:

* Replace Lemma 3.4 by

  \[
  \dim_{\mathbb F} C^{\perp_\kappa}=3n-\dim_{\mathbb F}(RC),
  \qquad
  \operatorname{rank}A_C=\dim_{\mathbb F}(RC).
  \]

* For every right dual `D`, use

  \[
  \dim D+\dim D^{\perp_\kappa}=3n,
  \]

  and do not infer raw double-dual equality for general kappa.

* Retain Proposition 3.12(c),

  \[
  C=C^{\perp_\kappa}\iff \Gamma=0\ \text{and}\ 2k=3n,
  \]

  with the new R-closure proof.

* Repair Theorem 3.9(b)/MAIN Theorem D(b) by the `e_3` subtraction argument; retain the Regime-A dichotomy and bi-invariance.
* Prove Regime-A self-dual nonexistence using `k=rn` and `2r=3`, not false Lemma 3.4.
* Use `Gamma_tilde` for general-kappa hull/LCD statements; restrict old `Gamma` formulas to `sigma^2=id`.
* Record the Regime-C witness and leave Regime B unassessed.

These are proposed source corrections, **not edits already made**.

## 4. Verification evidence

The final verifier run is preserved in:

* `verify_prop312c.py`;
* `verify_prop312c_output.json`;
* `verify_prop312c_output.txt`;
* `11_VERIFICATION_AND_REPRODUCIBILITY_REPORT.md`.

It passed with exit code 0 and zero criterion mismatches. The exhaustive `F_4^6` total is **565,723 subspaces per kappa**. The shallow `n=2` census does not deep-check every R-span/double-dual identity; the report states that limitation explicitly.

The separate legacy `verify_all.py` run passed **30/30** checks with exit code 0, but its universal-scope statement is not accepted because it includes false Lemma 3.4. See Report 11 §4.

## 5. Outstanding supervisor decisions and information

1. Approve, reject, or request changes to the proposed manuscript corrections in Report 09 §8.
2. Review the CT1/CT2/MAIN correction register in Report 10 and decide which records should be amended.
3. Provide the requested **verbatim ten supervisor questions**, or identify their authoritative source. The different Phase-0.4 list in `MATHEMATICAL_FEASIBILITY.md` has not been substituted.
4. Review the previously recorded EX-01–EX-15 audit items: incomplete idempotent ablation, ungated BDH/strict-EA flags, vacuous `or True` assertions, incomplete invariance checks, `v^2=lambda` misprints, incorrect `K=N-k_E+c` prose, and EX-07/EX-12 dual-weight mismatches. Finite passes do not clear these items.
5. Decide whether and when to authorize source edits and any subsequent Phase-2 work.

## 6. Integrity and authorization boundary

* Current branch: `arena/fbca6d70-skew-twist`.
* Current HEAD observed at the final check: `5997b155680d6f3e2751cee69094fa14dfea2c8e`.
* `main_research_paper.tex` remains unchanged with SHA-256 `547e8a456939b351476b207f1868274480d1eeb365f217a5cb6fddf99c4fb4fe`.
* Git status currently includes the pre-existing `README.md` modification and many pre-existing untracked files in addition to `examples/phase1a/`; those pre-existing entries were left untouched.
* No commit, push, PR, or Phase-2 work has been performed.

**Final gate: HOLD pending explicit supervisor approval.**

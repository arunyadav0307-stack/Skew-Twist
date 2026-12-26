# Phase 1A — Report 11: Verification and reproducibility report

**Date:** 2026-12-24
**Branch:** `arena/fbca6d70-skew-twist`
**Verifier:** `examples/phase1a/verify_prop312c.py`
**Structured output:** `examples/phase1a/verify_prop312c_output.json`
**Text output:** `examples/phase1a/verify_prop312c_output.txt`
**Controlled-correction addendum (2026-12-24):** Sections 1–7 below describe the original read-only audit and its historical hashes/status. The manuscript and directly implicated records have since been corrected, and a separate targeted run is logged in `phase1a_correction_verification.txt`. See `PHASE1A_FINAL_REPORT.md` for the current verification and Git status; the earlier full-census outputs remain historical evidence.

## 1. Final verifier run

The final command was

```bash
python3 examples/phase1a/verify_prop312c.py --full-census \
  --json examples/phase1a/verify_prop312c_output.json \
  > examples/phase1a/verify_prop312c_output.txt 2>&1
```

| Item | Result |
|---|---|
| Background process | `phase-1a-repaired-verifier-full--4f095dcf` |
| Exit code | **0** |
| Elapsed time reported by verifier | **159.573 seconds** |
| Random cases | **1,100** (11 configurations × 100) |
| `F_4`, `n=1` | Exhaustive deep census for both `kappa=0,1` |
| `F_4`, `n=2` | Exhaustive shallow census for both `kappa=0,1` |
| Subspaces per `kappa` at `F_4^6` | **565,723** |
| Criterion mismatches | **0 in every census row** |
| Source SHA-256 | `3d1c5a3ed8faee9ee10c980c7674f6e6c8fb0942a26378c7c38d2fb08a3841f6` |
| JSON SHA-256 | `b19efdc6757bb357a44ef0c74ea6f9752dd705ddb77c18b9592d5c9612a43197` |
| TXT SHA-256 | `621b95cf2d2d2511678ccfcd9994667e6b8720c5fb6cc1cefba6c00b206017d2` |

The earlier full-census outputs predated the final source assertions and are superseded by these files. The earlier process `phase-1a-verifier-dd4ddf84` is not the evidence for this report.

## 2. What the verifier checks

The script uses only Python 3.11 standard-library code and the independent third-route engine. It checks the following distinct layers.

### 2.1 Explicit mathematical witnesses

The explicit section checks:

1. The F4 `n=1` false-Lemma-3.4 example, with direct dual and brute-force ambient enumeration.
2. The raw-double-dual example for **both** `kappa=0` and `kappa=1`.
3. A non-involutory F8 `n=2`, `kappa=1` example where raw double-dual inclusion and raw equality for a dual fail.
4. The F8 Gram convention example with `rank(Gamma)=3`, `rank(Gamma_tilde)=2`, right-hull dimension `1`, and left-`L` dimension `0`.
5. The Regime-C F4 self-dual witness for both kappas, including brute-force dual completeness and all-64-codeword shift invariance.
6. The Regime-A diagonal-line example, including the dimension difference between a diagonal and its coordinate product.

These are finite proofs of the corresponding explicit objects, not proofs of universal statements.

### 2.2 Randomized exact checks

The 11 configurations are:

```text
F4  n=1 kappa=0,1
F4  n=2 kappa=0,1
F8  n=2 kappa=0,1,2
F9  n=2 kappa=0,1
F27 n=2 kappa=1
F27 n=3 kappa=1
```

For each of the 100 seeded cases per configuration, `check_case` checks the direct dual against the block-matrix dual, the R-span dimension formula, R-closure of the dual, the double-dual dimension identity, the Gram/hull rank and generator formula, self-orthogonality, and the repaired self-duality criterion. For `kappa=0`, it also checks the Euclidean raw-double-dual inclusion and the `RC=C` equality scope.

The random cases are deterministic under the script's seed; they are corroboration, not a proof of a universal identity.

### 2.3 Exhaustive `F_4`, `n=1` deep census

For each `kappa`, every subspace of `F_4^3` is enumerated exactly once. The counts are `1,21,21,1` for `k=0,1,2,3`, totaling **44 subspaces per kappa**. Deep mode checks `dim dual=3-dim(RC)` and `dim dual+dim(double dual)=3`, and independently enumerates all 64 ambient vectors to verify dual completeness. The same census checks the `Gamma=0`/self-duality criterion counts.

No self-dual code occurs at `n=1`, as expected because `3n=3` is odd; this fact does not test Proposition 3.12(c)'s nontrivial equality case.

### 2.4 Exhaustive `F_4`, `n=2` shallow census

Every subspace of `F_4^6` is enumerated exactly once for each kappa. The total is **565,723 subspaces per kappa**, hence 1,131,446 subspace cases across both kappas. Each row checks the constructed dual and its dimension, `Gamma=0`, self-duality, and the repaired criterion.

**Scope limitation:** shallow `n=2` mode does not deep-check the R-span/double-dual identities or the Gram hull-generator formula for every subspace. Those deep identities are exhaustive at `n=1` and sampled in the random cases. The full `n=2` census is not a proof of those deeper universal statements.

## 3. Exact census counts

The columns below are `subspaces`, `Gamma=0`, `self-dual`, and `criterion mismatches`. All mismatch counts are zero.

### 3.1 `F_4`, `n=2`, `kappa=0`

| k | Subspaces | Gamma=0 | Self-dual | Mismatches |
|---:|---:|---:|---:|---:|
| 0 | 1 | 1 | 0 | 0 |
| 1 | 1,365 | 85 | 0 | 0 |
| 2 | 93,093 | 101 | 0 | 0 |
| 3 | 376,805 | 5 | 5 | 0 |
| 4 | 93,093 | 0 | 0 | 0 |
| 5 | 1,365 | 0 | 0 | 0 |
| 6 | 1 | 0 | 0 | 0 |
| **Total** | **565,723** | — | — | **0** |

### 3.2 `F_4`, `n=2`, `kappa=1`

| k | Subspaces | Gamma=0 | Self-dual | Mismatches |
|---:|---:|---:|---:|---:|
| 0 | 1 | 1 | 0 | 0 |
| 1 | 1,365 | 293 | 0 | 0 |
| 2 | 93,093 | 409 | 0 | 0 |
| 3 | 376,805 | 21 | 21 | 0 |
| 4 | 93,093 | 0 | 0 | 0 |
| 5 | 1,365 | 0 | 0 | 0 |
| 6 | 1 | 0 | 0 | 0 |
| **Total** | **565,723** | — | — | **0** |

The complete dual-dimension histograms and per-row timings are in `verify_prop312c_output.json`; the human-readable rows are in `.txt`.

### 3.3 Superseded counts

The first F4 `n=2` census used a list-versus-tuple comparison and is superseded. Its old `selfdual`, `offcriterion`, and `iso_not_selfdual` fields must not be cited. The earlier verbal total “938,349 subspaces per kappa” was an arithmetic error; the correct total is **565,723 per kappa**.

## 4. Legacy regression run

A separate read-only regression command was run:

```bash
python3 verify_all.py > examples/phase1a/legacy_verify_all_output.txt 2>&1
```

Result: **exit code 0, 30/30 checks PASS**. The output is preserved at `examples/phase1a/legacy_verify_all_output.txt`; `verify_all.py` has SHA-256 `78d21b53b3897823a10b743662a1f89770c3103be1c4b84ec17f1cb64994863e`.

This passing count certifies only the deterministic finite checks in that script. Its scope statement calls universal statements, including false Lemma 3.4, “proved”; that statement is not accepted. The legacy pass does not override Report 09.

## 5. Source integrity

| File | SHA-256 / status |
|---|---|
| `main_research_paper.tex` | `547e8a456939b351476b207f1868274480d1eeb365f217a5cb6fddf99c4fb4fe` — unchanged |
| `verify_all.py` | `78d21b53b3897823a10b743662a1f89770c3103be1c4b84ec17f1cb64994863e` — unchanged |
| `verify_prop312c.py` | `3d1c5a3ed8faee9ee10c980c7674f6e6c8fb0942a26378c7c38d2fb08a3841f6` — final audited verifier |

The manuscript and other read-only source files were not edited. The new verifier and reports are untracked Phase-1A artifacts; no commit or push has been made.

## 6. Requested verbatim supervisor questions

The requested verbatim ten-question supervisor list was **not recovered** from the searched repository, Git history, final ZIP, or Drive materials. The Drive name/full-text searches and ZIP inspections found the different ten-question **Phase-0.4** list in `MATHEMATICAL_FEASIBILITY.md`, not the requested supervisor list. Several Drive ZIPs and the local `Skew-Twist-final-package.zip` were inspected without modifying their contents.

Accordingly:

* no questions have been invented or silently substituted;
* the reference to Report 09 in the verifier is now resolved by `09_MANUSCRIPT_THEOREMS_CLAIMS_AUDIT.md`;
* the supervisor must supply the exact list or identify its source before a question-by-question response can be certified.

## 7. Computational limits and tools

* Finite and seeded computations are not universal proofs; the proofs are in Report 09.
* The shallow `n=2` census has the limitation stated in §2.4.
* No Sage, GAP, Magma, PARI, numpy, scipy, sympy, matplotlib, or LaTeX tool was used or assumed. The verifier is pure Python 3.11 standard library.
* Earlier engine/report limitations remain scoped in Reports 01–08; this run does not clear them.
* No Phase-2 work, commit, or push followed this verification.

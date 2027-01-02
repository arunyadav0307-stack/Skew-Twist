# PHASE 1B — CODE REVIEW (Task 5)

**Date:** 2026-12-22 · **Branch:** arena/acd50401-skew-twist · **Files reviewed:** `ct1_verification.py` (578 lines, Phase 1A harness) and `phase1b_hostile_checks.py` (Phase 1B hostile harness), line by line against the locked definitions.

---

## 1. Independence of verification paths (the key structural question)

| Path | What it computes | Independence verdict |
|------|------------------|----------------------|
| Path A | φ-forms (σ-images as 2×2 matrices) → kernel of 3k×k Gram | independent of path B's element multiplication |
| Path B | direct pairing via D = F[v]/(v²) multiplication table | independent of path A's φ tables |
| Path C | full pair enumeration over all codewords | independent of A and B (no Gram, no kernel) |
| `hull_dim_formula` | k − rank(Γ) | shares only rank() with A/B |
| Hostile script | fresh 𝔽₉/𝔽₈ field classes, fresh `pair_direct` via explicit D-multiplication formula, fresh rref/kernel with correct sign handling in char ≠ 2 | independent code base; NOT derived from the harness |

**Shared primitive audit (the one real risk):** the Phase 1A harness uses one `f4mul` bit-trick for ALL GF(4) arithmetic. If `f4mul` were wrong, all three paths would fail identically (correlated failure). **Phase 1B closes this hole two ways:** (i) hostile check H1 validates `f4mul` against an independent polynomial reduction mod t² + t + 1 (16/16 products); (ii) all hostile runs use 𝔽₉/𝔽₈ implementations with no shared code. Additionally the harness's own hand-verified identities (separable count 2744 = 14³, free count 18524 = 1 + 21³ + 21³ + 1 — both matched by independent combinatorics) could not hold under a corrupted multiplication table.

**Verdict:** genuinely independent paths exist; the single shared primitive is now externally validated.

---

## 2. Enumeration completeness (line-by-line)

**Set A (85,184 codes, n = 3, λ = 1, F₄):** lines 344–395. x³ − 1 = (x−1)(x−ω)(x−ω²) over F₄ (roots 1, 2, 3); idempotents constructed by Lagrange interpolation in S and **asserted** idempotent + pairwise orthogonal (lines 361–366) before use. Codes enumerated as all triples (W₁, W₂, W₃) of subspaces of F₄³ = 44³ = 85,184 — this is EXACTLY the set of S-submodules of M = ⊕ⱼ eⱼM (each eⱼM ≅ F₄³ as F₄-space; S acts through the root scalar). **Complete.** Generator construction `code_from_triple` spans each component's subspace via idempotent multiples; x-closure holds automatically (root scalars). Free-ness test `cdims[0]==cdims[1]==cdims[2]` (component ranks equal) — matches the module-theoretic definition for split S; the census identity 1 + 21³ + 21³ + 1 = 18,524 (Σ_d (#d-subspaces of F₄³)³) confirms the enumeration structure.

**Set C (8,324 codes, κ = 1, λ = ω):** S = F₄[x]/(x³−ω) = 𝔽₆₄ (field; asserted via 4161 = (64³−1)/(64−1) subspace census ✓). Codes = F₆₄-subspaces of F₆₄³: 1 + 4161 + 4161 + 1 = 8,324 ✓ complete.

**Set D/E (samples):** labelled samples in the output — correctly NOT presented as exhaustive.

**Hostile H5/H7 (𝔽₉, n = 2):** complete S-module census via F₈₁-field subspaces (6,643 1-dim + 6,643 2-dim = 13,288, minus double-counted full = 13,287 ✓ printed) and via idempotent pairs (184² = 33,856 ✓); H8: all 184 subspaces of 𝔽₉³ with FULL pair enumeration.

**Verdict:** enumerations are complete where claimed; samples labelled as samples.

---

## 3. Field/ring arithmetic

- GF(4): `f4mul` bit-trick — validated externally (H1) and by census identities. `f4inv` brute-force table — used consistently; `*` on GF(4) ints never appears in the harness after the Phase 1A fix (grep-audited during Phase 1A; re-checked: multiplication is `f4mul` everywhere).
- S-arithmetic: `pmul`/`S.mul` polynomial mul mod x^n − λ with wrap λ — the wrap is `f4mul(lam, ...)` (harness) / `F.mul(lam, c)` (hostile) ✓ correct field multiplication at the wrap in both.
- 𝔽₉ = 𝔽₃[i]/(i²+1): asserts (1+i)² = 2i, (−1)² = 1, all inverses ✓; σ = conjugation (the q³-map since q = 9, κ = 1 ⇒ σ = cube map = conjugation) ✓.
- 𝔽₈ = 𝔽₂[t]/(t³+t+1): asserts t³ = t+1, all inverses, σ = square with σ³ = id and σ ≠ σ^{−1} (the boundary property) ✓.
- **Char ≠ 2 subtraction (hostile script):** first draft of the fresh kernel solved t_p = R[i][f] — WRONG in char 3 (needs negation). Caught in review before trusting results; fixed to t_p = −R[i][f]. This is recorded as a review finding: the class of sign bug that char-2 testing can never catch. After the fix, n = 1 full-brute agreement (H8) and the F₉ dichotomy census validate the linear algebra end-to-end.

## 4. Ranks over the correct field

All ranks are over F = 𝔽_q (coefficient field of the Φ-coordinates): `rank(rows, 3n)` counts pivots over F₄/𝔽₉/𝔽₈ ✓. S-ranks (component ranks `cdims`) are used only for the free/weakly-free census and are over the component fields ✓ — consistent with the definitions. No log-cardinality dimensions anywhere.

## 5. Invariance/duality/hull independently checked

- `qtm_invariant` (ρ-invariance) is checked on generator closure, not assumed ✓ (Set A: all 85,184 checked; 0 failures — expected, since codes are constructed as S-modules).
- Duals computed by kernel of the pairings (path B'), not assumed ✓ (Set B: A == B for 400 random duals).
- Hulls cross-checked three ways (A/B/C) wherever feasible ✓.
- The ν-twisted dual closure tested with the exact ν = λ^{−σ^{−1}} wrap ✓ (H4).

## 6. Reproducibility

- `python3 ct1_verification.py` re-run in full during Phase 1B: **23/23 PASS, 0 FAIL, EXIT:0** (`CT1_VERIFICATION_OUTPUT_REPRO.txt`) — deterministic with seed 20261222, byte-identical summary.
- `python3 phase1b_hostile_checks.py` re-run after fixing the two harness bugs found in review: **23/23 PASS, 0 FAIL** (`PHASE_1B_HOSTILE_CHECKS_OUTPUT.txt`).
- Separate-implementation subset: the ENTIRE hostile script is a separate implementation; hand calculations for n = 1 (anchors A/B) and CE1/CE2 (anchors C/D) confirm the small cases without any code.

## 7. Findings (defects found in the code, and disposition)

| # | Finding | Severity | Disposition |
|---|---------|----------|-------------|
| 1 | Hostile kernel free-var sign (missing negation) | would be fatal in char 3 | FOUND in review, FIXED before results; results re-run and validated (H8 full-brute agreement) |
| 2 | Hostile H10 tuple layout (d0-vector placed in v-slot) | test-only | FOUND (failure diagnosed), FIXED; edge hulls now 0/0/2/2 as predicted |
| 3 | Hostile H4 tested unclaimed ν-uniqueness | expectation error | Diagnosed as wrap-blindness of split regimes; expectation corrected + phenomenon documented (counterexample audit §2) |
| 4 | Phase 1A harness: `inv_tab` zero-key crash (run 1) | fixed in Phase 1A | historical; fix verified in re-run |
| 5 | Shared `f4mul` primitive | correlated-failure risk | mitigated: H1 external validation + census identities |

**No defect in `ct1_verification.py` remained after Phase 1A; no defect affects any PASS result.** The review found real bugs in the REVIEWER's own new harness — which is the point of a hostile review — and every one was caught by the review process itself (agreement tests, hand anchors, expectation audits) before reporting.

## 8. Verdict

The 23/23 result of the Phase 1A harness is **reproducible**, and its paths are **independent modulo one externally-validated primitive**. The Phase 1B hostile harness independently reproduces every central phenomenon in different characteristics and at the σ ≠ σ^{−1} boundary. Enumeration completeness, field arithmetic, ranks, and invariance/duality/hull checks all pass review with the findings above recorded.

# PHASE 1B — HOSTILE COUNTEREXAMPLE AUDIT (Task 4)

**Date:** 2026-12-22 · **Branch:** arena/acd50401-skew-twist · **Method:** every CT1 claim attacked with explicit small cases; smallest failing instance computed by full pair enumeration; repair sought for any failure; scope of search stated; **no claim of universal verification is made anywhere.**

---

## 1. Claims attacked and outcomes

| # | Claim (exact) | Attack | Outcome |
|---|---|---|---|
| 1 | Pairing nondegenerate (both slots) | char 3 probes (F₉, n=2, all ambient basis vectors); F₈ probes | NO COUNTEREXAMPLE (H2 + H3 probes) |
| 2 | Shift-adjoint: ⟨ρc\|d⟩ = ⟨c\|S d⟩ with wrap λ^{σ^{−1}} | F₈ (σ ≠ σ^{−1}) 180 random pairs; SWAP TEST with λ^σ | Identity holds with λ^{σ^{−1}}; **fails with λ^σ** (H3) — confirming the wrap is not interchangeable |
| 3 | T1: dual closed with ν = λ^{−σ^{−1}} | F₈/F₉ random + exhaustive; wrong ν | Correct ν always closed (H4/H5); wrong ν refuted in non-split regime; **wrap-blindness phenomenon** in split regime (§2) — no T1 violation (T1 claims no uniqueness) |
| 4 | T2a: bi-invariant ⟺ U ⊗ F^n | 40 random profile codes; exhaustive dichotomy side-effects | NO COUNTEREXAMPLE (H5/H6) |
| 5 | T2: h ∈ {0, V}; h = V iff C = A₀ × V | EXHAUSTIVE 13,287 codes (n=2, F₉, λ = 1+i non-self-dual); EXHAUSTIVE 184 codes (n=1, F₉); edge codes 0/full/V/A₀×V | NO COUNTEREXAMPLE; h=V exactly the 2 predicted codes; edge hulls exactly 0/0/2/2 (H5/H8/H10) |
| 6 | T2c: non-separable ⇒ h = 0 | exhaustive (both F₉ dichotomy runs + F₄ 8,324-code run of Phase 1A) | NO COUNTEREXAMPLE (0 violations) |
| 7 | T3: dim_F h = k − rank(Γ₁\|Γ₂\|Γ₃) | EXHAUSTIVE 33,856 codes (n=2, F₉, λ=1 self-dual split) + 3,000 (λ=−1); n=1 all 184 codes with FULL pair enumeration; non-semisimple (x−1)³ 200 codes; F₈ λ-QT n=3 non-semisimple | NO COUNTEREXAMPLE (H7/H8/H9) |
| 8 | C1b: dim_F h = dim_F W − dim_F Ann(g) | Phase 1A random free codes + hand examples below | NO COUNTEREXAMPLE; notational caution in DIMENSION AUDIT |
| 9 | Prop (N): h(g·V, λ, ν) = g·h(V, λ) | CE2 (full enumeration, F₄, n=2) + G1–G15 | NO COUNTEREXAMPLE |
| 10 | Lemma (S) isometry: (x\|d) ↦ (x\|d + x v) | exact computation (hand + code) | VERIFIED (block matrix entries match) |

---

## 2. Phenomenon found (not a counterexample — an honest characterization)

**Wrap-blindness in split regimes.** For F₈, n = 2, λ = 3 (S = F₈[x]/(x²−3) ≅ F₈ × F₈, split since Frobenius is bijective on F₈), sampled duals were invariant under BOTH wrap-shifts ρ^{ν} and ρ^{ν_wrong} (ν_wrong = λ^{−σ} ≠ ν). Analysis: T1 claims only that the dual is ν-QT for ν = λ^{−σ^{−1}} — it does **not** claim ν is unique. For split S at n = 2 the CRT components of sampled duals are 0 or full, which are invariant under every wrap (a 1-dimensional component would distinguish wraps — verified: no line is invariant under two distinct wraps). In the non-split regime (F₈, n = 3, λ = 2, S = F₈[x]/((x−r)³) local) the wrong ν **is** refuted (H4). Consequence for the manuscript: do NOT state ν-uniqueness; state ν as the wrap given by the formula. Prop (N) transport uses the theorem's ν and is verified there (CE2/G1–G15); no claim in CT1 relies on uniqueness.

---

## 3. Hand-calculated anchors (independent of all code)

**A. n = 1, F₉, λ = 1+i (T2 regime).** S = F₉; C = F₉·(1 | 1 + v·1). ⟨g|g⟩ = 1 + 1 + v(1 + 1) = 2 + 2v; Im⟨g|·⟩ = A ⇒ h = 0. T2 applies: λ^{1+σ} = (1+i)(1−i) = 2 = −1 ≠ 1 ✓. Computation matches (H8: dichotomy over all 184 codes, 0 violations).

**B. n = 1, F₉, λ = 1 (T3 regime).** g = (0 | v): C = F₉·(0|v) = V. ⟨g|g⟩ = 0 ⇒ h = C = V (dim 1). T3: Γ = (⟨g|g⟩) = 0 ⇒ rank 0 ⇒ dim h = 1 − 0 = 1 ✓. Computation matches (H8).

**C. CE1 witness hand-check (n = 1, κ = 0, F₄).** C = span{(1 | v)}. For y = (y_F | y⁰ + v y¹): ⟨(1|v) | y⟩ = y_F^σ + v(1·y¹·0 + 1·y⁰) = y_F^σ + v y⁰. So C^{⊥} = {(0 | v y¹)} = span{(0|v)}, **dim 1**; h = C ∩ C^⊥ = 0. The naive Φ-field-dual {z : z₁ + z₃ = 0} has **dim 2**. Mismatch 2 ≠ 1 confirmed by hand AND machine (N1). This is a falsification attempt on the *naive* method — it correctly FAILS, which is why Lemma (E) is load-bearing.

**D. CE2 witness hand-check (n = 1, κ = 0, F₄).** C = V = span{(0 | v)}: ⟨(0|v)|(0|v)⟩ = 0 (v² = 0 kills everything) ⇒ h = V, **dim 1**. Under the v² = v variant the v-part of the pairing becomes d¹d'¹ = 1 ≠ 0 ⇒ hull = 0. The two alphabets give different hulls at n = 1 — hand-verified. The machine N2/N3 witness over the full 44³ family (n = 3, λ = 1, κ = 1) is recorded in `CT1_INDEPENDENT_VERIFICATION.md` (components (0, 0, span{(0,0,1)}), k = 1: correct hull dim 1 vs v²=v hull 0). **Prop (N) transport** (h(g·V, λ, ν) = g·h(V, λ)) is separately verified by the G1–G15 grid and re-confirmed structurally in char 3 (hostile H5/H6); the exact F₄ transport instance is the CE2 block of `CT1_COUNTEREXAMPLES_AND_LIMITATIONS.md`.

---

## 4. Smallest explicit cases enumerated (search scope)

- n = 1, F₉: ALL 184 subspaces — full brute force pair enumeration (81-element code spaces; every pair checked).
- n = 2, F₉: ALL 13,287 codes in the dichotomy regime (complete S-module census over F₈₁-subspaces); ALL 33,856 codes in the T3 regime (complete triples-of-subspaces census via idempotents).
- n = 3, F₄ (Phase 1A): all 85,184 codes (complete triples census), 2,000 brute-forced.
- Non-semisimple: n = 2 F₄ (Phase 1A), n = 3 F₉ (x−1)³ (hostile H9).
- m = 3 (σ ≠ σ^{−1}): F₈, n ∈ {2,3,4}, three λ values, 180 random pairs for the adjoint identity + dual-closure probes.
- NOT covered: n ≥ 4 exhaustive (computationally infeasible; sampled only), q ≥ 16, κ ≥ 2. **No claim of universal verification.**

---

## 5. Weakest repairs needed

None for the theorems. Two presentation repairs for the manuscript:
1. State explicitly that ν is the wrap given by the formula; do not claim uniqueness (wrap-blindness, §2).
2. C1 equations: state their F-linearity via the pairing-restriction system (see DIMENSION FORMULA AUDIT §3).

---

## 6. Verdict on falsification

No CT1 central claim was falsified within the stated search scope. The two hostile-test failures encountered during development were both harness artifacts (my tuple-layout bug in H10; an unclaimed-uniqueness expectation in H4), each diagnosed and documented above — neither is a defect of CT1. The σ^{−1}-wrap (the single most error-prone step) survives the strongest available refutation test (SWAP TEST in F₈).

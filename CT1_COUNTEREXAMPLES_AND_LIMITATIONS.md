# CT1_COUNTEREXAMPLES_AND_LIMITATIONS

Counterexamples near the boundaries of CT1's hypotheses, and the exact limitations of what is proved. Every counterexample is computed explicitly (analytically here; machine-checked in `ct1_verification.py`, exhibits in `CT1_INDEPENDENT_VERIFICATION.md`). Date 2026-12-22.

---

## 1. CE1 — the naive intertwinement is false (why Lemma (E) is load-bearing)

**Claim tested:** "Φ(C^{⊥κ}) equals the standard κ-dual of Φ(C) ⊆ 𝔽_q^{3n} w.r.t. Σ x¹y¹^σ + x²y²^σ + x³y³^σ" (the field-style reduction).

**Smallest counterexample.** n = 1, κ = 0, F = 𝔽_q (any q), C = span_F{(1 | v)} ⊆ M = F × D (this C is λ-QT for every λ since T_λ is a scalar). Then:

- True dual (locked definitions): y = (y_F | y⁰ + v y¹) ∈ C^{⊥κ} ⟺ ∀t: t·y_F = 0 (φ₁), 0 = 0 (φ₂), t·y⁰ = 0 (φ₃) ⟹ y_F = 0, y⁰ = 0. So C^{⊥κ} = span{(0 | v)}, **dim 1**, and h_κ(C) = 0.
- Naive: Φ(C) = span{(1,0,1)}; standard dual = {z : z₁ + z₃ = 0}, **dim 2**.

dim mismatch 2 ≠ 1. Failure cause: over v² = 0 the v-part of the pairing is d⁰d'¹ + d¹d'⁰ (no d¹d'¹ term), so the third coordinate pair behaves asymmetrically. **Any hull computation that pushes the code through Φ and applies a field-code dual is invalid over this alphabet.** (Machine test N1.)

## 2. CE2 — the coupling form is indispensable (dropping/replacing φ₃ changes hulls)

**Claim tested:** "one may replace φ₃ = ⟨x²,y³⟩_σ + ⟨x³,y²⟩_σ by φ₃' = ⟨x³,y³⟩_σ (the v² = v split form) without changing hulls."

**Analytic witness family.** Take n = 1, κ = 0, and C = span{(0 | v)} = V (pure-nilpotent). With the correct form: V is totally isotropic (v² = 0 kills everything), so h = V, dim 1. With φ₃': ⟨(0|v),(0|v)⟩' has v-part d¹d'¹ = 1 ≠ 0, so V ∩ V^{⊥'} = 0, hull dim 0. The two forms give different hulls already at n = 1.

**General phenomenon:** machine test N2/N3 searches the exhaustive family (n = 3, λ = 1, κ = 1, all 44³ codes) for the smallest code where the v² = v variant gives a hull different from the correct one; the first witness is recorded in `CT1_INDEPENDENT_VERIFICATION.md` with its exact hull dimensions. Consequence: the v² = 0 and v² = v alphabets are NOT interchangeable for hull theory; the project's change from Phase 0B (v² = v) to Phase 1A (v² = 0) is mathematically consequential, as the change audit in `PHASE_1A_DEFINITIONS_LOCK.md` §0 states.

## 3. CE3 — sharpness of the self-dual-constant hypothesis (T2 boundary)

λ^{1+σ^{−1}} = 1 in (T3) cannot be relaxed to "λ arbitrary": (T2) proves that outside this condition non-separable hulls are **exactly zero**, so no dimension/generator theory à la (T3) exists there (the formula would return dim 0 universally). Explicit boundary data (machine-checked, Set C):

- F = 𝔽₄, n = 3, κ = 0, λ = ω (λ² = ω² ≠ 1): exhaustive over all 8324 λ-QT codes: every hull is 0 or V; every non-separable code has hull 0; every hull = V case has C = A₀ × V. **This is the proof that (T3)'s hypothesis is sharp.**
- Same parameters with κ = 1 (σ = squaring): λ^{1+σ} = λ³ = 1 — (T3) applies (Set D checks).

## 4. CE4 — the naive CRT componentwise decomposition fails

**Claim tested:** "h = ⊕_j h^{(j)} with h^{(j)} the radical of the pairing restricted to the j-th CRT component of C."

**Why false (analytic):** the coefficient pairing is [x^{n−1}](u·w^†) with w^† = x^{n−1}w^σ(x^{−1}); the map w ↦ w^† exchanges each irreducible factor f_j of x^n−λ with its σ-reciprocal partner f_{j*}. So components j and j* pair with each other; the radical does not split along the CRT decomposition of C. (Exhibited computationally in `CT1_INDEPENDENT_VERIFICATION.md` test C3.) Hence (T3e) explicitly declines a closed form for the component ranks of h.

## 5. Boundary / hypothesis-failure register

| Boundary | Status | Evidence |
|---|---|---|
| m = 1 (σ trivial) | theorem survives but κ-Galois = Euclidean; novelty collapses | definitions lock R1 |
| p \| n (non-semisimple S, e.g. n = 2 over 𝔽₄) | (T3a–d) claimed and machine-tested (Set E: 300 random S-modules, formula and brute force); **(T3e) module classification NOT claimed** | Set E |
| codes not F-linear (merely additive) | not claimed; Lemma (E) survives but the rank formula needs F-linearity | definitions lock R5 |
| C not free over S | allowed in (T3b–c); (C1) is the free rank-1 slice only | theorem R6 |
| 2κ ≡ 0 (mod m) | never used in CT1 | proof register |
| λ = ν but λ^{1+σ^{−1}} = 1 fails | impossible (ν = λ ⟺ λ^{1+σ^{−1}} = 1) | T1 |
| hull = whole ambient | impossible for proper C (total isotropy) | T0b |

## 6. Limitations (exact; no overclaim)

1. **(T3b) is a Gram-radical formula, not a Shukla-style closed normal-form.** Converting it to degree/gcd closed forms for general (non-1-generator) codes over the dual-number alphabet is Phase-1B material at the earliest.
2. **(T3e) stops at the semisimple case.** For p | n the free/weakly-free/non-free classification is not proved (the formula (T3b) still holds and is tested).
3. **Component ranks of h have no closed form** (CE4).
4. **Literature clearance is incomplete:** 4 paywalled PDFs and MathSciNet (see `CT1_PRIOR_WORK_COMPARISON.md` §9). If one of them secretly contains κ-Galois hull theory over dual numbers, N1–N3 lose priority — flagged as the standing risk.
5. **Computation is verification only:** every counterexample above is proved analytically; the machine runs reproduce them and search exhaustively where affordable.

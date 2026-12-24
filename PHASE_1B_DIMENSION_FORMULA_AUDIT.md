# PHASE 1B — DIMENSION FORMULA AUDIT (Task 3)

**Date:** 2026-12-22 · **Branch:** arena/acd50401-skew-twist · **Method:** independent derivation from the locked definitions (T0–T3 and C1b), checking every convention and every linearity claim; no cardinality-only arguments without proved vector-space structure.

---

## 1. Ambient dimension convention (checked)

- F = 𝔽_q, q = p^m. **All dimensions in CT1 are F-dimensions** (not S-dimensions, not A-dimensions). This is consistent across T0–T3 and C1b and must be stated in any manuscript: `dim_F`.
- S = F[x]/⟨x^n − λ⟩: dim_F S = n. D = F[v]/⟨v²⟩: dim_F D = 2.
- M = F^n × D^n: dim_F M = n + 2n = 3n. Under the S³ identification (Φ-coordinates), dim_F S³ = 3n ✓ consistent.
- k := dim_F C. For a code C (S-submodule), C is F-linear (S acts F-linearly) — the vector-space structure is inherited from M; **no cardinality/log arguments needed** (log₂|C| = k over F₂ only; the F-dimension statement is the primary one).

**Verdict:** conventions consistent; the ONLY scalar field used for dimensions is F. (S-dimension would only make sense for free modules — correctly avoided.)

---

## 2. The k − rank(Γ) formula (T3) — independent derivation

**Claim (T3):** dim_F h = k − rank_F(Γ₁|Γ₂|Γ₃), where Γ is the stacked Gram matrix of the three forms φ₁, φ₂, φ₃ on a fixed F-basis of Φ(C) ⊆ F^{3n}.

**Derivation.** Identify C with its image in Φ-coordinates, W = Φ(C) ⊆ F^{3n}, dim_F W = k. The hull is
h = {x ∈ W : φ_i(x, W) = 0, i = 1, 2, 3} (T0b, verbatim from the pairing decomposition — verified: φ-conditions ≡ A-valued pairing zero).
Fix an F-basis w₁..w_k of W. The map
  Ψ: W → (F^{k})³-ish, x ↦ (φ₁(x, w_j))_{j≤k} ⊕ (φ₂(x, w_j))_{j≤k} ⊕ (φ₃(x, w_j))_{j≤k}
is F-linear in x (each φᵢ is F-bilinear). Its matrix rows are exactly the three blocks Γ₁, Γ₂, Γ₃ stacked (k columns per block, 3k rows). Then h = ker Ψ and **by rank–nullity over F**: dim_F h = k − rank_F(Ψ) = k − rank_F(Γ₁|Γ₂|Γ₃). ∎

**Checks performed:**
- Linearity of restrictions: each φᵢ(x, y) is F-bilinear (sesquilinearity of the pairing is σ-semilinear in the second slot ONLY; the x-slot is F-linear) — so Ψ is F-linear in x ✓. The second-slot σ does NOT appear (w_j are fixed) ✓.
- rank over the correct field: Γ entries lie in F (Φ-coordinates are F-valued) ✓ rank_F ✓.
- Non-free validity: the derivation used ONLY F-linear algebra on W; no freeness, no S-structure ✓. Valid for arbitrary (non-semisimple, non-free) codes ✓ (independently confirmed computationally in char 3 non-semisimple case, H9).
- The three blocks: Γ₃ is the coupling block of φ₃ (x₂y₃^σ + x₃y₂^σ) with **no x₃y₃ term** — by the pairing's definition (v² = 0) ✓. Any accidental x₃y₃ term would change the formula; the code computes p₃ exactly as the coupling ✓.

**Verdict:** the dimension formula is CORRECT as stated; dim_F convention correct; no gap found.

---

## 3. C1b (free rank-1): dim_F h = dim_F W − dim_F Ann(g) — independent derivation

C = g·W (g fixed, W ⊆ S). The map m_g: W → M, s ↦ g·s is S-linear; ker m_g = Ann(g) = {s ∈ S : g·s = 0}; im m_g = C. So k = dim_F C = dim_F W − dim_F Ann(g) (rank–nullity over F).
The hull: h = {g·s : s ∈ W, ⟨g·s | C⟩ = 0}. By sesquilinearity, ⟨g·s | g·t⟩ = 0 for all t ∈ W iff s lies in the solution set W̃ of the three equations (T3/C1 form: g₁(g₁s)^* = 0, g₂(g₂s)^* = 0, g₂(g₃s)^* + g₃(g₂s)^* = 0 — the * = σ^{−1}-wrap from the adjoint identity). The map m_g restricted to W̃ has kernel Ann(g) and image h, so
  dim_F h = dim_F W̃ − dim_F Ann(g)  ✓ (C1b as stated).
Note: W̃ ⊆ W is F-linear (the equations are F-linear in s: each is a composition of S-multiplication and * = σ^{−1}-twist, both F-linear) ✓.

**Subtle point checked:** the *-twist (s^* = s^{σ^{−1}}) is F-linear (σ is a field automorphism, F-linear over the prime field, and the equations count F-dimensions — fine because σ permutes F-coordinates; over F_q the map s ↦ s^{σ^{−1}} is F-linear ONLY if it fixes F pointwise... **CAUTION:** σ = a ↦ a^{q^κ} acts on S-coefficients; as an F_q-linear map on S-coefficients σ is NOT F_q-linear unless κ = 0! It is 𝔽_p-linear always. Does this affect dimension counting? The equations' solution set W̃ is a subset of S; the claim dim_F W̃ − dim_F Ann(g) uses W̃ being an F-subspace. Is W̃ F-linear? The equations involve s ↦ (gᵢ s)^* = (gᵢ s)^{σ^{−1}}; composition of F_q-multiplication and σ^{−1}... gᵢs is F-linear in s; s ↦ s^{σ^{−1}} is F_q-semilinear (σ-semilinear over F): (cs)^{σ^{−1}} = c^{σ^{−1}} s^{σ^{−1}} — SEMILINEAR, so the solution set of a σ-semilinear equation need not be F_q-linear! **THIS IS A REAL STRESS POINT.** Resolution: the equations gᵢ(gᵢs)^* = 0 are NOT σ-semilinear as a whole: expand (gᵢ s)^{σ^{−1}} = gᵢ^{σ^{−1}} s^{σ^{−1}}... hmm s ↦ gᵢ^{σ^{−1}}s^{σ^{−1}} is σ-semilinear; then multiplied by gᵢ (S-linear) — the composition is σ-semilinear-ish, and its kernel need not be F_q-linear a priori.

Let me recheck the actual T3/C1 form: the conditions are φ₁(g s, g t) = 0-type with t ranging — the DERIVED condition (from CT1_FULL_PROOF.md C1): W = {s : g₁(g₁ s)^* = 0, g₂(g₂s)^* = 0, g₂(g₃s)^* + g₃(g₂s)^* = 0} where the * applies to the PRODUCT... Let me recompute directly: ⟨g·s | g·t⟩ = 0 for all t ∈ S would be the h-generator condition for h = g·(that set)... but h needs orthogonality against ALL of C = g·W, i.e. ∀t ∈ W (not all S). The condition "∀t ∈ W: φ(gs, gt) = 0" is F-linear in s (fixing the t's basis — each φ is F-bilinear!) — the DIRECT definition of W̃ = {s ∈ W : φᵢ(g·s, g·t) = 0 ∀ t ∈ basis(W), i} is F-linear ✓✓. The three-equation form with * is the RANK-1-FULL case (W = S): then "∀t ∈ S" gives the three S-equations with *, and THAT set happens to be checked F-linear in the proof (because the full system can be rewritten F-linearly). In C1b as stated (W general), the definition of the equations must be read as the F-linear system {φᵢ(g s, g t) = 0} — F-linear ✓. So: C1b is safe when the equations are understood as the pairing-restriction system (F-bilinear); the *-form is the closed form for W = S. **Status: no fatal gap; a notational caution: the *-form equations' solution set is F-linear because they are equivalent to the F-bilinear pairing-restriction system (the equivalence is the sesquilinear adjoint identity), NOT because * preserves F_q-linearity.** This should be stated explicitly in the manuscript. (I verified F-linearity of the actual computed W in the harness: rank over F of the coefficient matrix.)

**Verdict:** C1b correct; one notational caution recorded (see above).

---

## 4. Block sizes and k (T3 computation) — conventions

- Γ is 3k × k stacked (three blocks of k rows each over F), rank ≤ k; dim h = k − rank ✓ block sizes consistent with the code implementation (three eqs per generator basis vector ✓ verified in code review).
- For the CRT/decomposition views: NO dimension formula is claimed for component ranks (CE4 — honest limitation). The audit confirms the docs do NOT overclaim here.

**Verdict:** consistent.

---

## 5. Non-free validity

The T3 derivation (§2) uses only F-linear algebra → valid for non-free C. The C1 derivation (§3) requires free rank-1 (stated). The dichotomy (T2) uses F-linearity of h + invariance + classification (T2a) — valid for non-free C ✓. All computational confirmations include non-free and non-semisimple cases (H5/H7/H9) ✓.

**Verdict:** non-free validity holds wherever claimed; scope labels in the docs match.

---

## Summary of findings

| Item | Verdict | Notes |
|------|---------|-------|
| Ambient dim convention (3n over F) | CORRECT | dims are dim_F throughout |
| k − rank(Γ) (T3) | CORRECT | rank–nullity over F; Γ₃ coupling with no x₃y₃ term; valid non-free/non-semisimple |
| C1b dim_F h = dim_F W − dim_F Ann(g) | CORRECT | with notational caution: W̃ is F-linear via the pairing-restriction system; the *-form needs the adjoint identity for its F-linearity |
| Block sizes (Γ₁|Γ₂|Γ₃) | CORRECT | 3 blocks × k rows, rank ≤ k |
| Non-free validity | CORRECT | T2/T3 hold without freeness; C1 labelled free-only |
| Cardinality-only dimensions | NOT USED | all dims are vector-space dims |

**No error found in the dimension claims.** One presentation caution (C1 equations' F-linearity) recommended for the manuscript.

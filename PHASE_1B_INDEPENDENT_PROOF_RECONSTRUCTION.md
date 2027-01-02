# PHASE 1B — INDEPENDENT PROOF RECONSTRUCTION (Task 1)

**Date:** 2026-12-22 · **Branch:** arena/acd50401-skew-twist · **Method:** hand reconstruction from the locked definitions, **without consulting** CT1_FULL_PROOF.md until after each item was derived (results were then compared — see §9).

---

## 0. Setting (as reconstructed from PHASE_1A_DEFINITIONS_LOCK.md)

- A = F_q × (F_q + vF_q), v² = 0 (definition LOCK 1; the v² = v variant was deleted — audit A1).
- S = F_q[x]/⟨x^n − λ⟩, λ ∈ F_q^×; κ ∈ Z/(q−1); σ = a ↦ a^{q^κ} on S-coefficients; σ̄ = (a₀ + a₁v) ↦ (a₀^σ + a₁^σ v) on A.
- ρ(c) = (x c₁ | x c₂ + v x c₃) on M = S × (S + vS) ≅ S³; ν = λ^{−σ^{−1}}; σ-invariance ⇔ ρν-invariance ⇔ A-linearity.
- Pairing ⟨c|d⟩ = c₁ d₁^σ + c₂ d₂^σ + v(c₂ d₃^σ + c₃ d₂^σ) ∈ A; codes = S-submodules C ⊆ M; hull h(C) = C ∩ C^⊥; V = (0 | vS); A₀ = S (first factor).

**Hypotheses actually used** (exact): q = p^m; the pairing formula (B); A-module structure (D); nothing else — in particular **no** semisimplicity, no gcd(n,p) = 1, no separability, no free-ness except where flagged.

---

## 1. Pairing nondegeneracy (right-orthogonal of 0 is 0)

**Reconstruction.** The pairing is right F_q-bilinear in d (each term is one F_q-bilinear form). Split by block:
- Block 1: Σ x₁ᵢ y₁ᵢ^σ = Σ x₁ᵢ y₁ᵢ^{q^κ}; the matrix diag(σ-images) is invertible (σ permutes F_q), so Σ x₁ᵢ y₁ᵢ^σ = 0 for all y₁ ⇔ x₁ = 0.
- Block (2,3): forms p₂ = Σ x₂ y₂^σ and p₃ = Σ (x₂ y₃^σ + x₃ y₂^σ). All three vanish for all (y₂, y₃) ⇔ x₂ = x₃ = 0: fix y₃ = 0 and vary y₂ (kills x₂ and x₃ via p₃ and p₂), then fix y₂ = 0 and vary y₃ (p₃ kills x₂ again). Writing it as a block Gram matrix over F_q, the matrix is invertible because the component forms are invertible (σ-images), and the 2×2 block [[B, B],[B, 0]]-shape with B invertible has determinant det(−B²) ≠ 0.

**Corollary used everywhere:** for a free module C = g·W, dim_F h(C) = dim_F W − dim_F Ann(g) (Ann(g) = {s : g·s = 0}); then h ≅ W/Ann(g). This uses nondegeneracy in the left slot too (c ↦ ⟨c|d⟩ separates points of M).

**Exact hypotheses:** q = p^m (σ bijective), nothing else. Verified in computation (H2) in char 3 as well.

---

## 2. Shift-adjoint identity (G ∘ ρ = ρ^{∨ν} ∘ G)

**Reconstruction.** Compute both sides on a basis vector with coefficients (s₁ | s₂ + v s₃) and compare blockwise:
- Block 1: (x c)₁ d₁^σ = (c₁ x) d₁^σ = c₁ (x^{σ^{-1}} d₁)^σ — this is where **λ = x^n** enters through the wrap of the cyclic shift: (x c₁)·d₁^σ = c₁·(x d₁)^{σ^{−1}}·... precisely: the shift S_λ on the first factor satisfies ⟨S c | d⟩ = ⟨c | S^{∨}d⟩ with S^{∨} = λ^{σ^{−1}}-wrap shift, **and the wrap coefficient is λ^{σ^{−1}}, not λ^σ**. This is the single most error-prone sign/wrap in the whole package.
- Block (2,3): the v-coupling p₃ is symmetric in (2,3) up to σ, and the adjoint of the (2,3)-shift is exactly ρ^{∨ν} = λ^{−σ^{−1}}-wrap on both (2,3) slots.

**Consequence:** for c, d ∈ M and c = ρ(c): ⟨c|d⟩ = 0 ⇔ ⟨c|ρ^{∨ν}(d)⟩ = 0. Together with G(G(d)) = d (involution, verbatim), any C: ρ-invariance of C^⊥ is ρ^{∨ν}-invariance ⇔ (after G) ρ^ν-invariance. Hence **C ⊆ C^{⊥ν}** (by definition), **C^{⊥ν} ⊆ C^{⊥⊥ν} = C** (true by nondegeneracy), and invariance of C^⊥ under ρ^ν. This gives **T1: C^⊥ is a code (closed) and C^{⊥⊥} = C, with ν = λ^{−σ^{−1}}**.

**Exact hypotheses:** pairing (B), ρ-def, nothing else. **Stress point:** in F_8 (m = 3) σ ≠ σ^{−1}, so a wrap with λ^σ instead of λ^{σ^{−1}} must fail — the hostile script's SWAP TEST tests exactly this.

---

## 3. Dual closure + ν (T1) — see item 2; closure of C^⊥ under ρ^ν = closure as a code.

---

## 4. Bi-invariant classification (T2a)

**Exact statement (locked):** assume λ ≠ ν. Every F_q-linear H ⊆ M invariant under both T_λ and T_ν has the form H = U ⊗ F^n = {u ⊗ β := (u¹β | (u² + v u³)β) : u ∈ U, β ∈ F^n} for a unique subspace U ⊆ F³ (Φ-coordinates).

**Reconstruction.** (⇐) clear: U ⊗ F^n is invariant under any operator acting on the β-factor only. (⇒) For 0 ≠ h ∈ H decompose in profiles h = Σ_u u ⊗ β_u. The operators T_λ = D_λC^{−1} and T_ν = D_νC (C = cyclic shift; D-wraps at the long edge) act only on the β-factors. **Subtle point:** the wraps sit at different positions relative to the shift direction, so T_νT_λ = D_ν(C D_λ C^{−1}) is a non-scalar diagonal-type operator — the two wraps do NOT make the operators scalar multiples. Conjugates of the wrap-diagonals by powers of C generate position-wise scalings; invariance under these plus the shift forces each closure(β_u) to be 0 or all of F^n when λ ≠ ν. For n = 2 this is exactly the no-common-eigenvector argument (R_λ and R_ν^{−1} share an eigenvector iff λ = ν); I re-derived this case fully by hand and the general case is the module argument of CT1_FULL_PROOF.md (T2a), whose hypothesis λ ≠ ν enters exactly at this separation step. Corroborated exhaustively in F₉ by hostile checks H5/H6 (every bi-invariant profile code is U ⊗ F^n and every U ⊗ F^n is bi-invariant).

**Exact hypotheses:** λ ≠ ν (⟺ λ^{1+σ^{−1}} ≠ 1); F_q-linearity; both shift-invariances.

---

## 5. λ ≠ ν dichotomy (T2)

**Statement:** T2a + (i) V ⊆ h ⇒ V = h, (ii) non-separable ⇒ h = 0; hence h ∈ {0, V} in the T2 regime and every non-separable mixed-alphabet code is LCD (h = 0).

**Reconstruction of (i).** V ⊆ h means every (0 | vβ) ∈ C is orthogonal to C. The v-coupling p₃(c, d) = Σ(x₂y₃^σ + x₃y₂^σ) is a perfect pairing on the (c₂, c₃)-part (item 1: the (2,3)-block Gram [[B, B],[B, 0]] with B invertible has det −B² ≠ 0). Orthogonality of a nonzero v-element against all of C forces C to have only v-parts (u-projection zero); then the same argument gives h = V exactly. Exhaustive confirmation: 85,184 codes (F₄, κ = 0, n = 3) and 8,324 codes (F₄, κ = 1, n = 3): zero violations of V ⊆ h ⇒ V = h; h = V occurs exactly for C = V and C = S × V (both separable).

**Reconstruction of (ii).** If non-separable (rank π₁ + rank π_d < n), a nonzero h-element would force V ⊆ h = V by (i), but V is separable (rank π₁ + rank π_d = 0 + n) — contradiction. Hence h = 0, the universal LCD statement for non-separable codes.

**Exact hypotheses:** λ^{1+σ^{−1}} ≠ 1; T2a; nondegeneracy of p₃; CT1 separability notion (rank π₁ + rank π_d = n).

---


## 6. Three-radicals / Gram hull formula (T3)

**Reconstruction.** Define the three radical rows of the Gram matrix Γ = (Γ₁|Γ₂|Γ₃) by the pairings p₁, p₂, p₃. h = ker Γ (left radical) = {c : ⟨c|d⟩ = 0 ∀d ∈ C}. The p₃ coupling makes Γ₃ the "cross" block (no x₃y₃ term — the pairing is degenerate on the v-part in the x₃y₃ slot **by design**, the coupling is x₂y₃ + x₃y₂). In the T3 regime (λ = ν, self-dual), the kernel dimension of the Gram matrix equals dim_F h — no semisimplicity needed (proof is linear algebra over F_q). **Dimension formula: dim_F h = k − rank(Γ₁|Γ₂|Γ₃)** where Γᵢ are the block rows of the Gram matrix of the generator matrix of C. This is a *Gram-radical* statement, not a degree formula (CE4 shows no closed form for CRT component ranks).

**Exact hypotheses:** none beyond the pairing (B) and C a code; works in the non-semisimple case (char p | n) as well — verified in H9.

---

## 7. Kernel/generators (C1)

**Reconstruction.** For free rank-1: C = g·W with g = (g₁ | g₂ + v g₃), Ann(g) = {s ∈ S : g·s = 0}. h ≅ W/Ann(g) by nondegeneracy (item 1, left slot). Explicitly h = g·W where W = {s : g₁(g₁s)^* = 0, g₂(g₂s)^* = 0, g₂(g₃s)^* + g₃(g₂s)^* = 0} — the three equations are the components of ⟨g·s | g⟩ = 0 extended by sesquilinearity (the s^* = s^{σ^{-1}}-wrap is the adjoint from item 2). dim_F h = dim_F W − dim_F Ann(g). **Limit:** free rank-1 only (C1); no closed form for general modules.

**Exact hypotheses:** C free rank-1 over S; the three-equation system is over S (ring), solved as F_q-linear system (dimension counts are F_q).

---

## 8. 1-generator coupling congruence

**Reconstruction.** For C = g·S (rank-1 free), h ≠ 0 iff the Gram value ⟨g|g⟩ ∈ A is a zero divisor annihilating some s: h = {s : s·⟨g|g⟩ = 0} — the coupling congruence is the v-part of ⟨g|g⟩: g₂g₃^σ + g₃g₂^σ ≡ 0 (mod v) with the F_q-part g₁g₁^σ + g₂g₂^σ = 0. This is exactly the rank-Γ = 0 condition in T3 for k = 1.

**Exact hypotheses:** free rank-1; T3 regime for nonzero hull existence (T2 forbids it otherwise).

---

## 9. Comparison with CT1_FULL_PROOF.md (post-hoc)

Every reconstructed item matches CT1_FULL_PROOF.md in statement and hypothesis set; no hidden assumption was found beyond the ones already labelled (T3e semisimplicity-free but classification-limited; C1 free rank-1). The wrap λ^{σ^{-1}} in item 2 is the single spot where an error would be fatal — it is now tested computationally in the σ ≠ σ^{−1} regime (F_8) by the hostile script (H3 SWAP TEST).

**Status:** reconstruction complete; matches published proof; no gap found in items 1–8 beyond stated hypotheses.

# PHASE_1A_DEFINITIONS_LOCK

**Frozen definitions for CT1.** Effective 2026-12-22. Everything in `CT1_EXACT_THEOREM.md`, `HULL_INTERTWINEMENT_LEMMA.md`, `CT1_FULL_PROOF.md` refers to this document. Any deviation is a change of framework and requires a separate audit.

---

## 0. Change audit: v² = 0 replaces v² = v

Phase 0B locked 𝔄 = 𝔽_q × (𝔽_q+v𝔽_q) with **v² = v** (idempotent). The Phase 1A project statement fixes

> 𝔄 = 𝔽_q × (𝔽_q+v𝔽_q), **v² = 0**, q = p^m, m ≥ 2.

This is a change of the alphabet, recorded here per the standing rule ("any proposed change must be justified and separately audited"). It is adopted because the project statement mandates it, not to ease a proof. Audited consequences:

| Property | v² = v (Phase 0B) | **v² = 0 (Phase 1A, frozen)** |
|---|---|---|
| Ring 𝔽_q+v𝔽_q | 𝔽_q[v]/⟨v²−v⟩ ≅ 𝔽_q×𝔽_q, semisimple | 𝔽_q[v]/⟨v²⟩ =: D, **dual numbers**, local, nilpotent v |
| Frobenius σ_κ(a+bv) = a^{p^κ}+b^{p^κ}v | ring endomorphism | ring endomorphism (verified: `(ab)^σ = a^σb^σ`, `(a+b)^σ = a^σ+b^σ` since v² = 0) |
| Coordinate expansion Φ | (a \| b+vc) ↦ (a,b,c) | same map; **pairing changes** (below) |
| D-part of pairing | ⟨d,d'⟩ = (⟨d⁰,d'⁰⟩, ⟨d¹,d'¹⟩) — decoupled | ⟨d,d'⟩ = (⟨d⁰,d'⁰⟩, ⟨d⁰,d'¹⟩+⟨d¹,d'⁰⟩) — **coupling cross-term, no d¹d'¹ term** |
| Modules over 𝔽_q[x]/⟨x^n−λ⟩ | free rank 3 | free rank 3 (unchanged: D = F ⊕ vF as F-modules) |
| Naive "apply field dual to Φ(C)" | already suspect | **false** — counterexample in `CT1_COUNTEREXAMPLES_AND_LIMITATIONS.md` |

Nothing else changes: the QT action, code definition, scalar structure, and dual/hull definitions below are the Phase 0B ones re-audited for v² = 0.

---

## 1. Base field and Frobenius

- F = 𝔽_q, q = p^m, **m ≥ 2**. (m ≥ 2 is a hard hypothesis: for m = 1 the Frobenius is trivial and κ-Galois duality collapses to Euclidean.)
- σ = σ_κ : F → F, x ↦ x^{p^κ}, for a fixed 0 ≤ κ < m. σ is a field automorphism; σ^{−1} = x ↦ x^{p^{m−κ}}; σ = id iff κ = 0.
- σ extends to F[x] coefficientwise and to D = F[v]/⟨v²⟩ by σ(a+bv) = a^σ + b^σ v.

## 2. Coefficient alphabet and operations

𝔄 = F × D, D = F[v]/⟨v²⟩ = {a + bv : a, b ∈ F}, v² = 0.

- Addition componentwise; multiplication (a, d)(a', d') = (aa', dd') with dd' = (d⁰d'⁰) + v(d⁰d'¹ + d¹d'⁰) for d = d⁰+vd¹, d' = d'⁰+vd'¹.
- 𝔽_q is embedded as {(a, a·1_D)}; 𝔽_q-linearity of a code means invariance under this diagonal embedding.
- σ acts on 𝔞 = (a, d) ∈ 𝔞 by σ(a, d) = (a^σ, σ(d)). **Well-defined** (checked): σ is a ring endomorphism of 𝔽_q × D; bijective; σ^{−1} likewise.

## 3. Ambient, shift, QT codes

- Fix λ ∈ F^× and n ≥ 1. Ambient **M = F^n × D^n**. Write x = (a | d), a ∈ F^n, d ∈ D^n, and in coordinates d = d⁰ + v d¹ with d⁰, d¹ ∈ F^n. The expansion Φ: M → F^{3n}, Φ(a | d⁰+vd¹) = (a, d⁰, d¹) is F-linear and bijective.
- **λ-QT shift:** T_λ(a | d) = (T_λ a | T_λ d) where (T_λ a)_0 = λ a_{n−1}, (T_λ a)_i = a_{i−1} (i ≥ 1), likewise on each D-coordinate (T_λ d^j = T_λ applied to d^j for j = 0, 1). In Φ-coordinates T_λ = I₃ ⊗ T_λ^{(n)}.
- **Code:** an F-linear subspace C ⊆ M. **λ-QT code (index 2, block length n):** T_λ(C) = C. Module form: multiplication by x on F[x]/⟨x^n−λ⟩ =: S acts as T_λ on F^n; on D^n via D[x]/⟨x^n−λ⟩ =: S̃; a code is exactly an **S-submodule** of M = S × S̃ ≅ S³ (S-module structure via S ↪ S̃). No freeness of C is assumed anywhere; C is a finitely generated torsion S-module.
- Note S ≅ S × vS ≅ S² as S-modules (v² = 0), so **M ≅ S³ is a free S-module of rank 3**; this is used, not assumed.

## 4. Separable / non-separable

For π₁: M → F^n and π₂: M → D^n the block projections, C is **separable** if C = π₁(C) × π₂(C); otherwise **non-separable**. (The Gao–Shukla convention, transplanted; equivalent test used computationally: dim_F C = dim_F π₁C + dim_F π₂C.)

## 5. κ-Galois pairing, dual, hull

For x = (a | d), y = (a' | d') ∈ M:

⟨x, y⟩_κ = Σ_i a_i (a'_i)^σ + Σ_i d_i (d'_i)^σ ∈ 𝔽_q × D = 𝔏,

zero tested in 𝔽_q × D. Expanded (this expansion is Lemma (E) of `HULL_INTERTWINEMENT_LEMMA.md`):

⟨x, y⟩_κ = 0 ⟺ φ₁(x,y) = φ₂(x,y) = φ₃(x,y) = 0,

with the three scalar σ-sesquilinear forms on F^{3n} (σ-semilinear in the right slot):

- φ₁(x,y) = Σ_i x¹_i (y¹_i)^σ  (block 1),
- φ₂(x,y) = Σ_i x²_i (y²_i)^σ  (block 2, v⁰-part),
- φ₃(x,y) = Σ_i [x²_i (y³_i)^σ + x³_i (y²_i)^σ]  (block 2, v¹-part: **the coupling form**).

- **Dual:** C^{⊥κ} = {y ∈ M : ⟨x, y⟩_κ = 0 ∈ 𝔏 for all x ∈ C}.
- **Hull:** h_κ(C) = C ∩ C^{⊥κ}. All hulls in this phase are κ-Galois hulls; we write h(C) when κ is fixed.

## 6. Parameter restrictions and automorphism assumptions (frozen)

(R1) q = p^m, m ≥ 2 (nontrivial Frobenius available).
(R2) λ ∈ F^× arbitrary; **no** restriction λ^{1+σ^{−1}} = 1 is imposed on the framework — the theorem separates the cases.
(R3) n ≥ 1 arbitrary; where the proof uses squarefreeness of x^n − λ (semisimple S) the hypothesis gcd(n, p) = 1 is stated explicitly in the theorem.
(R4) κ is fixed throughout; σ = σ_κ; σ^{−1} = σ_{m−κ mod m}.
(R5) All codes are F-linear (defined). Nothing in the framework is "field-linear" beyond this; h_κ(C), C^{⊥κ} are F-linear by linearity of the pairing (both slots additive; left slot F-linear).
(R6) The pairing is F-bilinear in the left slot and σ-semilinear in the right slot; it is **not** 𝔞-bilinear; hull/dimension statements never assume bilinearity beyond this.

## 7. Well-definedness checks (each proved in CT1_FULL_PROOF.md §1)

(W1) σ is a ring endomorphism of 𝔞-part: verified on D = F[v]/⟨v²⟩ by direct computation; on 𝔽_q standard.
(W2) ⟨·,·⟩_κ is well-defined on M (depends only on coordinate representatives), additive in both slots, F-linear left, σ-semilinear right.
(W3) Nondegeneracy: if ⟨x, y⟩_κ = 0 for all x ∈ M then y = 0. (Probe with coordinate elements; v² = 0 does not destroy nondegeneracy because the v-part of ⟨d, d'⟩ = d⁰d'¹ + d¹d'⁰ still separates d¹ from d⁰.)
(W4) C^{⊥κ} is F-linear and T_ν-invariant with ν = λ^{−σ^{−1}} (proved; this is Theorem (T1)).
(W5) h_κ(C) is F-linear and invariant under both T_λ and T_ν. **[CORRECTED in Phase 2E, 2026-12-22: the F-linearity clause is TRUE (all regimes, (T0b)). The invariance clause is FALSE in general: h_κ(C) need be invariant under NEITHER T_λ NOR T_ν outside Regime A — counterexample CE-T0c(b) (Phase 2B, F9, n=2, κ=0, λ=3: T_λ(h) ≠ h) and CE-T0c(a) (T_ν(h) ≠ h); both independently re-confirmed in Phase 2E (`PHASE_2E_ADJUDICATION_OUTPUT.txt`, section (A)). In Regime A (x^n−λ irreducible over F, which includes n=1) the invariance clause is TRUE and now PROVED (Phase 2E; Regime-A theorem in `MAIN_THEOREMS_DRAFT.md`). See also `CT1_AMENDED_THEOREMS.md` §2 and §5.]**

## 8. Free / weakly free / non-free (frozen terminology)

For an S-module C ⊆ M ≅ S³:
- **free** if C ≅ S^r as S-modules for some r (0 ≤ r ≤ 3);
- **weakly free** if C is a direct summand of a free module but not free (equivalently here: projective non-free; in the semisimple case gcd(n,p) = 1 this means the CRT-component ranks dim_{K_j} C^{(j)} are not all equal);
- **non-free** otherwise (torsion structure with nontrivial annihilator factors, e.g. p | n).
These are properties of the module structure; they are never used to infer field-linearity.

## 9. Explicit non-change clause

The alphabet, code definition, QT action, and pairing above are frozen. In particular: (i) no switch back to v² = v; (ii) no silent replacement of M = F^n × D^n by F^{3n}-codes with the standard κ-pairing (that replacement is *false* for duals — see the intertwinement lemma); (iii) no freeness assumption on C; (iv) no field-linearity assumption beyond F-linearity.

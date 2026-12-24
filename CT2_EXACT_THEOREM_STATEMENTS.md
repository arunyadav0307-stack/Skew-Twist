# CT2 — EXACT THEOREM STATEMENTS

**Date:** 2026-12-22 · **Branch:** arena/acd50401-skew-twist · Family: non-separable mixed-alphabet λ-QT codes over 𝔄 = F_q × (F_q + vF_q), v² = 0, κ-Galois duality. All notation per `PHASE_1A_DEFINITIONS_LOCK.md`; all dimensions are **dim_F**, F = 𝔽_q, q = p^m, m ≥ 2.

---

## PART I — CT1 items recovered exactly (Task 1)

Verbatim from `CT1_EXACT_THEOREM.md`, with the Phase 2A boundary annotation [A] where the statement needs amendment (see Part III).

**(i) Dual closure and the adjoint wrap.** With ν = λ^{−σ^{−1}}: (T1) C^{⊥κ} is ν-QT: T_ν(C^{⊥κ}) = C^{⊥κ}. The shift-adjoint identity is ⟨T_λ c | d⟩ = ⟨c | S d⟩ with S = T_ν^{−1} = the wrap-**λ^{σ^{−1}}** shift (NOT λ^σ: the two differ exactly when σ ≠ σ^{−1}, tested in 𝔽₈). (C^{⊥κ})^{⊥κ} = C^{σ_{2κ}}-twisted.

**(ii) λ ≠ ν trivial-hull dichotomy (T2).** Assume λ^{1+σ^{−1}} ≠ 1 (⟺ ν ≠ λ). V := {(0 | v β) : β ∈ F^n}, dim_F V = n. **[A] The following statements are FALSE without the additional hypothesis that x^n − λ is irreducible over F (equivalently S = F[x]/⟨x^n − λ⟩ is a field).** With that hypothesis:
- (T2a) Every F-linear H ⊆ M invariant under both T_λ and T_ν has the form U ⊗ F^n = {u ⊗ β := (u¹β | (u² + v u³)β) : u ∈ U, β ∈ F^n} for a unique U ⊆ F³. (T2a itself survives without irreducibility; the failure is in applying it to h — see (iii-a).)
- (T2b) h_κ(C) ∈ {0, V}; h_κ(C) = V iff C = A₀ × V for some λ-QT code A₀ ⊆ F^n; otherwise h_κ(C) = 0.
- (T2c) If C is non-separable and λ^{1+σ^{−1}} ≠ 1 then h_κ(C) = 0 (universal LCD in that regime).

**(iii) Self-dual-constant hull dimension formula (T3b).** Assume λ^{1+σ^{−1}} = 1. dim_F h_κ(C) = k − rank_F(Γ), Γ = (Γ₁|Γ₂|Γ₃), (Γ_i)_{ab} = φ_i(b_a, b_b) for any F-basis {b_a} of Φ(C). **Phase 2A note (proved + verified): the derivation (rank–nullity over F of the Gram map) uses no regime hypothesis; the formula holds for arbitrary λ.** T3c: Φ(h) = {T·B : T ∈ Ker_F(Γ)}.

**(iv) Coupling-dependent Gram/radical description (T0b, T3d).** h_κ(C) = C ∩ C^{⊥κ} = Φ^{−1}(Rad(ΦC)) = {x ∈ C : φ_i(x, C) = 0, i = 1, 2, 3}, with the three forms of Lemma (E): φ₁(u, u') = Σ_k u_k u_k'^σ, φ₂(a, a') = Σ_k a_k a_k'^σ, φ₃((a,b),(a',b')) = Σ_k (a_k b_k'^σ + b_k a_k'^σ). 𝔄 = F × (F + vF) is a **product ring**: zero in 𝔄 = all three components vanish. (Γ₃)_{ab} = ⟨b_a², b_b³⟩_σ + ⟨b_a³, b_b²⟩_σ — the v² = 0 coupling; the term ⟨x³, y³⟩ is **absent**, the cross term is **present**.

**(v) One-generator congruence (C1).** C = g·S, g = (g₁, g₂, g₃): h_κ(C) = g·W, W = {s ∈ S : g₁(g₁s)^* = 0, g₂(g₂s)^* = 0, g₂(g₃s)^* + g₃(g₂s)^* = 0}, (h)^* = x^{n−1}h^σ(x^{−1}) mod x^n − λ; h ≅ W/Ann(g); dim_F h = dim_F W − dim_F Ann(g). The third equation is the **coupling congruence**.

**(vi) [A] T0c as stated.** "(0c) h_κ(C) is invariant under T_λ and T_ν simultaneously." **FALSE in the split-S regime** (counterexample CT2-C1 below): h is T_λ-invariant; T_ν-invariance of h fails in general. In the field-S dichotomy regime T0c holds (h ∈ {0, V}, both bi-invariant).

---

## PART II — CT2 criteria (the theorems of this phase)

Notation: k = dim_F C; Γ = (Γ₁|Γ₂|Γ₃) the stacked Gram matrix of φ₁, φ₂, φ₃ on any F-basis of Φ(C) (3k × k); the A-pairing hull h = C ∩ C^{⊥κ} = ker_F(Γ) (T0b + rank–nullity).

### CT2-T1 (κ-Galois LCD criterion) — general
C is κ-Galois LCD (h_κ(C) = {0}) **⟺ rank_F(Γ) = k** (the Gram matrix has full column rank).  
Hypotheses: none beyond the locked family (any q = p^m, m ≥ 2, any n, any λ, any κ, any module type — free, weakly free, non-free; separable or not; semisimple or not).  
Honest status: **immediate from (T3b)'s dimension formula, whose derivation is regime-independent** (rank–nullity of the F-linear map x ↦ (φ_i(x, b_j))_{i,j}); not a deep new theorem. Its content is the correct identification of the hull with the Gram radical over this alphabet (the coupling block included) and the extension of the formula beyond the self-dual-constant regime.

### CT2-T2 (κ-Galois self-orthogonality criterion) — general
C ⊆ C^{⊥κ} **⟺ Γ = 0** (all three blocks vanish on C × C; equivalently φ_i(b_a, b_b) = 0 for all i and all basis pairs).  
Hypotheses: as CT2-T1. Status: **elementary (bilinearity of the forms); stated for completeness, not oversold.**  
Structural consequences (proved in CT2_FULL_PROOFS.md §3):  
(a) Every code C = v·W with W ⊆ S an S-submodule (ideal) is self-orthogonal, in every characteristic and both regimes.  
(b) If x^n − λ is irreducible and λ^{1+σ^{−1}} ≠ 1: C self-orthogonal ⟺ C ∈ {0, V}.  
(c) In char 2 with p | n there exist additional self-orthogonal codes not contained in V (hand example CT2-C4); in char ≠ 2 no such code occurs in the tested scope. So (b) has no analogue outside field-S; the criterion Γ = 0 is the correct general statement.

### CT2-T3 (κ-Galois self-duality) — criterion + existence analysis
C = C^{⊥κ} **⟺ Γ = 0 and 2k = 3n**. (From CT2-T2 and nondegeneracy: dim C + dim C^⊥ = 3n. [PROOF COMPLETED in Phase 3, 2026-12-22 — correction S11: the implication 'nondegenerate ⟹ dim_F C^{⊥κ} = 3n − dim_F C' is not immediate from the nondegeneracy statement alone; a complete proof requires the σ-substitution z = Φ(y)^σ, nondegeneracy of the F-bilinear coupling form B, and finiteness of F. The statement is TRUE; the complete proof is supplied in the manuscript, Lemma 3.4 (manuscript_core_sections_2-4.tex). No statement changes; only the proof obligation is discharged.])  
Existence: **no κ-Galois self-dual code exists in the field-S dichotomy regime** (self-orthogonal ⊆ {0, V}, dim ≤ n < 3n/2). In general: none exists in any tested parameter set (full censuses at n = 2 over 𝔽₉: max self-orthogonal dim = 2 < 3; 2,000 random modules over n = 2, 3, 4 in 8 regimes; Phase 1A's 85,184-code census has 3n/2 = 4.5 ∉ ℤ). **A general nonexistence proof is NOT claimed; the framework admits self-dual codes only if some S-module reaches totally-isotropic dimension 3n/2 — open in general.**

### CT2-C1 (one-generator specializations) — free rank-1
For C = g·S with h = g·W as in (v):
- **LCD ⟺ W = Ann(g)** (since Ann(g) ⊆ W and dim_F h = dim_F W − dim_F Ann(g)); explicitly: the three congruences g₁(g₁s)^* = 0, g₂(g₂s)^* = 0, g₂(g₃s)^* + g₃(g₂s)^* = 0 admit only solutions s ∈ Ann(g).
- **Self-orthogonal ⟺ Γ(g·S) = 0**, which for rank-1 reads: φ_i(g, g·x^m) = 0 for all m = 0..n−1, i = 1, 2, 3 — i.e. the position-summed conditions including the **coupling congruence** Σ_k (g₂)_k ((g₃)_{k+m})^σ + (g₃)_k ((g₂)_{k+m})^σ = 0 (mod x^n − λ wrap) for all m.
- **Self-dual: impossible.** dim_F g·S ≤ n < 3n/2 for every n ≥ 1, so no self-dual code exists in the one-generator family (proved).

### CT2-D1 (dichotomy-regime LCD corollary) — field-S, λ ≠ ν
If x^n − λ is irreducible and λ^{1+σ^{−1}} ≠ 1: **C is LCD ⟺ C ≠ A₀ × V for every λ-QT code A₀ ⊆ F^n**; and self-orthogonal ⟺ C ∈ {0, V}. (Direct specialization of repaired T2b; this is the field-S case of the dichotomy and holds with the exact hypothesis stated.)

---

## PART III — boundary and repair register (from Phase 2A)

- **[A-1]** T2b/T2c/T0c require the hypothesis "x^n − λ irreducible over F" (equivalently S a field). Counterexamples CT2-C1/C2/C3 (smallest: n = 2, 𝔽₉, κ = 0, λ = 3, C = v·e₁S with e₁ = 2 + 4x). Census evidence: 80 T2b-violations and 64 T2c-violations among all 33,856 codes in the split-S dichotomy regime; 0 among 13,287 in the field-S regime (same n, q, κ). The failing proof step is T0c: h = C ∩ C^⊥ is the intersection of a λ-invariant and a ν-invariant set, which is not bi-invariant in general.
- **[A-2]** T0b, T3b, T3c, T1, C1 stand as stated (re-verified in Phase 2A across all regimes).
- **[A-3]** The wording "h invariant under T_λ and T_ν" (T0c) must be weakened to "h is T_λ-invariant" outside field-S.

---

## Verification

`CT2_INDEPENDENT_VERIFICATION.py` (fresh code base; 20/20 groups PASS; `CT2_INDEPENDENT_VERIFICATION_OUTPUT.txt`): hand example; 8 regimes × 120 random modules (char 2 and 3; λ = ν and λ ≠ ν; semisimple and not); full dichotomy censuses 33,856 (split-S) + 13,287 (field-S); self-dual searches; 200 one-generator codes; self-orthogonal censuses.

# CT1_EXACT_THEOREM

**Hull-generator and hull-dimension theorem for non-separable mixed-alphabet λ-QT codes under κ-Galois duality.**
Alphabet and all notation exactly per `PHASE_1A_DEFINITIONS_LOCK.md` (v² = 0, dual numbers). Proof: `CT1_FULL_PROOF.md`. Verification: `CT1_INDEPENDENT_VERIFICATION.md`. Date 2026-12-22.

Throughout: F = 𝔽_q, q = p^m, m ≥ 2; σ = σ_κ; D = F[v]/⟨v²⟩; M = F^n × D^n ≅ S³ with S = F[x]/⟨x^n−λ⟩; C ⊆ M an F-linear λ-QT code (index 2, block length n); φ₁, φ₂, φ₃ the three forms of Lemma (E); Γ = (Γ₁|Γ₂|Γ₃) the stacked Gram matrix of the forms on a fixed F-basis of Φ(C) ⊆ F^{3n}; k = dim_F C. Write ν = λ^{−σ^{−1}} (so ν = λ iff λ^{1+σ^{−1}} = 1).

---

## Theorem (T0) — structural normalisation

(0a) M ≅ S × S̃ ≅ S³ as S-modules, S = F[x]/⟨x^n−λ⟩, free of rank 3; codes are exactly the S-submodules of M. No freeness of C is assumed or implied.
(0b) h_κ(C) = C ∩ C^{⊥κ} = Φ^{−1}(Rad(ΦC)) = {x ∈ C : φ_i(x, C) = 0, i = 1,2,3}; h_κ(C) is F-linear and **totally κ-isotropic**: ⟨x, y⟩_κ = 0 for all x, y ∈ h_κ(C).
(0c) h_κ(C) is invariant under T_λ and T_ν simultaneously.

## Theorem (T1) — dual closure

C^{⊥κ} is ν-QT: T_ν(C^{⊥κ}) = C^{⊥κ} with **ν = λ^{−σ^{−1}}**. In particular (C^{⊥κ})^{⊥κ} = C^{σ_{2κ}}-twisted, and no hypothesis on κ is needed for the closure itself.

## Theorem (T2) — trivial-hull dichotomy outside self-dual constants

Assume **λ^{1+σ^{−1}} ≠ 1** (i.e. ν ≠ λ). Put V := {(0 | v β) : β ∈ F^n} = Φ^{−1}({(0,0,β) : β ∈ F^n}), the pure-nilpotent profile code, dim_F V = n. Then:

(T2a) Every F-linear subspace H ⊆ M invariant under both T_λ and T_ν has the form **U ⊗ F^n** := {Σ_{k} (u β_k)-profile : u ∈ U, β ∈ F^n} for a unique subspace U ⊆ F³ (in Φ-coordinates: the family of profile codes). Equivalently H = {u ⊗ β := (u¹β | (u² + v u³)β) : u ∈ U, β ∈ F^n}.

(T2b) h_κ(C) ∈ {0, V}. Precisely: h_κ(C) = V occurs **iff** C = A₀ × V for some λ-QT code A₀ ⊆ F^n (in particular C is separable); otherwise h_κ(C) = 0.

(T2c) **Consequently: if C is non-separable and λ^{1+σ^{−1}} ≠ 1, then h_κ(C) = 0.** The κ-Galois hull of a non-separable mixed-alphabet λ-QT code is trivial unless λ is self-dual (λ^{1+σ^{−1}} = 1). LCD behaviour is universal in that regime.

## Theorem (T3) — hull structure and exact dimension (self-dual constants)

Assume **λ^{1+σ^{−1}} = 1** (equivalently ν = λ; includes κ = 0 with λ = ±1, the Hermitian-type cases 2κ ≡ 0 with N_{F/F^{p^κ}}(λ) = 1, and λ = 1 always when λ^{1+σ^{-1}}=1... see remark R3). Then:

(T3a) C^{⊥κ} is λ-QT and h_κ(C) = C ∩ C^{⊥κ} is an **S-submodule** of C (hence λ-QT) and totally κ-isotropic.

(T3b) **Hull dimension (exact).** dim_F h_κ(C) = k − rank_F(Γ), Γ = (Γ₁|Γ₂|Γ₃), (Γ_i)_{ab} = φ_i(b_a, b_b) for any F-basis {b_a} of Φ(C). The value is basis-independent.

(T3c) **Hull generators.** If B is the 3n × k matrix of a basis of Φ(C) and T = (t_1,…,t_k) is a row vector, then
Φ(h_κ(C)) = {T·B : T ∈ Ker_F(Γ)}, i.e. a basis of h_κ(C) is obtained by pushing a basis of the left kernel of Γ through B and Φ^{−1}. All generators are effective (linear algebra over F).

(T3d) **Coupling term.** Γ₃ carries the coupling: (Γ₃)_{ab} = ⟨b_a², b_b³⟩_σ + ⟨b_a³, b_b²⟩_σ. For the idempotent alphabet (v² = v) the third form would instead be the decoupled ⟨b_a³, b_b³⟩; over v² = 0 the term ⟨x³, y³⟩ is **absent** and the cross term is **present**. Neither may be dropped; both facts are verified by counterexamples (see `CT1_COUNTEREXAMPLES_AND_LIMITATIONS.md`).

(T3e) **Module type.** h_κ(C) ⊆ C is an S-submodule; its module type (free / weakly free / non-free per the definitions lock §8) is read off from (T3c). In the semisimple case gcd(n, p) = 1: S ≅ ∏_{j} K_j with K_j = F[x]/⟨f_j⟩, f_j | x^n−λ irreducible; C ≅ ⊕_j C^{(j)} with C^{(j)} ⊆ K_j³ a K_j-subspace; **C is S-free of rank r ⟺ dim_{K_j} C^{(j)} = r for every j; C is weakly free (projective, non-free) ⟺ the ranks dim_{K_j} C^{(j)} are not all equal; C is non-free only if p | n** (non-semisimple S). The hull's component ranks are computed from (T3b); no closed form for them is claimed in general — the coefficient pairing mixes each CRT component with its σ-reciprocal partner (exhibited in `CT1_FULL_PROOF.md` §5.4), so the hull components do not decouple along the CRT decomposition of C.

(T3f) **Non-separable case.** Nothing in (T3) requires separability; the formula applies verbatim to non-separable C (the coupling between the u-part and the v-part of C enters through the Gram matrices of C, not through an added term).

## Corollary (C1) — closed form for 1-generator codes (the Gao/Shukla-style slice)

Let C = g·S := {(g₁ s, g₂ s, g₃ s) : s ∈ S} ⊆ S³ for some g = (g₁, g₂, g₃)ᵀ ∈ S³ (a "1-generator" code; every such C is λ-QT and free of rank ≤ 1 over S). Let (h)^* := x^{n−1} h^σ(x^{−1}) mod x^n−λ (the σ-reciprocal, a semilinear anti-automorphism of S up to the unit x^{n−1}). Then:

(C1a) C^{⊥κ} = {y ∈ S³ : g₁ (y¹)^* = 0, g₂ (y²)^* = 0, g₂ (y³)^* + g₃ (y²)^* = 0 in S}.

(C1b) h_κ(C) = g·W where W := {s ∈ S : g₁ (g₁ s)^* = 0, g₂ (g₂ s)^* = 0, g₂ (g₃ s)^* + g₃ (g₂ s)^* = 0} is an S-submodule of S; the map s ↦ g s has kernel Ann(g) = Ann(g₁) ∩ Ann(g₂) ∩ Ann(g₃) ⊆ W, so h_κ(C) ≅ W/Ann(g) and **dim_F h_κ(C) = dim_F W − dim_F Ann(g)**; generators of h_κ(C) are g·(generators of W) modulo Ann(g).

(C1c) Ann(g_i) = ⟨f/ gcd(f, g_i)⟩ in S, so the first two conditions are ideal-membership conditions s ∈ (g₁)-style congruences expressible by gcds; the third condition is the **coupling congruence** and does not reduce to two independent principal hulls. When the code is separable (one of g₂, g₃ is 0 in the v-part sense) the third condition decouples and (C1b) reduces to the classical principal-ideal hull formula h = ⟨g⟩ ∩ ⟨(f/ĝ)^*⟩-style with ĝ = gcd data — matching the known Euclidean cyclic/constacyclic formulas in the field case (sanity: for D = F, σ = id, λ = 1, this is the classical reciprocal dual of ⟨g⟩).

---

## Remarks and hypothesis register (no hidden assumptions)

(R1) **m ≥ 2** is essential: for m = 1, σ = id and κ-Galois = Euclidean; the theorem still holds but the novelty collapses (documented in `CT1_PRIOR_WORK_COMPARISON.md`).
(R2) **λ^{1+σ^{−1}} = 1** is a hypothesis of (T3) only. (T0)–(T2) hold for arbitrary λ. The dichotomy (T2) shows the self-dual-constant condition is *sharp*: outside it, non-separable hulls vanish.
(R3) Examples of self-dual constants: κ = 0 ⇒ λ² = 1; 2κ ≡ 0 (mod m) ⇒ λ^{1+σ} = 1 (norm-1 condition); λ = 1 always; F₄, κ = 1: every λ ∈ F₄^× qualifies (λ³ = 1).
(R4) **gcd(n, p) = 1** is used only in (T3e) (semisimple classification). (T3a)–(T3d) hold for all n, including p | n (non-semisimple S); the non-semisimple module theory is treated in `CT1_COUNTEREXAMPLES_AND_LIMITATIONS.md` (tested at n = 2, p = 2) and is not claimed in (T3e).
(R5) The theorem is about the **κ-Galois hull over the mixed alphabet**; it does not assert field-linearity of quantum codes, EAQECC parameters, or any CT2/CT3 content.
(R6) Freeness of C is never assumed: (T3b)–(T3c) are stated for arbitrary C; (C1) is the free rank-1 slice where closed forms exist.
(R7) Total κ-isotropy of the hull (T0b) is a consequence of the definition h = C ∩ C^{⊥κ}; it is used in (T2) and is available as a sanity check in (T3).

## Relationship to the nearest existing results (precise; full comparison in `CT1_PRIOR_WORK_COMPARISON.md`)

- Shukla et al. arXiv:2611.13481 Thm 3.3: closed-form hull generators (B|0),(L|A) for **Euclidean, ℤ₂, double cyclic (two block lengths), non-separable** codes; dimension r+s−deg B−deg A. CT1 covers a different axis (mixed alphabet with nilpotent part, κ-Galois, single twist λ); (T3b) is an exact dimension formula of a different type (Gram-radical vs degree formula); (C1) is the closed-form slice of CT1 and is *not* the direct analogue of their (B|0),(L|A) — no claim of strict generalisation of their normal-form content is made.
- Taki Eldin–Solé (FFA 109:102712): κ-Galois hulls of MT codes **over fields** with GPM machinery; their framework does not cover the 𝔞-valued coupling form; (T2) is a statement about mixed-alphabet profile codes and is not contained in their theorems as far as the audited statements go.
- Gao–Wu–Fu 2023, Li–Hou–Gao–Ma–Mi 2025, Shukla et al. Discrete Math 2026, Shukla et al. AMC 2026: Euclidean hulls over ℤ₂/ℤ₄/ℤ_pℤ_p[v]-type alphabets; none treats κ-Galois duality on a dual-number alphabet with the v² = 0 coupling form (paywalled items: PARTIAL audits only — see comparison file).
- Classification of CT1: **new theorem** in (T2) (dichotomy), (T3b)–(T3d) (coupling-aware exact hull formula over 𝔞 = F × F[v]/⟨v²⟩), (C1) (closed form with coupling congruence). It is *not* claimed as a generalisation of Shukla's normal-form theorem; the free/weakly-free/non-free analysis in (T3e) is new for this alphabet.

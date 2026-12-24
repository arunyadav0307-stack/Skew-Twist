# MAIN_THEOREMS_DRAFT

**Phase 2E deliverable — the consolidated main theorem package (paper-ready statements and complete proofs; NOT the manuscript).** Date 2026-12-22. Branch `arena/acd50401-skew-twist`.

This file consolidates into ONE coherent sequence: Theorems A–G and Proposition E of `PAPER_THEOREM_STATEMENTS_DRAFT.md`, the one-generator closed form (C1a)–(C1c), the four reduction sanity-check propositions (Q7) of `PAPER_DEVELOPMENT_ROADMAP.md` §3/§9, and the Phase 2E Regime-A theorem that closes the single recorded open proof obligation (R-T0c). Redundant statements are removed; nothing is stated with generality beyond the standing assumptions of §1.

**How to read each result.** Every result carries: **Hypotheses** (restated in full — nothing beyond §1 is assumed silently), **Statement**, **Proof** (complete, not a sketch), **Dependencies** (what it uses, from this file or from the locked phase files), **Status** (proved / computationally certified / application / not claimed — computation is never used as proof anywhere in this package).

**Corrections already incorporated (binding, visible in the source files):** S1–S6 (Phase 2C/2D) and the Phase 2E corrections S7 (the (T1) adjoint identity as previously stated was FALSE — corrected in `CT1_AMENDED_THEOREMS.md` §1 and restated correctly in Theorem B below) and S8 (Lemma (†) of `CT1_FULL_PROOF.md` §6 was FALSE — corrected in place; no statement in this file uses it); the false (W5) invariance clause in `PHASE_1A_DEFINITIONS_LOCK.md` is corrected in place. The superseded proof routes are named where relevant so that nothing broken is cited. Full register: `CT1_REPAIR_REGISTER.md` (Phase 2E addendum) and §12 below.

---

## 1. Standing setting and notation (locked in `PHASE_1A_DEFINITIONS_LOCK.md`; restated here)

- F = 𝔽_q, q = p^m, m ≥ 2; κ an integer with 0 ≤ κ < m; σ = σ_κ : x ↦ x^{p^κ} (σ = id iff κ = 0).
- D = F[v]/⟨v²⟩ (dual numbers; local, v nilpotent); 𝔄 = F × D (a product ring; its zero is (0, 0)).
- M = F^n × D^n (n ≥ 1); Φ : M → F^{3n}, Φ(a | d⁰ + v d¹) = (a, d⁰, d¹), an F-linear bijection; block superscripts ¹, ², ³ denote the u-, d⁰-, d¹-blocks of Φ-images.
- For u, w ∈ F^n: ⟨u, w⟩_σ = Σ_i u_i w_i^σ.
- The κ-Galois pairing ⟨x, y⟩_κ = Σ a_i(a′_i)^σ + Σ d_i(d′_i)^σ ∈ 𝔄 (computed in the components; well defined, additive in both slots, F-linear in the left slot, σ-semilinear in the right slot, nondegenerate — (W1)–(W3), `CT1_FULL_PROOF.md` §1).
- Three scalar forms on F^{3n} (Lemma (E)): φ₁(x,y) = ⟨x¹,y¹⟩_σ, φ₂(x,y) = ⟨x²,y²⟩_σ, φ₃(x,y) = ⟨x²,y³⟩_σ + ⟨x³,y²⟩_σ (the **coupling form**; no ⟨x³,y³⟩ term exists because v² = 0).
- λ ∈ F^×; S = F[x]/⟨x^n − λ⟩; T_λ the λ-constacyclic shift acting blockwise: T_λ(a | d) = (T_λa | T_λd) on F^n and on each of d⁰, d¹ ((T_λa)_0 = λa_{n−1}, (T_λa)_i = a_{i−1}). In Φ-coordinates T_λ = I₃ ⊗ T_λ^{(n)}.
- **λ-QT code** = an F-linear subspace C ⊆ M with T_λ(C) = C; equivalently (Theorem A(a)) C is an S-submodule of M ≅ S³. k = dim_F C. **No freeness of C is ever assumed.** C is **separable** iff C = π₁C × π₂C (π₁ : M → F^n, π₂ : M → D^n the block projections); otherwise **non-separable**.
- Duality: C^{⊥κ} = {y ∈ M : ⟨c, y⟩_κ = 0 for all c ∈ C} (left slot free); h_κ(C) = C ∩ C^{⊥κ} (the κ-Galois hull). V = {(0 | vβ) : β ∈ F^n} (dim_F V = n).
- Γ = (Γ₁|Γ₂|Γ₃), (Γ_i)_{ab} = φ_i(b_a, b_b), the stacked Gram matrix on an F-basis {b_a} of Φ(C): the horizontal concatenation of the three k × k blocks, a k × 3k matrix. (Some earlier project files stack the same three blocks vertically as a 3k × k matrix; the two stackings are transposes of each other blockwise and have the same rank, so every dimension statement is unaffected — the orientation is fixed here only to make Theorem C(b) unambiguous.) ν = λ^{−σ^{−1}}.
- **Regimes** (classification by f = x^n − λ over F): **Regime A** — f irreducible over F (equivalently S is a field; n = 1 is included, linear polynomials being irreducible); **Regime B** — f squarefree and reducible (gcd(n,p)=1), S ≅ ∏_j K_j with ≥ 2 factors; **Regime C** — p | n, f has repeated roots, S not semisimple. Nothing is claimed in Regime C beyond what is explicitly stated.
- **Quantum layer (κ = 0 only, σ = id):** Ω = φ₁ + φ₂ + φ₃ (a form on F^{3n} defined in its own right); E = Φ(C) ⊆ F^N, N = 3n, k_E = dim E = k; D := E^{⊥Ω}; h := E ∩ D; Γ_Ω = (Ω(b_a,b_b)) the Ω-Gram matrix on a basis {b_a} of E; c = rank_F Γ_Ω. **[Notation note (Phase 3, 2026-12-22): the symbol D above is used both for the dual-number ring F[v]/⟨v²⟩ and for the Ω-dual of E. To remove this collision, the manuscript writes E^{⊥_Ω} for the Ω-dual throughout; all statements are unchanged.]** EAQECC notation [[N, K, d_Q; c]]_q with K the quantum logical dimension, c the number of consumed ebits (locked in `CT3_PARAMETER_CONVENTION_LOCK.md`).
- The dagger map on S (used in §6): for w = Σ_{i<n} w_i x^i (the representative of degree < n), w^† = x^{n−1} w^σ(x^{−1}) = Σ_i w_i^σ x^{n−1−i}; equivalently ⟨u,w⟩_σ = [x^{n−1}](u·w^† mod x^n − λ) (Identity (1) below). (The older files write w^* for the same map.)

Every theorem below adds its own hypotheses; where a theorem adds none, it holds for the full family above.

---

## 2. Theorem A (structure; correct pairing transport; falsity of the naive transport)

**Hypotheses.** Standing setting of §1 (any q, n ≥ 1, λ ∈ F^×, 0 ≤ κ < m); C ⊆ M F-linear.

**Statement.**
(a) M ≅ S³ as S-modules, free of rank 3, and the λ-QT codes are exactly the S-submodules of M (equivalently the T_λ-invariant F-subspaces). No freeness of C is assumed.
(b) For all x, y ∈ M: ⟨x, y⟩_κ = 0 in 𝔄 ⟺ φ₁(Φx, Φy) = 0 and φ₂(Φx, Φy) = 0 and φ₃(Φx, Φy) = 0 in F.
(c) In general Φ(C^{⊥κ}) ≠ (ΦC)^{⊥κ,std}, where the right side is the standard κ-dual of ΦC ⊆ F^{3n} with respect to the field-style form Σx¹y¹^σ + x²y²^σ + x³y³^σ. The correct intertwinement is (b) — an intertwinement of the hull (Theorem B), not of the dual.

**Proof.**
(a) Under Φ, T_λ acts as I₃ ⊗ T_λ^{(n)}; identifying each block F^n with S via the power basis (T_λ^{(n)} acts as multiplication by x on F[x]/⟨x^n − λ⟩), the action of S on each block is ordinary multiplication in S, and D[x]/⟨x^n − λ⟩ = S ⊕ vS ≅ S² as an S-module (F[x] ⊕ vF[x], the ideal ⟨x^n − λ⟩ splitting accordingly). Hence M = S × S̃ ≅ S³, free of rank 3 over S. An F-subspace C is T_λ-invariant iff it is closed under the action of every polynomial in T_λ, i.e. iff it is an S-submodule. ∎

(b) Write x = (a | d⁰ + v d¹), y = (a′ | d′⁰ + v d′¹). By definition of the pairing and σ(d′⁰ + v d′¹) = (d′⁰)^σ + v(d′¹)^σ, and using v² = 0:
⟨x, y⟩_κ = Σ_i a_i(a′_i)^σ + Σ_i [d⁰_i(d′⁰_i)^σ + v(d⁰_i(d′¹_i)^σ + d¹_i(d′⁰_i)^σ)] = (φ₁(Φx, Φy), φ₂(Φx, Φy) + v φ₃(Φx, Φy)).
An element (f, g + vh) ∈ 𝔄 vanishes iff f = g = h = 0 (𝔄 is a product ring). ∎

(c) Smallest counterexample: n = 1, any q, κ = 0, C = span_F{(1 | v)} (λ-QT for every λ, since n = 1 makes T_λ = λ·id and C is F-linear). Here Φ(1 | v) = (1, 0, 1) (u-block 1, d⁰-block 0, d¹-block 1). Let y = (y_F | y⁰ + vy¹), so Φy = (y_F, y⁰, y¹). By (b), y ∈ C^{⊥κ} ⟺ φ₁((1,0,1), (y_F,y⁰,y¹)) = 0, φ₂((1,0,1), (y_F,y⁰,y¹)) = 0, and φ₃((1,0,1), (y_F,y⁰,y¹)) = 0. Evaluating: φ₁ = ⟨1, y_F⟩ = y_F; φ₂ = ⟨0, y⁰⟩ = 0 (automatic); φ₃ = ⟨0, y¹⟩ + ⟨1, y⁰⟩ = y⁰. Hence y ∈ C^{⊥κ} ⟺ y_F = 0 and y⁰ = 0, i.e. C^{⊥κ} = {(0 | vy¹) : y¹ ∈ F} = span{(0|v)}, of dimension 1. The naive computation: ΦC = span{(1,0,1)} ⊆ F³ has standard κ-dual {z ∈ F³ : z¹ + z³ = 0}, of dimension 2 ≠ 1. Therefore Φ(C^{⊥κ}) ≠ (ΦC)^{⊥κ,std}. ∎

**Dependencies.** (W1)–(W3) of the definitions lock (well-definedness, σ a ring endomorphism, nondegeneracy). Full source: `CT1_FULL_PROOF.md` §1–§2, `HULL_INTERTWINEMENT_LEMMA.md` §3, §5 (Proposition (N), verified computationally as test N1 in `ct1_verification.py`).

**Status.** Proved, all regimes. (c) is a proved negative result (explicit counterexample).

---

## 3. Theorem B (hull = radical; total isotropy)

**Hypotheses.** Standing setting of §1; C ⊆ M F-linear.

**Statement.** h_κ(C) = C ∩ C^{⊥κ} = Φ^{−1}(Rad(ΦC)) = {x ∈ C : φ_i(x, C) = 0 for i = 1, 2, 3}, where Rad(ΦC) = ⋂_{i=1}^{3} {z ∈ ΦC : φ_i(z, ΦC) = 0}. Moreover h_κ(C) is F-linear and totally κ-isotropic (⟨x, y⟩_κ = 0 for all x, y ∈ h_κ(C)).

**Proof.** By Theorem A(b), y ∈ C^{⊥κ} ⟺ φ_i(Φc, Φy) = 0 for all c ∈ C and i = 1,2,3 ⟺ Φy ∈ ⋂_i {z : φ_i(z, ΦC) = 0}, the second slot running over ΦC since Φ is a bijection C → ΦC. Intersecting with y ∈ C and applying Φ^{−1} gives the displayed equalities. F-linearity: C and C^{⊥κ} are F-linear (the forms are F-linear in the left slot, σ-semilinear in the right; the kernel of an F-linear map is F-linear). Total isotropy: for x, y ∈ h_κ(C), y ∈ C^{⊥κ} and x ∈ C give ⟨x, y⟩_κ = 0 by definition of the dual. ∎

**Dependencies.** Theorem A(b); (W2). Source: `CT1_FULL_PROOF.md` §2 (T0b), `CT1_AMENDMENT_PROOF.md` §1.1.

**Status.** Proved, all regimes.

---

## 4. Theorem C (exact hull dimension; effective hull generators)

**Hypotheses.** Standing setting of §1; C ⊆ M an F-linear λ-QT code of dimension k; {b_a}_{a=1..k} any F-basis of Φ(C); Γ = (Γ₁|Γ₂|Γ₃) with (Γ_i)_{ab} = φ_i(b_a, b_b).

**Statement.**
(a) dim_F h_κ(C) = k − rank_F(Γ); the right side is independent of the chosen basis.
(b) If B is the 3n × k matrix whose columns are the b_a, then Φ(h_κ(C)) = {T·B : T ∈ F^{1×3n}, T·Γ = 0} — the left-kernel generators of Γ, transported by B.

**Proof.**
(a) The map L : C → F^{3k}, x ↦ (φ_i(x, b_a))_{i ∈ {1,2,3}, a ∈ {1..k}}, is F-linear (left-slot linearity of the φ_i) and ker L = h_κ(C) by Theorem B (φ_i(x, C) = 0 ⟺ φ_i(x, b_a) = 0 for all a, by left-slot F-linearity). In the basis {b_a} of C and the standard basis of F^{3k}, the matrix of L is the vertical stacking of the transposed blocks (Γ_i)ᵀ, a 3k × k matrix, whose rank equals rank_F(Γ) (transposition and the stacking convention do not change rank). Rank–nullity over F gives dim_F h_κ(C) = k − rank_F(Γ). Basis-independence: L itself is defined without reference to a basis, so its rank and kernel are basis-free; concretely, a change of basis of Φ(C) replaces Γ by PΓQ with P, Q invertible, preserving rank. ∎
(b) Write z = Σ_a t_a b_a = t·B with the row vector t = (t_a) ∈ F^{1×k}. By Theorem B and left-slot linearity, z ∈ Φ(h_κ(C)) ⟺ φ_i(z, b_b) = 0 for all i ∈ {1,2,3} and b ∈ {1..k} ⟺ Σ_a t_a (Γ_i)_{ab} = 0 for all i, b ⟺ t·Γ = 0, where t·Γ is the product of the row vector t with the k × 3k matrix Γ = (Γ₁|Γ₂|Γ₃) (horizontal concatenation, §1). Hence Φ(h_κ(C)) = {t·B : t ∈ F^{1×k}, t·Γ = 0}. ∎

**Dependencies.** Theorem B. Source: `CT1_FULL_PROOF.md` §5 (T3b), (T3c); `CT1_AMENDMENT_PROOF.md` §1.2–§1.3.

**Status.** Proved, all regimes. **Honesty note (binding):** the shape "dim h = k − rank Gram" is classical over fields (and appears in this shape in, e.g., Taki Eldin–Solé, FFA 109:102712 (2026), Thm 25, for field-alphabet MT codes); the content of Theorem C is (i) the correct coupling-inclusive Γ over the mixed non-reduced alphabet of §1, and (ii) validity in Regimes A, B and C alike. The rank–nullity step itself is routine and is not claimed as a new theorem.

---

## 5. Theorem D (hull structure in Regime A — complete, general)

This is the main new theorem of Phase 2E; it closes the open proof obligation R-T0c and supersedes the earlier scoped versions of the dichotomy.

**Hypotheses.** Standing setting of §1 with **x^n − λ irreducible over F** (Regime A; equivalently S = F[x]/⟨x^n − λ⟩ is a field; n = 1 is included). λ ∈ F^× is arbitrary — **no hypothesis relating ν = λ^{−σ^{−1}} and λ is imposed**. κ is arbitrary (0 ≤ κ < m). C ⊆ M is an F-linear λ-QT code; **no freeness of C is assumed**.

**Notation.** Under the S-module isomorphism M ≅ S³ of Theorem A(a), write Φ(c) = (c¹, c², c³) ∈ S³ for c ∈ C (so c¹ is the u-block, c² the d⁰-block, c³ the d¹-block). Define
a = [there exists c ∈ C with c¹ ≠ 0], b = [there exists c ∈ C with c² ≠ 0], c₀ = [there exists c ∈ C with c³ ≠ 0] (truth values). V = {(0 | vβ) : β ∈ F^n} = {y : y¹ = 0, y² = 0} in Φ-coordinates. For a λ-QT code A₀ ⊆ F^n, A₀ × V := {(a | vd¹) : a ∈ A₀, d¹ ∈ F^n}.

**Statement.**
(a) **Coordinate theorem.** C^{⊥κ} = {y ∈ M : y¹ = 0 if a, y² = 0 if b or c₀, y³ = 0 if b}. In particular C^{⊥κ} is a coordinate subspace of M ≅ S³ determined by (a, b, c₀) alone, hence invariant under every operator that acts coordinatewise on the three blocks — in particular under T_λ and under T_ν.
(b) **Dichotomy.** h_κ(C) ∈ {0, V}. Moreover h_κ(C) = V ⟺ C = A₀ × V for a λ-QT code A₀ ⊆ F^n (here A₀ = π₁C, and A₀ ∈ {0, F^n} because S is a field); in that case C is separable. Consequently: if C is non-separable then h_κ(C) = 0. And h_κ(C) is invariant under T_λ and T_ν (bi-invariance).
(c) **Sharpness.** Without irreducibility, both the dichotomy and the invariance statements fail in Regime B: explicit counterexamples are C₁ = v·e₁S (h = C₁ ∉ {0, V}) and C₂ = S(1|ve₁) + S(0|ve₂) (non-separable, h = v·e₂S ≠ 0) over 𝔽₉, n = 2, λ = 3, κ = 0 (x² − 3 splits over 𝔽₉) [Precision note (Phase 3, 2026-12-22 — correction S10): the code C₂ here is the genuine λ-QT code, which has k = 3 (the historical 'k = 2' was computed for a non-invariant F-span and is corrected in the Phase 2A/2B records); all sharpness statements stand; regenerated by verify_all.py check F8]; and hulls failing each invariance separately exist (CE-T0c(a): T_ν(h) ≠ h; CE-T0c(b): T_λ(h) ≠ h, both over 𝔽₉, n = 2, λ = 3, κ = 0). Regime C: nothing claimed (the char-2 phenomenon CT2-C4 in `CT2_EXACT_THEOREM_STATEMENTS.md` shows characteristic-dependent behaviour).
(d) *(Standing proposition, no longer load-bearing.)* Every F-linear H ⊆ M invariant under both T_λ and T_ν equals U ⊗ F^n := {(u¹β | (u² + vu³)β) : u ∈ U, β ∈ F^n} for a unique F-subspace U ⊆ F³.

**Proof of (a).** Since S is a field and C is an S-submodule of S³, C is an S-subspace of S³ and has an S-basis g₁, …, g_r. For y = (y¹, y², y³) ∈ M:
y ∈ C^{⊥κ} ⟺ φ_i(c, y) = 0 for all c ∈ C, i = 1,2,3 ⟺ ∀j ∈ {1..r}, ∀s ∈ S : φ_i(s g_j, y) = 0 (each φ_i is F-linear in the left slot, and C = {Σ_j s_j g_j}).
By Identity (1) (⟨u,w⟩_σ = [x^{n−1}](u·w^† mod x^n − λ) — proof: u·w^† = Σ_{i,j} u_i w_j^σ x^{i+n−1−j} has x^{n−1}-coefficient Σ_i u_i w_i^σ, and reduction mod f wraps only exponents ≥ n to degrees ≤ n−2, never touching degree n−1) applied in each slot, and by Lemma (Res) (the F-bilinear pairing (z, s) ↦ [x^{n−1}](zs mod f) on S is nondegenerate — proof: [x^{n−1}](zx^j) = z_{n−1−j} for 0 ≤ j ≤ n−2 and [x^{n−1}](zx^{n−1}) = z₀, each with wrap terms landing in degrees ≤ n−2):
φ₁(s g_j, y) = [x^{n−1}](s·(g_j¹(y¹)^†)) = 0 for all s ⟺ g_j¹ (y¹)^† = 0,
φ₂(s g_j, y) = 0 for all s ⟺ g_j² (y²)^† = 0,
φ₃(s g_j, y) = 0 for all s ⟺ g_j² (y³)^† + g_j³ (y²)^† = 0.
So y ∈ C^{⊥κ} ⟺ for all j: g_j¹(y¹)^† = 0, g_j²(y²)^† = 0, and g_j²(y³)^† + g_j³(y²)^† = 0. (*)
The map † : S → S is bijective (it reverses coefficients and applies σ, a triangular map with σ on the diagonal), so w^† = 0 ⟺ w = 0. Since S is a field:
- if a = 0 all g_j¹ = 0 and the first conditions are vacuous, so y¹ is free; if a = 1 some g_j₀¹ ≠ 0 and (*) gives (y¹)^† = 0, i.e. y¹ = 0. Hence y¹ = 0 ⟺ a.
- if b = 1 some g_j₀² ≠ 0 and the second condition for j₀ gives y² = 0. If b = 0 all g_j² = 0: the second conditions are vacuous and the third become g_j³(y²)^† = 0 for all j; if c₀ = 1 some g_j₀³ ≠ 0 forces y² = 0, while if c₀ = 0 they are vacuous and y² is free. Hence y² = 0 ⟺ (b or c₀).
- if b = 1: y² = 0 already, and the third condition for j₀ reads g_j₀²(y³)^† = 0 with g_j₀² ≠ 0, so y³ = 0. If b = 0: all g_j² = 0, so no condition involves y³ and y³ is free. Hence y³ = 0 ⟺ b.
This proves the displayed description. A subspace defined by vanishing/free coordinate conditions is invariant under every blockwise operator, in particular T_λ and T_ν (T_ν acts blockwise with wrap ν, as T_λ does with wrap λ). ∎

**Proof of (b).** By Theorem A(a) and (a) above, both C and C^{⊥κ} are S-subspaces of S³ (C^{⊥κ} is a coordinate subspace), so h_κ(C) = C ∩ C^{⊥κ} is an S-subspace. Let y = (y¹, y², y³) ∈ h_κ(C). If a = 1 then y¹ = 0 by (a); if a = 0 then every element of C has zero u-block, so y¹ = 0 (y ∈ C). If (b or c₀) then y² = 0 by (a); if b = c₀ = 0 then every element of C has zero d⁰-block, so y² = 0 (y ∈ C). Hence y¹ = y² = 0, i.e. y ∈ V. Thus h_κ(C) ⊆ V. Now V = {(0,0,y³)} is an S-line (S acts on the d¹-block ≅ S, one-dimensional over the field S), and h_κ(C) is an S-subspace of V; therefore h_κ(C) ∈ {0, V}.

For the biconditional: since h ∈ {0, V}, h = V ⟺ V ⊆ h ⟺ (V ⊆ C and V ⊆ C^{⊥κ}). As C and C^{⊥κ} are S-subspaces and V = S·e₃ (e₃ = (0,0,1) in block coordinates): V ⊆ C ⟺ e₃ ∈ C, and V ⊆ C^{⊥κ} ⟺ e₃ ∈ C^{⊥κ} ⟺ [by (a): e₃ has y¹ = y² = 0, so the only condition that can fail is y³ = 0 forced] ⟺ not b. Hence h = V ⟺ (e₃ ∈ C and C ⊆ {y² = 0}, since b = 0 says exactly that every element of C has zero d⁰-block). Now C is an S-subspace of {y² = 0} = S·e₁ ⊕ S·e₃ ≅ S²; S-subspaces of S² over the field S are exactly U × W with U, W S-subspaces of S, i.e. U, W ∈ {0, S}. So C = {(a, 0, d¹)} = U × {0} × W, with U = π₁C and W = π₃C; the condition e₃ ∈ C means W = S. Therefore h = V ⟺ C = π₁C × {0} × S = A₀ × V with A₀ = π₁C ⊆ F^n. A₀ is a λ-QT code in F^n (an S-submodule of F^n ≅ S, hence an ideal of the field S), so A₀ ∈ {0, F^n}. Finally, C = A₀ × V = {(a | vd¹) : a ∈ A₀, d¹ ∈ F^n} is separable: π₁C = A₀, π₂C = {vd¹} = vF^n, and C = π₁C × π₂C. Hence non-separable C ⟹ h = 0. Bi-invariance: h ∈ {0, V}, and both 0 and V are invariant under T_λ and T_ν (T_λ(0) = 0, T_λ(0|vβ) = (0|v T_λβ) ∈ V, likewise for T_ν). ∎

**Proof of (c).** The named counterexamples are explicitly described codes; each stated property is certified by direct finite computation of the relevant subspaces in the harnesses `CT2_INDEPENDENT_VERIFICATION_OUTPUT.txt` (Phase 2A anchors C₁, C₂; 80 + 64 violations among 33,856 Regime-B codes), `CT1_REPAIR_REGISTER.md` (CE-T0c(a),(b), Phase 2B), and `PHASE_2E_ADJUDICATION_OUTPUT.txt` section (A) (independent re-confirmation of CE-T0c(a),(b), exactly as documented). An explicit object with finitely checkable properties is a proof of the corresponding existential statement. ∎

**Proof of (d).** `CT1_FULL_PROOF.md` §4, Steps 1–5 ((T2a)); the argument uses only the shift algebra of T_λ, T_ν and no irreducibility hypothesis. It is retained for context; the new proof of (a), (b) does not use it. ∎

**Dependencies.** Theorem A(a), Theorem A(b) (for the form evaluation), Identity (1) and Lemma (Res) of `CT1_FULL_PROOF.md` §6 (both verified correct in Phase 2E and regime-independent), and the field property of S. Sanity checks (not part of the proof): `PHASE_2E_ADJUDICATION_OUTPUT.txt` sections (E) and (F); `PHASE_2E_REGIMEA_CONFIRMATION_OUTPUT.txt` — 3,860 codes across 𝔽₃, 𝔽₄, 𝔽₉, n ∈ {1, 2}, κ ∈ {0, 1}, including ν = λ: 0 failures on the dual description, the dichotomy, the biconditional, and bi-invariance.

**Status.** **Proved (complete, general).** This resolves R-T0c and upgrades the earlier labels: the general Regime-A statements of (T0c-AMENDED.3) and (T2-AMENDED) in `CT1_AMENDED_THEOREMS.md` §2 are theorems, not conjectures; the hypothesis ν ≠ λ (λ^{1+σ^{−1}} ≠ 1) is superfluous in Regime A and is dropped; the n = 1 and 1-generator special cases of the old `CT1_AMENDMENT_PROOF.md` §2.3 are subsumed (its §2.3(ii) proof route used the false Lemma (†) and is withdrawn — its conclusions are true as special cases here). Regime B statements of (c) are proved by explicit counterexample. Regime C: not claimed.

---

## 6. Proposition E (LCD, self-orthogonality, self-duality criteria; one-generator closed form)

**Hypotheses.** Standing setting of §1, any q, n ≥ 1, λ ∈ F^×, 0 ≤ κ < m, any module type (free, weakly free, non-free), any regime. For (e)–(g) additionally Regime A. For (d): C = g·S with g = (g₁, g₂, g₃) ∈ M.

**Statement.**
(a) C is κ-Galois LCD (h_κ(C) = 0) ⟺ rank_F(Γ) = k.
(b) C ⊆ C^{⊥κ} ⟺ Γ = 0.
(c) C = C^{⊥κ} ⟺ Γ = 0 and 2k = 3n.
(d) One-generator closed form: (i) y ∈ C^{⊥κ} ⟺ g₁(y¹)^† = 0, g₂(y²)^† = 0, and g₂(y³)^† + g₃(y²)^† = 0; (ii) h_κ(C) = g·W where W = {s ∈ S : g₁(g₁s)^† = 0, g₂(g₂s)^† = 0, g₂(g₃s)^† + g₃(g₂s)^† = 0}, Ann(g) := {s ∈ S : g₁s = g₂s = g₃s = 0} satisfies Ann(g) ⊆ W, and dim_F h_κ(C) = dim_F W − dim_F Ann(g); (iii) C is LCD ⟺ W = Ann(g).
(e) [Regime A] C is LCD ⟺ C ≠ A₀ × V for every λ-QT code A₀ ⊆ F^n.
(f) [Regime A] C is self-orthogonal ⟺ C ∈ {0, V}.
(g) [Regime A] No self-dual code exists (C = C^{⊥κ} is impossible).

**Proof.**
(a) h_κ(C) = 0 ⟺ dim_F h_κ(C) = 0 ⟺ rank_F(Γ) = k, by Theorem C(a). ∎
(b) Γ = 0 ⟺ φ_i(b_a, b_b) = 0 for all i, a, b ⟺ φ_i vanishes on ΦC × ΦC (each φ_i is additive in both slots, F-linear in the left and σ-semilinear in the right, so vanishing on basis pairs implies vanishing on all pairs) ⟺ C ⊆ C^{⊥κ} (Theorem B). ∎
(c) If C = C^{⊥κ} then C ⊆ C^{⊥κ}, so Γ = 0 by (b), and k = dim C = dim C^{⊥κ} = 3n − k (nondegeneracy (W3) gives dim C^{⊥κ} = 3n − k [PROOF COMPLETED in Phase 3, 2026-12-22 — correction S11: the implication 'nondegenerate ⟹ dim_F C^{⊥κ} = 3n − dim_F C' is not immediate from the nondegeneracy statement alone; a complete proof requires the σ-substitution z = Φ(y)^σ, nondegeneracy of the F-bilinear coupling form B, and finiteness of F. The statement is TRUE; the complete proof is supplied in the manuscript, Lemma 3.4 (manuscript_core_sections_2-4.tex). No statement changes; only the proof obligation is discharged.]), so 2k = 3n. Conversely Γ = 0 gives C ⊆ C^{⊥κ} by (b), and 2k = 3n gives dim C^{⊥κ} = 3n − k = k = dim C, so C = C^{⊥κ}. ∎
(d)(i) For C = g·S = {gs : s ∈ S}, by Identity (1) and Lemma (Res) exactly as in the proof of Theorem D(a): φ₁(gs, y) = [x^{n−1}](s·(g₁(y¹)^†)) vanishes for all s ⟺ g₁(y¹)^† = 0; likewise φ₂(gs,y) = 0 ∀s ⟺ g₂(y²)^† = 0 and φ₃(gs,y) = 0 ∀s ⟺ g₂(y³)^† + g₃(y²)^† = 0. ∎
(d)(ii) h_κ(C) = {gs : gs ∈ C^{⊥κ}}; substituting y = gs (i.e. y¹ = g₁s, y² = g₂s, y³ = g₃s) into (i) gives h_κ(C) = g·W with W as stated. If s ∈ Ann(g) then g₁s = g₂s = g₃s = 0, so all three conditions hold: Ann(g) ⊆ W. The F-linear map ψ : S → M, ψ(s) = gs, has image C and kernel Ann(g); the restriction ψ|_W is surjective onto h_κ(C) = g·W with kernel W ∩ Ann(g) = Ann(g). Rank–nullity over F: dim_F h = dim_F W − dim_F Ann(g). ∎
(d)(iii) h = 0 ⟺ dim_F W = dim_F Ann(g) ⟺ W = Ann(g) (as Ann(g) ⊆ W, both F-subspaces). ∎
(e) By Theorem D(b): h ∈ {0, V} and h = V ⟺ C = A₀ × V. So h = 0 ⟺ C ≠ A₀ × V for all such A₀. ∎
(f) C self-orthogonal ⟺ C ⊆ C^{⊥κ} ⟺ C ∩ C^{⊥κ} = C ⟺ h = C (as h = C ∩ C^{⊥κ}). If h = C then C = h ∈ {0, V} by Theorem D(b). Conversely C = 0 gives h = 0 = C, and C = V gives h = V = C (V ⊆ C^{⊥κ} since b = 0 for pure-v C, and V ⊆ C). ∎
(g) If C = C^{⊥κ} then C is self-orthogonal, so C ∈ {0, V} by (f); then 2k = 2·dim C ∈ {0, 2n} while 2k = 3n by (c), impossible for n ≥ 1. ∎

**Dependencies.** Theorems B, C, D; Identity (1) and Lemma (Res) (`CT1_FULL_PROOF.md` §6); nondegeneracy (W3). Sources for (a)–(c): `CT2_FULL_PROOFS.md`, `CT2_EXACT_THEOREM_STATEMENTS.md` Part II; for (d): `CT1_FULL_PROOF.md` §6 ((C1a)–(C1c)) with the Lemma (†)-free new proofs above; for (e)–(g): Theorem D.

**Status.** (a)–(c): proved; **honesty label (binding): elementary beyond the setting** — routine rank–nullity/bilinearity content, presented as criteria, NOT claimed as new deep theorems. (d): proved; new in the audited scope subject to the literature asterisk (§12); the earlier proofs of (C1b)/(C1c) via Lemma (†) are withdrawn (S8) and replaced by the proofs above; the clause "W is an S-submodule" is observed true in 80/80 tested one-generator codes (`PHASE_2E_ADJUDICATION_DEF_OUTPUT.txt`, section (D)) but unproved and unnecessary — dropped. (e)–(g): proved (upgrades of the earlier CT2-D1 / CT2-T2(b) / CT2-T3-existence statements, which carried a ν ≠ λ hypothesis or an open-sub-step caveat); general nonexistence of self-dual codes outside Regime A is NOT claimed (open; see §12).

---

## 7. Theorem F (the scalar form Ω; A-hull versus Ω-radical)

**Hypotheses.** Standing setting of §1 with **κ = 0 (σ = id)** (recorded scope of the quantum layer). C ⊆ M an F-linear λ-QT code, E = Φ(C) ⊆ F^{3n}.

**Statement.**
(a) Ω = φ₁ + φ₂ + φ₃ is a nondegenerate symmetric F-bilinear form on F^{3n}.
(b) h_A := Φ^{−1}(Rad(ΦC)) ⊆ rad_Ω := Φ^{−1}({z ∈ ΦC : Ω(z, ΦC) = 0}), and the inclusion can be strict: over 𝔽₉, n = 1, C = span{(0 | 1+v)} has h_A = 0 while rad_Ω = C (dim 1). Consequently the entanglement parameter of Theorem G must be computed from the Ω-Gram/radical, never from the A-hull.

**Proof.**
(a) F-bilinearity is immediate (σ = id makes each φ_i bilinear; each is symmetric for σ = id). Nondegeneracy: Ω(x, y) = ⟨x¹,y¹⟩ + ⟨x²,y²⟩ + ⟨x²,y³⟩ + ⟨x³,y²⟩ for all y. Taking y with y² = y³ = 0 gives ⟨x¹, y¹⟩ = 0 ∀y¹, so x¹ = 0 (nondegeneracy of the standard form on F^n); then y¹ = y³ = 0 gives ⟨x³, y²⟩ = 0 ∀y², so x³ = 0; then y¹ = y² = 0 gives ⟨x², y³⟩ = 0 ∀y³, so x² = 0. ∎
(b) Inclusion: if x ∈ h_A then φ_i(x, c) = 0 for all c ∈ C and each i, so Ω(x, c) = 0 for all c ∈ C, i.e. x ∈ rad_Ω. Strictness (corrected example, supersession S1): over 𝔽₉ (characteristic 3), n = 1, C = span_F{g} with g = (0 | 1+v), so Φ(g) = (0, 1, 1): φ₁(g,g) = 0, φ₂(g,g) = ⟨1,1⟩ = 1, φ₃(g,g) = ⟨1,1⟩ + ⟨1,1⟩ = 2; thus Γ = (Γ₁|Γ₂|Γ₃) = (0|1|2) has rank 1 and h_A = 0 (Theorem C(a): dim h_A = 1 − 1 = 0). But Ω(g,g) = 0 + 1 + 2 = 3 = 0 in characteristic 3, so g ∈ rad_Ω and rad_Ω = C has dim 1 > 0. ∎

**Dependencies.** Lemma (E) forms; nondegeneracy of ⟨·,·⟩ on F^n; characteristic-3 arithmetic of 𝔽₉ (𝔽₉ = 𝔽₃[t]/⟨t²+1⟩; computed value pair3(g,g) = (0,1,2) confirmed by `CT3_PHASE2C_REAUDIT.py` R4, 5/5 PASS, and `PHASE_2D_TARGETED_CHECK.py`).

**Status.** Proved (κ = 0). **Correction note:** the Phase 2B strictness example (𝔽₄, n = 1, C = span{(1|v)}) was arithmetically FALSE and is superseded (S1/S2, `CT3_QUANTUM_DIMENSION_DERIVATION.md` §4); the corrected example above is proved here and computationally certified; the family is a certified count — 9 distinct one-dimensional codes over 𝔽₉, n = 1, with 72 nonzero generator vectors (precision correction S9, Phase 3; regenerated by `verify_all.py` section D3). κ ≠ 0: not claimed.

---

## 8. Theorem G (entanglement-assisted quantum codes from mixed-alphabet λ-QT codes; κ = 0)

**Hypotheses.** Standing setting of §1 with κ = 0 (σ = id); C ⊆ M an F-linear λ-QT code, k = dim_F C; E = Φ(C) ⊆ F^N, N = 3n, k_E = k; Ω as in Theorem F (nondegenerate symmetric F_q-bilinear); D = E^{⊥Ω} = {y ∈ F^N : Ω(y, E) = 0}; h = E ∩ D; Γ_Ω = (Ω(b_a, b_b)) for an F-basis {b_a} of E; c = rank_F Γ_Ω. Pauli operators X^a, Z^b on N qudits of dimension q; phase space V_symp = F^N ⊕ F^N with ω((x,z),(x′,z′)) = Ω(x,z′) − Ω(x′,z).

**Statement.** The standard Euclidean entanglement-assisted stabilizer construction applied to E (with operator subspace W = E ⊕ E) yields an EAQECC [[N, K, d_Q; c]]_q with
(a) c = rank_F Γ_Ω = k_E − dim h (entanglement consumed, in ebits), and K = N − 2k_E + c = N − k_E − dim h = N − dim W + c;
(b) K + c ≤ N;
(c) d_Q = min{wt(y) : y ∈ D ∖ E} = min{wt(y) : y ∈ D ∖ h} (the minimum is over Hamming weight in F^N; if D = E there is no nontrivial logical operator and d_Q is undefined/infinite);
(d) encoder isometry form: the code is an encoding (C^q)^{⊗K} ⊗ (C^q)^{⊗c} → (C^q)^{⊗N} correcting all errors of weight < d_Q/2.

**Proof.** Every hypothesis of the standard construction is verified for this input, as follows.

*Step 1 (commutator matrix).* [X^a, Z^b] carries the phase χ(Ω(a,b)) for a nontrivial additive character χ of F_q (standard generalized Pauli commutation); in the basis (b_a, 0), (0, b_a) of W = E ⊕ E the matrix of ω|_W is [[0, Γ_Ω], [−Γ_Ωᵀ, 0]], of rank 2c (rank of a skew block matrix with full blocks is twice the block rank). ∎

*Step 2 (symplectic data).* W^{⊥ω} = D ⊕ D (direct computation: ω((x,z),(b,0)) = Ω(x,b), ω((x,z),(0,b)) = −Ω(z,b)); Rad_ω(W) = W ∩ W^{⊥ω} = h ⊕ h; dim W = 2k_E; dim Rad_ω(W) = 2·dim h; rank(ω|_W) = 2k_E − 2·dim h = 2c with c = k_E − dim h. And c = rank Γ_Ω = k_E − dim h by rank–nullity for the F-linear map x ↦ Ω(x, ·)|_E, whose kernel is E ∩ D = h; Γ_Ω changes by congruence under a change of basis, so c is basis-free. ∎

*Step 3 (dimension count; the one imported ingredient).* The restriction ω|_W is alternating of rank 2c; by standard alternating-form theory (valid in every characteristic) W = Rad_ω(W) ⊥ H with ω|_H nondegenerate of dimension 2c, with hyperbolic basis (u_i, v_i), ω(u_i, v_j) = δ_ij. The commuting part Rad_ω(W) = h ⊕ h generates an abelian group of order q^{2 dim h} of genuine stabilizer generators. Each hyperbolic pair is repaired by consuming one ebit — one maximally entangled q-ary pair shared with the receiver — after which the repaired operators commute and contribute one independent stabilizer generator each. This is the entanglement-repair lemma of the standard EAQECC construction (Brun–Devetak–Hsieh, Science 314, 436 (2006); Wilde–Brun, Phys. Rev. A 77, 064302 (2008), Theorem 1; arbitrary finite fields: Quantum Information Processing 18 (2019), cited as [11] in arXiv:2007.01113); its hypotheses are exactly ω|_W alternating of rank 2c with hyperbolic decomposition, verified above. On the joint system of N code qudits plus 2c ebit qudits the extended stabilizer has s_ext = 2c (ebit stabilizers) + 2·dim h (commuting part) + c (repaired pairs) = 2·dim h + 3c, and |S_ext| = q^{s_ext}. The joint +1 code space has dimension q^{N+2c−s_ext}; the single ebit state contributes dimension 1. Hence K = N + 2c − s_ext = N + 2c − 2·dim h − 3c = N − 2k_E + c, and substituting dim h = k_E − c gives K = N − k_E − dim h = N − dim W + c. This is literally Wilde–Brun's Theorem 1 with k_WB = N − dim W. ∎

*Step 4 (encoder bound).* K + c = N − 2k_E + 2c = N − 2(k_E − c) = N − 2·dim h ≤ N. ∎

*Step 5 (distance).* The logical operators are the elements of W^{⊥ω} modulo the stabilizer (standard for the repaired construction). An X-type logical X^y commutes with the Z-part iff y ∈ D, and is not in the stabilizer iff y ∉ E modulo the repaired part; a nontrivial coset representative y ∈ D ∖ E realizes a logical operator of weight wt(y) (X^y alone), and any logical operator (a, b) has symplectic weight ≥ min(wt(a), wt(b)) with equality when one side vanishes. Hence d_Q = min{wt(y) : y ∈ D ∖ E}. The set identity D ∖ (E ∩ D) = D ∖ E (elementary) gives the second form. ∎

*Step 6 (encoder form).* Statement (d) is the definition of the EAQECC in encoder form (Wilde–Brun line; explicit form in arXiv:2608.17118 and arXiv:1807.03166); it holds because the construction of Steps 1–3 produces exactly the encoding isometry onto the joint +1 space. ∎

**Dependencies.** Theorem F(a) (Ω nondegenerate — hypothesis (i) of the construction); F_q-linearity of E (Φ is F-linear and C is F-linear); standard alternating-form theory; the ebit-repair lemma (imported with verified hypotheses, as recorded). Full source: `CT3_QUANTUM_DIMENSION_DERIVATION.md` §1–§3 (all subspace dimensions; master formula with the four input conventions reconciled against Galindo–Hernando–Ruano arXiv:2007.01113 Thm 3, QIP 24:198 (2025) Prop 2, arXiv:2105.00513 Lemma 1, arXiv:2105.02166 Prop 2); `CT3_FULL_PROOFS.md` EA-1, EA-2; `CT3_PARAMETER_CONVENTION_LOCK.md`.

**Status.** **Established as an application — NOT claimed as a new construction theorem.** The EA-stabilizer conversion is standard (BDH/Wilde–Brun line); what is proved here is that every one of its hypotheses holds for mixed-alphabet λ-QT input and that its parameters are computed from the correct coupling-inclusive Ω-Gram. The rank–nullity and bookkeeping steps are routine and are presented as such. κ = 0 scope: proved only for σ = id; κ ≠ 0 is explicitly not claimed.

---

## 9. Example H (certified constructions)

**Hypotheses.** κ = 0; computations over 𝔽₉ = 𝔽₃[t]/⟨t² + 1⟩ (characteristic 3; −1 = 2).

**Statement.**
(a) **Candidate A.** 𝔽₉, n = 2, λ = 1, κ = 0, C = g·S with g = (1,1 | 1,1 | 1,1): E = span{(1,1,1,1,1,1)}, k_E = 1, φ₁(g,g) = 2, φ₂(g,g) = 2, φ₃(g,g) = 1, Ω(g,g) = 2 = −1 ≠ 0, Γ_Ω = [[2]], c = 1, rad_Ω = 0, h_A = 0; K = 5 (computed by five independent routes, all standard instances of Theorem G(a)); d_Q = 2 exactly (no weight-1 dual vector: Ω(e_i, g) = (1,1,2,2,1,1), all nonzero; weight 2 realized by (2,0,0,0,0,1); full 59,049-vector enumeration of D); parameters **[[6,5,2;1]]₉** — maximally entangled (K + c = N), strictly entanglement-assisted (K + 2(d_Q − 1) = 7 > 6 violates the unassisted quantum Singleton bound), and saturating the BDH bound K + 2(d_Q − 1) = N + c in the regime where that bound is established (d_Q = 2 ≤ (N+2)/2; provenance in `CT3_SINGLETON_CHECK.md` §3): an MDS-EAQECC.
(b) **Candidate B (distance trap).** 𝔽₉, n = 2, λ = 3 (Regime B), C = v·e₁S: parameters **[[6,4,1]]₉**, c = 0, d_Q = 1 exactly. In general, for every pure-v code C = v·W, each weight-1 u-block vector e_i lies in D (Ω(e_i, (0|vβ)) = 0 for all β) and e_i ∉ E (E has zero u-block), so d_Q = 1 for the whole family while the classical distance can be 2. No distance is ever inferred from a Gray map (the Gray map is not duality-preserving — Theorem A(c)).

**Proof.** Each value is either an exact finite computation with a recorded harness, or a derivation from Theorems F/G; both kinds are cited per value in `CT3_CANDIDATE_CONSTRUCTIONS.md`, `CT3_CANDIDATE_A_REAUDIT.md`, `CT3_CANDIDATE_B_REAUDIT.md`; independently re-verified with a separate 𝔽₉ implementation in `CT3_PHASE2C_REAUDIT.py` (5/5 PASS, seed 20261222) and `PHASE_2D_TARGETED_CHECK.py` (PASS). The pure-v family statement is proved, not computed: the two displayed inclusions hold for every pure-v code. ∎

**Status.** Computationally certified (finite certifications, explicitly labeled as such) plus the cited derivations from Theorems F/G; the pure-v family distance statement is proved. **Correction note:** the printed values φ₃(g,g) = 4 and Ω(g,g) = 8 = −1 in the original Phase 2B write-up were ℤ/9-arithmetic and false in 𝔽₉ (correction S6); the true values are as stated above and no certified parameter ever depended on the false ones.

---

## 10. Propositions R1–R4 (reduction sanity checks; feasibility Q7)

Each proposition states exactly how the standing setting of §1 relates to a named neighbouring setting, with a proof from the definitions; the audit labels of the cited literature are preserved.

**Proposition R1 (field corner: v = 0, D replaced by F).** Setting v = 0 (so D = F[v]/⟨v²⟩ degenerates to F, 𝔄 becomes F × F, M = F^n × F^n): then (i) φ₃ ≡ 0 and the pairing decouples, ⟨x,y⟩_κ = (⟨x¹,y¹⟩_σ, ⟨x²,y²⟩_σ); (ii) the hull is the intersection of the two component hulls; (iii) Theorems A–C degenerate to the classical field-alphabet situation, whose κ-Galois hull theory is covered in the audited scope by Taki Eldin–Solé, *Generator polynomial matrices of the Galois hulls of multi-twisted codes*, Finite Fields Appl. 109:102712 (2026) [FULL; Thm 25 dimension, Thm 28 hull GPM, Cor 26/29 LCD and self-orthogonality; QT explicitly a special case of MT]. Accordingly **no novelty is claimed for the field corner**.
*Proof.* (i) With v = 0 the D-block has no d¹-coordinate; in the computation of Theorem A(b) the v-part vanishes identically, leaving (φ₁, φ₂). (ii) Immediate from (i): y ∈ C^{⊥κ} ⟺ ⟨c¹, y¹⟩_σ = ⟨c², y²⟩_σ = 0 for all c ∈ C. (iii) The remaining theory is F-linear algebra over the field alphabet; the cited theorems treat exactly that κ-Galois hull situation over fields. ∎
*Status:* proved (definition-level reduction); novelty disclaimed by citation. Note S = F[x]/⟨x^n − λ⟩ itself is not changed by this degeneration — the non-split module phenomena of Regimes B/C persist; the claim of domination concerns the field-alphabet κ-Galois hull theory.

**Proposition R2 (idempotent corner: ℓ = 1, κ = 0 — versus Zheng–Kong–Zhang).** Let ℜ = 𝔽_q[u₁,u₂,u₃]/⟨uᵢ² = uᵢ, uᵢuⱼ = 0⟩ (idempotent generators) and 𝔽_qℜ their mixed ring (Zheng–Kong–Zhang, *Hulls of Non-Separable Constacyclic Codes over 𝔽_qℜ and Their Applications in Constructing New QECCs*, Entropy 28(9):1028 (2026) [FULL; Thm 7 hull generators with parity-dependent sign, Cor 2 dimensions]). Then the pairing theory over 𝔽_qℜ is NOT a special case of, and does not contain, the pairing theory of §1: replacing v² = 0 by u² = u changes the sesquilinear expansion — with u² = u the product (a + ub)(a′ + ub′)^σ = aa′^σ + u(ab′^σ + ba′^σ + bb′^σ) retains a ⟨x³,y³⟩-type term (through u² = u), whereas v² = 0 annihilates it and produces the pure cross-coupling φ₃; and the module theories differ (D = F[v]/⟨v²⟩ is local with nilpotents; ℜ is generated by orthogonal idempotents and decomposes by CRT). Moreover their codes are index-1 constacyclic with coprime odd block lengths and Euclidean duality, while ours are index-2 λ-QT with 𝔄-valued κ-Galois duality. Hence no statement of this file specializes to their Thm 7 nor conversely, and **no strict generalization is claimed in either direction**.
*Proof.* Direct computation of the two expansions (displayed above) plus the structural differences, each checkable from the two definitions; their statements are cited as audited [FULL]. ∎
*Status:* proved (definition-level comparison with verbatim citation).

**Proposition R3 (separable corner — versus Gao–Wu–Fu).** In the setting of §1, C is separable iff C = π₁C × π₂C; separability is a property of the code, not of the alphabet, and separable codes occur in every regime (e.g. C = A₀ × V in Theorem D(b)). The closest audited statement for separable mixed-alphabet hulls at index 2 is Gao–Wu–Fu, *Hulls of double cyclic codes*, Finite Fields Appl. 88:102189 (2023) [PARTIAL, with Thm 3.1 verbatim from the publisher page]: for double cyclic codes over ℤ₂ × ℤ₂ (Euclidean, index 2), the separable case has Hull(C) = ⟨(lcm(b, b̄) | 0), (0 | lcm(a, ā))⟩. The axes are orthogonal: their alphabet has no nilpotent component and their duality is Euclidean, while our duality is 𝔄-valued κ-Galois with coupling φ₃ and our module structure is over S = F[x]/⟨x^n − λ⟩ with arbitrary n. Therefore no implication is claimed in either direction, and their full text remains PARTIAL in our audit.
*Proof.* The separability characterization is the definition restated; the orthogonality is exhibited by the listed definitional differences, each verifiable from the two definitions; their Thm 3.1 is quoted verbatim as audited. ∎
*Status:* proved (positioning statement; literature label PARTIAL preserved).

**Proposition R4 (the LCD point — versus Bajalan et al. and Jose–Sharma).** The LCD case h_κ(C) = 0 is the boundary point of the hull theory of this file (Proposition E(a),(d)(iii),(e)). Galois-LCD theory for mixed-alphabet additive codes is established in the audited literature: Bajalan–Fotue Tabue–Kaboré–Martínez-Moro, *Galois LCD codes over mixed alphabets*, Finite Fields Appl. 85:102125 (2023) [FULL-adjacent: Galois LCD/Galois-invariant characterizations over mixed alphabets from finite chain rings; generalized Delsarte theorem; Gray images of 𝔽_p𝔽_p[θ]-linear codes, θ² = 0; the LCD point of the hull spectrum only], and Jose–Sharma, *On Galois LCD codes and LCPs of codes over mixed alphabets*, Discrete Math. 348(8):114465 (2025) [PARTIAL: Galois ŘŘ-LCD codes over chain rings Ř = R/γ^sR; weakly-free codes monomially equivalent to Galois LCD; 𝔽₄[u]/⟨u²⟩ classification; LCPs]. Accordingly **no novelty is claimed for Galois LCD codes over mixed alphabets as such**. The settings differ from §1 in code class and criterion: theirs are additive-group codes with h-Galois/component dualities and GGT-invertibility-type criteria; ours are S-module (λ-QT) codes over the non-reduced alphabet 𝔄 = F × D whose LCD criterion is the coupling-inclusive Gram condition rank_F(Γ) = k. In particular the audited scope of Bajalan et al. already includes alphabets with a θ² = 0 component via Gray images — so the LCD point over dual-number-type alphabets is adjacent to their territory, and the contribution of this file lies in the hull structure (Theorems B–D) and the entanglement computation (Theorems F–G), of which LCD is a single point.
*Proof.* Definition-level comparison; each listed difference is verifiable from the two setups, and their results are cited with their audit labels preserved. ∎
*Status:* proved (positioning statement with citations; audit labels preserved).

---

## 11. Proof-dependency map

| Result | Directly uses | Ultimate inputs |
|---|---|---|
| Theorem A | (W1)–(W3) | definitions lock |
| Theorem B | Theorem A(b) | definitions lock |
| Theorem C | Theorem B | A(b), (W2) |
| Theorem D(a) | Theorem A(a), Identity (1), Lemma (Res), S a field | `CT1_FULL_PROOF.md` §6 (both verified correct Phase 2E) |
| Theorem D(b) | Theorem D(a), Theorem A(a) | as above |
| Theorem D(c) | explicit counterexamples | certified computations (finite, recorded) |
| Theorem D(d) | shift algebra only | `CT1_FULL_PROOF.md` §4 Steps 1–5 |
| Proposition E(a)–(c) | Theorems B, C, (W3) | — |
| Proposition E(d) | Identity (1), Lemma (Res), rank–nullity | — |
| Proposition E(e)–(g) | Theorem D(b) | — |
| Theorem F | Lemma (E) forms, κ = 0 | `CT3_EAQECC_FEASIBILITY.md` Prop 1–2 (strictness example corrected, S1) |
| Theorem G | Theorem F(a); alternating-form theory; ebit-repair lemma (imported, hypotheses verified) | BDH 2006; Wilde–Brun 2008 Thm 1; QIP 2019 |
| Example H | Theorems F, G + recorded finite computations | — |
| Propositions R1–R4 | definitions of both sides + cited audited theorems | literature audit labels preserved |

No result of this file depends on: Lemma (†) (false, withdrawn — S8); the (T1) adjoint identity in its old false form (corrected — S7); the old proof route of `CT1_AMENDMENT_PROOF.md` §2.3(ii) (broken, superseded); the old Regime-A conjecture label (withdrawn — proved as Theorem D); or any computational census (computations appear only as certification and counterexample evidence, never as proof).

---

## 12. Status register (proved / certified / open / not claimed)

**Proved (complete proofs in this file):** Theorems A, B, C, D(a)(b)(c)(d), F (κ = 0); Proposition E(a)–(g); Propositions R1–R4; the master-formula identity of Theorem G including (a)–(d) as an application of the standard conversion with verified hypotheses.

**Computationally certified (finite certifications; never used as proof):** every numerical value of Example H; the strictness family (9 distinct one-dimensional codes / 72 generator vectors over 𝔽₉, n = 1 — precision correction S9); the counterexample properties in Theorem D(c) (explicit objects, finitely verified); the sanity-check runs `PHASE_2E_REGIMEA_CONFIRMATION_OUTPUT.txt` (3,860 codes, 0 failures), `PHASE_2E_NU_EQ_LAMBDA_OUTPUT.txt` (300 codes, 0 failures), `PHASE_2E_ADJUDICATION_OUTPUT.txt` sections (A)–(F), `PHASE_2E_ADJUDICATION_DEF_OUTPUT.txt` section (D) (80/80), and the historical censuses (85,184 / 33,856 / 29,287 / 880 codes) within their recorded scopes.

**Explicitly not claimed / open (must appear with these labels in the paper):**
1. **General nonexistence of κ-Galois self-dual codes outside Regime A** — open; proved only in Regime A (Proposition E(g)) and for the rank-1 free family (dim_F g·S ≤ n < 3n/2). Not claimed in general.
2. **Regime C (p | n, non-semisimple)** — the dichotomy and invariance statements are neither claimed nor refuted there; the char-2 phenomenon CT2-C4 is recorded.
3. **κ ≠ 0 in the quantum layer (Theorems F, G)** — out of the proved scope; κ = 0 is a scope boundary (the classical Theorems A–E hold for all 0 ≤ κ < m).
4. **The double-dual clause "(C^{⊥κ})^{⊥κ} = C^{σ_{2κ}}-twisted"** — appeared in the historical (T1) statement; not verified in Phase 2E, not used by any result of this file, flagged (`CT1_AMENDED_THEOREMS.md` §1, correction marker S7).
5. **"W is an S-submodule"** in Proposition E(d) — observed true in 80/80 tested one-generator codes, unproved, unnecessary, dropped from the statements.
6. **Joint enumerators over non-reduced non-chain alphabets** (the source paper's closing suggestion) — plausible and our Theorems B–D supply its structural prerequisite, but no such enumerator is proved here; explicitly deferred.
7. **The literature asterisk** — novelty wording for every "new in the audited scope" label remains subject to the four paywalled PARTIAL sources (Li–Hou–Gao–Ma–Mi 2025; Gao–Wu–Fu 2023; Khan–Hossain–Islam 2026; Prakash–Patel–Islam 2025) and MathSciNet inaccessibility; no label is upgraded without direct full-text verification (standing rule).

**Correction register (all visible and dated in the source files):** S1–S6 (Phase 2C/2D, `CT3_QUANTUM_DIMENSION_DERIVATION.md` §4 and `CT3_CANDIDATE_CONSTRUCTIONS.md`); S7 (false (T1) adjoint identity, marker in `CT1_AMENDED_THEOREMS.md` §1); S8 (false Lemma (†), marker in `CT1_FULL_PROOF.md` §6); (W5) invariance clause (marker in `PHASE_1A_DEFINITIONS_LOCK.md`); R-T0c resolved (addendum in `CT1_REPAIR_REGISTER.md`); Regime-A status upgrades (`CT1_AMENDED_THEOREMS.md` §5, `CT1_AMENDMENT_PROOF.md` §2.3). This file incorporates every correction; no false statement remains in it.

---

**[2026-12-24, Phase 5 correction note (appended, additive; the text above is unchanged).**
Three statements in this file are affected by a slot-convention defect discovered in the Phase 5 supervisor review of the integrated manuscript (full record: `PHASE_5_SUPERVISOR_REVIEW.md`):

1. **Theorem B** ("hull = radical", the displayed identity with `φ_i(x, C) = 0` and `Rad(ΦC) = ⋂{z : φ_i(z, ΦC) = 0}`) — the left-slot forms are valid **only when σ² = id** (m | 2κ). Since the standing setting fixes `(Γ_i)_{ab} = φ_i(b_a, b_b)` with σ in the right slot of Def 2.1, the correct general statements are `h_κ(C) = {x ∈ C : φ_i(C, x) = 0}` and `Rad_R(ΦC) = ⋂{z ∈ ΦC : φ_i(ΦC, z) = 0}`. The proof's step "iff Φy ∈ ⋂{z : φ_i(z, ΦC) = 0}" swaps slots and is valid iff σ² = id. **Theorem B is FALSE as stated for σ² ≠ id** (explicit counterexample over 𝔽₂₇, κ = 1, n = 2, dim C = 3, λ-QT). The ancillary claims (F-linearity, total κ-isotropy) are correct for every κ.
2. **The §1 notation note** "the two stackings are transposes of each other blockwise and have the same rank, so every dimension statement is unaffected" is **false for σ² ≠ id**: the vertical stacking [Γ₁;Γ₂;Γ₃] equals Γ̃ᵀ with Γ̃ = (Γ₁ᵀ|Γ₂ᵀ|Γ₃ᵀ), and rank Γ̃ ≠ rank Γ in general when σ² ≠ id (explicit example in the Phase 5 review). The correct general dimension formula is `dim h_κ(C) = k − rank Γ̃` (proved for every F-linear C, every κ); for σ² = id, Γ̃ = Γ^σ entrywise and rank Γ̃ = rank Γ, so all printed forms and every computed value in this project (all over 𝔽₉/𝔽₄/𝔽₃, where σ² = id automatically) are unaffected.
3. **Consequences here**: Theorem C (the LCD criterion `rank Γ = k` and the generator condition `t·Γ = 0`) inherits the same σ² = id validity range; for σ² ≠ id the correct forms are `rank Γ̃ = k` and `t^σ·Γ̃ = 0`. Theorems A and D are unaffected: A by direct check, D because its proof uses the true hull C∩C^{⊥κ} and the correct dual conditions for every κ (Phase 5 hand-verification). In Proposition E, clauses (b), (c), (d) and the Regime-A clauses (e)–(g) are correct for every κ, but clause (a) (LCD ⟺ rank_F(Γ) = k) and the phrase "rank_F(Γ) = k" in Proposition R4 inherit the σ² = id validity range of Theorem C (correct general forms: rank Γ̃ = k). Theorems F and G and Example H are stated for κ = 0 and are unaffected in that scope; Propositions R1–R3 are unaffected. Branch arena/acd50401-skew-twist.]

---

**Phase 5.1 note (2026-12-24, additive; text above untouched).** The single item left open by the Phase 5 review — whether the general λ-QT hull-dimension statement is established when σ² ≠ id — is now closed, by proof, for the statement actually made in the manuscript. Theorem 3.5 there (i) is stated for every 𝔽-linear C ⊆ M (hence every λ-QT code), every κ, in all regimes A, B, C, with no invariance, freeness or coprimality hypothesis; (ii) reads dim h_κ(C) = k − rank Γ̃ and Φ(h_κ(C)) = {Σt_a b_a : t^σ·Γ̃ = 0} with Γ̃ = (Γ₁ᵀ|Γ₂ᵀ|Γ₃ᵀ); and (iii) has a complete valid proof (verified line by line again in Phase 5.1 and expanded to full explicitness in the manuscript). Proposition 3.12(a) (LCD ⟺ rank Γ̃ = k) follows from it. Two corrections to the record of the Phase 5 note above: (a) the old formula dim h = k − rank Γ is now precisely identified — it is the dimension of the LEFT-slot set {x∈C : φᵢ(x,ΦC)=0 ∀i}, not of the hull h; over 𝔽₂₇ at κ=1, n=2 there are explicit codes with dim h = 1 = k−rank Γ̃ but rank Γ ≠ rank Γ̃, so the Γ-form genuinely fails for the hull when σ² ≠ id (full data in PHASE_5_1_SCOPE_CLOSURE.md); (b) consequently the manuscript’s σ² = id restriction of the Γ-form is not merely cautious but necessary. Within the λ-QT class, rank Γ = rank Γ̃ held on all 4,000+ tested codes over 𝔽₂₇ at κ = 1 (and is provable at n = 1), but the manuscript claims neither direction of that question, and nothing in it depends on it. Theorems A, D–G, Example H, and Propositions E(b)–(g) are unaffected by Phase 5.1 beyond what the Phase 5 note records; Proposition E(a) keeps its σ² = id range as noted before. Branch: arena/acd50401-skew-twist.

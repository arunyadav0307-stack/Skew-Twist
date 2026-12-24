# HULL_INTERTWINEMENT_LEMMA

**Status:** PROVED (Lemma (E)) with a companion shift-adjoint lemma (S) and a falsified naive form (Proposition (N) + smallest counterexample). All statements use only `PHASE_1A_DEFINITIONS_LOCK.md`. Date 2026-12-22.

---

## 1. Why this lemma is central

Phase 0B identified "hull-intertwinement" as the outstanding proof obligation: the κ-Galois hull on the mixed alphabet must be transported to ordinary linear algebra on the coordinate expansion Φ(M) = 𝔽_q^{3n} before any dimension/generator computation is meaningful. Over v² = 0 the transport is **not** the naive one: the 𝔞-valued pairing is not the standard κ-pairing of the image. Lemma (E) gives the exact replacement and is therefore the load-bearing step of CT1.

## 2. Notation

Per the definitions lock: F = 𝔽_q, σ = σ_κ, D = F[v]/⟨v²⟩, M = F^n × D^n, Φ(a | d⁰+vd¹) = (a, d⁰, d¹) ∈ F^{3n}. Write z = (z¹, z², z³) ∈ F^{3n} for the three coordinate blocks. For u, w ∈ F^n set ⟨u, w⟩_σ = Σ_i u_i (w_i)^σ.

Define the three scalar σ-sesquilinear forms on F^{3n} (F-linear in the left slot, σ-semilinear in the right):

- φ₁(x, y) = ⟨x¹, y¹⟩_σ
- φ₂(x, y) = ⟨x², y²⟩_σ
- φ₃(x, y) = ⟨x², y³⟩_σ + ⟨x³, y²⟩_σ.

## 3. Lemma (E) — pairing expansion and hull intertwinement

**Lemma (E).** Let C ⊆ M be F-linear. Then for all x, y ∈ M:

⟨x, y⟩_κ = 0 in 𝔞 ⟺ φ₁(Φx, Φy) = φ₂(Φx, Φy) = φ₃(Φx, Φy) = 0 in F.

Consequently

h_κ(C) = Φ^{−1}(Rad(ΦC)),  Rad(ΦC) := ⋂_{i=1}^{3} { z ∈ ΦC : φ_i(z, ΦC) = 0 },

and, with k = dim_F C and Γ_i the Gram matrix of φ_i|_{ΦC} on any F-basis of ΦC,

dim_F h_κ(C) = k − rank_F(Γ₁ | Γ₂ | Γ₃),

where (Γ₁ | Γ₂ | Γ₃) is the horizontal concatenation. In particular Φ intertwines the hull with the intersection of the three radicals; the hull computation is ordinary F-linear algebra on F^{3n}.

**Proof.** Write x = (a | d⁰ + v d¹), y = (a' | d'⁰ + v d'¹). By definition

⟨x, y⟩_κ = Σ_i a_i (a'_i)^σ + Σ_i (d⁰_i + v d¹_i)(d'⁰_i + v d'¹_i)^σ.

The Frobenius on D is σ(d'⁰_i + v d'¹_i) = (d'⁰_i)^σ + v (d'¹_i)^σ (definitions lock W1). Multiplying in D with v² = 0:

(d⁰_i + v d¹_i)·((d'⁰_i)^σ + v (d'¹_i)^σ) = d⁰_i (d'⁰_i)^σ + v( d⁰_i (d'¹_i)^σ + d¹_i (d'⁰_i)^σ ).

Summing over i:

⟨x, y⟩_κ = ( Σ a_i (a'_i)^σ , Σ d⁰_i (d'⁰_i)^σ + v( Σ d⁰_i (d'¹_i)^σ + Σ d¹_i (d'⁰_i)^σ ) )
        = ( φ₁(Φx, Φy), φ₂(Φx, Φy) + v φ₃(Φx, Φy) ),

using the definitions of φ₁, φ₂, φ₃ and Φx = (a, d⁰, d¹), Φy = (a', d'⁰, d'¹). An element (f, g + v h) ∈ F × D vanishes iff f = g = h = 0. This proves the equivalence.

Then y ∈ C^{⊥κ} ⟺ φ_i(Φx, Φy) = 0 for all x ∈ C, i = 1,2,3 ⟺ Φy ∈ ⋂ᵢ {z ∈ ΦC : φ_i(z, ΦC) = 0} (the second slot runs over ΦC because Φ is a bijection C → ΦC). Intersecting with y ∈ C gives h_κ(C) = Φ^{−1}(Rad(ΦC)).

For the dimension formula: fix an F-basis b₁,…,b_k of ΦC and write z = Σ t_j b_j. Then z ∈ Rad(ΦC) ⟺ φ_i(z, b_l) = 0 for all i, l ⟺ Σ_j t_j φ_i(b_j, b_l) = 0 for all i, l (F-linearity in the left slot) ⟺ t·Γ_i = 0 for each i, where (Γ_i)_{jl} = φ_i(b_j, b_l). Hence Rad = kernel of the F-linear map t ↦ t·(Γ₁|Γ₂|Γ₃) and dim Rad = k − rank(Γ₁|Γ₂|Γ₃). Since Φ is an F-isomorphism, dim h = dim Rad. ∎

**Remarks (exactness of the statement).**
1. The three-forms structure is forced by v² = 0: the v-part of the 𝔞-valued pairing contains the **coupling** φ₃ and **no** ⟨x³, y³⟩ term. Both facts are used in CT1 and cannot be altered without changing the alphabet.
2. Each Γ_i is σ-sesquilinear-adjoint data but the rank formula only uses F-linearity of the left slot; no freeness of C enters.
3. Lemma (E) is an intertwinement of the *hull*, not of the *dual*: Φ(C^{⊥κ}) is described by the three conditions jointly, and (see below) is not a standard dual of Φ(C).

## 4. Lemma (S) — shift adjoint (companion; needed for CT1 (T1))

**Lemma (S).** Let S_λ denote the up-shift on F^n and D^n given by (S_λ u)_j = u_{j+1} (0 ≤ j < n−1), (S_λ u)_{n−1} = λ^{σ^{−1}} u_0. Then for all x, y ∈ M:

⟨T_λ x, y⟩_κ = ⟨x, S_λ y⟩_κ,

and S_λ = T_ν^{−1} with ν = λ^{−σ^{−1}}. Consequently, if C is λ-QT then C^{⊥κ} is ν-QT.

**Proof.** By Lemma (E) it suffices to check the three forms separately; each has the same shape Σ_i u_i (w_i)^σ, so prove the one-block identity: for u, w ∈ F^n,

⟨T_λ u, w⟩_σ = λ u_{n−1} w_0^σ + Σ_{i=1}^{n−1} u_{i−1} w_i^σ = Σ_{j=0}^{n−2} u_j w_{j+1}^σ + λ u_{n−1} w_0^σ.

On the other hand ⟨u, S_λ w⟩_σ = Σ_{j=0}^{n−2} u_j (w_{j+1})^σ + u_{n−1} (λ^{σ^{−1}} w_0)^σ = Σ_{j=0}^{n−2} u_j w_{j+1}^σ + u_{n−1} λ w_0^σ, because σ(λ^{σ^{−1}}) = λ and σ is multiplicative. The two expressions agree. The same identity holds for the mixed form φ₃ because it is a sum of two terms of this shape. For the second claim: (T_ν^{−1} w)_j = w_{j+1} for j < n−1 and (T_ν^{−1} w)_{n−1} = ν^{−1} w_0 = λ^{σ^{−1}} w_0 = (S_λ w)_{n−1}. Finally, if T_λ(C) = C then for y ∈ C^{⊥κ} and all x₀ ∈ C: 0 = ⟨T_λ x₀, y⟩ = ⟨x₀, S_λ y⟩, so S_λ y ∈ C^{⊥κ}; since S_λ = T_ν^{−1} and C^{⊥κ} is F-linear, T_ν(C^{⊥κ}) = C^{⊥κ}. ∎

(Lemma (S) was also checked computationally for F₄, n = 3, κ = 0 and κ = 1, 500 random pairs each — `ct1_verification.py`, tests T1a/T1b.)

## 5. Proposition (N) — the naive form is false

**Proposition (N).** In general Φ(C^{⊥κ}) ≠ (ΦC)^{⊥κ,std}, where the right side is the standard κ-dual of ΦC ⊆ F^{3n} w.r.t. Σ x¹y¹^σ + x²y²^σ + x³y³^σ. Equivalently: "apply the field-code dual to the expansion" computes the wrong hull.

**Smallest counterexample.** n = 1, any q, κ = 0. M = F × D and C = span_F{(1 | v)} (this code is λ-QT for every λ, since T_λ = scalar λ on n = 1 and C is F-linear). Then:

- True dual: y = (y_F | y⁰ + v y¹) ∈ C^{⊥κ} ⟺ for all t ∈ F: φ₁ = t y_F = 0, φ₂ = 0·y⁰ = 0 (auto), φ₃ = t y⁰ + 0 = 0 ⟹ y_F = 0, y⁰ = 0. So C^{⊥κ} = {(0 | v y¹)} = span{(0 | v)}, and h_κ(C) = 0.
- Naive: Φ(C) = span{(1, 0, 1)} ⊆ F³; its standard κ-dual is {(z₁,z₂,z₃) : z₁ + z₃ = 0}, of dimension 2, whereas Φ(C^{⊥κ}) = span{(0,0,1)} has dimension 1.

Dimension mismatch 2 ≠ 1: the naive intertwinement fails already at n = 1. The discrepancy is exactly the missing ⟨x³, y³⟩ term and the extra coupling condition of φ₃ (v² = 0). Any hull-dimension computation that treats Φ(C) as an ordinary field code with the standard κ-pairing is invalid over this alphabet. (Verified computationally in `ct1_verification.py`, test N1.)

**Consequence.** The correct statement of intertwinement is Lemma (E): the hull corresponds to the intersection of the *three* radicals of the sesquilinear forms φ₁, φ₂, φ₃. CT1 is built on this, not on a field-style dual.

## 6. Hypotheses actually used

- v² = 0 and the ring law of D (for (E)); if v² = v instead, the pairing splits into two independent κ-pairings and (E) changes form — the lemma is alphabet-specific by design.
- F-linearity of C (for the dimension formula; the hull identity itself holds for additive codes too).
- σ a ring endomorphism (for (S)); no hypothesis 2κ ≡ 0 (mod m) is needed anywhere in (E)/(S); the involution property of ⊥κ is not used in CT1.

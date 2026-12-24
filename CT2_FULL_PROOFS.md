# CT2 — FULL PROOFS

**Date:** 2026-12-22 · **Branch:** arena/acd50401-skew-twist. Notation per `CT2_EXACT_THEOREM_STATEMENTS.md`. Every implication is derived; hypotheses are stated with each lemma.

---

## 0. Standing facts (from CT1, used as black boxes)

(L1) **Lemma (E) forms.** The 𝔄-pairing decomposes as ⟨x|y⟩ = (φ₁(x, y) | φ₂(x, y) + v φ₃(x, y)) ∈ F × (F + vF), product ring; zero in 𝔄 ⟺ φ₁ = φ₂ = φ₃ = 0. Each φ_i is F-bilinear on M × M (σ acts only in the second slot; for fixed second argument the form is F-linear in the first).

(L2) **T0b.** h_κ(C) = C ∩ C^{⊥κ} = {x ∈ C : φ_i(x, C) = 0, i = 1, 2, 3} = Φ^{−1}(Rad(ΦC)).

(L3) **T1.** C^{⊥κ} is ν-QT with ν = λ^{−σ^{−1}}; the adjoint of T_λ is T_ν^{−1} (wrap λ^{σ^{−1}}).

(L4) **Nondegeneracy.** The forms separate points of M: for 0 ≠ x ∈ M there is y with ⟨x|y⟩ ≠ 0; consequently dim_F C + dim_F C^{⊥κ} = 3n. [PROOF COMPLETED in Phase 3, 2026-12-22 — correction S11: the implication 'nondegenerate ⟹ dim_F C^{⊥κ} = 3n − dim_F C' is not immediate from the nondegeneracy statement alone; a complete proof requires the σ-substitution z = Φ(y)^σ, nondegeneracy of the F-bilinear coupling form B, and finiteness of F. The statement is TRUE; the complete proof is supplied in the manuscript, Lemma 3.4 (manuscript_core_sections_2-4.tex). No statement changes; only the proof obligation is discharged.]

---

## 1. CT2-T1: LCD ⟺ rank_F(Γ) = k

**Setup.** Fix an F-basis b_1, …, b_k of Φ(C) ⊆ F^{3n} (identifying C with its Φ-image; dim_F C = k). Define the F-linear map
  Ψ: C → F^{3k}, Ψ(x) = (φ_i(x, b_j))_{1≤i≤3, 1≤j≤k}.
By (L2), h_κ(C) = ker Ψ. By rank–nullity over F: dim_F h = k − rank_F(Ψ). The matrix of Ψ in the chosen bases is exactly the stacked Gram Γ = (Γ₁|Γ₂|Γ₃) (rows indexed by (i, j), columns by the basis coordinates). Therefore

  **dim_F h_κ(C) = k − rank_F(Γ)**,

and C is LCD (h = 0) ⟺ rank_F(Γ) = k. ∎

**Hypotheses used:** (L1) F-bilinearity of the forms (valid over any F_q, any κ); (L2); nothing else. No semisimplicity, no separability, no freeness, **no hypothesis on λ** — the formula holds in the λ ≠ ν regime as well as λ = ν (the CT1 statement restricted to λ = ν is conservative; the derivation never used ν = λ). Verified across 8 regimes (`CT2_INDEPENDENT_VERIFICATION_OUTPUT.txt` V2: 0 violations of the equivalence on 960 random modules; the dimension identity itself on every code of the censuses).

**Honest status:** this is a rank–nullity consequence of T0b and the linear-algebra of the Gram map. It is not a deep new theorem; its value is (i) the correct coupling-inclusive Γ over this alphabet, (ii) regime-independence, (iii) it is exactly the criterion needed for LCD constructions in Phase 2B.

---

## 2. CT2-T2: self-orthogonal ⟺ Γ = 0

**Proof.** C ⊆ C^{⊥κ} ⟺ ⟨x|y⟩ = 0 in 𝔄 for all x, y ∈ C ⟺ (L1) φ_i(x, y) = 0 for all i and all x, y ∈ C. By bilinearity this holds iff φ_i vanishes on all basis pairs, i.e. Γ = 0. ∎ (Both directions immediate.)

**Structural Lemma 2a (pure-v codes are self-orthogonal).** Let W ⊆ S be an S-submodule (ideal) and C = v·W = {(0 | v w) : w ∈ W}. For x = (0|vw), y = (0|vw'): φ₁ = 0 (u-parts zero), φ₂ = 0 (d₀-parts zero), φ₃ = Σ(0·w' + w·0) = 0. Hence Γ = 0 and C ⊆ C^{⊥κ}, h = C. Holds in every characteristic, every regime, any S (field or not). ∎

**Structural Lemma 2b (field-S dichotomy regime).** If S is a field and λ^{1+σ^{−1}} ≠ 1: C self-orthogonal ⟺ C ∈ {0, V}.  
(⇒) C self-orthogonal ⟹ h = C. By repaired T2b (see §5) h ∈ {0, V} hence C ∈ {0, V}. (⇐) C = 0 trivial; C = V = v·S is Lemma 2a. ∎

**Structural Lemma 2c (char-2 boundary).** In char 2 with p | n there are self-orthogonal codes with C ⊄ V: hand example CT2-C4 (𝔽₄, n = 2, λ = 1, S = 𝔽₄[x]/((x+1)²), C = S·(0 | 1 + x)): φ₂ on the d₀-word a = (1,1): Σ_k a_k² = 1 + 1 = 0 and all shifted autocorrelations vanish because they carry a factor 2 = 0. In char ≠ 2 the shifted autocorrelation is 2a₀a₁·λ' ≠ 0 for such words — no example exists in the tested scope (full censuses at n = 2, 𝔽₉, both split-S and field-S: the only nonzero self-orthogonal codes are the pure-v ideal codes: 3 and 1 respectively). ∎ (The char ≠ 2 nonexistence in general is NOT claimed as a theorem.)

---

## 3. CT2-T3: self-duality

**Criterion.** C = C^{⊥κ} ⟹ C ⊆ C^{⊥κ} ⟹ Γ = 0; and by (L4) 2 dim C = 3n. Conversely Γ = 0 and 2k = 3n give C ⊆ C^{⊥κ} and dim C = 3n/2 = dim C^{⊥κ} ⟹ C = C^{⊥κ}. ∎

**Nonexistence in the field-S dichotomy regime.** Self-orthogonal C ∈ {0, V} (Lemma 2b) with dim ≤ n < 3n/2 for n ≥ 1. Hence no self-dual codes. ∎

**One-generator family.** dim_F g·S ≤ n < 3n/2. Hence none. ∎

**General existence.** Open. Evidence: full censuses n = 2, 𝔽₉ (33,856 + 13,287 codes): max self-orthogonal dim = 2 < 3; 2,000 random modules over n ∈ {2, 3, 4} in 8 regimes: none; n = 3 has 3n/2 ∉ ℤ (any q). Nonexistence for all parameters is NOT claimed.

---

## 4. CT2-C1: one-generator specializations

C = g·S, h = g·W with W and Ann(g) as in C1b: dim_F h = dim_F W − dim_F Ann(g), Ann(g) ⊆ W.

**LCD.** h = 0 ⟺ dim_F W = dim_F Ann(g) ⟺ W = Ann(g) (inclusions of F-spaces with equal dimension). The three congruences of C1b define W; LCD ⟺ their solution set is exactly Ann(g) = Ann(g₁) ∩ Ann(g₂) ∩ Ann(g₃). Ann(g_i) = ⟨f/ gcd(f, g_i)⟩ computable in S. ∎

**Self-orthogonal.** g·S ⊆ (g·S)^{⊥κ} ⟺ φ_i(g·s, g·t) = 0 for all s, t ∈ S and all i. The first slot spans {T_λ^ℓ g} and the second {T_λ^m g} (S-multiplication = shifts with λ-wrap). By the shift-adjoint identity, φ_i(T^ℓ g, T^m g) is a nonzero wrap-scalar multiple of φ_i(g, T^{m−ℓ} g); hence the full family reduces to the n conditions φ_i(g, T^m g) = 0 (m = 0..n−1, i = 1, 2, 3). Expanding the third: φ₃(g, T^m g) = Σ_k ((g₂)_k ((g₃)_{k+m})^σ + (g₃)_k ((g₂)_{k+m})^σ) with x^n − λ wraps at the boundary — the **coupling congruence family**. ∎

**Self-dual.** §3. ∎

---

## 5. The field-S dichotomy (repaired T2b) and CT2-D1

**Statement (used).** If x^n − λ is irreducible and λ^{1+σ^{−1}} ≠ 1: h ∈ {0, V}, with h = V iff C = A₀ × V; and non-separable C has h = 0.

**Status of the proof.** The CT1 proof (T2a applied to h via T0c) has the gap recorded in Part III [A-1]: T0c fails outside field-S. Inside field-S the dichotomy is verified exhaustively (Phases 1A/1B: 8,324 + 13,287 codes, 0 violations) and the T2a-application route works once T0c is established there; a complete non-circular field-S proof of T0c is **not** claimed complete here — the statement is verified computationally and the proof obligation is flagged. CT2's main criteria (T1–T3, C1) do NOT depend on this statement; CT2-D1 is a corollary offered under the field-S hypothesis with this proof caveat.

**Proof of CT2-D1 (conditional on the dichotomy).** LCD ⟺ h = 0 ⟺ ¬(h = V) ⟺ C ≠ A₀ × V for every A₀ (T2b's iff). Self-orthogonal ⟺ h = C ∈ {0, V} (Lemma 2b). ∎

---

## 6. Where the coupling term enters (summary; full analysis in CT2_COUPLING_ANALYSIS.md)

- LCD: the criterion rank_F(Γ) = k couples the u/d₀-blocks through Γ₃ = (⟨b²,b³⟩ + ⟨b³,b²⟩): dropping the cross term (v² = v alphabet) changes the rank and therefore LCD status (witnesses in CT2_COUNTEREXAMPLES_AND_LIMITATIONS.md).
- Self-orthogonality: Γ₃ = 0 is one of the three conditions; on pure-v codes it vanishes identically (v² = 0), which is why Lemma 2a holds.
- One-generator: the coupling congruence g₂(g₃)^* + g₃(g₂)^* = 0 is exactly the Γ₃-block condition at rank 1.

---

## 7. Characteristic / block-length / automorphism-order dependence

- **Characteristic:** all criteria are characteristic-free (F-linear algebra). The *structural* classification of self-orthogonal codes depends on p through char-2 autocorrelation (Lemma 2c).
- **Block length n:** only through x^n − λ's factorization (dichotomy hypothesis) and the self-duality parity (2k = 3n needs n even... 3n even ⟺ n even); p | n changes S's semisimplicity but not the criteria.
- **Automorphism order m = ord(κ) / σ:** the criteria hold for all κ; σ enters the forms' second slot and ν = λ^{−σ^{−1}}; the adjoint wrap λ^{σ^{−1}} is κ-sensitive (verified in 𝔽₈, m = 3, σ ≠ σ^{−1}).

---

**[2026-12-24, Phase 5 correction note (appended, additive; the text above is unchanged).**
Phase 5 supervisor review of the integrated manuscript found that the slot-convention issue in (L2) T0b propagates into this file: (L2) as printed (`{x ∈ C : φ_i(x, C) = 0}`) and Rad as defined there are valid only when **σ² = id** (m | 2κ); for σ² ≠ id they are false (explicit counterexample over 𝔽₂₇, κ = 1, n = 2 — see `PHASE_5_SUPERVISOR_REVIEW.md`). Consequently: **CT2-T1** ("dim_F h = k − rank_F(Γ); LCD ⟺ rank_F(Γ) = k") holds as printed for σ² = id — which includes every census cited in this file (all over 𝔽₉/𝔽₄/𝔽₃, where σ² = id automatically) — but for σ² ≠ id the correct statements are `dim h = k − rank Γ̃` and `LCD ⟺ rank Γ̃ = k` with `Γ̃ = (Γ₁ᵀ|Γ₂ᵀ|Γ₃ᵀ)`; the proof's step "By (L2), h_κ(C) = ker Ψ" uses the left-slot form and is valid iff σ² = id. **CT2-T2 and CT2-T3** are correct for every κ (their derivations use only Lemma (E) and the dual-dimension identity (L4), both verified in Phase 5). §4's one-generator results (C1) are correct for every κ. Branch arena/acd50401-skew-twist.]

---

**Phase 5.1 note (2026-12-24, additive; text above untouched).** The closure of the σ² ≠ id scope is complete. The general statement is proved for every 𝔽-linear C ⊆ M (in particular every λ-QT code), every κ: h_κ(C) = {x∈C : φᵢ(Φc,Φx)=0 ∀c∈C} (right slot), dim h_κ(C) = k − rank Γ̃ with Γ̃ = (Γ₁ᵀ|Γ₂ᵀ|Γ₃ᵀ), and Φ(h_κ(C)) = {Σt_a b_a : t^σ·Γ̃ = 0}; the proof (Theorem 3.5 of the assembled manuscript) is complete and valid, and Proposition 3.12(a) (LCD ⟺ rank Γ̃ = k) follows from it directly. The identity (L2)/T0b of this file remains correct exactly when σ² = id, as recorded in the Phase 5 note; the correct general forms are the ones just displayed. Additionally, the relation dim L = k − rank Γ holds for the LEFT-slot set L = {x∈C : φᵢ(x,ΦC)=0 ∀i} for every κ and every 𝔽-linear C (two-line rank–nullity, recorded in PHASE_5_1_SCOPE_CLOSURE.md); the old printed Γ-form was a correct formula for L, not for the hull h. Explicit 𝔽₂₇, κ=1, n=2 codes with rank Γ = 2 ≠ 1 = rank Γ̃, dim h = 1 = k − rank Γ̃ and dim L = 0 = k − rank Γ are recorded there. Nothing in CT2-T2/T3 or §4 (C1) changes. Branch: arena/acd50401-skew-twist.

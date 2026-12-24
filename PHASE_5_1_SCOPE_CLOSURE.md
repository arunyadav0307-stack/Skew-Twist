# Phase 5.1 — Scope Closure: Theorem 3.5(a) and Proposition 3.12(a)

Date: 2026-12-24 (UTC). Branch: `arena/acd50401-skew-twist`. Base at start: `1bb681e` (= origin).
Commissioned objective: close the one item left open by the Phase 5 review — "Theorem 3.5(a): general λ-QT case at σ² ≠ id is not established" / "Proposition 3.12(a): its earlier proof depended on the affected result" — with the smallest mathematically honest change, and freeze the mathematical scope. No new literature search was run; no new research direction was taken up; the work below is proof, counterexample, and correction only.

---

## 1. What was actually inspected

The current files themselves, not the Phase 5 report alone: `main_research_paper.tex` (all 1,453 lines at start of this phase, then the regenerated 1,489-line version — definitions, statements and proofs of §2–§3, abstract, introduction, conclusion), `manuscript_core_sections_2-4.tex` (the historical body), `PHASE_5_SUPERVISOR_REVIEW.md`, `verify_all.py` (κ = 0 throughout), `MAIN_THEOREMS_DRAFT.md`, `CT2_FULL_PROOFS.md`, and independent computations newly written for this phase (`phase51/` in the workspace: fresh 𝔽₂₇ arithmetic built from scratch — field axioms, σ-homomorphism property, σ² ≠ id, σ³ = id all verified before any use). During this work a bug in my own first rank routine was found and corrected (`x^26 = 1` used where `x^25 = x⁻¹` is correct in 𝔽₂₇ˣ); **all numerical statements below were re-run with the corrected routine**, and every claim that matters is additionally proved by hand in this document — computation is used only as corroboration and as exact checking of explicit finite objects, never as a substitute for proof.

---

## 2. Exactly which version of Theorem 3.5 the manuscript stated

The manuscript did **not** state the old formula `dim h = k − rank Γ` (with the horizontal Γ = (Γ₁|Γ₂|Γ₃)). After the Phase 5 repairs it stated:

> **Theorem 3.5 (as found, verbatim in relevant part).** *Let C be a λ-QT code of dimension k and {bₐ} an 𝔽-basis of Φ(C), with Γ as in (2.5). Put Γ̃ = (Γ₁ᵀ | Γ₂ᵀ | Γ₃ᵀ), so that (Γ̃)₍ᵢ,ᵦ₎,ₐ = (Γᵢ)ᵦₐ. Then (a) dim_𝔽 h_κ(C) = k − rank_𝔽(Γ̃); the right side is independent of the chosen basis; (b) Φ(h_κ(C)) = {Σₐ tₐ bₐ : t ∈ 𝔽^{1×k}, t^σ·Γ̃ = 0}; … Both statements hold in Regimes A, B and C alike, with no freeness or coprimality hypothesis. If σ² = id then Γ̃ = Γ^σ entrywise, so rank_𝔽(Γ̃) = rank_𝔽(Γ) and t^σ·Γ̃ = 0 is equivalent to t·Γ = 0; in that case the statements read dim_𝔽 h_κ(C) = k − rank_𝔽(Γ) and Φ(h_κ(C)) = {Σₐ tₐ bₐ : t·Γ = 0}.*

So the version in force was the **Γ̃-version, for every κ and every regime** — and the open question of the Phase 5 report concerned (i) whether this statement is actually proved, and (ii) the fate of the old Γ-form within the λ-QT class at σ² ≠ id. Both are resolved below.

## 3. Resolution of Theorem 3.5(a): **Option A — proved in full**

I re-derived the proof line by line and it is complete and valid. The statement is in fact true for **every 𝔽-linear C ⊆ M** (λ-QT invariance is nowhere used), every κ, in every regime. The proof, written out in full (this is also the proof now in the manuscript, expanded to explicitness there):

**Theorem.** *Let C ⊆ M be 𝔽-linear of dimension k, let {b₁,…,b_k} be an 𝔽-basis of Φ(C) ⊆ 𝔽^{3n}, and let Γᵢ = (φᵢ(bₐ,b_b))_{a,b} (i = 1,2,3), Γ̃ = (Γ₁ᵀ | Γ₂ᵀ | Γ₃ᵀ) ∈ 𝔽^{k×3k} with (Γ̃)_{a,(i,b)} = (Γᵢ)_{ba}. Then for every κ and in Regimes A, B, C alike:*
*(a) dim_𝔽 h_κ(C) = k − rank_𝔽(Γ̃), and rank_𝔽(Γ̃) is independent of the chosen basis;*
*(b) Φ(h_κ(C)) = { Σₐ tₐ bₐ : t ∈ 𝔽^{1×k}, t^σ·Γ̃ = 0 }.*

*Proof.* Φ: M → 𝔽^{3n} is an 𝔽-linear bijection (profile map), so dim_𝔽 Φ(C) = k and every z ∈ Φ(C) is uniquely z = Σₐ tₐ bₐ with t ∈ 𝔽^{1×k}. Since Φ is a bijection, Φ(h_κ(C)) = Φ(C) ∩ Φ(C^{⊥_κ}); for z ∈ Φ(C) we have Φ⁻¹(z) ∈ C automatically, so z ∈ Φ(h_κ(C)) ⟺ Φ⁻¹(z) ∈ C^{⊥_κ} ⟺ ⟨c,Φ⁻¹(z)⟩_κ = 0 for all c ∈ C. By Lemma 2.5 (the coupling expansion, valid for all x,y ∈ M and every κ: ⟨x,y⟩_κ = (φ₁(Φx,Φy), φ₂(Φx,Φy) + v·φ₃(Φx,Φy))), this holds iff φᵢ(Φc,z) = 0 for all c ∈ C and i = 1,2,3. Since Φ is 𝔽-linear, {Φc : c ∈ C} = Φ(C) = span_𝔽{bₐ}; since each φᵢ is additive and 𝔽-linear in the left slot, this is equivalent to φᵢ(b_b,z) = 0 for all b and i. Each φᵢ is additive and σ-semilinear in the right slot, hence φᵢ(b_b, Σₐ tₐ bₐ) = Σₐ tₐ^σ φᵢ(b_b,bₐ) = Σₐ tₐ^σ (Γᵢ)_{ba}. Therefore, with (t^σ·Γ̃)_{(i,b)} = Σₐ tₐ^σ (Γ̃)_{a,(i,b)} = Σₐ tₐ^σ (Γᵢ)_{ba}:

  z ∈ Φ(h_κ(C)) ⟺ t^σ·Γ̃ = 0.  … (∗)

This proves (b). For (a): Φ restricted to h_κ(C) is an 𝔽-linear bijection h_κ(C) → Φ(h_κ(C)), and t ↦ Σₐ tₐ bₐ is an 𝔽-linear isomorphism 𝔽^{1×k} → Φ(C); by (∗), Φ(h_κ(C)) is the image under it of S := {t ∈ 𝔽^{1×k} : t^σ·Γ̃ = 0}, so dim_𝔽 h_κ(C) = dim_𝔽 S. The map τ: t ↦ t^σ is a bijection of 𝔽^{1×k} (inverse s ↦ s^{σ⁻¹}, entrywise), and τ(S) = {s : s·Γ̃ = 0} =: T, the right kernel of the 𝔽-linear map 𝔽^{1×k} → 𝔽^{1×3k}, s ↦ s·Γ̃; by rank–nullity dim_𝔽 T = k − rank_𝔽(Γ̃). (τ is semilinear, but that does not change the dimension of the preimage: if s¹,…,s^d is an 𝔽-basis of T, then tʲ := (sʲ)^{σ⁻¹} satisfies: t ∈ S ⟺ t^σ ∈ T ⟺ t ∈ span_𝔽{t¹,…,t^d}, because (Σ αⱼ tʲ)^σ = Σ αⱼ^σ sʲ and σ is injective on coefficients; and the tʲ are 𝔽-independent, since Σ αⱼ tʲ = 0 ⟹ Σ αⱼ^σ sʲ = 0 ⟹ αⱼ = 0.) Hence dim_𝔽 S = d = k − rank_𝔽(Γ̃), proving (a). Finally, (a) was proved for an arbitrary basis {bₐ} of Φ(C), and its left-hand side dim_𝔽 h_κ(C) is defined without a basis; therefore k − rank_𝔽(Γ̃), and in particular rank_𝔽(Γ̃), is independent of the chosen basis. ∎

**Verification of each ingredient, with its source in the manuscript:** Φ 𝔽-linear bijection (eq. 2.3, stated); forms additive, left 𝔽-linear, right σ-semilinear (stated before eq. 2.4, and immediate from φᵢ(x,y) = ⟨xⁱ,yⁱ⟩_σ etc. with ⟨u,w⟩_σ = Σ uⱼ wⱼ^σ); Lemma 2.5 with its complete proof (componentwise vanishing in the product ring 𝔄 = 𝔽 × D, valid for every κ, no slot exchange); C^{⊥_κ} defined with the hull element in the right slot (Definition 2.1). No step uses irreducibility, squarefreeness, p∤n, freeness, coprimality, or T_λ-invariance. **Conclusion: the general λ-QT case at σ² ≠ id is established; the statement is proved in full.**

The σ² = id clause of the theorem is also correct as printed: if σ² = id then (φᵢ(u,v))^σ = φᵢ(v,u) for all u,v ∈ 𝔽^{3n} (direct check: (Σ uⱼ vⱼ^σ)^σ = Σ uⱼ^σ vⱼ^{σ²} = Σ uⱼ^σ vⱼ = φ₁(v,u), likewise for φ₂ and φ₃), hence (Γᵢ)_{ba} = φᵢ(b_b,bₐ) = (φᵢ(bₐ,b_b))^σ, so Γ̃ = Γ^σ entrywise; entrywise application of σ preserves rank, and (t·Γ)^σ = t^σ·Γ̃, so t^σ·Γ̃ = 0 ⟺ t·Γ = 0. Thus for σ² = id (equivalently m | 2κ; in particular κ = 0) the old Γ-forms are correct and are in the manuscript.

## 4. The fate of the old Γ-form at σ² ≠ id: **false in general, removed from scope — and the removal was necessary**

The Phase 5 report left this "not established". It is now decided, in both directions that matter:

**(i) The old formula dim h = k − rank Γ is false for 𝔽-linear C when σ² ≠ id — explicit counterexample (fully verified).** Let 𝔽 = 𝔽₂₇ = 𝔽₃[w]/⟨w³ − w + 1⟩ (irreducible: the polynomial has no root in 𝔽₃), κ = 1, σ : x ↦ x³ (σ² ≠ id, σ³ = id), n = 2. In profile coordinates 𝔽₂₇⁶ = (𝔽₂₇²)³ take
b₁ = (0, w, 0), b₂ = (0, 0, u), where w = ((0,0,1),(1,2,1)), u = ((0,0,1),(0,1,0)) ∈ 𝔽₂₇² (elements of 𝔽₂₇ are written as coefficient triples in the basis 1, w, w²), and C := Φ⁻¹(span{b₁,b₂}) ⊆ M, k = 2. Then (all values recomputed in this phase with corrected arithmetic):
⟨w,w⟩_σ = (0,1,1), ⟨w,u⟩_σ = 0, ⟨u,w⟩_σ = (1,1,2) ≠ 0 (slot asymmetry);
Γ₁ = 0, Γ₂ = [[q,0],[0,0]], Γ₃ = [[0,0],[r,0]] with q = (0,1,1), r = (1,1,2);
**rank_𝔽(Γ) = 2** (the two rows of (Γ₁|Γ₂|Γ₃) are independent) while **rank_𝔽(Γ̃) = 1** (the second row of (Γ₁ᵀ|Γ₂ᵀ|Γ₃ᵀ) vanishes);
dim_𝔽 h_κ(C) = 1 = k − rank Γ̃ (Theorem 3.5(a) holds), and the generator set {Σtₐbₐ : t^σ·Γ̃ = 0} equals Φ(h) (Theorem 3.5(b) holds); but **k − rank Γ = 0 ≠ 1 = dim h_κ(C)** — the old printed formula is false here. The code is not T_λ-invariant for the tested λ ∈ {1, w², 1+w}, so it does not by itself refute the old formula inside the λ-QT class; see (iii).

**(ii) The exact meaning of the old formula: it is the dimension of the left-slot set.** Define L := {x ∈ C : φᵢ(x,Φc) = 0 for all c ∈ C and i = 1,2,3} — the "hull" as the original pre-Phase-5 text defined it (hull element in the left slot). Then, for every 𝔽-linear C and every κ: **dim_𝔽 L = k − rank_𝔽(Γ).** *Proof:* z = Σ tₐ bₐ ∈ Φ(L) ⟺ φᵢ(z,b_b) = 0 ∀b,i ⟺ Σₐ tₐ (Γᵢ)_{ab} = 0 ∀i,b (left slot 𝔽-linear — no σ) ⟺ Γᵀ t = 0; rank–nullity gives dim = k − rank(Γᵀ) = k − rank Γ. ∎ On the counterexample above: dim L = 0 = k − rank Γ ✓, while dim h = 1. So the original manuscript computed a correct dimension formula — for the **left radical L**, while calling it the hull h. This also explains the set-level discrepancy recorded in Phase 5: h ≠ L is possible when σ² ≠ id (confirmed there and re-confirmed here: on the λ-QT code C = S·(0|e|0) + S·(0|0|u) over 𝔽₂₇, κ = 1, n = 2 with λ = w², e = ((2,0,0),(1,2,2)), u = ((0,0,1),(1,1,2)): dim C = 3, |C| = 19683, T_λ-invariant, rank Γ = rank Γ̃ = 2, dim h = dim L = 1, but h ≠ L as sets). For σ² = id one has L = h and rank Γ = rank Γ̃, and everything in the original text is correct — which is exactly the range the manuscript now states.

**(iii) Inside the λ-QT class, at σ² ≠ id: nothing is claimed, and nothing needs to be.** Whether rank Γ = rank Γ̃ is forced by T_λ-invariance is not decided here: it held for all 4,000+ λ-QT codes tested over 𝔽₂₇ at κ = 1 (λ ∈ {1, w², w−1, 1+w+2w², 1+2w+2w², 2w², 1+w, 2, 2+2w+w²}, dimensions up to 6), it is true for n = 1 by direct structural analysis (each Γᵢ then has rank ≤ 1 and the column spaces are spanned by σ-related vectors of the same dimension), and the natural counterexample family (both generators T_λ-eigenvectors) is provably excluded (for eigenvectors w = α(1,μ), u = β(1,ν) with μ² = ν² = λ, one has 1 + μν^σ = 1 + νμ^σ, so the two slot values coincide). But this is *not* claimed as a theorem in either direction: the manuscript's Γ-form appears **only** under the proved hypothesis σ² = id, where it is correct; its σ² ≠ id form is not asserted. That is the honest scope freeze: the removal of the Γ-form from the σ² ≠ id range is necessary by (i) and exact by (ii).

## 5. Resolution of Proposition 3.12(a)

As now stated in the manuscript (label `prop:criteria`): *Let C be a λ-QT code, any regime, any module type. Then (a) C is κ-Galois LCD if and only if rank_𝔽(Γ̃) = k (here Γ̃ = (Γ₁ᵀ | Γ₂ᵀ | Γ₃ᵀ) is the coupling-inclusive Gram matrix of Theorem 3.5, formed from the right-slot forms (2.4), and the hull is the right-slot hull of Definition 2.1; when σ² = id this reads rank_𝔽(Γ) = k); (b) C ⊆ C^{⊥_κ} iff Γ = 0 (equivalently Γ̃ = 0); (c) C = C^{⊥_κ} iff Γ = 0 (equivalently Γ̃ = 0) and 2k = 3n; (d) …* The proof of (a) is: h_κ(C) = 0 ⟺ dim_𝔽 h_κ(C) = 0 (h_κ(C) is an 𝔽-subspace, Theorem 3.3) ⟺ rank_𝔽(Γ̃) = k, by Theorem 3.5(a). Each commissioned requirement holds: **correct matrix and rank** (Γ̃ = (Γ₁ᵀ|Γ₂ᵀ|Γ₃ᵀ) of size k×3k, so rank Γ̃ ≤ k and rank Γ̃ = k is exactly the vanishing of k − rank Γ̃; the index placement in the theorem statement was corrected from (Γ̃)_{(i,b),a} to (Γ̃)_{a,(i,b)} so that t^σ·Γ̃ is a well-formed row-vector product and the displayed entry identity matches the matrix’s size); **correct slot convention** (the hull is h_κ(C) = C ∩ C^{⊥_κ} with the hull element in the right slot, Definition 2.1, and Γ̃ is built from the right-slot forms — both now spelled out in the statement); **precisely stated hypotheses** (λ-QT code, any regime, any module type, any κ — the same range in which Theorem 3.5 is proved); **follows from a proved theorem** (Theorem 3.5(a), proved in full in §3 above). The additions "(equivalently Γ̃ = 0)" in (b),(c) are true for every κ (Γ = 0 ⟺ all φᵢ(bₐ,b_b) = 0 ⟺ all φᵢ(b_b,bₐ) = 0 ⟺ Γ̃ = 0) and prevent notational misreading. **Classification: PROVED IN FULL.**

## 6. Abstract, introduction, conclusion — scope check

Searched line by line after the edits. Abstract: "… dim_𝔽 h_κ(C) = k − rank_𝔽 Γ̃ for a coupling-inclusive Gram matrix Γ̃ in every regime, with explicit generators; for σ² = id (in particular κ = 0) Γ̃ may be replaced by the Gram matrix Γ." Introduction, contribution (2): same content, "in every regime and with no freeness or coprimality hypothesis; when σ² = id (in particular κ = 0) Γ̃ may be replaced by Γ (Theorem 3.5)." Conclusion: same content. **Each of these claims is now exactly within the proved scope**: the dimension and generator formula is proved for every 𝔽-linear code, every κ, Regimes A, B, C; the Γ-replacement is proved correct exactly when σ² = id. No statement claims more. The commissioned contributions are preserved verbatim in substance: κ-Galois duality in the mixed alphabet (Lemma 2.2, Lemma 2.5, Proposition 3.2); the three separate forms and the coupling term (Lemma 2.5); hull/radical structure (Theorem 3.3, Lemma 3.4, Theorem 3.9); LCD and self-orthogonality criteria (Corollary 3.10, Proposition 3.12); EAQECC application and worked examples (Propositions 4.1–4.2, 4.6, Theorem 4.3, Examples 4.5, 4.7). No novelty wording was changed; the qualified positioning sentence stands.

## 7. Corrections actually made in Phase 5.1 (complete list)

All at the generator level (`build/assemble.py`), each recorded as a dated comment there; verified present in the regenerated .tex and in the compiled PDF; statement numbers unchanged (checked in the PDF text: Lemma 3.4, Theorem 3.5, Remark 3.6, Lemma 3.7, Lemma 3.8, Theorem 3.9, Corollary 3.10, Proposition 3.11, Proposition 3.12, Remark 3.13, Theorem 4.3, Proposition 4.6, Examples 4.5, 4.7 all carry their numbers).

1. **(E14a)** After eq. (2.4): declared the shorthand "for u,v ∈ M we write φᵢ(u,v) for φᵢ(Φu,Φv)", removing a systematic notational abuse in Theorems 3.3/3.9 and Propositions 3.12/4.2.
2. **(E14b)** Definition 2.1: removed the **false** sentence "the vertical 3k×k stacking of the same blocks has the same rank, so every dimension statement below is independent of this choice" (false by the §4(i) counterexample: the vertical stacking is Γ̃ᵀ with rank Γ̃ = 1 ≠ 2 = rank Γ). Replaced by the correct statement: the vertical stacking is Γ̃ᵀ, its rank is rank_𝔽(Γ̃); this need not agree with rank_𝔽(Γ) when σ² ≠ id (explicit example recorded in the audit material accompanying this paper); for σ² = id the two ranks agree by Theorem 3.5; every dimension statement below is phrased in terms of Γ̃, so no choice of stacking enters.
3. **(E15)** Theorem 3.5 statement: hypothesis generalized from "λ-QT code" to "C ⊆ M 𝔽-linear of dimension k (in particular, C may be any λ-QT code)" — the exact scope of what is proved; and the index placement corrected to (Γ̃)_{a,(i,b)} = (Γᵢ)_{ba}.
4. **(E15b)** Theorem 3.5 closing sentence: "no invariance, freeness or coprimality hypothesis".
5. **(E16)** Theorem 3.5 proof: expanded to full explicitness — the reduction to basis pairs, the semilinear-bijection dimension argument, and the basis-independence sentence are each written out in full (the argument itself is unchanged and was valid).
6. **(E17)** Remark 3.6 (rem:dim-status): "the correct coupling-inclusive Γ (2.5)" replaced by "the correct coupling-inclusive Gram data … the transposed stacking Γ̃ built from (2.5)" plus the no-invariance clause — the remark had named Γ where the theorem uses Γ̃.
7. **(E18a)** Proposition 3.12(a): matrix, right-slot forms and right-slot hull spelled out in the statement.
8. **(E18b)** Proposition 3.12(b),(c): "(equivalently Γ̃ = 0)" added.
9. **(E19)** Theorem 3.3, third expression: "φᵢ(C,x)=0" clarified to "φᵢ(c,x)=0 for all c ∈ C".
10. **Documents:** title and placeholder quotations in `AUTHOR_CONFIRMATION_ITEMS.md` (item 10, plus a dated note) and `SUBMISSION_READINESS_CHECKLIST.md` corrected to the actual title of `main_research_paper.tex` (*Galois duality and hull structure for λ-quasi-twisted codes over a mixed alphabet, with an application to entanglement-assisted quantum codes*) — an earlier version of those two files quoted a different title string; dated Phase 5.1 notes appended (additively) to `manuscript_core_sections_2-4.tex`, `MAIN_THEOREMS_DRAFT.md`, `CT2_FULL_PROOFS.md`.

Not changed: abstract, introduction, conclusion (verified in scope); `build/bib.tex` (26 entries); `verify_all.py` and its 30/30 κ = 0 record (no printed numerical value changed); any example or parameter value; any statement number.

## 8. Compact table — final statements, hypotheses, proof status

Labels: PIF = PROVED IN FULL; PRH = PROVED UNDER RESTRICTED HYPOTHESES (the hypothesis is part of the statement and is used); CR = CLAIM REMOVED (not asserted in the manuscript).

| Statement (manuscript) | Content | Hypotheses as now stated | Status |
|---|---|---|---|
| Lemma 2.2 | κ-Galois pairing well defined, nondegenerate | 𝔽-linear C ⊆ M, any κ | **PIF** |
| Prop. 2.4 | M ≅ S³ as S-modules; λ-QT ⟺ S-submodules | λ ∈ 𝔾ₘ… λ ∈ 𝔽^×, n ≥ 1 | **PIF** |
| Lemma 2.5 | ⟨x,y⟩_κ = (φ₁, φ₂ + vφ₃); vanishing ⟺ φ₁=φ₂=φ₃=0 | all x,y ∈ M, any κ | **PIF** |
| Lemma 3.1 | shift adjoint; C^{⊥_κ} is ν-QT | any κ | **PIF** |
| Prop. 3.2 | naive dual transport false (n = 1) | explicit code | **PIF** |
| Thm. 3.3 | h = C∩C^{⊥_κ} = Φ⁻¹(Rad ΦC), right radical; 𝔽-linear; totally κ-isotropic | every 𝔽-linear C, any κ (statement corrected in Phase 5 to right-slot form) | **PIF** |
| Lemma 3.4 | dim C^{⊥_κ} = 3n − k | every 𝔽-linear C, any κ | **PIF** |
| **Thm. 3.5(a)** | dim h_κ(C) = k − rank Γ̃, basis-free | every 𝔽-linear C (in particular every λ-QT code), any κ, Regimes A, B, C, no invariance/freeness/coprimality | **PIF** (this phase; proof in full, §3 above) |
| **Thm. 3.5(b)** | Φ(h) = {Σtₐbₐ : t^σ·Γ̃ = 0} | as above | **PIF** (this phase) |
| Thm. 3.5, σ²=id clause | Γ̃ = Γ^σ entrywise; dim h = k − rank Γ; Φ(h) = {Σtₐbₐ : t·Γ=0} | σ² = id (⟺ m \| 2κ; incl. κ = 0) | **PRH** (σ² = id is the exact hypothesis; proved, §3 above) |
| *Old Γ-form dim h = k − rank Γ at σ² ≠ id* | — | — | **CR** — not asserted; false for 𝔽-linear C (§4(i)); for λ-QT at σ² ≠ id not asserted in either direction (§4(iii)) |
| Thm. 3.9 | Regime-A coordinate dual; h ∈ {0,V}; h = V ⟺ C = A₀×V; bi-invariance | xⁿ−λ irreducible; any λ ∈ 𝔽^×, any κ, no freeness | **PRH** (irreducibility) |
| Cor. 3.10 | LCD / self-orthogonal / no self-dual | Regime A | **PRH** (Regime A) |
| Prop. 3.11 | sharpness; explicit Regime-B codes C₁, C₂ | explicit finite objects, 𝔽₉, κ = 0 | **PIF** (finite checks of explicit objects, regenerated by verify_all.py) |
| **Prop. 3.12(a)** | LCD ⟺ rank Γ̃ = k | λ-QT, any regime, any module type, any κ | **PIF** (follows from Thm. 3.5(a); §5 above) |
| Prop. 3.12(b),(c) | C ⊆ C^{⊥_κ} ⟺ Γ = 0 (⟺ Γ̃ = 0); self-dual ⟺ Γ = 0 and 2k = 3n | λ-QT, any regime, any κ | **PIF** |
| Prop. 3.12(d) | one-generator closed form | C = g·S | **PIF** |
| Prop. 4.1 | Ω nondegenerate symmetric | κ = 0 | **PRH** (κ = 0) |
| Prop. 4.2 | classical hull ⊆ Ω-radical; strictness example | κ = 0 | **PRH** (κ = 0) |
| Thm. 4.3 | EAQECC conversion, parameters | κ = 0; standard construction imported with citation and hypotheses verified | **PRH** (κ = 0; imported count flagged as such) |
| Prop. 4.6 | pure-v family has d_Q = 1 | κ = 0 | **PRH** (κ = 0) |
| Ex. 4.5, 4.7 | [[6,5,2;1]]₉ MDS-EAQECC; [[6,4,1]]₉ | explicit 𝔽₉ codes, κ = 0 | **PIF** (explicit finite computations + Thm. 4.3) |

**Overall classification.** Theorem 3.5(a), Theorem 3.5(b) and Proposition 3.12(a) — the items commissioned for closure — are **PROVED IN FULL** (the general λ-QT case at σ² ≠ id is established; in fact for every 𝔽-linear C). The old Γ-form outside σ² = id is **CLAIM REMOVED** — and its removal is now known to be necessary, since it is false for 𝔽-linear C (explicit counterexample above) and, as shown, is precisely the dimension of the left-slot radical, not of the hull. All other main statements are either proved in full or proved under explicitly stated, correctly used hypotheses (Regime A for the structure theorem; κ = 0 for the quantum layer) — **PROVED UNDER RESTRICTED HYPOTHESES**, with the restrictions part of each statement. Nothing in the manuscript is labelled a theorem without a complete proof. This phase therefore closes the Phase 5 open item by proof, not by weakening, and the manuscript’s mathematical scope is frozen at exactly what is proved.

## 9. Compile status and reproducibility

Regenerated `main_research_paper.tex` (1,489 lines) by `python3 build/assemble.py` (self-check: 47 unique labels, 0 undefined references, 0 bib inconsistencies); three compile passes with the local emscripten-pdftex toolchain → **0 errors, 0 undefined references, 0 undefined citations, 26 pages, 421,249 bytes**, 9 overfull hboxes (typesetting only; one more than Phase 5, from the longer expanded proof); PDF text extraction confirms the corrected Definition 2.1 sentence, the generalized Theorem 3.5 with expanded proof, the expanded Proposition 3.12(a), and unchanged statement numbering. `verify_all.py` untouched and still valid (30/30, κ = 0; no printed value changed). All computations of this phase live in `phase51/` (`f27.py` — field arithmetic; `n2.py`, `ex2.py` — the examples) and are reproducible from the scripts; the hand proof in §3 does not depend on them.

## 10. Git

Corrections of this phase are committed and pushed on `arena/acd50401-skew-twist`; the commit hash and push result are reported in the session report (the commit carrying this document is listed there). No journal submission has been made.

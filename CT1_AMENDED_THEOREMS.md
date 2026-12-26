# CT1_AMENDED_THEOREMS

**Amended hull theorems for non-separable mixed-alphabet λ-QT codes under κ-Galois duality.**
This file supersedes `CT1_EXACT_THEOREM.md` (which is preserved unchanged, as required) and incorporates the Phase 2A defect findings and the Phase 2B re-examination. Date 2026-12-22. Companion files: `CT1_AMENDMENT_PROOF.md` (historical proofs), `CT1_REPAIR_REGISTER.md` (defect → repair mapping), `CT2_EXACT_THEOREM_STATEMENTS.md` (CT2 criteria with the Phase 1A corrections recorded below).

Alphabet and notation exactly per `PHASE_1A_DEFINITIONS_LOCK.md`: F = 𝔽_q, q = p^m, m ≥ 2; σ = σ_κ; D = F[v]/⟨v²⟩; 𝔞 = F × D; M = F^n × D^n ≅ S³ as S-modules with S = F[x]/⟨x^n−λ⟩; C ⊆ M an F-linear λ-QT code (index 2, block length n), k = dim_F C; the three κ-Galois forms (φ₁, φ₂, φ₃) of Lemma (E) with the coupling φ₃(x,y) = ⟨x²,y³⟩_σ + ⟨x³,y²⟩_σ (v² = 0 coupling); Φ the profile map; h_κ(C) = C ∩ C^{⊥κ}; Γ = (Γ₁|Γ₂|Γ₃) the stacked Gram matrix of the forms on any F-basis of Φ(C); ν = λ^{−σ^{−1}}.

---

## 0. The three regimes (this classification is the core of the amendment)

Let f(x) = x^n − λ ∈ F[x] and S = F[x]/⟨f⟩.

* **Regime A (irreducible / local-field regime):** f is irreducible over F (or n = 1, where S = F and the analysis runs over the eigenbasis of the extension; both subcases have S a field or the n = 1 split handled directly). T_λ has no nontrivial idempotent decomposition of S.
* **Regime B (reducible semisimple, "split-S"):** f is squarefree and reducible (gcd(n, p) = 1), so S ≅ ∏_j K_j is a product of fields with ≥ 2 factors; T_λ is diagonalisable with distinct eigenvalues living in a product of extension fields. This includes both split-in-F and split-in-extension cases (e.g. 𝔽₉, n = 2, λ = 3: x²−3 splits over 𝔽₉ but not 𝔽₃).
* **Regime C (non-semisimple):** p | n, so f has repeated roots (e.g. 𝔽₄, n = 2, λ = 1: x²−1 = (x−1)² in char 2); S has nilpotents (dual-number factors).

The defect of the original CT1 is concentrated in this classification: statements (T2b), (T2c), (T0c) were asserted for all λ and all f. Regime-B counterexamples are recorded below; no general Regime-C dichotomy or invariance claim is made. The separate Regime-C self-dual existence witness does not assert either structural statement.

---

## 1. Statements (all regimes; Phase 1A corrections noted; historical proofs in CT1_FULL_PROOF.md / CT1_AMENDMENT_PROOF.md)

**(T0a) Structure.** M ≅ S × S̃ ≅ S³ as S-modules, free of rank 3; codes are exactly the S-submodules of M (T_λ-invariant F-subspaces). No freeness of C is assumed.

**(T0b) Hull = radical; total isotropy (REGIME-INDEPENDENT, right-slot form).** h_κ(C) = C ∩ C^{⊥κ} = Φ^{−1}(Rad_R(ΦC)) = {x ∈ C : φ_i(c,x) = 0 for all c ∈ C and i = 1,2,3}, where Rad_R(ΦC) = ⋂_i {z ∈ ΦC : φ_i(ΦC,z) = 0}; h_κ(C) is F-linear and totally κ-isotropic.

**(T1) Dual closure.** C^{⊥κ} is ν-QT with **ν = λ^{−σ^{−1}}**. The correct adjoint identity is ⟨T_λx,y⟩_σ = ⟨x,T_ν^{−1}y⟩_σ, with T_ν^{−1} the up-shift having wrap λ^{σ^{−1}}; equivalently ⟨T_λx,T_νy⟩_σ = ⟨x,y⟩_σ. The earlier false adjoint identity and the historical raw double-dual clause are withdrawn; no raw double-dual equality is used by the corrected criteria. The dual-closure conclusion was independently re-confirmed in the recorded finite checks.

**(T2a) Bi-invariant subspaces are profile codes (conditional classification; REGIME-INDEPENDENT).** Every F-linear H ⊆ M invariant under **both** T_λ and T_ν equals U ⊗ F^n := {u ⊗ β := (u¹β | (u² + v u³)β) : u ∈ U, β ∈ F^n} for a unique U ⊆ F³. **Hypothesis note (amendment):** this classifies bi-invariant H; it may be applied to h_κ(C) only where bi-invariance of h has been established (Regime A; see (T0c-amended)).

**(T3b) Exact hull dimension (REGIME-INDEPENDENT, right-slot form).** For any F-basis {b_a} of Φ(C), put Γ̃ = (Γ₁ᵀ|Γ₂ᵀ|Γ₃ᵀ), where (Γ_i)_{ab} = φ_i(b_a,b_b). Then dim_F h_κ(C) = k − rank_F(Γ̃), basis-independent, in Regimes A, B and C alike. When σ² = id, Γ̃ = Γ^σ entrywise and rank_F(Γ̃) = rank_F(Γ).

**(T3c) Effective hull generators (REGIME-INDEPENDENT, right-slot form).** Φ(h) = {Σ_a t_a b_a : t ∈ F^{1×k}, t^σ · Γ̃ = 0}. For σ² = id this may be written with t · Γ = 0; the untransposed formula is not asserted for general σ.

**(T3d) Coupling term (REGIME-INDEPENDENT).** (Γ₃)_{ab} = ⟨b_a², b_b³⟩_σ + ⟨b_a³, b_b²⟩_σ; the ⟨x³,y³⟩ term is absent (v² = 0) and the cross term is present; neither may be dropped (CE3/CE4).

**(C1a–c) 1-generator closed form.** Unchanged in statement; valid in all regimes (ideal-theoretic in S; no irreducibility used).

---

## 2. Amended statements (the repair)

**(T0c-AMENDED) Invariance of the hull.**
1. h_κ(C) is F-linear and totally κ-isotropic (T0b) in all regimes.
2. **Regime-B counterexamples (NEW, Phase 2B); no Regime-C invariance claim is made:** h_κ(C) need be invariant under **neither** T_λ nor T_ν in Regime B. Two verified counterexamples over 𝔽₉, n = 2, κ = 0, λ = 3 (ν = 6):
   * **CE-T0c(a):** C = v·(1,8)S (k = 1; rows ((0,0),(0,0),(1,8)) after S-closure). h = C = span{(0|v(1+8x))}. T_ν(h) = span{(0|v(1+4x))} ≠ h (T_λ(h) = h).
   * **CE-T0c(b):** C = the k = 5 code with S-basis rows (1,0|0,0|0,0), (0,1|0,0|0,0), (0,0|1+4x|0,0), (0,0|0,0|1,0), (0,0|0,0|0,1). h = span{(0|v(1+7x))}; T_λ(h) = span{(0|v(1+5x))} ≠ h (T_ν(h) = h).
   Hence the original "(0c) invariant under T_λ and T_ν simultaneously" is **false** in Regime B, and even one-sided invariance is false. Regime-C dichotomy/invariance is not claimed either way; the separate Regime-C self-dual existence witness is recorded in §3.
3. **Regime A (x^n − λ irreducible over F, or n = 1):** h_κ(C) is invariant under T_λ and T_ν; the original (0c) holds, with no ν ≠ λ hypothesis. The general proof is the coordinate-dual and `e_3`-subtraction argument in the corrected MAIN Theorem D(b) and manuscript Theorem 3.9(b); the earlier open-sub-step labels are historical. **The quantum constructions of CT3 do not rely on this statement in any regime.**

**(T2-AMENDED) Trivial-hull dichotomy.** Assume x^n − λ is irreducible over F (Regime A, including n = 1), with no hypothesis relating ν and λ. Put V = {(0 | v β) : β ∈ F^n}, dim_F V = n. Then:
* (T2b) h_κ(C) ∈ {0, V}; h_κ(C) = V iff C = A₀ × V for some λ-QT code A₀ ⊆ F^n (in particular C is separable); otherwise h_κ(C) = 0.
* (T2c) If C is non-separable, then h_κ(C) = 0 (LCD) in this regime.
The proof is the corrected Regime-A argument in MAIN Theorem D(b): when h = V, one has e₃ ∈ C and zero second block, and subtracting w e₃ gives the product decomposition directly. The earlier computational proof-status labels are superseded by this proof.
**Sharpness (NEW):** without the irreducibility hypothesis both statements are false in Regime B: the Phase 2A census found 80 (T2b) and 64 (T2c) violations among 33,856 split-S codes (anchors: C₁ = v·e₁S, e₁ = 2+4x, has h = C₁ ∉ {0,V}; C₂ = S(1|ve₁) + S(0|ve₂) is non-separable with h = v·e₂S ≠ 0 [CORRECTED in Phase 3, 2026-12-22 — correction S10: the genuine λ-QT code C₂ = S(1|ve₁)+S(0|ve₂) has k = 3, not k = 2. The historical k = 2 value was computed for the F-span of the two generators, which is not T_λ-invariant and hence not a λ-QT code. The genuine S-closed code (k = 3) is T_λ-invariant, non-separable (2 < 2+2 forces C₂ ≠ π₁C₂ × π₂C₂), and has h = v·e₂S of dim 1 ≠ 0, so every substantive claim (T2c false in Regime B; the sharpness statements) stands; regenerated by verify_all.py check F8.]). Regime C: T2b/T2c are likewise not claimed; the char-2 example CT2-C4 (𝔽₄, n = 2, λ = 1, C = S·(0|1+x): k = 1, h = C, self-orthogonal, C ⊄ V) shows characteristic-dependent behaviour.

**(T3-AMENDED) Self-dual constants.** The untransposed Γ formulas are not general hull formulas. T3b/T3c use the right-slot Γ̃ forms above; T3d is the coupling-block definition. The historical scope line for T3a is retained only for its S-module statement, while the corrected hull dimension and generator formulas hold for all λ and regimes.

---

## 3. CT2 criteria carried across (Task 2 of the Phase 2B brief), with complete hypotheses

Notation: Ω-capable pairing given by the three forms; Γ = (Γ₁|Γ₂|Γ₃) as above; all criteria below are **regime-independent** (proved in `CT2_FULL_PROOFS.md`; no reliance on (T2b)/(T2c)/(T0c)).

**(CT2-T1) LCD criterion.** C is LCD (h_κ(C) = 0) ⟺ rank_F(Γ̃) = k, with Γ̃ as in (T3b). Valid for arbitrary λ, all three regimes, all module types (free, weakly free, non-free). Proof: the right-slot generator condition t^σ · Γ̃ = 0, the semilinear bijection t ↦ t^σ, and rank–nullity for s ↦ s · Γ̃. For σ² = id this reads rank_F(Γ) = k.

**(CT2-T2) Self-orthogonality criterion.** C ⊆ C^{⊥κ} ⟺ Γ = 0. Characteristic-dependent phenomena (recorded, not hidden):
* Pure-v codes v·W are always self-orthogonal (φ₃ = ⟨0,·⟩+⟨·,0⟩ = 0 on pure-v pairs).
* Regime A/field dichotomy: self-orthogonal C ∈ {0, V}-class follows the (T2-AMENDED) dichotomy.
* **Char-2 exception CT2-C4:** over 𝔽₄ (char 2) the autocorrelation factor 2 = 0 creates self-orthogonal codes with C ⊄ V (C = S·(0|1+x), k = 1, dim h = 1). In char ≠ 2 the Phase 2A census found self-orthogonal codes to be exactly the pure-v ideal codes.
* **No universal self-dual non-existence is claimed** — see (CT2-T3).

**(CT2-T3) Self-dual criterion.** C = C^{⊥κ} ⟺ Γ = 0 ∧ 2k = 3n, proved using R-closure of a right dual and the R-span dual-dimension formula. Non-existence is proved in Regime A and for rank-1 free codes (dim ≤ n < 3n/2). General nonexistence outside Regime A is refuted by the explicit Regime-C code over 𝔽₄ with n = 2, λ = 1 and profile basis (1,1,0,0,0,0), (0,0,1,1,0,0), (0,0,0,0,1,1), self-dual for κ = 0,1. Regime B is not assessed; no classification in Regime C is claimed. Earlier censuses are finite evidence only.

**(CT2-C1) 1-generator LCD.** For C = g·S: LCD ⟺ W = Ann(g), with W and Ann(g) as in (C1b) (coupling congruence included).

**(CT2-D1) field-S dichotomy restatement.** In Regime A, with no ν ≠ λ hypothesis: LCD ⟺ C ≠ A₀ × V, by the corrected (T2b); this corollary is not load-bearing for CT2-T1/T2/T3.

**Scalar-field and module hypotheses (Task 2 checklist):** every criterion is over the F-scalar field with the σ-semilinear right slot; F-linearity of C is assumed (codes are S-submodules, hence F-linear); Γ is F-valued; no field-linearity of any quantum object is asserted anywhere in CT2; freeness of C is never assumed; the criteria are valid in the non-semisimple regime (p | n) because they use the corrected right-slot hull and, for self-duality, the R-span dual-dimension formula. The cited Phase 2A/2B finite checks are historical evidence only.

---

## 4. What this file changes, in one list

1. Adds the regime classification (§0) and the hypothesis "**x^n − λ irreducible over F (or n = 1)**" to (T2b), (T2c), (T0c).
2. Replaces (T0c) by (T0c-AMENDED): bi-invariance is false in Regime B (two explicit counterexamples CE-T0c(a,b)); one-sided invariance is false in Regime B; Regime A invariance is retained with the corrected proof reference above.
3. Labels (T0b), (T3b), (T3c), (T3d) explicitly REGIME-INDEPENDENT (they were already proved so; the label prevents future over-extension of T2 to them).
4. Widens (T3b)–(T3d) out of the "self-dual constants" scope to all λ (they never needed λ^{1+σ^{-1}} = 1).
5. Carries the CT2 criteria across (§3) with characteristic-dependent phenomena and the restricted scope of the self-dual non-existence claims made explicit.
6. Nothing in the original `CT1_EXACT_THEOREM.md` is deleted or edited; this file supersedes by amendment, per the task's preservation requirement.

---

## 5. Historical Phase 2E updates (2026-12-22; later Phase 1A corrections above supersede conflicting proof-status labels)

1. **R-T0c is RESOLVED — by proof.** The general Regime-A case of (T0c-AMENDED.3) and (T2-AMENDED) is now PROVED, not conjectural: see the Regime-A theorem with complete proof in `MAIN_THEOREMS_DRAFT.md` (Theorem D there) and the confirmation runs `PHASE_2E_REGIMEA_CONFIRMATION_OUTPUT.txt` (3,860 codes across 𝔽₃, 𝔽₄, 𝔽₉; n = 1, 2; κ = 0, 1; ν ≠ λ and ν = λ; 0 failures on every claim). The proof route is new (the coordinate-subspace theorem for C^{⊥κ} in Regime A via Identity (1) + Lemma (Res) of `CT1_FULL_PROOF.md` §6); it does NOT use the broken route of `CT1_AMENDMENT_PROOF.md` §2.3(ii) (see item 2) and does not need (T2a) or the isotropy computation of Steps 6–7.
2. **Lemma (†) of `CT1_FULL_PROOF.md` §6 is FALSE — correction S8** (marker placed in that file). Consequently: the 1-generator proof route in `CT1_AMENDMENT_PROOF.md` §2.3(ii) is broken (it uses anti-multiplicativity from Lemma (†)); its conclusions are TRUE (now special cases of the proved Regime-A theorem) but that route must not be cited as a proof. The statements (C1a)–(C1c) remain TRUE with complete new proofs not using (†) (`MAIN_THEOREMS_DRAFT.md`, Proposition E); the "W is an S-submodule" clause of the old (C1b) proof is observed true in 80/80 tested one-generator codes but is unproved and unnecessary — dropped from the paper statements.
3. **The hypothesis "λ^{1+σ^{−1}} ≠ 1 (ν ≠ λ)" in (T2-AMENDED) is NOT needed in Regime A.** The Regime-A dichotomy and bi-invariance hold for ALL λ ∈ F^× with x^n − λ irreducible over F (n = 1 included, linear polynomials being irreducible), ν = λ allowed — proved and confirmed (`PHASE_2E_NU_EQ_LAMBDA_OUTPUT.txt`, 300/300). The paper states the stronger theorem.
4. **CE-T0c(a) and CE-T0c(b) stand, independently re-confirmed** (`PHASE_2E_ADJUDICATION_OUTPUT.txt`, section (A)): the Regime-B invariance counterexamples are exactly as documented. Regime-C dichotomy/invariance remains unclaimed; the separate Regime-C self-dual existence witness is recorded in §3.
5. **New defects found and corrected this phase** (in addition to S7): see `CT1_REPAIR_REGISTER.md` "Phase 2E addendum" (rows R-T1-identity, R-dagger, R-W-submodule, R-W5).

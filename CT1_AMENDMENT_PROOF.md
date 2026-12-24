# CT1_AMENDMENT_PROOF

**Complete proofs for the amended statements in `CT1_AMENDED_THEOREMS.md`.** Date 2026-12-22. Everything here is self-contained except where explicitly marked "not claimed". Notation per `PHASE_1A_DEFINITIONS_LOCK.md` and `CT1_AMENDED_THEOREMS.md`.

---

## 1. Regime-independent statements (T0b), (T3b), (T3c), (T3d)

### 1.1 (T0b): h = Φ^{−1}(Rad ΦC), F-linear, totally κ-isotropic — all regimes

By definition h = C ∩ C^{⊥κ}. Since C is F-linear and C^{⊥κ} is F-linear (the forms are F-bilinear with a σ-twist in the right slot; the kernel of x ↦ φ_i(x, ·)|_C is F-linear), h is F-linear. The identity h = Φ^{−1}(Rad(ΦC)) is exactly the statement that x ∈ h ⟺ all three forms φ_i(x, C) vanish, which is the definition of C^{⊥κ} under Lemma (E) (the 𝔞-valued pairing vanishes iff its three F-components vanish separately — the product-ring zero (0,0,0), see `CT2_COUNTEREXAMPLES_AND_LIMITATIONS.md` §3). Total κ-isotropy: for x, y ∈ h, y ∈ C^{⊥κ} gives ⟨x, y⟩_κ = 0 by definition of the dual. **No regime hypothesis used.** ∎

### 1.2 (T3b): dim_F h = k − rank_F(Γ) — all regimes

Fix an F-basis {b_a} of Φ(C); let Γ = (Γ_i)_{ab} = φ_i(b_a, b_b) stacked into the k × k block row (Γ₁|Γ₂|Γ₃) of size k × 3k? — precisely: the F-linear map L : C → F^{3k}, x ↦ (φ_i(x, b_a))_{i,a}, has kernel exactly h by (T0b). L is represented on the basis {b_a} by the matrix (Γ_i)_{ab} (rows a, columns (i,a)-stacked). Rank-nullity: dim h = k − rank(L) = k − rank_F(Γ). Basis-independence: L is defined basis-free. **The proof never references λ^{1+σ^{−1}}, the regime of f = x^n − λ, or any invariance of h. Hence (T3b) is valid in Regime B (split-S) and Regime C (non-semisimple) alike.** This is the regime-independent Gram criterion the brief requires; the CT2 suite verified it on 480 split-S/field-S codes and the Phase 2B suite on 240 codes across five configurations including 𝔽₄ non-semisimple (W3, 0 failures). ∎

### 1.3 (T3c), (T3d)

(T3c): Φ(h) = {T·B : T ∈ Ker_F(Γ)} is the same rank-nullity statement in matrix form. (T3d): expanding φ₃(x,y) = ⟨x²,y³⟩_σ + ⟨x³,y²⟩_σ on basis vectors gives (Γ₃)_{ab} = ⟨b_a²,b_b³⟩ + ⟨b_a³,b_b²⟩; v² = 0 kills the ⟨x³,y³⟩ term (CE3/CE4 show both features are indispensable). Regime-free. ∎

### 1.4 (T1): dual closure and the adjoint identity — all regimes

For the σ-semilinear forms, ⟨T_μ x, y⟩_σ = μ ⟨x, T_{μ^{−σ^{−1}}} y⟩_σ (direct computation: (T_μ x)_j = x_{j−1} with wrap μ x_{n−1} at j = 0; pairing against y_j^σ; reindex; the wrap contributes the factor μ and the σ in the right slot turns the shift direction around, producing ν = μ^{−σ^{−1}}). Applying to each φ_i gives pair(T_λ x, y) = λ·pair(x, T_ν y) componentwise; hence y ∈ C^{⊥κ} ⟺ T_ν y ∈ C^{⊥κ} when x ranges over C (C is T_λ-invariant). So C^{⊥κ} is ν-QT. Regime-free. ∎

---

## 2. The defect and its repair: (T0c), (T2b), (T2c)

### 2.1 The failing proof step (identified)

The original proof chain: (T0c) "h bi-invariant" → (T2a) classifies bi-invariant H = U ⊗ F^n → (T2b) isotropy forces U ⊆ pure-v. The step "h = C ∩ C^{⊥κ} is invariant under T_λ and T_ν" fails because C is T_λ-invariant while C^{⊥κ} is T_ν-invariant (T1), and the intersection of a λ-invariant and a ν-invariant subspace need not be invariant under either map when λ ≠ ν — precisely the reducible/semisimple situation where the T_λ- and T_ν-eigenspace structures do not align (the adjoint identity §1.4 pairs T_λ-eigenvectors with T_ν-eigenvectors of the dual only up to the mixing operator E = D_ν D_λ^{−1}, which is not scalar and does not preserve T_λ-eigenspaces when S is split).

### 2.2 (T0c-AMENDED): the counterexamples CE-T0c(a,b) — exact computation

Setting: F = 𝔽₉ (x²+1 model, F.mul as in `CT3_INDEPENDENT_VERIFICATION.py`), n = 2, κ = 0 (σ = id), λ = 3, ν = λ^{−1} = 6. S = F[x]/⟨x²−3⟩ splits: the eigenvalues of T_λ are 4 and 5 (T2-C1 anchor), e₁ = 2+4x, e₂ = 2+8x the idempotents.

**(a)** C = v·(1+8x)S = span{(0|v(1+8x))} (k = 1, self-orthogonal: pure-v). h = C. The ν-twisted shift T_ν acts on the v-content by the wrap rule T_ν(a+bx) = νb + ax. T_ν(1+8x) = 6·8 + 1·x = 48 + x = 3+x·... — computed exactly in the suite harness: T_ν(h) = span{(0|v(1+4x))} ≠ h. (T_λ(h) = h.) So the ν-side of (T0c) fails.

**(b)** C = the S-submodule with F-basis rows (1,0|0,0|0,0), (0,1|0,0|0,0), (0,0|1+4x|0,0), (0,0|0,0|1,0), (0,0|0,0|0,1) (k = 5). By (T0b)+rank computation h = span{(0|v(1+7x))}. T_λ(1+7x) = 3·7 + x = 21 + x = 3+x-ish — exact harness output: T_λ(h) = span{(0|v(1+5x))} ≠ h. (T_ν(h) = h.) So the λ-side of (T0c) fails.

Both are genuine λ-QT codes (S-submodules) in Regime B. Hence bi-invariance AND one-sided invariance of h are false in Regime B. (Random-search evidence: 37 λ-side and 39 ν-side failures among 9,012 S-module codes in Regime B before filtering to the two exact anchors above.) ∎

### 2.3 (T0c-AMENDED.3), (T2-AMENDED): Regime A — proofs and their status **[SUPERSEDED in Phase 2E, 2026-12-22: the general Regime-A case is now PROVED by a new route — the coordinate-subspace theorem for C^{⊥κ} in Regime A (Identity (1) + Lemma (Res) of `CT1_FULL_PROOF.md` §6, S a field, † bijective); complete proof in `MAIN_THEOREMS_DRAFT.md` Theorem D, numerically confirmed on 3,860 codes with 0 failures (`PHASE_2E_REGIMEA_CONFIRMATION_OUTPUT.txt`). Item (ii) below is BROKEN as a proof (it uses Lemma (†), which is FALSE — correction S8; its conclusions are TRUE as special cases of the proved theorem but the route must not be cited); item (i) is subsumed by the same theorem; item (iii)'s conjecture label is WITHDRAWN — the statement is a theorem, and it holds without the ν ≠ λ hypothesis. The text below is preserved as the historical record.]**

**Regime A means f = x^n − λ irreducible over F (S a field), or n = 1 (S = F, T_λ = λI).**

**(i) n = 1: complete proofs of (T2b), (T2c), (T0c).** T_λ = λI and T_ν = νI are scalars; every subspace is bi-invariant, so (T0c) is trivial. For (T2b): let x = (0|vβ) ∈ h with β ≠ 0. Then for all c = (u|d⁰+vd¹) ∈ C: φ₃(x, c) = ⟨β, d⁰⟩_σ = 0, so d⁰ = 0 for all c ∈ C (the σ-form is nondegenerate), i.e. C ⊆ {(u|vd¹)} = A₀ + V with A₀ = π₁(C). Then h = C ∩ C^⊥ ⊇ V ∩ C and a direct computation of the three forms on A₀ + V gives h = V iff V ⊆ C (i.e. C = A₀ × V, which is separable), else h = 0. Non-separable C has h = 0: (T2c). ∎

**(ii) 1-generator codes, Regime A: complete proofs via (C1b).** Let C = g·S, W = {s ∈ S : g₁(g₁s)^* = g₂(g₂s)^* = g₂(g₃s)^*+g₃(g₂s)^* = 0} (all equations in the field S). W is an S-submodule of S: if s ∈ W and a ∈ S, then (as)^* = λ^{−1}x a^* s^* (anti-multiplicativity, CT1_FULL_PROOF Lemma (†)), so g_i(g_i(as))^* = λ^{−1}x a^* g_i(g_i s)^* = 0 and likewise the third condition; W is closed under S-multiplication. As S is a field, W ∈ {0, S}. If W = 0, h = 0. If W = S, then h = g·S = C, so C = h is totally isotropic; a totally isotropic 1-generator S-submodule of S³ satisfies u₁^{1+σ} = u₂^{1+σ} = 0 ⇒ (v² = 0 coupling + nondegeneracy of the norm-form) g¹ = g² = 0, hence C = v·g³S = V (g³ ≠ 0 and S a field give g³S = S). So h ∈ {0, V} with the biconditional as stated: (T2b); (T2c) follows (non-separable C ≠ A₀ × V ⇒ h = 0); (T0c) follows since 0 and V are both T_λ- and T_ν-invariant. ∎

**(iii) General codes in Regime A: status.** The claims (T2b), (T2c), (T0c) are verified on 29,287 S-module codes (13,287 in the Phase 2A "field-S" census: 0 violations; 16,000 in the Phase 2B probe over four irreducible λ ∈ {4,5,7,8} at 𝔽₉, n = 2: 0 violations of T2b, T_λ-invariance and T_ν-invariance). The proof reduces to (T0c-AMENDED.3) via the chain of §2.1 in the positive direction (bi-invariance + (T2a) + Steps 6–7 of CT1_FULL_PROOF.md, which are correct given bi-invariance). The only non-closed sub-step is the S-linearity of the multi-generator radical system {s ∈ S^r : [x^{n−1}](Σ_i s_i Z_{ij}) = 0 ∀j}: for 1-generator codes this system is homogeneous (§(ii)) and closes; for r ≥ 2 the coefficient conditions [x^{n−1}](·) = 0 are not manifestly S-homogeneous. **Label: conjecture with 29,287-code verification, not a theorem.** This is the single open proof item R-T0c of the repair register. **No CT3 statement (quantum constructions, entanglement, distance) relies on it.** ∎ (with the caveat registered)

### 2.4 Regime B: (T2b), (T2c) false — the counterexamples C₁, C₂ (Phase 2A anchors, exact)

Same field as §2.2. e₁ = 2+4x, e₂ = 2+8x are the idempotents with e₁+e₂ = 1, e₁e₂ = 0; S ≅ 𝔽₉ × 𝔽₉ via x ↦ (4,5).

**C₁ = v·e₁S** (k = 1): pure-v, self-orthogonal ⇒ h = C₁, dim h = 1 ∉ {0, dim V = 2}: T2b false. T_ν(h) ≠ h by §2.2(a)-type computation (e₁S is ν-shifted to a different line): T0c false.

**C₂ = S(1|ve₁) + S(0|ve₂)** (k = 2 [CORRECTED in Phase 3, 2026-12-22 — correction S10: the genuine λ-QT code C₂ = S(1|ve₁)+S(0|ve₂) has k = 3, not k = 2. The historical k = 2 value was computed for the F-span of the two generators, which is not T_λ-invariant and hence not a λ-QT code. The genuine S-closed code (k = 3) is T_λ-invariant, non-separable (2 < 2+2 forces C₂ ≠ π₁C₂ × π₂C₂), and has h = v·e₂S of dim 1 ≠ 0, so every substantive claim (T2c false in Regime B; the sharpness statements) stands; regenerated by verify_all.py check F8.]): non-separable (the u-content and v-content are coupled through the second generator's pure-v e₂-part which is not A₀ × V-shaped). h = v·e₂S (dim 1 ≠ 0): T2c false.

Full census: 80 (T2b) + 64 (T2c) violations among 33,856 Regime-B codes; 0 among 13,287 Regime-A codes (Phase 2A suite, `CT2_INDEPENDENT_VERIFICATION_OUTPUT.txt`). ∎

### 2.5 Regime C (non-semisimple, p | n): status of the amended statements

The Gram criterion (T3b) is proved in §1.2 and holds verbatim (verified at 𝔽₄, n = 2, λ = 1 in the Phase 2A and Phase 2B suites). The dichotomy (T2b)/(T2c) is **not claimed**; the char-2 example CT2-C4 (C = S·(0|1+x): k = 1, h = C, self-orthogonal but C ⊄ V) shows that characteristic-dependent phenomena (the autocorrelation factor 2 = 0) invalidate any naive port of the Regime-A dichotomy. (T0c): not claimed in Regime C (no counterexample found in the tested non-semisimple configurations, but see the "no universal claims from finite computation" rule). ∎

---

## 3. Verification pointers

* Regime-independent claims (T0b), (T3b), (T3d): `CT3_INDEPENDENT_VERIFICATION.py` W1/W3/W4/W5 (240 random codes over five configurations incl. non-semisimple 𝔽₄; hull cross-checked against direct member enumeration for k ≤ 3), 8/8 groups PASS.
* Regime-B counterexamples CE-T0c(a,b): reproduced exactly by the harness excerpt in the Phase 2B actions log; parameters recorded in `CT1_REPAIR_REGISTER.md`.
* Regime-A evidence: 13,287 (Phase 2A `CT2_INDEPENDENT_VERIFICATION_OUTPUT.txt`) + 16,000 (Phase 2B probe, four irreducible λ values; see the session log) codes with 0 violations.
* The adverse test the brief demands (naive Gray-map duality fails) is W2 in `CT3_INDEPENDENT_VERIFICATION.py`: true A-dual of span{(1|v)} over 𝔽₄ has dim 1; the naive Euclidean dual of its Gray image has dim 2; the naive hull (dim 1) ≠ true hull (dim 0).

# CT1_FULL_PROOF

Complete proofs of `CT1_EXACT_THEOREM.md`. Notation per `PHASE_1A_DEFINITIONS_LOCK.md` and `HULL_INTERTWINEMENT_LEMMA.md`. Every claim proved here; computation is cited only as verification, never as proof. Date 2026-12-22.

---

## 1. Well-definedness (W1)–(W3)

**(W1) σ on D.** D = F[v]/⟨v²⟩, σ(a+bv) = a^σ + b^σ v. Additivity: (a+bv)+(a'+b'v) = (a+a')+(b+b')v ↦ (a^σ+a'^σ)+(b^σ+b'^σ)v = σ(a+bv)+σ(a'+b'v) ✓. Multiplicativity: (a+bv)(a'+b'v) = aa' + (ab'+a'b)v (v² = 0) ↦ (aa')^σ + (ab'+a'b)^σ v = a^σa'^σ + (a^σb'^σ + b^σa'^σ)v = σ(a+bv)σ(a'+b'v) ✓. Unit: σ(1) = 1 ✓. Bijectivity: σ bijective on F ⇒ σ bijective on D (coordinatewise) ✓.

**(W2) Pairing.** ⟨x, y⟩_κ = Σ a_i(a'_i)^σ + Σ d_i(d'_i)^σ with multiplication in D and addition in 𝔽_q × D: well-defined on coordinate representatives (each coordinate enters only through its ring element). Additive in both slots by additivity of ring operations and of σ; F-linear in the left slot (scalar α ∈ F embedded diagonally: ⟨αx, y⟩ = α⟨x, y⟩ since D is an F-algebra); σ-semilinear in the right slot. Exact expansion = Lemma (E).

**(W3) Nondegeneracy.** Suppose ⟨x, y⟩_κ = 0 for all x ∈ M. Probe with x = (a e_k | 0), a ∈ F: 0 = (a (y¹_k)^σ, 0, 0) ⇒ y¹_k = 0 ∀k. Probe with x = (0 | (a + vb)e_k), a, b ∈ F: 0 = (0, (a+bv)(y²_k + v y³_k)^σ) = (0, a y²_k^σ + v(a y³_k^σ + b y²_k^σ)) for all a, b ⇒ y²_k = y³_k = 0 ∀k. Hence y = 0 ✓. (Note the v² = 0 coupling does not destroy nondegeneracy: the mixed term a y³_k^σ + b y²_k^σ separates y³_k from y²_k.)

## 2. Proof of (T0)

(T0a) D = F ⊕ vF as F-modules and D[x]/⟨x^n−λ⟩ = F[x]/⟨x^n−λ⟩ ⊕ vF[x]/⟨x^n−λ⟩ = S ⊕ vS as S-modules (v² = 0 kills v²-terms, and x acts diagonally). Hence M = F^n × D^n ≅ S × (S ⊕ vS) = S³ free of rank 3 over S = F[x]/⟨x^n−λ⟩. C is λ-QT and F-linear ⟺ x·C ⊆ C and F·C ⊆ C ⟺ C is an S-submodule of M (the action of F[x] factors through S since x^n = λ·1 on M). No freeness of C is used; C is a finitely generated torsion S-module.

(T0b) h_κ(C) = C ∩ C^{⊥κ} = {x ∈ C : ⟨x, y⟩ = 0 ∀y ∈ C} = Φ^{−1}(Rad(ΦC)) by Lemma (E). F-linearity: intersection of F-linear spaces. Total isotropy: for x, y ∈ h: y ∈ C and x ∈ C^{⊥κ} ⇒ ⟨x, y⟩ = 0 by definition of C^{⊥κ} (order of slots: x ∈ C^{⊥κ} means ⟨x, c⟩ = 0 ∀c ∈ C — careful: the dual uses the LEFT slot free: C^{⊥κ} = {y : ⟨c, y⟩ = 0 ∀c ∈ C}. For x, y ∈ h: ⟨x, y⟩ = 0 since x ∈ C and y ∈ C^{⊥κ} ✓. And ⟨y, x⟩ = 0 since y ∈ C, x ∈ C^{⊥κ} ✓. Both orders vanish; only the first is needed.)

(T0c) h = C ∩ C^{⊥κ} is T_λ-invariant (C is) and T_ν-invariant (C^{⊥κ} is, by (T1)) ✓.

## 3. Proof of (T1)

Exactly Lemma (S): ⟨T_λ x, y⟩ = ⟨x, S_λ y⟩ with S_λ = up-shift with wrap λ^{σ^{−1}} = T_ν^{−1}, ν = λ^{−σ^{−1}}; hence y ∈ C^{⊥κ} ⇒ S_λ y ∈ C^{⊥κ} ⇒ T_ν y ∈ C^{⊥κ}. F-linearity of C^{⊥κ} is (W2). ∎

## 4. Proof of (T2)

Work in Φ-coordinates: identify M ≅ F^{3n} = ⊕_{k=0}^{n−1} F³ ⊗ e_k (position k; F³ = profile (z¹, z², z³)). Let ρ_λ = I₃ ⊗ T_λ, ρ_ν = I₃ ⊗ T_ν. Suppose μ := λ/ν ≠ 1 (⟺ λ^{1+σ^{−1}} ≠ 1).

**Step 1 (δ-splitting).** δ := ρ_λρ_ν^{−1} = I₃ ⊗ (T_λ T_ν^{−1}) = I₃ ⊗ diag(μ, 1, …, 1), because T_λ = D_λ T, T_ν = D_ν T with T the plain cyclic shift and D_μ' = diag(μ', 1,…,1), so T_λ T_ν^{−1} = D_λ T T^{−1} D_ν^{−1} = D_λ D_ν^{−1}. For H invariant under ρ_λ and ρ_ν (hence under δ): for h ∈ H, (δ − I)h = (μ−1)h^{[0]}⊗e₀ ∈ H, so h^{[0]}⊗e₀ ∈ H and h − h^{[0]}⊗e₀ ∈ H. Thus H = H^{(0)} ⊕ H^{(+)}, H^{(0)} = H ∩ (F³⊗e₀) =: U⊗e₀, H^{(+)} = H ∩ (⊕_{k≥1} F³⊗e_k).

**Step 2 (lower bound).** ρ_λ(u⊗e₀) = u⊗e₁ (no wrap on the forward step) ∈ H; inductively U⊗e_k ∈ H for all k, so U⊗F^n ⊆ H.

**Step 3 (closure operators on H₊).** For w ∈ H₊ (w^{[0]} = 0): ρ_λ w = λ w^{[n−1]}⊗e₀ + S₊ w with S₊w = Σ_{k=1}^{n−2}w^{[k]}⊗e_{k+1}. Since ρ_λ w ∈ H and the e₀-part lies in U⊗e₀: S₊w ∈ H₊ and λw^{[n−1]} ∈ U. Similarly ρ_λ^{−1}w = w^{[1]}⊗e₀ + S₋w with S₋w = Σ_{k=2}^{n−1}w^{[k]}⊗e_{k−1}; hence S₋w ∈ H₊ and w^{[1]} ∈ U. (Direct computation: (ρ_λ^{−1}w)_j = w_{j+1} for j ≤ n−2 and (ρ_λ^{−1}w)_{n−1} = λ^{−1}w_0 = 0.)

**Step 4 (decoupling).** For w ∈ H₊ and 1 ≤ k ≤ n−1 set D_k(w) := S₊^{k−1}S₋^{k−1}w. Induction on the definitions gives S₋^{a}w = Σ_{i=1}^{n−1−a} w^{[i+a]}⊗e_i and S₊^{a}S₋^{a}w = Σ_{j=a+1}^{n−1} w^{[j]}⊗e_j = D_{a+1}(w) ∈ H₊ (closure under S₊, S₋ from Step 3). Hence w^{[k]}⊗e_k = D_k − D_{k+1} ∈ H₊ for k ≤ n−2 and w^{[n−1]}⊗e_{n−1} = D_{n−1} ∈ H₊. Therefore H₊ = ⊕_{k=1}^{n−1} W_k ⊗ e_k with W_k := {w^{[k]} : w ∈ H₊} ⊆ F³.

**Step 5 (all ranks equal).** From Step 2: U ⊆ W_k for all k. From Step 3: W_1 ⊆ U (w^{[1]} ∈ U) and W_{n−1} ⊆ U (w^{[n−1]} ∈ U), so W_1 = W_{n−1} = U. From S₊-closure: (S₊w)^{[k]} = w^{[k−1]} for 2 ≤ k ≤ n−1 ⇒ W_{k−1} ⊆ W_k. Ascending chain between two copies of U ⇒ W_k = U for all k. Hence H = U⊗e₀ ⊕ ⊕_{k=1}^{n−1}U⊗e_k = **U ⊗ F^n**, and by Step 2 equality holds. This proves (T2a) (uniqueness of U: U = {profile at position 0}).

**Step 6 (isotropy forces U ⊆ pure-v).** Let h = h_κ(C) = U⊗F^n. For u, u' ∈ U and β, β' ∈ F^n, x = u⊗β, y = u'⊗β' ∈ h; by (T0b) the A-pairing vanishes. By Lemma (E) the three forms vanish; evaluating with β = β' = e₀ (so ⟨β, β'⟩_σ = 1 ≠ 0) gives u₁(u'₁)^σ = u₂(u'₂)^σ = u₂(u'₃)^σ + u₃(u'₂)^σ = 0 for all u, u' ∈ U. Taking u = u': u₁^{1+σ} = 0 ⇒ u₁ = 0; u₂^{1+σ} = 0 ⇒ u₂ = 0. Hence U ⊆ span{(0,0,1)} and U ∈ {0, span{(0,0,1)}}. Therefore h ∈ {0, V} with V = (0,0,1)⊗F^n = {(0 | vβ)}, proving (T2b)'s first sentence.

**Step 7 (h = V exactly for C = A₀ × V).** (⇐) If C = A₀ × V: every c = (a | vβ) ∈ C has d⁰-part 0, so for y = (0|vβ') ∈ V: φ₁ = ⟨a, 0⟩ = 0, φ₂ = ⟨0, β'⟩ = 0, φ₃ = ⟨0, β'⟩ + ⟨β, 0⟩ = 0 ⇒ V ⊆ C^{⊥κ}; also V ⊆ C; hence h ⊇ V and by Step 6 h = V. (⇒) If h = V then V ⊆ C and V ⊆ C^{⊥κ}. For y = (0 | vβ') ∈ V and c = (a | d⁰ + v d¹) ∈ C: φ₃(c, y) = ⟨d⁰, β'⟩ + ⟨0, d¹⟩-term = ⟨d⁰, β'⟩_σ = 0 for all β' ⇒ d⁰ = 0. So C ⊆ {(a | v d¹)}; with V ⊆ C, for any c = (a | v d¹) ∈ C also (0 | v d¹) ∈ V ⊆ C, hence (a | 0) = c − (0|vd¹) ∈ C. Therefore C = π₁(C) × V = A₀ × V with A₀ = π₁(C) λ-QT. In particular C is separable, so non-separable C has h = 0. ∎

## 5. Proof of (T3)

Assume λ^{1+σ^{−1}} = 1, so ν = λ.

**(T3a)** C and C^{⊥κ} are S-submodules of M (T0a + T1), so h = C ∩ C^{⊥κ} is an S-submodule; total isotropy is (T0b).

**(T3b), (T3c)** Lemma (E): h = Φ^{−1}(Rad(ΦC)) and dim h = k − rank(Γ₁|Γ₂|Γ₃); with B the basis matrix of Φ(C) and Γ the stacked Gram matrix, Φ(h) = {T·B : T·Γ = 0} = (left kernel of Γ)·B. Basis-independence: the map C → (σ-semilinear duals)³, x ↦ (φ₁(x,·), φ₂(x,·), φ₃(x,·)) is F-linear and its kernel is h; rank and kernel are basis-free. ∎

**(T3d)** Immediate from Lemma (E)'s expansion: the v-part of ⟨x, y⟩_κ is d⁰d'¹ + d¹d'⁰ — no d¹d'¹ term (v² = 0). The counterexamples file shows that dropping φ₃'s cross term or replacing it by ⟨x³,y³⟩ changes hull dimensions, so the coupling form is indispensable.

**(T3e)** Let gcd(n, p) = 1. Then f = x^n − λ is squarefree: f' = n x^{n−1} ≠ 0 and gcd(f, f') = gcd(x^n−λ, nx^{n−1}) = 1 (f(0) = −λ ≠ 0). So f = ∏_{j} f_j distinct irreducibles and S ≅ ∏_j K_j, K_j = F[x]/⟨f_j⟩ (CRT). S-modules = families of K_j-vector spaces; submodules of M = S³ = ∏_j K_j³ are families C = (C^{(j)}) of K_j-subspaces C^{(j)} ⊆ K_j³. As S-modules: C ≅ ⊕_j (K_j^{dim C^{(j)}}). C free of rank r over S ≅ ∏K_j ⟺ C ≅ S^r = ⊕_j K_j^r ⟺ dim_{K_j}C^{(j)} = r for all j. If the ranks differ, C is a direct summand of a free module but not free (semisimple ⇒ projective) = weakly free. Non-free (not projective) is impossible over a semisimple ring; for p | n, f is not squarefree, S has nilpotents and non-projective modules exist — that case is not claimed here (see the limitations file). Component ranks of h itself come from (T3b); the coefficient pairing does **not** decouple over the CRT components — see §5.4.

**§5.4 (why hull components mix; exhibit).** The coefficient pairing is ⟨u, w⟩_σ = Σ u_i w_i^σ = [x^{n−1}](u·w^† mod f) (identity (1) below). Under CRT, u ↦ (u|_{f_j})_j and w^† ↦ ((w^†)|_{f_j})_j; the polynomial w^† = x^{n−1}w^σ(x^{−1}) evaluated at a root α of f_j involves α^{−1} and σ(α), which are roots of the σ-reciprocal polynomial of f_j. So component j of u pairs with the σ-reciprocal partner of component j of w; components are exchanged in pairs {j, j*}. Consequently h = Φ^{−1}(Rad) is not ⊕_j (componentwise radicals) in general. This is exhibited computationally in `CT1_INDEPENDENT_VERIFICATION.md` (test C3) and is the reason no naive componentwise dimension formula is claimed.

## 6. Proof of (C1)

**Identity (1).** For u, w ∈ S (representatives of degree < n): ⟨u, w⟩_σ = [x^{n−1}](u·w^† mod f), where w^† = x^{n−1}w^σ(x^{−1}).
*Proof.* u·w^† = Σ_{i,j} u_i w_j^σ x^{i+n−1−j}; the coefficient of x^{n−1} is Σ_i u_i w_i^σ. The product has degree ≤ 2n−2; reducing mod f (x^n = λ) wraps only exponents e ∈ [n, 2n−2] to λx^{e−n} with e − n ≤ n − 2, never touching the x^{n−1} coefficient. ∎

**Lemma (Res).** The F-bilinear pairing (z, s) ↦ [x^{n−1}](zs mod f) on S is nondegenerate.
*Proof.* If [x^{n−1}](zs) = 0 for all s ∈ S, take s = x^j, j = 0,…,n−2: [x^{n−1}](z x^j) = z_{n−1−j} = 0; take s = x^{n−1}: [x^{n−1}](z x^{n−1}) = z_0 (wrap terms land in degrees ≤ n−2). Hence z = 0. ∎

**Lemma (†).** The map h ↦ h^† on S is σ-semilinear and anti-multiplicative: (ab)^† = λ^{−1}x a^† b^† (mod f).
*Proof.* Semilinearity is clear. (ab)^† = x^{n−1}a^σ(x^{−1})b^σ(x^{−1}) = x^{1−n}(a^†b^†); and x^{1−n} = x·x^{−n} ≡ λ^{−1}x (mod f) since x^n ≡ λ. ∎ **[CORRECTED in Phase 2E, 2026-12-22 — correction S8. Lemma (†) is FALSE. The proof evaluates (ab)^† using the UNREDUCED product ab; the true (ab)^† is computed from ab reduced mod f to degree < n, and the two differ whenever deg(ab) ≥ n. Hand-verified counterexample (𝔽₉ = 𝔽₃[t]/(t²+1), n = 2, λ = 3, κ = 0, σ = id, a = b = x): (ab)^† = (x²)^† = 3x whereas λ^{−1}·x·a^†b^† = 6x ≠ 3x (here 3⁻¹ = 6 in 𝔽₉). Numerically the identity fails 150–170 of 200 random pairs in every regime tested (Regime B 𝔽₉ n=2 λ=3; Regime A 𝔽₉ n=2 λ∈{4,5,7}; 𝔽₄ n=3 λ=1) — `PHASE_2E_ADJUDICATION_OUTPUT.txt`, section (C). The ratio (ab)^†/(a^†b^†) is not constant depending only on λ, x (section (C2) of the same output); no replacement law is claimed, and none is needed. Consequences: (i) Identity (1) and Lemma (Res) above are CORRECT (their proofs do not use (†); both re-verified Phase 2E); (ii) (C1a) is correct as stated (proved from Identity (1) + Lemma (Res) alone); (iii) the STATEMENTS (C1b), (C1c) remain TRUE and have complete new proofs not using (†): h = g·W by direct substitution into the three conditions of (C1a), Ann(g) ⊆ W trivially, dim_F h = dim_F W − dim_F Ann(g) by rank–nullity for the F-linear map s ↦ gs, and LCD ⟺ W = Ann(g); verified 80/80 in both regimes (`PHASE_2E_ADJUDICATION_DEF_OUTPUT.txt`, section (D)); (iv) the clause "W is an S-submodule" in the old proof loses its proof — observed true in 80/80 tested one-generator codes but UNPROVED and unnecessary, so it is dropped from the paper's statements (`MAIN_THEOREMS_DRAFT.md`, Theorem E); (v) the proof register line below is corrected accordingly.]*

**Proof of (C1a).** Let C = gS and y ∈ M ≅ S³ (coordinatewise identification via the power basis). By Identity (1):

φ₁(gs, y) = ⟨g₁ s, y¹⟩_σ = [x^{n−1}](g₁ s (y¹)^†) = 0 for all s ∈ S
⟺ g₁ (y¹)^† = 0 in S (by Lemma (Res), since s ↦ [x^{n−1}]((g₁(y¹)^†)s) must vanish identically).

Likewise φ₂(gs, y) = 0 ∀s ⟺ g₂ (y²)^† = 0, and φ₃(gs, y) = 0 ∀s ⟺ g₂ (y³)^† + g₃ (y²)^† = 0. Hence y ∈ C^{⊥κ} exactly under the three stated conditions. ∎

**Proof of (C1b), (C1c).** h = C ∩ C^{⊥κ} = {g s : s satisfies the three conditions with (y¹,y²,y³) = (g₁s, g₂s, g₃s)} = g·W with W = {s ∈ S : g₁(g₁s)^† = 0, g₂(g₂s)^† = 0, g₂(g₃s)^† + g₃(g₂s)^† = 0}. W is an S-submodule of S (conditions are S-linear in s after †-semilinearity: note (g_i s)^† = s^† g_i^† λ^{−1}x by Lemma (†), so each condition is s^† ∈ (a fixed ideal), i.e. s ∈ (the †-preimage of an ideal) — again an S-submodule since † is a semilinear bijection of S). The map s ↦ g s has kernel Ann(g) := Ann(g₁) ∩ Ann(g₂) ∩ Ann(g₃) ⊆ W (if g_i s = 0 then (g_i s)^† = 0 and the conditions hold), so h ≅ W / Ann(g) and dim_F h = dim_F W − dim_F Ann(g). Ann(g_i) = ⟨f/ gcd(f, g_i)⟩ in S: f | g_i s ⟺ (f/d) | (g_i/d)s with d = gcd(f, g_i), gcd(f/d, g_i/d) = 1 ⟺ (f/d) | s. So all data are gcd/ideal data in F[x] modulo f. When g₃ = 0 the third condition becomes g₂(y³)^† = 0, decoupled from y²; the hull then splits into two independent principal-ideal conditions, recovering the classical structure ("dual of principal ideal = σ-reciprocal of complementary ideal"): for D = F, σ = id, λ = 1 this is the classical reciprocal dual of ⟨g⟩ ⊆ F[x]/⟨x^n−1⟩. ∎

## 7. Proof register (what is used where)

| Claim | Used ingredients |
|---|---|
| (T0) | module law of S, Lemma (E) |
| (T1) | Lemma (S) |
| (T2) | δ-splitting + closure operators S₊/S₋ + decoupling (Step 4) + isotropy |
| (T3a–d) | (T0), (T1), Lemma (E) |
| (T3e) | CRT squarefreeness, semisimple module theory |
| (C1) | Identity (1), Lemma (Res) — **[corrected Phase 2E: Lemma (†) REMOVED, FALSE (correction S8, see §6)]** |

No step assumes field-linearity beyond F-linearity, freeness of C, or 2κ ≡ 0 (mod m). Where a hypothesis is used it is stated in `CT1_EXACT_THEOREM.md` §Remarks.

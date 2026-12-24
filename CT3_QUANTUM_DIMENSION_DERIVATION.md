# CT3_QUANTUM_DIMENSION_DERIVATION

**Phase 2C, Task 2 — first-principles derivation of the quantum dimension K, with all subspace dimensions, and reconciliation of every formula in circulation.** Date 2026-12-22. Conventions locked in `CT3_PARAMETER_CONVENTION_LOCK.md`. The derivation below is performed **before** any candidate parameter is consulted; Candidate A's value is checked against it afterwards, not the other way around.

---

## 1. Setup and subspace dimensions (everything counted explicitly)

Fix q prime power, N = 3n, F_q^N with the nondegenerate symmetric bilinear form β = Ω (κ = 0 scope). Pauli operators X^a, Z^b (a, b ∈ F_q^N) satisfy X^a Z^b = χ(Ω(a,b)) Z^b X^a with χ a nontrivial additive character of F_q (for q = p prime: ω = e^{2πi/p}, phase ω^{Ω(a,b)}).

**Phase space.** V = F_q^N ⊕ F_q^N (X-exponent ⊕ Z-exponent), dim_Fq V = 2N, with symplectic form ω((x,z),(x′,z′)) = Ω(x,z′) − Ω(x′,z) (alternating, nondegenerate since Ω is).

**Classical input.** E ⊆ F_q^N, F_q-linear, dim E = k_E (for us E = ΦC with k_E = dim_F C). Let {e₁,…,e_{k_E}} be a basis; G the k_E × N generator matrix.

**Operator subspace.** W := E ⊕ E ⊆ V — the exponent vectors of the 2k_E stabilizer candidates X^e, Z^e (e ∈ E). dim W = 2k_E.

**Symplectic dual of W.** (x,z) ∈ W^{⊥ω} ⟺ Ω(x, E) = 0 and Ω(E, z) = 0 ⟺ x, z ∈ E^{⊥Ω} =: D. Hence

  W^{⊥ω} = D ⊕ D, dim = 2·dim D = 2(N − k_E).

**Radical of ω|_W.** Rad_ω(W) = W ∩ W^{⊥ω} = (E ⊕ E) ∩ (D ⊕ D) = (E ∩ D) ⊕ (E ∩ D). Writing h := E ∩ D = E ∩ E^{⊥Ω} (the Ω-radical / correct dual intersection):

  dim Rad_ω(W) = 2·dim h.

**Rank of the restricted form.**

  rank(ω|_W) = dim W − dim Rad_ω(W) = 2k_E − 2·dim h = 2(k_E − dim h).

Define **c := k_E − dim h**. Then rank(ω|_W) = 2c.

**Link to the Gram matrix.** The matrix of ω|_W in the basis (e_a,0), (0,e_a) is [[0, Γ_Ω], [−Γ_Ωᵀ, 0]] with Γ_Ω = (Ω(e_a,e_b)); its rank is 2·rank(Γ_Ω). Hence

  **c = rank_F(Γ_Ω) = k_E − dim(E ∩ E^{⊥Ω})**   (rank-nullity on u ↦ Ω(Gu, E), kernel = E ∩ D).

**Link to the hull.** h_A ⊆ h (each of φ₁,φ₂,φ₃ vanishing implies Ω = φ₁+φ₂+φ₃ vanishes); strict inclusion possible (§4, corrected example). So dim h ≥ dim h_A and **c = k_E − dim h ≤ k_E − dim h_A**: entanglement must be computed from the Ω-dual intersection h, never from h_A.

**Symplectic decomposition (standard alternating-form theory, valid in every characteristic).** W = Rad_ω(W) ⊥ H where H is a subspace on which ω is nondegenerate (hyperbolic), dim H = 2c. Choose a hyperbolic basis of H: (u_i, v_i), i = 1..c, with ω(u_i, v_j) = δ_ij and all other pairings zero.

## 2. From the operator data to the code: the dimension count

**Step 1 (commuting part).** The operators with exponents in Rad_ω(W) = h ⊕ h pairwise commute (ω|_Rad = 0) and commute with every operator of W (radical property). They generate an abelian group of order q^{2·dim h} on the N qudits — genuine stabilizer generators.

**Step 2 (non-commuting part and the repair lemma).** The 2c operators with exponents in H come in c hyperbolic pairs (u_i, v_i) with [U_i, V_i] ≠ 0. Each pair is repaired by consuming exactly one ebit (one maximally entangled pair shared with the receiver), after which the repaired operators commute and contribute **one** independent stabilizer generator each. This is the entanglement-repair lemma of the EAQECC construction — the single ingredient imported from the literature, and its hypotheses are exactly what we verified above (ω|_W alternating with rank 2c; hyperbolic decomposition). Sources: Brun–Devetak–Hsieh, Science 314, 436 (2006); Wilde–Brun, PRA 77, 064302 (2008) Theorem 1 (explicit count c = rank(H_XH_Zᵀ+H_ZH_Xᵀ)/2); extension of the binary formulas to arbitrary finite fields: "Entanglement-assisted quantum error-correcting codes over arbitrary finite fields", Quantum Information Processing 18 (2019) (cited as [11] in arXiv:2007.01113). See §5 for why no hypothesis is left unverified.

**Step 3 (extended stabilizer).** On the joint system of N code qudits plus the 2c ebit qudits, the abelian stabilizer group S_ext has

  |S_ext| = q^{s_ext},  s_ext = 2c (ebit stabilizers) + 2·dim h (commuting part) + c (repaired pairs) = 2·dim h + 3c.

**Step 4 (logical dimension).** The joint +1 code space has dimension q^{N+2c−s_ext}; it is the message space (dim q^K) tensored with the single ebit state (dim 1). Therefore

  K = N + 2c − s_ext = N + 2c − 2·dim h − 3c = N − 2·dim h − c.

Substituting dim h = k_E − c:

  **K = N − 2k_E + c = N − k_E − dim h.**   (D1)

**Step 5 (encoder bound and consistency).** The encoder isometry E : (C^q)^{⊗K} ⊗ (C^q)^{⊗c} → (C^q)^{⊗N} requires K + c ≤ N: K + c = N − 2k_E + 2c = N − 2(k_E − c) = N − 2·dim h ≤ N ✓ always satisfied. Also c ≤ k_E (rank of a k_E × k_E matrix) ✓. In the two extremes: h = E (self-orthogonal): c = 0, K = N − 2k_E (CSS ✓); h = 0 and c = k_E: K = N − k_E.

**Step 6 (stabilizer dimension, for the record).** s_ext = 2c + 2·dim h + c; equivalently K = N + 2c − s_ext (used as an independent cross-check in the re-audit).

## 3. The quantum distance

The logical operators are the elements of W^{⊥ω} modulo the stabilizer (in the repaired setting, the standard argument of the EAQECC construction; sources below). An X-type logical operator X^y must commute with the Z-part (y ∈ D = E^{⊥Ω}) and must not lie in the stabilizer (y ∉ E modulo the repaired part); the minimum weight of a nontrivial logical operator is therefore

  **d_Q = min{wt(y) : y ∈ E^{⊥Ω} ∖ (E ∩ E^{⊥Ω})}.**

**Set identity (proves the two candidate forms equal):** for any sets E, D with h = E ∩ D, D ∖ h = D ∖ (E ∩ D) = D ∖ E. Hence

  d_Q = min{wt(y) : y ∈ D ∖ E} = min{wt(y) : y ∈ D ∖ h},

and Phase 2B's form ("min wt(Ω-dual ∖ ΦC)") and the literature's form ("min wt(C^⊥ ∖ (C ∩ C^⊥))") are literally the same set. Verified exhaustively on 880 random codes (CT3_PHASE2C_REAUDIT.py, R5).

Sources for the distance formula: arXiv:2105.02166 Proposition 2 ("d′ is the minimum Hamming weight of a vector in the set C ∖ (C ∩ C^{⊥_H})" in their dual-input convention); arXiv:2608.17118 ("d = d(C^⊥ ∖ (C ∩ C^⊥))" — the precise form); Quantum Information Processing 24:198 (2025), Proposition 2 ("δ = wt(C^{⊥_H}) if C^{⊥_H} ⊆ C, otherwise wt(C^{⊥_H} ∖ (C ∩ C^{⊥_H}))"; the code is nondegenerate/pure if δ = wt(C^{⊥_H}) — both candidates satisfy the "otherwise" branch).

## 4. Supersession and corrections (binding; all previous files preserved as instructed)

* **S1 (corrects `CT3_EAQECC_FEASIBILITY.md` Prop. 2 and `CT3_FULL_PROOFS.md` EA-4, both preserved).** The strictness example "𝔽₄, n = 1, C = span{(1|v)}: Ω(g,g) = 1+0+1 = 2 = 0 in 𝔽₄" is arithmetically wrong: pair3(g,g) = (φ₁,φ₂,φ₃) = (1, 0, 0), so Ω(g,g) = 1 ≠ 0. The sum 1+0+1 is the **naive plain dot product** on Φ(g) = (1,0,1), not Ω. Consequently the Phase 2B claim that "W2 shows rad_Ω ⊋ h_A" is false for that code (both hulls are 0 there). **The inclusion h_A ⊆ rad_Ω can be strict, and the correct example is:** 𝔽₉, n = 1, C = span{(0|1+v)}: pair3(g,g) = (0, 1, 2) (over 𝔽₉), so h_A = 0 while Ω(g,g) = 0 gives rad_Ω = E: strict inclusion. 72 such codes exist. **[CORRECTED in Phase 3, 2026-12-22 — correction S9: the count "72 such codes" counted nonzero generator vectors. The precise count, regenerated by `verify_all.py` section D3: among the 91 one-dimensional codes over 𝔽₉, n = 1, exactly 9 distinct codes satisfy h_A = 0 ⊊ rad_Ω = C, and their nonzero generator vectors number 72. The strictness statement itself is unaffected.]** (The same corrected example demonstrates the entanglement trap: c_true = 0 vs c_wrong(h_A) = 1.) Verified in `CT3_PHASE2C_REAUDIT.py` R4.
* **S2 (corrects the interpretation of Phase 2B's W2).** W2 correctly demonstrates that the **naive Euclidean (plain dot product) duality on the Gray image fails** versus the true A-duality (true A-dual dim 1 vs naive Euclidean dual dim 2 over 𝔽₄) — that adversarial result stands. It does **not** demonstrate the A-hull vs rad_Ω entanglement trap (both hulls coincide for that code); S1's example does.
* **S3 (completes `CT3_FULL_PROOFS.md` EA-2).** The statement d_Q = min wt(Ω-dual ∖ ΦC) is **confirmed correct** (set identity + literature, §3), but the Phase 2B derivation covered only the CSS case; the general derivation is §3 above. No value in any candidate changes.
* **S4 (new, absent from Phase 2B).** The hard encoder bound K + c ≤ N is now derived and locked (§2 Step 5).
* **S5 (new).** The Singleton-bound provenance and regime statement is in `CT3_SINGLETON_CHECK.md` §3 and is binding.
* **S6 (Phase 2D, 2026-12-22; corrects the stated value of Ω(g,g) for Candidate A in `CT3_CANDIDATE_CONSTRUCTIONS.md` (Phase 2B, Candidate A 'Hull / intersection computation') and `CT3_CANDIDATE_A_REAUDIT.md` §2 — both preserved with visible correction markers).** The values "φ₃(g,g) = 2+2 = 4" and "Ω(g,g) = 2+2+4 = 8 = −1 in 𝔽₉" are ℤ/9-arithmetic and **false in 𝔽₉**, which has characteristic 3: φ₃(g,g) = 2+2 = 1 and Ω(g,g) = 2+2+1 = **2 = −1 ≠ 0** in 𝔽₉ (note −1 = 2 in char 3). The root cause is hand arithmetic done in ℤ/9 instead of 𝔽₉ — the recorded trap "F₉ ≠ Z/9". **No certified parameter changes**: rank([[2]]) = rank([[8]]) = 1, so c = 1, K = 5, d_Q = 2, [[6,5,2;1]]₉ all stand; the verification script `CT3_PHASE2C_REAUDIT.py` computed true 𝔽₉ throughout (its output Γ_Ω = [[2]] was correct) and reproduces 5/5 PASS. Independently re-verified in Phase 2D with a separate 𝔽₉ implementation (`PHASE_2D_TARGETED_CHECK.py`): φ₁(g,g) = 2, φ₂(g,g) = 2, φ₃(g,g) = 1, Ω(g,g) = 2; full dual enumeration re-confirms d_Q = 2, K = 5 by all routes, BDH saturation, and the Candidate B values. **Minor imprecision recorded at the same time (noncritical):** the Phase 2B phrase "Ω(e_i, g) = g_i = 1 for every i" is exact in the u- and d¹-blocks but equals 2 in the d⁰-block (computed values over the u|d⁰|d¹ blocks: 1,1,2,2,1,1); the nonvanishing used for the weight-1 exclusion holds for every i, so the distance proof is unaffected.

## 5. The formulas in circulation, compared (Task 2's core question)

**Master formula (derived above): K = N − dim W + c, c = (1/2)·rank(ω|_W).** This is literally Wilde–Brun, PRA 77, 064302 (2008), Theorem 1: a check matrix H = [H_Z | H_X] of an (n−k)×2n quantum code yields an EAQECC [[n, k+c; c]] with c = rank(H_XH_Zᵀ+H_ZH_Xᵀ)/2 — here the "k" in the input is k_WB = N − dim W, so K = k_WB + c = N − dim W + c ✓ and rank(H_XH_Zᵀ+H_ZH_Xᵀ) = rank(ω|_W) ✓.

**All other formulas are instances of the master formula under specific input conventions:**

| Formula | Input convention (what "k" is) | Source | Instance of master? |
|---|---|---|---|
| K = N − 2k_E + c | k_E = dim of the code E whose X/Z operators generate the stabilizer (our case: E = ΦC) | Galindo–Hernando–Ruano, arXiv:2007.01113, Thm 3 ([[n, n−2k+c, d; c]], c = dim E − dim(E∩C)); QIP 24:198 (2025) Prop. 2 (κ = n−2k+c) | Yes: dim W = 2k_E |
| K = 2k₁ − N + c | k₁ = dim of the code C₁ whose **parity check** P (rows spanning E) is given: C₁ = E^{⊥Ω} | Brun et al. via arXiv:2105.00513, Lemma 1 ([[n, 2k−n+c, d; c]], c = rank(PP†)); arXiv:2105.02166 Prop. 2 | Yes: dim W = 2k_E = 2(N − k₁); same c = rank(PP†) |
| K = k₁ + k₂ − N + c | two codes with parity checks H₁, H₂; stabilizer X^{H₁-rows}, Z^{H₂-rows} | Wilde–Brun Cor. 1 (arXiv:0804.1404); arXiv:1807.03166 ("Brun et al.") | Yes: dim W = (N−k₁)+(N−k₂) |
| K = k_WB + c | Wilde–Brun check-matrix input, k_WB = N − dim W | arXiv:0804.1404 Thm 1 | It IS the master formula |
| K = k + c (with dim C = (n−k)/2) | input code C of dimension (N−k)/2, EAQECC [[N, k+c, d; c]] | arXiv:2608.17118 (Galindo–Hernando–Martín-Cruz–Matsumoto) | Yes: N − 2·((N−k)/2) + c = k + c |

**Numerical demonstration that the choice is NOT made to fit Candidate A** (verified in the re-audit run, §R1 and the inline check recorded in `CT3_PHASE2C_REAUDIT_OUTPUT.txt` / session log): for E = span{(1,1,1,1,1,1)} (N = 6, k_E = 1, c = 1, dim rad_Ω = 0):
1. primal input: K = 6 − 2·1 + 1 = **5**;
2. parity-check input C₁ = E^{⊥Ω} (dim 5, P = [g]): rank(PPᵀ) = 1, K = 2·5 − 6 + 1 = **5**;
3. two-code input H₁ = H₂ = P: K = 5 + 5 − 6 + 1 = **5**, c = rank(H₁H₂ᵀ) = **1**;
4. Wilde–Brun input: dim W = 2, k_WB = 4, K = 4 + 1 = **5**.
All four agree on K = 5, c = 1 — and **misapplying any formula under the wrong input convention gives nonsense**: "2k − N + c" with the primal k = 1 gives −3; "N − 2k + c" with the dual k₁ = 5 gives −3. Hence each formula is valid only under its own convention, and the master formula K = N − dim W + c is the unique convention-free statement. The derivation above was completed and checked against Wilde–Brun's published theorem **before** the candidate value was computed; the agreement is a verification, not a selection.

## 6. What is proved here vs imported

* Proved in §1–§2 with full subspace accounting: W^{⊥ω}, Rad_ω(W), rank(ω|_W) = 2c, c = rank Γ_Ω = k_E − dim h, the count K = N − 2k_E + c given the repair lemma, the encoder bound K + c ≤ N, the set identity behind the distance formula.
* Imported (stated as such, hypotheses verified in our setting): the ebit-repair lemma (Brun–Devetak–Hsieh 2006; Wilde–Brun 2008 Thm 1) and its arbitrary-finite-field extension (QIP 2019, cited as [11] in arXiv:2007.01113). No field-linear EAQECC theorem is imported wholesale: every hypothesis of the construction (bilinearity and nondegeneracy of Ω — Feasibility Prop. 1; F_q-linearity of E — W5 of the Phase 2B suite; the symplectic rank and radical computation — §1; the hyperbolic decomposition — alternating-form theory) is verified in our setting, and the only externally quoted engine is the repair step whose statement and hypotheses are matched exactly.

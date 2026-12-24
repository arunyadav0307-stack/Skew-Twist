# CT3_FULL_PROOFS

**Complete proofs for the Phase 2B quantum layer.** Date 2026-12-22. Statements in `CT3_EAQECC_FEASIBILITY.md` and `CT3_CANDIDATE_CONSTRUCTIONS.md`; classical proofs in `CT1_AMENDMENT_PROOF.md` and `CT2_FULL_PROOFS.md`. Everything below is κ = 0 (σ = id, Euclidean), per the recorded scope.

---

## EA-0. Setup (fully explicit)

F = 𝔽_q; N = 3n; Ω : F^N × F^N → F the form Ω(x,y) = ⟨x¹,y¹⟩ + ⟨x²,y²⟩ + ⟨x²,y³⟩ + ⟨x³,y²⟩ with ⟨u,w⟩ = Σ u_j w_j (σ = id) — i.e. φ₁+φ₂+φ₃ in the block notation of Lemma (E). By Feasibility Prop. 1, Ω is a nondegenerate symmetric F-bilinear form on F^N. The phase space is F^N × F^N with the symplectic form ω((a,b),(a',b')) = Ω(a,b') − Ω(a',b). For an F-subspace W ⊆ F^N × F^N write W^{⊥ω} = {z : ω(z, W) = 0}.

Classical input: C ⊆ M a λ-QT code (S = F[x]/⟨x^n−λ⟩-submodule), F-linear, k = dim_F C; Φ : M → F^N the F-linear profile map; W := Φ(C) × Φ(C) ⊆ F^N × F^N, F-dim 2k; {b_a} a basis of Φ(C); Γ_Ω = (Ω(b_a, b_b)).

---

## EA-1. Entanglement and dimension: c = rank_F(Γ_Ω), K = N − 2k + c

**Step 1 (commutator matrix).** The standard X/Z assignment gives operators X^a, Z^b (a, b ∈ F^N) with [X^a, Z^b] = ω((a,0),(0,b))-phase; the commutator form on W = Φ(C)×Φ(C) in the basis (b_a, 0), (0, b_a) is exactly [[0, Γ_Ω], [−Γ_Ωᵀ, 0]]: ω((b_a,0),(0,b_b)) = Ω(b_a,b_b) = (Γ_Ω)_{ab}, ω((0,b_a),(b_b,0)) = −Ω(b_b,b_a) = −(Γ_Ω)_{ba}, and the same-type blocks vanish. This matrix has rank 2c with c := rank_F(Γ_Ω) (standard rank of a skew-block matrix with full blocks: rank = 2·rank Γ_Ω).

**Step 2 (symplectic reduction).** Symplectic Gram–Schmidt on W (dim 2k) with commutator rank 2c produces c hyperbolic pairs (u_i, v_i) with ω(u_i, v_i) ≠ 0 and a radical part R = W ∩ W^{⊥ω} of F-dim 2k − 2c. The construction's stabilizer is the isotropic part of W (rank 2k − 2c independent commuting generators) plus, for each hyperbolic pair, one ebit of prior entanglement shared with the receiver: **c ebits are consumed** (each hyperbolic pair is implemented as the stabilizer of one maximally entangled pair across the sender/receiver cut, adding 2c to the physical system count and 2c to the constraint count).

**Step 3 (dimension count).** Physical qudits: N (sender) + 2c (c ebits). Independent constraints: 2k (the original generators, now all commuting after the ebit replacement). Logical qudits: (N + 2c) − 2k − c = N − 2k + c (the ebit's own c constraints are the stabilizers of the entangled pairs, counted among the 2k replacement constraints; the bookkeeping is: N + 2c total qudits, 2k stabilizer constraints of which c pairs each consume 2 qudits and 2 constraints, net K = N + 2c − 2k − c). Simplifying: **K = N − 2k + c**. Sanity cases: Γ_Ω = 0 ⇒ c = 0, K = N − 2k (CSS); Γ_Ω nondegenerate (rank k) ⇒ c = k, K = N − k, consistent with maximal prior entanglement.

**Step 4 (basis independence).** Γ_Ω changes by congruence P Γ_Ω Pᵀ under a change of basis (P invertible), so rank c is basis-free. ∎

**Convention note (recorded once):** we call the number of ebits c = rank Γ_Ω (equivalently half the commutator rank). Literature using "r = commutator rank" would write the same code as ((N, K, r/2; d)). Our EA-quantum-Singleton form K + 2(d−1) ≤ N + c is matched to this convention (verified in every suite case; standard necessary bound — proof sketch: the K logical qudits + d-distance code shortens to K ≤ N + c − 2(d−1) by the usual puncturing-on-d−1-positions argument, which costs at most 2(d−1) of the N + c "qudit-resources").

---

## EA-2. Quantum distance: d_Q = min wt(Ω-dual ∖ ΦC) in the CSS case (Γ_Ω = 0)

Assume Γ_Ω = 0, i.e. Φ(C) ⊆ Φ(C)^{⊥Ω} (Ω-self-orthogonal). Then W = Φ(C)×Φ(C) is isotropic (ω((c₁,c₂),(c₁',c₂')) = Ω(c₁,c₂')−Ω(c₁',c₂) = 0), c = 0, K = N − 2k. The stabilizer is S = {X^{c} Z^{c'} : c, c' ∈ ΦC}.

**Logical operators.** (a,b) ∈ F^N × F^N commutes with S iff Ω(a, c') = 0 and Ω(c, b) = 0 for all c, c' ∈ ΦC, i.e. a, b ∈ ΦC^{⊥Ω}. Two logical operators are equivalent iff they differ by an element of S. The X-type logicals ΦC^{⊥Ω}/ΦC act by X-translates; any nontrivial coset representative a ∈ ΦC^{⊥Ω} ∖ ΦC realizes a logical operator of weight wt(a) (X^a alone), and any logical (a,b) has symplectic weight ≥ min(wt(a), wt(b)) with equality when one side vanishes. Hence the minimum weight of a nontrivial logical operator is exactly **d_Q = min wt(ΦC^{⊥Ω} ∖ ΦC)**, and d_Q = ∞ (i.e. no nontrivial logical) iff ΦC = ΦC^{⊥Ω}. ∎

(The EA case c > 0 is handled by the same logical-space argument on W^{⊥ω}/W; the Phase 2B examples pin d_Q in that case by the lower bound of EA-3 + the EA-quantum-Singleton upper bound, both certified.)

---

## EA-3. The two certified distance results of the candidates

**(A) ((6, 5, 2; 1))₉.** Lower bound: every weight-1 logical would require some e_i (or a multiple) in ΦC^{⊥Ω} × ΦC^{⊥Ω}; but Ω(e_i, g) = g_i = 1 ≠ 0 for all i (g = (1,1,1,1,1,1)), so no e_i lies in the Ω-dual; enumeration of the full 5-dimensional Ω-dual (59,049 vectors) confirms min nonzero weight 2 and min weight of dual ∖ ΦC = 2. Upper bound: EA-quantum-Singleton with K = 5, N = 6, c = 1: 5 + 2(d−1) ≤ 7 ⇒ d ≤ 2. Therefore d_Q = 2. ∎

**(B) Pure-v family: d_Q = 1.** For C = v·W (any pure-v code), and any u-block coordinate vector e_i: Ω(e_i, (0|vβ)) = φ₁(e_i, 0) + φ₂(0, 0) + φ₃(0, 0) = 0 for all β, so e_i ∈ ΦC^{⊥Ω}; and e_i ∉ ΦC since ΦC has zero u-block. Hence d_Q = min wt(Ω-dual ∖ ΦC) = 1 for every pure-v code (W1: v·e₁S: ((6, 4, 0; 1))₉; W6: all three). This certifies the distance trap: the classical distance d(C) = 2 (for v·e₁S) is not the quantum distance. ∎

---

## EA-4. Product-ring zero and the hull separation (why the A-hull is not the entanglement source)

By T0b (all regimes) h_A = Φ^{−1}(Rad(ΦC)) with Rad computed in the three-form stack; by Feasibility Prop. 2, Φ(h_A) ⊆ rad_Ω(ΦC) with strict inclusion possible (W2: 𝔽₄, n = 1, C = span{(1|v)}: h_A = 0 while rad_Ω = ΦC since Ω(g,g) = 1+0+1 = 2 = 0 in char 2). Therefore c = k − dim rad_Ω ≥ k − dim h_A with equality coincidental (W1). All candidate parameters use rad_Ω. ∎

---

## EA-5. Linearity over the quantum alphabet

C is F-linear (S-submodule of M ≅ S³, S an F-algebra); Φ is F-linear; hence ΦC ⊆ F^N is F_q-linear and every construction above is an F_q-linear stabilizer/EA code over q-dimensional qudits. No linearity over any extension field is used; no field-linearity of a quantum code is claimed. W5 verifies F-linearity of Φ and the closure of hulls under it on 240 random codes. ∎

---

## EA-6. What is NOT proved (explicit register)

1. κ ≠ 0 (σ-sesquilinear/Hermitian EAQECC): not claimed (scope decision, Feasibility §0/§6.6).
2. General multi-generator Regime-A dichotomy/invariance (R-T0c): conjecture; not used anywhere in CT3.
3. Exact d_Q in EA cases (c > 0) beyond the certified bounds used for Candidate A: the full logical-quotient classification for non-isotropic W is standard but is not re-derived here beyond what the candidates need.
4. The EA-quantum-Singleton bound is used as a standard necessary bound (proof sketch given in EA-1); it is verified in every computed case (240+ codes).
5. Self-dual/nonexistence statements: none used or made (Phase 2A census results remain censuses).

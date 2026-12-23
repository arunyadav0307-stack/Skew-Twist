# CT3_CANDIDATE_A_REAUDIT

**Phase 2C, Task 3 — independent re-audit of Candidate A, g = (1,1|1,1|1,1).** Date 2026-12-22. All numbers below were recomputed by `CT3_PHASE2C_REAUDIT.py` (group R1, and the four-formula check recorded in the same session); nothing is copied unchecked from Phase 2B.

## 1. Classical data (Task 3, item 1)

| Quantity | Value | Computation |
|---|---|---|
| field, alphabet | F = 𝔽₉, 𝔞 = F × F[v]/⟨v²⟩, κ = 0, λ = 1 | fixed |
| classical code | C = g·S with g = (1,1 \| 1,1 \| 1,1); S-closure: T_λ g = g (all-ones vector is λ-constacyclic fixed for λ = 1) | verified: `T_lambda-invariance of C: True` |
| classical length over 𝔞 | n = 2 | by construction |
| classical dimension | k = dim_F C = 1 (= k_E = dim_F E, E = ΦC = span{(1,1,1,1,1,1)} ⊆ F₉⁶) | rref of generator row |
| classical distance, 𝔞-metric | d_𝔞(C) = 2 (both 𝔞-blocks of every nonzero codeword are nonzero) | enumerated |
| classical distance, Gray metric | d_Gray(E) = 6 (all six coordinates of t·g are nonzero for t ≠ 0) | enumerated |
| classical input length for the construction | N = 3n = 6 | convention lock §1 |

**Note (clarification, not a correction of value):** Phase 2B wrote "d(C) = 2" without naming the metric; it is the 𝔞-metric distance, correct but ambiguous next to N = 6. The construction itself never uses either classical distance.

## 2. Gram rank and entanglement (Task 3, items 2–3)

* Γ_Ω = (Ω(g,g)) = (φ₁+φ₂+φ₃)(g,g) = (2 + 2 + 4) = (8) = (−1) ≠ 0 in F₉ ⇒ **rank Γ_Ω = 1**. **[CORRECTED in Phase 2D, 2026-12-22 — correction S6 in `CT3_QUANTUM_DIMENSION_DERIVATION.md` §4: the arithmetic below is wrong in F9 (characteristic 3). True values: φ₃(g,g) = 2+2 = 1 and Ω(g,g) = 2+2+1 = 2 = −1 ≠ 0 in F9; '2+2+4 = 8' is ℤ/9-arithmetic. Every rank/parameter conclusion below is unaffected (rank [[2]] = rank [[8]] = 1); verified by independent code in `PHASE_2D_TARGETED_CHECK.py`.]**
* rad_Ω = E ∩ E^{⊥Ω} = 0 (dim 0); A-hull dim 0 (they coincide here — which is why this example never exposed the S1 error).
* **c = rank Γ_Ω = 1 ebit.** Equivalent readings, all verified: c = k_E − dim rad_Ω = 1 − 0 = 1; c = (1/2)·rank(ω|_W) = 1; c = rank(PPᵀ) = 1 in the parity-check convention (P = [g] spans E, C₁ = E^{⊥Ω} has dim 5).
* The A-hull route would also give 1 here — a coincidence; in general it is wrong (see `CT3_QUANTUM_DIMENSION_DERIVATION.md` §4, S1, and R4 of the re-audit).

## 3. Stabilizer dimension and logical dimension (Task 3, items 4–5)

* Operator subspace W = E ⊕ E, dim W = 2; Rad_ω(W) = 0 ⊕ 0 = 0; rank(ω|_W) = 2·1 = 2; hyperbolic part dim 2 = 2c.
* Extended stabilizer: s_ext = 2c + 2·dim rad_Ω + c = 2·1 + 0 + 1 = **3** (two ebit stabilizers + one repaired generator).
* Joint system: N + 2c = 6 + 2 = 8 qudits; +1 code space dim = q^{8−3} = q⁵.
* **K = N − 2k_E + c = 6 − 2 + 1 = 5.** Cross-checks (all computed): K = N − k_E − dim rad_Ω = 6 − 1 − 0 = 5; K = N + 2c − s_ext = 8 − 3 = 5; master K = N − dim W + c = 6 − 2 + 1 = 5; Wilde–Brun form k_WB + c = 4 + 1 = 5; dual-input form 2·5 − 6 + 1 = 5. **All five agree.**

## 4. Quantum distance (Task 3, item 6)

* Ω-dual D = {y : Ω(g,y) = 0}, dim D = 5 (enumerated: 9⁵ = 59,049 vectors).
* **d_Q = min wt(D ∖ E) = min wt(D ∖ rad_Ω) = 2** (both formulas computed with exact span-membership exclusion; the set identity makes them equal). Realized, e.g., by (2,0,0,0,0,1). No weight-1 vector lies in D (Ω(e_i, g) = g_i = 1 ≠ 0 for all i) — so d_Q ≥ 2 is proved, and the enumeration pins d_Q = 2.
* The code is **pure/nondegenerate** in the literature's sense: d_Q = 2 = min weight of a nonzero vector of D (δ = wt(C^{⊥}) branch of QIP 24:198 Prop. 2).

## 5. Notation and validity (Task 3, final questions)

* **Is ((6,5,2;1))₉ valid?** **Yes.** The code exists by the derived construction; every parameter was recomputed from first principles and cross-checked five ways; the definition (encoder isometry, K + c ≤ N) is satisfied with equality.
* **Does the notation refer to classical or quantum k?** **Quantum.** In the standard EAQECC notation [[N, K, d_Q; c]]_q the second entry is the quantum logical dimension; here K = 5. The classical dimension is k_E = 1 and never appears in the parameter list. Phase 2B's usage was consistent; the notation "((6,5,2;1))₉" should be written [[6,5,2;1]]_9.
* **Is the Singleton saturation correct?** **Yes, in the established regime.** K + 2(d_Q − 1) = 5 + 2 = 7 = N + c = 6 + 1: the BDH bound is **saturated** (this is an MDS-EAQECC in the terminology of arXiv:1807.03166). Provenance and regime of the bound: `CT3_SINGLETON_CHECK.md` §3 — d_Q = 2 ≤ (N+2)/2 = 4 puts the code in the regime where the bound is established (arXiv:2105.00513 Prop. 3; arXiv:2105.02166 Thm A.5 form), and the code is nondegenerate/pure (Lai–Ashikhmin, IEEE TIT 64, 622 (2018) covers nondegenerate EAQECCs); Grassl–Huber–Winter, IEEE TIT 68, 3942 (2022) arXiv:2010.07902 give the correct generalized bound with regime-dependent forms, our regime being the classical-form one. The historical binary-provenance warning of arXiv:2007.01113 (intro) is noted and is superseded for this regime by the 2018/2022 results.

## 6. New facts established by this re-audit (not claimed in Phase 2B)

1. **Candidate A is maximally entangled:** K + c = 6 = N, i.e. it saturates the hard encoder bound K ≤ N − c (like the literature's [[3,1,3;2]], where c = n − k).
2. **Candidate A is strictly entanglement-assisted:** K = 5 > 4 = N − 2(d_Q−1) would violate the unassisted quantum Singleton bound (computed in R1: `K+2(d-1) <= N: 5+2=7 <= 6 : False`), so no unassisted [[6,5,2]]_9 stabilizer code exists. The ebit is genuinely needed.
3. The stabilizer dimension is s_ext = 3 (in log_q terms), fixing the code space at q⁵ inside the joint 8-qudit system.
4. The classical distances in the two metrics are 2 (𝔞) and 6 (Gray); the quantum distance is 2; no conversion between them is performed anywhere.

## 7. Verdict

**Candidate A is VALID and its parameters are confirmed: [[6, 5, 2; 1]]_9 (standard notation), with K = 5 the quantum logical dimension, d_Q = 2 the quantum distance, c = 1 the ebit consumption.** Every Phase 2B number survives. Two Phase 2B *justifications* (the Prop. 2 strictness example and the W2 interpretation) were wrong and are superseded per `CT3_QUANTUM_DIMENSION_DERIVATION.md` §4 (S1, S2); they did not affect this candidate. The candidate is an **application** of the standard Euclidean EA construction to the mixed-alphabet input, as labeled in Phase 2B; nothing in this re-audit changes that label (novelty gate unaffected).

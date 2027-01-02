# CT3_CANDIDATE_CONSTRUCTIONS

**Two candidate quantum constructions from mixed-alphabet λ-QT codes (Task 4).** Date 2026-12-22. Feasibility audit: `CT3_EAQECC_FEASIBILITY.md`; proofs: `CT3_FULL_PROOFS.md`; verification: `CT3_INDEPENDENT_VERIFICATION.py`. Per the brief, at most two candidates are given; both are **explicitly labeled as applications** of the standard EA/stabilizer conversion (see "Contribution" fields), not as new construction theorems. All parameters are over qudits of dimension q = 9 (F = 𝔽₉) or q = 4 where noted; κ = 0 throughout (scope per feasibility §0).

Shared setup: N = 3n qudits of dimension q; Φ(C) ⊆ F^N the Gray image of a λ-QT code C (S = F[x]/⟨x^n−λ⟩-submodule of M ≅ S³); Ω = φ₁+φ₂+φ₃ the nondegenerate scalar form (feasibility Prop. 1); Γ_Ω = (Ω(b_a,b_b)); c = rank_F(Γ_Ω); K = N − 2k + c (EA-1). Quantum distance is defined only through Ω-duals/logical operators (EA-2), never through the Gray map.

---

## Candidate A — EA-CSS from the Ω-commutator of an arbitrary λ-QT code

**Classical data.** F = 𝔽₉, n = 2, κ = 0, λ = 1 (construction is regime-free in λ; all classical theorems used — T0b, T3b — hold for every λ). C = g·S with g = (1,1 | 1,1 | 1,1) ∈ M, k = dim_F C = 1 (1-generator code; W1-style S-closure verified). d(C) = 2 (classical; NOT used as quantum distance).

**Alphabet/scalar structure.** Ambient F^N = 𝔽₉⁶; code is F-linear (S-submodule); scalar form Ω = φ₁+φ₂+φ₃; σ = id. The A-hull is computed with the three-form Gram (T3b) but the quantum parameters use the Ω-Gram (feasibility §5) — the two differ in general (W2).

**Generator matrix.** Basis row Φ(g) = (1,1,1,1,1,1) ∈ 𝔽₉⁶ (u-block 1,1; d⁰-block 1,1; d¹-block 1,1).

**Hull / intersection computation.** A-hull: Γ = (φ_i) stack on Φ(g): φ₁ = ⟨g¹,g¹⟩ = 2, φ₂ = 2, φ₃ = 2+2 = 4 ⇒ rank(Γ) = 1 ⇒ h_A = 0. Ω-radical: Γ_Ω = (Ω(g,g)) = (2+2+4) = (8) = (−1) ⇒ rank 1 ⇒ rad_Ω = 0 as well (coincide here; W2 shows they need not). **[CORRECTED in Phase 2D, 2026-12-22 — correction S6 in `CT3_QUANTUM_DIMENSION_DERIVATION.md` §4: the arithmetic below is wrong in F9 (characteristic 3). True values: φ₃(g,g) = 2+2 = 1 and Ω(g,g) = 2+2+1 = 2 = −1 ≠ 0 in F9; '2+2+4 = 8' is ℤ/9-arithmetic. Every rank/parameter conclusion below is unaffected (rank [[2]] = rank [[8]] = 1); verified by independent code in `PHASE_2D_TARGETED_CHECK.py`.]**

**Entanglement.** c = rank_F(Γ_Ω) = 1 ebit. (Rank of the correct dual intersection reading: c = k − dim rad_Ω = 1 − 0 = 1.)

**Quantum parameters.** N = 6, k = 1, c = 1 ⇒ **K = N − 2k + c = 5**. EA parameters **((6, 5, 2; 1))₉**.

**Distance.** d_Q = 2 exactly.
*Lower bound (certified):* a weight-1 logical would be (a,b) with a or b a multiple of some coordinate vector e_i; but Ω(e_i, g) = g_i = 1 ≠ 0 for every i, so e_i ∉ Ω-dual of Φ(C); enumeration of all 9⁵ = 59,049 Ω-dual vectors confirms min wt of any nonzero dual vector = 2 and min wt of dual ∖ Φ(C) = 2 (e.g. (2,0,0,0,0,1)); every logical has symplectic weight ≥ 2.
*Upper bound (certified):* EA-quantum-Singleton K + 2(d−1) ≤ N + c gives 5 + 2(d−1) ≤ 7 ⇒ d ≤ 2. Hence d_Q = 2. (Both bounds are stated with their proofs; no Gray-map inference is used anywhere.)

**Sanity check.** K + 2(d−1) = 5 + 2 = 7 = N + c ✓ (saturates the EA-quantum-Singleton bound — the parameters are EA-MDS-tight).

**Nearest existing construction.** Standard hull/commutator-to-EAQECC conversions of classical codes over finite fields/alphabet products: mixed-alphabet hull-to-EAQECC work (Li–Hou–Gao–Ma–Mi, paywalled, PARTIAL), QT/Galois quantum constructions (Taki Eldin–Solé, PARTIAL), additive cyclic/constacyclic quantum codes (Gao–Wu–Fu 2023; Abdukhalikov–Verma, PARTIAL), non-separable double-cyclic hull/quantum results (Shukla et al. arXiv:2611.13481, audited in full). Exact comparison: `CT3_PRIOR_WORK_COMPARISON.md`.

**Contribution (honest label).** **Application** of the standard EA-stabilizer conversion to the mixed-alphabet setting, with the conversion's hypotheses proved for this setting (EA-1/EA-2). Not a new construction theorem. The new content of Phase 2B is the feasibility framework: the Ω/orthogonal-sum scalarization with its nondegeneracy proof, the A-hull vs Ω-radical separation (W2), the entanglement-from-Ω-Gram derivation, and the distance trap certification (Candidate B).

---

## Candidate B — Pure-v self-orthogonal codes → CSS codes, with the certified distance negative result

**Classical data.** F = 𝔽₉, n = 2, κ = 0, λ = 3 (split-S; Regime B — the classical dichotomy T2b fails here, which is exactly why this family exists as a non-trivial-hull testbed). C = v·e₁S, e₁ = 2+4x, k = 1; also the sister codes v·e₂S (k = 1) and V = v·S² (k = 2) (W6). All three are pure-v, hence Ω-self-orthogonal (Γ_Ω = 0), hence CSS-type with c = 0.

**Generator matrix / module generators.** C = v·e₁S: F-basis rows of Φ(C): (0,0,0,0,2,4) (and its T_λ-image, which is F-dependent; k = 1 after S-closure). Module generator: (0|ve₁).

**Hull / intersection computation.** A-hull (T3b): the three-form Gram on Φ(C) has rank 0 (pure-v: φ₁ = φ₂ = 0, φ₃ = ⟨0,·⟩+⟨·,0⟩ = 0) ⇒ h_A = C, dim 1. Ω-radical = C likewise. (This is the coincidence case; the Ω-hull IS the correct dual intersection here.)

**Entanglement.** c = rank Γ_Ω = 0 ebits. K = N − 2k = 4.

**Quantum parameters.** **((6, 4, 0; d_Q = 1))₉** for v·e₁S and v·e₂S; **((6, 2, 0; 1))₉** for V. Sister family in char 2: over 𝔽₄ (n = 2, λ = 1, non-semisimple) the same construction applies with the CT2-C4 phenomena (self-orthogonal codes beyond the pure-v ideal class exist in char 2).

**Distance — the certified negative result.** d_Q = 1 for every code in this family: every weight-1 vector in the **u-block** lies in the Ω-dual of any pure-v code (Ω(e_i, (0|vβ)) = 0 for all β), while e_i ∉ Φ(C). So the CSS distance d_Q = min wt(Ω-dual ∖ Φ(C)) = 1 even though d(C) = 2 for v·e₁S. **This family is distance-trivial as a quantum code; using the classical distance or any Gray-map-transferred distance would produce a false ((6, 4, 0; 2))₉ claim.** Verified exhaustively in W6 (three codes, 9⁴-dual enumeration).

**Nearest existing construction.** CSS constructions from self-orthogonal additive/constacyclic codes (standard); the pure-v phenomenon has no obvious analogue in the audited literature because the u-block invisibility is specific to the v² = 0 coupling alphabet (the ⟨x³,y³⟩ term is absent, so pure-v codes are automatically self-orthogonal and their Ω-dual contains the whole u-block).

**Contribution (honest label).** **Application + certified negative result.** The construction itself is routine (standard CSS); the contribution is the proof that the natural "use the self-orthogonal pure-v codes" idea yields d_Q = 1 universally, plus the exact parameters. It is included as the second (and last) candidate precisely so that the naive route is documented and closed off.

---

## Summary table

| | Candidate A | Candidate B |
|---|---|---|
| Classical code | C = g·S, g = (1,1\|1,1\|1,1), k = 1, d(C) = 2 | v·e₁S / v·e₂S / V, k = 1,1,2 |
| Regime | any (example: λ = 1) | split-S (λ = 3), char-2 sister |
| c (ebits) | 1 = rank Γ_Ω | 0 |
| K | 5 = N − 2k + c | 4, 4, 2 = N − 2k |
| d_Q | **2** (exact: lower bound + Singleton) | **1** (exact: u-block trap) |
| Parameters | ((6, 5, 2; 1))₉ | ((6, 4, 0; 1))₉ ×2, ((6, 2, 0; 1))₉ |
| Label | application (EA conversion) | application + negative result |

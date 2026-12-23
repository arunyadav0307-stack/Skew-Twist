# CT3_PARAMETER_CONVENTION_LOCK

**Phase 2C, Task 1 — explicit lock of every EAQECC parameter, defined before any formula is used.** Date 2026-12-22. Branch arena/acd50401-skew-twist. This file is binding for all quantum content of the project; it supersedes the informal usage in `CT3_CANDIDATE_CONSTRUCTIONS.md` (preserved) wherever they differ, and the differences are listed in §4.

---

## 1. Classical side (input data of the construction)

| Symbol | Definition (binding) |
|---|---|
| F = 𝔽_q | scalar field of the classical theory; in the worked candidates q = 9 (q = p^m prime power, as required by the generalized Pauli group over qudits of dimension q) |
| 𝔞 = F × F[v]/⟨v²⟩ | mixed alphabet, v² = 0 (dual numbers), per `PHASE_1A_DEFINITIONS_LOCK.md` |
| n | block length of the classical λ-QT code over the alphabet 𝔞 (candidates: n = 2) |
| N | **classical input code length in the quantum construction**: E := ΦC ⊆ F_q^N with **N = 3n** (candidates: N = 6). The EAQECC's physical qudit count equals this N. |
| S = F[x]/⟨x^n−λ⟩ | constacyclic ring; C ⊆ M ≅ S³ an S-submodule (λ-QT code); κ, σ = σ_κ as in the definitions lock; the quantum layer uses **κ = 0, σ = id** (Euclidean; recorded scope since Phase 2B) |
| k | **classical dimension**: k = dim_F C (over the alphabet) and **k_E = dim_F E = dim_F ΦC** (over F_q; candidates: k = k_E = 1). The construction formulas use k_E; whenever this project writes "k" in a quantum formula it means k_E. |
| Φ : M → F_q^N | Gray/profile map (F-linear bijection onto F_q^N) |
| d (classical) | **two distinct classical distances exist and must never be conflated**: d_𝔞(C) = min Hamming weight over the alphabet 𝔞 (length n; candidates: 2) and d_Gray(E) = min Hamming weight of the Gray image E ⊆ F_q^N (length N; candidates: 6 for A, 2 for B). Neither is the quantum distance. |
| β = Ω | **the nondegenerate F_q-bilinear form used in the construction**: Ω(x,y) = φ₁+φ₂+φ₃ = ⟨x¹,y¹⟩+⟨x²,y²⟩+⟨x²,y³⟩+⟨x³,y²⟩ (σ = id); nondegenerate (CT3_EAQECC_FEASIBILITY Prop. 1). All duals below are w.r.t. Ω unless stated. |
| Γ_Ω | **the Ω-Gram matrix** of E: (Γ_Ω)_{ab} = Ω(b_a, b_b) for an F_q-basis {b_a} of E (k_E × k_E) |
| h_A, rad_Ω | h_A = A-hull (three-form radical; dim = k − rank of the stacked three-form Gram); **rad_Ω = E ∩ E^{⊥Ω}** (the Ω-radical, i.e. the correct dual intersection for the construction). h_A ⊆ rad_Ω, possibly strictly (corrected example in §4). |

## 2. Quantum side (output of the construction)

| Symbol | Definition (binding) |
|---|---|
| qudits | quantum systems of dimension **q** (candidates: q = 9), with generalized Pauli operators X^a, Z^b (additive characters of F_q) |
| N | number of **physical qudits** in the EAQECC = the classical input length N above |
| K | **final quantum logical dimension**: the number of qudits encoded. In standard EAQECC notation [[N, K, d_Q; c]]_q the second entry is this quantum K — **not** the classical dimension k_E. Phase 2B's "(6,5,2;1)" lists K = 5 here. |
| d_Q | **final quantum distance**: the minimum weight of a nontrivial logical operator. Convention (binding): d_Q = min{wt(y) : y ∈ E^{⊥Ω} ∖ (E ∩ E^{⊥Ω})} = min{wt(y) : y ∈ E^{⊥Ω} ∖ E} (the two forms are identical; proof in `CT3_QUANTUM_DIMENSION_DERIVATION.md` §3). No classical distance enters. |
| c | **entanglement consumption**: the number of pre-shared maximally entangled q-ary pairs (ebits) consumed. Convention (binding, matching the literature's "ebits" count): **c = rank_F(Γ_Ω) = k_E − dim rad_Ω = (1/2)·rank(ω|_W)** where W = E ⊕ E is the operator subspace. (Literature that counts the commutator rank itself writes our c as r/2; our formulas below are locked to the ebit count.) |
| s_ext | stabilizer dimension of the extended system: s_ext = 2c (ebit stabilizers) + 2·dim rad_Ω (commuting part) + c (repaired hyperbolic pairs), so |S_ext| = q^{s_ext} on N + 2c qudits |
| [[N, K, d_Q; c]]_q | **standard EAQECC notation** (double brackets; Wilde–Brun 2008; Brun–Devetak–Hsieh 2006; Galindo–Hernando line). The project's earlier "((6,5,2;1))₉" is to be read as [[6,5,2;1]]_9. |

## 3. Bounds and definitions used (with their exact forms)

1. **EAQECC definition (encoder form).** An EAQECC [[N, K, d_Q; c]]_q consists of an encoding isometry E : (C^q)^{⊗K} ⊗ (C^q)^{⊗c} → (C^q)^{⊗N} (input = K logical qudits plus the sender's c ebit halves) and a decoding operation D : (C^q)^{⊗N} ⊗ (C^q)^{⊗c} → (C^q)^{⊗K} correcting all errors of weight < d_Q/2 (sources: Wilde–Brun PRA 77, 064302 (2008) arXiv:0804.1404 line; explicit form in arXiv:2608.17118 and arXiv:1807.03166). **Hard dimension consequence (binding): K + c ≤ N**, i.e. K ≤ N − c.
2. **BDH entanglement-assisted quantum Singleton bound (binding form):** K + 2(d_Q − 1) ≤ N + c. Equivalently 2(d−1) ≤ n − k + c in the n/k notation of the sources (arXiv:2105.00513, Prop. 3; arXiv:1807.03166 citing Brun–Devetak–Hsieh). Regime caveats are recorded in `CT3_SINGLETON_CHECK.md` §3 and are part of this lock.
3. **Unassisted quantum Singleton bound** (c = 0, ordinary stabilizer codes): K + 2(d_Q − 1) ≤ N.
4. **Symplectic setting.** V = F_q^N ⊕ F_q^N with ω((x,z),(x',z')) = β(x,z′) − β(x′,z), β = Ω. Operator subspace W = E ⊕ E (X-part and Z-part). Master identities: W^{⊥ω} = E^{⊥Ω} ⊕ E^{⊥Ω}; Rad_ω(W) = (E ∩ E^{⊥Ω}) ⊕ (E ∩ E^{⊥Ω}); dim W = 2k_E; rank(ω|_W) = 2c.

## 4. Differences from Phase 2B usage (recorded, so nothing is silently changed)

1. Notation: Phase 2B wrote "((6,5,2;1))₉"; the standard form is [[6,5,2;1]]_9; the "5" is the **quantum** logical dimension K (Phase 2B's usage was already quantum; this lock makes it explicit). The classical dimension is k_E = 1, and Phase 2B's phrase "classical k = 1" was correct; the phrase "d(C) = 2" for Candidate A was the **𝔞-metric** distance; the Gray distance is 6 (both now defined above; the ambiguity in Phase 2B's text is noted, not silently repaired).
2. The strictness example in `CT3_EAQECC_FEASIBILITY.md` Prop. 2 (𝔽₄, C = span{(1|v)}, "Ω(g,g) = 1+0+1 = 2 = 0") is arithmetically wrong: Ω(g,g) = 1 ≠ 0 (φ₃ = 0). The inclusion h_A ⊆ rad_Ω can be strict, but the correct example is 𝔽₉, n = 1, C = span{(0|1+v)}: pair3(g,g) = (0,1,2), Ω(g,g) = 0, h_A = 0 ⊊ rad_Ω = E (72 such codes). Corrected and verified in `CT3_QUANTUM_DIMENSION_DERIVATION.md` §4 (supersession S1).
3. Phase 2B did not state the encoder bound K + c ≤ N; it is now locked (§3.1) and both candidates satisfy it (Candidate A saturates it).

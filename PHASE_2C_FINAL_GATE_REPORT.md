# PHASE_2C_FINAL_GATE_REPORT

**Phase:** 2C — EAQECC parameter formula reconciliation and final mathematical audit.
**Date:** 2026-12-22. **Branch:** arena/acd50401-skew-twist.
**GATE VERDICT: PASS** *(PASS certifies Candidate A's parameters as audited; it authorizes the next phase under the standing constraints of §4. No manuscript drafting.)*

---

## 1. Verdict summary

The exact EAQECC parameter formula has been independently resolved from first principles and reconciled with the primary literature; both candidates were re-audited from scratch with a fresh program; the one genuine defect found in Phase 2B's **written justification** (two wrong examples) is corrected and superseded in the Phase 2C deliverables, without affecting any parameter value. **Candidate A's parameters are confirmed valid: [[6, 5, 2; 1]]_9** (standard EAQECC notation: N = 6 physical qudits of dimension 9, K = 5 = the **quantum** logical dimension, d_Q = 2 = the quantum distance, c = 1 = ebits).

## 2. Task-by-task compliance

| Brief item | Result | Where |
|---|---|---|
| Task 1 — Convention lock (N, k, d, Γ, c, K, d_Q; define every parameter before formulas) | Complete lock of all symbols incl. the two distinct classical distances and the dual-intersection h vs h_A | `CT3_PARAMETER_CONVENTION_LOCK.md` |
| Task 2 — Derive K from first principles; compare K = N−2k+c, K = 2k−N+c, dual-code alternatives; full subspace dimensions; not chosen to match Candidate A | Derived: W = E⊕E, dim W = 2k_E; W^{⊥ω} = D⊕D; Rad_ω(W) = h⊕h; rank(ω|_W) = 2c; c = rank Γ_Ω = k_E − dim h; s_ext = 2c+2·dim h+c; **K = N − 2k_E + c = N − k_E − dim h**; master formula **K = N − dim W + c** = Wilde–Brun Thm 1 (arXiv:0804.1404). All four literature formulas (N−2k+c; 2k−N+c; k₁+k₂−N+c; k_WB+c; k+c) are instances under their own input conventions and **all give K = 5, c = 1 for Candidate A**; misapplication under the wrong convention gives −3 (demonstrated). Derived before, and independently of, Candidate A's value | `CT3_QUANTUM_DIMENSION_DERIVATION.md` |
| Task 3 — Candidate A verification (classical length/dim; exact Γ rank; c; stabilizer dim; K; d_Q; Singleton under correct convention; validity; notation quantum-vs-classical; saturation) | N = 6, k_E = 1 (classical; n = 2 over 𝔞, d_𝔞 = 2, d_Gray = 6), rank Γ_Ω = 1, c = 1, s_ext = 3, K = 5 (five independent computations agree), d_Q = 2 (exact: no weight-1 dual vectors; 59,049-vector enumeration), BDH bound 5+2 = 7 ≤ 7 **saturated** in the established regime; notation is quantum K; verdict VALID | `CT3_CANDIDATE_A_REAUDIT.md` |
| Task 4 — Candidate B verification (full derivation; zero distance / d_Q = 1 interpretation; no silent conversion) | C = v·e₁S: k_E = 1, d_Gray = 2, rank Γ_Ω = 0, rad_Ω = E (self-orthogonal), c = 0, s_ext = 2, K = 4, d_Q = 1 (u-block trap re-verified). d_Q = 1 correctly read as "corrects 0 errors", a valid distance-trivial code — **not** zero distance; full derivation chain shown, no silent conversion | `CT3_CANDIDATE_B_REAUDIT.md` |
| Task 5 — Independent literature check | Wilde–Brun PRA 77, 064302 (2008) Thm 1/Cor 1 (fetched); Galindo–Hernando–Ruano arXiv:2007.01113 Thm 3 (fetched); arXiv:2105.00513 Lemma 1/Prop 3 (fetched); arXiv:2105.02166 Prop 2 + maximal-entanglement note (fetched); arXiv:2608.17118 precise d formula (search-verified); arXiv:1807.03166 two-code formula + Singleton + encoder definition (search-verified); QIP 24:198 (2025) Prop 2 (search-verified); QIP 18 (2019) arbitrary-finite-field extension (search-verified); Lai–Ashikhmin arXiv:1602.00413 / TIT 64 (2018) and Grassl–Huber–Winter arXiv:2010.07902 / TIT 68 (2022) (fetched) for Singleton provenance. **The 4 paywalled papers and MathSciNet limitation are preserved unchanged** (they were not needed for the formula reconciliation, which used open sources; their PARTIAL status is untouched) | `CT3_QUANTUM_DIMENSION_DERIVATION.md` §5; `CT3_SINGLETON_CHECK.md` §3 |
| Deliverables (6 files) | All present; plus fresh program `CT3_PHASE2C_REAUDIT.py` + output (5/5 groups PASS, 880 random codes, 0 failures) | workspace |

## 3. Corrections found and resolved (the point of this gate)

1. **S1 — wrong example in `CT3_EAQECC_FEASIBILITY.md` Prop. 2 / `CT3_FULL_PROOFS.md` EA-4 (Phase 2B, preserved):** "𝔽₄, span{(1|v)}: Ω(g,g) = 1+0+1 = 2 = 0" is false — pair3(g,g) = (1,0,0), Ω(g,g) = 1 ≠ 0; the sum used the naive plain dot product, not Ω. The strictness claim (h_A ⊊ rad_Ω possible) is **true**, with corrected example 𝔽₉, n = 1, span{(0|1+v)}: pair3 = (0,1,2), Ω = 0, h_A = 0 ⊊ rad_Ω = E (72 such codes).
2. **S2 — misinterpretation of Phase 2B's W2:** W2 demonstrates the naive-Euclidean-duality failure (valid, stands), **not** the A-hull vs rad_Ω entanglement trap (both hulls coincide for its code); the corrected example above demonstrates the trap (c_true = 0 vs c_wrong(h_A) = 1).
3. **S3 — EA-2 (Phase 2B) confirmed correct in statement**, now fully derived for the general case (Phase 2B derived only the CSS case); the two distance formulas are the same set by the identity D ∖ (E∩D) = D ∖ E, verified on 880 codes.
4. **S4 — new:** hard encoder bound K + c ≤ N (derived, locked; Candidate A saturates it: K + c = 6 = N, "maximal entanglement").
5. **S5 — Singleton provenance and regime** established from primary sources (`CT3_SINGLETON_CHECK.md` §3); Phase 2B's saturation claim is correct in the regime d_Q ≤ (N+2)/2 (here 2 ≤ 4), and the code's violation of the unassisted bound (K = 5 > 4) proves the entanglement is necessary.

All Phase 2B **parameter values** survive the audit unchanged; the corrections concern examples and justifications and are binding supersessions recorded in the Phase 2C files (previous files preserved byte-for-byte as instructed).

## 4. Reliance table and standing constraints

**Certified by this gate (may be relied on):** the convention lock; the master formula K = N − dim W + c and all convention-specific forms; Candidate A as a valid EAQECC with parameters [[6,5,2;1]]_9 (K = quantum logical dimension), MDS with respect to the BDH bound in the regime d_Q ≤ (N+2)/2, maximally entangled (K + c = N), strictly entanglement-assisted; Candidate B as a valid [[6,4,1]]_9 with d_Q = 1 correctly interpreted.

**Standing constraints (unchanged from earlier gates):** (i) literature asterisk — the 4 paywalled papers (Li–Hou–Gao–Ma–Mi; Gao–Wu–Fu 2023; Khan–Hossain–Islam; Prakash–Patel–Islam) remain PARTIAL and MathSciNet remains inaccessible; no novelty label may be upgraded without full text, and both candidates remain labeled **applications** of the standard Euclidean EA conversion (Phase 2B labels unchanged); (ii) κ = 0 scope for all quantum content (Hermitian/κ ≠ 0 unclaimed); (iii) R-T0c (general multi-generator Regime-A dichotomy) remains a labeled conjecture, untouched by this phase and unused by any quantum result; (iv) the ebit-repair lemma is imported from the literature with its hypotheses verified in our setting (no wholesale importation of a field-linear EAQECC theorem); (v) no manuscript drafting.

## 5. Verification record

`CT3_PHASE2C_REAUDIT.py` (fresh, stdlib-only, seed 20261222): **5/5 groups PASS** — R1 Candidate A full derivation (five-way K agreement, exact d_Q under both formula forms, Singleton/encoder bounds, classical distances in both metrics, T_λ-invariance of the code); R2 Candidate B full derivation; R3 adversarial code with 0 ≠ rad_Ω ⊊ E (c = 1, k_E = 2, K = 3, d_Q = 2); R4 adversarial A-hull vs rad_Ω entanglement trap on the corrected example (wrong route gives c = 1, K = 2 vs true c = 0, K = 1) plus the explicit arithmetic correction of the Phase 2B example; R5 880 random codes across four configurations: K = N − 2k_E + c = N − k_E − dim rad_Ω = N + 2c − s_ext, encoder bound, and the set identity D ∖ (E∩D) = D ∖ E — 0 failures; R6 classical-vs-quantum distance sanity. Output: `CT3_PHASE2C_REAUDIT_OUTPUT.txt`.

## 6. Final verdict

**PASS.** The EAQECC parameter formula is resolved and reconciled (first principles + primary literature + independent recomputation); Candidate A is certified valid with parameters [[6,5,2;1]]_9, quantum k = 5, d_Q = 2, c = 1, Singleton saturation correct in the established regime; Candidate B is certified valid as [[6,4,1]]_9 with d_Q = 1 correctly interpreted; the defects found in Phase 2B's written justification are corrected and superseded. The next phase may proceed under the standing constraints of §4.

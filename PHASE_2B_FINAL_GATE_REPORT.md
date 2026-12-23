# PHASE_2B_FINAL_GATE_REPORT

**Phase:** 2B — CT1 formal amendment + EAQECC feasibility + candidate quantum constructions.
**Date:** 2026-12-22. **Branch:** arena/acd50401-skew-twist.
**GATE VERDICT: PASS** *(PASS authorizes only the next phase — research consolidation. Not manuscript submission.)*

---

## 1. Acceptance criteria vs delivered evidence

| Brief item | Delivered | Evidence |
|---|---|---|
| Task 1: amend CT1 (3 regimes; T2b/T2c/T0c with exact irreducibility hypothesis; recheck dual closure, invariance, dichotomy, Gram/rank; regime-independent Gram criterion in split-S and non-semisimple) | `CT1_AMENDED_THEOREMS.md`, `CT1_AMENDMENT_PROOF.md`, `CT1_REPAIR_REGISTER.md` | Regimes A/B/C defined; irreducibility hypothesis added; NEW counterexamples CE-T0c(a,b) show even one-sided invariance fails in Regime B; T3b proved regime-independent (§1.2) and verified in split-S + non-semisimple (W3/W4, 240 codes) |
| Task 2: reconstruct CT2 criteria exactly, with scalar/module hypotheses, pure-v examples, characteristic-dependent phenomena, no universal nonexistence claims | `CT1_AMENDED_THEOREMS.md` §3 | CT2-T1/T2/T3/C1/D1 carried with full hypotheses; CT2-C4 char-2 exception; self-dual nonexistence restricted to field-S dichotomy + rank-1 |
| Task 3: EAQECC feasibility (correct field/alphabet; duality audit; correct pairing; linearity; entanglement from correct Gram/intersection; distance not from non-duality-preserving Gray map; no imported theorems without proving hypotheses) | `CT3_EAQECC_FEASIBILITY.md`, `CT3_FULL_PROOFS.md` (EA-0–EA-6) | Ω orthogonal-sum scalarization with nondegeneracy proof (Prop. 1); A-hull ⊆ rad_Ω with strictness (Prop. 2, adversarial W2); c = rank Γ_Ω, K = N−2k+c derived (EA-1); distance defined via Ω-dual (EA-2); all hypotheses of the EA statement proved in-house (checklist §6); κ = 0 scope explicitly recorded |
| Task 4: ≤ 2 explicit candidates with exact classical params, scalar structure, generators, hull computation, entanglement, quantum params, distance proof/certified bound, nearest construction, exact contribution; standard conversions labeled applications | `CT3_CANDIDATE_CONSTRUCTIONS.md` | **Exactly two.** A: ((6, 5, 2; 1))₉ (d_Q = 2 exact: weight-1 exclusion + EA-Singleton). B: pure-v CSS ((6, 4, 0; 1))₉ family + universal d_Q = 1 trap. Both labeled **application** (B + certified negative result). No new-construction claim. |
| Task 5: fresh verification program (invariance; pairing/duality; hull dim; Gray map; commutation; entanglement; parameter consistency; distance small examples; ≥1 hand example; ≥1 adversarial Gray-map failure) | `CT3_INDEPENDENT_VERIFICATION.py` + `CT3_INDEPENDENT_VERIFICATION_OUTPUT.txt` | **8/8 test groups PASS** (seed 20261222): W1 hand example ((6,4,0;1))₉ with distance trap exposed; W2 adversarial (true dual 1 vs naive 2, true hull 0 vs naive 1 over 𝔽₄); W3/W4/W5 240 random codes across 5 configurations (split-S, irreducible x²−4-type, self-dual-const, non-semisimple 𝔽₄ ×2) with hull cross-checked vs member enumeration; W6 pure-v CSS + trap confirmation |
| Task 6: literature/novelty gate (4 comparison bodies; classification; paywalled/MathSciNet stay unresolved) | `CT3_PRIOR_WORK_COMPARISON.md` | All four bodies compared; every result classified (application / internal new content with asterisk / conjecture); no novelty upgrade; PARTIAL items stay PARTIAL |
| Deliverables | 8 markdown files + suite + output | `CT1_AMENDED_THEOREMS.md`, `CT1_AMENDMENT_PROOF.md`, `CT1_REPAIR_REGISTER.md`, `CT3_EAQECC_FEASIBILITY.md`, `CT3_CANDIDATE_CONSTRUCTIONS.md`, `CT3_FULL_PROOFS.md`, `CT3_PRIOR_WORK_COMPARISON.md`, this report; `CT3_INDEPENDENT_VERIFICATION.py` (+ output txt). All prior files preserved untouched. |

## 2. What is PROVED (the reliance table for the next phase)

**Proved (complete proofs):** T0b (hull = radical, total isotropy, all regimes); T1 (dual closure, adjoint identity); T3b/T3c/T3d (Gram criterion and coupling — regime-independent, valid in split-S and non-semisimple); T2a (bi-invariant classification, conditional as stated); the Regime-A dichotomy for **n = 1** and for **1-generator codes**; CT2-T1/T2/T3/C1 criteria (all regimes); EA-0–EA-5 (Ω nondegeneracy; radical inclusion + strictness; c = rank Γ_Ω, K = N−2k+c; CSS distance formula; Candidate A d_Q = 2; Candidate B d_Q = 1; F-linearity); CE-T0c(a,b) and C₁/C₂ counterexamples (Regime-B falsity of T2b/T2c/T0c).

**Conjecture (clearly labeled, R-T0c):** T0c/T2b/T2c for general multi-generator codes in Regime A (x^n − λ irreducible, n > 1). Verified on 29,287 codes with 0 violations; single open sub-step = S-linearity of the multi-generator radical system. **No quantum/CT3 result relies on it.**

**Not claimed:** κ ≠ 0 (Hermitian/σ-sesquilinear) quantum constructions; exact d_Q for general EA cases beyond certified bounds; any self-dual existence/nonexistence beyond the restricted proved cases; any novelty beyond full-text-checked content.

## 3. Standing constraints carried into the next phase (not defects of this phase)

1. **Literature asterisk stands:** 4 paywalled papers PARTIALLY audited (Li–Hou–Gao–Ma–Mi; Gao–Wu–Fu 2023; Khan–Hossain–Islam; Prakash–Patel–Islam) + Takieldin–Solé/QIP/Abdukhalikov–Verma fragments; MathSciNet inaccessible. No upgrade without full text.
2. **R-T0c label must persist** unless the conjecture is proved; consolidation must not cite T2b as fully proven for multi-generator Regime-A codes.
3. **κ = 0 scope** for all quantum content; any κ ≠ 0 extension needs its own proofs and audit.
4. **Convention pin:** ebits = rank Γ_Ω (literature also uses commutator rank); Singleton form K + 2(d−1) ≤ N + c matches this pin.
5. **No manuscript drafting** is authorized; PASS authorizes research consolidation only.

## 4. Notes on the verification record

* Suite: `CT3_INDEPENDENT_VERIFICATION.py`, pure Python (no Sage/Magma/galois), seed 20261222, 8/8 groups, output in `CT3_INDEPENDENT_VERIFICATION_OUTPUT.txt`.
* The suite caught and corrected (during construction) two traps that are now certified findings: (i) entanglement must come from the full Ω-Gram, not its antisymmetrization; (ii) quantum distance ≠ classical distance (W1: d(C) = 2 vs d_Q = 1). The harness's own earlier bug (integer addition on 𝔽₉ encodings) was fixed before the recorded run.

## 5. Verdict

All Phase 2B acceptance criteria are met with complete proofs or explicitly labeled conjectures, exactly two candidates correctly labeled as applications, a fresh passing verification suite including the mandated hand example and adversarial test, and the literature gate held at audited status. **GATE: PASS.** The next authorized phase is research consolidation (with the five standing constraints above binding).

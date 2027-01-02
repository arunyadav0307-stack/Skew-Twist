# PHASE 2A — FINAL GATE REPORT

**Date:** 2026-12-22 · **Branch:** arena/acd50401-skew-twist · **Scope:** CT2 — exact LCD and self-orthogonality criteria for the locked non-separable mixed-alphabet λ-QT family. CT3, EAQECC construction, and manuscript drafting NOT begun.

---

## Verdict: **CONDITIONAL PASS**

**Not PASS** because (i) the literature asterisk stands (4 paywalled PDFs PARTIAL: Li–Hou–Gao–Ma–Mi, Gao–Wu–Fu, Khan–Hossain–Islam, Prakash–Patel–Islam; MathSciNet inaccessible; no new full-text access was obtained in Phase 2A), and (ii) Phase 2A found real defects in CT1's T2 as stated, whose weakest repairs must be applied (recorded below) before any Phase 2B work relies on the dichotomy.

**Not FAIL** because no central CT2 claim is false (all criteria proved and verified 20/20), no fatal gap exists in the main proofs (the one open proof obligation is flagged and non-load-bearing), and the CT2 package does not reduce entirely to known results (the dichotomy specializations, the irreducibility boundary with counterexamples, the char-2 self-orthogonality mechanism, and the coupling analysis are new content subject to the asterisk).

**PASS authorizes Phase 2B only**, subject to the conditions below. It does not authorize CT3, EAQECC constructions, or manuscript writing.

---

## Task-by-task results

| Task | Deliverable | Result |
|---|---|---|
| 1. Recover exact CT1 results | `CT2_EXACT_THEOREM_STATEMENTS.md` Part I | T1 (ν = λ^{−σ^{−1}}, wrap λ^{σ^{−1}}), T2, T3b, coupling Gram, C1 congruence reproduced exactly; boundary annotations [A] recorded where amendment needed |
| 2. Derive CT2 criteria | `CT2_EXACT_THEOREM_STATEMENTS.md` Part II | CT2-T1 LCD ⟺ rank_F(Γ) = k (all regimes/module types); CT2-T2 self-orth ⟺ Γ = 0 (+ structural lemmas); CT2-T3 self-dual ⟺ Γ = 0 ∧ 2k = 3n (+ existence analysis); CT2-C1 one-generator specializations; CT2-D1 field-S corollary |
| 3. Prove the criteria | `CT2_FULL_PROOFS.md` | Both implications proved with hypotheses; coupling role identified; characteristic/n/κ-dependence analysed; the rank–nullity character of T1/T2 stated honestly (not oversold) |
| 4. Test against known results | `CT2_PRIOR_WORK_COMPARISON.md` | Each result classified (known consequence / reformulation / specialization / extension / new observation); Shukla 2611.13481 + AMC 2026 + Gao–Wu–Fu + ℤ₂ℤ₄/ℤ₄ lines + Galois-LCD field results compared; no PARTIAL label upgraded; no nilpotent-coordinate novelty claims |
| 5. Independent computation | `CT2_INDEPENDENT_VERIFICATION.py` + output | Fresh code base; 20/20 groups PASS; hand-verifiable example; char 2 + odd; λ = ν and λ ≠ ν; free/non-free; separable/non-separable; degenerate n (p \| n and p ∤ n); full pair enumeration vs Gram-kernel cross-checks; full censuses 33,856 + 13,287 codes |
| 6. Failure/counterexample analysis | `CT2_COUNTEREXAMPLES_AND_LIMITATIONS.md` | Every CT2 claim attacked; none falsified. CT1-T2b/T2c/T0c **falsified** in the split-S regime (smallest: n = 2, 𝔽₉, λ = 3, C = v·e₁S; census: 80 + 64 violations) — weakest repair = irreducibility hypothesis; char-2 self-orthogonal counterexample CT2-C4; one self-caught pairing-misreading episode documented and superseded |

---

## Key findings

1. **The dichotomy's true boundary is x^n − λ irreducible.** T2b/T2c/T0c hold in the field-S regime (0 violations in 13,287 codes) and fail for reducible x^n − λ (80 + 64 violations in 33,856 codes; hand-verifiable counterexamples). The failing proof step is T0c: an intersection of a λ-invariant and a ν-invariant set is not bi-invariant. **Weakest repair recorded:** add "x^n − λ irreducible" to T2b/T2c/T0c (or weaken T0c to λ-invariance).
2. **The CT2 criteria are regime-independent and clean:** LCD ⟺ rank_F(Γ) = k; self-orthogonal ⟺ Γ = 0; self-dual ⟺ Γ = 0 ∧ 2k = 3n. Verified in 8 regimes including char 2 and non-semisimple S. Honest classification: rank–nullity consequences (not oversold) whose value is the coupling-inclusive correct Γ and the regime extension.
3. **Self-dual κ-Galois codes:** none exist in the field-S dichotomy regime or the rank-1 family (proved); none found anywhere in the stated search scope; general nonexistence NOT claimed.
4. **Char-2 mechanism:** self-orthogonal codes outside V exist when p = 2 (autocorrelation factor 2 = 0) — the structural classification is characteristic-sensitive; the Γ = 0 criterion is not.
5. **Audit self-correction:** a misread pairing (summing product-ring coordinates) produced apparent CT1-T0b defects; brute-force adjudication exonerated T0b/T3b and the erroneous artifacts are retained-but-superseded per the preserve-everything rule.

---

## Conditions attached to this verdict

1. **Literature asterisk maintained** (4 PARTIAL paywalled items + MathSciNet); no novelty label upgraded.
2. **CT1 amendment:** T2b/T2c/T0c must carry the irreducibility hypothesis (repair register `CT2_COUNTEREXAMPLES_AND_LIMITATIONS.md` §6) in any downstream use; the original CT1 files are preserved unchanged.
3. **Open proof obligation:** a non-circular proof of the field-S dichotomy (T0c within field-S) is outstanding; CT2-D1 is offered under that caveat; the main criteria do not depend on it.

---

## Evidence inventory (reproducible)

- `python3 CT2_INDEPENDENT_VERIFICATION.py` → 20/20 (`CT2_INDEPENDENT_VERIFICATION_OUTPUT.txt`).
- `python3 ct2_prerequisite_check.py` → retained, SUPERSEDED (misread pairing; C1/C2 constructions valid — see audit note).
- `python3 ct2_hull_identity_adjudicator.py` → pairing adjudication (`CT2_HULL_IDENTITY_ADJUDICATOR.txt`).
- Hand examples: CT2-C1 (⟨g|g⟩ = 0 on pure v; h = 1-dim), CT2-C2, CT2-C4 — computable by hand in full.

## Files produced in Phase 2A (all earlier files preserved)

`CT2_EXACT_THEOREM_STATEMENTS.md` · `CT2_FULL_PROOFS.md` · `CT2_COUPLING_ANALYSIS.md` · `CT2_PRIOR_WORK_COMPARISON.md` · `CT2_INDEPENDENT_VERIFICATION.py` · `CT2_INDEPENDENT_VERIFICATION_OUTPUT.txt` · `CT2_COUNTEREXAMPLES_AND_LIMITATIONS.md` · `PHASE_2A_FINAL_GATE_REPORT.md` (this file) · `ct2_prerequisite_check.py` · `CT2_PREREQUISITE_CHECK_OUTPUT.txt` · `ct2_hull_identity_adjudicator.py` · `CT2_HULL_IDENTITY_ADJUDICATOR.txt`.

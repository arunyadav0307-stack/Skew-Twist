# PHASE_1A_FINAL_GATE_REPORT

**CT1 proof gate** — *Hull-generator and hull-dimension theorem for non-separable mixed-alphabet λ-QT codes under κ-Galois duality* over 𝔄 = 𝔽_q × (𝔽_q + v𝔽_q), **v² = 0**. Branch `arena/acd50401-skew-twist`. Date 2026-12-22. All Phase 0/0B files preserved untouched.

---

## 1. Task status

| Task | Status | Evidence |
|---|---|---|
| 1. Recover and freeze definitions | **DONE** | `PHASE_1A_DEFINITIONS_LOCK.md` — alphabet change v² = v → **v² = 0 audited explicitly** (frobenius endomorphism checked; pairing coupling/missing term pinned; M ≅ S³ freeness derived, not assumed); well-definedness (W1)–(W5); free/weakly-free/non-free frozen; non-change clause |
| 2. Resolve the central lemma | **DONE** | `HULL_INTERTWINEMENT_LEMMA.md` — Lemma (E) (pairing expansion + hull intertwinement + dimension formula) **proved from the locked definitions**; companion Lemma (S) (shift adjoint, dual closure) proved; **the naive form is false** — Proposition (N) with smallest explicit counterexample (n = 1, C = span{(1\|v)}: naive dual dim 2 vs true dim 1), computed directly and machine-confirmed (N1) |
| 3. Develop CT1 | **DONE** | `CT1_EXACT_THEOREM.md` + `CT1_FULL_PROOF.md` — (T0) structural normalisation; (T1) dual closure C^{⊥κ} = ν-QT, ν = λ^{−σ^{−1}}; (T2) **trivial-hull dichotomy** (λ^{1+σ^{−1}} ≠ 1 ⇒ h ∈ {0, V}; non-separable ⇒ h = 0) with complete classification of bi-invariant subspaces (profile codes U⊗F^n); (T3) self-dual-constant case: exact dimension **dim h = k − rank(Γ₁\|Γ₂\|Γ₃)** with explicit kernel generators, coupling form identified, free/weakly-free/non-free handled (semisimple classification proved; p \| n formula valid but classification unclaimed — honest restriction); (C1) closed form for 1-generator codes with the coupling congruence. **Complete proofs, not sketches** |
| 4. Novelty test | **DONE (with standing limits)** | `CT1_PRIOR_WORK_COMPARISON.md` — line-by-line vs Shukla arXiv:2611.13481 (Thm 3.3/3.6, Cor 3.7), Shukla AMC 2026, Gao–Wu–Fu 2023, Li–Hou–Gao–Ma–Mi 2025, Shukla Discrete Math 2026, field-QT Galois papers (Taki Eldin–Solé; Shao–Gao–Mi–Shao; Abdukhalikov–Verma), Phase-0 near-misses. Three novelty components N1–N3 given the required five-part statements each; classification: new theorems, **not** reformulations, **not** claimed generalisations of Shukla's normal forms. Paywall + MathSciNet limits kept visible |
| 5. Independent computation | **DONE** | `ct1_verification.py` (new program, 3 independent paths) + `CT1_VERIFICATION_OUTPUT.txt` + `CT1_INDEPENDENT_VERIFICATION.md` — **23/23 test groups PASS, 0 FAIL**; two exhaustive sweeps (85,184 codes each over n = 3, λ = 1, κ ∈ {0,1}) and the exhaustive dichotomy sweep (all 8,324 codes, λ = ω, κ = 0: every non-separable hull = 0, exactly the 2 predicted A₀ × V cases nonzero); non-semisimple boundary n = 2 (300 S-modules, 197 brute-forced); counterexamples CE1–CE2 machine-confirmed |

## 2. Mathematical status of CT1

- **Proved in full:** (T0)–(T3) and (C1), from the locked definitions, with every hypothesis registered (`CT1_EXACT_THEOREM.md` §Remarks). The parameter space is covered without gap: arbitrary λ falls under (T2) or (T3) according to λ^{1+σ^{−1}} = 1, and (T2) shows the (T3) hypothesis is **sharp** (machine-confirmed exhaustively).
- **Honest restrictions (part of the theorem's statement, not hidden):** (T3e)'s module classification only for gcd(n, p) = 1 (semisimple S); (C1) closed form only for 1-generator codes; no closed form for the CRT component ranks of h (CE4: the σ-reciprocal mixes components); (T3b) is a Gram-radical formula, not a Shukla-style degree formula.
- **Central lemma:** Lemma (E) proved; its naive alternative falsified with smallest counterexample — so the lemma is not vacuous and is load-bearing exactly as Phase 0B predicted.

## 3. Verification status

23/23 groups PASS (`CT1_VERIFICATION_OUTPUT.txt`): T1a/b ×10, Set A ×4 (exhaustive), Set B (exhaustive), Set C ×3 (exhaustive dichotomy), Set D, Set E, N1, N2/N3, T1c. Free (18,524) and weakly free (66,660) cases both exercised exhaustively; non-separable codes dominate the tested family (82,440/85,184). No failed tests; no data-fitting (the two defects found during development were in the harness itself and are documented in `CT1_INDEPENDENT_VERIFICATION.md` §5).

## 4. Novelty status

Components N1 ((T2) dichotomy), N2 ((T3b–d) coupling-aware exact hull formula over dual numbers), N3 ((C1) coupling congruence) are, within the audited literature, **new theorems** — each distinguished from the nearest result by hypotheses and statement, not by notation. **Literature clearance remains incomplete in exactly two respects (carried unchanged from Phase 0B):** (i) four paywalled full texts not directly read — Li–Hou–Gao–Ma–Mi 2025, Gao–Wu–Fu 2023, Khan–Hossain–Islam 2026, Prakash–Patel–Islam 2025; (ii) MathSciNet not searched (subscription). Neither affects the proofs; both bound the novelty claim.

## 5. Decision

# CONDITIONAL PASS

**Why not plain PASS:** by the gate's own definition, "literature clearance remains incomplete" forces a conditional verdict. The four paywalled PDFs and the MathSciNet query are unresolved for access reasons; the strict rules forbid upgrading their audit labels or asserting their content.

**Why not FAIL:** the central lemma is proved (naive form falsified by explicit counterexample); CT1 is fully proved with honest restrictions; independent exhaustive computation agrees on every tested case (23/23); the prior-work distinction is established line-by-line against everything accessible.

**Exact residual conditions (all access-limited; none mathematical):**
1. Obtain and check the four paywalled PDFs (or document inaccessibility): Li–Hou–Gao–Ma–Mi 2025; Gao–Wu–Fu 2023; Khan–Hossain–Islam 2026; Prakash–Patel–Islam 2025.
2. Run the MathSciNet query ("Galois hull" + "quasi-twisted"/"dual numbers"/"mixed alphabet", 2020–2026) and record the result.

On satisfaction of 1–2 with no contradicting hit, this decision converts to **PASS** with no further proof work. The proof gate itself (Tasks 2–3) is passed.

**Authorization scope:** a PASS (or this CONDITIONAL PASS, once the user elects to proceed) authorizes **Phase 1B only**. It does not authorize CT2, CT3, EAQECC parameter construction, asymptotic analysis, or manuscript drafting; none of those were begun. No Phase 1B work was started in this session.

## 6. Deliverables (all created; all prior files preserved)

`PHASE_1A_DEFINITIONS_LOCK.md` · `HULL_INTERTWINEMENT_LEMMA.md` · `CT1_EXACT_THEOREM.md` · `CT1_FULL_PROOF.md` · `CT1_PRIOR_WORK_COMPARISON.md` · `CT1_INDEPENDENT_VERIFICATION.md` · `CT1_COUNTEREXAMPLES_AND_LIMITATIONS.md` · `PHASE_1A_FINAL_GATE_REPORT.md` (this file) · `ct1_verification.py` · `CT1_VERIFICATION_OUTPUT.txt`.

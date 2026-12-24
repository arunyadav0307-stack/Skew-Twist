# MATHEMATICAL_FEASIBILITY

**Phase 0.4** — ten questions on whether non-separable mixed-alphabet quasi-twisted (QT) codes provide a genuinely distinct mathematical structure. Setting assumed: a mixed alphabet A (additive group or ring), e.g. ℤ₂ℤ₄ = ℤ₂×ℤ₄ (additive), 𝔽_qℜ = {(a,d)} (Zheng–Kong–Zhang), ℤ_{p^m}×ℤ_{p^n}; a non-separable λ-QT code of index ℓ ≥ 2 over A; κ-Galois duality via component-wise Frobenius on the field components of A (Bajalan-type pairing). Answers distinguish **established / feasible / technical-extension / routine / already covered**.

---

## Q1. Can such codes be represented as modules over an existing polynomial or skew-polynomial ring?

**Answer: Yes, with case distinctions (feasible, technically nontrivial).**
- Over a field F_{p^e}, λ-QT codes of index ℓ, block length m, are F[x]-submodules of ⊕ᵢ F[x]/(x^m − λ_i)-type components; equivalently they are MT codes (Taki Eldin–Solé setting), where the GPM formalism applies [established].
- Over commutative mixed-alphabet rings (ℤ₄, 𝔽_q[u]/⟨u^e⟩, products), cyclic/constacyclic codes are ideals of A[x]/(x^n − λ); QT codes become A[x]-submodules of ⊕ᵢ A[x]/(x^{m_i} − λ_i) or, for the additive (non-ring-module) definition used in ℤ₂ℤ₄-additive coding theory, F_p[x]-submodules with semi-linear component action. Skew-polynomial rings A[x;σ] enter only for the skew/λ-twist variants (Prakash–Patel–Islam use skew cyclic over mixed alphabets) [established in pieces].
- Subtlety: for non-separable codes the A-module structure does NOT decompose along idempotents/components — this is exactly what makes the module theory interesting and what existing GPM-over-field machinery does not cover.
- Verdict: representation is available; the non-separable QT case needs a careful choice between "ideal/module" and "additive code" definitions (must follow the chosen literature convention — Gao–Wu–Fu/Shukla use additive double-cyclic; Zheng–Kong–Zhang use 𝔽_qℜ-modules).

## Q2. Are they already covered by general multi-twisted code theory?

**Answer: Only when A is a field. Otherwise NO (this is the crux).**
- Taki Eldin–Solé explicitly cover MT codes over 𝔽_{p^e} and state QT ⊂ MT — so **field** QT Galois hull theory is already covered [established; do not re-propose].
- Their proofs use F[x] as a PID (Hermite normal form, determinantal divisors). For mixed alphabets: if A is semisimple (product of fields), CRT decomposes A-modules — but **non-separable codes do not respect the decomposition**, so CRT reduces them only after coupling is accounted for; if A is non-semisimple (ℤ₄, 𝔽_q[u]/⟨u^e⟩), no field CRT exists at all and invariant-factor theory must be done over principal ideal rings (ℤ₄ is a chain ring; ℤ₄[x] is not a PID in the needed sense for GPM methods — ideals of A[x]/(x^n−λ) are not all principal).
- Verdict: NOT already covered for non-separable mixed alphabets; the coverage boundary is exactly where the proposal lives.

## Q3. Does the non-separable structure introduce genuinely new coupling between alphabet components?

**Answer: Yes — documented phenomenon, new for the QT/Galois setting.**
- Evidence [established by full/partial texts]: Zheng–Kong–Zhang Theorem 7 hull generators carry a parity-dependent sign only in the non-separable case; Gao–Wu–Fu required coprime block lengths for their non-separable analysis; Shukla et al. 2026 (arXiv:2611.13481) needed new methods to handle non-coprime lengths; Shukla et al. AMC 2026 needed generating-function techniques for non-separable dimensions. In each case the hull is NOT the direct sum of component hulls.
- Pilot evidence (computed, pilot_verification.py Part B): a non-separable double-cyclic code over ℤ₂ has k = 7 while the separable specialization of the same generator data has k = 6 — coupling changes dimension data concretely. (Computation is illustration, not proof — strict rule 6.)

## Q4. Does the coupling affect the dual, hull, dimension or minimum distance?

**Answer: Dual/hull/dimension — yes (documented). Minimum distance — indirectly.**
- Dual: the dual of a non-separable code need not be non-separable in the same pattern; Gao–Wu–Fu dual formulas and Zheng generators show formulas differ from separable ones [established].
- Hull: parity-sign/lcm-vs-coupled formulas [established].
- Dimension of code and hull: changed by coupling (third bullet Q3) [established/computed].
- Minimum distance: Gray images of ℤ₂ℤ₄-additive codes preserve Hamming distance [established in additive-code literature]; the coupling can improve/worsen d only through the choice of code — d-theory is the weakest point of the proposal and should be limited to bounds (BCH-like/CRT-constituent bounds) rather than exact new d-formulas.

## Q5. Can an exact hull formula be obtained?

**Answer: Feasible, with precedent in two boundary cases; the general formula is a research task, not automatic.**
- Boundary precedents: Gao–Wu–Fu Thm 3.1 (lcm formula, separable index-2 Euclidean); Zheng–Kong–Zhang Thm 7/Cor 2 (index-1 Euclidean, non-separable); Taki Eldin–Solé Thm 25/28 (fields, κ-Galois, any index) [established].
- Route: (i) define κ-Galois pairing on A-components (Bajalan formalism); (ii) compute C^{⊥κ} via GGT/polynomial duality incl. twist λ; (iii) h_κ(C) = C ∩ C^{⊥κ} as module intersection; (iv) dimension via Smith normal form over the relevant PIR or via ranks over the residue fields with a coupling correction (see NOVELTY_GATE item H).
- Risk: exact closed forms may only exist under hypotheses (coprime block lengths, λ of finite order, etc.) — acceptable; the 2026 Shukla result shows hypotheses get relaxed incrementally.

## Q6. Can prescribed hull dimensions be achieved?

**Answer: Feasible; partially known at boundary cases; must not over-claim.**
- Known: Cao 2021 (arbitrary ℓ-Galois hull dims for MDS/GRS over fields); Debnath et al. 2026 (dims 1,2 constacyclic); Shukla et al. AMC 2026 (enumeration with fixed hull dimension over ℤ_pℤ_p[v], including non-separable) [established/partial].
- For QT non-separable mixed-alphabet: no located results. Construction routes: generator modification (Zheng-type), extension/shortening, or direct enumeration for small parameters. Note the routine-risk (NOVELTY_GATE D): "existence for each h₀" may follow from generic arguments — the counting/exact-enumeration version is the safer claim.

## Q7. Is the proposed problem a strict generalization of an existing theorem?

**Answer: Yes — and this is a positive feasibility signal (each generalization must reduce correctly):**
1. A = field ⇒ Taki Eldin–Solé Thms 25/28 [established].
2. ℓ = 1, κ = 0 ⇒ Zheng–Kong–Zhang Thm 7/Cor 2 (and Shukla et al. AMC 2026 for ℤ_pℤ_p[v]) [established].
3. ℓ = 2, κ = 0, A = ℤ₂-additive, separable ⇒ Gao–Wu–Fu Thm 3.1 [established].
4. Hull = 0 ⇒ Bajalan et al. / Jose–Sharma Galois LCD classifications [established].
A correct generalization must reproduce these as special cases — these become the mandatory sanity checks of Phase 1.

## Q8. Does the generalization produce a mathematically meaningful new result?

**Answer: Yes conditionally — meaningful iff coupling terms survive in the formulas and in (K,c) of the EAQECCs.**
- If the non-separable coupling collapses to direct sums under the chosen formalism (failure mode F2), the result is a routine change of alphabet (strict rule 5 forbids claiming novelty then).
- If it survives (as in the boundary papers), one obtains genuinely new module theory over non-field bases with quantum consequences — comparable in kind to the step Gao→Shukla-2026 or Zheng (index 1) → proposed (index ≥ 2, Galois).
- Classification of the deliverables by the required distinction:
  - **Genuinely new mathematical problem:** κ-Galois hull structure of non-separable mixed-alphabet QT codes (items A–C, H of the gate).
  - **Technical extension:** prescribed hull dimensions (D), non-coprime block-length refinements.
  - **Routine:** applying GJG Cor 3.2 once h is known for a field-linear code (F, the translation step only).
  - **Already covered:** everything over fields (Taki Eldin–Solé; Ezerman et al.; Cao), index-1 Euclidean mixed-alphabet hulls (Zheng; Shukla; Hu–Liu; Liu–Liu), index-2 Euclidean ℤ₂ double cyclic (Gao; Shukla-arbitrary-lengths).

## Q9. Can EAQECC constructions be obtained without violating the required field-linear or module assumptions?

**Answer: Conditionally yes — this is the technical gate of the proposal; two rigorous routes exist, each with a bookkeeping obligation.**
- **Route 1 (Gray map):** mixed-alphabet additive code → binary/𝔽_q-linear image (ℤ₂ℤ₄ Gray map; ℤ₄ Gray map). Distance is preserved, but the hull of the image is NOT determined by the hull of the preimage in general — one must prove a relation (this is exactly strict rule 7's warning). Then apply Galindo et al./GJG to the image.
- **Route 2 (Construction X):** Zheng–Kong–Zhang Thms 8–10 combine ring-code data with field codes via Construction X to obtain genuine quantum codes — a precedent that field-linearity is achievable without Gray maps [established].
- Obligation: whichever route, the EAQECC parameters [[n,K,d;c]] must be derived for the actual field-linear code obtained; "mixed-alphabet code ⇒ quantum code" is not automatic. The pilot only verified hull dimensions and applied the GJG formula to a genuinely field-linear QT code over 𝔽₄ (Part A) — no claim is made here for the additive case.
- Verdict: feasible with a real proof obligation; the failure of this obligation (F4) would demote item F of the gate to routine/known.

## Q10. Can a computational verification framework be built using Python or Magma?

**Answer: Yes — demonstrated in this audit (pure Python; Sage/Magma not installed in the audit sandbox).**
- Implemented and run: /home/user/Skew-Twist/pilot_verification.py (output: pilot_results.txt):
  - **Part A:** λ-QT code over GF(4) (λ = ω², index ℓ = 2, block length m = 5, n = 10): QT invariance verified; rank(G G†) = 4 ⇒ Hermitian hull dimension h = 1 (nontrivial hull); exact minimum distance d = 4 (enumeration of all 4⁵ codewords); Guenda–Jitman–Gulliver translation gives the (field-linear) EAQECC [[10, 4, ≥4; 4]]₂ with K−c = 0. **All values actually computed.**
  - **Part B:** double-cyclic codes over ℤ₂ (n = 12): separable code k = 6, hull dim 0 matching the Gao–Wu–Fu-type lcm prediction; non-separable code k = 7, hull dim 0; double-cyclic invariance verified for both; brute force over the 2⁷ codewords confirms hull dimension 0, matching the rank formula.
- Framework for Phase 1: pure Python (as here) or SageMath (ideal decomposition, CRT, Sage's coding-theory module) / Magma (canonical for cyclic-code databases); complexity of brute force O(q^k · n) fine for k ≤ ~15 at q = 4 or 2; GGT/Smith normal form polynomial-time in the data sizes. Algorithm sketch is in COMPUTATIONAL_RESEARCH_PLAN.md.

---

## Overall feasibility classification

| Component | Classification |
|---|---|
| Module representation (Q1) | Feasible, standard machinery + care |
| Distinctness from MT-over-field (Q2) | Genuine (core justification) |
| Non-separable coupling (Q3–Q4) | Genuine, documented at boundaries |
| Hull formula (Q5) | Feasible research task with boundary precedents |
| Prescribed hulls (Q6) | Feasible; routine-risk on existence claims |
| Strict generalization (Q7) | Yes, with four mandatory reductions |
| Meaningfulness (Q8) | Conditional on coupling surviving (F2) |
| EAQECC field-linearity (Q9) | Feasible with real proof obligation (Gray/Constr. X) |
| Computation (Q10) | Demonstrated |

**Conclusion:** the proposal is a **genuinely new mathematical problem at the intersection**, not a routine change of alphabet — *provided* failure modes F1–F5 of RESEARCH_GAP_ANALYSIS.md are cleared. Its feasibility is supported by boundary theorems (which fix the expected shape of the answers) and by the completed pilot computations.

---

# PHASE 0B UPDATE (2026-12-22)

## Q2/Q3 revision — the setting is now FIXED (was conditional)
**Chosen:** 𝔄 = 𝔽_q×(𝔽_q+v𝔽_q) = {(a, b+cv)}, v² = v, q = p^m, m ≥ 2; 𝔽_q-linear λ-QT codes of index 2, block length n (diagonal x-action on 𝔽_q[x]/⟨x^n−λ⟩×(𝔽_q+v𝔽_q)[x]/⟨x^n−λ⟩); non-separable = not a product of block projections.
**Rejected:** ℤ₂ℤ₄ as the Galois setting — **formal obstruction**: the Frobenius x↦x^{p^κ} is trivial on ℤ₂ and is not additive on ℤ₄ (2^{2^κ}-power map fails additivity: (1+1)^2 = 0 ≠ 2), so no nontrivial κ-Galois pairing exists over pure 2-adic rings. The Z2Z4 reading survives only as the Euclidean (κ = 0) specialization.
**Deferred:** non-semisimple algebras 𝔽_q[u]/⟨u²⟩ (Frobenius extends coefficient-wise but ideal theory is heavier).

## Duality compatibility — established (full detail: PHASE_0B_CLEARANCE_REPORT.md Task 3)
- P1 σ_κ is a ring endomorphism of 𝔄 (componentwise Frobenius) — proved.
- P2 ⟨x,y⟩_κ = Σ aᵢa'ᵢ^{p^κ} + Σ dᵢd'ᵢ^{p^κ} is 𝔽_p-bilinear, σ_κ-semilinear right (the correct Galois compatibility — NOT 𝔄-bilinear).
- P3 nondegenerate — proved (coordinate argument).
- P4 dual closure: C λ-QT ⇒ C^{⊥κ} is ν-QT with ν = λ^{−p^{−κ}}; (C^{⊥κ})^{⊥κ} = C under 2κ ≡ 0 (mod m); exact computation recorded.
- P5 hull-intertwinement of the 𝔽_q-basis expansion needs a trace-self-dual basis (exists) — the one remaining lemma (CT3's heart); Gray-map hull-preservation requires a weakly-free-type side condition (known ℤ₂ℤ₄ counterexamples).
- P6 field-linearity of the quantum input is now **definitional** (C is 𝔽_q-linear by definition; Φ(C) ⊆ 𝔽_q^{3n} is 𝔽_q-linear) — Q9's conditional status resolved at hypothesis level.

## Quantum hypothesis revision (Q9)
Hermitian-type EAQECCs [[3n, k−h, ≥d; 3n−k−h]]_q from κ-Galois hulls (2κ ≡ 0) via Galindo et al. Prop 2.2 / GJG Cor 3.2-Hermitian; the entanglement c carries a coupling correction δ vs the separable specialization (CT3). The classical→quantum step is closed at the level of hypotheses; the hull-intertwinement lemma remains the sole proof obligation.

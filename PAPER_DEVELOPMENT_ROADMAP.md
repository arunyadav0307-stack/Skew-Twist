# PAPER_DEVELOPMENT_ROADMAP

**Phase 2D deliverable — practical paper-development roadmap.** Date 2026-12-22. Branch `arena/acd50401-skew-twist`. This file fixes the plan for turning the audited phase results into a publishable, reasonably scoped paper. It is a roadmap and claims register — **not** the manuscript (per the Phase 2D brief, the manuscript is not written yet).

---

## 0. Relationship to the original source paper

The original source paper (retrieved 2026-12-22 from the corresponding author's Google Drive; unpacked in `source_paper/` in this repository) is:

> A. K. Yadav, P. Soni, V. Gupta, M. Pruthi, *Joint Code-Dimension and k-Galois-Hull Enumerators for Simple-Root Constacyclic Codes over Square-Free Affine Algebras*, elsarticle manuscript prepared for *Finite Fields and Their Applications* (`source_paper/main.tex`, 1936 lines; compiled `main.pdf`; verification code `code/verify_all.py` and tables bundled).

Its method and structure (read directly from the full text, not assumed):

- **Setting (§2):** square-free affine algebra 𝒜 = 𝔽_q[X₁,…,X_ℓ]/⟨t₁(X₁),…,t_ℓ(X_ℓ)⟩ ≅ ∏_s K_s (finite étale, reduced — a product of finite fields, CRT, fixed labels); simple-root λ-constacyclic codes (gcd(n,p)=1, so x^n − λ square-free) ↔ labeled selections J_s of irreducible factors of x^n − λ_s.
- **Duality (§3):** k-Galois pairing via coordinatewise inverse Frobenius; the dual generator is the normalized inverse-Frobenius reciprocal of the parity-check polynomial (Thm dual-generator); hull support = τ_{s,k}(J_s) ∖ J_s under the compatibility condition (Thm hull-support); hull dimension = weighted count of 1-to-0 transitions in selection words along reciprocal orbits.
- **Enumeration (§4):** two-state weighted transfer matrix T_w(u,z) = [[u^w, 1],[u^w z^w, 1]]; joint enumerator 𝔼(u,z) = ∏_s ∏_O tr(T_{w_O}(u,z)^{a_O}) (Thm central); marginals, LCD count, moments.
- **Validation (§5):** exact agreement with direct finite-field linear algebra in characteristics 2, 3, 5; 𝔽₃₂, n = 31 exact enumerator over all 2³¹ selections.
- **Stated limitations (Conclusions, verbatim from the source):** "it assumes simple-root moduli and compatible twists; **repeated-root settings are not covered** … codes are counted as labeled selections rather than as equivalence classes … Within this scope, the transfer-matrix formulation suggests that further additive statistics of factor selections, and **the analogous enumerators over broader classes of finite non-chain algebras, can be handled in the same way**." Its Introduction also motivates hull dimensions through entanglement-assisted quantum codes (Brun–Devetak–Hsieh; Wilde–Brun) without constructing any.

**What our extension changes** (each change is exactly one of the axes the source paper itself flags, and each is locked and audited in `PHASE_1A_DEFINITIONS_LOCK.md`):

1. **Alphabet:** from square-free (reduced, split product of fields) to the **non-reduced mixed alphabet** 𝔄 = 𝔽_q × (𝔽_q + v𝔽_q), v² = 0 — a finite non-chain 𝔽_q-algebra with a local dual-number component. This is precisely the "broader classes of finite non-chain algebras" / repeated-root direction named in the source paper's own conclusion.
2. **Code class:** from simple-root λ-constacyclic (index 1) to **non-separable λ-QT codes of index 2** (S-submodules of M ≅ S³, S = 𝔽_q[x]/⟨x^n − λ⟩; no freeness assumed).
3. **Duality:** same κ-Galois (Frobenius-twisted) family of pairings, now 𝔄-valued with a genuine coupling form φ₃; the naive field-style transport of the dual is **false** here (Proposition (N) + counterexample), and the correct transport (Lemma (E)) is new content.
4. **What replaces the enumeration:** the source paper's engine — labeled factor selections + reciprocal orbits — does **not** survive in the non-reduced setting (S not split in general; codes not determined by factor selection; hull not a direct sum of component hulls). Our paper supplies the structural replacement: hull = radical of the coupling-inclusive three-form Gram (Theorem B/C), regime classification with sharp counterexamples (Theorem D), criteria (Proposition E). This is the necessary foundation for any future "analogous enumerator" over such alphabets; the enumerator itself is explicitly deferred (§8, scope decision).
5. **Quantum application:** the source paper motivates hull → ebits in its introduction; we prove the hypotheses of the standard EA conversion for the mixed-alphabet input and give certified constructions with exact parameters and distances (Theorems F/G, Example H).

## 1. Proposed title

**Primary (recommended):** *κ-Galois Hulls and Entanglement-Assisted Quantum Codes from Non-Separable Quasi-Twisted Codes over the Mixed Alphabet 𝔽_q × (𝔽_q + v𝔽_q)*.

**Alternative:** *Galois Hull Structure and EAQECC Constructions from Non-Separable Mixed-Alphabet Quasi-Twisted Codes* (the Phase 0 proposal title; add the alphabet to the abstract).

The title deliberately mirrors the source paper's vocabulary ("Galois hull", "constacyclic/quasi-twisted", alphabet named) so the extension relationship is visible.

## 2. Main contribution and novelty claim (with appropriate caution)

**Central proposed contribution (one sentence):** a complete and correct κ-Galois duality and hull-structure theory for non-separable quasi-twisted codes over the non-reduced mixed alphabet 𝔽_q × (𝔽_q + v𝔽_q) (v² = 0) — where the source paper's square-free machinery provably fails — together with its entanglement-assisted quantum coding application, in which the non-separable coupling term governs both the hull structure and the entanglement consumption of the resulting quantum codes.

**Threefold statement (mirroring the source paper's own "threefold contributions" paragraph):**
1. **Correct transport and structure (Theorems A–C):** the exact intertwinement of the 𝔄-valued κ-Galois pairing with three scalar forms φ₁, φ₂, φ₃ — the naive field-style transport is false — and the resulting regime-independent hull dimension formula dim h_κ(C) = k − rank_F(Γ) and effective hull generators, with the coupling form φ₃ present and necessary.
2. **Regimes, boundaries, and criteria (Theorem D, Proposition E):** the regime classification A/B/C with the trivial-hull dichotomy at the irreducibility boundary, sharp counterexamples showing exactly where field-style statements fail (80 + 64 documented violations in the split regime), characteristic-2 phenomena, and the LCD/self-orthogonality/self-duality criteria with the correct coupling-inclusive Gram.
3. **Quantum application (Theorems F/G, Example H):** proof that the standard EA-stabilizer conversion applies to mixed-alphabet λ-QT codes (nondegeneracy of Ω; entanglement c = rank Γ_Ω), the A-hull vs Ω-radical separation (coupling-induced strictness — the "entanglement trap"), and certified EAQECCs with exact parameters, including the maximally entangled, strictly entanglement-assisted MDS-EAQECC [[6,5,2;1]]₉ and the certified distance trap d_Q ≠ d(C).

**Novelty claim, stated with caution (and only this much):** *To the best of our literature search (Phase 0/0B: 28 records verified bibliographically; 21+ audited at abstract level or better; 4 full texts at theorem level), no located work treats κ-Galois hulls of non-separable mixed-alphabet quasi-twisted codes over non-reduced alphabets, nor EAQECCs whose parameters (K, c) are derived from such hulls with the coupling term made explicit. Relative to the original source paper, the present work addresses precisely the two limitations stated in its own conclusion (repeated-root settings not covered; analogous enumeration over broader finite non-chain algebras suggested as future work) and the quantum motivation stated in its introduction.*

**What is explicitly NOT claimed (standing constraints, carried into the paper's wording):**
- The alphabet 𝔄 alone is not a novelty claim (standing rule).
- The LCD/self-orthogonality criteria are presented as *criteria*; our own audit classifies their algebraic content as elementary beyond the correct coupling-inclusive Γ and regime-independence (`CT2_PRIOR_WORK_COMPARISON.md`).
- The EA conversion and the parameter formula K = N − dim W + c are the standard ones (Wilde–Brun Thm 1); the paper claims the proved applicability to this input and the certified examples, not a new conversion theorem.
- No universal statement is inferred from any finite computation anywhere.
- **Standing literature asterisk (unchanged, binding):** 4 paywalled papers (Li–Hou–Gao–Ma–Mi 2025; Gao–Wu–Fu 2023; Khan–Hossain–Islam 2026; Prakash–Patel–Islam 2025) remain PARTIAL audits and MathSciNet was never accessible. The novelty statement above is a search-based non-location, not a mathematical proof; no PARTIAL label may be upgraded without direct full-text verification.
- Classical theorem statements are cited with exact numbers where audited (Wilde–Brun PRA 77 064302 Thm 1; Taki Eldin–Solé FFA 109:102712 Thms 25/28, Cor 26/29; Zheng–Kong–Zhang Entropy 28(9):1028 Thm 7; Gao–Wu–Fu FFA 88:102189 Thm 3.1 [PARTIAL]; Guenda–Jitman–Gulliver Cor 3.2; Lai–Ashikhmin IEEE TIT 64:622; Grassl–Huber–Winter IEEE TIT 68:3942; plus the EAQECC provenance pinned in `VERIFIED_REFERENCES.bib`).

## 3. Definitions and preliminaries (paper Section 2 source)

Normative sources: `PHASE_1A_DEFINITIONS_LOCK.md` (classical layer, frozen) and `CT3_PARAMETER_CONVENTION_LOCK.md` (quantum layer, frozen). To be restated in the paper:

- F = 𝔽_q, q = p^m, **m ≥ 2** (hard hypothesis: m = 1 collapses κ-Galois to Euclidean); σ = σ_κ: x ↦ x^{p^κ}, 0 ≤ κ < m, σ = id iff κ = 0.
- D = F[v]/⟨v²⟩ (dual numbers, local, v nilpotent); 𝔄 = F × D; componentwise operations; 𝔽_q diagonally embedded; σ(a + bv) = a^σ + b^σv (ring endomorphism, verified).
- Ambient M = F^n × D^n; Φ(a | d⁰ + vd¹) = (a, d⁰, d¹) ∈ F^{3n} (F-linear bijection); λ-QT shift T_λ (λ-constacyclic shift on each block); λ-QT codes = T_λ-invariant F-subspaces = S-submodules of M, S = F[x]/⟨x^n − λ⟩; M ≅ S³ free of rank 3; no freeness of C assumed; separable iff C = π₁C × π₂C, else non-separable.
- κ-Galois pairing ⟨x,y⟩_κ = Σ a_i(a'_i)^σ + Σ d_i(d'_i)^σ ∈ 𝔄; expansion (Lemma (E)): ⟨x,y⟩_κ = 0 ⟺ φ₁ = φ₂ = φ₃ = 0 where φ₁ = ⟨x¹,y¹⟩_σ, φ₂ = ⟨x²,y²⟩_σ, φ₃ = ⟨x²,y³⟩_σ + ⟨x³,y²⟩_σ (the coupling form); dual C^{⊥κ}; hull h_κ(C) = C ∩ C^{⊥κ}.
- Quantum layer (κ = 0): Ω = φ₁ + φ₂ + φ₃ (nondegenerate symmetric F-bilinear form on F^{3n}); E = Φ(C), N = 3n, k_E = dim E, D = E^{⊥Ω}, h = E ∩ D, c = rank Γ_Ω; notation [[N, K, d_Q; c]]_q with K the quantum logical dimension, K + c ≤ N, d_Q = min wt(D ∖ E).
- Reduction sanity-check obligations (feasibility Q7, to be stated as propositions in the paper's §2/§3 with proofs): field corner D = F dominated by Taki Eldin–Solé (and not claimed); ℓ = 1, κ = 0 corner vs Zheng–Kong–Zhang Thm 7 (different: v² = 0 changes pairing and module theory — `CT1_PRIOR_WORK_COMPARISON.md` §7); separable ℤ₂ corner vs Gao–Wu–Fu Thm 3.1 (orthogonal axis, PARTIAL audit); hull = 0 corner vs Bajalan/Jose–Sharma Galois-LCD (different setting).

## 4. Main theorems (paper-ready)

Full statements with proof sources are in **`PAPER_THEOREM_STATEMENTS_DRAFT.md`** (saved with this roadmap): Theorem A (structure + correct pairing transport, incl. falsity of naive transport); Theorem B (hull = radical, regime-independent); Theorem C (exact hull dimension k − rank Γ; effective hull generators); Theorem D (regimes A/B/C; trivial-hull dichotomy at the irreducibility boundary; sharpness counterexamples); Proposition E (LCD / self-orthogonality / self-duality criteria); Theorem F (Ω nondegeneracy; A-hull ⊆ rad_Ω with strictness); Theorem G (EA conversion with proved hypotheses; K = N − 2k_E + c = N − dim W + c; K + c ≤ N; d_Q = min wt(D ∖ E)); Example H (certified [[6,5,2;1]]₉ and [[6,4,1]]₉).

## 5. Construction and worked example (paper Section 6 source)

- **Worked example (Candidate A, fully worked in the paper):** F = 𝔽₉, n = 2, λ = 1, κ = 0, C = g·S, g = (1,1|1,1|1,1). φ₁(g,g) = 2, φ₂(g,g) = 2, φ₃(g,g) = 1, Ω(g,g) = 2 = −1 ≠ 0 (corrected arithmetic — see §7); Γ_Ω = [[2]], c = 1, rad_Ω = 0, A-hull 0 (coincide here); K = 5 by five independent routes; d_Q = 2 exactly (weight-1 exclusion Ω(e_i,g) = (1,1,2,2,1,1) all nonzero; realized by (2,0,0,0,0,1); 59,049-vector enumeration); [[6,5,2;1]]₉ — maximally entangled (K + c = N), strictly entanglement-assisted (unassisted Singleton violated), BDH-saturated in the established regime ⟹ MDS-EAQECC; pure/nondegenerate (δ = 2); all four literature dimension formulas agree under their own conventions (misuse → −3, demonstrated).
- **Companion example (Candidate B, negative result / distance trap):** 𝔽₉, n = 2, λ = 3 (split-S), C = v·e₁S: [[6,4,1]]₉, c = 0, d_Q = 1 exactly ("corrects 0 errors" — valid, not zero distance); certified negative result: every pure-v code has d_Q = 1 (u-block vectors lie in the Ω-dual), and d_Q ≠ classical distance throughout — the reason no Gray-map distance inference is used anywhere.
- **Strictness example (hull vs entanglement source):** 𝔽₉, n = 1, C = span{(0|1+v)}: h_A = 0 ⊊ rad_Ω = E (72 such codes) — the coupling term changes the entanglement count, not just the hull.

## 6. Necessary verification

**Already in the repository (reproducible):** `ct1_verification.py` + output; `phase1b_hostile_checks.py` 23/23; `CT2_INDEPENDENT_VERIFICATION.py` 20/20; `CT3_INDEPENDENT_VERIFICATION.py` 8/8; `CT3_PHASE2C_REAUDIT.py` 5/5 (seed 20261222; re-run after the Phase 2D correction — still 5/5); `PHASE_2D_TARGETED_CHECK.py` (independent F₉ implementation; corrected values confirmed, certified parameters unaffected, S1 value re-confirmed); plus the documented censuses (85,184 / 33,856 / 29,287 / 880 codes) with zero violations in their stated scopes. Computation is used as certification and counterexample evidence only — never as proof of a universal statement (standing rule).

**Required before submission (scoped, not a campaign):**
1. **Close or scope the one open proof obligation** (see §7d): the general Regime-A dichotomy sub-step.
2. **One consolidated reproducibility script** regenerating every number and example that appears in the paper from the locked definitions (the source paper sets this standard with its `verify_all.py` + tables; we match it). This is assembly of existing checks, not new searching.
3. **Print-check pass:** every field-arithmetic value that will appear in the manuscript must be machine-checked against the scripts (the Phase 2D correction S6 showed exactly why: hand arithmetic in ℤ/9 instead of 𝔽₉ produced a false printed value that no certified parameter depended on).
4. **Reference pass:** exact theorem numbers already pinned (above); PARTIAL labels stay unless full texts are obtained — the novelty wording in the paper carries the asterisk.

## 7. Status classification of every claim in the planned paper

**(a) Established mathematical results (complete proofs cited):** Theorem A(a)(b)(c), Theorem B, Theorem C, Theorem D(a) and D(c), Proposition E, Theorem F(a)(b), Theorem G (κ = 0), the master-formula identity with Wilde–Brun Thm 1, the corrected strictness example (proof + certification).

**(b) Computationally verified results (finite certification, explicitly labeled as such in the paper):** all Candidate A/B parameters and distances; the strictness family of 72 codes; the R3 adversarial code (0 ≠ rad_Ω ⊊ E, c = 1, K = 3); the censuses and their zero-violation records; the set identity D∖(E∩D) = D∖E on 880 codes; the characteristic-2 counterexample CT2-C4.

**(c) Plausible but unproved claims (labeled conjecture or explicitly not claimed):** the general Regime-A dichotomy beyond n = 1 and 1-generator codes (computationally supported, 29,287 codes, zero violations — see (d)); general non-existence of self-dual codes (explicitly NOT claimed; only Regime-A dichotomy regime and rank-1 free codes proved); R-T0c (labeled conjecture, unused by the quantum results); the source paper's suggestion that analogous enumerators exist over broader finite non-chain algebras — plausible, and our Theorem B/C supply its structural prerequisite, but no such enumerator is proved here.

**(d) Unresolved issues that genuinely affect the paper:**
1. **The general Regime-A proof sub-step** of Theorem D(b) (T0c-AMENDED.3 / T2b general case; `CT1_AMENDED_THEOREMS.md` §2 "Proof status" line) — must be closed (proof) or scoped down (prove n = 1 + 1-generator, state the general case as a conjecture with computational support). This is the only mathematical loose end; it is not load-bearing for Theorems A–C, E–G.
2. **κ ≠ 0 in the quantum layer** — out of the proved scope; the paper must state κ = 0 as a scope boundary for Theorems F/G (the classical Theorems A–E hold for all 0 ≤ κ < m, m ≥ 2).
3. **The literature asterisk** (4 paywalled PARTIAL + MathSciNet) — affects the novelty wording only.
4. **Author decisions** (see supervisor report, item 6): target venue for the new paper (same journal as the source — FFA — as a companion/extension, or elsewhere), authorship list, and the citation of the source paper (its journal status is TBD in the retrieved package). None of these blocks the next research task.

## 8. Proposed paper section structure

1. **Introduction** — hull dimensions, LCD and entanglement motivation (as in the source paper's introduction); statement of the extension of [Yadav–Soni–Gupta–Pruthi] with the two limitations its conclusion names; contribution list; novelty caution paragraph.
2. **Preliminaries and the mixed-alphabet setting** — §3 above; the four reduction sanity-check propositions (Q7).
3. **κ-Galois duality and hull structure** — Theorems A–C (Lemma (E); falsity of the naive transport with its smallest counterexample; hull = radical; dimension and generator formulas).
4. **Regimes, boundaries, and criteria** — Theorem D (classification, dichotomy, sharpness counterexamples) and Proposition E (criteria), with the characteristic-2 phenomena recorded.
5. **Entanglement-assisted quantum codes from mixed-alphabet λ-QT codes** — Theorems F–G; notation and parameter conventions; Singleton regime with provenance.
6. **Worked examples and computational certification** — Example H (Candidate A fully worked; Candidate B; strictness example), verification tables, reproducibility statement.
7. **Concluding remarks and scope** — κ = 0 boundary; what is not claimed; the deferred direction: joint enumerators over non-reduced non-chain alphabets (explicitly answering the source paper's closing suggestion), isometry-class counting, κ ≠ 0 quantum layer.

(Option: an appendix with the verification script reference and the correction register S1–S6.)

## 9. Next concrete research task (single, scoped)

**Produce `MAIN_THEOREMS_DRAFT.md`: the paper-ready statements and complete proofs of Theorems A–G and Proposition E**, assembled from the audited phase files with a proof-dependency map, and closing the single recorded open sub-step — the general Regime-A case of Theorem D(b) — either by completing the proof from (T0c-AMENDED.3) + (T2a) + the isotropy computation, or, if the sub-step resists, by restating D(b) in the proved scope (n = 1 and 1-generator codes) with the general case labeled a conjecture supported by the 29,287-code census. The same file states and proves the four reduction sanity-check propositions (Q7). This is the direct precursor of manuscript Sections 2–5 and involves no new broad search, no literature audit, and no manuscript prose.

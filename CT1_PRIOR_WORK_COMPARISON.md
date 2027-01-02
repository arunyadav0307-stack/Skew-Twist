# CT1_PRIOR_WORK_COMPARISON

Line-by-line comparison of CT1 (`CT1_EXACT_THEOREM.md`) against the required prior work. Standing caveats kept visible: **Li–Hou–Gao–Ma–Mi 2025, Khan–Hossain–Islam 2026, Prakash–Patel–Islam 2025 and Gao–Wu–Fu 2023 remain paywalled (PARTIAL audits only)**; **MathSciNet was never searched (subscription unavailable)**. Nothing below upgrades those labels. Date 2026-12-22.

---

## 1. Shukla et al., *Euclidean hulls of double cyclic codes of arbitrary block lengths*, arXiv:2611.13481 (FULL audit)

**Their Theorem 3.3.** For a non-separable ℤ₂-double cyclic code C = ⟨(b|0),(l|a)⟩ (b | x^r−1, a | x^s−1, b | ((x^s−1)/a)l, arbitrary block lengths r, s):
Hull(C) = ⟨(B|0),(L|A)⟩ with B = lcm(b,b̄), A = k̃A₀, k̃ = G/gcd(G,E), L = (k̃(A₀/a)l + α(k̃E/G)b) mod B; **dim = r + s − deg B − deg A**; Euclidean pairing over ℤ₂; diagonal F₂[x]-module with **two block lengths** and **two moduli** x^r−1, x^s−1.

**Exact hypotheses of theirs not shared by CT1:** alphabet ℤ₂; Euclidean (σ = id); block lengths r ≠ s (the non-separability mechanism is the unequal moduli); free rank-2 normal form ⟨(b|0),(l|a)⟩ with the Gao admissibility condition.
**Exact statements of CT1 not covered there:** (T2) the dichotomy for λ^{1+σ^{−1}} ≠ 1 over 𝔽_q × 𝔽_q[v]/⟨v²⟩; (T3b–d) the Gram-radical hull formula with the **v² = 0 coupling form** φ₃ = ⟨x²,y³⟩+⟨x³,y²⟩ and the missing ⟨x³,y³⟩ term; (C1) the 1-generator closed form with the coupling congruence; κ-Galois (any κ) over a non-semisimple local component.
**Substantive difference:** their hull generators are closed-form polynomials in one parameter set; CT1's (T3b–c) are exact but expressed via Gram ranks/kernels of the code's own basis, and only (C1) reaches closed form — and only for 1-generator codes. The **phenomena** differ: their coupling is block-length coupling; CT1's is nilpotent-alphabet coupling inside each coordinate.
**Verdict:** CT1 is **not** a generalisation or reformulation of Thm 3.3; it is a different axis (κ-Galois + dual-number alphabet + QT twist). Their Thm 3.6/Cor 3.7 (LCD criteria; non-separable coprime-odd never LCD) are Euclidean ℤ₂ statements; CT1 (T2c) is an independent LCD-style dichotomy (κ-Galois) and its mechanism (profile-code classification) is unrelated to theirs.

## 2. Shukla et al., *Hulls of ℤ_pℤ_p[v]-cyclic codes and construction of EAQECCs*, Adv. Inf. Eng. 20 (2026) 209–238 (open HTML; FULL-adjacent)

**Their content:** Euclidean hulls of SCC/NSCC over ℤ₂ℤ₂[v] (cyclic, index 1, two block lengths, coprime odd); hull generators/dimensions; enumeration with fixed hull dim; EAQECCs. **Hypotheses:** Euclidean; commutative ring ℤ₂ℤ₂[v] with v² = v-style component structure (additive alphabet pair, index 1 cyclic); no Galois.
**Not covered there:** every κ; the QT twist λ; the dual-number coupling (v² = 0); non-separable index-2 QT modules.
**Verdict:** different alphabet, different duality, different invariance. CT1 = **new theorem** relative to this paper; not a reformulation.

## 3. Gao, Wu, Fu, *Hulls of double cyclic codes*, FFA 88:102189 (2023) — **PARTIAL (paywall; content via publisher snippets + full restatement in [1])**

**Their Thm 3.1 (= [1] Cor 3.5):** for separable double cyclic codes, Hull = ⟨(lcm(b,b̄)|0),(0|lcm(a,ā))⟩; Euclidean ℤ₂; coprime-odd non-separable treatment in their Thm 4.7. **Hypotheses:** Euclidean, ℤ₂, double cyclic (two moduli).
**Not covered:** κ-Galois; mixed alphabets; QT twists; the v² = 0 coupling.
**Verdict:** CT1 is orthogonal (different axis). Because the full text was not directly read, no claim is made that Gao–Wu–Fu contain nothing beyond the restated theorems; residual risk recorded in the gate report.

## 4. Li, Hou, Gao, Ma, Mi, *Hulls of ℤ₄-double cyclic codes*, Comput. Appl. Math. 44 (2025) art. 423 — **PARTIAL (paywall; scope via [1]'s bibliography and citing snippets)**

**Scope:** Euclidean hulls of double cyclic codes over ℤ₄ (index 2-type, two moduli). **κ-Galois content impossible over ℤ₄ by the Frobenius-triviality argument** (definitions lock change audit): x ↦ x^{p^κ} is trivial on ℤ₂ and non-additive on ℤ₄. So no direct overlap with CT1's Galois axis is possible; overlap is limited to "hulls of double cyclic codes" in the Euclidean ℤ₄ sense.
**Verdict:** CT1 = different axis (Galois + mixed alphabet 𝔽_q × 𝔽_q[v]/⟨v²⟩ + single-modulus QT). Full-text confirmation still owed (blocker listed in the gate report).

## 5. Shukla, Pathak, Pandey, Mishra, Upadhyay, *On the hulls of ℤ₂ℤ₄-additive cyclic codes*, Discrete Math. 349 (2026) 115215 — **[BIB]**

**Scope:** Euclidean hulls of ℤ₂ℤ₄-additive cyclic codes (index 1, additive alphabet pair, two block lengths). No Galois, no QT twist, no nilpotent local component with the v² = 0 coupling form.
**Verdict:** CT1 = new axis relative to this; (T2) has no analogue there.

## 6. Field-QT Galois-dual and quantum papers (Phase 0B sweep)

**(a) Taki Eldin–Solé, FFA 109 (2026) 102712 (Zbl 1576.94064) — κ-Galois hulls of MT codes over fields.**
Hypotheses: codes over 𝔽_q; MT/QT invariance with block constants λᵢ; GPM machinery over F[x]; Galois pairing Σ xᵢ yᵢ^{p^κ} **scalar-valued**. Their hull results (GPM of the hull; dimension via determinantal divisors; LCD/self-orthogonal criteria) cover the field case completely.
**Not covered:** the mixed alphabet; the 𝔞-valued pairing with the v-coupling; the profile-code dichotomy (T2) — note their multi-block hulls CAN be nontrivial with λᵢ ≠ λ̄ᵢ because their shift is block-diagonal with per-block constants, whereas QT has one common shift; the classification (T2a) (bi-invariant subspaces = profile codes U⊗F^n) is a statement about the common-shift situation and is not among their theorems as audited.
**Verdict:** CT1 is **not** covered by Taki Eldin–Solé; the field special case of CT1's formulas (D = F) is dominated by their machinery, and CT1 does not claim that part.

**(b) Shao, Gao, Mi, Shao, Quantum Inf. Process. 25(1):14 (2026)** — Galois duals of 1-generator QT over **fields** + quantum codes. Their 1-generator theory is the field shadow of (C1); (C1)'s coupling congruence and dual-number alphabet have no counterpart there. **Verdict:** different axis; (C1) is a mixed-alphabet generalisation *in scope* but with a different (coupling) conclusion; the field case is theirs.

**(c) Abdukhalikov–Verma, arXiv:2603.06309** — QT ↔ additive constacyclic correspondence; trace ↔ Euclidean/symplectic duals. This is a *tool* (duality-compatible conversions), not a hull theorem; no overlap with (T2)/(T3)/(C1) statements.

## 7. Remaining Phase-0 near-misses (Jose–Lavanya–Sharma; Wan–Zhu; Campion–San-José; Fan–Liu; Hu–Liu; Liu–Liu; Zheng–Kong–Zhang)

All Euclidean or Galois-LCD at index 1 / separable settings / field MDS-GRS settings, per THEOREM_COMPARISON.md (Phase 0). The closest structurally is Zheng–Kong–Zhang (𝔽_qℜ-codes, ℜ = 𝔽_q+u𝔽_q with u² = u): Euclidean, index-1 cyclic, **idempotent** u, no Galois. CT1's v² = 0 changes the pairing (coupling form, missing square term) and the module theory (local ring, free/weakly-free/non-free); the counterexamples file shows the hull formulas genuinely differ.

---

## 8. Claimed novelty components — the required five-part statements

### N1 = (T2): trivial-hull dichotomy outside self-dual constants
1. **Nearest existing theorem:** Taki Eldin–Solé (hull GPMs for MT codes; fields).
2. **Its hypotheses:** field alphabet; MT block-constant structure; GPMs over F[x].
3. **Statement not covered:** "for 𝔞 = 𝔽_q × 𝔽_q[v]/⟨v²⟩ non-separable λ-QT codes with λ^{1+σ^{−1}} ≠ 1, h_κ(C) = 0; nonzero hulls are the pure-nilpotent profile code V and occur only for separable C = A₀ × V."
4. **Mathematically substantive:** it classifies all bi-invariant subspaces (profile codes) and couples total isotropy of the hull to the nilpotent direction of the alphabet; the conclusion (universal LCD for non-separable codes) is a structural phenomenon, not notation.
5. **Classification:** **new theorem** (within the audited literature; MathSciNet caveat applies).

### N2 = (T3b–d): exact hull-dimension formula with the v² = 0 coupling form
1. **Nearest:** Shukla-arXiv Thm 3.3 (degree formula); GJG/Galindo (generic hull→EAQECC translations use hulls but do not compute them).
2. **Hypotheses of Thm 3.3:** ℤ₂, Euclidean, two moduli, normal form (b,l,a).
3. **Not covered:** dim h = k − rank(Γ₁|Γ₂|Γ₃) over 𝔽_q × 𝔽_q[v]/⟨v²⟩ for κ-Galois duality with the coupling form φ₃ and the absent ⟨x³,y³⟩ term; validity for arbitrary (free or not) codes; all n including p | n.
4. **Substantive:** the formula is only correct after Lemma (E) (the naive field reduction is false — explicit counterexample); the coupling changes hull dimensions concretely (counterexamples file).
5. **Classification:** **new theorem** in scope and content; **not** a generalisation of Thm 3.3's closed normal-form content (which CT1 does not reproduce), and **not** a reformulation (different alphabet, different form, different formula type).

### N3 = (C1): 1-generator closed form with coupling congruence
1. **Nearest:** classical reciprocal-dual formula for principal cyclic/constacyclic ideals (MacWilliams–Sloane tradition); Shao–Gao–Mi–Shao (1-generator field QT, Galois).
2. **Hypotheses:** field/principal-ideal settings; scalar pairings.
3. **Not covered:** the three-condition system with the coupling congruence g₂(y³)^* + g₃(y²)^* = 0 over dual numbers; the W/Ann(g) hull description.
4. **Substantive:** the coupling congruence has no principal-ideal reduction in general; it is the algebraic locus of the "coupling component" the project mandates.
5. **Classification:** **new theorem** (mixed-alphabet closed form); its field shadow is classical/known.

## 9. Overall novelty verdict for CT1

- CT1 = **new theorem** on the axis (κ-Galois × dual-number mixed alphabet × QT), with three new components N1–N3 above.
- It is **not** merely a re-alphabet of any listed result: the pairing expansion (Lemma (E)) shows the naive transfer is false; the dichotomy (T2) and the coupling congruence (C1) have no listed counterparts.
- **Not claimed:** generalisation of Shukla–Gao closed normal forms; any EAQECC content (CT3 territory); anything over ℤ₄/ℤ₂ℤ₄ Euclidean settings.
- **Open clearance limits:** 4 paywalled PDFs (Li–Hou–Gao–Ma–Mi; Gao–Wu–Fu; Khan–Hossain–Islam; Prakash–Patel–Islam) and MathSciNet. Until resolved, novelty statements carry this asterisk.

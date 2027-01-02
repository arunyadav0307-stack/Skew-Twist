# NOVELTY_GATE

**Proposal:** *Galois Hull Structure and EAQECC Constructions from Non-Separable Mixed-Alphabet Quasi-Twisted Codes.*
**Gate items A–H** as required by the audit protocol. Rule applied: no novelty claim without full-text checking; items below distinguish "already known" from "potentially new but unproven". The precise scope assumed for "our proposal" is the narrowed formulation of RESEARCH_GAP_ANALYSIS.md §7 (non-separable mixed-alphabet QT, index ℓ ≥ 2, κ-Galois duality).

---

## A. Exact dual characterization

- **Existing theorem/paper:** κ-Galois dual of MT/QT codes over fields: Taki Eldin–Solé 2026 (dual of Δ_κ-MT is Δ_κ-MT — Theorem 9; dual GPM — Theorem 10) [FULL]. Mixed-alphabet Galois duals (additive codes): Bajalan et al. 2023 (h-Galois dual + GGT formalism) [FULL-adjacent]; Jose–Sharma 2024 [PARTIAL]. Euclidean duals of non-separable mixed-alphabet cyclic/double-cyclic: Gao–Wu–Fu 2023, Zheng–Kong–Zhang 2026, Shukla et al. 2026 [PARTIAL/FULL].
- **Evidence:** THEOREM_COMPARISON.md cards 1, 2, 4, 11–12.
- **Already known?** The *definitions* of κ-Galois duality in every relevant ambient (fields; mixed-alphabet additive) are known. The *closed-form characterization of the κ-Galois dual of a non-separable mixed-alphabet QT code* (generators of C^{⊥κ} in terms of generators of C) is **not** in the audited literature.
- **What remains missing:** a dual-generator theorem for non-separable mixed-alphabet QT codes (analogue of Gao–Wu–Fu Thm 3.1 for Euclidean hulls / Taki Eldin–Solé Thm 10 for field GPMs), including the effect of the twist λ and the coupling.
- **Precise potential new theorem (unproven):** *Let C be a non-separable λ-QT code of index ℓ over A (mixed alphabet) with block lengths (m₁,…,m_ℓ). Then C^{⊥κ} is a μ-QT code of index ℓ for explicit μ = μ(λ,κ), and its generators are given from the Bajalan-type GGT / the polynomial data of C by an explicit formula; in particular (C^{⊥κ})^{⊥κ} = C.* **Status: potential — requires F3 clearance (well-definedness of the pairing).**

## B. Hull generator representation

- **Existing:** Taki Eldin–Solé Theorem 28: H_G·G is a GPM for h_κ(C) — **fields, all MT-family including QT** [FULL]. Zheng–Kong–Zhang Theorem 7: hull generator polynomials with parity-dependent sign — non-separable constacyclic over 𝔽_qℜ, Euclidean [FULL]. Gao–Wu–Fu Thm 3.1: hull generators, separable double cyclic (lcm formula) + non-separable coprime case [PARTIAL]. Shukla et al. (both papers) [PARTIAL].
- **Already known?** For the audited setting (non-separable mixed-alphabet QT, κ-Galois): **no**. But each boundary case is known, so the result must be a genuine synthesis, not a corollary — and it must NOT be claimed for fields (covered by Thm 28) nor for index-1 Euclidean mixed-alphabet (covered by Thm 7).
- **What remains missing:** an explicit generator (matrix) for h_κ(C) for non-separable mixed-alphabet QT codes.
- **Precise potential new theorem (unproven):** *Given generator data (a₁(x),…,a_ℓ(x)) (or a GGT) of a non-separable λ-QT code C over A, construct explicitly a GGT/generator family of h_κ(C) = C ∩ C^{⊥κ}, reducing to Taki Eldin–Solé Thm 28 when A is a field and to Zheng–Kong–Zhang Thm 7 when ℓ = 1 and κ = 0.* **Status: potential.**

## C. Exact hull dimension formula

- **Existing:** Taki Eldin–Solé Thm 25 (dim via determinantal divisors d_i(B_G)) [FULL]; Zheng–Kong–Zhang Cor 2 [FULL]; Shukla et al. AMC 2026 (generating functions) [PARTIAL]; Gao–Wu–Fu non-separable case [PARTIAL]; Guenda–Jitman–Gulliver Prop 3.1 (dim via rank) [FULL-adjacent].
- **Already known?** Not for the audited setting. Formula must exhibit coupling terms that vanish in the separable specialization (sanity checks: reduce to Gao's lcm formula at ℓ = 2, κ = 0, ℤ₂; to Zheng's parity-sign degrees at ℓ = 1).
- **Precise potential new theorem (unproven):** *dim_{𝔽_q} h_κ(C) = F(deg data, λ, κ, block lengths) for an explicit function F including a non-separable coupling correction term; computable by Smith/Hermite normal form over the appropriate PIR.* **Status: potential.** (Computable example: pilot_verification.py Part B verified rank-based hull dimension against brute force for a small non-separable double-cyclic code over ℤ₂ — evidence of tractability, not proof.)

## D. Prescribed hull dimensions

- **Existing:** Cao 2021 — arbitrary ℓ-Galois hull dimensions for MDS/GRS codes over fields [FULL-adjacent]; Debnath et al. 2026 — hull dims 1,2 for constacyclic [PARTIAL]; Shukla et al. AMC 2026 — enumeration with hulls of fixed dimension over ℤ_pℤ_p[v] (sep + non-sep) [PARTIAL].
- **Already known?** Prescribed-hull at index 1 mixed-alphabet is partially covered (enumeration for ℤ_pℤ_p[v]); for QT non-separable mixed-alphabet: **not located**.
- **What remains missing:** construction/enumeration of non-separable mixed-alphabet QT codes with prescribed κ-Galois hull dimension h₀ (e.g., h₀ = 0 LCD, h₀ = 1, or maximal).
- **Precise potential new theorem (unproven):** *For each admissible h₀ there exists a non-separable λ-QT code over A of given length with dim h_κ(C) = h₀; explicit families + counting.* **Status: potential.** Risk: may follow from generic extension arguments (routine) — must verify against Cao 2021 and Shukla-enumeration techniques before claiming more than a construction.

## E. LCD and self-orthogonality criteria

- **Existing:** Taki Eldin–Solé Cor 26 + Cor 29 (κ-Galois LCD/self-orthogonal for MT over fields) [FULL]; Bajalan et al. 2023 (h-Galois LCD over mixed alphabets, GGT invertibility) [FULL-adjacent]; Jose–Sharma 2024 (Galois LCD/LCP classification for ℤ₄ℤ₂, ℤ₉ℤ₃, 𝔽₄[u]) [PARTIAL]; Gao–Wu–Fu / Shukla-arbitrary-lengths Thm 3.6 (Euclidean LCD, double cyclic) [PARTIAL].
- **Already known?** LCD point for *untwisted* mixed-alphabet codes is known (Bajalan/Jose–Sharma); for QT-twisted non-separable + κ-Galois: **not located**. Self-orthogonality criteria there: not located.
- **Precise potential new theorem (unproven):** *C is κ-Galois LCD (resp. self-orthogonal) iff explicit polynomial/GGT conditions hold (e.g. invertibility of a combined GGT incl. λ); reduction to Bajalan et al. at λ = 1, ℓ = 1 and to Taki Eldin–Solé Cor 29 over fields.* **Status: potential.**

## F. EAQECC construction based on hull dimensions

- **Existing:** Galindo et al. 2019 (c = rank(HHᵀ/†); [[n, 2k−n+c, d; c]]) [PARTIAL]; Guenda–Jitman–Gulliver Cor 3.2 ([[n, k−h, d; n−k−h]] etc.) [FULL-adjacent]; Cao 2021 (MDS EAQECCs from Galois hulls) [FULL-adjacent]; Zheng–Kong–Zhang Thms 8–10 (Construction X from non-separable constacyclic hulls) [FULL]; Shukla et al. AMC 2026 (EAQECC from NSCC hulls) [PARTIAL]; Ezerman et al. 2025 (Construction X from nearly-self-orthogonal QT over fields) [FULL].
- **Already known?** The *generic* hull→EAQECC translation is known and routine **once the hull dimension is computed for a field-linear code**. What is NOT known: the correct EAQECC parameters obtainable from *non-separable mixed-alphabet* QT codes, where field-linearity fails and Gray maps / Construction X must be applied with hull-tracking.
- **What remains missing:** a proved statement of the form "non-separable mixed-alphabet λ-QT C ⇒ EAQECC [[n, K, ≥d; c]]_q with K, c expressed via dim h_κ(C) and the coupling", with the map to field-linear codes made explicit; parameter tables compared with Grassl's database.
- **Precise potential new theorem (unproven):** *Let C be a non-separable λ-QT code over A with κ-Galois hull dimension h. Then its Gray image Φ(C) (or the Construction-X output) yields an EAQECC [[n, K, ≥d; c]] with K = K(h, coupling), c = c(h, coupling), and the bound d ≥ d_A(C); the parameters specialize to GJG Cor 3.2 when A is a field and to Zheng–Kong–Zhang Thms 8–10 when ℓ = 1.* **Status: potential — depends on Q9 of MATHEMATICAL_FEASIBILITY.md (field-linearity).**

## G. New entanglement consumption or distance guarantees

- **Existing:** c = n−k−h formulas (GJG/GHMR); MDS EAQECCs with 2d = n−k+2+c (Cao 2021); improved-parameter EAQECCs claimed by Shukla et al. 2026 and Zheng–Kong–Zhang 2026 (tables) [PARTIAL/FULL].
- **Already known?** Nothing in the audited literature ties the **entanglement c to non-separable coupling**; distance guarantees from mixed-alphabet constructions are known only via Gray images of specific families.
- **What remains missing:** (i) a provable statement that the coupling shifts (K, c) relative to the separable specialization (e.g. same classical d but different c, or K beyond the separable envelope), (ii) verified parameter tables vs. best-known EAQECCs (Grassl's tables / code tables).
- **Precise potential new theorem (unproven):** *Families of EAQECCs from non-separable mixed-alphabet QT codes whose (K, c) are unattainable by any separable/direct-sum mixed-alphabet construction of the same length and distance.* **Status: conjectural — highest-risk item; may reduce to "some parameters not in tables", which is a valid but modest contribution.**

## H. Non-separable component interaction producing new algebraic constraints or quantum parameters

- **Existing:** the *fact* that non-separability changes hull formulas is documented (Zheng–Kong–Zhang Thm 7 parity signs; Gao–Wu–Fu coprimality restriction; Shukla-arbitrary-lengths 2026 needing new methods) [FULL/PARTIAL]. No paper analyzes the interaction for QT + Galois + quantum simultaneously.
- **Already known?** The phenomenon is known at index 1–2 Euclidean. Its QT/κ-Galois/quantum incarnation is **not located**.
- **What remains missing:** structural theorem quantifying the coupling (e.g., deviation of dim h_κ(C) from the sum of component hull dimensions), and its translation into (K, c, d).
- **Precise potential new theorem (unproven):** *There is an explicit correction term δ = δ(coupling) with dim h_κ(C) = Σᵢ dim h_κ(Cᵢ) + δ (componentwise hulls Cᵢ), δ ≠ 0 for non-separable codes; δ is computable from the invariant factors of the coupling matrix; and δ produces EAQECC parameters that differ from those of the separable specialization.* **Status: potential; pilot evidence (Part A: QT over 𝔽₄ with h = 1 obtained nontrivially; Part B: non-separable double-cyclic code with k = 7 vs separable k = 6 shows coupling changes dimension) supports tractability only.**

---

## Gate summary

| Item | Already known in the audited setting? | Verdict |
|---|---|---|
| A. Dual characterization | Definitions yes; QT non-separable closed form no | Potentially new |
| B. Hull generators | No (boundary cases known) | Potentially new |
| C. Hull dimension formula | No (boundary cases known) | Potentially new |
| D. Prescribed hull | Partially (index-1 enumeration exists) | Potentially new, routine-risk |
| E. LCD/self-orthogonal | LCD untwisted known; twisted no | Potentially new |
| F. EAQECC from hulls | Generic translation known; additive route no | Potentially new (conditional on field-linearity) |
| G. New entanglement/distance guarantees | No | Conjectural, high-risk |
| H. Non-separable interaction | Phenomenon known, theory no | Potentially new |

**Rules compliance note:** A new ring/alphabet alone is NOT argued as novelty (strict rule 5) — every item above is anchored to a structural theorem (dual/hull/dimension/coupling), with reductions to named existing theorems as sanity conditions. No novelty is claimed as established; all "potential" statements are labeled unproven.

---

# PHASE 0B UPDATE (2026-12-22) — verdict revision after the 2025–2026 sweep

(Prior content preserved; items A–H stand for the Phase-0 scope.)

## Item D update (field QT + Galois + quantum)
**CLOSED — do not propose.** Shao–Gao–Mi–Shao (QIP 25(1):14, 2026) + Taki Eldin–Solé (FFA 109:102712) + Abdukhalikov–Verma (arXiv:2603.06309) cover Galois duals/hulls of QT/MT codes over fields, quantum applications, and the QT↔additive-constacyclic conversion.

## Item C update (mixed-alphabet non-separable κ-Galois axis)
**STILL OPEN** after the full sweep and zbMATH search (no located paper treats the combination). MathSciNet unsearched — honest limitation. The formulation is locked (PHASE_0B_CLEARANCE_REPORT.md §6.3) with framework 𝔄 = 𝔽_q×(𝔽_q+v𝔽_q), q = p^m, m ≥ 2 (ℤ₂ℤ₄ formally obstructed for Galois).

## Final Phase 0B gate verdict
**CONDITIONAL GO** (PHASE_0B_CLEARANCE_REPORT.md §6.4): novelty supported to the accessible-literature limit; two access-limited conditions remain (four paywalled PDFs: Li–Hou–Gao–Ma–Mi, Khan–Hossain–Islam, Prakash–Patel–Islam, Gao–Wu–Fu direct; MathSciNet query). Not a plain PASS — the strict rule "no novelty claim without full-text checking" is not fully satisfiable until those PDFs are read or documented inaccessible.

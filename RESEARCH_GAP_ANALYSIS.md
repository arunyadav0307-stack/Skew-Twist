# RESEARCH_GAP_ANALYSIS

**Proposal under test:** *Galois Hull Structure and EAQECC Constructions from Non-Separable Mixed-Alphabet Quasi-Twisted Codes.*
**Date:** 2026-12-22. Based on LITERATURE_AUDIT.md and THEOREM_COMPARISON.md.

## 1. Decomposition of the proposal into testable claims

| Ingredient | Status in literature | Key references |
|---|---|---|
| (a) QT codes | classical, well understood | — |
| (b) κ-Galois duality/hulls of QT over fields | **fully covered** | Taki Eldin–Solé 2026 (Thms 25, 28; QT ⊂ MT, stated explicitly) |
| (c) κ-Galois hulls of constacyclic over fields/rings | covered (index 1) | Cao 2021; Debnath et al. 2026; affine-algebra 2026; Entropy 28(4):407 2026 |
| (d) Euclidean hulls of non-separable mixed-alphabet cyclic/constacyclic (index 1) | covered | Zheng–Kong–Zhang 2026; Shukla et al. 2026 (ℤ_pℤ_p[v]); Hu–Liu 2025; Liu–Liu 2026 |
| (e) Euclidean hulls of non-separable double cyclic (index 2, ℤ₂-blocks) | covered incl. arbitrary lengths | Gao–Wu–Fu 2023; Shukla et al. arXiv:2611.13481 |
| (f) Galois LCD over mixed alphabets (hull = 0 point) | covered | Bajalan et al. 2023; Jose–Sharma 2024 |
| (g) Mixed-alphabet quantum codes (CSS/Construction X) | covered | Prakash–Patel–Islam 2025; Zheng–Kong–Zhang 2026; Hu–Liu; Liu–Liu |
| (h) QT + quantum Construction X over fields | covered | Ezerman et al. 2025 |
| (i) EAQECC from hull dimension (any code) | covered (once h known) | Galindo et al. 2019; Guenda–Jitman–Gulliver 2018 |
| **(j) κ-Galois hull structure of NON-SEPARABLE MIXED-ALPHABET QT (index ℓ ≥ 2)** | **not located** | — |
| **(k) EAQECC from (j) with entanglement reflecting non-separable coupling** | **not located** | — |

## 2. The candidate gap — precise statement

> For mixed-alphabet additive rings/alphabets A (e.g. ℤ₂ℤ₄ = ℤ₂×ℤ₄ as additive group, 𝔽_qℜ = {(a,d)}, ℤ_{p^m}×ℤ_{p^n}, 𝔽_q[u]/⟨u^e⟩×𝔽_q), and non-separable quasi-twisted codes of index ℓ ≥ 2 over A with multiplier λ:
> (i) define and characterize the κ-Galois dual (component-wise Frobenius + the natural pairing on A),
> (ii) obtain generator (matrix) representations and **exact dimension formulas** for the κ-Galois hull,
> (iii) characterize κ-Galois LCD and κ-Galois self-orthogonal such codes,
> (iv) construct EAQECCs whose parameters [[n,K,d;c]] follow from (ii) with c controlled by the hull and the non-separable coupling,
> (v) exhibit parameters not attainable by the separable/direct-sum specializations.

No located paper addresses (j)–(k). Evidence of absence is limited to search coverage (LITERATURE_AUDIT.md §11, §Coverage limitations) — **this is a search result, not a theorem**.

## 3. Why the gap is (plausibly) genuine, not a rename

1. **Non-separability changes hull formulas.** In Zheng–Kong–Zhang Theorem 7 the non-separable hull generators carry a **parity-dependent sign** absent in separable cases; Gao–Wu–Fu needed coprimality and Shukla et al. (2026) needed new machinery to remove it; Shukla et al. (AMC 2026) needed generating-function techniques for the non-separable dimensions. The coupling between alphabet components is not a direct sum of component hulls.
2. **Field GPM machinery does not transfer automatically.** Taki Eldin–Solé work over F[x] (a PID) with Hermite normal form and determinantal divisors. Mixed-alphabet rings (ℤ₄, ℤ₂×ℤ₄, 𝔽_q[u]/⟨u^e⟩) are not fields; for non-semisimple alphabets there is no CRT decomposition into fields, so their proof machinery cannot be applied verbatim. For semisimple alphabets (products of fields) the CRT splits components — but **non-separable codes are precisely those that do not respect the splitting**, so the interesting case escapes the direct-sum reduction.
3. **κ-Galois for additive mixed-alphabet codes is formalized only at the LCD point.** Bajalan et al. and Jose–Sharma set up h-Galois duals for mixed-alphabet codes but characterize only LCD/LCP. Hull-dimension theory there is open (to the audited literature).
4. **The quantum side has a real technical gate.** EAQECC formulas [[n, k−h, d; n−k−h]]_q assume F_q-linear codes (Guenda–Jitman–Gulliver; Galindo et al.). Mixed-alphabet codes are additive groups; one must pass through a Gray map (ℤ₂ℤ₄ → 𝔽₂², distance-preserving but **not** duality-preserving in general) or Construction X (Zheng–Kong–Zhang route) and track how the hull behaves under the map. This is exactly the caveat the audit protocol requires to be respected ("do not assume mixed-alphabet codes automatically yield field-linear quantum codes").

## 4. Failure modes that would close the gap (must be checked before Phase 1)

| # | Failure mode | Check |
|---|---|---|
| F1 | A 2025–2026 paper on "Galois hulls of (non-separable) QT/QC codes over ℤ_{p^m}ℤ_{p^n}" exists but was not surfaced | Full-text search on MathSciNet/zbMATH + targeted arXiv/Google Scholar queries "quasi-twisted" + "Galois hull" + ℤ₄/ℤ₂ℤ₄/additive |
| F2 | For the chosen alphabet A the κ-Galois hull theory reduces component-wise to Taki Eldin–Solé after CRT (i.e., every code of interest turns out separable under the chosen formalism) | Read Zheng–Kong–Zhang §structure + Gao–Wu–Fu definitions of non-separable; verify on a worked non-separable QT example that the hull is not a direct sum of component hulls |
| F3 | The κ-Galois dual of a mixed-alphabet QT code is ill-defined or trivially reduces to Euclidean/Hermitian duals | Formalize the pairing first (trace-based vs component-wise Frobenius; follows Bajalan et al. §2) |
| F4 | The EAQECC step is routine Gray-map + GJG and the "entanglement reflecting coupling" claim fails (c ends up = n−k−h of the binary image regardless of coupling) | Compute c two ways on pilot examples: (a) binary-image hull, (b) additive hull; compare |
| F5 | Khan–Hossain or the ℤ₄-double-cyclic/ℓ-ary QC literature already contains the structural results | Full-text audit of Khan–Hossain–Islam, Li–Mi, Shukla-arbitrary-lengths |

## 5. What remains missing in the literature (confirmed by this audit, subject to F1–F5)

1. Generator representations for κ-Galois hulls of non-separable mixed-alphabet QT codes (any ℓ ≥ 2).
2. Exact κ-Galois hull-dimension formulas with explicit non-separable coupling terms (analogue of Gao's lcm formula / Zheng's parity-sign formula at QT level with Galois duality).
3. κ-Galois LCD and self-orthogonality criteria in that setting (LCD point done for additive mixed alphabets — Bajalan/Jose–Sharma — but not for QT-twisted non-separable modules).
4. Prescribed κ-Galois hull dimensions there (known for MDS fields — Cao — and small dims index 1 — Debnath; open for QT mixed-alphabet).
5. EAQECC constructions from those hulls with a proved relation between entanglement c and the non-separable coupling, and parameter tables vs. Grassl's database.
6. Theory for non-coprime block lengths at QT index ≥ 2 over mixed alphabets (index-2 Euclidean ℤ₂ case solved only in 2026).

## 6. Near-miss papers that bound the gap from each side

- **Alphabet side:** Prakash–Patel–Islam 2025 (skew cyclic mixed alphabet + quantum, no hulls); Khan–Hossain 2026 (mixed-alphabet QC, asymptotics only).
- **Hull side:** Taki Eldin–Solé 2026 (Galois hulls, fields); Cao 2021 (Galois hulls, MDS).
- **Non-separability side:** Zheng–Kong–Zhang 2026; Shukla et al. 2026 (both index 1, Euclidean); Gao–Wu–Fu 2023 + Shukla et al. arXiv:2611.13481 (index 2, Euclidean).
- **Quantum side:** Ezerman et al. 2025 (QT + Construction X, fields).
The proposal sits in the intersection that **no single audited paper covers**, but every neighboring cell of the grid is populated — the field is moving fast (four near-miss papers appeared in 2026 alone). This raises both feasibility (techniques exist to combine) and scooping risk.

## 7. Recommended narrowed formulation (for Phase 1, if cleared)

Fix ONE concrete setting to keep the problem sharp, e.g.:

> **Non-separable quasi-twisted codes of index ℓ = 2 or 3 and coprime block lengths over the mixed-alphabet ring ℤ₂ℤ₄ (additive) or 𝔽_qℜ; κ-Galois duals via the Bajalan-type component-wise Frobenius pairing; (a) hull generator matrices and exact hull-dimension formulas; (b) κ-Galois LCD/self-orthogonal criteria; (c) EAQECCs via Gray map / Construction X with c expressed through the hull dimension and non-separable coupling; (d) at least one parameter family not obtainable from the separable specialization.**

This formulation is strictly more general than Gao–Wu–Fu (κ-Galois + ℤ₄ + ℓ ≥ 2 vs Euclidean + ℤ₂ + ℓ = 2) and strictly more general than Zheng–Kong–Zhang (QT + Galois vs constacyclic + Euclidean), and is not implied by Taki Eldin–Solé (mixed alphabet + non-separable vs field).

## 8. Verdict of the gap analysis

A candidate gap exists and is precisely statable (items j–k in §1). It is **not yet confirmed** because F1–F5 remain open and five critical neighbors are only partially audited. The gap analysis supports **CONDITIONAL GO** with a mandatory verification checklist (see PHASE_0_FINAL_REPORT.md §Checklist).

---

# PHASE 0B UPDATE (2026-12-22)

## Failure-mode status after the 2025–2026 sweep
- **F1 (field theory exists)** — CONFIRMED and WORSENED: Shao–Gao–Mi–Shao (QIP 25(1):14, 2026) treat Galois duals of 1-generator QT over fields + quantum codes; Taki Eldin–Solé treat κ-Galois hulls of ALL MT codes over fields. The field corner is closed; the gap survives only with the non-separable + mixed-alphabet components indispensable (§5.3 formulation stands, now locked).
- **F2 (ℓ = 1 known)** — CONFIRMED: Shukla et al. Discrete Math. 349 (2026) 115215; Liu–Liu (ℝ𝕄); Jose–Sharma (Galois LCD).
- **F3 (κ-Galois trivial on ℤ₂ℤ₄)** — CONFIRMED as a formal obstruction: x↦x^{2^κ} is not additive on ℤ₄ and trivial on ℤ₂. Genuine κ-Galois needs a field component of size ≥ p² ⇒ the ℤ₂ℤ₄ reading is rejected as primary setting; framework locked to 𝔄 = 𝔽_q×(𝔽_q+v𝔽_q), q = p^m, m ≥ 2 (PHASE_0B_CLEARANCE_REPORT.md §2).
- **F4 (quantum from mixed-alphabet codes)** — UNCHANGED; the hull-intertwinement lemma (clearance report P5/CT3) is the single proof obligation.
- **F5 (prescribed hulls routine)** — UNCHANGED; CT2 restricted to conditions/enumeration/impossibility ranges.

## New structural ingredient
Abdukhalikov–Verma (arXiv:2603.06309): QT ↔ additive constacyclic correspondence with trace-pairing ↔ Euclidean/symplectic duality — a verification channel for Task-3 duality claims.

## Worked non-separable example (§9 checklist item)
(b, l, a) = (1+x, 1, 1) over (r,s) = (3,5): admissible Gao normal form, genuinely non-separable (k = 7 < 8), hull dim = 1 — verified by brute force AND Gao Thm 3.3 (pilot_audit_results.txt). The pilot's "non-separable" example was mislabeled (set-separable; clearance report Task 4).

## Gap verdict update
The gap "κ-Galois hulls of non-separable mixed-alphabet λ-QT codes (index 2) + EAQECC" remains **open in the accessible literature** (28+ records, zbMATH searched; MathSciNet unsearched). Final decision: **CONDITIONAL GO** (PHASE_0B_CLEARANCE_REPORT.md §6.4).

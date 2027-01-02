# CT2 — PRIOR WORK COMPARISON

**Date:** 2026-12-22 · **Branch:** arena/acd50401-skew-twist. Standing caveats preserved: **Li–Hou–Gao–Ma–Mi 2025, Gao–Wu–Fu 2023, Khan–Hossain–Islam 2026, Prakash–Patel–Islam 2025 remain PARTIAL (paywalled); MathSciNet was never accessible.** No label below is upgraded. Correctness ≠ novelty. No novelty is claimed merely because the alphabet has a nilpotent coupling coordinate.

---

## 1. Result-by-result classification

| CT2 result | Classification | Basis |
|---|---|---|
| CT2-T1 (LCD ⟺ rank_F(Γ) = k) | **known consequence / reformulation** | rank–nullity applied to the Gram map of T0b; the field-code analogue (dim h = k − rank Gram) is classical. The only content beyond routine is the correct coupling-inclusive Γ for this alphabet and the regime-independence of the formula (T3b was stated for λ = ν). NOT claimed as a new theorem. |
| CT2-T2 (self-orth ⟺ Γ = 0) | **known consequence / reformulation** | elementary bilinearity; classical "self-orthogonal ⟺ Gram zero" shape. The structural add-ons are where the content lives. |
| CT2-T2 Lemma 2a (pure-v codes self-orthogonal) | **specialization** | a property of the v² = 0 coupling (v·W pairs to zero); trivial but alphabet-specific. |
| CT2-T2 Lemma 2b (field-S: self-orth ⟺ C ∈ {0, V}) | **specialization** of CT1's dichotomy (itself labelled new subject to the asterisk) | inherits CT1-T2's novelty status and its proof caveat. |
| CT2-T2 Lemma 2c (char-2 extra self-orthogonal codes) | **new observation (negative/boundary)** | not in any audited source; small, corrective scope. |
| CT2-T3 (self-dual ⟺ Γ = 0 ∧ 2k = 3n) | **known consequence** of the criterion + nondegeneracy | classical shape. |
| CT2-T3 nonexistence (field-S dichotomy regime; rank-1 family) | **specialization** (dichotomy) + **elementary** (dim bound) | follows from CT1-T2 / dim_F g·S ≤ n. |
| CT2-C1 (1-gen: LCD ⟺ W = Ann(g); coupling congruence family) | **extension** of C1 to criterion form | C1 is CT1 content (labelled new subject to asterisk); the LCD/self-orth restatement is a direct corollary; the rank-1 coupling congruence family for self-orthogonality is written out explicitly here. |
| CT2-D1 (field-S LCD ⟺ C ≠ A₀ × V) | **specialization** of the repaired T2b | inherits the asterisk and the proof caveat. |
| Split-S counterexamples + irreducibility repair of T2b/T2c/T0c | **new observation (corrective)** | the boundary "x^n − λ irreducible" is not stated in any audited source; this is a repair of our own CT1, not a claim about the literature. |

---

## 2. Comparison with the specific required sources

**Shukla et al. arXiv:2611.13481v2 (FULL text audited in Phase 0B):** Thm 2.3/2.5/3.3/3.6 and Cor 2.4/3.7 concern Euclidean hulls/LCD of double-cyclic (two block lengths) codes over ℤ₂-type alphabets with non-separable components; Thm 3.3 gives closed-form hull generators (B|0), (L|A) and dimension r + s − deg B − deg A (recorded in `CT1_PRIOR_WORK_COMPARISON.md`). Their Cor 3.7 (LCD criterion, as referenced in the Phase 2A task) is a degree/gcd-style criterion derived from that normal form — **for Euclidean duality on their alphabet**. CT2's rank-Γ criterion is the κ-Galois, mixed-alphabet counterpart; neither contains the other as far as the audited statements go. The normal-form degree formulas and the Gram-radical formula are different in kind (CT1 CE4 shows no degree formula exists in general for our setting). **No strict generalisation is claimed.**

**Shukla et al., AMC 20 (2026) 209–238 (open HTML, FULL):** hulls/LCD of codes over a related ring; Euclidean; no κ-Galois dual-number coupling. CT2 is a different axis. Classification of CT2 vs their theorems: different family; no direct consequence relation.

**Gao–Wu–Fu, FFA 88:102189 (2023) — PARTIAL:** Euclidean hulls over finite chain/ring alphabets per the audited abstract. Content beyond the abstract UNVERIFIED; **label stays PARTIAL**; no comparison upgrade.

**ℤ₂ℤ₄-additive cyclic hull results and ℤ₄ double-cyclic hull results (the Euclidean hull line of work; see `LITERATURE_AUDIT.md`):** standard LCD/self-orthogonality criteria in those settings are degree/gcd conditions or Gram conditions over the corresponding alphabets — the classical shape that CT2-T1/T2 reproduce in reformulated form for the dual-number κ-Galois setting. Where only abstracts/snippets were available the audits are PARTIAL and stay so.

**Galois LCD/self-orthogonality for QT and mixed-alphabet codes:** Takieldin–Solé (FFA 109:102712, PARTIAL–MEDIUM): κ-Galois hulls of MT codes over **fields**; no dual-number coupling; their LCD statements (as far as audited) are GPM/field-based. Shao–Gao–Mi–Shao (QIP 25(1):14, PARTIAL): hulls/LCD of QC-LDPC over fields. Neither covers 𝔄 = F × F[v]/⟨v²⟩.

---

## 3. What is genuinely new vs routine

- **Routine (honest):** the two Gram criteria (CT2-T1, T2) and the self-duality criterion. They are the correct statement of "compute the hull by linear algebra" for this alphabet. We do not oversell them.
- **Specializations with content:** the dichotomy-regime corollaries (LCD ⟺ C ≠ A₀ × V; self-orth ⟺ C ∈ {0, V}) — these are alphabet- and regime-specific shapes not present in the audited field/ring literature, but they inherit CT1-T2's novelty asterisk.
- **New observations:** the irreducibility boundary of the dichotomy (with explicit counterexamples and a census), the char-2 self-orthogonality mechanism, and the nonexistence results for self-duality in the tested scope. Corrective/scope-refining rather than headline theorems.

## 4. Asterisk

Novelty statements remain subject to: (i) four paywalled PDFs unresolved (Li–Hou–Gao–Ma–Mi; Gao–Wu–Fu; Khan–Hossain–Islam; Prakash–Patel–Islam); (ii) MathSciNet inaccessible. Nothing in Phase 2A obtained new full-text access; no label is upgraded.

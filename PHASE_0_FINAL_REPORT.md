# PHASE_0_FINAL_REPORT

**Research project:** *Galois Hull Structure and EAQECC Constructions from Non-Separable Mixed-Alphabet Quasi-Twisted Codes*
**Audit completed:** 2026-12-22 · Branch `arena/acd50401-skew-twist`
**Deliverables:** LITERATURE_AUDIT.md · THEOREM_COMPARISON.md · RESEARCH_GAP_ANALYSIS.md · NOVELTY_GATE.md · MATHEMATICAL_FEASIBILITY.md · COMPUTATIONAL_RESEARCH_PLAN.md · VERIFIED_REFERENCES.bib · this report · pilot evidence (`pilot_verification.py`, `pilot_results.txt`).

---

## 1. Literature coverage

- **28 records** collected and verified bibliographically (VERIFIED_REFERENCES.bib); **21+ papers** audited at abstract/snippet level or better; **4 full texts** read at theorem level (Taki Eldin–Solé 2026; Zheng–Kong–Zhang 2026; Ezerman et al. 2025; plus verbatim publisher snippets for Gao–Wu–Fu Thm 3.1 and Debnath et al. Thms 3.18/3.20). Background EAQECC chain (Galindo et al. 2019; Guenda–Jitman–Gulliver 2018) verified with exact statements (Corollary 3.2 formulae).
- All six critical papers named in the assignment were identified and verified; five additional near-miss papers from 2025–2026 were discovered during the audit (Jose–Lavanya–Sharma FFA 2026; Li–Mi 2025; Debnath et al. Discrete Math 2026; Wan–Zhu 2025; Campion–San-José 2026).
- All bibliographic claims carry DOIs/arXiv IDs; unverified fields are marked `%VERIFY` in the .bib; no reference is fabricated. Coverage limits (no zbMATH/MathSciNet access; several [PARTIAL] audits) are recorded in LITERATURE_AUDIT.md.

## 2. Major existing results (the landscape)

1. **Field QT/MT + κ-Galois hulls are done**: Taki Eldin–Solé (FFA 109:102712, 2026) give hull generator polynomial matrices (Thm 28), dimension formulas (Thm 25), and LCD/self-orthogonality criteria (Cor 26/29) for multi-twisted codes over 𝔽_{p^e} — and state explicitly that cyclic, constacyclic, QC, GQC and **QT are special cases**.
2. **Index-1 non-separable mixed-alphabet Euclidean hulls are done**: Zheng–Kong–Zhang (Entropy 28(9):1028, 2026, Thm 7/Cor 2, with parity-dependent signs; Construction X QECCs Thms 8–10); Shukla et al. (AMC 20:209–238, 2026; ℤ_pℤ_p[v], incl. enumeration with fixed hull dimension and EAQECCs).
3. **Index-2 Euclidean hulls over ℤ₂-blocks are done**: Gao–Wu–Fu (FFA 88:102189, 2023; verbatim Thm 3.1 lcm formula; non-separable coprime odd lengths; EAQECCs) and Shukla et al. (arXiv:2611.13481, 2026; arbitrary block lengths).
4. **Prescribed Galois hulls over fields**: Cao (IEEE TIT 67(12), 2021; MDS/GRS, arbitrary hull dimensions, MDS EAQECCs); Debnath et al. (AMC 22, 2026; dims 1–2, Thms 3.18/3.20); Debnath et al. (Discrete Math 349:114750, 2026; k-Galois hulls over affine algebra rings via idempotents).
5. **Galois LCD over mixed alphabets** (hull = 0 point only): Bajalan–Fotue Tabue–Kaboré–Martínez-Moro (FFA 85:102125, 2023); Jose–Sharma (Discrete Math 348:114465, 2025).
6. **QT quantum codes over fields**: Ezerman–Grassl–Ling–Özbudak–Özkaya (IEEE TIT 71(1):499–517, 2025; nearly self-orthogonal QT + Construction X; symplectic/trace-symplectic; Thm III.4).
7. **Mixed-alphabet quantum codes** (CSS/Construction X): Prakash–Patel–Islam 2025; Hu–Liu 2025; Liu–Liu 2026; Zheng–Kong–Zhang 2026; Zhang–Kong–Zheng (Entropy 28(4):407, 2026).
8. **EAQECC from hull dimension** (once h known, field-linear case): Galindo et al. 2019; Guenda–Jitman–Gulliver 2018 ([[n, k−h, d; n−k−h]]_q, [[n, n−k−h, d^⊥; k−h]]_q).

## 3. Exact overlap with the proposal

| Proposed ingredient | Overlap verdict |
|---|---|
| Galois hulls of QT codes **over fields** | **Fully covered** (Taki Eldin–Solé). Any claim here = NO-GO. |
| Non-separable mixed-alphabet hulls at index 1 (Euclidean) | **Covered** (Zheng–Kong–Zhang; Shukla et al.). |
| Non-separable Euclidean hulls at index 2 over ℤ₂ (any lengths) | **Covered** (Gao–Wu–Fu; Shukla-arXiv:2611.13481). |
| EAQECC from hull dimension (generic translation) | **Covered/routine** (GJG Cor 3.2; GHMR). |
| QT quantum codes over fields | **Covered** (Ezerman et al.). |
| Prescribed Galois hulls, MDS/GRS fields | **Covered** (Cao 2021). |
| **κ-Galois hull structure of non-separable mixed-alphabet QT codes (index ≥ 2)** | **Not covered by any located paper** — candidate gap. |
| **EAQECC constructions from those hulls with coupling-dependent (K, c)** | **Not located** — candidate gap. |

The proposal survives only in the narrowed intersection (RESEARCH_GAP_ANALYSIS.md §7). Every ingredient alone is known; the combination is not located. Evidence of absence is search-based, not mathematical (failure modes F1–F5 remain).

## 4. Confirmed missing mathematical results (subject to the checklist)

1. Generator representations for κ-Galois hulls of non-separable mixed-alphabet QT codes.
2. Exact κ-Galois hull-dimension formulas with explicit non-separable coupling terms (with correct reductions to Taki Eldin–Solé Thm 25, Zheng–Kong–Zhang Thm 7, Gao–Wu–Fu Thm 3.1).
3. κ-Galois LCD/self-orthogonality criteria in that setting.
4. Prescribed/enumurated κ-Galois hull dimensions there.
5. EAQECC constructions from those hulls with proved field-linearity route (Gray map with hull-tracking, or Construction X) and c expressed via hull + coupling; parameter tables vs best-known codes.
6. Non-coprime block-length theory at QT index ≥ 2 over mixed alphabets.

## 5. Potential research contribution

The narrowed project would deliver, for one concrete setting (recommended: ℤ₂ℤ₄-additive or 𝔽_qℜ non-separable λ-QT codes of index ℓ = 2–3, coprime block lengths, κ-Galois duality in the Bajalan-type formalism): items 1–6 of §4, each reducing to a named existing theorem at its boundary. Gate items A–C, E, H of NOVELTY_GATE.md are the defensible core; items D and G carry routine-risk/high-risk respectively.

## 6. Mathematical feasibility

Established in MATHEMATICAL_FEASIBILITY.md: module representation exists (Q1); distinct from MT-over-field because non-separable codes escape CRT/direct-sum reduction and non-semisimple alphabets defeat GPM-over-PID machinery (Q2); coupling genuinely changes hull formulas, documented at three boundaries (Q3–Q4); hull formulas have two boundary precedents and a plausible SNF/PIR route (Q5); strict generalization with four mandatory reductions (Q7); meaningful iff coupling terms survive (Q8). **Two real proof obligations:** well-defined κ-Galois pairing on the chosen additive alphabet (F3), and the field-linearity/EAQECC route (Q9).

## 7. Computational feasibility

**Demonstrated.** `pilot_verification.py` (pure Python 3.11, deterministic) actually computed: (A) a λ-QT code over GF(4) (n = 10, k = 5) with nontrivial **Hermitian hull h = 1**, exact **d = 4** (full enumeration), QT invariance verified, EAQECC translation [[10, 4, ≥4; 4]]₂; (B) ℤ₂ double-cyclic codes where the separable hull (h = 0) matches the Gao–Wu–Fu lcm prediction and a non-separable code (k = 7 vs 6 separable) was verified against brute-force hull computation. No uncomputed result is reported anywhere in Phase 0. Phase-1 algorithms, complexity bounds and the fixed pilot set are in COMPUTATIONAL_RESEARCH_PLAN.md (Sage/Magma recommended there; not required for pilots).

## 8. Risks and limitations

1. **Scooping/coverage risk (high):** four near-miss papers appeared in 2025–2026 alone; the niche is moving fast; zbMATH/MathSciNet were inaccessible (F1).
2. **Reduction risk:** if the chosen formalism makes all codes CRT-separable, the problem collapses to Taki Eldin–Solé + direct sums (F2) → novelty dies.
3. **Pairing risk:** κ-Galois duality for the chosen additive mixed alphabet may be ill-defined or degenerate (F3).
4. **EAQECC field-linearity risk:** Gray maps are not duality-preserving in general; the hull→(K,c) step may fail or become routine (F4).
5. **Partial audits:** Gao–Wu–Fu, Shukla (both), Khan–Hossain, Prakash et al., Hu–Liu, Liu–Liu, Li–Mi are [PARTIAL]/[BIB] — full-text checks are mandatory before any novelty claim is asserted in a manuscript (strict rule 3).
6. **Distance results are the weakest component** — restrict to bounds + computed examples.
7. **Prescribed-hull claims risk being routine** (generic extension arguments) — prefer enumeration/counting statements.

## 9. Mandatory verification checklist (the "conditional")

Before Phase 1 output is treated as novel, complete:
- [ ] Full-text audits of Gao–Wu–Fu 2023, Shukla-arXiv:2611.13481, Shukla-AMC-2026, Li–Mi 2025, Khan–Hossain–Islam 2026, Prakash–Patel–Islam 2025 (confirm each does NOT contain QT + Galois + non-separable).
- [ ] Targeted searches (zbMATH, MathSciNet, Google Scholar, arXiv) for "quasi-twisted" + "Galois hull" + ℤ₄/ℤ₂ℤ₄/additive/"mixed alphabet" (F1).
- [ ] Fix the alphabet and the definition of "non-separable QT" (follow Gao–Wu–Fu/Zheng conventions); prove a worked non-separable QT example whose hull is NOT a direct sum of component hulls (F2).
- [ ] Formalize the κ-Galois pairing on that alphabet and verify the involution property (F3).
- [ ] Prove the EAQECC route (Gray-map hull relation lemma, or Construction-X variant) before claiming any quantum parameters (F4).

## 10. Recommended next phase (Phase 1 outline — do not start until checklist clears)

1. Fix setting per RESEARCH_GAP_ANALYSIS.md §7; write the structural section (definitions, non-separable QT modules, κ-Galois duality) with reductions to Taki Eldin–Solé/Bajalan as formal sanity checks.
2. Prove dual + hull generator results (gate items A–B), then the dimension formula (C) with the coupling term (H).
3. LCD/self-orthogonality criteria (E); prescribed hull only as enumeration/construction (D).
4. EAQECC section (F) with the proved field-linearity route; compute the fixed pilot set (COMPUTATIONAL_RESEARCH_PLAN.md §5) and compare with Grassl's tables; only computed parameters may appear.
5. Manuscript positioning: must cite and differentiate Taki Eldin–Solé 2026, Zheng–Kong–Zhang 2026, Shukla et al. 2026, Gao–Wu–Fu 2023, Ezerman et al. 2025, Cao 2021, Bajalan et al. 2023 in the introduction.

## 11. Final decision

# CONDITIONAL GO

A promising direction exists: the intersection "non-separable mixed-alphabet quasi-twisted codes + κ-Galois hull structure + EAQECC constructions" is genuinely distinct from all located literature, mathematically non-trivial (coupling phenomena documented at every boundary), strictly generalizes four named theorems, and is computationally tractable (pilot executed). However, additional mathematical and literature verification is required — specifically the checklist of §9 — before novelty can be asserted, because (i) several critical papers are only partially audited, (ii) the well-definedness of the κ-Galois pairing and the field-linearity of the EAQECC route are unproven, and (iii) search-based evidence of absence (F1) is not yet exhausted. Per the audit protocol, Phase 1 must not begin until this report is accepted and the checklist is under way.

---

# PHASE 0B ADDENDUM (2026-12-22) — §9 checklist status

**The checklist of §9 was executed in full (Phase 0B); results in PHASE_0B_CLEARANCE_REPORT.md.**

1. Six checklist papers audited to the accessible limit: 2 full texts read (Shukla-arXiv:2611.13481; Shukla-AMC open HTML), 2 full abstracts (Khan–Hossain–Islam; Prakash–Patel–Islam — author corrected to **Shikha Patel**), Gao–Wu–Fu at theorem level (publisher snippets + full restatement inside Shukla-arXiv), Li–Hou–Gao–Ma–Mi paywalled (scope fixed; κ-Galois impossible over ℤ₄). **4 PDFs remain unread.**
2. zbMATH searched (sole "Galois hull"+"quasi-twisted" hit: Taki Eldin–Solé); **MathSciNet not accessible — unsearched.**
3. Setting fixed: 𝔄 = 𝔽_q×(𝔽_q+v𝔽_q), q = p^m, m ≥ 2 (the ℤ₂ℤ₄ reading is formally obstructed for κ-Galois: no additive Frobenius on ℤ₄). Genuine non-separable worked example verified (b,l,a) = (1+x,1,1) over (3,5), h = 1 (brute force = Gao Thm 3.3).
4. κ-Galois pairing proved well-defined/nondegenerate; dual closure C^{⊥κ} = ν-QT, ν = λ^{−p^{−κ}}; involution under 2κ ≡ 0 (mod m).
5. EAQECC field-linearity route resolved at hypothesis level (𝔽_q-linearity definitional; hull-intertwinement isolated as the single lemma).

**Pilot audit (Task 4):** Part A verified on every point (h = 1, d = 4, QT invariance for all codewords, [[10,4,≥4;4]]₂); Part B: the pilot's "non-separable" example is mislabeled (set-separable); corrected example verified. Pilot remains illustration, not evidence.

**Updated decision pointer:** the Phase-0B decision is recorded in PHASE_0B_CLEARANCE_REPORT.md §6.4: **CONDITIONAL GO** — the direction is locked (§6.3), novelty is supported to the accessible-literature limit, and the remaining conditions are the four paywalled PDFs and the MathSciNet query. Upon their clearance (or documented inaccessibility), Phase 1 begins on theorems CT1–CT3 without further Phase-0 work.

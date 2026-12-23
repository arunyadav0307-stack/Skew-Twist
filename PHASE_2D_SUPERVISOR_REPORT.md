# PHASE_2D_SUPERVISOR_REPORT

**Phase 2D — Supervisor-Guided Research Progress and Practical Finalization.** Date 2026-12-22. Branch `arena/acd50401-skew-twist`. Prepared for supervisor review. Deliverables of this phase: `PAPER_DEVELOPMENT_ROADMAP.md`, `PAPER_THEOREM_STATEMENTS_DRAFT.md`, `PHASE_2D_TARGETED_CHECK.py` + output, corrections S6 (applied in place with visible markers) and this report. No full manuscript was written, per the brief.

---

## 1. Current project status

Phases 0–2C are complete and preserved (0B/1A/1B/2A CONDITIONAL PASS; 2B PASS; 2C PASS with Candidate A certified [[6,5,2;1]]₉). Phase 2D inspected the repository and the original source paper (located in the author's Google Drive and unpacked to `source_paper/`: Yadav–Soni–Gupta–Pruthi, *Joint Code-Dimension and k-Galois-Hull Enumerators for Simple-Root Constacyclic Codes over Square-Free Affine Algebras*, elsarticle manuscript prepared for *Finite Fields and Their Applications*; full text read — setting, duality, enumeration, conclusions). The extension relationship is now precise and documented in `PAPER_DEVELOPMENT_ROADMAP.md` §0: the new paper replaces the source paper's square-free alphabet by the non-reduced mixed alphabet 𝔽_q × (𝔽_q + v𝔽_q), v² = 0, its simple-root constacyclic class by non-separable λ-QT codes of index 2, and supplies the hull-structure theory and EAQECC application — following exactly the two limitations the source paper's own conclusion names ("repeated-root settings are not covered"; "analogous enumerators over broader classes of finite non-chain algebras") and the quantum motivation of its introduction. The classical theory (Theorems A–E) and the quantum application (Theorems F–G, Example H) are proved and certified within their stated scopes; the claims register (established / computationally verified / plausible-unproved / unresolved) is in roadmap §7.

## 2. Does Phase 2C need critical correction?

**It needed exactly one — found, corrected, and re-verified in this phase; no further critical correction is required.** The targeted consistency check of the Candidate A arithmetic exposed a genuine mathematical error in the written record: `CT3_CANDIDATE_A_REAUDIT.md` §2 and `CT3_CANDIDATE_CONSTRUCTIONS.md` (Phase 2B) state "φ₃(g,g) = 2+2 = 4" and "Ω(g,g) = 2+2+4 = 8 = −1 in 𝔽₉" — that is ℤ/9-arithmetic, false in 𝔽₉ (characteristic 3). **True values: φ₃(g,g) = 2+2 = 1, Ω(g,g) = 2+2+1 = 2 = −1 ≠ 0.** Root cause: hand arithmetic in ℤ/9 instead of 𝔽₉ (the recorded trap "F₉ ≠ Z/9"). **No certified parameter changes** (rank [[2]] = rank [[8]] = 1; c = 1, K = 5, d_Q = 2 all stand; the verification script computed true 𝔽₉ throughout). Corrections applied as S6 in `CT3_QUANTUM_DIMENSION_DERIVATION.md` §4 with visible dated markers in both affected files (originals preserved; git history retains the pre-correction text). Minimum necessary tests re-run: `CT3_PHASE2C_REAUDIT.py` reproduces 5/5 PASS (twice, before and after the corrections), and the new `PHASE_2D_TARGETED_CHECK.py` (independent 𝔽₉ implementation, separate code path) confirms the corrected values, all five K-routes, d_Q = 2 by full dual enumeration, BDH saturation, the Candidate B values, and the S1-corrected 𝔽₄ example. One noncritical imprecision was recorded at the same time (the phrase "Ω(e_i,g) = g_i = 1" is 2 in the d⁰-block; the needed nonvanishing holds for every i — distance proof unaffected). No other inconsistency was found.

## 3. Is Candidate A usable as the paper's worked example?

**Yes — accepted.** [[6,5,2;1]]₉ is internally consistent and certified: k_E = 1, Γ_Ω = [[2]], c = 1, rad_Ω = 0, K = 5 by five independent computations (including the Wilde–Brun Thm 1 form, derived before the candidate's value was consulted), d_Q = 2 exact (weight-1 exclusion + 59,049-vector enumeration), maximally entangled (K + c = N), strictly entanglement-assisted (unassisted bound violated), MDS-EAQECC (BDH saturated in the established regime). The one false intermediate value in its narrative is corrected (§2 above) and affects no parameter. Candidate B [[6,4,1]]₉ remains usable as the certified distance-trap example, and the 𝔽₉, n = 1 strictness example as the hull-vs-entanglement example. Both candidates keep their honest label: **applications** of the standard Euclidean EA conversion with the conversion's hypotheses proved for this input — not new construction theorems.

## 4. The paper's central proposed contribution

A complete and correct κ-Galois duality and hull-structure theory for non-separable quasi-twisted codes over the non-reduced mixed alphabet 𝔽_q × (𝔽_q + v𝔽_q), v² = 0 — the regime where the source paper's square-free factor-selection machinery provably fails and the naive field-style transport of the dual is false — with (i) the correct coupling-inclusive pairing transport and hull = radical theory (regime-independent dimension formula k − rank Γ and effective hull generators), (ii) the regime classification with sharp counterexamples at the irreducibility boundary and the LCD/self-orthogonality criteria, and (iii) the entanglement-assisted quantum application in which the coupling term governs both hull structure and entanglement consumption (with the A-hull vs Ω-radical "entanglement trap" and certified EAQECCs including [[6,5,2;1]]₉). Novelty is claimed only to the extent of the Phase 0/0B search-based non-location, with the standing asterisk (4 paywalled PARTIAL + MathSciNet) and the explicit non-claims recorded in roadmap §2 (alphabet alone not novel; criteria presented as criteria; conversion standard).

## 5. Next concrete research task

Produce `MAIN_THEOREMS_DRAFT.md`: paper-ready statements with complete proofs of Theorems A–G and Proposition E (assembled from the audited phase files, proof-dependency map included), and close — or explicitly scope — the single recorded open proof sub-step: the general Regime-A case of the trivial-hull dichotomy (Theorem D(b)). The same file proves the four reduction sanity-check propositions (field corner; ℓ = 1, κ = 0 corner; separable ℤ₂ corner; hull = 0 corner). No new literature audit, no new search campaign, no manuscript prose. Full specification: roadmap §9.

## 6. Genuine blockers or author decisions needed

**No mathematical blocker exists** (after the S6 correction, no unresolved critical issue). Genuine items for the author/supervisor:
1. **Proof-scope decision for Theorem D(b)** (can be taken during the next task, flagged here for awareness): complete the general Regime-A proof sub-step, or publish the dichotomy in the proved scope (n = 1, 1-generator) with the general case as a computationally supported conjecture. Recommendation: attempt the proof first; scope down if it resists.
2. **Target venue and authorship for the new paper:** same journal as the source (*Finite Fields and Their Applications*, framed as a companion/extension) or a different venue; the author list; and the citation of the source paper, whose journal status is TBD in the retrieved package. Recommendation: decide after `MAIN_THEOREMS_DRAFT.md` exists, when the paper's final scope is fixed.
3. **Scope confirmation (recommendation already in roadmap §8.7):** the joint enumerator over non-reduced non-chain alphabets is deferred to a sequel — the present paper supplies its structural prerequisite only. If the supervisor prefers the enumerator inside this paper, that is a scope expansion requiring a new phase plan (not recommended under the "reasonably scoped" instruction).
4. Standing literature asterisk (4 paywalled + MathSciNet): affects novelty wording only; full-text access, if the author can obtain the four PDFs through institutional access, would allow the asterisk to be reduced before submission.

## 7. Git commit details

All work was committed to branch `arena/acd50401-skew-twist` and **pushed successfully to origin** (`git push origin arena/acd50401-skew-twist`, exit 0; GitHub confirmed creation of the branch on `arunyadav0307-stack/Skew-Twist`). Five commits, all earlier phase files preserved (nothing deleted or overwritten; the two Phase 2C/2B files carrying correction S6 were edited in place with visible dated markers, and their pre-correction text remains in git history):

| Commit | Content |
|---|---|
| `5cc9c48` | Phase 0/0B: literature audit, gap analysis, novelty gate, feasibility, computational plan, pilot verification |
| `5731a13` | Phase 1A/1B: definitions lock, Lemma (E), CT1 theorem + full proof, independent verification, hostile checks |
| `9338a19` | Phase 2A/2B: CT2 criteria, CT1 amendments + repair register, CT3 feasibility and candidate constructions |
| `696e46c` | Phase 2C: parameter convention lock, quantum dimension derivation, Candidate A certification [[6,5,2;1]]₉, re-audit 5/5 |
| `04f4220` | Phase 2D: source paper unpacked, correction S6, targeted independent check, paper-development roadmap, theorem statements, this report |

Working-tree status at the time of this report: **clean** (`git status --short` empty after the final commit). The raw Google Drive download remains on disk in `google_drive/` but is git-ignored (the unpacked original source paper is committed in `source_paper/`).

## 8. Gate

**PROCEED.** The Phase 2C certification stands after one recorded, verified correction (S6); Candidate A is accepted as the paper's worked example; the source paper has been read and the extension relationship is documented against its full text; the paper-development roadmap, paper-ready theorem statements, and claims register are saved in the repository; the single next research task is specified. No condition blocks the next task; the items in §6 are author/supervisor decisions that do not gate mathematical progress. This PROCEED authorizes the next phase only — theorem consolidation and the D(b) sub-step — and not manuscript writing or submission.

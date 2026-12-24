# NEXT_RESEARCH_AND_WRITING_PLAN

**Phase 2E deliverable — what to do next, concretely, to reach a submittable manuscript.** Date 2026-12-22. Branch `arena/acd50401-skew-twist`. Scope of this plan (per the Phase 2E brief): manuscript gaps, organizing the proofs, the main construction/examples, section-by-section preparation. No broad audit, no new verification campaign, no full manuscript in this phase. The guiding decision: **the mathematics the paper needs is proved; the remaining work is assembly, checking, and writing — not new theory.**

---

## 0. What Phase 2E closed (so the next phase starts from here)

- The single open proof obligation (R-T0c, the general Regime-A case of the dichotomy) is **closed by proof** (Theorem D of `MAIN_THEOREMS_DRAFT.md`), in a stronger form than planned (no ν ≠ λ hypothesis needed in Regime A).
- All known false statements in the phase files carry visible dated correction markers (S7, S8, W5; register addendum in `CT1_REPAIR_REGISTER.md`); the consolidated package contains no false statement.
- The theorem package exists in paper-ready form with complete proofs (`MAIN_THEOREMS_DRAFT.md`), the paper's logical arc exists (`PAPER_LOGICAL_STRUCTURE.md`), and the contribution/novelty wording exists with its required caution (`CONTRIBUTION_AND_NOVELTY_STATEMENT.md`).

**No mathematical blocker remains.** The items below are editorial and organizational.

## 1. Remaining gaps before manuscript writing can start (small, scoped)

1. **One consolidated reproducibility script** (roadmap §6.2): a single `verify_all.py`-style script that regenerates every number and printed example of the paper from the locked definitions — Candidate A values (φ₁ = 2, φ₂ = 2, φ₃ = 1, Ω = 2, c = 1, K = 5, d_Q = 2), Candidate B ([[6,4,1]]₉), the strictness example (𝔽₉, n = 1, span{(0|1+v)}), the smallest counterexample of Theorem A(c), and the Regime-A sanity sample. This is *assembly of existing checks* (`CT3_PHASE2C_REAUDIT.py`, `PHASE_2D_TARGETED_CHECK.py`, `PHASE_2E_ADJUDICATION.py` sections (E)/(F), `phase1b_hostile_checks.py`), not new searching. Standard: the source paper ships `verify_all.py` + tables; we match it. **Effort: one focused task.**
2. **Print-check pass** (roadmap §6.3): every field-arithmetic value destined for the manuscript machine-checked against the harnesses before it is typed into the manuscript — the S6 episode (ℤ/9-arithmetic that produced false printed values) is the documented reason. The script of item 1 does this mechanically. **Effort: folded into item 1.**
3. **Reference pass** (roadmap §6.4): convert the citation pins in `VERIFIED_REFERENCES.bib` + `LITERATURE_AUDIT.md` into the manuscript bibliography; keep every PARTIAL/PARTIAL–MEDIUM label in the novelty wording; the four paywalled sources stay PARTIAL unless the authors themselves obtain the full texts (author action, not agent action). The source paper's own citation entry (journal status of the elsarticle) must be confirmed by the authors. **Effort: one focused task + one author decision.**
4. **Author decisions** (roadmap §7d.4, unchanged): target venue (companion/extension to the same journal as the source — FFA — or elsewhere), authorship list, and the exact citation of the source paper. None of these blocks manuscript preparation; they block only submission.
5. **One optional mathematical loose end (only if the authors want the clause):** verify or drop the historical double-dual statement "(C^{⊥κ})^{⊥κ} = C^{σ_{2κ}}-twisted". Current status: flagged, unused by the package. Recommendation: **drop it from the paper** (it contributes nothing to the arc); verifying it would be a small computation but is not needed for any theorem in the package. Do not expand into it.

## 2. Organizing the proofs for the manuscript

- **Proof sources:** every proof in `MAIN_THEOREMS_DRAFT.md` is written to be liftable into manuscript prose directly. The dependency map (its §11) is the ordering guide: A → B → C → D → E → F → G → H, with R1–R4 placed in §2 (setup) and the counterexamples in §4.
- **What goes in the main text:** Theorems A–D and Proposition E statements with proofs (D's proof in full — it is the paper's centerpiece and is short); Theorems F–G statements with the full hypothesis verification compressed to a paragraph plus the master-formula table of `CT3_QUANTUM_DIMENSION_DERIVATION.md` §5 (the four literature input conventions reconciled); Example H fully worked (Candidate A) with the derivations shown step by step.
- **What goes to an appendix or the repository:** the correction register (S1–S8, W5, R-T0c) as a brief "verification and corrections" appendix or supplementary note (transparency, one page); the harness inventory and census tables (as a reproducibility section or supplementary material); the literature-audit labels (in the bibliography notes).
- **What must NOT reappear in the manuscript:** the withdrawn Lemma (†) routes; the false (T1) identity in its old form; the ℤ/9-arithmetic values; the old Regime-A conjecture label; the "W is an S-submodule" clause. The consolidated package is the single source for all manuscript statements — drafting must quote from `MAIN_THEOREMS_DRAFT.md`, not from the older phase files.

## 3. Main construction and examples (paper §6) — preparation notes

1. **Candidate A is the paper's flagship example.** Prepare it as a fully worked, self-contained computation: the code, its generator, the three forms on the generator, Ω, Γ_Ω, c, K (shown by the master formula), d_Q with the weight-1 exclusion and the realizing vector, the Singleton-regime check, and the resulting MDS-EAQECC statement — with every number produced by the consolidated script of §1.1.
2. **Candidate B as the negative-result companion:** the distance trap, stated as the proved pure-v family proposition plus the certified instance; this is what justifies the paper's rule that no distance is inferred through the Gray map (Theorem A(c) is the anchor).
3. **The strictness example** (h_A = 0 ⊊ rad_Ω = C) as the one-line proof that the coupling term changes the entanglement count, not just the hull — place it in §5 next to Theorem F, with the certified strictness family (9 codes / 72 generator vectors, correction S9) as a remark.
4. **Do not add new examples.** Two codes and one strictness example are the budgeted set (Phase 2B rule: at most two candidate quantum constructions — respected). Resist the temptation to compute more codes; the paper needs the arc, not a table.

## 4. Section-by-section writing plan (per roadmap §8's seven sections)

| § | Content (items of `PAPER_LOGICAL_STRUCTURE.md`) | Sources | Notes / risks |
|---|---|---|---|
| 1 Introduction | Items 1, 10 | `PAPER_LOGICAL_STRUCTURE.md`, `CONTRIBUTION_AND_NOVELTY_STATEMENT.md` §1, source paper's intro/conclusion (quotations ready) | Quote the source paper's two limitations and closing suggestion verbatim; include the novelty sentence with the asterisk in §1 or §7 |
| 2 Preliminaries and setting | Items 2, 10 (R1–R4) | `MAIN_THEOREMS_DRAFT.md` §1, Thm A(a), R1–R4 | Keep R1–R4 short (half a page total); they are sanity checks, not the contribution |
| 3 Duality and hull structure | Items 3, 4 | Thms A, B, C | Include the naive-transport counterexample explicitly — it is short and is the paper's first sharp statement |
| 4 Regimes, boundaries, criteria | Items 5, 6, 7 | Thm D (full proof), Prop E, R3–R4, CT2-C4 | Centerpiece. The counterexamples must be stated with exact coordinates (they are recorded in the register). Do not reintroduce any ν ≠ λ hypothesis |
| 5 EAQECCs from mixed-alphabet λ-QT codes | Item 8 | Thms F, G; `CT3_QUANTUM_DIMENSION_DERIVATION.md`; `CT3_SINGLETON_CHECK.md` | Label the conversion as an application everywhere; state κ = 0 scope in the section's first paragraph |
| 6 Examples and certification | Item 9 | Example H + §3 above | Every printed number from the consolidated script; say "certified" where certified and "proved" where proved |
| 7 Conclusion and scope | Item 11 | `MAIN_THEOREMS_DRAFT.md` §12; roadmap §7 | Non-claims listed explicitly; the deferred-enumerator outlook phrased as future work answering the source paper's suggestion |

**Estimated drafting order (matches dependencies):** §2 → §3 → §4 → §5 → §6 → §7 → §1 last (introduction written against the finished body). The full manuscript is the phase AFTER the next one; the next phase produces sections 2–4 in draft prose plus the consolidated script, i.e. the mathematical core on paper.

## 5. What the next phase must NOT do (standing constraints, restated)

- No new literature audit; no novelty upgrades without full-text access; the asterisk stays.
- No new verification campaign; the existing harnesses plus the one consolidated script are the complete computational footprint.
- No attempt at joint enumerators over non-reduced alphabets, no κ ≠ 0 quantum layer, no Regime-C theory, no isometry-class counting — each is future work named in §7 of the paper, not next-phase work.
- No modification of the alphabet, code definition, QT action, or pairing (any such change would require separate audit — and none is needed).
- No silent edits to phase files; corrections only as visible dated markers.

## 6. Gate position

The project is ready for manuscript-core drafting: theorems proved and consolidated, structure fixed, contribution statement written, corrections visible. Recommended next phase: **"Phase 3 — manuscript core"**: (i) consolidated reproducibility script + print-check pass; (ii) draft prose for §2–§4 from `MAIN_THEOREMS_DRAFT.md`; (iii) reference pass into the manuscript bibliography. Author decisions on venue/authorship proceed in parallel and gate only the submission, not the drafting.

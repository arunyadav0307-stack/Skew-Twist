# Phase 5 — Focused Supervisor Review

Date: 2026-12-24 (UTC). Branch: `arena/acd50401-skew-twist`. Base at review start: `6acef9d` (= origin).
Scope of this phase, as commissioned: (1) actual-file inspection, (2) authorship/front-matter review, (3) focused mathematical review of the main contributions, (4) novelty and literature positioning, (5) submission-readiness review; then a corrected manuscript (only where warranted), the three Phase 5 documents, classification, git, report. **No Phase 6 was begun and no new mathematical claims were added.**

Files actually inspected in this phase (not merely the Phase 4 reports): `main_research_paper.tex` (all 1,454 lines at review start, then the regenerated 1,453-line corrected version), `main_research_paper.pdf` (26 pp), `PHASE_4_SUPERVISOR_REPORT.md`, `REFERENCE_AUDIT_PHASE4.md`, `PHASE_4_COMPILATION_LOG.txt`, `manuscript_core_sections_2-4.tex`, `MAIN_THEOREMS_DRAFT.md`, `CT2_FULL_PROOFS.md`, `verify_all.py`, `build/assemble.py`, `build/intro.tex`, `build/conclusion.tex`, `build/bib.tex`, `source_paper/` (class/bst), `toolchain/texlivejs/` (local TeX toolchain), plus independent Python recomputations run in this phase (𝔽₂₇ and 𝔽₉ arithmetic, exact finite enumerations — described below).

---

## 1. Outcome in one paragraph

The mathematical core of the manuscript is sound, but the focused review found **one genuine, systematic mathematical defect** in the κ-general statements of the hull theory (§3), inherited by one criterion in §3 and by the abstract/intro/conclusion wording, plus two smaller proof-level defects (Theorem 3.5(a)'s proof, one step of Proposition 4.1's proof) and one front-matter issue (author block). The defect was located, exactly characterized, demonstrated by explicit counterexamples, repaired at statement/proof level (every κ, correct forms proved and checked on the same counterexamples), propagated through abstract/intro/conclusion, compiled to a clean 26-page PDF, and documented with dated notes in the three historical proof files. Classification: **MINOR CORRECTIONS** — corrections were genuinely warranted and have been made and verified; no part of the framework is broken beyond the repaired statements, no worked example or printed numerical value changed, and §4 (explicitly κ = 0) was verified correct throughout.

---

## 2. Authorship and front matter (commission item 2)

**Found (Phase 4 manuscript):** `\author[inst1]{arunyadav0307-stack\corref{cor1}}`, `\cortext[cor1]{GitHub repository owner; full name and contact to be supplied at submission}`, `\ead{[to be supplied]}`, `\affiliation[inst1]{… [Affiliation, city, country to be supplied] …}`, `pdfauthor={arunyadav0307-stack}`, and `\journal{Finite Fields and Their Applications}`.

**Judgment:** the GitHub handle in the `\author` field is **not** a correct authorship entry — a GitHub account name cannot be assumed to be an author name. It was replaced.

**Now in the corrected manuscript (transparent placeholders, no invented facts):**
- `\author[inst1]{[Author name(s) to be supplied and confirmed by the author team]\corref{cor1}}`
- `\cortext[cor1]{Corresponding author and email to be supplied by the author team}` (the non-standard `\ead{[to be supplied]}` was removed; the corresponding-author line is carried by `\cortext`)
- `\affiliation[inst1]{[Department/Institution], [City], [State/Region], [Country]}` (no institution, city or country was invented)
- `pdfauthor={[Author name(s) to be supplied and confirmed by the author team]}`; `pdftitle` now matches the document title exactly (the earlier PDF-metadata string had diverged, containing a "non-separable" phrase the title does not carry).
- `\journal{Finite Fields and Their Applications}` is **kept unchanged** and listed as an author-side decision in `AUTHOR_CONFIRMATION_ITEMS.md` — the journal choice is the authors', not the reviewer's.

YSGP (the source manuscript's original author block, preserved in the source archive) was **not touched or cited** anywhere in the assembled manuscript; the YSGP *mathematical* citations that legitimately occur in the text (e.g. in the historical source) remain as audited in `REFERENCE_AUDIT_PHASE4.md`.

No author order, email, funding, contribution statement or ORCID was invented anywhere.

---

## 3. Focused mathematical review (commission item 3)

Method: every main statement was re-derived by hand from the definitions in the manuscript itself (Definition 2.1 pairing, (3.1) hull identity, the Gram data Γ₁,Γ₂,Γ₃, the coupling term φ₃, the ω-Gram in §4); finite-object claims were additionally checked by independent recomputation in this phase (new code, not the earlier `verify_all.py`): full 𝔽₂₇ = 𝔽₃[w]/⟨w³−w+1⟩ and 𝔽₉ = 𝔽₃[t]/⟨t²+1⟩ arithmetic built from scratch, exact vector enumerations, rank computations. Verdict labels are exactly the four commissioned ones; "PROOF VERIFIED" is asserted only where the written proof was re-derived line by line (Python checks were used as corroboration of finite objects, never as a substitute).

### 3.1 The one substantive defect (κ-Galois slot symmetry)

**Statement of the defect.** In the κ-Galois pairing the automorphism σ acts on the **right** slot: ⟨x,y⟩_κ = Σᵢ ⟨xᵢ,yᵢ⟩_σ with ⟨a,b⟩_σ = ⟨a,b^σ⟩-type right-slot σ-twist. The manuscript's displayed identity (3.1) writes the hull as {x ∈ C : φᵢ(x, c) = 0 ∀c ∈ C, i = 1,2,3} — hull element in the **left** slot — and states Rad ΦC as ∩ᵢ{z : φᵢ(z, ΦC) = 0}, likewise left-slot. A later step exchanges the two slots. That exchange is valid **iff σ² = id** (equivalently m | 2κ; in particular for κ = 0), because (φᵢ(u,v))^σ = φᵢ(v,u) holds precisely then. For σ² ≠ id the two slots are genuinely different. Correct for **every** κ (proved here and checked below):

- h_κ(C) = C ∩ C^{⊥_κ} = {x ∈ C : φᵢ(Φc, Φx) = 0 ∀c ∈ C} (right slot);
- Rad ΦC (right radical) = ∩ᵢ{z ∈ ΦC : φᵢ(ΦC, z) = 0};
- with the coupling-inclusive matrix Γ̃ = (Γ₁ᵀ | Γ₂ᵀ | Γ₃ᵀ) and (Γ̃)_{(i,b),a} = (Γᵢ)_{ba}: dim_𝔽 h = k − rank_𝔽 Γ̃, and Φ(h) = {Σ t_a b_a : t^σ·Γ̃ = 0}.

For σ² = id one has Γ̃ = Γ^σ entrywise, hence equal ranks and t^σ·Γ̃ = 0 ⟺ t·Γ = 0, and **every printed form is correct** — this covers κ = 0, every worked example of the manuscript, and all computations in `verify_all.py` (which is κ = 0 throughout; its 30/30 record is untouched, no printed numerical value changed).

**Explicit counterexample (within the manuscript's own λ-QT class, refuting (3.1) and Theorem 3.5(b) as printed).**
𝔽₂₇ = 𝔽₃[w]/⟨w³ − w + 1⟩, κ = 1 (σ : x ↦ x³, σ² : x ↦ x⁹ ≠ id, σ³ = id), n = 2, λ = r² with r = w², λ = 2w + w² = (0,2,1) in basis (1,w,w²); S = 𝔽₂₇[x]/⟨x² − λ⟩ (split). Idempotent e = (2 + 0w + 0w²) + (1 + 2w + 2w²)x ∈ S, u = (w², 1 + w + 2w²) ∈ 𝔽₂₇², with ⟨e,u⟩_σ = 0 but ⟨u,e⟩_σ = 2w + 2w² ≠ 0 (the slot asymmetry itself). C = S·(0|e|0) + S·(0|0|u) is T_λ-invariant (λ-QT — verified explicitly), dim_𝔽 C = 3, |C| = 19683. Then: the true hull h = C ∩ C^{⊥_κ} has 27 elements (dim 1); the printed left-slot set L = {x ∈ C : φᵢ(x,C) = 0 ∀i} also has 27 elements (dim 1) but **h ≠ L** — (3.1) is false as printed; the printed generator set {Σt_a b_a : t·Γ = 0} (27 elements) ≠ Φ(h) — Theorem 3.5(b) is false as printed. The repaired forms {x ∈ C : φᵢ(C,x) = 0} and {Σt_a b_a : t^σ·Γ̃ = 0} reproduce h exactly. (All facts recomputed in this phase with fresh 𝔽₂₇ code.)

A second, non-λ-QT example (𝔽₂₇, κ = 1, C = span{(0,w,0),(0,0,u)}, ⟨w,u⟩_σ = 0 ≠ ⟨u,w⟩_σ) gives dim h = 1 while k − rank Γ = 0 (k = 2, rank Γ = 2, rank Γ̃ = 1): the printed dimension formula dim h = k − rank Γ is false for general 𝔽-linear codes when σ² ≠ id. For the λ-QT class specifically, the *statement* of Theorem 3.5(a) held on the λ-QT counterexample above (both sides 1), but its printed proof is invalid for σ² ≠ id (it invokes the false (3.1) step); whether the printed statement holds for **all** λ-QT codes when σ² ≠ id is **NOT ESTABLISHED** and is not claimed in either direction.

**Scope of unaffected results (verified, not assumed):** everything with σ² = id — κ = 0 in particular — is untouched: all of §2 (Lemmas 2.2, 2.5, Propositions 2.4, 3.2, Lemma 3.1), Theorem 3.9, Corollary 3.10, Proposition 3.11, Proposition 3.12(b)–(d), all of §4 (explicitly κ = 0), the Regime-A theorems for every κ (Theorem 3.9's proof uses the correct right-slot form throughout), the EAQECC parameters, both worked examples, and every printed number.

### 3.2 Per-theorem verdicts

| Statement | Verdict | Basis / issue |
|---|---|---|
| Lemma 2.2 (pairing well defined, nondegenerate) | **PROOF VERIFIED** | re-derived from Def 2.1; correct for every κ |
| Proposition 2.4 (module representation of λ-QT codes) | **PROOF VERIFIED** | re-derived; no freeness assumed where none used |
| Lemma 2.5 (coupling expansion of the three forms) | **PROOF VERIFIED** | expansion re-derived; correct for every κ |
| Lemma 3.1 (shift adjoint; dual closed under T_λ) | **PROOF VERIFIED** | right-slot σ-semilinearity used correctly in the written proof |
| Proposition 3.2 (naive transport of field duality false) | **PROOF VERIFIED** | n = 1 explicit code re-checked; cosmetic wording only, no defect |
| Theorem 3.3 (hull = radical identity (3.1); 𝔽-linearity; total κ-isotropy) | **COUNTEREXAMPLE** (to (3.1) and Rad as printed, for σ² ≠ id) | explicit λ-QT counterexample above; first equality h = C∩C^{⊥_κ}, 𝔽-linearity, total κ-isotropy: PROOF VERIFIED. **Corrected** in the manuscript to the right-radical form, true for every κ |
| Lemma 3.4 (dim C^{⊥_κ} = 3n − k) | **PROOF VERIFIED** | rank–nullity on the nondegenerate pairing; correct for every κ |
| Theorem 3.5(a) (dim h = k − rank Γ) | **PROOF GAP** | printed proof invokes the false (3.1) slot step (valid only σ² = id); statement correct for σ² = id; general truth for λ-QT at σ² ≠ id NOT ESTABLISHED. **Corrected**: statement now dim h = k − rank Γ̃ for every κ, with a new complete proof (verified) |
| Theorem 3.5(b) (hull generators t·Γ = 0) | **COUNTEREXAMPLE** (as printed, for σ² ≠ id) | same explicit λ-QT counterexample. **Corrected** to t^σ·Γ̃ = 0, true for every κ, proof verified |
| Theorem 3.9 (Regime-A structure: coordinate dual, {0,V} hull dichotomy, bi-invariance) | **PROOF VERIFIED** | re-derived end to end; right-slot form used correctly; correct for every κ |
| Corollary 3.10 (LCD / self-orthogonality / self-duality in Regime A) | **PROOF VERIFIED** | follows from Thm 3.9; correct for every κ |
| Proposition 3.11 (sharpness; explicit Regime-B codes incl. non-separable k=3 counterexample C₂) | **PROOF VERIFIED** | existential statements about explicit finite objects; C₂'s decisive facts independently recomputed here with fresh 𝔽₉ code: dim C₂ = 3, e₁/e₂ nontrivial orthogonal idempotents of S, h(C₂) = v·e₂S of dim 1, C₂ non-separable — all confirmed; CRT/hand computation consistent |
| Proposition 3.12(a) (LCD ⟺ rank Γ = k) | **PROOF GAP** as printed (inherits 3.5(a); correct for σ² = id) | **Corrected**: rank Γ̃ = k for every κ, with the σ² = id reduction stated; proof now cites the corrected Thm 3.5(a) |
| Proposition 3.12(b),(c),(d) (basis/data consequences, self-dual Gram condition) | **PROOF VERIFIED** | re-derived; correct for every κ; (b)'s printed proof mis-cited its justification ("by Theorem 3.5") where the coupling expansion is what is used — citation corrected to Lemma 3.1 (edit E10) |
| Proposition 4.1 (Ω nondegenerate) | **PROOF VERIFIED** | statement true, proof complete after repair: the printed second substitution dropped the ⟨x²,y²⟩ term (a locally invalid inference); the three substitutions do prove nondegeneracy in the order x¹ = x² = x³ = 0 — **reordered in the manuscript** (edit E13) |
| Proposition 4.2 (classical hull inside Ω-radical; strictness example) | **PROOF VERIFIED** | κ = 0, unaffected by the slot defect; explicit example re-computed by hand |
| Theorem 4.3 (EAQECC conversion; parameters N−c, k_E, d_Q) | **PROOF VERIFIED** | hypotheses checked; dimension/distance count imported from cited standard literature and explicitly flagged as such by the manuscript itself |
| Example 4.5 (Candidate A [[6,5,2;1]]₉ MDS-EAQECC) | **PROOF VERIFIED** | every printed value independently recomputed here (Ω, rank 1, c = 1, K = 5, d_Q = 2 by exact enumeration of 9⁵ word pairs of explicit objects); Singleton/BDH statements correct and correctly restricted to the established regime d_Q ≤ (N+2)/2 |
| Proposition 4.6 (pure-v family, d_Q = 1) | **PROOF VERIFIED** | re-derived |
| Example 4.7 (Candidate B [[6,4,1]]₉) | **PROOF VERIFIED** | values independently recomputed; d_Q = 1 also implied by Prop 4.6 |

### 3.3 What "corrected" means here

The repairs are the *smallest* corrections that make each printed statement true for the scope it claims: right-slot forms in (3.1)/Rad (with an explicit unnumbered "Remark (slot convention in (3.1))" inserted in place, explaining when the slots may be exchanged and that κ = 0 and every worked example are unaffected); Γ̃ and t^σ·Γ̃ = 0 in Theorem 3.5 with a new complete proof; rank Γ̃ = k in Proposition 3.12(a); one citation fix (Prop 3.12(b)) and one proof reordering (Prop 4.1). No framework change, no change to any example or number, no change to §4. All corrections are listed explicitly in §5 below — none is silent.

---

## 4. Novelty and literature positioning (commission item 4)

This phase deliberately ran **no new searches**; the positioning is taken from the audited Phase 4 record (`REFERENCE_AUDIT_PHASE4.md`) and re-checked against what the corrected manuscript actually claims.

**Closest prior works, already cited in the manuscript (verified in the assembled text):** Taki–Eldin–Sole (field corner: Galois hulls/GPMs for multi-twisted codes over fields — the QT case sits inside MT over fields); Zheng–Kong–Zhang and Zhang–Kong–Zheng 2026 (idempotent-generator mixed ring 𝔽_qℜ, non-separable constacyclic hulls and a QECC construction via X; Galois hulls over a non-chain ring with a Gray map); Shukla (AMC 2026) (ℤ_pℤ_p[v]-cyclic hulls, v² = v, with EAQECCs — closest mixed-alphabet hull → quantum work); Shukla (arXiv 2026) (double cyclic hulls, arbitrary block lengths); Bajalan and Jose–Sharma (Galois LCD over mixed alphabets — chain rings, different pairing); Gao–Wu–Fu (double cyclic hulls over ℤ₂×ℤ₂, Euclidean); EAQECC background line: BDH 2006/2014, Wilde–Brun, Guenda–Jitman–Gulliver, GHMR 2019/GHR 2021, Liu–Yu–Hu 2019 (k-Galois dual EAQECCs), Cao 2021 (MDS codes with Galois hulls); classical hull/LCD background Massey 1992, Sendrier 1997, Fan–Zhang 2017, Liu–Pan 2020, Liu–Fan–Liu 2018. (The three YSGP-source items audited as PARTIAL in Phase 4 — GaoWuFu, JoseSharma, GHMR2019 — remain PARTIAL: see §6.)

**What the manuscript adds beyond those works, precisely (and only this):** (i) κ-Galois (Frobenius-twisted, right-slot) pairing and hull theory for λ-QT codes over the **non-reduced, non-chain** mixed alphabet 𝔽×(𝔽+v𝔽), v² = 0 — a corner where the v²-term of the pairing vanishes and the hull data is forced into the pure cross-coupling φ₃, structurally different from the v² = v idempotent corners and from chain-ring/CRT settings; (ii) the proved falsity of naive field-style duality transport (already at n = 1) and the correct hull–radical intertwinement with coupling-inclusive Gram data — now stated correctly for every κ; (iii) the Regime-A structure theorem (coordinate dual, {0,V} hull dichotomy, separable characterization, bi-invariance), valid for every κ without freeness or coprimality assumptions, with explicit sharpness codes in Regime B (including the corrected non-separable k = 3 counterexample); (iv) the κ = 0 EAQECC conversion with verified hypotheses, parameters from the coupling-inclusive Ω-Gram (c = rank Γ_Ω, K = N − 2k_E + c), the proved separation "classical hull ⊊ Ω-radical" with strictness example, and explicit [[6,5,2;1]]₉ MDS-EAQECC plus [[6,4,1]]₉ with the proved pure-v quantum-distance-1 statement — over an alphabet for which the audited literature contains no prior EAQECC construction.

**Claims discipline (re-checked in the corrected text):** no unqualified "first-ever" claim anywhere; the novelty sentence in the introduction is explicitly limited ("to the best of our literature search and only that far… no unqualified priority claim") — correct and preserved; the phrase "non-separable index-2 QT codes" is **not used** anywhere in the manuscript (checked by search; terminology is the manuscript's own mixed-alphabet λ-QT language, as bound in Phase 4); the quantum-distance/BDH statements are restricted to the regime where the bound is established.

**Unresolved novelty comparison, stated concisely:** the full texts of GaoWuFu, JoseSharma and GHMR2019 were not accessible in the audited environment (publisher pages/abstracts only), and MathSciNet was never reachable; therefore the precise theorem-level scope of those three works is known only from their available metadata, and overlap of any fine-grained statement with the present mixed-alphabet λ-QT hull structure cannot be fully excluded. The manuscript's qualified novelty claim stands exactly as worded; nothing stronger is claimed.

---

## 5. Corrections actually made (complete list — nothing silent)

All applied at the generator level (`build/assemble.py`, `build/intro.tex`, `build/conclusion.tex`) so that the assembled `main_research_paper.tex` is the single authoritative artifact; all are recorded as dated comments in the generator; each was verified present in the regenerated .tex and in the compiled PDF text.

**Front matter / preamble:** (C1) author block → transparent placeholders (name, corresponding author, affiliation; `\ead` removed) and `pdfauthor` placeholder; (C2) `pdftitle` aligned with the document title; (C3) abstract repaired: hull-dimension claim now states dim h = k − rank Γ̃ (coupling-inclusive Gram matrix Γ̃ = (Γ₁ᵀ|Γ₂ᵀ|Γ₃ᵀ)) and adds the explicit sentence that for σ² = id (in particular κ = 0) this reduces to k − rank Γ and that all worked examples and quantum applications lie in that range.

**§3 statements/proofs (the substantive repairs):** (C4) Theorem 3.3: identity (3.1) restated in the right-slot form φᵢ(ΦC, Φx) = 0 and Rad ΦC as the right radical ∩ᵢ{z ∈ ΦC : φᵢ(ΦC,z) = 0} — correct for every κ — plus a pointer to the slot-convention remark; (C5) unnumbered "Remark (slot convention in (3.1))" inserted in place (states that σ acts on the right slot, that the hull element occupies the right slot, and that for σ² = id — equivalently m | 2κ, in particular κ = 0 — the slots may be exchanged and (3.1) reads in either order; explicitly notes this covers κ = 0 and every worked example of the paper). It is deliberately **unnumbered** so that no statement number in the manuscript shifts (verified: Lemma 3.4, Theorem 3.5, Remark 3.6, Lemma 3.7, Lemma 3.8, Theorem 3.9, Corollary 3.10, Proposition 3.11, Proposition 3.12, Remark 3.13 all keep their Phase 3/4 numbers in the compiled PDF); (C6) Theorem 3.3 proof: the remaining left-slot sentence replaced by "Φy ∈ ∩ᵢ{z : φᵢ(ΦC,z) = 0}, the first slot running over ΦC…"; (C7) Theorem 3.5: full replacement — statement (a) dim h = k − rank Γ̃ for every κ with the σ² = id reduction sentence, statement (b) Φ(h) = {Σt_a b_a : t^σ·Γ̃ = 0}, and a new complete proof (right-slot σ-semilinearity of Lemma 3.1 gives φᵢ(b_b,z) = Σ t_a^σ (Γᵢ)_{ba}, so z ∈ Φ(h) ⟺ t^σ·Γ̃ = 0 for (b); the bijection t ↦ t^σ with rank–nullity gives (a); basis-independence because h is basis-free) — this new proof was re-derived in full in this phase and checked numerically on both counterexample codes above; (C8) Proposition 3.12(a): LCD ⟺ rank Γ̃ = k for every κ, with "for σ² = id, in particular κ = 0, this is rank Γ = k" and proof citing the corrected Theorem 3.5(a); (C9) Proposition 3.12(b): justification citation corrected from "by Theorem 3.5" to "by Lemma 3.1 (coupling expansion)"; (C10) §4 conventions: 𝔽₉ numeral convention stated at first use (𝔽₉ = 𝔽₃[t]/⟨t²+1⟩, elements a+bt ↦ a+3b; t = 3, 2 = −1, 1+t = 4, 2t = 6, 1+2t = 7, 2+2t = 8) — a clarification of already-used notation, no value changed; (C11) Proposition 4.1 proof: the three nondegeneracy substitutions reordered (x¹ = 0, then x² = 0, then x³ = 0) so that each inference is valid, with "(as x² = 0)" inserted; statement unchanged.

**Intro/conclusion:** (C12) contribution (2) in the introduction and the corresponding summary sentence in the conclusion rewritten to the right-radical/Γ̃ forms with the σ² = id clause and the explicit note that every worked example and quantum application lies in the σ² = id range.

**Historical files (additive only):** dated Phase 5 notes appended to `manuscript_core_sections_2-4.tex` (defect record, 𝔽₂₇ counterexamples, correct forms, full edit record, branch name), `MAIN_THEOREMS_DRAFT.md` (numbered correction note: Thm B false for σ² ≠ id; the §1 "stackings have the same rank" note false for σ² ≠ id — vertical stacking [Γ₁;Γ₂;Γ₃] = Γ̃ᵀ; consequences incl. Prop E(a) and the R4 phrase inheriting the σ² = id range; unaffected list), `CT2_FULL_PROOFS.md` ((L2)/T0b false for σ² ≠ id → CT2-T1 valid for σ² = id incl. all census cited there; correct ∀κ forms; CT2-T2/T3 and §4 (C1) correct ∀κ). In the old manuscript body file `manuscript_core_sections_2-4.tex` the printed text is left untouched (it is the historical record); the corrections live in the assembled manuscript.

**Verified non-changes:** `build/bib.tex` untouched (26 entries); `verify_all.py` untouched (its 30/30 κ = 0 record stands; no printed numerical value changed, so no re-run was needed); no example, table, or parameter value changed anywhere; no new theorem added; no claim strengthened.

---

## 6. Reference status carried forward (unchanged from Phase 4)

`REFERENCE_AUDIT_PHASE4.md` remains the audit of record: 26 entries, all cited, no missing/uncited keys, no unconfirmed DOI, PARTIAL preserved for GaoWuFu, JoseSharma, GHMR2019. The corrected manuscript's bibliography is byte-identical to the Phase 4 one (checked in the assembly report: "cite keys not in bib: [] / bib items never cited: []").

---

## 7. Submission-readiness (commission item 5) — summary

Full checklist in `SUBMISSION_READINESS_CHECKLIST.md`. Summary: title and abstract now accurately reflect the proved results; every theorem carries correct assumptions and explicit κ-scope (with the σ² = id boundary now stated where it matters); notation, citation keys, theorem references, and examples are consistent (47 unique labels, 0 undefined references, statement numbers verified in the compiled PDF); no unsupported claims remain after C4–C12; author/affiliation data are transparent placeholders; the source regenerates and the PDF compiles reproducibly (3 passes, 0 errors, 0 undefined references/citations, 26 pages) with the documented local toolchain and, in the standard workflow, unmodified elsarticle.

---

## 8. Classification and git

**Classification: MINOR CORRECTIONS.** Reasoning: (a) the framework, the Regime-A theory, §4, and both worked examples are correct and unaffected; (b) genuine defects existed but were *local* to specific statements/proofs in their κ-general form (Theorem 3.3's displayed identity, Theorem 3.5(b), Proposition 3.12(a), the proof of 3.5(a), one inference in Prop 4.1's proof, plus front matter); (c) each was repaired with the smallest true-and-provable statement, the repairs were verified by hand and by independent recomputation on the counterexamples themselves, the manuscript recompiles cleanly, and every change is recorded; (d) author-side items (authorship block, journal, etc.) remain open by design and are listed in `AUTHOR_CONFIRMATION_ITEMS.md`. "READY FOR AUTHOR REVIEW" would have been wrong — issues did warrant correction and were corrected; "MATHEMATICAL BLOCKER" would have been wrong — nothing in the framework is broken beyond the repaired statements.

**Git:** corrections committed as `eb2ce69` on `arena/acd50401-skew-twist` (9 files: `.gitignore`, `build/assemble.py`, `build/intro.tex`, `build/conclusion.tex`, `main_research_paper.tex`, `main_research_paper.pdf`, `manuscript_core_sections_2-4.tex`, `MAIN_THEOREMS_DRAFT.md`, `CT2_FULL_PROOFS.md`). The three Phase 5 documents are committed in a follow-up commit whose hash is reported in the session report (and in `SUBMISSION_READINESS_CHECKLIST.md`); both commits are pushed to `origin/arena/acd50401-skew-twist`.

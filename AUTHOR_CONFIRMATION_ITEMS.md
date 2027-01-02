# Author Confirmation Items

Every item below is an **author-side decision or fact that the manuscript cannot supply by itself**. The manuscript currently carries transparent placeholders (marked "[…]") exactly where these facts belong; nothing here was invented, guessed, or silently filled in. Please answer each point; each answer maps to a specific line of the source (`main_research_paper.tex`, regenerated from `build/assemble.py`).

## 1. Authorship (blocking for submission)

1. **Author name(s)** — full name(s) exactly as they should appear, with diacritics/order. Current text: `\author[inst1]{[Author name(s) to be supplied and confirmed by the author team]\corref{cor1}}`.
2. **Author order** and, if applicable, equal-contribution marking.
3. **Affiliations** for each author: department, institution, city, state/region (if used), country. Current text: `\affiliation[inst1]{[Department/Institution], [City], [State/Region], [Country]}`. (One shared affiliation is currently assumed in the layout; multi-affiliation markup will be added if there is more than one.)
4. **Corresponding author**: name + email. Current text: `\cortext[cor1]{Corresponding author and email to be supplied by the author team}`. (The earlier non-standard `\ead{[to be supplied]}` line was removed; the journal-style corresponding line is used instead.)
5. **ORCID(s)** for each author (optional but requested by many journals).
6. **CRediT / author-contribution statement** and any **acknowledgements / funding / grant numbers** (none is currently present in the manuscript — none was invented).
7. **Data/code availability statement** wording (the manuscript's examples are fully explicit finite objects, so a short standard statement suffices; your call).
8. **Declarations**: conflicts of interest declaration, and any required ethics/originality statements, per the target journal.

## 2. Journal and framing (blocking for submission)

9. **Target journal.** The manuscript currently carries `\journal{Finite Fields and Their Applications}` (inherited from the source-manuscript template and kept unchanged in Phase 5). Confirm this journal, or name the journal you actually intend — the class/abbreviation line will be adjusted accordingly. No submission has been made and none will be made without your explicit instruction.
10. **Title confirmation.** Current title (as in `main_research_paper.tex`): *Galois duality and hull structure for λ-quasi-twisted codes over a mixed alphabet, with an application to entanglement-assisted quantum codes* (the PDF metadata title now matches this exactly). Please confirm the wording and terminology (κ-Galois, λ-QT, mixed alphabet) as you want it published.
11. **Abstract confirmation.** The abstract now states the hull-dimension result in its corrected general form (dim h = k − rank Γ̃ with the coupling-inclusive Gram matrix Γ̃ = (Γ₁ᵀ|Γ₂ᵀ|Γ₃ᵀ), noting the reduction to k − rank Γ when σ² = id, in particular κ = 0) and states that all worked examples and quantum applications lie in that range. Please confirm this wording after reading the corrected §3.
12. **Keywords / MSC codes** as the target journal requires (a standard set can be drafted on request).

## 3. Content confirmations (recommended before submission)

13. **Slot-convention remark.** A short unnumbered remark "(slot convention in (3.1))" was added immediately after Theorem 3.3, explaining the right-slot convention of the κ-Galois pairing, when the two slots may be exchanged (σ² = id, equivalently m | 2κ; in particular κ = 0), and that this covers κ = 0 and every worked example of the paper. Please confirm you are happy with its wording and placement (it is deliberately unnumbered so that no statement number in the manuscript changes).
14. **Historical proof files.** Dated Phase 5 correction notes were appended (additively; no old text altered) to `manuscript_core_sections_2-4.tex`, `MAIN_THEOREMS_DRAFT.md`, and `CT2_FULL_PROOFS.md`, because their κ-general statements contain the same σ² = id slot defect that has been repaired in the manuscript. Please confirm that keeping these notes in the repository (they are the internal record) is acceptable, and that the **assembled manuscript** (not the historical body file) is the version to be submitted.
15. **Positioning sentence.** The introduction's novelty sentence is deliberately qualified ("to the best of our literature search and only that far… no unqualified priority claim") because three references (Gao–Wu–Fu; Jose–Sharma; GHMR 2019) were audited at PARTIAL level — full texts were not accessible in the review environment, and MathSciNet was never reachable. If you have access to these full texts (or to MathSciNet), a quick scope check would let the sentence be strengthened or kept; until then the qualified form is the honest one and is preserved. No unqualified "first-ever" claim exists anywhere in the manuscript, and none should be added without that check.
16. **Bibliography details.** `REFERENCE_AUDIT_PHASE4.md` is the audit of record (26 entries; three at PARTIAL level; no unconfirmed DOI was added). If you have publisher access, completing the three PARTIAL entries (page ranges/theorem scopes for GaoWuFu, JoseSharma, GHMR2019) would close the last audit item.
17. **YSGP.** The original source manuscript's author block (YSGP) is not used or cited anywhere in the assembled manuscript. Confirm this is intended; if YSGP should appear in the acknowledgements or as a source note, tell us the exact form.

## 4. Phase 5.1 note (2026-12-24)

The title quotation in item 10 was corrected in Phase 5.1: it now quotes the actual title of `main_research_paper.tex` (an earlier version of this file quoted a different title string). The author/affiliation placeholders are unchanged and are exactly as quoted in items 1–4; the corresponding PDF metadata author string is `[Author list to be supplied and confirmed by the author team]`.

## 5. What will happen with your answers

Your answers to items 1–4 will be inserted into the author/affiliation/corresponding placeholders in `build/assemble.py` (the single source of the assembled manuscript), the manuscript will be regenerated and recompiled, and the resulting PDF will be presented to you before anything else. No submission to any journal will be made without your explicit instruction.

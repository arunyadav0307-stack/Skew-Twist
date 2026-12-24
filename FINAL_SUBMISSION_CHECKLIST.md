# Final Submission Checklist — *Finite Fields and Their Applications* (Phase 6.1)

Date: 2026-12-24 (UTC). Official source: Guide for Authors, https://www.sciencedirect.com/journal/finite-fields-and-their-applications/publish/guide-for-authors (accessed 2026-12-24); submission at https://submit.elsevier.com/FFA. Status key: **✓ done** · **✗ required, not done** · **⚠ author decision/action** · **n/a**.

## A. Mandatory requirements — scientific content and files

| # | Item | Status |
|---|---|---|
| 1 | Editable source file `main_research_paper.tex`, self-contained (embedded bibliography; no figures/tables/external inputs) | **✓ done** — 1,506 lines, compiles 3-pass with 0 errors, 0 undefined references/citations, 26 pages |
| 2 | PDF of the manuscript `main_research_paper.pdf` compiled from the final source | **✓ done** — 26 pages, 429,218 bytes |
| 3 | Abstract ≤ 250 words | **✓ done** — approved 240-word abstract applied; all scientific claims preserved (verified claim-by-claim) |
| 4 | Keywords 1–7, in English | **✓ done** — 6 keywords present |
| 5 | Author names, order, affiliations with country, emails on the title page | **✓ done** — Arun Kumar Yadav (K.R. Mangalam University, Gurugram, India) and Vipin Gupta (Gurugram University, Gurugram, India), both emails on the title page; no postal addresses/ORCIDs invented |
| 6 | **Corresponding author clearly indicated, with email, on the title page** | **✗ OPEN — author decision required.** Not designated in the supplied decisions; nothing invented. Title page carries "to be designated by the author team" with both emails. Proposal: Arun Kumar Yadav (arunyadav0307@gmail.com). One line in `build/assemble.py` + recompile to complete |
| 7 | Declaration of competing interests | **✓ text applied** ("The authors declare no competing interests." — in the manuscript before the references) **✗ ⚠** tool action pending: complete https://declarations.elsevier.com/ and upload the generated .docx at submission |
| 8 | Funding disclosure | **✓ done** — official no-funding sentence applied in the manuscript |
| 9 | Research data / code availability — journal policy "Option C" (deposit + link, or explanatory statement) | **✓ statement applied** in the manuscript with a verified, commit-pinned public URL. **⚠ reported precisely:** the repository is public and all verification files are accessible unauthenticated at the pinned commit, **but the default branch `main` shows only README.md** — the code is not visible at the repository landing page. Additional steps for full robustness (author action): merge to main or tag a release; a DOI-bearing deposit (e.g., Zenodo) if the editor requires a citable dataset. See `AUTHOR_INFORMATION_AND_DECLARATIONS.md` §2.5 |
| 10 | **Generative-AI declaration — mandatory when AI was used in manuscript preparation; new section before the reference list at first submission** | **✗ BLOCKING — declined by the author.** AI assistance was used substantially (documented); omission violates a mandatory journal policy; submission is blocked until resolved. Nothing inserted (per instruction); AI use not concealed; no false non-use declaration made. Full analysis: `AI_POLICY_COMPLIANCE_STATUS.md` |
| 11 | No figures/tables → no artwork needed; no copyrighted material reproduced → no permissions needed | **n/a ✓ verified** |
| 12 | All citations in the reference list and vice versa | **✓ done** — 26 ↔ 26 bijection |
| 13 | Consistent reference style | **✓ done** — numbered, consistent (journal style applied at proof stage per the guide) |
| 14 | Consistent American English; spelling/grammar | **✓ verified** — no mixing; final author read advised |

## B. Optional items approved for preparation

| # | Item | Status |
|---|---|---|
| 15 | Highlights (3–5 bullets, ≤ 85 characters each, separate editable file with "highlights" in the name) | **✓ prepared** — `highlights.txt`, 5 bullets, counts verified (85/85/70/83/81 characters) |
| 16 | CRediT author contribution statement | **✓ draft prepared** — `CREDIT_AUTHOR_CONTRIBUTIONS.md`; roles NOT invented; author must assign |
| 17 | Acknowledgements | **not included** — no factual material confirmed (none invented). The only candidate is the source-paper note (YSGP, author item #17), pending author input |
| 18 | Cover letter | **✓ updated** — `COVER_LETTER_DRAFT.md` with real author data; contains an accurate, non-concealing AI-status block; requires author approval before sending |
| 19 | Supplementary material | **⚠ optional** — the verification code may be uploaded as supplementary or cited via the Option C statement (author decision) |
| 20 | Open access choice | **⚠ author decision** — subscription (no fee) vs gold OA (APC USD 3,240); green OA embargo 24 months |
| 21 | Title/abstract/keyword wording confirmation (standing author items) | **⚠** — abstract now approved; title confirmation and remaining items in `AUTHOR_CONFIRMATION_ITEMS.md` still open |

## C. Blocking items (submission cannot proceed until resolved)

1. **Generative-AI declaration (mandatory policy)** — `AI_POLICY_COMPLIANCE_STATUS.md`. Author must either authorize the declaration (draft ready; insertion + recompile immediately) or raise the matter with the editorial office before any submission.
2. **Corresponding-author designation** — must be stated and printed on the title page.

## D. Verification record for the final files

- Manuscript compiled 3-pass: 0 errors, 0 undefined references/citations, 26 pages; numbering unchanged (3.5, 3.12, 3.3, 3.4, 3.6, 2.4, 2.6).
- **Verified mathematical baseline preserved:** all 30 theorem-like statement blocks byte-identical to the pre-phase manuscript; Introduction→bibliography body identical; bibliography identical; no theorem, proof, or research claim changed.
- Repository verified public without authentication; verification-code files verified accessible unauthenticated at the pinned commit.

## E. Final classification of Phase 6.1

**BLOCKED — MANDATORY REQUIREMENT UNRESOLVED** (item 10; second open item: item 6). Nothing has been submitted to the journal.

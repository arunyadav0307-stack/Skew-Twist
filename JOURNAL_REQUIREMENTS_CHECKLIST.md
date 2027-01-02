# Journal Requirements Checklist — *Finite Fields and Their Applications*

Official sources (all accessed **2026-12-24**):

- **[GFA]** Guide for Authors, *Finite Fields and Their Applications*, Elsevier — https://www.sciencedirect.com/journal/finite-fields-and-their-applications/publish/guide-for-authors (read in full, all sections) ; mirror: https://www.elsevier.com/journals/finite-fields-and-their-applications/1071-5797/guide-for-authors
- **[OA]** Open access options — https://www.sciencedirect.com/science/journal/10715797/publish/open-access-options
- **[SUB]** Submission system — https://submit.elsevier.com/FFA (link given in [GFA])
- **[DEC]** Declarations tool — https://declarations.elsevier.com/ (named in [GFA])
- **[GENAI]** Elsevier GenAI policies for journals — https://www.elsevier.com/about/policies-and-standards/generative-ai-policies-for-journals (linked from [GFA])

Status key: **✓ met** · **✗ action required** · **⚠ author decision** · **n/a**. Requirements are marked *mandatory* or *recommendation* strictly as the official text states. Where the official source is silent, this is recorded as **"not stated officially"** — nothing is invented.

## 1. Journal fit and article type

| Item | Requirement (official) | Status |
|---|---|---|
| Aims and scope | Finite field theory and applications of finite fields, incl. algebraic coding theory; finite fields must play a nontrivial role ([GFA]) | **✓ met** — the manuscript studies λ-QT codes over an alphabet built on 𝔽 and 𝔽[v]/⟨v²⟩, with Galois duality/hull theory and EAQECCs over 𝔽₉ |
| Article type | The guide does not enumerate article types; published items are research articles ([GFA], [OA]) | **✓ met** — standard research article; nothing else is required by the guide |
| Peer review | Single anonymized review; typically ≥ 2 reviewers; editors decide ([GFA]) | **✓ noted** — single-blind, so **no anonymized manuscript is required** |

## 2. Title, abstract, keywords, classification

| Item | Requirement (official) | Status |
|---|---|---|
| Title | Concise and informative; avoid abbreviations and formulae where possible unless established ([GFA], mandatory) | **⚠ author confirmation** (item #10) — unchanged; λ and QT are established in coding theory |
| Abstract | Concise, factual, **≤ 250 words**; standalone; avoid references and non-standard abbreviations ([GFA], mandatory) | **✓ applied** — the approved 240-word abstract is in the manuscript (within the limit; all claims preserved, verified) |
| Keywords | **1–7 keywords**, in English; avoid "and"/"of" multi-word forms; abbreviations only if established ([GFA], mandatory) | **✓ met** — 6 keywords in the manuscript (item #12 confirmation remains) |
| Mathematics subject classification | **Not stated officially** in [GFA] | **✓ present anyway** — MSC2020 94B05, 94B15, 11T71 in the manuscript; no action required |

## 3. Authorship and title page

| Item | Requirement (official) | Status |
|---|---|---|
| Author names | Given and family names; order matches submission system; accurate spelling ([GFA], mandatory) | **✓ applied** — Arun Kumar Yadav; Vipin Gupta, in the stated order, in the manuscript title page (Phase 6.1) |
| Authorship criteria | All authors must have made substantial contributions (three criteria) and be accountable ([GFA], mandatory) | **⚠ author confirmation** |
| Affiliations | Full name and postal address of each affiliation incl. country, superscript letters ([GFA], mandatory) | **✓ applied** — both supplied affiliations (institution, Gurugram, India) in the manuscript; street/postal addresses were not supplied and were not invented |
| Corresponding author | Single corresponding author; full contact details incl. email **on the title page**; kept up to date; affiliation determines publishing-agreement eligibility ([GFA], mandatory) | **✓ applied (Phase 6.2)** — Arun Kumar Yadav (arunyadav0307@gmail.com) designated and printed on the title page with the corresponding-author marker; verified in the PDF |
| ORCID | **Not stated officially** in [GFA] | **⚠ optional** — provide if available (item #5); the submission system may request it |
| Authorship changes | Definitive author list at submission; changes only before acceptance via Authorship Change Request form; **no changes after acceptance** ([GFA]) | **⚠ warning to author** — verify names/order with utmost care before submitting |
| Title page | Title-page details required **in the manuscript** ([GFA], mandatory); a *separate* title-page file is **not** stated officially; **no anonymized manuscript** (single anonymized review) | **✓ applied** — authors, affiliations, emails, and the corresponding-author designation all in the manuscript; verified in the PDF |

## 4. Files and formatting

| Item | Requirement (official) | Status |
|---|---|---|
| Source files | Editable formats: `.tex` for LaTeX; **a PDF is not an acceptable source file**; all relevant editable source files plus a PDF version for LaTeX submissions ([GFA], mandatory) | **✓ met** — `main_research_paper.tex` is self-contained (no `\input`, no external bibliography, no figures/tables) and compiles cleanly with all required content in place |
| LaTeX template | Elsevier LaTeX template "encouraged" (els-cas-templates); instructions at elsevier.com/latex ([GFA], recommendation) | **✓ noted** — manuscript uses standard `elsarticle`; the guide encourages but does not require the CAS template; no change made |
| Figures / tables / artwork | Editable text, cited in order, captions; artwork as separate files per artwork instructions ([GFA], mandatory if present) | **n/a** — the manuscript contains **no figures and no tables** (verified) |
| Supplementary material | Encouraged; cited, captioned, submitted with the manuscript ([GFA], recommendation) | **⚠ optional** — the verification code could be uploaded as supplementary or linked (author decision) |
| Highlights | **Encouraged**: 3–5 bullets, each ≤ 85 characters incl. spaces, as a separate editable file with "highlights" in the name ([GFA], recommendation) | **✓ prepared** — `highlights.txt`, 5 bullets, 85/85/70/83/81 characters (verified) |

## 5. References and citations

| Item | Requirement (official) | Status |
|---|---|---|
| Consistency | Any consistent style acceptable **at submission**; journal style applied after acceptance at proof stage ([GFA]) | **✓ met** — numbered square-bracket citations, consistent, self-contained |
| In-text style | Number in square brackets; author names may accompany but the number must always be given ([GFA]) | **✓ met** — e.g. `\cite{...}` renders as [n] |
| Completeness | Every citation in the reference list and vice versa; every reference a real, existing source; data correct and complete ([GFA], mandatory) | **✓ met** — 26 bibitems ↔ 26 cited keys, perfect bijection (verified by script); references audited in `REFERENCE_AUDIT_PHASE4.md` (26 entries; 3 at PARTIAL audit level — see below) |
| Reference list order | Journal style: **alphabetical, then numbered** ([GFA]) | **✓ compliant as submitted** — the guide applies this after acceptance; the current citation-ordered list is explicitly acceptable at submission. Noted |
| DOIs | Include DOIs where available ([GFA], recommendation) | **⚠ recommendation open** — no unconfirmed DOI was added (Phase 4 audit); may be completed at proof stage, where the journal "will ask you to correct or supply any missing reference data" |
| Unpublished results / personal communications | Recommended not to include in the list ([GFA]) | **✓ met** — none present (verified by search) |
| Permissions for copyrighted material | Required if excerpts are reproduced ([GFA]) | **n/a** — nothing reproduced |

## 6. Declarations and statements

| Item | Requirement (official) | Status |
|---|---|---|
| Submission declaration | Implied at submission: not previously published (preprint/thesis exceptions); not under consideration elsewhere; approved by all authors and responsible authorities; not to be republished in the same form ([GFA]) | **⚠ author confirmation** — see `AUTHOR_INFORMATION_AND_DECLARATIONS.md` §2.1 |
| Declaration of competing interests | All authors must disclose; **declarations tool must be completed** ([DEC]); resulting **Word document uploaded** at the attach/upload step; "I have nothing to declare" option exists; journal-role text if an author is an editor ([GFA], mandatory) | **✓ text applied** — "The authors declare no competing interests." in the manuscript **✗ ⚠** author action: complete the tool, upload the generated .docx |
| Funding | Must be disclosed, including sponsor role; if none, include the standard sentence *"This research did not receive any specific grant from funding agencies in the public, commercial, or not-for-profit sectors."* ([GFA], mandatory) | **✓ applied** — the official no-funding sentence is in the manuscript's Declarations section |
| Generative-AI declaration | **Must be declared** at first submission, as a new section **before the reference list**; official template provided; "If AI tools have been used a disclosure statement is required upon submission" ([GFA], mandatory when applicable) | **✓ applied (Phase 6.2)** — approved and inserted as a new section immediately before the reference list, official template, accurate non-minimized disclosure, authors' responsibility statement; verified in the PDF. See `AI_POLICY_COMPLIANCE_STATUS.md` (RESOLVED: APPLIED) |
| Research data — **Option C** | **Required**: deposit research data (incl. software/code) in a repository and link it at submission, **or** submit a statement explaining why sharing is not possible; the statement will appear in the published article ([GFA], mandatory) | **✓ statement applied** — commit-pinned public URL with verified accessible files (inspected unauthenticated). **⚠ reported:** default branch main shows only README.md; for full robustness: merge to main / tag a release, and/or a DOI-bearing deposit if the editor requires it. No overclaiming. See `AUTHOR_INFORMATION_AND_DECLARATIONS.md` §2.5 |
| CRediT author contributions | "Corresponding authors are encouraged" to state CRediT roles ([GFA], recommendation) | **✓ draft prepared** — `CREDIT_AUTHOR_CONTRIBUTIONS.md`; roles left as placeholders (not invented) |
| Acknowledgements | Separate section directly before the reference list, if any ([GFA]) | **not included** — no factual material confirmed; none invented (YSGP source-note candidate pending, item #17) |
| Ethics approval / consent | As applicable ([GFA]) | **n/a** — pure mathematics, no human/animal subjects |
| Sex- and gender-based analyses | Guidance where research involves humans/animals/eukaryotic cells ([GFA]) | **n/a** |
| Image manipulation / AI-generated images | Policies for graphical images ([GFA]) | **n/a** — no images |
| Journal-affiliation declaration | Required if an author is an editor/advisory-board member of the journal ([GFA]) | **⚠ conditional** — author must confirm whether this applies |

## 7. Language and final checks

| Item | Requirement (official) | Status |
|---|---|---|
| Language variety | American **or** British English, not a combination ([GFA], recommendation) | **✓ met** — consistent American English (verified by search) |
| Spelling/grammar check | Advised before submission ([GFA]) | **✓/⚠** — compiled text reviewed; author should still run a final pass |
| Inclusive language | Guidance applies ([GFA]) | **✓ met** — nothing flagged |
| Submission checklist ([GFA]) | Corresponding author designated with full details; all files uploaded incl. tables/captions/supplementary; spelling/grammar checked; all references cited both ways; permissions obtained; APC responsibility acknowledged for OA | **✓/⚠** — corresponding author designated ✓; references ✓; permissions n/a; remaining at upload: files upload + declarations-tool .docx + metadata; APC ⚠ only if OA chosen |
| Cover letter | **Not stated officially** in [GFA] | **✓ updated draft** — `COVER_LETTER_DRAFT.md` with real author data and an accurate AI-status block; author approval required before sending |

## 8. Post-acceptance information (for planning)

- Open access choice: subscription (no fee) or gold OA, APC **USD 3,240** ([OA]); green OA self-archiving embargo 24 months ([OA]). **⚠ author decision.**
- Proof corrections requested within two days; significant changes at proof need editor approval ([GFA]).
- Publishing agreement completed by the corresponding author after acceptance ([GFA]).

---
Prepared 2026-12-24 (Phase 6). No requirement in this checklist is invented: every entry traces to the cited official source, or is explicitly marked "not stated officially".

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
| Title | Concise and informative; avoid abbreviations and formulae where possible unless established ([GFA], mandatory) | **⚠ author confirmation** — current title: *Galois duality and hull structure for λ-quasi-twisted codes over a mixed alphabet, with an application to entanglement-assisted quantum codes* (λ and QT are established in coding theory; wording is author item #10) |
| Abstract | Concise, factual, **≤ 250 words**; standalone; avoid references and non-standard abbreviations ([GFA], mandatory) | **✗ action required** — current abstract ≈270 words (inline math = 1 word each; 287 expanded). Trimmed 240-word draft with all claims preserved: `SUBMISSION_READINESS_REPORT.md` §6, `build/abstract_trim_draft.txt`. Author approval needed |
| Keywords | **1–7 keywords**, in English; avoid "and"/"of" multi-word forms; abbreviations only if established ([GFA], mandatory) | **✓ met** — 6 keywords present: Galois duality; hulls; quasi-twisted codes; mixed alphabets; entanglement-assisted quantum codes; LCD codes. Author may confirm (item #12) |
| Mathematics subject classification | **Not stated officially** in [GFA] | **✓ present anyway** — MSC2020 94B05, 94B15, 11T71 in the manuscript; no action required |

## 3. Authorship and title page

| Item | Requirement (official) | Status |
|---|---|---|
| Author names | Given and family names; order matches submission system; accurate spelling ([GFA], mandatory) | **✗/⚠** — placeholder in `\author{}`; author must supply (item #1–2) |
| Authorship criteria | All authors must have made substantial contributions (three criteria) and be accountable ([GFA], mandatory) | **⚠ author confirmation** |
| Affiliations | Full name and postal address of each affiliation incl. country, superscript letters ([GFA], mandatory) | **✗/⚠** — placeholder in `\affiliation{}`; author must supply (item #3) |
| Corresponding author | Single corresponding author; full contact details incl. email **on the title page**; kept up to date; affiliation determines publishing-agreement eligibility ([GFA], mandatory) | **✗/⚠** — placeholder in `\cortext{}`; author must supply name + email (item #4) |
| ORCID | **Not stated officially** in [GFA] | **⚠ optional** — provide if available (item #5); the submission system may request it |
| Authorship changes | Definitive author list at submission; changes only before acceptance via Authorship Change Request form; **no changes after acceptance** ([GFA]) | **⚠ warning to author** — verify names/order with utmost care before submitting |
| Title page | Title-page details required **in the manuscript** ([GFA], mandatory); a *separate* title-page file is **not** stated officially; **no anonymized manuscript** (single anonymized review) | **✗/⚠** — manuscript carries the title page with placeholders to be filled; no separate file needed |

## 4. Files and formatting

| Item | Requirement (official) | Status |
|---|---|---|
| Source files | Editable formats: `.tex` for LaTeX; **a PDF is not an acceptable source file**; all relevant editable source files plus a PDF version for LaTeX submissions ([GFA], mandatory) | **✓/✗** — `main_research_paper.tex` is self-contained (no `\input`, no external bibliography, no figures/tables) and compiles cleanly; must be updated for the abstract and AI-declaration items before upload |
| LaTeX template | Elsevier LaTeX template "encouraged" (els-cas-templates); instructions at elsevier.com/latex ([GFA], recommendation) | **✓ noted** — manuscript uses standard `elsarticle`; the guide encourages but does not require the CAS template; no change made |
| Figures / tables / artwork | Editable text, cited in order, captions; artwork as separate files per artwork instructions ([GFA], mandatory if present) | **n/a** — the manuscript contains **no figures and no tables** (verified) |
| Supplementary material | Encouraged; cited, captioned, submitted with the manuscript ([GFA], recommendation) | **⚠ optional** — the verification code could be uploaded as supplementary or linked (author decision) |
| Highlights | **Encouraged**: 3–5 bullets, each ≤ 85 characters incl. spaces, as a separate editable file with "highlights" in the name ([GFA], recommendation) | **⚠/✗ if used** — compliant draft of 5 bullets provided in `FINAL_SUBMISSION_FILE_LIST.md` §3; author approval needed |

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
| Declaration of competing interests | All authors must disclose; **declarations tool must be completed** ([DEC]); resulting **Word document uploaded** at the attach/upload step; "I have nothing to declare" option exists; journal-role text if an author is an editor ([GFA], mandatory) | **✗/⚠** — author must complete the tool and decide the declaration; template in `AUTHOR_INFORMATION_AND_DECLARATIONS.md` §2.2 |
| Funding | Must be disclosed, including sponsor role; if none, include the standard sentence *"This research did not receive any specific grant from funding agencies in the public, commercial, or not-for-profit sectors."* ([GFA], mandatory) | **✗/⚠** — author must state the true position; both standard wordings provided in `AUTHOR_INFORMATION_AND_DECLARATIONS.md` §2.3; **nothing invented** |
| Generative-AI declaration | **Must be declared** at first submission, as a new section **before the reference list**; official template provided; "If AI tools have been used a disclosure statement is required upon submission" ([GFA], mandatory when applicable) | **✗/⚠ applicable** — AI assistance was used substantially in preparing this manuscript; the declaration is therefore required and its wording contains an author attestation. Ready-to-paste text in `AUTHOR_INFORMATION_AND_DECLARATIONS.md` §2.4. Must be added to the manuscript and approved by the author |
| Research data — **Option C** | **Required**: deposit research data (incl. software/code) in a repository and link it at submission, **or** submit a statement explaining why sharing is not possible; the statement will appear in the published article ([GFA], mandatory) | **✗/⚠** — author decision + wording; draft statements (deposit link / explanatory) in `AUTHOR_INFORMATION_AND_DECLARATIONS.md` §2.5. The verification code already exists in a public GitHub repository (link to be confirmed by the author) |
| CRediT author contributions | "Corresponding authors are encouraged" to state CRediT roles ([GFA], recommendation) | **⚠ optional** — draft placeholder in `AUTHOR_INFORMATION_AND_DECLARATIONS.md` §2.6 |
| Acknowledgements | Separate section directly before the reference list, if any ([GFA]) | **⚠ optional** — none currently present; author decision (item #6) |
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
| Submission checklist ([GFA]) | Corresponding author designated with full details; all files uploaded incl. tables/captions/supplementary; spelling/grammar checked; all references cited both ways; permissions obtained; APC responsibility acknowledged for OA | **✗/⚠** — items 1–3 pending per the ✗ entries above; references ✓; permissions n/a; APC ⚠ only if OA chosen |
| Cover letter | **Not stated officially** in [GFA] | **⚠ prepared per supervisor instruction** — `COVER_LETTER_DRAFT.md`; paste into the submission system's cover-letter field if present ([SUB]) |

## 8. Post-acceptance information (for planning)

- Open access choice: subscription (no fee) or gold OA, APC **USD 3,240** ([OA]); green OA self-archiving embargo 24 months ([OA]). **⚠ author decision.**
- Proof corrections requested within two days; significant changes at proof need editor approval ([GFA]).
- Publishing agreement completed by the corresponding author after acceptance ([GFA]).

---
Prepared 2026-12-24 (Phase 6). No requirement in this checklist is invented: every entry traces to the cited official source, or is explicitly marked "not stated officially".

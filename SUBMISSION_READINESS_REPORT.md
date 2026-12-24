# Phase 6 — Submission Readiness Report

Date: 2026-12-24 (UTC). Branch: `arena/acd50401-skew-twist`. Commission: prepare the manuscript for submission to *Finite Fields and Their Applications* (Elsevier); no new mathematics, no new literature search, no submission.

## 1. Recovered baseline (Task 1 — verified directly, not from prior reports)

- **Git:** branch `arena/acd50401-skew-twist`; HEAD = origin = `41b0a76607944591b28152811aebf882c3e9462d`; working tree clean except two untracked non-baseline artifacts (`Skew-Twist-paper-package.zip`, `download/`) from the file-package request. **Note:** the commission quoted `32b52df` as latest; two commits followed it — `fd80a5a` (README) and `41b0a76` (downloadable zip). Neither touches the manuscript. `32b52df` remains the last commit with manuscript content.
- **Baseline manuscript files (located and checksummed):**
  - `main_research_paper.tex` — 79,942 bytes, 1,489 lines, sha256 `b12082e9008555c8f4465ef496055c1194c665efd1723fafe90d111b1f992a7a`
  - `main_research_paper.pdf` — 421,249 bytes, 26 pages, sha256 `e874ba1292202e60851993558953b691c214fc0140538a25516298ac0a19413d`
  - `build/bib.tex` — 5,597 bytes, 26 `\bibitem` entries, sha256 `8ff492c36a4166d7dd189546ff4c99b9929351474612585032c344183a7dc22c`
  - `build/assemble.py` (single source of the assembled tex), `VERIFIED_REFERENCES.bib`, `source_paper/` (elsarticle class files). The baseline was **not modified in this phase**; the checksums above are re-verified unchanged after all Phase 6 work.
- The manuscript is the Phase 5.1/5.2-verified text; nothing has altered it since (`git log --follow main_research_paper.tex` ends at `0578b60`, the Phase 5.1 commit).

## 2. Journal requirements (Task 2 — official sources, accessed 2026-12-24)

Full detail, with requirement-by-requirement status, is in `JOURNAL_REQUIREMENTS_CHECKLIST.md`. Official sources used (all accessed 2026-12-24):

- Guide for Authors, *Finite Fields and Their Applications* (Elsevier): https://www.sciencedirect.com/journal/finite-fields-and-their-applications/publish/guide-for-authors (all 9 chunks read in full; also mirrored at https://www.elsevier.com/journals/finite-fields-and-their-applications/1071-5797/guide-for-authors)
- Open-access options: https://www.sciencedirect.com/science/journal/10715797/publish/open-access-options
- Submission system (official link from the guide): https://submit.elsevier.com/FFA
- Declarations tool (named by the guide): https://declarations.elsevier.com/
- Elsevier GenAI policies (linked by the guide): https://www.elsevier.com/about/policies-and-standards/generative-ai-policies-for-journals

Headline mandatory requirements relevant to this manuscript: abstract **≤ 250 words**; **1–7 keywords**; editable source files (`.tex` + PDF for LaTeX submissions); title-page details (names, full affiliations, corresponding author with email) **in the manuscript**; declaration of competing interests (declarations tool + uploaded document); funding disclosure (standard sentence if unfunded); **generative-AI declaration added as a new section before the reference list at first submission**; **research-data policy "Option C"** (deposit + link, or a statement explaining why sharing is not possible); single anonymized review (so **no anonymized manuscript** is needed; no separate title-page file is required). Requirements not stated by the official guide are recorded as "not stated officially" rather than invented (e.g., ORCID, cover letter, overall length limit).

## 3. Editorial and compilation checks (Task 5)

- **Compilation:** the actual current `main_research_paper.tex` was compiled from scratch in `build/compile/` with the documented 3-pass texlivejs recipe: **3 passes, exit 0, 0 LaTeX errors, 0 undefined references, 0 undefined citations, 0 multiply-defined labels**. Output: 26 pages, 421,249 bytes — and the **extracted text is byte-for-byte identical to the baseline PDF** (the differing sha256 is embedded timestamp metadata only). The baseline PDF is therefore current and consistent with the baseline tex. (No fabrication: logs are in `build/compile/p1.log`–`p3.log`, `main_research_paper.log`.)
- **Numbering:** fresh `.aux` confirms thm:dim → 3.5, prop:criteria → 3.12, thm:radical → 3.3, lem:dual-dim → 3.4, rem:dim-status → 3.6, eq:forms → 2.4, eq:Gamma → 2.6 — identical to the verified Phase 5.1/5.2 state.
- **Warnings:** 9 overfull hboxes (4.9–35.3 pt) — cosmetic typesetting warnings, same as recorded since Phase 5.1; not errors, and the official guide states no requirement on this. No missing files, no bibliography errors.
- **Title/abstract consistency:** `pdftitle`, the `\title{}` block, and the title quoted in the project documents all state the identical title; the PDF abstract is generated from the tex abstract. Consistent.
- **Language:** consistent American English throughout (only `organiz-`, `labeled`, `generaliz-`, `characteriz-` forms occur; no British/American mixing) — complies with the guide's recommendation.
- **Structure/self-containment:** 5 clearly defined sections; **no figures, no tables, no appendices, no `\input`/`\include`, no external bibliography file** — the `.tex` is fully self-contained (embedded `\thebibliography`), which simplifies submission; no artwork permissions needed (nothing reproduced).
- **Citations:** 26 `\bibitem` entries, 26 distinct cited keys, perfect bijection — every in-text citation is in the list and vice versa (guide requirement ✓). The list is numbered in citation order, **not** alphabetical; the official guide states any consistent style is acceptable at submission and the journal style (alphabetical, then numbered) is applied after acceptance — so this is **compliant as submitted**, noted for the record.
- **Actual counts vs requirements:**
  - **Abstract: ≈270 words** (counting each inline math expression as one word; 287 if math symbols are expanded; 244 if math is ignored entirely) — the official mandatory limit is **250 words**. **This is a genuine submission-formatting defect** — see §4, item A.
  - Keywords: **6** (limit: 1–7) ✓. MSC2020 codes present (94B05, 94B15, 11T71) — the guide does not list MSC as required; present anyway, no action.
  - Manuscript length: **26 pages, ≈8,140 words** (approximate; LaTeX source count, method: commands and markup stripped, inline math as one token). The official guide (read in full) **states no overall word or page limit** — none is invented here.
  - Highlights: none currently; encouraged (3–5 bullets, ≤85 characters each) — **draft provided** (§4, item E).
  - Title-page block: author names, affiliations and corresponding-author email are explicit placeholders (by design — never invented) — must be filled by the author.

## 4. Findings requiring action (nothing applied to the baseline; author/supervisor decision required)

Per the commission, the verified manuscript baseline was **not** modified and no author decision was made on the author's behalf. Each item below has a prepared draft ready to apply on approval.

- **A. Abstract exceeds the official 250-word limit (≈270).** A trimmed replacement abstract has been drafted (**240 words** by the same counting method, 214 prose-only; every claim of the current abstract preserved — verified claim-by-claim) and is given in §6 below and in `build/abstract_trim_draft.txt`. It was **not** inserted because (i) the abstract wording is an open author-confirmation item (AUTHOR_CONFIRMATION_ITEMS #11) and (ii) shortening rewords informal statements of the main results, which requires author approval. Action: approve or revise the draft, then insert between `\begin{abstract}` and `\end{abstract}` via `build/assemble.py` and recompile.
- **B. Generative-AI declaration — mandatory and applicable.** The official guide requires a statement "placed in a new section before the reference list" when the paper is first submitted, using its template. AI assistance **was** used substantially in preparing this manuscript and its verification material, so the declaration is applicable. The statement necessarily contains an author attestation ("the author(s) reviewed and edited the content as needed and take(s) full responsibility…"), which only the author can make. Ready-to-paste text is in `AUTHOR_INFORMATION_AND_DECLARATIONS.md` §2.4. Action: approve wording, add the section before the references (non-mathematical formatting), recompile.
- **C. Author block placeholders.** `\author`, `\affiliation`, `\cortext` (and `pdfauthor` metadata) must be replaced with real data (names, order, full affiliation postal addresses incl. country, corresponding author + email). Never invented here. Note the official policy: the author list is **definitive at submission** and cannot be changed after acceptance.
- **D. Required declarations/statements for submission:** competing interests (declarations tool → uploaded Word file), funding disclosure (standard sentence if unfunded), and the research-data statement under the journal's **Option C** policy (deposit + link, or a statement explaining why sharing is not possible) — templates in `AUTHOR_INFORMATION_AND_DECLARATIONS.md` §2; all require author decisions.
- **E. Highlights (encouraged, optional):** a compliant draft of 5 bullets (each ≤ 85 characters, counted) is in `FINAL_SUBMISSION_FILE_LIST.md` §3 — author approval needed if used.
- **F. Minor notes (no action required to comply):** reference list is citation-ordered (acceptable at submission; journal style applied at proof stage); some bibliography entries lack DOIs (guide recommends DOIs where available; may be completed at proof stage — see REFERENCE_AUDIT_PHASE4.md for the three PARTIAL entries); 9 overfull hboxes are cosmetic.

## 5. Classification

**READY FOR SUBMISSION AFTER SPECIFIED ADMINISTRATIVE ITEMS.**

The scientific content is verified (Phase 5.2: PROOF INDEPENDENTLY CONFIRMED), the source compiles cleanly and is self-contained, and the package documents are complete. Submission is blocked only on the specified items above, which are administrative/authorial:

1. Author names, order, affiliations, corresponding author + email, optional ORCIDs (item C).
2. Approval of the trimmed abstract (item A) — the current abstract must be shortened to ≤ 250 words before submission.
3. Approval and insertion of the generative-AI declaration section (item B).
4. Competing-interest declaration via the declarations tool (item D).
5. Funding disclosure or the standard no-funding sentence (item D).
6. Research-data statement: deposit + link, or explanatory statement (Option C) (item D).
7. Optional decisions: highlights (item E), CRediT statement, acknowledgements, open-access choice (subscription, no fee, vs OA APC USD 3,240 per the journal's open-access page), supplementary upload of the verification code.

Nothing was submitted to the journal, and no author decision was made on the author's behalf.

## 6. Draft replacement abstract (item A; 240 words; for author approval)

> This paper develops the $\kappa$-Galois duality and hull theory of $\lambda$-quasi-twisted ($\lambda$-QT) codes over the non-reduced mixed alphabet $\FA=\F\times(\F+v\F)$, $v^{2}=0$, a finite non-chain $\F$-algebra whose dual-number component breaks field-style duality transport. For an $\F$-linear code $C$ the $\FA$-valued $\kappa$-Galois pairing vanishes exactly when three scalar forms vanish: the two coordinate pairings and a coupling form $\varphi_{3}$, present because $v^{2}=0$, while the $\langle x^{3},y^{3}\rangle_{\sigma}$ term is absent. The naive dual transport to the profile space fails already at $n=1$; the correct intertwinement is between the hull and the radical. The hull is $\F$-linear and totally $\kappa$-isotropic, the dual has dimension $3n-k$, and $\dim_{\F}h_{\kappa}(C)=k-\rank_{\F}\widetilde{\Gamma}$ for a coupling-inclusive Gram matrix $\widetilde{\Gamma}$ in every regime, with explicit generators; for $\sigma^{2}=\mathrm{id}$ (including $\kappa=0$) $\widetilde{\Gamma}$ may be replaced by $\Gamma$. In the irreducible regime $x^{n}-\lambda$ the dual is a coordinate subspace determined by three projection bits of $C$ alone, and $h_{\kappa}(C)\in\{0,V\}$ with $h_{\kappa}(C)=V$ exactly for the separable codes $C=A_{0}\times V$; explicit codes over $\F_{9}$ show this boundary is sharp. For $\kappa=0$ the entanglement-assisted stabilizer construction applied to $E=\Phi(C)$ yields an EAQECC $[[3n,K,d_{Q};c]]_{q}$ whose parameters follow from the coupling-inclusive $\Omega$-Gram matrix with $c=\rank_{\F}\Gamma_{\Omega}$; the classical hull lies inside the $\Omega$-radical and the inclusion can be strict. Two explicit codes over $\F_{9}$ illustrate the theory: a maximally entangled MDS-EAQECC $[[6,5,2;1]]_{9}$ saturating the Brun--Devetak--Hsieh bound in its established regime, and a code of quantum distance one and classical distance two. Every printed numerical value is regenerated by one deterministic verification script.

(Word count: 240 with each inline math expression counted as one word — the method under which the current abstract counts 270; all eighteen substantive claims of the current abstract are preserved; no new claim is introduced.)

## 7. Git discipline (Task 6)

Only submission-preparation files were created and committed in this phase: the five commissioned documents plus `build/abstract_trim_draft.txt` (the LaTeX source of the draft abstract). **No manuscript file was modified**; the baseline checksums in §1 are unchanged, and no mathematical statement or proof was altered. Commit hash and final working-tree status are reported in the session report to the supervisor.

# Phase 22 — Exact PDF retrieval, rendering audit, and submission hold

**Verdict: HOLD — HUMAN VISUAL REVIEW AND ALL 14 AUTHOR CONFIRMATIONS REMAIN REQUIRED.** The hosted pipeline retrieved the exact release asset, verified its expected SHA-256, and rendered 30 pages. Arena could not retrieve the resulting CI artifact because the external artifact host returned `EOF`; therefore **no Arena visual inspection was performed**. Automated results are not visual approval and do not establish mathematical correctness.

## A. Identity and scope

- Branch: `arena/fbca6d70-skew-twist`.
- Phase 22 starting HEAD: `392917551b6e99fd7790a989f268745c039a6295`.
- PR #1 was **OPEN and unmerged** at Phase 22 startup. This phase does not submit the paper, merge PR #1, modify `main`, or authorize journal upload.
- Target journal: *Finite Fields and Their Applications*.
- The manuscript source, theorem statements, proof bodies, substantive mathematics, preserved reference PDFs, and source ZIP were not changed.
- The exact generated artifact is the release asset `main_research_paper.pdf` in release `phase20-recovery-52041687581-1` (release ID `499078331`, asset ID `949770436`, 386018 bytes). It is not either preserved repository reference PDF.

## B. Exact-asset retrieval

The expected SHA-256 is:

```text
663ce49a31622ec800d72880e0759b48d10a27ea8cdb1887c3e6e0f091b9ee9b
```

A direct local `gh release download phase20-recovery-52041687581-1 --pattern main_research_paper.pdf` attempt failed with `EOF`; it was not repeated. The new hosted workflow instead retrieved through GitHub Actions:

- Workflow: [`.github/workflows/pdf-visual-audit.yml`](../../.github/workflows/pdf-visual-audit.yml)
- Audit implementation: [`pdf_audit.py`](pdf_audit.py)
- Successful run: [`52043472046`](https://github.com/arunyadav0307-stack/Skew-Twist/actions/runs/52043472046), job `160917434660`
- CI retrieval source reported by the run: `RETRIEVAL_SOURCE=phase20-release`
- The original Phase 18 artifact fallback was not used because the release route succeeded.
- The workflow uploaded `phase22-exact-pdf-audit` (artifact ID `17949591650`) containing the exact PDF, 30 rendered pages, logs, CSV metrics, and JSON metadata. A subsequent local `gh run download` also failed at the external artifact host with `EOF`; no local exact PDF or page images were obtained.

No recovery output was published to an external third-party service, and no generated PDF or page image was committed.

## C. Hash and page-count verification

| Check | Observed result | Scope |
|---|---|---|
| Exact PDF SHA-256 on the GitHub runner | `663ce49a31622ec800d72880e0759b48d10a27ea8cdb1887c3e6e0f091b9ee9b` | **MATCH** to the required value; hosted verification, not a second local hash |
| `pdfinfo` page count | `30` | **PASS**; the script rejects a mismatch with the expected count |
| Rendered PNG count | `30` | **PASS** on the runner; the script requires the image count to equal the PDF page count |
| Independent local exact-PDF hash/render | Not obtained | Artifact-host `EOF`; not claimed |

The script hashes the input before creating its output directory, copies only the verified input into a new audit directory, runs Poppler rendering at 144 DPI, and fails on hash, page-count, or render-count mismatches. It never reads or substitutes either preserved reference PDF.

## D. Rendered coverage register

The successful CI script rendered the complete 30-page set. Each row below records the rendered-set coverage separately from Arena’s visual-review status. “CI render” does **not** mean “visually reviewed.”

| Page | CI render evidence | Arena visual inspection |
|---:|---|---|
| 1 | Yes — 30/30 runner render set | **NOT PERFORMED — PENDING_HUMAN** |
| 2 | Yes — 30/30 runner render set | **NOT PERFORMED — PENDING_HUMAN** |
| 3 | Yes — 30/30 runner render set | **NOT PERFORMED — PENDING_HUMAN** |
| 4 | Yes — 30/30 runner render set | **NOT PERFORMED — PENDING_HUMAN** |
| 5 | Yes — 30/30 runner render set | **NOT PERFORMED — PENDING_HUMAN** |
| 6 | Yes — 30/30 runner render set | **NOT PERFORMED — PENDING_HUMAN** |
| 7 | Yes — 30/30 runner render set | **NOT PERFORMED — PENDING_HUMAN** |
| 8 | Yes — 30/30 runner render set | **NOT PERFORMED — PENDING_HUMAN** |
| 9 | Yes — 30/30 runner render set | **NOT PERFORMED — PENDING_HUMAN** |
| 10 | Yes — 30/30 runner render set | **NOT PERFORMED — PENDING_HUMAN** |
| 11 | Yes — 30/30 runner render set | **NOT PERFORMED — PENDING_HUMAN** |
| 12 | Yes — 30/30 runner render set | **NOT PERFORMED — PENDING_HUMAN** |
| 13 | Yes — 30/30 runner render set | **NOT PERFORMED — PENDING_HUMAN** |
| 14 | Yes — 30/30 runner render set | **NOT PERFORMED — PENDING_HUMAN** |
| 15 | Yes — 30/30 runner render set | **NOT PERFORMED — PENDING_HUMAN** |
| 16 | Yes — 30/30 runner render set | **NOT PERFORMED — PENDING_HUMAN** |
| 17 | Yes — 30/30 runner render set | **NOT PERFORMED — PENDING_HUMAN** |
| 18 | Yes — 30/30 runner render set | **NOT PERFORMED — PENDING_HUMAN** |
| 19 | Yes — 30/30 runner render set | **NOT PERFORMED — PENDING_HUMAN** |
| 20 | Yes — 30/30 runner render set | **NOT PERFORMED — PENDING_HUMAN** |
| 21 | Yes — 30/30 runner render set | **NOT PERFORMED — PENDING_HUMAN** |
| 22 | Yes — 30/30 runner render set | **NOT PERFORMED — PENDING_HUMAN** |
| 23 | Yes — 30/30 runner render set | **NOT PERFORMED — PENDING_HUMAN** |
| 24 | Yes — 30/30 runner render set | **NOT PERFORMED — PENDING_HUMAN** |
| 25 | Yes — 30/30 runner render set | **NOT PERFORMED — PENDING_HUMAN** |
| 26 | Yes — 30/30 runner render set | **NOT PERFORMED — PENDING_HUMAN** |
| 27 | Yes — 30/30 runner render set | **NOT PERFORMED — PENDING_HUMAN** |
| 28 | Yes — 30/30 runner render set | **NOT PERFORMED — PENDING_HUMAN** |
| 29 | Yes — 30/30 runner render set | **NOT PERFORMED — PENDING_HUMAN** |
| 30 | Yes — 30/30 runner render set | **NOT PERFORMED — PENDING_HUMAN** |

## E. Visual-inspection coverage

**Arena visual review: 0/30 pages. Human visual review: 0/30 pages completed in this phase.** No page is labelled visually reviewed. The CI artifact could not be downloaded into the workspace, so there are no locally rendered images for Arena to examine.

A human reviewer must inspect every rendered page for clipping and overflow; fonts, substitutions, and glyphs; mathematical symbols and equations; equation alignment and numbering; tables and figures/captions; headings and spacing; page breaks and blank pages; bibliography and cross-references; hyperlinks; headers, footers, page numbers; and final-page layout. Matching hashes, page counts, text extraction, or automated metrics do not establish visual equivalence or layout quality.

## F. Automated findings — not visual findings

The successful CI run reported the following automated results:

| Automated check | CI result | Interpretation |
|---|---|---|
| Exact hash | Expected value matched on runner | Identity check passed on runner |
| PDF pages / rendered pages | `30` / `30` | Render-set completeness check passed |
| Pages with extractable text | `30` | Text extraction heuristic only |
| Automated flagged pages | `0` | No flag emitted by the script; **not** a visual pass |
| Global automated flags | `[]` | No flag emitted by the script |
| Font flags | `[]` | No flag emitted by the font heuristic; glyphs still need human inspection |
| URL extraction | Captured; count `1` | Extraction only; link destinations and rendering were not validated visually |
| Arena visual inspection | `NOT_PERFORMED` | All 30 pages remain pending human review |

No clipping, missing-glyph, equation, table, figure, heading, break, bibliography, link, header/footer, or final-layout defect is asserted from these metrics. Conversely, no such aspect is approved visually. Any future rendering issue must be recorded with its PDF page and exact TeX source location/label, followed by the smallest justified correction; visual appearance alone is not a mathematical correctness determination.

## G. Notation, mathematics, and layout preservation

- No theorem statement, proof body, definition, notation, parameter claim, or substantive mathematical statement was edited in Phase 22.
- The current source retains the explicit examples `[[6,4,2]]_9` and `[[6,5,1;1]]_9`; the stale `build/abstract_trim_draft.txt` is not used as current metadata because it contains conflicting parameters.
- `python3 -B verify_all.py` completed with **36/36 PASS**. These are deterministic finite checks, not new universal proofs and not PDF visual review.
- Human review remains necessary for mathematical glyph rendering, equation alignment/numbering, notation, and layout. No mathematical correction is proposed without a documented source location and evidence.

## H. Author status and editable checklist

**Author completion remains 0/14; all 14 decisions are PENDING.** Supplied author information is preserved: Arun Kumar Yadav, then Vipin Gupta; draft corresponding author Arun Kumar Yadav; supplied emails and institutional/city/country fields remain subject to confirmation. Full postal addresses are not supplied.

The compact editable checklist is [`submission/AUTHOR_INPUT_CHECKLIST.md`](../../submission/AUTHOR_INPUT_CHECKLIST.md), with a machine-readable [`submission/author_input_checklist.csv`](../../submission/author_input_checklist.csv) counterpart. It contains decision, current value, required confirmation, status, and comments for every item. The full fill-in form remains [`submission/AUTHOR_CONFIRMATION_FORM.md`](../../submission/AUTHOR_CONFIRMATION_FORM.md), and the concise action list is [`AUTHOR_ACTION_REQUIRED.md`](../../AUTHOR_ACTION_REQUIRED.md).

| # | Decision | Status |
|---:|---|---|
| 1 | Corresponding author/contact | **PENDING** |
| 2 | Full postal addresses | **PENDING** |
| 3 | Exact-version coauthor approval/consent | **PENDING** |
| 4 | Originality/submission declarations | **PENDING** |
| 5 | Funding and sponsor role | **PENDING** |
| 6 | Competing interests | **PENDING** |
| 7 | Ethics | **PENDING** |
| 8 | CRediT and acknowledgements | **PENDING** |
| 9 | Research data — Option C | **PENDING** |
| 10 | Generative-AI disclosure | **PENDING** |
| 11 | ORCID and present/permanent addresses | **PENDING** |
| 12 | Copyright permissions | **PENDING** |
| 13 | Declarations-tool Word document | **PENDING** |
| 14 | Publication/APC and portal metadata | **PENDING** |

No declaration, funding detail, address, approval, ORCID, permission, competing-interest determination, or publication choice was invented. The official Elsevier declarations-tool `.doc`/`.docx` output remains absent; `submission/declarations.md` is only a draft.

## I. Package and metadata recheck

- **Flat source ZIP:** `submission/latex_source_flat.zip`, SHA-256 `6a15b82c329573b89645b5b9ea7ffa3adaa50fb42a9485283c8df92e54ac5aca`. CRC passed; it contains exactly three flat members: `main_research_paper.tex`, `elsarticle.cls`, and `elsarticle-num.bst`. The TeX matches the root source, and the class/style match their `source_paper/` counterparts. No subfolders or generated build files were added.
- **Stale package:** root `Skew-Twist-final-package.zip` has 138 members and an older manuscript/repository snapshot. It must not be used for submission. Preserve it as history.
- **Preserved PDFs:** `main_research_paper.pdf` and `submission/main_research_paper.pdf` remain unchanged reference PDFs with SHA-256 `00bf6f7698e24b944531bf57db4ace43bf34840ccf32f14c0365c201a1bcd98a`. They are not substitutes for the exact generated release asset. `source_paper/main.pdf` is a distinct earlier paper.
- **Source identity:** `main_research_paper.tex` remains SHA-256 `f4a3db3ffe9954dc8b9e2293bf7c9bddf05b2d32d037d1b4f7ab8fee17c66722`; `submission/title_page.tex` remains SHA-256 `d956a5062424f597dbd4569ec526e2ed9fa75ec5efbbcf4463ab431219bea564`.
- **Citations/labels:** internal audit found 28 bibliography items, 28 cited keys, no missing/uncited keys, 48 unique labels, and no undefined reference targets. External DOI/preprint verification was not repeated.
- **Title/metadata:** supplied title, author order, institutional/city/country fields, and emails remain in the source for author review; full postal addresses and corresponding-author confirmation remain open.
- **Abstract:** the TeX abstract block is 1,531 characters and matches `submission/abstract_keywords.md` after whitespace normalization. A raw TeX whitespace-token count is 196; this is not a rendered-PDF word count. The earlier recorded PDF-text count was 215, but Phase 22 obtained no new exact-PDF abstract count. Final rendered count remains a human/package check against the 250-word limit.
- **Keywords/MSC:** six keywords and three MSC entries (`94B05`, `94B15`, `11T71`) are present. Five keywords are multiword; author/editor review of the current guide’s wording guidance is required, and no keyword was silently changed.
- **Highlights:** five bullets have character counts 52, 47, 49, 56, and 63, all within the 85-character limit.
- **Declarations:** no official declarations-tool Word output is present.

## J. Blockers

1. **Human visual review is incomplete:** 0/30 pages inspected; the CI artifact download failed with `EOF` in Arena.
2. **All 14 author decisions remain pending**, including full postal addresses, exact-version approvals, declarations, funding, interests, ethics, CRediT/acknowledgements, data, AI disclosure, conditional identifiers/addresses, and permissions.
3. **Official declarations-tool Word output is absent.**
4. **Final metadata and publication choices remain open:** keyword/portal review, research-data accessibility/deposit/explanation, subscription/open-access choice, APC/taxes/personalized quote/payer, and authorized upload responsibility.
5. **External bibliography DOI/preprint verification was not repeated.**
6. **Do not upload stale packages or substitute reference PDFs.** The current flat ZIP and exact generated PDF must be used only after the relevant reviews and author authorization.

The Phase 18 hosted standard build is successful compilation evidence for the archived source, but it does not clear the Phase 22 visual-review or author-confirmation holds. Historical local toolchain limitations remain provenance, not a new Phase 22 compilation result.

## K. Next action, reproducibility, and checks

On a network-enabled machine, retrieve the exact release asset (not a reference PDF), verify the hash, render all pages, and have a human inspect all 30 pages:

```bash
gh release download phase20-recovery-52041687581-1 \
  --pattern main_research_paper.pdf --dir /path/to/an/empty-directory
sha256sum /path/to/an/empty-directory/main_research_paper.pdf
# Expected: 663ce49a31622ec800d72880e0759b48d10a27ea8cdb1887c3e6e0f091b9ee9b

# With Poppler and Pillow installed; choose a new empty output directory:
python3 examples/phase22/pdf_audit.py \
  /path/to/an/empty-directory/main_research_paper.pdf \
  /path/to/a/new-empty-audit-directory \
  --expected-sha256 663ce49a31622ec800d72880e0759b48d10a27ea8cdb1887c3e6e0f091b9ee9b \
  --expected-pages 30
```

The CI artifact can be requested on a machine with artifact-host access using `gh run download 52043472046 --name phase22-exact-pdf-audit --dir /path/to/an/empty-directory`; that route failed in this sandbox and is not represented as locally successful. After inspection, record each page’s actual findings and source locations. Complete the author checklist/form and obtain the declarations-tool output before any authorized submission.

Phase 22 checks performed: successful CI run `52043472046`; Python syntax compilation; workflow YAML parsing and `bash -n` checks for every run block; CSV validation of 14 rows/all `PENDING`; Markdown checklist validation; `python3 -B verify_all.py` (**36/36 PASS**); flat-ZIP CRC/layout/source matching; internal citation/label audit; abstract/keyword/highlight checks; preserved-hash checks; and `git diff --check`. No generated PDF bytes or rendered images were committed.

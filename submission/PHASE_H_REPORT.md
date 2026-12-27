# Phase H audit and reproducibility report

**Status:** report-only audit of the evidence available in this continuation. No manuscript, bibliography, build script, CI workflow, PDF, or archive was edited by the audit. No release, pull-request merge, or journal submission was made. The audit report was added through documentation-only commit(s) to the existing PR branch. **Visual inspection: `NOT_PERFORMED`.** This is not a submission-readiness claim.

- Audit clone: `/tmp/skew-twist-phaseH.AxXZFk/skew-twist-phaseH`
- Branch: `arena/fbca6d70-skew-twist`
- Audited source revision: `1af96417a12cd7136b88000413e66f68acbf7e01` (the report is a later documentation-only commit on the same branch)
- PR #1 base: `5997b155680d6f3e2751cee69094fa14dfea2c8e`
- PR #1: open, non-draft, and unmerged at the audit. At the audited source revision, the API reported `mergeable=true` but `mergeable_state=unstable`, and a separate `build` check was failed (Section 8). CI triggered by later documentation-only commits is separate from that audit-time evidence.
- The old dirty workspace `/home/user/Skew-Twist` was preserved; it was not reset, cleaned, or used as the audit destination.

## 1. Evidence hierarchy

Three kinds of evidence are kept separate:

1. **Local byte-level evidence:** the clean clone at HEAD, its tracked PDFs and ZIPs, and the locally generated GlyphTeX/XeTeX WASM fallback PDF.
2. **Hosted metadata:** GitHub run, job, check-run, artifact, release, and annotation fields. Hosted PDF and ZIP bytes could not be retrieved, so these fields are not independent PDF verification.
3. **Historical references:** preserved PDFs and archives from earlier commits or the old workspace. They are not treated as same-commit CI output or as the current manuscript PDF.

All PDF-text, CSV, geometry, and rendered-image checks below are mechanical checks, not visual approval or an independent mathematical proof review.

## 2. Current source and archive identities

### Current HEAD source

| Artifact | Bytes | SHA-256 | Result |
|---|---:|---|---|
| `main_research_paper.tex` | 99,830 | `790f29f6b4035634b2108c5a544d777f15d94322349a550c0030eefdbbe92a65` | Current generated manuscript |
| `source_paper/elsarticle.cls` | 45,215 | `40af0200a8ad6777126f93bf7be6ab3046fa7c3ef1073307f0809703602e59da` | Current class member |
| `source_paper/elsarticle-num.bst` | 29,462 | `f04dfa2f78d0198ab8e4055b609dc0b91bdb730743cbbd549d84270f20d11394` | Current bibliography-style member |
| `submission/latex_source_flat.zip` | 47,508 | `0bf3624a26a60138d8d332cec12d07d3b18ca3a8ae2e6bbbbe7691fbefec9c15` | Three flat members; CRC `testzip=None`; no PDF member |

The current flat ZIP contains exactly `main_research_paper.tex`, `elsarticle.cls`, and `elsarticle-num.bst`. Its archived TeX, class, and bibliography-style bytes match the corresponding current source files. The final reproduction includes a flat-source ZIP freshness check with `archive_structure=PASS` and `archived_TeX_byte_identity=PASS`.

### Historical and backup identities are distinct

| Artifact or revision | Bytes | SHA-256 | Interpretation |
|---|---:|---|---|
| `main_research_paper.tex` at commit `790ed2d2d2a96d66d786822d19abc696e95d9e03` | 86,318 | `f4a3db3ffe9954dc8b9e2293bf7c9bddf05b2d32d037d1b4f7ab8fee17c66722` | Historical source; differs from current HEAD |
| `submission/latex_source_flat.zip` at commit `790ed2d` | 44,235 | `6a15b82c329573b89645b5b9ea7ffa3adaa50fb42a9485283c8df92e54ac5aca` | Historical three-member flat ZIP; CRC pass |
| Nested `submission/latex_source_flat.zip` in old backup `submission/clean_bundle.zip` | 46,823 | `584db6b93de18a2b06949e9c560b4d9f0f454d2f3e3470c01c7af803d4f7e023` | Historical backup identity; its TeX SHA-256 is `429a71c66d3db6ba9b79e08d8d62326680414e713cfb82404ff0175c1751e77a` |
| Old backup outer `submission/clean_bundle.zip` | 179,915 | `b22bcbe10517f1bed22c0eb7cbcaa1ac44b9b4dfba6aaf8e3d3168eb51557603` | Preserved old-workspace backup; CRC pass |
| Tracked `Skew-Twist-final-package.zip` | 1,597,123 | `a71a8d2e4336a0e896f8268aa79f3d15cb7892aaa5673a64865c4ac69d7dd6ed` | Historical 138-member package; CRC pass; not the current hosted release asset |

Thus the fixed value in `submission/build_manuscript.sh`, `584db6b9…`, the historical commit-`790ed2d` value `6a15b82c…`, and the current HEAD value `0bf3624a…` are **three different archive identities**. They must not be used interchangeably.

The legacy build script defaults to the fixed hash `584db6b93de18a2b06949e9c560b4d9f0f454d2f3e3470c01c7af803d4f7e023`. The current tracked archive instead hashes to `0bf3624a26a60138d8d332cec12d07d3b18ca3a8ae2e6bbbbe7691fbefec9c15`. The separate hosted `build` check failed on precisely this mismatch. The Phase 24 and current-package workflows instead create an isolated current-source ZIP and explicitly set `EXPECTED_ZIP_SHA256=` to an empty value and `ALLOW_PAGE_COUNT_MISMATCH=1`; their successful jobs do not clear the separate legacy fixed-hash check.

## 3. Bibliography and protected text

### Crossref check

The Crossref record fetched for DOI `10.1007/s12190-023-01889-1` reports:

- Title: *Two-sided Galois duals of multi-twisted codes*;
- *Journal of Applied Mathematics and Computing*, volume 69, issue 4, pages 3459–3487;
- online publication 2023-06-28 and print publication 2023-08;
- publisher Springer;
- author field given as `Ramy` / family `Taki Eldin`.

Source: <https://api.crossref.org/works/10.1007/s12190-023-01889-1>. Crossref does **not** independently confirm the existing `F.` middle initial.

The generated `TakiEldinTwoSided` entry at HEAD already contains the journal title, journal name, volume/issue, pages, DOI, and retained arXiv identifier. No additional Phase H bibliography edit was made. In particular, no unsupported change to the middle initial was made. The Phase G assembler already contains the three authorized metadata replacements for `TakiEldinTwoSided`, `BhowmickEtAl`, and `Cao2021`; `build/bib.tex` remains the read-only source fragment. The ShuklaArXiv2026 author/version question, Galindo correction review, and Sok2021 administrative-note review remain open author decisions, not newly resolved findings.

### Protected-block audit

The final command was:

```bash
python3 -B build/protected_block_check.py
```

It exited 0 with `PROTECTED_BLOCK_AUDIT=PASS`: theorem 4/4, proposition 8/8, lemma 6/6, proof 21/21, remark 6/6, and example 2/2 byte-identity checks passed, with only the existing explicitly guarded Phase G exceptions. The audit does not establish a new or broader exception-list mechanism. No new exception was authorized or added in Phase H.

## 4. Build route and local fallback PDF

### Standard native TeX Live build

The sandbox has no native `pdflatex`, `xelatex`, `lualatex`, `kpsewhich`, or native Poppler commands. Consequently, no local standard TeX Live `pdflatex` build is claimed. Hosted workflows use Ubuntu TeX Live, but their output bytes were not retrievable here; their annotations are metadata only.

### Local fallback

The current flat ZIP was extracted into `/tmp/skew-twist-phaseH.AxXZFk/phaseH-build/source`. `build.mjs` loaded the GlyphTeX/Tectonic WASM XeTeX engine and made three separate `engine.compile` calls, exiting 0. This is a **GlyphTeX/XeTeX WASM fallback**, not a fresh standard `pdflatex` build and not a hosted PDF.

| Compile call | Status | PDF bytes | Saved `missingFiles` count |
|---|---|---:|---:|
| Pass 1 | `warnings` | 229,491 | 207 |
| Pass 2 | `warnings` | 241,030 | 177 |
| Pass 3 | `warnings` | 241,030 | 177 |

The final saved result has 9 warning diagnostics, 10 info diagnostics, and 0 error diagnostics. The final TeX log has no matches for undefined citations/references, rerun requests, or overfull boxes. It does contain 10 underfull-`hbox` diagnostics, 9 hyperref Unicode-string warnings, and 15 font warnings. Therefore the fallback is not described as warning-free; the saved `missingFiles` diagnostics are also retained rather than suppressed.

Final fallback identity:

| Property | Value |
|---|---|
| File | `/tmp/skew-twist-phaseH.AxXZFk/phaseH-build/output/main_research_paper.pdf` |
| Bytes | 241,030 |
| SHA-256 | `76cb642c602ee66b1164f72ee0457a9cd4adcea020c1f7403bfe81f74385dc25` |
| Pages | 36 |
| MediaBox | 612 × 792 PDF points (Letter) |
| PDF version / producer | 1.7 / `xdvipdfmx (0.1)` |
| Poppler text | 36 extracted pages |
| Rendered images | 36 PNGs at 100 dpi, 850 × 1100 pixels each |
| Fonts | 32 Poppler font rows; all reported embedded; CMSY10 and CMEX10 report `uni no` |
| Unresolved markers | No `??` or `AUTHOR INPUT REQUIRED` text markers found |

## 5. Mechanical PDF and geometry audit

`mechanical_audit.py` completed successfully. Its summary is in `phaseH-build/output/mechanical-audit-console.txt` and `mechanical-summary.json`.

| Mechanical check | Result |
|---|---|
| Rendered pages | 36/36 |
| Blank candidates | 0/36 |
| PDF text/drawing/image rectangles outside the MediaBox by more than 0.01 pt | 0 pages |
| Rendered edge candidates | 0 pages |
| Right-edge crossings under the recorded page-edge test `x1 > 540.01 pt` | 0 pages |

The last test uses `612 − 72 + 0.01 = 540.01` PDF points. It is a **page-edge clearance proxy**, not a validation of the manuscript's text margin. The blank test uses nonwhite pixel ratio `<0.0001` and extracted text characters `<20`; the rendered-edge test uses the nonwhite bounding box within two pixels of an image edge at 100 dpi.

A separate temporary probe through the same WASM engine reported these TeX dimensions (TeX points):

```text
paperwidth=614.295pt  paperheight=794.96999pt
textwidth=390.0pt     textheight=548.5pt
oddsidemargin=39.0pt  evensidemargin=40.0pt
topmargin=17.0pt      headheight=12.0pt
headsep=25.0pt        footskip=30.0pt
```

Using `PDF bp = TeX pt × 72/72.27`, the paper is 612 × 792 PDF points and the nominal horizontal text area is approximately `x=110.854296–499.397260` PDF points, width 388.542964 points. Observed word rectangles span `x=110.854187–499.566193`; the maximum right excess over the nominal edge is 0.168932 PDF points, consistent with a small glyph-bound/extraction difference rather than a demonstrated margin violation. Drawing rectangles have maximum `x1=499.397247`, with no excess over the nominal edge. These measurements are recorded in `phaseH-build/output/geometry-audit.json`.

No repository-specified journal margin tolerance was found. The `preprint` option sets the class's `jtype=0`, so the class's journal geometry branches for `jtype=1/3/5` are not active. Accordingly, this report does **not** claim journal-margin compliance. It records MediaBox containment, the nominal engine geometry, and the small measured word-rectangle difference for human review.

## 6. Normalized section/page-order and float map

Heading extraction normalized ligatures and whitespace. The fallback and preserved 30-page reference have the same section order, but this is a page-map comparison, not a same-source or same-engine causal attribution.

| Section | Fallback page | Preserved reference page | Fallback minus reference |
|---|---:|---:|---:|
| 1. Introduction | 2 | 2 | 0 |
| 2. Algebraic setting and definitions | 4 | 4 | 0 |
| 2.1 The mixed alphabet and the κ-Galois pairing | 4 | 4 | 0 |
| 2.2 Ambient space, λ-QT codes, and the profile map | 5 | 5 | 0 |
| 2.3 The three scalar forms and the coupling expansion | 6 | 6 | 0 |
| 3. Duality and hull structure | 9 | 9 | 0 |
| 3.1 Duality transport | 9 | 9 | 0 |
| 3.2 Hull as radical; dimension; generators | 10 | 10 | 0 |
| 3.3 Hull structure in the irreducible regime | 13 | 13 | 0 |
| 4. Entanglement-assisted quantum codes from mixed-alphabet λ-QT codes | 22 | 21 | +1 |
| 5. Concluding remarks and scope | 31 | 25 | +6 |
| Declarations | 32 | 27 | +5 |
| References | 33 | 28 | +5 |

The preserved PDF was last committed at `790ed2d` and is unchanged through HEAD, while the current TeX differs from that revision. The current source diff includes the six-table block and other manuscript edits. Therefore the page shifts are descriptive; they are not proof that a particular table, edit, or engine caused a particular number of pages to be added.

All six current floats are `table` environments with `[!htbp]`; there are no `figure` environments. Source order and PDF table numbers agree:

| Table | Source label | PDF page | Caption `y0` (PDF points) | Page-third heuristic |
|---:|---|---:|---:|---|
| 1 | `tab:consolidated-code-parameters` | 27 | 153.4489 | top |
| 2 | `tab:consolidated-quantum-parameters` | 27 | 438.3057 | middle |
| 3 | `tab:consolidated-generators` | 28 | 220.8486 | top |
| 4 | `tab:supplementary-classical-parameters` | 29 | 158.9754 | top |
| 5 | `tab:supplementary-quantum-parameters` | 29 | 325.1916 | middle |
| 6 | `tab:supplementary-generators` | 30 | 265.2315 | middle |

The page-third labels are a mechanical caption-position heuristic, not visual float approval. In particular, Table 6 is just beyond the one-third boundary. The preserved 30-page reference PDF has no matching extracted `Table n:` captions. Poppler/PyMuPDF extraction of generator tables contains control bytes and split lines; that is an extraction limitation, not automatically a visual defect.

## 7. Table, reference, and declaration checks

The final read-only `pdf_table_audit.py` run exited 0 with:

- 35 inventory rows and 35 recomputed rows;
- 0 shared-field errors;
- 25 distinct printed cases;
- 75/75 printed row instances passing across 6/6 tables;
- `tab:consolidated-code-parameters` reference page 26 → Table 1 page 27: **PASS**.

The independent Phase A checker also passed: 6 tables, 25 rows, 75 row instances, 525 cells, and 216 generator coefficients. The declaration guard passed with `DECLARATION_GUARD=PASS (exact TeX and PDF text)`. These PDF-text/CSV checks do not replace visual review or an independent mathematical audit.

## 8. Hosted CI and release evidence

GitHub metadata reports runs `52102431006` and `52102431033` successful at audited source revision `1af9641`; jobs `161106272734` (`package`) and `161106273008` (`build-and-audit`) succeeded. This does **not** mean every check passed.

- Check-run `161106285217` (`build`) is **failed**. Its annotation says expected ZIP SHA-256 `584db6b93de18a2b06949e9c560b4d9f0f454d2f3e3470c01c7af803d4f7e023`, but actual `0bf3624a26a60138d8d332cec12d07d3b18ca3a8ae2e6bbbbe7691fbefec9c15`.
- The successful `build-and-audit` job annotated `PHASE24_PDF_PAGES=36`, `PHASE24_PDF_SHA256=fb5731cc39e3b77dacf53e1de6f1f6fd3410d3afb4d528822f0a1696d962f218`, `PHASE24_AUTOMATED_FLAGGED_PAGES=0`, and `PHASE24_VISUAL_REVIEW=PENDING_HUMAN`.
- Release `current-paper-package-52102431006-1` (ID `499483822`, target `1af9641`) has asset `951920789`, `skew_twist_paper_package.zip`, 3,187,897 bytes, and API digest `sha256:a76999b6c9a364b1f9595b729d56485730a5be3903dad9d717be6850bf3299d3`. Its release notes state PDF SHA-256 `331c8634119b3e34e343db8b549ac39c76bd0c5029f4601413725f8eb6b442fb` and 36 pages.
- Artifact `17973099086` was previously reported unexpired and 6,834,433 bytes. Release-asset, artifact, and job-log download attempts returned EOF and wrote zero bytes.

The hosted release-note PDF hash `331c8634…`, Phase 24 annotation hash `fb5731cc…`, and local fallback hash `76cb642c…` are different identities. Without the hosted bytes, they cannot be reconciled or independently verified. They are not represented as the same PDF, and the local fallback is not represented as either hosted PDF.

## 9. PDF inventory and disposition

| PDF artifact | Pages | Bytes | SHA-256 | Disposition |
|---|---:|---:|---|---|
| `main_research_paper.pdf` | 30 | 458,722 | `00bf6f7698e24b944531bf57db4ace43bf34840ccf32f14c0365c201a1bcd98a` | **STALE for current manuscript**; historical reference, last changed at `790ed2d` |
| `submission/main_research_paper.pdf` | 30 | 458,722 | `00bf6f7698e24b944531bf57db4ace43bf34840ccf32f14c0365c201a1bcd98a` | **STALE for current manuscript**; byte-identical to the root reference |
| `source_paper/main.pdf` | 41 | 633,234 | `8fd65811e77a6c4f29936121cc814ccd111a28ccb6ff3820d45ec9fed7da7d62` | **STALE**; earlier source paper |
| `Skew-Twist-final-package.zip::main_research_paper.pdf` | 27 | 430,877 | `122e5d8a6d701d01cb11111145dc662e232958c0e476289666be0ac1663cbb9b` | **STALE**; historical nested PDF |
| `Skew-Twist-final-package.zip::source_paper/main.pdf` | 41 | 633,234 | `8fd65811e77a6c4f29936121cc814ccd111a28ccb6ff3820d45ec9fed7da7d62` | **STALE**; historical nested earlier source paper |
| Local GlyphTeX/XeTeX fallback | 36 | 241,030 | `76cb642c602ee66b1164f72ee0457a9cd4adcea020c1f7403bfe81f74385dc25` | **CURRENT local fallback only**; not a standard TeX Live or hosted PDF |
| Hosted release-note PDF identity | 36 | Unknown locally | `331c8634119b3e34e343db8b549ac39c76bd0c5029f4601413725f8eb6b442fb` | **HOSTED CURRENT CLAIM; BYTES UNVERIFIED** |
| Hosted Phase 24 artifact PDF identity | 36 | Unknown locally | `fb5731cc39e3b77dacf53e1de6f1f6fd3410d3afb4d528822f0a1696d962f218` | **HOSTED CURRENT CLAIM; BYTES UNVERIFIED** |

The current flat source ZIP and the old backup ZIP contain no PDF members. Historical PDFs and archives should be preserved, not overwritten or renamed. The local fallback is diagnostic evidence only. A hosted PDF can be called independently verified only after its bytes are retrieved, hashed, and visually reviewed.

## 10. Final reproduction and repository checks

From the clean audit clone at audited source revision `1af9641`, before the report-only delivery commits:

```bash
python3 -B reproduce_all.py
```

Result: exit 0, `SCRIPTS_PASS=8 SCRIPTS_FAIL=0`, total runtime 15.970 seconds on the post-report rerun (the preceding final run took 15.985 seconds):

- `verify_all.py`: PASS, 36/36 checks;
- Phase A verifier: PASS, 35/35 rows;
- Phase A table generator: PASS, 25 printed cases and 35 verification rows;
- manuscript assembler: PASS, 54 labels and clean references/citations;
- Tables 1–6 CSV check: PASS, 6/6 tables, 25 rows, 75 row instances, 525 cells, 216 generator coefficients;
- Phase 5.2 regression: PASS;
- Phase 10 quotient regression: PASS, 23/23 subspaces;
- flat source ZIP TeX freshness: PASS.

Additional final checks:

```bash
python3 -B build/protected_block_check.py
python3 -B build/assemble.py --guard-only --pdf-text /tmp/skew-twist-phaseH.AxXZFk/phaseH-build/output/main_research_paper.txt
python3 -B examples/phaseA/phaseA_table_check.py
git diff --check
```

All exited 0. The protected audit passed, the declaration guard passed, the six-table checker passed, and `git diff --check` passed. The current TeX and flat-ZIP hashes were identical before and after the final reproduction. The repository was clean at HEAD before this report was written; this report is the intended new documentation file, and no source or build file was changed.

After the report was written, both `python3 -B reproduce_all.py` and `python3 -B build/protected_block_check.py` were rerun and exited 0 again: `SCRIPTS_PASS=8 SCRIPTS_FAIL=0` and `PROTECTED_BLOCK_AUDIT=PASS`. The post-report logs are `reproduce-final-after-report.log` and `protected-final-after-report.log`.

Local audit evidence is retained under `/tmp/skew-twist-phaseH.AxXZFk/phaseH-build/output/`, including `reproduce-final.log`, `protected-final.log`, `reproduce-final-after-report.log`, `protected-final-after-report.log`, `diagnostics-summary.txt`, `mechanical-audit-console.txt`, `pdf-table-audit-final-console.txt`, `section-float-audit.json`, `geometry-audit.json`, `pdf-inventory.json`, and hosted-metadata JSON/text files.

## 11. Remaining actions and limitations

1. Retrieve the hosted release ZIP/artifact through an authorized route and verify the ZIP digest, nested PDF bytes, page count, and hashes. The release-note and Phase 24 PDF identities remain unverified locally.
2. Resolve the legacy fixed-hash guard deliberately. Do not silently replace `584db6b9…` or disable the guard without an authorized decision; the current archive hash is `0bf3624a…`, while `6a15b82c…` is a separate historical identity.
3. Perform human visual review of all 36 fallback pages and of the hosted PDF when available, including tables, equations, references, fonts, glyphs, page size, and margins. Automated checks do not approve those items.
4. Keep the ShuklaArXiv2026, Galindo correction, and Sok2021 author-review items open unless the authors provide new evidence or decisions.
5. PR #1 remains open and unmerged. No release or submission was performed by this audit.

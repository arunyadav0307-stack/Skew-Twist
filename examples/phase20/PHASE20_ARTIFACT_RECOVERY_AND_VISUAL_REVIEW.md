# Phase 20 — Artifact Recovery and Visual Review

## Final verdict

**HOLD — ARTIFACT RETRIEVAL FAILED**

Remote recovery of the exact Phase 18 PDF succeeded: GitHub's recovery runner
downloaded original run `52040100624` artifact `17948350824`, and the resulting
public GitHub Release asset has the expected SHA-256 digest. However, this
sandbox could not save the actual PDF bytes or render their pages. Direct
GitHub Actions and Release Asset downloads failed at external storage hosts,
and the available page/PDF retrieval tool returned parsed text rather than
rendered page images.

Therefore the independent 30-page visual inspection is **not complete**. This
is not a visual-pass verdict, and no visual or mathematical correctness claim
is made. The hold concerns local byte retrieval/rendering despite the successful
remote recovery.

## 1. Verification

Phase 18 and Phase 19 reports were read before recovery. The initial Phase 20
state was:

| Item | Verified state |
|---|---|
| Branch | `arena/fbca6d70-skew-twist` |
| Initial local and remote HEAD | `70745f6a162ca4142037283d8aa14b5056bb72de` |
| Initial worktree | Clean |
| PR #1 | `OPEN`, `mergedAt: null`, base `main` |
| Phase 18 run | `52040100624`, `success` |
| Phase 18 run HEAD | `1024f18d6c1c2efc2507ae779f640b6cf780d0fd` |
| Original artifact | `manuscript-phase18-build`, ID `17948350824` |
| Original artifact state | Unexpired; expires `2027-01-10T01:49:02Z` |
| Original artifact ZIP size | `434582` bytes |
| Original artifact ZIP digest | `sha256:ebfe7a4854366b03104f90b5ebae6a2d820ef74e02e2d72874a86a7e17f19548` |
| Expected generated-PDF SHA-256 | `663ce49a31622ec800d72880e0759b48d10a27ea8cdb1887c3e6e0f091b9ee9b` |

Run URLs:

- Phase 18 run: https://github.com/arunyadav0307-stack/Skew-Twist/actions/runs/52040100624
- Original artifact API: https://api.github.com/repos/arunyadav0307-stack/Skew-Twist/actions/artifacts/17948350824

The Phase 18 annotations had already reported `STATUS=PASS`, three completed
passes, 30 generated/reference pages, and the expected generated-PDF hash. The
Phase 19 report had correctly recorded that no independent visual review had
been possible.

## 2. Recovery method

### Sandbox retrieval attempts

Authenticated GitHub CLI and the official Actions artifact API were tried. Both
failed with an external-host `EOF` before returning artifact bytes. The official
release-asset API and CLI routes were also tried after creating a recovery
release; they failed at the external asset host. A direct `curl` request failed
with `SSL_ERROR_SYSCALL` while connecting to `release-assets.githubusercontent.com`.
No generated PDF was substituted from either preserved reference PDF.

There were no pre-existing GitHub Release assets in the repository.

### Recovery workflow

A recovery-only workflow was added at:

```text
.github/workflows/manuscript-recovery.yml
```

It is triggered only when that workflow file itself is pushed to
`arena/fbca6d70-skew-twist`; ordinary manuscript commits do not trigger it. It
uses a same-repository push token with `contents: write` for a GitHub Release
and `actions: read` solely to attempt recovery of the original Actions artifact.
It does not commit generated output, modify the source ZIP, overwrite either
reference PDF, submit the paper, or merge PR #1.

Workflow commits:

```text
5c569f538f45f49064e994fa024fc1862c27220d
  initial recovery route

a8b5894778ec1a41b520161e6f096e1a148073aa
  prefer the original Phase 18 artifact and label any fresh rebuild
```

The first recovery run, `52041208474`, performed a fresh rebuild because the
original artifact could not be downloaded in the sandbox. Its release asset has
digest `sha256:923813e0d598aa76c8b7f7a0e71660ab64e26d1c8f8cebae775154b024e9ea8d`,
which is **not** the expected Phase 18 PDF hash. That fresh-rebuild release
(`phase20-recovery-52041208474-1`) is not authoritative for this review.

The revised workflow then attempted the original artifact directly on the
GitHub-hosted runner. Recovery run `52041687581` succeeded in 14 seconds. Its
original-artifact step succeeded, the TeX installation step was skipped, and
the release-publication step succeeded. Run annotations reported:

```text
Recovery source: RECOVERY_SOURCE=original-phase18-artifact
Recovery PDF SHA-256: 663ce49a31622ec800d72880e0759b48d10a27ea8cdb1887c3e6e0f091b9ee9b
```

Recovery run URL:

https://github.com/arunyadav0307-stack/Skew-Twist/actions/runs/52041687581

### Exact recovered Release asset

The workflow created a draft release, which was then published through the
authenticated GitHub API for retrieval testing. The exact asset is now public:

```text
Release tag: phase20-recovery-52041687581-1
Release ID: 499078331
Release URL: https://github.com/arunyadav0307-stack/Skew-Twist/releases/tag/phase20-recovery-52041687581-1
Asset ID: 949770436
Asset name: main_research_paper.pdf
Asset size: 386018 bytes
Asset digest reported by GitHub: sha256:663ce49a31622ec800d72880e0759b48d10a27ea8cdb1887c3e6e0f091b9ee9b
Asset URL: https://github.com/arunyadav0307-stack/Skew-Twist/releases/download/phase20-recovery-52041687581-1/main_research_paper.pdf
Release draft: false
```

The runner-computed hash and GitHub's asset digest both match the expected
Phase 18 PDF hash. This is strong remote identity evidence, but it is **not** a
local `sha256sum` result: no actual PDF bytes were saved in the sandbox.

The public asset was readable by the page/PDF retrieval tool as parsed text;
the response reported 14 text chunks. That text retrieval is not a rendered-page
inspection, and parser artifacts in mathematical text or email addresses are
not treated as proven visual defects.

## 3. Hash and byte-retrieval result

| Check | Result |
|---|---|
| Original Phase 18 artifact identity | Verified through Actions API metadata |
| Original artifact recovered by GitHub-hosted runner | **PASS**, run `52041687581` |
| Runner-computed recovered-PDF SHA-256 | `663ce49a31622ec800d72880e0759b48d10a27ea8cdb1887c3e6e0f091b9ee9b` |
| GitHub Release asset digest | `sha256:663ce49a31622ec800d72880e0759b48d10a27ea8cdb1887c3e6e0f091b9ee9b` |
| Expected-versus-recovered hash comparison | **MATCH at remote metadata/runner level** |
| Local downloaded-byte SHA-256 | **NOT PERFORMED — no PDF bytes saved** |
| Local PDF integrity/page inspection | **NOT PERFORMED — no local PDF bytes** |
| Rendered page images | **UNAVAILABLE** |

The earlier fresh-rebuild asset's different digest is recorded above and must
not be confused with the exact recovered asset.

## 4. Page-by-page visual inspection

**Not performed.** The exact PDF exists as a GitHub Release asset, but this
environment could not obtain local bytes or rendered page images. No page is
claimed as visually reviewed.

| PDF page | Visual review result |
|---:|---|
| 1 | NOT PERFORMED — local PDF bytes/rendering unavailable |
| 2 | NOT PERFORMED — local PDF bytes/rendering unavailable |
| 3 | NOT PERFORMED — local PDF bytes/rendering unavailable |
| 4 | NOT PERFORMED — local PDF bytes/rendering unavailable |
| 5 | NOT PERFORMED — local PDF bytes/rendering unavailable |
| 6 | NOT PERFORMED — local PDF bytes/rendering unavailable |
| 7 | NOT PERFORMED — local PDF bytes/rendering unavailable |
| 8 | NOT PERFORMED — local PDF bytes/rendering unavailable |
| 9 | NOT PERFORMED — local PDF bytes/rendering unavailable |
| 10 | NOT PERFORMED — local PDF bytes/rendering unavailable |
| 11 | NOT PERFORMED — local PDF bytes/rendering unavailable |
| 12 | NOT PERFORMED — local PDF bytes/rendering unavailable |
| 13 | NOT PERFORMED — local PDF bytes/rendering unavailable |
| 14 | NOT PERFORMED — local PDF bytes/rendering unavailable |
| 15 | NOT PERFORMED — local PDF bytes/rendering unavailable |
| 16 | NOT PERFORMED — local PDF bytes/rendering unavailable |
| 17 | NOT PERFORMED — local PDF bytes/rendering unavailable |
| 18 | NOT PERFORMED — local PDF bytes/rendering unavailable |
| 19 | NOT PERFORMED — local PDF bytes/rendering unavailable |
| 20 | NOT PERFORMED — local PDF bytes/rendering unavailable |
| 21 | NOT PERFORMED — local PDF bytes/rendering unavailable |
| 22 | NOT PERFORMED — local PDF bytes/rendering unavailable |
| 23 | NOT PERFORMED — local PDF bytes/rendering unavailable |
| 24 | NOT PERFORMED — local PDF bytes/rendering unavailable |
| 25 | NOT PERFORMED — local PDF bytes/rendering unavailable |
| 26 | NOT PERFORMED — local PDF bytes/rendering unavailable |
| 27 | NOT PERFORMED — local PDF bytes/rendering unavailable |
| 28 | NOT PERFORMED — local PDF bytes/rendering unavailable |
| 29 | NOT PERFORMED — local PDF bytes/rendering unavailable |
| 30 | NOT PERFORMED — local PDF bytes/rendering unavailable |

The requested visual checklist remains pending in full:

| Review area | Result |
|---|---|
| Title page and author/affiliation formatting | NOT REVIEWED |
| Abstract and keywords | NOT REVIEWED |
| Every theorem and proof environment | NOT REVIEWED |
| Mathematical symbols, subscripts, superscripts, matrices, and equations | NOT REVIEWED |
| Tables and figures/captions | NOT REVIEWED |
| Page breaks, spacing, headers, footers, and page numbering | NOT REVIEWED |
| Fonts and glyphs | NOT REVIEWED |
| Citations, links, bibliography, and final reference pages | NOT REVIEWED |
| Blank pages, clipping, overflow, missing glyphs, and malformed formulas | NOT REVIEWED |

## 5. Source and reference comparison

The canonical source archive was rechecked locally:

```text
submission/latex_source_flat.zip
SHA-256: 6a15b82c329573b89645b5b9ea7ffa3adaa50fb42a9485283c8df92e54ac5aca
CRC/structure: PASS; exactly three flat members
```

The preserved reference PDFs remain unchanged and byte-identical:

```text
main_research_paper.pdf and submission/main_research_paper.pdf
SHA-256 for each: 00bf6f7698e24b944531bf57db4ace43bf34840ccf32f14c0365c201a1bcd98a
```

`source_paper/main.pdf` is a separate, distinct earlier paper documented in the
Phase 0 audit; it was not used as a substitute for the generated manuscript.

| Comparison | Result |
|---|---|
| Exact recovered asset identity versus Phase 18 expected hash | **MATCH remotely**, as detailed above |
| Actual generated PDF versus canonical TeX source | NOT PERFORMED — no local PDF bytes/rendering |
| Actual generated PDF versus preserved reference PDF | NOT PERFORMED — no local PDF bytes/rendering |
| Independent page-count/page-size comparison | NOT PERFORMED; Phase 18 CI metadata reports 30 pages and `612 x 792 pts` for both |
| Intended manuscript changes | NONE; Phase 20 changed only recovery workflow/report material |
| Unintended visual changes | UNDETERMINED — rendered pages unavailable |
| Citation/reference link destinations and bibliography rendering | NOT REVIEWED |
| Suspicious layout or font differences | UNDETERMINED — rendered pages unavailable |

Matching remote hashes establish asset identity, not visual equivalence. No
visual conclusion was inferred from matching page counts or hashes.

## 6. Mathematical safety and corrections

No theorem statement, proof body, or other substantive mathematical source was
changed. No mathematical correctness claim is made from CI status, parsed PDF
text, or asset identity.

No visual correction can be identified without rendered-page inspection. If a
rendering issue is found after retrieval, record its exact source location and
propose the smallest correction; do not silently rewrite substantive mathematics.

## 7. Exact next action

On a network-enabled machine, download the **exact** recovered Release asset
into an empty directory and independently calculate its hash:

```bash
gh release download phase20-recovery-52041687581-1 \
  --pattern main_research_paper.pdf \
  --dir /path/to/an/empty-directory

sha256sum /path/to/an/empty-directory/main_research_paper.pdf
```

The expected result is:

```text
663ce49a31622ec800d72880e0759b48d10a27ea8cdb1887c3e6e0f091b9ee9b
```

Alternatively, retrieve the original Actions artifact directly:

```bash
gh run download 52040100624 \
  --name manuscript-phase18-build \
  --dir /path/to/an/empty-directory
```

After verifying the bytes, render and inspect **all 30 pages**, complete the
checklist above, and compare the actual generated PDF with the canonical source
and preserved reference. Do not use the earlier fresh-rebuild release
`phase20-recovery-52041208474-1` as the exact Phase 18 artifact; its digest is
`923813e0d598aa76c8b7f7a0e71660ab64e26d1c8f8cebae775154b024e9ea8d`.

Only after that inspection can the verdict be changed to
`ARTIFACT RECOVERED — VISUAL REVIEW PASS` or
`ARTIFACT RECOVERED — MINOR ISSUES`, or to
`HOLD — PDF QUALITY ISSUE` if a defect is found.

## Repository and submission scope

Only the recovery workflow and this Phase 20 report are intended repository
changes. No generated PDF, artifact archive, or generated log is committed.
The source ZIP and both preserved reference PDFs are unchanged. PR #1 remains
open and unmerged, `main` is not modified, and the paper was not submitted.

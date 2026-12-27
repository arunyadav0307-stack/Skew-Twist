# Phase 18 — External Clean Build and Reproducibility Report

## Scope and starting state

Phase 18 prepared a reproducible standard-LaTeX build route for the exact
`submission/latex_source_flat.zip`. It did not modify theorem statements or proof
bodies, replace either reference PDF, submit the manuscript, or merge PR #1.

- Branch: `arena/fbca6d70-skew-twist`.
- Starting commit: `0be46b35d5b130de0030b3555c82bc52183b0d26`.
- PR #1 was **OPEN**, with `mergedAt: null`, at the start and end of this phase.
- The worktree was clean at the start.
- The Phase 17 report was read and its source/ZIP/PDF hashes were confirmed.
- The final report commit hash is recorded by Git rather than embedded here,
  because embedding it would change the commit being described.

## Build route selected

The primary route is a standard Linux machine with a complete TeX Live
installation. The optional repository route is a narrowly scoped GitHub Actions
workflow using an `ubuntu-24.04` hosted runner and Ubuntu's standard TeX Live and
Poppler packages.

The workflow has:

- a `pull_request` trigger for `opened`, `synchronize`, and `reopened`, with a job
  condition restricting execution to PR #1;
- a `workflow_dispatch` trigger for use after an authorized maintainer registers
  the workflow on the default branch;
- no `push` trigger;
- artifact upload only for the generated PDF and logs;
- no journal-submission step and no PR merge step.

GitHub's documentation states that `workflow_dispatch` requires the workflow file
on the default branch. This task does not authorize pushing to `main`, so the
branch-only manual-dispatch route was not treated as available. The PR-scoped
trigger was added as an alternative that does not require changing `main`.

## Files created or changed

| File | Purpose |
|---|---|
| `submission/REPRODUCIBLE_BUILD.md` | Installation, clean extraction, exact commands, pass order, checks, log preservation, warning classification, and CI instructions |
| `submission/build_manuscript.sh` | Executable clean-ZIP build script with fatal-error handling, complete logs, PDF checks, page-count comparison, and reference-PDF protection |
| `.github/workflows/manuscript-build.yml` | PR #1-scoped/manual hosted build with artifact upload |
| `examples/phase18/PHASE18_REPRODUCIBLE_BUILD_REPORT.md` | This Phase 18 record |

The build-script commit was `a93504759260966730cbca340e561d4d19cabbe8`.
The PR-scoped workflow revision was `efce600d8df3620d174fda4eb5b9295f56bcd1fb`.
Both commits were pushed only to `arena/fbca6d70-skew-twist`.

## Source and reference identity confirmed

```text
submission/latex_source_flat.zip
SHA-256: 6a15b82c329573b89645b5b9ea7ffa3adaa50fb42a9485283c8df92e54ac5aca

main_research_paper.tex
SHA-256: f4a3db3ffe9954dc8b9e2293bf7c9bddf05b2d32d037d1b4f7ab8fee17c66722

source_paper/elsarticle.cls
SHA-256: 40af0200a8ad6777126f93bf7be6ab3046fa7c3ef1073307f0809703602e59da

source_paper/elsarticle-num.bst
SHA-256: f04dfa2f78d0198ab8e4055b609dc0b91bdb730743cbbd549d84270f20d11394
```

The ZIP contains exactly `main_research_paper.tex`, `elsarticle.cls`, and
`elsarticle-num.bst` as flat members. `unzip -t` and Python CRC/structure checks
passed. No generated log, local font override, or temporary file was added.

Both preserved PDFs remain byte-identical and unchanged:

```text
main_research_paper.pdf and submission/main_research_paper.pdf
458722 bytes; 30 pages
SHA-256: 00bf6f7698e24b944531bf57db4ace43bf34840ccf32f14c0365c201a1bcd98a
```

## Automated build script

Run on a machine with the required tools:

```bash
submission/build_manuscript.sh /path/to/an/empty/output-directory
```

The script uses paths derived from its own location, not hard-coded machine
paths. It creates a fresh temporary extraction and a separate empty output
directory. It refuses to use the repository root or `submission/` as the output
directory and checks that the output PDF does not resolve to either reference
PDF.

The script performs the following operations:

1. Checks the expected ZIP SHA-256, CRC/integrity, and exact member list.
2. Extracts into a new temporary directory and verifies all three members.
3. Checks `pdflatex`, `kpsewhich`, Poppler tools, and required TeX Live files,
   including T1/EC support through `ecrm1200.tfm`.
4. Runs three `pdflatex` passes, with up to two additional passes only if TeX
   requests a rerun.
5. Saves `passN.console.log` and `passN.tex.log` for every pass, plus a combined
   `build.log`.
6. Rejects nonzero engine exits, `!`/`Fatal error`/`Emergency stop` diagnostics,
   missing PDFs, final undefined citations/references, missing glyphs, and
   unresolved `??` markers.
7. Copies the generated PDF only to the separate output directory as
   `main_research_paper.pdf`; it never writes to either reference-PDF path.
8. Validates the result with `pdfinfo`, `pdftotext`, and `pdffonts`, records its
   page count/page size, and compares the page count with the 30-page reference.
   A page-count mismatch fails by default; `ALLOW_PAGE_COUNT_MISMATCH=1` is an
   explicit exception requiring manual layout review.
9. Rechecks both reference-PDF hashes before reporting `STATUS=PASS`.

The expected output is:

```text
<empty-output-directory>/main_research_paper.pdf
```

The bibliography is inline, so no BibTeX pass is required. The complete operator
instructions and manual command sequence are in
`submission/REPRODUCIBLE_BUILD.md`.

## Local verification results

| Check | Result |
|---|---|
| `bash -n submission/build_manuscript.sh` | **PASS** |
| Script mode | **755**, executable |
| Hard-coded home-path scan | **PASS**: no `/home`, `/Users`, or checkout-specific path |
| Negative script test without `pdflatex` | Expected exit **1**: `required command is unavailable: pdflatex`; status file recorded `STATUS=FAIL`; both reference hashes unchanged |
| Workflow YAML parse with PyYAML 6.0.2 | **PASS** |
| Workflow trigger/scope scan | **PASS**: PR #1 condition and manual trigger present; no push, merge, or journal-submission step |
| `python3 -B verify_all.py` | **PASS: 36/36 checks** |
| ZIP CRC and structure | **PASS**: three expected flat members; `testzip() = None` |
| Citation/label audit | **PASS**: 48 unique labels; 122 reference occurrences; 58 citation occurrences covering 28 keys; 28 bibliography entries; no missing or uncited keys |
| Relocated assembler reproducibility | **PASS**: temporary `git archive` copy generated 1,673 lines byte-identical to `main_research_paper.tex`; manuscript SHA-256 unchanged |
| `git diff --check` | **PASS** at each staged validation |

The negative script test was only a missing-tool check. It was **not** a LaTeX
compilation and produced no manuscript PDF.

## External build status

### Manual dispatch attempt

The following command was attempted once after the initial workflow commit:

```bash
gh workflow run manuscript-build.yml --ref arena/fbca6d70-skew-twist
```

It returned:

```text
HTTP 404: Not Found
https://api.github.com/repos/arunyadav0307-stack/Skew-Twist/actions/workflows/manuscript-build.yml
```

The remote workflow file existed in the branch tree, but the Actions workflow
list returned `total_count: 0`. GitHub's documented default-branch requirement
for `workflow_dispatch` explains why a branch-only manual workflow cannot be
assumed to be registered. No run ID was created.

### PR-scoped trigger attempt

After adding the PR #1-scoped `pull_request` trigger and pushing `efce600`, the
following checks were made:

```text
gh pr checks 1
=> no checks reported on the 'arena/fbca6d70-skew-twist' branch

gh pr view 1 --json statusCheckRollup
=> {"statusCheckRollup":[]}

gh api repos/arunyadav0307-stack/Skew-Twist/actions/runs?event=pull_request
=> total_count: 0

gh api repos/arunyadav0307-stack/Skew-Twist/actions/workflows
=> total_count: 0
```

The repository Actions-permissions endpoint also returned HTTP 403,
`Resource not accessible by integration`. No approval-required run appeared, and
no workflow was executed. No further dispatch or download attempts were made.

### Result

**The build workflow is prepared but not executed.** There is no external run ID,
no CI-generated PDF, no CI build log, and no artifact to inspect. The local YAML
parse is not a substitute for GitHub registration or execution. No external
standard compilation success is claimed.

## Remaining requirements

1. Use a standard Linux machine with full TeX Live and run:

   ```bash
   submission/build_manuscript.sh /path/to/an/empty/output-directory
   ```

   Alternatively, an authorized maintainer must make the Actions workflow
   executable and approve any approval-required PR run. After a real run exists,
   inspect it with:

   ```bash
   gh pr checks 1
   gh run list --workflow manuscript-build.yml --branch arena/fbca6d70-skew-twist
   gh run view <actual-run-id> --log
   gh run download <actual-run-id> --name manuscript-phase18-build
   ```

   A manual dispatch can be used only after an authorized maintainer registers
   the workflow on the default branch:

   ```bash
   gh workflow run manuscript-build.yml --ref arena/fbca6d70-skew-twist
   ```

2. Preserve every pass log and the uploaded artifact. Inspect the complete final
   log for fatal errors, undefined citations/references, missing glyphs, rerun
   requests, and typographic warnings.
3. Validate the generated PDF with `pdfinfo`, `pdftotext`, and `pdffonts`; render
   every page and inspect layout, fonts, citations, labels, and references.
   Record the actual page count and SHA-256. Do not require the new PDF hash to
   equal the preserved reference hash, and do not overwrite either reference.
4. Investigate the preserved reference's Letter media boxes versus the class's
   `a4paper` declaration in the actual standard build. The reference PDF is not
   evidence of a clean standard-TeX-Live compilation.
5. The Phase 16 author-input items remain open. This phase does not clear those
   items or authorize journal submission.

## Final verdict

**BLOCKED — BUILD CONFIGURATION ERROR**

The reproducible script and workflow are prepared, but the external CI route could
not be registered or executed with the available configuration: manual dispatch
returned 404 under GitHub's default-branch rule, the PR-scoped push produced no
checks or runs, and the Actions-permissions endpoint returned 403. The standard
Linux route remains documented but was not executed in this isolated environment.

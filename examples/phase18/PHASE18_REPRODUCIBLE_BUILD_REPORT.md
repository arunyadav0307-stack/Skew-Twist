# Phase 18 — External Clean Build and Reproducibility Report

## Scope and starting state

Phase 18 prepared and executed a reproducible standard-LaTeX build route for the
exact `submission/latex_source_flat.zip`. It did not modify theorem statements or
proof bodies, replace either reference PDF, submit the manuscript, or merge PR #1.

- Branch: `arena/fbca6d70-skew-twist`.
- Starting commit: `0be46b35d5b130de0030b3555c82bc52183b0d26`.
- PR #1 was **OPEN**, with `mergedAt: null`, at the start of Phase 18.
- The worktree was clean at the start.
- The Phase 17 report was read and its source/ZIP/PDF hashes were confirmed.
- The final report commit hash is recorded by Git rather than embedded here,
  because embedding it would change the commit being described.

## Build route and files

The primary route is a standard Linux machine with a complete TeX Live
installation. The executed repository route uses a GitHub Actions `pull_request`
trigger restricted by the job to PR #1, an `ubuntu-24.04` hosted runner, and
Ubuntu's standard TeX Live and Poppler packages. A `workflow_dispatch` trigger is
also present for use after an authorized maintainer registers the workflow on the
default branch. There is no `push` trigger, journal-submission step, or merge
step.

Files created or changed:

| File | Purpose |
|---|---|
| `submission/REPRODUCIBLE_BUILD.md` | Installation, clean extraction, exact commands, pass order, checks, log preservation, warning classification, and CI instructions |
| `submission/build_manuscript.sh` | Executable clean-ZIP build script with fatal-error handling, complete logs, PDF checks, page-count comparison, and reference-PDF protection |
| `.github/workflows/manuscript-build.yml` | PR #1-scoped/manual hosted build, artifact upload, and validation-metadata annotations |
| `examples/phase18/PHASE18_REPRODUCIBLE_BUILD_REPORT.md` | This Phase 18 record |

The initial build files were committed as `a93504759260966730cbca340e561d4d19cabbe8`.
Subsequent commits fixed CI scoping, shell error handling, rerun detection, and
validation reporting. All changes were pushed only to
`arena/fbca6d70-skew-twist`; `main` was not modified.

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

Both preserved reference PDFs remain byte-identical and unchanged:

```text
main_research_paper.pdf and submission/main_research_paper.pdf
458722 bytes; 30 pages
SHA-256: 00bf6f7698e24b944531bf57db4ace43bf34840ccf32f14c0365c201a1bcd98a
```

## Reproducible build procedure

On a machine with full TeX Live and Poppler installed, run:

```bash
submission/build_manuscript.sh /path/to/an/empty/output-directory
```

The script derives paths from its own location rather than using hard-coded
machine-specific paths. It creates a fresh temporary extraction and a separate
empty output directory. It refuses to use the repository root or `submission/`
as the output directory and checks that the output PDF does not resolve to
either reference PDF.

The procedure is:

1. Verify the expected ZIP SHA-256, CRC/integrity, and exact three-member list.
2. Extract into a new temporary directory and verify all three members.
3. Check `pdflatex`, `kpsewhich`, Poppler tools, and required TeX Live files,
   including T1/EC support through `ecrm1200.tfm`.
4. Run three `pdflatex` passes, with up to two additional passes only for actual
   rerun/undefined-reference warnings.
5. Save `passN.console.log` and `passN.tex.log` for every pass, plus a combined
   `build.log`.
6. Reject nonzero engine exits, `!`/`Fatal error`/`Emergency stop` diagnostics,
   missing PDFs, final undefined citations/references, missing glyphs, and
   unresolved `??` markers.
7. Copy the generated PDF only to the separate output directory as
   `main_research_paper.pdf`; never write to either reference-PDF path.
8. Validate the result with `pdfinfo`, `pdftotext`, and `pdffonts`, record its
   page count/page size, and compare the page count with the 30-page reference.
   A mismatch fails by default; `ALLOW_PAGE_COUNT_MISMATCH=1` is an explicit
   exception requiring manual layout review.
9. Recheck both reference-PDF hashes before reporting `STATUS=PASS`.

The bibliography is inline, so no BibTeX pass is required. The complete operator
instructions, manual commands, required packages, and fatal-versus-nonfatal
warning guidance are in `submission/REPRODUCIBLE_BUILD.md`.

The script also handles two diagnostics found during hosted testing:

- an empty Bash array under `set -u` is no longer expanded unsafely when TeX does
  not create a log;
- the rerun detector no longer mistakes the package path
  `rerunfilecheck.sty` for an actual rerun request. It now looks for specific
  rerun and undefined-reference warnings.

## Local verification results

| Check | Result |
|---|---|
| `bash -n submission/build_manuscript.sh` | **PASS** |
| Script mode | **755**, executable |
| Hard-coded home-path scan | **PASS**: no `/home`, `/Users`, or checkout-specific path |
| Negative script test without `pdflatex` | Expected exit **1**: `required command is unavailable: pdflatex`; status file recorded `STATUS=FAIL`; both reference hashes unchanged |
| Workflow YAML parse and all `run` block shell syntax checks with PyYAML 6.0.2 | **PASS** |
| Workflow trigger/scope scan | **PASS**: PR #1 condition and manual trigger present; no push, merge, or journal-submission step |
| `python3 -B verify_all.py` | **PASS: 36/36 checks** |
| ZIP CRC and structure | **PASS**: three expected flat members; `testzip() = None` |
| Citation/label audit | **PASS**: 48 unique labels; 122 reference occurrences; 58 citation occurrences covering 28 keys; 28 bibliography entries; no missing or uncited keys |
| Relocated assembler reproducibility | **PASS**: temporary `git archive` copy generated 1,673 lines byte-identical to `main_research_paper.tex`; manuscript SHA-256 unchanged |
| `git diff --check` | **PASS** at each staged validation |

The negative script test was only a missing-tool check. It was **not** a LaTeX
compilation and produced no manuscript PDF.

## Hosted execution history

GitHub requires a `workflow_dispatch` workflow file to be on the default branch.
The initial branch-only manual command returned HTTP 404:

```bash
gh workflow run manuscript-build.yml --ref arena/fbca6d70-skew-twist
```

The PR-scoped trigger was therefore added without pushing to `main`. Early PR
runs failed during the build step. Diagnostic annotations identified the false
rerun match described above; the shell error-handling issue was also corrected.
The final workflow includes read-only validation annotations for the build
status, generated PDF hash, page count, page size, and completed pass count.

The successful hosted runs are:

| Run | Commit | Conclusion | Result |
|---|---|---|---|
| `52039549912` | `e7d2db420887aa783c35335e9ddcbbd65166ccfb` | **SUCCESS** | Clean build and artifact upload completed |
| `52039780293` | `293e01eacf672bf34bcc0e494ac8e41b6ea6d100` | **SUCCESS** | Clean build, artifact upload, and validation annotations completed |

Run `52039780293` is:

```text
URL: https://github.com/arunyadav0307-stack/Skew-Twist/actions/runs/52039780293
Event: pull_request
Job: build (ID 160905559948)
Conclusion: success
Completed passes: 3
Build status: PASS
Artifact: manuscript-phase18-build (ID 17948355882, 434584 bytes)
```

The successful run predates the final documentation-only updates; those updates
do not change the source ZIP, build script, or workflow inputs. The final PR
synchronization is checked separately after the documentation is pushed.

## Generated PDF validation

The validation annotations from run `52039780293` report:

```text
STATUS=PASS
COMPLETED_PASSES=3
GENERATED_PAGES=30
REFERENCE_PAGES=30
GENERATED_PAGE_SIZE=612 x 792 pts (letter)
REFERENCE_PAGE_SIZE=612 x 792 pts (letter)
Generated PDF size: 386018 bytes
Generated PDF SHA-256: e1ba8e21d0cacdb2f2e78eb2f47a2fdd28cba16f846cda8f86d93d433802ca3d
```

Thus the hosted standard build completed three passes, produced a nonempty PDF,
passed the script's `pdfinfo`/`pdftotext`/`pdffonts` checks, had no detected fatal
errors or unresolved final citations/references/missing glyphs/`??` markers, and
matched the reference page count and page size. The reference PDFs remained
unchanged.

### Independent inspection limitation

The sandbox could not download the earlier successful artifact because the
external artifact host returned `EOF`; the GitHub API artifact endpoint redirected
to the same inaccessible host. The latest artifact was therefore not independently
downloaded for a second visual review. No claim of an independent visual inspection
of the newly generated PDF is made. The successful hosted build and its automated
checks are reported separately from that remaining manual review.

## Remaining requirements

1. On a network-enabled machine, download the artifact and inspect every rendered
   page, including the title, tables, equations, references, fonts/glyphs, and
   page layout:

   ```bash
   gh run download 52039780293 --name manuscript-phase18-build --dir <empty-directory>
   ```

   The artifact contains the generated PDF and complete logs. Record any manual
   visual findings separately; do not overwrite the preserved reference PDFs.
2. For an independent standard-Linux build, run:

   ```bash
   submission/build_manuscript.sh /path/to/an/empty/output-directory
   ```

3. For future hosted runs, inspect the actual PR run and approval state:

   ```bash
   gh pr checks 1
   gh run list --workflow manuscript-build.yml --branch arena/fbca6d70-skew-twist
   gh run view <actual-run-id> --log
   ```

   A manual dispatch can be used only after an authorized maintainer registers
   the workflow on the default branch:

   ```bash
   gh workflow run manuscript-build.yml --ref arena/fbca6d70-skew-twist
   ```

4. Preserve every pass log and artifact. Investigate any future fatal error,
   undefined citation/reference, missing glyph, rerun request, page-count change,
   or visual layout difference before using the output.
5. The Phase 16 author-input items remain open. This phase does not clear those
   items or authorize journal submission.

## Final verdict

**EXTERNAL STANDARD BUILD PASS**

This verdict is based on actual successful GitHub Actions runs, including run
`52039780293`, whose clean build completed with `STATUS=PASS`, three passes, a
30-page PDF, matching page size, and the generated PDF hash recorded above. The
independent artifact download/visual review remains a documented follow-up and is
not represented as completed. The manuscript was not submitted and PR #1 was not
merged.

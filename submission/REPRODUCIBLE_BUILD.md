# Reproducible manuscript build

## Status and scope

This is a build procedure for the exact source archive in this repository. It is
not a journal submission step and does not merge or modify PR #1. The preserved
PDFs are reference artifacts, not build destinations.

The Phase 18 build route is a standard Linux machine with a complete TeX Live
installation. A GitHub Actions workflow is also supplied for a hosted Ubuntu
runner. It has a pull-request trigger restricted by the job to PR #1, plus a
manual-dispatch trigger for use after default-branch registration. There is no
push trigger. A workflow file's presence is not an execution result. Phase 18
subsequently observed successful run `52039780293` with `STATUS=PASS`; see
`examples/phase18/PHASE18_REPRODUCIBLE_BUILD_REPORT.md` for the exact PDF metadata
and the remaining independent artifact-visual-inspection limitation.

## Exact source identity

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

The ZIP must contain exactly these flat members:

```text
elsarticle-num.bst
elsarticle.cls
main_research_paper.tex
```

The preserved reference PDFs are `main_research_paper.pdf` and
`submission/main_research_paper.pdf`. Both are 458,722 bytes, 30 pages, and have
SHA-256 `00bf6f7698e24b944531bf57db4ace43bf34840ccf32f14c0365c201a1bcd98a`.
They are not overwritten by the build script.

## TeX Live installation

Use a full, current TeX Live installation. On Debian/Ubuntu, the package sets
used by the supplied hosted workflow are:

```bash
sudo apt update
sudo apt install -y --no-install-recommends \
  texlive-latex-base texlive-latex-recommended texlive-latex-extra \
  texlive-fonts-recommended texlive-fonts-extra \
  poppler-utils unzip
```

A distribution's full TeX Live/`scheme-full` installation is preferable. The
required engine commands include `pdflatex` and `kpsewhich`; PDF inspection
requires `pdfinfo`, `pdftotext`, and `pdffonts` (Poppler).

### Required packages and fonts

| Requirement | Reason |
|---|---|
| LaTeX2e, `article.cls`, `size12.clo` | Base class and 12-point option |
| `fontenc.sty`, `t1enc.def` | The class and manuscript select T1 encoding |
| EC/T1 font metrics and outlines, including `ecrm1200.tfm` | Required for the T1 text fonts; do not substitute invented metrics |
| `graphicx.sty` | Required by `elsarticle.cls` |
| `natbib.sty` | Required unless `nonatbib` is selected |
| `amsmath.sty`, `amssymb.sty`, `amsthm.sty` | Manuscript mathematics and theorem environments |
| `hyperref.sty` | Manuscript links and PDF metadata |

The class conditionally references `expl3.sty`, `xparse.sty`, and `etoolbox.sty`
when `expl3.sty` is detected. Its `geometry` and `fleqn.clo` branches are not
active for the manuscript's current `preprint,12pt` options. `times`/`txfonts`
and `endfloat` are conditional on unused options. A full TeX Live installation
avoids relying on those conditional omissions.

Do not use the historical JS harness, add an AE/`t1cmr.fd` workaround to the
ZIP, or treat the preserved PDF as proof of a clean standard build.

## Automated clean build

From the repository root, run:

```bash
submission/build_manuscript.sh /path/to/an/empty/output-directory
```

If no argument is supplied, the script creates a fresh output directory under
`${TMPDIR:-/tmp}`. The output directory must be empty. It may not be the
repository root or `submission/`; the script also checks that the output PDF
does not resolve to either protected reference PDF.

The script:

1. Verifies the ZIP SHA-256, CRC/integrity, and exact three-member layout.
2. Extracts into a newly created temporary source directory.
3. Checks the engine and required TeX Live files with `kpsewhich`.
4. Runs at least three `pdflatex` passes, allowing up to five only when TeX
   explicitly requests another rerun.
5. Preserves each pass's complete console stream and TeX log.
6. Rejects nonzero engine exits, fatal TeX errors, missing PDFs, unresolved
   final citations/references, unresolved `??` markers, and invalid PDF output.
7. Validates the generated PDF with `pdfinfo`, `pdftotext`, and `pdffonts`, and
   reports its page count and page size.
8. Compares the page count with the preserved 30-page reference. A mismatch is
   a failure by default. `ALLOW_PAGE_COUNT_MISMATCH=1` is an explicit exception
   for an intentional layout change and still requires manual visual review.
9. Verifies that both reference-PDF hashes are unchanged before reporting
   completion.

Expected output filename:

```text
<empty-output-directory>/main_research_paper.pdf
```

The script writes no generated output into either reference-PDF path.

## Equivalent manual commands

The following is the underlying clean-build sequence if the shell script is not
used. Replace the repository placeholder with the actual checkout location on
the build machine:

```bash
set -euo pipefail
repo=/path/to/Skew-Twist
work="$(mktemp -d)"
mkdir "$work/source" "$work/output"
unzip -t "$repo/submission/latex_source_flat.zip"
unzip -q "$repo/submission/latex_source_flat.zip" -d "$work/source"
cd "$work/source"
export TEXMFVAR="$work/texmf-var"
export TEXMFCONFIG="$work/texmf-config"

# Three passes; no BibTeX is needed because the bibliography is inline.
for pass in 1 2 3; do
  if ! pdflatex -interaction=nonstopmode -halt-on-error -file-line-error \
       main_research_paper.tex >"$work/output/pass${pass}.console.log" 2>&1; then
    cat "$work/output/pass${pass}.console.log"
    exit 1
  fi
  cp main_research_paper.log "$work/output/pass${pass}.tex.log"
done

# If the final log requests a rerun, repeat the same command and retain the log.
pdfinfo main_research_paper.pdf
pdftotext main_research_paper.pdf "$work/output/main_research_paper.txt"
pdffonts main_research_paper.pdf > "$work/output/pdffonts.txt"
sha256sum main_research_paper.pdf
```

The automated script additionally checks fatal-log patterns, final unresolved
references, PDF readability, page count, and reference-PDF immutability.

## Citation and reference checks

The archived source has 48 unique labels, 122 `\ref`/`\eqref` occurrences, 58
citation-command occurrences covering 28 unique keys, and 28 `\bibitem`
entries. Every cited key has an entry and every entry is cited. These are static
checks; the compiled final log and PDF must also be inspected.

After the final pass, check for unresolved items:

```bash
grep -niE 'Citation .* undefined|Reference .* undefined|There were undefined references|undefined citations' \
  /path/to/output/pass*.log || true
grep -nF '??' /path/to/output/main_research_paper.txt || true
```

A clean final result has no undefined citations/references, no unresolved `??`
markers, and no remaining rerun request. Inspect citation and cross-reference
link destinations in the rendered PDF as well.

## PDF integrity, layout, and fonts

Run and retain:

```bash
pdfinfo /path/to/output/main_research_paper.pdf
pdftotext /path/to/output/main_research_paper.pdf /path/to/output/main_research_paper.txt
pdffonts /path/to/output/main_research_paper.pdf
sha256sum /path/to/output/main_research_paper.pdf
```

Check that the PDF opens, has a nonzero page count, contains extractable text,
and has the expected fonts embedded. Render every page and inspect the title,
tables, equations, references, page size, margins, and glyphs. The preserved
reference is 30 pages with Letter media boxes (`612 × 792 pt`), while the class
declares `a4paper`; a standard build must be checked explicitly rather than
assuming byte-for-byte or layout equality with that reference. Different TeX
Live versions can also produce different PDF hashes.

## Complete logs and status files

The automated script preserves the following in the separate output directory:

```text
zip-test.log
unzip.log
pdflatex-version.txt
toolchain.txt
reference-pdfinfo.txt
passN.console.log       # complete stdout/stderr for pass N
passN.tex.log           # TeX's own complete log for pass N
build.log               # console and TeX logs concatenated in pass order
main_research_paper.pdf
main_research_paper.txt
pdfinfo.txt
pdftotext.log
pdffonts.txt
pdf-sha256.txt
build-status.txt
```

Keep these files when reporting a build failure. Do not delete a log merely
because the engine returned a zero exit status.

## Fatal errors versus nonfatal warnings

| Log/output condition | Required handling |
|---|---|
| Nonzero `pdflatex` exit | Fatal build failure; retain and inspect the complete log |
| A line beginning `!`, `Fatal error`, or `Emergency stop` | Fatal TeX error; do not accept the PDF |
| Missing/empty PDF, `pdfinfo` failure, zero pages, or text-extraction failure | Invalid/partial output; do not accept |
| Undefined citation/reference in the final pass | Build is not complete; rerun/fix and recheck |
| Remaining rerun request after the allowed passes | Build has not stabilized; run another pass and inspect |
| `??` in extracted PDF text | Unresolved output marker; reject pending review |
| `Missing character` or missing font/glyph | Serious output defect; resolve and inspect before use |
| Overfull/underfull box warnings | Nonfatal typographic warnings; inspect layout manually |
| Hyperref PDF-string/bookmark warnings | Usually nonfatal; inspect metadata/bookmarks manually |
| Other package warnings | Read the complete context; do not dismiss them solely because the exit status is zero |

## GitHub Actions route

The optional workflow is `.github/workflows/manuscript-build.yml`. It checks out
the selected branch or PR, installs the standard Ubuntu TeX Live/Poppler
packages, runs the same clean build script, and uploads the generated PDF and
logs as the `manuscript-phase18-build` artifact. It does not commit generated
output, submit to a journal, or merge a PR.

GitHub requires a `workflow_dispatch` workflow file to be on the repository's
default branch. The Phase 18 branch is not `main`, and this task does not authorize
pushing to `main`; therefore the branch-only manual-dispatch route cannot be
assumed to work. The workflow also has a `pull_request` trigger for
`opened`, `synchronize`, and `reopened`, with a job condition restricting execution
to PR #1. This allows GitHub to evaluate the workflow from the PR branch without
changing the default branch. Events created by a repository token can be held in
an approval-required state; an authorized maintainer must approve the actual run
before it executes.

After the workflow is present on PR #1, inspect the actual run state with:

```bash
gh pr checks 1
gh run list --workflow manuscript-build.yml --branch arena/fbca6d70-skew-twist
gh run view <run-id> --log
gh run download <run-id> --name manuscript-phase18-build
```

If the workflow is subsequently registered on the default branch by an authorized
maintainer, the manual route is:

```bash
gh workflow run manuscript-build.yml --ref arena/fbca6d70-skew-twist
```

A workflow file's presence is not an execution result. Record the actual run ID,
approval state, conclusion, engine version, complete log location, PDF hash, page
count, and visual inspection before claiming an external standard build pass. If
neither route can be executed with the available configuration, use the standard
Linux commands above and leave the external build marked unexecuted.

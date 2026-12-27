# Phase 17 — LaTeX Compilation Recovery

## Scope and starting state

Phase 17 was limited to recovery of a clean, standard LaTeX compilation from
`submission/latex_source_flat.zip`. No theorem statement, proof body, manuscript
PDF, source ZIP, or submission declaration was edited.

- Branch: `arena/fbca6d70-skew-twist`.
- Starting commit: `08971e7cb94a53e1ca97b603c5daf10420d38960`.
- PR #1 was **OPEN** and unmerged (`mergedAt: null`) at the start of Phase 17.
- The Phase 16 reports remain the author-review record; this report does not
  close any of their 14 author-input items and does not submit the manuscript.
- The final commit hash is recorded by Git rather than embedded in this file,
  because embedding it would change the commit being described.

## Final verdict

**BLOCKED — TOOLCHAIN UNAVAILABLE**

No legitimate complete TeX engine was available in the sandbox, and the official
portable/package/CI routes examined could not supply one through the accessible
network paths. Consequently, no clean-ZIP standard compilation was performed,
no new PDF or build log was produced, and no compilation-success claim is made.
The source archive passed the structural and static checks described below; the
blocker is the unavailable toolchain, not a newly demonstrated source defect.

## 1. Environment and available tools

The inspection environment was:

| Item | Observed value |
|---|---|
| OS | Debian GNU/Linux 12 (bookworm), x86_64 Linux |
| Kernel | `6.1.158+ #1 SMP PREEMPT_DYNAMIC Mon May 11 18:48:24 UTC 2026` |
| Node.js / npm | `v22.22.3` / `10.9.8` |
| Python | `3.11.2` |
| PDF inspection libraries | `pypdf` 7.4.2 from `/tmp/phase15_pydeps`; PyMuPDF 1.26.7 from `/tmp/phase17_pdfdeps` |
| Disk space at inspection | approximately 20 GB available on `/` and `/tmp` |

The following commands were checked with `command -v`; every one was unavailable:

```text
pdflatex latex xelatex lualatex tectonic kpsewhich tlmgr latexmk bibtex
docker podman nerdctl buildah singularity apptainer act
```

`gh` is installed, but the repository has no `.github/workflows` files or other
repository-provided TeX compilation workflow. There is no local container engine
or CI runner that can be used without adding and triggering new infrastructure.
No workflow, container, or remote compilation service was created or used.

The existing `toolchain/texlivejs/` directory contains only the tracked
`harness.js` and `t1cmr.fd` files. The full ignored TeX tree, `pdftex-worker.js`,
and `build/compile/` output directory are absent. The historical JS harness is
not a validated standard TeX Live installation and was not used for a Phase 17
build.

## 2. Source archive inspection

### Archive identity and integrity

```text
submission/latex_source_flat.zip
SHA-256: 6a15b82c329573b89645b5b9ea7ffa3adaa50fb42a9485283c8df92e54ac5aca
```

`unzip -t submission/latex_source_flat.zip` reported all three members `OK` and
`No errors detected in compressed data`. Python `ZipFile.testzip()` returned
`None`. The archive contains exactly three regular, flat members, with no
directory entries, symlinks, absolute paths, `..` path components, or generated
auxiliary/temp files:

| Member | Uncompressed bytes | CRC-32 | SHA-256 |
|---|---:|---:|---|
| `main_research_paper.tex` | 86,318 | `0x7e61f492` | `f4a3db3ffe9954dc8b9e2293bf7c9bddf05b2d32d037d1b4f7ab8fee17c66722` |
| `elsarticle.cls` | 45,215 | `0x36f556ae` | `40af0200a8ad6777126f93bf7be6ab3046fa7c3ef1073307f0809703602e59da` |
| `elsarticle-num.bst` | 29,462 | `0xdc5ac08d` | `f04dfa2f78d0198ab8e4055b609dc0b91bdb730743cbbd549d84270f20d11394` |

Each extracted member was byte-compared with its corresponding repository
source artifact:

```text
main_research_paper.tex       == main_research_paper.tex
elsarticle.cls                == source_paper/elsarticle.cls
elsarticle-num.bst            == source_paper/elsarticle-num.bst
```

A clean temporary extraction was made at
`/tmp/phase17-source-inspect-TyXrTq`; it was not compiled. No sandbox font
override or other generated file was added to the ZIP.

### Paths and local dependencies

The archived manuscript and class were scanned for external path references.
No `/home`, `/tmp`, `file://`, `build/compile`, or `t1cmr.fd` references were
found. The class contains an `fleqn.clo` input in branches for journal layout
options, but the manuscript uses `\documentclass[preprint,12pt]{elsarticle}`,
which selects `jtype=0`; those branches are not active for this document. No
external graphics, `\input`, `\include`, `\bibliography`, or
`\addbibresource` dependency was found in the manuscript.

The bibliography is an inline `thebibliography` environment with 28 `\bibitem`
entries. Therefore no external `.bib` file or BibTeX run is required by this
source. `elsarticle-num.bst` is included in the archive but is not invoked by an
inline bibliography.

### Dependency inventory

The following are standard TeX Live dependencies, not files that must be
invented or added to the upload archive:

| Dependency | Status in the archived source |
|---|---|
| LaTeX2e format, `article.cls`, `size12.clo` | Required by the class/document |
| `fontenc.sty`, `t1enc.def`, T1/EC font metrics and outlines | Required; the source explicitly selects T1 encoding |
| `graphicx.sty` | Required by `elsarticle.cls` |
| `natbib.sty` | Required unless `nonatbib` is selected; this manuscript does not select it |
| `amsmath.sty`, `amssymb.sty`, `amsthm.sty` | Required by the manuscript |
| `hyperref.sty` | Required by the manuscript |
| `expl3.sty`, `xparse.sty`, `etoolbox.sty` | Conditional class support; only relevant when the class detects `expl3.sty` |
| `geometry` | Required only for the class's `1p`, `3p`, or `5p` layout branches; not active with the current `preprint` option |
| `fleqn.clo` | Required only in inactive `3p`/`5p` branches for this document |
| `times`/`txfonts`, `endfloat` | Conditional on unused class options; not required by the current manuscript |

A full current TeX Live installation is the appropriate external environment.
In particular, it must provide the T1/EC fonts and metrics. The old JS tree's
missing EC TFMs were a limitation of that tree, not evidence that a full TeX
Live installation lacks them.

### Static citation and label audit

The following checks were run against the actual archived manuscript:

- 48 unique `\label` names, with no duplicates.
- 122 `\ref`/`\eqref` occurrences; every referenced label exists.
- 58 citation-command occurrences covering 28 unique citation keys.
- 28 `\bibitem` entries; every cited key has an entry and every entry is cited.

These are static source checks, not a substitute for inspecting a newly compiled
log and PDF.

## 3. Toolchain recovery attempts

No `pdflatex`, `tectonic`, or other TeX compilation command was run in Phase 17.
The following recovery routes were investigated non-destructively.

### Native and package-manager routes

- Native TeX commands and `kpsewhich`/`tlmgr` were absent.
- Debian package lists were empty. An isolated `apt-get update` attempt could
  not fetch the bookworm repositories; apt's exit status was not treated as a
  successful installation.
- Direct HTTPS checks of
  `https://deb.debian.org/debian/dists/bookworm/InRelease` and
  `https://deb.debian.org/debian-security/dists/bookworm-security/InRelease`
  failed with `curl: (35) OpenSSL SSL_connect: SSL_ERROR_SYSCALL`.
- No native TeX package was installed, and no repository files were changed by
  the APT attempt.

### Official portable Tectonic route

The official GitHub API metadata for Tectonic `0.17.0` was retrieved. The
x86_64 musl asset metadata was:

```text
asset: tectonic-0.17.0-x86_64-unknown-linux-musl.tar.gz
size: 10,151,914 bytes
asset ID: 490852003
digest: sha256:8533d07f9ccbd7a65824b9e0459041bca34af1eb33daba48f59215593753a3b7
URL: https://github.com/tectonic-typesetting/tectonic/releases/download/tectonic%400.17.0/tectonic-0.17.0-x86_64-unknown-linux-musl.tar.gz
```

Both the release download and the GitHub API asset endpoint were attempted with
`curl -L` and an octet-stream Accept header. The redirect to
`release-assets.githubusercontent.com:443` failed with:

```text
curl: (35) OpenSSL SSL_connect: SSL_ERROR_SYSCALL
```

No executable archive was obtained or verified. The partial download was not
used. Building Tectonic from source was not a viable fallback because no Rust
toolchain was available and the required external asset routes were inaccessible.

### npm/package routes

The npm registry was reachable, but the inspected packages were wrappers rather
than self-contained TeX Live installations:

- `@typeward/texlive-wasm` `0.2.4-alpha`: its npm tarball was downloaded and its
  published SHA-1 matched `94fd0fb3946c6db0c95dc598009b84095f62a64a`. Its README
  states that engine WASM files and the TeX tree are separate GitHub Release
  assets, and that an in-process Node runner is not implemented. The corresponding
  repository/release endpoints returned 404 during this inspection.
- `texlyre-busytex` `1.4.1`: its npm tarball was downloaded and its published
  SHA-1 matched `73f43371918477d873da753b388b24760842ba2a`. Its separate asset
  release contains `busytex-assets.tar.gz` (521,748,902 bytes; published digest
  `sha256:4f63731fe4ec9238d877846074ab424350add6f6e956944def389e6752d2c78b`).
  A `curl -I -L` request redirected to `objects.githubusercontent.com:443` and
  failed with the same SSL error 35. No asset bundle was obtained.
- PyPI `tectonic` was an unrelated placeholder; PyPI `latex` was only a wrapper.
  npm `qtex` describes a cloud compilation service, not a verifiable local TeX
  Live installation. No source or manuscript was uploaded to a cloud service.

These packages were inspected only; none was represented as a successful TeX
engine or used to generate a PDF.

### Existing environment, CI, and containers

- The old JS harness was not rerun. Its earlier clean-ZIP diagnostic had 64 `!`
  error lines, `kpathsea: pipe(): Function not implemented`, and an invalid
  13-page/247,710-byte PDF; that output remains rejected.
- Historical tracked logs under `build/` describe the old pdfTeX-1.40.11 JS
  harness and an AE/font workaround. They are not a Phase 17 standard build log.
- No Docker, Podman, Buildah, Singularity, Apptainer, or `act` executable was
  available.
- No `.github/workflows` TeX route exists. Creating a new CI workflow or
  uploading the manuscript to an external compiler was outside this recovery
  task and was not done.

## 4. Build result and log status

| Required build item | Phase 17 result |
|---|---|
| Clean temporary ZIP extraction | Completed for inspection only |
| Standard engine version | Unavailable; no engine executed |
| Exact compilation command run in Phase 17 | **None — toolchain unavailable** |
| Complete compilation log | Not produced |
| Fatal-error/warning review of a new build | Not possible |
| New PDF | Not produced |
| New PDF page count/hash | Not applicable |
| Comparison with a newly compiled reference | Not possible |

No new PDF was written to either preserved PDF path. In particular, the
previously rejected 13-page harness output was not reused or presented as a
valid result.

## 5. Preserved PDF checks (reference artifact only)

Both existing files were checked without modification:

```text
main_research_paper.pdf
submission/main_research_paper.pdf
```

They are byte-identical and have:

```text
size: 458,722 bytes
pages: 30
SHA-256: 00bf6f7698e24b944531bf57db4ace43bf34840ccf32f14c0365c201a1bcd98a
```

Checks performed on the preserved artifact:

- Strict `pypdf` parsing succeeded; PyMuPDF also opened it as an unencrypted PDF.
- Every page has extractable text; no page was empty.
- No Unicode replacement characters or `??` unresolved-reference markers were
  found in extracted text.
- All 25 detected Type 1 font resources had nonempty embedded font data.
- The reference pages were rendered to PNGs. A 30-page contact sheet and the
  title page, page 21, references page 28, and final page 30 were visually
  inspected. No blank page, obvious clipping, or garbled glyph was observed at
  the inspected render resolution.
- The references on pages 28–30 are numbered sequentially from 1 through 28.
- PyMuPDF found 180 named internal link annotations: 58 citation links and 122
  reference links. Every link destination was within the document; there was
  also one URI link.

### Important provenance and layout limitations

The preserved PDF's metadata identifies `pdfTeX-1.40.11`, and the Phase 15 report
documents that this local render used the repository's AE/font workaround. The
archived source does **not** contain that workaround. Thus this PDF is a valid
readable reference artifact, but it is not proof of a clean standard-TeX-Live
compilation of the ZIP.

The preserved PDF's media boxes are `612 × 792 pt` (Letter), while the supplied
class declares `a4paper`. This discrepancy must be investigated in an actual
standard build rather than hidden or “corrected” by replacing the preserved
PDF. It does not establish a new source-package error by itself, because no
standard build was available to determine the source's resulting layout.

Accordingly, the visual/font/link checks above apply only to the preserved
artifact. They do not establish PDF validity, page count, layout, font glyph
coverage, or citation resolution for a new compilation.

## 6. Reproducible external TeX Live instructions

Run these commands on a machine with a full, current TeX Live installation.
For example, a Debian-based machine can install the full LaTeX/font package
sets with:

```bash
sudo apt update
sudo apt install texlive-latex-base texlive-latex-recommended \
  texlive-latex-extra texlive-fonts-recommended texlive-fonts-extra \
  poppler-utils unzip
```

A distribution's full TeX Live/`scheme-full` installation is preferable. Do not
use the old JS harness or add a local font hack to the submission ZIP.

From the repository root, use a fresh temporary directory and verify the archive
before compiling:

```bash
set -euo pipefail
repo=/path/to/Skew-Twist
work="$(mktemp -d)"
mkdir "$work/src"

sha256sum "$repo/submission/latex_source_flat.zip"
unzip -t "$repo/submission/latex_source_flat.zip"
unzip -q "$repo/submission/latex_source_flat.zip" -d "$work/src"
cd "$work/src"
find . -maxdepth 1 -type f -printf '%f\n' | sort

# Confirm the standard engine and required packages/fonts are present.
command -v pdflatex
for f in article.cls size12.clo fontenc.sty t1enc.def \
         graphicx.sty natbib.sty amsmath.sty amssymb.sty amsthm.sty \
         hyperref.sty ecrm1200.tfm; do
  kpsewhich "$f"
done

export TEXMFVAR="$work/texmf-var"
export TEXMFCONFIG="$work/texmf-config"

# The bibliography is inline; no BibTeX command is needed.
for pass in 1 2 3; do
  if ! pdflatex -interaction=nonstopmode -halt-on-error -file-line-error \
       main_research_paper.tex >"$work/pass${pass}.log" 2>&1; then
    cat "$work/pass${pass}.log"
    exit 1
  fi
done

# Inspect the complete logs, including warnings that exit status does not catch.
grep -nE '^!|undefined|Undefined|Missing character|not found|Error|Warning|Overfull|Underfull' \
  "$work"/pass*.log || true

pdfinfo main_research_paper.pdf
pdffonts main_research_paper.pdf
sha256sum main_research_paper.pdf
```

If a pass requests another rerun, repeat the same `pdflatex` command and retain
the additional log. Inspect the resulting PDF page by page and compare its page
count and layout with the preserved 30-page reference. Do not require a new PDF
hash to equal the reference hash: different TeX Live versions and metadata can
produce different bytes. Investigate any page-size, missing-glyph, unresolved
citation/reference, or fatal-error difference before using the output.

The expected archive member list is exactly:

```text
elsarticle-num.bst
elsarticle.cls
main_research_paper.tex
```

## 7. Remaining action

An author or maintainer with network access to a legitimate full TeX Live
installation must perform the external clean-ZIP build above, preserve the
complete logs, and inspect the resulting PDF. Until then, the preserved PDFs
remain unchanged reference artifacts and the manuscript is not submitted.

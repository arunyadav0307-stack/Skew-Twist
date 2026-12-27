#!/usr/bin/env bash
# Phase 18: build the exact flat source ZIP without touching reference PDFs.
# Usage: submission/build_manuscript.sh [empty-output-directory]
# If no directory is supplied, a fresh directory under ${TMPDIR:-/tmp} is used.

set -euo pipefail
export LC_ALL=C

SCRIPT_DIR="$(CDPATH= cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(CDPATH= cd -- "$SCRIPT_DIR/.." && pwd)"
# SOURCE_ZIP and EXPECTED_ZIP_SHA256 are optional overrides for a new phase's
# clean build.  The default remains the exact Phase 18/23 tracked archive.
ZIP_FILE="${SOURCE_ZIP:-$REPO_ROOT/submission/latex_source_flat.zip}"
REFERENCE_ROOT_PDF="$REPO_ROOT/main_research_paper.pdf"
REFERENCE_SUBMISSION_PDF="$REPO_ROOT/submission/main_research_paper.pdf"
EXPECTED_ZIP_SHA256="${EXPECTED_ZIP_SHA256-6a15b82c329573b89645b5b9ea7ffa3adaa50fb42a9485283c8df92e54ac5aca}"
EXPECTED_MEMBERS=$'elsarticle-num.bst\nelsarticle.cls\nmain_research_paper.tex'
RERUN_PATTERN='Rerun to get|Label\(s\) may have changed|There were undefined references|Citation .* undefined|Reference .* undefined'

if (( $# > 1 )); then
  printf 'Usage: %s [empty-output-directory]\n' "$0" >&2
  exit 2
fi

if (( $# == 1 )); then
  OUTPUT_ARG="$1"
else
  OUTPUT_ARG="$(mktemp -d "${TMPDIR:-/tmp}/skew-twist-phase18.XXXXXX")"
fi
mkdir -p -- "$OUTPUT_ARG"
OUTPUT_DIR="$(CDPATH= cd -- "$OUTPUT_ARG" && pwd)"

# The output PDF has the manuscript's normal filename.  Refuse the two
# reference locations explicitly, including when a caller supplies them as the
# output directory.
case "$OUTPUT_DIR" in
  "$REPO_ROOT"|"$REPO_ROOT/submission")
    printf 'Refusing to use a reference-PDF directory as output: %s\n' "$OUTPUT_DIR" >&2
    exit 2
    ;;
esac

if [[ -n "$(find "$OUTPUT_DIR" -mindepth 1 -maxdepth 1 -print -quit)" ]]; then
  printf 'Output directory must be empty: %s\n' "$OUTPUT_DIR" >&2
  exit 2
fi

STATUS_FILE="$OUTPUT_DIR/build-status.txt"
: > "$STATUS_FILE"
WORK_DIR=""

log() {
  printf '%s\n' "$*" | tee -a "$STATUS_FILE"
}

fail() {
  log "ERROR: $*"
  exit 1
}

cleanup() {
  rc=$?
  if [[ -n "$WORK_DIR" && -d "$WORK_DIR" ]]; then
    rm -rf -- "$WORK_DIR" || true
  fi
  if (( rc != 0 )); then
    printf 'STATUS=FAIL\n' >> "$STATUS_FILE" || true
  fi
}
trap cleanup EXIT

for command_name in unzip pdflatex kpsewhich pdfinfo pdftotext pdffonts sha256sum mktemp readlink python3; do
  command -v "$command_name" >/dev/null 2>&1 || fail "required command is unavailable: $command_name"
done

[[ -f "$ZIP_FILE" ]] || fail "source ZIP not found: $ZIP_FILE"
[[ -f "$REFERENCE_ROOT_PDF" ]] || fail "reference PDF not found: $REFERENCE_ROOT_PDF"
[[ -f "$REFERENCE_SUBMISSION_PDF" ]] || fail "reference PDF not found: $REFERENCE_SUBMISSION_PDF"

actual_zip_hash="$(sha256sum "$ZIP_FILE" | awk '{print $1}')"
if [[ -n "$EXPECTED_ZIP_SHA256" ]]; then
  [[ "$actual_zip_hash" == "$EXPECTED_ZIP_SHA256" ]] || \
    fail "ZIP SHA-256 mismatch: expected $EXPECTED_ZIP_SHA256, got $actual_zip_hash"
else
  log "SOURCE_ZIP override: SHA-256=$actual_zip_hash (no fixed hash requested)"
fi

if ! unzip -t "$ZIP_FILE" > "$OUTPUT_DIR/zip-test.log" 2>&1; then
  cat "$OUTPUT_DIR/zip-test.log"
  fail "ZIP CRC/integrity check failed"
fi

if ! actual_members="$(unzip -Z1 "$ZIP_FILE" | LC_ALL=C sort)"; then
  fail "could not list ZIP members"
fi
[[ "$actual_members" == "$EXPECTED_MEMBERS" ]] || \
  fail "ZIP members differ from the required three flat files; got: $actual_members"

reference_root_hash_before="$(sha256sum "$REFERENCE_ROOT_PDF" | awk '{print $1}')"
reference_submission_hash_before="$(sha256sum "$REFERENCE_SUBMISSION_PDF" | awk '{print $1}')"

if ! pdfinfo "$REFERENCE_ROOT_PDF" > "$OUTPUT_DIR/reference-pdfinfo.txt" 2>&1; then
  cat "$OUTPUT_DIR/reference-pdfinfo.txt"
  fail "reference PDF is not readable by pdfinfo"
fi
reference_pages="$(awk '$1 == "Pages:" {print $2; exit}' "$OUTPUT_DIR/reference-pdfinfo.txt")"
[[ "$reference_pages" =~ ^[0-9]+$ ]] || fail "could not determine reference PDF page count"

# Refuse even a symlink/hard-link-style output path that resolves to a reference.
for reference_pdf in "$REFERENCE_ROOT_PDF" "$REFERENCE_SUBMISSION_PDF"; do
  if [[ "$(readlink -f "$OUTPUT_DIR/main_research_paper.pdf")" == "$(readlink -f "$reference_pdf")" ]]; then
    fail "output PDF resolves to a protected reference PDF"
  fi
done

WORK_DIR="$(mktemp -d "${TMPDIR:-/tmp}/skew-twist-source.XXXXXX")"
SOURCE_DIR="$WORK_DIR/source"
mkdir -p "$SOURCE_DIR" "$WORK_DIR/texmf-var" "$WORK_DIR/texmf-config"
if ! unzip -q "$ZIP_FILE" -d "$SOURCE_DIR" > "$OUTPUT_DIR/unzip.log" 2>&1; then
  cat "$OUTPUT_DIR/unzip.log"
  fail "clean ZIP extraction failed"
fi
for member in main_research_paper.tex elsarticle.cls elsarticle-num.bst; do
  [[ -f "$SOURCE_DIR/$member" ]] || fail "extracted member is missing: $member"
done

export TEXMFVAR="$WORK_DIR/texmf-var"
export TEXMFCONFIG="$WORK_DIR/texmf-config"
export LC_ALL=C

# Save engine and dependency evidence before the first pass.
if ! pdflatex --version > "$OUTPUT_DIR/pdflatex-version.txt" 2>&1; then
  cat "$OUTPUT_DIR/pdflatex-version.txt"
  fail "could not obtain pdflatex version"
fi
: > "$OUTPUT_DIR/toolchain.txt"
for required_file in article.cls size12.clo fontenc.sty t1enc.def \
  graphicx.sty natbib.sty amsmath.sty amssymb.sty amsthm.sty hyperref.sty \
  ecrm1200.tfm; do
  if required_path="$(kpsewhich "$required_file")"; then
    printf '%s=%s\n' "$required_file" "$required_path" >> "$OUTPUT_DIR/toolchain.txt"
  else
    fail "required TeX Live file is unavailable: $required_file"
  fi
done

run_pass() {
  local pass="$1"
  local console_log="$OUTPUT_DIR/pass${pass}.console.log"
  local tex_log="$OUTPUT_DIR/pass${pass}.tex.log"
  local status=0
  local log_files=("$console_log")

  log "PASS=$pass START"
  if (cd "$SOURCE_DIR" && pdflatex -interaction=nonstopmode -halt-on-error \
       -file-line-error main_research_paper.tex) > "$console_log" 2>&1; then
    status=0
  else
    status=$?
  fi

  # Keep both the complete console stream and TeX's own complete log.
  if [[ -f "$SOURCE_DIR/main_research_paper.log" ]]; then
    cp -- "$SOURCE_DIR/main_research_paper.log" "$tex_log"
    log_files+=("$tex_log")
  fi

  if (( status != 0 )); then
    cat "$console_log"
    fail "pdflatex exited with status $status in pass $pass"
  fi
  if grep -Eq '(^!|Fatal error|Emergency stop)' "${log_files[@]}"; then
    grep -nE '(^!|Fatal error|Emergency stop)' "${log_files[@]}" || true
    fail "fatal TeX error was reported in pass $pass"
  fi
  [[ -s "$SOURCE_DIR/main_research_paper.pdf" ]] || \
    fail "pdflatex pass $pass did not produce a nonempty PDF"
  log "PASS=$pass OK"
}

# Three passes are required for the inline bibliography and cross-references.
# Allow up to two additional passes only when TeX explicitly requests a rerun.
completed_passes=0
for pass in 1 2 3 4 5; do
  run_pass "$pass"
  completed_passes="$pass"
  if (( pass >= 3 )) && ! grep -Eiq "$RERUN_PATTERN" "$OUTPUT_DIR/pass${pass}.console.log"; then
    break
  fi
done
(( completed_passes >= 3 )) || fail "fewer than three compilation passes completed"

if grep -Eiq "$RERUN_PATTERN" "$OUTPUT_DIR/pass${completed_passes}.console.log"; then
  rerun_details="$(grep -iE "$RERUN_PATTERN" "$OUTPUT_DIR/pass${completed_passes}.console.log" | head -n 3 | tr '\n' '|' || true)"
  fail "cross-references did not stabilize after $completed_passes passes: $rerun_details"
fi

final_logs=("$OUTPUT_DIR/pass${completed_passes}.console.log")
if [[ -f "$OUTPUT_DIR/pass${completed_passes}.tex.log" ]]; then
  final_logs+=("$OUTPUT_DIR/pass${completed_passes}.tex.log")
fi
if grep -Eiq 'Citation .* undefined|Reference .* undefined|There were undefined references|undefined citations' "${final_logs[@]}"; then
  grep -niE 'Citation .* undefined|Reference .* undefined|There were undefined references|undefined citations' "${final_logs[@]}" || true
  fail "undefined citations or references remain in the final pass"
fi
if grep -Eiq 'Missing character' "${final_logs[@]}"; then
  grep -niE 'Missing character' "${final_logs[@]}" || true
  fail "missing glyphs were reported in the final pass"
fi

# Combine the console streams in pass order; individual TeX logs are also kept.
: > "$OUTPUT_DIR/build.log"
for (( pass=1; pass<=completed_passes; pass++ )); do
  cat "$OUTPUT_DIR/pass${pass}.console.log" >> "$OUTPUT_DIR/build.log"
  if [[ -f "$OUTPUT_DIR/pass${pass}.tex.log" ]]; then
    cat "$OUTPUT_DIR/pass${pass}.tex.log" >> "$OUTPUT_DIR/build.log"
  fi
done

BUILD_PDF="$SOURCE_DIR/main_research_paper.pdf"
OUTPUT_PDF="$OUTPUT_DIR/main_research_paper.pdf"
cp -- "$BUILD_PDF" "$OUTPUT_PDF"

if ! pdfinfo "$OUTPUT_PDF" > "$OUTPUT_DIR/pdfinfo.txt" 2>&1; then
  cat "$OUTPUT_DIR/pdfinfo.txt"
  fail "generated PDF failed pdfinfo validation"
fi
pages="$(awk '$1 == "Pages:" {print $2; exit}' "$OUTPUT_DIR/pdfinfo.txt")"
[[ "$pages" =~ ^[0-9]+$ ]] || fail "could not determine generated PDF page count"
(( pages > 0 )) || fail "generated PDF has zero pages"

if ! pdftotext "$OUTPUT_PDF" "$OUTPUT_DIR/main_research_paper.txt" > "$OUTPUT_DIR/pdftotext.log" 2>&1; then
  cat "$OUTPUT_DIR/pdftotext.log"
  fail "generated PDF text extraction failed"
fi
[[ -s "$OUTPUT_DIR/main_research_paper.txt" ]] || fail "generated PDF has no extractable text"
# Check the exact flat-source TeX paired with this PDF.  Guard-only mode does
# not regenerate or modify the manuscript.
python3 "$REPO_ROOT/build/assemble.py" --guard-only \
  --tex "$SOURCE_DIR/main_research_paper.tex" \
  --pdf-text "$OUTPUT_DIR/main_research_paper.txt"
if grep -Fq '??' "$OUTPUT_DIR/main_research_paper.txt"; then
  fail "generated PDF contains unresolved ?? markers"
fi
if ! pdffonts "$OUTPUT_PDF" > "$OUTPUT_DIR/pdffonts.txt" 2>&1; then
  cat "$OUTPUT_DIR/pdffonts.txt"
  fail "generated PDF font inspection failed"
fi

page_size="$(awk -F: '$1 == "Page size" {sub(/^[ \t]+/, "", $2); print $2; exit}' "$OUTPUT_DIR/pdfinfo.txt")"
reference_page_size="$(awk -F: '$1 == "Page size" {sub(/^[ \t]+/, "", $2); print $2; exit}' "$OUTPUT_DIR/reference-pdfinfo.txt")"
printf 'GENERATED_PAGES=%s\nREFERENCE_PAGES=%s\nGENERATED_PAGE_SIZE=%s\nREFERENCE_PAGE_SIZE=%s\n' \
  "$pages" "$reference_pages" "$page_size" "$reference_page_size" >> "$STATUS_FILE"

if [[ "$pages" != "$reference_pages" && "${ALLOW_PAGE_COUNT_MISMATCH:-0}" != "1" ]]; then
  fail "page count $pages differs from reference $reference_pages; inspect the PDF or explicitly set ALLOW_PAGE_COUNT_MISMATCH=1 after layout review"
fi
if [[ "$pages" != "$reference_pages" ]]; then
  log "WARNING: page count differs; manual layout review is required"
fi
if [[ "$page_size" != "$reference_page_size" ]]; then
  log "WARNING: page size differs from the preserved reference; manual layout review is required"
fi

# Confirm that neither protected reference was changed during the build.
[[ "$(sha256sum "$REFERENCE_ROOT_PDF" | awk '{print $1}')" == "$reference_root_hash_before" ]] || \
  fail "root reference PDF changed during the build"
[[ "$(sha256sum "$REFERENCE_SUBMISSION_PDF" | awk '{print $1}')" == "$reference_submission_hash_before" ]] || \
  fail "submission reference PDF changed during the build"

sha256sum "$OUTPUT_PDF" > "$OUTPUT_DIR/pdf-sha256.txt"
printf 'STATUS=PASS\nCOMPLETED_PASSES=%s\nOUTPUT_PDF=%s\n' "$completed_passes" "$OUTPUT_PDF" >> "$STATUS_FILE"
log "BUILD_COMPLETE pages=$pages passes=$completed_passes output=$OUTPUT_PDF"

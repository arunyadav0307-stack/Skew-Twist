#!/usr/bin/env bash
# Build a deterministic, path-preserving clean reproduction bundle.
# Usage: bash submission/make_clean_bundle.sh [output.zip]
# The default output is submission/clean_bundle.zip and is intentionally not
# committed.  The allowlist excludes archive/, phase reports, and PDFs.

set -euo pipefail

SCRIPT_DIR="$(CDPATH= cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(CDPATH= cd -- "$SCRIPT_DIR/.." && pwd)"
if (( $# > 1 )); then
  printf 'Usage: %s [output.zip]\n' "$0" >&2
  exit 2
fi
OUTPUT="${1:-$REPO_ROOT/submission/clean_bundle.zip}"
export REPO_ROOT OUTPUT

python3 -B - <<'PY'
import hashlib
import os
from pathlib import Path
import tempfile
import zipfile

root = Path(os.environ["REPO_ROOT"]).resolve()
output = Path(os.environ["OUTPUT"])
if not output.is_absolute():
    output = root / output
output = output.resolve()

# This is the complete input set for reproduce_all.py after extraction.  The
# flat ZIP is required by its archived-TeX freshness guard.  The two Phase 24
# data files and the Phase A CSV/log are inputs to the Phase A scripts; they
# are data inputs, not phase reports.
files = [
    "VERIFIED_REFERENCES.bib",
    "build/assemble.py",
    "build/bib.tex",
    "build/conclusion.tex",
    "build/intro.tex",
    "build/manuscript_body.tex",
    "examples/phase10/phase10_conversion_quotient_check.py",
    "examples/phase24/phase24_all_inventory.csv",
    "examples/phase24/phase24_catalog.json",
    "examples/phaseA/phaseA_make_tables.py",
    "examples/phaseA/phaseA_recomputed.csv",
    "examples/phaseA/phaseA_section.tex",
    "examples/phaseA/phaseA_table_check.py",
    "examples/phaseA/phaseA_verification.txt",
    "examples/phaseA/phaseA_verify.py",
    "main_research_paper.tex",
    "phase52/verify52.py",
    "reproduce_all.py",
    "source_paper/elsarticle-num.bst",
    "source_paper/elsarticle.cls",
    "submission/latex_source_flat.zip",
    "verify_all.py",
]
assert len(files) == len(set(files)) == 22

sources = {}
for name in files:
    path = root / name
    if not path.is_file():
        raise RuntimeError(f"required clean-bundle input is missing: {name}")
    if path.resolve() == output:
        raise RuntimeError(f"refusing to overwrite a bundled source: {name}")
    sources[name] = path.read_bytes()

output.parent.mkdir(parents=True, exist_ok=True)
fd, temporary = tempfile.mkstemp(prefix=".clean_bundle.", suffix=".zip", dir=output.parent)
os.close(fd)
try:
    with zipfile.ZipFile(temporary, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as stream:
        for name in sorted(files):
            # Fixed metadata makes repeated builds byte-identical when inputs
            # are unchanged, independently of checkout timestamps.
            info = zipfile.ZipInfo(name, date_time=(1980, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.create_system = 3
            info.external_attr = 0o100644 << 16
            stream.writestr(info, sources[name])

    with zipfile.ZipFile(temporary) as stream:
        if stream.testzip() is not None:
            raise RuntimeError("clean-bundle ZIP CRC verification failed")
        names = stream.namelist()
        if names != sorted(files) or len(names) != len(set(names)):
            raise RuntimeError("clean-bundle member list mismatch")
        for name in files:
            if stream.read(name) != sources[name]:
                raise RuntimeError(f"clean-bundle readback mismatch: {name}")
        if any(name.startswith("archive/") for name in names):
            raise RuntimeError("archive/ must not be included")
        if any(name.endswith(".pdf") for name in names):
            raise RuntimeError("PDFs must not be included")
        if "Skew-Twist-final-package.zip" in names:
            raise RuntimeError("stale package must not be included")
    os.replace(temporary, output)
finally:
    if os.path.exists(temporary):
        os.unlink(temporary)

data = output.read_bytes()
print("CLEAN_BUNDLE_CONTENTS_BEGIN")
for name in sorted(files):
    print(name)
print("CLEAN_BUNDLE_CONTENTS_END")
print(f"CLEAN_BUNDLE_MEMBERS={len(files)}")
print(f"CLEAN_BUNDLE_BYTES={len(data)}")
print("CLEAN_BUNDLE_SHA256=" + hashlib.sha256(data).hexdigest())
print(f"CLEAN_BUNDLE_PATH={output}")
print("CLEAN_BUNDLE_READBACK=PASS")
PY

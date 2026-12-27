#!/usr/bin/env python3
"""Reproduce the current numerical checks and generated Phase A tables.

Run from any working directory:
    python3 -B reproduce_all.py

Only the Python standard library is used.  The required order is verify_all.py,
Phase A verification, Phase A table generation, manuscript assembly, the
Tables 1--6 CSV check, Phase 5.2, the Phase 10 quotient check, and the flat
source ZIP TeX freshness guard.  Every step is run even after a failure so the
final summary reports every step; any failure makes the process exit nonzero.
"""
from __future__ import annotations

import hashlib
import re
import subprocess
import sys
import time
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent

# name, script, expected-result parser
STEPS = [
    ("verify_all.py", "verify_all.py", "verify_all"),
    ("Phase A verifier (35 rows)", "examples/phaseA/phaseA_verify.py", "phase_a"),
    ("Phase A table generator", "examples/phaseA/phaseA_make_tables.py", "tables_generate"),
    ("manuscript assembler", "build/assemble.py", "assemble"),
    ("Tables 1-6 CSV check", "examples/phaseA/phaseA_table_check.py", "tables_check"),
    ("Phase 5.2 regression", "phase52/verify52.py", "phase52"),
    ("Phase 10 quotient regression", "examples/phase10/phase10_conversion_quotient_check.py", "phase10"),
    ("flat source ZIP TeX freshness", "submission/latex_source_flat.zip", "flat_source"),
]


def flat_source_check() -> tuple[str, int]:
    """Check the flat archive without changing any manuscript source."""
    archive_path = ROOT / "submission/latex_source_flat.zip"
    current_path = ROOT / "main_research_paper.tex"
    expected_members = {
        "main_research_paper.tex",
        "elsarticle.cls",
        "elsarticle-num.bst",
    }
    try:
        current = current_path.read_bytes()
        with zipfile.ZipFile(archive_path) as stream:
            bad_member = stream.testzip()
            names = set(stream.namelist())
            archived = stream.read("main_research_paper.tex")
        structure_ok = bad_member is None and names == expected_members
        identical = archived == current
        lines = [
            "FLAT_SOURCE_ARCHIVE_STRUCTURE=" + ("PASS" if structure_ok else "FAIL"),
            "FLAT_SOURCE_MEMBERS=" + ",".join(sorted(names)),
            "FLAT_SOURCE_TEX_BYTE_IDENTITY=" + ("PASS" if identical else "FAIL"),
            "FLAT_SOURCE_TEX_SHA256=" + hashlib.sha256(archived).hexdigest(),
        ]
        if not structure_ok:
            lines.append("FLAT_SOURCE_ERROR=invalid CRC or member set")
        if not identical:
            lines.append("FLAT_SOURCE_ERROR=archived TeX differs from main_research_paper.tex")
        return "\n".join(lines) + "\n", 0 if structure_ok and identical else 1
    except (OSError, KeyError, zipfile.BadZipFile) as error:
        return f"FLAT_SOURCE_TEX_BYTE_IDENTITY=FAIL\nFLAT_SOURCE_ERROR={error}\n", 1


def result_detail(kind: str, output: str):
    """Return (ok, detail), independently checking the script's result markers."""
    if kind == "flat_source":
        structure = "FLAT_SOURCE_ARCHIVE_STRUCTURE=PASS" in output
        identical = "FLAT_SOURCE_TEX_BYTE_IDENTITY=PASS" in output
        ok = structure and identical
        return ok, "archive_structure=PASS; archived_TeX_byte_identity=" + ("PASS" if identical else "FAIL")
    if kind == "verify_all":
        match = re.search(r"(?m)^\s*(\d+)/(\d+) checks PASS\s*$", output)
        if not match:
            return False, "missing verify_all PASS count"
        passed, total = map(int, match.groups())
        ok = passed == total == 36
        return ok, f"checks={passed}/{total}; fail={total - passed}"
    if kind == "phase_a":
        passed = re.search(r"(?m)^ROWS_PASS=(\d+)\s*$", output)
        failed = re.search(r"(?m)^ROWS_FAIL=(\d+)\s*$", output)
        total = re.search(r"(?m)^TOTAL_ROWS=(\d+)\s*$", output)
        if not (passed and failed and total):
            return False, "missing Phase A row counts"
        p, f, t = int(passed.group(1)), int(failed.group(1)), int(total.group(1))
        ok = (p, f, t) == (35, 0, 35) and "FIELD_ARITHMETIC=PASS" in output
        return ok, f"rows={p}/{t}; fail={f}"
    if kind == "tables_generate":
        ok = "printed cases: 25; verification rows: 35" in output
        return ok, "printed_cases=25; verification_rows=35" if ok else "missing printed-case summary"
    if kind == "assemble":
        labels = re.search(r"labels:\s*(\d+) unique:\s*(\d+)", output)
        ok = (
            labels is not None
            and "undefined refs: []" in output
            and "cite keys not in bib: []" in output
            and "bib items never cited: []" in output
        )
        detail = f"labels={labels.group(2)}; refs/citations=clean" if labels else "missing label inventory"
        return ok, detail
    if kind == "tables_check":
        match = re.search(
            r"TABLES_1_6=PASS tables=(\d+) rows=(\d+) row_instances=(\d+) "
            r"cells=(\d+) generator_coefficients=(\d+)", output
        )
        counts = re.search(r"TABLES_PASS=(\d+) TABLES_FAIL=(\d+)", output)
        if not match or not counts:
            return False, "missing Tables 1-6 PASS summary"
        tables, rows, instances, cells, coefficients = map(int, match.groups())
        passed, failed = map(int, counts.groups())
        ok = (tables, rows, instances, passed, failed) == (6, 25, 75, 6, 0)
        return ok, (
            f"tables={passed}/{tables}; rows={rows}; row_instances={instances}; "
            f"cells={cells}; generator_coefficients={coefficients}; fail={failed}"
        )
    if kind == "phase52":
        # This legacy script has assertions rather than a numeric final counter.
        completed = "[field]" in output and "CONFIRMED by two independent methods" in output
        return completed, (
            "script-level PASS/FAIL=1/0; independent assertions completed"
            if completed else "missing Phase 5.2 completion markers"
        )
    if kind == "phase10":
        match = re.search(r"ALL_SMALL_SPACE_CONVERSION_CHECKS=PASS \((\d+) subspaces\)", output)
        if not match:
            return False, "missing Phase 10 subspace summary"
        total = int(match.group(1))
        return total == 23, f"subspaces={total}/23; fail={23 - total if total <= 23 else 'see output'}"
    raise ValueError(kind)


def run_step(name: str, script: str, kind: str, verbose: bool):
    started = time.perf_counter()
    if kind == "flat_source":
        output, returncode = flat_source_check()
    else:
        command = [sys.executable, "-B", script]
        try:
            process = subprocess.run(
                command, cwd=ROOT, text=True, capture_output=True, check=False
            )
            output = process.stdout + process.stderr
            returncode = process.returncode
        except OSError as error:
            output = f"{type(error).__name__}: {error}"
            returncode = 127
    elapsed = time.perf_counter() - started

    marker_ok, detail = result_detail(kind, output)
    if returncode != 0 and kind == "phase52":
        detail = "script failed; independent assertions did not complete"
    ok = returncode == 0 and marker_ok
    if verbose or not ok:
        print(f"--- {name} output ---")
        print(output.rstrip())
        print(f"--- end {name} output ---")
    print(
        f"{name}: {'PASS' if ok else 'FAIL'}; exit={returncode}; "
        f"seconds={elapsed:.3f}; {detail}"
    )
    return {"name": name, "ok": ok, "seconds": elapsed, "detail": detail}


def main() -> int:
    verbose = "--verbose" in sys.argv[1:]
    unknown = [arg for arg in sys.argv[1:] if arg != "--verbose"]
    if unknown:
        print("Usage: python3 -B reproduce_all.py [--verbose]", file=sys.stderr)
        return 2
    print("Python version: " + sys.version.replace("\n", " "))
    print("Entry point: reproduce_all.py (Python standard library only)")
    started = time.perf_counter()
    results = [run_step(name, script, kind, verbose) for name, script, kind in STEPS]
    total = time.perf_counter() - started

    print("\nFINAL PASS/FAIL SUMMARY")
    for result in results:
        print(f"{result['name']}: {'PASS' if result['ok'] else 'FAIL'} — {result['detail']}")
    passed = sum(result["ok"] for result in results)
    failed = len(results) - passed
    print(f"SCRIPTS_PASS={passed} SCRIPTS_FAIL={failed}")
    print(f"TOTAL_RUNTIME_SECONDS={total:.3f}")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())

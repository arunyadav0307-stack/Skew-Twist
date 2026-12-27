#!/usr/bin/env python3
"""Generate the Phase G report from the actual baseline/current passages."""
from __future__ import annotations

import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
HERE = ROOT / "examples/phaseG"
BASE = "7218bea70031cd40032894de5f3898c52109c0ca"


def git_file(commit: str, name: str) -> bytes:
    return subprocess.check_output(["git", "show", f"{commit}:{name}"], cwd=ROOT)


def labeled(data: bytes, environment: str, label: bytes):
    encoded = environment.encode()
    pattern = re.compile(
        rb"\\begin\{" + encoded + rb"\}(?:\[[^\n]*\])?.*?\\end\{" + encoded + rb"\}",
        re.DOTALL,
    )
    matches = [m for m in pattern.finditer(data) if label in m.group(0)]
    assert len(matches) == 1, (environment, label, len(matches))
    return matches[0]


def proof_after(data: bytes, proposition):
    whitespace = re.match(rb"\s*", data[proposition.end() :])
    start = proposition.end() + whitespace.end()
    match = re.compile(rb"\\begin\{proof\}.*?\\end\{proof\}", re.DOTALL).match(data, start)
    assert match is not None
    return match.group(0)


def slot(data: bytes) -> bytes:
    marker = rb"\medskip\noindent\textbf{Remark (slot convention in \eqref{eq:radical}).}"
    start = data.index(marker)
    end = data.index(rb"\begin{lemma}", start + len(marker))
    return data[start:end]


def fence(data: bytes) -> str:
    return "```tex\n" + data.decode() + "\n```\n"


def output(name: str) -> str:
    return "```text\n" + (HERE / name).read_text().rstrip() + "\n```\n"


def main() -> int:
    old = git_file(BASE, "main_research_paper.tex")
    new = (ROOT / "main_research_paper.tex").read_bytes()
    old_sharp = labeled(old, "proposition", b"\\label{prop:sharp}")
    new_sharp = labeled(new, "proposition", b"\\label{prop:sharp}")
    assert old_sharp.group(0) == new_sharp.group(0)
    old_remark = labeled(old, "remark", b"\\label{rem:criteria-status}").group(0)
    new_remark = labeled(new, "remark", b"\\label{rem:criteria-status}").group(0)
    old_definition = labeled(old, "definition", b"\\label{def:hull}").group(0)
    new_definition = labeled(new, "definition", b"\\label{def:hull}").group(0)

    parts = [
        "# Phase G report\n\n",
        f"Baseline: `{BASE}`.  The generated manuscript is `main_research_paper.tex`; ",
        "the canonical editable body is `build/manuscript_body.tex`.  ",
        "No theorem, lemma, or proposition statement and no Declarations or CI workflow was edited.\n\n",
        "## 1. Before/after protected text\n\n",
        "### Proposition 3.11 proof body (`prop:sharp`)\n\n",
        "The proposition statement is byte-identical.  Only its following proof body changed.\n\n",
        "#### Before\n\n", fence(proof_after(old, old_sharp)),
        "#### After\n\n", fence(proof_after(new, new_sharp)),
        "### Criteria-status remark (`rem:criteria-status`)\n\n",
        "#### Before\n\n", fence(old_remark),
        "#### After\n\n", fence(new_remark),
        "### Slot-convention raw passage\n\n",
        "#### Before\n\n", fence(slot(old)),
        "#### After\n\n", fence(slot(new)),
        "### Definition `def:hull` (additional softening approved in this phase)\n\n",
        "#### Before\n\n", fence(old_definition),
        "#### After\n\n", fence(new_definition),
        "## 2. Independent Phase G numerical reproduction\n\n",
        "Command: `python3 -B examples/phaseG/phaseG_proof.py`.  ",
        "This script is self-contained and does not import `verify_all.py` or Phase F.  ",
        "Its output and `phaseG_results.json` are retained beside the script.\n\n",
        output("phaseG.log"),
        "## 3. Full reproduction, archive, and protected checks\n\n",
        "Command: `python3 -B reproduce_all.py`.\n\n", output("reproduce_all.log"),
        "Flat-source refresh: `python3 -B examples/phaseG/phaseG_flat_source.py`.\n\n",
        output("phaseG_flat_source.log"),
        "Protected check: `python3 -B build/protected_block_check.py`.\n\n",
        output("protected_block_check.log"),
        "Legacy-baseline protected check: `python3 -B build/protected_block_check.py d001985c702125590d320f305596cf3a07aa5a95`.\n\n",
        output("protected_block_check_legacy.log"),
        "Negative mutation tests for a protected lemma, another proof, the slot passage, and the criteria sentence were all rejected with `PROTECTED_BLOCK_AUDIT=FAIL`.\n\n",
        "## 4. Bibliography scope\n\n",
        "Applied only in the loaded bibliography string in `build/assemble.py`, with exact single-occurrence guards:\n\n",
        "- `Cao2021`: `B. Cao` corrected to `M. Cao`; journal metadata retained.\n",
        "- `TakiEldinTwoSided`: journal title *Two-sided Galois duals of multi-twisted codes*, Journal of Applied Mathematics and Computing 69(4) (2023), 3459--3487, DOI `10.1007/s12190-023-01889-1`, with the arXiv identifier retained.\n",
        "- `BhowmickEtAl`: Designs, Codes and Cryptography 88(5) (2020), 825--840, DOI `10.1007/s10623-019-00713-x`, with the arXiv identifier retained.\n\n",
        "`build/bib.tex` was not edited.  The ShuklaArXiv2026 author list, both Galindo entries, and Sok2021 were not edited.\n\n",
        "## 5. Open author decisions\n\n",
        "- **ShuklaArXiv2026:** the four-author entry remains unchanged.  The Phase E flag concerning the five-author v2 rendering, including Vipul Mishra, and the choice of version remain open.\n",
        "- **Galindo entries:** `GalindoHernandoMatsumotoRuano` and `GHR2021` remain unchanged.  Inspection of correction DOI `10.1007/s11128-021-03066-4` and its content remains open.\n",
        "- **Sok2021:** the entry remains unchanged.  The administrative text-overlap note concerning arXiv:2101.06461 remains uninvestigated and open; it is not treated as a priority or misconduct claim.\n\n",
        "## 6. Honest unverified items and identity\n\n",
        "- No explicit `sigma^2 != id` example over F8/F9 is asserted.  The two audit-material passages were softened instead; no q=8/9 and kappa example is claimed without code verification.\n",
        "- Native local `pdflatex`, `pdfinfo`, and `pdftotext` were unavailable.  The legacy JavaScript worker diagnostic had font errors and was not accepted as valid PDF evidence.  No valid local PDF compilation, page-count, PDF-text, or rendered-page inspection is claimed.  The exact-commit hosted build and release metadata are separate external evidence; human rendered-page review remains open.\n",
        "- The external bibliography audit retains its Phase E access limitations.  Only the three authorized metadata corrections were applied; no new full-text verification claim is made.\n",
        "- This single-commit report does not embed a self-referential final commit hash or final release hashes.  The commit identity and PDF/ZIP SHA-256 values are recorded in the single release metadata and final delivery.\n\n",
    ]
    destination = ROOT / "submission/PHASE_G_REPORT.md"
    destination.write_text("".join(parts).rstrip() + "\n")
    print("PHASE_G_REPORT_WRITTEN=" + str(destination))
    print("PHASE_G_REPORT_BYTES=" + str(destination.stat().st_size))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

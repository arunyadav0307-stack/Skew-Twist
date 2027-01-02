#!/usr/bin/env python3
"""Check protected TeX environments against a committed manuscript.

Usage (from the repository root or any other directory):
    python3 -B build/protected_block_check.py
    python3 -B build/protected_block_check.py d001985c702125590d320f305596cf3a07aa5a95

With no argument, the pre-Phase-G baseline 7218bea70031cd40032894de5f3898c52109c0ca
is used.  The comparison is byte-based.  Existing normalizations remove the
optional title argument from ex:A and ex:B and permit the earlier exact ex:B
phrase replacement.  Phase G adds only three scoped exceptions: the proof body
following prop:sharp, the single sentence in rem:criteria-status, and the two
softened raw passages (the slot-convention remark and def:hull).  The proposition
statement itself and every other protected byte remain unchanged.  The script is
read-only and does not regenerate the manuscript.
"""
from __future__ import annotations

import argparse
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ENVIRONMENTS = ("theorem", "proposition", "lemma", "proof", "remark", "example")
PHASE_G_BASELINE = "7218bea70031cd40032894de5f3898c52109c0ca"
OLD_EX_B_PHRASE = rb"$\lambda=3$ (Regime B)"
NEW_EX_B_PHRASE = (
    rb"$\lambda=3=t$ (Regime B; elements of $\F_{9}$ are written as in "
    rb"Proposition~\ref{prop:sharp})"
)

OLD_CRITERIA_SENTENCE = rb"""Outside Regime A, general nonexistence is not claimed; it is proved in
Corollary~\ref{cor:regimeA}(c) and for the rank-one free family
($\dim_{\F}g\cdot S\le n<3n/2$)."""
NEW_CRITERIA_SENTENCE = rb"""In Regime A, general nonexistence is proved in
Corollary~\ref{cor:regimeA}(c), and for the rank-one free family
($\dim_{\F}g\cdot S\le n<3n/2$) by the same dimension obstruction; outside
Regime A no general nonexistence is claimed, and the Regime-C self-dual
witness displayed below shows that such a general statement would be false."""

OLD_SLOT_SENTENCE = rb"""For $\sigma^{2}\ne\mathrm{id}$
the two slot orders define different sets in general (an explicit example is
recorded in the audit material accompanying this paper), and only the
right-slot forms above are correct."""
NEW_SLOT_SENTENCE = rb"""For $\sigma^{2}\ne\mathrm{id}$
the two slot orders must be distinguished, and only the right-slot forms above
are correct."""

OLD_DEF_SENTENCE = rb"""its rank is $\rank_{\F}(\widetilde{\Gamma})$; this need not agree with
$\rank_{\F}(\Gamma)$ when $\sigma^{2}\ne\mathrm{id}$ (an explicit example
with $\rank_{\F}(\Gamma)\ne\rank_{\F}(\widetilde{\Gamma})$ is recorded in
the audit material accompanying this paper), while for
$\sigma^{2}=\mathrm{id}$ the two ranks agree by Theorem~\ref{thm:dim}."""
NEW_DEF_SENTENCE = rb"""its rank is $\rank_{\F}(\widetilde{\Gamma})$; when $\sigma^{2}\ne\mathrm{id}$
the two matrix stackings must be distinguished, while for
$\sigma^{2}=\mathrm{id}$ the two ranks agree by Theorem~\ref{thm:dim}."""


def environment_blocks(data: bytes, environment: str) -> list[bytes]:
    encoded = environment.encode("ascii")
    pattern = re.compile(
        rb"\\begin\{" + encoded + rb"\}(?:\[[^\n]*\])?.*?\\end\{" + encoded + rb"\}",
        re.DOTALL,
    )
    return pattern.findall(data)


def labeled_environment(data: bytes, environment: str, label: bytes):
    """Return the unique environment match containing label, if there is one."""
    encoded = environment.encode("ascii")
    pattern = re.compile(
        rb"\\begin\{" + encoded + rb"\}(?:\[[^\n]*\])?.*?\\end\{" + encoded + rb"\}",
        re.DOTALL,
    )
    matches = [match for match in pattern.finditer(data) if label in match.group(0)]
    return matches[0] if len(matches) == 1 else None


def strip_permitted_example_title(block: bytes) -> bytes:
    """Strip a title only when the beginning carries label ex:A or ex:B."""
    return re.sub(
        rb"(\\begin\{example\})\[[^\n]*\](\\label\{ex:[AB]\})",
        rb"\1\2",
        block,
        count=1,
    )


def restore_permitted_example_b_phrase(
    baseline: bytes, current: bytes
) -> tuple[bytes, bool]:
    """Permit the historical ex:B edit, or identity on a newer baseline."""
    if b"\\label{ex:B}" not in current:
        return current, False
    if current == baseline:
        if (
            baseline.count(OLD_EX_B_PHRASE) == 1
            or baseline.count(NEW_EX_B_PHRASE) == 1
        ):
            return current, False
    if baseline.count(OLD_EX_B_PHRASE) == 1 and current.count(NEW_EX_B_PHRASE) == 1:
        return current.replace(NEW_EX_B_PHRASE, OLD_EX_B_PHRASE, 1), False
    return current, True


def following_proof(data: bytes, proposition_match):
    """Find the proof immediately following a proposition, allowing whitespace."""
    whitespace = re.match(rb"\s*", data[proposition_match.end() :])
    start = proposition_match.end() + whitespace.end()
    pattern = re.compile(rb"\\begin\{proof\}.*?\\end\{proof\}", re.DOTALL)
    return pattern.match(data, start)


def normalize_sharp_proof(baseline: bytes, current: bytes) -> tuple[bytes, str | None]:
    """Normalize only the proof body immediately after prop:sharp."""
    old_proposition = labeled_environment(
        baseline, "proposition", b"\\label{prop:sharp}"
    )
    new_proposition = labeled_environment(
        current, "proposition", b"\\label{prop:sharp}"
    )
    if old_proposition is None or new_proposition is None:
        return current, "prop:sharp proposition was not found exactly once"
    if old_proposition.group(0) != new_proposition.group(0):
        return current, "the prop:sharp proposition statement changed"
    old_proof = following_proof(baseline, old_proposition)
    new_proof = following_proof(current, new_proposition)
    if old_proof is None or new_proof is None:
        return current, "the proof following prop:sharp was not found exactly once"
    # The whole proof body is the authorized Phase G replacement.  The
    # proposition block itself is still compared byte-for-byte below.
    normalized = (
        current[: new_proof.start()]
        + old_proof.group(0)
        + current[new_proof.end() :]
    )
    return normalized, None


def normalize_criteria_sentence(baseline: bytes, current: bytes) -> tuple[bytes, str | None]:
    """Normalize exactly the authorized sentence in rem:criteria-status."""
    old_remark = labeled_environment(
        baseline, "remark", b"\\label{rem:criteria-status}"
    )
    new_remark = labeled_environment(
        current, "remark", b"\\label{rem:criteria-status}"
    )
    if old_remark is None or new_remark is None:
        return current, "rem:criteria-status was not found exactly once"
    old_block = old_remark.group(0)
    new_block = new_remark.group(0)
    if old_block.count(OLD_CRITERIA_SENTENCE) != 1:
        return current, "the baseline criteria sentence did not occur exactly once"
    if new_block.count(NEW_CRITERIA_SENTENCE) != 1:
        return current, "the Phase G criteria sentence did not occur exactly once"
    replacement = new_block.replace(NEW_CRITERIA_SENTENCE, OLD_CRITERIA_SENTENCE, 1)
    normalized = (
        current[: new_remark.start()] + replacement + current[new_remark.end() :]
    )
    return normalized, None


def slot_passage(data: bytes) -> bytes:
    marker = rb"\medskip\noindent\textbf{Remark (slot convention in \eqref{eq:radical}).}"
    start = data.find(marker)
    if start < 0:
        return b""
    end = data.find(rb"\begin{lemma}", start + len(marker))
    if end < 0:
        return b""
    return data[start:end]


def first_difference(left: bytes, right: bytes) -> str:
    limit = min(len(left), len(right))
    offset = next((i for i in range(limit) if left[i] != right[i]), limit)
    return f"first differing byte offset {offset}; lengths {len(left)} and {len(right)}"


def check_raw_phase_g_passages(baseline: bytes, current: bytes) -> bool:
    """Check the two raw passages without broadening protected-environment rules."""
    passed = True

    old_slot = slot_passage(baseline)
    new_slot = slot_passage(current)
    if old_slot.count(OLD_SLOT_SENTENCE) != 1 or new_slot.count(NEW_SLOT_SENTENCE) != 1:
        passed = False
        print("phaseG slot-order passage: FAIL (authorized sentence guards)")
    else:
        normalized = new_slot.replace(NEW_SLOT_SENTENCE, OLD_SLOT_SENTENCE, 1)
        if normalized != old_slot:
            passed = False
            print("phaseG slot-order passage: FAIL; " + first_difference(old_slot, normalized))
        else:
            print("phaseG slot-order passage: PASS (only authorized sentence changed)")

    old_definition = labeled_environment(baseline, "definition", b"\\label{def:hull}")
    new_definition = labeled_environment(current, "definition", b"\\label{def:hull}")
    if old_definition is None or new_definition is None:
        passed = False
        print("phaseG def:hull passage: FAIL (definition not found exactly once)")
    else:
        old_block = old_definition.group(0)
        new_block = new_definition.group(0)
        if old_block.count(OLD_DEF_SENTENCE) != 1 or new_block.count(NEW_DEF_SENTENCE) != 1:
            passed = False
            print("phaseG def:hull passage: FAIL (authorized sentence guards)")
        else:
            normalized = new_block.replace(NEW_DEF_SENTENCE, OLD_DEF_SENTENCE, 1)
            if normalized != old_block:
                passed = False
                print("phaseG def:hull passage: FAIL; " + first_difference(old_block, normalized))
            else:
                print("phaseG def:hull passage: PASS (only authorized sentence changed)")

    if current.count(b"audit material") != 0:
        passed = False
        print("phaseG audit-material removal: FAIL (reference remains)")
    else:
        print("phaseG audit-material removal: PASS")
    return passed


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "baseline_commit",
        nargs="?",
        default=PHASE_G_BASELINE,
        help="commit containing main_research_paper.tex (default: pre-Phase-G baseline)",
    )
    parser.add_argument(
        "--current",
        type=Path,
        default=ROOT / "main_research_paper.tex",
        help="current generated TeX (default: repository main_research_paper.tex)",
    )
    args = parser.parse_args()
    try:
        baseline = subprocess.check_output(
            ["git", "show", f"{args.baseline_commit}:main_research_paper.tex"],
            cwd=ROOT,
            stderr=subprocess.PIPE,
        )
        current_input = args.current.read_bytes()
    except (OSError, subprocess.CalledProcessError) as error:
        print(f"PROTECTED_BLOCK_AUDIT=FAIL; {error}", file=sys.stderr)
        return 2

    passed = True
    current, error = normalize_sharp_proof(baseline, current_input)
    if error:
        passed = False
        print("phaseG prop:sharp proof exception: FAIL; " + error)
    else:
        print("phaseG prop:sharp proof exception: PASS (statement unchanged)")
    current, error = normalize_criteria_sentence(baseline, current)
    if error:
        passed = False
        print("phaseG criteria-sentence exception: FAIL; " + error)
    else:
        print("phaseG criteria-sentence exception: PASS")
    if not check_raw_phase_g_passages(baseline, current_input):
        passed = False

    for environment in ENVIRONMENTS:
        old_blocks = environment_blocks(baseline, environment)
        new_blocks = environment_blocks(current, environment)
        mismatches: list[int] = []
        if len(old_blocks) != len(new_blocks):
            passed = False
        for index, (old, new) in enumerate(zip(old_blocks, new_blocks), 1):
            if environment == "example":
                # Both sides must retain an optional title on the two permitted
                # examples; normalization must not hide a deleted title.
                for side, block in (("baseline", old), ("current", new)):
                    if not re.search(rb"\\begin\{example\}\[[^\n]*\]\\label\{ex:[AB]\}", block):
                        mismatches.append(index)
                        print(f"{environment} block {index}: {side} title is missing")
                        passed = False
                old = strip_permitted_example_title(old)
                new = strip_permitted_example_title(new)
                new, phrase_error = restore_permitted_example_b_phrase(old, new)
                if phrase_error:
                    mismatches.append(index)
                    passed = False
                    print(
                        f"{environment} block {index}: the permitted ex:B phrase "
                        "exception did not occur exactly once"
                    )
                    continue
            if old != new:
                mismatches.append(index)
                passed = False
                print(f"{environment} block {index}: {first_difference(old, new)}")
        status = "PASS" if len(old_blocks) == len(new_blocks) and not mismatches else "FAIL"
        print(
            f"{environment}: baseline={len(old_blocks)} current={len(new_blocks)} "
            f"byte_identity={status} mismatches={mismatches}"
        )

    print("PROTECTED_BLOCK_AUDIT=" + ("PASS" if passed else "FAIL"))
    return 0 if passed else 1


if __name__ == "__main__":
    raise SystemExit(main())

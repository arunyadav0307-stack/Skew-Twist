#!/usr/bin/env python3
"""Check protected TeX environments against a committed manuscript.

Usage (from the repository root or any other directory):
    python3 -B build/protected_block_check.py d001985c702125590d320f305596cf3a07aa5a95

The comparison is byte-based.  The only normalizations are removal of the
optional title argument from the two designated example beginnings, ex:A and
ex:B, and the single exact Phase D phrase replacement inside ex:B.  Every
other byte in every protected block must match.  This script is read-only and
does not regenerate the manuscript.
"""
from __future__ import annotations

import argparse
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ENVIRONMENTS = ("theorem", "proposition", "lemma", "proof", "remark", "example")
OLD_EX_B_PHRASE = rb"$\lambda=3$ (Regime B)"
NEW_EX_B_PHRASE = (
    rb"$\lambda=3=t$ (Regime B; elements of $\F_{9}$ are written as in "
    rb"Proposition~\ref{prop:sharp})"
)


def environment_blocks(data: bytes, environment: str) -> list[bytes]:
    encoded = environment.encode("ascii")
    pattern = re.compile(
        rb"\\begin\{" + encoded + rb"\}(?:\[[^\n]*\])?.*?\\end\{" + encoded + rb"\}",
        re.DOTALL,
    )
    return pattern.findall(data)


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
    """Allow exactly one ex:B phrase edit, and no other normalization."""
    if b"\\label{ex:B}" not in current:
        return current, False
    if baseline.count(OLD_EX_B_PHRASE) != 1 or current.count(NEW_EX_B_PHRASE) != 1:
        return current, True
    return current.replace(NEW_EX_B_PHRASE, OLD_EX_B_PHRASE, 1), False


def first_difference(left: bytes, right: bytes) -> str:
    limit = min(len(left), len(right))
    offset = next((i for i in range(limit) if left[i] != right[i]), limit)
    return f"first differing byte offset {offset}; lengths {len(left)} and {len(right)}"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("baseline_commit", help="commit containing main_research_paper.tex")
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
        current = args.current.read_bytes()
    except (OSError, subprocess.CalledProcessError) as error:
        print(f"PROTECTED_BLOCK_AUDIT=FAIL; {error}", file=sys.stderr)
        return 2

    passed = True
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

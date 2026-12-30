# REPRODUCIBILITY_GUIDE

## What this repository verifies

Every printed finite value in the manuscript that the authors marked as
computed, and every explicit object whose properties the manuscript asserts
(e.g., hulls, duals, distances, dimensions, parameter tuples).

## How to reproduce

```bash
python3 -B verify_all.py        # ~5 seconds
```

No installs, no downloads, no randomness. Two runs produce byte-identical
stdout. The checks are independent of operating system and hardware: all
fields are small (F4, F9) and all arithmetic is exact integer arithmetic with
explicit moduli.

## Finite-field arithmetic used

- **F4** = F2[x]/(x²+x+1), elements `0,1,2,3` (bits); multiplication reduces
  mod `x²+x+1` by hand-coded XOR/reduction.
- **F9** = F3[t]/(t²+1), element `a+3b` stands for `a + b·t` (`t² = −1 = 2`).
  Addition and negation are componentwise mod 3; multiplication uses
  `(a+bt)(c+dt) = (ac+2bd) + (ad+bc)t`.
- Linear algebra over these fields: row-reduction, kernels, ranks, and
  membership tests implemented directly (≈ 60 lines), no dependencies.

## Method limits (important)

1. A PASS certifies an **explicit object** or a **printed number**. It does not
   and cannot certify a universal claim (e.g., "h_κ ∈ {0, V} for every
   irreducible xⁿ−λ"). Those are proved in the manuscript.
2. Sections F2–F4 use a **fixed 10-code sample** in F9, n = 2, λ = 4. They are
   spot-checks, not proofs. The exhaustive small-space regime-A verification
   performed by the authors/reviewers (all S-subspaces for F9 n=2 and F4 n=3)
   exceeded 13 000 codes and is described in the audit reports shipped with
   the corrected package; it is not re-run by this script for runtime reasons.
3. d_Q enumeration is over duals of dimension ≤ 5 (full coefficient space),
   i.e., exact, but only for the printed examples.
4. Character-3 trace identities in Section H were checked exhaustively on the
   printed check spaces; the general trace convention is part of the
   manuscript's Theorem 4.1 proof.

## Adding a new check

Follow the existing pattern: exact field arithmetic only; fix all inputs;
print one line per check with `check(name, ok, detail=...)`; keep the count
consistent with the summary; never relax an assertion to make a test pass.

## Performance

Runtime ≈ 5 s on commodity hardware (dominated by the 9⁵ = 59049-vector
dual enumerations in B6 and C1).

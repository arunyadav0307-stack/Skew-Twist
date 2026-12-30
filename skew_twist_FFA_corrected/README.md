# Skew-Twist — verification code

Companion code for the manuscript

> **Galois hulls of λ-quasi-twisted codes over a mixed alphabet with a coupled pairing and entanglement-assisted quantum codes**
> Arun Kumar Yadav (corresponding author), Vipin Gupta.
> *Finite Fields and Their Applications* (submitted).

## Requirement

Python ≥ 3.6. No third-party packages.

## Run

```bash
python3 -B verify_all.py
```

Expected output ends with `36/36 checks PASS`. Exit code 0 on success, 1 otherwise.

## What the script checks (and what it does not)

The script performs **exact finite-field arithmetic** (F4 = F2[x]/(x²+x+1),
F9 = F3[t]/(t²+1), elements encoded as small integers) and exhaustively
enumerates coefficient spaces of dimension ≤ 5 (at most 9⁵ = 59 049 vectors).
It **certifies printed values and verifies explicit objects** — it is not,
and cannot be, a proof of the universal statements; those are proved in the
manuscript (Sections 3 and 4).

| Section | Content | Manuscript anchor |
|---|---|---|
| A | field arithmetic sanity | — |
| B | Example 4.3: Euclidean Gram (0), c = 0, K = 4, d_Q = 2 → [[6,4,2]]₉ | Thm 4.1; Example 4.3 |
| C | Example 4.5: Euclidean Gram (7), c = 1, K = 5, d_Q = 1 → [[6,5,1;1]]₉; pure-v family | Prop 4.4; Example 4.5 |
| E | field-corner decoupling; v²=0 vs u²=u; no naive dual transport | Rem 2.9; Lemma 2.6; Prop 3.2 |
| F | Regime A dual/dichotomy/biconditional spot-checks; Regime B counterexamples (one-sided invariance, dichotomy failure) | Thm 3.9; Prop 3.11 |
| G | one-generator closed form, dim h = dim W − dim Ann(g) | Prop 3.12(d) |
| H | K = 0 boundaries; repeated-root self-dual witness (Rem 3.13); trace-symplectic dual conventions | Thm 4.1; Rem 3.13 |
| S | appendix: classical-Ω comparisons and a legacy regression test (**not manuscript claims**) | — |

Details: `REPRODUCIBILITY_GUIDE.md`. Development history (pre-submission stages) is deliberately separated from this package.

## File layout of this repository target

```
README.md
REPRODUCIBILITY_GUIDE.md
code/
    verify_all.py          # the single script above; run from anywhere
```

## License

**Not yet decided by the authors** (see `LICENSE_DECISION_REQUIRED.md`). Do not
assume reuse rights until the authors select a license.

## Data availability

This repository accompanies the manuscript's data-availability statement. It
contains no data files; all computations are regenerated deterministically by
`code/verify_all.py`.

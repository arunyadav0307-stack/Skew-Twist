# Phase 7 — Regime-A left/right slot symmetry

- **Date:** 2026-12-24 (UTC)
- **Branch:** `arena/fbca6d70-skew-twist`
- **Starting commit:** `99430af82c3c701200668b856f2e449612de2bd6`
- **Review gate:** supervisor review; no literature-priority or unrestricted novelty claim is made.
- **Manuscript location:** Proposition 3.14, `prop:slot-symmetry` (the existing Proposition 3.12 and Remark 3.13 retain their numbers).

## 1. Decision and exact scope

I selected a new scoped structural result about the **two slot orders of the
Galois pairing**, rather than another closure classification or another audit.
The result says that, for every `lambda`-QT code in Regime A, the left-slot
and right-slot duals coincide, and consequently the two corresponding hull
conventions coincide.  The hypotheses are exactly those of the existing
Regime-A theorem:

- `F=F_q`, `n>=1`, and `lambda in F^x`;
- `x^n-lambda` is irreducible over `F`, so
  `S=F[x]/(x^n-lambda)` is a field (`n=1` is included);
- `C` is a `lambda`-QT code, equivalently an `S`-submodule of the profile
  space `S^3`, with **no freeness or separability assumption**;
- `kappa` is arbitrary, including the case `sigma^2 != id`.

Here `R=F x D`, `D=F[v]/(v^2)`, and the profile map is
`Phi(a|d^0+v d^1)=(a,d^0,d^1)`.  Define the left-slot dual by

```text
C^{perp_kappa,L} := { y in M : <y,c>_kappa = 0 for every c in C }.
```

The existing right-slot dual is `C^{perp_kappa}`.  Let `a,b,c0` be the three
projection bits from Theorem 3.9:

```text
a  = [some c in C has nonzero first profile block],
b  = [some c in C has nonzero second profile block],
c0 = [some c in C has nonzero third profile block].
```

The new statement is

```text
C^{perp_kappa,L} = C^{perp_kappa}
  = { y in M : y^1=0 if a, y^2=0 if (b OR c0), y^3=0 if b }.
```

Consequently,

```text
C ∩ C^{perp_kappa,L} = C ∩ C^{perp_kappa} = h_kappa(C).
```

Thus the left- and right-slot hulls are the same subspace.  Both duals are
coordinate subspaces determined by the same bits, and the existing hull
dichotomy and invariance under `T_lambda` and `T_nu` apply to either slot
convention.  No relation between `nu=lambda^{-sigma^{-1}}` and `lambda`, and
no condition on `sigma^2`, is needed.

This is not the Phase 5 `R`-closure classification and not the Phase 6
referee audit.  It does not assert a general double-dual theorem.

## 2. Complete proof

Identify `Phi(C)` with an `S`-subspace of `S^3` using the module
representation proposition.  For `j=1,2,3`, define the block projection

```text
C_j = { c^j : c in C }.
```

Each projection is `S`-linear, so `C_j` is an `S`-submodule of `S`.  Since
`S` is a field, `C_j` is either `0` or all of `S`; it is nonzero exactly
when the corresponding projection bit is `1`.

By the coupling expansion, `y` belongs to the left-slot dual exactly when,
for every `c in C`,

```text
<y^1,c^1>_sigma = 0,
<y^2,c^2>_sigma = 0,
<y^2,c^3>_sigma + <y^3,c^2>_sigma = 0.       (*)
```

The standard form is nondegenerate in its second argument.  Indeed, if
`<u,w>_sigma=0` for every `w in S`, then testing the standard basis vectors
of `F^n` (under the power-basis identification of `S` with `F^n`) gives
`u_j=0` for every `j`.

Now consider the bits:

1. **First block.** If `a=1`, then `C_1=S`.  The first equation in `(*)`,
   quantified over all `c in C`, therefore gives `y^1=0`.  If `a=0`, then
   `C_1=0` and the first equation is vacuous.

2. **Second and third blocks when `b=1`.**  Since `C_2=S`, the second
   equation gives `y^2=0`.  The third equation then reduces to
   `<y^3,c^2>_sigma=0` for all `c in C`; again `C_2=S` and nondegeneracy give
   `y^3=0`.

3. **Second and third blocks when `b=0`.**  Now `C_2=0`, so the second
   equation is vacuous and the third reduces to
   `<y^2,c^3>_sigma=0` for all `c in C`.  If `c0=1`, then `C_3=S`, and
   nondegeneracy forces `y^2=0`.  If `c0=0`, then `C_3=0` and there is no
   condition on `y^2`.

Hence the left-slot conditions are exactly `y^1=0` if `a`, `y^2=0` if
`b OR c0`, and `y^3=0` if `b`.  This is precisely the coordinate set in
Theorem 3.9(a), so the left and right duals are equal.  Intersecting with
`C` proves equality of the two hulls.  The `{0,V}` dichotomy and the
`T_lambda`/`T_nu` invariance then follow from Theorem 3.9(b).

**Important proof boundary.**  The argument does not assume that `sigma`
extends to `S`, nor that it commutes with `T_lambda`; those assertions are
not valid for general `lambda`.  It uses only the `S`-linearity of the block
projections and nondegeneracy of the standard form.

## 3. Relationship to earlier results, novelty, and significance

- Theorem 3.9(a) already characterizes the **right-slot** dual in Regime A,
  and Theorem 3.9(b) gives the right-slot hull dichotomy.  The present
  result supplies the previously unstated **left-slot** dual characterization
  and the equality of the two slot conventions; it does not replace those
  results.
- The proof uses the module representation, the coupling expansion, and
  nondegeneracy already in the manuscript.  The new implication is short but
  structural: it removes the slot-order ambiguity for every Regime-A QT code,
  including non-involutory `sigma`.
- A read-only inspection of the current manuscript and the Phase 1--6 reports
  found no statement of this left-dual equality.  This is only a
  **repository-relative novelty assessment**, not a whole-literature absence
  proof.  No “first,” priority, record, or optimality claim is made.
- The result is useful computationally and for refereeing: in Regime A one
  may use either slot order without changing the dual or hull, while the
  general warning for `sigma^2 != id` remains necessary outside this scoped
  setting.  It also gives a direct coordinate formula for the left dual.
- The result does not repeat the LCD/self-duality criteria, the Regime-A
  `R`-closure list, or the Phase 6 closure audit.  No general Regime-B or
  Regime-C extension is claimed.

## 4. Limitations and an explicit counterexample outside Regime A

The theorem is deliberately restricted to Regime A and `lambda`-QT codes.
It does not assert slot symmetry for arbitrary `F`-linear subspaces, for
Regime B, or for Regime C.

The following independently recomputed example shows that the slot orders
can differ outside Regime A.  Let

```text
F_8 = F_2[alpha]/(alpha^3+alpha+1),
```

with integer encoding `a_0+a_1 alpha+a_2 alpha^2` mapped to
`a_0+2a_1+4a_2` (so `alpha=2`, `alpha^2=4`).  Take `n=2`, `lambda=3`, and
`kappa=1`; since the characteristic is `2` and `2` divides `n=2`, this is a
Regime-C example.  In profile coordinates, let `C` have basis

```text
b1 = (0,0, 1,4, 0,0),
b2 = (0,0, 0,0, 1,0),
b3 = (0,0, 0,0, 0,1).
```

Direct enumeration gives `|C|=512`, and `T_lambda(C)=C` for every one of the
512 codewords.  Direct membership tests over all codewords give

```text
right hull h_1(C) = F_8 (0,0,0,0,1,5),
left hull          = F_8 (0,0,0,0,1,3).
```

Both have eight elements, but they are distinct subspaces.  For the witness
`x=(0,0,0,0,1,5)` and `c=b1`,

```text
< c,x >_1 = 0,
<c,x>_1 has scalar forms (0,0,0),
<x,c>_1 has scalar forms (0,0,2) != (0,0,0).
```

Thus `x` is in the right hull but not in the left hull.  The same example
also has distinct left and right duals.  This refutes any unrestricted
extension of the Phase 7 slot-symmetry statement; it does not assess or
refute a separate Regime-B statement.

## 5. Independent computational verification

Command:

```text
python3 -B examples/phase7/phase7_slot_symmetry_check.py
```

Exit status: **0**.  Exact output:

```text
F9_n1_exhaustive: 184 S-subspaces, all 8 projection-bit patterns, 2 nonzero hulls, ambient-vector cross-check, PASS
F16_n1_exhaustive_sigma2_not_id: 548 S-subspaces, all 8 projection-bit patterns, 2 nonzero hulls, ambient-vector cross-check, PASS
F81_n2_exhaustive: 13288 S-subspaces, all 8 projection-bit patterns, 2 nonzero hulls, PASS
F729_n2_lambda2_kappa1_sigma2_not_id: 88 deterministic small-entry S-subspaces, all 8 projection-bit patterns, PASS
F8_n2_lambda3_kappa1_RegimeC_counterexample: |C|=512, hull sizes 8/8, distinct hulls and duals, PASS
PHASE7_SLOT_SYMMETRY_CHECK=PASS
```

The checker is self-contained and uses only the Python standard library; it
does not import the Phase 4, 5, or 6 checkers.  It implements finite-field
arithmetic and exact linear algebra independently.  The `F9` and `F16`
length-one checks enumerate every subspace of `F^3` and also compare duals
and hulls by ambient-vector enumeration.  The `F16` sample has
`sigma^2 != id`.  The `F81` length-two check enumerates every
`S`-subspace of `S^3`, where `S=F_9[X]/(X^2-4)`.  The `F729` sample uses
`S=F_27[X]/(X^2-2)` with `kappa=1`, hence `sigma^2 != id`; its 88 cases are
a deterministic small-entry sample, not an exhaustive census.  The final
`F8` check directly enumerates all 512 codewords for the counterexample.

These finite computations are supporting evidence only.  The universal
statement is proved in item 2, not by enumeration.

## 6. Existing regressions and manuscript QC

The following commands were run after the manuscript integration:

```text
python3 -B verify_all.py
  -> 30/30 checks PASS
python3 -B examples/phase5/phase5_regimeA_closure_check.py
  -> PHASE5_REGIME_A_CLOSURE_CHECK=PASS
python3 -B examples/phase6/phase6_independent_f9_check.py
  -> PHASE6_INDEPENDENT_F9_CHECK=PASS
python3 -B phase52/verify52.py
  -> exit status 0
```

`python3 build/assemble.py` reports:

```text
main_research_paper.tex written: 1726 lines
labels: 48 unique: 48
undefined refs: []
cite keys not in bib: []
bib items never cited: []
```

A second assembly was byte-for-byte identical
(`ASSEMBLER_REPRODUCIBILITY=PASS`).  The shared theorem-counter simulation
identifies the new statement as Proposition 3.14 and leaves the preceding
statement numbers unchanged.  `git diff --check` passes.  **LaTeX compilation
was not performed in this Phase 7 pass.**

## 7. Changed files and non-claims

The intended manuscript sources are `manuscript_core_sections_2-4.tex`,
`build/intro.tex`, and `build/conclusion.tex`; `main_research_paper.tex` is
regenerated only through `build/assemble.py`.  The Phase 7 artifacts are this
report and `phase7_slot_symmetry_check.py`.  No earlier audit, bibliography
entry, or unrelated manuscript content was edited.

No Regime-B/Regime-C theorem, unrestricted general dual/double-dual equality,
freeness assumption, literature-absence claim, or priority claim is made.
The final Git commit, push, local/remote HEAD comparison, and clean-status
check are performed after staging the intended files; the exact results are
reported in the session completion message.

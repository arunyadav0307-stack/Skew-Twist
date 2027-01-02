# Phase 10 audit report — Euclidean EAQECC conversion

- **Date:** 2026-12-24 (UTC)
- **Branch:** `arena/fbca6d70-skew-twist`
- **Starting commit:** `edf4491c4b65e8551d7c88e017a6c343123cbea5`
- **Scope:** the Euclidean (`kappa=0`) EAQECC conversion, its nonprime-field
  Pauli/trace convention and encoder bookkeeping, the associated finite
  checks, and the Regime-A proof step affected by the same audit.  This is
  not a literature-priority proof, an author-approval record, or a submission
  approval.
- **Verdict:** **SCOPED PASS AFTER CORRECTIONS.**  The corrected Euclidean
  parameters are unchanged.  Two additional manuscript defects were found and
  corrected: the Regime-A profile-operator composition identity and an
  unnecessarily restrictive `m>=2` field hypothesis.  The encoder ancilla
  identity was also made explicit.

## 1. Mathematical audit of the conversion

Write `N=3n`, `E=Phi(C)`, `k_E=dim E`, `D=E^perp`, and
`h=E cap D`, where `perp` is the ordinary Euclidean dual.  For a basis of
`E`, let `Gamma_E` be its Euclidean Gram matrix.  The audited construction
uses the operator space

```
W = E direct-sum E subset F_q^N direct-sum F_q^N,
omega((x,z),(x',z')) = <x,z'> - <x',z>.
```

For `q=p^m`, `m>=1`, the generalized-Pauli convention is

```
X(a)|x> = |x+a>,    Z(b)|x> = chi(Tr_{F_q/F_p}(b x))|x>,
```

with `chi` a nontrivial additive character of `F_p`.  Commutation is governed
by `Tr o omega`, not by the classical coupled form `Omega`.  For an
`F_q`-linear `W`, scalar multiples and nondegeneracy of the trace pairing give
equality of the trace-symplectic dual and the raw `F_q`-symplectic dual.  This
is the arbitrary-finite-field stabilizer argument in Galindo--Hernando--
Matsumoto--Ruano (bibliography key `GalindoHernandoMatsumotoRuano`, Theorem 2
there).  The finite H5--H6 checks are supporting evidence, not a substitute
for this argument.

Directly,

```
W^{perp_omega} = D direct-sum D,
Rad_omega(W)   = W cap W^{perp_omega} = h direct-sum h.
```

In the basis `(b_a,0),(0,b_a)`, the commutator matrix is block off-diagonal
with blocks `Gamma_E` and `-Gamma_E^T`; its rank is `2 rank(Gamma_E)`.
Rank--nullity gives `dim h=k_E-rank(Gamma_E)`, and hence

```
c = rank(Gamma_E) = k_E - dim h.
```

Here `c` counts **q-ary ebits**.  The expanded `F_p`-trace rank is `2mc`; it
must not be reported as `2c` q-ary ebits.

### Logical dimension and encoder counts

The extended stabilizer on `N+c` qudits has `F_q`-dimension `dim W`, so its
fixed-space dimension is `q^(N+c-dim W)`.  Therefore

```
K = N+c-dim W
  = N-2k_E+c
  = N-k_E-dim h
  = N-dim W+c.
```

Since `h subset D` and `dim D=N-k_E`, `K>=0`; also

```
K+c = N-2 dim h <= N,
N-K-c = 2 dim h >= 0.
```

Thus the standard EA encoder uses `N-K-c` ancillas and `c` pre-shared q-ary
ebits.  This agrees with the BDH/Wilde--Brun encoding convention (bibliography
keys `BDH2006`, `BDH2014`, `WildeBrun`), including when `dim W>N`.

### Distance

For `K>0`, the exact symplectic quotient from the arbitrary-field theorem is

```
d_Q = min swt((D direct-sum D) \ (h direct-sum h)).
```

A pair outside `h direct-sum h` has at least one component in `D\h`; its
symplectic weight is at least that component's Hamming weight.  Conversely,
a pure `X^y` operator with `y in D\h` attains `wt(y)`.  Since
`D cap E=h`, `D\h=D\E`, and therefore

```
d_Q = min{ wt(y) : y in D\E } = min{ wt(y) : y in D\h }.
```

The Euclidean theorem's lower-bound formulation is consequently sufficient
here; the pure-`X` realizers give equality.  If `K=0`, then `h=D`, equivalently
`D subset E`; there is no nontrivial logical operator and no distance is
assigned under the manuscript's stated convention.  The code corrects all
errors of weight `<d_Q/2` when `K>0`.

## 2. Classical `Omega` remains a comparison only

The classical form `Omega=varphi_1+varphi_2+varphi_3` is nondegenerate and
symmetric, but it is **not** the Pauli commutation form.  Its radical must not
be substituted for the Euclidean radical in the conversion.

The printed strictness example is consistent: for the generator `(0,1,1)`,

```
(varphi_1,varphi_2,varphi_3) = (0,1,2),    Omega = 0,
dim h_A = 0,    dim rad_Omega = 1.
```

The two verified quantum examples remain:

| Example | Euclidean data | Parameters |
|---|---|---|
| Candidate A | `N=6`, `k_E=1`, `Gamma_E=(0)`, `c=0`, `dim h=1`, `K=4`, `dim D=5`, `d_Q=2` | `[[6,4,2]]_9` |
| Candidate B | `N=6`, `k_E=1`, `Gamma_E=(7)`, `c=1`, `dim h=0`, `K=5`, `dim D=5`, `d_Q=1` | `[[6,5,1;1]]_9` |

Candidate A satisfies the stated quantum Singleton equality in the regime
`d_Q <= (N+2)/2`; this is not a record or optimality claim.  Candidate B's
classical Gray distance is `2`, while its quantum distance is `1`.  The old
tuples `[[6,5,2;1]]_9` and `[[6,4,1]]_9` are not established and remain
absent from the generated manuscript.

## 3. Additional corrections found in the audit

1. **Regime-A profile operators.**  With
   `P2(z)=(0,z2,z3)` and `N(z)=(0,0,z2)`, the correct identities are
   `P2 N = N P2 = N`, not `P2 N=0`.  The manuscript and the Phase 5/6 audit
   reports now carry this correction and an explicit erratum.  The closure
   conclusion is unchanged: the remaining mixed products vanish and
   `P1+P2=id` still proves the `RC` formula.
2. **Field hypothesis.**  The core now states `q=p^m`, `m>=1`, with
   `kappa=0` when `m=1`.  The previous `m>=2` restriction was not used by the
   proofs and unnecessarily excluded prime fields.  The trace wording now says
   “with the trace when `q` is nonprime” rather than implying a nonprime-only
   construction.  No Euclidean parameter changes.
3. **Encoder clarification.**  The proof now displays
   `N-K-c=2 dim h`, making the ancilla count and its nonnegativity explicit.

## 4. Historical core and assembler reconciliation

`manuscript_core_sections_2-4.tex` is intentionally a **historical draft core**
for Sections 2--3.  `build/assemble.py` applies the audited Phase 5/9
replacement blocks and the Phase 9 provenance replacement to generate the
final manuscript; the Phase 10 Euclidean Section 4 is already corrected in the
core.  The core header now says this explicitly.  The generated
`main_research_paper.tex` is not hand-edited.

The assembler contains Phase 10 guards for the corrected operator identity,
trace convention, `Gamma_E`/`c`, `K`, the ancilla identity, and the absence of
the obsolete tuples and old `Gamma_Omega` entanglement formula.  The recovered
build was required to reproduce the preserved final TeX byte-for-byte before
the final checks were accepted.

## 5. Reproducibility and inspection results

The complete output is saved in
`examples/phase10/PHASE10_VERIFICATION.txt`.

| Check | Result |
|---|---|
| `python3 -B verify_all.py` | **36/36 PASS** |
| Phase 5 Regime-A closure checker | **PASS** |
| Phase 6 independent `F_9` checker | **PASS** |
| Phase 7 slot-symmetry checker | **PASS** |
| `python3 -B phase52/verify52.py` | exit **0**; final `NONE` is the known non-QT diagnostic |
| `python3 -B examples/phase10/phase10_conversion_quotient_check.py` | all **23 subspaces** of `F_4^1`, `F_4^2`, `F_9^1`, and `F_9^2`; quotient dimensions and distances **PASS** |
| `python3 build/assemble.py` twice | byte-identical TeX; **PASS** |
| TeX inventory | **1690 lines**, **48 unique labels**, **29 bibliography entries**; no undefined refs, missing citation keys, or uncited bib items |
| JS TeX harness, three passes | **30 pages**, **449410 bytes**, no LaTeX errors or undefined-reference warnings |
| PDF copies | root and `build/compile` copies are byte-identical |
| PDF text guards | no `??`, no obsolete tuples; `examples/phase10` occurs on page 27 |
| Visual inspection | pages 1, 2, 16, 17, 18, 23, 24, 25, 27, and 30 rendered and inspected |
| `git diff --check` | **PASS** |

Final artifact hashes:

```
main_research_paper.tex
  d956dcf008129200c6e532651eaf8220303d1db55706215e69e8f25dc47e85c6
main_research_paper.pdf
  84b283cff62780cbc0be55523842e4370c7878598da75197bb7ef5cdc90bea38
build/compile/main_research_paper.pdf
  84b283cff62780cbc0be55523842e4370c7878598da75197bb7ef5cdc90bea38
```

The PDF hash is for this final rebuild; PDF metadata can change between
otherwise identical TeX builds.

## 6. Scope limits and Git status

- Finite computations certify explicit values and objects; they do not prove
  universal statements.  Universal conversion claims rest on the audited
  stabilizer proof and the manuscript's proof.
- No novelty, first-occurrence, record, optimality, broad LCD, general
  double-dual, or general left/right slot-symmetry claim is authorized.
  Proposition 3.14 remains a Regime-A statement only.
- The full text of Liu--Yu--Hu was not available through the previously tried
  routes; no exact theorem content or novelty was inferred from metadata.
- The historical administrative/submission records are not current author
  approval.  No commit, push, journal submission, or author approval was made
  as part of this audit.
- During a sandbox handoff the local checkout was reset to the base commit.
  The existing branch was restored to its remote `edf4491...` HEAD with a
  mixed reset, missing tracked build files were restored, and the final TeX
  was checked byte-for-byte against the preserved Phase 10 artifact.  No
  other branch was used.

# Phase F independent proof review

## Scope, method, and evidence

Base manuscript commit: `1ba2c59a47e6ea82cae535fe1831685a4c28bb4b`.
The manuscript `main_research_paper.tex` was read only.  No statement, proof,
protected block, declaration, build file, or CI workflow was edited.

The derivations below were written from the definitions of the pairing, the
profile map, the dual, the hull, and the quotient-ring actions before comparing
the corresponding proof bodies.  The finite computations use the new
standard-library-only program `examples/phaseF/phaseF_review.py`; it does not
import or call the manuscript's `verify_all.py` routines.  The existing Phase
24 catalog and Phase A CSV are used only as data for the printed generators and
parameters.

This is a same-AI review, not a substitute for a human mathematician.  The
status labels have the following meanings:

* **CHECKED BY CODE**: a deterministic finite computation from the definitions;
  it is not a universal proof.
* **CHECKED BY HAND**: an independent derivation and proof comparison by the
  reviewer; it is not formal proof-assistant verification.
* **GAP FOUND**: a skipped, delegated, circular, or overbroad step is present.
  The note says whether this is a proof-presentation gap or a statement
  counterexample.
* **NOT CHECKED**: the claim was not established by this review.

The consolidated computational evidence is
`examples/phaseF/phaseF_results_all.json`; the command and log are
`python3 -B examples/phaseF/phaseF_review.py all` and
`examples/phaseF/all.log`.

## 1. Independent derivations and comparison with the proofs

### 1.1 Theorem 3.3: hull as radical and total isotropy

**Statement and lines.** Theorem 3.3 is at lines 556–567; its proof is at lines
570–580, with the slot-convention remark at lines 582–596.

**Derivation from the definitions.**  By the coupling expansion, for every
`c in C` and every candidate `y`,

```
<c,y>_kappa = 0  iff  phi_i(Phi(c),Phi(y)) = 0 for i=1,2,3.
```

Consequently `C^{perp_kappa}` is the intersection of the three right-orthogonal
sets.  If `y` also belongs to `C`, then `Phi(y)` belongs to `Phi(C)`, so these
are precisely the three right-radical conditions.  Intersecting with `C` and
applying the bijection `Phi` gives the three displayed expressions in
`h_kappa(C)`.  If `x,y` are both in the hull, then `x in C` and
`y in C^{perp_kappa}`, hence `<x,y>_kappa=0`; this is total isotropy.  The
hull is an F-linear subspace because the dual is closed under addition and
F-scalar multiplication (the right-slot semilinearity supplies the latter).

**Comparison.**  Lines 571–579 use exactly these steps.  I found no skipped,
circular, or missing-hypothesis step in the proof body.  The right-slot
convention in lines 582–596 is essential; it is not an optional simplification
when `sigma^2 != id`.  The general finite code checks include direct right and
left dual computations and direct hull intersections.

### 1.2 Lemma 3.4: dual dimension `3n - dim_F(RC)`

**Statement and lines.** Lines 598–607; proof lines 609–653.

**Derivation from the definitions.**  Choose an F-basis of `C`, with profile
rows `(u_a,d_a^0,d_a^1)`, and let `U,D_0,D_1` be the corresponding matrices.
Put `z=Phi(y)^sigma`.  The three expansion conditions are exactly

```
U z^1 = 0,   D_0 z^2 = 0,   D_1 z^2 + D_0 z^3 = 0,
```

or `A_C z=0` for the block matrix displayed at lines 629–633.  The map
`y -> z` is bijective, so the dual dimension is `3n-rank(A_C)`.  Swapping the
last two profile blocks turns the row space into the span of

```
(u_a,0,0),   (0,0,d_a^0),   (0,d_a^0,d_a^1).
```

These are the images of the basis vectors under multiplication by
`(1|0)`, `(0|v)`, and `(0|1)`, respectively.  Those three elements form an
F-basis of `R`, so the rank is `dim_F(RC)`.  This proves the dimension formula.
The right-slot semilinearity also gives `C^{perp_kappa}=(RC)^{perp_kappa}` and
R-closedness of the dual.  Finally, `C` is contained in `RC` because the unit
of `R` is present; hence equality of the dual dimension with `3n-dim C` is
exactly the condition `RC=C`.

**Comparison.**  Lines 609–652 contain the same matrix and rank argument.  The
use of `C subseteq RC` in the final “exactly when” sentence at lines 605–606 is
implicit in the proof, but it is an immediate unit-module inclusion, not an
unstated mathematical hypothesis.  No circularity was found.  The code checks
both right and left dual dimensions against `3n-dim(RC)`.

### 1.3 Theorem 3.5: hull dimension and generators

**Statement and lines.** Lines 655–676; proof lines 678–714.

**Derivation from the definitions.**  Write an element of `Phi(C)` as
`z=sum_a t_a b_a`.  Testing against basis elements `b_b` and using
right-slot semilinearity gives

```
phi_i(b_b,z) = sum_a t_a^sigma (Gamma_i)_{b,a}.
```

Thus the hull coefficients are exactly the solutions of
`t^sigma * Gamma_tilde = 0`, which is part (b).  The map `t -> t^sigma`
identifies this solution set with the right kernel of the F-linear map
`s -> s*Gamma_tilde`.  Although Frobenius is not F_q-linear in the usual
scalar sense, applying `sigma^{-1}` to the coefficients shows that it takes
F_q-bases to F_q-bases and preserves dimension.  Rank–nullity therefore gives
`dim h = k-rank(Gamma_tilde)`, proving (a), including basis independence.
When `sigma^2=id`, the identity
`phi_i(u,v)^sigma=phi_i(v,u)` gives `Gamma_tilde=Gamma^sigma`, and the stated
simplification follows.

**Comparison.**  Lines 678–714 contain the same coefficient calculation and
rank–nullity argument.  Lines 695–710 compress the Frobenius-dimension step;
the coefficient argument above fills that compression and shows that it is
valid, not circular.  No regime, freeness, invariance, or coprimality hypothesis
is needed.  The code evaluates both the direct hull and the displayed generator
formula, including nontrivial `kappa=1` cases.

### 1.4 Theorem 3.9 and Corollary 3.10: Regime A

**Statement and lines.** Theorem 3.9 is at lines 772–819; its proof is at lines
821–945.  Corollary 3.10 is at lines 977–985; its proof is at lines 987–1003.
The supporting pairing and residual-nondegeneracy lemmas are at lines 743–769.

**Derivation from the definitions.**  In Regime A, `S` is a field and `Phi(C)`
is an S-subspace of `S^3`.  For an S-basis `g_j`, the dual conditions can be
tested after multiplying by every `s in S`.  The pairing identity and residual
nondegeneracy reduce them to

```
g_j^1 (y^1)^dagger = 0,
g_j^2 (y^2)^dagger = 0,
g_j^2 (y^3)^dagger + g_j^3 (y^2)^dagger = 0.
```

Since every nonzero element of `S` is invertible and `dagger` is bijective on
coefficient representatives, these conditions become exactly the coordinate
conditions in part (a), according to the three projection bits.

For the hull, the coordinate dual and the vanishing projection blocks force
`h subseteq V`.  Both `C` and the coordinate dual are S-subspaces, while `V` is
the S-line `S e_3`; hence `h` is either `0` or `V`.  Moreover `h=V` exactly when
`e_3 in C` and `b=0`.  In that case, subtracting `w e_3` from each `(u,0,w)` in
`C` gives `C=(C cap S e_1) + S e_3`, hence `C=A_0 times V`; the converse is
immediate.  This also gives separability in the nonzero-hull case and the two
shift invariances.

For R-closure, multiplication by the three R-basis elements induces
`P_1(z)=(z^1,0,0)`, `P_2(z)=(0,z^2,z^3)`, and `N(z)=(0,0,z^2)`.  Their sum and
images give `Phi(RC)=P_1(Phi C)+P_2(Phi C)+N(Phi C)`.  In the field regime its
S-dimension is `delta=a+b+(b or c_0)`, and inclusion `Phi(C) subseteq Phi(RC)`
gives the closure criterion `r=delta`.  The six invariant coordinate forms and
their hull values follow directly.

Corollary 3.10 follows without additional hypotheses: LCD is the zero-hull
case; self-orthogonality is `h=C`, hence `C` is `0` or `V`; and a self-dual code
would be R-closed with `2k=3n`, while `k=rn`, giving the impossible equation
`2r=3`.

**Comparison.**  Lines 821–945 use the stated pairing/residual lemmas and the
same projection and R-action argument.  I found no skipped or circular step and
no hidden freeness, separability, or R-closedness assumption.  Lines 987–1003
are the corresponding direct consequences.  The irreducibility hypothesis is
used essentially; it is not silently extended to Regimes B or C.

### 1.5 Proposition 3.12: LCD/self-dual criteria and one-generator form

**Statement and lines.** The proposition at lines 1043–1068; proof lines
1070–1104.  (The following left/right slot-symmetry proposition is reviewed
separately in section 1.6.)

**Derivation from the definitions.**  Parts (a)–(c) follow from the hull rank
formula and the dual-dimension formula: zero hull is full Gram rank;
self-orthogonality is vanishing of all basis Gram entries; and self-duality is
that vanishing condition together with `2k=3n`.  For the converse in (c), the
inclusion `C subseteq C^{perp}` and `dim(RC) >= k` force equality of dimensions.

For a one-generator code `C=gS`, the residual pairing identity is valid for any
quotient ring `S`, not only in Regime A.  It gives the three conditions in
(d)(i).  Substituting `y=gs` gives `h=gW` with the displayed `W`.  The map
`s -> gs` has kernel `Ann(g)`, and `Ann(g) subseteq W`; rank–nullity on `W`
gives `dim h=dim W-dim Ann(g)`, and (iii) follows.  The map `dagger` is used as
a coefficient map on degree-`<n` representatives; the argument does not require
it to be a ring automorphism of `S`.

**Comparison.**  Lines 1070–1104 use earlier lemmas rather than circularly
assuming the proposition.  I found no missing hypothesis in (a)–(d).  The
finite code suite checks the generator, annihilator, dimension, LCD, and dual
formulas on nine explicit cases in Regimes A, B, and C.  Six cases are ambient
exhaustive; the three larger cases are explicitly basis-only, so they are not
presented as exhaustive universal verification.

### 1.6 Regime-A left/right slot symmetry

**Statement and lines.** Lines 1126–1148; proof lines 1150–1184.

**Derivation from the definitions.**  For the left dual, expansion gives

```
<y^1,c^1>_sigma=0,  <y^2,c^2>_sigma=0,
<y^2,c^3>_sigma + <y^3,c^2>_sigma=0
```

for every `c in C`.  Each projection `C_j={c^j:c in C}` is an S-submodule of
the field `S`, hence is either `0` or `S`.  Nondegeneracy in the second slot
therefore gives precisely the same coordinate conditions as the right dual:
`y^1=0` if `a`, `y^2=0` if `b or c_0`, and `y^3=0` if `b`.  Intersecting with
`C` gives equality of the two hulls.  No condition on `sigma^2` is used.

**Comparison.**  Lines 1150–1184 contain this projection/nondegeneracy argument.
No skipped or circular step was found.  The exhaustive Regime-A code run checks
left/right dual equality for every included modulus and every applicable
`kappa`; no slot-symmetry claim in Regimes B or C is inferred.

### 1.7 Proposition 3.11: Regime-B counterexamples

**Statement and lines.** Lines 1005–1028; proof lines 1030–1041.

**Independent finite derivation.**  Using the manuscript's F9 encoding, `n=2`,
`lambda=3`, `kappa=0`, and `nu=6`, the new harness constructs the S-closures
from the displayed generators and computes the dual and hull directly.  It
obtains:

* `C_1`: `k=1`, `h=C_1`, `dim h=1`; a computed hull basis is
  `(0,0,0,0,1,8)` (a nonzero scalar multiple of the displayed generator).
  The hull is `T_lambda`-invariant but not `T_nu`-invariant.
* `C_2`: `k=3`, it is non-separable, and `h=v e_2 S` has dimension `1`; a
  computed hull basis is `(0,0,0,0,1,4)`.
* The exact F7 witness referenced by the accompanying script also checks:
  `k=5`, `h=span{(0,0,0,0,1,7)}`, not `T_lambda`-invariant, and
  `T_nu`-invariant.  A separate deterministic search found another Regime-B
  witness at sample 1202 (1203 samples tested), with hull basis
  `(0,0,0,0,1,5)` and the same one-sided invariance pattern.  The raw generators
  are retained in the JSON.

**Comparison and gap.**  Lines 1030–1036 do not display the finite computations;
they delegate them to `verify_all.py` section F, checks F5–F8.  In particular,
the reverse existential assertion at lines 1017–1019 has no explicit code in
the proposition itself, and the proof does not identify the F7 generators or
show their computation.  This is a **proof self-containment gap**, not a
counterexample to the statement: the independent computations above support the
asserted finite properties.  The manuscript was not edited.

### 1.8 Theorem 4.3(a)–(d): quantum conversion

**Statement and lines.** Lines 1270–1293; proof lines 1295–1353.  The section
assumes `kappa=0` (lines 1200–1203).

**Derivation from the definitions.**  Put `D=E^perp`, `h=E cap D`, and
`W=E+E` in the phase space.  For the standard symplectic form, direct
expansion gives

```
W^{perp_omega}=D+D,   Rad_omega(W)=W cap W^{perp_omega}=h+h.
```

In the basis `(b_a,0),(0,b_a)`, the commutator matrix is
`[[0,Gamma_E],[-Gamma_E^T,0]]`, so its F_q-rank is `2 rank(Gamma_E)`.  Rank–nullity
also gives `dim h=k_E-rank(Gamma_E)`, hence `c=rank(Gamma_E)=k_E-dim h`.
The parameter identities become

```
K=N-2k_E+c=N-k_E-dim h=N-dim W+c,
K+c=N-2 dim h <= N,
K=N-k_E-dim h >= 0,
N-K-c=2 dim h.
```

For distance, a nontrivial logical pair in `(D+D)-(h+h)` has at least one
component in `D-h`; its symplectic weight is at least that component's ordinary
weight.  A pure `X^y` operator with `y` attaining the minimum attains the lower
bound.  Since `D cap E=h`, `D-h=D-E`.  Also `K=dim D-dim h`, so `K=0` exactly
when `D subseteq E`, and otherwise the displayed minimum is nonempty.

**Comparison.**  The algebraic steps at lines 1296–1326 and 1339–1350 agree with
this derivation.  Lines 1303–1305 and 1319–1333 explicitly invoke external
arbitrary-finite-field stabilizer/EA results, and lines 1328–1333 rely on the
standard encoding construction.  Those external theorems were not re-derived or
independently audited here.  The ancilla arithmetic at lines 1335–1337 is
checked in every printed kappa=0 row.  The physical encoding and the assertion
that the construction corrects all errors of weight `<d_Q/2` at lines 1289–1291
and 1351–1352 remain **NOT CHECKED** as a physical quantum construction; they
are not inferred merely from matching numerical parameters.

### 1.9 Proposition 4.6 and `purev`

**Statement and lines.** Lines 1392–1396; proof lines 1398–1407; the explicit
example and its verification are at lines 1409–1427.

**Derivation from the definitions.**  For `C=vW`, the profile image has only
the third block, so `k_E <= n`.  Since `c >= 0`,
`K=N-2k_E+c >= N-2n=n>0`, and the distance formula applies.  Every coordinate
vector in the first (u) block is Euclidean-orthogonal to `E`, but is not in `E`;
thus there is a weight-one logical vector and no zero vector in the difference
set, so `d_Q=1`.  The example supplies the separate assertion that classical
Gray distance can exceed one.

**Comparison.**  Lines 1398–1406 contain this argument without a missing
hypothesis.  Lines 1423–1427 delegate the example's numerical verification to
`verify_all.py` section C; the new harness independently checks the exact
example instead of relying on that delegation.  It obtains raw Gram value `7`,
`c=1`, `dim h=0`, `K=5`, Euclidean and symplectic `d_Q=1`, and Gray distance `2`.

## 2. Textual overclaims and assertions outside protected proof bodies

The following quotations are from the unchanged base manuscript.  Line numbers
are the base-file line numbers.  No text was edited.

1. **Overbroad wording — GAP FOUND.**  Lines 1112–1114 say:

   > Outside Regime A, general nonexistence is not claimed; it is proved in
   > Corollary~\ref{cor:regimeA}(c) and for the rank-one free family
   > ($\dim_{\F}g\cdot S\le n<3n/2$).

   This can be read as claiming general nonexistence outside Regime A.  That
   reading is contradicted by the immediately following Regime-C self-dual
   witness at lines 1115–1123; the independent harness checks that witness for
   both `kappa=0` and `kappa=1`.  Corollary 3.10(c) itself is explicitly under
   the Regime-A hypothesis at lines 977–983.  The rank-one dimension remark is
   a separate special case, not a general outside-Regime-A theorem.

2. **Unverified universal textual assertion — NOT CHECKED.**  Lines 592–596 say:

   > in either slot order; this covers $\kappa=0$, every worked example of this
   > paper, and the whole of Section~\ref{sec:eaqecc}.  For $\sigma^{2}\ne\mathrm{id}$
   > the two slot orders define different sets in general (an explicit example is
   > recorded in the audit material accompanying this paper), and only the
   > right-slot forms above are correct.

   This review did not inventory and verify every worked example or the
   referenced `sigma^2 != id` audit example.  The finite fields used here have
   `m<=2`, so their `kappa=1` cases still have `sigma^2=id`; this is not a code
   verification of the `sigma^2 != id` assertion.  The quotation is recorded as
   an unverified textual claim, not declared false.

3. **External MDS terminology — NOT CHECKED.**  Lines 1379–1381 say:

   > It is a quantum MDS code, since
   > $K+2(d_{Q}-1)=4+2=6=N+c$ in the regime $d_{Q}=2\le(N+2)/2$.

   The harness verifies the displayed parameters and arithmetic.  It does not
   independently establish the external Singleton-bound citation or the MDS
   terminology, so the MDS label is not independently verified here.

## 3. Exact computational results

### 3.1 Exhaustive Regime-A run

For each modulus, `Q=q^n` and the harness enumerates every RREF S-subspace of
`S^3`; the number is `2Q^2+2Q+4`, including the zero and full spaces.  It then
checks every applicable `kappa` (`0` for prime fields and `0,1` for F4/F9).
The following are **code instances per modulus**, not necessarily distinct codes
across different moduli.  “Evaluations” means code–kappa combinations; each
Regime-A evaluation applies eight Boolean predicates (five general and three
Regime-A predicates).

| Field | n | lambda | Code instances | Code–kappa evaluations | Failures |
|---|---:|---:|---:|---:|---:|
| F2 | 1 | 1 | 16 | 16 | 0 |
| F3 | 1 | 1 | 28 | 28 | 0 |
| F3 | 1 | 2 | 28 | 28 | 0 |
| F3 | 2 | 2 | 184 | 184 | 0 |
| F4 | 1 | 1 | 44 | 88 | 0 |
| F4 | 1 | 2 | 44 | 88 | 0 |
| F4 | 1 | 3 | 44 | 88 | 0 |
| F4 | 3 | 2 | 8,324 | 16,648 | 0 |
| F4 | 3 | 3 | 8,324 | 16,648 | 0 |
| F9 | 1 | 1 | 184 | 368 | 0 |
| F9 | 1 | 2 | 184 | 368 | 0 |
| F9 | 1 | 3 | 184 | 368 | 0 |
| F9 | 1 | 4 | 184 | 368 | 0 |
| F9 | 1 | 5 | 184 | 368 | 0 |
| F9 | 1 | 6 | 184 | 368 | 0 |
| F9 | 1 | 7 | 184 | 368 | 0 |
| F9 | 1 | 8 | 184 | 368 | 0 |
| F9 | 2 | 4 | 13,288 | 26,576 | 0 |
| F9 | 2 | 5 | 13,288 | 26,576 | 0 |
| F9 | 2 | 7 | 13,288 | 26,576 | 0 |
| F9 | 2 | 8 | 13,288 | 26,576 | 0 |

Field totals are F2: 16 instances/16 evaluations; F3: 240/240; F4:
16,780/33,560; F9: 54,624/109,248.  The grand total is **71,660 code instances,
143,064 code–kappa evaluations, and 0 failures**.  Equivalently, all
**1,144,512** Boolean predicate results in those evaluations passed.

The empty Regime-A field/`n` combinations are exactly `(F2,2)`, `(F2,3)`,
`(F3,3)`, `(F4,2)`, and `(F9,3)`; no code count is invented for those empty
cases.  The checks cover dual dimensions (right and left), hull rank and
generators, the `{0,V}` dichotomy, `h=V iff C=A0 times V`, and left/right slot
equality.

### 3.2 Random all-regime hull-dimension run

The deterministic seed is `20261224` with fixed suite offsets.  Each row has
500 random lambda-QT codes at `kappa=1`, hence `sigma != id`.

| Field | Regime | Codes | Failures | Modulus options sampled |
|---|---|---:|---:|---:|
| F4 | A | 500 | 0 | 5 |
| F4 | B | 500 | 0 | 1 |
| F4 | C | 500 | 0 | 3 |
| F9 | A | 500 | 0 | 12 |
| F9 | B | 500 | 0 | 4 |
| F9 | C | 500 | 0 | 8 |

Total: **3,000 codes and 0 failures** (15,000 general Boolean predicate results;
five per code).  Both fields have `m=2`, so `sigma^2=id` in these runs.  There
is no computational `sigma^2 != id` coverage in this suite.

### 3.3 Printed quantum rows and true symplectic minima

For every printed kappa=0 row, the harness recomputes `K`, `c`, and `dim h_E`
from the generators and checks the parameter identities.  There are 24 such
rows: 21 with `K>0` and three with `K=0` (`M03a`, `M14`, `M15`).  `M03b` is not
a quantum-conversion row because it has `kappa=1` and printed `--` parameters.
All 24 rows pass the `K=N-2k+c`, `c=rank(Gamma_E)`, hull-dimension,
nonnegativity, `K+c<=N`, ancilla, and `K=0` equivalence checks.

For the nine required prime-field rows with `K>0`, increasing-weight brute
force tests the true minimum in `(D+D)-(h+h)`.  The candidate count is the
number tested through the first minimum witness, including all lower weights;
it is not the size of the whole phase space.  Every printed distance equals
both the Euclidean minimum in `D-E` and the symplectic minimum.

| ID | q | K | c = rank(Gamma_E) | rank(omega on W) | printed / Euclidean / symplectic d_Q | Symplectic candidates |
|---|---:|---:|---:|---:|---:|---:|
| N01 | 2 | 2 | 0 | 0 | 2 / 2 / 2 | 38 |
| N02 | 2 | 4 | 2 | 4 | 2 / 2 / 2 | 20 |
| N03 | 2 | 7 | 2 | 4 | 2 / 2 / 2 | 56 |
| N04 | 2 | 5 | 2 | 4 | 2 / 2 / 2 | 65 |
| N05 | 3 | 3 | 1 | 2 | 2 / 2 / 2 | 51 |
| N06 | 3 | 4 | 2 | 4 | 2 / 2 / 2 | 115 |
| N07 | 3 | 5 | 0 | 0 | 2 / 2 / 2 | 202 |
| N08 | 3 | 4 | 1 | 2 | 2 / 2 / 2 | 1,547 |
| N09 | 3 | 6 | 3 | 6 | 3 / 3 / 3 | 3,403 |

Total symplectic candidates tested through the nine minima: **5,497**.  The
commutator rank equals `2c` in every row, including all 24 kappa=0 rows.

### 3.4 Trace-symplectic identity for q=4 and q=9

For each requested row, the harness exhaustively enumerates the trace-orthogonal
and Euclidean-orthogonal factor spaces.  It then enumerates every pair in both
Cartesian products and compares canonical digests; the exact factor-set equality
is also recorded.  Thus this is not a random sample of the phase space.

| ID | q | N | Candidates per factor side | Factor size | Pairs enumerated in each product | Full product equality |
|---|---:|---:|---:|---:|---:|---|
| M10 | 4 | 3 | 64 | 16 | 256 | PASS |
| M12 | 4 | 6 | 4,096 | 1,024 | 1,048,576 | PASS |
| M01 | 9 | 3 | 729 | 81 | 6,561 | PASS |
| M13 | 9 | 3 | 729 | 81 | 6,561 | PASS |

### 3.5 One-generator Proposition 3.12(d) checks

| Field | n, lambda, kappa | Regime | k | dim h | dim W | dim Ann(g) | Ambient check |
|---|---|---|---:|---:|---:|---:|---|
| F4 | 1, 1, 0 | A | 1 | 1 | 1 | 0 | exhaustive, 64 candidates |
| F4 | 1, 1, 1 | A | 1 | 1 | 1 | 0 | exhaustive, 64 candidates |
| F4 | 2, 1, 0 | C | 1 | 1 | 2 | 1 | exhaustive, 4,096 candidates |
| F4 | 2, 1, 1 | C | 2 | 1 | 1 | 0 | exhaustive, 4,096 candidates |
| F4 | 3, 1, 1 | B | 3 | 1 | 1 | 0 | basis-only |
| F9 | 1, 1, 0 | A | 1 | 1 | 1 | 0 | exhaustive, 729 candidates |
| F9 | 1, 1, 1 | A | 1 | 1 | 1 | 0 | exhaustive, 729 candidates |
| F9 | 2, 3, 1 | B | 2 | 2 | 2 | 0 | basis-only |
| F9 | 3, 1, 1 | C | 3 | 1 | 1 | 0 | basis-only |

Total: **9 cases, 0 failures**; six ambient-exhaustive cases tested **9,778**
ambient candidates.  The three basis-only cases are not represented as
ambient-exhaustive checks.

### 3.6 Explicit witness checks

* Proposition 3.11 `C_1` and `C_2`: all stated hull, dimension,
  non-separability, and one-sided invariance checks passed.
* The exact F7 reverse-invariance witness passed with `k=5` and hull basis
  `(0,0,0,0,1,7)`; the independent random witness also passed after 1,203
  samples.
* The pure-`v` Example 4.7 passed with raw Gram value `7`, `c=1`, `K=5`,
  Euclidean and symplectic distance `1`, and Gray distance `2`.
* The Regime-C self-dual witness in the scope remark passed for both
  `kappa=0` and `kappa=1`: `k=3`, `Gamma=0`, `RC=C`, and both duals equal `C`.

## 4. Result / proof-status table

`PASS` below means that no concrete statement error was found within the stated
scope.  It is not a novelty, optimality, author-approval, or submission-readiness
claim.  The proof-status column uses only the four requested labels.

| result | proof status | note |
|---|---|---|
| Theorem 3.3 — PASS | CHECKED BY HAND | Lines 556–580; radical and isotropy derivation matches. Right-slot convention is essential. |
| Lemma 3.4 — PASS | CHECKED BY HAND | Lines 598–653; `A_C` rank equals `dim(RC)`. Right/left dual dimensions also passed in code. |
| Theorem 3.5 — PASS | CHECKED BY HAND | Lines 655–714; coefficient and rank–nullity derivation matches. Lines 695–710 contain a valid compressed Frobenius-dimension step. |
| Theorem 3.9(a)–(c) — PASS | CHECKED BY HAND | Lines 772–945; Regime-A coordinate, dichotomy, closure, and dual-dimension arguments checked. Exhaustive finite run: 71,660 instances, 143,064 evaluations, 0 failures. |
| Corollary 3.10 — PASS | CHECKED BY HAND | Lines 977–1003; LCD/self-orthogonal consequences and Regime-A-only nonexistence checked. |
| Proposition 3.12(a)–(c) — PASS | CHECKED BY HAND | Lines 1043–1104; criteria follow from earlier rank and dual formulas without circularity. |
| Proposition 3.12(d), universal argument — PASS | CHECKED BY HAND | Lines 1089–1103; residual identity and `Ann(g)` rank–nullity are valid in any regime. |
| Proposition 3.12(d), finite checks — PASS | CHECKED BY CODE | Nine cases, 0 failures; six ambient-exhaustive and three explicitly basis-only. |
| Regime-A slot symmetry — PASS | CHECKED BY HAND | Lines 1126–1184; left and right projection conditions agree. Exhaustive Regime-A code checks passed; no B/C symmetry claim made. |
| Proposition 3.11(a) — statement supported; proof gap | GAP FOUND | Lines 1030–1036 delegate F5/F8 computations instead of displaying them. Independent C1/C2 checks passed; no statement counterexample found. |
| Proposition 3.11(b) — statement supported; proof gap | GAP FOUND | Lines 1017–1019 and 1030–1036 do not display the reverse witness. Exact F7 and an independent witness passed; the proof remains delegated. |
| Theorem 4.3(a)–(c), algebra — PASS | CHECKED BY HAND | Lines 1296–1326 and 1339–1350; symplectic dual, rank, parameter, and distance-set derivations match. External stabilizer citations were not re-derived. |
| Theorem 4.3(d), ancilla arithmetic — PASS | CHECKED BY CODE | `N-K-c=2 dim h` passed in all 24 kappa=0 printed rows. |
| Theorem 4.3(d), physical encoding/error correction — NOT VERIFIED | NOT CHECKED | Lines 1289–1291 and 1351–1352 rely on the standard physical EAQECC construction; no independent quantum encoding test was performed. |
| Proposition 4.6, universal pure-v argument — PASS | CHECKED BY HAND | Lines 1392–1407; `K>0` and a weight-one logical coordinate vector give `d_Q=1`. |
| Proposition 4.6, explicit example — PASS | CHECKED BY CODE | Exact F9 example: Gram `7`, `c=1`, `K=5`, Euclidean/symplectic `d_Q=1`, Gray distance `2`. |
| Finite coverage with `sigma^2 != id` — NOT PERFORMED | NOT CHECKED | F2/F3/F4/F9 have `m<=2`; the requested `kappa=1` runs on F4/F9 have `sigma^2=id`. |
| Quantum MDS label in Example 4.6 — NOT VERIFIED | NOT CHECKED | Parameters and arithmetic passed; the external Singleton-bound/MDS justification was not independently audited. |

## 5. Final reproduction and unresolved verification limits

`python3 -B reproduce_all.py` was run successfully: **8/8 steps passed**
(`SCRIPTS_PASS=8 SCRIPTS_FAIL=0`).  The log is
`examples/phaseF/reproduce_all.log`.  It was rerun after the single Phase F
commit as well; the final commit hash is reported in the accompanying final
response rather than embedded in this report (embedding it would change the
commit).

What could not be verified: this same-AI review is not a human mathematician's
certification or a formal proof verification.  Universal claims outside the
listed finite cases remain hand-reviewed only; the three larger one-generator
cases are basis-only rather than ambient-exhaustive; no `sigma^2 != id` finite
example was tested; no slot symmetry in Regimes B or C, general double-dual
identity, priority, record, optimality, or author approval is asserted.  The
actual EAQECC encoding/error-correction construction, external stabilizer and
Singleton-bound citations, and the MDS label were not independently verified.
Proposition 3.11's proof remains delegated as described above, although its
finite statements were independently supported.  No current PDF/page/layout or
submission-readiness verification was performed.

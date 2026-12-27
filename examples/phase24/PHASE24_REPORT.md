# Phase 24 — consolidated example inventory and verification

**Status:** computational construction and independent verification complete; the marked manuscript section is inserted; hosted clean compilation and automated PDF audit passed. Human visual review remains pending.

## Scope and conventions

The numerical inventory contains the two numbered `example` environments and every explicitly instantiated code in the surrounding propositions/remark, plus explicitly identified script-only witnesses supporting existential/closed-form statements. Candidate B and the code C1 in Proposition `prop:sharp(a)` are the same code and are consolidated. M03a/M03b are the same profile code with κ=0 and κ=1, respectively. M01 and M02 are explicitly labeled numerical representatives of more general statements. The ten fixed Regime-A samples are audit benchmarks, not additional manuscript examples.

The current manuscript permits `m >= 1`; therefore F2 and F3 are in scope. Regime labels are recomputed from `x^n-lambda`, rather than copied from historical reports.

* **Block-alphabet distance** `d_block`: minimum of `wt(u) + #{i : (d0_i,d1_i) != (0,0)}` over nonzero codewords.
* **Gray/profile distance** `d_gray`: minimum ordinary Hamming weight of the full profile vector in F^(3n).
* **Quantum distance** `d_Q`: minimum Hamming weight on `E^perp \ E`, only for κ=0 and K>0, using the ordinary Euclidean dual. It is undefined for K=0.
* `c` is always `rank(Gamma_E)`, the ordinary Euclidean Gram rank. `rank(Gamma_Omega)` and `dim(rad_Omega)` are retained only as classical comparisons. No quantum conversion is asserted for κ≠0.

## Existing manuscript inventory

| ID | field | n | λ | κ | k | Reg | rank Γ̃ | dim hκ | dim radΩ | d_block | d_Gray |
|---|---|---|---|---|---|---|---|---|---|---|---|
| M01 | F9 | 1 | 1 | 0 | 1 | A | 1 | 0 | 0 | 2 | 2 |
| M02 | F9 | 1 | 1 | 0 | 1 | A | 1 | 0 | 1 | 1 | 2 |
| M03a | F4 | 2 | 1 | 0 | 3 | C | 0 | 3 | 3 | 2 | 2 |
| M03b | F4 | 2 | 1 | 1 | 3 | C | 0 | 3 | -- | 2 | 2 |
| M04 | F9 | 2 | 3 | 0 | 1 | B | 0 | 1 | 1 | 2 | 2 |
| M05 | F9 | 2 | 3 | 0 | 3 | B | 2 | 1 | 1 | 2 | 2 |
| M06 | F9 | 2 | 1 | 0 | 1 | B | 1 | 0 | 0 | 4 | 6 |

Seven manuscript pairing cases represent six distinct underlying codes: M03a/M03b share a profile code, and M04 consolidates C1 with Candidate B. M01 and M02 are numerical representatives of general statements, not extra novel constructions.

## Script-only existing witnesses

| ID | field | n | λ | κ | k | Reg | rank Γ̃ | dim hκ | dim radΩ | d_block | d_Gray |
|---|---|---|---|---|---|---|---|---|---|---|---|
| M07 | F9 | 2 | 3 | 0 | 5 | B | 4 | 1 | 1 | 1 | 1 |
| M08 | F9 | 2 | 3 | 0 | 1 | B | 1 | 0 | 0 | 2 | 2 |
| M09 | F9 | 2 | 1 | 0 | 2 | B | 0 | 2 | 2 | 1 | 1 |
| M10 | F4 | 1 | 1 | 0 | 1 | A | 0 | 1 | 1 | 1 | 1 |
| M11 | F9 | 2 | 3 | 0 | 1 | B | 0 | 1 | 1 | 2 | 2 |
| M12 | F4 | 2 | 1 | 0 | 1 | C | 0 | 1 | 1 | 2 | 2 |
| M13 | F9 | 1 | 1 | 0 | 1 | A | 1 | 0 | 1 | 2 | 2 |
| M14 | F9 | 1 | 1 | 0 | 2 | A | 2 | 0 | 0 | 1 | 1 |
| M15 | F9 | 1 | 1 | 0 | 3 | A | 3 | 0 | 0 | 1 | 1 |

These nine rows support `prop:sharp(b)`, `prop:criteria(d)`, the pure-v instances, and regression/boundary checks. They are existing script/audit constructions, not new Phase 24 claims.

## Fixed audit samples (not promoted)

| ID | field | n | λ | κ | k | Reg | rank Γ̃ | dim hκ | dim radΩ | d_block | d_Gray |
|---|---|---|---|---|---|---|---|---|---|---|---|
| A01 | F9 | 2 | 4 | 0 | 2 | A | 2 | 0 | 0 | 1 | 1 |
| A02 | F9 | 2 | 4 | 0 | 2 | A | 2 | 0 | 0 | 1 | 1 |
| A03 | F9 | 2 | 4 | 0 | 2 | A | 0 | 2 | 2 | 1 | 1 |
| A04 | F9 | 2 | 4 | 0 | 2 | A | 2 | 0 | 0 | 2 | 2 |
| A05 | F9 | 2 | 4 | 0 | 2 | A | 2 | 0 | 0 | 2 | 2 |
| A06 | F9 | 2 | 4 | 0 | 2 | A | 2 | 0 | 0 | 1 | 1 |
| A07 | F9 | 2 | 4 | 0 | 4 | A | 2 | 2 | 2 | 1 | 1 |
| A08 | F9 | 2 | 4 | 0 | 2 | A | 2 | 0 | 2 | 1 | 2 |
| A09 | F9 | 2 | 4 | 0 | 2 | A | 2 | 0 | 0 | 2 | 3 |
| A10 | F9 | 2 | 4 | 0 | 2 | A | 0 | 2 | 2 | 1 | 1 |

The audit register has 10 rows but 8 distinct canonical codes. Duplicate groups: [['A01', 'A06'], ['A03', 'A10']]. These samples are not counted as new examples.

## New inventory (nine distinct canonical codes)

| ID | field | n | λ | κ | k | Reg | rank Γ̃ | dim hκ | dim radΩ | d_block | d_Gray |
|---|---|---|---|---|---|---|---|---|---|---|---|
| N01 | F2 | 2 | 1 | 0 | 2 | C | 2 | 0 | 2 | 3 | 4 |
| N02 | F2 | 2 | 1 | 0 | 2 | C | 0 | 2 | 2 | 2 | 2 |
| N03 | F2 | 3 | 1 | 0 | 2 | B | 2 | 0 | 2 | 4 | 6 |
| N04 | F2 | 3 | 1 | 0 | 3 | B | 3 | 0 | 3 | 4 | 4 |
| N05 | F3 | 2 | 1 | 0 | 2 | B | 1 | 1 | 2 | 2 | 2 |
| N06 | F3 | 2 | 2 | 0 | 2 | A | 2 | 0 | 2 | 3 | 4 |
| N07 | F3 | 3 | 1 | 0 | 2 | C | 1 | 1 | 1 | 4 | 6 |
| N08 | F3 | 3 | 2 | 0 | 3 | C | 3 | 0 | 0 | 3 | 5 |
| N09 | F3 | 3 | 1 | 0 | 3 | C | 3 | 0 | 0 | 4 | 5 |

## Quantum parameters (κ=0 only)

| ID | N | k | c=rank ΓE | dim hE | K | d_Q | parameters |
|---|---|---|---|---|---|---|---|
| M01 | 3 | 1 | 1 | 0 | 2 | 1 | [[3,2,1;1]]_9 |
| M02 | 3 | 1 | 1 | 0 | 2 | 1 | [[3,2,1;1]]_9 |
| M03a | 6 | 3 | 0 | 3 | 0 | undefined | K=0; no distance |
| M04 | 6 | 1 | 1 | 0 | 5 | 1 | [[6,5,1;1]]_9 |
| M05 | 6 | 3 | 3 | 0 | 3 | 1 | [[6,3,1;3]]_9 |
| M06 | 6 | 1 | 0 | 1 | 4 | 2 | [[6,4,2;0]]_9 |
| M07 | 6 | 5 | 5 | 0 | 1 | 2 | [[6,1,2;5]]_9 |
| M08 | 6 | 1 | 1 | 0 | 5 | 1 | [[6,5,1;1]]_9 |
| M09 | 6 | 2 | 2 | 0 | 4 | 1 | [[6,4,1;2]]_9 |
| M10 | 3 | 1 | 1 | 0 | 2 | 1 | [[3,2,1;1]]_4 |
| M11 | 6 | 1 | 1 | 0 | 5 | 1 | [[6,5,1;1]]_9 |
| M12 | 6 | 1 | 0 | 1 | 4 | 1 | [[6,4,1;0]]_4 |
| M13 | 3 | 1 | 0 | 1 | 1 | 1 | [[3,1,1;0]]_9 |
| M14 | 3 | 2 | 1 | 1 | 0 | undefined | K=0; no distance |
| M15 | 3 | 3 | 3 | 0 | 0 | undefined | K=0; no distance |
| A01 | 6 | 2 | 2 | 0 | 4 | 1 | [[6,4,1;2]]_9 |
| A02 | 6 | 2 | 2 | 0 | 4 | 1 | [[6,4,1;2]]_9 |
| A03 | 6 | 2 | 2 | 0 | 4 | 1 | [[6,4,1;2]]_9 |
| A04 | 6 | 2 | 2 | 0 | 4 | 1 | [[6,4,1;2]]_9 |
| A05 | 6 | 2 | 2 | 0 | 4 | 1 | [[6,4,1;2]]_9 |
| A06 | 6 | 2 | 2 | 0 | 4 | 1 | [[6,4,1;2]]_9 |
| A07 | 6 | 4 | 4 | 0 | 2 | 1 | [[6,2,1;4]]_9 |
| A08 | 6 | 2 | 2 | 0 | 4 | 1 | [[6,4,1;2]]_9 |
| A09 | 6 | 2 | 0 | 2 | 2 | 2 | [[6,2,2;0]]_9 |
| A10 | 6 | 2 | 2 | 0 | 4 | 1 | [[6,4,1;2]]_9 |
| N01 | 6 | 2 | 0 | 2 | 2 | 2 | [[6,2,2;0]]_2 |
| N02 | 6 | 2 | 2 | 0 | 4 | 2 | [[6,4,2;2]]_2 |
| N03 | 9 | 2 | 2 | 0 | 7 | 2 | [[9,7,2;2]]_2 |
| N04 | 9 | 3 | 2 | 1 | 5 | 2 | [[9,5,2;2]]_2 |
| N05 | 6 | 2 | 1 | 1 | 3 | 2 | [[6,3,2;1]]_3 |
| N06 | 6 | 2 | 2 | 0 | 4 | 2 | [[6,4,2;2]]_3 |
| N07 | 9 | 2 | 0 | 2 | 5 | 2 | [[9,5,2;0]]_3 |
| N08 | 9 | 3 | 1 | 2 | 4 | 2 | [[9,4,2;1]]_3 |
| N09 | 9 | 3 | 3 | 0 | 6 | 3 | [[9,6,3;3]]_3 |

## General families and historical exclusions

The following are general theorem families, not additional finite rows: the six Regime-A R-closed profile forms `0`, `S e1`, `S e3`, `S e1 + S e3`, `S e2 + S e3`, and `S^3`; the trivial `0` and `V` families; the general pure-v family; and the general one-generator closed form in `prop:criteria(d)`. Their explicit numerical instances, where present, are listed above.

Historical Phase 1 EX-01--EX-06 use nonzero κ and are not eligible for the manuscript's κ=0 quantum conversion. Historical EX-07--EX-15 use old Ω-based quantum conventions and/or Phase 1 engines with `m>=2` assertions; they are not silently reaccepted as Phase 24 quantum results. Phase 51's F27, κ=1 computations likewise do not imply κ=0 conversion. EX-A1 is a non-λ-QT counterexample, EX-A5 is not λ-QT, EX-A6 concerns a different framework, and EX-A7 consists of census/stress tests rather than curated worked examples. These records are retained for rejection/scope reporting, not relabeled as new examples.

The structured Phase 1 EX/BASE register contains F4, F8, F9, F16, F25, and F27, while the nine new rows use F2 and F3. The independent inventory audit therefore finds no structured old duplicate. Phase 0 EX-A7 also documents F3 census/stress tests, but it is not a complete explicit basis register; it is retained as a limitation rather than used to claim field-level or literature-wide novelty. The source_paper F2/F3 benchmarks use a different framework and are excluded.

## Old-versus-new inventory audit

The independent script compared 9 new codes with 43 structured old records (17 Phase 1 EX/BASE records and 26 current existing/audit rows), for 387 pairwise checks. A signature is `(field,n,lambda,canonical RREF basis)`; κ is not part of profile-code identity. No new code matched a structured old record, and the nine new signatures are mutually distinct.

| new ID | field | n | λ | structured old match | status |
|---|---|---|---|---|---|
| N01 | F2 | 2 | 1 | none | distinct |
| N02 | F2 | 2 | 1 | none | distinct |
| N03 | F2 | 3 | 1 | none | distinct |
| N04 | F2 | 3 | 1 | none | distinct |
| N05 | F3 | 2 | 1 | none | distinct |
| N06 | F3 | 2 | 2 | none | distinct |
| N07 | F3 | 3 | 1 | none | distinct |
| N08 | F3 | 3 | 2 | none | distinct |
| N09 | F3 | 3 | 1 | none | distinct |

Machine-readable evidence: `phase24_old_inventory.csv`, `phase24_old_new_comparison.csv`, and `phase24_inventory_audit.json`. Unstructured Phase 0 censuses, non-λ-QT counterexamples, and different-framework source_paper examples are listed in the JSON audit; they are not silently promoted or used as a novelty proof.

## Historical value reconciliation

* Candidate A (M06): the canonical manuscript and `verify_all.py` B checks give `Gamma_E=(0)`, `c=0`, `K=4`, `d_Q=2`, hence `[[6,4,2]]_9`. The older register's `[[6,5,2;1]]_9`/`c=1` values are superseded and are not used.
* Candidate B/C1 (M04): the canonical manuscript and `verify_all.py` C checks give `Gamma_E=(7)`, `c=1`, `K=5`, `d_Q=1`, hence `[[6,5,1;1]]_9`. The older register's `[[6,4,1]]_9`/`c=0` values are superseded and are not used.
* The pure-v sister M11 is recomputed directly with the Euclidean Gram matrix: `c=1`, `K=5`, `d_Q=1`; the historical `[[6,4,1]]_9` entry is not carried forward. C2 uses the corrected S-closed dimension `k=3`, not the historical non-invariant-span value `k=2`.
* Regime labels are recomputed from the polynomial. In particular, Candidate A has `x^2-1` with distinct roots in characteristic three and is Regime B, notwithstanding older register labels.
* M13 is an old-rule regression only. Its displayed Euclidean tuple is a separate computation and does not validate the rejected old Omega-dual distance argument.

## Raw generators and canonical profile bases

Raw generators use `(u | d^0 | d^1)` in the power basis of S. Integer field elements use base-`p` encoding; for F9, `a+bt` is encoded as `a+3b`. Full matrices and witnesses are in `phase24_gram_data.csv`.

### M01

Raw: `[[[1],[0],[1]]]`

Canonical: `[[1,0,1]]`

### M02

Raw: `[[[0],[1],[1]]]`

Canonical: `[[0,1,1]]`

### M03a

Raw: `[[[1,1],[0,0],[0,0]],[[0,0],[1,1],[0,0]],[[0,0],[0,0],[1,1]]]`

Canonical: `[[1,1,0,0,0,0],[0,0,1,1,0,0],[0,0,0,0,1,1]]`

### M03b

Raw: `[[[1,1],[0,0],[0,0]],[[0,0],[1,1],[0,0]],[[0,0],[0,0],[1,1]]]`

Canonical: `[[1,1,0,0,0,0],[0,0,1,1,0,0],[0,0,0,0,1,1]]`

### M04

Raw: `[[[0,0],[0,0],[2,4]]]`

Canonical: `[[0,0,0,0,1,8]]`

### M05

Raw: `[[[1,0],[0,0],[2,4]],[[0,0],[0,0],[2,8]]]`

Canonical: `[[1,0,0,0,0,8],[0,1,0,0,0,1],[0,0,0,0,1,4]]`

### M06

Raw: `[[[1,1],[1,1],[1,1]]]`

Canonical: `[[1,1,1,1,1,1]]`

### M07

Raw: `[[[1,0],[0,0],[0,0]],[[0,1],[0,0],[0,0]],[[0,0],[1,4],[0,0]],[[0,0],[0,0],[1,0]],[[0,0],[0,0],[0,1]]]`

Canonical: `[[1,0,0,0,0,0],[0,1,0,0,0,0],[0,0,1,4,0,0],[0,0,0,0,1,0],[0,0,0,0,0,1]]`

### M08

Raw: `[[[2,4],[0,0],[0,0]]]`

Canonical: `[[1,8,0,0,0,0]]`

### M09

Raw: `[[[0,0],[0,0],[1,0]],[[0,0],[0,0],[0,1]]]`

Canonical: `[[0,0,0,0,1,0],[0,0,0,0,0,1]]`

### M10

Raw: `[[[0],[0],[1]]]`

Canonical: `[[0,0,1]]`

### M11

Raw: `[[[0,0],[0,0],[2,8]]]`

Canonical: `[[0,0,0,0,1,4]]`

### M12

Raw: `[[[0,0],[1,1],[0,0]]]`

Canonical: `[[0,0,1,1,0,0]]`

### M13

Raw: `[[[3],[1],[0]]]`

Canonical: `[[1,6,0]]`

### M14

Raw: `[[[1],[0],[0]],[[0],[1],[3]]]`

Canonical: `[[1,0,0],[0,1,3]]`

### M15

Raw: `[[[1],[0],[0]],[[0],[1],[0]],[[0],[0],[1]]]`

Canonical: `[[1,0,0],[0,1,0],[0,0,1]]`

### A01

Raw: `[[[1,0],[0,0],[0,0]]]`

Canonical: `[[1,0,0,0,0,0],[0,1,0,0,0,0]]`

### A02

Raw: `[[[0,0],[1,0],[0,0]]]`

Canonical: `[[0,0,1,0,0,0],[0,0,0,1,0,0]]`

### A03

Raw: `[[[0,0],[0,0],[1,0]]]`

Canonical: `[[0,0,0,0,1,0],[0,0,0,0,0,1]]`

### A04

Raw: `[[[1,0],[0,0],[0,1]]]`

Canonical: `[[1,0,0,0,0,1],[0,1,0,0,4,0]]`

### A05

Raw: `[[[0,1],[0,0],[0,1]]]`

Canonical: `[[1,0,0,0,1,0],[0,1,0,0,0,1]]`

### A06

Raw: `[[[1,0],[0,0],[0,0]],[[0,1],[0,0],[0,0]]]`

Canonical: `[[1,0,0,0,0,0],[0,1,0,0,0,0]]`

### A07

Raw: `[[[1,0],[0,0],[0,0]],[[0,0],[0,0],[1,0]]]`

Canonical: `[[1,0,0,0,0,0],[0,1,0,0,0,0],[0,0,0,0,1,0],[0,0,0,0,0,1]]`

### A08

Raw: `[[[0,0],[1,0],[1,0]]]`

Canonical: `[[0,0,1,0,1,0],[0,0,0,1,0,1]]`

### A09

Raw: `[[[1,0],[1,0],[1,0]]]`

Canonical: `[[1,0,1,0,1,0],[0,1,0,1,0,1]]`

### A10

Raw: `[[[0,0],[0,0],[1,0]],[[0,0],[0,0],[0,1]]]`

Canonical: `[[0,0,0,0,1,0],[0,0,0,0,0,1]]`

### N01

Raw: `[[[1,0],[0,1],[1,1]]]`

Canonical: `[[1,0,0,1,1,1],[0,1,1,0,1,1]]`

### N02

Raw: `[[[1,1],[1,1],[1,0]]]`

Canonical: `[[1,1,1,1,0,1],[0,0,0,0,1,1]]`

### N03

Raw: `[[[1,0,1],[1,1,0],[1,1,0]]]`

Canonical: `[[1,0,1,1,1,0,1,1,0],[0,1,1,1,0,1,1,0,1]]`

### N04

Raw: `[[[1,0,0],[0,0,1],[1,1,0]]]`

Canonical: `[[1,0,0,0,0,1,1,1,0],[0,1,0,1,0,0,0,1,1],[0,0,1,0,1,0,1,0,1]]`

### N05

Raw: `[[[1,1],[1,1],[1,0]]]`

Canonical: `[[1,1,1,1,0,1],[0,0,0,0,1,2]]`

### N06

Raw: `[[[0,1],[0,1],[1,2]]]`

Canonical: `[[1,0,1,0,2,2],[0,1,0,1,1,2]]`

### N07

Raw: `[[[2,1,0],[1,2,0],[1,2,0]]]`

Canonical: `[[1,0,2,2,0,1,2,0,1],[0,1,2,0,2,1,0,2,1]]`

### N08

Raw: `[[[0,0,1],[1,2,0],[1,2,0]]]`

Canonical: `[[1,0,0,0,2,1,0,2,1],[0,1,0,2,0,2,2,0,2],[0,0,1,1,2,0,1,2,0]]`

### N09

Raw: `[[[0,0,1],[1,0,1],[1,2,0]]]`

Canonical: `[[1,0,0,1,1,0,0,1,2],[0,1,0,0,1,1,2,0,1],[0,0,1,1,0,1,1,2,0]]`

## Exact verification and certificates

The primary script performs full Euclidean-dual enumeration. The independent script uses explicit S-polynomial multiples and increasing-weight search. Both passed all cases.

```text
Phase 24 independent verification
M01: PASS; canonical basis, S-multiples, forms, ranks, hulls, distances, and parameters agree; quantum certificate [none needed]
M02: PASS; canonical basis, S-multiples, forms, ranks, hulls, distances, and parameters agree; quantum certificate [none needed]
M03a: PASS; canonical basis, S-multiples, forms, ranks, hulls, distances, and parameters agree; quantum certificate [none needed]
M03b: PASS; canonical basis, S-multiples, forms, ranks, hulls, distances, and parameters agree; quantum certificate [not applicable (kappa != 0)]
M04: PASS; canonical basis, S-multiples, forms, ranks, hulls, distances, and parameters agree; quantum certificate [none needed]
M05: PASS; canonical basis, S-multiples, forms, ranks, hulls, distances, and parameters agree; quantum certificate [none needed]
M06: PASS; canonical basis, S-multiples, forms, ranks, hulls, distances, and parameters agree; quantum certificate [w=1:48 tested/0 logical]
M07: PASS; canonical basis, S-multiples, forms, ranks, hulls, distances, and parameters agree; quantum certificate [w=1:48 tested/0 logical]
M08: PASS; canonical basis, S-multiples, forms, ranks, hulls, distances, and parameters agree; quantum certificate [none needed]
M09: PASS; canonical basis, S-multiples, forms, ranks, hulls, distances, and parameters agree; quantum certificate [none needed]
M10: PASS; canonical basis, S-multiples, forms, ranks, hulls, distances, and parameters agree; quantum certificate [none needed]
M11: PASS; canonical basis, S-multiples, forms, ranks, hulls, distances, and parameters agree; quantum certificate [none needed]
M12: PASS; canonical basis, S-multiples, forms, ranks, hulls, distances, and parameters agree; quantum certificate [none needed]
M13: PASS; canonical basis, S-multiples, forms, ranks, hulls, distances, and parameters agree; quantum certificate [none needed]
M14: PASS; canonical basis, S-multiples, forms, ranks, hulls, distances, and parameters agree; quantum certificate [none needed]
M15: PASS; canonical basis, S-multiples, forms, ranks, hulls, distances, and parameters agree; quantum certificate [none needed]
A01: PASS; canonical basis, S-multiples, forms, ranks, hulls, distances, and parameters agree; quantum certificate [none needed]
A02: PASS; canonical basis, S-multiples, forms, ranks, hulls, distances, and parameters agree; quantum certificate [none needed]
A03: PASS; canonical basis, S-multiples, forms, ranks, hulls, distances, and parameters agree; quantum certificate [none needed]
A04: PASS; canonical basis, S-multiples, forms, ranks, hulls, distances, and parameters agree; quantum certificate [none needed]
A05: PASS; canonical basis, S-multiples, forms, ranks, hulls, distances, and parameters agree; quantum certificate [none needed]
A06: PASS; canonical basis, S-multiples, forms, ranks, hulls, distances, and parameters agree; quantum certificate [none needed]
A07: PASS; canonical basis, S-multiples, forms, ranks, hulls, distances, and parameters agree; quantum certificate [none needed]
A08: PASS; canonical basis, S-multiples, forms, ranks, hulls, distances, and parameters agree; quantum certificate [none needed]
A09: PASS; canonical basis, S-multiples, forms, ranks, hulls, distances, and parameters agree; quantum certificate [w=1:48 tested/0 logical]
A10: PASS; canonical basis, S-multiples, forms, ranks, hulls, distances, and parameters agree; quantum certificate [none needed]
N01: PASS; canonical basis, S-multiples, forms, ranks, hulls, distances, and parameters agree; quantum certificate [w=1:6 tested/0 logical]
N02: PASS; canonical basis, S-multiples, forms, ranks, hulls, distances, and parameters agree; quantum certificate [w=1:6 tested/0 logical]
N03: PASS; canonical basis, S-multiples, forms, ranks, hulls, distances, and parameters agree; quantum certificate [w=1:9 tested/0 logical]
N04: PASS; canonical basis, S-multiples, forms, ranks, hulls, distances, and parameters agree; quantum certificate [w=1:9 tested/0 logical]
N05: PASS; canonical basis, S-multiples, forms, ranks, hulls, distances, and parameters agree; quantum certificate [w=1:12 tested/0 logical]
N06: PASS; canonical basis, S-multiples, forms, ranks, hulls, distances, and parameters agree; quantum certificate [w=1:12 tested/0 logical]
N07: PASS; canonical basis, S-multiples, forms, ranks, hulls, distances, and parameters agree; quantum certificate [w=1:18 tested/0 logical]
N08: PASS; canonical basis, S-multiples, forms, ranks, hulls, distances, and parameters agree; quantum certificate [w=1:18 tested/0 logical]
N09: PASS; canonical basis, S-multiples, forms, ranks, hulls, distances, and parameters agree; quantum certificate [w=1:18 tested/0 logical; w=2:144 tested/0 logical]
Independent verification PASS: 16 existing pairing cases (10 additional audit samples) and 9 new examples
The independent route used explicit S-polynomial multiples and increasing-weight Euclidean-dual certificates, not the primary full-dual enumerator.
```

## Old-versus-new, rejections, and limitations

* The nine new rows have nine distinct `(field,n,lambda,canonical basis)` signatures and no duplicate among the 43 structured old records audited independently. The full inventory has 16 existing pairing cases (7 manuscript and 9 script-only), representing 15 distinct existing canonical codes; M03a/M03b is the intentional pairing-parameter duplicate. This is not a claim that every historical random/census code or every published paper has been exhausted.
* Earlier curated Phase 1/Phase 0 catalogs were not copied or relabeled. Prime-field constructions are new explicit worked examples under the current manuscript's `m>=1` scope; exhaustive historical audit censuses are not treated as curated examples.
* Duplicate fixed samples A01/A06 and A03/A10 were identified by canonical RREF bases with λ included in the signature. They remain visible in the audit CSV but are not counted as distinct codes.
* Candidates with no exact distance were not promoted to the core table. In particular, a dual dimension above the enumerator's limit is never reported as an exact distance. All rows retained here have exact finite distances; no heuristic bound is labeled exact.
* Historical quantum values based on an Ω-dual/Ω-Gram convention were rejected. All Phase 24 quantum values use ΓE and the Euclidean dual.
* K=0 gives no defined d_Q (M03a, M14, and M15; the full-space case is also K=0). κ=1 gives no quantum conversion (M03b). No distance bound is presented as an exact distance.
* Earlier exploratory screens with incorrect rank slicing, mixed-weight definitions, or λ-omitting deduplication were rejected rather than used as accepted candidates. Corrected weights are wt_H(u)+#{i:(d0_i,d1_i)≠(0,0)} for the block alphabet and ordinary profile Hamming weight for Gray distance.
* The six symbolic Regime-A R-closed forms, the trivial 0/V families, and the pure-v family are general families, not additional numerical examples. They are not silently counted in the old/new totals.
* These are finite exact computations on explicit objects, not proofs of universal statements and not optimality or record claims. Newness means distinct from the canonical manuscript and the explicit repository inventory audited here, not a claim of exhaustive literature novelty.

## Reproduction

```bash
python3 -B examples/phase24/phase24_verify.py
python3 -B examples/phase24/phase24_independent_verify.py
python3 -B examples/phase24/phase24_inventory_audit.py
python3 -B examples/phase24/phase24_make_report.py
python3 -B verify_all.py
```

Catalog SHA-256: `3f126e5e53a7dcd3a4b8af2d1f63fa08a4d6f0d1378843b76f2448d824f9702d`

## Manuscript/build status

The consolidated section is generated in `phase24_section.tex`; insertion into the marked manuscript block is reproducible with `phase24_make_report.py --insert-manuscript`. The hosted Phase 24 build used a temporary flat source ZIP made from the canonical files, leaving the preserved Phase 18/23 ZIP and reference PDFs unchanged.

- Hosted run: [`52059201311`](https://github.com/arunyadav0307-stack/Skew-Twist/actions/runs/52059201311), job `160968035511`, CI head `83e32b8cbfbde164109f4532dc9250b525e876d2`; conclusion **success**.
- Canonical manuscript SHA-256: `746a977ce8c9b00fc6c53114c03683990dee7477750ed89bd283db6da20db3ea`. Latest source-affecting build; later documentation-only commits do not change the manuscript or this source hash.
- Generated PDF SHA-256: `d37b2baf918a6679132f7f461b7050f4294fb94c552bc3eab0f149f774047807`; **34 pages**, **34 rendered pages**.
- Automated audit: **0 flagged pages** and **0 global flags**. Extracted text contains M01--M15 and N01--N09 and no unresolved `??` markers.
- TeX layout annotations: no Phase 24-specific overfull-box warning remains. Three pre-existing overfull-box warnings remain at manuscript lines 344, 553, and 779--786; human visual review must still assess them.
- Visual inspection: **NOT PERFORMED / PENDING_HUMAN**. Automated metrics are not a visual pass; table spacing, math alignment, glyph rendering, page breaks, and references still require human review.
- The generated PDF and rendered page images are CI artifacts, not committed repository files. Artifact blob downloads were blocked in this sandbox; the values above were read from the successful run's GitHub check-run annotations and are recorded in `phase24_build_audit.json`.

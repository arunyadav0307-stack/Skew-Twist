# Phase E — EAQECC arithmetic and known-code comparison

**Scope:** report-only comparison of the printed Phase A parameter rows. The numerical input is `examples/phaseA/phaseA_recomputed.csv`, produced by the independent Phase A verifier. The CSV has 35 rows: 25 distinct printed cases (16 main rows plus M07–M15 supplementary rows) and 10 audit-only rows A01–A10. The six manuscript tables contain 75 row instances. Only the 21 printed rows with numeric `K>0` are compared below; the four exclusions are listed separately.

Here `N` is length, `K` is the quantum logical dimension, `d_Q` is the computed quantum distance, and `c` is the number of entangled pairs. The quantum conversion is used only for `κ=0`. M03b has `κ=1` and has no quantum tuple.

## 1. Arithmetic and regime checks

The reported gap is

```text
gap = K + 2(d_Q − 1) − (N + c).
```

Thus `gap ≤ 0` means that the arithmetic BDH-form inequality is satisfied; `gap=0` is equality, not an optimality proof. The low-distance regime is `d_Q ≤ (N+2)/2`. All 21 rows below are in that regime. Lai–Ashikhmin Theorem 6 states the EA bound in this regime with a separate nondegenerate case, and Grassl–Huber–Winter documents different high-distance forms. This check does not extrapolate the low-distance form to high distance, and the binary statement of LA is not treated as a universal proof for every q-ary row.

The encoder inequality `K+c ≤ N` also holds arithmetically for all 21 rows. These are checks on the CSV values, not new independent distance proofs.

| ID | q | N | K | d_Q | c | K+2(d_Q−1) | N+c | gap | regime threshold |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| M01 | 9 | 3 | 2 | 1 | 1 | 2 | 4 | -2 | 1 ≤ 2.5 (IN) |
| M02 | 9 | 3 | 2 | 1 | 1 | 2 | 4 | -2 | 1 ≤ 2.5 (IN) |
| M04 | 9 | 6 | 5 | 1 | 1 | 5 | 7 | -2 | 1 ≤ 4 (IN) |
| M05 | 9 | 6 | 3 | 1 | 3 | 3 | 9 | -6 | 1 ≤ 4 (IN) |
| M06 | 9 | 6 | 4 | 2 | 0 | 6 | 6 | +0 | 2 ≤ 4 (IN) |
| M07 | 9 | 6 | 1 | 2 | 5 | 3 | 11 | -8 | 2 ≤ 4 (IN) |
| M08 | 9 | 6 | 5 | 1 | 1 | 5 | 7 | -2 | 1 ≤ 4 (IN) |
| M09 | 9 | 6 | 4 | 1 | 2 | 4 | 8 | -4 | 1 ≤ 4 (IN) |
| M10 | 4 | 3 | 2 | 1 | 1 | 2 | 4 | -2 | 1 ≤ 2.5 (IN) |
| M11 | 9 | 6 | 5 | 1 | 1 | 5 | 7 | -2 | 1 ≤ 4 (IN) |
| M12 | 4 | 6 | 4 | 1 | 0 | 4 | 6 | -2 | 1 ≤ 4 (IN) |
| M13 | 9 | 3 | 1 | 1 | 0 | 1 | 3 | -2 | 1 ≤ 2.5 (IN) |
| N01 | 2 | 6 | 2 | 2 | 0 | 4 | 6 | -2 | 2 ≤ 4 (IN) |
| N02 | 2 | 6 | 4 | 2 | 2 | 6 | 8 | -2 | 2 ≤ 4 (IN) |
| N03 | 2 | 9 | 7 | 2 | 2 | 9 | 11 | -2 | 2 ≤ 5.5 (IN) |
| N04 | 2 | 9 | 5 | 2 | 2 | 7 | 11 | -4 | 2 ≤ 5.5 (IN) |
| N05 | 3 | 6 | 3 | 2 | 1 | 5 | 7 | -2 | 2 ≤ 4 (IN) |
| N06 | 3 | 6 | 4 | 2 | 2 | 6 | 8 | -2 | 2 ≤ 4 (IN) |
| N07 | 3 | 9 | 5 | 2 | 0 | 7 | 9 | -2 | 2 ≤ 5.5 (IN) |
| N08 | 3 | 9 | 4 | 2 | 1 | 6 | 10 | -4 | 2 ≤ 5.5 (IN) |
| N09 | 3 | 9 | 6 | 3 | 3 | 10 | 12 | -2 | 3 ≤ 5.5 (IN) |

The gap distribution is exactly:

- `0`: M06;
- `-2`: M01, M02, M04, M08, M10, M11, M12, M13, N01, N02, N03, N05, N06, N07, N09;
- `-4`: M09, N04, N08;
- `-6`: M05;
- `-8`: M07.

No out-of-regime positive-`K` printed row was found.

## 2. External table and comparison rules

The inspected external source is the [EAQECC Codetables root](https://eaqecc.codetables.de/). Its root links only the **qubit** and **qutrit** tables. The relevant pages were read at:

- [qubit table](https://eaqecc.codetables.de/qubit.php);
- [qutrit table](https://eaqecc.codetables.de/qutrit.php).

Two comparison levels are reported so that an exact match is not confused with a broader dominance result:

1. **Fixed-`(N,K)` rule:** the known code has the same `q,N,K`, with `d' ≥ d_Q` and `c' ≤ c`. `EXACT MATCH` means all four parameters agree. `DOMINATED BY KNOWN CODE` means at least one inequality is strict.
2. **Pareto rule:** the known code may also have `K' ≥ K`; it is no worse in length, dimension, distance, and entanglement, with at least one strict improvement.

Only displayed exact single-distance entries are used for these labels. An entry such as `d=3-4` is an interval and is not treated as an exact distance. `NOT ACCESSED` means that no corresponding table or exact comparator was established in the inspected source; it does **not** mean that no known code exists.

## 3. Per-row known-code comparison

| ID | Printed parameters | Fixed-`(N,K)` result | Pareto result | Exact displayed evidence / access note |
|---|---|---|---|---|
| M01 | `[[3,2,1;1]]_9` | NOT ACCESSED | NOT ACCESSED | q=9; root lists only qubit/qutrit tables |
| M02 | `[[3,2,1;1]]_9` | NOT ACCESSED | NOT ACCESSED | q=9; root lists only qubit/qutrit tables |
| M04 | `[[6,5,1;1]]_9` | NOT ACCESSED | NOT ACCESSED | q=9; root lists only qubit/qutrit tables |
| M05 | `[[6,3,1;3]]_9` | NOT ACCESSED | NOT ACCESSED | q=9; root lists only qubit/qutrit tables |
| M06 | `[[6,4,2;0]]_9` | NOT ACCESSED | NOT ACCESSED | q=9; root lists only qubit/qutrit tables |
| M07 | `[[6,1,2;5]]_9` | NOT ACCESSED | NOT ACCESSED | q=9; root lists only qubit/qutrit tables |
| M08 | `[[6,5,1;1]]_9` | NOT ACCESSED | NOT ACCESSED | q=9; root lists only qubit/qutrit tables |
| M09 | `[[6,4,1;2]]_9` | NOT ACCESSED | NOT ACCESSED | q=9; root lists only qubit/qutrit tables |
| M10 | `[[3,2,1;1]]_4` | NOT ACCESSED | NOT ACCESSED | q=4; root lists only qubit/qutrit tables |
| M11 | `[[6,5,1;1]]_9` | NOT ACCESSED | NOT ACCESSED | q=9; root lists only qubit/qutrit tables |
| M12 | `[[6,4,1;0]]_4` | NOT ACCESSED | NOT ACCESSED | q=4; root lists only qubit/qutrit tables |
| M13 | `[[3,1,1;0]]_9` | NOT ACCESSED | NOT ACCESSED | q=9; root lists only qubit/qutrit tables |
| N01 | `[[6,2,2;0]]_2` | EXACT MATCH | DOMINATED BY KNOWN CODE | Exact match `[[6,2,2;0]]_2`; Pareto dominator `[[6,3,2;0]]_2` has `K=3>2`, same `d=2`, `c=0` |
| N02 | `[[6,4,2;2]]_2` | DOMINATED BY KNOWN CODE | DOMINATED BY KNOWN CODE | `[[6,4,2;0]]_2`: same `N,K,d`; `c=0<2` |
| N03 | `[[9,7,2;2]]_2` | DOMINATED BY KNOWN CODE | DOMINATED BY KNOWN CODE | `[[9,7,2;1]]_2`: same `N,K,d`; `c=1<2` |
| N04 | `[[9,5,2;2]]_2` | DOMINATED BY KNOWN CODE | DOMINATED BY KNOWN CODE | `[[9,5,2;0]]_2`: same `N,K,d`; `c=0<2` |
| N05 | `[[6,3,2;1]]_3` | DOMINATED BY KNOWN CODE | DOMINATED BY KNOWN CODE | `[[6,3,3;1]]_3`: same `N,K,c`; `d=3>2` |
| N06 | `[[6,4,2;2]]_3` | DOMINATED BY KNOWN CODE | DOMINATED BY KNOWN CODE | `[[6,4,3;2]]_3`: same `N,K,c`; `d=3>2` |
| N07 | `[[9,5,2;0]]_3` | DOMINATED BY KNOWN CODE | DOMINATED BY KNOWN CODE | `[[9,5,3;0]]_3`: same `N,K,c`; `d=3>2` |
| N08 | `[[9,4,2;1]]_3` | DOMINATED BY KNOWN CODE | DOMINATED BY KNOWN CODE | `[[9,4,4;1]]_3`: same `N,K,c`; `d=4>2` |
| N09 | `[[9,6,3;3]]_3` | DOMINATED BY KNOWN CODE | DOMINATED BY KNOWN CODE | `[[9,6,4;3]]_3`: same `N,K,c`; `d=4>3` |

For N02–N04, the lower-entanglement exact entries already suffice; any same-`c` interval entries were not needed. For N05–N09, the cited comparators are exact single-distance entries at the same `c`. Under the broader Pareto rule, all nine N01–N09 rows have a displayed dominator; under the fixed-`(N,K)` rule, N01 is an exact match and N02–N09 are dominated. No row is labeled `NEW` by this audit.

Repeated printed tuples do not imply repeated classical codes: for example, M04, M08, and M11 have the same parameter tuple but different classical constructions. The comparison is parameter-level only.

## 4. Exclusions

| ID | Reason for exclusion from the 21-row comparison |
|---|---|
| M03a | `κ=0`, but `K=0`; no positive-dimensional EAQECC tuple and no `d_Q` is assigned |
| M03b | `κ=1`; the manuscript's quantum conversion is restricted to `κ=0`, so the quantum fields are `--` |
| M14 | `κ=0`, but `K=0`; no positive-dimensional EAQECC tuple and no `d_Q` is assigned |
| M15 | `κ=0`, but `K=0`; no positive-dimensional EAQECC tuple and no `d_Q` is assigned |

A01–A10 are audit-only CSV rows and are not part of the 25 printed cases or this comparison.

## 5. Limits and disposition

- The arithmetic checks cover all 21 printed positive-`K` rows; they do not independently re-prove the distances.
- Exact Codetables comparisons are available only for N01–N09 in the inspected qubit/qutrit tables. The 12 `q=4`/`q=9` rows remain `NOT ACCESSED`, not “novel.”
- No interval entry was used as an exact distance, and no exhaustive literature or record-table census was completed.
- These results do not claim novelty, priority, a record, optimality, author approval, visual review, or submission readiness. If the manuscript makes a competitive-parameter claim, the author should review the displayed dominators and the unresolved `q=4`/`q=9` comparisons before making any such claim.

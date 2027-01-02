# Phase E — bounded novelty and overlap report

**Status:** report-only literature comparison. This report does not prove novelty, priority, first occurrence, a record, or optimality; it does not approve the manuscript for submission. Earlier Phase 8's scoped classification is not upgraded.

## 1. Exact scope used for the comparison

The relevant manuscript statements are Theorem 3.9 (`thm:regimeA`), Corollary 3.10 (`cor:regimeA`), and Proposition 3.12 (`prop:criteria`), together with the scoped slot-symmetry result. Regime A assumes that `x^n−λ` is irreducible over `F`, so `S=F[x]/(x^n−λ)` is a field. The code is an `F`-linear, `T_λ`-invariant subspace, equivalently an `S`-submodule of `S^3`; it need not be an `R`-submodule, free, separable, or `R`-closed.

The pairing is the `R`-valued product-ring pairing with profile forms `φ1`, `φ2`, and the coupling form `φ3`. The quantum layer is restricted to `κ=0`; the entanglement-assisted conversion and its parameter bookkeeping are standard, not a new general quantum theory.

For this audit, an exact implication requires agreement in all of the following: alphabet/ring and nilpotent or idempotent structure; module and freeness hypotheses; code class; pairing, dual-slot convention, and the actual hull/LCD/quantum statement. A similar title, a field special case, or a finite example is not enough.

## 2. Closest-paper comparison

| Source | Inspected scope and evidence | Relationship to the manuscript | Disposition |
|---|---|---|---|
| **Jose–Sharma**, *On Galois LCD codes and LCPs of codes over mixed alphabets*, arXiv:2412.09937; Discrete Mathematics 348(8), 114465 (2025) | Chain-ring mixed alphabets, weakly-free `R Ř`-module/generator-matrix framework, `h`-Galois pairings, duals, and LCD/LCP criteria. HTML chunks through Theorem 3.1 and earlier focused comparisons were inspected; this is not a complete-paper audit. | The natural ring overlap does not identify the pairings or dual-slot conventions. The historical `examples/phase4/JOSE_SHARMA_COMPARISON.md` gives an explicit finite counterexample to naive dual transport, not a counterexample to Theorem 3.9. The code-class and freeness hypotheses also differ. | `NEAR-MISS / PARTIAL`; exact implication to the full Regime-A theorem is **OPEN**, not established. |
| **Bajalan et al.**, *Galois LCD codes over mixed alphabets*, arXiv:2202.02843; FFA 85, 102125 (2023) | Finite-chain-ring mixed alphabets, weakly-free generator matrices, Galois duals, and matrix/residue-field LCD criteria. Theorem 1 and the relevant definitions were read. | Different alphabet and module framework. The result is relevant to LCD criteria but does not classify arbitrary non-`R`-closed `F`-linear QT submodules or supply the Regime-A hull dichotomy. | `NEAR-MISS`; no exact implication to Theorem 3.9 or Proposition 3.12 is established. |
| **Zheng–Kong–Zhang**, *Hulls of non-separable constacyclic codes over F_qℜ and their applications in constructing new QECCs*, Entropy 28(9), 1028 (2026) | Idempotent-generator mixed ring `ℜ`, non-separable constacyclic codes, Euclidean hull generators/dimensions, and quantum Construction X. Abstract/sections were inspected; some formula rendering was incomplete. | Different ring, code class, pairing, and quantum construction. “Non-separable” alone does not make the settings interchangeable. | `NEAR-MISS / PARTIAL FORMULAS`; exact overlap remains **OPEN** where formulas were not fully readable. |
| **Zhang–Kong–Zheng**, *Quantum codes from Galois hulls of constacyclic codes over a finite non-chain ring*, Entropy 28(4), 407 (2026) | A specific finite non-chain ring, Gray map, constacyclic codes, Galois hulls, and a quantum Construction X. Abstract and quantum sections were inspected. | The specific ring, Gray-image construction, constacyclic class, and construction do not imply the present product dual-number, arbitrary-QT, coupled pairing result. | `NEAR-MISS / PARTIAL FORMULAS`; no exact implication is inferred from the title or abstract. |
| **Shukla et al.**, *Hulls of Z_pZ_p[v]-cyclic codes and construction of EAQECCs*, AMC 20, 209–238 (2026) | Mixed-alphabet cyclic codes with `v^2=v` (idempotent), hull dimensions/enumeration, and EAQECC applications. Metadata/abstract were inspected; a later full-text request was access-restricted. | The alphabet relation and code class differ from the manuscript's non-reduced `v^2=0`, arbitrary `λ`-QT setting. The closest EAQECC application still does not supply the Regime-A module classification. | `PARTIAL / OPEN`; no whole-text exclusion or exact implication is claimed. |
| **Gao–Wu–Fu**, *Hulls of double cyclic codes*, FFA 88, 102189 (2023) | Double-cyclic codes over the binary/double-cyclic setting, Euclidean hulls, separable and non-separable coprime cases, and an EAQECC application. Metadata/abstract and earlier focused material were inspected; full text was not freshly read. | Different alphabet, pairing, and code family. It is adjacent hull theory, not a direct proof or refutation of the present `R`-valued coupled result. | `PARTIAL`; exact overlap remains **OPEN** for uninspected theorem-level content. |
| **Taki Eldin–Solé**, *Generator polynomial matrices of the Galois hulls of multi-twisted codes*, arXiv:2305.15237; FFA 109, 102712 (2026) | Field MT/QT generator-polynomial-matrix framework, `κ`-Galois hulls, dimensions, self-orthogonality, and LCD theory. Theorems 25 and 28 were read. | This is the field corner. QT is a special case under its hypotheses; it does not supply the manuscript's `R`-valued three-form coupling, arbitrary non-free modules, or Regime-A `RC` classification. | `NEAR-MISS` for the whole manuscript; relevant to field transport only, not direct implication. |
| **Cao**, *MDS codes with Galois hulls of arbitrary dimensions and the related entanglement-assisted quantum error correction*, IEEE TIT 67(12), 7964–7984 (2021) | Field/MDS codes with prescribed Galois hull dimensions and related EAQECCs. Selected lemmas, theorems, and tables were read. IEEE/arXiv/CR identify Meng Cao. | Field and MDS-specific results do not imply the mixed-alphabet, arbitrary-QT Regime-A theorem. The journal/preprint titles also differ. | `NEAR-MISS`; no exact quantum or structural implication is established. Metadata correction is tracked in `REFERENCE_CHECK.md`. |

## 3. Additional comparisons that affect claim discipline

| Source | What it establishes | What it does not establish |
|---|---|---|
| **Taki Eldin**, *The two-sided Galois duals of multi-twisted codes*, arXiv:2210.07402 | Field-linear left/right/two-sided Galois duals; Definitions 31, Corollaries 32 and 35 give conditions for equality and direct-sum behavior. | It does not directly prove the manuscript's coupled `R`-valued pairing result or unrestricted Regime-B/C slot symmetry. |
| **Bhowmick et al.**, *Do non-free LCD codes over finite commutative Frobenius rings exist?* | Euclidean LCD theory over finite commutative Frobenius rings, including product/non-free special cases. This is a genuine special-case overlap for some `R`-closed Euclidean codes. | Non-freeness alone is not a valid novelty argument. The result does not cover arbitrary non-`R`-closed `F`-linear QT subspaces with the coupled general-`κ` pairing. |
| **Qian–Wang–Wang**, arXiv:2606.22069v1 | Separable constacyclic codes over an alphabet with `v^2=v`, Euclidean/Hermitian hulls and sums, Gray images, and quantum Construction X. | It does not cover the present non-reduced `v^2=0`, arbitrary `λ`-QT, right-slot `κ`-Galois setting by direct implication. |
| **Shukla et al. arXiv:2611.13481v2** | Euclidean hulls of double cyclic codes of arbitrary block lengths and worked examples. | It is adjacent double-cyclic theory, not a whole-paper proof of absence or of the present theorem. Its author-list/version discrepancy is separately flagged. |

The focused Jose–Sharma analysis in `examples/phase4/JOSE_SHARMA_COMPARISON.md` is important: a formal ring overlap can produce different pairings and different duals. The explicit finite example is a counterexample to naive transport of the duals, **not** a counterexample to the manuscript's Theorem 3.9 under its exact hypotheses.

## 4. Quantum and parameter-positioning boundary

The standard `κ=0` EAQECC conversion is not presented as new. The companion `EAQECC_COMPARISON.md` recomputes the arithmetic for the 21 printed positive-`K` rows and compares the nine prime-field rows with exact Codetables entries. It finds fixed-parameter matches/domination in that bounded table; the `q=4` and `q=9` rows are `NOT ACCESSED` because the inspected Codetables root provides only qubit and qutrit tables. None of these outcomes is a first-occurrence, record, or optimality proof.

No exact string match or search absence is treated as evidence that no prior code exists. Interval table entries are not silently converted into exact distances.

## 5. Conclusion

**Bounded disposition: unresolved/qualified, not a novelty determination.** No inspected source was shown to imply the full scoped Regime-A statement, but several sources were only partially accessible. The strongest defensible position remains a scoped module/projection formulation with qualified wording, at most a new formulation; broad LCD, left/right-duality, hull, and quantum novelty are not established.

In particular:

- the field corner and the Euclidean `R`-closed LCD special cases must remain explicitly disclaimed;
- non-freeness alone is not a novelty claim;
- the standard EAQECC conversion is not a new contribution;
- exact overlap remains `OPEN` for sources whose relevant theorem-level text was not fully accessible;
- no manuscript source or bibliography entry was changed by this report, and no author approval or submission readiness is asserted.

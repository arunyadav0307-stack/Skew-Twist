# Phase 8 — independent literature novelty and contribution audit

- **Date:** 2026-12-24 (UTC)
- **Branch:** `arena/fbca6d70-skew-twist`
- **Starting commit:** `729a6c02c234902c29572450696a0001d50d0711`
- **Manuscript audited:** `main_research_paper.tex` at that commit
- **Scope:** literature novelty and contribution positioning only. This is not a
  new general proof audit, a new theorem, or a prediction of journal acceptance.

## 1. Decision rubric and executive verdict

For the requested A/B/C decision, the labels are defined here so that the
verdict is reproducible:

- **A — broad novelty/priority established:** the inspected evidence supports
  the paper's broad duality, LCD, and quantum-novelty positioning.
- **B — scoped contribution remains defensible:** a narrow Regime-A/module
  formulation is worth retaining, but broad priority and general LCD/duality/
  quantum novelty are not established; qualified wording is required.
- **C — scoped contribution not defensible:** the remaining material does not
  provide a contribution worth preserving without a new mathematical result.

**Decision: B.** The strongest defensible contribution is the explicitly scoped
Regime-A projection/`RC`/hull classification for possibly non-free,
`F`-linear `lambda`-QT modules. It is a **new formulation at most**, not a
proven priority result. Proposition 3.14 is a useful but short scoped
specialization of projection and field-duality arguments, not genuinely new
general structural insight. Broad LCD, left/right-duality, and quantum-code
novelty remains **not established**.

This is not a claim that the manuscript is mathematically false. The scoped
statements have proofs and supporting finite checks. It is also not a claim
that no uninspected paper could contain an exact prior statement: the literature
search is bounded, and one important Frobenius-ring LCD source is paywalled.

## 2. Comparison rule and evidence labels

An exact implication requires agreement in all of the following:

1. the alphabet/ring and its nilpotent or idempotent structure;
2. the module and freeness hypotheses (`F`-linear versus `R`-linear, free,
   weakly free, separable, or constacyclic);
3. the code class (arbitrary `lambda`-QT versus a particular cyclic,
   constacyclic, defining-set, or Gray-image family);
4. the pairing, slot convention, and duality/hull statement.

The matrix uses these labels:

- **EXACT OVERLAP / SPECIAL CASE:** the inspected result covers a genuine
  special case of the manuscript statement, but not necessarily the whole
  manuscript quantification.
- **NEAR-MISS ONLY:** the inspected primary text does not imply the manuscript's
  exact statement. This does not mean the paper is unrelated and does not prove
  novelty.
- **PARTIAL / UNRESOLVED:** the available text is insufficient for an exact
  comparison; no content is inferred from a title or abstract beyond what is
  explicitly quoted.
- **STANDARD / SPECIALIZATION:** the result is routine linear algebra, a
  standard construction, or a scoped specialization of known duality theory.

## 3. Exact manuscript statements used in the comparison

The common setting is `F=F_q`, `q=p^m`, `m>=2`,
`D=F[v]/(v^2)`, `R=F x D`, and `M=F^n x D^n`, with profile coordinates
`Phi(a|d^0+v d^1)=(a,d^0,d^1)`. A `lambda`-QT code is an `F`-linear
`T_lambda`-invariant subspace, equivalently an `S`-submodule of
`S^3`, where `S=F[x]/(x^n-lambda)`, with no freeness assumption.
Regime A means that `x^n-lambda` is irreducible, so `S` is a field.

### 3.1 Theorem 3.9(c)

With projection bits `a,b,c0`, `r=dim_S Phi(C)`, and
`delta=a+b+(b OR c0)`, the theorem states

```text
dim_S Phi(RC) = delta,
dim_F C^{perp_kappa} = (3-delta)n,
RC = C exactly when r = delta.
```

The six possible `R`-closed profile forms are

```text
0,  S e1,  S e3,  S e1 + S e3,  S e2 + S e3,  S^3.
```

The hull `V` occurs exactly for `S e3` and `S e1 + S e3`; the other four
have zero hull. The proof evaluates the three profile operators coming from
multiplication by `(1|0)`, `(0|1)`, and `(0|v)`. It does not require
`sigma^2=id`, freeness, separability, or a relation between `nu` and `lambda`.

### 3.2 Proposition 3.14

The left-slot dual is defined by

```text
C^{perp_kappa,L} = { y : <y,c>_kappa = 0 for every c in C }.
```

Under Regime A, Proposition 3.14 proves

```text
C^{perp_kappa,L} = C^{perp_kappa}
  = { y : y1=0 if a, y2=0 if (b OR c0), y3=0 if b }.
```

Consequently the left and right hulls coincide. The proof uses only the
`S`-subspace projections and nondegeneracy of the standard form. It does not
require a condition on `sigma^2` or a relation between `nu` and `lambda`.
It does **not** assert a general double-dual theorem or slot symmetry outside
Regime A.

### 3.3 LCD and quantum scope

Proposition 3.12(a) gives an LCD criterion using the rank of the
coupling-inclusive Gram matrix for an arbitrary `F`-linear QT code. Corollary
3.10 draws Regime-A LCD, self-orthogonality, and self-duality consequences from
the hull dichotomy. These are criteria/consequences, not independent priority
results.

The quantum layer is restricted to `kappa=0`. For
`Omega=phi1+phi2+phi3`, the standard entanglement-assisted conversion uses
`c=rank Gamma_Omega` and `K=N-2k_E+c`. The manuscript expressly does not claim
that this conversion is new. The explicit `F_9` tuples `[[6,5,2;1]]_9` and
`[[6,4,1]]_9` are verified examples, not established record holders.

## 4. Required eight-column comparison matrix

The eight columns are: **number; source/evidence; ring and module scope; code
class; pairing/slot/statement; exact inspected content; relationship to the
manuscript; audit consequence.** “Full text” below refers to the inspected
primary text, not merely a search snippet.

| # | Source / evidence | Ring and module scope | Code class | Pairing, slot and statement | Exact inspected content | Relationship to the manuscript | Audit consequence |
|---:|---|---|---|---|---|---|---|
| 1 | Taki Eldin, *The two-sided Galois duals of multi-twisted codes*, [arXiv:2210.07402](https://arxiv.org/html/2210.07402), full HTML | Field `F_q`; field-linear MT/QT codes | Multi-twisted/quasi-twisted field codes | Standard `kappa`-Galois form; distinct left and right duals | Definitions 20/22 and Theorems 21/23/24; Theorem 24(6) gives left/right equality exactly when `sigma^{2kappa}(C)=C` | Field result only. It cannot be applied directly to the manuscript's `R`-valued coupled three-form pairing or arbitrary `F`-linear `C` | **NEAR-MISS ONLY for the whole manuscript; relevant field transport for Proposition 3.14 after its projection case split.** No unrestricted general `sigma^2` theorem is inferred |
| 2 | Szabo and Wood, *Properties of dual codes defined by nondegenerate forms*, [full PDF](https://jacodesmath.com/index.php/jacodesmath/article/download/60/52/101), DOI `10.13069/jacodesmath.284934` | Finite Frobenius rings; left-linear codes and left/right sesquilinear duals | General ring codes in the inspected duality framework | Left/right duals, character duals, cardinality, double duals, MacWilliams results | Full text inspected. Hermitian forms are reflexive, giving left/right equality in that special case; no general standard-form `sigma^2` equality criterion was found | Supplies general duality infrastructure, but not the manuscript's coupled product-ring projection theorem or a general left/right criterion | **NEAR-MISS ONLY / INFRASTRUCTURE.** Do not claim that Szabo–Wood proves general left/right equality |
| 3 | Taki Eldin and Sole, *Generator polynomial matrices of the Galois hulls of multi-twisted codes*, [arXiv:2305.15237](https://arxiv.org/html/2305.15237) | Field MT/QT generator-polynomial-matrix setting | Field multi-twisted and quasi-twisted codes | Galois hulls, dimensions, self-orthogonality, LCD theory | Inspected field GPM, dimension, self-orthogonal, and LCD results; QT is a special case with its compatibility hypotheses | Different alphabet and module hypotheses; does not supply the `RC`-dimension formula, coupling form, or Regime-A classification | **NEAR-MISS ONLY.** The manuscript already disclaims the field corner |
| 4 | Bajalan, Fotue Tabue, Kabore, and Martinez-Moro, *Galois LCD codes over mixed alphabets*, [arXiv:2202.02843](https://arxiv.org/html/2202.02843) | Finite-chain-ring mixed alphabets; weakly-free generator-matrix framework | Mixed-alphabet linear codes with the source hypotheses | Galois LCD and invariance criteria | Inspected weakly-free generator-matrix Galois-LCD criteria and residue-field results | Not arbitrary non-free modules over the manuscript's product dual-number ring | **NEAR-MISS ONLY.** General “Galois LCD over mixed alphabets” is not an exact prior statement |
| 5 | Jose and Sharma, *On Galois LCD codes and LCPs of codes over mixed alphabets*, [arXiv:2412.09937](https://arxiv.org/html/2412.09937) | Weakly-free `R R-check`-linear generator-matrix setting | Mixed-alphabet codes with the source module hypotheses | Galois LCD/LCP type and residue-field criteria | Inspected the weakly-free generator-matrix LCD/type and residue-field criteria | Different module and pairing assumptions from the manuscript's arbitrary `F`-linear QT modules | **NEAR-MISS ONLY.** No exact implication to Theorem 3.9 or Proposition 3.12 is established |
| 6 | Debnath, Islam, Martinez-Moro, and Prakash, *Galois hulls of constacyclic codes over affine algebra rings*, [arXiv:2412.08512](https://arxiv.org/html/2412.08512) | Square-free/idempotent affine-algebra rings | Constacyclic codes over those affine algebras | Galois hull, LCD, and EAQECC theory | Inspected square-free/idempotent Galois-hull and quantum applications | Does not directly cover the repeated-root dual-number setting or arbitrary QT submodules | **NEAR-MISS ONLY.** The affine-algebra hypotheses are not interchangeable with `v^2=0` |
| 7 | Zihui Liu, *Galois LCD codes over rings*, [publisher record](https://www.aimsciences.org/article/doi/10.3934/amc.2022002), DOI `10.3934/amc.2022002` | Abstract says finite Frobenius rings and chain-ring specializations | Generalized Galois LCD codes over rings | Matrix-rank LCD criteria and chain-ring necessary/sufficient conditions | Only abstract/metadata were accessible; publisher HTML/XML/PDF attempts gave paywall/index pages and the university record failed | The abstract makes this potentially relevant to Proposition 3.12, but no exact theorem or proof was inspected | **PARTIAL / UNRESOLVED.** No exact overlap or novelty conclusion is inferred from the title or abstract |
| 8 | Wu and Shi, *A note on k-Galois LCD codes over the ring F_q+uF_q*, [Cambridge PDF](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/42BEF37369997B0E6179C90CB9A52E30/S0004972720001331a.pdf/a-note-on-k-galois-lcd-codes-over-the-ring-mathbb-fmathbfmathitqboldsymbolmathbfmathitumathbb-fmathbfmathitq-.pdf) | Chain ring `F_q+uF_q`, `u^2=0`; `R`-linear codes | Linear codes over the chain ring | `k`-Galois duals, generator-matrix sufficient conditions, Gray images for `p=2` | Inspected the chain-ring LCD and Gray-image results | Not the product ring `F x D` or the manuscript's arbitrary `F`-linear QT module setting | **NEAR-MISS ONLY.** Chain-ring LCD theory does not classify the present Regime-A modules |
| 9 | Agrawal, Verma, and Sharma, *Galois LCD codes over F_q+uF_q+vF_q+uvF_q*, [arXiv:2206.08725](https://arxiv.org/abs/2206.08725) | Idempotent/non-chain ring decomposing into four field components | Linear codes over that idempotent ring | Componentwise Galois LCD/self-orthogonal/self-dual criteria | Inspected the component decomposition and componentwise criteria | Different ring and code-linearity hypotheses; the four-component reduced ring is not the dual-number product | **NEAR-MISS ONLY.** Componentwise LCD results do not imply the coupled Regime-A statements |
| 10 | Talbi, Batoul, Fotue Tabue, and Martinez-Moro, *Galois hulls of cyclic serial codes over a finite chain ring*, [arXiv:2102.06995](https://arxiv.org/html/2102.06995) | Finite chain ring; simple-root cyclic-serial defining multisets | Cyclic serial codes over the chain ring | Galois hull theory | Inspected the chain-ring defining-multiset hull results | Not the mixed product-ring, repeated-root QT module setting | **NEAR-MISS ONLY.** The chain-ring/simple-root hypotheses are materially different |
| 11 | Jose, Lavanya G., and Sharma, *Linear codes over a mixed-alphabet ring and their Gray images...*, [arXiv:2512.07343](https://arxiv.org/html/2512.07343) | Mixed alphabet `F_q[u]/(u^2) x F_q`; defining-set codes over the dual-number component and Gray images | Defining-set linear codes and their Gray images | Spanning matrices, Gray images, projective/locally repairable applications | Inspected the defining-set and Gray-image construction. A separately cited later Galois-self-orthogonal/EAQECC paper was not inspected | Same ring up to component order, but not the manuscript's Regime-A QT projection/`RC` classification | **NEAR-MISS ONLY.** The later cited paper is not used as full-text evidence |
| 12 | Qian, Wang, and Wang, *Hulls and sums of separable constacyclic codes over F_q x (F_q+vF_q)...*, [arXiv:2606.22069](https://arxiv.org/html/2606.22069) | Odd `q`, `v^2=v` (reduced idempotent component); separable constacyclic codes | Separable `S`-`t`-constacyclic codes | Euclidean/Hermitian duals, hulls, sums, Gray images, QECC Construction X | Inspected Theorems 3.5 and 3.8–3.18 and the quantum section; separability and the idempotent relation are explicit | Closest alphabet-shaped work, but reduced rather than non-reduced and separable constacyclic rather than arbitrary QT | **NEAR-MISS ONLY, BUT MUST BE CITED EXPLICITLY.** It does not imply the Regime-A theorem or the manuscript's EAQECC conversion |
| 13 | Bhowmick, Fotue-Tabue, Martinez-Moro, Bandi, and Bagchi, *Do non-free LCD codes over finite commutative Frobenius rings exist?*, [arXiv:1901.10836](https://arxiv.org/html/1901.10836), DOI `10.1007/s10623-019-00713-x` | Finite commutative Frobenius rings; codes are `R`-submodules | General ring-linear codes, with local/product LCD theory and chain-ring applications | Euclidean LCD; local freeness, product decomposition, generator-matrix criteria | Full text inspected: local Euclidean LCD codes are free (Theorem 2); product LCD decomposes componentwise (Theorem 5); non-free product examples can exist when component ranks differ | Gives an exact Euclidean special-case comparison for `R`-closed codes, but not for arbitrary non-`R`-closed `F`-linear QT subspaces with the coupled Galois pairing | **EXACT OVERLAP / SPECIAL CASE, NOT A FULL COUNTEREXAMPLE.** It weakens any broad “non-free LCD is new” argument; it does not refute the scoped non-`R`-closed theory |
| 14 | Zheng, Kong, and Zhang, *Hulls of non-separable constacyclic codes over F_q R and their applications...*, [PMC13604992](https://pmc.ncbi.nlm.nih.gov/articles/PMC13604992/) | Idempotent-generator mixed ring; non-separable constacyclic codes | Non-separable constacyclic codes | Euclidean hull generators/dimensions and quantum Construction X | Inspected abstract and sections; some mathematical formula rendering in the retrieved text is incomplete | Different ring, pairing, and constacyclic hypotheses | **NEAR-MISS ONLY / PARTIAL FORMULAS.** “Non-separable” alone does not establish exact overlap |
| 15 | Zhang, Kong, and Zheng, *Quantum Codes from Galois Hulls of Constacyclic Codes over a Finite Non-Chain Ring*, [PMC13115228](https://pmc.ncbi.nlm.nih.gov/articles/PMC13115228/) | A specific finite non-chain ring and Gray map; constacyclic codes | Constacyclic codes over that ring | `l`-Galois hulls, Gray images, EAQECC/Construction X | Inspected abstract and quantum sections; the source restricts the ring and special `l` values, and some formulas are not fully rendered | Does not establish the manuscript's exact product dual-number, arbitrary QT, right-slot coupled pairing | **NEAR-MISS ONLY / PARTIAL FORMULAS.** No exact implication or priority conclusion is drawn |

## 5. What the closest LCD result does—and does not—overlap

The Bhowmick et al. full text is important because it explicitly permits
non-free LCD codes over product rings. Its local result says that a Euclidean
LCD code over a finite commutative local Frobenius ring is free; its product
result decomposes LCD status componentwise. Thus non-freeness alone is not a
valid novelty argument.

For example, in Regime A the `R`-closed profile form `S e1` has zero hull and
is LCD under the manuscript's pairing. For `kappa=0`, its two ring components
are respectively a full field code and the zero code, so the inspected
componentwise Euclidean theory is directly relevant to that `R`-closed special
case. The same applies to the other closed forms by direct component
hulls. This is a genuine special-case overlap, not merely a keyword similarity.

The bridge stops there:

- the manuscript's `C` is only `F`-linear and need not equal `RC`;
- for `kappa=0` the pairing is the same componentwise Euclidean pairing, but
  its three-scalar expansion (including `phi_3`) does not make an arbitrary
  `F`-linear `C` an `R`-submodule to which the inspected product decomposition
  applies; for nonzero `kappa`, the Galois twist is an additional mismatch;
- the Regime-A statements quantify over all `S`-submodules, not just the six
  `R`-closed forms.

Therefore the inspected Euclidean Frobenius-ring theory does **not** prove
Proposition 3.12(a), Corollary 3.10, or Theorem 3.9(c) in their full generality.
It does require the report to downgrade any broad claim that non-free or
mixed-alphabet LCD theory as such is new.

For `kappa=0`, the six closed forms have the following statuses, which are
consistent with both the manuscript's hull dichotomy and the inspected
Euclidean componentwise special case:

| Closed profile form | Hull | LCD |
|---|---|---|
| `0` | `0` | yes |
| `S e1` | `0` | yes |
| `S e3` | `V` | no |
| `S e1 + S e3` | `V` | no |
| `S e2 + S e3` | `0` | yes |
| `S^3` | `0` | yes |

This table is a scoped comparison, not a new classification claim and not an
extension to non-`R`-closed codes.

## 6. Proposition 3.14 assessment

### 6.1 Exact relationship to field duality

Taki Eldin's Theorem 24(6) says that, for a field-linear code, the left and
right `kappa`-Galois duals coincide exactly when `sigma^{2kappa}(C)=C`.
That statement cannot simply be quoted for the manuscript: the manuscript has
an `R`-valued pairing, a coupling form, and `C` is only `F`-linear.

Both slot duals are unchanged when `C` is replaced by `RC`: the right dual
uses `R`-linearity in the left slot, and the left dual uses semilinearity in
the right slot. Theorem 3.9(c) reduces `RC` to the six closed forms in Regime
A. This is the precise relationship to the closure classification; it is not
an unrestricted ring double-dual assertion.

Regime A supplies a separate reason for the scoped equality. Each block
projection `C_j={c^j:c in C}` is an `S`-submodule of the field `S`, hence is
either zero or all of `S`. In the left-dual case split:

- if the second projection is nonzero, nondegeneracy forces the relevant
  second and third dual blocks to vanish;
- if it is zero, the coupling equation reduces to a condition on the third
  projection, which is likewise either zero or all of `S`;
- the first projection is handled independently.

The resulting conditions are precisely the same projection-bit coordinate set
as the right dual. The whole projected spaces zero and `S` are invariant under
the coordinatewise Frobenius transport; no invariance of the whole coupled
code `C` under `sigma^{2kappa}` is needed. This is why Proposition 3.14 can
hold without a `sigma^2` hypothesis.

Accordingly, the result is best described as a **scoped specialization of
projection and field-duality transport**, not as a direct application of
Taki Eldin's theorem to the whole coupled system and not as a new general
left/right-equality criterion.

### 6.2 Contribution value

- **What is useful:** in Regime A, either slot convention gives the same dual
  and hull; the coordinate formula is immediate from the projection bits;
  the result remains valid for non-involutory `sigma`.
- **What is not established:** a general left/right-dual equality theorem,
  a general double-dual identity, or slot symmetry in Regimes B/C.
- **Literature status:** no inspected source states this exact scoped combined
  statement. That is only a bounded exact-statement finding, not a priority
  proof.
- **Independent contribution:** modest. The proof is a short consequence of
  the existing Regime-A projection structure and nondegeneracy. It should not
  be presented as a headline new structural theory.

The Phase 7 GF(8), `n=2`, `lambda=3`, `kappa=1` example has distinct left and
right hulls, but it is Regime C because characteristic 2 divides `n=2`. It
shows why the Regime-A restriction matters; it is **not** a counterexample to
Proposition 3.14.

**Recommended positioning:** if the manuscript is revised for contribution
positioning, Proposition 3.14 can be demoted to a corollary or remark of
Theorem 3.9 rather than listed as an independent priority contribution. No
such edit is made here: the current statement is explicitly scoped and does
not contain a clear factual or citation error requiring correction.

## 7. Contribution-by-contribution verdict

| Manuscript contribution | Exact assessment | Novelty / contribution label |
|---|---|---|
| Pairing expansion and falsity of naive dual transport (Lemmas 2.2/2.5; Proposition 3.2) | The expansion is direct ring algebra; the displayed counterexample is valid for the stated pairing. The exact combined formulation may be new, but the algebraic technique is routine | **STANDARD / NEW FORMULATION AT MOST.** Do not claim a new general duality theory |
| General hull radical, dual dimension, and Gram formula (Lemma 3.4; Theorems 3.3/3.5) | The `RC` dimension formula uses nondegeneracy and rank-nullity; the coupling-inclusive Gram formula is the correct scoped adaptation. Similar Gram/rank shapes are classical | **STANDARD METHOD; scoped exact formulation only.** Priority is not established |
| Regime-A coordinate dual, hull dichotomy, and `R`-closure classification (Theorem 3.9; Corollary 3.10) | This is the strongest candidate: it explicitly handles arbitrary `S`-submodules and gives a decision procedure for `RC=C`. The inspected field, chain-ring, idempotent, and Gray-image results do not imply the full statement | **NEW FORMULATION AT MOST; preserve as the scoped contribution.** For `kappa=0`, the `R`-closed LCD special case overlaps the inspected Frobenius-ring theory |
| Proposition 3.14 slot symmetry | Valid under Regime A, but a short projection/nondegeneracy specialization; no general slot or double-dual result follows | **SCOPED SPECIALIZATION.** Useful as a corollary/remark, not as independent headline novelty |
| `Omega` and EAQECC conversion (Section 4) | `Omega` nondegeneracy and the parameter count are direct; the entanglement-assisted stabilizer conversion is expressly standard | **STANDARD / NOT NEW.** No broad quantum-novelty claim is supported |
| Explicit `F_9` examples and pure-`v` distance phenomenon | The finite values and the distance-1 phenomenon are verified as examples/family statements. No record table or first-occurrence proof was established | **VERIFIED EXAMPLES; RECORD STATUS UNRESOLVED.** Do not call them optimal or record holders |

## 8. Quantum-literature check

The inspected Qian–Wang–Wang paper uses `v^2=v`, separable constacyclic codes,
Euclidean/Hermitian hulls and sums, Gray images, and quantum Construction X.
Its QECC parameters and construction are not the manuscript's `kappa=0`
`Omega`-Gram EAQECC conversion over `v^2=0`. The inspected Zhang et al. paper
also uses a specific non-chain ring, Gray map, constacyclic codes, and special
Galois indices; it does not supply the manuscript's exact conversion.

The closest alphabet match, arXiv:2512.07343, constructs defining-set codes
and Gray images over `F_q[u]/(u^2) x F_q`; it does not by itself prove or
refute the Regime-A classification. Its bibliography mentions a later
*Finite Fields and Their Applications* Galois-self-orthogonal/EAQECC paper,
but that later full text was not inspected and is not used as evidence here.

No inspected quantum source establishes that the printed `F_9` tuples are
first occurrences, records, or optimal. The correct conclusion is therefore
**quantum novelty/record status not established**, not “no prior quantum code
exists.”

## 9. Final A/B/C decision and required positioning

**B is selected.**

The reasons are:

1. **Not A:** the broad claims are unsupported. General Galois duality,
   Gram/rank-nullity criteria, Frobenius-ring LCD theory, and standard
   EAQECC conversion all have substantial prior literature. Liu's full text
   remains inaccessible, and the search is not exhaustive.
2. **Not C:** there is a coherent, proved, scoped Regime-A module formulation
   with a useful `RC`-closure decision procedure and explicit hull classification.
   The inspected near-misses do not imply that full statement, and the
   non-`R`-closed `F`-linear setting remains outside the inspected Euclidean
   product decomposition.
3. **Required positioning:** retain only qualified, scoped language. Do not
   claim a first/priority result, broad new LCD or left/right-duality theory,
   or quantum records. Proposition 3.14 should be treated as a scoped
   specialization rather than a major independent contribution.

No manuscript correction is made in this audit. A future optional revision
may demote Proposition 3.14 and add precise citations for the field transport
and Euclidean Frobenius-ring special case, but that is a positioning choice,
not a required factual repair.

## 10. Limitations and non-claims

- Zihui Liu's full text was not accessible; only abstract/metadata were
  inspected. The exact comparison with Proposition 3.12 remains unresolved.
- Some PMC formula rendering was incomplete. Those sources are used only for
  the explicitly visible scope, not for uninspected formulas.
- The later paper cited by arXiv:2512.07343 was not inspected as full text.
- No exhaustive worldwide literature census, MathSciNet search, or quantum
  codetable record audit was completed. Search absence is not evidence of
  first occurrence.
- Finite computations support the explicit statements but do not prove
  universal statements or novelty. The Phase 7 Regime-C example is not a
  counterexample to Proposition 3.14.
- No LaTeX compilation was performed in this literature-audit phase, and no
  general proof audit or manuscript rewrite was undertaken.

## 11. Audit deliverable and Git boundary

The intended new file is this report only:

```text
examples/phase8/PHASE8_NOVELTY_AUDIT.md
```

No manuscript source, earlier audit, or verification script is modified by
this phase. The final commit/push and local/remote HEAD, push-status, and
clean-worktree checks are performed after this report is staged; their exact
results are reported in the session completion message.

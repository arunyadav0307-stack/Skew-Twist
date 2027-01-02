# Phase 2 manuscript and novelty review

- **Date:** 2026-12-24 (UTC)
- **Branch:** `arena/fbca6d70-skew-twist`
- **Base commit:** `2c30524eda6f93bd3d36c98721ab535310c084f3`
- **Authoritative manuscript:** `main_research_paper.tex`
- **Companion matrix:** `NOVELTY_MATRIX.md`
- **Verification record:** `phase2_verification.txt`

## 1. Executive decision, scope and comparison rule

### Decision

The inspected literature does **not** contain an exact implication of the
manuscript's combined non-reduced, right-slot \(\kappa\)-Galois \(\lambda\)-QT
theory. The strongest provisional novelty candidate is the Regime-A structure
theorem as a whole: the projection-bit coordinate dual, the
\(\{0,V\}\)-hull dichotomy, its separable biconditional, and the stated
bi-invariance without a relation between \(\nu\) and \(\lambda\).

This is a **provisional exact-statement classification, not a novelty proof**.
Near-miss literature cannot prove that no exact prior statement exists, and
finite computations cannot prove novelty or priority. No unqualified “first”,
“record”, or “optimal” claim is justified.

The manuscript lists five contributions. This report compares all five in
Part 2 and uses the required six-row prior-work matrix in
`NOVELTY_MATRIX.md` (summarized in Part 3). One genuinely necessary targeted
source correction was made and verified in Part 6. Part 7 gives exactly one
recommended manuscript-advancing step.

### What was actually inspected

The review used the assembled manuscript, its introduction and conclusion,
`build/assemble.py`, the deterministic finite checker, and the current
bibliography. Historical Phase 1A/Phase 5 records were used only as provenance;
the assembled manuscript, not a stale raw-core quotation, controlled the final
claim comparison.

Primary-text comparisons were made for:

* Bajalan et al., arXiv:2202.02843;
* Taki Eldin–Solé, arXiv:2305.15237;
* Zheng et al., PMC13604992 / Entropy 28(9), 1028;
* Zhang et al., PMC13115228 / Entropy 28(4), 407;
* Qian–Wang–Wang, arXiv:2606.22069v1;
* Antil–Pathak–Khan, arXiv:2612.24031v2; and
* Ezerman et al., arXiv:2405.15057.

The Hu–Liu and Liu–Liu DOI records and arXiv:2606.02137 remain only
metadata/search-audited. The historical partial records arXiv:2412.09937,
arXiv:2412.08512 and arXiv:2611.13481 also remain partial. No exact implication
is inferred from those incomplete records.

### Comparison rule

An exact implication requires compatible algebraic hypotheses **and** code
classes **and** duality/hull statements. The following distinctions are
consequential:

1. \(v^2=v\) gives an idempotent/reduced corner; \(v^2=0\) gives dual numbers
   and a non-reduced ring.
2. A field, free-module, or separable constacyclic result does not automatically
   cover arbitrary non-free modules over the manuscript's product ring.
3. Euclidean/Hermitian or fixed-index duality is not interchangeable with the
   manuscript's arbitrary right-slot \(\kappa\)-Galois pairing.
4. A Gray/profile map is not automatically duality-preserving. The manuscript
   explicitly proves the opposite in Proposition 3.2.
5. Exact finite verification proves properties of the displayed objects only;
   it is not a general proof or a literature-priority proof.

## 2. Comparison of the manuscript's five contributions

The labels below are deliberately limited:

* **P — provisional exact-statement candidate:** no exact implication was found
  in the inspected primary texts, but a full systematic search is still needed.
* **S — standard/inherited:** the method is not claimed as new.
* **U — unresolved priority/record:** the available evidence does not settle
  first occurrence or parameter-record status.

| Manuscript contribution | Exact statement compared | Literature relationship | Final label |
|---|---|---|---|
| **C1. Pairing expansion and failure of naive dual transport** (Lemmas 2.2, 2.5; Proposition 3.2) | The \(R=\mathbb F\times\mathbb F[v]/(v^2)\)-valued pairing expands into \(\varphi_1,\varphi_2,\varphi_3\); the \(x^3y^3\) term vanishes because \(v^2=0\), and field-style profile dual transport fails already at \(n=1\). | Field MT/QT hull theory (Taki Eldin–Solé), chain-ring mixed-alphabet Galois LCD work (Bajalan et al.), and idempotent constacyclic/Gray work do not supply this exact expansion or the displayed counterexample under the same hypotheses. | **P, setting-specific only.** The algebraic expansion itself is not presented as a first-ever result; novelty attaches only to the exact combined formulation and counterexample. |
| **C2. General dual/hull and Gram theory** (Lemma 3.4; Theorems 3.3, 3.5; Proposition 3.12) | Every right dual is \(R\)-closed; \(C^{\perp_\kappa}=(RC)^{\perp_\kappa}\), \(\dim C^{\perp_\kappa}=3n-\dim_{\mathbb F}(RC)\); the hull is the right radical; \(\dim h_\kappa(C)=k-\operatorname{rank}\widetilde\Gamma\), with generators and no freeness/coprimality assumption. | The closest separable/idempotent and free/cyclic hull theorems use different module hypotheses. Once the three forms are defined, the Gram and rank–nullity arguments are standard linear algebra. | **P for the exact non-reduced QT formulation; S for the Gram/rank–nullity method.** No general priority claim is made for linear algebra. |
| **C3. Regime-A structure, Regime-B sharpness and criteria** (Theorem 3.9; Corollary 3.10; Propositions 3.11, 3.12) | For irreducible \(x^n-\lambda\), the dual is coordinate-defined by three projection bits, \(h_\kappa(C)\in\{0,V\}\), \(h_\kappa(C)=V\) exactly for \(C=A_0\times V\), non-separable codes have trivial hull, and the dual/hull are bi-invariant without a \(\nu\)-\(\lambda\) relation. Regime-B examples show that the dichotomy, trivial-hull consequence and bi-invariance can fail outside that hypothesis. | Qian–Wang–Wang is the closest alphabet-shaped work but is \(v^2=v\), separable constacyclic, Euclidean/Hermitian and Gray-based. Taki is a field result; Bajalan uses chain-ring mixed-alphabet hypotheses; Zheng/Zhang and Antil use constacyclic/cyclic Gray or enumeration settings. No inspected source states the same combined Regime-A theorem. | **P — strongest provisional candidate.** This is the contribution to preserve and position carefully. The finite Regime-B examples prove sharpness of the displayed objects, not the novelty of the whole theory. |
| **C4. \(\Omega\)-form and EAQECC conversion** (Propositions 4.1, 4.2; Theorem 4.3) | For \(\kappa=0\), \(\Omega=\varphi_1+\varphi_2+\varphi_3\) is nondegenerate and symmetric; the classical hull lies in the \(\Omega\)-radical, possibly strictly; the standard EA construction gives \(c=\operatorname{rank}\Gamma_\Omega\), \(K=N-2k_E+c\), with distance in the \(\Omega\)-dual. | BDH/Wilde–Brun/Guenda–Jitman–Gulliver supply the general conversion and hull/entanglement background. Ezerman et al. supply field-QT/Construction-X background. They do not make the general conversion new for this alphabet. | **S for the conversion and parameter bookkeeping.** The strict hull/\(\Omega\)-radical comparison is setting-specific, but no independent priority claim is certified. |
| **C5. Explicit \(\mathbb F_9\) examples and pure-\(v\) distance phenomenon** (Examples 4.5, 4.7; Proposition 4.6) | Example A prints \([[6,5,2;1]]_9\); Example B prints \([[6,4,1]]_9\) with classical profile distance 2 and quantum distance 1. The pure-\(v\) proposition proves quantum distance 1 while classical profile distance can exceed 1. | Exact-string searches did not find a matching prior \(_9\) entry. The codetables qutrit snippet found was \([[6,5,2;1]]_3\), a different local dimension. No q=9 table was established. | **U.** The finite values are verified, but first occurrence, record status and unqualified optimality remain unresolved. |

## 3. Six-row prior-work novelty matrix

The full comparison axes, quotations of scope, URLs and partial-source limits
are in `NOVELTY_MATRIX.md`. The six rows are:

| Row | Prior work | Relation to the exact manuscript statements |
|---:|---|---|
| 1 | Bajalan et al. (2023) | Chain-ring mixed-alphabet Galois LCD/invariance and Gray images; **near-miss only**, not the Regime-A non-reduced QT theorem. |
| 2 | Taki Eldin–Solé (2026) | Field MT/QT GPM hulls with a compatibility condition; **near-miss only**, not the non-free dual-number module theory. |
| 3 | Zheng et al. (2026) | Idempotent mixed-ring, non-separable constacyclic Euclidean hulls and quantum Construction X; **near-miss only**. |
| 4 | Zhang et al. (2026) | Finite non-chain-ring constacyclic Galois/Gray/quantum constructions; **near-miss only**, with some retrieved formulas incomplete. |
| 5 | Qian–Wang–Wang (2026) | Closest alphabet-shaped work, but \(v^2=v\), separable constacyclic, Euclidean/Hermitian and Gray-based; **near-miss only and in need of explicit citation**. |
| 6 | Antil–Pathak–Khan (2026) | Free three-block cyclic codes with nilpotent chain-ring components, coprime odd lengths and Euclidean enumeration/averages; **near-miss only**. |

Ezerman et al. is an additional field-QT/Construction-X check, not a seventh
matrix row. It does not change the classification.

### Why the closest paper is not an exact prior result

Qian–Wang–Wang studies
\[
\mathcal S=\mathbb F_q\times(\mathbb F_q+v\mathbb F_q),\qquad q\ \text{odd},\qquad v^2=v.
\]
Its generator-polynomial dual/hull/sum theorems concern **separable**
\(\mathcal S\)-\(t\)-constacyclic codes, with
\(t=(\lambda,\beta(1-2v))\), Euclidean/Hermitian pairings and Gray images.
The manuscript instead uses
\[
R=\mathbb F\times D,\qquad D=\mathbb F[v]/(v^2),\qquad v^2=0,
\]
and arbitrary \(\lambda\)-QT codes, equivalently \(S\)-submodules of \(S^3\)
with \(S=\mathbb F[x]/(x^n-\lambda)\), without a separability or freeness
assumption. Its hull is defined by the right-slot \(\kappa\)-Galois pairing.

The rings are not interchangeable: the idempotent corner is reduced, whereas
the manuscript's dual-number component has nonzero nilpotents. Nor does the
Gray/profile identification transport the duals automatically. Therefore the
closest paper's Theorems 3.5 and 3.8–3.17 do not imply Theorems 3.3, 3.5 or
3.9 of the manuscript. This negative comparison is a scope finding, not a
novelty proof.

## 4. Exact-statement comparison across the other near-misses

### 4.1 Field MT/QT hulls

Taki Eldin–Solé covers field multi-twisted codes, of which field QT codes are a
special case, with generator-polynomial matrices and determinantal-divisor
dimension arguments. The inspected compatibility condition includes
\(\Lambda^{-p^{-\kappa}}=\Lambda\). Those hypotheses do not produce the
manuscript's \(R\)-closure, \(\dim(RC)\) formula, coupling-inclusive \(\widetilde\Gamma\),
or Regime-A projection-bit dichotomy. The manuscript already excludes the field
corner from its novelty claim.

### 4.2 Mixed-alphabet Galois LCD and invariance

Bajalan et al. is relevant to Galois LCD/invariance over mixed chain-ring
alphabets. It does not, on the inspected hypotheses, imply the coordinate dual,
\(\{0,V\}\) dichotomy, separable biconditional or bi-invariance for arbitrary
\(\lambda\)-QT submodules over the non-reduced product ring. “Galois LCD over
mixed alphabets” is therefore too broad a phrase to establish an exact prior
statement.

### 4.3 Idempotent and non-chain constacyclic hulls

Zheng et al. covers non-separable constacyclic codes over an idempotent-generator
mixed ring; Zhang et al. covers Galois hulls of constacyclic codes over a finite
non-chain ring with Gray/quantum constructions. These are close topical
near-misses, but neither inspected text establishes the manuscript's exact
product dual-number ring, arbitrary QT code class, and combined Regime-A
statement. The word “non-separable” in a code title is not sufficient to erase
the ring and module-hypothesis differences.

### 4.4 Free cyclic hulls and enumeration

Antil–Pathak–Khan covers free non-separable three-block cyclic codes with
nilpotent chain-ring components, pairwise coprime odd lengths, Euclidean hull
generators/dimensions, enumeration and averages. Free three-block cyclic
hypotheses and enumeration/averaging do not imply the manuscript's arbitrary
non-free QT hull theory or general \(\kappa\)-Galois Regime-A result.

### 4.5 Field QT quantum constructions

Ezerman et al. covers field QT codes, nearly self-orthogonal codes, several
inner products and Construction X. It supports the manuscript's standard
quantum background but does not supply an exact mixed-alphabet \(\Omega\)-form
or hull/radical comparison.

## 5. Finite computations and quantum-record audit

### 5.1 What the finite checks establish

`python3 -B verify_all.py` was rerun in this Phase 2 review and exited 0 with
**30/30 checks PASS**. In particular, section F rechecked the explicit
Regime-B witnesses used by Proposition 3.11, including the non-separable code
with one-dimensional nonzero hull and the one-sided invariance failures.

These checks establish the displayed finite objects and printed numerical
values. They do not prove a universal classification, exclude all prior work,
or establish novelty. Earlier exhaustive Phase 1A computations are historical
corroboration only and were not reused as a Phase 2 novelty argument.

### 5.2 Parameter-record limits

Exact searches for `[[6,5,2;1]]_9` and `[[6,4,1]]_9` did not produce a matching
prior result. The codetables qutrit snippet instead showed
`[[6,5,2;1]]_3`; the subscript 3 and subscript 9 are different local dimensions
and must not be conflated.

The EAQECC table index was found, but no q=9 table or record status was
established. A direct request to the qutrit page failed with a TLS/SSL EOF, so
that route was not retried. **Search absence is not evidence of first
occurrence.** The correct printed Example-A parameter is
\([[6,5,2;1]]_9\); an earlier four-component transcription with an extra 2 is
not to be copied.

## 6. Targeted manuscript correction and verification

### 6.1 Correction made

The conclusion originally said that Regime-B examples show that “every part of
this picture fails” when irreducibility fails. That was broader than
Proposition 3.11. The proposition establishes specific failures: the hull
dichotomy, the trivial-hull consequence for non-separable codes, and
bi-invariance. It does not refute the Regime-A coordinate formula for the dual.

The generator source `build/conclusion.tex` was corrected to say:

> explicit Regime-B codes over \(\mathbb F_9\) show that the hull dichotomy, the
> trivial-hull consequence for non-separable codes, and bi-invariance need not
> hold when irreducibility fails (Proposition 3.11); they do not refute the
> coordinate formula for the dual.

`main_research_paper.tex` was regenerated with `python3 build/assemble.py`.
No raw core theorem, proof, example, parameter or bibliography entry was
changed. No other source correction was made.

### 6.2 Verification performed

* The assembler reproduced the current manuscript byte-for-byte on a second
  run.
* Assembly checks reported 46 unique labels, no undefined references, no
  citation keys missing from the bibliography, and no uncited bibliography
  items.
* Basic TeX environment-balance checks passed.
* `git diff --check` passed.
* `python3 -B verify_all.py` exited 0 with 30/30 checks PASS.
* No LaTeX compilation was run; environment balancing is not a PDF build.

See `phase2_verification.txt` for the recorded commands and output.

## 7. Final novelty classification and one recommended step

### Final classification

1. **Provisional exact-statement candidate:** C3, especially the combined
   Regime-A coordinate-dual/dichotomy/separable-biconditional/bi-invariance
   theorem. C1 and C2 are also candidates only at the level of the exact
   non-reduced QT formulation.
2. **Not novel as general machinery:** Gram matrices, rank–nullity, the general
   EAQECC conversion and its bookkeeping are standard/inherited (S).
3. **Unresolved:** first occurrence or record status of the two printed
   quantum parameter tuples (U).
4. **Literature result:** across the six compared works, no exact implication
   was established. Zhang's retrieval had incomplete formula rendering, so it
   remains a partial near-miss rather than a full exclusion. This is not a
   completeness proof and does not settle the partial sources.
5. **Claim discipline:** retain the manuscript's qualified literature-search
   wording. Near-miss literature and finite computations do not constitute a
   novelty proof.

### Exactly one manuscript-advancing step recommended

> **Revise the Introduction's literature-positioning paragraph and add one
> corresponding bibliography entry for Qian–Wang–Wang et al.
> (arXiv:2606.22069v1), explicitly stating that its separable \(v^2=v\)
> Euclidean/Hermitian constacyclic hull/Gray theory does not cover this
> paper's non-reduced \(v^2=0\), arbitrary \(\lambda\)-QT, right-slot
> \(\kappa\)-Galois setting; leave the qualified novelty sentence unchanged.**

This single step addresses the closest exact-alphabet omission without
strengthening the novelty claim. No other manuscript change is recommended in
this phase.

## 8. Reproducibility, limitations and supervisor stop point

The small verification record is `phase2_verification.txt`; the six-row source
comparison is `NOVELTY_MATRIX.md`. The source correction is confined to
`build/conclusion.tex` and its regenerated output `main_research_paper.tex`.

The review did not run a LaTeX build, did not perform an exhaustive worldwide
literature census, and did not elevate finite computations into general proofs.
Partial sources remain listed rather than being silently treated as fully
audited. The appropriate stop point is supervisor review of this package and
the single recommended literature-positioning step; no further manuscript
advance is asserted here.

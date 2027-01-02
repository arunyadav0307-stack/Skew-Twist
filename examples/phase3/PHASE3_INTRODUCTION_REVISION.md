# Phase 3 — Introduction and literature-positioning revision

- **Date:** 2026-12-24 (UTC)
- **Branch:** `arena/fbca6d70-skew-twist`
- **Starting commit:** `8bd3364534756c4148c0845df035143c3ed8d1a3`
- **Scope:** Introduction and canonical bibliography only; no mathematical
  theorem, proof, example, or scope change was made.

## 1. Literature verified

Primary source: [arXiv:2606.22069v1](https://arxiv.org/abs/2606.22069v1)
and its [HTML full text](https://arxiv.org/html/2606.22069v1).

- **Exact title:** *Hulls and sums of separable constacyclic codes over
  \(\mathbb F_q\times(\mathbb F_q+v\mathbb F_q)\) and new quantum codes*.
- **Authors:** Yu Qian, Yu Wang, and Liqi Wang.
- **Record:** Information Theory (cs.IT), version 1 submitted 20 June 2026;
  the arXiv DOI is `10.48550/arXiv.2606.22069`. No journal publication details
  were confirmed in the inspected record, so the bibliography entry uses the
  arXiv record only.
- **Setting and assumptions:** \(q\) is an odd prime power and
  \(\mathcal S=\mathbb F_q\times(\mathbb F_q+v\mathbb F_q)\), with \(v^2=v\).
  Definitions 2.3–2.5 concern \(\mathcal S\)-linear codes of length \((m,n)\);
  separability means \(C=C_m\times C_n\). The constacyclic index is later
  specialized to \(t=(\lambda,\mu)\) with
  \(\mu=\beta(1-2v)\) and nonzero \(\lambda,\beta\in\mathbb F_q\). The
  Hermitian results use the corresponding square-field setting \(q=p^2\).
- **Results inspected:** Definition 3.1 also defines a \(k\)-Galois inner
  product on field vectors, but the principal mixed-alphabet generator-
  polynomial results inspected are Euclidean/Hermitian: Theorem 3.5 treats
  separable duals, Theorems 3.8–3.9 treat hulls, and the subsequent hull/sum
  and Gray-image results extend through Theorem 3.18. Section 4 gives
  Euclidean Construction-X results (Lemma 4.1 and Theorem 4.2) and Hermitian
  results (Lemma 4.5 and Theorem 4.6) for separable codes under their stated
  hypotheses, yielding QECCs.

The cited paper's idempotent relation \(v^2=v\) gives a reduced component.
Our dual-number component instead has \(v^2=0\), so \(v\) is nilpotent and the
component is non-reduced. Our arbitrary \(\lambda\)-QT codes are not restricted
by freeness or separability, and our duals and hulls use the right-slot
\(\kappa\)-Galois pairing. The cited Euclidean/Hermitian/Gray-image results
therefore do not establish our Regime-A statements or our profile-dual
transport; the latter is already addressed by Proposition 3.2 of our manuscript.

## 2. Introduction and bibliography changes

- In `build/intro.tex`, added the citation key `QianWangWang2026` and a focused
  comparison stating the cited paper's odd-prime-power, separable constacyclic,
  Euclidean/Hermitian, Gray-image, and QECC scope, including the square-field
  qualifier for Hermitian results.
- Replaced the broad literature-transition sentence with the explicit
  reduced/idempotent versus non-reduced/nilpotent distinction and identified
  the cited results as near-misses, not prior statements of Regime A.
- Revised the Introduction's scope paragraph: Regime A is a **candidate
  contribution, not a proven priority result**; Gram-matrix/rank–nullity tools
  and the standard entanglement-assisted conversion are not claimed as new;
  the explicit parameter tuples are examples, not asserted record holders.
  The existing partial-source qualification was retained.
- In `build/bib.tex`, added the verified arXiv entry for Qian, Wang, and Wang;
  no existing citation was removed or replaced.
- Regenerated `main_research_paper.tex` using the existing assembler. No raw
  core file or theorem statement was edited.

## 3. Exact novelty scope

The Introduction now limits the candidate contribution to the exact Regime-A
structure result and its stated hypotheses. It does not claim priority for a
general Gram-rank argument, rank–nullity, or the standard EAQECC conversion.
Near-miss literature and finite computations are not treated as novelty proofs,
and no unqualified first, record, or optimal claim is made.

## 4. Verification performed

- Baseline assembler reproduction before editing: **PASS**.
- `python3 build/assemble.py`: exit 0; generated 1,588 lines, 46 unique labels,
  no undefined references, no missing citation keys, and no uncited bibliography
  items.
- Independent citation/bibliography check: **27 citation keys, 27 bibliography
  items**, with `QianWangWang2026` present in both.
- TeX environment balance: **PASS, 77 environments**.
- Second assembler run followed by byte comparison: **PASS**.
- `git diff --check`: **PASS**.
- Generated-manuscript diff inspected: changes are confined to the Introduction
  and bibliography.
- The finite verifier was **not rerun**, because the edits affect only
  Introduction and bibliography text. No exhaustive census was run.
- **LaTeX compilation was not performed.**

## 5. Files changed

- `build/intro.tex`
- `build/bib.tex`
- `main_research_paper.tex` (generated)
- `examples/phase3/PHASE3_INTRODUCTION_REVISION.md` (this report)

## 6. One next research-development step

For the next step, not started in Phase 3: perform a focused full-text check of
Jose–Sharma (arXiv:2412.09937) against Theorem 3.9's exact Regime-A hypotheses,
specifically testing whether its mixed-alphabet Galois LCD/hull results imply
the coordinate-dual and \(\{0,V\}\) dichotomy. This is a literature comparison,
not a new mathematical claim or another broad audit.

# Phase I — Part A structural reframing report

## 1. Scope and disposition

This report covers **Part A only**. The work was performed in the fresh clone
`/tmp/skew-twist-phaseI.Ijwfoe` on branch `arena/fbca6d70-skew-twist`, from base
commit `3b9c8e07ab833b87a6dec99d7b45af912cd8610e`.

The manuscript is reframed as a structural result about an R-valued coupled
Galois pairing, right-radical hull and dual formulas, the Regime-A
classification, and the standard `κ=0` EAQECC conversion with illustrative
parameter tables. The applied title is:

> R-Valued Coupled Galois Pairings: Dual and Hull Formulas, Regime-A
> Classification, and Illustrative EAQECC Conversions

Only `build/manuscript_body.tex` and `build/assemble.py` were edited as manuscript
sources. The latter regenerates `main_research_paper.tex`; the historical
`build/intro.tex`, `build/conclusion.tex`, the Phase A fragment, theorem and
proof bodies, Declarations, CI workflows, and `submission/build_manuscript.sh`
were not edited. Part B was not authorized. No page-count exception was set,
and no label or reference name was changed.

This is a bounded source and computation audit. It does not determine novelty,
priority, a record, or optimality, and it does not constitute human visual
review or an author-confirmation decision. PR #1 remains open and unmerged.

## 2. Evidence reconciliation

### 2.1 Phase F printed-output counts

The abstract uses the Phase F printed `examples/phaseF/all.log` fields. A
read-only aggregator summed the 21 printed Regime-A rows and the six printed
random rows, checked zero failures, and compared the sums with the existing
JSON aggregates. It did not rerun Phase F or modify its files.

Command:

```bash
python3 -B /tmp/skew-twist-phaseI.Ijwfoe-evidence/phaseF_abstract_counts.py
```

Printed output (also retained in
`phaseF_abstract_counts.log`):

```text
PHASE_F_LOG=/tmp/skew-twist-phaseI.Ijwfoe/examples/phaseF/all.log
PHASE_F_LOG_SHA256=0341d6520eef90d2904f518a14f2ee44db41c4526949406500dda956091d8cc8
PHASE_F_JSON_SHA256=8f2a16024054d7260555f2a480d7a3fa836489ae5950bc3bd9c0021e97cfe0e4
REGIME_A_PRINTED_ROWS=21
REGIME_A_CODE_INSTANCES=71660
REGIME_A_CODE_KAPPA_EVALUATIONS=143064
RANDOM_PRINTED_ROWS=6
RANDOM_CODE_INSTANCES=3000
PHASE_F_LOG_FAILURES=0
JSON_AGGREGATES_MATCH_PRINTED_LOG=PASS
ABSTRACT_COUNT_PROVENANCE=PASS
```

Thus the abstract's 71,660 Regime-A code instances, 143,064 code–κ evaluations,
and 3,000 random codes are arithmetic sums of the printed Phase F rows, not
newly invented comparisons. The JSON aggregate cross-check also passed.

### 2.2 Abstract length and comparison wording

The final abstract is one paragraph with no blank line. The source check found
102 raw whitespace-delimited TeX tokens and 112 normalized lexical words after
stripping TeX commands; the independent Poppler-text extraction contains 118
words using its lexical-word count. All three measurements are below 200 words;
they use different tokenization rules and are reported separately.

The earlier draft phrase “Grassl's EAQECC tables” was not supported by the
local comparison evidence and was not carried into the final abstract.
`submission/EAQECC_COMPARISON.md` identifies the inspected EAQECC Codetables
root and its **qubit** and **qutrit** tables. The final wording therefore names
those inspected tables instead of making an unsupported attribution.

Under the report's fixed-`(N,K)` rule, N01 is an exact match and N02–N09 are
dominated by known codes. The `q=4` and `q=9` rows are `NOT ACCESSED`, not
claims of absence or novelty. The abstract states the requested `q=2,3`
matched-or-dominated result and says that the `q=4` and `q=9` rows were not
compared. No additional comparator was invented.

The Scope and limitations paragraph also records that many printed rows have
`d_Q=1`, names Jose–Sharma, Bajalan et al., and Shukla et al. as related
mixed-alphabet literature, leaves the exact overlap with Theorem 3.9
unresolved, and expressly makes no priority claim.

## 3. Artifact and build results

### 3.1 Refreshed source ZIP

`python3 -B build/assemble.py` regenerated the manuscript and
`python3 -B examples/phaseG/phaseG_flat_source.py` refreshed the flat source
ZIP. The archive contains exactly `elsarticle-num.bst`, `elsarticle.cls`, and
`main_research_paper.tex`; CRC, read-back, and TeX byte-identity checks passed.

| Artifact | Bytes | SHA-256 | Disposition |
|---|---:|---|---|
| `main_research_paper.tex` | 98889 | `5050c17a316788d11d1803fc3e22fe37825c6cd512284df0121891540049f109` | Regenerated from the two authorized sources |
| `submission/latex_source_flat.zip` | 47391 | `b94bc57a2d10b0f77195d7b1b5acd6db2bf6d1161da409d20d824e430f3fd4f5` | Refreshed flat source ZIP; CRC/read-back/identity pass |

The archived TeX is byte-identical to the regenerated root TeX. The two
preserved reference PDFs were not overwritten; both still have SHA-256
`00bf6f7698e24b944531bf57db4ace43bf34840ccf32f14c0365c201a1bcd98a`.

### 3.2 Diagnostic PDF route

Native `pdflatex`, `xelatex`, `lualatex`, `kpsewhich`, and native Poppler
commands were unavailable in the sandbox. The PDF below was therefore produced
by the existing **GlyphTeX/Tectonic WASM XeTeX fallback**, using three separate
`engine.compile` calls from a clean extraction of the refreshed flat ZIP. This
is not a fresh standard `pdflatex` build, a hosted PDF, or a visual-approval
claim. The legacy build script, fixed-hash guard, and workflows were not
modified; `ALLOW_PAGE_COUNT_MISMATCH` was not set or used.

| Compile call | Engine status | Saved missing-files entries | Saved diagnostics |
|---|---|---:|---:|
| Pass 1 | warnings | 195 | 205 |
| Pass 2 | warnings | 165 | 17 |
| Pass 3 | warnings | 165 | 16 |

The final saved result has 6 warning and 10 info diagnostics and retains its
165-entry `missingFiles` list. These fallback diagnostics are not suppressed or
represented as a clean standard TeX Live build.

| Property | Final diagnostic PDF |
|---|---|
| Path | `/tmp/skew-twist-phaseI-final2.Ijwfoe-build/output/main_research_paper.pdf` |
| Pages | 35 |
| Bytes | 240048 |
| SHA-256 | `81277b325bfd2af695ade7e12daac2c064df19e2cc7e3658e02f5e236ecaf40b` |
| Page size | 612 × 792 PDF points (Letter) |
| PDF version / producer | 1.7 / `xdvipdfmx (0.1)` |

The final fallback TeX log has **no undefined citation/reference, rerun, or
overfull-box diagnostic**. It retains the same font-shape warning seen in the
baseline fallback (`U/euf/m/n`), so the fallback is not called warning-free.
The source assembler independently reports 54 unique labels and no undefined
references, missing citation keys, or uncited bibliography items. Extracted
PDF text contains no `??` or `AUTHOR INPUT REQUIRED` marker. Poppler reported
31 font rows, all embedded; 29 report Unicode and two (`CMSY10` and `CMEX10`)
report no Unicode mapping. These are mechanical diagnostics, not a visual
review.

For comparison, the preceding fallback was 36 pages with SHA-256
`76cb642c602ee66b1164f72ee0457a9cd4adcea020c1f7403bfe81f74385dc25`; the final
fallback is 35 pages with the hash above. No new undefined citation/reference
or overfull-box diagnostic was found in the final fallback log. The page-count
difference is descriptive and does not establish layout approval.

## 4. Verification results

The following commands were run against the final source/ZIP state:

```bash
python3 -B reproduce_all.py
python3 -B build/protected_block_check.py
python3 -B examples/phaseA/phaseA_table_check.py
python3 -B build/assemble.py --guard-only \
  --tex /tmp/skew-twist-phaseI-final2.Ijwfoe-build/source/main_research_paper.tex \
  --pdf-text /tmp/skew-twist-phaseI-final2.Ijwfoe-build/output/main_research_paper.txt
python3 -B examples/phaseG/phaseG_flat_source.py
git diff --check
```

Results:

- `reproduce_all.py`: exit 0, **`SCRIPTS_PASS=8 SCRIPTS_FAIL=0`**;
- protected-block audit: **PASS**, including byte identity for 4 theorems,
  8 propositions, 6 lemmas, 21 proofs, 6 remarks, and 2 examples;
- Phase A table check: **PASS**, 6 tables, 25 rows, 75 row instances, 525 cells,
  and 216 generator coefficients;
- declaration guard: **PASS** for the exact TeX/PDF-text pair;
- flat-source freshness and TeX byte identity: **PASS**;
- assembler: 1,917 lines, 54 unique labels, clean reference/citation inventory;
- `git diff --check`: **PASS**.

The changed tracked files are limited to `build/assemble.py`,
`build/manuscript_body.tex`, the regenerated `main_research_paper.tex`, and the
refreshed `submission/latex_source_flat.zip`, plus this requested report when
committed. Generated PDF and external audit logs are not added to Git.

## 5. Before/after sentence register

The following register was generated mechanically from the saved pre-edit
manuscript and the final generated manuscript. It covers the title, PDF title,
abstract, Introduction and contributions paragraph, Section 4 prose outside
protected environments, the authorized table note, and Conclusion. Protected
environments and the protected Phase A table fragment were excluded from the
prose diff. Whitespace is normalized; all changed sentences in each replacement
block are printed.

Whitespace is normalized in this register; mathematical markup and labels/references are retained.
Each replacement block contains every changed sentence in that block. Insertions and removals are marked explicitly.

### Title

**Before**

```tex
Galois duality and hull structure for \texorpdfstring{$\lambda$}{lambda}-quasi-twisted codes over a mixed alphabet, with an application to entanglement-assisted quantum codes
```

**After**

```tex
R-Valued Coupled Galois Pairings: Dual and Hull Formulas, Regime-A Classification, and Illustrative EAQECC Conversions
```

### PDF metadata title

**Before**

```tex
Galois duality and hull structure for lambda-quasi-twisted codes over a mixed alphabet, with an application to entanglement-assisted quantum codes
```

**After**

```tex
R-Valued Coupled Galois Pairings: Dual and Hull Formulas, Regime-A Classification, and Illustrative EAQECC Conversions
```

### Section 4 heading

**Before**

```tex
Entanglement-assisted quantum codes from mixed-alphabet $\lambda$-QT codes
```

**After**

```tex
Standard entanglement-assisted conversion and illustrative parameters
```

## Abstract

Baseline sentences: 12; regenerated sentences: 4.

Changed blocks: 1.

### Abstract — change 1 (`replace`)

**Before**

```tex
A $\lambda$-quasi-twisted ($\lambda$-QT) code is an $\F$-linear, $T_{\lambda}$-invariant subspace of $M=\F^{n}\times D^{n}$ over the mixed alphabet $\FA=\F\times D$, where $D=\F[v]/\langle v^{2}\rangle$.
Write $R=\FA$ and $S=\F[x]/\langle x^{n}-\lambda\rangle$.
These codes are $S$-submodules of $M\cong S^{3}$, but need not be $R$-submodules, free, or separable.
The $\FA$-valued $\kappa$-Galois pairing has two coordinate forms and a coupling form, and naive field-style dual transport fails.
The dual is described using the $R$-closure $RC$, and the hull by a right radical and a coupling-inclusive Gram matrix.
Regime A means that $x^{n}-\lambda$ is irreducible.
In Regime A, three projection bits determine a coordinate dual and a two-value hull dichotomy; the $R$-closed profile forms and the criterion $RC=C$ are explicit.
Within this setting, left- and right-slot duals and hulls coincide; no general slot-symmetry or double-dual assertion is made.
For $\kappa=0$, the standard entanglement-assisted stabilizer construction applied to $\Phi(C)\oplus\Phi(C)$, using the trace of the Euclidean symplectic form, gives entanglement-assisted quantum error-correcting codes whose parameters are determined by the Euclidean Gram matrix.
The classical form $\Omega$ is compared separately and is not the Pauli commutation form.
Two explicit $\F_{9}$ examples yield $[[6,4,2]]_{9}$ and $[[6,5,1;1]]_{9}$.
The main result is the Regime-A classification of the dual and hull, which is the principal structural contribution; no priority, record, or optimality claim is made.
```

**After**

```tex
We define an $R$-valued coupled $\kappa$-Galois pairing for $\lambda$-quasi-twisted codes over $\FA=\F\times D$, where $D=\F[v]/\langle v^{2}\rangle$, and prove right-radical hull and coupling-inclusive Gram formulas, dual formulas, and a Regime-A classification.
For $\kappa=0$, we prove the standard Euclidean conversion to entanglement-assisted quantum error-correcting codes.
Phase F finite checks covered 71,660 Regime-A code instances (143,064 code--$\kappa$ evaluations) with zero failures; a separate run checked 3,000 random codes with zero failures.
For the $q=2,3$ rows, the fixed-$(N,K)$ comparison with the inspected EAQECC Codetables qubit and qutrit tables shows that they are matched or dominated by known codes; the $q=4$ and $q=9$ rows were not compared.
```

## Introduction and contributions

Baseline sentences: 49; regenerated sentences: 48.

Changed blocks: 6.

### Introduction and contributions — change 1 (`replace`)

**Before**

```tex
The general $RC$-dimension formula and the Gram formula are adaptations of standard nondegeneracy and rank--nullity arguments, rather than new general duality machinery.
The literature provides the necessary context without suggesting a broader novelty claim than the proofs support.
```

**After**

```tex
The general $RC$-dimension formula and the Gram formula use standard nondegeneracy and rank--nullity arguments within the stated hypotheses.
The literature is summarized with the exact scope of the proofs in view.
```

### Introduction and contributions — change 2 (`replace`)

**Before**

```tex
The contributions of the paper are stated with these distinctions.
```

**After**

```tex
The structural results of the paper are stated with these distinctions.
```

### Introduction and contributions — change 3 (`replace`)

**Before**

```tex
(2) The principal structural contribution is the Regime-A classification in Theorem~\ref{thm:regimeA}.
```

**After**

```tex
(2) The principal structural result is the Regime-A classification in Theorem~\ref{thm:regimeA}.
```

### Introduction and contributions — change 4 (`replace`)

**Before**

```tex
This is a new formulation at most, not a claim of literature priority.
(3) Proposition~\ref{prop:slot-symmetry} records equality of the left- and right-slot duals and hulls in Regime A.
```

**After**

```tex
This is a scoped module formulation.
(3) Proposition~\ref{prop:slot-symmetry} gives equality of the left- and right-slot duals and hulls in Regime A.
```

### Introduction and contributions — change 5 (`replace`)

**Before**

```tex
The conversion and its parameter bookkeeping are standard; the two explicit $\F_{9}$ examples are verified computations, not asserted record holders.
The scope is deliberately explicit.
General results in Sections~2 and 3 are stated for $\F$-linear codes where the proofs permit this, while the Regime-A classification requires the $\lambda$-QT/$S$-submodule hypothesis and irreducibility of $x^{n}-\lambda$.
Regime A does not add freeness, separability, or $R$-closedness assumptions.
The quantum layer is restricted to $\kappa=0$.
No broad novelty in LCD codes, Galois duality, hulls, or quantum-code construction is claimed, and no first-occurrence or optimality claim is made for the displayed parameter tuples.
The literature comparison is bounded to the sources examined for this paper; it is not an exhaustive priority proof.
```

**After**

```tex
The conversion and its parameter bookkeeping are standard; the two explicit $\F_{9}$ examples are illustrative computations.
\noindent\textbf{Scope and limitations.} General results in Sections~2 and 3 are stated for $\F$-linear codes where the proofs permit this, while the Regime-A classification requires the $\lambda$-QT/$S$-submodule hypothesis and irreducibility of $x^{n}-\lambda$.
Regime A does not add freeness, separability, or $R$-closedness assumptions, and the quantum layer is restricted to $\kappa=0$.
Many printed rows have $d_{Q}=1$.
The closest mixed-alphabet Galois LCD/hull literature (Jose--Sharma, Bajalan et al., and Shukla et al.) is related work whose exact overlap with Theorem~\ref{thm:regimeA} was not established; no priority claim is made.
The literature comparison is bounded to the sources examined for this paper.
```

### Introduction and contributions — change 6 (`replace`)

**Before**

```tex
Section~\ref{sec:eaqecc} treats the Euclidean quantum application and its examples, and Section~\ref{sec:conclusion} separates the proved consequences from open directions.
```

**After**

```tex
Section~\ref{sec:eaqecc} treats the standard Euclidean conversion and its illustrative examples, and Section~\ref{sec:conclusion} separates the proved consequences from open directions.
```

## Section 4 prose and authorized table note

Baseline sentences: 10; regenerated sentences: 11.

Changed blocks: 2.

### Section 4 prose and authorized table note — change 1 (`replace`)

**Before**

```tex
Throughout this section $\kappa=0$, so $\sigma=\mathrm{id}$; the case $\kappa\ne0$ is not claimed.
```

**After**

```tex
This section restricts the standard conversion to $\kappa=0$, so $\sigma=\mathrm{id}$; no conversion is asserted for $\kappa\ne0$.
```

### Section 4 prose and authorized table note — change 2 (`insert`)

**Before**

```tex
(no corresponding text)
```

**After**

```tex
\noindent The printed parameter tables below are illustrative applications of the standard conversion.
```

## Conclusion

Baseline sentences: 26; regenerated sentences: 26.

Changed blocks: 3.

### Conclusion — change 1 (`replace`)

**Before**

```tex
These general formulas are adaptations of standard nondegeneracy and rank--nullity methods; no new general duality theory is claimed for them.
The principal structural contribution is the Regime-A classification.
```

**After**

```tex
These general formulas use standard nondegeneracy and rank--nullity methods within the stated hypotheses.
The principal structural result is the Regime-A classification.
```

### Conclusion — change 2 (`replace`)

**Before**

```tex
This is a scoped module formulation, not a proof of literature priority.
```

**After**

```tex
This is a scoped module formulation.
```

### Conclusion — change 3 (`replace`)

**Before**

```tex
These are examples and proved family statements, not record or optimality claims.
```

**After**

```tex
These are illustrative examples and proved family statements.
```

## 6. Residual prohibited-term adjudication

A broad scan of the final generated TeX was not treated as a clean pass merely
because individual matches are negated or use a word as a verb. The remaining
matches are dispositioned as follows; protected text was not edited to make the
scan look clean.

| Final generated location | Match | Adjudication |
|---|---|---|
| Introduction, Scope and limitations | `no priority claim is made` | Explicitly requested negative limitation; retained. |
| `rem:reduction` | `no novelty is claimed` | Protected remark; unchanged and covered by the protected-block audit. |
| `rem:provenance` (two lines) | `structural contribution`, `no exhaustive priority claim` | Protected remark; unchanged. |
| Section 3 reading note after Theorem 3.9(c) | `record whether` | Verb in a mathematical explanation, not a parameter-record claim; outside the authorized Part A prose regions. |
| `rem:standard` | `new construction theorem` | Protected remark; unchanged. |
| Final note inside `% BEGIN/END PHASE A CONSOLIDATED TABLES` | `literature novelty, records, or optimality` | Protected, byte-identical Phase A fragment; editing it would violate the required fragment identity, so it was left unchanged. |
| `rem:repro` | `audit history are recorded` | Protected remark; verb in an audit-provenance statement, unchanged. |
| Declarations, Data and code availability | `audit records` | Declarations are expressly outside the authorized edits; unchanged. |
| Bibliography `WildeBrun` | `Optimal entanglement formulas...` | Bibliography title, not a manuscript claim; unchanged. |
| Bibliography `Sok2021` | `Explicit constructions of optimal linear codes...` | Bibliography title, not a manuscript claim; unchanged. |

Old wording in `build/assemble.py` also occurs as literal input to guarded
replacement rules. Those are source guards, not generated manuscript prose;
the before/after register above records their removal from the generated
manuscript. No protected statement or proof was rewritten.

## 7. Delivery identity and remaining limits

The final commit hash and any release identity are reported in the delivery
message and release metadata rather than embedded self-referentially in this
single report. The PDF and flat-ZIP hashes above are the exact local artifact
hashes at the time of writing. PR #1 remains open and unmerged; no merge was
performed.

A standard native TeX Live build and hosted PDF bytes were not established by
this local fallback. Human visual review, author confirmations, and any
submission-readiness decision remain separate. No release is implied by this
report; release status is stated explicitly in the delivery message.

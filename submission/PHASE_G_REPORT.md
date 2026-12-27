# Phase G report

Baseline: `7218bea70031cd40032894de5f3898c52109c0ca`.  The generated manuscript is `main_research_paper.tex`; the canonical editable body is `build/manuscript_body.tex`.  No theorem, lemma, or proposition statement and no Declarations or CI workflow was edited.

## 1. Before/after protected text

### Proposition 3.11 proof body (`prop:sharp`)

The proposition statement is byte-identical.  Only its following proof body changed.

#### Before

```tex
\begin{proof}
Each code is given by explicit generators over $\F_{9}=\F_{3}[t]/\langle t^{2}+1\rangle$,
and each claimed property (the hull, its dimension, its images under
$T_{\lambda}$ and $T_{\nu}$, and non-separability of $C_{2}$) is the value
of a finite computation on these explicit data, regenerated in
\texttt{verify\_all.py} section F (checks F5--F8); an explicit object with
finitely checkable properties is a proof of the corresponding existential
statement.  For the last sentence:
no dichotomy or invariance statement is asserted for Regime C in this
proposition, so there is nothing further to prove here.  The separate witness
in Remark~\ref{rem:criteria-status} is outside this proposition.
\end{proof}
```
#### After

```tex
\begin{proof}
Write $S=\F_{9}[x]/\langle x^{2}-3\rangle$ and use profile coordinates
$(a\mid b\mid c)$, with each block written in the basis $1,x$; the last block
is the $v$-coordinate.  For $\mu\in\F_{9}^{\times}$, the shift is
$T_{\mu}(a_{0}+a_{1}x)=\mu a_{1}+a_{0}x$ in each block.  The elements
$e_{1}=2+4x$ and $e_{2}=2+8x$ satisfy
\[
e_{1}^{2}=e_{1},\qquad e_{2}^{2}=e_{2},\qquad e_{1}+e_{2}=1,\qquad
e_{1}e_{2}=0,
\]
and $xe_{1}=7e_{1}$, $xe_{2}=5e_{2}$.  Thus the $S$-closures are computed by
taking $1,x$-multiples of the displayed generators and row-reducing.
For $C_{1}=v e_{1}S$, the generator is $(0\mid0\mid e_{1})$, and the closure
has basis $(0,0,0,0,1,8)$.  For $C_{2}$, the generators are
$(1\mid0\mid e_{1})$ and $(0\mid0\mid e_{2})$, and their closure has basis
\[
(1,0,0,0,0,8),\qquad(0,1,0,0,0,1),\qquad(0,0,0,0,1,4).
\]
For the reverse witness, take the five generators
\[
(1,0\mid0,0\mid0,0),\quad(0,1\mid0,0\mid0,0),\quad
(0,0\mid1+4x\mid0,0),
\]
\[
(0,0\mid0,0\mid1,0),\quad(0,0\mid0,0\mid0,1).
\]
Its closure has basis
\[
(1,0,0,0,0,0),\ (0,1,0,0,0,0),\ (0,0,1,4,0,0),\
(0,0,0,0,1,0),\ (0,0,0,0,0,1).
\]
At $\kappa=0$, solving the right-slot pairing equations directly gives the
following dual bases:
\[
\begin{aligned}
C_{1}^{\perp_{0}}=\operatorname{span}\{&
(1,0,0,0,0,0),\ (0,1,0,0,0,0),\\
&(0,0,4,1,0,0),\ (0,0,0,0,1,0),\ (0,0,0,0,0,1)\},\\
C_{2}^{\perp_{0}}=\operatorname{span}\{&
(0,0,0,0,1,0),\ (0,0,0,0,0,1)\},\\
C_{7}^{\perp_{0}}=\operatorname{span}\{(0,0,0,0,8,1)\},
\end{aligned}
\]
where $C_{7}$ denotes the reverse-witness code.  Intersecting these duals
with the displayed code bases gives
\[
h_{0}(C_{1})=C_{1}=\operatorname{span}\{(0,0,0,0,1,8)\},\qquad
\dim h_{0}(C_{1})=1,
\]
\[
h_{0}(C_{2})=v e_{2}S
=\operatorname{span}\{(0,0,0,0,1,4)\},\qquad
\dim h_{0}(C_{2})=1,
\]
and
\[
h_{0}(C_{7})=\operatorname{span}\{(0,0,0,0,1,7)\},\qquad
\dim h_{0}(C_{7})=1.
\]
Since $\dim V=2$, the first hull is neither $0$ nor $V$.  For non-separability
of $C_{2}$, let $\pi_{2}$ project onto the last two profile blocks.  Direct
projection and row-reduction give
\[
\pi_{1}(C_{2})=\operatorname{span}\{(1,0),(0,1)\},\qquad
\pi_{2}(C_{2})=\operatorname{span}\{(0,0,1,0),(0,0,0,1)\}.
\]
Hence $\dim\pi_{1}(C_{2})=\dim\pi_{2}(C_{2})=2$, so their product has
dimension $4$, whereas $\dim C_{2}=3$; therefore
$C_{2}\ne\pi_{1}(C_{2})\times\pi_{2}(C_{2})$.
Finally, here $\nu=3^{-1}=6$.  For the first hull,
\[
T_{3}(0,0,0,0,1,8)=(0,0,0,0,7,1)
=7(0,0,0,0,1,8),
\]
so $T_{\lambda}$ preserves $h_{0}(C_{1})$, whereas
\[
T_{6}(0,0,0,0,1,8)=(0,0,0,0,5,1)
\]
is not a scalar multiple of $(0,0,0,0,1,8)$, so $T_{\nu}$ does not preserve
it.  For the reverse witness,
\[
T_{3}(0,0,0,0,1,7)=(0,0,0,0,4,1)
\]
is not a scalar multiple of $(0,0,0,0,1,7)$, while
\[
T_{6}(0,0,0,0,1,7)=(0,0,0,0,8,1)
=8(0,0,0,0,1,7).
\]
Thus the reverse one-sided invariance also fails.  These are direct
computations from the displayed generators; \texttt{verify\_all.py}, section
F, is used only as a cross-check.  No dichotomy or invariance statement is
asserted for Regime C here; the separate witness in
Remark~\ref{rem:criteria-status} is outside this proposition.
\end{proof}
```
### Criteria-status remark (`rem:criteria-status`)

#### Before

```tex
\begin{remark}[status, scope, and open points of Section~\ref{sec:duality}]\label{rem:criteria-status}
The criteria (a)--(c) are elementary consequences of
Theorems~\ref{thm:radical} and~\ref{thm:dim} and of nondegeneracy; they are
presented as criteria, not as deep new theorems.  The closed form (d) is
stated and proved in the coupling-inclusive form above; no claim is made
that $W$ is an $S$-submodule, and no clause beyond those displayed is
asserted.  Outside Regime A, general nonexistence is not claimed; it is proved in
Corollary~\ref{cor:regimeA}(c) and for the rank-one free family
($\dim_{\F}g\cdot S\le n<3n/2$).  In contrast, over $\F_{4}$, with $n=2$,
$\lambda=1$, the code with profile basis
\[
(1,1,0,0,0,0),\quad(0,0,1,1,0,0),\quad(0,0,0,0,1,1)
\]
has $\Gamma=0$ and $k=3=3n/2$ for both $\kappa=0,1$, and its shift fixes every
generator.  It is therefore a self-dual $\lambda$-QT code by (c), and Regime C
is nonempty because $x^{2}-1=(x-1)^{2}$ in characteristic two.  General
nonexistence outside Regime A is thus false.  Regime B is not assessed, and no
classification of self-dual codes in Regime C is claimed.
\end{remark}
```
#### After

```tex
\begin{remark}[status, scope, and open points of Section~\ref{sec:duality}]\label{rem:criteria-status}
The criteria (a)--(c) are elementary consequences of
Theorems~\ref{thm:radical} and~\ref{thm:dim} and of nondegeneracy; they are
presented as criteria, not as deep new theorems.  The closed form (d) is
stated and proved in the coupling-inclusive form above; no claim is made
that $W$ is an $S$-submodule, and no clause beyond those displayed is
asserted.  In Regime A, general nonexistence is proved in
Corollary~\ref{cor:regimeA}(c), and for the rank-one free family
($\dim_{\F}g\cdot S\le n<3n/2$) by the same dimension obstruction; outside
Regime A no general nonexistence is claimed, and the Regime-C self-dual
witness displayed below shows that such a general statement would be false.  In contrast, over $\F_{4}$, with $n=2$,
$\lambda=1$, the code with profile basis
\[
(1,1,0,0,0,0),\quad(0,0,1,1,0,0),\quad(0,0,0,0,1,1)
\]
has $\Gamma=0$ and $k=3=3n/2$ for both $\kappa=0,1$, and its shift fixes every
generator.  It is therefore a self-dual $\lambda$-QT code by (c), and Regime C
is nonempty because $x^{2}-1=(x-1)^{2}$ in characteristic two.  General
nonexistence outside Regime A is thus false.  Regime B is not assessed, and no
classification of self-dual codes in Regime C is claimed.
\end{remark}
```
### Slot-convention raw passage

#### Before

```tex
\medskip\noindent\textbf{Remark (slot convention in \eqref{eq:radical}).}
In Definition~\ref{def:pairing} the automorphism $\sigma$ acts on the right
slot, so membership in $C^{\perp_{\kappa}}$ is tested as
$\langle c,x\rangle_{\kappa}=0$ for all $c\in C$: the hull element occupies
the right slot.  Accordingly $\operatorname{Rad}\Phi C$ is the right
radical $\bigcap_{i}\{z\in\Phi C:\varphi_{i}(\Phi C,z)=0\}$, and the third
expression of \eqref{eq:radical} places the hull element in the right slot.
If $\sigma^{2}=\mathrm{id}$ -- equivalently $m\mid 2\kappa$, in particular
$\kappa=0$ -- then $(\varphi_{i}(u,v))^{\sigma}=\varphi_{i}(v,u)$ for all
$u,v\in\F^{3n}$, the two slots may be exchanged, and \eqref{eq:radical} reads
in either slot order; this covers $\kappa=0$, every worked example of this
paper, and the whole of Section~\ref{sec:eaqecc}.  For $\sigma^{2}\ne\mathrm{id}$
the two slot orders define different sets in general (an explicit example is
recorded in the audit material accompanying this paper), and only the
right-slot forms above are correct.


```
#### After

```tex
\medskip\noindent\textbf{Remark (slot convention in \eqref{eq:radical}).}
In Definition~\ref{def:pairing} the automorphism $\sigma$ acts on the right
slot, so membership in $C^{\perp_{\kappa}}$ is tested as
$\langle c,x\rangle_{\kappa}=0$ for all $c\in C$: the hull element occupies
the right slot.  Accordingly $\operatorname{Rad}\Phi C$ is the right
radical $\bigcap_{i}\{z\in\Phi C:\varphi_{i}(\Phi C,z)=0\}$, and the third
expression of \eqref{eq:radical} places the hull element in the right slot.
If $\sigma^{2}=\mathrm{id}$ -- equivalently $m\mid 2\kappa$, in particular
$\kappa=0$ -- then $(\varphi_{i}(u,v))^{\sigma}=\varphi_{i}(v,u)$ for all
$u,v\in\F^{3n}$, the two slots may be exchanged, and \eqref{eq:radical} reads
in either slot order; this covers $\kappa=0$, every worked example of this
paper, and the whole of Section~\ref{sec:eaqecc}.  For $\sigma^{2}\ne\mathrm{id}$
the two slot orders must be distinguished, and only the right-slot forms above
are correct.


```
### Definition `def:hull` (additional softening approved in this phase)

#### Before

```tex
\begin{definition}[hull, the subspace $V$, Gram matrix]\label{def:hull}
Let $C\subseteq M$ be $\F$-linear with profile basis $\{b_{a}\}_{a=1}^{k}$
of $\Phi(C)$.  The \emph{$\kappa$-Galois hull} is
$h_{\kappa}(C)=C\cap C^{\perp_{\kappa}}$; put
$V=\{(0\mid v\beta):\beta\in\F^{n}\}$, so $\dim_{\F}V=n$.  The Gram matrices
$\Gamma_{i}=(\varphi_{i}(b_{a},b_{b}))_{a,b}$ ($i=1,2,3$) and the stacked matrix
\begin{equation}\label{eq:Gamma}
\Gamma=(\Gamma_{1}\mid\Gamma_{2}\mid\Gamma_{3})
\end{equation}
of size $k\times 3k$ (horizontal concatenation) are attached to the three
forms on $\Phi(C)$.  The vertical $3k\times k$ stacking of the same blocks is
$\widetilde{\Gamma}^{\mathsf T}$ in the notation of Theorem~\ref{thm:dim}, so
its rank is $\rank_{\F}(\widetilde{\Gamma})$; this need not agree with
$\rank_{\F}(\Gamma)$ when $\sigma^{2}\ne\mathrm{id}$ (an explicit example
with $\rank_{\F}(\Gamma)\ne\rank_{\F}(\widetilde{\Gamma})$ is recorded in
the audit material accompanying this paper), while for
$\sigma^{2}=\mathrm{id}$ the two ranks agree by Theorem~\ref{thm:dim}.  Every
dimension statement below is phrased in terms of $\widetilde{\Gamma}$, whose
definition is fixed in Theorem~\ref{thm:dim}, so no choice of stacking
enters.  \end{definition}
```
#### After

```tex
\begin{definition}[hull, the subspace $V$, Gram matrix]\label{def:hull}
Let $C\subseteq M$ be $\F$-linear with profile basis $\{b_{a}\}_{a=1}^{k}$
of $\Phi(C)$.  The \emph{$\kappa$-Galois hull} is
$h_{\kappa}(C)=C\cap C^{\perp_{\kappa}}$; put
$V=\{(0\mid v\beta):\beta\in\F^{n}\}$, so $\dim_{\F}V=n$.  The Gram matrices
$\Gamma_{i}=(\varphi_{i}(b_{a},b_{b}))_{a,b}$ ($i=1,2,3$) and the stacked matrix
\begin{equation}\label{eq:Gamma}
\Gamma=(\Gamma_{1}\mid\Gamma_{2}\mid\Gamma_{3})
\end{equation}
of size $k\times 3k$ (horizontal concatenation) are attached to the three
forms on $\Phi(C)$.  The vertical $3k\times k$ stacking of the same blocks is
$\widetilde{\Gamma}^{\mathsf T}$ in the notation of Theorem~\ref{thm:dim}, so
its rank is $\rank_{\F}(\widetilde{\Gamma})$; when $\sigma^{2}\ne\mathrm{id}$
the two matrix stackings must be distinguished, while for
$\sigma^{2}=\mathrm{id}$ the two ranks agree by Theorem~\ref{thm:dim}.  Every
dimension statement below is phrased in terms of $\widetilde{\Gamma}$, whose
definition is fixed in Theorem~\ref{thm:dim}, so no choice of stacking
enters.  \end{definition}
```
## 2. Independent Phase G numerical reproduction

Command: `python3 -B examples/phaseG/phaseG_proof.py`.  This script is self-contained and does not import `verify_all.py` or Phase F.  Its output and `phaseG_results.json` are retained beside the script.

```text
PHASE_G_INDEPENDENT_PROOF=PASS
FIELD=F9; encoding=a+3b; n=2; lambda=3; kappa=0; nu=6
MODULUS_ROOTS=[5, 7]
IDEMPOTENTS: e1^2=e1; e2^2=e2; e1+e2=1; e1*e2=0
X_E1=(5,2)=7*e1; X_E2=(7,2)=5*e2
C1_BASIS={(0,0,0,0,1,8)}; k=1
C1_RIGHT_DUAL_BASIS={(1,0,0,0,0,0), (0,1,0,0,0,0), (0,0,4,1,0,0), (0,0,0,0,1,0), (0,0,0,0,0,1)}; dim=5
C1_HULL_BASIS={(0,0,0,0,1,8)}; dim=1
C1_SHIFTS: T_lambda: image=(0,0,0,0,7,1), scalar=7, invariant=True; T_nu: image=(0,0,0,0,5,1), scalar=None, invariant=False
C2_BASIS={(1,0,0,0,0,8), (0,1,0,0,0,1), (0,0,0,0,1,4)}; k=3
C2_RIGHT_DUAL_BASIS={(0,0,0,0,1,0), (0,0,0,0,0,1)}; dim=2
C2_HULL_BASIS={(0,0,0,0,1,4)}; dim=1
C2_SHIFTS: T_lambda: image=(0,0,0,0,5,1), scalar=5, invariant=True; T_nu: image=(0,0,0,0,7,1), scalar=None, invariant=False
C7_BASIS={(1,0,0,0,0,0), (0,1,0,0,0,0), (0,0,1,4,0,0), (0,0,0,0,1,0), (0,0,0,0,0,1)}; k=5
C7_RIGHT_DUAL_BASIS={(0,0,0,0,8,1)}; dim=1
C7_HULL_BASIS={(0,0,0,0,1,7)}; dim=1
C7_SHIFTS: T_lambda: image=(0,0,0,0,4,1), scalar=None, invariant=False; T_nu: image=(0,0,0,0,8,1), scalar=8, invariant=True
C1_HULL_EQUALS_C1=True; dim_V=2
C2_HULL_EQUALS_V_E2_S=True
C2_NONSEPARABLE=True; k=3; dim_pi1=2; dim_pi2=2; dim_projection_product=4
REGIME_C_FACTOR=x^2-1=(x-1)^2 in characteristic 2
REGIME_C_KAPPA_0: k=3; dim_dual=3; dim_hull=3; Gamma_zero=True; 2k=3n=True; fixed=True; selfdual_right=True; selfdual_left=True
REGIME_C_KAPPA_1: k=3; dim_dual=3; dim_hull=3; Gamma_zero=True; 2k=3n=True; fixed=True; selfdual_right=True; selfdual_left=True
RESULT_JSON=/home/user/Skew-Twist/examples/phaseG/phaseG_results.json
```
## 3. Full reproduction, archive, and protected checks

Command: `python3 -B reproduce_all.py`.

```text
Python version: 3.11.2 (main, Apr  8 2026, 01:58:00) [GCC 12.2.0]
Entry point: reproduce_all.py (Python standard library only)
verify_all.py: PASS; exit=0; seconds=7.389; checks=36/36; fail=0
Phase A verifier (35 rows): PASS; exit=0; seconds=6.030; rows=35/35; fail=0
Phase A table generator: PASS; exit=0; seconds=0.025; printed_cases=25; verification_rows=35
manuscript assembler: PASS; exit=0; seconds=0.026; labels=54; refs/citations=clean
Tables 1-6 CSV check: PASS; exit=0; seconds=0.026; tables=6/6; rows=25; row_instances=75; cells=525; generator_coefficients=216; fail=0
Phase 5.2 regression: PASS; exit=0; seconds=1.309; script-level PASS/FAIL=1/0; independent assertions completed
Phase 10 quotient regression: PASS; exit=0; seconds=0.018; subspaces=23/23; fail=0
flat source ZIP TeX freshness: PASS; exit=0; seconds=0.002; archive_structure=PASS; archived_TeX_byte_identity=PASS

FINAL PASS/FAIL SUMMARY
verify_all.py: PASS — checks=36/36; fail=0
Phase A verifier (35 rows): PASS — rows=35/35; fail=0
Phase A table generator: PASS — printed_cases=25; verification_rows=35
manuscript assembler: PASS — labels=54; refs/citations=clean
Tables 1-6 CSV check: PASS — tables=6/6; rows=25; row_instances=75; cells=525; generator_coefficients=216; fail=0
Phase 5.2 regression: PASS — script-level PASS/FAIL=1/0; independent assertions completed
Phase 10 quotient regression: PASS — subspaces=23/23; fail=0
flat source ZIP TeX freshness: PASS — archive_structure=PASS; archived_TeX_byte_identity=PASS
SCRIPTS_PASS=8 SCRIPTS_FAIL=0
TOTAL_RUNTIME_SECONDS=14.827
```
Flat-source refresh: `python3 -B examples/phaseG/phaseG_flat_source.py`.

```text
FLAT_SOURCE_MEMBERS=elsarticle-num.bst,elsarticle.cls,main_research_paper.tex
FLAT_SOURCE_TEX_BYTE_IDENTITY=PASS
FLAT_SOURCE_TEX_SHA256=790f29f6b4035634b2108c5a544d777f15d94322349a550c0030eefdbbe92a65
FLAT_SOURCE_ZIP_SHA256=0bf3624a26a60138d8d332cec12d07d3b18ca3a8ae2e6bbbbe7691fbefec9c15
FLAT_SOURCE_ZIP_BYTES=47508
FLAT_SOURCE_READBACK=PASS
```
Protected check: `python3 -B build/protected_block_check.py`.

```text
phaseG prop:sharp proof exception: PASS (statement unchanged)
phaseG criteria-sentence exception: PASS
phaseG slot-order passage: PASS (only authorized sentence changed)
phaseG def:hull passage: PASS (only authorized sentence changed)
phaseG audit-material removal: PASS
theorem: baseline=4 current=4 byte_identity=PASS mismatches=[]
proposition: baseline=8 current=8 byte_identity=PASS mismatches=[]
lemma: baseline=6 current=6 byte_identity=PASS mismatches=[]
proof: baseline=21 current=21 byte_identity=PASS mismatches=[]
remark: baseline=6 current=6 byte_identity=PASS mismatches=[]
example: baseline=2 current=2 byte_identity=PASS mismatches=[]
PROTECTED_BLOCK_AUDIT=PASS
```
Legacy-baseline protected check: `python3 -B build/protected_block_check.py d001985c702125590d320f305596cf3a07aa5a95`.

```text
phaseG prop:sharp proof exception: PASS (statement unchanged)
phaseG criteria-sentence exception: PASS
phaseG slot-order passage: PASS (only authorized sentence changed)
phaseG def:hull passage: PASS (only authorized sentence changed)
phaseG audit-material removal: PASS
theorem: baseline=4 current=4 byte_identity=PASS mismatches=[]
proposition: baseline=8 current=8 byte_identity=PASS mismatches=[]
lemma: baseline=6 current=6 byte_identity=PASS mismatches=[]
proof: baseline=21 current=21 byte_identity=PASS mismatches=[]
remark: baseline=6 current=6 byte_identity=PASS mismatches=[]
example: baseline=2 current=2 byte_identity=PASS mismatches=[]
PROTECTED_BLOCK_AUDIT=PASS
```
Negative mutation tests for a protected lemma, another proof, the slot passage, and the criteria sentence were all rejected with `PROTECTED_BLOCK_AUDIT=FAIL`.

## 4. Bibliography scope

Applied only in the loaded bibliography string in `build/assemble.py`, with exact single-occurrence guards:

- `Cao2021`: `B. Cao` corrected to `M. Cao`; journal metadata retained.
- `TakiEldinTwoSided`: journal title *Two-sided Galois duals of multi-twisted codes*, Journal of Applied Mathematics and Computing 69(4) (2023), 3459--3487, DOI `10.1007/s12190-023-01889-1`, with the arXiv identifier retained.
- `BhowmickEtAl`: Designs, Codes and Cryptography 88(5) (2020), 825--840, DOI `10.1007/s10623-019-00713-x`, with the arXiv identifier retained.

`build/bib.tex` was not edited.  The ShuklaArXiv2026 author list, both Galindo entries, and Sok2021 were not edited.

## 5. Open author decisions

- **ShuklaArXiv2026:** the four-author entry remains unchanged.  The Phase E flag concerning the five-author v2 rendering, including Vipul Mishra, and the choice of version remain open.
- **Galindo entries:** `GalindoHernandoMatsumotoRuano` and `GHR2021` remain unchanged.  Inspection of correction DOI `10.1007/s11128-021-03066-4` and its content remains open.
- **Sok2021:** the entry remains unchanged.  The administrative text-overlap note concerning arXiv:2101.06461 remains uninvestigated and open; it is not treated as a priority or misconduct claim.

## 6. Honest unverified items and identity

- No explicit `sigma^2 != id` example over F8/F9 is asserted.  The two audit-material passages were softened instead; no q=8/9 and kappa example is claimed without code verification.
- Native local `pdflatex`, `pdfinfo`, and `pdftotext` were unavailable.  The legacy JavaScript worker diagnostic had font errors and was not accepted as valid PDF evidence.  No valid local PDF compilation, page-count, PDF-text, or rendered-page inspection is claimed.  The exact-commit hosted build and release metadata are separate external evidence; human rendered-page review remains open.
- The external bibliography audit retains its Phase E access limitations.  Only the three authorized metadata corrections were applied; no new full-text verification claim is made.
- This single-commit report does not embed a self-referential final commit hash or final release hashes.  The commit identity and PDF/ZIP SHA-256 values are recorded in the single release metadata and final delivery.

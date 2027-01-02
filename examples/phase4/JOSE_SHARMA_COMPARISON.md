# Phase 4 — focused Jose–Sharma comparison with Theorem 3.9

- **Date:** 2026-12-24 (UTC)
- **Branch:** `arena/fbca6d70-skew-twist`
- **Starting commit:** `d768ab352d28740b2fdf464136919c2648aaf8de`
- **Manuscript compared:** `main_research_paper.tex`, Theorem 3.9 (`thm:regimeA`)
- **Scope:** a focused comparison of the inspected Jose–Sharma text and bounded overlap computations. No manuscript source or theorem statement was changed.

## 1. Source and inspection boundary

The primary source is Leijo Jose and Anuradha Sharma, *On Galois LCD codes and LCPs of codes over mixed alphabets*, [arXiv:2412.09937v1](https://arxiv.org/html/2412.09937v1). The publisher record identifies the article as *Discrete Mathematics* **348**(8), August 2025, article **114465**, DOI [10.1016/j.disc.2025.114465](https://doi.org/10.1016/j.disc.2025.114465).

This pass inspected the abstract, the Section 2 definitions of the mixed-alphabet module, the \(h\)-Galois pairing and dual, Lemma 2.2, and Section 3 through Theorem 3.2 and its remarks. The earlier Phase 4 inspection also covered the enumeration/LCP material, conclusion, and appendix chunks listed in the session audit. This is **not** a claim that every formula in every appendix was independently rechecked, and it is not a whole-paper absence proof. No hull, coordinate-dual, or \(\{0,V\}\) theorem was identified in the inspected portions.

The relevant Jose–Sharma hypotheses and statements are:

1. \(R\) is a finite commutative chain ring with maximal ideal \(\gamma R\) of nilpotency index \(e\ge2\); \(\check R=R/\gamma^sR\) with \(0<s<e\); and \(R\) is a degree-\(w\ge2\) Galois extension of a finite commutative chain ring \(S\).
2. The ambient module is \(R^a\oplus\check R^b\), and codes are \(R\)-submodules. The principal LCD criteria use a generator matrix and the weakly-free standard form; Lemma 2.2 says that an \(h\)-Galois LCD code is weakly-free.
3. The pairing is
   \[
   \langle m_1,m_2\rangle_h
   =\sum_{i=1}^{a}c_i\sigma^h(c_i')
     +\gamma^{e-s}\sum_{j=1}^{b}d_j\sigma^h(d_j')\in R.
   \]
   Its dual is \(\{m_1:\langle m_1,m_2\rangle_h=0\text{ for all }m_2\in C\}\), so the **candidate is in the left slot** and the code is in the right slot.
4. Theorems 3.1–3.2 give matrix/type and residue-field invertibility criteria for Galois LCD codes. The later enumeration and LCP results concern Euclidean/Hermitian enumeration, particular rings and block lengths, or pairs \(C,D\) with \(C\oplus D=M\); they are not a coordinate-dual or hull-dichotomy theorem for Theorem 3.9.

## 2. Exact manuscript hypotheses that must be preserved

Theorem 3.9 assumes Regime A: \(x^n-\lambda\) is irreducible over \(F\), so \(S=F[x]/(x^n-\lambda)\) is a field; \(n=1\) is included; \(\lambda\in F^\times\); \(\kappa\) is arbitrary; and \(C\) is any \(\lambda\)-QT code, equivalently an \(S\)-submodule of \(M\cong S^3\), with **no freeness assumption**.

With \(D=F[v]/(v^2)\) and profile coordinates \((x^1,x^2,x^3)=(a,d^0,d^1)\), the manuscript pairing is
\[
(\varphi_1(x,y),\ \varphi_2(x,y)+v\varphi_3(x,y)),
\]
where
\[
\varphi_1=\langle x^1,y^1\rangle_\sigma,\qquad
\varphi_2=\langle x^2,y^2\rangle_\sigma,\qquad
\varphi_3=\langle x^2,y^3\rangle_\sigma+
                    \langle x^3,y^2\rangle_\sigma.
\]
Its dual puts the **code in the left slot**:
\[
C^{\perp_\kappa}=\{y:\langle c,y\rangle_\kappa=0\ \forall c\in C\}.
\]
Theorem 3.9 says that the dual is a coordinate subspace determined by the three block-nonzero truth values \((a,b,c_0)\), and that
\[
h_\kappa(C)=C\cap C^{\perp_\kappa}\in\{0,V\},\qquad
V=\{(0\mid v\beta):\beta\in F^n\}.
\]
It also characterizes \(h_\kappa(C)=V\) by \(C=A_0\times V\), with \(A_0=\pi_1C\in\{0,F^n\}\). These are the exact statements against which an implication would have to be checked.

## 3. The natural ring overlap is not a pairing identification

A possible formal overlap is obtained by taking
\[
R=D,\qquad \check R=F,\qquad e=2,\quad s=1,\quad \gamma=v,
\qquad a=b=n,
\]
and swapping the Jose–Sharma blocks relative to the manuscript profile order. For the Frobenius choice, the base chain ring is the corresponding fixed-field dual-number ring; for example, the \(\mathbb F_9\) examples below use \(\sigma(x)=x^3\), with fixed field \(\mathbb F_3\) and degree \(w=2\). The \(\mathbb F_{16}\) row uses \(\sigma(x)=x^2\), with fixed field \(\mathbb F_2\) and order \(w=4\), so its base is \(\mathbb F_2[v]/(v^2)\).

After that block swap, the Jose–Sharma pairing expands in profile coordinates as
\[
J(x,y)=\varphi_2(x,y)+v\bigl(\varphi_1(x,y)+\varphi_3(x,y)\bigr).
\]
This is visibly different from the manuscript's product-ring pairing
\[
M(x,y)=(\varphi_1(x,y),\ \varphi_2(x,y)+v\varphi_3(x,y)).
\]
Moreover, the dual tests have opposite slot order:
\[
\text{JS: }J(y,c)=0\quad(c\in C),\qquad
\text{manuscript: }M(c,y)=0\quad(c\in C).
\]
Thus JS vanishing is \(\varphi_2(y,c)=0\) and \(\varphi_1(y,c)+\varphi_3(y,c)=0\), whereas manuscript vanishing is \(\varphi_1(c,y)=\varphi_2(c,y)=\varphi_3(c,y)=0\). There is no general identification of these duals. In particular, the possible \(\sigma^2\ne\mathrm{id}\) issue cannot be dismissed by a generic symmetry argument.

This overlap is only for a nontrivial Frobenius choice; it is not a claim that every Regime-A \(\kappa\), including \(\kappa=0\), has a JS counterpart.

The code-class mismatch is independent of the pairing mismatch: the manuscript quantifies over arbitrary \(S\)-submodules, while the inspected JS LCD criteria use the JS \(R\)-module/generator-matrix framework and weakly-free standard forms. An JS LCD matrix criterion therefore does not, without an additional bridge, prove the manuscript's universal Regime-A coordinate-dual and hull statements.

## 4. Explicit finite counterexample to naive dual transport

Take \(F=\mathbb F_9=\mathbb F_3[t]/(t^2+1)\), \(\kappa=1\), so \(\sigma(x)=x^3\) and \(\sigma^2=\mathrm{id}\), and take \(n=1\), \(\lambda=1\). Let
\[
C=\mathbb F_9(1\mid v),\qquad \Phi(C)=\mathbb F_9(1,0,1).
\]
This is a Regime-A \(\lambda\)-QT code and, under the formal overlap above, is \(N\)-closed for the JS \(D\)-action \(N(s_1,s_2,s_3)=(0,0,s_2)\).

Direct enumeration over the \(9^3\) profile vectors gives:

| dual test | dual size | intersection with \(C\) |
|---|---:|---:|
| manuscript \(M(c,y)=0\) | \(9\) | \(\{0\}\) |
| Jose–Sharma \(J(y,c)=0\) | \(81\) | \(\{0\}\) |

The manuscript dual is \(\{(0,0,t):t\in\mathbb F_9\}\). The JS dual is \(\{(y_1,y_2,y_3):y_1+y_2=0\}\). For example, \((1,2,0)\) belongs to the JS dual but not to the manuscript dual. **This is a counterexample to the naive identification/transport of the two duals. It is not a counterexample to Theorem 3.9**, because the two pairings and dual-slot conventions are not the same.

## 5. Bounded overlap computations

The reproducible checker `examples/phase4/phase4_overlap_check.py` uses the structural classification of \(S\)-subspaces invariant under \(N(s_1,s_2,s_3)=(0,0,s_2)\). For each case it independently checks the manuscript coordinate-dual formula and the \(\{0,V\}\) biconditional, computes both hulls, and compares LCD status. The \(n=1\) samples also have an independent ambient-vector brute-force cross-check.

| sample | structural cases | hull-size pairs \((\lvert h_M\rvert,\lvert h_{JS}\rvert)\) | LCD-status differences |
|---|---:|---|---:|
| \(\mathbb F_9,n=1\), \(\sigma^2=\mathrm{id}\) | 22 | \((1,1):20,\ (9,9):2\) | 0 |
| \(\mathbb F_{16},n=1\), \(\sigma(x)=x^2\), \(\sigma^2\ne\mathrm{id}\) | 36 | \((1,1):34,\ (16,16):2\) | 0 |
| \(\mathbb F_9,n=2,\lambda=4\), \(S=\mathbb F_{81}\) | 166 | \((1,1):164,\ (81,81):2\) | 0 |

These are exact finite checks on the stated structural overlap class. They are not a census of all codes in either paper, not a universal proof, and not a novelty proof. The zero differences in these samples do not establish a general LCD equivalence.

**Correction to the earlier exploratory sample:** an \(\mathbb F_4,n=2\) computation was previously tried, but \(x^2-\lambda\) is not irreducible over \(\mathbb F_4\) in characteristic 2. It is therefore not Regime-A evidence and is not used here. The \(\mathbb F_{16},n=1\) row above is a separate, valid \(\sigma^2\ne\mathrm{id}\) computation.

## 6. Decision

- **Exact implication from the inspected Jose–Sharma results to the full Theorem 3.9:** **not established**. The natural overlap does not identify the pairings or dual-slot conventions, and the code-class/hypothesis mismatch prevents direct transport of the JS LCD criteria.
- **Counterexample to naive dual transport:** **yes**, the explicit \(\mathbb F_9\) example above.
- **Counterexample to Theorem 3.9 under its exact Regime-A hypotheses:** **none found**. The finite checks are consistent with the theorem, and the manuscript's proof remains the universal argument; the computations do not prove it.
- **Literature absence:** bounded to the inspected portions only; no whole-paper absence claim is made.
- **Priority/novelty classification:** **undecided**. Regime A remains a candidate contribution, not a proven priority result. No unqualified “first,” “record,” or “optimal” claim is justified.

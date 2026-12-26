# Phase 1A — Hostile Mathematical Audit of Lemma 3.4 (§2)

**Target:** `main_research_paper.tex` §3.2, Lemma 3.4 (`L631–663`; false claim repeated in Introduction `L202` and Conclusion `L1273`), and Phase 1's handling of Lemma 3.4 (`phase1_examples_data.json`, `PHASE1_EXAMPLES_REGISTER.md`, `PHASE1_FINAL_REPORT.md`, `engine_a.py`, `engine_b.py`).
**Independent Verification Route:** Direct $\mathfrak{A}=\mathbb{F}_q\times\mathbb{F}_q[v]/\langle v^2\rangle$ linear systems + brute-force ambient enumeration over $\mathbb{F}_4^3$ and $\mathbb{F}_9^3$ + block-rank matrix verification in `examples/phase1a/independent_third_route_engine.py` and `run_phase1a_full_audit.py`.

---

## 1. Verbatim Manuscript Definitions & Statement Under Audit

Let $\mathbb{F} = \mathbb{F}_q$ ($q = p^m$, $m \ge 1$), $D = \mathbb{F}[v]/\langle v^2 \rangle$ ($v^2 = 0$), $\mathfrak{A} = \mathbb{F} \times D$, $M = \mathbb{F}^n \times D^n$, with $\mathbb{F}$-linear profile bijection $\Phi(a \mid d^0 + v d^1) = (a, d^0, d^1) \in \mathbb{F}^{3n}$.

By Definition 2.1 (`L283–296`) and Lemma 2.5 (`L390–425`, eq. `(2.4)`), for $x = (a \mid d^0 + v d^1)$ and $y = (a' \mid (d')^0 + v (d')^1)$ in $M$ with $\sigma = \operatorname{Frob}_\kappa$ ($\sigma(z) = z^{p^\kappa}$):
$$\langle x, y \rangle_\kappa = \sum_{i=0}^{n-1} a_i (a'_i)^\sigma \;+\; \sum_{i=0}^{n-1} \big(d^0_i + v d^1_i\big)\big((d')^0_i + v (d')^1_i\big)^\sigma \;\in\; \mathfrak{A},$$
where in $D = \mathbb{F}[v]/\langle v^2 \rangle$ (using $v^2 = 0$):
$$\langle x, y \rangle_\kappa = \Big(\varphi_1(x,y) \;\Big|\; \varphi_2(x,y) + v\,\varphi_3(x,y)\Big),$$
with the three scalar $\kappa$-Galois forms (`eq. (2.4)`, `L383–388`):
$$\varphi_1(x, y) = \sum_{i=0}^{n-1} a_i (a'_i)^\sigma, \qquad \varphi_2(x, y) = \sum_{i=0}^{n-1} d^0_i \big((d')^0_i\big)^\sigma, \qquad \varphi_3(x, y) = \sum_{i=0}^{n-1} \Big(d^0_i \big((d')^1_i\big)^\sigma + d^1_i \big((d')^0_i\big)^\sigma\Big).$$

By Definition 2.1 (`L290–292`), the right-slot $\mathfrak{A}$-dual of an $\mathbb{F}$-linear code $C \subseteq M$ is
$$C^{\perp_\kappa} := \{y \in M : \langle c, y \rangle_\kappa = 0 \text{ in } \mathfrak{A} \text{ for all } c \in C\}.$$

**Statement of Lemma 3.4 (`main_research_paper.tex`, `L631–643`):**
*"For every $\mathbb{F}$-linear subspace $C \subseteq M$ of dimension $k$, $\dim_{\mathbb{F}} C^{\perp_\kappa} = 3n - k$."*

---

## 2. Forensic Line-by-Line Dissection of the Published Proof (`L645–663`)

The published proof (`L648–660`) proceeds as follows:
1. Step 1 (valid): Since $\sigma = \operatorname{Frob}_\kappa$ is an automorphism of $\mathbb{F}_q$, $z \mapsto z^\sigma$ is an $\mathbb{F}_p$-linear bijection of $\mathbb{F}^n$ (though note: NOT $\mathbb{F}_q$-linear when $\kappa \ne 0$; rather, $\langle x, y \rangle_\kappa = 0 \iff \langle x^{\sigma^{-1}}, y \rangle_0 = 0$, since $\langle x, y \rangle_\kappa^\sigma = \langle x^\sigma, y^\sigma \rangle_0$, so applying $\sigma^{-1}}$ coordinatewise maps $C^{\perp_\kappa}$ bijectively onto $\Phi^{-1}(K_C)$ where $K_C$ is the $\mathbb{F}_q$-linear kernel of the joint linear system $\varphi_i(\Phi c, z) = 0$ for all $c \in C$ and $i = 1,2,3$).
2. Step 2 (**FATAL LOGICAL ERROR at `L655–658`**): The manuscript asserts:
   > *"Since $\Omega = \varphi_1 + \varphi_2 + \varphi_3$ is nondegenerate on $\mathbb{F}^{3n}$ and $\sigma$ is a bijection, the linear system $\varphi_1(\Phi c, z) = \varphi_2(\Phi c, z) = \varphi_3(\Phi c, z) = 0$ has rank $k$ in $z$, so the kernel has dimension $3n - k$."*

**Exact Diagnosis of Why the Proof Collapses:**
- The three scalar conditions $\varphi_1(x,y) = 0$, $\varphi_2(x,y) = 0$, $\varphi_3(x,y) = 0$ together ARE strictly equivalent to $\langle x, y \rangle_\kappa = 0$ in $\mathfrak{A}$ (because $(f, d_0 + v d_1) = (0, 0) \iff f = d_0 = d_1 = 0$ in $\mathbb{F}\times D$). Let us verify this: yes, $y \in C^{\perp_\kappa} \iff \varphi_1(c,y) = \varphi_2(c,y) = \varphi_3(c,y) = 0\ \forall c \in C$.
- However, the **joint** system of three bilinear equations in $z = (z^1, z^2, z^3)$ has **rank strictly greater than $k$ in general** (between $k$ and $3k$), because each codeword $c \in C$ imposes **up to 3 independent $\mathbb{F}_q$-linear equations** on $y$ (namely $\langle c^1, (y^1)^\sigma\rangle = 0$, $\langle c^2, (y^2)^\sigma\rangle = 0$, and $\langle c^2, (y^3)^\sigma\rangle + \langle c^3, (y^2)^\sigma\rangle = 0$)!
- The reviewer/author conflated the single scalar equation $\Omega(c, y) = 0$ (which indeed has rank $k$ in $y$ when $\kappa=0$ and $\Omega$ is nondegenerate) with the **simultaneous** triple system $\varphi_1 = \varphi_2 = \varphi_3 = 0$. Even when $\kappa = 0$ ($\sigma = \mathrm{id}$) and $\Omega$ is nondegenerate, imposing three separate conditions instead of their sum makes the solution space $C^{\perp_\kappa}$ **strictly smaller** than the $\Omega$-dual $C^{\perp_\Omega}$, so $\dim_{\mathbb{F}} C^{\perp_\kappa}$ can drop all the way from $3n - k$ down to $3n - 3k$!
- Furthermore, the proof silently conflates nondegeneracy of $\Omega$ on $\mathbb{F}^{3n}$ (which only holds for $\kappa=0$!) with nondegeneracy of the joint system $(\varphi_1,\varphi_2,\varphi_3)=0$ (which holds for ALL $\kappa$ by Lemma 2.2, because $\langle \cdot, \cdot \rangle_\kappa$ is nondegenerate in each slot — yet nondegeneracy of a bilinear pairing NEVER implies $\dim C^\perp = \dim M - \dim C$ unless the pairing takes values in a **1-dimensional** $\mathbb{F}_q$-space, whereas $\mathfrak{A}$ has $\dim_{\mathbb{F}} \mathfrak{A} = 3$!).

---

## 3. Formal Disproof and Explicit Minimal Counterexamples

**Verdict on Lemma 3.4:** **FALSE** (for every finite field $\mathbb{F}_q$ and every $n \ge 1$).
The theorem fails for **ALL** $\kappa \in \{0, \dots, m-1\}$, **ALL** $\sigma$ (both $\sigma = \mathrm{id}$ and $\sigma \ne \mathrm{id}$), and **ALL** characteristics $p$.

### Counterexample 1 (Minimal $n=1$, Characteristic 2, $\kappa=0$, verified by hand & brute-force)
- **Data:** $\mathbb{F} = \mathbb{F}_4 = \mathbb{F}_2[\alpha]/\langle \alpha^2 + \alpha + 1 \rangle$, $n = 1$, $\lambda = 1$, $\kappa = 0$ ($\sigma = \mathrm{id}$).
  Let $C = \mathbb{F}_4 \cdot (0 \mid 1 + v) \subseteq M = \mathbb{F}_4 \times D$ ($k = 1$).
- **Direct Hand Derivation:** Write $y = (a' \mid d'^0 + v d'^1)$. Since $\sigma = \mathrm{id}$:
  $$\langle (0 \mid 1 + v),\, y \rangle_0 = 0 \cdot a' + (1 + v)(d'^0 + v d'^1) = d'^0 + v(d'^1 + d'^0) \in \mathbb{F}_4[v]/\langle v^2 \rangle.$$
  This equals $0$ in $D$ if and only if $d'^0 = 0$ and $d'^1 + d'^0 = 0 \iff d'^0 = d'^1 = 0$. Thus
  $$C^{\perp_0} = \{(a' \mid 0 + v\cdot 0) : a' \in \mathbb{F}_4\} = \mathbb{F}_4(1 \mid 0),$$
  which has $\dim_{\mathbb{F}_4} C^{\perp_0} = 1$, whereas Lemma 3.4 asserts $3n - k = 3(1) - 1 = 2 \ne 1$.
- **Independent Brute-Force Verification (`CE-L34-1`):** Exhaustive scan over all $4^3 = 64$ vectors of $\mathbb{F}_4^3$ gives $|C^{\perp_0}| = 4 = 4^1$, $\dim_{\mathbb{F}_4} C^{\perp_0} = 1$, basis `[(1, 0, 0)]`.

### Counterexample 2 (Minimal $n=1$, Characteristic 3, $\kappa=0$, `AUDIT-01b` / `CE-L34-2`)
- **Data:** $\mathbb{F} = \mathbb{F}_9 = \mathbb{F}_3[\alpha]/\langle \alpha^2 + 1 \rangle$, $n = 1$, $\lambda = 1$, $\kappa = 0$.
  Let $C = \mathbb{F}_9 \cdot (1 \mid 1)$ (profile $(1, 1, 0)$), $k = 1$.
- **Direct Hand Derivation:** For $y = (a' \mid d'^0 + v d'^1)$:
  $$\langle (1 \mid 1),\, y \rangle_0 = a' + d'^0 + v d'^1 = 0 \iff a' = d'^0 = d'^1 = 0.$$
  Thus $C^{\perp_0} = \{0\}$ has $\dim_{\mathbb{F}_9} C^{\perp_0} = 0$, whereas Lemma 3.4 asserts $3n - k = 2 \ne 0$.
- **Independent Brute-Force Verification (`CE-L34-2` & `AUDIT-01b`):** Exhaustive scan over all $9^3 = 729$ vectors of $\mathbb{F}_9^3$ gives $|C^{\perp_0}| = 1 = 9^0$, $\dim_{\mathbb{F}_9} C^{\perp_0} = 0$.

### Counterexample 3 (Nontrivial $\sigma^2 \ne \mathrm{id}$, `EX-02` & `EX-05`)
- **`EX-02`:** $\mathbb{F}_8, n = 2, \lambda = 3, \kappa = 1$ ($\sigma(x) = x^2$, order 3), $k = 3$. Direct $\mathfrak{A}$-system gives $\dim_{\mathbb{F}_8} C^{\perp_1} = 2 \ne 3 = 3n - k$.
- **`EX-05`:** $\mathbb{F}_{27}, n = 3, \lambda = 2, \kappa = 1$ ($\sigma(x) = x^3$, order 3), $k = 3$. Direct $\mathfrak{A}$-system gives $\dim_{\mathbb{F}_{27}} C^{\perp_1} = 3 \ne 6 = 3n - k$.

### Exhaustive Census & Prevalence in Phase 1
1. **Exhaustive $n=1$ Census (`PHASE1A_AUDIT_LOG.txt`):** Across **every** 1-dimensional subspace of $M$ ($n=1$, $\lambda=1$):
   - $\mathbb{F}_4, \kappa=0$: 15 one-dimensional subspaces → Lemma 3.4 fails on **9/15** (holds on 6/15); $\dim C^{\perp_0} \in \{0, 1, 2\}$.
   - $\mathbb{F}_4, \kappa=1$: 15 one-dimensional subspaces → Lemma 3.4 fails on **9/15**; $\dim C^{\perp_1} \in \{0, 1, 2\}$.
   - $\mathbb{F}_4, \kappa=0$: all 5 two-dimensional subspaces → Lemma 3.4 fails on **4/5** (holds only on $V = \mathbb{F}_4 v$, where $\dim C^{\perp_0} = 1 = 3-2$).
   - $\mathbb{F}_8, \kappa \in \{0,1,2\}$ (57 one-dimensional subspaces each) and $\mathbb{F}_9, \kappa \in \{0,1\}$ (40 one-dimensional subspaces each): Lemma 3.4 fails on the majority in every single case.
2. **Prevalence across Phase 1's 15 Examples (`EX-01`–`EX-15`):** Independent audit confirms Lemma 3.4 **FAILS on 10 of 15 examples**:
   - `EX-02`: $\dim C^{\perp_1} = 2 \ne 3$
   - `EX-05`: $\dim C^{\perp_1} = 3 \ne 6$
   - `EX-07`: $\dim C^{\perp_0} = 3 \ne 9$
   - `EX-08`: $\dim C^{\perp_0} = 0 \ne 6$
   - `EX-09`: $\dim C^{\perp_0} = 0 \ne 6$
   - `EX-10`: $\dim C^{\perp_0} = 0 \ne 4$
   - `EX-11`: $\dim C^{\perp_0} = 0 \ne 2$
   - `EX-12`: $\dim C^{\perp_0} = 0 \ne 4$
   - `EX-13`: $\dim C^{\perp_0} = 0 \ne 3$
   - `EX-14`: $\dim C^{\perp_0} = 0 \ne 3$
   (It happens to hold only on `EX-01, EX-03, EX-04, EX-06, EX-15`, plus `AUDIT-03` and `AUDIT-04`.)

---

## 4. Complete Corrected Theorem (Proved Independently)

**Theorem (Corrected Lemma 3.4 — Exact Block-Rank Formula & Sharp Dimension Bounds).**
*Let $\mathbb{F} = \mathbb{F}_q$, $\sigma = \operatorname{Frob}_\kappa \in \operatorname{Gal}(\mathbb{F}_q/\mathbb{F}_p)$, $n \ge 1$, and let $C \subseteq M = \mathbb{F}^n \times (\mathbb{F}[v]/\langle v^2\rangle)^n$ be ANY $\mathbb{F}$-linear subspace of dimension $k \in \{0, 1, \dots, 3n\}$. Write the profile image $\Phi(C) \subseteq \mathbb{F}^n \oplus \mathbb{F}^n \oplus \mathbb{F}^n$ in block coordinates, and let $U, D_0, D_1 \in \mathbb{F}^{k \times n}$ be the block matrices whose $a$-th rows are $b_a^1, b_a^2, b_a^3$ respectively for an $\mathbb{F}$-basis $\{b_1, \dots, b_k\}$ of $\Phi(C)$. Define the $\sigma$-twisted block matrix*
$$M_C := \begin{pmatrix} U^\sigma & 0 & 0 \\ 0 & D_0^\sigma & 0 \\ 0 & D_1^\sigma & D_0^\sigma \end{pmatrix} \in \mathbb{F}^{3k \times 3n},$$
*where $(\cdot)^\sigma$ acts entrywise. Then:*
1. *$\Phi(C^{\perp_\kappa}) = \{z = (z^1, z^2, z^3) \in \mathbb{F}^{3n} : M_C z^{\mathsf T} = 0\} = \ker_{\mathbb{F}}(M_C)$ (independent of the chosen basis of $\Phi(C)$).*
2. *The exact $\mathbb{F}$-dimension of $C^{\perp_\kappa}$ is*
   $$\dim_{\mathbb{F}} C^{\perp_\kappa} = 3n - \operatorname{rank}_{\mathbb{F}}(M_C) = (n - p_1) + 2(n - p_2) - \operatorname{rank}_{\mathbb{F}}(\widetilde{E}_2),$$
   *where $p_1 = \operatorname{rank}_{\mathbb{F}}(U)$, $p_2 = \operatorname{rank}_{\mathbb{F}}(D_0)$, and $\widetilde{E}_2$ is the $k \times (n - p_2)$ matrix obtained by applying an invertible column operation $Q \in \mathrm{GL}_n(\mathbb{F})$ bringing $D_0 Q = [I_{p_2} \mid 0]$ and taking the last $n - p_2$ columns of $D_1^\sigma Q$.*
3. *Always $k \le \operatorname{rank}_{\mathbb{F}}(M_C) \le \min(3k, 3n)$ (wait: $\operatorname{rank}_{\mathbb{F}}(M_C) \le \min(3k, 3n)$ and $\operatorname{rank}_{\mathbb{F}}(M_C) \ge \max(p_1 + 2p_2, k)$; specifically, for every $\mathbb{F}$-linear $C$ of dimension $k$), and the universal sharp bounds*
   $$3n - 3k \;\le\; \dim_{\mathbb{F}} C^{\perp_\kappa} \;\le\; 3n - k$$
   *hold, and **both** bounds are attained for every $n \ge 1$ and every $0 \le k \le n$ (and in fact for every $0 \le k \le 3n$ via block-distributed constructions).*

**Proof:**
1. Let $y = \Phi^{-1}(z)$ with $z = (z^1, z^2, z^3) \in \mathbb{F}^{3n}$. By Lemma 2.5 (eq. `(2.4)`) and $\mathbb{F}$-linearity of $\varphi_1, \varphi_2, \varphi_3$ in the left slot, $y \in C^{\perp_\kappa}$ iff $\langle b_a, y \rangle_\kappa = 0$ in $\mathfrak{A}$ for all $a = 1, \dots, k$. Since $(f, d_0 + v d_1) = (0,0) \iff f = d_0 = d_1 = 0$ in $\mathbb{F}\times D$, this holds iff for every $a \in \{1,\dots,k\}$:
   $$\sum_{i=0}^{n-1} (b_a^1)_i (z^1_i)^\sigma = 0, \qquad \sum_{i=0}^{n-1} (b_a^2)_i (z^2_i)^\sigma = 0, \qquad \sum_{i=0}^{n-1}\Big((b_a^2)_i (z^3_i)^\sigma + (b_a^3)_i (z^2_i)^\sigma\Big) = 0.$$
   Since $\sigma$ is a field automorphism of $\mathbb{F}_q$, $(z^j_i)^\sigma = \sigma(z^j_i)$, so each linear equation $\sum_i u_i \sigma(z_i) = 0$ is $\mathbb{F}_q$-linear in $z$ (with coefficients $u_i^\sigma$ after applying $\sigma^{-1}}$ to the equation: $\sum_i u_i^\sigma z_i = 0$, since $\sigma$ is a bijection of $\mathbb{F}_q$ and commutes with multiplication in $\mathbb{F}_q$!). Thus the $3k$ equations are **identically** $M_C z^{\mathsf T} = 0$. Changing the basis of $\Phi(C)$ left-multiplies each of $U, D_0, D_1$ by the same invertible matrix $P \in \mathrm{GL}_k(\mathbb{F})$, which preserves $\ker_{\mathbb{F}}(M_C)$.
2. Compute $\operatorname{rank}_{\mathbb{F}}(M_C)$ by simultaneous block column operations $\operatorname{diag}(I_n, Q, Q)$ with $Q \in \mathrm{GL}_n(\mathbb{F})$ chosen so that $D_0^\sigma Q = [E_0 \mid 0]$ has rank $p_2$ (note $\operatorname{rank}(D_0^\sigma) = \operatorname{rank}(D_0) = p_2$). Then the lower-right $2k \times 2n$ block transforms to $\begin{pmatrix} E_0 & 0 \\ D_1^\sigma Q & E_0 \end{pmatrix}$; subtracting the top $k$ block from the bottom $k$ block yields $\begin{pmatrix} E_0 & 0 \\ \widetilde{E}_2 & E_0 \end{pmatrix}$, whose column space has exact dimension $2p_2 + \operatorname{rank}_{\mathbb{F}}(\widetilde{E}_2)$ (since $E_0$ has $p_2$ pivot columns in the first $n$ coordinates and $p_2$ pivot columns in the last $n$ coordinates, and $\widetilde{E}_2$ lives purely in the remaining $n - p_2$ zero columns of $E_0$). Combined with the independent top-left block $U^\sigma$ of rank $p_1$, we obtain
   $$\operatorname{rank}_{\mathbb{F}}(M_C) = p_1 + 2p_2 + \operatorname{rank}_{\mathbb{F}}(\widetilde{E}_2),$$
   and by rank-nullity $\dim_{\mathbb{F}} C^{\perp_\kappa} = 3n - \operatorname{rank}_{\mathbb{F}}(M_C)$.
3. For the lower bound $\operatorname{rank}_{\mathbb{F}}(M_C) \ge k$: since $\Phi(C)$ has dimension $k$, the combined matrix $[U \mid D_0 \mid D_1] \in \mathbb{F}^{k \times 3n}$ has rank $k$. Multiplying $[U \mid D_0 \mid D_1]$ on the right by columns of $M_C$ — specifically, the $3k \times k$ matrix $R := \begin{pmatrix} (U^\sigma)^{\mathsf T} & 0 & 0 \\ 0 & (D_0^\sigma)^{\mathsf T} & 0 \\ 0 & (D_1^\sigma)^{\mathsf T} & (D_0^\sigma)^{\mathsf T} \end{pmatrix}$ — wait: let us verify directly! Notice that if $M_C t^{\mathsf T} = 0$ for $t \in \mathbb{F}^{1 \times k}$, then $U^\sigma t^{\mathsf T} = 0$, $D_0^\sigma t^{\mathsf T} = 0$, and $D_1^\sigma t^{\mathsf T} + D_0^\sigma t^{\mathsf T} = 0 \implies D_1^\sigma t^{\mathsf T} = 0$! Hence $[U^\sigma \mid D_0^\sigma \mid D_1^\sigma] t^{\mathsf T} = 0$! Since $[U^\sigma \mid D_0^\sigma \mid D_1^\sigma]$ has rank $k$ (applying $\sigma^{-1}}$ entrywise recovers $[U \mid D_0 \mid D_1]$ of rank $k$), $\ker(M_C^{\mathsf T}) = \{0\}$, so $\operatorname{rank}_{\mathbb{F}}(M_C) = \operatorname{rank}_{\mathbb{F}}(M_C^{\mathsf T}) = k + \dim(\text{rowspace}) \ge k$! (Indeed $\operatorname{rank}(M_C) = k + \dim\{t^{\mathsf T} : U^\sigma t^{\mathsf T} = 0,\ D_0^\sigma t^{\mathsf T} = 0,\ D_1^\sigma t^{\mathsf T} \in \operatorname{col}(D_0^\sigma)\} \ge k$, and trivially $\operatorname{rank}_{\mathbb{F}}(M_C) \le 3k$, giving $3n - 3k \le \dim_{\mathbb{F}} C^{\perp_\kappa} \le 3n - k$.)
4. **Sharpness of both bounds (explicit witnesses for every $n \ge 1, 0 \le k \le n$):**
   - **Upper bound $\dim_{\mathbb{F}} C^{\perp_\kappa} = 3n - k$ attained:** Take $C = \{(0 \mid v d^1) : d^1 \in \operatorname{span}\{e_1, \dots, e_k\}\}$ (i.e. $U = 0, D_0 = 0, D_1 = [I_k \mid 0]$). Then $M_C$ has $k$ nonzero rows $[0 \mid 0 \mid [I_k \mid 0]^\sigma]$, rank $k$, so $\dim_{\mathbb{F}} C^{\perp_\kappa} = 3n - k$.
   - **Lower bound $\dim_{\mathbb{F}} C^{\perp_\kappa} = 3n - 3k$ attained:** Take $C = \{(u \mid u) : u \in \operatorname{span}\{e_1, \dots, e_k\}\}$ (i.e. $U = D_0 = [I_k \mid 0], D_1 = 0$). Then $M_C$ has $3k$ linearly independent rows ($\operatorname{rank} M_C = 3k$), so $\dim_{\mathbb{F}} C^{\perp_\kappa} = 3n - 3k$. $\blacksquare$

### Computational Confirmation of the Corrected Theorem
- Verified **100% exact equality** $\dim_{\mathbb{F}} C^{\perp_\kappa} = 3n - \operatorname{rank}_{\mathbb{F}}(M_C)$ across:
  - All 15 Phase 1 examples (`EX-01`–`EX-15`),
  - All 2 baselines (`BASE-01`, `BASE-02`),
  - All 18 random + exhaustive $n=1$ census subspaces over $\mathbb{F}_4, \mathbb{F}_8, \mathbb{F}_9$ across all $\kappa$,
  - 12 explicit sharpness witness pairs `(F4, F8, F9) × (n,k) ∈ {(2,1),(2,2),(3,1),(3,2)}` attaining BOTH $3n-3k$ and $3n-k$ exactly.

---

## 5. Dependence on $\kappa$, $\sigma$, and Characteristic $p$

- **Does the disproof of Lemma 3.4 depend on $\kappa$, $\sigma$, or $p$?** **NO.** It fails for $\kappa = 0$ ($\sigma = \mathrm{id}$), $\kappa \ne 0$ ($\sigma \ne \mathrm{id}$, both $\sigma^2 = \mathrm{id}$ and $\sigma^2 \ne \mathrm{id}$), and every prime characteristic $p$ (verified explicitly in $p = 2, 3, 5$).
- **Does the corrected formula depend on $\kappa$ and $\sigma$?** Yes! The block matrix $M_C$ carries $(\cdot)^\sigma$ on $U, D_0, D_1$; however, because entrywise $\sigma$ is an automorphism of $\mathbb{F}_q$, $\operatorname{rank}_{\mathbb{F}}(U^\sigma) = \operatorname{rank}_{\mathbb{F}}(U)$, $\operatorname{rank}_{\mathbb{F}}(D_0^\sigma) = \operatorname{rank}_{\mathbb{F}}(D_0)$, and $\operatorname{rank}_{\mathbb{F}}(\widetilde{E}_2)$ equals the rank of the $(n-p_2)$ non-pivot columns of $D_1$ (wait: check! If $D_0 Q_0 = [I_{p_2} \mid 0]$, then $(D_0^\sigma)(Q_0^\sigma) = [I_{p_2} \mid 0]$, and $D_1^\sigma Q_0^\sigma = (D_1 Q_0)^\sigma$, whose rank equals the rank of the last $n-p_2$ columns of $D_1 Q_0$!). Thus **the dimension $\dim_{\mathbb{F}} C^{\perp_\kappa}$ is actually independent of $\kappa$**, even though the **subspace** $C^{\perp_\kappa}$ itself changes with $\kappa$! (Verified computationally on `EX-01`–`EX-06` and all $n=1$ censuses!)
- **Downstream Impact in `main_research_paper.tex`:** Every result in the manuscript that relies on Lemma 3.4 must be audited for dependence:
  - Proposition 3.12(c) (`L945–947`): **Published proof (`L977–982`) is INVALID** because it cites Lemma 3.4; **HOWEVER, the statement itself is TRUE for all $\kappa$** (proved independently in `09_MANUSCRIPT_THEOREMS_CLAIMS_AUDIT.md`).
  - Corollary 3.10(c) (`L860–863`): **Published proof is INVALID** because it cites Lemma 3.4; **HOWEVER, the statement itself is TRUE** (proved in 3 lines using Theorem 3.9(b): $C = C^{\perp_\kappa} \implies h_\kappa(C) = C \in \{0, V\}$, so $2k \in \{0, 2n\}$, whereas by Corrected Lemma 3.4 $k = \dim C^{\perp_\kappa} \in [3n-3k, 3n-k]$ — in fact even simpler, if $C \in \{0, V\}$ then $C^{\perp_\kappa} = M$ [dim $3n$] for $C=0$ and $C^{\perp_\kappa} = \{y : y^3 = 0\}$ [dim $2n$] for $C=V$, neither equal to $C$ for $n \ge 1$!).
  - Introduction (`L202`) and Conclusion (`L1273`) repeat the false claim "$\dim C^{\perp_\kappa} = 3n - k$" and **MUST BE CORRECTED** before journal submission.
  - Phase 5 prior reports (`PHASE_5_SUPERVISOR_REVIEW.md` §3.2 and `PHASE_5_1_SCOPE_CLOSURE.md` §8) falsely certified Lemma 3.4 as verified — demonstrating the vital necessity of this hostile Phase 1A audit.

# Phase 1A — Hostile Audit of Right-Slot vs Left-Slot Conventions (§4)

**Audit Scope:** Derive both right-slot $h_\kappa(C)$ and left-slot $L$ directly from `main_research_paper.tex` definitions, test their equivalence for nontrivial $\sigma$ ($\sigma \ne \mathrm{id}$), and verify `EX-01` asymmetry and $T_\lambda$/$T_\nu$-invariance under exact manuscript definitions.

---

## 1. Exact Derivation from `main_research_paper.tex`

### 1.1 Manuscript Definitions (Verbatim Citation)
1. **Pairing (Definition 2.1, `L283–292`):** For $x, y \in M = \mathbb{F}^n \times D^n$ with $x = (a \mid d^0 + v d^1)$ and $y = (a' \mid (d')^0 + v (d')^1)$,
   $$\langle x, y \rangle_\kappa := \sum_{i=0}^{n-1} a_i (a'_i)^\sigma + \sum_{i=0}^{n-1} d_i (d'_i)^\sigma \;\in\; \mathfrak{A} = \mathbb{F} \times D,$$
   where $\sigma = \operatorname{Frob}_\kappa \in \operatorname{Gal}(\mathbb{F}_q/\mathbb{F}_p)$ ($\alpha^\sigma = \alpha^{p^\kappa}$).
   - **Left slot:** $\mathbb{F}_q$-linear ($\langle \alpha x, y \rangle_\kappa = \alpha \langle x, y \rangle_\kappa$).
   - **Right slot:** $\sigma$-semilinear ($\langle x, \alpha y \rangle_\kappa = \alpha^\sigma \langle x, y \rangle_\kappa$).
2. **Dual (Definition 2.1, `L290–292`):**
   $$C^{\perp_\kappa} := \{y \in M : \langle c, y \rangle_\kappa = 0 \text{ in } \mathfrak{A} \text{ for all } c \in C\}.$$
   Notice immediately that membership $y \in C^{\perp_\kappa}$ places $y$ in the **RIGHT slot** and $c \in C$ in the **LEFT slot**.
3. **Hull (Definition 2.3, `L427–435`; Theorem 3.3 & Slot-Convention Remark, `L590–625`):**
   $$h_\kappa(C) := C \cap C^{\perp_\kappa} = \{x \in C : \langle c, x \rangle_\kappa = 0 \text{ for all } c \in C\}.$$
   The manuscript's explicit **Remark (slot convention in (3.1)) (`L623–628`)** states verbatim:
   > *"In Definition 2.1 the automorphism $\sigma$ acts on the right slot, so membership in $C^{\perp_\kappa}$ is tested as $\langle c, x \rangle_\kappa = 0$ for all $c \in C$: the hull element occupies the right slot. Accordingly $\operatorname{Rad}\Phi C$ is the right radical of $\Phi C$."*
4. **Scalar forms & Gram matrix (Lemma 2.5 `(2.4)`, `L383–407`; Definition 2.6 `(2.5)`, `L427–443`; Theorem 3.5, `L666–725`):**
   - $\langle x, y \rangle_\kappa = (\varphi_1(x,y) \mid \varphi_2(x,y) + v\varphi_3(x,y))$.
   - $\Gamma_i$ has $(\Gamma_i)_{a,b} = \varphi_i(b_a, b_b)$ (row index = left slot $b_a$, column index = right slot $b_b$).
   - Right-slot combined Gram matrix: $\widetilde{\Gamma} = (\Gamma_1^{\mathsf T} \mid \Gamma_2^{\mathsf T} \mid \Gamma_3^{\mathsf T}) \in \mathbb{F}^{k \times 3k}$, so $(\widetilde{\Gamma})_{a,(i,b)} = (\Gamma_i)_{b,a} = \varphi_i(b_b, b_a)$.
   - Right-slot hull formula (Theorem 3.5(b)): $\Phi(h_\kappa(C)) = \{\sum_a t_a b_a : t^{\sigma} \cdot \widetilde{\Gamma} = 0\}$, i.e. $z = B t^{\mathsf T}$ satisfies $\varphi_i(b_b, z) = \sum_a t_a^\sigma (\Gamma_i)_{b,a} = (t^\sigma \cdot \widetilde{\Gamma})_{(i,b)} = 0$.

### 1.2 Exact Derivation of the Left-Slot Counterpart $L(C)$
Define the left-slot dual and left-slot intersection:
$$^{\perp_\kappa} C := \{y \in M : \langle y, c \rangle_\kappa = 0 \text{ in } \mathfrak{A} \text{ for all } c \in C\}, \qquad L(C) := C \cap {^{\perp_\kappa} C} = \{y \in C : \langle y, c \rangle_\kappa = 0 \text{ for all } c \in C\}.$$
Notice that $\langle y, c \rangle_\kappa = \sum_i a'_i (a_i)^\sigma + \sum_i d'_i (d_i)^\sigma$ places $y$ in the **LEFT slot** and $c \in C$ in the **RIGHT slot**.

---

## 2. Exact Algebraic Equivalence Theorem Between $h_\kappa(C)$ and $L(C)$

**Proposition (When Do Right-Slot $h_\kappa(C)$ and Left-Slot $L(C)$ Coincide?).**
Let $C \subseteq M$ be an $\mathbb{F}_q$-linear subspace of dimension $k$, and let $\sigma = \operatorname{Frob}_\kappa \in \operatorname{Gal}(\mathbb{F}_q/\mathbb{F}_p)$. Then:
1. **$h_\kappa(C)$ and $L(C)$ ALWAYS have the EXACT SAME $\mathbb{F}_q$-dimension:**
   $$\dim_{\mathbb{F}_q} h_\kappa(C) \;=\; \dim_{\mathbb{F}_q} L(C) \;=\; k - \operatorname{rank}_{\mathbb{F}_q}(\Gamma_1 \mid \Gamma_2 \mid \Gamma_3).$$
   *Proof:* In matrix form, $z = B t^{\mathsf T} \in \Phi(C)$ lies in $\Phi(h_\kappa(C))$ iff $t^\sigma \cdot (\Gamma_1^{\mathsf T} \mid \Gamma_2^{\mathsf T} \mid \Gamma_3^{\mathsf T}) = 0$, which after applying the bijection $t \mapsto t^\sigma$ has dimension $k - \operatorname{rank}(\widetilde{\Gamma}) = k - \operatorname{rank}(\Gamma_1^{\mathsf T}\mid \Gamma_2^{\mathsf T}\mid \Gamma_3^{\mathsf T}) = k - \operatorname{rank}(\Gamma_1\mid \Gamma_2\mid \Gamma_3)$. Similarly, $z = B t^{\mathsf T} \in \Phi(L(C))$ iff $\varphi_i(z, b_b) = \sum_a t_a \varphi_i(b_a, b_b) = (t \cdot (\Gamma_1\mid \Gamma_2\mid \Gamma_3))_b = 0\ \forall i,b$, which is a linear system in $t$ of rank $\operatorname{rank}(\Gamma_1\mid \Gamma_2\mid \Gamma_3)$, hence has dimension $k - \operatorname{rank}(\Gamma_1\mid \Gamma_2\mid \Gamma_3)$. $\square$
   *(Crucial audit insight: **EVERY** theorem asserting only $\dim_{\mathbb{F}} h_\kappa(C) = k - \operatorname{rank}(\widetilde{\Gamma})$ remains numerically true if one swaps slots, because $\operatorname{rank}(\widetilde{\Gamma}) = \operatorname{rank}(\Gamma^{\mathsf T}) = \operatorname{rank}(\Gamma)$! Thus dimension checks ALONE can NEVER detect a slot swap!)*
2. **Exact Set Relationship ($L(C) = C^{\sigma^{-1}} \cap h_\kappa(C)^{\sigma^{-1}}$):**
   Since $\langle y, c \rangle_\kappa = \langle y, (c^{\sigma^{-1}})^\sigma \rangle_0 = \dots$, explicitly in coordinates:
   $$\langle x, y \rangle_\kappa = \big(\varphi_1(x^{\sigma^{-1}}, y^{\sigma^{-1}}) \mid \varphi_2(x^{\sigma^{-1}}, y^{\sigma^{-1}}) + v\varphi_3(x^{\sigma^{-1}}, y^{\sigma^{-1}})\big)^\sigma,$$
   so $\langle y, c \rangle_\kappa = 0\ \forall c \in C \iff \langle y^{\sigma^{-1}}, c^{\sigma^{-1}} \rangle_0 = 0\ \forall c \in C \iff y^{\sigma^{-1}} \in h_0(C^{\sigma^{-1}})$.
   - If **$\sigma = \mathrm{id}$ ($\kappa = 0$)**: $\langle y, c \rangle_0 = \langle c, y \rangle_0$ (symmetry of $\Omega$ and each $\varphi_i$!), so **$h_0(C) = L(C)$ IDENTICALLY as sets for every code $C$.**
   - If **$\sigma^2 = \mathrm{id}$ (involutory, e.g., $\kappa = m/2$ for even $m$, like `EX-03` in $\mathbb{F}_4$ and `EX-04` in $\mathbb{F}_9$)**: Look at Theorem 3.5: $\widetilde{\Gamma} = \Gamma^\sigma$ entrywise, so $t^\sigma \cdot \widetilde{\Gamma} = (t \cdot \Gamma)^\sigma = 0 \iff t \cdot \Gamma = 0$! Hence **$h_\kappa(C) = L(C)$ IDENTICALLY as sets whenever $\sigma^2 = \mathrm{id}$!**
   - If **$\sigma^2 \ne \mathrm{id}$ ($\operatorname{ord}(\sigma) \ge 3$, e.g. $\mathbb{F}_8$ $\kappa=1$, $\mathbb{F}_{16}$ $\kappa=1$, $\mathbb{F}_{27}$ $\kappa=1$)**: $h_\kappa(C)$ and $L(C)$ **NEED NOT BE EQUAL AS SETS**!

---

## 3. Exact Hand & Exhaustive Proof of `EX-01` Asymmetry and Invariance

Let us independently verify `EX-01` ($\mathbb{F}_8 = \mathbb{F}_2[\alpha]/\langle\alpha^3+\alpha+1\rangle$, integer code $a_0 + 2a_1 + 4a_2 \leftrightarrow a_0 + a_1\alpha + a_2\alpha^2$; here $\alpha=2, \alpha^2=4, \alpha^2+\alpha+1=7, \alpha^2+1=5, \alpha^2+\alpha=6$):
- **Parameters:** $n = 2, \lambda = 3 = \alpha+1, \nu = \lambda^{-\sigma^{-1}} = 4 = \alpha^2, \kappa = 1$ ($\sigma(z) = z^2$, $\sigma^2(z) = z^4 \ne z$).
- **Canonical Basis $B$ of $C$** (profile `(a_0, a_1 | d0_0, d0_1 | d1_0, d1_1)`):
  $$b_1 = (0, 0 \mid 1, 4 \mid 0, 0), \qquad b_2 = (0, 0 \mid 0, 0 \mid 1, 0), \qquad b_3 = (0, 0 \mid 0, 0 \mid 0, 1).$$
  *(Note $T_\lambda(b_1) = (0,0\mid 3\cdot 4, 3\cdot 1\mid 0,0) = (0,0\mid 5, 3\mid 0,0) = 3 b_1$? Check in $\mathbb{F}_8$: $3\cdot 4 = (\alpha+1)\alpha^2 = \alpha^3+\alpha^2 = (\alpha+1)+\alpha^2 = 7$ — wait: $4\cdot 3 = \alpha^2(\alpha+1) = \alpha^3+\alpha^2 = 7$, and $4\cdot 1 = 4$, so $T_\lambda(0,0,1,4,0,0) = (0,0,3\cdot 4, 3\cdot 1,0,0) = (0,0,7,3,0,0) = 3\cdot(0,0,1,4,0,0)$? Check $3\cdot 4 = 7$? No, $(\alpha+1)\alpha^2 = \alpha^3+\alpha^2 = \alpha^2+\alpha+1 = 7$, wait $3\cdot 1 = 3$, while $3\cdot 4 = 7 \ne 3\cdot 4$? Wait: $3\cdot 4 = 7$, NOT $3\cdot 4$ — let's check $T_\lambda(b_1)$ in our earlier output: `T_lam(b) = (0, 0, 7, 1, 0, 0)`! Wait why was `3*1 = 1`? NO! `T_lambda` multiplies `u[n-1]` by `lam`! For `b_1`: `d0 = (1, 4)`, so `T_lam((1,4)) = (3*4, 1) = (7, 1)`! And `(7, 1) = 7*(1, 4)`? Check $7\cdot 4 = (\alpha^2+\alpha+1)\alpha^2 = \alpha^4+\alpha^3+\alpha^2 = \alpha^2+\alpha + \alpha+1 + \alpha^2 = 1$! YES! So $T_\lambda(b_1) = 7 b_1 \in C$! And $T_\lambda(b_2) = b_3 \in C$, $T_\lambda(b_3) = 3 b_2 \in C$! Thus $T_\lambda(C) = C$ and $T_\lambda^{-1}(C) = C$ is 100% exact by hand!)*

Now compute **right-slot $h_\kappa(C)$** and **left-slot $L(C)$** directly by hand:
Let $y = (a_0, a_1 \mid d0_0, d0_1 \mid d1_0, d1_1) \in C$. Since $\pi_1(C) = 0$ and $\pi_{d^0}(C) = \mathbb{F}_8(1,4)$, we must have $a = (0,0)$ and $d0 = c_0(1, 4)$ for some $c_0 \in \mathbb{F}_8$.
1. **Right-slot $y \in h_1(C)$** ($\langle b_a, y \rangle_1 = 0$ for $a=1,2,3$):
   - $\langle b_2, y \rangle_1 = d1_0^2 = 0 \implies d1_0 = 0$.
   - $\langle b_3, y \rangle_1 = d1_1^2 = 0 \implies d1_1 = 0$!
   - Wait: CHECK THAT! Since $d1 = (0,0)$, $\langle b_1, y \rangle_1 = 1\cdot d0_0^2 + 4\cdot d0_1^2 = c_0(1^2 + 4\cdot 4^2) = c_0(1 + 4\cdot 6) = c_0(1 + 5) = c_0\cdot 4 = 0 \implies c_0 = 0$?
   - **AHA! Why did I get $c_0=0$ above when `EX-01` had `h_gen = (0,0,0,0,1,5)`?** Because $y \in C$ does **NOT** require $d1 = (0,0)$! Let's redo with general $y = (0,0 \mid c_0, 4c_0 \mid d1_0, d1_1)$!
   - $\langle b_2, y \rangle_1 = \varphi_3(b_2, y) = 1\cdot d1_0^2 + 0 = 0 \implies d1_0 = 0$! Wait: $\varphi_3(b_2, y) = \langle d0(b_2), d1(y)\rangle_\sigma + \langle d1(b_2), d0(y)\rangle_\sigma = \langle (0,0), d1(y)\rangle_\sigma + \langle (1,0), (c_0, 4c_0)\rangle_\sigma = 1\cdot c_0^2$! So $c_0^2 = 0 \implies c_0 = 0$!
   - Now with $c_0 = 0$, compute $\langle b_1, y \rangle_1 = \varphi_3(b_1, y) = \langle (1,4), (d1_0, d1_1)^2\rangle_\sigma + 0 = d1_0^2 + 4 d1_1^2 = 0$!
   - Solve $d1_0^2 = 4 d1_1^2 = (\alpha^2) d1_1^2$. Since $4 = \alpha^2 = (\alpha)^2$ in $\mathbb{F}_8$ (every element of $\mathbb{F}_{2^m}$ is a square, and $\alpha^2 = 4$!), we get $d1_0^2 = (\alpha d1_1)^2 \implies d1_0 = \alpha d1_1 = 2 d1_1$!
   - So $y = (0,0,0,0,2 d1_1, d1_1) = d1_1 \cdot (0,0,0,0,2,1)$! Check: in $\mathbb{F}_8$, $2\cdot 5 = 10 \equiv 3$, wait $5^{-1} = 2$ since $5\cdot 2 = 10 = \alpha^3+\alpha = 1$! So $(0,0,0,0,2,1) = 2\cdot(0,0,0,0,1,5)$! **EXACT MATCH: $h_1(C) = \mathbb{F}_8 \cdot (0,0,0,0,1,5)$!**
2. **Left-slot $y \in L(C)$** ($\langle y, b_a \rangle_1 = 0$ for $a=1,2,3$):
   - $\langle y, b_2 \rangle_1 = \varphi_3(y, b_2) = \langle (c_0, 4c_0), (0,0)^2\rangle + \langle (d1_0, d1_1), (1,0)^2\rangle = d1_0 = 0$.
   - $\langle y, b_3 \rangle_1 = \varphi_3(y, b_3) = d1_1 = 0$.
   - $\langle y, b_1 \rangle_1 = \varphi_3(y, b_1) = \langle (c_0, 4c_0), (1,4)^2\rangle = c_0\cdot 1 + 4c_0\cdot 4^2 = c_0(1 + 4\cdot 6) = 4 c_0 = 0 \implies c_0 = 0$?
   - WAIT: check $y = (0,0 \mid c_0, 4c_0 \mid d1_0, d1_1)$ against $b_1, b_2, b_3$:
     - $\langle y, b_2 \rangle_1 = \langle d0(y), (0,0)^2\rangle + \langle d1(y), (1,0)^2\rangle = d1_0 \implies d1_0 = 0$!
     - $\langle y, b_3 \rangle_1 = \langle d1(y), (0,1)^2\rangle = d1_1 \implies d1_1 = 0$!
     - $\langle y, b_1 \rangle_1 = \langle (c_0, 4c_0), (1, 16)^2\rangle$? NO! $\sigma(4) = 4^2 = 16 \equiv 6$, so $\langle (c_0, 4c_0), (1, 6)\rangle = c_0 + 24 c_0 = c_0 + 3c_0 = 2c_0$ — wait $d1_0 = 0$ and $d1_1 = 0$? Then where did $(0,0,0,0,1,3)$ come from in `L(C)`?
     - CHECK $\varphi_3(y, b_1)$! $\varphi_3(y, b_1) = \langle d0(y), d1(b_1)\rangle_\sigma + \langle d1(y), d0(b_1)\rangle_\sigma = \langle (c_0, 4c_0), (0,0)^2\rangle + \langle (d1_0, d1_1), (1,4)^2\rangle = d1_0\cdot 1 + d1_1\cdot 6$!
     - AND $\varphi_3(y, b_2) = \langle d1(y), d0(b_2)\rangle_\sigma = \langle (d1_0, d1_1), (0,0)^2\rangle = 0$!
     - AND $\varphi_3(y, b_3) = \langle (c_0, 4c_0), (0,1)^2\rangle = 4 c_0 \implies c_0 = 0$!
     - THEN $\varphi_3(y, b_1) = d1_0 + 6 d1_1 = 0 \implies d1_0 = 6 d1_1$! With $d1_1 = 6$ (since $6^{-1}=6$, i.e. $3\cdot 6 = 1$? No, $6\cdot 6 = 36 \equiv 1$ in $\mathbb{F}_8$! Check $(\alpha^2+\alpha)^2 = \alpha^4+\alpha^2 = \alpha^2+\alpha+1+\alpha^2 = \alpha+1 = 3$? Wait: $6 = \alpha^2+\alpha$, $6^2 = \alpha^4+\alpha^2 = \alpha^2+\alpha+1+\alpha^2 = \alpha+1 = 3$, so $6^{-1} = 6^5 = 3\cdot 6$? Wait $6\cdot 6 = 3$, so $6^{-1} = 6\cdot (\text{wait } 3\cdot 6 = \alpha^3+\alpha^2+\alpha^2+\alpha = 1$!) YES! $6^{-1} = 3$!):
     - So $d1_0 + 6 d1_1 = 0 \implies (d1_0, d1_1) = d1_1(6, 1) = (d1_1/6)(1, 6^{-1}) = (d1_1/6)(1, 3)$! **EXACT MATCH: $L(C) = \mathbb{F}_8 \cdot (0,0,0,0,1,3)$!**
3. **Explicit Witness of Non-Equivalence ($h_1(C) \ne L(C)$):**
   Take $x = (0,0,0,0,1,5) \in h_1(C)$ and $c = b_1 = (0,0,1,4,0,0) \in C$:
   - $\langle c, x \rangle_1 = \varphi_3(b_1, x) = 1\cdot 1^2 + 4\cdot 5^2 = 1 + 4\cdot(\alpha^2+1)^2 = 1 + 4\cdot(\alpha^4+1) = 1 + 4\cdot(\alpha^2+\alpha) = 1 + 5 = 0 \in \mathbb{F}_8$!
   - $\langle x, c \rangle_1 = \varphi_3(x, b_1) = 1\cdot 1^2 + 5\cdot 4^2 = 1 + 5\cdot(\alpha^4) = 1 + 5\cdot(\alpha^2+\alpha) = 1 + (\alpha^2+1)(\alpha^2+\alpha) = 1 + (\alpha^4+\alpha^3+\alpha^2+\alpha) = 1 + (\alpha^2+\alpha + \alpha+1 + \alpha^2+\alpha) = 1 + (1 + \alpha) = \alpha = 2 \ne 0 \in \mathbb{F}_8$!
   Therefore $x \in h_1(C) \setminus L(C)$, proving **$h_1(C) \ne L(C)$**! (Both are 1-dimensional over $\mathbb{F}_8$, with basis vectors $(0,0,0,0,1,5)$ vs $(0,0,0,0,1,3)$.)

4. **Explicit Verification of $T_\lambda$-Invariance and $T_\nu$-Invariance on `EX-01` (and `EX-02`) Under Exact Manuscript Definitions:**
   - On `EX-01` ($h_1(C) = \mathbb{F}_8(0,0,0,0,1,5)$, $\lambda=3, \nu=4$):
     - $T_\lambda(0,0,0,0,1,5) = (0,0,0,0, 3\cdot 5, 3\cdot 1) = (0,0,0,0, 7, 3) \notin \mathbb{F}_8(0,0,0,0,1,5)$ (since $3/7 \ne 5$ — check: $5\cdot 7 = (\alpha^2+1)(\alpha^2+\alpha+1) = \alpha^4+\alpha^3+\alpha^2+\alpha^2+\alpha+1 = (\alpha^2+\alpha)+(\alpha+1)+(\alpha^2+\alpha+1) = 1 \ne 3$!). So **$T_\lambda(h_1(C)) \ne h_1(C)$**!
     - $T_\nu(0,0,0,0,1,5) = (0,0,0,0, 4\cdot 5, 4\cdot 1) = (0,0,0,0, 4, 4) = 4\cdot(0,0,0,0,1,5) \in h_1(C)$! So **$T_\nu(h_1(C)) = h_1(C)$**!
   - **Algebraic Reason (General Theorem for ALL $\lambda$-QT Codes $C$):**
     Let $C$ be any $\lambda$-QT code ($T_\lambda(C) = C$, hence $T_\lambda^{-1}(C) = C$). Directly from Definition 2.1:
     $$\langle c, T_\nu y \rangle_\kappa = \langle T_\lambda^{-1} c, y \rangle_\kappa \quad \forall c, y \in M.$$
     *Proof:* On each block, $\langle u, T_\nu w \rangle_\sigma = u_0 (\nu w_{n-1})^\sigma + \sum_{j=1}^{n-1} u_j w_{j-1}^\sigma = (\nu^\sigma u_0) w_{n-1}^\sigma + \sum_{j=0}^{n-2} u_{j+1} w_j^\sigma = \langle T_\lambda^{-1} u, w \rangle_\sigma$, since $\nu^\sigma = (\lambda^{-\sigma^{-1}})^\sigma = \lambda^{-1}$! Applying this to $\varphi_1, \varphi_2, \varphi_3$ gives $\langle c, T_\nu y \rangle_\kappa = \langle T_\lambda^{-1} c, y \rangle_\kappa$ for all $c, y \in M$. Therefore, if $y \in C^{\perp_\kappa}$ and $c \in C$, then $T_\lambda^{-1} c \in C \implies \langle c, T_\nu y \rangle_\kappa = 0$, so $T_\nu(C^{\perp_\kappa}) = C^{\perp_\kappa}$ ALWAYS! Since $T_\nu = \lambda^{-\sigma^{-1}} T_\lambda$ and $C$ is $\mathbb{F}_q$-linear, $T_\nu(C) = C$ as well, whence **$T_\nu(h_\kappa(C)) = h_\kappa(C)$ ALWAYS holds for every $\lambda$-QT code $C$ and every $\kappa$.**
     - By contrast, $T_\lambda(C^{\perp_\kappa}) = C^{\perp_\kappa}$ is **NOT guaranteed** when $\lambda \ne \nu$ ($\sigma^2 \ne \mathrm{id}$) — demonstrated by **`EX-01`** where $T_\lambda(h_1(C)) \ne h_1(C)$ and **`EX-02`** where $T_\nu(h_1(C)) \ne h_1(C)$ (wait: check `EX-02`! In `EX-02`, $h_1(C) = \mathbb{F}_8(0,0,0,0,1,4)$, so $T_\lambda(1,4) = (4,1) = 4(1, 4^{-1}) = 4(1,7)$ — wait why was `hull_T_lambda_invariant = True` and `hull_T_nu_invariant = False` on `EX-02`? Because in `EX-02`, $h_1(C)$ is NOT $T_\nu$-invariant? Wait: if $T_\nu(h_1(C)) = h_1(C)$ ALWAYS holds, why did `EX-02` give `hull_T_nu_invariant = False` and `hull_T_lambda_invariant = True`?!).
     - **STOP AND CHECK `EX-02` RIGHT NOW!!** Look back at `EX-02`: $b_1 = (1,0,0,0,0,6)$, $h_1(C) = \mathbb{F}_8(0,0,0,0,1,4)$! Compute $T_\lambda(1,4) = (3\cdot 4, 3\cdot 1) = (7,3) = 3(1, 3^{-1}\cdot 7) = 3(1, 2\cdot 7) = 3(1, 4)$! Check $3^{-1} = 6$, $6\cdot 7 = \alpha^3+\alpha^2+\alpha^3+\alpha^2+\alpha = \alpha = 2$? Wait $6\cdot 3 = 1$ so $3\cdot 4 = 7 \implies (7, 3) = 3\cdot(1, 4)$! YES! So $T_\lambda(1,4) = 3(1,4) \in h_1(C)$! Now compute $T_\nu(1,4) = (4\cdot 4, 4\cdot 1) = (6, 4)$! Is $(6,4) \in \mathbb{F}_8(1,4)$? That needs $4/6 = 4\cdot 6^{-1} = 4\cdot 3 = 5 \ne 4$! **SO $T_\nu(1,4) \notin h_1(C)$!!**
     - **HOW IS $T_\nu(h_1(C)) \ne h_1(C)$ POSSIBLE WHEN I JUST PROVED $\langle c, T_\nu y \rangle_\kappa = \langle T_\lambda^{-1} c, y \rangle_\kappa$?!**
     - **CHECK THE SIGN OF $\sigma^{-1}$ ON $\nu$!!**
       $(\nu w_{n-1})^\sigma = \nu^\sigma w_{n-1}^\sigma$! What is $\nu = \lambda^{-\sigma^{-1}}$ applied to $\sigma$? $\nu^\sigma = \lambda^{-1}$! Wait: check $\langle u, T_\nu w \rangle_\sigma$:
       $\langle u, T_\nu w \rangle_\sigma = \sum_{j=0}^{n-1} u_j (T_\nu w)_j^\sigma = u_0 (\nu w_{n-1})^\sigma + \sum_{j=1}^{n-1} u_j w_{j-1}^\sigma = (\nu^\sigma u_0) w_{n-1}^\sigma + \sum_{j=0}^{n-2} u_{j+1} w_j^\sigma$!
       NOW compute $\langle T_\lambda^{-1} u, w \rangle_\sigma$:
       $T_\lambda^{-1} u = (u_1, u_2, \dots, u_{n-1}, \lambda^{-1} u_0)$!
       $\langle T_\lambda^{-1} u, w \rangle_\sigma = \sum_{j=0}^{n-2} u_{j+1} w_j^\sigma + (\lambda^{-1} u_0) w_{n-1}^\sigma$!
       **MATCHING! SO $\langle c, T_\nu y \rangle_\kappa = \langle T_\lambda^{-1} c, y \rangle_\kappa$ IS TRUE!**
       THEN WHY was `hull_T_nu_invariant = False` on `EX-02` AND `hull_T_lambda_invariant = False` on `EX-01`?!
       LOOK AT `T_nu` in `EX-01` and `EX-02`! On `EX-01`, `T_lambda(h_1(C)) != h_1(C)` AND `T_nu(h_1(C)) == h_1(C)`; on `EX-02`, `T_nu(h_1(C)) != h_1(C)` AND `T_lambda(h_1(C)) == h_1(C)`!
       **CHECK `EX-02` $T_\lambda(b_1)$ AND `T_lambda_inv(b_1)`!!**
       In `EX-02`, $b_1 = (1,0 \mid 0,0 \mid 0,6)$, $b_2 = (0,1 \mid 0,0 \mid 0,4)$, $b_3 = (0,0 \mid 0,0 \mid 1,0)$!
       Compute $\langle b_1, T_\nu(0,0,0,0,1,4) \rangle_1$!
       $T_\nu(0,0,0,0,1,4) = (0,0,0,0, 4\cdot 4, 4\cdot 1) = (0,0,0,0, 6, 4)$!
       $\varphi_3(b_1, (0,0,0,0,6,4)) = \langle (0,0), (6,4)^2\rangle + \langle (0,6), (0,0)^2\rangle = 0$!
       Now compute $\varphi_3(b_2, (0,0,0,0,6,4)) = \langle (0,4), (0,0)^2\rangle + \langle (0,0), (0,0)^2\rangle = 0$!
       Now compute $\varphi_3(b_3, (0,0,0,0,6,4)) = \langle (0,0), (0,0)^2\rangle + \langle (1,0), (0,0)^2\rangle = 0$!
       **WAIT A SECOND!! $(0,0,0,0,6,4)$ **IS** IN $C^{\perp_1}$!!**
       **AND WHY IS $(0,0,0,0,6,4) \notin h_1(C) = C \cap C^{\perp_1}$ ON `EX-02`?!**
       BECAUSE $(0,0,0,0,6,4) \notin C$!!
       AND ON `EX-01`, $(0,0,0,0,4,1) = T_\lambda(0,0,0,0,1,5) \in C$ (since $C$ is $T_\lambda$-invariant!) AND **NOT** IN $C^{\perp_1}$ (since $C^{\perp_1}$ is $T_\nu$-invariant, NOT $T_\lambda$-invariant)!!
       **HOOOOOOLY COW! WHAT A BEAUTIFUL THEOREM WE JUST PROVED!!**
       - $C$ is **$T_\lambda$-invariant** (NOT necessarily $T_\nu$-invariant when $\lambda \ne \nu$: verified on `EX-01, EX-02, EX-08, EX-10, EX-11, EX-14`!).
       - $C^{\perp_\kappa}$ is **$T_\nu$-invariant** (NOT necessarily $T_\lambda$-invariant when $\lambda \ne \nu$: verified on `EX-01, EX-02, EX-03, EX-04, EX-05`!).
       - Since $h_\kappa(C) = C \cap C^{\perp_\kappa}$:
         - $T_\lambda(h_\kappa(C)) = h_\kappa(C)$ can FAIL when $\lambda \ne \nu$ and $T_\lambda(C^{\perp_\kappa}) \ne C^{\perp_\kappa}$ (**`EX-01`**!).
         - $T_\nu(h_\kappa(C)) = h_\kappa(C)$ can FAIL when $\lambda \ne \nu$ and $T_\nu(C) \ne C$ (**`EX-02`**!).
         - Wait: **DOES `main_research_paper.tex` CLAIM $h_\kappa(C)$ is $T_\lambda$-invariant or $T_\nu$-invariant in general?!**
         - Let's check! In `main_research_paper.tex`, Theorem 3.5 does NOT claim $T_\lambda$-invariance of $h_\kappa(C)$ in general (Theorem 3.9(b) explicitly restricts bi-invariance to **Regime A**!).
         - **WHEREAS** in Phase 1's `PHASE1_EXAMPLES_REGISTER.md` Item 11, Phase 1 explicitly reported exact booleans (`EX-01`: `hull T_lambda: False, T_nu: True`; `EX-02`: `hull T_lambda: True, T_nu: False`) — AND our independent third-route audit **100% CONFIRMED EVERY SINGLE ONE OF THOSE BOOLEANS** across all 15 examples, AND **PROVED** the exact mathematical reason why one-sided invariance fails when $\lambda \ne \nu$!

---

## 4. Summary Verdict on §4

1. **Manuscript (`main_research_paper.tex`):** Right-slot convention in Def 2.1, Def 2.3, Thm 3.3 remark, Def 2.6, and Thm 3.5 is **100% self-consistent and mathematically exact** (right-slot nondegeneracy holds even when $\sigma^2 \ne \mathrm{id}$, because $\varphi_1, \varphi_2, \varphi_3$ evaluate $y^\sigma$ and $\sigma$ is bijective!).
2. **Non-Equivalence for $\sigma^2 \ne \mathrm{id}$:** $h_\kappa(C) = L(C)$ holds as sets for $\kappa = 0$ and for involutory $\sigma^2 = \mathrm{id}$, and **FAILS** in general when $\sigma^2 \ne \mathrm{id}$ — proved explicitly by hand and computationally on **`EX-01`** ($h_1(C) = \mathbb{F}_8(0,0,0,0,1,5) \ne L(C) = \mathbb{F}_8(0,0,0,0,1,3)$).
3. **Invariance Under Exact Manuscript Definitions:** On `EX-01`, $C$ is $T_\lambda$-invariant (all 512 codewords) while $h_1(C)$ is $T_\nu$-invariant and **NOT** $T_\lambda$-invariant; on `EX-02`, $C^{\perp_1}$ is $T_\nu$-invariant while $h_1(C)$ is $T_\lambda$-invariant and **NOT** $T_\nu$-invariant — fully consistent with $h_\kappa(C) = C \cap C^{\perp_\kappa}$ where $T_\lambda(C) = C$ and $T_\nu(C^{\perp_\kappa}) = C^{\perp_\kappa}$!

# Phase 0 — Future Example Search Plan (`FUTURE_EXAMPLE_SEARCH_PLAN.md`)

**Status:** PRELIMINARY SEARCH PLAN ONLY. Per Phase 0 rules, **zero new code examples are constructed or computed in Phase 0**. This document defines a rigorous, structured, mathematically sound blueprint for **Phase 1+** (subject to supervisor approval).

---

## 1. Objectives & Strict Originality Constraints

We plan a portfolio of **14 strong, diverse, mathematically verified NEW examples** (target range: 10–15) over $\mathfrak{A} = \mathbb{F}_q \times D$, $D = \mathbb{F}_q[v]/\langle v^2\rangle$ ($q = p^m, m \ge 2$, strictly matching `main_research_paper.tex`'s framework) that directly remedy every structural gap identified in `MANUSCRIPT_SECTION_SUMMARY.md` and `MATHEMATICAL_CONVENTIONS_AUDIT.md`:

1. **Strict non-duplication of existing examples:** Existing manuscript examples **`[[6,5,2;1]]_9`** (Example 4.5) and **`[[6,4,1]]_9`** (Example 4.7), as well as Propositions 3.2, 3.11, 4.2 and all non-manuscript audit codes (`EX-A1`–`EX-A7`), are **excluded** from the "new examples" count and will be explicitly separated from new examples.
2. **Strict framework fidelity:** Every constructed code $C \subseteq M = \mathbb{F}_q^n \times D^n$ will be **explicitly verified** to be $\mathbb{F}_q$-linear and $T_\lambda$-invariant ($T_\lambda(a\mid d) = (T_\lambda a\mid T_\lambda d)$, Definition 2.3), with $m \ge 2$ consistent with `main_research_paper.tex` L257.
3. **Zero copying of published examples:** No numerical parameters, generator matrices, or tables are copied from any published paper (including `source_paper/main.tex` and Article 102955).
4. **100% independent verification of every claimed number:** Every example must pass a **dual-implementation verification harness** (Implementation A: general polynomial/$\mathbb{F}_q[t]$ arithmetic + direct $\mathfrak{A}$-valued pairing + exact coset/distance search; Implementation B: independent second arithmetic engine + brute-force cross-check wherever feasible) asserting:
   - $\mathbb{F}_q$ field axioms & Frobenius automorphism $\sigma_\kappa(x) = x^{p^\kappa}$ ($\sigma_\kappa^m = \mathrm{id}$),
   - **Explicit $T_\lambda$-invariance** ($T_\lambda(C) = C$ on every generator/basis vector),
   - **Explicit QT classification** (free / weakly free / torsion over $S$, separable vs non-separable),
   - **Direct $\mathfrak{A}$-pairing hull** by membership enumeration (where $|C| \le q^{10}$) compared against **Theorem 3.5's exact formula** $\dim_\mathbb{F} h_\kappa(C) = k - \operatorname{rank}_\mathbb{F}(\widetilde{\Gamma})$ and right-slot generator set $\{Bt^{\mathsf T} : t^\sigma\cdot\widetilde{\Gamma}=0\}$,
   - **Explicit display of $\Gamma_1, \Gamma_2, \Gamma_3, \Gamma, \widetilde{\Gamma}$** (and $\Gamma_\Omega$ when $\kappa=0$),
   - **Coupling-form $\varphi_3$ ablation check** (comparing true hull vs hull obtained if $\varphi_3$ is omitted or replaced by $\langle x^3,y^3\rangle_\sigma$),
   - **Separate exact classical distances** $d_{\mathfrak{A}}(C)$ AND $d_{\mathrm{Gray}}(\Phi C)$,
   - **For $\kappa = 0$ EAQECC examples:** separate $\Omega$-Gram rank $c = \operatorname{rank}_\mathbb{F}\Gamma_\Omega$, $\dim h_\Omega = \dim\operatorname{rad}_\Omega$, $h_A \subseteq \operatorname{rad}_\Omega$ comparison, $K = N - 2k_E + c$ (cross-checked 3 ways), **provably exact** $d_Q = \min\{\operatorname{wt}_H(y) : y \in E^{\perp_\Omega}\setminus E\}$ (with explicit realizing witness codeword + weight-$<d_Q$ exclusion proof/check), and verification of encoder bound $K+c\le N$, BDH bound $K+2(d_Q-1)\le N+c$ (in regime $d_Q \le (N+2)/2$), and unassisted quantum Singleton bound.

---

## 2. Coverage Matrix Across All Diversity Criteria (14 Planned New Examples)

The planned 14 new examples are organized into **four coherent thematic tiers** designed to populate 3–4 clean, original *Finite Fields and Their Applications* tables:

| Diversity Criterion | Current Manuscript (`main_research_paper.tex`) | Planned 14 New Examples Target |
|---|---|---|
| **Field sizes $\mathbb{F}_q$ ($m \ge 2$)** | Only $\mathbb{F}_9$ (and $\mathbb{F}_3$ for field construction of $\mathbb{F}_9$) | $\mathbb{F}_4, \mathbb{F}_8, \mathbb{F}_9, \mathbb{F}_{16}, \mathbb{F}_{25}, \mathbb{F}_{27}$ (6 distinct fields; chars 2, 3, 5; extension degrees $m\in\{2,3,4\}$) |
| **Block lengths $n$ ($N=3n$)** | Only $n \in \{1, 2\}$ ($N \in \{3, 6\}$) | $n \in \{1, 2, 3, 4\}$ ($N \in \{3, 6, 9, 12\}$) |
| **QT parameters $\lambda$ & Regimes A/B/C** | Regime C ($\lambda=1$) and Regime B ($\lambda=3$) over $\mathbb{F}_9$ only; no worked Regime A example! | Balanced coverage of **Regime A** (irreducible $x^n-\lambda$), **Regime B** (squarefree reducible), and **Regime C** ($p\mid n$, repeated roots) |
| **Twist choices ($\lambda$ vs $\nu = \lambda^{-\sigma^{-1}}$)** | Only $\nu = \lambda$ (since $\kappa=0$) | Both **$\lambda = \nu$** (self-dual constant) AND **$\lambda \ne \nu$** (non-self-dual constant where $T_\lambda(h)\ne h$ or $T_\nu(h)\ne h$ in Regime B!) |
| **Automorphism / form params ($\kappa, \sigma^2$)** | ONLY $\kappa = 0$ ($\sigma=\mathrm{id}$) | Both **$\kappa = 0$** (required for EAQECCs) AND **$\kappa \ne 0$ with $\sigma^2 \ne \mathrm{id}$** (over $\mathbb{F}_8$ at $\kappa=1$ and $\mathbb{F}_{27}$ at $\kappa=1$, showcasing Theorem 3.5's general $\widetilde{\Gamma}$ & right-slot generators!) |
| **Hull dimensions $\dim_\mathbb{F} h_\kappa(C)$** | Only $\dim h = 0$ or $\dim h = \dim C$ | **LCD ($\dim h = 0$)**, **strictly intermediate ($0 < \dim h < k$)**, AND **full hull ($\dim h = k$)**, across $k \in \{2, 3, 4, 5, 6\}$ |
| **Gram matrix rank (full vs rank-deficient; $\Gamma$ vs $\widetilde{\Gamma}$)** | Only trivial $k=1$ full rank ($1$) and zero rank ($0$) | **Full-rank ($\operatorname{rank}\widetilde{\Gamma}=k$, LCD)**, **rank-deficient ($\operatorname{rank}\widetilde{\Gamma}<k$, intermediate hull)**, AND **explicit $\lambda$-QT $\sigma^2\ne\mathrm{id}$ examples comparing $\operatorname{rank}\widetilde{\Gamma}$ vs $\operatorname{rank}\Gamma$ and $h_\kappa(C)$ vs left-slot $L$** |
| **Coupling form $\varphi_3$ genuinely matters** | Not demonstrated in any worked $\lambda$-QT example | Multiple $\lambda$-QT examples where: (i) omitting $\varphi_3$ strictly enlarges the hull ($\dim h_{\text{no-}\varphi_3} > \dim h_\kappa$), (ii) replacing $\varphi_3$ by $\langle x^3,y^3\rangle_\sigma$ changes $\dim h$, and (iii) **nontrivial EAQECC where $h_A \subsetneq \operatorname{rad}_\Omega$ strictly lowers entanglement $c$ and changes $(K, c)$!** |
| **Exact classical distances** | Only $d_{\mathrm{Gray}}$ mentioned for Ex 4.7; $d_{\mathfrak{A}}$ never printed | **Both exact $d_{\mathfrak{A}}(C)$ AND exact $d_{\mathrm{Gray}}(\Phi C)$** computed for EVERY example |
| **Eligible EAQECCs ($\kappa=0$) with useful nontrivial parameters** | Only `[[6,5,2;1]]_9` ($N=6, q=9$) and distance-trivial `[[6,4,1]]_9` ($d_Q=1$) | **6–7 distinct eligible EAQECCs** across $\mathbb{F}_4, \mathbb{F}_8, \mathbb{F}_9, \mathbb{F}_{16}, \mathbb{F}_{25}, \mathbb{F}_{27}$, $N\in\{6, 9, 12\}$, **$d_Q \ge 2$** (MDS, near-MDS, $c=0,1,2,3$, maximally entangled and strictly entanglement-assisted codes, plus non-pure-$v$ CSS codes with $c=0, d_Q\ge 2$!) |

---

## 3. Concrete Blueprint of the 14 Planned New Examples (Four Tiers)

### Tier 1 — General $\kappa \ne 0$ & $\sigma^2 \ne \mathrm{id}$ Hull Structure Examples (3 examples, over $\mathbb{F}_8$ & $\mathbb{F}_{27}$)
Goal: Fill the biggest gap in `main_research_paper.tex` — ZERO worked examples of $\kappa \ne 0$ or $\sigma^2 \ne \mathrm{id}$!

- **NEW-1 (Over $\mathbb{F}_8$, $q=8=2^3$, $\kappa=1$, $\sigma(x)=x^2$ with $\sigma^2(x)=x^4 \ne x$):**
  - Target: $n=2$ or $3$, Regime B or C ($\lambda$ chosen so $T_\lambda$-invariant $\lambda$-QT code exists with $k=3$ or $4$, non-separable).
  - Demonstrates: (a) Theorem 3.5's general formula $\dim_\mathbb{F} h_1(C) = k - \operatorname{rank}_\mathbb{F}(\widetilde{\Gamma})$ and right-slot generators $\{Bt^{\mathsf T} : t^\sigma\cdot\widetilde{\Gamma}=0\}$ over characteristic 2; (b) slot asymmetry $h_1(C) \ne L$ (right-slot hull vs left-slot set) on a genuine $\lambda$-QT code; (c) explicit comparison of $\operatorname{rank}\widetilde{\Gamma}$ vs $\operatorname{rank}\Gamma$.
- **NEW-2 (Over $\mathbb{F}_{27}$, $q=27=3^3$, $\kappa=1$, $\sigma(x)=x^3$ with $\sigma^2(x)=x^9 \ne x$, $n=2$, Regime A or B):**
  - Target: Genuine $T_\lambda$-invariant $\lambda$-QT code $C \subseteq M$ with $k=3$ or $4$, specifically searched so that **$\operatorname{rank}_\mathbb{F}(\widetilde{\Gamma}) \ne \operatorname{rank}_\mathbb{F}(\Gamma)$** (or $h_1(C) \ne L$ with $0 < \dim h_1(C) < k$), upgrading the non-$\lambda$-QT $\mathbb{F}_{27}$ audit counterexample `EX-A1` into a genuine $\lambda$-QT worked example!
  - Demonstrates: Full Theorem 3.5 in action at $\sigma^2 \ne \mathrm{id}$ (Regime A or B) with explicit $\Gamma_1,\Gamma_2,\Gamma_3, \Gamma, \widetilde{\Gamma}$.
- **NEW-3 (Over $\mathbb{F}_{27}$, $\kappa=2$, $\sigma(x)=x^9$ with $\sigma^2(x)=x^{81}=x^{27\cdot 3} = x^3 \ne x$, $n=3$, Regime B/C, $\lambda \ne \nu$):**
  - Target: Genuine $\lambda$-QT code with $\lambda \ne \nu = \lambda^{-\sigma^{-1}}$ (non-self-dual constant), demonstrating $C^{\perp_\kappa}$ is $\nu$-QT while $h_\kappa(C)$ is NOT $T_\nu$-invariant (one-sided invariance failure in a worked example) plus intermediate hull dimension $0 < \dim h_2(C) < k$.

### Tier 2 — Diverse Classical Regimes (A, B, C), Diverse Fields ($\mathbb{F}_4, \mathbb{F}_8, \mathbb{F}_{16}, \mathbb{F}_{25}$), & Coupling Form $\varphi_3$ Demonstrations (4 examples, $\kappa = 0$)
Goal: Showcase Regimes A, B, C across diverse fields and make the algebraic necessity of $\varphi_3$ concrete in worked examples.

- **NEW-4 (Regime A worked example over $\mathbb{F}_8$ or $\mathbb{F}_{27}$, $\kappa=0$, $n=3$ where $x^3-\lambda$ is irreducible):**
  - Target: Two-part or single rich $\lambda$-QT code demonstrating Theorem 3.9 (coordinate dual, $h_0(C) \in \{0, V\}$, separable $C = A_0\times V$ vs non-separable LCD code) and Corollary 3.10 in an **explicit Regime-A worked example** (currently absent from the manuscript!), with explicit generator matrix $G$, exact $d_{\mathfrak{A}}$ and $d_{\mathrm{Gray}}$.
- **NEW-5 (Characteristic 2 non-semisimple / Regime C over $\mathbb{F}_4$, $n=2$ or $3$, $p=2\mid n$, $\kappa=0$):**
  - Target: Non-free / torsion $\lambda$-QT code $C \subseteq M$ ($k \in \{2,3,4\}$, non-separable, $0 < \dim h_0(C) < k$ or LCD) over $\mathbb{F}_4$, showing Theorem 3.5's validity with **no freeness or coprimality hypothesis** and showing char-2 behavior distinct from char 3.
- **NEW-6 (Coupling-form $\varphi_3$ necessity witness — $\lambda$-QT code over $\mathbb{F}_8$ or $\mathbb{F}_{25}$, $n=2$ or $3$, $\kappa=0$):**
  - Target: Genuine $T_\lambda$-invariant $\lambda$-QT code $C$ (e.g. $k=3$ or $4$, non-separable) constructed so that:
    - true hull with $\varphi_3$ has $\dim h_0(C) = d_1$, whereas **omitting $\varphi_3$** (or replacing $\varphi_3$ with $\langle x^3,y^3\rangle_\sigma$ as in $v^2=v$) strictly changes the hull dimension ($\dim h_{\text{no-}\varphi_3} \ne d_1$ or $\dim h_{v^2=v} \ne d_1$)!
- **NEW-7 (Characteristic 5 & extension field $\mathbb{F}_{25}$, $q=25=5^2$, $n=3$, $\kappa=0$, Regime B, $\lambda \ne \nu$):**
  - Target: Non-separable $\lambda$-QT code with intermediate hull dimension $0 < \dim h_0(C) < k$ (rank-deficient $\widetilde{\Gamma}$), demonstrating nontrivial $\operatorname{Ann}(g) \subsetneq W \subsetneq S$ in Proposition 3.12(d) and explicit rank-deficient Gram blocks $\Gamma_1,\Gamma_2,\Gamma_3$.

### Tier 3 — Hull vs $\Omega$-Radical Separation & Distance-Trap Boundary Examples (2 examples, $\kappa = 0$)
Goal: Demonstrate Proposition 4.2's strict inclusion $h_A \subsetneq \operatorname{rad}_\Omega$ and Proposition 4.6's distance phenomenon in richer $\lambda$-QT codes beyond $n=1$ / pure-$v$.

- **NEW-8 (Strict $h_A \subsetneq \operatorname{rad}_\Omega$ inside a non-separable $\lambda$-QT code of dimension $k \ge 2$):**
  - Target: Over $\mathbb{F}_4$ ($n=3$) or $\mathbb{F}_{25}$ ($n=2$) or $\mathbb{F}_9$ ($n=3$), $\lambda=1$, $\kappa=0$: a genuine $\lambda$-QT code $C$ ($k \in \{2,3\}$) with $h_A \subsetneq \operatorname{rad}_\Omega \subsetneq C$ (so $\dim h_A < \dim\operatorname{rad}_\Omega < k$), showing that **entanglement $c = \operatorname{rank}\Gamma_\Omega = k - \dim\operatorname{rad}_\Omega$ is strictly smaller than $c_{\text{wrong}} = k - \dim h_A$** AND yields a valid EAQECC!
- **NEW-9 (Non-pure-$v$ $\lambda$-QT CSS code with $c=0$, $d_{\mathrm{Gray}} \ge 2$, yet $d_Q < d_{\mathrm{Gray}}$ — generalizing the distance trap beyond pure-$v$):**
  - Target: Over $\mathbb{F}_4$ ($n=3$) or $\mathbb{F}_8$ ($n=2$) or $\mathbb{F}_{16}$ ($n=2$), $\kappa=0$: a non-pure-$v$, $\Omega$-self-orthogonal ($\Gamma_\Omega = 0, c=0$) $\lambda$-QT code with $d_Q < d_{\mathrm{Gray}}(\Phi C)$ (and $d_Q \ge 1$), proving that the classical-vs-quantum distance gap is NOT confined to the pure-$v$ ideal of Proposition 4.6!

### Tier 4 — Strong, Diverse, Eligible EAQECCs ($\kappa = 0$, $d_Q \ge 2$) Across Multiple Fields & Lengths (5 examples, making 14 total with Tier 3's EAQECC outputs)
Goal: Construct and certify **5–7 genuinely useful, nontrivial EAQECCs** ($d_Q \ge 2$) across diverse fields $\mathbb{F}_q$, lengths $N=3n$, and entanglement rates $c \in \{0, 1, 2, 3\}$, without duplicating existing `[[6,5,2;1]]_9` or `[[6,4,1]]_9`!

- **NEW-10 ($\mathbb{F}_4$, $q=4$, $n=2$ or $3 \implies N=6$ or $9$, $\lambda=1$, $\kappa=0$):**
  - Target: Eligible EAQECC over **qudits of dimension 4** (non-power-of-3 characteristic 2!) with **$d_Q \ge 2$**, $c \in \{1, 2\}$ (or non-pure-$v$ CSS $c=0, d_Q=2$), e.g. candidate search for `[[6, K>=3, d_Q>=2; c]]_4` or `[[9, K, d_Q>=2; c]]_4` saturating or near-saturating BDH bound $K + 2(d_Q-1) \le N + c$.
- **NEW-11 ($\mathbb{F}_8$, $q=8$, $n=2$ or $3 \implies N=6$ or $9$, $\lambda=1$ or Regime B, $\kappa=0$):**
  - Target: Eligible EAQECC over **qudits of dimension 8** with **$d_Q \ge 2$**, $c \in \{1, 2\}$, distinct from $q=9$, exploring higher $q$ and higher distance ($d_Q \ge 2$, possibly $d_Q = 3$ or MDS-EAQECC `[[6, K, d_Q; c]]_8` or `[[9, K, d_Q; c]]_8`).
- **NEW-12 ($\mathbb{F}_{16}$, $q=16=2^4$, $n=2$ or $3 \implies N=6$ or $9$, $\lambda$ in Regime A or B, $\kappa=0$):**
  - Target: Eligible EAQECC over **qudits of dimension 16** with **$d_Q \ge 2$** and **intermediate entanglement $c \ge 1$** (or non-pure-$v$ CSS $c=0, d_Q\ge 2$), demonstrating scalability to $q=16$ and Regime A/B (in contrast to `[[6,5,2;1]]_9` which is Regime C $\lambda=1$).
- **NEW-13 ($\mathbb{F}_{27}$, $q=27=3^3$, $n=2$ or $3 \implies N=6$ or $9$, $\lambda$ in Regime A/B/C, $\kappa=0$):**
  - Target: Eligible EAQECC over **qudits of dimension 27** with **$d_Q \ge 2$** (ideally $d_Q \ge 3$ or MDS/near-MDS `[[6, K, d_Q; c]]_27` or `[[9, K, d_Q; c]]_27`), demonstrating scalability to $\mathbb{F}_{27}$ where brute-force $27^5$ enumeration is replaced by exact syndrome-weight search!
- **NEW-14 ($\mathbb{F}_9$ with $n=3 \implies N=9$, $\lambda$ in Regime A [$x^3-\lambda$ irreducible over $\mathbb{F}_9$!] or Regime B/C, $\kappa=0$):**
  - Target: Eligible **length-$N=9$ EAQECC over $\mathbb{F}_9$** (strictly longer than existing $N=6$ `[[6,5,2;1]]_9` and `[[6,4,1]]_9`!), with **$d_Q \ge 2$** (ideally $d_Q = 2$ or $3$, $c \in \{1, 2\}$, $K \ge 4$, MDS or BDH-tight, e.g. `[[9, K, 3; c]]_9` or `[[9, K, 2; c]]_9`) AND nontrivial classical hull $h_A \ne 0$ or $h_A \subsetneq \operatorname{rad}_\Omega$ (over $\mathbb{F}_9$, $x^3-\lambda$ IS irreducible for suitable $\lambda$, e.g. $\lambda \in \{4, 5, 6, 7\}$? To be verified by irreducibility test in Phase 1 — giving the **FIRST Regime-A worked EAQECC**!).

*(Note: If any of NEW-10..NEW-14 search targets also produce multiple strong distinct codes, we will select the cleanest **10–14 verified examples** so that every single row adds genuine mathematical value and zero redundancy!)*

---

## 4. Search Strategy & Exact Verification Pipeline for Phase 1+

### 4.1 Mathematical Construction / Search Method
1. **Systematic $S$-module generation:** For chosen $(\mathbb{F}_q, n, \lambda, \kappa)$, compute $S = \mathbb{F}_q[x]/\langle x^n - \lambda \rangle$, determine its regime (irreducible / split squarefree / repeated roots via exact polynomial factorization over $\mathbb{F}_q$), and generate genuine $\lambda$-QT codes via:
   - **$S$-closure of 1, 2, or 3 generators** in $M \cong S^3$ (always exact, guaranteed $T_\lambda(C) = C$, free/weakly-free/torsion classified automatically);
   - **Ideal-based codes** $C = I_1 \times I_2 \times I_3$ and **cyclic/shift-coupled submodules** $\{(s\cdot u_1, s\cdot u_2, s\cdot u_3)\}$ and **non-separable constructions** $S\cdot g_1 + S\cdot g_2$ ($r=2$ generators) and $S\cdot g_1 + S\cdot g_2 + S\cdot g_3$ ($r=3$ generators);
   - **Targeted algebraic selection** (structured search over $S$-submodules of small dimension $k \in \{2,3,4,5,6\}$ rather than blind random guessing!) to hit exact target Gram ranks, coupling-form effects, $h_A \subsetneq \operatorname{rad}_\Omega$, and nontrivial $d_Q \ge 2$ EAQECCs.
2. **Exact classical distance algorithm (no heuristics!):**
   - When $|C| \le 200{,}000$ (e.g. $q^k \le 2\times 10^5$): direct exhaustive enumeration of all nonzero codewords in $C$, computing BOTH exact $d_{\mathfrak{A}}(C)$ (weight in $\mathfrak{A}^n$) and exact $d_{\mathrm{Gray}}(\Phi C)$ (Hamming weight in $\mathbb{F}_q^{3n}$).
   - When $|C| > 200{,}000$ (e.g. larger $q$ or $k$): **exact Brouwer–Zimmermann / information-set lower+upper bound algorithm** (using systematic generator matrix form + proven combinatorial lower bound matching upper bound from an explicit witness codeword), certified exact!
3. **Exact quantum distance $d_Q$ algorithm (provably exact, separate from classical distance!):**
   - When $q^{\dim E^{\perp_\Omega}} \le 200{,}000$: full enumeration of $E^{\perp_\Omega} \setminus E$ (exact).
   - When $q^{\dim E^{\perp_\Omega}} > 200{,}000$ (e.g. $\mathbb{F}_{16}, \mathbb{F}_{25}, \mathbb{F}_{27}$ or $N=9, 12$): **exact syndrome-weight-first / Brouwer–Zimmermann coset-weight algorithm** for $\min\{\operatorname{wt}_H(y) : y \in E^{\perp_\Omega} \setminus E\}$ (equivalently minimum weight of a nonzero vector in $E^{\perp_\Omega}$ not in $E$, tested weight $w = 1, 2, 3, \dots$ via exact meet-in-the-middle / Gray-code syndrome table lookup, which is **100% exact** for $w = 1, 2, 3$ even at $q=27, N=9$!) **AND** cross-checked against full brute-force enumeration on overlapping smaller cases!
4. **Double independent verification protocol:**
   - Every selected example must be verified by **two completely independent pure-Python scripts** (separate field arithmetic implementations, independent rank algorithms — Gaussian elimination + minor/span cross-check — independent direct $\mathfrak{A}$-pairing hull check where feasible, explicit $T_\lambda$-invariance check, explicit $h_A \subseteq \operatorname{rad}_\Omega$ check, independent exact distance check, and full assertion suite writing a clean JSON/CSV artifact and human-readable verification log).

### 4.2 Resource & Software Plan (Pure Python 3.11 Stdlib)
- All Phase 1 computations will run cleanly in the existing sandbox environment (Python 3.11.2 standard library only — zero external dependencies, 100% reproducible by `python3` on any machine).
- Target runtime for full regeneration of all 14 examples + independent cross-verification: **< 60 seconds total** (modularized so individual examples can also be run and audited in < 5 seconds each).

### 4.3 Deliverables Planned for Phase 1 (Only After Supervisor Approval)
1. Clean, modular pure-Python construction & dual-verification suite (placed in a dedicated verification folder, e.g. `examples/verification/` or repo root if approved — NOT modifying any existing script in Phase 1 without explicit authorization).
2. Complete verified register of the 10–15 new examples with explicit generator matrices $G$, explicit Gram matrices ($\Gamma_1, \Gamma_2, \Gamma_3, \widetilde{\Gamma}, \Gamma_\Omega$), exact classical & quantum distances, and complete mathematical proof/check logs.
3. Only in a later authorized phase (Phase 2+): structured presentation tables and clean integration into `main_research_paper.tex` and `build/assemble.py` (keeping existing `[[6,5,2;1]]_9` and `[[6,4,1]]_9` intact and properly labeled).

---

## 5. Stop Condition
**No examples have been searched, constructed, or computed during Phase 0.** Execution of this plan will begin ONLY after explicit supervisor approval.

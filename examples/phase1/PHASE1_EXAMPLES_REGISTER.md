# Phase 1 — Complete Register of 15 New Quantum Twist (λ-QT) Code Examples (`PHASE1_EXAMPLES_REGISTER.md`)

**Branch:** `arena/fbca6d70-skew-twist`  
**Verification Standard:** 100% Independent Dual-Engine Exact Verification (`Engine A == Engine B`, zero shared code, pure Python 3.11 standard library only, **zero Monte Carlo sampling**).  
**Authoritative Definitions:** `main_research_paper.tex` (READ-ONLY in Phase 1) & `examples/phase0/MATHEMATICAL_CONVENTIONS_AUDIT.md`.  
**Strict Existing-Example Exclusion:** Manuscript Example 4.5 (`[[6,5,2;1]]_9`, `BASE-01`), Example 4.7 (`[[6,4,1;0]]_9`, `BASE-02`), and repository examples `EX-A1`–`EX-A7` are **strictly excluded** from the 15 new examples and listed separately in §1.2 as dual-engine regression baselines.

## 1. Master Summary of All 15 Genuinely New λ-QT Examples (`EX-01`–`EX-15`)

### 1.1 Master Table (`EX-01`–`EX-15`)

| ID | Field 𝔽_q | n (N) | λ (ν) | κ (ord σ) | Reg | k | r(Γ̃) | dim h_κ(C) (dir) | dim L (h=L?) | d_𝔄 | d_Gray | EAQECC (κ=0 only) | Status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **EX-01** | F8 | 2 (6) | `3 (α + 1)` (`4 (α^2)`) | 1 (3) | C | 3 | 2 | 1 (1) | 1 (**No**) | 1 | 1 | N/A (κ≠0) | PASS (A=B) |
| **EX-02** | F8 | 2 (6) | `3 (α + 1)` (`4 (α^2)`) | 1 (3) | C | 3 | 2 | 1 (1) | 1 (Yes) | 2 | 2 | N/A (κ≠0) | PASS (A=B) |
| **EX-03** | F4 | 2 (6) | `2 (α)` (`2 (α)`) | 1 (2) | C | 4 | 2 | 2 (2) | 2 (Yes) | 1 | 1 | N/A (κ≠0) | PASS (A=B) |
| **EX-04** | F9 | 2 (6) | `3 (α)` (`3 (α)`) | 1 (2) | B | 4 | 2 | 2 (2) | 2 (Yes) | 1 | 1 | N/A (κ≠0) | PASS (A=B) |
| **EX-05** | F27 | 3 (9) | `2 (2)` (`2 (2)`) | 1 (3) | C | 3 | 2 | 1 (1) | 1 (Yes) | 3 | 3 | N/A (κ≠0) | PASS (A=B) |
| **EX-06** | F16 | 2 (6) | `1 (1)` (`1 (1)`) | 1 (4) | C | 3 | 2 | 1 (1) | 1 (Yes) | 1 | 1 | N/A (κ≠0) | PASS (A=B) |
| **EX-07** | F4 | 4 (12) | `1 (1)` (`1 (1)`) | 0 (1) | C | 3 | 2 | 1 (1) | 1 (Yes) | 5 | 7 | `[[12,8,2;2]]_4` | PASS (A=B) |
| **EX-08** | F4 | 3 (9) | `2 (α)` (`3 (α + 1)`) | 0 (1) | A | 3 | 3 | 0 (0) | 0 (Yes) | 4 | 5 | `[[9,5,3;2]]_4` | PASS (A=B) |
| **EX-09** | F4 | 3 (9) | `1 (1)` (`1 (1)`) | 0 (1) | B | 3 | 3 | 0 (0) | 0 (Yes) | 4 | 5 | `[[9,3,2;0]]_4` | PASS (A=B) |
| **EX-10** | F8 | 2 (6) | `3 (α + 1)` (`6 (α^2 + α)`) | 0 (1) | C | 2 | 2 | 0 (0) | 0 (Yes) | 3 | 5 | `[[6,3,3;1]]_8` | PASS (A=B) |
| **EX-11** | F8 | 2 (6) | `3 (α + 1)` (`6 (α^2 + α)`) | 0 (1) | C | 4 | 4 | 0 (0) | 0 (Yes) | 2 | 3 | `[[6,2,5;4]]_8` | PASS (A=B) |
| **EX-12** | F27 | 2 (6) | `2 (2)` (`2 (2)`) | 0 (1) | A | 2 | 2 | 0 (0) | 0 (Yes) | 3 | 5 | `[[6,4,3;2]]_27` | PASS (A=B) |
| **EX-13** | F16 | 2 (6) | `1 (1)` (`1 (1)`) | 0 (1) | C | 3 | 3 | 0 (0) | 0 (Yes) | 2 | 4 | `[[6,2,4;2]]_16` | PASS (A=B) |
| **EX-14** | F25 | 2 (6) | `2 (2)` (`3 (3)`) | 0 (1) | B | 3 | 3 | 0 (0) | 0 (Yes) | 2 | 4 | `[[6,3,4;3]]_25` | PASS (A=B) |
| **EX-15** | F4 | 3 (9) | `1 (1)` (`1 (1)`) | 0 (1) | B | 5 | 2 | 3 (3) | 3 (Yes) | 1 | 1 | `[[9,1,3;2]]_4` | PASS (A=B) |

**Coverage Summary (Dual-Engine Verified):**
- **Total genuinely new examples:** 15 (`EX-01`–`EX-15`).
- **Finite fields ($q = p^m, m \ge 2$):** F4, F8, F9, F16, F25, F27 ($q \in \{4, 8, 9, 16, 25, 27\}$, spanning characteristics $p \in \{2, 3, 5\}$ and extension degrees $m \in \{2, 3, 4\}$).
- **Block lengths:** $n \in \{2, 3, 4\}$ ($N = 3n \in \{6, 9, 12\}$).
- **Pairing regimes:** Regime A (2: `EX-08`, `EX-12`), Regime B (4: `EX-04`, `EX-09`, `EX-14`, `EX-15`), Regime C (9: `EX-01`, `EX-02`, `EX-03`, `EX-05`, `EX-06`, `EX-07`, `EX-10`, `EX-11`, `EX-13`).
- **Galois automorphisms:** $\kappa = 0$ (9 examples: `EX-07`–`EX-15`, EAQECC-eligible) and $\kappa \ne 0$ (6 examples: `EX-01`–`EX-06`, including $\sigma^2 = \mathrm{id}$ and non-involutory $\sigma^2 \ne \mathrm{id}$ of orders 3 and 4: `EX-01`, `EX-02`, `EX-05`, `EX-06`).
- **Hull dimensions realized:** $\dim h_\kappa(C) \in \{0, 1, 2, 3\}$.

### 1.2 Existing Manuscript Regression Baselines (EXCLUDED from New-Example Count)

| Baseline ID | Source | Field | n (N) | λ | κ | k | dim h_A | rad_Ω | c = rank Γ_Ω | K | d_Q | d_𝔄 | d_Gray | dim C^{⊥_0} (3n−k) | Dual-Engine Status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **BASE-01** | main_research_paper.tex Example 4.5 ([[6,5,2;1]]_9) | F9 | 2 (6) | `1 (1)` | 0 | 1 | 0 | 0 | 1 | 5 | 2 (`[[6,5,2;1]]_9`) | 4 | 6 | 3 (5) | PASS (A=B) |
| **BASE-02** | main_research_paper.tex Example 4.7 ([[6,4,1]]_9) | F9 | 2 (6) | `3 (α)` | 0 | 1 | 1 | 1 | 0 | 4 | 1 (`[[6,4,1;0]]_9`) | 2 | 2 | 5 (5) | PASS (A=B) |

Additional existing repository examples `EX-A1`–`EX-A7` (registered in `examples/phase0/EXISTING_EXAMPLES_REGISTER.md`) were explicitly audited and confirmed to have **zero overlap** with `EX-01`–`EX-15`.

## 2. Separate EAQECC Parameter Table — Strictly κ = 0 Eligible Examples (`EX-07`–`EX-15`)

> **Strict EAQECC Eligibility Policy:** Following `main_research_paper.tex` Section 4 (Theorem 4.3) and `examples/phase0/MATHEMATICAL_CONVENTIONS_AUDIT.md`, entanglement-assisted quantum error-correcting code (EAQECC) parameters are defined and reported **strictly for $\kappa = 0$ ($\sigma = \mathrm{id}$)** using the symmetric bilinear form $\Omega = \varphi_1 + \varphi_2 + \varphi_3$, $c = \operatorname{rank}(\Gamma_\Omega)$, $K = N - k_E + c$, and exact $d_Q = \min\{\operatorname{wt}_H(y) : y \in E^{\perp_\Omega} \setminus E\}$ (Hamming weight `wt_H` in $\mathbb{F}_q^N$ per Theorem 4.3(c) L1088–1093). **No EAQECC parameters are fabricated for $\kappa \ne 0$ codes `EX-01`–`EX-06`.**

| ID | 𝔽_q | N | k_E | h_A | rad_Ω | c = rank Γ_Ω | c_wrong (using h_A) | K = N−k_E+c | Exact d_Q (wt_H) | Pure / Impure | EAQECC [[N,K,d_Q;c]]_q | BDH K+2(d_Q−1) ≤ N+c (2d_Q≤N+2?) | Unassisted ≤ N? | CSS (c=0) vs Ent.-Assisted | d_𝔄 / d_Gray |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **EX-07** | F4 | 12 | 3 | 1 | 1 | **2** | 2 | 8 | **2** | Pure | `[[12,8,2;2]]_4` | 10 ≤ 14 | Yes | Ent.-assisted | 5 / 7 |
| **EX-08** | F4 | 9 | 3 | 0 | 1 | **2** | 3 | 5 | **3** | Pure | `[[9,5,3;2]]_4` | 9 ≤ 11 | Yes | Ent.-assisted | 4 / 5 |
| **EX-09** | F4 | 9 | 3 | 0 | 3 | **0** | 3 | 3 | **2** | Pure | `[[9,3,2;0]]_4` | 5 ≤ 9 | Yes | CSS (unassisted) | 4 / 5 |
| **EX-10** | F8 | 6 | 2 | 0 | 1 | **1** | 2 | 3 | **3** | Pure | `[[6,3,3;1]]_8` | 7 ≤ 7 (MDS!) | **No (Strictly EA)** | Ent.-assisted (strictly EA) | 3 / 5 |
| **EX-11** | F8 | 6 | 4 | 0 | 0 | **4** | 4 | 2 | **5** | Pure | `[[6,2,5;4]]_8` | Outside 2d_Q≤N+2 (10 ≤ 10; GHW) | **No (Strictly EA)** | Ent.-assisted (strictly EA) | 2 / 3 |
| **EX-12** | F27 | 6 | 2 | 0 | 0 | **2** | 2 | 4 | **3** | Pure | `[[6,4,3;2]]_27` | 8 ≤ 8 (MDS!) | **No (Strictly EA)** | Ent.-assisted (strictly EA) | 3 / 5 |
| **EX-13** | F16 | 6 | 3 | 0 | 1 | **2** | 3 | 2 | **4** | Pure | `[[6,2,4;2]]_16` | 8 ≤ 8 (MDS!) | **No (Strictly EA)** | Ent.-assisted (strictly EA) | 2 / 4 |
| **EX-14** | F25 | 6 | 3 | 0 | 0 | **3** | 3 | 3 | **4** | Pure | `[[6,3,4;3]]_25` | 9 ≤ 9 (MDS!) | **No (Strictly EA)** | Ent.-assisted (strictly EA) | 2 / 4 |
| **EX-15** | F4 | 9 | 5 | 3 | 3 | **2** | 2 | 1 | **3** | **Impure** | `[[9,1,3;2]]_4` | 5 ≤ 11 | Yes | Ent.-assisted | 1 / 1 |

Key EAQECC structural highlights:
- **4 BDH-Saturated MDS EAQECCs across 4 distinct fields (`EX-10` in 𝔽_8, `EX-12` in 𝔽_27, `EX-13` in 𝔽_16, `EX-14` in 𝔽_25)** — all 4 are **pure** and **strictly entanglement-assisted** (violating the unassisted quantum Singleton bound $K + 2(d_Q-1) > N$).
- **4 Strict Hull-vs-Radical Separations (`h_A ⊊ rad_Ω` → `c ≠ k_E − dim h_A`)**: `EX-08` ($h_A=0 < \operatorname{rad}_\Omega=1$, $c=2$ vs wrong $3$), `EX-09` ($h_A=0 < \operatorname{rad}_\Omega=3$, $c=0$ vs wrong $3$), `EX-10` ($h_A=0 < \operatorname{rad}_\Omega=1$, $c=1$ vs wrong $2$), `EX-13` ($h_A=0 < \operatorname{rad}_\Omega=1$, $c=2$ vs wrong $3$).
- **Both Directions of the Quantum Distance Trap ($d_Q \ne d_{\mathrm{Gray}}$)**: `EX-07` ($2 < 7$), `EX-08` ($3 < 5$), `EX-09` ($2 < 5$, pure CSS), `EX-10` ($3 < 5$), and `EX-12` ($3 < 5$) have $d_Q < d_{\mathrm{Gray}}$, whereas `EX-11` (`[[6,2,5;4]]_8`, $5 > 3$) and `EX-15` (`[[9,1,3;2]]_4`, $3 > 1$) have $d_Q > d_{\mathrm{Gray}}$; `EX-13` ($4 = 4$) and `EX-14` ($4 = 4$) have $d_Q = d_{\mathrm{Gray}}$.
- **Degenerate / Impure EAQECC**: `EX-15` (`[[9,1,3;2]]_4`) has $\min\operatorname{wt}_H(E^{\perp_\Omega}\setminus\{0\}) = 1 < d_Q = 3$ because all weight-1 and weight-2 dual vectors lie inside $h_\Omega = \operatorname{rad}_\Omega$ (dim 3).

## 3. Complete 21-Item Detailed Records for Each Genuinely New Example (`EX-01`–`EX-15`)

**Notation & Element Encoding Convention:** Every finite field element `a (poly)` denotes internal integer code `a` in `0..q-1` and its unique canonical polynomial in `α` over 𝔽_p. Profile coordinates are written `(u_1..u_n | d0_1..d0_n | d1_1..d1_n)` for `(u | d^0 | d^1) ∈ S^3`, with `Φ(u | d^0 | d^1) = (u, d^0 + v d^1) ∈ 𝔽_q^{3n}`.

---

### EX-01 — Right-Slot vs Left-Slot Hull Asymmetry under Non-Involution (σ²≠id, λ≠ν)

**Rationale:** Genuine T_λ-invariant λ-QT code over F_8 with κ=1 (σ^2≠id, λ=α+1≠α^2=ν) where the right-slot hull h_κ(C) strictly differs as a subspace from the naive left-slot hull L (h_1(C) ≠ L). Simultaneously demonstrates T_ν-invariance (True) vs non-T_λ-invariance (False) of h_1(C) and strict φ_3 ablation (true dim 1 vs omit-φ_3 dim 2, idempotent v²=v dim 0).

1. **ID:** `EX-01` (genuinely NEW; excluded from existing manuscript/repo examples).
2. **Finite field 𝔽_q & explicit irreducible polynomial:** `F_8 = F_2[α]/<α^3 + α + 1>` ($q = 8$, prime $p = 2$, extension degree $m = 3$; `α` denotes the root of the irreducible defining polynomial over 𝔽_2).
3. **Block length $n$ & profile length $N$:** $n = 2$, $N = 3n = 6$.
4. **QT parameter $\lambda$ (and $\nu$):** $\lambda = 3 (α + 1)$ (integer code `3`); $\nu = \lambda^{\sigma^{-1}} = 4 (α^2)$ (integer code `4`); quotient algebra `S = 𝔽_q[x]/⟨x^2 - (α + 1)⟩`.
5. **Twist parameters:** Constacyclic shift twist $T_\lambda(x) = \lambda x$ (`3 (α + 1)`), Galois twist $\kappa = 1$, blockwise $T_\lambda(a \mid d^0 \mid d^1) = (T_\lambda a \mid T_\lambda d^0 \mid T_\lambda d^1)$ in $M = S^3$ with mixed-alphabet algebra $\mathfrak{A} = \mathbb{F}_q \times D$, $D = \mathbb{F}_q[v]/\langle v^2 \rangle$.
6. **Galois automorphism $\sigma(x) = x^{p^\kappa}$ & order:** σ(x) = x^(p^1) = x^2; multiplicative order $\operatorname{ord}(\sigma) = 3$; $\sigma = \mathrm{id}$: `False`; $\sigma^2 = \mathrm{id}$: `False`; $\lambda = \nu$: `False`.
7. **Pairing regime A / B / C & factorization proof of $x^2 - \lambda$:** `x^2 - (α + 1) = (x + α^2 + α + 1)^2` over `F_8 = F_2[α]/<α^3 + α + 1>` (root(s): `α^2 + α + 1`; cofactor `1`, non-semisimple (repeated root, char p divides multiplicity)) → **Regime C** (partially split).
8. **$\kappa$ & EAQECC eligibility:** $\kappa = 1$ (`semilinear right-slot kappa-Galois (kappa=1)`); EAQECC eligibility: **NOT ELIGIBLE** ($\kappa \ne 0$; classical $\kappa$-Galois $\lambda$-QT code only — no EAQECC parameters fabricated per manuscript Section 4).
9. **Explicit generator matrix (raw & canonical RREF basis in profile coordinates `(u | d^0 | d^1)`):**
   - **Raw $S$-generating tuple(s):**
     ```text
     (0 (0), 0 (0) | 0 (0), 0 (0) | 0 (0), 1 (1))
     (0 (0), 0 (0) | 1 (1), 4 (α^2) | 0 (0), 1 (1))
     ```
   - **Canonical RREF basis $B$:**
     ```text
     (0 (0), 0 (0) | 1 (1), 4 (α^2) | 0 (0), 0 (0))
     (0 (0), 0 (0) | 0 (0), 0 (0) | 1 (1), 0 (0))
     (0 (0), 0 (0) | 0 (0), 0 (0) | 0 (0), 1 (1))
     ```
10. **Code dimension $k$:** $k = 3$ ($|C| = q^k = 512$ codewords; generators linearly independent: `True`); structure: **separable, pure_v=False, pure_u=False, V_subseteq_C=True** ($\dim\pi_1 C = 0$, $\dim\pi_2 C = 3$, $\dim d^0 = 1$, $\dim d^1 = 2$, separable: `True`, pure-$u$: `False`, pure-$v$: `False`, $V \subseteq C$: `True`).
11. **Explicit $T_\lambda$-invariance verification:** $T_\lambda(B) \subseteq C$ (`True`) and $T_\lambda^{-1}(B) \subseteq C$ verified exhaustively across all 512 codewords in both engines (`all_codewords_verified=True`); $T_\nu$-invariant: `False`; dual $C^{\perp_\kappa}$ $T_\lambda$-invariant: `False`, $T_\nu$-invariant: `True`; hull $h_\kappa(C)$ $T_\lambda$-invariant: `False`, $T_\nu$-invariant: `True`.
12. **Gram components $\Gamma_1, \Gamma_2, \Gamma_3$ ($k \times k$, $(\Gamma_i)_{a,b} = \varphi_i(b_a, b_b)$):**
   - $\Gamma_1$:
     ```text
     [ 0 (0), 0 (0), 0 (0) ]
     [ 0 (0), 0 (0), 0 (0) ]
     [ 0 (0), 0 (0), 0 (0) ]
     ```
   - $\Gamma_2$:
     ```text
     [ 4 (α^2), 0 (0), 0 (0) ]
     [   0 (0), 0 (0), 0 (0) ]
     [   0 (0), 0 (0), 0 (0) ]
     ```
   - $\Gamma_3$:
     ```text
     [       0 (0), 1 (1), 4 (α^2) ]
     [       1 (1), 0 (0),   0 (0) ]
     [ 6 (α^2 + α), 0 (0),   0 (0) ]
     ```
13. **Combined Gram matrices $\widetilde{\Gamma}$ and $\Gamma$ ($k \times 3k$):** Convention: `Gamma_tilde = (Gamma_1^T | Gamma_2^T | Gamma_3^T) [right-slot, main_research_paper.tex Thm 3.5]`.
   - $\widetilde{\Gamma} = (\Gamma_1^T \mid \Gamma_2^T \mid \Gamma_3^T)$ (right-slot, Theorem 3.5(b)):
     ```text
     [ 0 (0), 0 (0), 0 (0), 4 (α^2), 0 (0), 0 (0),   0 (0), 1 (1), 6 (α^2 + α) ]
     [ 0 (0), 0 (0), 0 (0),   0 (0), 0 (0), 0 (0),   1 (1), 0 (0),       0 (0) ]
     [ 0 (0), 0 (0), 0 (0),   0 (0), 0 (0), 0 (0), 4 (α^2), 0 (0),       0 (0) ]
     ```
   - $\Gamma = (\Gamma_1 \mid \Gamma_2 \mid \Gamma_3)$:
     ```text
     [ 0 (0), 0 (0), 0 (0), 4 (α^2), 0 (0), 0 (0),       0 (0), 1 (1), 4 (α^2) ]
     [ 0 (0), 0 (0), 0 (0),   0 (0), 0 (0), 0 (0),       1 (1), 0 (0),   0 (0) ]
     [ 0 (0), 0 (0), 0 (0),   0 (0), 0 (0), 0 (0), 6 (α^2 + α), 0 (0),   0 (0) ]
     ```
14. **Combined Gram rank:** $\operatorname{rank}(\widetilde{\Gamma}) = 2$, $\operatorname{rank}(\Gamma) = 2$; partial ranks: $\operatorname{rank}\Gamma_1=0$, $\operatorname{rank}\Gamma_2=1$, $\operatorname{rank}\Gamma_3=2$, $\operatorname{rank}(\Gamma_1^T|\Gamma_2^T)=1$, $\operatorname{rank}(\Gamma_1^T|\Gamma_3^T)=2$, $\operatorname{rank}(\Gamma_2^T|\Gamma_3^T)=2$; ablation $\operatorname{rank}(\widetilde{\Gamma}_{v^2=v}) = 3$.
15. **Hull dimension via rank formula:** dim h_kappa(C) = k - rank(Gamma_tilde) $= 3 - 2 = 1$; canonical RREF hull basis: `(0 (0), 0 (0) | 0 (0), 0 (0) | 1 (1), 5 (α^2 + 1))`.
16. **Hull dimension via direct $\mathfrak{A}$-valued pairing computation (independent cross-check + left-slot $L$):** Direct linear-system solve $\{y \in C : \langle c, y \rangle_\kappa = 0\ \forall c \in C\}$ yields $\dim h_\kappa(C) = 1$; independent exhaustive codeword-pair enumeration yields $\dim h_\kappa(C) = 1$ (Engine A == Engine B: `True`, canonical RREF basis identical: `(0 (0), 0 (0) | 0 (0), 0 (0) | 1 (1), 5 (α^2 + 1))`); left-slot hull $L = \{y \in C : \langle y, c \rangle_\kappa = 0\ \forall c \in C\}$ has $\dim L = 1$, set equality $h_\kappa(C) = L$: `False`; ambient $\mathfrak{A}$-dual dimension $\dim C^{\perp_\kappa} = 3$ vs $3n - k = 3$ (Lemma 3.4 equality holds here: `True`).
17. **Classical profile minimum distance $d_{\mathfrak{A}}$ (EXACT) & witness:** $d_{\mathfrak{A}}(C) = 1$ (wt_A(a | d0 | d1) = wt_H(a) + |{j : (d0_j, d1_j) != (0,0)}| in [0, 2n]); exact witness codeword: `(0 (0), 0 (0) | 0 (0), 0 (0) | 0 (0), 1 (1))`; method: exhaustive_codeword_enumeration (100% exhaustive over all q^k = 512 codewords in BOTH Engine A and Engine B).
18. **Gray-image minimum distance $d_{\mathrm{Gray}}$ (EXACT) & witness:** $d_{\mathrm{Gray}}(\Phi(C)) = 1$ (wt_Gray(x) = wt_H(Phi(x)) in [0, 3n]); exact witness codeword: `(0 (0), 0 (0) | 0 (0), 0 (0) | 0 (0), 1 (1))`; method: exhaustive_codeword_enumeration (100% exhaustive over all q^k = 512 codewords in BOTH Engine A and Engine B).
19. **Full classical weight distributions (EXACT, complete enumerators over all $q^k$ codewords):**
    - **$d_{\mathfrak{A}}$ ($\mathfrak{A}$-weight $\operatorname{wt}_{\mathfrak{A}}$):** A_0=1; w=1: 14, w=2: 497 (total = 512).
    - **$d_{\mathrm{Gray}}$ (profile Hamming weight $\operatorname{wt}_H$):** A_0=1; w=1: 14, w=2: 56, w=3: 98, w=4: 343 (total = 512).
20. **Verification status:** **PASS (Dual-Engine Exact Agreement: Engine A == Engine B)** (`examples/phase1/engine_a.py (Python 3.11 stdlib)` vs `examples/phase1/engine_b.py (Python 3.11 stdlib, independent)`; `all_invariants_matched=True`). Ablation summary on this code: true $\dim h_\kappa = 1$, omit $\varphi_3 \to 2$ (changes hull dim: `True`), omit $\varphi_2 \to 1$, omit $\varphi_1 \to 1$, idempotent $v^2=v \to 0$ (changes hull dim: `True`).
21. **Transparent limitations / issues:**
    - EAQECC construction in main_research_paper.tex Section 4 is restricted to kappa=0 (sigma=id); here kappa=1 (order-3 Frobenius), so this example is verified as a classical κ-Galois λ-QT code only.
    - All manuscript pairing/hull theorems (Thm 3.3, Thm 3.5) verified cleanly; note global paper audit finding that Lemma 3.4 (dim C^{perp_kappa} = 3n-k) is false in general on other codes (documented separately in Phase 1 Audit section).

---

### EX-02 — Opposite One-Sided Hull Invariance (T_λ-inv=True, T_ν-inv=False) under λ≠ν

**Rationale:** Contrasts directly with EX-01: genuine λ-QT code over F_8 (κ=1, σ^2≠id, λ=α+1≠α^2=ν) with nontrivial distances d_Gray = d_A = 2 where h_1(C) IS invariant under T_λ (True) yet NOT invariant under T_ν (False), while h_1(C)=L here. Also demonstrates idempotent v²=v coupling ablation (true dim 1 vs idempotent dim 0).

1. **ID:** `EX-02` (genuinely NEW; excluded from existing manuscript/repo examples).
2. **Finite field 𝔽_q & explicit irreducible polynomial:** `F_8 = F_2[α]/<α^3 + α + 1>` ($q = 8$, prime $p = 2$, extension degree $m = 3$; `α` denotes the root of the irreducible defining polynomial over 𝔽_2).
3. **Block length $n$ & profile length $N$:** $n = 2$, $N = 3n = 6$.
4. **QT parameter $\lambda$ (and $\nu$):** $\lambda = 3 (α + 1)$ (integer code `3`); $\nu = \lambda^{\sigma^{-1}} = 4 (α^2)$ (integer code `4`); quotient algebra `S = 𝔽_q[x]/⟨x^2 - (α + 1)⟩`.
5. **Twist parameters:** Constacyclic shift twist $T_\lambda(x) = \lambda x$ (`3 (α + 1)`), Galois twist $\kappa = 1$, blockwise $T_\lambda(a \mid d^0 \mid d^1) = (T_\lambda a \mid T_\lambda d^0 \mid T_\lambda d^1)$ in $M = S^3$ with mixed-alphabet algebra $\mathfrak{A} = \mathbb{F}_q \times D$, $D = \mathbb{F}_q[v]/\langle v^2 \rangle$.
6. **Galois automorphism $\sigma(x) = x^{p^\kappa}$ & order:** σ(x) = x^(p^1) = x^2; multiplicative order $\operatorname{ord}(\sigma) = 3$; $\sigma = \mathrm{id}$: `False`; $\sigma^2 = \mathrm{id}$: `False`; $\lambda = \nu$: `False`.
7. **Pairing regime A / B / C & factorization proof of $x^2 - \lambda$:** `x^2 - (α + 1) = (x + α^2 + α + 1)^2` over `F_8 = F_2[α]/<α^3 + α + 1>` (root(s): `α^2 + α + 1`; cofactor `1`, non-semisimple (repeated root, char p divides multiplicity)) → **Regime C** (partially split).
8. **$\kappa$ & EAQECC eligibility:** $\kappa = 1$ (`semilinear right-slot kappa-Galois (kappa=1)`); EAQECC eligibility: **NOT ELIGIBLE** ($\kappa \ne 0$; classical $\kappa$-Galois $\lambda$-QT code only — no EAQECC parameters fabricated per manuscript Section 4).
9. **Explicit generator matrix (raw & canonical RREF basis in profile coordinates `(u | d^0 | d^1)`):**
   - **Raw $S$-generating tuple(s):**
     ```text
     (0 (0), 1 (1) | 0 (0), 0 (0) | 0 (0), 4 (α^2))
     (0 (0), 1 (1) | 0 (0), 0 (0) | 1 (1), 0 (0))
     ```
   - **Canonical RREF basis $B$:**
     ```text
     (1 (1), 0 (0) | 0 (0), 0 (0) | 0 (0), 6 (α^2 + α))
     (0 (0), 1 (1) | 0 (0), 0 (0) | 0 (0), 4 (α^2))
     (0 (0), 0 (0) | 0 (0), 0 (0) | 1 (1), 4 (α^2))
     ```
10. **Code dimension $k$:** $k = 3$ ($|C| = q^k = 512$ codewords; generators linearly independent: `True`); structure: **non-separable, pure_v=False, pure_u=False, V_subseteq_C=False** ($\dim\pi_1 C = 2$, $\dim\pi_2 C = 2$, $\dim d^0 = 0$, $\dim d^1 = 2$, separable: `False`, pure-$u$: `False`, pure-$v$: `False`, $V \subseteq C$: `False`).
11. **Explicit $T_\lambda$-invariance verification:** $T_\lambda(B) \subseteq C$ (`True`) and $T_\lambda^{-1}(B) \subseteq C$ verified exhaustively across all 512 codewords in both engines (`all_codewords_verified=True`); $T_\nu$-invariant: `False`; dual $C^{\perp_\kappa}$ $T_\lambda$-invariant: `True`, $T_\nu$-invariant: `True`; hull $h_\kappa(C)$ $T_\lambda$-invariant: `True`, $T_\nu$-invariant: `False`.
12. **Gram components $\Gamma_1, \Gamma_2, \Gamma_3$ ($k \times k$, $(\Gamma_i)_{a,b} = \varphi_i(b_a, b_b)$):**
   - $\Gamma_1$:
     ```text
     [ 1 (1), 0 (0), 0 (0) ]
     [ 0 (0), 1 (1), 0 (0) ]
     [ 0 (0), 0 (0), 0 (0) ]
     ```
   - $\Gamma_2$:
     ```text
     [ 0 (0), 0 (0), 0 (0) ]
     [ 0 (0), 0 (0), 0 (0) ]
     [ 0 (0), 0 (0), 0 (0) ]
     ```
   - $\Gamma_3$:
     ```text
     [ 0 (0), 0 (0), 0 (0) ]
     [ 0 (0), 0 (0), 0 (0) ]
     [ 0 (0), 0 (0), 0 (0) ]
     ```
13. **Combined Gram matrices $\widetilde{\Gamma}$ and $\Gamma$ ($k \times 3k$):** Convention: `Gamma_tilde = (Gamma_1^T | Gamma_2^T | Gamma_3^T) [right-slot, main_research_paper.tex Thm 3.5]`.
   - $\widetilde{\Gamma} = (\Gamma_1^T \mid \Gamma_2^T \mid \Gamma_3^T)$ (right-slot, Theorem 3.5(b)):
     ```text
     [ 1 (1), 0 (0), 0 (0), 0 (0), 0 (0), 0 (0), 0 (0), 0 (0), 0 (0) ]
     [ 0 (0), 1 (1), 0 (0), 0 (0), 0 (0), 0 (0), 0 (0), 0 (0), 0 (0) ]
     [ 0 (0), 0 (0), 0 (0), 0 (0), 0 (0), 0 (0), 0 (0), 0 (0), 0 (0) ]
     ```
   - $\Gamma = (\Gamma_1 \mid \Gamma_2 \mid \Gamma_3)$: identical to $\widetilde{\Gamma}$ on this code.
14. **Combined Gram rank:** $\operatorname{rank}(\widetilde{\Gamma}) = 2$, $\operatorname{rank}(\Gamma) = 2$; partial ranks: $\operatorname{rank}\Gamma_1=2$, $\operatorname{rank}\Gamma_2=0$, $\operatorname{rank}\Gamma_3=0$, $\operatorname{rank}(\Gamma_1^T|\Gamma_2^T)=2$, $\operatorname{rank}(\Gamma_1^T|\Gamma_3^T)=2$, $\operatorname{rank}(\Gamma_2^T|\Gamma_3^T)=0$; ablation $\operatorname{rank}(\widetilde{\Gamma}_{v^2=v}) = 3$.
15. **Hull dimension via rank formula:** dim h_kappa(C) = k - rank(Gamma_tilde) $= 3 - 2 = 1$; canonical RREF hull basis: `(0 (0), 0 (0) | 0 (0), 0 (0) | 1 (1), 4 (α^2))`.
16. **Hull dimension via direct $\mathfrak{A}$-valued pairing computation (independent cross-check + left-slot $L$):** Direct linear-system solve $\{y \in C : \langle c, y \rangle_\kappa = 0\ \forall c \in C\}$ yields $\dim h_\kappa(C) = 1$; independent exhaustive codeword-pair enumeration yields $\dim h_\kappa(C) = 1$ (Engine A == Engine B: `True`, canonical RREF basis identical: `(0 (0), 0 (0) | 0 (0), 0 (0) | 1 (1), 4 (α^2))`); left-slot hull $L = \{y \in C : \langle y, c \rangle_\kappa = 0\ \forall c \in C\}$ has $\dim L = 1$, set equality $h_\kappa(C) = L$: `True`; ambient $\mathfrak{A}$-dual dimension $\dim C^{\perp_\kappa} = 2$ vs $3n - k = 3$ (Lemma 3.4 equality holds here: `False`).
17. **Classical profile minimum distance $d_{\mathfrak{A}}$ (EXACT) & witness:** $d_{\mathfrak{A}}(C) = 2$ (wt_A(a | d0 | d1) = wt_H(a) + |{j : (d0_j, d1_j) != (0,0)}| in [0, 2n]); exact witness codeword: `(0 (0), 0 (0) | 0 (0), 0 (0) | 1 (1), 4 (α^2))`; method: exhaustive_codeword_enumeration (100% exhaustive over all q^k = 512 codewords in BOTH Engine A and Engine B).
18. **Gray-image minimum distance $d_{\mathrm{Gray}}$ (EXACT) & witness:** $d_{\mathrm{Gray}}(\Phi(C)) = 2$ (wt_Gray(x) = wt_H(Phi(x)) in [0, 3n]); exact witness codeword: `(0 (0), 0 (0) | 0 (0), 0 (0) | 1 (1), 4 (α^2))`; method: exhaustive_codeword_enumeration (100% exhaustive over all q^k = 512 codewords in BOTH Engine A and Engine B).
19. **Full classical weight distributions (EXACT, complete enumerators over all $q^k$ codewords):**
    - **$d_{\mathfrak{A}}$ ($\mathfrak{A}$-weight $\operatorname{wt}_{\mathfrak{A}}$):** A_0=1; w=2: 42, w=3: 168, w=4: 301 (total = 512).
    - **$d_{\mathrm{Gray}}$ (profile Hamming weight $\operatorname{wt}_H$):** A_0=1; w=2: 42, w=3: 168, w=4: 301 (total = 512).
20. **Verification status:** **PASS (Dual-Engine Exact Agreement: Engine A == Engine B)** (`examples/phase1/engine_a.py (Python 3.11 stdlib)` vs `examples/phase1/engine_b.py (Python 3.11 stdlib, independent)`; `all_invariants_matched=True`). Ablation summary on this code: true $\dim h_\kappa = 1$, omit $\varphi_3 \to 1$ (changes hull dim: `False`), omit $\varphi_2 \to 1$, omit $\varphi_1 \to 3$, idempotent $v^2=v \to 0$ (changes hull dim: `True`).
21. **Transparent limitations / issues:**
    - EAQECC construction in main_research_paper.tex Section 4 is restricted to kappa=0 (sigma=id); here kappa=1 (order-3 Frobenius), so this example is verified as a classical κ-Galois λ-QT code only.
    - Manuscript Audit Note: Under Def. 2.1 & Lemma 2.5, dim(C^{perp_kappa}) = 2 != 3 = 3n - k, demonstrating that Lemma 3.4 of main_research_paper.tex is false; Theorems 3.3, 3.5, and 4.3 (including h_kappa(C) = C cap C^{perp_kappa} and E^{perp_Omega}) are completely unaffected.

---

### EX-03 — Nonzero-κ Frobenius Involution (σ²=id) in Char 2 with Hull Dim 2 & Idempotent Ablation

**Rationale:** Genuine λ-QT code over F_4 with nontrivial involution κ=1 (σ(x)=x^2, σ^2=id), k=4, nontrivial hull dim 2 (rank 2). Shows rank(Gamma_tilde) == rank(Gamma) and h_1(C) == L identically when σ^2=id, while non-idempotent ideal parameter v²=α causes the naive v²=v formula to fail (true dim 2 vs idempotent dim 0).

1. **ID:** `EX-03` (genuinely NEW; excluded from existing manuscript/repo examples).
2. **Finite field 𝔽_q & explicit irreducible polynomial:** `F_4 = F_2[α]/<α^2 + α + 1>` ($q = 4$, prime $p = 2$, extension degree $m = 2$; `α` denotes the root of the irreducible defining polynomial over 𝔽_2).
3. **Block length $n$ & profile length $N$:** $n = 2$, $N = 3n = 6$.
4. **QT parameter $\lambda$ (and $\nu$):** $\lambda = 2 (α)$ (integer code `2`); $\nu = \lambda^{\sigma^{-1}} = 2 (α)$ (integer code `2`); quotient algebra `S = 𝔽_q[x]/⟨x^2 - (α)⟩`.
5. **Twist parameters:** Constacyclic shift twist $T_\lambda(x) = \lambda x$ (`2 (α)`), Galois twist $\kappa = 1$, blockwise $T_\lambda(a \mid d^0 \mid d^1) = (T_\lambda a \mid T_\lambda d^0 \mid T_\lambda d^1)$ in $M = S^3$ with mixed-alphabet algebra $\mathfrak{A} = \mathbb{F}_q \times D$, $D = \mathbb{F}_q[v]/\langle v^2 \rangle$.
6. **Galois automorphism $\sigma(x) = x^{p^\kappa}$ & order:** σ(x) = x^(p^1) = x^2; multiplicative order $\operatorname{ord}(\sigma) = 2$; $\sigma = \mathrm{id}$: `False`; $\sigma^2 = \mathrm{id}$: `True`; $\lambda = \nu$: `True`.
7. **Pairing regime A / B / C & factorization proof of $x^2 - \lambda$:** `x^2 - (α) = (x + α + 1)^2` over `F_4 = F_2[α]/<α^2 + α + 1>` (root(s): `α + 1`; cofactor `1`, non-semisimple (repeated root, char p divides multiplicity)) → **Regime C** (partially split).
8. **$\kappa$ & EAQECC eligibility:** $\kappa = 1$ (`semilinear right-slot kappa-Galois (kappa=1)`); EAQECC eligibility: **NOT ELIGIBLE** ($\kappa \ne 0$; classical $\kappa$-Galois $\lambda$-QT code only — no EAQECC parameters fabricated per manuscript Section 4).
9. **Explicit generator matrix (raw & canonical RREF basis in profile coordinates `(u | d^0 | d^1)`):**
   - **Raw $S$-generating tuple(s):**
     ```text
     (3 (α + 1), 1 (1) | 3 (α + 1), 1 (1) | 2 (α), 2 (α))
     (1 (1), 3 (α + 1) | 1 (1), 2 (α) | 2 (α), 1 (1))
     ```
   - **Canonical RREF basis $B$:**
     ```text
     (1 (1), 0 (0) | 0 (0), 0 (0) | 0 (0), 0 (0))
     (0 (0), 1 (1) | 0 (0), 0 (0) | 0 (0), 0 (0))
     (0 (0), 0 (0) | 1 (1), 2 (α) | 0 (0), 2 (α))
     (0 (0), 0 (0) | 0 (0), 0 (0) | 1 (1), 2 (α))
     ```
10. **Code dimension $k$:** $k = 4$ ($|C| = q^k = 256$ codewords; generators linearly independent: `True`); structure: **separable, pure_v=False, pure_u=False, V_subseteq_C=False** ($\dim\pi_1 C = 2$, $\dim\pi_2 C = 2$, $\dim d^0 = 1$, $\dim d^1 = 2$, separable: `True`, pure-$u$: `False`, pure-$v$: `False`, $V \subseteq C$: `False`).
11. **Explicit $T_\lambda$-invariance verification:** $T_\lambda(B) \subseteq C$ (`True`) and $T_\lambda^{-1}(B) \subseteq C$ verified exhaustively across all 256 codewords in both engines (`all_codewords_verified=True`); $T_\nu$-invariant: `True`; dual $C^{\perp_\kappa}$ $T_\lambda$-invariant: `True`, $T_\nu$-invariant: `True`; hull $h_\kappa(C)$ $T_\lambda$-invariant: `True`, $T_\nu$-invariant: `True`.
12. **Gram components $\Gamma_1, \Gamma_2, \Gamma_3$ ($k \times k$, $(\Gamma_i)_{a,b} = \varphi_i(b_a, b_b)$):**
   - $\Gamma_1$:
     ```text
     [ 1 (1), 0 (0), 0 (0), 0 (0) ]
     [ 0 (0), 1 (1), 0 (0), 0 (0) ]
     [ 0 (0), 0 (0), 0 (0), 0 (0) ]
     [ 0 (0), 0 (0), 0 (0), 0 (0) ]
     ```
   - $\Gamma_2$:
     ```text
     [ 0 (0), 0 (0), 0 (0), 0 (0) ]
     [ 0 (0), 0 (0), 0 (0), 0 (0) ]
     [ 0 (0), 0 (0), 0 (0), 0 (0) ]
     [ 0 (0), 0 (0), 0 (0), 0 (0) ]
     ```
   - $\Gamma_3$:
     ```text
     [ 0 (0), 0 (0), 0 (0), 0 (0) ]
     [ 0 (0), 0 (0), 0 (0), 0 (0) ]
     [ 0 (0), 0 (0), 0 (0), 0 (0) ]
     [ 0 (0), 0 (0), 0 (0), 0 (0) ]
     ```
13. **Combined Gram matrices $\widetilde{\Gamma}$ and $\Gamma$ ($k \times 3k$):** Convention: `Gamma_tilde = (Gamma_1^T | Gamma_2^T | Gamma_3^T) [right-slot, main_research_paper.tex Thm 3.5]`.
   - $\widetilde{\Gamma} = (\Gamma_1^T \mid \Gamma_2^T \mid \Gamma_3^T)$ (right-slot, Theorem 3.5(b)):
     ```text
     [ 1 (1), 0 (0), 0 (0), 0 (0), 0 (0), 0 (0), 0 (0), 0 (0), 0 (0), 0 (0), 0 (0), 0 (0) ]
     [ 0 (0), 1 (1), 0 (0), 0 (0), 0 (0), 0 (0), 0 (0), 0 (0), 0 (0), 0 (0), 0 (0), 0 (0) ]
     [ 0 (0), 0 (0), 0 (0), 0 (0), 0 (0), 0 (0), 0 (0), 0 (0), 0 (0), 0 (0), 0 (0), 0 (0) ]
     [ 0 (0), 0 (0), 0 (0), 0 (0), 0 (0), 0 (0), 0 (0), 0 (0), 0 (0), 0 (0), 0 (0), 0 (0) ]
     ```
   - $\Gamma = (\Gamma_1 \mid \Gamma_2 \mid \Gamma_3)$: identical to $\widetilde{\Gamma}$ on this code.
14. **Combined Gram rank:** $\operatorname{rank}(\widetilde{\Gamma}) = 2$, $\operatorname{rank}(\Gamma) = 2$; partial ranks: $\operatorname{rank}\Gamma_1=2$, $\operatorname{rank}\Gamma_2=0$, $\operatorname{rank}\Gamma_3=0$, $\operatorname{rank}(\Gamma_1^T|\Gamma_2^T)=2$, $\operatorname{rank}(\Gamma_1^T|\Gamma_3^T)=2$, $\operatorname{rank}(\Gamma_2^T|\Gamma_3^T)=0$; ablation $\operatorname{rank}(\widetilde{\Gamma}_{v^2=v}) = 4$.
15. **Hull dimension via rank formula:** dim h_kappa(C) = k - rank(Gamma_tilde) $= 4 - 2 = 2$; canonical RREF hull basis: `(0 (0), 0 (0) | 1 (1), 2 (α) | 0 (0), 2 (α))`, `(0 (0), 0 (0) | 0 (0), 0 (0) | 1 (1), 2 (α))`.
16. **Hull dimension via direct $\mathfrak{A}$-valued pairing computation (independent cross-check + left-slot $L$):** Direct linear-system solve $\{y \in C : \langle c, y \rangle_\kappa = 0\ \forall c \in C\}$ yields $\dim h_\kappa(C) = 2$; independent exhaustive codeword-pair enumeration yields $\dim h_\kappa(C) = 2$ (Engine A == Engine B: `True`, canonical RREF basis identical: `(0 (0), 0 (0) | 1 (1), 2 (α) | 0 (0), 2 (α))`, `(0 (0), 0 (0) | 0 (0), 0 (0) | 1 (1), 2 (α))`); left-slot hull $L = \{y \in C : \langle y, c \rangle_\kappa = 0\ \forall c \in C\}$ has $\dim L = 2$, set equality $h_\kappa(C) = L$: `True`; ambient $\mathfrak{A}$-dual dimension $\dim C^{\perp_\kappa} = 2$ vs $3n - k = 2$ (Lemma 3.4 equality holds here: `True`).
17. **Classical profile minimum distance $d_{\mathfrak{A}}$ (EXACT) & witness:** $d_{\mathfrak{A}}(C) = 1$ (wt_A(a | d0 | d1) = wt_H(a) + |{j : (d0_j, d1_j) != (0,0)}| in [0, 2n]); exact witness codeword: `(0 (0), 1 (1) | 0 (0), 0 (0) | 0 (0), 0 (0))`; method: exhaustive_codeword_enumeration (100% exhaustive over all q^k = 256 codewords in BOTH Engine A and Engine B).
18. **Gray-image minimum distance $d_{\mathrm{Gray}}$ (EXACT) & witness:** $d_{\mathrm{Gray}}(\Phi(C)) = 1$ (wt_Gray(x) = wt_H(Phi(x)) in [0, 3n]); exact witness codeword: `(0 (0), 1 (1) | 0 (0), 0 (0) | 0 (0), 0 (0))`; method: exhaustive_codeword_enumeration (100% exhaustive over all q^k = 256 codewords in BOTH Engine A and Engine B).
19. **Full classical weight distributions (EXACT, complete enumerators over all $q^k$ codewords):**
    - **$d_{\mathfrak{A}}$ ($\mathfrak{A}$-weight $\operatorname{wt}_{\mathfrak{A}}$):** A_0=1; w=1: 6, w=2: 24, w=3: 90, w=4: 135 (total = 256).
    - **$d_{\mathrm{Gray}}$ (profile Hamming weight $\operatorname{wt}_H$):** A_0=1; w=1: 6, w=2: 12, w=3: 24, w=4: 69, w=5: 90, w=6: 54 (total = 256).
20. **Verification status:** **PASS (Dual-Engine Exact Agreement: Engine A == Engine B)** (`examples/phase1/engine_a.py (Python 3.11 stdlib)` vs `examples/phase1/engine_b.py (Python 3.11 stdlib, independent)`; `all_invariants_matched=True`). Ablation summary on this code: true $\dim h_\kappa = 2$, omit $\varphi_3 \to 2$ (changes hull dim: `False`), omit $\varphi_2 \to 2$, omit $\varphi_1 \to 4$, idempotent $v^2=v \to 0$ (changes hull dim: `True`).
21. **Transparent limitations / issues:**
    - EAQECC construction in main_research_paper.tex Section 4 is restricted to kappa=0 (sigma=id); here kappa=1 (order-2 Frobenius), so this example is verified as a classical κ-Galois λ-QT code only.
    - All manuscript pairing/hull theorems (Thm 3.3, Thm 3.5) verified cleanly; note global paper audit finding that Lemma 3.4 (dim C^{perp_kappa} = 3n-k) is false in general on other codes (documented separately in Phase 1 Audit section).

---

### EX-04 — Nonzero-κ Frobenius Involution (σ²=id) in Odd Characteristic 3 with Strict φ₃ Ablation

**Rationale:** Genuine λ-QT code over F_9 in odd characteristic 3 with κ=1 (σ(x)=x^3, σ^2=id), k=4, hull dim 2, d_Gray=1, d_A=1. Striking φ₃ coupling ablation: omitting φ₃ changes hull dimension from 2 to 4 (partial Gram rank 0 vs full combined Gram rank 2!).

1. **ID:** `EX-04` (genuinely NEW; excluded from existing manuscript/repo examples).
2. **Finite field 𝔽_q & explicit irreducible polynomial:** `F_9 = F_3[α]/<α^2 + 1>` ($q = 9$, prime $p = 3$, extension degree $m = 2$; `α` denotes the root of the irreducible defining polynomial over 𝔽_3).
3. **Block length $n$ & profile length $N$:** $n = 2$, $N = 3n = 6$.
4. **QT parameter $\lambda$ (and $\nu$):** $\lambda = 3 (α)$ (integer code `3`); $\nu = \lambda^{\sigma^{-1}} = 3 (α)$ (integer code `3`); quotient algebra `S = 𝔽_q[x]/⟨x^2 - (α)⟩`.
5. **Twist parameters:** Constacyclic shift twist $T_\lambda(x) = \lambda x$ (`3 (α)`), Galois twist $\kappa = 1$, blockwise $T_\lambda(a \mid d^0 \mid d^1) = (T_\lambda a \mid T_\lambda d^0 \mid T_\lambda d^1)$ in $M = S^3$ with mixed-alphabet algebra $\mathfrak{A} = \mathbb{F}_q \times D$, $D = \mathbb{F}_q[v]/\langle v^2 \rangle$.
6. **Galois automorphism $\sigma(x) = x^{p^\kappa}$ & order:** σ(x) = x^(p^1) = x^3; multiplicative order $\operatorname{ord}(\sigma) = 2$; $\sigma = \mathrm{id}$: `False`; $\sigma^2 = \mathrm{id}$: `True`; $\lambda = \nu$: `True`.
7. **Pairing regime A / B / C & factorization proof of $x^2 - \lambda$:** `x^2 - (α)` splits **completely** into 2 distinct linear factors over 𝔽_q with roots `α + 2, 2α + 1` (each multiplicity 1) → **Regime B** (split semisimple).
8. **$\kappa$ & EAQECC eligibility:** $\kappa = 1$ (`semilinear right-slot kappa-Galois (kappa=1)`); EAQECC eligibility: **NOT ELIGIBLE** ($\kappa \ne 0$; classical $\kappa$-Galois $\lambda$-QT code only — no EAQECC parameters fabricated per manuscript Section 4).
9. **Explicit generator matrix (raw & canonical RREF basis in profile coordinates `(u | d^0 | d^1)`):**
   - **Raw $S$-generating tuple(s):**
     ```text
     (5 (α + 2), 1 (1) | 2 (2), 4 (α + 1) | 1 (1), 8 (2α + 2))
     (2 (2), 8 (2α + 2) | 1 (1), 8 (2α + 2) | 5 (α + 2), 4 (α + 1))
     ```
   - **Canonical RREF basis $B$:**
     ```text
     (1 (1), 4 (α + 1) | 0 (0), 0 (0) | 0 (0), 0 (0))
     (0 (0), 0 (0) | 1 (1), 8 (2α + 2) | 0 (0), 0 (0))
     (0 (0), 0 (0) | 0 (0), 0 (0) | 1 (1), 0 (0))
     (0 (0), 0 (0) | 0 (0), 0 (0) | 0 (0), 1 (1))
     ```
10. **Code dimension $k$:** $k = 4$ ($|C| = q^k = 6561$ codewords; generators linearly independent: `True`); structure: **separable, pure_v=False, pure_u=False, V_subseteq_C=True** ($\dim\pi_1 C = 1$, $\dim\pi_2 C = 3$, $\dim d^0 = 1$, $\dim d^1 = 2$, separable: `True`, pure-$u$: `False`, pure-$v$: `False`, $V \subseteq C$: `True`).
11. **Explicit $T_\lambda$-invariance verification:** $T_\lambda(B) \subseteq C$ (`True`) and $T_\lambda^{-1}(B) \subseteq C$ verified exhaustively across all 6561 codewords in both engines (`all_codewords_verified=True`); $T_\nu$-invariant: `True`; dual $C^{\perp_\kappa}$ $T_\lambda$-invariant: `True`, $T_\nu$-invariant: `True`; hull $h_\kappa(C)$ $T_\lambda$-invariant: `True`, $T_\nu$-invariant: `True`.
12. **Gram components $\Gamma_1, \Gamma_2, \Gamma_3$ ($k \times k$, $(\Gamma_i)_{a,b} = \varphi_i(b_a, b_b)$):**
   - $\Gamma_1$:
     ```text
     [ 0 (0), 0 (0), 0 (0), 0 (0) ]
     [ 0 (0), 0 (0), 0 (0), 0 (0) ]
     [ 0 (0), 0 (0), 0 (0), 0 (0) ]
     [ 0 (0), 0 (0), 0 (0), 0 (0) ]
     ```
   - $\Gamma_2$:
     ```text
     [ 0 (0), 0 (0), 0 (0), 0 (0) ]
     [ 0 (0), 0 (0), 0 (0), 0 (0) ]
     [ 0 (0), 0 (0), 0 (0), 0 (0) ]
     [ 0 (0), 0 (0), 0 (0), 0 (0) ]
     ```
   - $\Gamma_3$:
     ```text
     [ 0 (0),     0 (0), 0 (0),      0 (0) ]
     [ 0 (0),     0 (0), 1 (1), 8 (2α + 2) ]
     [ 0 (0),     1 (1), 0 (0),      0 (0) ]
     [ 0 (0), 5 (α + 2), 0 (0),      0 (0) ]
     ```
13. **Combined Gram matrices $\widetilde{\Gamma}$ and $\Gamma$ ($k \times 3k$):** Convention: `Gamma_tilde = (Gamma_1^T | Gamma_2^T | Gamma_3^T) [right-slot, main_research_paper.tex Thm 3.5]`.
   - $\widetilde{\Gamma} = (\Gamma_1^T \mid \Gamma_2^T \mid \Gamma_3^T)$ (right-slot, Theorem 3.5(b)):
     ```text
     [ 0 (0), 0 (0), 0 (0), 0 (0), 0 (0), 0 (0), 0 (0), 0 (0), 0 (0),      0 (0), 0 (0),     0 (0) ]
     [ 0 (0), 0 (0), 0 (0), 0 (0), 0 (0), 0 (0), 0 (0), 0 (0), 0 (0),      0 (0), 1 (1), 5 (α + 2) ]
     [ 0 (0), 0 (0), 0 (0), 0 (0), 0 (0), 0 (0), 0 (0), 0 (0), 0 (0),      1 (1), 0 (0),     0 (0) ]
     [ 0 (0), 0 (0), 0 (0), 0 (0), 0 (0), 0 (0), 0 (0), 0 (0), 0 (0), 8 (2α + 2), 0 (0),     0 (0) ]
     ```
   - $\Gamma = (\Gamma_1 \mid \Gamma_2 \mid \Gamma_3)$:
     ```text
     [ 0 (0), 0 (0), 0 (0), 0 (0), 0 (0), 0 (0), 0 (0), 0 (0), 0 (0),     0 (0), 0 (0),      0 (0) ]
     [ 0 (0), 0 (0), 0 (0), 0 (0), 0 (0), 0 (0), 0 (0), 0 (0), 0 (0),     0 (0), 1 (1), 8 (2α + 2) ]
     [ 0 (0), 0 (0), 0 (0), 0 (0), 0 (0), 0 (0), 0 (0), 0 (0), 0 (0),     1 (1), 0 (0),      0 (0) ]
     [ 0 (0), 0 (0), 0 (0), 0 (0), 0 (0), 0 (0), 0 (0), 0 (0), 0 (0), 5 (α + 2), 0 (0),      0 (0) ]
     ```
14. **Combined Gram rank:** $\operatorname{rank}(\widetilde{\Gamma}) = 2$, $\operatorname{rank}(\Gamma) = 2$; partial ranks: $\operatorname{rank}\Gamma_1=0$, $\operatorname{rank}\Gamma_2=0$, $\operatorname{rank}\Gamma_3=2$, $\operatorname{rank}(\Gamma_1^T|\Gamma_2^T)=0$, $\operatorname{rank}(\Gamma_1^T|\Gamma_3^T)=2$, $\operatorname{rank}(\Gamma_2^T|\Gamma_3^T)=2$; ablation $\operatorname{rank}(\widetilde{\Gamma}_{v^2=v}) = 2$.
15. **Hull dimension via rank formula:** dim h_kappa(C) = k - rank(Gamma_tilde) $= 4 - 2 = 2$; canonical RREF hull basis: `(1 (1), 4 (α + 1) | 0 (0), 0 (0) | 0 (0), 0 (0))`, `(0 (0), 0 (0) | 0 (0), 0 (0) | 1 (1), 8 (2α + 2))`.
16. **Hull dimension via direct $\mathfrak{A}$-valued pairing computation (independent cross-check + left-slot $L$):** Direct linear-system solve $\{y \in C : \langle c, y \rangle_\kappa = 0\ \forall c \in C\}$ yields $\dim h_\kappa(C) = 2$; independent exhaustive codeword-pair enumeration yields $\dim h_\kappa(C) = 2$ (Engine A == Engine B: `True`, canonical RREF basis identical: `(1 (1), 4 (α + 1) | 0 (0), 0 (0) | 0 (0), 0 (0))`, `(0 (0), 0 (0) | 0 (0), 0 (0) | 1 (1), 8 (2α + 2))`); left-slot hull $L = \{y \in C : \langle y, c \rangle_\kappa = 0\ \forall c \in C\}$ has $\dim L = 2$, set equality $h_\kappa(C) = L$: `True`; ambient $\mathfrak{A}$-dual dimension $\dim C^{\perp_\kappa} = 2$ vs $3n - k = 2$ (Lemma 3.4 equality holds here: `True`).
17. **Classical profile minimum distance $d_{\mathfrak{A}}$ (EXACT) & witness:** $d_{\mathfrak{A}}(C) = 1$ (wt_A(a | d0 | d1) = wt_H(a) + |{j : (d0_j, d1_j) != (0,0)}| in [0, 2n]); exact witness codeword: `(0 (0), 0 (0) | 0 (0), 0 (0) | 0 (0), 1 (1))`; method: exhaustive_codeword_enumeration (100% exhaustive over all q^k = 6561 codewords in BOTH Engine A and Engine B).
18. **Gray-image minimum distance $d_{\mathrm{Gray}}$ (EXACT) & witness:** $d_{\mathrm{Gray}}(\Phi(C)) = 1$ (wt_Gray(x) = wt_H(Phi(x)) in [0, 3n]); exact witness codeword: `(0 (0), 0 (0) | 0 (0), 0 (0) | 0 (0), 1 (1))`; method: exhaustive_codeword_enumeration (100% exhaustive over all q^k = 6561 codewords in BOTH Engine A and Engine B).
19. **Full classical weight distributions (EXACT, complete enumerators over all $q^k$ codewords):**
    - **$d_{\mathfrak{A}}$ ($\mathfrak{A}$-weight $\operatorname{wt}_{\mathfrak{A}}$):** A_0=1; w=1: 16, w=2: 720, w=3: 128, w=4: 5696 (total = 6561).
    - **$d_{\mathrm{Gray}}$ (profile Hamming weight $\operatorname{wt}_H$):** A_0=1; w=1: 16, w=2: 80, w=3: 256, w=4: 1088, w=5: 1024, w=6: 4096 (total = 6561).
20. **Verification status:** **PASS (Dual-Engine Exact Agreement: Engine A == Engine B)** (`examples/phase1/engine_a.py (Python 3.11 stdlib)` vs `examples/phase1/engine_b.py (Python 3.11 stdlib, independent)`; `all_invariants_matched=True`). Ablation summary on this code: true $\dim h_\kappa = 2$, omit $\varphi_3 \to 4$ (changes hull dim: `True`), omit $\varphi_2 \to 2$, omit $\varphi_1 \to 2$, idempotent $v^2=v \to 2$ (changes hull dim: `False`).
21. **Transparent limitations / issues:**
    - EAQECC construction in main_research_paper.tex Section 4 is restricted to kappa=0 (sigma=id); here kappa=1 (order-2 Frobenius), so this example is verified as a classical κ-Galois λ-QT code only.
    - All manuscript pairing/hull theorems (Thm 3.3, Thm 3.5) verified cleanly; note global paper audit finding that Lemma 3.4 (dim C^{perp_kappa} = 3n-k) is false in general on other codes (documented separately in Phase 1 Audit section).

---

### EX-05 — Order-3 Non-Involution Automorphism (σ³=id, σ²≠id) over F₂₇ with Full φ₃ & v² Ablation

**Rationale:** Single-generator non-separable λ-QT code over F_27 (n=3, N=9, κ=1, order-3 Frobenius σ²≠id) with exact exhaustive 19,683-codeword verification, d_Gray = d_A = 3, hull dim 1. Both omitting φ₃ (gives 2) and assuming v²=v (gives 0) produce wrong hull dimensions.

1. **ID:** `EX-05` (genuinely NEW; excluded from existing manuscript/repo examples).
2. **Finite field 𝔽_q & explicit irreducible polynomial:** `F_27 = F_3[α]/<α^3 - α + 1>` ($q = 27$, prime $p = 3$, extension degree $m = 3$; `α` denotes the root of the irreducible defining polynomial over 𝔽_3).
3. **Block length $n$ & profile length $N$:** $n = 3$, $N = 3n = 9$.
4. **QT parameter $\lambda$ (and $\nu$):** $\lambda = 2 (2)$ (integer code `2`); $\nu = \lambda^{\sigma^{-1}} = 2 (2)$ (integer code `2`); quotient algebra `S = 𝔽_q[x]/⟨x^3 - (2)⟩`.
5. **Twist parameters:** Constacyclic shift twist $T_\lambda(x) = \lambda x$ (`2 (2)`), Galois twist $\kappa = 1$, blockwise $T_\lambda(a \mid d^0 \mid d^1) = (T_\lambda a \mid T_\lambda d^0 \mid T_\lambda d^1)$ in $M = S^3$ with mixed-alphabet algebra $\mathfrak{A} = \mathbb{F}_q \times D$, $D = \mathbb{F}_q[v]/\langle v^2 \rangle$.
6. **Galois automorphism $\sigma(x) = x^{p^\kappa}$ & order:** σ(x) = x^(p^1) = x^3; multiplicative order $\operatorname{ord}(\sigma) = 3$; $\sigma = \mathrm{id}$: `False`; $\sigma^2 = \mathrm{id}$: `False`; $\lambda = \nu$: `True`.
7. **Pairing regime A / B / C & factorization proof of $x^3 - \lambda$:** `x^3 - (2) = (x + 1)^3` over `F_27 = F_3[α]/<α^3 - α + 1>` (root(s): `2`; cofactor `1`, non-semisimple (repeated root, char p divides multiplicity)) → **Regime C** (partially split).
8. **$\kappa$ & EAQECC eligibility:** $\kappa = 1$ (`semilinear right-slot kappa-Galois (kappa=1)`); EAQECC eligibility: **NOT ELIGIBLE** ($\kappa \ne 0$; classical $\kappa$-Galois $\lambda$-QT code only — no EAQECC parameters fabricated per manuscript Section 4).
9. **Explicit generator matrix (raw & canonical RREF basis in profile coordinates `(u | d^0 | d^1)`):**
   - **Raw $S$-generating tuple(s):**
     ```text
     (2 (2), 2 (2), 0 (0) | 3 (α), 3 (α), 0 (0) | 0 (0), 1 (1), 0 (0))
     ```
   - **Canonical RREF basis $B$:**
     ```text
     (1 (1), 0 (0), 2 (2) | 6 (2α), 0 (0), 3 (α) | 0 (0), 2 (2), 1 (1))
     (0 (0), 1 (1), 1 (1) | 0 (0), 6 (2α), 6 (2α) | 0 (0), 0 (0), 2 (2))
     (0 (0), 0 (0), 0 (0) | 0 (0), 0 (0), 0 (0) | 1 (1), 2 (2), 1 (1))
     ```
10. **Code dimension $k$:** $k = 3$ ($|C| = q^k = 19683$ codewords; generators linearly independent: `True`); structure: **non-separable, pure_v=False, pure_u=False, V_subseteq_C=False** ($\dim\pi_1 C = 2$, $\dim\pi_2 C = 3$, $\dim d^0 = 2$, $\dim d^1 = 3$, separable: `False`, pure-$u$: `False`, pure-$v$: `False`, $V \subseteq C$: `False`).
11. **Explicit $T_\lambda$-invariance verification:** $T_\lambda(B) \subseteq C$ (`True`) and $T_\lambda^{-1}(B) \subseteq C$ verified exhaustively across all 19683 codewords in both engines (`all_codewords_verified=True`); $T_\nu$-invariant: `True`; dual $C^{\perp_\kappa}$ $T_\lambda$-invariant: `True`, $T_\nu$-invariant: `True`; hull $h_\kappa(C)$ $T_\lambda$-invariant: `True`, $T_\nu$-invariant: `True`.
12. **Gram components $\Gamma_1, \Gamma_2, \Gamma_3$ ($k \times k$, $(\Gamma_i)_{a,b} = \varphi_i(b_a, b_b)$):**
   - $\Gamma_1$:
     ```text
     [ 2 (2), 2 (2), 0 (0) ]
     [ 2 (2), 2 (2), 0 (0) ]
     [ 0 (0), 0 (0), 0 (0) ]
     ```
   - $\Gamma_2$:
     ```text
     [ 21 (2α^2 + α), 21 (2α^2 + α), 0 (0) ]
     [ 21 (2α^2 + α), 21 (2α^2 + α), 0 (0) ]
     [         0 (0),         0 (0), 0 (0) ]
     ```
   - $\Gamma_3$:
     ```text
     [ 8 (2α + 2),     6 (2α), 0 (0) ]
     [ 7 (2α + 1), 8 (2α + 2), 0 (0) ]
     [      0 (0),      0 (0), 0 (0) ]
     ```
13. **Combined Gram matrices $\widetilde{\Gamma}$ and $\Gamma$ ($k \times 3k$):** Convention: `Gamma_tilde = (Gamma_1^T | Gamma_2^T | Gamma_3^T) [right-slot, main_research_paper.tex Thm 3.5]`.
   - $\widetilde{\Gamma} = (\Gamma_1^T \mid \Gamma_2^T \mid \Gamma_3^T)$ (right-slot, Theorem 3.5(b)):
     ```text
     [ 2 (2), 2 (2), 0 (0), 21 (2α^2 + α), 21 (2α^2 + α), 0 (0), 8 (2α + 2), 7 (2α + 1), 0 (0) ]
     [ 2 (2), 2 (2), 0 (0), 21 (2α^2 + α), 21 (2α^2 + α), 0 (0),     6 (2α), 8 (2α + 2), 0 (0) ]
     [ 0 (0), 0 (0), 0 (0),         0 (0),         0 (0), 0 (0),      0 (0),      0 (0), 0 (0) ]
     ```
   - $\Gamma = (\Gamma_1 \mid \Gamma_2 \mid \Gamma_3)$:
     ```text
     [ 2 (2), 2 (2), 0 (0), 21 (2α^2 + α), 21 (2α^2 + α), 0 (0), 8 (2α + 2),     6 (2α), 0 (0) ]
     [ 2 (2), 2 (2), 0 (0), 21 (2α^2 + α), 21 (2α^2 + α), 0 (0), 7 (2α + 1), 8 (2α + 2), 0 (0) ]
     [ 0 (0), 0 (0), 0 (0),         0 (0),         0 (0), 0 (0),      0 (0),      0 (0), 0 (0) ]
     ```
14. **Combined Gram rank:** $\operatorname{rank}(\widetilde{\Gamma}) = 2$, $\operatorname{rank}(\Gamma) = 2$; partial ranks: $\operatorname{rank}\Gamma_1=1$, $\operatorname{rank}\Gamma_2=1$, $\operatorname{rank}\Gamma_3=2$, $\operatorname{rank}(\Gamma_1^T|\Gamma_2^T)=1$, $\operatorname{rank}(\Gamma_1^T|\Gamma_3^T)=2$, $\operatorname{rank}(\Gamma_2^T|\Gamma_3^T)=2$; ablation $\operatorname{rank}(\widetilde{\Gamma}_{v^2=v}) = 3$.
15. **Hull dimension via rank formula:** dim h_kappa(C) = k - rank(Gamma_tilde) $= 3 - 2 = 1$; canonical RREF hull basis: `(0 (0), 0 (0), 0 (0) | 0 (0), 0 (0), 0 (0) | 1 (1), 2 (2), 1 (1))`.
16. **Hull dimension via direct $\mathfrak{A}$-valued pairing computation (independent cross-check + left-slot $L$):** Direct linear-system solve $\{y \in C : \langle c, y \rangle_\kappa = 0\ \forall c \in C\}$ yields $\dim h_\kappa(C) = 1$; independent exhaustive codeword-pair enumeration yields $\dim h_\kappa(C) = 1$ (Engine A == Engine B: `True`, canonical RREF basis identical: `(0 (0), 0 (0), 0 (0) | 0 (0), 0 (0), 0 (0) | 1 (1), 2 (2), 1 (1))`); left-slot hull $L = \{y \in C : \langle y, c \rangle_\kappa = 0\ \forall c \in C\}$ has $\dim L = 1$, set equality $h_\kappa(C) = L$: `True`; ambient $\mathfrak{A}$-dual dimension $\dim C^{\perp_\kappa} = 3$ vs $3n - k = 6$ (Lemma 3.4 equality holds here: `False`).
17. **Classical profile minimum distance $d_{\mathfrak{A}}$ (EXACT) & witness:** $d_{\mathfrak{A}}(C) = 3$ (wt_A(a | d0 | d1) = wt_H(a) + |{j : (d0_j, d1_j) != (0,0)}| in [0, 2n]); exact witness codeword: `(0 (0), 0 (0), 0 (0) | 0 (0), 0 (0), 0 (0) | 1 (1), 2 (2), 1 (1))`; method: exhaustive_codeword_enumeration (100% exhaustive over all q^k = 19683 codewords in BOTH Engine A and Engine B).
18. **Gray-image minimum distance $d_{\mathrm{Gray}}$ (EXACT) & witness:** $d_{\mathrm{Gray}}(\Phi(C)) = 3$ (wt_Gray(x) = wt_H(Phi(x)) in [0, 3n]); exact witness codeword: `(0 (0), 0 (0), 0 (0) | 0 (0), 0 (0), 0 (0) | 1 (1), 2 (2), 1 (1))`; method: exhaustive_codeword_enumeration (100% exhaustive over all q^k = 19683 codewords in BOTH Engine A and Engine B).
19. **Full classical weight distributions (EXACT, complete enumerators over all $q^k$ codewords):**
    - **$d_{\mathfrak{A}}$ ($\mathfrak{A}$-weight $\operatorname{wt}_{\mathfrak{A}}$):** A_0=1; w=3: 26, w=4: 78, w=5: 2028, w=6: 17550 (total = 19683).
    - **$d_{\mathrm{Gray}}$ (profile Hamming weight $\operatorname{wt}_H$):** A_0=1; w=3: 26, w=5: 78, w=6: 78, w=7: 1950, w=8: 1950, w=9: 15600 (total = 19683).
20. **Verification status:** **PASS (Dual-Engine Exact Agreement: Engine A == Engine B)** (`examples/phase1/engine_a.py (Python 3.11 stdlib)` vs `examples/phase1/engine_b.py (Python 3.11 stdlib, independent)`; `all_invariants_matched=True`). Ablation summary on this code: true $\dim h_\kappa = 1$, omit $\varphi_3 \to 2$ (changes hull dim: `True`), omit $\varphi_2 \to 1$, omit $\varphi_1 \to 1$, idempotent $v^2=v \to 0$ (changes hull dim: `True`).
21. **Transparent limitations / issues:**
    - EAQECC construction in main_research_paper.tex Section 4 is restricted to kappa=0 (sigma=id); here kappa=1 (order-3 Frobenius), so this example is verified as a classical κ-Galois λ-QT code only.
    - Manuscript Audit Note: Under Def. 2.1 & Lemma 2.5, dim(C^{perp_kappa}) = 3 != 6 = 3n - k, demonstrating that Lemma 3.4 of main_research_paper.tex is false; Theorems 3.3, 3.5, and 4.3 (including h_kappa(C) = C cap C^{perp_kappa} and E^{perp_Omega}) are completely unaffected.

---

### EX-06 — Order-4 Non-Involution Automorphism (σ⁴=id, σ²≠id) over F₁₆ with Severe φ₃ Ablation

**Rationale:** Genuine λ-QT code over F_16 (n=2, κ=1, order-4 Frobenius σ^4=id, σ^2≠id), k=3, exact 4,096-codeword verification, hull dim 1 vs omit-φ₃ dim 3 (dramatic coupling-form failure if φ₃ is dropped).

1. **ID:** `EX-06` (genuinely NEW; excluded from existing manuscript/repo examples).
2. **Finite field 𝔽_q & explicit irreducible polynomial:** `F_16 = F_2[α]/<α^4 + α + 1>` ($q = 16$, prime $p = 2$, extension degree $m = 4$; `α` denotes the root of the irreducible defining polynomial over 𝔽_2).
3. **Block length $n$ & profile length $N$:** $n = 2$, $N = 3n = 6$.
4. **QT parameter $\lambda$ (and $\nu$):** $\lambda = 1 (1)$ (integer code `1`); $\nu = \lambda^{\sigma^{-1}} = 1 (1)$ (integer code `1`); quotient algebra `S = 𝔽_q[x]/⟨x^2 - 1⟩`.
5. **Twist parameters:** Constacyclic shift twist $T_\lambda(x) = \lambda x$ (`1 (1)`), Galois twist $\kappa = 1$, blockwise $T_\lambda(a \mid d^0 \mid d^1) = (T_\lambda a \mid T_\lambda d^0 \mid T_\lambda d^1)$ in $M = S^3$ with mixed-alphabet algebra $\mathfrak{A} = \mathbb{F}_q \times D$, $D = \mathbb{F}_q[v]/\langle v^2 \rangle$.
6. **Galois automorphism $\sigma(x) = x^{p^\kappa}$ & order:** σ(x) = x^(p^1) = x^2; multiplicative order $\operatorname{ord}(\sigma) = 4$; $\sigma = \mathrm{id}$: `False`; $\sigma^2 = \mathrm{id}$: `False`; $\lambda = \nu$: `True`.
7. **Pairing regime A / B / C & factorization proof of $x^2 - \lambda$:** `x^2 - 1 = (x + 1)^2` over `F_16 = F_2[α]/<α^4 + α + 1>` (root(s): `1`; cofactor `1`, non-semisimple (repeated root, char p divides multiplicity)) → **Regime C** (partially split).
8. **$\kappa$ & EAQECC eligibility:** $\kappa = 1$ (`semilinear right-slot kappa-Galois (kappa=1)`); EAQECC eligibility: **NOT ELIGIBLE** ($\kappa \ne 0$; classical $\kappa$-Galois $\lambda$-QT code only — no EAQECC parameters fabricated per manuscript Section 4).
9. **Explicit generator matrix (raw & canonical RREF basis in profile coordinates `(u | d^0 | d^1)`):**
   - **Raw $S$-generating tuple(s):**
     ```text
     (0 (0), 0 (0) | 0 (0), 0 (0) | 7 (α^2 + α + 1), 0 (0))
     (0 (0), 0 (0) | 7 (α^2 + α + 1), 7 (α^2 + α + 1) | 7 (α^2 + α + 1), 0 (0))
     ```
   - **Canonical RREF basis $B$:**
     ```text
     (0 (0), 0 (0) | 1 (1), 1 (1) | 0 (0), 0 (0))
     (0 (0), 0 (0) | 0 (0), 0 (0) | 1 (1), 0 (0))
     (0 (0), 0 (0) | 0 (0), 0 (0) | 0 (0), 1 (1))
     ```
10. **Code dimension $k$:** $k = 3$ ($|C| = q^k = 4096$ codewords; generators linearly independent: `True`); structure: **separable, pure_v=False, pure_u=False, V_subseteq_C=True** ($\dim\pi_1 C = 0$, $\dim\pi_2 C = 3$, $\dim d^0 = 1$, $\dim d^1 = 2$, separable: `True`, pure-$u$: `False`, pure-$v$: `False`, $V \subseteq C$: `True`).
11. **Explicit $T_\lambda$-invariance verification:** $T_\lambda(B) \subseteq C$ (`True`) and $T_\lambda^{-1}(B) \subseteq C$ verified exhaustively across all 4096 codewords in both engines (`all_codewords_verified=True`); $T_\nu$-invariant: `True`; dual $C^{\perp_\kappa}$ $T_\lambda$-invariant: `True`, $T_\nu$-invariant: `True`; hull $h_\kappa(C)$ $T_\lambda$-invariant: `True`, $T_\nu$-invariant: `True`.
12. **Gram components $\Gamma_1, \Gamma_2, \Gamma_3$ ($k \times k$, $(\Gamma_i)_{a,b} = \varphi_i(b_a, b_b)$):**
   - $\Gamma_1$:
     ```text
     [ 0 (0), 0 (0), 0 (0) ]
     [ 0 (0), 0 (0), 0 (0) ]
     [ 0 (0), 0 (0), 0 (0) ]
     ```
   - $\Gamma_2$:
     ```text
     [ 0 (0), 0 (0), 0 (0) ]
     [ 0 (0), 0 (0), 0 (0) ]
     [ 0 (0), 0 (0), 0 (0) ]
     ```
   - $\Gamma_3$:
     ```text
     [ 0 (0), 1 (1), 1 (1) ]
     [ 1 (1), 0 (0), 0 (0) ]
     [ 1 (1), 0 (0), 0 (0) ]
     ```
13. **Combined Gram matrices $\widetilde{\Gamma}$ and $\Gamma$ ($k \times 3k$):** Convention: `Gamma_tilde = (Gamma_1^T | Gamma_2^T | Gamma_3^T) [right-slot, main_research_paper.tex Thm 3.5]`.
   - $\widetilde{\Gamma} = (\Gamma_1^T \mid \Gamma_2^T \mid \Gamma_3^T)$ (right-slot, Theorem 3.5(b)):
     ```text
     [ 0 (0), 0 (0), 0 (0), 0 (0), 0 (0), 0 (0), 0 (0), 1 (1), 1 (1) ]
     [ 0 (0), 0 (0), 0 (0), 0 (0), 0 (0), 0 (0), 1 (1), 0 (0), 0 (0) ]
     [ 0 (0), 0 (0), 0 (0), 0 (0), 0 (0), 0 (0), 1 (1), 0 (0), 0 (0) ]
     ```
   - $\Gamma = (\Gamma_1 \mid \Gamma_2 \mid \Gamma_3)$: identical to $\widetilde{\Gamma}$ on this code.
14. **Combined Gram rank:** $\operatorname{rank}(\widetilde{\Gamma}) = 2$, $\operatorname{rank}(\Gamma) = 2$; partial ranks: $\operatorname{rank}\Gamma_1=0$, $\operatorname{rank}\Gamma_2=0$, $\operatorname{rank}\Gamma_3=2$, $\operatorname{rank}(\Gamma_1^T|\Gamma_2^T)=0$, $\operatorname{rank}(\Gamma_1^T|\Gamma_3^T)=2$, $\operatorname{rank}(\Gamma_2^T|\Gamma_3^T)=2$; ablation $\operatorname{rank}(\widetilde{\Gamma}_{v^2=v}) = 2$.
15. **Hull dimension via rank formula:** dim h_kappa(C) = k - rank(Gamma_tilde) $= 3 - 2 = 1$; canonical RREF hull basis: `(0 (0), 0 (0) | 0 (0), 0 (0) | 1 (1), 1 (1))`.
16. **Hull dimension via direct $\mathfrak{A}$-valued pairing computation (independent cross-check + left-slot $L$):** Direct linear-system solve $\{y \in C : \langle c, y \rangle_\kappa = 0\ \forall c \in C\}$ yields $\dim h_\kappa(C) = 1$; independent exhaustive codeword-pair enumeration yields $\dim h_\kappa(C) = 1$ (Engine A == Engine B: `True`, canonical RREF basis identical: `(0 (0), 0 (0) | 0 (0), 0 (0) | 1 (1), 1 (1))`); left-slot hull $L = \{y \in C : \langle y, c \rangle_\kappa = 0\ \forall c \in C\}$ has $\dim L = 1$, set equality $h_\kappa(C) = L$: `True`; ambient $\mathfrak{A}$-dual dimension $\dim C^{\perp_\kappa} = 3$ vs $3n - k = 3$ (Lemma 3.4 equality holds here: `True`).
17. **Classical profile minimum distance $d_{\mathfrak{A}}$ (EXACT) & witness:** $d_{\mathfrak{A}}(C) = 1$ (wt_A(a | d0 | d1) = wt_H(a) + |{j : (d0_j, d1_j) != (0,0)}| in [0, 2n]); exact witness codeword: `(0 (0), 0 (0) | 0 (0), 0 (0) | 0 (0), 1 (1))`; method: exhaustive_codeword_enumeration (100% exhaustive over all q^k = 4096 codewords in BOTH Engine A and Engine B).
18. **Gray-image minimum distance $d_{\mathrm{Gray}}$ (EXACT) & witness:** $d_{\mathrm{Gray}}(\Phi(C)) = 1$ (wt_Gray(x) = wt_H(Phi(x)) in [0, 3n]); exact witness codeword: `(0 (0), 0 (0) | 0 (0), 0 (0) | 0 (0), 1 (1))`; method: exhaustive_codeword_enumeration (100% exhaustive over all q^k = 4096 codewords in BOTH Engine A and Engine B).
19. **Full classical weight distributions (EXACT, complete enumerators over all $q^k$ codewords):**
    - **$d_{\mathfrak{A}}$ ($\mathfrak{A}$-weight $\operatorname{wt}_{\mathfrak{A}}$):** A_0=1; w=1: 30, w=2: 4065 (total = 4096).
    - **$d_{\mathrm{Gray}}$ (profile Hamming weight $\operatorname{wt}_H$):** A_0=1; w=1: 30, w=2: 240, w=3: 450, w=4: 3375 (total = 4096).
20. **Verification status:** **PASS (Dual-Engine Exact Agreement: Engine A == Engine B)** (`examples/phase1/engine_a.py (Python 3.11 stdlib)` vs `examples/phase1/engine_b.py (Python 3.11 stdlib, independent)`; `all_invariants_matched=True`). Ablation summary on this code: true $\dim h_\kappa = 1$, omit $\varphi_3 \to 3$ (changes hull dim: `True`), omit $\varphi_2 \to 1$, omit $\varphi_1 \to 1$, idempotent $v^2=v \to 1$ (changes hull dim: `False`).
21. **Transparent limitations / issues:**
    - EAQECC construction in main_research_paper.tex Section 4 is restricted to kappa=0 (sigma=id); here kappa=1 (order-4 Frobenius), so this example is verified as a classical κ-Galois λ-QT code only.
    - All manuscript pairing/hull theorems (Thm 3.3, Thm 3.5) verified cleanly; note global paper audit finding that Lemma 3.4 (dim C^{perp_kappa} = 3n-k) is false in general on other codes (documented separately in Phase 1 Audit section).

---

### EX-07 — Higher Block Length n=4 (N=12) Non-Separable Code with High Exact Classical & Gray Distance

**Rationale:** Non-separable λ-QT code at larger block length n=4 (N=12) over F_4 (κ=0), k=3, classical hull dim h_A=1, rad_Omega dim 1, c=2, K=8, d_Q=2 ([[12,8,2;2]]_4), and highest exact classical/Gray distance in the suite: d_Gray = 7, d_A = 5 (verified by complete 64-codeword enumeration).

1. **ID:** `EX-07` (genuinely NEW; excluded from existing manuscript/repo examples).
2. **Finite field 𝔽_q & explicit irreducible polynomial:** `F_4 = F_2[α]/<α^2 + α + 1>` ($q = 4$, prime $p = 2$, extension degree $m = 2$; `α` denotes the root of the irreducible defining polynomial over 𝔽_2).
3. **Block length $n$ & profile length $N$:** $n = 4$, $N = 3n = 12$.
4. **QT parameter $\lambda$ (and $\nu$):** $\lambda = 1 (1)$ (integer code `1`); $\nu = \lambda^{\sigma^{-1}} = 1 (1)$ (integer code `1`); quotient algebra `S = 𝔽_q[x]/⟨x^4 - 1⟩`.
5. **Twist parameters:** Constacyclic shift twist $T_\lambda(x) = \lambda x$ (`1 (1)`), Galois twist $\kappa = 0$, blockwise $T_\lambda(a \mid d^0 \mid d^1) = (T_\lambda a \mid T_\lambda d^0 \mid T_\lambda d^1)$ in $M = S^3$ with mixed-alphabet algebra $\mathfrak{A} = \mathbb{F}_q \times D$, $D = \mathbb{F}_q[v]/\langle v^2 \rangle$.
6. **Galois automorphism $\sigma(x) = x^{p^\kappa}$ & order:** σ(x) = x^(p^0) = x (identity); multiplicative order $\operatorname{ord}(\sigma) = 1$; $\sigma = \mathrm{id}$: `True`; $\sigma^2 = \mathrm{id}$: `True`; $\lambda = \nu$: `True`.
7. **Pairing regime A / B / C & factorization proof of $x^4 - \lambda$:** `x^4 - 1 = (x + 1)^4` over `F_4 = F_2[α]/<α^2 + α + 1>` (root(s): `1`; cofactor `1`, non-semisimple (repeated root, char p divides multiplicity)) → **Regime C** (partially split).
8. **$\kappa$ & EAQECC eligibility:** $\kappa = 0$ (`symmetric F_q-bilinear (Omega)`); EAQECC eligibility: **ELIGIBLE** ($\kappa = 0 \implies \sigma = \mathrm{id}$; EAQECC parameters reported in §2 and Item 19).
9. **Explicit generator matrix (raw & canonical RREF basis in profile coordinates `(u | d^0 | d^1)`):**
   - **Raw $S$-generating tuple(s):**
     ```text
     (0 (0), 0 (0), 2 (α), 2 (α) | 0 (0), 0 (0), 1 (1), 1 (1) | 0 (0), 3 (α + 1), 2 (α), 1 (1))
     ```
   - **Canonical RREF basis $B$:**
     ```text
     (1 (1), 0 (0), 0 (0), 1 (1) | 3 (α + 1), 0 (0), 0 (0), 3 (α + 1) | 3 (α + 1), 0 (0), 2 (α), 1 (1))
     (0 (0), 1 (1), 0 (0), 1 (1) | 0 (0), 3 (α + 1), 0 (0), 3 (α + 1) | 2 (α), 3 (α + 1), 2 (α), 3 (α + 1))
     (0 (0), 0 (0), 1 (1), 1 (1) | 0 (0), 0 (0), 3 (α + 1), 3 (α + 1) | 0 (0), 2 (α), 1 (1), 3 (α + 1))
     ```
10. **Code dimension $k$:** $k = 3$ ($|C| = q^k = 64$ codewords; generators linearly independent: `True`); structure: **non-separable, pure_v=False, pure_u=False, V_subseteq_C=False** ($\dim\pi_1 C = 3$, $\dim\pi_2 C = 3$, $\dim d^0 = 3$, $\dim d^1 = 3$, separable: `False`, pure-$u$: `False`, pure-$v$: `False`, $V \subseteq C$: `False`).
11. **Explicit $T_\lambda$-invariance verification:** $T_\lambda(B) \subseteq C$ (`True`) and $T_\lambda^{-1}(B) \subseteq C$ verified exhaustively across all 64 codewords in both engines (`all_codewords_verified=True`); $T_\nu$-invariant: `True`; dual $C^{\perp_\kappa}$ $T_\lambda$-invariant: `True`, $T_\nu$-invariant: `True`; hull $h_\kappa(C)$ $T_\lambda$-invariant: `True`, $T_\nu$-invariant: `True`.
12. **Gram components $\Gamma_1, \Gamma_2, \Gamma_3$ ($k \times k$, $(\Gamma_i)_{a,b} = \varphi_i(b_a, b_b)$):**
   - $\Gamma_1$:
     ```text
     [ 0 (0), 1 (1), 1 (1) ]
     [ 1 (1), 0 (0), 1 (1) ]
     [ 1 (1), 1 (1), 0 (0) ]
     ```
   - $\Gamma_2$:
     ```text
     [ 0 (0), 2 (α), 2 (α) ]
     [ 2 (α), 0 (0), 2 (α) ]
     [ 2 (α), 2 (α), 0 (0) ]
     ```
   - $\Gamma_3$:
     ```text
     [ 0 (0), 0 (0), 0 (0) ]
     [ 0 (0), 0 (0), 0 (0) ]
     [ 0 (0), 0 (0), 0 (0) ]
     ```
13. **Combined Gram matrices $\widetilde{\Gamma}$ and $\Gamma$ ($k \times 3k$):** Convention: `Gamma_tilde = (Gamma_1^T | Gamma_2^T | Gamma_3^T) [right-slot, main_research_paper.tex Thm 3.5]`.
   - $\widetilde{\Gamma} = (\Gamma_1^T \mid \Gamma_2^T \mid \Gamma_3^T)$ (right-slot, Theorem 3.5(b)):
     ```text
     [ 0 (0), 1 (1), 1 (1), 0 (0), 2 (α), 2 (α), 0 (0), 0 (0), 0 (0) ]
     [ 1 (1), 0 (0), 1 (1), 2 (α), 0 (0), 2 (α), 0 (0), 0 (0), 0 (0) ]
     [ 1 (1), 1 (1), 0 (0), 2 (α), 2 (α), 0 (0), 0 (0), 0 (0), 0 (0) ]
     ```
   - $\Gamma = (\Gamma_1 \mid \Gamma_2 \mid \Gamma_3)$: identical to $\widetilde{\Gamma}$ on this code.
   - $\Gamma_\Omega = \Gamma_1 + \Gamma_2 + \Gamma_3$ (Section 4, $\kappa = 0$):
     ```text
     [     0 (0), 3 (α + 1), 3 (α + 1) ]
     [ 3 (α + 1),     0 (0), 3 (α + 1) ]
     [ 3 (α + 1), 3 (α + 1),     0 (0) ]
     ```
14. **Combined Gram rank:** $\operatorname{rank}(\widetilde{\Gamma}) = 2$, $\operatorname{rank}(\Gamma) = 2$; partial ranks: $\operatorname{rank}\Gamma_1=2$, $\operatorname{rank}\Gamma_2=2$, $\operatorname{rank}\Gamma_3=0$, $\operatorname{rank}(\Gamma_1^T|\Gamma_2^T)=2$, $\operatorname{rank}(\Gamma_1^T|\Gamma_3^T)=2$, $\operatorname{rank}(\Gamma_2^T|\Gamma_3^T)=2$; ablation $\operatorname{rank}(\widetilde{\Gamma}_{v^2=v}) = 2$.
15. **Hull dimension via rank formula:** dim h_kappa(C) = k - rank(Gamma_tilde) $= 3 - 2 = 1$; canonical RREF hull basis: `(1 (1), 1 (1), 1 (1), 1 (1) | 3 (α + 1), 3 (α + 1), 3 (α + 1), 3 (α + 1) | 1 (1), 1 (1), 1 (1), 1 (1))`.
16. **Hull dimension via direct $\mathfrak{A}$-valued pairing computation (independent cross-check + left-slot $L$):** Direct linear-system solve $\{y \in C : \langle c, y \rangle_\kappa = 0\ \forall c \in C\}$ yields $\dim h_\kappa(C) = 1$; independent exhaustive codeword-pair enumeration yields $\dim h_\kappa(C) = 1$ (Engine A == Engine B: `True`, canonical RREF basis identical: `(1 (1), 1 (1), 1 (1), 1 (1) | 3 (α + 1), 3 (α + 1), 3 (α + 1), 3 (α + 1) | 1 (1), 1 (1), 1 (1), 1 (1))`); left-slot hull $L = \{y \in C : \langle y, c \rangle_\kappa = 0\ \forall c \in C\}$ has $\dim L = 1$, set equality $h_\kappa(C) = L$: `True`; ambient $\mathfrak{A}$-dual dimension $\dim C^{\perp_\kappa} = 3$ vs $3n - k = 9$ (Lemma 3.4 equality holds here: `False`).
17. **Classical profile minimum distance $d_{\mathfrak{A}}$ (EXACT) & witness:** $d_{\mathfrak{A}}(C) = 5$ (wt_A(a | d0 | d1) = wt_H(a) + |{j : (d0_j, d1_j) != (0,0)}| in [0, 2n]); exact witness codeword: `(0 (0), 0 (0), 1 (1), 1 (1) | 0 (0), 0 (0), 3 (α + 1), 3 (α + 1) | 0 (0), 2 (α), 1 (1), 3 (α + 1))`; method: exhaustive_codeword_enumeration (100% exhaustive over all q^k = 64 codewords in BOTH Engine A and Engine B).
18. **Gray-image minimum distance $d_{\mathrm{Gray}}$ (EXACT) & witness:** $d_{\mathrm{Gray}}(\Phi(C)) = 7$ (wt_Gray(x) = wt_H(Phi(x)) in [0, 3n]); exact witness codeword: `(0 (0), 0 (0), 1 (1), 1 (1) | 0 (0), 0 (0), 3 (α + 1), 3 (α + 1) | 0 (0), 2 (α), 1 (1), 3 (α + 1))`; method: exhaustive_codeword_enumeration (100% exhaustive over all q^k = 64 codewords in BOTH Engine A and Engine B).
19. **Full classical weight distributions (EXACT, complete enumerators over all $q^k$ codewords):**
    - **$d_{\mathfrak{A}}$ ($\mathfrak{A}$-weight $\operatorname{wt}_{\mathfrak{A}}$):** A_0=1; w=5: 12, w=6: 6, w=7: 24, w=8: 21 (total = 64).
    - **$d_{\mathrm{Gray}}$ (profile Hamming weight $\operatorname{wt}_H$):** A_0=1; w=7: 12, w=8: 18, w=10: 18, w=11: 12, w=12: 3 (total = 64).
    - **EAQECC extension ($\kappa = 0$):**
      - $h_A$: dim 1; $\operatorname{rad}_\Omega$: dim 1; $h_A \subseteq \operatorname{rad}_\Omega$: `True` (strict $h_A \subsetneq \operatorname{rad}_\Omega$: `False`); $c = \operatorname{rank}(\Gamma_\Omega) = 2$ (wrong if using $h_A$: $k_E - \dim h_A = 2$); $K = 8$ (3-way Engine A / Engine B / rank formula agreement: `True`).
      - **Exact quantum distance $d_Q$:** $d_Q = 2$ (Hamming weight `wt_H` in $\mathbb{F}_q^N$); exact witness: `(0 (0), 0 (0), 0 (0), 0 (0) | 0 (0), 0 (0), 1 (1), 0 (0) | 0 (0), 0 (0), 0 (0), 3 (α + 1))`; method: `exact_mitm_syndrome_coset_search (dim_dual=9, |D|=262144; weights <= 1 exhaustively excluded)`.
      - **$\Omega$-dual $E^{\perp_\Omega}$ size & exactness note:** $|E^{\perp_\Omega}| = 262144$ vectors; exact $d_Q = 2$ independently proved by exact syndrome-MITM coset search in BOTH Engine A and Engine B (NOT random sampling), with all Hamming weights $\le 1$ exhaustively excluded.
      - **EAQECC parameters & bounds:** `[[12,8,2;2]]_4`; pure quantum code ($d_Q = \min\operatorname{wt}_H(E^{\perp_\Omega}\setminus\{0\}) = 2$): `True`; BDH $K+2(d_Q-1) = 10 \le N+c = 14$ (regime $2d_Q\le N+2$: `True`, saturated MDS: `False`); unassisted quantum Singleton $\le N$: `True`; strictly entanglement-assisted: `False`.
20. **Verification status:** **PASS (Dual-Engine Exact Agreement: Engine A == Engine B)** (`examples/phase1/engine_a.py (Python 3.11 stdlib)` vs `examples/phase1/engine_b.py (Python 3.11 stdlib, independent)`; `all_invariants_matched=True`). Ablation summary on this code: true $\dim h_\kappa = 1$, omit $\varphi_3 \to 1$ (changes hull dim: `False`), omit $\varphi_2 \to 1$, omit $\varphi_1 \to 1$, idempotent $v^2=v \to 1$ (changes hull dim: `False`).
21. **Transparent limitations / issues:**
    - E^{perp_Omega} has 262,144 vectors; exact d_Q = 2 was proved completely by exact syndrome MITM coset search independently in BOTH Engine A and Engine B (NOT random sampling), with explicit exclusion of weights <= 1; full exhaustive weight distribution of E^{perp_Omega} was not enumerated.
    - Manuscript Audit Note: Under Def. 2.1 & Lemma 2.5, dim(C^{perp_kappa}) = 3 != 9 = 3n - k, demonstrating that Lemma 3.4 of main_research_paper.tex is false; Theorems 3.3, 3.5, and 4.3 (including h_kappa(C) = C cap C^{perp_kappa} and E^{perp_Omega}) are completely unaffected.

---

### EX-08 — Regime A (x³-α Irreducible) Non-Separable EAQECC with Strict h_A=0 < rad_Omega=1

**Rationale:** First worked n>=2 Regime A (x^3 - α irreducible over F_4) non-separable λ-QT EAQECC from a single generator! Verifies Theorem 3.9(b) (h_A = 0, LCD in Regime A) while h_A = 0 < rad_Omega = 1, so true entanglement c = rank(Gamma_Omega) = 2 differs from erroneous k - dim h_A = 3. Yields [[9,5,3;2]]_4 (d_Q=3, d_Gray=5, d_A=4).

1. **ID:** `EX-08` (genuinely NEW; excluded from existing manuscript/repo examples).
2. **Finite field 𝔽_q & explicit irreducible polynomial:** `F_4 = F_2[α]/<α^2 + α + 1>` ($q = 4$, prime $p = 2$, extension degree $m = 2$; `α` denotes the root of the irreducible defining polynomial over 𝔽_2).
3. **Block length $n$ & profile length $N$:** $n = 3$, $N = 3n = 9$.
4. **QT parameter $\lambda$ (and $\nu$):** $\lambda = 2 (α)$ (integer code `2`); $\nu = \lambda^{\sigma^{-1}} = 3 (α + 1)$ (integer code `3`); quotient algebra `S = 𝔽_q[x]/⟨x^3 - (α)⟩`.
5. **Twist parameters:** Constacyclic shift twist $T_\lambda(x) = \lambda x$ (`2 (α)`), Galois twist $\kappa = 0$, blockwise $T_\lambda(a \mid d^0 \mid d^1) = (T_\lambda a \mid T_\lambda d^0 \mid T_\lambda d^1)$ in $M = S^3$ with mixed-alphabet algebra $\mathfrak{A} = \mathbb{F}_q \times D$, $D = \mathbb{F}_q[v]/\langle v^2 \rangle$.
6. **Galois automorphism $\sigma(x) = x^{p^\kappa}$ & order:** σ(x) = x^(p^0) = x (identity); multiplicative order $\operatorname{ord}(\sigma) = 1$; $\sigma = \mathrm{id}$: `True`; $\sigma^2 = \mathrm{id}$: `True`; $\lambda = \nu$: `False`.
7. **Pairing regime A / B / C & factorization proof of $x^3 - \lambda$:** `x^3 - (α)` has **0 roots** in `F_4 = F_2[α]/<α^2 + α + 1>`; since `deg(x^3 - (α)) = 3` ≤ 3 has no root in 𝔽_q, `x^3 - (α)` is **irreducible** over 𝔽_q, so `S = 𝔽_q[x]/⟨x^3 - (α)⟩ ≅ 𝔽_(4^3)` is a field → **Regime A**.
8. **$\kappa$ & EAQECC eligibility:** $\kappa = 0$ (`symmetric F_q-bilinear (Omega)`); EAQECC eligibility: **ELIGIBLE** ($\kappa = 0 \implies \sigma = \mathrm{id}$; EAQECC parameters reported in §2 and Item 19).
9. **Explicit generator matrix (raw & canonical RREF basis in profile coordinates `(u | d^0 | d^1)`):**
   - **Raw $S$-generating tuple(s):**
     ```text
     (3 (α + 1), 1 (1), 0 (0) | 1 (1), 0 (0), 1 (1) | 0 (0), 1 (1), 0 (0))
     ```
   - **Canonical RREF basis $B$:**
     ```text
     (1 (1), 0 (0), 0 (0) | 1 (1), 2 (α), 1 (1) | 3 (α + 1), 3 (α + 1), 1 (1))
     (0 (0), 1 (1), 0 (0) | 2 (α), 1 (1), 2 (α) | 2 (α), 3 (α + 1), 3 (α + 1))
     (0 (0), 0 (0), 1 (1) | 3 (α + 1), 2 (α), 1 (1) | 1 (1), 2 (α), 3 (α + 1))
     ```
10. **Code dimension $k$:** $k = 3$ ($|C| = q^k = 64$ codewords; generators linearly independent: `True`); structure: **non-separable, pure_v=False, pure_u=False, V_subseteq_C=False** ($\dim\pi_1 C = 3$, $\dim\pi_2 C = 3$, $\dim d^0 = 3$, $\dim d^1 = 3$, separable: `False`, pure-$u$: `False`, pure-$v$: `False`, $V \subseteq C$: `False`).
11. **Explicit $T_\lambda$-invariance verification:** $T_\lambda(B) \subseteq C$ (`True`) and $T_\lambda^{-1}(B) \subseteq C$ verified exhaustively across all 64 codewords in both engines (`all_codewords_verified=True`); $T_\nu$-invariant: `False`; dual $C^{\perp_\kappa}$ $T_\lambda$-invariant: `True`, $T_\nu$-invariant: `True`; hull $h_\kappa(C)$ $T_\lambda$-invariant: `True`, $T_\nu$-invariant: `True`.
12. **Gram components $\Gamma_1, \Gamma_2, \Gamma_3$ ($k \times k$, $(\Gamma_i)_{a,b} = \varphi_i(b_a, b_b)$):**
   - $\Gamma_1$:
     ```text
     [ 1 (1), 0 (0), 0 (0) ]
     [ 0 (0), 1 (1), 0 (0) ]
     [ 0 (0), 0 (0), 1 (1) ]
     ```
   - $\Gamma_2$:
     ```text
     [ 3 (α + 1), 2 (α), 1 (1) ]
     [     2 (α), 1 (1), 1 (1) ]
     [     1 (1), 1 (1), 0 (0) ]
     ```
   - $\Gamma_3$:
     ```text
     [     0 (0), 0 (0), 3 (α + 1) ]
     [     0 (0), 0 (0),     2 (α) ]
     [ 3 (α + 1), 2 (α),     0 (0) ]
     ```
13. **Combined Gram matrices $\widetilde{\Gamma}$ and $\Gamma$ ($k \times 3k$):** Convention: `Gamma_tilde = (Gamma_1^T | Gamma_2^T | Gamma_3^T) [right-slot, main_research_paper.tex Thm 3.5]`.
   - $\widetilde{\Gamma} = (\Gamma_1^T \mid \Gamma_2^T \mid \Gamma_3^T)$ (right-slot, Theorem 3.5(b)):
     ```text
     [ 1 (1), 0 (0), 0 (0), 3 (α + 1), 2 (α), 1 (1),     0 (0), 0 (0), 3 (α + 1) ]
     [ 0 (0), 1 (1), 0 (0),     2 (α), 1 (1), 1 (1),     0 (0), 0 (0),     2 (α) ]
     [ 0 (0), 0 (0), 1 (1),     1 (1), 1 (1), 0 (0), 3 (α + 1), 2 (α),     0 (0) ]
     ```
   - $\Gamma = (\Gamma_1 \mid \Gamma_2 \mid \Gamma_3)$: identical to $\widetilde{\Gamma}$ on this code.
   - $\Gamma_\Omega = \Gamma_1 + \Gamma_2 + \Gamma_3$ (Section 4, $\kappa = 0$):
     ```text
     [ 2 (α),     2 (α),     2 (α) ]
     [ 2 (α),     0 (0), 3 (α + 1) ]
     [ 2 (α), 3 (α + 1),     1 (1) ]
     ```
14. **Combined Gram rank:** $\operatorname{rank}(\widetilde{\Gamma}) = 3$, $\operatorname{rank}(\Gamma) = 3$; partial ranks: $\operatorname{rank}\Gamma_1=3$, $\operatorname{rank}\Gamma_2=3$, $\operatorname{rank}\Gamma_3=2$, $\operatorname{rank}(\Gamma_1^T|\Gamma_2^T)=3$, $\operatorname{rank}(\Gamma_1^T|\Gamma_3^T)=3$, $\operatorname{rank}(\Gamma_2^T|\Gamma_3^T)=3$; ablation $\operatorname{rank}(\widetilde{\Gamma}_{v^2=v}) = 3$.
15. **Hull dimension via rank formula:** dim h_kappa(C) = k - rank(Gamma_tilde) $= 3 - 3 = 0$; canonical RREF hull basis: `{0}` (zero hull).
16. **Hull dimension via direct $\mathfrak{A}$-valued pairing computation (independent cross-check + left-slot $L$):** Direct linear-system solve $\{y \in C : \langle c, y \rangle_\kappa = 0\ \forall c \in C\}$ yields $\dim h_\kappa(C) = 0$; independent exhaustive codeword-pair enumeration yields $\dim h_\kappa(C) = 0$ (Engine A == Engine B: `True`, canonical RREF basis identical: `{0}` (zero hull)); left-slot hull $L = \{y \in C : \langle y, c \rangle_\kappa = 0\ \forall c \in C\}$ has $\dim L = 0$, set equality $h_\kappa(C) = L$: `True`; ambient $\mathfrak{A}$-dual dimension $\dim C^{\perp_\kappa} = 0$ vs $3n - k = 6$ (Lemma 3.4 equality holds here: `False`).
17. **Classical profile minimum distance $d_{\mathfrak{A}}$ (EXACT) & witness:** $d_{\mathfrak{A}}(C) = 4$ (wt_A(a | d0 | d1) = wt_H(a) + |{j : (d0_j, d1_j) != (0,0)}| in [0, 2n]); exact witness codeword: `(0 (0), 0 (0), 1 (1) | 3 (α + 1), 2 (α), 1 (1) | 1 (1), 2 (α), 3 (α + 1))`; method: exhaustive_codeword_enumeration (100% exhaustive over all q^k = 64 codewords in BOTH Engine A and Engine B).
18. **Gray-image minimum distance $d_{\mathrm{Gray}}$ (EXACT) & witness:** $d_{\mathrm{Gray}}(\Phi(C)) = 5$ (wt_Gray(x) = wt_H(Phi(x)) in [0, 3n]); exact witness codeword: `(0 (0), 1 (1), 2 (α) | 3 (α + 1), 2 (α), 0 (0) | 0 (0), 0 (0), 2 (α))`; method: exhaustive_codeword_enumeration (100% exhaustive over all q^k = 64 codewords in BOTH Engine A and Engine B).
19. **Full classical weight distributions (EXACT, complete enumerators over all $q^k$ codewords):**
    - **$d_{\mathfrak{A}}$ ($\mathfrak{A}$-weight $\operatorname{wt}_{\mathfrak{A}}$):** A_0=1; w=4: 9, w=5: 36, w=6: 18 (total = 64).
    - **$d_{\mathrm{Gray}}$ (profile Hamming weight $\operatorname{wt}_H$):** A_0=1; w=5: 9, w=6: 9, w=7: 27, w=8: 18 (total = 64).
    - **EAQECC extension ($\kappa = 0$):**
      - $h_A$: dim 0; $\operatorname{rad}_\Omega$: dim 1; $h_A \subseteq \operatorname{rad}_\Omega$: `True` (strict $h_A \subsetneq \operatorname{rad}_\Omega$: `True`); $c = \operatorname{rank}(\Gamma_\Omega) = 2$ (wrong if using $h_A$: $k_E - \dim h_A = 3$); $K = 5$ (3-way Engine A / Engine B / rank formula agreement: `True`).
      - **Exact quantum distance $d_Q$:** $d_Q = 3$ (Hamming weight `wt_H` in $\mathbb{F}_q^N$); exact witness: `(0 (0), 2 (α), 0 (0) | 0 (0), 0 (0), 0 (0) | 0 (0), 1 (1), 2 (α))`; method: `exhaustive_Omega_dual_enumeration (4096 vectors)`.
      - **Full $\Omega$-dual $E^{\perp_\Omega}$ weight distribution** (4096 vectors, `wt_H`): A_0=1; w=3: 45, w=4: 144, w=5: 495, w=6: 972, w=7: 1179, w=8: 963, w=9: 297.
      - **EAQECC parameters & bounds:** `[[9,5,3;2]]_4`; pure quantum code ($d_Q = \min\operatorname{wt}_H(E^{\perp_\Omega}\setminus\{0\}) = 3$): `True`; BDH $K+2(d_Q-1) = 9 \le N+c = 11$ (regime $2d_Q\le N+2$: `True`, saturated MDS: `False`); unassisted quantum Singleton $\le N$: `True`; strictly entanglement-assisted: `False`.
20. **Verification status:** **PASS (Dual-Engine Exact Agreement: Engine A == Engine B)** (`examples/phase1/engine_a.py (Python 3.11 stdlib)` vs `examples/phase1/engine_b.py (Python 3.11 stdlib, independent)`; `all_invariants_matched=True`). Ablation summary on this code: true $\dim h_\kappa = 0$, omit $\varphi_3 \to 0$ (changes hull dim: `False`), omit $\varphi_2 \to 0$, omit $\varphi_1 \to 0$, idempotent $v^2=v \to 0$ (changes hull dim: `False`).
21. **Transparent limitations / issues:**
    - Manuscript Audit Note: Under Def. 2.1 & Lemma 2.5, dim(C^{perp_kappa}) = 0 != 6 = 3n - k, demonstrating that Lemma 3.4 of main_research_paper.tex is false; Theorems 3.3, 3.5, and 4.3 (including h_kappa(C) = C cap C^{perp_kappa} and E^{perp_Omega}) are completely unaffected.

---

### EX-09 — Regime B Non-Separable Pure CSS Code with Severe h_A=0 < rad_Omega=3 & Distance Gap d_Q < d_Gray

**Rationale:** Triple highlight over F_4 (Regime B, n=3, λ=1): (1) classical hull h_A = 0 (LCD) while Omega-radical dim = 3 (true c = 0 vs erroneous k - dim h_A = 3!), (2) non-pure-V code with strict distance gap d_Q = 2 < d_Gray = 5, (3) pure CSS stabilizer code [[9,3,2;0]]_4 (K=3, d_Q=2, d_Gray=5, d_A=4).

1. **ID:** `EX-09` (genuinely NEW; excluded from existing manuscript/repo examples).
2. **Finite field 𝔽_q & explicit irreducible polynomial:** `F_4 = F_2[α]/<α^2 + α + 1>` ($q = 4$, prime $p = 2$, extension degree $m = 2$; `α` denotes the root of the irreducible defining polynomial over 𝔽_2).
3. **Block length $n$ & profile length $N$:** $n = 3$, $N = 3n = 9$.
4. **QT parameter $\lambda$ (and $\nu$):** $\lambda = 1 (1)$ (integer code `1`); $\nu = \lambda^{\sigma^{-1}} = 1 (1)$ (integer code `1`); quotient algebra `S = 𝔽_q[x]/⟨x^3 - 1⟩`.
5. **Twist parameters:** Constacyclic shift twist $T_\lambda(x) = \lambda x$ (`1 (1)`), Galois twist $\kappa = 0$, blockwise $T_\lambda(a \mid d^0 \mid d^1) = (T_\lambda a \mid T_\lambda d^0 \mid T_\lambda d^1)$ in $M = S^3$ with mixed-alphabet algebra $\mathfrak{A} = \mathbb{F}_q \times D$, $D = \mathbb{F}_q[v]/\langle v^2 \rangle$.
6. **Galois automorphism $\sigma(x) = x^{p^\kappa}$ & order:** σ(x) = x^(p^0) = x (identity); multiplicative order $\operatorname{ord}(\sigma) = 1$; $\sigma = \mathrm{id}$: `True`; $\sigma^2 = \mathrm{id}$: `True`; $\lambda = \nu$: `True`.
7. **Pairing regime A / B / C & factorization proof of $x^3 - \lambda$:** `x^3 - 1` splits **completely** into 3 distinct linear factors over 𝔽_q with roots `1, α, α + 1` (each multiplicity 1) → **Regime B** (split semisimple).
8. **$\kappa$ & EAQECC eligibility:** $\kappa = 0$ (`symmetric F_q-bilinear (Omega)`); EAQECC eligibility: **ELIGIBLE** ($\kappa = 0 \implies \sigma = \mathrm{id}$; EAQECC parameters reported in §2 and Item 19).
9. **Explicit generator matrix (raw & canonical RREF basis in profile coordinates `(u | d^0 | d^1)`):**
   - **Raw $S$-generating tuple(s):**
     ```text
     (0 (0), 3 (α + 1), 0 (0) | 1 (1), 3 (α + 1), 1 (1) | 3 (α + 1), 0 (0), 0 (0))
     ```
   - **Canonical RREF basis $B$:**
     ```text
     (1 (1), 0 (0), 0 (0) | 1 (1), 2 (α), 2 (α) | 0 (0), 0 (0), 1 (1))
     (0 (0), 1 (1), 0 (0) | 2 (α), 1 (1), 2 (α) | 1 (1), 0 (0), 0 (0))
     (0 (0), 0 (0), 1 (1) | 2 (α), 2 (α), 1 (1) | 0 (0), 1 (1), 0 (0))
     ```
10. **Code dimension $k$:** $k = 3$ ($|C| = q^k = 64$ codewords; generators linearly independent: `True`); structure: **non-separable, pure_v=False, pure_u=False, V_subseteq_C=False** ($\dim\pi_1 C = 3$, $\dim\pi_2 C = 3$, $\dim d^0 = 3$, $\dim d^1 = 3$, separable: `False`, pure-$u$: `False`, pure-$v$: `False`, $V \subseteq C$: `False`).
11. **Explicit $T_\lambda$-invariance verification:** $T_\lambda(B) \subseteq C$ (`True`) and $T_\lambda^{-1}(B) \subseteq C$ verified exhaustively across all 64 codewords in both engines (`all_codewords_verified=True`); $T_\nu$-invariant: `True`; dual $C^{\perp_\kappa}$ $T_\lambda$-invariant: `True`, $T_\nu$-invariant: `True`; hull $h_\kappa(C)$ $T_\lambda$-invariant: `True`, $T_\nu$-invariant: `True`.
12. **Gram components $\Gamma_1, \Gamma_2, \Gamma_3$ ($k \times k$, $(\Gamma_i)_{a,b} = \varphi_i(b_a, b_b)$):**
   - $\Gamma_1$:
     ```text
     [ 1 (1), 0 (0), 0 (0) ]
     [ 0 (0), 1 (1), 0 (0) ]
     [ 0 (0), 0 (0), 1 (1) ]
     ```
   - $\Gamma_2$:
     ```text
     [     1 (1), 3 (α + 1), 3 (α + 1) ]
     [ 3 (α + 1),     1 (1), 3 (α + 1) ]
     [ 3 (α + 1), 3 (α + 1),     1 (1) ]
     ```
   - $\Gamma_3$:
     ```text
     [     0 (0), 3 (α + 1), 3 (α + 1) ]
     [ 3 (α + 1),     0 (0), 3 (α + 1) ]
     [ 3 (α + 1), 3 (α + 1),     0 (0) ]
     ```
13. **Combined Gram matrices $\widetilde{\Gamma}$ and $\Gamma$ ($k \times 3k$):** Convention: `Gamma_tilde = (Gamma_1^T | Gamma_2^T | Gamma_3^T) [right-slot, main_research_paper.tex Thm 3.5]`.
   - $\widetilde{\Gamma} = (\Gamma_1^T \mid \Gamma_2^T \mid \Gamma_3^T)$ (right-slot, Theorem 3.5(b)):
     ```text
     [ 1 (1), 0 (0), 0 (0),     1 (1), 3 (α + 1), 3 (α + 1),     0 (0), 3 (α + 1), 3 (α + 1) ]
     [ 0 (0), 1 (1), 0 (0), 3 (α + 1),     1 (1), 3 (α + 1), 3 (α + 1),     0 (0), 3 (α + 1) ]
     [ 0 (0), 0 (0), 1 (1), 3 (α + 1), 3 (α + 1),     1 (1), 3 (α + 1), 3 (α + 1),     0 (0) ]
     ```
   - $\Gamma = (\Gamma_1 \mid \Gamma_2 \mid \Gamma_3)$: identical to $\widetilde{\Gamma}$ on this code.
   - $\Gamma_\Omega = \Gamma_1 + \Gamma_2 + \Gamma_3$ (Section 4, $\kappa = 0$):
     ```text
     [ 0 (0), 0 (0), 0 (0) ]
     [ 0 (0), 0 (0), 0 (0) ]
     [ 0 (0), 0 (0), 0 (0) ]
     ```
14. **Combined Gram rank:** $\operatorname{rank}(\widetilde{\Gamma}) = 3$, $\operatorname{rank}(\Gamma) = 3$; partial ranks: $\operatorname{rank}\Gamma_1=3$, $\operatorname{rank}\Gamma_2=3$, $\operatorname{rank}\Gamma_3=2$, $\operatorname{rank}(\Gamma_1^T|\Gamma_2^T)=3$, $\operatorname{rank}(\Gamma_1^T|\Gamma_3^T)=3$, $\operatorname{rank}(\Gamma_2^T|\Gamma_3^T)=3$; ablation $\operatorname{rank}(\widetilde{\Gamma}_{v^2=v}) = 3$.
15. **Hull dimension via rank formula:** dim h_kappa(C) = k - rank(Gamma_tilde) $= 3 - 3 = 0$; canonical RREF hull basis: `{0}` (zero hull).
16. **Hull dimension via direct $\mathfrak{A}$-valued pairing computation (independent cross-check + left-slot $L$):** Direct linear-system solve $\{y \in C : \langle c, y \rangle_\kappa = 0\ \forall c \in C\}$ yields $\dim h_\kappa(C) = 0$; independent exhaustive codeword-pair enumeration yields $\dim h_\kappa(C) = 0$ (Engine A == Engine B: `True`, canonical RREF basis identical: `{0}` (zero hull)); left-slot hull $L = \{y \in C : \langle y, c \rangle_\kappa = 0\ \forall c \in C\}$ has $\dim L = 0$, set equality $h_\kappa(C) = L$: `True`; ambient $\mathfrak{A}$-dual dimension $\dim C^{\perp_\kappa} = 0$ vs $3n - k = 6$ (Lemma 3.4 equality holds here: `False`).
17. **Classical profile minimum distance $d_{\mathfrak{A}}$ (EXACT) & witness:** $d_{\mathfrak{A}}(C) = 4$ (wt_A(a | d0 | d1) = wt_H(a) + |{j : (d0_j, d1_j) != (0,0)}| in [0, 2n]); exact witness codeword: `(0 (0), 0 (0), 1 (1) | 2 (α), 2 (α), 1 (1) | 0 (0), 1 (1), 0 (0))`; method: exhaustive_codeword_enumeration (100% exhaustive over all q^k = 64 codewords in BOTH Engine A and Engine B).
18. **Gray-image minimum distance $d_{\mathrm{Gray}}$ (EXACT) & witness:** $d_{\mathrm{Gray}}(\Phi(C)) = 5$ (wt_Gray(x) = wt_H(Phi(x)) in [0, 3n]); exact witness codeword: `(0 (0), 0 (0), 1 (1) | 2 (α), 2 (α), 1 (1) | 0 (0), 1 (1), 0 (0))`; method: exhaustive_codeword_enumeration (100% exhaustive over all q^k = 64 codewords in BOTH Engine A and Engine B).
19. **Full classical weight distributions (EXACT, complete enumerators over all $q^k$ codewords):**
    - **$d_{\mathfrak{A}}$ ($\mathfrak{A}$-weight $\operatorname{wt}_{\mathfrak{A}}$):** A_0=1; w=4: 18, w=5: 18, w=6: 27 (total = 64).
    - **$d_{\mathrm{Gray}}$ (profile Hamming weight $\operatorname{wt}_H$):** A_0=1; w=5: 9, w=6: 27, w=7: 9, w=9: 18 (total = 64).
    - **EAQECC extension ($\kappa = 0$):**
      - $h_A$: dim 0; $\operatorname{rad}_\Omega$: dim 3; $h_A \subseteq \operatorname{rad}_\Omega$: `True` (strict $h_A \subsetneq \operatorname{rad}_\Omega$: `True`); $c = \operatorname{rank}(\Gamma_\Omega) = 0$ (wrong if using $h_A$: $k_E - \dim h_A = 3$); $K = 3$ (3-way Engine A / Engine B / rank formula agreement: `True`).
      - **Exact quantum distance $d_Q$:** $d_Q = 2$ (Hamming weight `wt_H` in $\mathbb{F}_q^N$); exact witness: `(0 (0), 0 (0), 0 (0) | 0 (0), 1 (1), 3 (α + 1) | 0 (0), 0 (0), 0 (0))`; method: `exhaustive_Omega_dual_enumeration (4096 vectors)`.
      - **Full $\Omega$-dual $E^{\perp_\Omega}$ weight distribution** (4096 vectors, `wt_H`): A_0=1; w=2: 9, w=3: 33, w=4: 171, w=5: 369, w=6: 1131, w=7: 1179, w=8: 864, w=9: 339.
      - **EAQECC parameters & bounds:** `[[9,3,2;0]]_4`; pure quantum code ($d_Q = \min\operatorname{wt}_H(E^{\perp_\Omega}\setminus\{0\}) = 2$): `True`; BDH $K+2(d_Q-1) = 5 \le N+c = 9$ (regime $2d_Q\le N+2$: `True`, saturated MDS: `False`); unassisted quantum Singleton $\le N$: `True`; strictly entanglement-assisted: `False`.
20. **Verification status:** **PASS (Dual-Engine Exact Agreement: Engine A == Engine B)** (`examples/phase1/engine_a.py (Python 3.11 stdlib)` vs `examples/phase1/engine_b.py (Python 3.11 stdlib, independent)`; `all_invariants_matched=True`). Ablation summary on this code: true $\dim h_\kappa = 0$, omit $\varphi_3 \to 0$ (changes hull dim: `False`), omit $\varphi_2 \to 0$, omit $\varphi_1 \to 0$, idempotent $v^2=v \to 0$ (changes hull dim: `False`).
21. **Transparent limitations / issues:**
    - Manuscript Audit Note: Under Def. 2.1 & Lemma 2.5, dim(C^{perp_kappa}) = 0 != 6 = 3n - k, demonstrating that Lemma 3.4 of main_research_paper.tex is false; Theorems 3.3, 3.5, and 4.3 (including h_kappa(C) = C cap C^{perp_kappa} and E^{perp_Omega}) are completely unaffected.

---

### EX-10 — Regime C Pure BDH-Saturated MDS EAQECC over F₈ with h_A=0 < rad_Omega=1

**Rationale:** Single-generator λ-QT code over F_8 (κ=0, Regime C, non-idempotent v²=α+1) yielding a PURE, BDH-saturated MDS, strictly entanglement-assisted EAQECC [[6,3,3;1]]_8 (K+2(d_Q-1) = 7 = N+c > N) with h_A = 0 < rad_Omega = 1 (true c = 1 vs erroneous 2) and d_Q = 3 < d_Gray = 5, d_A = 3.

1. **ID:** `EX-10` (genuinely NEW; excluded from existing manuscript/repo examples).
2. **Finite field 𝔽_q & explicit irreducible polynomial:** `F_8 = F_2[α]/<α^3 + α + 1>` ($q = 8$, prime $p = 2$, extension degree $m = 3$; `α` denotes the root of the irreducible defining polynomial over 𝔽_2).
3. **Block length $n$ & profile length $N$:** $n = 2$, $N = 3n = 6$.
4. **QT parameter $\lambda$ (and $\nu$):** $\lambda = 3 (α + 1)$ (integer code `3`); $\nu = \lambda^{\sigma^{-1}} = 6 (α^2 + α)$ (integer code `6`); quotient algebra `S = 𝔽_q[x]/⟨x^2 - (α + 1)⟩`.
5. **Twist parameters:** Constacyclic shift twist $T_\lambda(x) = \lambda x$ (`3 (α + 1)`), Galois twist $\kappa = 0$, blockwise $T_\lambda(a \mid d^0 \mid d^1) = (T_\lambda a \mid T_\lambda d^0 \mid T_\lambda d^1)$ in $M = S^3$ with mixed-alphabet algebra $\mathfrak{A} = \mathbb{F}_q \times D$, $D = \mathbb{F}_q[v]/\langle v^2 \rangle$.
6. **Galois automorphism $\sigma(x) = x^{p^\kappa}$ & order:** σ(x) = x^(p^0) = x (identity); multiplicative order $\operatorname{ord}(\sigma) = 1$; $\sigma = \mathrm{id}$: `True`; $\sigma^2 = \mathrm{id}$: `True`; $\lambda = \nu$: `False`.
7. **Pairing regime A / B / C & factorization proof of $x^2 - \lambda$:** `x^2 - (α + 1) = (x + α^2 + α + 1)^2` over `F_8 = F_2[α]/<α^3 + α + 1>` (root(s): `α^2 + α + 1`; cofactor `1`, non-semisimple (repeated root, char p divides multiplicity)) → **Regime C** (partially split).
8. **$\kappa$ & EAQECC eligibility:** $\kappa = 0$ (`symmetric F_q-bilinear (Omega)`); EAQECC eligibility: **ELIGIBLE** ($\kappa = 0 \implies \sigma = \mathrm{id}$; EAQECC parameters reported in §2 and Item 19).
9. **Explicit generator matrix (raw & canonical RREF basis in profile coordinates `(u | d^0 | d^1)`):**
   - **Raw $S$-generating tuple(s):**
     ```text
     (1 (1), 5 (α^2 + 1) | 7 (α^2 + α + 1), 2 (α) | 6 (α^2 + α), 2 (α))
     ```
   - **Canonical RREF basis $B$:**
     ```text
     (1 (1), 0 (0) | 5 (α^2 + 1), 5 (α^2 + 1) | 3 (α + 1), 6 (α^2 + α))
     (0 (0), 1 (1) | 4 (α^2), 5 (α^2 + 1) | 1 (1), 3 (α + 1))
     ```
10. **Code dimension $k$:** $k = 2$ ($|C| = q^k = 64$ codewords; generators linearly independent: `True`); structure: **non-separable, pure_v=False, pure_u=False, V_subseteq_C=False** ($\dim\pi_1 C = 2$, $\dim\pi_2 C = 2$, $\dim d^0 = 2$, $\dim d^1 = 2$, separable: `False`, pure-$u$: `False`, pure-$v$: `False`, $V \subseteq C$: `False`).
11. **Explicit $T_\lambda$-invariance verification:** $T_\lambda(B) \subseteq C$ (`True`) and $T_\lambda^{-1}(B) \subseteq C$ verified exhaustively across all 64 codewords in both engines (`all_codewords_verified=True`); $T_\nu$-invariant: `False`; dual $C^{\perp_\kappa}$ $T_\lambda$-invariant: `True`, $T_\nu$-invariant: `True`; hull $h_\kappa(C)$ $T_\lambda$-invariant: `True`, $T_\nu$-invariant: `True`.
12. **Gram components $\Gamma_1, \Gamma_2, \Gamma_3$ ($k \times k$, $(\Gamma_i)_{a,b} = \varphi_i(b_a, b_b)$):**
   - $\Gamma_1$:
     ```text
     [ 1 (1), 0 (0) ]
     [ 0 (0), 1 (1) ]
     ```
   - $\Gamma_2$:
     ```text
     [       0 (0), 5 (α^2 + 1) ]
     [ 5 (α^2 + 1),       1 (1) ]
     ```
   - $\Gamma_3$:
     ```text
     [       0 (0), 5 (α^2 + 1) ]
     [ 5 (α^2 + 1),       0 (0) ]
     ```
13. **Combined Gram matrices $\widetilde{\Gamma}$ and $\Gamma$ ($k \times 3k$):** Convention: `Gamma_tilde = (Gamma_1^T | Gamma_2^T | Gamma_3^T) [right-slot, main_research_paper.tex Thm 3.5]`.
   - $\widetilde{\Gamma} = (\Gamma_1^T \mid \Gamma_2^T \mid \Gamma_3^T)$ (right-slot, Theorem 3.5(b)):
     ```text
     [ 1 (1), 0 (0),       0 (0), 5 (α^2 + 1),       0 (0), 5 (α^2 + 1) ]
     [ 0 (0), 1 (1), 5 (α^2 + 1),       1 (1), 5 (α^2 + 1),       0 (0) ]
     ```
   - $\Gamma = (\Gamma_1 \mid \Gamma_2 \mid \Gamma_3)$: identical to $\widetilde{\Gamma}$ on this code.
   - $\Gamma_\Omega = \Gamma_1 + \Gamma_2 + \Gamma_3$ (Section 4, $\kappa = 0$):
     ```text
     [ 1 (1), 0 (0) ]
     [ 0 (0), 0 (0) ]
     ```
14. **Combined Gram rank:** $\operatorname{rank}(\widetilde{\Gamma}) = 2$, $\operatorname{rank}(\Gamma) = 2$; partial ranks: $\operatorname{rank}\Gamma_1=2$, $\operatorname{rank}\Gamma_2=2$, $\operatorname{rank}\Gamma_3=2$, $\operatorname{rank}(\Gamma_1^T|\Gamma_2^T)=2$, $\operatorname{rank}(\Gamma_1^T|\Gamma_3^T)=2$, $\operatorname{rank}(\Gamma_2^T|\Gamma_3^T)=2$; ablation $\operatorname{rank}(\widetilde{\Gamma}_{v^2=v}) = 2$.
15. **Hull dimension via rank formula:** dim h_kappa(C) = k - rank(Gamma_tilde) $= 2 - 2 = 0$; canonical RREF hull basis: `{0}` (zero hull).
16. **Hull dimension via direct $\mathfrak{A}$-valued pairing computation (independent cross-check + left-slot $L$):** Direct linear-system solve $\{y \in C : \langle c, y \rangle_\kappa = 0\ \forall c \in C\}$ yields $\dim h_\kappa(C) = 0$; independent exhaustive codeword-pair enumeration yields $\dim h_\kappa(C) = 0$ (Engine A == Engine B: `True`, canonical RREF basis identical: `{0}` (zero hull)); left-slot hull $L = \{y \in C : \langle y, c \rangle_\kappa = 0\ \forall c \in C\}$ has $\dim L = 0$, set equality $h_\kappa(C) = L$: `True`; ambient $\mathfrak{A}$-dual dimension $\dim C^{\perp_\kappa} = 0$ vs $3n - k = 4$ (Lemma 3.4 equality holds here: `False`).
17. **Classical profile minimum distance $d_{\mathfrak{A}}$ (EXACT) & witness:** $d_{\mathfrak{A}}(C) = 3$ (wt_A(a | d0 | d1) = wt_H(a) + |{j : (d0_j, d1_j) != (0,0)}| in [0, 2n]); exact witness codeword: `(0 (0), 1 (1) | 4 (α^2), 5 (α^2 + 1) | 1 (1), 3 (α + 1))`; method: exhaustive_codeword_enumeration (100% exhaustive over all q^k = 64 codewords in BOTH Engine A and Engine B).
18. **Gray-image minimum distance $d_{\mathrm{Gray}}$ (EXACT) & witness:** $d_{\mathrm{Gray}}(\Phi(C)) = 5$ (wt_Gray(x) = wt_H(Phi(x)) in [0, 3n]); exact witness codeword: `(0 (0), 1 (1) | 4 (α^2), 5 (α^2 + 1) | 1 (1), 3 (α + 1))`; method: exhaustive_codeword_enumeration (100% exhaustive over all q^k = 64 codewords in BOTH Engine A and Engine B).
19. **Full classical weight distributions (EXACT, complete enumerators over all $q^k$ codewords):**
    - **$d_{\mathfrak{A}}$ ($\mathfrak{A}$-weight $\operatorname{wt}_{\mathfrak{A}}$):** A_0=1; w=3: 14, w=4: 49 (total = 64).
    - **$d_{\mathrm{Gray}}$ (profile Hamming weight $\operatorname{wt}_H$):** A_0=1; w=5: 42, w=6: 21 (total = 64).
    - **EAQECC extension ($\kappa = 0$):**
      - $h_A$: dim 0; $\operatorname{rad}_\Omega$: dim 1; $h_A \subseteq \operatorname{rad}_\Omega$: `True` (strict $h_A \subsetneq \operatorname{rad}_\Omega$: `True`); $c = \operatorname{rank}(\Gamma_\Omega) = 1$ (wrong if using $h_A$: $k_E - \dim h_A = 2$); $K = 3$ (3-way Engine A / Engine B / rank formula agreement: `True`).
      - **Exact quantum distance $d_Q$:** $d_Q = 3$ (Hamming weight `wt_H` in $\mathbb{F}_q^N$); exact witness: `(5 (α^2 + 1), 5 (α^2 + 1) | 0 (0), 0 (0) | 0 (0), 1 (1))`; method: `exhaustive_Omega_dual_enumeration (4096 vectors)`.
      - **Full $\Omega$-dual $E^{\perp_\Omega}$ weight distribution** (4096 vectors, `wt_H`): A_0=1; w=3: 140, w=4: 525, w=5: 1596, w=6: 1834.
      - **EAQECC parameters & bounds:** `[[6,3,3;1]]_8`; pure quantum code ($d_Q = \min\operatorname{wt}_H(E^{\perp_\Omega}\setminus\{0\}) = 3$): `True`; BDH $K+2(d_Q-1) = 7 \le N+c = 7$ (regime $2d_Q\le N+2$: `True`, saturated MDS: `True`); unassisted quantum Singleton $\le N$: `False`; strictly entanglement-assisted: `True`.
20. **Verification status:** **PASS (Dual-Engine Exact Agreement: Engine A == Engine B)** (`examples/phase1/engine_a.py (Python 3.11 stdlib)` vs `examples/phase1/engine_b.py (Python 3.11 stdlib, independent)`; `all_invariants_matched=True`). Ablation summary on this code: true $\dim h_\kappa = 0$, omit $\varphi_3 \to 0$ (changes hull dim: `False`), omit $\varphi_2 \to 0$, omit $\varphi_1 \to 0$, idempotent $v^2=v \to 0$ (changes hull dim: `False`).
21. **Transparent limitations / issues:**
    - Manuscript Audit Note: Under Def. 2.1 & Lemma 2.5, dim(C^{perp_kappa}) = 0 != 4 = 3n - k, demonstrating that Lemma 3.4 of main_research_paper.tex is false; Theorems 3.3, 3.5, and 4.3 (including h_kappa(C) = C cap C^{perp_kappa} and E^{perp_Omega}) are completely unaffected.

---

### EX-11 — Strictly Entanglement-Assisted EAQECC over F₈ Exceeding Gray Distance (d_Q=5 > d_Gray=3)

**Rationale:** Striking EAQECC over F_8 (κ=0, Regime C, k=4): [[6,2,5;4]]_8 has exact quantum distance d_Q = 5 STRICTLY GREATER than classical Gray distance d_Gray = 3 and profile distance d_A = 2! Violates unassisted quantum Singleton bound by 4 (K+2(d_Q-1) = 10 > 6 = N), verified by complete exhaustive enumeration of both C (4,096) and E^{perp_Omega} (64).

1. **ID:** `EX-11` (genuinely NEW; excluded from existing manuscript/repo examples).
2. **Finite field 𝔽_q & explicit irreducible polynomial:** `F_8 = F_2[α]/<α^3 + α + 1>` ($q = 8$, prime $p = 2$, extension degree $m = 3$; `α` denotes the root of the irreducible defining polynomial over 𝔽_2).
3. **Block length $n$ & profile length $N$:** $n = 2$, $N = 3n = 6$.
4. **QT parameter $\lambda$ (and $\nu$):** $\lambda = 3 (α + 1)$ (integer code `3`); $\nu = \lambda^{\sigma^{-1}} = 6 (α^2 + α)$ (integer code `6`); quotient algebra `S = 𝔽_q[x]/⟨x^2 - (α + 1)⟩`.
5. **Twist parameters:** Constacyclic shift twist $T_\lambda(x) = \lambda x$ (`3 (α + 1)`), Galois twist $\kappa = 0$, blockwise $T_\lambda(a \mid d^0 \mid d^1) = (T_\lambda a \mid T_\lambda d^0 \mid T_\lambda d^1)$ in $M = S^3$ with mixed-alphabet algebra $\mathfrak{A} = \mathbb{F}_q \times D$, $D = \mathbb{F}_q[v]/\langle v^2 \rangle$.
6. **Galois automorphism $\sigma(x) = x^{p^\kappa}$ & order:** σ(x) = x^(p^0) = x (identity); multiplicative order $\operatorname{ord}(\sigma) = 1$; $\sigma = \mathrm{id}$: `True`; $\sigma^2 = \mathrm{id}$: `True`; $\lambda = \nu$: `False`.
7. **Pairing regime A / B / C & factorization proof of $x^2 - \lambda$:** `x^2 - (α + 1) = (x + α^2 + α + 1)^2` over `F_8 = F_2[α]/<α^3 + α + 1>` (root(s): `α^2 + α + 1`; cofactor `1`, non-semisimple (repeated root, char p divides multiplicity)) → **Regime C** (partially split).
8. **$\kappa$ & EAQECC eligibility:** $\kappa = 0$ (`symmetric F_q-bilinear (Omega)`); EAQECC eligibility: **ELIGIBLE** ($\kappa = 0 \implies \sigma = \mathrm{id}$; EAQECC parameters reported in §2 and Item 19).
9. **Explicit generator matrix (raw & canonical RREF basis in profile coordinates `(u | d^0 | d^1)`):**
   - **Raw $S$-generating tuple(s):**
     ```text
     (0 (0), 1 (1) | 1 (1), 0 (0) | 0 (0), 2 (α))
     (0 (0), 1 (1) | 3 (α + 1), 4 (α^2) | 0 (0), 3 (α + 1))
     ```
   - **Canonical RREF basis $B$:**
     ```text
     (1 (1), 0 (0) | 0 (0), 0 (0) | 6 (α^2 + α), 3 (α + 1))
     (0 (0), 1 (1) | 0 (0), 0 (0) | 5 (α^2 + 1), 6 (α^2 + α))
     (0 (0), 0 (0) | 1 (1), 0 (0) | 5 (α^2 + 1), 4 (α^2))
     (0 (0), 0 (0) | 0 (0), 1 (1) | 7 (α^2 + α + 1), 5 (α^2 + 1))
     ```
10. **Code dimension $k$:** $k = 4$ ($|C| = q^k = 4096$ codewords; generators linearly independent: `True`); structure: **non-separable, pure_v=False, pure_u=False, V_subseteq_C=False** ($\dim\pi_1 C = 2$, $\dim\pi_2 C = 4$, $\dim d^0 = 2$, $\dim d^1 = 2$, separable: `False`, pure-$u$: `False`, pure-$v$: `False`, $V \subseteq C$: `False`).
11. **Explicit $T_\lambda$-invariance verification:** $T_\lambda(B) \subseteq C$ (`True`) and $T_\lambda^{-1}(B) \subseteq C$ verified exhaustively across all 4096 codewords in both engines (`all_codewords_verified=True`); $T_\nu$-invariant: `False`; dual $C^{\perp_\kappa}$ $T_\lambda$-invariant: `True`, $T_\nu$-invariant: `True`; hull $h_\kappa(C)$ $T_\lambda$-invariant: `True`, $T_\nu$-invariant: `True`.
12. **Gram components $\Gamma_1, \Gamma_2, \Gamma_3$ ($k \times k$, $(\Gamma_i)_{a,b} = \varphi_i(b_a, b_b)$):**
   - $\Gamma_1$:
     ```text
     [ 1 (1), 0 (0), 0 (0), 0 (0) ]
     [ 0 (0), 1 (1), 0 (0), 0 (0) ]
     [ 0 (0), 0 (0), 0 (0), 0 (0) ]
     [ 0 (0), 0 (0), 0 (0), 0 (0) ]
     ```
   - $\Gamma_2$:
     ```text
     [ 0 (0), 0 (0), 0 (0), 0 (0) ]
     [ 0 (0), 0 (0), 0 (0), 0 (0) ]
     [ 0 (0), 0 (0), 1 (1), 0 (0) ]
     [ 0 (0), 0 (0), 0 (0), 1 (1) ]
     ```
   - $\Gamma_3$:
     ```text
     [       0 (0),       0 (0), 6 (α^2 + α),   3 (α + 1) ]
     [       0 (0),       0 (0), 5 (α^2 + 1), 6 (α^2 + α) ]
     [ 6 (α^2 + α), 5 (α^2 + 1),       0 (0),   3 (α + 1) ]
     [   3 (α + 1), 6 (α^2 + α),   3 (α + 1),       0 (0) ]
     ```
13. **Combined Gram matrices $\widetilde{\Gamma}$ and $\Gamma$ ($k \times 3k$):** Convention: `Gamma_tilde = (Gamma_1^T | Gamma_2^T | Gamma_3^T) [right-slot, main_research_paper.tex Thm 3.5]`.
   - $\widetilde{\Gamma} = (\Gamma_1^T \mid \Gamma_2^T \mid \Gamma_3^T)$ (right-slot, Theorem 3.5(b)):
     ```text
     [ 1 (1), 0 (0), 0 (0), 0 (0), 0 (0), 0 (0), 0 (0), 0 (0),       0 (0),       0 (0), 6 (α^2 + α),   3 (α + 1) ]
     [ 0 (0), 1 (1), 0 (0), 0 (0), 0 (0), 0 (0), 0 (0), 0 (0),       0 (0),       0 (0), 5 (α^2 + 1), 6 (α^2 + α) ]
     [ 0 (0), 0 (0), 0 (0), 0 (0), 0 (0), 0 (0), 1 (1), 0 (0), 6 (α^2 + α), 5 (α^2 + 1),       0 (0),   3 (α + 1) ]
     [ 0 (0), 0 (0), 0 (0), 0 (0), 0 (0), 0 (0), 0 (0), 1 (1),   3 (α + 1), 6 (α^2 + α),   3 (α + 1),       0 (0) ]
     ```
   - $\Gamma = (\Gamma_1 \mid \Gamma_2 \mid \Gamma_3)$: identical to $\widetilde{\Gamma}$ on this code.
   - $\Gamma_\Omega = \Gamma_1 + \Gamma_2 + \Gamma_3$ (Section 4, $\kappa = 0$):
     ```text
     [       1 (1),       0 (0), 6 (α^2 + α),   3 (α + 1) ]
     [       0 (0),       1 (1), 5 (α^2 + 1), 6 (α^2 + α) ]
     [ 6 (α^2 + α), 5 (α^2 + 1),       1 (1),   3 (α + 1) ]
     [   3 (α + 1), 6 (α^2 + α),   3 (α + 1),       1 (1) ]
     ```
14. **Combined Gram rank:** $\operatorname{rank}(\widetilde{\Gamma}) = 4$, $\operatorname{rank}(\Gamma) = 4$; partial ranks: $\operatorname{rank}\Gamma_1=2$, $\operatorname{rank}\Gamma_2=2$, $\operatorname{rank}\Gamma_3=4$, $\operatorname{rank}(\Gamma_1^T|\Gamma_2^T)=4$, $\operatorname{rank}(\Gamma_1^T|\Gamma_3^T)=4$, $\operatorname{rank}(\Gamma_2^T|\Gamma_3^T)=4$; ablation $\operatorname{rank}(\widetilde{\Gamma}_{v^2=v}) = 4$.
15. **Hull dimension via rank formula:** dim h_kappa(C) = k - rank(Gamma_tilde) $= 4 - 4 = 0$; canonical RREF hull basis: `{0}` (zero hull).
16. **Hull dimension via direct $\mathfrak{A}$-valued pairing computation (independent cross-check + left-slot $L$):** Direct linear-system solve $\{y \in C : \langle c, y \rangle_\kappa = 0\ \forall c \in C\}$ yields $\dim h_\kappa(C) = 0$; independent exhaustive codeword-pair enumeration yields $\dim h_\kappa(C) = 0$ (Engine A == Engine B: `True`, canonical RREF basis identical: `{0}` (zero hull)); left-slot hull $L = \{y \in C : \langle y, c \rangle_\kappa = 0\ \forall c \in C\}$ has $\dim L = 0$, set equality $h_\kappa(C) = L$: `True`; ambient $\mathfrak{A}$-dual dimension $\dim C^{\perp_\kappa} = 0$ vs $3n - k = 2$ (Lemma 3.4 equality holds here: `False`).
17. **Classical profile minimum distance $d_{\mathfrak{A}}$ (EXACT) & witness:** $d_{\mathfrak{A}}(C) = 2$ (wt_A(a | d0 | d1) = wt_H(a) + |{j : (d0_j, d1_j) != (0,0)}| in [0, 2n]); exact witness codeword: `(0 (0), 0 (0) | 0 (0), 1 (1) | 7 (α^2 + α + 1), 5 (α^2 + 1))`; method: exhaustive_codeword_enumeration (100% exhaustive over all q^k = 4096 codewords in BOTH Engine A and Engine B).
18. **Gray-image minimum distance $d_{\mathrm{Gray}}$ (EXACT) & witness:** $d_{\mathrm{Gray}}(\Phi(C)) = 3$ (wt_Gray(x) = wt_H(Phi(x)) in [0, 3n]); exact witness codeword: `(0 (0), 0 (0) | 0 (0), 1 (1) | 7 (α^2 + α + 1), 5 (α^2 + 1))`; method: exhaustive_codeword_enumeration (100% exhaustive over all q^k = 4096 codewords in BOTH Engine A and Engine B).
19. **Full classical weight distributions (EXACT, complete enumerators over all $q^k$ codewords):**
    - **$d_{\mathfrak{A}}$ ($\mathfrak{A}$-weight $\operatorname{wt}_{\mathfrak{A}}$):** A_0=1; w=2: 91, w=3: 966, w=4: 3038 (total = 4096).
    - **$d_{\mathrm{Gray}}$ (profile Hamming weight $\operatorname{wt}_H$):** A_0=1; w=3: 140, w=4: 525, w=5: 1596, w=6: 1834 (total = 4096).
    - **EAQECC extension ($\kappa = 0$):**
      - $h_A$: dim 0; $\operatorname{rad}_\Omega$: dim 0; $h_A \subseteq \operatorname{rad}_\Omega$: `True` (strict $h_A \subsetneq \operatorname{rad}_\Omega$: `False`); $c = \operatorname{rank}(\Gamma_\Omega) = 4$ (wrong if using $h_A$: $k_E - \dim h_A = 4$); $K = 2$ (3-way Engine A / Engine B / rank formula agreement: `True`).
      - **Exact quantum distance $d_Q$:** $d_Q = 5$ (Hamming weight `wt_H` in $\mathbb{F}_q^N$); exact witness: `(3 (α + 1), 1 (1) | 6 (α^2 + α), 6 (α^2 + α) | 0 (0), 1 (1))`; method: `exhaustive_Omega_dual_enumeration (64 vectors)`.
      - **Full $\Omega$-dual $E^{\perp_\Omega}$ weight distribution** (64 vectors, `wt_H`): A_0=1; w=5: 42, w=6: 21.
      - **EAQECC parameters & bounds:** `[[6,2,5;4]]_8`; pure quantum code ($d_Q = \min\operatorname{wt}_H(E^{\perp_\Omega}\setminus\{0\}) = 5$): `True`; BDH $K+2(d_Q-1) = 10 \le N+c = 10$ (regime $2d_Q\le N+2$: `False`, saturated MDS: `False`); unassisted quantum Singleton $\le N$: `False`; strictly entanglement-assisted: `True`.
20. **Verification status:** **PASS (Dual-Engine Exact Agreement: Engine A == Engine B)** (`examples/phase1/engine_a.py (Python 3.11 stdlib)` vs `examples/phase1/engine_b.py (Python 3.11 stdlib, independent)`; `all_invariants_matched=True`). Ablation summary on this code: true $\dim h_\kappa = 0$, omit $\varphi_3 \to 0$ (changes hull dim: `False`), omit $\varphi_2 \to 0$, omit $\varphi_1 \to 0$, idempotent $v^2=v \to 0$ (changes hull dim: `False`).
21. **Transparent limitations / issues:**
    - High-distance note: d_Q = 5 > (N+2)/2 = 4.0 lies outside the classical-form BDH regime d_Q <= (N+2)/2 of main_research_paper.tex Remark 4.4 (where the GHW generalized high-distance bound governs; here K + 2(d_Q - 1) = 10 still satisfies K + 2(d_Q - 1) <= N + c = 10).
    - Manuscript Audit Note: Under Def. 2.1 & Lemma 2.5, dim(C^{perp_kappa}) = 0 != 2 = 3n - k, demonstrating that Lemma 3.4 of main_research_paper.tex is false; Theorems 3.3, 3.5, and 4.3 (including h_kappa(C) = C cap C^{perp_kappa} and E^{perp_Omega}) are completely unaffected.

---

### EX-12 — Regime A (x²-2 Irreducible) Single-Generator BDH-Saturated MDS EAQECC over F₂₇

**Rationale:** Single-generator Regime A (x^2 - 2 irreducible over F_27) λ-QT code in odd characteristic 3 over non-prime field F_27 (κ=0, k=2). Yields BDH-saturated MDS, strictly entanglement-assisted EAQECC [[6,4,3;2]]_27 (K+2(d_Q-1) = 8 = N+c > N, d_Q=3, d_Gray=5, d_A=3). Exact 729-codeword enumeration of C and dual-verified exact MITM coset proof for d_Q=3.

1. **ID:** `EX-12` (genuinely NEW; excluded from existing manuscript/repo examples).
2. **Finite field 𝔽_q & explicit irreducible polynomial:** `F_27 = F_3[α]/<α^3 - α + 1>` ($q = 27$, prime $p = 3$, extension degree $m = 3$; `α` denotes the root of the irreducible defining polynomial over 𝔽_3).
3. **Block length $n$ & profile length $N$:** $n = 2$, $N = 3n = 6$.
4. **QT parameter $\lambda$ (and $\nu$):** $\lambda = 2 (2)$ (integer code `2`); $\nu = \lambda^{\sigma^{-1}} = 2 (2)$ (integer code `2`); quotient algebra `S = 𝔽_q[x]/⟨x^2 - (2)⟩`.
5. **Twist parameters:** Constacyclic shift twist $T_\lambda(x) = \lambda x$ (`2 (2)`), Galois twist $\kappa = 0$, blockwise $T_\lambda(a \mid d^0 \mid d^1) = (T_\lambda a \mid T_\lambda d^0 \mid T_\lambda d^1)$ in $M = S^3$ with mixed-alphabet algebra $\mathfrak{A} = \mathbb{F}_q \times D$, $D = \mathbb{F}_q[v]/\langle v^2 \rangle$.
6. **Galois automorphism $\sigma(x) = x^{p^\kappa}$ & order:** σ(x) = x^(p^0) = x (identity); multiplicative order $\operatorname{ord}(\sigma) = 1$; $\sigma = \mathrm{id}$: `True`; $\sigma^2 = \mathrm{id}$: `True`; $\lambda = \nu$: `True`.
7. **Pairing regime A / B / C & factorization proof of $x^2 - \lambda$:** `x^2 - (2)` has **0 roots** in `F_27 = F_3[α]/<α^3 - α + 1>`; since `deg(x^2 - (2)) = 2` ≤ 3 has no root in 𝔽_q, `x^2 - (2)` is **irreducible** over 𝔽_q, so `S = 𝔽_q[x]/⟨x^2 - (2)⟩ ≅ 𝔽_(27^2)` is a field → **Regime A**.
8. **$\kappa$ & EAQECC eligibility:** $\kappa = 0$ (`symmetric F_q-bilinear (Omega)`); EAQECC eligibility: **ELIGIBLE** ($\kappa = 0 \implies \sigma = \mathrm{id}$; EAQECC parameters reported in §2 and Item 19).
9. **Explicit generator matrix (raw & canonical RREF basis in profile coordinates `(u | d^0 | d^1)`):**
   - **Raw $S$-generating tuple(s):**
     ```text
     (19 (2α^2 + 1), 6 (2α) | 10 (α^2 + 1), 18 (2α^2) | 1 (1), 4 (α + 1))
     ```
   - **Canonical RREF basis $B$:**
     ```text
     (1 (1), 0 (0) | 17 (α^2 + 2α + 2), 2 (2) | 9 (α^2), 18 (2α^2))
     (0 (0), 1 (1) | 1 (1), 17 (α^2 + 2α + 2) | 9 (α^2), 9 (α^2))
     ```
10. **Code dimension $k$:** $k = 2$ ($|C| = q^k = 729$ codewords; generators linearly independent: `True`); structure: **non-separable, pure_v=False, pure_u=False, V_subseteq_C=False** ($\dim\pi_1 C = 2$, $\dim\pi_2 C = 2$, $\dim d^0 = 2$, $\dim d^1 = 2$, separable: `False`, pure-$u$: `False`, pure-$v$: `False`, $V \subseteq C$: `False`).
11. **Explicit $T_\lambda$-invariance verification:** $T_\lambda(B) \subseteq C$ (`True`) and $T_\lambda^{-1}(B) \subseteq C$ verified exhaustively across all 729 codewords in both engines (`all_codewords_verified=True`); $T_\nu$-invariant: `True`; dual $C^{\perp_\kappa}$ $T_\lambda$-invariant: `True`, $T_\nu$-invariant: `True`; hull $h_\kappa(C)$ $T_\lambda$-invariant: `True`, $T_\nu$-invariant: `True`.
12. **Gram components $\Gamma_1, \Gamma_2, \Gamma_3$ ($k \times k$, $(\Gamma_i)_{a,b} = \varphi_i(b_a, b_b)$):**
   - $\Gamma_1$:
     ```text
     [ 1 (1), 0 (0) ]
     [ 0 (0), 1 (1) ]
     ```
   - $\Gamma_2$:
     ```text
     [ 7 (2α + 1),      0 (0) ]
     [      0 (0), 7 (2α + 1) ]
     ```
   - $\Gamma_3$:
     ```text
     [ 26 (2α^2 + 2α + 2),              0 (0) ]
     [              0 (0), 26 (2α^2 + 2α + 2) ]
     ```
13. **Combined Gram matrices $\widetilde{\Gamma}$ and $\Gamma$ ($k \times 3k$):** Convention: `Gamma_tilde = (Gamma_1^T | Gamma_2^T | Gamma_3^T) [right-slot, main_research_paper.tex Thm 3.5]`.
   - $\widetilde{\Gamma} = (\Gamma_1^T \mid \Gamma_2^T \mid \Gamma_3^T)$ (right-slot, Theorem 3.5(b)):
     ```text
     [ 1 (1), 0 (0), 7 (2α + 1),      0 (0), 26 (2α^2 + 2α + 2),              0 (0) ]
     [ 0 (0), 1 (1),      0 (0), 7 (2α + 1),              0 (0), 26 (2α^2 + 2α + 2) ]
     ```
   - $\Gamma = (\Gamma_1 \mid \Gamma_2 \mid \Gamma_3)$: identical to $\widetilde{\Gamma}$ on this code.
   - $\Gamma_\Omega = \Gamma_1 + \Gamma_2 + \Gamma_3$ (Section 4, $\kappa = 0$):
     ```text
     [ 22 (2α^2 + α + 1),             0 (0) ]
     [             0 (0), 22 (2α^2 + α + 1) ]
     ```
14. **Combined Gram rank:** $\operatorname{rank}(\widetilde{\Gamma}) = 2$, $\operatorname{rank}(\Gamma) = 2$; partial ranks: $\operatorname{rank}\Gamma_1=2$, $\operatorname{rank}\Gamma_2=2$, $\operatorname{rank}\Gamma_3=2$, $\operatorname{rank}(\Gamma_1^T|\Gamma_2^T)=2$, $\operatorname{rank}(\Gamma_1^T|\Gamma_3^T)=2$, $\operatorname{rank}(\Gamma_2^T|\Gamma_3^T)=2$; ablation $\operatorname{rank}(\widetilde{\Gamma}_{v^2=v}) = 2$.
15. **Hull dimension via rank formula:** dim h_kappa(C) = k - rank(Gamma_tilde) $= 2 - 2 = 0$; canonical RREF hull basis: `{0}` (zero hull).
16. **Hull dimension via direct $\mathfrak{A}$-valued pairing computation (independent cross-check + left-slot $L$):** Direct linear-system solve $\{y \in C : \langle c, y \rangle_\kappa = 0\ \forall c \in C\}$ yields $\dim h_\kappa(C) = 0$; independent exhaustive codeword-pair enumeration yields $\dim h_\kappa(C) = 0$ (Engine A == Engine B: `True`, canonical RREF basis identical: `{0}` (zero hull)); left-slot hull $L = \{y \in C : \langle y, c \rangle_\kappa = 0\ \forall c \in C\}$ has $\dim L = 0$, set equality $h_\kappa(C) = L$: `True`; ambient $\mathfrak{A}$-dual dimension $\dim C^{\perp_\kappa} = 0$ vs $3n - k = 4$ (Lemma 3.4 equality holds here: `False`).
17. **Classical profile minimum distance $d_{\mathfrak{A}}$ (EXACT) & witness:** $d_{\mathfrak{A}}(C) = 3$ (wt_A(a | d0 | d1) = wt_H(a) + |{j : (d0_j, d1_j) != (0,0)}| in [0, 2n]); exact witness codeword: `(0 (0), 1 (1) | 1 (1), 17 (α^2 + 2α + 2) | 9 (α^2), 9 (α^2))`; method: exhaustive_codeword_enumeration (100% exhaustive over all q^k = 729 codewords in BOTH Engine A and Engine B).
18. **Gray-image minimum distance $d_{\mathrm{Gray}}$ (EXACT) & witness:** $d_{\mathrm{Gray}}(\Phi(C)) = 5$ (wt_Gray(x) = wt_H(Phi(x)) in [0, 3n]); exact witness codeword: `(0 (0), 1 (1) | 1 (1), 17 (α^2 + 2α + 2) | 9 (α^2), 9 (α^2))`; method: exhaustive_codeword_enumeration (100% exhaustive over all q^k = 729 codewords in BOTH Engine A and Engine B).
19. **Full classical weight distributions (EXACT, complete enumerators over all $q^k$ codewords):**
    - **$d_{\mathfrak{A}}$ ($\mathfrak{A}$-weight $\operatorname{wt}_{\mathfrak{A}}$):** A_0=1; w=3: 52, w=4: 676 (total = 729).
    - **$d_{\mathrm{Gray}}$ (profile Hamming weight $\operatorname{wt}_H$):** A_0=1; w=5: 156, w=6: 572 (total = 729).
    - **EAQECC extension ($\kappa = 0$):**
      - $h_A$: dim 0; $\operatorname{rad}_\Omega$: dim 0; $h_A \subseteq \operatorname{rad}_\Omega$: `True` (strict $h_A \subsetneq \operatorname{rad}_\Omega$: `False`); $c = \operatorname{rank}(\Gamma_\Omega) = 2$ (wrong if using $h_A$: $k_E - \dim h_A = 2$); $K = 4$ (3-way Engine A / Engine B / rank formula agreement: `True`).
      - **Exact quantum distance $d_Q$:** $d_Q = 3$ (Hamming weight `wt_H` in $\mathbb{F}_q^N$); exact witness: `(0 (0), 0 (0) | 0 (0), 1 (1) | 15 (α^2 + 2α), 4 (α + 1))`; method: `exact_mitm_syndrome_coset_search (dim_dual=4, |D|=531441; weights <= 2 exhaustively excluded)`.
      - **$\Omega$-dual $E^{\perp_\Omega}$ size & exactness note:** $|E^{\perp_\Omega}| = 531441$ vectors; exact $d_Q = 3$ independently proved by exact syndrome-MITM coset search in BOTH Engine A and Engine B (NOT random sampling), with all Hamming weights $\le 2$ exhaustively excluded.
      - **EAQECC parameters & bounds:** `[[6,4,3;2]]_27`; pure quantum code ($d_Q = \min\operatorname{wt}_H(E^{\perp_\Omega}\setminus\{0\}) = 3$): `True`; BDH $K+2(d_Q-1) = 8 \le N+c = 8$ (regime $2d_Q\le N+2$: `True`, saturated MDS: `True`); unassisted quantum Singleton $\le N$: `False`; strictly entanglement-assisted: `True`.
20. **Verification status:** **PASS (Dual-Engine Exact Agreement: Engine A == Engine B)** (`examples/phase1/engine_a.py (Python 3.11 stdlib)` vs `examples/phase1/engine_b.py (Python 3.11 stdlib, independent)`; `all_invariants_matched=True`). Ablation summary on this code: true $\dim h_\kappa = 0$, omit $\varphi_3 \to 0$ (changes hull dim: `False`), omit $\varphi_2 \to 0$, omit $\varphi_1 \to 0$, idempotent $v^2=v \to 0$ (changes hull dim: `False`).
21. **Transparent limitations / issues:**
    - E^{perp_Omega} has 531,441 vectors; exact d_Q = 3 was proved completely by exact syndrome MITM coset search independently in BOTH Engine A and Engine B (NOT random sampling), with explicit exclusion of weights <= 2; full exhaustive weight distribution of E^{perp_Omega} was not enumerated.
    - Manuscript Audit Note: Under Def. 2.1 & Lemma 2.5, dim(C^{perp_kappa}) = 0 != 4 = 3n - k, demonstrating that Lemma 3.4 of main_research_paper.tex is false; Theorems 3.3, 3.5, and 4.3 (including h_kappa(C) = C cap C^{perp_kappa} and E^{perp_Omega}) are completely unaffected.

---

### EX-13 — Characteristic-2 Extension Field F₁₆ BDH-Saturated MDS EAQECC with h_A=0 < rad_Omega=1

**Rationale:** Genuine λ-QT EAQECC over F_16 (q=16, n=2, κ=0, k=3, Regime C): [[6,2,4;2]]_16 is BDH-saturated MDS, strictly entanglement-assisted (K+2(d_Q-1) = 8 = N+c > N), with h_A = 0 < rad_Omega = 1 (true c = 2 vs erroneous 3), d_Q = 4, d_Gray = 4, d_A = 2. Complete exhaustive enumeration of BOTH C (4,096) and E^{perp_Omega} (4,096), plus independent dual-engine MITM cross-check.

1. **ID:** `EX-13` (genuinely NEW; excluded from existing manuscript/repo examples).
2. **Finite field 𝔽_q & explicit irreducible polynomial:** `F_16 = F_2[α]/<α^4 + α + 1>` ($q = 16$, prime $p = 2$, extension degree $m = 4$; `α` denotes the root of the irreducible defining polynomial over 𝔽_2).
3. **Block length $n$ & profile length $N$:** $n = 2$, $N = 3n = 6$.
4. **QT parameter $\lambda$ (and $\nu$):** $\lambda = 1 (1)$ (integer code `1`); $\nu = \lambda^{\sigma^{-1}} = 1 (1)$ (integer code `1`); quotient algebra `S = 𝔽_q[x]/⟨x^2 - 1⟩`.
5. **Twist parameters:** Constacyclic shift twist $T_\lambda(x) = \lambda x$ (`1 (1)`), Galois twist $\kappa = 0$, blockwise $T_\lambda(a \mid d^0 \mid d^1) = (T_\lambda a \mid T_\lambda d^0 \mid T_\lambda d^1)$ in $M = S^3$ with mixed-alphabet algebra $\mathfrak{A} = \mathbb{F}_q \times D$, $D = \mathbb{F}_q[v]/\langle v^2 \rangle$.
6. **Galois automorphism $\sigma(x) = x^{p^\kappa}$ & order:** σ(x) = x^(p^0) = x (identity); multiplicative order $\operatorname{ord}(\sigma) = 1$; $\sigma = \mathrm{id}$: `True`; $\sigma^2 = \mathrm{id}$: `True`; $\lambda = \nu$: `True`.
7. **Pairing regime A / B / C & factorization proof of $x^2 - \lambda$:** `x^2 - 1 = (x + 1)^2` over `F_16 = F_2[α]/<α^4 + α + 1>` (root(s): `1`; cofactor `1`, non-semisimple (repeated root, char p divides multiplicity)) → **Regime C** (partially split).
8. **$\kappa$ & EAQECC eligibility:** $\kappa = 0$ (`symmetric F_q-bilinear (Omega)`); EAQECC eligibility: **ELIGIBLE** ($\kappa = 0 \implies \sigma = \mathrm{id}$; EAQECC parameters reported in §2 and Item 19).
9. **Explicit generator matrix (raw & canonical RREF basis in profile coordinates `(u | d^0 | d^1)`):**
   - **Raw $S$-generating tuple(s):**
     ```text
     (6 (α^2 + α), 13 (α^3 + α^2 + 1) | 1 (1), 15 (α^3 + α^2 + α + 1) | 11 (α^3 + α + 1), 6 (α^2 + α))
     (13 (α^3 + α^2 + 1), 15 (α^3 + α^2 + α + 1) | 11 (α^3 + α + 1), 13 (α^3 + α^2 + 1) | 11 (α^3 + α + 1), 0 (0))
     ```
   - **Canonical RREF basis $B$:**
     ```text
     (1 (1), 0 (0) | 0 (0), 3 (α + 1) | 4 (α^2), 8 (α^3))
     (0 (0), 1 (1) | 0 (0), 3 (α + 1) | 7 (α^2 + α + 1), 11 (α^3 + α + 1))
     (0 (0), 0 (0) | 1 (1), 1 (1) | 5 (α^2 + 1), 5 (α^2 + 1))
     ```
10. **Code dimension $k$:** $k = 3$ ($|C| = q^k = 4096$ codewords; generators linearly independent: `True`); structure: **non-separable, pure_v=False, pure_u=False, V_subseteq_C=False** ($\dim\pi_1 C = 2$, $\dim\pi_2 C = 3$, $\dim d^0 = 2$, $\dim d^1 = 2$, separable: `False`, pure-$u$: `False`, pure-$v$: `False`, $V \subseteq C$: `False`).
11. **Explicit $T_\lambda$-invariance verification:** $T_\lambda(B) \subseteq C$ (`True`) and $T_\lambda^{-1}(B) \subseteq C$ verified exhaustively across all 4096 codewords in both engines (`all_codewords_verified=True`); $T_\nu$-invariant: `True`; dual $C^{\perp_\kappa}$ $T_\lambda$-invariant: `True`, $T_\nu$-invariant: `True`; hull $h_\kappa(C)$ $T_\lambda$-invariant: `True`, $T_\nu$-invariant: `True`.
12. **Gram components $\Gamma_1, \Gamma_2, \Gamma_3$ ($k \times k$, $(\Gamma_i)_{a,b} = \varphi_i(b_a, b_b)$):**
   - $\Gamma_1$:
     ```text
     [ 1 (1), 0 (0), 0 (0) ]
     [ 0 (0), 1 (1), 0 (0) ]
     [ 0 (0), 0 (0), 0 (0) ]
     ```
   - $\Gamma_2$:
     ```text
     [ 5 (α^2 + 1), 5 (α^2 + 1), 3 (α + 1) ]
     [ 5 (α^2 + 1), 5 (α^2 + 1), 3 (α + 1) ]
     [   3 (α + 1),   3 (α + 1),     0 (0) ]
     ```
   - $\Gamma_3$:
     ```text
     [       0 (0), 5 (α^2 + 1), 3 (α + 1) ]
     [ 5 (α^2 + 1),       0 (0), 3 (α + 1) ]
     [   3 (α + 1),   3 (α + 1),     0 (0) ]
     ```
13. **Combined Gram matrices $\widetilde{\Gamma}$ and $\Gamma$ ($k \times 3k$):** Convention: `Gamma_tilde = (Gamma_1^T | Gamma_2^T | Gamma_3^T) [right-slot, main_research_paper.tex Thm 3.5]`.
   - $\widetilde{\Gamma} = (\Gamma_1^T \mid \Gamma_2^T \mid \Gamma_3^T)$ (right-slot, Theorem 3.5(b)):
     ```text
     [ 1 (1), 0 (0), 0 (0), 5 (α^2 + 1), 5 (α^2 + 1), 3 (α + 1),       0 (0), 5 (α^2 + 1), 3 (α + 1) ]
     [ 0 (0), 1 (1), 0 (0), 5 (α^2 + 1), 5 (α^2 + 1), 3 (α + 1), 5 (α^2 + 1),       0 (0), 3 (α + 1) ]
     [ 0 (0), 0 (0), 0 (0),   3 (α + 1),   3 (α + 1),     0 (0),   3 (α + 1),   3 (α + 1),     0 (0) ]
     ```
   - $\Gamma = (\Gamma_1 \mid \Gamma_2 \mid \Gamma_3)$: identical to $\widetilde{\Gamma}$ on this code.
   - $\Gamma_\Omega = \Gamma_1 + \Gamma_2 + \Gamma_3$ (Section 4, $\kappa = 0$):
     ```text
     [ 4 (α^2),   0 (0), 0 (0) ]
     [   0 (0), 4 (α^2), 0 (0) ]
     [   0 (0),   0 (0), 0 (0) ]
     ```
14. **Combined Gram rank:** $\operatorname{rank}(\widetilde{\Gamma}) = 3$, $\operatorname{rank}(\Gamma) = 3$; partial ranks: $\operatorname{rank}\Gamma_1=2$, $\operatorname{rank}\Gamma_2=2$, $\operatorname{rank}\Gamma_3=2$, $\operatorname{rank}(\Gamma_1^T|\Gamma_2^T)=3$, $\operatorname{rank}(\Gamma_1^T|\Gamma_3^T)=3$, $\operatorname{rank}(\Gamma_2^T|\Gamma_3^T)=3$; ablation $\operatorname{rank}(\widetilde{\Gamma}_{v^2=v}) = 3$.
15. **Hull dimension via rank formula:** dim h_kappa(C) = k - rank(Gamma_tilde) $= 3 - 3 = 0$; canonical RREF hull basis: `{0}` (zero hull).
16. **Hull dimension via direct $\mathfrak{A}$-valued pairing computation (independent cross-check + left-slot $L$):** Direct linear-system solve $\{y \in C : \langle c, y \rangle_\kappa = 0\ \forall c \in C\}$ yields $\dim h_\kappa(C) = 0$; independent exhaustive codeword-pair enumeration yields $\dim h_\kappa(C) = 0$ (Engine A == Engine B: `True`, canonical RREF basis identical: `{0}` (zero hull)); left-slot hull $L = \{y \in C : \langle y, c \rangle_\kappa = 0\ \forall c \in C\}$ has $\dim L = 0$, set equality $h_\kappa(C) = L$: `True`; ambient $\mathfrak{A}$-dual dimension $\dim C^{\perp_\kappa} = 0$ vs $3n - k = 3$ (Lemma 3.4 equality holds here: `False`).
17. **Classical profile minimum distance $d_{\mathfrak{A}}$ (EXACT) & witness:** $d_{\mathfrak{A}}(C) = 2$ (wt_A(a | d0 | d1) = wt_H(a) + |{j : (d0_j, d1_j) != (0,0)}| in [0, 2n]); exact witness codeword: `(0 (0), 0 (0) | 1 (1), 1 (1) | 5 (α^2 + 1), 5 (α^2 + 1))`; method: exhaustive_codeword_enumeration (100% exhaustive over all q^k = 4096 codewords in BOTH Engine A and Engine B).
18. **Gray-image minimum distance $d_{\mathrm{Gray}}$ (EXACT) & witness:** $d_{\mathrm{Gray}}(\Phi(C)) = 4$ (wt_Gray(x) = wt_H(Phi(x)) in [0, 3n]); exact witness codeword: `(0 (0), 0 (0) | 1 (1), 1 (1) | 5 (α^2 + 1), 5 (α^2 + 1))`; method: exhaustive_codeword_enumeration (100% exhaustive over all q^k = 4096 codewords in BOTH Engine A and Engine B).
19. **Full classical weight distributions (EXACT, complete enumerators over all $q^k$ codewords):**
    - **$d_{\mathfrak{A}}$ ($\mathfrak{A}$-weight $\operatorname{wt}_{\mathfrak{A}}$):** A_0=1; w=2: 15, w=3: 510, w=4: 3570 (total = 4096).
    - **$d_{\mathrm{Gray}}$ (profile Hamming weight $\operatorname{wt}_H$):** A_0=1; w=4: 225, w=5: 1080, w=6: 2790 (total = 4096).
    - **EAQECC extension ($\kappa = 0$):**
      - $h_A$: dim 0; $\operatorname{rad}_\Omega$: dim 1; $h_A \subseteq \operatorname{rad}_\Omega$: `True` (strict $h_A \subsetneq \operatorname{rad}_\Omega$: `True`); $c = \operatorname{rank}(\Gamma_\Omega) = 2$ (wrong if using $h_A$: $k_E - \dim h_A = 3$); $K = 2$ (3-way Engine A / Engine B / rank formula agreement: `True`).
      - **Exact quantum distance $d_Q$:** $d_Q = 4$ (Hamming weight `wt_H` in $\mathbb{F}_q^N$); exact witness: `(2 (α), 6 (α^2 + α) | 13 (α^3 + α^2 + 1), 0 (0) | 0 (0), 1 (1))`; method: `exhaustive_Omega_dual_enumeration (4096 vectors)`.
      - **Full $\Omega$-dual $E^{\perp_\Omega}$ weight distribution** (4096 vectors, `wt_H`): A_0=1; w=4: 225, w=5: 1080, w=6: 2790.
      - **EAQECC parameters & bounds:** `[[6,2,4;2]]_16`; pure quantum code ($d_Q = \min\operatorname{wt}_H(E^{\perp_\Omega}\setminus\{0\}) = 4$): `True`; BDH $K+2(d_Q-1) = 8 \le N+c = 8$ (regime $2d_Q\le N+2$: `True`, saturated MDS: `True`); unassisted quantum Singleton $\le N$: `False`; strictly entanglement-assisted: `True`.
20. **Verification status:** **PASS (Dual-Engine Exact Agreement: Engine A == Engine B)** (`examples/phase1/engine_a.py (Python 3.11 stdlib)` vs `examples/phase1/engine_b.py (Python 3.11 stdlib, independent)`; `all_invariants_matched=True`). Ablation summary on this code: true $\dim h_\kappa = 0$, omit $\varphi_3 \to 0$ (changes hull dim: `False`), omit $\varphi_2 \to 0$, omit $\varphi_1 \to 0$, idempotent $v^2=v \to 0$ (changes hull dim: `False`).
21. **Transparent limitations / issues:**
    - Manuscript Audit Note: Under Def. 2.1 & Lemma 2.5, dim(C^{perp_kappa}) = 0 != 3 = 3n - k, demonstrating that Lemma 3.4 of main_research_paper.tex is false; Theorems 3.3, 3.5, and 4.3 (including h_kappa(C) = C cap C^{perp_kappa} and E^{perp_Omega}) are completely unaffected.

---

### EX-14 — Characteristic-5 Extension Field F₂₅ BDH-Saturated MDS EAQECC ([[6,3,4;3]]₂₅)

**Rationale:** Genuine λ-QT EAQECC over F_25 = F_5[α]/<α^2+α+2> (q=25, n=2, κ=0, k=3): [[6,3,4;3]]_25 is maximally entangled, BDH-saturated MDS, and strictly entanglement-assisted (K+2(d_Q-1) = 9 = N+c > N), with d_Q = 4, d_Gray = 4, d_A = 2. Complete exhaustive enumeration of BOTH C (15,625) and E^{perp_Omega} (15,625) in both engines.

1. **ID:** `EX-14` (genuinely NEW; excluded from existing manuscript/repo examples).
2. **Finite field 𝔽_q & explicit irreducible polynomial:** `F_25 = F_5[α]/<α^2 + α + 2>` ($q = 25$, prime $p = 5$, extension degree $m = 2$; `α` denotes the root of the irreducible defining polynomial over 𝔽_5).
3. **Block length $n$ & profile length $N$:** $n = 2$, $N = 3n = 6$.
4. **QT parameter $\lambda$ (and $\nu$):** $\lambda = 2 (2)$ (integer code `2`); $\nu = \lambda^{\sigma^{-1}} = 3 (3)$ (integer code `3`); quotient algebra `S = 𝔽_q[x]/⟨x^2 - (2)⟩`.
5. **Twist parameters:** Constacyclic shift twist $T_\lambda(x) = \lambda x$ (`2 (2)`), Galois twist $\kappa = 0$, blockwise $T_\lambda(a \mid d^0 \mid d^1) = (T_\lambda a \mid T_\lambda d^0 \mid T_\lambda d^1)$ in $M = S^3$ with mixed-alphabet algebra $\mathfrak{A} = \mathbb{F}_q \times D$, $D = \mathbb{F}_q[v]/\langle v^2 \rangle$.
6. **Galois automorphism $\sigma(x) = x^{p^\kappa}$ & order:** σ(x) = x^(p^0) = x (identity); multiplicative order $\operatorname{ord}(\sigma) = 1$; $\sigma = \mathrm{id}$: `True`; $\sigma^2 = \mathrm{id}$: `True`; $\lambda = \nu$: `False`.
7. **Pairing regime A / B / C & factorization proof of $x^2 - \lambda$:** `x^2 - (2)` splits **completely** into 2 distinct linear factors over 𝔽_q with roots `α + 3, 4α + 2` (each multiplicity 1) → **Regime B** (split semisimple).
8. **$\kappa$ & EAQECC eligibility:** $\kappa = 0$ (`symmetric F_q-bilinear (Omega)`); EAQECC eligibility: **ELIGIBLE** ($\kappa = 0 \implies \sigma = \mathrm{id}$; EAQECC parameters reported in §2 and Item 19).
9. **Explicit generator matrix (raw & canonical RREF basis in profile coordinates `(u | d^0 | d^1)`):**
   - **Raw $S$-generating tuple(s):**
     ```text
     (23 (4α + 3), 6 (α + 1) | 8 (α + 3), 6 (α + 1) | 19 (3α + 4), 4 (4))
     (0 (0), 20 (4α) | 0 (0), 22 (4α + 2) | 14 (2α + 4), 17 (3α + 2))
     ```
   - **Canonical RREF basis $B$:**
     ```text
     (1 (1), 0 (0) | 0 (0), 18 (3α + 3) | 7 (α + 2), 16 (3α + 1))
     (0 (0), 1 (1) | 0 (0), 7 (α + 2) | 10 (2α), 8 (α + 3))
     (0 (0), 0 (0) | 1 (1), 19 (3α + 4) | 9 (α + 4), 15 (3α))
     ```
10. **Code dimension $k$:** $k = 3$ ($|C| = q^k = 15625$ codewords; generators linearly independent: `True`); structure: **non-separable, pure_v=False, pure_u=False, V_subseteq_C=False** ($\dim\pi_1 C = 2$, $\dim\pi_2 C = 3$, $\dim d^0 = 2$, $\dim d^1 = 2$, separable: `False`, pure-$u$: `False`, pure-$v$: `False`, $V \subseteq C$: `False`).
11. **Explicit $T_\lambda$-invariance verification:** $T_\lambda(B) \subseteq C$ (`True`) and $T_\lambda^{-1}(B) \subseteq C$ verified exhaustively across all 15625 codewords in both engines (`all_codewords_verified=True`); $T_\nu$-invariant: `False`; dual $C^{\perp_\kappa}$ $T_\lambda$-invariant: `True`, $T_\nu$-invariant: `True`; hull $h_\kappa(C)$ $T_\lambda$-invariant: `True`, $T_\nu$-invariant: `True`.
12. **Gram components $\Gamma_1, \Gamma_2, \Gamma_3$ ($k \times k$, $(\Gamma_i)_{a,b} = \varphi_i(b_a, b_b)$):**
   - $\Gamma_1$:
     ```text
     [ 1 (1), 0 (0), 0 (0) ]
     [ 0 (0), 1 (1), 0 (0) ]
     [ 0 (0), 0 (0), 0 (0) ]
     ```
   - $\Gamma_2$:
     ```text
     [ 21 (4α + 1),       5 (α), 14 (2α + 4) ]
     [       5 (α), 17 (3α + 2), 12 (2α + 2) ]
     [ 14 (2α + 4), 12 (2α + 2),       4 (4) ]
     ```
   - $\Gamma_3$:
     ```text
     [       5 (α), 19 (3α + 4),     10 (2α) ]
     [ 19 (3α + 4), 18 (3α + 3),       0 (0) ]
     [     10 (2α),       0 (0), 17 (3α + 2) ]
     ```
13. **Combined Gram matrices $\widetilde{\Gamma}$ and $\Gamma$ ($k \times 3k$):** Convention: `Gamma_tilde = (Gamma_1^T | Gamma_2^T | Gamma_3^T) [right-slot, main_research_paper.tex Thm 3.5]`.
   - $\widetilde{\Gamma} = (\Gamma_1^T \mid \Gamma_2^T \mid \Gamma_3^T)$ (right-slot, Theorem 3.5(b)):
     ```text
     [ 1 (1), 0 (0), 0 (0), 21 (4α + 1),       5 (α), 14 (2α + 4),       5 (α), 19 (3α + 4),     10 (2α) ]
     [ 0 (0), 1 (1), 0 (0),       5 (α), 17 (3α + 2), 12 (2α + 2), 19 (3α + 4), 18 (3α + 3),       0 (0) ]
     [ 0 (0), 0 (0), 0 (0), 14 (2α + 4), 12 (2α + 2),       4 (4),     10 (2α),       0 (0), 17 (3α + 2) ]
     ```
   - $\Gamma = (\Gamma_1 \mid \Gamma_2 \mid \Gamma_3)$: identical to $\widetilde{\Gamma}$ on this code.
   - $\Gamma_\Omega = \Gamma_1 + \Gamma_2 + \Gamma_3$ (Section 4, $\kappa = 0$):
     ```text
     [       2 (2), 24 (4α + 4), 24 (4α + 4) ]
     [ 24 (4α + 4),   6 (α + 1), 12 (2α + 2) ]
     [ 24 (4α + 4), 12 (2α + 2), 16 (3α + 1) ]
     ```
14. **Combined Gram rank:** $\operatorname{rank}(\widetilde{\Gamma}) = 3$, $\operatorname{rank}(\Gamma) = 3$; partial ranks: $\operatorname{rank}\Gamma_1=2$, $\operatorname{rank}\Gamma_2=2$, $\operatorname{rank}\Gamma_3=3$, $\operatorname{rank}(\Gamma_1^T|\Gamma_2^T)=3$, $\operatorname{rank}(\Gamma_1^T|\Gamma_3^T)=3$, $\operatorname{rank}(\Gamma_2^T|\Gamma_3^T)=3$; ablation $\operatorname{rank}(\widetilde{\Gamma}_{v^2=v}) = 3$.
15. **Hull dimension via rank formula:** dim h_kappa(C) = k - rank(Gamma_tilde) $= 3 - 3 = 0$; canonical RREF hull basis: `{0}` (zero hull).
16. **Hull dimension via direct $\mathfrak{A}$-valued pairing computation (independent cross-check + left-slot $L$):** Direct linear-system solve $\{y \in C : \langle c, y \rangle_\kappa = 0\ \forall c \in C\}$ yields $\dim h_\kappa(C) = 0$; independent exhaustive codeword-pair enumeration yields $\dim h_\kappa(C) = 0$ (Engine A == Engine B: `True`, canonical RREF basis identical: `{0}` (zero hull)); left-slot hull $L = \{y \in C : \langle y, c \rangle_\kappa = 0\ \forall c \in C\}$ has $\dim L = 0$, set equality $h_\kappa(C) = L$: `True`; ambient $\mathfrak{A}$-dual dimension $\dim C^{\perp_\kappa} = 0$ vs $3n - k = 3$ (Lemma 3.4 equality holds here: `False`).
17. **Classical profile minimum distance $d_{\mathfrak{A}}$ (EXACT) & witness:** $d_{\mathfrak{A}}(C) = 2$ (wt_A(a | d0 | d1) = wt_H(a) + |{j : (d0_j, d1_j) != (0,0)}| in [0, 2n]); exact witness codeword: `(0 (0), 0 (0) | 1 (1), 19 (3α + 4) | 9 (α + 4), 15 (3α))`; method: exhaustive_codeword_enumeration (100% exhaustive over all q^k = 15625 codewords in BOTH Engine A and Engine B).
18. **Gray-image minimum distance $d_{\mathrm{Gray}}$ (EXACT) & witness:** $d_{\mathrm{Gray}}(\Phi(C)) = 4$ (wt_Gray(x) = wt_H(Phi(x)) in [0, 3n]); exact witness codeword: `(0 (0), 0 (0) | 1 (1), 19 (3α + 4) | 9 (α + 4), 15 (3α))`; method: exhaustive_codeword_enumeration (100% exhaustive over all q^k = 15625 codewords in BOTH Engine A and Engine B).
19. **Full classical weight distributions (EXACT, complete enumerators over all $q^k$ codewords):**
    - **$d_{\mathfrak{A}}$ ($\mathfrak{A}$-weight $\operatorname{wt}_{\mathfrak{A}}$):** A_0=1; w=2: 24, w=3: 1248, w=4: 14352 (total = 15625).
    - **$d_{\mathrm{Gray}}$ (profile Hamming weight $\operatorname{wt}_H$):** A_0=1; w=4: 360, w=5: 3024, w=6: 12240 (total = 15625).
    - **EAQECC extension ($\kappa = 0$):**
      - $h_A$: dim 0; $\operatorname{rad}_\Omega$: dim 0; $h_A \subseteq \operatorname{rad}_\Omega$: `True` (strict $h_A \subsetneq \operatorname{rad}_\Omega$: `False`); $c = \operatorname{rank}(\Gamma_\Omega) = 3$ (wrong if using $h_A$: $k_E - \dim h_A = 3$); $K = 3$ (3-way Engine A / Engine B / rank formula agreement: `True`).
      - **Exact quantum distance $d_Q$:** $d_Q = 4$ (Hamming weight `wt_H` in $\mathbb{F}_q^N$); exact witness: `(8 (α + 3), 1 (1) | 14 (2α + 4), 0 (0) | 0 (0), 1 (1))`; method: `exhaustive_Omega_dual_enumeration (15625 vectors)`.
      - **Full $\Omega$-dual $E^{\perp_\Omega}$ weight distribution** (15625 vectors, `wt_H`): A_0=1; w=4: 360, w=5: 3024, w=6: 12240.
      - **EAQECC parameters & bounds:** `[[6,3,4;3]]_25`; pure quantum code ($d_Q = \min\operatorname{wt}_H(E^{\perp_\Omega}\setminus\{0\}) = 4$): `True`; BDH $K+2(d_Q-1) = 9 \le N+c = 9$ (regime $2d_Q\le N+2$: `True`, saturated MDS: `True`); unassisted quantum Singleton $\le N$: `False`; strictly entanglement-assisted: `True`.
20. **Verification status:** **PASS (Dual-Engine Exact Agreement: Engine A == Engine B)** (`examples/phase1/engine_a.py (Python 3.11 stdlib)` vs `examples/phase1/engine_b.py (Python 3.11 stdlib, independent)`; `all_invariants_matched=True`). Ablation summary on this code: true $\dim h_\kappa = 0$, omit $\varphi_3 \to 0$ (changes hull dim: `False`), omit $\varphi_2 \to 0$, omit $\varphi_1 \to 0$, idempotent $v^2=v \to 0$ (changes hull dim: `False`).
21. **Transparent limitations / issues:**
    - Manuscript Audit Note: Under Def. 2.1 & Lemma 2.5, dim(C^{perp_kappa}) = 0 != 3 = 3n - k, demonstrating that Lemma 3.4 of main_research_paper.tex is false; Theorems 3.3, 3.5, and 4.3 (including h_kappa(C) = C cap C^{perp_kappa} and E^{perp_Omega}) are completely unaffected.

---

### EX-15 — Large Nontrivial Hull (dim h_A = 3 in k=5) Impure EAQECC over F₄ ([[9,1,3;2]]₄)

**Rationale:** Demonstrates large classical hull dimension h_A = 3 (equal to rad_Omega = 3, c = 2) in a non-pure-V k=5 λ-QT code over F_4 (n=3, λ=1, κ=0). Note that c = rank(Gamma_Omega) = 2 != k - dim h_A = 2 (here they agree because h_A = rad_Omega, yet dim h_A = 3 is large while c = 2 < 3!). Yields IMPURE EAQECC [[9,1,3;2]]_4 with d_Q = 3, d_Gray = 1, d_A = 1, verified by complete exhaustive enumeration of both C (1,024) and E^{perp_Omega} (256).

1. **ID:** `EX-15` (genuinely NEW; excluded from existing manuscript/repo examples).
2. **Finite field 𝔽_q & explicit irreducible polynomial:** `F_4 = F_2[α]/<α^2 + α + 1>` ($q = 4$, prime $p = 2$, extension degree $m = 2$; `α` denotes the root of the irreducible defining polynomial over 𝔽_2).
3. **Block length $n$ & profile length $N$:** $n = 3$, $N = 3n = 9$.
4. **QT parameter $\lambda$ (and $\nu$):** $\lambda = 1 (1)$ (integer code `1`); $\nu = \lambda^{\sigma^{-1}} = 1 (1)$ (integer code `1`); quotient algebra `S = 𝔽_q[x]/⟨x^3 - 1⟩`.
5. **Twist parameters:** Constacyclic shift twist $T_\lambda(x) = \lambda x$ (`1 (1)`), Galois twist $\kappa = 0$, blockwise $T_\lambda(a \mid d^0 \mid d^1) = (T_\lambda a \mid T_\lambda d^0 \mid T_\lambda d^1)$ in $M = S^3$ with mixed-alphabet algebra $\mathfrak{A} = \mathbb{F}_q \times D$, $D = \mathbb{F}_q[v]/\langle v^2 \rangle$.
6. **Galois automorphism $\sigma(x) = x^{p^\kappa}$ & order:** σ(x) = x^(p^0) = x (identity); multiplicative order $\operatorname{ord}(\sigma) = 1$; $\sigma = \mathrm{id}$: `True`; $\sigma^2 = \mathrm{id}$: `True`; $\lambda = \nu$: `True`.
7. **Pairing regime A / B / C & factorization proof of $x^3 - \lambda$:** `x^3 - 1` splits **completely** into 3 distinct linear factors over 𝔽_q with roots `1, α, α + 1` (each multiplicity 1) → **Regime B** (split semisimple).
8. **$\kappa$ & EAQECC eligibility:** $\kappa = 0$ (`symmetric F_q-bilinear (Omega)`); EAQECC eligibility: **ELIGIBLE** ($\kappa = 0 \implies \sigma = \mathrm{id}$; EAQECC parameters reported in §2 and Item 19).
9. **Explicit generator matrix (raw & canonical RREF basis in profile coordinates `(u | d^0 | d^1)`):**
   - **Raw $S$-generating tuple(s):**
     ```text
     (0 (0), 0 (0), 0 (0) | 0 (0), 0 (0), 0 (0) | 1 (1), 0 (0), 0 (0))
     (1 (1), 1 (1), 0 (0) | 0 (0), 0 (0), 0 (0) | 0 (0), 0 (0), 0 (0))
     ```
   - **Canonical RREF basis $B$:**
     ```text
     (1 (1), 0 (0), 1 (1) | 0 (0), 0 (0), 0 (0) | 0 (0), 0 (0), 0 (0))
     (0 (0), 1 (1), 1 (1) | 0 (0), 0 (0), 0 (0) | 0 (0), 0 (0), 0 (0))
     (0 (0), 0 (0), 0 (0) | 0 (0), 0 (0), 0 (0) | 1 (1), 0 (0), 0 (0))
     (0 (0), 0 (0), 0 (0) | 0 (0), 0 (0), 0 (0) | 0 (0), 1 (1), 0 (0))
     (0 (0), 0 (0), 0 (0) | 0 (0), 0 (0), 0 (0) | 0 (0), 0 (0), 1 (1))
     ```
10. **Code dimension $k$:** $k = 5$ ($|C| = q^k = 1024$ codewords; generators linearly independent: `True`); structure: **separable, pure_v=False, pure_u=False, V_subseteq_C=True** ($\dim\pi_1 C = 2$, $\dim\pi_2 C = 3$, $\dim d^0 = 0$, $\dim d^1 = 3$, separable: `True`, pure-$u$: `False`, pure-$v$: `False`, $V \subseteq C$: `True`).
11. **Explicit $T_\lambda$-invariance verification:** $T_\lambda(B) \subseteq C$ (`True`) and $T_\lambda^{-1}(B) \subseteq C$ verified exhaustively across all 1024 codewords in both engines (`all_codewords_verified=True`); $T_\nu$-invariant: `True`; dual $C^{\perp_\kappa}$ $T_\lambda$-invariant: `True`, $T_\nu$-invariant: `True`; hull $h_\kappa(C)$ $T_\lambda$-invariant: `True`, $T_\nu$-invariant: `True`.
12. **Gram components $\Gamma_1, \Gamma_2, \Gamma_3$ ($k \times k$, $(\Gamma_i)_{a,b} = \varphi_i(b_a, b_b)$):**
   - $\Gamma_1$:
     ```text
     [ 0 (0), 1 (1), 0 (0), 0 (0), 0 (0) ]
     [ 1 (1), 0 (0), 0 (0), 0 (0), 0 (0) ]
     [ 0 (0), 0 (0), 0 (0), 0 (0), 0 (0) ]
     [ 0 (0), 0 (0), 0 (0), 0 (0), 0 (0) ]
     [ 0 (0), 0 (0), 0 (0), 0 (0), 0 (0) ]
     ```
   - $\Gamma_2$:
     ```text
     [ 0 (0), 0 (0), 0 (0), 0 (0), 0 (0) ]
     [ 0 (0), 0 (0), 0 (0), 0 (0), 0 (0) ]
     [ 0 (0), 0 (0), 0 (0), 0 (0), 0 (0) ]
     [ 0 (0), 0 (0), 0 (0), 0 (0), 0 (0) ]
     [ 0 (0), 0 (0), 0 (0), 0 (0), 0 (0) ]
     ```
   - $\Gamma_3$:
     ```text
     [ 0 (0), 0 (0), 0 (0), 0 (0), 0 (0) ]
     [ 0 (0), 0 (0), 0 (0), 0 (0), 0 (0) ]
     [ 0 (0), 0 (0), 0 (0), 0 (0), 0 (0) ]
     [ 0 (0), 0 (0), 0 (0), 0 (0), 0 (0) ]
     [ 0 (0), 0 (0), 0 (0), 0 (0), 0 (0) ]
     ```
13. **Combined Gram matrices $\widetilde{\Gamma}$ and $\Gamma$ ($k \times 3k$):** Convention: `Gamma_tilde = (Gamma_1^T | Gamma_2^T | Gamma_3^T) [right-slot, main_research_paper.tex Thm 3.5]`.
   - $\widetilde{\Gamma} = (\Gamma_1^T \mid \Gamma_2^T \mid \Gamma_3^T)$ (right-slot, Theorem 3.5(b)):
     ```text
     [ 0 (0), 1 (1), 0 (0), 0 (0), 0 (0), 0 (0), 0 (0), 0 (0), 0 (0), 0 (0), 0 (0), 0 (0), 0 (0), 0 (0), 0 (0) ]
     [ 1 (1), 0 (0), 0 (0), 0 (0), 0 (0), 0 (0), 0 (0), 0 (0), 0 (0), 0 (0), 0 (0), 0 (0), 0 (0), 0 (0), 0 (0) ]
     [ 0 (0), 0 (0), 0 (0), 0 (0), 0 (0), 0 (0), 0 (0), 0 (0), 0 (0), 0 (0), 0 (0), 0 (0), 0 (0), 0 (0), 0 (0) ]
     [ 0 (0), 0 (0), 0 (0), 0 (0), 0 (0), 0 (0), 0 (0), 0 (0), 0 (0), 0 (0), 0 (0), 0 (0), 0 (0), 0 (0), 0 (0) ]
     [ 0 (0), 0 (0), 0 (0), 0 (0), 0 (0), 0 (0), 0 (0), 0 (0), 0 (0), 0 (0), 0 (0), 0 (0), 0 (0), 0 (0), 0 (0) ]
     ```
   - $\Gamma = (\Gamma_1 \mid \Gamma_2 \mid \Gamma_3)$: identical to $\widetilde{\Gamma}$ on this code.
   - $\Gamma_\Omega = \Gamma_1 + \Gamma_2 + \Gamma_3$ (Section 4, $\kappa = 0$):
     ```text
     [ 0 (0), 1 (1), 0 (0), 0 (0), 0 (0) ]
     [ 1 (1), 0 (0), 0 (0), 0 (0), 0 (0) ]
     [ 0 (0), 0 (0), 0 (0), 0 (0), 0 (0) ]
     [ 0 (0), 0 (0), 0 (0), 0 (0), 0 (0) ]
     [ 0 (0), 0 (0), 0 (0), 0 (0), 0 (0) ]
     ```
14. **Combined Gram rank:** $\operatorname{rank}(\widetilde{\Gamma}) = 2$, $\operatorname{rank}(\Gamma) = 2$; partial ranks: $\operatorname{rank}\Gamma_1=2$, $\operatorname{rank}\Gamma_2=0$, $\operatorname{rank}\Gamma_3=0$, $\operatorname{rank}(\Gamma_1^T|\Gamma_2^T)=2$, $\operatorname{rank}(\Gamma_1^T|\Gamma_3^T)=2$, $\operatorname{rank}(\Gamma_2^T|\Gamma_3^T)=0$; ablation $\operatorname{rank}(\widetilde{\Gamma}_{v^2=v}) = 5$.
15. **Hull dimension via rank formula:** dim h_kappa(C) = k - rank(Gamma_tilde) $= 5 - 2 = 3$; canonical RREF hull basis: `(0 (0), 0 (0), 0 (0) | 0 (0), 0 (0), 0 (0) | 1 (1), 0 (0), 0 (0))`, `(0 (0), 0 (0), 0 (0) | 0 (0), 0 (0), 0 (0) | 0 (0), 1 (1), 0 (0))`, `(0 (0), 0 (0), 0 (0) | 0 (0), 0 (0), 0 (0) | 0 (0), 0 (0), 1 (1))`.
16. **Hull dimension via direct $\mathfrak{A}$-valued pairing computation (independent cross-check + left-slot $L$):** Direct linear-system solve $\{y \in C : \langle c, y \rangle_\kappa = 0\ \forall c \in C\}$ yields $\dim h_\kappa(C) = 3$; independent exhaustive codeword-pair enumeration yields $\dim h_\kappa(C) = 3$ (Engine A == Engine B: `True`, canonical RREF basis identical: `(0 (0), 0 (0), 0 (0) | 0 (0), 0 (0), 0 (0) | 1 (1), 0 (0), 0 (0))`, `(0 (0), 0 (0), 0 (0) | 0 (0), 0 (0), 0 (0) | 0 (0), 1 (1), 0 (0))`, `(0 (0), 0 (0), 0 (0) | 0 (0), 0 (0), 0 (0) | 0 (0), 0 (0), 1 (1))`); left-slot hull $L = \{y \in C : \langle y, c \rangle_\kappa = 0\ \forall c \in C\}$ has $\dim L = 3$, set equality $h_\kappa(C) = L$: `True`; ambient $\mathfrak{A}$-dual dimension $\dim C^{\perp_\kappa} = 4$ vs $3n - k = 4$ (Lemma 3.4 equality holds here: `True`).
17. **Classical profile minimum distance $d_{\mathfrak{A}}$ (EXACT) & witness:** $d_{\mathfrak{A}}(C) = 1$ (wt_A(a | d0 | d1) = wt_H(a) + |{j : (d0_j, d1_j) != (0,0)}| in [0, 2n]); exact witness codeword: `(0 (0), 0 (0), 0 (0) | 0 (0), 0 (0), 0 (0) | 0 (0), 0 (0), 1 (1))`; method: exhaustive_codeword_enumeration (100% exhaustive over all q^k = 1024 codewords in BOTH Engine A and Engine B).
18. **Gray-image minimum distance $d_{\mathrm{Gray}}$ (EXACT) & witness:** $d_{\mathrm{Gray}}(\Phi(C)) = 1$ (wt_Gray(x) = wt_H(Phi(x)) in [0, 3n]); exact witness codeword: `(0 (0), 0 (0), 0 (0) | 0 (0), 0 (0), 0 (0) | 0 (0), 0 (0), 1 (1))`; method: exhaustive_codeword_enumeration (100% exhaustive over all q^k = 1024 codewords in BOTH Engine A and Engine B).
19. **Full classical weight distributions (EXACT, complete enumerators over all $q^k$ codewords):**
    - **$d_{\mathfrak{A}}$ ($\mathfrak{A}$-weight $\operatorname{wt}_{\mathfrak{A}}$):** A_0=1; w=1: 9, w=2: 36, w=3: 114, w=4: 297, w=5: 405, w=6: 162 (total = 1024).
    - **$d_{\mathrm{Gray}}$ (profile Hamming weight $\operatorname{wt}_H$):** A_0=1; w=1: 9, w=2: 36, w=3: 114, w=4: 297, w=5: 405, w=6: 162 (total = 1024).
    - **EAQECC extension ($\kappa = 0$):**
      - $h_A$: dim 3; $\operatorname{rad}_\Omega$: dim 3; $h_A \subseteq \operatorname{rad}_\Omega$: `True` (strict $h_A \subsetneq \operatorname{rad}_\Omega$: `False`); $c = \operatorname{rank}(\Gamma_\Omega) = 2$ (wrong if using $h_A$: $k_E - \dim h_A = 2$); $K = 1$ (3-way Engine A / Engine B / rank formula agreement: `True`).
      - **Exact quantum distance $d_Q$:** $d_Q = 3$ (Hamming weight `wt_H` in $\mathbb{F}_q^N$); exact witness: `(1 (1), 1 (1), 1 (1) | 0 (0), 0 (0), 0 (0) | 0 (0), 0 (0), 0 (0))`; method: `exhaustive_Omega_dual_enumeration (256 vectors)`.
      - **Full $\Omega$-dual $E^{\perp_\Omega}$ weight distribution** (256 vectors, `wt_H`): A_0=1; w=1: 9, w=2: 27, w=3: 30, w=4: 27, w=5: 81, w=6: 81.
      - **EAQECC parameters & bounds:** `[[9,1,3;2]]_4`; pure quantum code ($d_Q = \min\operatorname{wt}_H(E^{\perp_\Omega}\setminus\{0\}) = 1$): `False`; BDH $K+2(d_Q-1) = 5 \le N+c = 11$ (regime $2d_Q\le N+2$: `True`, saturated MDS: `False`); unassisted quantum Singleton $\le N$: `True`; strictly entanglement-assisted: `False`.
20. **Verification status:** **PASS (Dual-Engine Exact Agreement: Engine A == Engine B)** (`examples/phase1/engine_a.py (Python 3.11 stdlib)` vs `examples/phase1/engine_b.py (Python 3.11 stdlib, independent)`; `all_invariants_matched=True`). Ablation summary on this code: true $\dim h_\kappa = 3$, omit $\varphi_3 \to 3$ (changes hull dim: `False`), omit $\varphi_2 \to 3$, omit $\varphi_1 \to 5$, idempotent $v^2=v \to 0$ (changes hull dim: `True`).
21. **Transparent limitations / issues:**
    - All manuscript pairing/hull theorems (Thm 3.3, Thm 3.5) verified cleanly; note global paper audit finding that Lemma 3.4 (dim C^{perp_kappa} = 3n-k) is false in general on other codes (documented separately in Phase 1 Audit section).

---

## 4. Dual-Engine Verified Manuscript Audit Records (`AUDIT-01`, `AUDIT-01b`, `AUDIT-02`–`AUDIT-05`)

- **`AUDIT-01`**: Refutes Lemma 3.4 (dim C^{perp_0} = 3n - k) on existing manuscript Example 4.5 [[6,5,2;1]]_9 (Dual-Engine Verified: `PASS`, Engine A == Engine B).
- **`AUDIT-02`**: Refutes Lemma 3.4 (dim C^{perp_0} = 3n - k) on a genuine T_1-invariant lambda-QT code over F_4, n=4, lam=1 (Dual-Engine Verified: `PASS`, Engine A == Engine B).
- **`AUDIT-03`**: Strict self-orthogonality (C subsetneq C^{perp_0}) on genuine T_1-invariant lambda-QT code over F_4, n=4, lam=1 (Gamma=0, k=5, dim C^{perp_0}=7 > k=5; contrast AUDIT-02 where dim C^{perp_0}=6 != 10=3n-k) (Dual-Engine Verified: `PASS`, Engine A == Engine B).
- **`AUDIT-01b`**: Minimal n=1 counterexample refuting Lemma 3.4: C = F(1|1) in F_9^3 (k=1, 3n-k=2, dim C^{perp_0}=0 != 2) (Dual-Engine Verified: `PASS`, Engine A == Engine B).
- **`AUDIT-04`**: Proposition 3.12(c) audit: manuscript proof at L977-982 cites false Lemma 3.4, whereas statement C=C^{perp_0} iff (Gamma=0 and 2k=3n) holds for kappa=0 via Prop 4.1 nondegeneracy of Omega (Dual-Engine Verified: `PASS`, Engine A == Engine B).
- **`AUDIT-05`**: Verifies Theorem 4.3(c) edge case: E^{perp_Omega} subsetneq E (non-self-dual!) has E^{perp_Omega}\E = empty so d_Q is undefined (Dual-Engine Verified: `PASS`, Engine A == Engine B).

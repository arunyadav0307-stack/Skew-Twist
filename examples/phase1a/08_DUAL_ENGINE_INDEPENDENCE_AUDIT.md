# Phase 1A — Hostile Dual-Engine Independence Audit & Third Verification Route (§8)

**Audit Scope:** Perform a rigorous line-by-line code audit comparing `examples/phase1/engine_a.py`, `examples/phase1/engine_b.py`, `examples/phase1/explore_and_build_examples.py`, `examples/phase1/verify_phase1_suite.py`, and `examples/phase1/generate_phase1_reports.py` against Phase 1's independence claims, and verify independence of our **Third Verification Route** (`examples/phase1a/independent_third_route_engine.py`).

---

## 1. Phase 1's Explicit Dual-Engine Independence Claims (Under Audit)

Phase 1's reports make sweeping claims of complete algorithmic and implementation independence:
- `PHASE1_FINAL_REPORT.md` L21 & L96–125 (`generate_phase1_reports.py` L479, L570–576):
  - Claims `engine_b.py` is a `"Completely independent second pure-Python 3.11 verification engine (bit-vector field arithmetic, independent pairing/Gram assembly, independent linear solver, independent syndrome-MITM coset solver; zero shared code with Engine A)"`.
  - Claims `"packed integer bit-vector arithmetic"` in `engine_b.py` vs `"polynomial-basis field arithmetic"` in `engine_a.py`.
  - Claims `"3-way K check: N - k_E + c, 2k_E - rank(W), and Theorem 4.3(b) N - k_E - dim h_Omega"` in BOTH engines.
  - Claims `engine_a.py` and `engine_b.py` verified `"T_lambda(B) subseteq C and T_lambda^{-1}(B) subseteq C exhaustively across all q^k codewords"`.
- `PHASE1_EXAMPLES_REGISTER.md` Item 20 on all 15 examples: `"PASS (Dual-Engine Exact Agreement: Engine A == Engine B) ... zero shared code"`.

---

## 2. Forensic Code Audit: Shared Assumptions, Shared Data, and False Independence Claims

Line-by-line inspection of `engine_a.py` (71,502 B) and `engine_b.py` (44,206 B) **REFUTES** Phase 1's independence claims across **eight concrete dimensions**:

| Audit Dimension | What Phase 1 Claimed | Actual Code Reality (Exact File & Line Citations) | Independence Verdict |
|---|---|---|---|
| **1. Finite Field Representation & Irreducible Polynomials** | Engine B uses `"packed integer bit-vector arithmetic"` independent of Engine A's polynomial basis. | **FALSE.** `engine_a.py` L206–215 (`make_standard_fields`) and `engine_b.py` L108–118 (`make_fields_b`) hardcode the **EXACT SAME 6 irreducible polynomials** (`t^2+t+1`, `t^3+t+1`, `t^2+1`, `t^4+t+1`, `t^2+t+2`, `t^3-t+1`) and the **EXACT SAME base-$p$ integer encoding** (`sum(c_i * p^i)`). `FieldB.add/mul` uses precomputed lookup tables over the exact same integer encoding, NOT bit-vector arithmetic! | **SHARED / FALSE CLAIM** |
| **2. Pairing Implementation $\langle x, y \rangle_\kappa$** | Engine B computes pairing independently in $\mathfrak{A} = \mathbb{F}_q \times D$. | **FALSE.** `engine_b.py` L476–518 (`pair_A`) **literally delegates to `self.phi_1`, `self.phi_2`, `self.phi_3`** (identical formulas to `engine_a.py` L664–690)! It does **NOT** perform direct $D$-ring multiplication at all! Worse, the unused dead-code methods `d_add`, `d_mul`, `d_sigma` in `engine_b.py` L486–494 **hardcode $v^2 = \lambda$** instead of $v^2 = 0$! | **SHARED / FALSE CLAIM** |
| **3. Gram Assembly $\widetilde{\Gamma}$ & Hull Formula** | Independent Gram assembly & rank verification. | `engine_b.py` L597–609 builds `G1, G2, G3, G1T, G2T, G3T, Gamma_tilde, Gamma` via the **exact same expressions** as `engine_a.py` L1005–1030, and computes `hull_basis_gram` via the **exact same nullspace + `sigma_inv` transform**! | **SHARED FORMULA** |
| **4. $T_\lambda$ and $T_\lambda^{-1}$ Exhaustive Codeword Invariance** | `"T_lambda and T_lambda^{-1} verified exhaustively across all q^k codewords in both engines"`. | **FALSE ON BOTH ENGINES!** `engine_a.py` L646–657 (`verify_T_lambda_invariance`) tests ONLY the $k$ basis vectors (`for v in b`), NEVER enumerating all $q^k$ codewords! `engine_b.py` L576–592 (`verify_code_invariance`) enumerates all $q^k$ codewords ONLY when $q^k \le 20000$ (actually all 15 examples satisfy this, so `T_lambda` forward IS checked on codewords in B) **AND NEVER CHECKS $T_\lambda^{-1}$ AT ALL!** Yet `verify_phase1_suite.py` L320 conflates B's `T_lambda` forward check with BOTH `T_lambda` and `T_lambda^{-1}`, and `generate_phase1_reports.py` L323 prints that BOTH `T_lambda` and `T_lambda^{-1}` were verified exhaustively across all $q^k$ codewords in BOTH engines! | **FALSE CLAIM** |
| **5. Symplectic Subspace $W = E \oplus E$ & $\operatorname{rank}(W)$ & "3-Way $K$ Check"** | `"3-way K check: N - k_E + c, 2k_E - rank(W), and Theorem 4.3(b)"` in BOTH engines. | **FALSE ON BOTH ENGINES!** **NEITHER** `engine_a.py` **NOR** `engine_b.py` EVER constructs the $2N \times 2k_E$ matrix of $W = E \oplus E \subseteq \mathbb{F}_q^{2N}$ or computes $\operatorname{rank}(W)$! In `engine_a.py` L1359–1366, `K_1 = N - 2*k_E + c`, `K_2 = N - k_E - dim_rad_Omega`, and `K_3 = N + 2*c_omega - (2*dim_rad_Omega + 3*c_omega)` is an **algebraic tautology** identically equal to `K_1`, NOT an independent rank check! `engine_b.py` L912–916 performs only a **2-way** check (`K_1` vs `K_2`)! | **FALSE CLAIM** |
| **6. $\Omega$-Form, $d_Q$, & EAQECC Conventions** | Independent EAQECC verification. | Both engines share identical $\Omega = \varphi_1 + \varphi_2 + \varphi_3$, identical `wt_H` distance on $E^{\perp_\Omega}\setminus E$, identical `bdh_bound_ok` (ungated!) and `strictly_entanglement_assisted` (ungated!) formulas, and identical `dual_enum_limit` raising in `verify_phase1_suite.py` L104 & L171. | **SHARED CONVENTIONS** |
| **7. MITM Algorithm Structure (`EX-07` & `EX-12`)** | `"independent syndrome-MITM coset search"`. | `engine_a.py` L1217–1295 and `engine_b.py` L774–826 implement the **exact same algorithm**: coordinate-half split `range(0, N//2)` vs `range(N//2, N)`, Euclidean syndrome dot product against `nullspace(F, U, N)`, sweeping `w = 1..N` with `wL + wR = w`. Thus agreement on `EX-07` and `EX-12` was NOT an independent algorithmic proof! | **SHARED ALGORITHM** |
| **8. Example Construction & Selection Bias** | Dual-engine verification of 15 new examples. | ALL 15 examples `EX-01`–`EX-15` were generated, locked, and regime-labeled by `explore_and_build_examples.py` (which directly imports `engine_a.py`!), and `verify_phase1_suite.py` cross-checked `engine_a` vs `engine_b` on outputs already constructed with `engine_a`. (Note: `engine_b.py` DOES genuinely NOT import `engine_a.py` — so the two codebases have zero Python `import` dependency, and `engine_b.py` DOES independently implement RREF/nullspace/enumeration/rank loops — yet they share virtually every mathematical representation, coupling formula, convention, and MITM architecture!) | **PARTIAL (NO IMPORT, HIGH STRUCTURAL COUPLING)** |

### Additional Driver / Generator Bugs Found During Code Audit
- `verify_phase1_suite.py` L139: `assert inv_b["T_nu_invariant"] == res_a["dual_invariance"]["hull_T_nu_invariant"] or True` — **vacuous assertion** (always True!).
- `verify_phase1_suite.py` L417: Calls `FB.verify_axioms()` only once on default `kappa = 1`, never verifying `sigma_kappa` for $\kappa = 0, 2, 3$ on the fields used in `EX-01`–`EX-15`!
- `verify_phase1_suite.py` L276 & `L417` (`engine_b.py` L362): Carry forward the erroneous `"v^2 = lambda"` misconception directly into `phase1_examples_data.json` Item 4 for all 15 examples.
- `generate_phase1_reports.py` L183 / `REGISTER` §2 L49: Prints `K = N - k_E + c` instead of `K = N - 2k_E + c`.
- `explore_and_build_examples.py` L110–152: Divides linear factors out only once (producing false `"splits partially"` proofs on all 9 Regime-C examples) AND misclassifies any polynomial having a linear factor times an irreducible factor of degree $\ge 2$ as `"C"` instead of checking Definition 2.7 properly (actually in $\mathbb{F}_q[x]$, linear $\times$ irreducible $\implies$ squarefree $\implies$ **Regime B**, NOT Regime C! If `explore_and_build_examples.py` were ever called on e.g. $x^3 - 1$ over $\mathbb{F}_5$, which is $(x-1)(x^2+x+1)$ squarefree reducible, it would falsely label it `"C"` instead of Regime B!).
- `verify_phase1_suite.py` L573–592 (`AUDIT-05`): Verifies an explicit $\lambda$-QT code with $E^{\perp_\Omega} \subsetneq E$ and $K=0, d_Q=\text{None}$, which is mathematically valid as a Theorem 4.3(c) edge case, and is correctly flagged as `E_perp_Omega_subseteq_E: True`.

---

## 3. Independence Proof of the Third Verification Route (`independent_third_route_engine.py`)

Our Phase 1A engine (`examples/phase1a/independent_third_route_engine.py`) eliminates **every single shared dependency and assumption** listed above:

1. **Zero Code Imports:** Pure Python 3.11 stdlib only; zero imports from `engine_a.py`, `engine_b.py`, `verify_all.py`, or `explore_and_build_examples.py`.
2. **Distinct Field Construction & Representation-Invariance Testing:** Constructs $\mathbb{F}_q$ from scratch via explicit polynomial arithmetic over $\mathbb{F}_p[t]$ with brute-force inverse solving, exhaustive axiom verification for **all $\kappa \in \{0,\dots,m-1\}$**, AND transports every single example `EX-01`–`EX-15` across:
   - a **genuinely different irreducible polynomial representation** $\mathbb{F}_q^{\mathrm{alt}}$ ($t^3+t^2+1$ for $\mathbb{F}_8$, $t^4+t^3+1$ for $\mathbb{F}_{16}$, $t^2+3$ for $\mathbb{F}_{25}$, $t^3+2t+2$ for $\mathbb{F}_{27}$, and nontrivial Galois permutations for $\mathbb{F}_4, \mathbb{F}_9$), AND
   - a nontrivial **Galois automorphism** $x \mapsto x^{p^s}$ ($s=1$).
3. **Direct $\mathfrak{A}$-Ring Arithmetic (Zero Reliance on $\varphi_i$):** `pair_A_direct` computes $\sum a_i (a'_i)^\sigma + \sum d_i (d'_i)^\sigma$ using explicit dual-number multiplication $(d_0 + v d_1)(e_0 + v e_1) = d_0 e_0 + v(d_0 e_1 + d_1 e_0)$ ($v^2=0$) directly from Definition 2.1, AND separately implements true Remark 2.8(ii) $D_{\mathrm{idem}}$ multiplication $(a+ub)(c+ud) = (ac+bd) + u(ad+bc+bd)$.
4. **Direct Block-Rank Verification of Dual Dimension:** Solves $\langle c_a, y \rangle_\kappa = 0$ directly from `pair_A_direct` (never assuming Lemma 3.4!), enumerates ambient duals by brute force whenever $q^{3n} \le 60{,}000$, and verifies our **Corrected Lemma 3.4 Block-Rank Theorem** on every code.
5. **Genuinely Independent Symplectic Subspace $W = E \oplus E$ & $\operatorname{rank}(W)$:** Explicitly constructs the $2N \times 2k_E$ generator matrix of $W = E \oplus E \subseteq \mathbb{F}_q^{2N}$ and its $2k_E \times 2k_E$ alternating symplectic Gram matrix $\omega((x,z),(x',z')) = \Omega(x,z') - \Omega(x',z)$, computing $\operatorname{rank}_{\mathbb{F}_q}(W) = 2k_E$, $\operatorname{rank}(\omega|_W) = 2c$, and $K_{\text{WB}} = N - \dim W + \frac{1}{2}\operatorname{rank}(\omega|_W)$ as a genuinely 4th independent route to $K$.
6. **100% Exhaustive Enumeration Everywhere Possible:** Exhaustively checks $T_\lambda$, $T_\lambda^{-1}$, $T_\nu$ over ALL $q^k$ codewords; exhaustively enumerates $\operatorname{rad}_\Omega$ over ALL $q^{k_E}$ codewords; and **100% brute-force enumerates ALL $q^{N-k_E}$ vectors of $E^{\perp_\Omega}$ for ALL 9 EAQECC codes `EX-07`–`EX-15`** (including all 262,144 vectors of `EX-07` and all 531,441 vectors of `EX-12`, independently confirmed by closed-form $[6,4,3]_{27}$ MDS enumerator on `EX-12`!), cross-checked against an independent zero-pruning MITM solver.

---

## 4. Verdict on §8

Phase 1's claim of a "completely independent dual-engine verification with bit-vector arithmetic and 3-way $\operatorname{rank}(W)$ check" is **INCORRECT / OVERSTATED** (though `engine_b.py` genuinely has no import dependency on `engine_a.py` and confirmed identical outputs on shared mathematical definitions). Crucially, our genuinely independent **Third Verification Route** verified **100% of the core mathematical values** for `EX-01`–`EX-15` and closed every verification gap left open by Phase 1!

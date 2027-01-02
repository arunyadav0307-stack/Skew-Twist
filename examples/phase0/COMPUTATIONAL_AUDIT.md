# Phase 0 — Computational Audit (`COMPUTATIONAL_AUDIT.md`)

**Audit date:** 2026-12-24 (UTC)  
**Environment:** Python 3.11.2 (stdlib only; no numpy/scipy/sympy/galois/Sage/GAP/Magma/LaTeX).  
**Strict Phase 0 rule:** Every execution reported below was performed **read-only** (for `source_paper/code/verify_all.py` and `build/assemble.py`, copies in `/tmp` were executed so zero repository files were modified). No script is claimed verified unless actually executed or its committed evidence file was directly inspected, and those two levels are explicitly distinguished below.

---

## 1. Live Execution Ledger of All 17 Python Scripts in Repository

Every `.py` script in the repository was inspected and attempted for execution in Phase 0:

| # | Script Path | Purpose | Live Executed in Phase 0? | Runtime / Exit | Matches Committed Output File? | Summary of Observed Result |
|---|---|---|---|---|---|---|
| 1 | `verify_all.py` | Consolidated manuscript verification suite ($\kappa=0$, 30 checks) | **YES** | **6.07 s**, EXIT 0 | **YES** (100% exact match with `verify_all_output.txt` and `build/verify_all_phase4_run.txt`) | **30/30 PASS** (F4, F9 arithmetic; Ex 4.5 `[[6,5,2;1]]_9`; Ex 4.7 `[[6,4,1]]_9` & Prop 4.6; Prop 4.2 strictness; Rem 2.8 & Prop 3.2; Thm 3.9 & Prop 3.11 F1–F8; Prop 3.12(d) G1–G2). |
| 2 | `phase52/verify52.py` | Phase 5.2 fresh independent check of Thm 3.5 ($\widetilde{\Gamma}$) & $\mathbb{F}_{27}$ counterexample | **YES** | **1.01 s**, EXIT 0 | n/a (no committed output file; matches `PHASE_5_2_INDEPENDENT_PROOF_CONFIRMATION.md` §3) | **ALL PASS**: $\mathbb{F}_{27}$ axioms, brute-force inverses, $\sigma(x)=x^3$ ($\sigma^2\ne\mathrm{id}$), counterexample $\operatorname{rank}\Gamma=2\ne 1=\operatorname{rank}\widetilde{\Gamma}$, $\dim h=1$, $\dim L=0$, $\lambda$-QT for NONE of 26 $\lambda$'s, **58/58** random $\lambda$-QT $\mathbb{F}_{27}$ codes at $\kappa=1$ PASS. |
| 3 | `phase51/ex2.py` | Phase 5.1 $\mathbb{F}_{27}$ $\lambda$-QT slot-asymmetry counterexample ($h\ne L$) | **YES** | **1.07 s**, EXIT 0 | n/a (no committed output file; matches `PHASE_5_SUPERVISOR_REVIEW.md` §3.1 & `PHASE_5_1_SCOPE_CLOSURE.md` §4(ii)) | **ALL OK**: $\dim C=3, |C|=19{,}683$, $T_\lambda$-invariant ($\lambda=w^2$), $\operatorname{rank}\Gamma=\operatorname{rank}\widetilde{\Gamma}=2$, $\dim h=\dim L=1$, $h\ne L$ as sets. |
| 4 | `phase51/f27.py` | $\mathbb{F}_{27}$ arithmetic & rank helper module | **INSPECTED (helper library, no top-level test suite)** | — | — | Clean GF($3^3$) arithmetic; note unused helper bug `pow_field(a, 25)` vs `26` for inverse (documented in `PHASE_5_1_SCOPE_CLOSURE.md` §1; not called by `ex2.py`/`verify52.py`). |
| 5 | `phase51/n2.py` | $n=2$ $\mathfrak{A}$-module toolkit helper module | **INSPECTED (helper library, no top-level test suite)** | — | — | Clean $n=2$ helpers; imported by `phase51/ex2.py`. |
| 6 | `phase1b_hostile_checks.py` | Phase 1B hostile checks H1–H10 (incl. $\mathbb{F}_8$ $\lambda^{\sigma^{-1}}$ wrap, exhaustive $\mathbb{F}_9$, char-3 non-semisimple) | **YES** | **58.57 s**, EXIT 0 | **YES** (100% exact match with `PHASE_1B_HOSTILE_CHECKS_OUTPUT.txt`) | **23/23 hostile test groups PASS, 0 FAIL**. |
| 7 | `ct2_prerequisite_check.py` | Early Phase 2A prerequisite check (SUPERSEDED) | **YES** | **24.86 s**, EXIT 0 | **YES** (100% exact match with `CT2_PREREQUISITE_CHECK_OUTPUT.txt`) | **8/10 PASS, 2 FAIL** (D3/D4/D5/D6 explicitly expose the old CT1 defects: T0c bi-invariance, T2b dichotomy, T2c non-separable $\implies h=0$, and old misread pairing semantics documented in `CT2_COUNTEREXAMPLES_AND_LIMITATIONS.md` §3). Retained as superseded historical record. |
| 8 | `ct2_hull_identity_adjudicator.py` | Adjudication of misread merged pairing vs 3-form pairing on $\mathbb{F}_9, n=2, \lambda=4$ | **YES** | **9.96 s**, EXIT 0 | **NO — MISMATCH!** | **REPRODUCIBILITY BUG DISCOVERED:** Live output says `13287 codes; discrepancies (merged != three-forms): 82; brute-verified small cases: 0`, whereas committed `CT2_HULL_IDENTITY_ADJUDICATOR.txt` says `discrepancies: 50; brute-verified small cases: 3`. Root cause: script dynamically `exec()`s `CT2_INDEPENDENT_VERIFICATION.py`, whose `Amb.pair()` was later changed from returning a 2-tuple `(p1+p2, p3)` to a 3-tuple `(p1, p2, p3)`, silently breaking `hull_by(..., 'merged')` (drops `p3`). |
| 9 | `CT2_INDEPENDENT_VERIFICATION.py` | Independent Phase 2A verification of CT2 criteria & counterexamples | **YES** | **67.29 s**, EXIT 0 | **YES** (100% exact match with `CT2_INDEPENDENT_VERIFICATION_OUTPUT.txt`) | **20/20 PASS, 0 FAIL**. |
| 10 | `CT3_INDEPENDENT_VERIFICATION.py` | Phase 2B EAQECC feasibility & Candidate A/B W1–W6 checks | **YES** | **95.20 s**, EXIT 0 | **YES** (100% exact match with `CT3_INDEPENDENT_VERIFICATION_OUTPUT.txt`) | **8/8 test groups PASS, 0 FAIL** (incl. W1 pure-$v$ $d_Q=1$, W2 adversarial naive Gray hull mismatch, W6 pure-$v$ trap on 3 codes). |
| 11 | `CT3_PHASE2C_REAUDIT.py` | Phase 2C independent re-audit of Candidates A & B (R1–R6) | **YES** | **49.65 s**, EXIT 0 | **YES** (100% exact match with `CT3_PHASE2C_REAUDIT_OUTPUT.txt`) | **5/5 re-audit groups PASS, 0 FAIL** (R1 `[[6,5,2;1]]_9`, R2 `[[6,4,1]]_9`, R3 non-$\lambda$-QT linear code `[[6,3,2;1]]_9`, R4 strictness trap `[[3,1,1]]_9` & S1 $\mathbb{F}_4$ fix, R5 880 random codes, R6 distance comparison). |
| 12 | `PHASE_2D_TARGETED_CHECK.py` | Phase 2D independent check of S6 correction ($\mathbb{F}_9$ char-3 arithmetic for Candidate A & S1 $\mathbb{F}_4$) | **YES** | **3.28 s**, EXIT 0 | **YES** (100% exact match with `PHASE_2D_TARGETED_CHECK_OUTPUT.txt`) | **PASS**: confirms $\varphi_1=2, \varphi_2=2, \varphi_3=1, \Omega=2=-1$, $K=5, d_Q=2$, `[[6,5,2;1]]_9` unaffected; confirms S1 $\mathbb{F}_4$ $\Omega(1\mid v, 1\mid v)=1\ne 0$. |
| 13 | `PHASE_2E_ADJUDICATION.py` | Phase 2E adjudication of R-T0c, R-T1, Lemma ($\dagger$), Prop 3.12(d), Regime-A claims | **PARTIAL EXECUTION / TIMEOUT** | **TIMEOUT (>240 s)** on full run (parts A–F print in ~12 s via unbuffered run) | Partial stdout inspected vs `PHASE_2E_ADJUDICATION_OUTPUT.txt` | **TWO DEFECTS FOUND:** (1) Hangs >240 s inside section F's final $\mathbb{F}_9, n=2, \lambda=2$ test (so full execution does not terminate cleanly in reasonable time); (2) Bug in helper `is_A0xV` returns `False` for $C=V=0\times V$, printing spurious `IFF FAIL` lines on $C=[(0,0,1)]$ and $V$ even though Theorem 3.9(b) holds. Committed `*_OUTPUT.txt` (4 files) inspected. |
| 14 | `ct1_verification.py` | Phase 1A exhaustive CT1 verification (85,184 codes over $\mathbb{F}_4$, 8,324 over $\mathbb{F}_{64}$, etc.) | **ATTEMPTED / TIMEOUT** | **TIMEOUT (>180 s)** | Committed `CT1_VERIFICATION_OUTPUT.txt` & `_REPRO.txt` inspected (identical) | **Not re-verified live in full within 180 s timeout** (brute-force enumerations over $44^3$ and $\mathbb{F}_{64}$ take >3 min in pure Python). Committed output records **23/23 PASS** with fixed seed `20261222`. |
| 15 | `pilot_verification.py` | Pre-Phase-1A pilot ($\mathbb{F}_4$ QT Hermitian & $\mathbb{Z}_2$ double-cyclic) | **YES** | **0.02 s**, EXIT 0 | **YES** (exact match with `pilot_results.txt`) | **PASS** (note: Part B "non-separable" label was proven wrong and corrected in `pilot_audit.py` — recorded in `COMPUTATIONAL_RESEARCH_PLAN.md`). |
| 16 | `pilot_audit.py` | Independent audit of `pilot_verification.py` | **YES** | **0.04 s**, EXIT 0 | **YES** (exact match with `pilot_audit_results.txt`) | **ALL CHECKS PASS** (confirms Part A; refutes and corrects Part B). |
| 17a | `source_paper/code/verify_all.py` | Verification & CSV generator for earlier `YSGP` paper | **YES (in isolated `/tmp` copy)** | **1.83 s**, EXIT 0 | Writes 9 CSV/JSON files to temp `tables/` (repo `source_paper/tables/*` untouched) | **ALL PASS**: Sangwisut et al. [9] Ex 16 ($\mathbb{F}_2, n=21$: 64 codes, hull dim 6=16) & Ex 17 ($\mathbb{F}_3, n=16$: 128 codes, hull dim 4=32) + all YSGP tables regenerated cleanly. |
| 17b | `source_paper/code/generate_fig3.py` | Figure 3 generator for `YSGP` paper | **INSPECTED ONLY** (matplotlib absent in sandbox) | — | — | Not executed (matplotlib not installed). |
| 18 | `build/assemble.py` | Regenerates `main_research_paper.tex` from fragments + edits E1–E25 | **YES (in isolated `/tmp` copy with root patched to `/tmp`)** | **<0.5 s**, EXIT 0 | **YES — byte-identical to `main_research_paper.tex`** (`1,511 lines`, `47 unique labels`, `0 undefined refs`, `26/26 cites`) | Confirmed exact reproducibility, **but line 3 hardcodes `root = '/home/user/Skew-Twist'`**, so running it in another directory or sandbox without editing line 3 fails or writes to `/home/user/Skew-Twist`. |

**Summary of execution coverage:** Out of **17 runnable verification/assembly scripts** (excluding 2 helper libraries `phase51/{f27,n2}.py` and `generate_fig3.py` needing matplotlib), **14 ran completely to EXIT 0 live in Phase 0**, **1 (`PHASE_2E_ADJUDICATION.py`)** ran partially then hung >240 s, and **1 (`ct1_verification.py`)** exceeded the 180 s timeout (committed output inspected).

---

## 2. Systematic Audit Against All 7 Computational Audit Criteria

### 2.1 Reproducibility
- **Strengths:** Most verification scripts are self-contained pure Python 3 (stdlib only), deterministic (no RNG, or explicit fixed seeds `20261222` in `ct1_verification.py` and `phase1b_hostile_checks.py`), fast (0.02 s – 95 s), and reproduce their committed `*_OUTPUT.txt` files byte-for-byte (12 of 13 completed runs matched exactly!).
- **Defects identified:**
  1. `ct2_hull_identity_adjudicator.py` **does NOT reproduce** `CT2_HULL_IDENTITY_ADJUDICATOR.txt` (82 / 0 vs 50 / 3) due to broken dynamic `exec()` coupling to `CT2_INDEPENDENT_VERIFICATION.py`.
  2. `PHASE_2E_ADJUDICATION.py` hangs >240 s in section F and has a false-negative bug in `is_A0xV`.
  3. `ct1_verification.py` and `PHASE_2E_ADJUDICATION.py` lack progress/timeout-aware modular execution (monolithic scripts with slow $O(q^{3n})$ enumerations).
  4. `build/assemble.py` hardcodes `/home/user/Skew-Twist` (line 3).
  5. `main_research_paper.tex` (L1361) pins commit `9f79ae347625d74ebf5f1fdd62eb6a7082bab750`, which will become stale once new verification scripts/examples are added in Phase 1+.
  6. **No single unified script covers $\kappa \ne 0$ + EAQECCs + multiple fields:** `verify_all.py` only supports $\mathbb{F}_4$ and $\mathbb{F}_9$ and hardcodes $\kappa = 0$; `phase52/verify52.py` supports $\mathbb{F}_{27}, \kappa=1$ but does NOT implement $\Omega$ or EAQECC parameters or exact distance.

### 2.2 Independent Checks (Internal Cross-Verification)
- **Strong points for existing $\mathbb{F}_9, \kappa=0$ examples:**
  - `verify_all.py`, `CT3_INDEPENDENT_VERIFICATION.py`, `CT3_PHASE2C_REAUDIT.py`, and `PHASE_2D_TARGETED_CHECK.py` implement $\mathbb{F}_9 = \mathbb{F}_3[t]/\langle t^2+1\rangle$ **independently** using different code bases (polynomial multiplication tables vs discrete-log/lookup tables vs direct coordinate loops) and all agree on `[[6,5,2;1]]_9`, `[[6,4,1]]_9`, and Proposition 4.2.
  - `phase52/verify52.py` builds $\mathbb{F}_{27}$ from scratch with brute-force inverses and computes matrix rank via **two independent algorithms** (Leibniz minor determinants AND incremental column-span enumeration) and computes the hull by **direct $\mathfrak{A}$-valued pairing enumeration** (never through $\varphi_1,\varphi_2,\varphi_3$).
- **Weaknesses / lack of independence:**
  - Many earlier scripts (`ct2_hull_identity_adjudicator.py`, `PHASE_2D_TARGETED_CHECK.py`) use `exec(open(...).read())` to copy definitions from earlier scripts rather than standalone implementations.
  - **No independent verification exists for ANY $\mathbb{F}_8, \mathbb{F}_{16}, \mathbb{F}_{25}, \mathbb{F}_{27}, \mathbb{F}_{49}$ EAQECC example** (because none have been constructed yet in `main_research_paper.tex`).
  - **No independent verification exists for exact classical distances $d_{\mathfrak{A}}(C)$** anywhere in `verify_all.py`! (`verify_all.py` ONLY checks $d_{\mathrm{Gray}}$ for Candidate B in C2, and NEVER computes $d_{\mathfrak{A}}(C)$ for either Candidate A or Candidate B!)

### 2.3 Unverified Assumptions and Code Limitations
Direct code inspection of `verify_all.py`, `phase52/verify52.py`, `CT3_INDEPENDENT_VERIFICATION.py`, `CT3_PHASE2C_REAUDIT.py`, and `phase1b_hostile_checks.py` revealed the following concrete code-level limitations and bugs:

1. **`verify_all.py` — critical limitations:**
   - **Hardcoded $\kappa = 0$:** `Model.__init__` accepts `kappa`, **but ignores it** (`self.kappa = 0`), sets `sig = id`, `siginv = id`, and computes `nu = F.inv(lam)` (valid ONLY when $\sigma = \mathrm{id}$)!
   - **Missing $\sigma$ and missing $\widetilde{\Gamma}$:** Never implements Frobenius $\sigma_\kappa$, never builds $\Gamma_1^{\mathsf T}, \Gamma_2^{\mathsf T}, \Gamma_3^{\mathsf T}$ for $k\times 3k$ $\widetilde{\Gamma}$, and never tests $\sigma^2 \ne \mathrm{id}$.
   - **Non-independent rank & hull in sections F–G:** Section F and G compute the hull using `M.pair3` (the three-form expansion itself) rather than direct $\mathfrak{A}$-valued pairing enumeration (`Model.pairA` is defined on L151–152 and used only in `phase1b_hostile_checks.py` H8, not in `verify_all.py`!).
   - **`Code.__init__` does NOT automatically verify $T_\lambda$-invariance** unless explicitly checked! Notice in Section C (Candidate B, L323), `Code(M, [gB])` computes the $\mathbb{F}$-span of `gB` — it only has `CB.k == 1` and is $T_\lambda$-invariant by good fortune of `e1` being an idempotent in $S$! In Section D (`n=1`), every subspace is $T_\lambda$-invariant automatically. In `CT3_PHASE2C_REAUDIT.py` R3, forgetting `close_x` produced a non-$\lambda$-QT code!
   - **No $S$-closure (`close_x`) inside `Code`:** All future verification scripts MUST explicitly check $T_\lambda(G) \subseteq C$ (or construct $C$ via explicit $S$-closure) and assert it programmatically!
2. **`verify_all.py` `dQ_exact` hard dimension cap (`L221–243`):**
   - Enumerates all $q^{\dim D}$ elements of the $\Omega$-dual $D = E^{\perp_\Omega}$ and **only runs when $\dim D \le 5$** (`if dim_d > 5: return None, dim_d`)!
   - For $\mathbb{F}_9$, $\dim D = 5$ gives $9^5 = 59{,}049$ vectors (~3 s in pure Python). For $\dim D = 6$ over $\mathbb{F}_9$, $9^6 = 531{,}441$; for $\mathbb{F}_{27}, \dim D = 5$, $27^5 = 14{,}348{,}907$ — brute-force enumeration becomes **infeasible**!
   - **Required improvement for Phase 1+:** Implement an **exact** minimum-weight codeword / coset distance algorithm (information-set / Brouwer–Zimmermann / Hermanns–Hull / syndrome-weight-first meet-in-the-middle / Lee–Brickell exact coset weight search) that computes **provably exact** $d_{\mathrm{Gray}}(E)$ and $d_Q = \min\{\operatorname{wt}(y) : y \in E^{\perp_\Omega}\setminus E\}$ for larger $q$ and $n$ (e.g. $\mathbb{F}_{27}, \mathbb{F}_{25}, \mathbb{F}_{16}, n \in \{2,3,4,5\}$) well beyond $\dim D \le 5$, while ALSO keeping brute-force cross-checks on smaller cases!
3. **`CT2_INDEPENDENT_VERIFICATION.py` & `phase1b_hostile_checks.py` — left-slot hull convention:**
   - `hull_by` in `CT2_INDEPENDENT_VERIFICATION.py` and `hull_direct_brute` in `phase1b_hostile_checks.py` test $\langle x, y\rangle_\kappa = 0\ \forall y \in C$ (hull element $x$ in the **left** slot). This coincides with the manuscript's right-slot hull ONLY when $\sigma^2 = \mathrm{id}$ (true for all $\kappa \in \{0,1\}$ in $\mathbb{F}_4, \mathbb{F}_9$ and $\kappa \in \{0,1,2\}$ in $\mathbb{F}_8$, where $\kappa=2$ has $\sigma^2 = \sigma_4 = \mathrm{id}$!). For $\sigma^2 \ne \mathrm{id}$ (e.g., $\mathbb{F}_8, \kappa=1$ where $\sigma^2(x)=x^4 \ne x$! Wait — check that!), let's verify in `phase1b_hostile_checks.py` whether $\mathbb{F}_8, \kappa=1$ had $\sigma^2 \ne \mathrm{id}$! Let's check with a 1-second bash check!
4. **`CT3_PHASE2C_REAUDIT.py` R3 bug:** Constructs a non-$\lambda$-QT code without $T_\lambda$-invariance check and reports `[[6,3,2;1]]_9`.
5. **`PHASE_2E_ADJUDICATION.py`:** Runtime hang >240 s in section F + `is_A0xV` false-negative bug for $A_0 = 0, C = V$.
6. **`phase51/f27.py`:** Unused helper computes inverse via `pow_field(a, 25)` instead of `26` (harmless for `ex2.py`/`verify52.py` since neither calls it, but broken if imported directly).

### 2.4 Exact Distance Calculations
- **Classical distances:**
  - `verify_all.py` computes $d_{\mathrm{Gray}}(\Phi C)$ ONLY for Candidate B (`dGrayB = 2`, L332). It does **NOT** compute $d_{\mathrm{Gray}}$ for Candidate A, does **NOT** compute $d_{\mathfrak{A}}(C)$ for ANY code, and does **NOT** compute any distance for Proposition 4.2 or Proposition 3.11 codes.
  - `CT3_PHASE2C_REAUDIT.py` (R6) records $d_{\mathfrak{A}}(C)=2$ and $d_{\mathrm{Gray}}(E)=6$ for Candidate A, and $d_{\mathrm{Gray}}(E)=2$ for Candidate B, computed by enumeration.
  - `pilot_verification.py` and `pilot_audit.py` compute exact classical min distance $d=4$ for the $\mathbb{F}_4$ Hermitian pilot by full enumeration of $4^5 = 1{,}024$ codewords.
  - `source_paper/code/verify_all.py` computes enumerator-derived distances/enumerators for `YSGP`.
- **Quantum distance $d_Q$:**
  - Computed **exactly** by full enumeration of $E^{\perp_\Omega} \setminus E$ (with explicit span-membership test `in_span`) in `verify_all.py` (B6, C1, C3), `CT3_INDEPENDENT_VERIFICATION.py` (W1, W6), and `CT3_PHASE2C_REAUDIT.py` (R1–R4).
  - Notice: in `verify_all.py` B6 (Candidate A), `dQ_exact` enumerates all $9^5 = 59{,}049$ vectors of $E^{\perp_\Omega}$ and checks `not in_span(f9f, C.rows, tv, 6)`, which is **exact** (no sampling, no heuristic).

### 2.5 Independent Hull-Dimension Checks
- **Direct pairing enumeration vs Gram rank:**
  - `phase52/verify52.py` (executed live): checks hull dimension directly via $\mathfrak{A}$-valued pairing $\langle c, x\rangle_\kappa = 0$ over all $729\times 729$ pairs on the $\mathbb{F}_{27}$ counterexample AND over all $729$ codewords on 58 random $\lambda$-QT codes $\implies$ 100% agreement with $k - \operatorname{rank}\widetilde{\Gamma}$ (58/58 + counterexample).
  - `phase1b_hostile_checks.py` H8 (executed live): full brute-force direct $\mathfrak{A}$-pairing hull over all 184 subspaces of $\mathbb{F}_9^3$ ($n=1, \lambda\in\{1,4\}$) $\implies$ 0 failures vs Gram formula.
  - `CT3_INDEPENDENT_VERIFICATION.py` (executed live): compares classical $h_A$ vs $\Omega$-radical $h_\Omega$ on 240+ random codes across 5 regimes (W3–W5) $\implies$ 0 failures.
- **Gap:** `verify_all.py` itself NEVER runs a direct $\mathfrak{A}$-valued pairing brute-force check against the Gram formula on Example 4.5, Example 4.7, or Proposition 4.2! (Adding independent direct-pairing hull checks to every future verification suite will close this gap completely.)

### 2.6 Explicit QT Invariance Testing
- **Where tested explicitly:**
  - `verify_all.py`: tests $T_\lambda$-invariance explicitly ONLY on Candidate A (B2), Regime-A sample (F2a), and $C_2$ (F8). It does **NOT** explicitly assert $T_\lambda$-invariance on Candidate B (C1 — we verified it manually in Phase 0, and it IS true, but the script never tested it!), nor on Proposition 4.2 ($n=1$, automatic).
  - `phase1b_hostile_checks.py` H5, H6, H7, H9, `phase52/verify52.py`, `CT3_INDEPENDENT_VERIFICATION.py` W3, `CT3_PHASE2C_REAUDIT.py` R1: test $T_\lambda$-invariance explicitly.
  - **Failure observed in existing repo:** `CT3_PHASE2C_REAUDIT.py` R3 and `phase52/verify52.py` (counterexample part) constructed codes that are **NOT $T_\lambda$-invariant**! This proves why EVERY script in Phase 1+ MUST explicitly assert $T_\lambda(C) = C$ (and verify $T_\lambda$ on every basis vector) as a mandatory precondition of every example check!

### 2.7 Correct Gram-Rank Formula Implementation
- **Theorem 3.5's exact formula** (`main_research_paper.tex`, L666–674):
  - $\Gamma_i = (\varphi_i(b_a, b_b))_{a,b}$ ($i=1,2,3$), $\widetilde{\Gamma} = (\Gamma_1^{\mathsf T}\mid\Gamma_2^{\mathsf T}\mid\Gamma_3^{\mathsf T}) \in \mathbb{F}^{k\times 3k}$, $\dim_\mathbb{F} h_\kappa(C) = k - \operatorname{rank}_\mathbb{F}(\widetilde{\Gamma})$, generators $\{Bt^{\mathsf T} : t^\sigma \cdot \widetilde{\Gamma} = 0\}$.
  - **Only `phase52/verify52.py` and `phase51/ex2.py`** actually implement the full $\kappa$-general formula (with nontrivial Frobenius $\sigma$, $\widetilde{\Gamma}$, and right-slot generator test $t^\sigma \cdot \widetilde{\Gamma} = 0$).
  - **All earlier scripts** (`verify_all.py`, `ct1_verification.py`, `phase1b_hostile_checks.py`, `CT2_INDEPENDENT_VERIFICATION.py`, `CT3_*`) either hardcode $\kappa = 0$ or compute rank of the vertical stack $\widetilde{\Gamma}^{\mathsf T} = (\Gamma_1; \Gamma_2; \Gamma_3)$ (same rank as $\widetilde{\Gamma}$, but they NEVER test the horizontal $\Gamma = (\Gamma_1\mid\Gamma_2\mid\Gamma_3)$ vs $\widetilde{\Gamma} = (\Gamma_1^{\mathsf T}\mid\Gamma_2^{\mathsf T}\mid\Gamma_3^{\mathsf T})$ distinction at $\sigma^2 \ne \mathrm{id}$, and `CT2_INDEPENDENT_VERIFICATION.py`/`phase1b_hostile_checks.py` test the **left-slot** hull rather than the manuscript's **right-slot** hull!).
  - **Omega-Gram formula (`Theorem 4.3`):** Correctly implemented for $\kappa = 0$ in `verify_all.py`, `CT3_INDEPENDENT_VERIFICATION.py`, `CT3_PHASE2C_REAUDIT.py`, and `PHASE_2D_TARGETED_CHECK.py` ($c = \operatorname{rank}_\mathbb{F}(\Omega(b_a, b_b))$, $K = N - 2k_E + c$).

### 2.8 Separate Quantum Parameter / Distance Computation
- **Verified in existing $\mathbb{F}_9$ scripts:** `verify_all.py`, `CT3_INDEPENDENT_VERIFICATION.py`, `CT3_PHASE2C_REAUDIT.py`, and `PHASE_2D_TARGETED_CHECK.py` all compute quantum parameters **separately** from classical code quantities:
  - Classical code $C \to$ profile image $E = \Phi(C) \subseteq \mathbb{F}_q^N$ ($N = 3n$) $\to$ independent $\Omega$-form and $\Omega$-Gram matrix $\Gamma_\Omega$ $\to$ entanglement $c = \operatorname{rank}_\mathbb{F}\Gamma_\Omega$ (NEVER $k_E - \dim h_A$) $\to$ $K = N - 2k_E + c$ (cross-checked via $N - k_E - \dim h_\Omega$ and $N + 2c - s_{\mathrm{ext}}$) $\to$ separate enumeration of $E^{\perp_\Omega} \setminus E$ to obtain exact $d_Q$.
  - Bounds checked separately: encoder bound $K + c \le N$, BDH bound $K + 2(d_Q - 1) \le N + c$ (in regime $d_Q \le (N+2)/2$), unassisted quantum Singleton bound $K + 2(d_Q - 1) \le N$ (to certify strict entanglement assistance when violated by unassisted bound).
- **Gap:** Zero existing scripts compute EAQECC parameters for **any $q \notin \{4, 9\}$** (e.g. $\mathbb{F}_8, \mathbb{F}_{16}, \mathbb{F}_{25}, \mathbb{F}_{27}$) or for $N \ge 9$.

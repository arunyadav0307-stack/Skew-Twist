# COMPUTATIONAL_RESEARCH_PLAN

**Phase 0.6.** Rule: no large-scale enumeration before the mathematical framework is fixed; no numerical results reported unless actually computed. The pilot below was **actually computed** in this audit (script: `pilot_verification.py`, output: `pilot_results.txt`, pure Python 3.11 — no external dependencies). Nothing else in this file is a result; everything else is a plan.

## 0. Completed pilot (computational evidence — not proof)

Environment: Python 3.11.2, pure-Python GF(4) arithmetic tables; `galois 0.5.1`/`numpy` installed but not used in the final script (the galois JIT path proved too slow in-sandbox and was abandoned — see audit log).

### Part A — λ-QT code over GF(4), Hermitian hull (field-linear sanity + nontrivial hull)
- Setup: 𝔽₄ = 𝔽₂(ω), ω² = ω + 1; λ = ω² (λ³ = 1 verified); index ℓ = 2 components, block length m = 5, length n = 10; QT shift: coordinate-block shift with λ-twist in the first component; 1-generator code with g = ([3,3,0,2,3] | [3,2,3,2,1]) (coefficients in 0,1,2,3 = 0,1,ω,ω²), found by random search over seeds 0 (trial 0) after brute-force screening of candidates with nontrivial hull.
- **Computed results (exact):** rank k = 5 (RREF over GF(4)); QT invariance of the generated code verified (row-0 shift lies in the code); rank(G G†) = 4 ⇒ **Hermitian hull dimension h = 1**; **minimum distance d = 4** by complete enumeration of all 4⁵ = 1024 codewords.
- EAQECC translation (field-linear code, so the Guenda–Jitman–Gulliver / Galindo et al. formula applies directly): classical [10, 5, 4]₄ with h = 1 ⇒ [[10, 5−1, ≥4; 10−5−1]] = **[[10, 4, ≥4; 4]]₂**, K − c = 0. (This is an illustration of the pipeline, not a claimed competitive code.)

### Part B — ℤ₂ double-cyclic (separable vs non-separable), Euclidean hull
- Setup: n = 12 in two blocks; shift-rotate each block (double-cyclic, index 2). Separable code from data (b = 1+x, a = 1+x); non-separable code from coupled generator with parameter l = 1.
- **Computed results:** separable: k = 6, hull dim 0 — matches the Gao–Wu–Fu-type lcm prediction (lcm(b,b̄) = lcm(a,ā) = 1+x for b = a = 1+x ⇒ trivial hull), match = True. Non-separable: k = 7, hull dim 0. Double-cyclic invariance verified for both. Brute force over all 2⁷ = 128 codewords: |Hull| = 1 ⇒ h = 0, matching the rank-based formula. **Computed, exact.**

Interpretation limits (strict rules 2/6): the pilot demonstrates (i) the algebra pipeline is implementable, (ii) nontrivial hulls (h = 1) arise naturally for QT codes, (iii) rank formulas agree with brute force on small cases, (iv) coupling changes dimensions (k = 7 vs 6). It proves nothing about general formulas and yields no claimed new parameters.

## 1. Goals of the (future) computational workstream

1. Verify proposed dual/hull generator formulas on small non-separable mixed-alphabet QT codes.
2. Verify proposed dimension formulas against brute-force hull computation.
3. Verify QT invariance and multiplier bookkeeping (λ, μ(λ,κ)).
4. Compute exact minimum distances of the classical codes (enumeration or BFS) to anchor EAQECC d-values.
5. Compare EAQECC parameters with best-known tables (Grassl's code tables; codetables.de for quantum codes) — only for actually computed codes.

Explicitly NOT in scope yet: large enumerations, asymptotic experiments, MDS searches, or claiming parameters from unverified formulas.

## 2. Selected mathematical setting (recommended pilot alphabet)

- **Primary:** ℤ₂ℤ₄-additive λ-QT codes of index ℓ = 2, coprime block lengths (m₁, m₂) ∈ {(3,2), (3,4), (5,2)}: additive group (ℤ₂ × ℤ₄)^n semantics as in the ℤ₂ℤ₄ QC literature; Gray map Φ: ℤ₂ℤ₄-additive → 𝔽₂-linear for distance and quantum steps.
- **Secondary:** 𝔽_qℜ non-separable constacyclic/QT (Zheng–Kong–Zhang ring) to connect with their Theorem 7 reductions (ℓ = 1 sanity).
- **Field control:** λ-QT over 𝔽₄ / 𝔽₈ (as in Part A) to check reductions to Taki Eldin–Solé.

## 3. Code construction and verification procedure (algorithm)

For each candidate code C:
1. **Represent** C by generator data (polynomial/GGT data over the alphabet; additive ℤ₂ℤ₄ codes by generator matrices over ℤ₂, ℤ₄ with the component-shift action).
2. **QT invariance check:** apply the λ-twisted block shift σ to each generator; verify σ(g) ∈ C (linear algebra over the base ring/group). Computed example: Part A/B invariance = True.
3. **κ-Galois dual:** compute C^{⊥κ} = {y : Σ xᵢ yᵢ^{p^κ} = 0} (component-wise Frobenius + pairing); for additive codes use the Bajalan-type GGT pairing; verify involution ((C^{⊥κ})^{⊥κ} = C) by dimension and generator comparison.
4. **Hull:** H = C ∩ C^{⊥κ}; compute dim(H) both by (a) rank formula of the candidate theorem and (b) brute force for small parameters (enumerate codewords, filter by pairing = 0, rank of survivors). Require agreement on all pilot sizes.
5. **Distances:** exact minimum distance by codeword enumeration when |C| ≤ 2^20; otherwise BFS/covering-radius tools (Magma `MinimumDistance` / Sage) — report only computed values.
6. **EAQECC parameters:** from hull dimension h of the *field-linear* code (Gray image or Construction-X output), apply [[n, K, ≥d; c]] formulas (Guenda–Jitman–Gulliver Cor 3.2 / Galindo et al.); record which code the formula was applied to.
7. **Cross-checks:** reductions (i) A = field ⇒ Taki Eldin–Solé Thm 25/28; (ii) ℓ = 1, κ = 0 ⇒ Zheng–Kong–Zhang Thm 7/Cor 2; (iii) ℓ = 2, κ = 0, separable ⇒ Gao–Wu–Fu Thm 3.1; (iv) hull = 0 ⇒ Bajalan et al. LCD criteria.

## 4. Software and complexity

| Task | Tool | Complexity (per code) |
|---|---|---|
| GF(q) linear algebra, ranks, RREF | pure Python (pilot) or numpy/galois; Sage | O(n·k²) per field op count |
| Ring/PIR Smith normal form, GGT | SageMath (`Matrix`, `smith_form`), Magma | poly in matrix size |
| Codeword enumeration, min distance | Python (as pilot) | O(q^k · n) — keep k ≤ 15 (q = 2) / k ≤ 10 (q = 4) |
| Hull brute force | Python | O(q^k · n) with pairing filter |
| Database comparison | Grassl's tables / codetables.de (manual, cited) | — |

No large enumeration before the formulas are fixed (protocol rule). Sage/Magma recommended for Phase 1; the audit sandbox demonstrated that pure Python suffices for pilots.

## 5. Small pilot set for Phase 1 (exact list, to be computed then)

1. ℤ₂ℤ₄-additive λ-QT, ℓ = 2, (m₁,m₂) = (3,2): all codes with k ≤ 8 (classification by generator data up to equivalence) — compute h_κ for κ ∈ {0,1} and compare with the proposed formula.
2. 𝔽_qℜ non-separable λ-QT, ℓ = 2, s = 3, t = 2 — reduction to Zheng–Kong–Zhang at ℓ = 1.
3. Field control: λ-QT over 𝔽₄ with m = 5, ℓ = 2 (extend Part A across all 1-generator codes) — h-distribution vs Taki Eldin–Solé Thm 25.
4. One non-coprime-length case ((m₁,m₂) = (4,6)) to probe failure mode F5/Shukla-2026-type obstructions.

Each row of the pilot table in the future manuscript must carry: code data, computed k, computed h (two methods), computed d (method), predicted vs computed, and the commit hash of the verifying script.

## 6. Reproducibility record of the Phase-0 pilot

- Script: `pilot_verification.py` (deterministic except the recorded random search, seed 0).
- Output: `pilot_results.txt` (matches the values quoted in §0).
- Deviations from plan: the initial `galois`-library version was abandoned (JIT timeout in sandbox); a bare-int arithmetic bug (GF(4) ops with Python ints) was fixed by table-based arithmetic. No results were reported before successful execution.

---

# PHASE 0B UPDATE (2026-12-22) — independent pilot audit (Task 4)

Independent verification script: `pilot_audit.py` (own GF(4) arithmetic via polynomials mod t²+t+1; brute-force hulls via pairings; no reuse of the pilot's tables/rank formulas). Output: `pilot_audit_results.txt`.

**Part A (GF(4) QT pilot) — VERIFIED on every point:** GF(4) arithmetic tables match (A0); k = 5 (A2); |C| = 4⁵ (A3); **h = 1 confirmed by exhaustive brute-force hull intersection** (\|Hull\| = 4) matching the pilot's rank-formula value (A4); **d = 4 exact** with explicit weight-4 witness and no smaller weight found (A5); QT invariance for **all 1024 codewords** (A6); EAQECC [[10,4,≥4;4]]₂ with K−c = 0 = 2k−n and quantum Singleton satisfied (A7).

**Part B (ℤ₂ double cyclic) — computations correct, one label wrong:** the pilot's "non-separable (l = 1)" example (b = a = 1+x) violates Gao's normal-form admissibility (b ∤ ((x^s−1)/a)l) and its module is set-separated (k = 7 = 3+4 ⇒ separable with true normal form l′ = 0). **Corrected non-separable example verified:** (b, l, a) = (1+x, 1, 1) over (r,s) = (3,5) — admissible, k = 7 (Thm 2.3: 3+5−1−0 = 7), genuinely non-separable (k < 8), hull dim = 1 by brute force (\|Hull\| = 2) and by Gao Thm 3.3 (B = x³−1 deg 3, A = Φ₅ deg 4 ⇒ 8−3−4 = 1). The Gao–Wu–Fu hull formula is **verified** on this corrected case.

**Standing rule reaffirmed:** the pilot is verification/illustration only — it is NOT evidence of any new theorem (all audit values computed independently).

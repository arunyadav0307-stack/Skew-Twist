# CT3_SINGLETON_CHECK

**Phase 2C — the quantum Singleton bound under the locked EAQECC convention: forms, values for both candidates, saturation, and provenance/regime.** Date 2026-12-22. Conventions: `CT3_PARAMETER_CONVENTION_LOCK.md` (K = quantum logical dimension, N = physical qudits, d_Q = quantum distance, c = ebits).

---

## 1. The three bounds in the locked convention

| Bound | Form | Applies to | Source |
|---|---|---|---|
| Encoder/dimension bound | **K + c ≤ N** (K ≤ N − c) | every EAQECC (encoding isometry E : L^{⊗K} ⊗ L^{⊗c} → L^{⊗N}) | explicit definition in arXiv:1807.03166 and arXiv:2608.17118; "when c = n − k the EAQECC has maximal entanglement" (arXiv:2105.02166) |
| BDH entanglement-assisted quantum Singleton | **K + 2(d_Q − 1) ≤ N + c** (equivalently 2(d−1) ≤ n − k + c) | EAQECCs, with the regime statement of §3 | Brun–Devetak–Hsieh, Science 314, 436 (2006) and IEEE TIT 60, 3073 (2014); stated in this form in arXiv:2105.00513 Prop. 3 and arXiv:1807.03166 |
| Unassisted quantum Singleton | **K + 2(d_Q − 1) ≤ N** | ordinary stabilizer codes (c = 0) | standard (stabilizer counting: K = N − s, d ≥ 1) |

**Convention check (why the bound is not misstated here):** in the sources the bound is written with the **logical** dimension as "k": arXiv:2105.00513 Prop. 3 "2(d−1) ≤ n + c − k"; arXiv:1807.03166 "n + c − k ≥ 2(d−1), where 0 ≤ c ≤ n−1"; BDH "2(d−1) ≤ n − k + c". Substituting our symbols gives exactly K + 2(d_Q − 1) ≤ N + c, which is the form used throughout this project since Phase 2B. The classical dimension k_E never enters the bound.

## 2. Values for the audited codes (computed in `CT3_PHASE2C_REAUDIT.py`)

| Code | N | K | d_Q | c | K + c ≤ N | K + 2(d_Q−1) ≤ N + c | K + 2(d_Q−1) ≤ N |
|---|---|---|---|---|---|---|---|
| Candidate A: [[6,5,2;1]]_9 | 6 | 5 | 2 | 1 | 6 ≤ 6 ✓ **saturated** | 5+2 = 7 ≤ 7 ✓ **saturated** (MDS-EAQECC) | 7 ≤ 6 ✗ **violated** ⇒ no unassisted code with these parameters exists |
| Candidate B: [[6,4,1]]_9 | 6 | 4 | 1 | 0 | 4 ≤ 6 ✓ (slack 2) | 4+0 = 4 ≤ 6 ✓ (slack 2, not saturated) | 4 ≤ 6 ✓ (correct bound for c = 0) |
| R3 example: k_E = 2, c = 1 | 6 | 3 | 2 | 1 | 4 ≤ 6 ✓ | 3+2 = 5 ≤ 7 ✓ (slack 2) | 5 ≤ 6 ✓ |
| R4 example: [[3,1,1;0]]_9 (strict-hull code) | 3 | 1 | 1 | 0 | 1 ≤ 3 ✓ | 1+0 = 1 ≤ 3 ✓ | 1 ≤ 3 ✓ |

## 3. Provenance and regime of the BDH bound (binding)

The bound's history must be stated precisely, because the older literature warns about it and the newer literature resolves the warning:

1. **Origin.** Brun–Devetak–Hsieh (Science 314, 436 (2006); IEEE TIT 60, 3073–3089 (2014)): 2(d−1) ≤ n − k + c for EAQECCs.
2. **Binary-provenance warning (fetched, primary).** Galindo–Hernando–Ruano, arXiv:2007.01113 (intro, §1): "one cannot consider the Singleton bound, n+2 ≥ k+2d+c, for EAQECCs defined over a non-binary field since that bound is only proved for codes defined over a binary field with d ≤ (n+2)/2 [16], despite several articles in the literature consider it for arbitrary fields."
3. **Regime restriction (fetched, primary).** arXiv:2105.02166 (Section 1, citing [1, Thm A.5]): "if there exists an EAQECC with parameters [[n,k,d;c]]_q and d ≤ (n+2)/2, then 2d ≤ n+2−k+c. Note that the previous Singleton type bound does not hold for all range of parameters of an EAQECC." arXiv:2105.00513 Prop. 3 likewise states it "if d ≤ (n+2)/2".
4. **Modern resolution (fetched, primary).** Lai–Ashikhmin, "Linear Programming Bounds for Entanglement-Assisted Quantum Error-Correcting Codes by Split Weight Enumerators", arXiv:1602.00413, IEEE TIT 64(1):622–639 (2018): a Singleton bound for unrestricted (degenerate/nondegenerate, additive/nonadditive) EA quantum codes is proved via split weight enumerators; they explicitly note "the previous Singleton bound for EA stabilizer codes does not work for large minimum distance (i.e. d > (n+2)/2)". Grassl–Huber–Winter, "Entropic proofs of Singleton bounds for quantum error-correcting codes", arXiv:2010.07902v4, IEEE TIT 68(6):3942–3950 (2022): the generalized quantum Singleton bound of Brun et al. "was believed to hold for many years until recently one of us found a counterexample [MG, Phys. Rev. A 103, 020601 (2021)]"; they prove the correct generalized bound and "the bounds take on qualitatively different forms depending on whether the minimum distance is smaller or larger than half the block length."
5. **Application to our codes.** Candidate A has d_Q = 2 and N = 6: d_Q ≤ (N+2)/2 = 4, i.e. **the low-distance regime where the classical form K + 2(d−1) ≤ N + c holds**, confirmed by sources 3 and 4; moreover the code is pure/nondegenerate (d_Q = 2 equals the minimum nonzero weight of the Ω-dual), which is the class covered by Lai–Ashikhmin. Candidate B has d_Q = 1 and satisfies the bound with slack. **Therefore both candidates' bound checks are made in a regime where the bound is established; no claim is made about saturation behaviour in the high-distance regime d > (N+2)/2, where the form of the bound changes (GHW 2022) and counterexamples to the naive form exist (Grassl 2021).**

## 4. Verdict on the Phase 2B claim "Singleton saturation is correct"

**Correct, with the provenance above now on the record.** For Candidate A: K + 2(d_Q−1) = 7 = N + c — the BDH bound is saturated, and the code is an MDS-EAQECC in the standard terminology, in a regime (d_Q = 2 ≤ 4) where that bound is established for EAQECCs over any finite field. Phase 2B's numerical statement and its convention were both right; what Phase 2B lacked was (i) the explicit regime/provenance statement, (ii) the note that the same code violates the unassisted bound (so the entanglement is necessary), and (iii) the encoder bound K + c ≤ N, which Candidate A also saturates. All three are supplied here.

# PHASE_0B_CLEARANCE_REPORT

**Final novelty clearance and research direction lock** for
*Galois Hull Structure and EAQECC Constructions from Non-Separable Mixed-Alphabet Quasi-Twisted Codes.*
**Date:** 2026-12-22 · Branch `arena/acd50401-skew-twist`.
This report completes every outstanding condition of PHASE_0_FINAL_REPORT.md §9 to the extent of accessible sources. All prior files are preserved; each carries a Phase 0B addendum.

---

## TASK 1 — Completed outstanding literature audit

### 1.1 The checklist papers (§9 bullet 1) and audit outcome

| Paper | Access obtained | Audit level | Contains QT + Galois + non-separable? |
|---|---|---|---|
| Gao, Wu, Fu, *Hulls of double cyclic codes*, FFA 88:102189 (2023) | Publisher abstract + **verbatim Thm 3.1** (ACM DL/ScienceDirect) + full restatement of their Thms 2.5, 3.1, 4.7 inside arXiv:2611.13481 | [PARTIAL→strong] | **No.** Euclidean only; ℤ₂; double cyclic (index-2-type); non-separable with **coprime** block lengths. |
| Shukla, Pandey, Mishra, Pathak, Upadhyay, *Euclidean Hulls of Double Cyclic Codes of Arbitrary Block Lengths*, arXiv:2611.13481v2 (Nov 2026) | **Full text** (arXiv HTML, all sections) | **[FULL]** | **No.** Euclidean only; ℤ₂; no Galois; no QT. |
| Shukla, Pandey, Mishra, Pathak, Upadhyay, *Hulls of ℤ_pℤ_p[v]-cyclic codes and construction of EAQECCs*, AMC 20 (2026) 209–238 | **Open full-text HTML** (intro, contributions, Table 1, references read) | **[FULL-adjacent]** | **No.** Euclidean only; cyclic (index 1) over ℤ_pℤ_p[v]; non-separable NSCC with coprime odd block lengths; EAQECCs. |
| Li, Hou, Gao, Ma, Mi, *Hulls of ℤ₄-double cyclic codes*, Comput. Appl. Math. 44 (2025), art. 423, pp. 1–21 | Publisher page = **paywalled**; scope verified via Shukla-2611.13481 bib + citing snippets | [PARTIAL — paywall] | **No** (by scope + the Frobenius-triviality argument below: ℤ₄ admits no nontrivial Galois action, so no κ-Galois content is possible in this paper). |
| Khan, Hossain, Islam, *Asymptotically good mixed-alphabet quasi-cyclic codes*, Comput. Appl. Math. 45 (2026), art. 436 | **Full abstract** (Springer; full text paywalled) | [PARTIAL — paywall] | **No.** Asymptotic goodness of ℤ₂ℤ₄-additive QC (index (l₁,l₂)) and ℤ₄-double QC codes; generator matrices; **no hulls, no Galois, no quantum**. |
| Prakash, Patel, Islam, *Quantum codes from skew cyclic codes over mixed alphabets*, Comput. Appl. Math. 44 (2025), art. 384 | **Full abstract** (Springer; full text paywalled) | [PARTIAL — paywall] | **No.** 𝔽_qℜ-skew cyclic (ℜ = 𝔽_q+u𝔽_q, u²=u); non-degenerate inner product; dual-containing + Gray map + CSS quantum codes; **no hull dimension formulas, no Galois duality**. |

Author correction: the third author-list entry is **Shikha Patel** (earlier: "K. Patel" — corrected).

### 1.2 New overlap discovered in the 2025–2026 sweep (Task 1.6) — all field-side

| Paper | Content | Threat to gap |
|---|---|---|
| Shao, Gao, Mi, Shao, *Galois duals of 1-generator quasi-twisted codes and their applications in quantum codes construction*, Quantum Inf. Process. 25(1):14 (2026), DOI 10.1007/s11128-025-05035-7 | k-Galois duals of 1-generator QT codes **over fields**; Galois self-orthogonal/self-dual criteria; asymptotic goodness; quantum codes from Galois self-orthogonal 1-generator QT | High on the **field** axis (kills any field-QT-Galois-quantum claim); none on mixed alphabets/non-separability |
| Taki Eldin et al. (companion), *Characterizing a Generator Polynomial Matrix for the Dual of a Multi-Twisted Code* | GPM for Euclidean dual of MT; **left/right Galois duals** (the Galois form is asymmetric); MT closure of duals with shifted constants; GPM for intersections of MT codes with Galois duals; Galois LCD/self-orthogonal criteria | Field axis |
| *Λ-multi-twisted (Λ-MT) codes* (2024–25 preprint/paper) | Normalized generating sets; dimension + generating set of Galois dual of Λ-MT codes over 𝔽_q | Field axis |
| Abdukhalikov, Verma, *Quasi-twisted codes and their connection with additive constacyclic codes over finite fields*, arXiv:2603.06309 (Mar 2026, v2 Oct 2026) | Polynomial characterization of QT; Euclidean/Hermitian/symplectic duals of index-2 QT; **1–1 correspondence QT (index l over 𝔽_q) ↔ additive constacyclic (over 𝔽_{q^l})**; trace-pairing ↔ Euclidean/symplectic duality | Key **tool** for our Task 3 (duality-compatible conversion); additive codes over extension fields, not true mixed alphabets |
| Shukla, Pathak, Pandey, Mishra, Upadhyay, *On the hulls of ℤ₂ℤ₄-additive cyclic codes*, Discrete Math. 349 (2026) 115215, DOI 10.1016/j.disc.2026.115215 | Euclidean hulls of ℤ₂ℤ₄-additive cyclic codes (index 1) | Index-1 Euclidean axis |
| Debnath, Prakash, *Hulls of separable double cyclic codes over ℤ_{p²}*, Comput. Appl. Math. 44 (2025) | Separable only, Euclidean | Minor |
| Luo, Cao, Chen, *MDS codes with hulls of arbitrary dimensions and their quantum error correction*, IEEE TIT 65 (2019) 2944–2952 | Euclidean hulls of MDS + QECC (predecessor of Cao 2021) | Prescribed-hull axis (fields) |
| Wan, Zhu, *Construction of Galois self-orthogonal MDS codes with larger dimensions*, FFA 108 (2025) | Galois self-orthogonal MDS (fields) | Field axis |
| Liu, Li, Shi, *Construction of linear codes with various Hermitian hull dimensions and related EAQECCs*, AMC 19(2) (2025) 588–603 | Prescribed Hermitian hull dims (fields) | Field axis |

A citing snippet ("most of these [Gray-map quantum] codes can be obtained more directly from cyclic codes … over 𝔽_q") surfaced but the paper could not be pinned with certainty; it is a Gray-map-reduction critique relevant to Task 3 item 5 and is recorded as **unidentified** (do not cite until verified).

### 1.3 Database searches (Task 1.5) — honest record

- **zbMATH Open (zbmath.org): searched.** Query `"Galois hull" "quasi-twisted"` (run 2026-12-22): the only direct hit is Taki Eldin–Solé (Zbl 1576.94064). No mixed-alphabet/non-separable hit. The interface was reached and results rendered; additional queries run via general web search with the same terms produced the §1.2 list.
- **MathSciNet: NOT accessed.** The service requires a subscription not available in this audit environment. No claim of a completed MathSciNet search is made. **This remains an open verification item.**
- General web/arXiv/publisher searches run (recorded queries): `"quasi-twisted" "Galois hull" 2025 2026 codes non-separable OR "mixed alphabet" OR additive`; `"Galois duals of 1-generator quasi-twisted codes" …`; `Abdukhalikov Verma "quasi-twisted codes" "additive constacyclic" trace arXiv 2026`; plus the Phase-0 query set (LITERATURE_AUDIT.md).

**Literature conclusion (Task 1):** after the 2025–2026 sweep, the field-QT + Galois + quantum corner is **fully covered** (Taki Eldin–Solé; Shao–Gao–Mi–Shao; Λ-MT/MT-dual papers; Ezerman et al.). The Euclidean non-separable mixed-alphabet corner is covered at index 1 (Shukla-AMC; Shukla-Discrete-Math 2026; Zheng–Kong–Zhang) and index 2 over ℤ₂/ℤ₄ (Gao–Wu–Fu; Shukla-arXiv:2611.13481; Li–Hou–Gao–Ma–Mi). **No located paper treats non-separable mixed-alphabet QT codes with κ-Galois hulls** (any index, any alphabet). The gap survives, narrowed and better bounded.

---

## TASK 2 — Algebraic framework (research direction lock)

### 2.1 Comparison of the three candidate settings

| Criterion | (A) ℤ₂ℤ₄-type additive | (B) Field/ring product alphabet 𝔽_q×(𝔽_q+v𝔽_q), q = p^m | (C) Non-separable finite algebra (ℤ₄, 𝔽_q[u]/⟨u²⟩) |
|---|---|---|---|
| Existing literature | Very large (double cyclic, QC, hulls: Gao, Shukla, Li et al.) | Liu–Liu, Hu–Liu (Euclidean index 1); Zheng–Kong–Zhang (𝔽_qℜ) | Dinh-style cyclic theory; Pathak–Sharma |
| QT invariance | OK (ℤ₂ℤ₄-additive QC exists; QT variant straightforward) | OK (λ ∈ 𝔽_q^× acts on both components) | OK |
| Module structure | Fp[x]-modules; normal forms known (Gao-type) | Fp[x]-modules over 𝔽_q[x]/(x^n−λ) × 𝔽_q[v][x]/(x^n−λ); CRT on the v-part | Non-semisimple; ideal theory messier |
| **Duality compatibility (κ-Galois)** | **FAILS: Frobenius is trivial on ℤ₂ and on ℤ₄ (x↦x^{2^κ} is not additive on ℤ₄; x↦x^{p^κ} = id on 𝔽₂). κ-Galois ≡ Euclidean ⇒ collapses to known theory** | **OK: σ = x↦x^{p^κ} is a ring endomorphism of each component; nontrivial for 1 ≤ κ ≤ m−1 (m ≥ 2)** | Partial: σ extends coefficient-wise to 𝔽_q[u]/⟨u²⟩ but NOT to ℤ₄; Bajalan-style chain-ring Galois is heavier |
| Hull computation | Euclidean only | Gao-type normal forms + Frobenius twists; trace-self-dual bases | Heavier invariant theory |
| Quantum construction | Gray map to binary (well studied) | 𝔽_q-basis expansion ⇒ 𝔽_q-linear image directly; or Construction X (Zheng route) | Gray/Construction X with ring caveats |

**Decision (locked): setting (B)** — the mixed alphabet **𝔄 = 𝔽_q × (𝔽_q+v𝔽_q) = {(a, b+cv) : a,b,c ∈ 𝔽_q}, v² = v, q = p^m with m ≥ 2**, with non-separable λ-QT codes of index 2. Setting (A) is retained only as a Euclidean specialization (and is *not* a valid Galois setting — recorded as a formal obstruction). Setting (C) is deferred.

### 2.2 Exact definitions (framework v1.0)

- **Alphabet:** 𝔄 = 𝔽_q × (𝔽_q+v𝔽_q) with componentwise ring operations, v² = v. Identifications: 𝔽_q+v𝔽_q = 𝔽_q[v]/⟨v²−v⟩ ≅ 𝔽_q×𝔽_q via v ↦ (1,0); hence 𝔄 ≅ 𝔽_q³ as a ring, but 𝔄 is used **as the mixed alphabet of pairs** (a | d) with a ∈ 𝔽_q, d ∈ 𝔽_q+v𝔽_q (the reading of Zheng–Kong–Zhang's 𝔽_qℜ with ℜ = 𝔽_q[v]/⟨v²−v⟩). Each component is an 𝔽_q-algebra; Frobenius σ_κ(x) = x^{p^κ} acts on 𝔽_q and componentwise on 𝔽_q+v𝔽_q: σ_κ(a+bv) = a^{p^κ} + b^{p^κ} v (a ring endomorphism; σ_κ(v) = v).
- **Code:** an 𝔽_q-linear additive code C ⊆ 𝔽_q^n × (𝔽_q+v𝔽_q)^n (block length n, length 2n in coordinates). "𝔽_q-linear" = stable under scalar multiplication by 𝔽_q embedded diagonally; this is a *definitional requirement*, not an assumption (field-linearity of the ambient is thereby proved by construction).
- **QT shift:** for λ ∈ 𝔽_q^×, T_λ(a₀,…,a_{n−1} | d₀,…,d_{n−1}) = (λa_{n−1}, a₀,…,a_{n−2} | λd_{n−1}, d₀,…,d_{n−2}). C is a **λ-QT code (index 2)** if T_λ(C) = C. Equivalently, via u(x) = Σaᵢxᵢ, w(x) = Σdᵢxᵢ, C corresponds to an Fp[x]-submodule of S₁ × S₂ with S₁ = 𝔽_q[x]/⟨x^n−λ⟩, S₂ = (𝔽_q+v𝔽_q)[x]/⟨x^n−λ⟩ and **diagonal x-action** x·(u|w) = (xu | xw).
- **Non-separability:** C is separable if C = C₁ × C₂ with C₁ = π₁(C), C₂ = π₂(C) (blockwise projections); otherwise **non-separable** (the Gao/Shukla convention, Def. 2.2 of arXiv:2611.13481 transplanted to mixed alphabets). Graph-type codes C_φ = {(u | φ(u)) : u ∈ S₁} for Fp[x]-linear φ: S₁ → S₂ are the canonical non-separable examples.
- **κ-Galois inner product:** for x = (a|d), y = (a'|d') ∈ 𝔽_q^n × (𝔽_q+v𝔽_q)^n, ⟨x, y⟩_κ = Σᵢ aᵢ (a'ᵢ)^{p^κ} + Σᵢ dᵢ (d'ᵢ)^{p^κ} ∈ 𝔽_q × (𝔽_q+v𝔽_q) = 𝔄, zero tested in 𝔄. (Euclidean: κ = 0.)
- **Dual:** C^{⊥κ} = {y ∈ 𝔄^n : ⟨c, y⟩_κ = 0_𝔄 for all c ∈ C}.
- **Hull:** h_κ(C) = C ∩ C^{⊥κ}; dim = dim_{𝔽_q} (as 𝔽_q-linear spaces).
- **Constraint for duality involutivity:** 2κ ≡ 0 (mod m) (e.g. m = 2, κ = 1: Hermitian-type). For general κ, (C^{⊥κ})^{⊥κ} = C^{σ_{2κ}} (σ-twisted copy) — the standard bookkeeping of Taki Eldin–Solé; hulls h_κ(C) remain well-defined for all 0 ≤ κ < m.
- **Non-separable ≠ field-linear claim avoided:** field-linearity of the quantum input comes from the 𝔽_q-basis expansion Φ: 𝔄^n ≅ 𝔽_q^{3n}, (a | b+cv) ↦ (a,b,c), applied to the 𝔽_q-linear C; the *distance* is the Hamming distance of Φ(C) (or the Gray-compatible weight of the alphabet, as in Zheng–Kong–Zhang's Gray map φ — to be fixed in Phase 1).

---

## TASK 3 — Duality compatibility (established / obstructed)

**P1 (well-definedness & endomorphism).** σ_κ is a ring endomorphism of 𝔄 (componentwise Frobenius). *Proof:* on 𝔽_q standard; on 𝔽_q[v]/⟨v²−v⟩ check (a+bv)(a'+b'v) = aa' + (ab'+a'b+b b')v and σ_κ of the product = product of σ_κ-images (Frobenius multiplicativity + additivity componentwise). ∎

**P2 (bilinearity).** ⟨·,·⟩_κ is 𝔽_p-bilinear, additive in each slot, and σ_κ-semilinear in the right slot: ⟨x, y+y'⟩ = ⟨x,y⟩+⟨x,y'⟩ (Frobenius additivity), ⟨x, αy⟩ = α^{p^κ}⟨x,y⟩ for α ∈ 𝔄. It is NOT 𝔄-bilinear — this is the *correct* Galois compatibility (identical to Bajalan et al.'s Galois pairing on mixed alphabets and to the field case of Taki Eldin–Solé). *Proof:* direct expansion. ∎

**P3 (nondegeneracy).** If ⟨x, y⟩_κ = 0 for all x ∈ 𝔄^n then y = 0. *Proof:* take x supported at coordinate i with value 1-componentwise: yᵢ^{p^κ} = 0 in each ring component ⇒ yᵢ = 0 (Frobenius injective on 𝔽_q; componentwise on 𝔽_q[v]/⟨v²−v⟩). ∎

**P4 (dual-module representation & QT closure).** If C is 𝔽_q-linear λ-QT of index 2, then C^{⊥κ} is ν-QT with **ν = λ^{−p^{−κ}}** (i.e. λ^{−p^{m−κ}}), and h_κ(C) is QT with multiplier λ′ = lcm-compatible common power (as in Taki Eldin–Solé Thm 9 for fields). *Proof (sketch, complete computation recorded):* ⟨T_λ c, y⟩_κ = Σ_j c_j ỹ_j with ỹ_j = y_{j+1}^{p^κ} (j<n−1), ỹ_{n−1} = λ y_0^{p^κ}; rewriting y̟ = S(y) with S = the up-shift with wrap λ^{p^{−κ}} gives ⟨T_λ c, y⟩ = ⟨c, S y⟩; invariance of C under T_λ transfers to invariance of C^{⊥κ} under S = T_ν^{−1}, ν = λ^{−p^{−κ}}. For κ = 0: ν = λ^{−1} (classical dual of λ-QT); for m = 2, κ = 1: ν = λ^{−p}. ∎
*(Full formal write-up is Phase-1 work; the computation above is exact.)*

**P5 (Gray/basis map & duality).** The 𝔽_q-basis expansion Φ preserves 𝔽_q-linearity by construction. The pairing intertwinement Φ(C)^{⊥κ'} vs Φ(C^{⊥κ}) requires the expansion basis of each component to be **trace-self-dual** w.r.t. Tr_{𝔽_q/𝔽_p}∘(σ_κ-pairing): with such a basis ⟨x,y⟩_κ maps to the κ-Galois form of Φ(x), Φ(y); otherwise the two duals are conjugate by the Gram matrix of the basis (the precise obstruction). Self-dual bases exist for the nondegenerate trace form over finite fields, so the obstruction is removable; for the Gray map carrying the *weight* (Zheng–Kong–Zhang style) the analogous hull-preservation is NOT automatic (known ℤ₂ℤ₄ counterexamples force Bajalan's weakly-free hypothesis) — **this is the one point that must be proved, not assumed** (strict rule 7), and it is the heart of candidate theorem CT3.

**P6 (conditions for a field-linear quantum code).** Established sufficient conditions: (i) C is 𝔽_q-linear by definition; (ii) Φ(C) ⊆ 𝔽_q^{3n} is then an 𝔽_q-linear classical code; (iii) the Hermitian-type EAQECC machinery (Galindo et al. Prop. 2.2 / GJG Cor. 3.2 in Hermitian form) applies to Φ(C) with hull computed w.r.t. the κ-Galois form; no claim is made for merely additive (non-𝔽_q-linear) codes — for those, one must pass to the Gray image and re-verify hypotheses.

**Verdict Task 3:** the κ-Galois pairing is well-defined, nondegenerate and compatible; duals close up to an explicit multiplier twist; the involution needs 2κ ≡ 0 (mod m). Two genuine proof obligations remain (P5's hull-intertwinement; P4's full formalization) — both are Phase-1 theorem material with the exact statements fixed above.

---

## TASK 4 — Computational pilot audit (independent re-verification)

Script: `pilot_audit.py` (independent GF(4) via polynomial arithmetic; hulls by brute force; no reuse of the pilot's tables or rank formulas). Output: `pilot_audit_results.txt`.

| # | Check | Result |
|---|---|---|
| A0 | GF(4) arithmetic (pilot tables vs independent polynomial arithmetic mod t²+t+1) | **PASS** |
| A2 | Code dimension k = 5 ([10,5]₄) | **PASS** |
| A3 | \|C\| = 4⁵ = 1024 | **PASS** |
| A4 | Hermitian hull h = 1 — **independently verified by brute-force intersection** (\|Hull\| = 4 = 4¹ over all 1024×1024 pairings) | **PASS** |
| A5 | Minimum distance d = 4 exact (full enumeration; witness (0,0,2,1,1,0,1,0,0,0) of weight 4; no codeword of weight < 4) | **PASS** |
| A6 | QT invariance — verified for **all 1024 codewords** (stronger than the pilot's single-row check) | **PASS** |
| A7 | EAQECC formula application: [[10, 5−1, ≥4; 10−5−1]] = [[10,4,≥4;4]]₂; K−c = 0 = 2k−n; quantum Singleton n+c−k ≥ 2(d−1) holds; hypotheses satisfied (code genuinely 𝔽₄-linear, Hermitian hull over 𝔽₄ → 2-ary EAQECC per Galindo et al./GJG Cor 3.4) | **PASS** |
| B1 | ℤ₂ double-cyclic examples: k = 6 (separable) and k = 7 ("non-separable") — arithmetic correct | **PASS** |
| B2 | **Flaw found:** the pilot's "non-separable (l = 1)" triple (b = a = 1+x, l = 1) **violates Gao's normal-form admissibility** (b ∤ ((x^s−1)/a)·l) and its module is set-theoretically **separable** (dim C = dim π_r C + dim π_s C; true normal form has l′ = 0). The label is wrong; the numbers are right. | **FAIL (label only)** |
| B3–B5 | **Corrected non-separable example:** (b, l, a) = (1+x, 1, 1) over (r,s) = (3,5) — admissible normal form, genuinely non-separable (k = 7 < 3+5), hull dim = 1 by brute force (\|Hull\| = 2) **and** by Gao Thm 3.3 (B = x³−1, deg 3; A = Φ₅, deg 4; h = 8−3−4 = 1) — formula **verified** | **PASS** |

**Conclusion:** the pilot's Part A is verified on every point (it remains illustration, not evidence of any new theorem); Part B is computationally correct but mislabels one example — corrected and re-verified against Gao–Wu–Fu. All audit values were computed, not asserted.

---

## TASK 5 — Candidate new theorems (3; each with the required data)

> All statements below are **candidates**, not established results. Closest existing theorems are named; the delta is exact.

### CT1 — κ-Galois dual closure and hull generators for non-separable mixed-alphabet λ-QT codes

- **Statement.** Let q = p^m (m ≥ 2), 𝔄 = 𝔽_q×(𝔽_q+v𝔽_q), λ ∈ 𝔽_q^×, and C an 𝔽_q-linear non-separable λ-QT code of index 2, block length n. Fix κ with 2κ ≡ 0 (mod m). Then (i) C^{⊥κ} is ν-QT with ν = λ^{−p^{−κ}} and (C^{⊥κ})^{⊥κ} = C; (ii) h_κ(C) = C ∩ C^{⊥κ} is a (λ, ν)-common QT module admitting a Gao-type normal form ⟨(B|0), (L|A)⟩ with explicit B, A, L in terms of the normal-form data (b, l, a) of C and their σ_κ-conjugates; (iii) dim h_κ(C) = 2n − deg B − deg A (dimension formula with coupling term carried by L).
- **Hypotheses:** 𝔽_q-linearity; normal form with b | x^n−λ-style admissibility (the exact analogue of Gao Thm 2.3 over 𝔄); 2κ ≡ 0 mod m for (i)'s involution.
- **Closest existing:** Taki Eldin–Solé Thm 9/10/28 (fields, any MT index, κ-Galois — hull GPM exists but for GPMs over F[x]); Shukla-arXiv:2611.13481 Thm 3.3 (Euclidean, ℤ₂, non-separable, arbitrary block lengths); Zheng–Kong–Zhang Thm 7 (Euclidean, 𝔽_qℜ, index 1).
- **Not covered:** no existing theorem combines mixed alphabet + non-separable coupling + QT + κ-Galois; Taki Eldin–Solé's GPM machinery does not apply to the Fp[x]-module with two different ring alphabets; Shukla's and Zheng's formulas are Euclidean and κ = 0.
- **Proof strategy:** extend Gao's normal-form classification to 𝔄-modules (CRT on the v-component + coupled generators); adapt Shukla's Lemma 3.2 lifting argument with σ_κ-twisted reciprocals; use P4 (Task 3) for closure; dimension via the lifting index k̃ = G/gcd(G, E_κ) exactly as Thm 3.3 with σ_κ-twisted E_κ.
- **Possible counterexamples:** failure of normal-form uniqueness over 𝔄 (if the analogue of Gao Thm 2.3 needs extra gcd hypotheses); the asymmetric Galois form (left/right duals differ — see the MT-dual companion paper) may force two hulls h_κ^{L/R} with different formulas.
- **Computational test cases:** (a) reduce to the corrected pilot example (b,l,a) = (1+x,1,1), (r,s) = (3,5), κ = 0 — must give h = 1 as verified; (b) 𝔽₄ QT pilot (Part A) at κ = 1 — must give h = 1; (c) random non-separable graph codes over 𝔄 with n ≤ 5, verified by brute force.
- **Quantum application:** supplies h for CT3's EAQECC parameters; LCD case (h = 0) yields maximal-entanglement EAQECCs.

### CT2 — LCD/self-orthogonality and prescribed hulls for non-separable mixed-alphabet λ-QT codes

- **Statement.** Necessary and sufficient conditions (in the normal-form data (b, l, a; κ, λ)) for C to be κ-Galois LCD (h_κ(C) = 0), κ-Galois self-orthogonal (C ⊆ C^{⊥κ}), and for prescribed dim h_κ(C) = h₀ with explicit enumeration; includes the non-separable impossibility phenomenon in the style of Shukla Cor 3.7 (e.g. non-separable coprime-odd double cyclic codes over ℤ₂ are never Euclidean-LCD) and its κ-Galois analogue over 𝔄.
- **Hypotheses:** as CT1; prescribed-hull part restricted to small h₀ (0, 1, 2) or to enumeration, avoiding the routine-existence trap of NOVELTY_GATE item D.
- **Closest existing:** Shukla-arXiv:2611.13481 Thm 3.6 + Cor 3.7 (Euclidean, ℤ₂); Bajalan et al. / Jose–Sharma (Galois LCD over mixed alphabets, untwisted, index 1); Taki Eldin–Solé Cor 26/29 (fields).
- **Not covered:** κ-Galois LCD for non-separable QT modules over mixed alphabets; the interplay of twist λ with LCD over 𝔄.
- **Proof strategy:** from CT1's dimension formula: h = 0 ⟺ B = x^n−λ-type and A = full; translate into gcd conditions on (b, l, a) and their conjugates.
- **Counterexamples:** LCD may be impossible in whole parameter ranges (as in Shukla Cor 3.7) — the theorem must *state* impossibility ranges, not hide them.
- **Test cases:** enumerate all non-separable codes for n = 3/5-type small parameters over 𝔽₄-alphabet and check the predicted LCD distribution by brute force (feasible: pilot-scale).
- **Quantum application:** LCD codes give maximal-entanglement EAQECCs [[N', k, d; N'−k]] (GJG), and self-orthogonal ones give c = 0 stabilizer codes.

### CT3 — EAQECCs from non-separable mixed-alphabet λ-QT codes with coupling-sensitive entanglement

- **Statement.** Let C be as in CT1, h = dim h_κ(C), and Φ the 𝔽_q-basis expansion (with the Gray/trace-self-dual basis of P5). If the hull-intertwinement hypothesis holds (Φ(h_κ(C)) = h_κ(Φ(C)) — to be proven with the weakly-free-type side condition), then Φ(C) yields an EAQECC [[3n, k−h, ≥d; 3n−k−h]]_q (Hermitian-type, 2κ ≡ 0) whose entanglement c = 3n−k−h **differs from the separable specialization by an explicit coupling correction δ** (from CT1's L-term); families with parameters not attainable by separable mixed-alphabet codes of the same length/distance.
- **Hypotheses:** 𝔽_q-linearity (definitional), hull-intertwinement (the proved-or-side-conditioned step), distance of Φ(C) computed or bounded.
- **Closest existing:** GJG Cor 3.2 / Galindo et al. (generic hull→EAQECC for field-linear codes); Zheng–Kong–Zhang Thms 8–10 (Construction X, Euclidean, index 1); Shao–Gao–Mi–Shao (quantum codes from Galois self-orthogonal **field** 1-generator QT); Shukla-AMC (EAQECC from NSCC hulls, Euclidean).
- **Not covered:** the coupling-dependent (K, c) statement; the hull-intertwinement lemma for mixed-alphabet QT; any Galois-hull EAQECC in the non-separable mixed-alphabet setting.
- **Proof strategy:** P5/P6 of Task 3 + CT1's h + the GJG/Galindo translation; compare with the separable formula to isolate δ.
- **Counterexamples:** Gray maps failing to preserve hulls (ℤ₂ℤ₄ counterexamples exist — Bajalan's weakly-free condition); additive codes that are not 𝔽_q-linear (excluded by definition).
- **Test cases:** pilot Part A (verified [[10,4,≥4;4]]₂ from a field QT code — the field sanity); corrected non-separable ℤ₂ example (Euclidean sanity vs Shukla's EAQECC tables); one genuinely non-separable mixed-alphabet QT code over 𝔄 at n = 5 with computed (K, c).
- **Quantum application:** the headline application of the proposal; parameters to be compared against Grassl's tables in Phase 1 (only computed values).

---

## TASK 6 — Decision, blockers, and direction lock

### 6.1 Status of the §9 checklist

| §9 bullet | Status |
|---|---|
| Full-text audits of the six named papers | **Substantially done where accessible:** 2 full texts read (Shukla-arXiv; Shukla-AMC-open-HTML), 2 abstracts read in full with paywall noted (Khan–Hossain; Prakash–Patel–Islam), Gao–Wu–Fu content reconstructed at theorem level from verbatim publisher snippets + the complete restatement in arXiv:2611.13481, Li–Hou–Gao–Ma–Mi **paywalled** (scope fixed via citing literature + the ℤ₄-Frobenius-triviality argument). **4 PDFs still not directly read.** |
| zbMATH/MathSciNet sweep | zbMATH **done** (no overlap). MathSciNet **not accessible** — explicitly unresolved. |
| Fix the setting; prove non-separability on a worked example | **Done** (Task 2: setting locked; corrected pilot example proves a genuinely non-separable code exists and matches Gao's formula). |
| κ-Galois pairing well-defined + involution | **Done** (Task 3 P1–P4, with the 2κ ≡ 0 (mod m) hypothesis). |
| EAQECC field-linearity route | **Done at hypothesis level** (Task 3 P5–P6: 𝔽_q-linearity by definition; hull-intertwinement isolated as the single lemma to prove; obstructions named). |

### 6.2 Remaining blockers (exact)

1. **Paywalled full texts not directly read:** Li–Hou–Gao–Ma–Mi 2025 (ℤ₄-double cyclic hulls); Khan–Hossain–Islam 2026; Prakash–Patel–Islam 2025; Gao–Wu–Fu 2023 direct PDF. (Risk assessment: none can contain κ-Galois hull theory — Li–Mi/ℤ₄ by Frobenius triviality; the other two by abstract-level scope. Residual risk is low but nonzero.)
2. **MathSciNet query not executed** (subscription). Residual risk: an unindexed-to-zbMATH record treating exactly the gap.
3. **Phase-1 proof obligations** (expected work, not clearance blockers): CT1's normal-form theorem over 𝔄; P4's formal write-up; P5/CT3's hull-intertwinement lemma.

### 6.3 Research direction (locked)

> **κ-Galois hull structure of non-separable λ-quasi-twisted codes of index 2 over the mixed alphabet 𝔄 = 𝔽_q×(𝔽_q+v𝔽_q) (q = p^m, m ≥ 2), with the exact definitions of §2.2, and EAQECC constructions from those hulls via the 𝔽_q-basis expansion (CT1–CT3).** The Euclidean ℤ₂ℤ₄ theory is a specialization only; field-QT results (Taki Eldin–Solé; Shao–Gao–Mi–Shao) must be cited as the covering boundary.

### 6.4 Final decision

# CONDITIONAL GO

The novelty and mathematical feasibility of the locked direction are supported at the same level the accessible literature allows: the intersection (non-separable + mixed alphabet + QT + κ-Galois + EAQECC) is treated by **no located paper** (28+ records audited, including the entire 2025–2026 sweep and zbMATH), the algebraic framework is fixed with exact definitions, the κ-Galois pairing is proved well-defined/nondegenerate with an explicit dual-closure multiplier, and the computational pipeline is independently verified. The decision is **not** plain GO because mandatory clearance conditions remain unresolved for reasons of access: four paywalled full texts (§6.2.1) and the MathSciNet sweep (§6.2.2). Upon obtaining those PDFs (or documenting their inaccessibility) and running the MathSciNet query — with no contradicting hit — the project proceeds to Phase 1 **without further Phase-0 work**, on the direction of §6.3 and theorems CT1–CT3.

**Rules compliance:** no theorem above is claimed proven (all CT statements are labeled candidates with hypotheses and counterexample tests); no reference is fabricated (paywalled items are labeled so); no database search is claimed that was not executed (MathSciNet); computation is used as verification/illustration only; field-linearity is definitional, not assumed.

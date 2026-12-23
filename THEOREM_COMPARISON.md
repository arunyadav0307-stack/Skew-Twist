# Phase 0.3 — Theorem-by-Theorem Comparison

**Purpose:** compare mathematical results (not summaries) and determine whether one paper already implies a proposed result as a special case. Fields required by the audit protocol are kept per paper. "—" in a cell = the item does not appear in the paper as audited. All theorem numbers are as recorded in LITERATURE_AUDIT.md ([FULL] entries: reliable; [PARTIAL]/[BIB]: recorded where snippets showed them).

## Summary matrix (compact)

| # | Paper | Family | Alphabet | Ring/Field | Sep/Non-sep | Structure | Duality | Hull dim formula | Quantum | EAQECC |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Taki Eldin–Solé 2026 | MT (=QC,QT,cyc,constacyclic) | uniform | 𝔽_{p^e} | separable (linear) | MT, any index | Eucl + κ-Galois | Yes (Thm 25) | — | — |
| 2 | Zheng–Kong–Zhang 2026 | constacyclic | mixed 𝔽_qℜ | 𝔽_q[u₁,u₂,u₃]/(idem) | **non-separable** | index 1, blocks s,t | Euclidean | Yes (Thm 7, Cor 2) | Constr. X (Thms 8–10) | QECC tables |
| 3 | Shukla–Pandey–Mishra–Pathak–Upadhyay 2026 | cyclic | ℤ_pℤ_p[v] | ℤ_p, ℤ_p[v], v²=v | sep + **non-sep** | index 1, blocks (coprime odd) | Euclidean | Yes (generating functions) | Constr. X | Yes (from NSCC hulls) |
| 4 | Gao–Wu–Fu 2023 | double cyclic | ℤ₂×ℤ₂ | ℤ₂ | sep + **non-sep** | index 2 (coprime lengths) | Euclidean | Yes (Thm 3.1 sep.; non-sep. case) | — | Yes |
| 5 | Shukla et al. 2026 (arXiv:2611.13481) | double cyclic | ℤ₂×ℤ₂ | ℤ₂ | sep + **non-sep** | index 2 (any lengths) | Euclidean | Yes | — | — |
| 6 | Li–Mi 2025 | ℤ₄-double cyclic | ℤ₄-blocks | ℤ₄ | ? | index 2 | Euclidean | ? | ? | ? |
| 7 | Cao 2021 | (ext.) GRS/MDS | uniform | 𝔽_q | separable | cyclic/GRS | ℓ-Galois | arbitrary prescribed (hull dim) | — | Yes [[n,k,d;c]]_q |
| 8 | Debnath et al. 2026 | constacyclic | uniform | 𝔽_q | separable | index 1 | Galois (small dims) | dim ∈ {1,2} | — | Yes |
| 9 | Affine-algebra rings 2026 | constacyclic | uniform | affine algebra (serial) | sep | index 1 | k-Galois | Yes | — | Yes |
| 10 | Entropy 28(4):407 2026 | constacyclic | uniform | non-chain ring | sep | index 1 | l-Galois | Yes | Galois Constr. X | Yes |
| 11 | Bajalan et al. 2023 | additive mixed | ℤ_{p^m}×ℤ_{p^n}-type | mixed additive | both | cyclic-ish gen. | h-Galois | LCD point only | — | — |
| 12 | Jose–Sharma 2024 | additive mixed | ℤ₄ℤ₂, ℤ₉ℤ₃, 𝔽₄[u] | mixed additive | both | component codes | Galois + Hermitian | LCD/LCP only | — | — |
| 13 | Prakash–Patel–Islam 2025 | skew cyclic | mixed 𝔽_qℜ-type | mixed | ? | index 1 skew | Eucl/Hermitian | — (dual-containing) | Gray + CSS | QECC |
| 14 | Ezerman et al. 2025 | QT | uniform | 𝔽_{q²}, 𝔽_q | separable | QT any index | Hermitian + symplectic + trace-symp. | near-self-orth h = k−e | Constr. X | stabilizer ([[n+e, n−k+e, d]]) |
| 15 | Hu–Liu 2025 | cyclic | 𝔽₂×(𝔽₂+v𝔽₂) | mixed | sep | index 1 | Euclidean | sums + hulls | CSS/Constr. X | Yes (matrix-product LCD) |
| 16 | Liu–Liu 2026 | constacyclic | 𝔽_q×(𝔽_q+v𝔽_q) | mixed | sep | index 1 | Euclidean | hulls + sums | Constr. X | Yes |
| 17 | Guenda–Jitman–Gulliver 2018 | any linear | uniform | 𝔽_q | — | — | Euclidean | via rank(HHᵀ) | — | Yes [[n, k−h, d; n−k−h]] |
| 18 | Galindo et al. 2019 | any linear | uniform | 𝔽_q, 𝔽_{q²} | — | — | Eucl + Hermitian | c = rank(HHᵀ/†) | — | Yes [[n, 2k−n+c, d; c]] |
| 19 | Fan–Liu 2019 / Khan–Hossain–Islam 2026 | cyclic/QC additive | ℤ₂ℤ₄, ℤ₄ | mixed | both | index 1–2 | — | — | — | — (asymptotics only) |
| 20 | **Proposal** | QT | mixed, e.g. ℤ₂ℤ₄, 𝔽_qℜ | mixed | **non-separable** | index ℓ ≥ 2 | **κ-Galois** | **to be derived** | via Gray/Constr. X | **to be derived** |

## Detailed cards (required columns)

### 1. Taki Eldin & Solé — Generator polynomial matrices of the Galois hulls of multi-twisted codes (FFA 109:102712, 2026; arXiv:2305.15237) [FULL]
- **Code family / structure:** multi-twisted (MT) codes; explicitly includes cyclic, constacyclic, QC, GQC, QT as special cases.
- **Alphabet / ring:** uniform, 𝔽_{p^e}. **Separable/non-separable:** field-linear (the question does not arise at this level).
- **Duality:** Euclidean and κ-Galois (0 ≤ κ < e): C^{⊥κ} = {y : Σ xᵢyᵢ^{p^κ} = 0}; h_κ(C) = C ∩ C^{⊥κ}.
- **Hull definition:** intersection with κ-Galois dual (Def. in abstract; GPM setting).
- **Hull generator representation:** Theorem 28 — if H_G is a GPM of the κ-Galois dual of the auxiliary code 𝒬_G, then **H_G·G is a GPM of h_κ(C)** (the paper stresses no such generator matrix was known for MT/linear codes before).
- **Hull dimension formula:** Theorem 25 — dim h_κ(C) = dim C − dim 𝒬_G, computed via determinantal divisors d_i(B_G) of the matrix B_G (Def. 16, Lemma 17); rank machinery in Theorem 8; duality: Theorems 9–10 (dual of Δ_κ-MT is Δ_κ-MT; dual GPM).
- **LCD/self-orthogonality:** Corollary 26 (LCD criterion), Corollary 29 (κ-Galois self-orthogonal/LCD characterizations).
- **Prescribed hull:** — (dimension formula only). **Quantum/EAQECC:** — (no quantum applications).
- **Proof techniques:** modules over PID (F[x]), Hermite normal form, GPM calculus, determinantal divisors; auxiliary QC code 𝒬_G.
- **Limitations:** uniform alphabet = field; codes are F-linear modules; no additive/mixed-alphabet codes; no EAQECC.
- **Potential extension:** GPM/hull theory over non-semisimple or mixed-alphabet bases.
- **Exact overlap with proposal:** **Kills any claim of novelty for "Galois hulls of QT codes over fields"** — QT is covered verbatim as a special case. The non-separable mixed-alphabet part of the proposal is NOT covered.

### 2. Zheng, Kong & Zhang — Hulls of Non-Separable Constacyclic Codes over 𝔽_qℜ … (Entropy 28(9):1028, 2026) [FULL]
- **Code family / structure:** non-separable constacyclic codes over the mixed-alphabet ring 𝔽_qℜ = {(a,d) : a∈𝔽_q, d∈ℜ}, ℜ = 𝔽_q[u₁,u₂,u₃]/⟨uᵢ²=uᵢ, uᵢuⱼ=0⟩; block lengths s, t coprime odd, l = lcm(s,t).
- **Duality:** Euclidean only. **Hull definition:** C ∩ C^{⊥E}.
- **Hull generator representation:** Theorem 7 — generator polynomials of Hull(C), with a **parity-dependent sign** in the non-separable case (the coupling manifests in the formula); Lemmas 8–9 for the components.
- **Hull dimension formula:** Corollary 2 (dimensions of the hulls from the generator degrees).
- **LCD/self-orthogonality:** derivable from generator formula (special cases). **Prescribed hull:** —.
- **Quantum construction:** Construction X (Theorems 8–10); **EAQECC/QECC parameters:** new QECCs claimed not in the online database (tables in paper).
- **Proof techniques:** CRT/structure theory of constacyclic codes over 𝔽_qℜ; generator-polynomial computations; Construction X.
- **Limitations:** index 1; Euclidean (no Hermitian/κ-Galois); coprime odd block-length hypothesis; no QT/QC.
- **Potential extension:** κ-Galois hulls; QT index > 1; non-coprime lengths.
- **Exact overlap:** covers the **index-1 Euclidean non-separable mixed-alphabet hull + quantum** corner of the proposal. Any proposed theorem for constacyclic non-separable mixed-alphabet **Euclidean** hulls is already here.

### 3. Shukla, Pandey, Mishra, Pathak & Upadhyay — Hulls of ℤ_pℤ_p[v]-cyclic codes and construction of EAQECCs (AMC 20 (2026) 209–238) [PARTIAL]
- **Structure:** cyclic over ℤ_pℤ_p[v] (v²=v); separable (SCC) and non-separable (NSCC, coprime odd block lengths) cases.
- **Duality:** Euclidean. **Hull generators/dimension:** yes — generator polynomials; dimensions via combinatorial generating functions; enumeration with hulls of fixed dimension (both SCC and NSCC).
- **Quantum/EAQECC:** EAQECCs from NSCC hulls over ℤ₂ℤ₂[v], claimed improved parameters.
- **Limitations:** index 1, Euclidean; coprime odd lengths; special alphabet ℤ_pℤ_p[v].
- **Exact overlap:** second independent coverage of **index-1 Euclidean non-separable mixed-alphabet hull + EAQECC**. Includes enumeration with prescribed hull dimension — partially pre-empts "prescribed hull" claims at index 1.

### 4. Gao, Wu & Fu — Hulls of double cyclic codes (FFA 88:102189, 2023) [PARTIAL]
- **Structure:** double cyclic (index 2) over ℤ₂ (i.e., ℤ₂×ℤ₂-blocks); separable and non-separable (coprime lengths).
- **Hull formula:** Theorem 3.1 (separable): Hull(C) = ⟨(lcm(b,b̄)|0), (0|lcm(a,ā))⟩; non-separable case handled under coprime block lengths.
- **Quantum/EAQECC:** EAQECC applications. **Limitations:** Euclidean, index 2, ℤ₂, coprime lengths.
- **Exact overlap:** covers the **index-2 Euclidean ℤ₂×ℤ₂ non-separable hull + EAQECC** corner. Proposal must go beyond: index ℓ ≥ 3 or QT-twist, Galois duality, more general alphabets.

### 5. Shukla et al. — Euclidean Hulls of Double Cyclic Codes of Arbitrary Block Lengths (arXiv:2611.13481, 2026) [PARTIAL]
- Removes Gao et al.'s coprimality restriction; LCD conditions (Thm 3.6 per indexed text). Euclidean, ℤ₂, index 2.
- **Exact overlap:** closes the non-coprime Euclidean index-2 case. Any proposed "arbitrary block lengths, double cyclic, Euclidean" result is pre-empted.

### 6. Li & Mi — Hulls of ℤ₄-double cyclic codes (Comput. Appl. Math. 44:423, 2025) [BIB]
- ℤ₄-double cyclic hulls. Content unaudited. Must be read before claiming novelty for ℤ₄-based index-2 hulls.

### 7. Cao — MDS Codes With Galois Hulls of Arbitrary Dimensions … (IEEE TIT 67(12):7964–7984, 2021) [FULL-adjacent]
- **Structure:** (extended) GRS/MDS over 𝔽_q. **Duality:** ℓ-Galois.
- **Hull representation:** membership criterion for codewords of GRS in the ℓ-Galois dual (norm mapping, cyclic subgroups, coset decomposition, additive subgroups).
- **Prescribed hull:** **yes — arbitrary hull dimensions** for eleven families of MDS codes. **EAQECC:** [[n,k,d;c]]_q with 2d = n−k+2+c (MDS EAQECCs).
- **Exact overlap:** pre-empts "prescribed Galois hull dimensions + EAQECC" for MDS/GRS over fields. Proposal cannot claim prescribed-hull novelty for field MDS codes.

### 8. Debnath, Islam, Yadav & Prakash — Study of Small Galois Hull Dimensions of Constacyclic Codes (AMC 2026, DOI 10.3934/amc.2025054) [PARTIAL]
- Hull dim ∈ {1,2} conditions for constacyclic codes (Galois); EAQECC tables.
- **Exact overlap:** small prescribed Galois hulls at index 1 over fields.

### 9. Galois hulls of constacyclic codes over affine algebra rings (Discrete Math. 349, Feb 2026) [PARTIAL]
- κ-Galois dual/hull generators, dimension formula, LCD, EAQECC over serial affine-algebra rings.
- **Exact overlap:** Galois hull theory at index 1 over non-field (serial) rings — an important near-miss: shows ring-valued Galois hulls are being actively developed, but constacyclic + serial ring, not mixed-alphabet non-separable QT.

### 10. Zhang, Zheng et al. — Quantum Codes from Galois Hulls of Constacyclic Codes over Finite Non-Chain Ring (Entropy 28(4):407, 2026) [PARTIAL]
- l-Galois hull dimensions + Galois Construction X + QMDS over a non-chain ring. Index 1.

### 11–12. Bajalan et al. 2023 (FFA 85:102125) / Jose–Sharma 2024 (arXiv:2412.09937)
- **Duality:** h-Galois / Galois + Hermitian over mixed-alphabet additive groups.
- **Hull:** only the LCD point (hull = 0) is characterized (GGT invertibility; weakly-free; component codes); no hull dimension formulas, no hull generators, no EAQECC.
- **Exact overlap:** they fix the Galois-duality formalism for mixed-alphabet additive codes — the proposal's dual characterization (Novelty Gate item A) must build on, and cite, this; a "new duality definition" claim would be wrong. Hull structure beyond LCD remains open here.

### 13. Prakash, Patel & Islam — Quantum codes from skew cyclic codes over mixed alphabets (Comput. Appl. Math. 44:384, 2025) [PARTIAL]
- Skew cyclic over mixed alphabets; dual-containing + Gray map + CSS quantum codes. No hull dimension formulas; no Galois hulls.
- **Exact overlap:** quantum codes from mixed-alphabet skew-cyclic (dual-containing) exist; proposal must deliver hull-level results, not just CSS from dual-containing codes.

### 14. Ezerman, Grassl, Ling, Özbudak & Özkaya — Characterization of Nearly Self-Orthogonal QT Codes and Related Quantum Codes (IEEE TIT 71(1):499–517, 2025) [FULL]
- **Structure:** QT over fields; λ-QT via CRT constituents (IV.7, Prop IV.1, Thm IV.2: Hermitian self-orthogonality via constituents).
- **Duality:** Hermitian, symplectic, trace-symplectic. **Hull:** nearly self-orthogonal (hull dim h = k−e).
- **Quantum:** Construction X; Theorem III.4 symplectic [[n+e, n−k+e, d]]_q with c = e (recorded from full text).
- **Exact overlap:** **QT + Hermitian/symplectic hull design + quantum Construction X over fields is done.** Proposal cannot claim QT quantum constructions over fields. Note: this paper does *EAQECC-style* parameters c = e and stabilizer constructions, not κ-Galois hull GPMs (that is Taki Eldin–Solé).

### 15–16. Hu–Liu 2025 / Liu–Liu 2026
- Euclidean sums/hulls of cyclic/constacyclic codes over 𝔽₂×(𝔽₂+v𝔽₂) / 𝔽_q×(𝔽_q+v𝔽_q); CSS/Construction X; EAQEC. Index 1, Euclidean, separable.
- **Exact overlap:** index-1 Euclidean mixed-alphabet sums/hulls + quantum done for these alphabets.

### 17–18. Guenda–Jitman–Gulliver 2018 / Galindo–Hernando–Matsumoto–Ruano 2019
- The EAQECC-from-hull parameter chain: [[n, k−h, d; n−k−h]]_q, [[n, n−k−h, d^⊥; k−h]]_q (GJG Cor 3.2); c = rank(HHᵀ/†) = n−k−h (GHMR + GJG Prop 3.1).
- **Exact overlap:** any "EAQECC construction from hull dimensions" in the proposal is **routine** once the hull dimension h is known — unless the mixed-alphabet setting changes the formula (additive codes → binary images), which is a real caveat (see MATHEMATICAL_FEASIBILITY.md Q9).

### 19. Fan–Liu 2019 / Khan–Hossain–Islam 2026
- Asymptotic goodness of ℤ₂ℤ₄-additive cyclic/QC and ℤ₄-double QC codes. No hulls. Useful only for an asymptotic/quality argument in the proposal.

## Does one paper already imply another proposed result as a special case?

1. **"Galois hull GPM + dimension for QT over fields"** — implied verbatim by Taki Eldin–Solé (QT ⊂ MT). **Do not propose.**
2. **"EAQECC from hull dimension"** — implied by GJG Cor 3.2 + GHMR once h is known. The only novelty can be in computing h and in additive/Gray-map subtleties.
3. **"Non-separable mixed-alphabet Euclidean hulls at index 1"** — covered by Zheng–Kong–Zhang and Shukla et al. **Do not propose.**
4. **"Non-separable Euclidean hulls at index 2 over ℤ₂-blocks, arbitrary lengths"** — covered by Shukla et al. 2026. **Do not propose.**
5. **"Prescribed Galois hull dimensions for MDS/GRS"** — covered by Cao 2021. **Do not propose.**
6. **"QT quantum codes over fields (Hermitian/symplectic, Construction X)"** — covered by Ezerman et al. 2025. **Do not propose.**
7. **"κ-Galois hull structure of non-separable mixed-alphabet QT codes (index ℓ ≥ 2) + EAQECC"** — **not implied by any audited paper.** The four ingredients (non-separable coupling, mixed alphabet, QT index > 1, κ-Galois) are each covered somewhere, but never in combination. This is the only surviving formulation (see RESEARCH_GAP_ANALYSIS.md).

---

# PHASE 0B UPDATE (2026-12-22) — comparison extended

(Prior content preserved. Cards for records upgraded/new in Phase 0B.)

### 21. Shukla, Pandey, Mishra, Pathak, Upadhyay — Euclidean Hulls of Double Cyclic Codes of Arbitrary Block Lengths (arXiv:2611.13481v2, Nov 2026) — upgraded to [FULL]
- **Structure:** ℤ₂-double cyclic = ℤ₂[x]-submodule of ℤ₂[x]/⟨x^r−1⟩×ℤ₂[x]/⟨x^s−1⟩ (diagonal x-action; simultaneous block shift). Separable ⟺ C = C_R×C_S ⟺ normal form l = 0 (Cor 2.4).
- **Hull representation:** Thm 3.3 — Hull(C) = ⟨(B|0),(L|A)⟩ with B = lcm(b,b̄), A = k̃·A₀ (A₀ = lcm(a,ā), k̃ = G/gcd(G,E)), L via Bézout coefficients; **dim = r+s−deg B−deg A**; arbitrary block lengths (Gao's coprime case recovered: Cor 3.5 = Gao Thm 3.1).
- **LCD:** Thm 3.6 — gcd(g*_{b,l}, (x^r−1)/b) = 1 and G/gcd(G,E) = (x^s−1)/A₀. Cor 3.7 — non-separable coprime-odd ⇒ **never LCD**.
- **Dual:** Thm 2.5 (= Gao): b̄ = (x^r−1)/g*_{b,l}, ā = (x^s−1)/(a*D*), l̄ = ((x^r−1)/b*)·λ(x), λ(x) ≡ x^{m−deg a+deg l}(l̃*)^{−1} mod D*.
- **Overlap with proposal:** closes the **Euclidean ℤ₂ index-2 arbitrary-length** corner completely. No Galois, no QT, no mixed alphabet beyond ℤ₂. Our CT1 must reduce to this Thm 3.3 at κ = 0, 𝔄 → ℤ₂.

### 22. Shao, Gao, Mi, Shao — Galois duals of 1-generator quasi-twisted codes and their applications in quantum codes construction (Quantum Inf. Process. 25(1):14, 2026) — NEW [PARTIAL]
- k-Galois duals of **1-generator QT codes over fields** (generating sets under restrictions); Galois self-orthogonal/self-dual criteria; asymptotic goodness; quantum codes from Galois self-orthogonal QT.
- **Overlap:** field axis — together with Taki Eldin–Solé this **fully covers** "Galois duals/hulls of QT over fields + quantum". Not mixed-alphabet; not non-separable; 1-generator only.

### 23. Abdukhalikov, Verma — Quasi-twisted codes and their connection with additive constacyclic codes over finite fields (arXiv:2603.06309, 2026) — NEW [PARTIAL]
- 1–1 correspondence: λ-QT codes of length lm, index l over 𝔽_q ↔ additive constacyclic codes of length m over 𝔽_{q^l}; trace inner products ↔ Euclidean/symplectic duals (basis-dependent); duals of additive constacyclic codes under trace products; index-2 QT Euclidean/Hermitian/symplectic duals; self-orthogonality conditions.
- **Overlap:** supplies the duality-compatible conversion machinery (Task 3 P5) for the proposal; additive codes over **extension fields**, not true mixed alphabets (ℤ₂ℤ₄, 𝔽_q×(𝔽_q+v𝔽_q)) and not non-separable in the Gao sense.

### 24. Shukla, Pathak, Pandey, Mishra, Upadhyay — On the hulls of ℤ₂ℤ₄-additive cyclic codes (Discrete Math. 349 (2026) 115215) — NEW [BIB]
- Euclidean hulls of ℤ₂ℤ₄-additive cyclic codes (index 1). Closes the ℤ₂ℤ₄ index-1 Euclidean corner.

### 25. Li, Hou, Gao, Ma, Mi — Hulls of ℤ₄-double cyclic codes (Comput. Appl. Math. 44, art. 423, 2025) — upgraded authorship; [PARTIAL — paywall]
- ℤ₄-double cyclic Euclidean hulls (index 2). **No κ-Galois content possible** (Frobenius x↦x^{p^κ} is trivial/not additive on ℤ₄) — formal obstruction, see MATHEMATICAL_FEASIBILITY.md addendum.

## Revised implication analysis (supersedes nothing; extends point 7)
8. **"Galois duals/hulls of QT over fields + quantum applications"** — now covered by Shao–Gao–Mi–Shao (1-generator) + Taki Eldin–Solé (all MT) + Ezerman et al. (quantum). **Do not propose.**
9. **"κ-Galois hulls of non-separable mixed-alphabet QT codes"** — remains **not implied** by any audited paper (28+ records). Surviving formulation locked in PHASE_0B_CLEARANCE_REPORT.md §6.3.

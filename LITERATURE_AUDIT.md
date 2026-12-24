# Phase 0.1–0.2 — Literature Audit

**Proposed direction:** *Galois Hull Structure and EAQECC Constructions from Non-Separable Mixed-Alphabet Quasi-Twisted Codes*
**Audit date:** 2026-12-22
**Auditor method:** web-index searching (Google-style search, arXiv, publisher/PMC pages, DOI lookups) with full-text page retrieval where legally accessible (arXiv HTML, MDPI/PMC open access). zbMATH and MathSciNet were not directly accessible in this environment; Crossref-style metadata was verified through publisher and indexing pages.

## Audit-status legend

- **[FULL]** — full text retrieved and theorem-level content recorded (Theorem numbers, hypotheses).
- **[PARTIAL]** — abstract and/or substantial indexed snippets reviewed; theorem numbers recorded only where seen in snippets; full text NOT read line-by-line.
- **[BIB]** — bibliographic record verified only (title/authors/year/venue/DOI); mathematical content not audited.

No theorem statements below are reconstructed from titles alone. Where a statement is recorded, the source of the record is indicated.

---

## 1. Mixed-alphabet cyclic and constacyclic codes

| Paper | Status | Notes |
|---|---|---|
| Zheng, Kong, Zhang — *Hulls of Non-Separable Constacyclic Codes over 𝔽_qℜ and Their Applications in Constructing New QECCs*, Entropy 28(9):1028, 2026, DOI 10.3390/e28091028 (PMID 42793940, PMCID PMC13604992) | [FULL] | ℜ = 𝔽_q[u₁,u₂,u₃]/⟨uᵢ²=uᵢ, uᵢuⱼ=0⟩; mixed-alphabet ring 𝔽_qℜ = {(a,d) : a∈𝔽_q, d∈ℜ}. Non-separable constacyclic codes with two block lengths s,t (assumed coprime odd) and l = lcm(s,t). Theorem 7: hull generator polynomials with **parity-dependent sign**; Lemmas 8–9; Corollary 2: hull dimension; Theorems 8–10: Construction X QECCs (Euclidean hull), new parameters claimed vs. online database. |
| Shukla, Pandey, Mishra, Pathak, Upadhyay — *Hulls of ℤ_pℤ_p[v]-cyclic codes and construction of EAQECCs*, Adv. Math. Commun. 20 (2026), 209–238, DOI 10.3934/amc.2025037 | [PARTIAL] | v²=v. Separable cyclic codes (SCCs): hull generator polynomials; dimensions via generating functions; enumeration with hulls of fixed dimension. Non-separable cyclic codes (NSCCs) over ℤ₂ℤ₂[v] with **coprime odd block lengths**: hull generators + dimensions; enumeration. EAQECCs constructed from NSCC hulls (improved parameters claimed). Euclidean only. |
| Hu, Liu — *New QEC and EAQEC codes from Euclidean sums and hulls of cyclic codes over 𝔽₂×(𝔽₂+v𝔽₂)*, Quantum Inf. Process. 24(6):179, 2025, DOI 10.1007/s11128-025-04795-6 | [PARTIAL] | Euclidean sums/hulls, cyclic (index 1), CSS/Construction X, matrix-product LCD EAQEC constructions. |
| Liu, Liu — *(1,1−2v)-constacyclic codes over 𝔽_q×(𝔽_q+v𝔽_q)*, Quantum Inf. Process. 25(8):270, 2026, DOI 10.1007/s11128-026-05298-8 | [PARTIAL] | Structure/duals, Euclidean hulls and sums, Construction X. Index 1. |
| *Hulls and sums of separable constacyclic codes over 𝔽_q×(𝔽_q+v𝔽_q) and new quantum codes* (2026, preprint indexed as 2606.22069) | [BIB] | Near-miss: **separable** constacyclic (index 1), Euclidean hulls/sums, quantum applications. Located Jun 2026. |
| Pathak, Sharma — *On the hulls of cyclic codes of oddly even length over ℤ₄*, Discrete Math. (2023/24), DOI 10.1016/j.disc.2023.113796 | [PARTIAL] | Hulls of cyclic codes of length 2n over ℤ₄; bounds on maximal hull dimension; EAQECC over ℤ₄ via Sidana–Kashyap. |
| Pandey, Pathak, Shukla et al. — *A study of QECCs and EAQECCs construction from cyclic codes over the ring 𝔽_q+v₁𝔽_q+…+v_s𝔽_q*, Quantum Inf. Process. 23(2):31, 2024 | [BIB] | Index-1 mixed-alphabet quantum constructions. |

## 2. Mixed-alphabet quasi-cyclic and quasi-twisted codes

| Paper | Status | Notes |
|---|---|---|
| Khan, Hossain, Islam — *Asymptotically good mixed-alphabet quasi-cyclic codes*, Comput. Appl. Math. (Jun 2026), DOI 10.1007/s40314-026-03832-z | [PARTIAL] | ℤ₂ℤ₄-additive QC and ℤ₄-double QC codes; asymptotic goodness (positive rate and relative distance). No hull theory. |
| Fan, Liu — *Asymptotically good ℤ₂ℤ₄-additive cyclic codes* (arXiv:1911.09350, 2019) | [BIB] | ℤ₂ℤ₄-additive cyclic asymptotic goodness (rate 1/3 family per abstract index). |
| Bajalan, Tabue, Kabore, Martínez-Moro — *Galois LCD codes over mixed alphabets* / finite-field-and-applications treatment, Finite Fields Appl. 85:102125, 2023, DOI 10.1016/j.ffa.2022.102125 (arXiv:2202.02843) | [FULL-adjacent] | h-Galois **LCD** characterization for mixed-alphabet additive codes; weakly-free codes; generalized generator tensor (GGT) invertibility criterion. LCD (= hull 0) only; no general hull-dimension formulas; no EAQECC. |
| Jose, Sharma — *Galois LCD and LCP codes over mixed alphabets* (arXiv:2412.09937, Dec 2024) | [PARTIAL] | Component-code characterization and enumeration of Galois LCD/LCP for ℤ₄ℤ₂, ℤ₉ℤ₃, and Hermitian case over 𝔽₄[u]/⟨u²⟩. No QT; no hull generators beyond the LCD case. |
| Generalized quasi-cyclic decompositions over ℤ₂ℤ₄ (e.g. arXiv:1702.00153 and related HAL reports) | [PARTIAL] | GQC as mixed-alphabet codes; CRT-style decomposition; LCD/self-dual criteria. Supports feasibility of QC/QT decomposition over additive alphabets. |

## 3. Non-separable mixed-alphabet codes

| Paper | Status | Notes |
|---|---|---|
| Gao, Wu, Fu — *Hulls of double cyclic codes*, Finite Fields Appl. 88:102189, 2023, DOI 10.1016/j.ffa.2023.102189 | [PARTIAL] | Double cyclic (index 2) over ℤ₂×ℤ₂. Separable case Theorem 3.1: Hull(C) = ⟨(lcm(b,b̄)|0), (0|lcm(a,ā))⟩; non-separable case with **coprime** block lengths; EAQECC applications. Euclidean. |
| Shukla et al. — *Euclidean Hulls of Double Cyclic Codes of Arbitrary Block Lengths* (arXiv:2611.13481, 2026) | [PARTIAL] | Resolves the non-coprime-length open problem of Gao–Wu–Fu; LCD conditions (Theorem 3.6 per indexed text). Euclidean over ℤ₂. |
| Li, …, Mi — *Hulls of ℤ₄-double cyclic codes*, Comput. Appl. Math. 44:423, 2025 | [BIB] | ℤ₄ double-cyclic (index 2) hulls. Located via reference lists. |
| Zheng, Kong, Zhang (Entropy 2026, above) | [FULL] | Non-separable constacyclic over 𝔽_qℜ (block lengths s,t). |
| Shukla et al. (AMC 2026, above) | [PARTIAL] | Non-separable cyclic over ℤ₂ℤ₂[v] (coprime odd block lengths). |

## 4. Multi-twisted codes and algebraic representation

| Paper | Status | Notes |
|---|---|---|
| Taki Eldin, Solé — *Generator polynomial matrices of the Galois hulls of multi-twisted codes*, Finite Fields Appl. 109:102712, 2026, DOI 10.1016/j.ffa.2025.102712 (arXiv:2305.15237) | [FULL] | Central reference. MT codes over 𝔽_{p^e} as modules over a PID; GPM G with AG = diag structure; Hermite normal form. Explicitly states cyclic, constacyclic, QC, GQC and **QT are special cases of MT codes**, so equivalent hull results hold for all of them over fields. |

## 5. Euclidean, Hermitian and k-Galois duality

- Euclidean/Hermitian duals and hulls: standard; used in all papers above.
- κ-Galois dual C^{⊥κ} = {y : Σᵢ xᵢ yᵢ^{p^κ} = 0}, 0 ≤ κ < e over 𝔽_{p^e}: Taki Eldin–Solé [FULL] (Definition + Theorem 9/10 for MT codes); Cao (IEEE TIT 2021) [FULL-adjacent] for GRS/MDS; Debnath et al. and the affine-algebra-ring paper below for constacyclic over rings.
- Mixed-alphabet Galois duality (additive codes with component-wise Frobenius): Bajalan et al. 2023 [FULL-adjacent], Jose–Sharma 2024 [PARTIAL]. Both treat the **LCD** point of the hull spectrum.

## 6. Galois hulls of cyclic / constacyclic / QC / QT / MT codes

| Paper | Status | Notes |
|---|---|---|
| Taki Eldin–Solé (FFA 109:102712, 2026) | [FULL] | κ-Galois hulls of **all** MT-family codes over fields: hull GPM (Thm 28), dimension via determinantal divisors of B_G (Thm 25), LCD (Cor 26), self-orthogonality/LCD criteria (Cor 29). This **already implies** field-QT Galois hull theory. |
| Cao, Meng — *MDS Codes With Galois Hulls of Arbitrary Dimensions and the Related Entanglement-Assisted Quantum Error Correction*, IEEE Trans. Inf. Theory 67(12):7964–7984, 2021, DOI 10.1109/TIT.2021.3117562 | [FULL-adjacent] | ℓ-Galois hull membership criterion for (extended) GRS codes; eleven families of MDS codes with ℓ-Galois hulls of **arbitrary prescribed dimensions**; EAQECCs [[n,k,d;c]]_q with 2d = n−k+2+c. Field case. |
| Debnath, Islam, Yadav, Prakash — *Study of Small Galois Hull Dimensions of Constacyclic Codes*, Adv. Math. Commun. (2026), DOI 10.3934/amc.2025054 | [PARTIAL] | Hull dimensions 1 and 2 conditions for constacyclic codes; EAQECC tables. |
| *Galois hulls of constacyclic codes over affine algebra rings*, Discrete Math. 349 (Feb 2026), S0012365X25003589 | [PARTIAL] | κ-Galois dual/hull generators, dimension formula, LCD, EAQECC over affine algebra (serial) rings. |
| Zhang, Zheng et al. — *Quantum Codes from Galois Hulls of Constacyclic Codes over Finite Non-Chain Ring*, Entropy 28(4):407, 2026 (PMCID PMC13115228) | [PARTIAL] | l-Galois hull dimensions, Galois Construction X, QMDS/QECC. Same research group as the 𝔽_qℜ paper. |
| Gabidulin-code Galois hulls (ResearchGate-indexed, 2022) | [PARTIAL] | e-Galois hull dimensions of Gabidulin codes; LCD/self-dual criteria; EAQECCs. Rank-metric side-line. |

## 7. Hull generator matrices and exact hull-dimension formulas

- **Fields, MT/QT (κ-Galois):** Taki Eldin–Solé Thm 25/28 [FULL] — H_G·G is a GPM for h_κ(C); dim via determinantal divisors d_i(B_G).
- **Mixed-alphabet index-1 (Euclidean):** Zheng–Kong–Zhang Thm 7 + Cor 2 [FULL] (parity-dependent sign in non-separable case); Shukla et al. 2026 (ℤ_pℤ_p[v], generators + generating-function dimension) [PARTIAL]; Hu–Liu 2025 [PARTIAL]; Liu–Liu 2026 [PARTIAL].
- **Mixed-alphabet index-2 (Euclidean):** Gao–Wu–Fu Thm 3.1 (separable lcm formula) + non-separable coprime case [PARTIAL]; Shukla et al. arXiv:2611.13481 (arbitrary block lengths) [PARTIAL]; Li–Mi (ℤ₄-double cyclic) [BIB].
- **LCD-only characterizations over mixed alphabets:** Bajalan et al. 2023; Jose–Sharma 2024.

## 8. Prescribed hull dimensions and LCD / self-orthogonal codes

- Cao 2021: arbitrary hull dimensions for MDS/GRS (fields) [FULL-adjacent].
- Debnath et al. 2026: hull dim ∈ {1,2} for constacyclic [PARTIAL].
- Shukla et al. 2026 (ℤ_pℤ_p[v]): enumeration of codes with hulls of fixed dimension, separable + non-separable [PARTIAL].
- LCD criteria: Taki Eldin–Solé Cor 26/29 (fields, κ-Galois) [FULL]; Bajalan et al. 2023 (mixed alphabets, h-Galois) [FULL-adjacent]; Jose–Sharma 2024 [PARTIAL]; Gao–Wu–Fu and Shukla-arbitrary-lengths (double cyclic, Euclidean) [PARTIAL].

## 9. EAQECC constructions from hulls

Background chain (verified):
- Galindo, Hernando, Matsumoto, Ruano — *Entanglement-assisted quantum error-correcting codes over arbitrary finite fields*, Quantum Inf. Process. 18(4):116, 2019, DOI 10.1007/s11128-019-2234-5 (arXiv:1812.05312) [PARTIAL]: an [n,k,d]_q code with parity-check H gives [[n, 2k−n+c, d; c]]_q with c = rank(HHᵀ) (or HH† in the Hermitian case over 𝔽_{q²}→𝔽_q).
- Guenda, Jitman, Gulliver — *Constructions of good entanglement-assisted quantum error correcting codes*, Des. Codes Cryptogr. 86:121–136, 2018, DOI 10.1007/s10623-017-0330-z (arXiv:1606.00134) [FULL-adjacent]: Proposition 3.1 — rank(HHᵀ) = n−k−dim(Hull(C)), rank(GGᵀ) = k−dim(Hull(C)); Corollary 3.2 — EAQECCs **[[n, k−dim Hull(C), d; n−k−dim Hull(C))]]_q** and **[[n, n−k−dim Hull(C), d^⊥; k−dim Hull(C)]]_q**; maximal-entanglement EAQECCs from LCD codes; asymptotically good EAQECCs in odd characteristic.
- Cao 2021: EAQECCs from ℓ-Galois hulls of MDS codes (field) [FULL-adjacent].
- Ezerman, Grassl, Ling, Özbudak, Özkaya — *Characterization of Nearly Self-Orthogonal Quasi-Twisted Codes and Related Quantum Codes*, IEEE Trans. Inf. Theory 71(1):499–517, 2025, DOI 10.1109/TIT.2024.3503420 (arXiv:2405.15057) [FULL]: QT codes as classical ingredients of **Construction X** for quantum codes; nearly self-orthogonal codes; symplectic and trace-symplectic inner products in addition to Hermitian; Theorem III.4 — symplectic construction [[n+e, n−k+e, d]]_q with c = e for an (n,k) code with hull dimension h = k−e (statement as recorded from full text); Section IV — λ-QT codes via CRT decomposition (IV.7), Proposition IV.1, Theorem IV.2 — Hermitian self-orthogonality criterion of λ-QT codes via constituents.
- Zheng–Kong–Zhang Thms 8–10: Construction X QECCs from non-separable constacyclic hulls over 𝔽_qℜ [FULL].
- Shukla et al. 2026: EAQECCs from non-separable ℤ₂ℤ₂[v] cyclic hulls [PARTIAL].
- Hu–Liu 2025; Liu–Liu 2026: QEC/EAQEC from Euclidean sums/hulls [PARTIAL].

## 10. Mixed-alphabet quantum code constructions

- Prakash, Patel, Islam — *Quantum codes from skew cyclic codes over mixed alphabets*, Comput. Appl. Math. 44:384, 2025, DOI 10.1007/s40314-025-03349-x [PARTIAL]: skew cyclic over 𝔽_qℜ-type mixed alphabets; dual-containing conditions; Gray map; CSS quantum codes. **Not** Galois hull dimension theory.
- Zheng–Kong–Zhang 2026 (Construction X) [FULL]; Hu–Liu 2025 [PARTIAL]; Liu–Liu 2026 [PARTIAL]; Pandey–Pathak–Shukla 2024 [BIB]; Prakash–Patel–Islam 2025 [PARTIAL].
- Sidana–Kashyap (EAQECC over ℤ₄ from hulls, cited in Pathak–Sharma) [BIB].

## 11. Critical papers named in the assignment (Phase 0.2)

1. *Galois hulls of mixed-alphabet cyclic codes + EAQECC* — **no direct hit found** across all searches (see RESEARCH_GAP_ANALYSIS.md). The closest are Euclidean-hull mixed-alphabet papers and κ-Galois-hull field papers; the intersection is unlocated, not proven absent.
2. Taki Eldin–Solé, FFA 109:102712 (2026) — **verified** (title, authors Ramy F. Taki Eldin & Patrick Solé, journal, DOI, full content). QT = special case, explicitly stated in the paper.
3. Zheng–Kong–Zhang, Entropy 28(9):1028 (2026) — **verified** (full text; Theorem 7, Corollary 2, Theorems 8–10).
4. *Study of Small Galois Hull Dimensions of Constacyclic Codes* (Debnath–Islam–Yadav–Prakash, AMC, DOI 10.3934/amc.2025054) — **verified bibliographically** [PARTIAL content].
5. *Asymptotically Good Mixed-Alphabet Quasi-Cyclic Codes* (Khan–Hossain–Islam, DOI 10.1007/s40314-026-03832-z) — **verified bibliographically** [PARTIAL content].
6. *Quantum Codes from Skew Cyclic Codes over Mixed Alphabets* (Prakash–Patel–Islam, Comput. Appl. Math. 44:384, 2025) — **verified bibliographically** [PARTIAL content].
7. *Existing work on quasi-twisted codes, hull dimensions and EAQECCs* — Taki Eldin–Solé (hull dimensions, fields) [FULL]; Ezerman–Grassl–Ling–Özbudak–Özkaya (QT + Construction X quantum codes) [FULL]; plus the constacyclic/small-hull Galois papers above.

## Coverage limitations (honest record)

1. zbMATH / MathSciNet not accessible from the audit environment; MathSciNet-only records could be missed.
2. Several 2025–2026 papers are [PARTIAL] or [BIB]; theorem numbering for those is recorded only where seen in indexed snippets. Full-text verification of Gao–Wu–Fu, Shukla-arbitrary-lengths, Khan–Hossain, Prakash et al., Hu–Liu, Liu–Liu, Li–Mi is a required next step before any novelty claim is finalized.
3. Full-text fetches were performed for: MDPI/PMC Entropy 28(9):1028; arXiv:2305.15237 (HTML); arXiv:2405.15057 (HTML); snippets of arXiv:1606.00134 and Cao (TIT 2021).
4. No paper located in this audit directly treats **non-separable mixed-alphabet quasi-twisted codes with κ-Galois hulls** (any index > 1 combined with mixed alphabet + Galois duality). This is the candidate gap, to be stress-tested in RESEARCH_GAP_ANALYSIS.md and NOVELTY_GATE.md.

---

# PHASE 0B UPDATE (2026-12-22) — audit completion addendum

(Original audit above preserved unchanged. Full details in PHASE_0B_CLEARANCE_REPORT.md.)

## Audit-level upgrades
- **Shukla et al., arXiv:2611.13481** → **[FULL]** (all sections read via arXiv HTML v2): Def. 2.2 (double cyclic = ℤ₂[x]-submodule of ℤ₂[x]/⟨x^r−1⟩×ℤ₂[x]/⟨x^s−1⟩; **simultaneous** shift; separable ⟺ C = C_R×C_S); Thm 2.3 (normal form ⟨(b|0),(l|a)⟩, admissibility b | ((x^s−1)/a)l, dim = r+s−deg b−deg a); Cor 2.4 (separable ⟺ l = 0); Thm 2.5 (= Gao–Wu–Fu dual formulas); Prop 3.1; Lemma 3.2 (lifting k·E ≡ 0 mod G); **Thm 3.3** (Hull = ⟨(B|0),(L|A)⟩, B = lcm(b,b̄), A = k̃A₀, L explicit, dim = r+s−deg B−deg A, arbitrary block lengths); Thm 3.4 (hull separable criterion); Cor 3.5 (= Gao Thm 3.1); **Thm 3.6** (LCD ⟺ gcd(g*_{b,l},(x^r−1)/b)=1 and G/gcd(G,E) = (x^s−1)/A₀); **Cor 3.7** (non-separable coprime-odd double cyclic codes are never LCD).
- **Shukla et al., AMC 20 (2026) 209–238** → **[FULL-adjacent]** (open HTML: intro, contributions, Table 1, references): SCC/NSCC hull generators over ℤ_pℤ_p[v]; NSCC restricted to coprime odd block lengths over ℤ₂ℤ₂[v]; dimensions via generating functions; enumeration with fixed hull dimension; EAQECCs from NSCC hulls. Euclidean only.
- **Gao, Wu, Fu 2023** → [PARTIAL→strong]: Thm 3.1 verbatim (publisher); their Thms 2.5/3.1/4.7 and normal-form conventions fully known via arXiv:2611.13481's restatement. Euclidean, ℤ₂, coprime-odd non-separable.
- **Khan, Hossain, Islam 2026** → [PARTIAL]: full abstract (Springer paywall): ℤ₂ℤ₄-additive QC index (l₁,l₂) and ℤ₄-double QC, generator matrices, asymptotic goodness (entropy conditions; rates → 1/(l₁+2l₂) resp. 1/(l₁m₁+l₂m₂)). No hulls/Galois/quantum.
- **Prakash, Patel, Islam 2025** → [PARTIAL]: full abstract: 𝔽_qℜ-skew cyclic (ℜ = 𝔽_q+u𝔽_q), non-degenerate inner product, dual-containing + Gray map + CSS quantum codes. Author correction: **Shikha Patel**. No hull formulas/Galois.
- **Li, Hou, Gao, Ma, Mi 2025** (*Hulls of ℤ₄-double cyclic codes*, Comput. Appl. Math. 44, art. 423) → [PARTIAL — paywall]; full author list recovered from arXiv:2611.13481 bib. Scope: ℤ₄-double cyclic Euclidean hulls. κ-Galois content impossible (Frobenius trivial on ℤ₄).

## New records from the 2025–2026 sweep
1. Shao, Gao, Mi, Shao, *Galois duals of 1-generator quasi-twisted codes and their applications in quantum codes construction*, Quantum Inf. Process. 25(1):14 (2026), DOI 10.1007/s11128-025-05035-7 [PARTIAL] — k-Galois duals of 1-generator QT **over fields**; Galois self-orthogonal/self-dual criteria; asymptotic goodness; quantum codes. Field axis now fully covered.
2. Abdukhalikov, Verma, *Quasi-twisted codes and their connection with additive constacyclic codes over finite fields*, arXiv:2603.06309 (2026) [PARTIAL] — QT ↔ additive constacyclic (𝔽_{q^l}) correspondence; trace pairings ↔ Euclidean/symplectic duals. Key tool for duality compatibility.
3. Shukla, Pathak, Pandey, Mishra, Upadhyay, *On the hulls of ℤ₂ℤ₄-additive cyclic codes*, Discrete Math. 349 (2026) 115215, DOI 10.1016/j.disc.2026.115215 [BIB].
4. Debnath, Prakash, *Hulls of separable double cyclic codes over ℤ_{p²}*, Comput. Appl. Math. 44 (2025) [BIB].
5. Luo, Cao, Chen, *MDS codes with hulls of arbitrary dimensions and their quantum error correction*, IEEE TIT 65 (2019) 2944–2952 [BIB].
6. Taki Eldin et al., *Characterizing a Generator Polynomial Matrix for the Dual of a Multi-Twisted Code* (2024) [PARTIAL-abstract] — left/right Galois duals of MT codes; GPM for duals and intersections.
7. *Λ-multi-twisted codes* (2024–25) [PARTIAL-abstract] — normalized generating sets; Galois duals of Λ-MT over 𝔽_q.
8. Wan, Zhu, *Galois self-orthogonal MDS codes with larger dimensions*, FFA 108 (2025) [BIB]; Liu, Li, Shi, AMC 19(2) (2025) 588–603 [BIB].
One citing snippet ("most Gray-map quantum codes can be obtained more directly from cyclic codes over 𝔽_q") remains **unidentified** — do not cite.

## Database search log (Task 1.5)
- zbMATH Open **searched** 2026-12-22 (`"Galois hull" "quasi-twisted"`): sole hit Taki Eldin–Solé (Zbl 1576.94064). No gap-closing record.
- MathSciNet **NOT accessed** (subscription unavailable). No completed-search claim is made; unresolved.

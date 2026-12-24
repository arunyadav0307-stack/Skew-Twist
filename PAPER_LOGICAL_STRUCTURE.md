# PAPER_LOGICAL_STRUCTURE

**Phase 2E deliverable — the logical structure of the paper: eleven content items that make the paper read as ONE connected contribution.** Date 2026-12-22. Branch `arena/acd50401-skew-twist`. This is a structural specification, not the manuscript. Statements and proofs are cited from `MAIN_THEOREMS_DRAFT.md` (the consolidated theorem package); section numbers refer to the seven-section structure of `PAPER_DEVELOPMENT_ROADMAP.md` §8.

**The single thread, in one paragraph.** Hulls of linear codes control LCD structure and, through the coupling defect, the entanglement consumed by entanglement-assisted quantum codes; the source paper of this project's extension (Yadav–Soni–Gupta–Pruthi, elsarticle for *Finite Fields and Their Applications*) enumerated such hulls for simple-root constacyclic codes over square-free affine algebras and named, in its own conclusion, the broader non-reduced non-chain alphabets as the open direction. The present paper answers that direction for one concrete non-reduced mixed alphabet 𝔄 = 𝔽_q × (𝔽_q + v𝔽_q): it fixes the code class and the duality, shows that the naive field-style machinery provably fails over v² = 0, replaces it with the correct three-form coupling structure, derives a complete hull theory in which the coupling term φ₃ governs both the hull and the entanglement, proves a sharp regime dichotomy with counterexamples at its boundary, and certifies the quantum consequence with explicit codes — one of which is a maximally entangled MDS entanglement-assisted code with exact, certified parameters. Each of the eleven items below is one link of this chain.

---

**Item 1 — The problem and the anchor (paper §1, Introduction).**
*Content:* Hull dimensions of linear codes as the common source of LCD structure and of entanglement consumption in EAQECCs (motivation inherited from the source paper's introduction, which motivates hull → ebits via Brun–Devetak–Hsieh and Wilde–Brun without constructing quantum codes). The source paper's two stated limitations (quoted verbatim from its conclusion: repeated-root settings not covered; codes counted as labeled selections rather than equivalence classes) and its closing suggestion ("the analogous enumerators over broader classes of finite non-chain algebras, can be handled in the same way"). The present paper's question: what is the correct hull theory — and its quantum application — over a concrete non-reduced mixed alphabet?
*Source material:* `source_paper/main.tex` (abstract, §1, Conclusions); `PAPER_DEVELOPMENT_ROADMAP.md` §0.
*Connects to:* Item 2 (the alphabet chosen to answer the question).

**Item 2 — The mixed alphabet and the code class (paper §2, Preliminaries).**
*Content:* 𝔄 = 𝔽_q × (𝔽_q + v𝔽_q), v² = 0 — a finite non-chain 𝔽_q-algebra with a local dual-number component; ambient M = 𝔽^n × D^n and the profile map Φ; λ-QT codes as S-submodules of M ≅ S³, S = 𝔽_q[x]/⟨xⁿ − λ⟩, no freeness assumed; separable versus non-separable codes; the κ-Galois pairing and the hull. Proposition R1 (field corner, v = 0) and Proposition R2 (idempotent corner) placed here as the reduction sanity checks of the setup.
*Source:* `MAIN_THEOREMS_DRAFT.md` §1, Theorem A(a), Propositions R1–R2; `PHASE_1A_DEFINITIONS_LOCK.md`.
*Connects to:* Item 3 (why the duality needs care over this alphabet).

**Item 3 — Duality done right: the coupling expansion and the failure of the naive transport (paper §3).**
*Content:* Theorem A(b): the 𝔄-valued pairing vanishes iff the three scalar forms φ₁, φ₂, φ₃ vanish — with the coupling form φ₃ = ⟨x²,y³⟩_σ + ⟨x³,y²⟩_σ present and the ⟨x³,y³⟩ term absent because v² = 0. Theorem A(c): the naive field-style transport of the dual to Φ(C) is false already at n = 1 (explicit counterexample, dimension mismatch 2 ≠ 1). This is the paper's first structural statement: the alphabet forces new duality bookkeeping; the correct intertwinement is of the hull (Theorem B), not of the dual.
*Source:* Theorems A, B of `MAIN_THEOREMS_DRAFT.md`; `HULL_INTERTWINEMENT_LEMMA.md`.
*Connects to:* Item 4 (the hull theory built on the correct expansion).

**Item 4 — Hull = radical; exact dimension; effective generators (paper §3).**
*Content:* Theorem B (h_κ(C) = Φ^{−1}(Rad ΦC), F-linear, totally isotropic) and Theorem C (dim_F h_κ(C) = k − rank_F Γ, basis-free; Φ(h) = {T·B : T·Γ = 0}), valid in every regime with no freeness or coprimality hypothesis; the honesty label that the rank–nullity shape is classical and the content is the coupling-inclusive Γ and the regime-independence.
*Source:* Theorems B, C of `MAIN_THEOREMS_DRAFT.md`.
*Connects to:* Item 5 (what the dimension formula cannot see: the regime structure of the dual itself).

**Item 5 — The main theorem: hull structure in the irreducible regime (paper §4).**
*Content:* Theorem D, the paper's structural centerpiece. Regimes A/B/C by xⁿ − λ. In Regime A (xⁿ − λ irreducible over F, n = 1 included): (a) the dual is a coordinate subspace determined by three projection bits of C alone — hence invariant under T_λ and T_ν; (b) the dichotomy h_κ(C) ∈ {0, V} with h_κ(C) = V ⟺ C = A₀ × V (in particular C separable, non-separable ⟹ h = 0) and bi-invariance of h; the statement needs NO hypothesis relating ν = λ^{−σ^{−1}} and λ. The proof is complete and self-contained (Identity (1) + Lemma (Res) + S a field), with (T2a) recorded as a standing proposition. Proposition R3 (separable corner) placed alongside.
*Source:* Theorem D and Proposition R3 of `MAIN_THEOREMS_DRAFT.md`; confirmation runs `PHASE_2E_REGIMEA_CONFIRMATION_OUTPUT.txt` cited as sanity check only.
*Connects to:* Item 6 (the boundary: what happens when irreducibility fails).

**Item 6 — Sharpness: the boundary is real (paper §4).**
*Content:* Theorem D(c): in Regime B every statement of the dichotomy fails — explicit counterexamples C₁ = v·e₁S (h ∉ {0, V}), C₂ = S(1|ve₁)+S(0|ve₂) (non-separable, h ≠ 0), CE-T0c(a),(b) (each one-sided invariance of h fails); census evidence 80 + 64 violations among 33,856 split-S codes versus 0 among 13,287 Regime-A codes (evidence, not proof). Regime C (p | n) explicitly not claimed, with the char-2 phenomenon CT2-C4 recorded as a boundary marker. This item is what makes Theorem D sharp rather than merely sufficient.
*Source:* Theorem D(c) of `MAIN_THEOREMS_DRAFT.md`; `CT2_COUNTEREXAMPLES_AND_LIMITATIONS.md`; `CT1_REPAIR_REGISTER.md`.
*Connects to:* Item 7 (the criteria the structure theorem yields).

**Item 7 — Criteria: LCD, self-orthogonality, self-duality, and the one-generator closed form (paper §4).**
*Content:* Proposition E: (a)–(c) the Gram criteria (LCD ⟺ rank Γ = k; self-orthogonal ⟺ Γ = 0; self-dual ⟺ Γ = 0 and 2k = 3n) — stated honestly as elementary beyond the setting; (d) the one-generator closed form h = g·W with the coupling congruence, Ann(g) ⊆ W, dim h = dim W − dim Ann(g), LCD ⟺ W = Ann(g) (complete proofs that avoid the withdrawn false Lemma (†)); (e)–(g) the Regime-A corollaries: LCD ⟺ C ≠ A₀ × V, self-orthogonal ⟺ C ∈ {0, V}, no self-dual codes in Regime A (all without ν ≠ λ). The char-2 self-orthogonality phenomenon recorded. Proposition R4 (the LCD point versus the Galois-LCD literature) placed here.
*Source:* Proposition E and Proposition R4 of `MAIN_THEOREMS_DRAFT.md`; `CT2_EXACT_THEOREM_STATEMENTS.md`.
*Connects to:* Item 8 (the quantum meaning of the hull and the coupling).

**Item 8 — Entanglement: the scalar form Ω, the hull separation, and the EA conversion (paper §5).**
*Content:* Theorem F (κ = 0): Ω = φ₁+φ₂+φ₃ is nondegenerate symmetric on F^{3n}; the A-hull sits inside the Ω-radical and the inclusion can be strict — corrected certified example 𝔽₉, n = 1, C = span{(0|1+v)}, h_A = 0 ⊊ rad_Ω = C (the entanglement trap: computing entanglement from the A-hull undercounts ebits). Theorem G (κ = 0): the standard EA-stabilizer conversion applies to E = Φ(C) with every hypothesis verified — c = rank Γ_Ω = k_E − dim h, K = N − 2k_E + c = N − dim W + c, K + c ≤ N, d_Q = min wt(D ∖ E) — labeled throughout as an application of the standard construction, not a new theorem. Singleton provenance stated precisely (regime d_Q ≤ (N+2)/2; GHW 2022 for the general shape).
*Source:* Theorems F, G of `MAIN_THEOREMS_DRAFT.md`; `CT3_QUANTUM_DIMENSION_DERIVATION.md`; `CT3_PARAMETER_CONVENTION_LOCK.md`; `CT3_SINGLETON_CHECK.md`.
*Connects to:* Item 9 (the codes themselves).

**Item 9 — Certified constructions (paper §6).**
*Content:* Example H. Candidate A: 𝔽₉, n = 2, λ = 1, C = g·S with g = (1,1|1,1|1,1) → [[6,5,2;1]]₉, maximally entangled, strictly entanglement-assisted, BDH-saturated in the established regime — an MDS-EAQECC; every printed arithmetic value machine-checked (the S6 correction story told in one sentence as the reason for the print-check discipline). Candidate B: [[6,4,1]]₉ and the proved pure-v family statement d_Q = 1 — the certified distance trap (classical distance ≠ quantum distance; no Gray-map inference). The strictness family (9 distinct one-dimensional codes, 72 generator vectors — precision correction S9; `verify_all.py` section D3). Reproducibility statement (one consolidated script planned; existing harnesses listed).
*Source:* Example H of `MAIN_THEOREMS_DRAFT.md`; `CT3_CANDIDATE_CONSTRUCTIONS.md` (S6-corrected); `CT3_PHASE2C_REAUDIT.py` (5/5); `PHASE_2D_TARGETED_CHECK.py`.
*Connects to:* Item 10 (positioning against the literature and the source paper).

**Item 10 — Position: reductions, extension, and novelty, stated with caution (paper §1/§2 and a closing comparison paragraph).**
*Content:* The four reduction propositions R1–R4 as the paper's sanity-check backbone (field corner dominated by Taki Eldin–Solé and not claimed; idempotent corner versus Zheng–Kong–Zhang with no generalization claimed; separable corner versus Gao–Wu–Fu, PARTIAL label preserved; LCD point versus Bajalan et al./Jose–Sharma, not claimed as such). The extension statement: this paper occupies precisely the directions the source paper's conclusion names (non-reduced non-chain alphabet; hull structure as the prerequisite for any analogous enumerator) and the quantum motivation its introduction states — without claiming the enumerator itself. The novelty sentence with its asterisk (four paywalled PARTIAL sources; MathSciNet inaccessible).
*Source:* Propositions R1–R4 of `MAIN_THEOREMS_DRAFT.md`; `CONTRIBUTION_AND_NOVELTY_STATEMENT.md` (Phase 2E deliverable); `LITERATURE_AUDIT.md`.
*Connects to:* Item 11 (what is deliberately left open).

**Item 11 — Scope, limits, and outlook (paper §7, Concluding remarks).**
*Content:* The explicit non-claims: κ = 0 scope of the quantum layer (classical theory holds for all κ); Regime C not claimed; general nonexistence of self-dual codes open outside Regime A; the double-dual clause of the historical (T1) statement not used and not verified; joint enumerators over non-reduced non-chain alphabets deferred (the source paper's own suggestion — our Theorems B–D are its structural prerequisite); the dropped "W is an S-submodule" clause recorded. The outlook paragraph: what the structure theorem makes possible (hull-dimension statistics over non-reduced alphabets; κ ≠ 0 quantum layer; isometry-class counting) — each phrased as future work, not as a result.
*Source:* `MAIN_THEOREMS_DRAFT.md` §12; `PAPER_DEVELOPMENT_ROADMAP.md` §7–§8.

---

**Item-to-section map (roadmap §8's seven sections).**

| Paper section | Content items |
|---|---|
| §1 Introduction | Items 1, 10 (extension + novelty caution paragraph) |
| §2 Preliminaries and the mixed-alphabet setting | Items 2, 10 (Propositions R1–R4 as sanity checks) |
| §3 κ-Galois duality and hull structure | Items 3, 4 |
| §4 Regimes, boundaries, and criteria | Items 5, 6, 7 |
| §5 EAQECCs from mixed-alphabet λ-QT codes | Item 8 |
| §6 Worked examples and computational certification | Item 9 |
| §7 Concluding remarks and scope | Item 11 (+ the source-paper comparison paragraph of Item 10) |

**Redundancy removed relative to the Phase 2D draft (why the package reads as one thing):** the criterion statements of Proposition E are presented once, as consequences of Theorems B–D, not as independent theorems; the Regime-A dichotomy appears once, as Theorem D(b), with every earlier scoped version (n = 1 direct proof, 1-generator proof, conjecture-with-census label) recorded only in the correction register; the quantum dimension formulas appear once, in Theorem G, as instances of the standard conversion; the four reduction propositions appear once, as the sanity-check spine of §2, instead of scattered comparison remarks.

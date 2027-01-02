# Phase 0 — Complete Manuscript Section Summary (`MANUSCRIPT_SECTION_SUMMARY.md`)

**Primary manuscript audited:** `main_research_paper.tex` (1,511 lines, 81,211 bytes) and its compiled PDF `main_research_paper.pdf` (27 pages, 430,877 bytes, Phase 6.2 final author-approved state).  
**Secondary/historical TeX file also audited for separation:** `source_paper/main.tex` (1,937 lines, 117,726 bytes — distinct earlier `YSGP` paper) and `manuscript_core_sections_2-4.tex` (1,178 lines, historical Phase 3 body).  
**Note:** No manuscript text was rewritten, altered, or improved in Phase 0.

---

## 1. Front Matter (`main_research_paper.tex`, lines 1–87)

- **Title (L50–52):** *"Galois duality and hull structure for $\lambda$-quasi-twisted codes over a mixed alphabet, with an application to entanglement-assisted quantum codes"*.
- **Authors & Affiliations (L54–61):**
  - Arun Kumar Yadav (`inst1`, corresponding author `cor1`, `arunyadav0307@gmail.com`): School of Basic and Applied Sciences, K.R. Mangalam University, Gurugram, India.
  - Vipin Gupta (`inst2`, `vipin@gurugramuniversity.com`): Department of Mathematics, Gurugram University, Gurugram, India.
- **Target Journal (L8):** `\journal{Finite Fields and Their Applications}` (`elsarticle` class, `[preprint,12pt]`).
- **Abstract (L63–87, 240 words):** States the $\kappa$-Galois duality and hull theory of $\lambda$-QT codes over the non-reduced mixed alphabet $\mathfrak{A} = \mathbb{F} \times (\mathbb{F} + v\mathbb{F})$ with $v^2 = 0$; vanishing of the $\mathfrak{A}$-valued $\kappa$-Galois pairing $\iff$ vanishing of three scalar forms ($\varphi_1, \varphi_2$ coordinate pairings + coupling form $\varphi_3$, with $\langle x^3, y^3\rangle_\sigma$ absent); falsity of naive dual transport to profile space at $n=1$; hull–radical intertwinement; $\mathbb{F}$-linearity and total $\kappa$-isotropy of $h_\kappa(C)$; $\dim_\mathbb{F} h_\kappa(C) = k - \operatorname{rank}_\mathbb{F} \widetilde{\Gamma}$ for coupling-inclusive Gram matrix $\widetilde{\Gamma}$ in every regime with explicit generators, reducing to $\Gamma$ when $\sigma^2 = \mathrm{id}$ (including $\kappa = 0$); Regime-A coordinate dual and dichotomy $h_\kappa(C) \in \{0, V\}$ with $h_\kappa(C) = V \iff C = A_0 \times V$, sharp via explicit $\mathbb{F}_9$ codes; for $\kappa = 0$, standard EAQECC conversion on $E = \Phi(C)$ giving $[[3n, K, d_Q; c]]_q$ with $c = \operatorname{rank}_\mathbb{F} \Gamma_\Omega$; strict inclusion of classical hull inside $\Omega$-radical; two explicit $\mathbb{F}_9$ codes (`[[6,5,2;1]]_9` MDS-EAQECC saturating BDH bound in its regime, and `[[6,4,1]]_9` with $d_Q = 1$ and classical distance $2$); deterministic regeneration by one verification script.
- **Keywords (L89–91):** Galois duality, hulls, quasi-twisted codes, mixed alphabets, entanglement-assisted quantum codes, LCD codes. **MSC 2020:** 94B05, 94B15, 11T71.

---

## 2. Section-by-Section Summary of `main_research_paper.tex`

### Section 1: Introduction (`\label{sec:intro}`, lines 99–254)
- **Mathematical objectives & motivation:**
  1. Connect classical hull/LCD theory (`Massey1992`, `Sendrier1997`) and Galois inner products (`FanZhang2017`, `LiuPan2020`, `LiuFanLiu2018`) with entanglement-assisted quantum codes (`BDH2006`, `BDH2014`, `WildeBrun`, `GuendaJitmanGulliver`, `GalindoHernandoMatsumotoRuano`, `GHR2021`, `LiuYuHu2019`, `Cao2021`).
  2. Extend the project's source paper `YSGP` (Yadav, Soni, Gupta, Pruthi — joint code-dimension and $k$-Galois-hull enumerators for simple-root constacyclic codes over square-free affine algebras, quoting its verbatim limitations regarding repeated-root settings, labeled vs equivalence-class counting, and broader finite non-chain algebras) from square-free semisimple algebras to the non-reduced, non-chain mixed alphabet $\mathfrak{A} = \mathbb{F} \times D$, $D = \mathbb{F}[v]/\langle v^2 \rangle$.
  3. Position against recent mixed-alphabet coding literature (`Bajalan`, `JoseSharma`, `GaoWuFu`, `ZhengKongZhang`, `ZhangKongZheng2026`, `ShuklaAMC2026`, `ShuklaArXiv2026`): unlike chain rings or idempotent-generator rings ($v^2 = v$) where CRT splits, $v^2 = 0$ makes $D$ local and forces a coupling form $\varphi_3$ with no $\langle x^3, y^3\rangle_\sigma$ term.
- **Summary of claimed contributions (L169–227):**
  1. Well-definedness, nondegeneracy, three-form vanishing equivalence (Lemmas 2.2, 2.5), and falsity of naive dual transport (Proposition 3.2).
  2. Hull–right-radical identity, total $\kappa$-isotropy, dual dimension $3n-k$, and general dimension/generator formula $\dim_\mathbb{F} h_\kappa(C) = k - \operatorname{rank}_\mathbb{F} \widetilde{\Gamma}$ (Theorem 3.5).
  3. Regime-A irreducible structure theorem (Theorem 3.9), LCD/self-orthogonality/self-duality criteria (Corollary 3.10, Proposition 3.12), and explicit $\mathbb{F}_9$ sharpness examples in Regime B (Proposition 3.11).
  4. $\kappa = 0$ scalar form $\Omega = \varphi_1 + \varphi_2 + \varphi_3$, strict separation $h_A \subsetneq \operatorname{rad}_\Omega$ (Proposition 4.2), and EAQECC conversion with verified hypotheses (Theorem 4.3, explicitly labeled standard).
  5. Two explicit $\mathbb{F}_9$ worked examples: `[[6,5,2;1]]_9` (Example 4.5) and `[[6,4,1]]_9` (Example 4.7), plus pure-$v$ $d_Q = 1$ theorem (Proposition 4.6).
- **Explicit scope disclaimers (L229–242):** Disclaims novelty for the field corner (covered by `TakiEldinSole`), the idempotent corner (`ZhengKongZhang`), Galois LCD over mixed alphabets (`Bajalan`, `JoseSharma`), and the standard EAQECC conversion/hull–entanglement relation; qualifies novelty *"to the best of our literature search and only that far"*.

### Section 2: Algebraic setting and definitions (`\label{sec:setting}`, lines 255–517)
- **Standing assumptions (L257–262):** $\mathbb{F} = \mathbb{F}_q$, $q = p^m$, $m \ge 2$; integer $\kappa$ with $0 \le \kappa < m$; Frobenius automorphism $\sigma = \sigma_\kappa : x \mapsto x^{p^\kappa} \in \operatorname{Aut}(\mathbb{F})$ ($\sigma = \mathrm{id} \iff \kappa = 0$). All code dimensions are $\mathbb{F}$-dimensions.
- **Algebraic structures & statements (in order of numbering):**
  - **Mixed alphabet (eq. 2.1, L268–278):** $D = \mathbb{F}[v]/\langle v^2 \rangle$ (local dual numbers), $\mathfrak{A} = \mathbb{F} \times D$ (finite non-chain $\mathbb{F}$-algebra, product ring), $\sigma$ extends to $D$ by $(d^0 + vd^1)^\sigma = (d^0)^\sigma + v(d^1)^\sigma$ (ring endomorphism of $D$).
  - **Definition 2.1 (`def:pairing`, L283–294, eq. 2.2):** Ambient module $M = \mathbb{F}^n \times D^n$; $\kappa$-Galois pairing $\langle x, y\rangle_\kappa = \sum_{i=1}^n a_i (a'_i)^\sigma + \sum_{i=1}^n d_i (d'_i)^\sigma \in \mathfrak{A}$; $C^{\perp_\kappa} = \{y \in M : \langle c, y\rangle_\kappa = 0\ \forall c \in C\}$; $h_\kappa(C) = C \cap C^{\perp_\kappa}$.
  - **Lemma 2.2 (`lem:welldefined`, L298–321):** Pairing (2.2) is well defined on coordinate representatives, additive in both slots, $\mathbb{F}$-linear in the left slot (diagonal embedding $\alpha \cdot (d^0+vd^1) = \alpha d^0 + v\alpha d^1$), $\sigma$-semilinear in the right slot, and nondegenerate in each slot. *Proof:* coordinate unit probes $(e_j\mid 0)$ and $(0\mid e_j)$.
  - **$\lambda$-constacyclic shift & code class (L325–344, eq. 2.3):** $S = \mathbb{F}[x]/\langle x^n - \lambda \rangle$, $\lambda \in \mathbb{F}^\times$, $n \ge 1$. Shift $T_\lambda$ on $\mathbb{F}^n$ by $(T_\lambda u)_0 = \lambda u_{n-1}$, $(T_\lambda u)_i = u_{i-1}$ ($1 \le i \le n-1$), extended blockwise to $M$ by $T_\lambda(a\mid d) = (T_\lambda a\mid T_\lambda d)$.
  - **Definition 2.3 (`def:QT`, L334–343):** $C \subseteq M$ is a $\lambda$-QT code if $\mathbb{F}$-linear and $T_\lambda(C) = C$; separable if $C = \pi_1 C \times \pi_2 C$; no freeness assumed. Profile map $\Phi : M \to \mathbb{F}^{3n}$, $\Phi(a\mid d^0+vd^1) = (a, d^0, d^1)$ (eq. 2.3). Auxiliary parameter $\nu = \lambda^{-\sigma^{-1}}$ and shift $T_\nu$ (L375–379).
  - **Proposition 2.4 (`prop:module`, L353–374):** $M \cong S^3$ as free rank-3 $S$-module; $\lambda$-QT codes $\iff$ $S$-submodules of $M$ (no freeness of $C$ assumed). *Proof:* $D[x]/\langle x^n - \lambda\rangle \cong S \oplus vS \cong S^2$.
  - **Three scalar forms (eq. 2.4, L384–388):** $\varphi_1(x,y) = \langle x^1, y^1\rangle_\sigma$, $\varphi_2(x,y) = \langle x^2, y^2\rangle_\sigma$, $\varphi_3(x,y) = \langle x^2, y^3\rangle_\sigma + \langle x^3, y^2\rangle_\sigma$ on $\mathbb{F}^{3n}$; additive, left $\mathbb{F}$-linear, right $\sigma$-semilinear; shorthand $\varphi_i(u,v) := \varphi_i(\Phi u, \Phi v)$ for $u,v \in M$.
  - **Lemma 2.5 (`lem:expansion`, L390–421, eq. 2.5):** $\langle x,y\rangle_\kappa = (\varphi_1(\Phi x,\Phi y),\ \varphi_2(\Phi x,\Phi y) + v\varphi_3(\Phi x,\Phi y)) \in \mathfrak{A}$, vanishing in $\mathfrak{A}$ iff $\varphi_1 = \varphi_2 = \varphi_3 = 0$ in $\mathbb{F}$. Forced consequences of $v^2=0$: coupling form $\varphi_3$ present, $\langle x^3, y^3\rangle_\sigma$ absent.
  - **Definition 2.6 (`def:hull`, L427–445, eq. 2.6):** $h_\kappa(C) = C \cap C^{\perp_\kappa}$; $V = \{(0\mid v\beta) : \beta \in \mathbb{F}^n\}$ ($\dim_\mathbb{F} V = n$); Gram matrices $\Gamma_i = (\varphi_i(b_a, b_b))_{a,b}$ ($i=1,2,3$) and horizontal concatenation $\Gamma = (\Gamma_1\mid\Gamma_2\mid\Gamma_3) \in \mathbb{F}^{k\times 3k}$; forward reference to $\widetilde{\Gamma}$ defined in Theorem 3.5.
  - **Definition 2.7 (`def:regimes`, L448–461):** Regime A ($x^n-\lambda$ irreducible over $\mathbb{F}$, incl. $n=1$), Regime B ($x^n-\lambda$ squarefree and reducible, so $\gcd(n,p)=1$), Regime C ($p\mid n$, repeated roots, non-semisimple); definitions of $\kappa$-Galois LCD ($h_\kappa(C)=0$), self-orthogonal ($C \subseteq C^{\perp_\kappa}$), self-dual ($C = C^{\perp_\kappa}$).
  - **Remark 2.8 (`rem:reduction`, L464–486):** Reduction corners — (i) field corner $v=0$: $\varphi_3 \equiv 0$, decouples into field hulls (disclaimed, covered by `TakiEldinSole`); (ii) idempotent corner $u^2=u$: survives $bb'$ term, CRT splits (disclaimed, covered by `ZhengKongZhang`).
  - **Remark 2.9 (`rem:provenance`, L488–516):** Inherited/adapted/new attribution relative to `YSGP`, `TakiEldinSole`, `Bajalan`, `JoseSharma`, `GaoWuFu`, `ZhengKongZhang`, `ZhangKongZheng2026`, `ShuklaAMC2026`, `ShuklaArXiv2026`.

### Section 3: Duality and hull structure (`\label{sec:duality}`, lines 518–1009)
- **Subsection 3.1: Duality transport (L520–586):**
  - Up-shift $S_\lambda$ on $\mathbb{F}^n$ (L522–524): $(S_\lambda u)_j = u_{j+1}$ ($0 \le j \le n-2$), $(S_\lambda u)_{n-1} = \lambda^{\sigma^{-1}} u_0$, extended blockwise to $M$.
  - **Lemma 3.1 (`lem:adjoint`, L526–561):** $\langle T_\lambda x, y\rangle_\kappa = \langle x, S_\lambda y\rangle_\kappa$ and $S_\lambda = T_\nu^{-1}$ with $\nu = \lambda^{-\sigma^{-1}}$; consequently if $C$ is $\lambda$-QT then $C^{\perp_\kappa}$ is $\nu$-QT ($T_\nu(C^{\perp_\kappa}) = C^{\perp_\kappa}$). *Proof:* direct index computation using $\sigma(\lambda^{\sigma^{-1}}) = \lambda$.
  - **Proposition 3.2 (`prop:naive`, L563–582):** Naive field-style dual transport fails already at $n=1$: $\Phi(C^{\perp_\kappa}) \ne (\Phi C)^{\perp_{\kappa,\mathrm{std}}}$ for $C = \mathbb{F}(1\mid v)$ ($\dim_\mathbb{F} C^{\perp_\kappa} = 1$ vs $\dim_\mathbb{F}(\Phi C)^{\perp_{\kappa,\mathrm{std}}} = 2$).
- **Subsection 3.2: Hull as radical; dimension; generators (L584–751):**
  - **Theorem 3.3 (`thm:radical`, L590–624, eq. 3.1):** For every $\mathbb{F}$-linear $C \subseteq M$ and every $\kappa$, $h_\kappa(C) = C \cap C^{\perp_\kappa} = \Phi^{-1}(\operatorname{Rad}\Phi C) = \{x \in C : \varphi_i(c,x) = 0\ \forall c \in C,\ i=1,2,3\}$ where $\operatorname{Rad}\Phi C = \bigcap_{i=1}^3 \{z \in \Phi C : \varphi_i(\Phi C, z) = 0\}$ (right radical); moreover $h_\kappa(C)$ is $\mathbb{F}$-linear and totally $\kappa$-isotropic. Followed by **unnumbered Remark (slot convention in (3.1), L620–630)** clarifying right-slot convention and slot exchangeability iff $\sigma^2 = \mathrm{id}$ ($\iff m \mid 2\kappa$, incl. $\kappa=0$).
  - **Lemma 3.4 (`lem:dual-dim`, L631–664, eq. 3.2):** $\dim_\mathbb{F} C^{\perp_\kappa} = 3n - \dim_\mathbb{F} C$ for every $\mathbb{F}$-linear $C \subseteq M$, any $\kappa$. *Proof:* bijection $y \mapsto \Phi(y)^\sigma$ from $C^{\perp_\kappa}$ onto the dual $D$ of a nondegenerate $\mathbb{F}$-bilinear coupling form $B$ (eq. 3.3), compared via finite cardinality.
  - **Theorem 3.5 (`thm:dim`, L666–725):** Let $C \subseteq M$ be $\mathbb{F}$-linear of dimension $k$ and $\{b_a\}$ an $\mathbb{F}$-basis of $\Phi(C)$, $\Gamma$ as in (2.6), $\widetilde{\Gamma} = (\Gamma_1^{\mathsf T}\mid\Gamma_2^{\mathsf T}\mid\Gamma_3^{\mathsf T})$ with $(\widetilde{\Gamma})_{a,(i,b)} = (\Gamma_i)_{ba}$. In Regimes A, B, C alike, with no invariance/freeness/coprimality hypothesis, for every $\kappa$: (a) $\dim_\mathbb{F} h_\kappa(C) = k - \operatorname{rank}_\mathbb{F}(\widetilde{\Gamma})$ (basis-independent); (b) $\Phi(h_\kappa(C)) = \{\sum_a t_a b_a : t \in \mathbb{F}^{1\times k},\ t^\sigma \cdot \widetilde{\Gamma} = 0\} = \{Bt^{\mathsf T} : \dots\}$. If $\sigma^2 = \mathrm{id}$, $\widetilde{\Gamma} = \Gamma^\sigma$ entrywise, so $\operatorname{rank}_\mathbb{F}(\widetilde{\Gamma}) = \operatorname{rank}_\mathbb{F}(\Gamma)$, $t^\sigma\cdot\widetilde{\Gamma}=0 \iff t\cdot\Gamma=0$, and the formula reads $k - \operatorname{rank}_\mathbb{F}(\Gamma)$ with $t\cdot\Gamma=0$. *Proof:* right-slot $\sigma$-semilinearity gives $\varphi_i(b_b, \sum_a t_a b_a) = \sum_a t_a^\sigma (\Gamma_i)_{ba}$; bijection $t\mapsto t^\sigma$ transports $S$ onto $\ker(s\mapsto s\cdot\widetilde{\Gamma})$ without changing dimension; rank–nullity.
  - **Remark 3.6 (`rem:dim-status`, L727–735):** Classical shape credited to `TakiEldinSole` (Thm. 25); rank–nullity not claimed new; content is the coupling-inclusive $\widetilde{\Gamma}$ over $\mathfrak{A}$ across all three regimes without freeness/coprimality.
- **Subsection 3.3: Hull structure in the irreducible regime (L737–1009):**
  - Adjugate $w^\dagger = \sum_{i=0}^{n-1} w_i^\sigma x^{n-1-i} = x^{n-1} w^\sigma(x^{-1})$ (L741–744).
  - **Lemma 3.7 (`lem:identity`, L747–761, eq. 3.4):** $\langle u, w\rangle_\sigma = [x^{n-1}](u \cdot w^\dagger \bmod x^n - \lambda)$ for $u, w \in S$.
  - **Lemma 3.8 (`lem:res`, L764–774):** Residual $\mathbb{F}$-bilinear pairing $(z,s)\mapsto[x^{n-1}](zs\bmod x^n-\lambda)$ on $S$ is nondegenerate.
  - **Theorem 3.9 (`thm:regimeA`, L776–876):** In Regime A ($x^n-\lambda$ irreducible, so $S$ is a field; $n=1$ included), any $\lambda \in \mathbb{F}^\times$, any $\kappa$, no freeness assumed, let $(a,b,c_0)$ indicate which profile blocks of $C$ are nonzero (eq. 3.5) and $V = \{(0\mid v\beta)\}$. Then (a) $C^{\perp_\kappa} = \{y : y^1=0\text{ if }a,\ y^2=0\text{ if }b\text{ or }c_0,\ y^3=0\text{ if }b\}$ (coordinate subspace, hence $T_\lambda$- and $T_\nu$-invariant); (b) $h_\kappa(C) \in \{0, V\}$, $h_\kappa(C) = V \iff C = A_0 \times V$ with $A_0 = \pi_1 C \in \{0, \mathbb{F}^n\}$ (separable); non-separable $\implies h_\kappa(C)=0$; $h_\kappa(C)$ is $T_\lambda$- and $T_\nu$-invariant (no $\nu=\lambda$ needed). *Proof:* uses Prop 2.4, Lemmas 2.5, 3.7, 3.8, and field property of $S$.
  - **Corollary 3.10 (`cor:regimeA`, L881–905):** In Regime A: (a) $\kappa$-Galois LCD $\iff C \ne A_0 \times V$; (b) self-orthogonal $\iff C \in \{0, V\}$; (c) no self-dual code exists ($2k = 3n$ impossible since $2\dim C \in \{0, 2n\}$).
  - **Proposition 3.11 (`prop:sharp`, L907–939):** Explicit Regime-B sharpness over $\mathbb{F}_9 = \mathbb{F}_3[t]/\langle t^2+1\rangle$ ($a+bt\mapsto a+3b$), $n=2$, $\lambda=3$, $\kappa=0$ ($x^2-3$ splits): (a) $C_1 = v e_1 S$ ($e_1 = 2+4x$) has $h_\kappa(C_1) = C_1$ (dim 1 $\notin \{0,2\}$), and non-separable $C_2 = S(1\mid ve_1) + S(0\mid ve_2)$ ($e_2 = 2+8x$, $\dim C_2 = 3$) has $h_\kappa(C_2) = v e_2 S \ne 0$ (dim 1); (b) $\operatorname{CE\text{-}T0c}(a)$: $h(C_1)$ is $T_\lambda$-invariant but not $T_\nu$-invariant ($\nu = 3^{-1} = 6$), and there exist Regime-B codes where $h$ is $T_\nu$-invariant but not $T_\lambda$-invariant ($\operatorname{CE\text{-}T0c}(b)$). *Proof:* finite computations regenerated by `verify_all.py` F5–F8.
  - **Proposition 3.12 (`prop:criteria`, L942–995):** For any $\lambda$-QT code (any regime, any module type, any $\kappa$): (a) LCD $\iff \operatorname{rank}_\mathbb{F}(\widetilde{\Gamma}) = k$ (for $\sigma^2=\mathrm{id}$, $\operatorname{rank}_\mathbb{F}(\Gamma)=k$); (b) $C \subseteq C^{\perp_\kappa} \iff \Gamma = 0 \iff \widetilde{\Gamma} = 0$; (c) self-dual $\iff \Gamma = 0$ and $2k = 3n$; (d) for $C = g\cdot S$ with $g=(g_1,g_2,g_3)$: (i) explicit dual equations via $g_i(y^j)^\dagger$; (ii) $h_\kappa(C) = g\cdot W$ with $W = \{s\in S : g_1(g_1s)^\dagger=0,\ g_2(g_2s)^\dagger=0,\ g_2(g_3s)^\dagger+g_3(g_2s)^\dagger=0\}$, $\operatorname{Ann}(g) \subseteq W$, $\dim_\mathbb{F} h_\kappa(C) = \dim_\mathbb{F} W - \dim_\mathbb{F}\operatorname{Ann}(g)$; (iii) LCD $\iff W = \operatorname{Ann}(g)$.
  - **Remark 3.13 (`rem:criteria-status`, L998–1007):** Criteria (a)–(c) are elementary consequences; no claim that $W$ is an $S$-submodule; nonexistence of self-dual codes open in general outside Regime A and rank-1 free family; Regime C not claimed.

### Section 4: Entanglement-assisted quantum codes from mixed-alphabet $\lambda$-QT codes (`\label{sec:eaqecc}`, lines 1010–1275)
- **Standing scope (L1012):** $\kappa = 0$ ($\sigma = \mathrm{id}$, Euclidean) throughout Section 4; $\kappa \ne 0$ not claimed. $N = 3n$, $E = \Phi(C) \subseteq \mathbb{F}^N$, $k_E = \dim E = k$, $E^{\perp_\Omega}$, $h_\Omega = E \cap E^{\perp_\Omega}$, $\Gamma_\Omega = (\Omega(b_a, b_b))$, $c = \operatorname{rank}_\mathbb{F}\Gamma_\Omega$. Notation $[[N, K, d_Q; c]]_q$.
- **Proposition 4.1 (`prop:Omega`, L1026–1041):** $\Omega = \varphi_1 + \varphi_2 + \varphi_3$ is a nondegenerate symmetric $\mathbb{F}$-bilinear form on $\mathbb{F}^{3n}$.
- **Proposition 4.2 (`prop:strict`, L1043–1072):** For $\lambda$-QT $C$ with $\kappa=0$, $h_A = \Phi^{-1}(\operatorname{Rad}\Phi C) \subseteq \operatorname{rad}_\Omega = \Phi^{-1}\{z\in\Phi C : \Omega(z,\Phi C)=0\}$, and inclusion can be strict: over $\mathbb{F}_9$, $n=1$, $C = \mathbb{F}(0\mid 1+v)$ has $\operatorname{rank}(\Gamma)=(0\mid 1\mid 2)$ of rank 1 $\implies h_A = 0$, while $\Omega(g,g) = 0+1+2 = 3 = 0$ (char 3) $\implies \operatorname{rad}_\Omega = C$ (dim 1).
- **Theorem 4.3 (`thm:conversion`, L1074–1164):** For $\lambda$-QT $C$ over $\mathbb{F}_q$ ($\kappa=0$, $E=\Phi(C)\subseteq\mathbb{F}^N$, $N=3n$), standard Euclidean EA-stabilizer construction on $W = E \oplus E$ yields EAQECC $[[N, K, d_Q; c]]_q$ with: (a) $c = \operatorname{rank}_\mathbb{F}\Gamma_\Omega = k_E - \dim h_\Omega$, $K = N - 2k_E + c = N - k_E - \dim h_\Omega = N - \dim W + c$; (b) encoder bound $K + c \le N$; (c) $d_Q = \min\{\operatorname{wt}(y) : y \in E^{\perp_\Omega}\setminus E\} = \min\{\operatorname{wt}(y) : y \in E^{\perp_\Omega}\setminus h_\Omega\}$ (undefined if $E^{\perp_\Omega}=E$); (d) encoding isometry $(\mathbb{C}^q)^{\otimes K}\otimes(\mathbb{C}^q)^{\otimes c}\to(\mathbb{C}^q)^{\otimes N}$ correcting errors of weight $< d_Q/2$. *Proof:* verifies commutator matrix rank $2c$, symplectic radical $\operatorname{Rad}_\omega(W) = h_\Omega\oplus h_\Omega$, imports standard ebit-repair lemma (`BDH2006`, `BDH2014`, `WildeBrun`, `GalindoHernandoMatsumotoRuano`) yielding $s_{\mathrm{ext}} = 2\dim h_\Omega + 3c$, derives $K$ and $d_Q$.
- **Remark 4.4 (`rem:standard`, L1166–1181):** Explicitly states Theorem 4.3 is standard and NOT claimed new; records BDH bound $K + 2(d_Q - 1) \le N + c$ established in regime $d_Q \le (N+2)/2$ (`LA`, `Sok2021`, `ChristensenEtAl`, `GHW`).
- **Example 4.5 (`ex:A`, L1183–1222):** Candidate A — over $\mathbb{F}_9$, $n=2$, $\lambda=1$, $\kappa=0$, $C = g\cdot S$ with $g=(1,1\mid 1,1\mid 1,1)$, $k_E=1$, $N=6$. Computes $\varphi_1=\varphi_2=2$, $\varphi_3=1$, $\Omega(g,g)=2=-1$, $\Gamma_\Omega=(2)$ (rank 1), $c=1$, $h_\Omega=h_A=0$, $K=5$, $\Omega(e_i,g)=(1,1,2,2,1,1)$ (no weight-1 dual vectors), $(2,0,0,0,0,1)$ weight 2, enumeration of $9^5=59{,}049$ dual vectors gives $d_Q=2$. Yields **`[[6,5,2;1]]_9`**: maximally entangled ($K+c=N$), strictly entanglement-assisted ($7>6$), saturates BDH bound $5+2=7=6+1$ in regime $d_Q=2\le 4$ — an MDS-EAQECC. Followed by *Verification for Example 4.5* citing `verify_all.py` B1–B7.
- **Proposition 4.6 (`prop:purev`, L1224–1238):** For any nonzero pure-$v$ $\lambda$-QT code $C = v\cdot W$ ($W \subseteq \mathbb{F}^n$ $S$-submodule, $\kappa=0$), $d_Q = 1$, while classical (Gray) distance of $E=\Phi(C)$ can exceed 1 (since $u$-block basis vectors $e_i \in E^{\perp_\Omega}\setminus E$).
- **Example 4.7 (`ex:B`, L1240–1254):** Candidate B — over $\mathbb{F}_9$, $n=2$, $\lambda=3$ (Regime B), $\kappa=0$, $C = v e_1 S$ with $e_1 = 2+4x$. Gives $k_E=1$, $\Gamma_\Omega=(0)$, $c=0$, $K=4$, $d_Q=1$ exactly (classical Gray distance of $E$ is 2) $\implies$ **`[[6,4,1]]_9`**, an EAQECC correcting no nontrivial error. Followed by *Verification for Example 4.7* citing `verify_all.py` C1–C3.
- **Remark 4.8 (`rem:repro`, L1256–1274):** Distinguishes deterministic computation (`verify_all.py`) from mathematical proof; states no universal statement rests on computation.

### Section 5: Concluding remarks and scope (`\label{sec:conclusion}`, lines 1277–1325)
- Summarizes proved contributions, separates proved theorems from computed $\mathbb{F}_9$ examples, explicitly records scope limits (classical §§2–3 for every $\kappa$; quantum §4 restricted to $\kappa=0$; Regime C not claimed beyond Def 2.7; nonexistence of self-dual codes open outside Regime A and rank-1 free family; joint enumerators not claimed), and lists three natural continuations: (1) hull-dimension statistics and enumerators over $\mathfrak{A}$, (2) $\kappa \ne 0$ quantum layer, (3) counting up to isometry classes over $\mathfrak{A}$.

### Back Matter (lines 1327–1511)
- **Declarations (L1327–1340):** Funding (none), Competing interest (none), Data and code availability (GitHub URL pinned to commit `9f79ae347625d74ebf5f1fdd62eb6a7082bab750`).
- **Declaration of generative AI (L1343–1349):** Mandatory Elsevier disclosure inserted in Phase 6.2 immediately before the References.
- **References (L1351–1510):** 26 `\bibitem` entries, verified 26 $\leftrightarrow$ 26 bijection with in-text `\cite` keys.

---

## 3. Proof Dependency Graph of `main_research_paper.tex`

```text
Def 2.1 (pairing) ──► Lem 2.2 (well-defined & nondegenerate) ──► Lem 3.4 (dim C^perp = 3n - k) ──► Cor 3.10(c), Prop 3.12(c)
                  │                                            │
                  └──► Lem 2.5 (3-form expansion, v^2=0)       └──► Thm 4.3 (d_Q, symplectic count, uses κ=0)
                         │
                         ├──► Lem 3.1 (shift adjoint S_λ = T_ν^{-1}, C^perp ν-QT)
                         ├──► Prop 3.2 (naive dual transport fails, n=1)
                         ├──► Thm 3.3 (h_κ(C) = Φ^{-1}(Rad ΦC), total isotropy)
                         │      └──► Thm 3.5 (dim h = k - rank Γ̃, generators; uses Φ bijection + Lem 2.5 + Def 2.1)
                         │             ├──► Prop 3.12(a)-(c) (LCD / self-orth / self-dual criteria)
                         │             ├──► Prop 4.2 (h_A ⊆ rad_Ω strictness)
                         │             └──► Prop 3.12(d)(iii) (1-gen LCD iff W = Ann(g))
                         │
                         └──► [Subsec 3.3] Lem 3.7 (⟨u,w⟩_σ = [x^{n-1}](u w^†)) + Lem 3.8 (residual nondeg.)
                                └──► Thm 3.9 (Regime A coordinate dual, {0,V} dichotomy, bi-invariance; uses Prop 2.4 + S field)
                                       ├──► Cor 3.10 (Regime A LCD/self-orth/no self-dual; uses Lem 3.4)
                                       └──► Prop 3.11 (Regime B sharpness, explicit F_9 codes C_1, C_2)

[Section 4, κ = 0]
Prop 4.1 (Ω = φ_1+φ_2+φ_3 nondeg. sym.) + Thm 3.3/3.5 + standard EAQECC repair lemma [BDH2006, BDH2014, WildeBrun, GHMR2019]
   └──► Thm 4.3 (EAQECC conversion [[3n, K, d_Q; c]]_q, c = rank Γ_Ω)
          ├──► Ex 4.5 ([[6,5,2;1]]_9; uses exact F_9 computation + Thm 4.3 + Rem 4.4 BDH bound)
          └──► Prop 4.6 (pure-v d_Q = 1) ──► Ex 4.7 ([[6,4,1]]_9)
```

---

## 4. Existing Examples, Tables, and Computational Claims in `main_research_paper.tex`

- **Tables in `main_research_paper.tex`:** **ZERO (`0` `\begin{table}` environments).** There is not a single table of examples, parameters, Gram matrices, or verification results anywhere in the manuscript.
- **Figures in `main_research_paper.tex`:** **ZERO (`0` `\begin{figure}` environments).**
- **Explicit generator matrices in `main_research_paper.tex`:** **ZERO (`0` displayed generator matrices $G$ or profile basis matrices $B$).** Only single generator vectors $g$ are named in Examples 4.5 and 4.7 and Propositions 3.2, 4.2.
- **Existing explicit examples & counterexamples in `main_research_paper.tex`:**
  1. Proposition 3.2 proof (L569–578): $n=1$, $C = \mathbb{F}(1\mid v)$ (general $\mathbb{F}_q$, any $\lambda, \kappa$) — counterexample to naive dual transport.
  2. Proposition 3.11 (L907–934): $\mathbb{F}_9$, $n=2$, $\lambda=3$, $\kappa=0$ — Regime-B sharpness counterexamples $C_1 = v e_1 S$, $C_2 = S(1\mid ve_1) + S(0\mid ve_2)$, and $\operatorname{CE\text{-}T0c}(b)$.
  3. Proposition 4.2 (L1048–1068): $\mathbb{F}_9$, $n=1$, $\kappa=0$, $C = \mathbb{F}(0\mid 1+v)$ — strict inclusion $h_A = 0 \subsetneq \operatorname{rad}_\Omega = C$.
  4. **Example 4.5 (L1183–1222):** $\mathbb{F}_9$, $n=2$, $\lambda=1$, $\kappa=0$, $C = g\cdot S$, $g=(1,1\mid 1,1\mid 1,1)$ $\implies$ **`[[6,5,2;1]]_9`**.
  5. Proposition 4.6 + **Example 4.7 (L1224–1254):** $\mathbb{F}_9$, $n=2$, $\lambda=3$, $\kappa=0$, $C = v e_1 S$, $e_1 = 2+4x$ $\implies$ **`[[6,4,1]]_9`**.
  6. Remark 2.8 (L464–486): algebraic reduction sanity checks (field corner $v=0$, idempotent corner $u^2=u$; not numerical coding examples).
- **Critical uniformity limitation of existing manuscript examples:** Every single explicit numerical code in `main_research_paper.tex` (except Prop. 3.2's abstract $\mathbb{F}(1\mid v)$ at $n=1$) is over **$\mathbb{F}_9$ with $n \in \{1, 2\}$ and $\kappa = 0$ ($\sigma = \mathrm{id}$)**! There is **NOT A SINGLE** worked example in `main_research_paper.tex` with:
  - $\mathbb{F}_q$ for $q \notin \{3, 9\}$ (no $\mathbb{F}_4, \mathbb{F}_8, \mathbb{F}_{16}, \mathbb{F}_{25}, \mathbb{F}_{27}$),
  - $n \ge 3$,
  - $\kappa \ne 0$ (including zero worked examples illustrating $\sigma^2 \ne \mathrm{id}$, slot asymmetry, or $\operatorname{rank}\widetilde{\Gamma} \ne \operatorname{rank}\Gamma$ inside the manuscript!),
  - non-trivial hull dimension $0 < \dim_\mathbb{F} h_\kappa(C) < \dim_\mathbb{F} C$ inside a worked example (Example 4.5 has $\dim h = 0$, Example 4.7 has $\dim h = 1 = \dim C$),
  - coupling form $\varphi_3$ nontrivially affecting a worked example's hull or EAQECC parameters (Example 4.5 has $\varphi_3(g,g) = 1$, wait — in Example 4.5 $\varphi_1 = 2, \varphi_2 = 2, \varphi_3 = 1$, so $\Omega = 2+2+1=2$; in Example 4.7 $\varphi_1 = \varphi_2 = \varphi_3 = 0$!),
  - explicit generator matrices $G$ or Gram matrices $\Gamma_1, \Gamma_2, \Gamma_3, \widetilde{\Gamma}, \Gamma_\Omega$,
  - tabular presentation of examples/parameters.

---

## 5. Limitations and Open Questions Stated in the Manuscript

1. **$\kappa \ne 0$ quantum layer:** Entirely open / unclaimed (§4 L1012, §5 L1317); requires a $\kappa$-twisted analogue of $\Omega$ and Hermitian/sesquilinear EAQECC machinery.
2. **Regime C ($p\mid n$, repeated roots):** Named in Definition 2.7, but nothing is claimed beyond statements explicitly restricted to it (Thm 3.3, Lem 3.4, Thm 3.5, Prop 3.12 — note: none of these even require $p \nmid n$, whereas structural classification like Thm 3.9 is restricted to Regime A).
3. **General nonexistence of self-dual $\lambda$-QT codes outside Regime A:** Proved in Regime A (Cor 3.10(c)) and rank-1 free family ($\dim_\mathbb{F} g\cdot S \le n < 3n/2$), but **open in general** in Regimes B and C (Remark 3.13, §5 L1319).
4. **Module structure of auxiliary space $W$ in Proposition 3.12(d):** Explicitly not claimed to be an $S$-submodule (Remark 3.13, §5 L1320).
5. **Joint code-dimension / hull-dimension enumerators & isometry-class counting over $\mathfrak{A}$:** Explicitly not claimed; named as natural continuations (§5 L1320–1324).
6. **Literature access qualification:** Three cited references (`GaoWuFu`, `JoseSharma`, `GalindoHernandoMatsumotoRuano`) were audited at `PARTIAL` level without full-text access; MathSciNet was inaccessible (§1 L239–242, `REFERENCE_AUDIT_PHASE4.md` §6).

---

## 6. Distinction from `source_paper/main.tex` (Earlier `YSGP` Paper)

`source_paper/main.tex` (1,937 lines; `source_paper/main.pdf`, `pdfTeX-1.40.26`) is a **separate, distinct paper** by A. K. Yadav, P. Soni, V. Gupta, M. Pruthi: *"Joint Code-Dimension and k-Galois-Hull Enumerators for Simple-Root Constacyclic Codes over Square-Free Affine Algebras"* (set to `\journal{Finite Fields and Their Applications}`):
- Uses simple-root constacyclic codes over square-free affine algebras $\prod_s K_s$ (component fields, CRT factor-selection enumeration).
- Contains **3 tables** (`tab:nomenclature`, `tab:F8` over $\mathbb{F}_8, n=7$, `tab:validation` across families $\mathbb{F}_4\times\mathbb{F}_4, \mathbb{F}_8, \mathbb{F}_4\times\mathbb{F}_{16}, \mathbb{F}_{32}$) and **4 worked examples** (`ex:pilot` $\mathbb{F}_4\times\mathbb{F}_4, n=5$; `ex:long-orbit` $\mathbb{F}_8, n=7$; `ex:mixed` $\mathbb{F}_4\times\mathbb{F}_{16}, n=5$; `ex:F32` $\mathbb{F}_{32}, n=31$) plus 3 figures (`fig_galois_hull.png`).
- Contains `[DUMMY]` placeholder markers in some metadata/sections (historical draft state).
- Contains **ZERO** occurrences of `[[6,5,2;1]]_9`, `[[6,4,1]]_9`, `102955`, or `Chatterjee`.
- Remark 3.11 in `source_paper/main.tex` discusses code-first vs candidate-first $k$-Galois pairings.

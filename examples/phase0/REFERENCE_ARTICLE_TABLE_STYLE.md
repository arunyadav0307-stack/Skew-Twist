# Phase 0 — Reference Article Presentation Audit (`REFERENCE_ARTICLE_TABLE_STYLE.md`)

**Target article specified for audit:**  
S. Chatterjee, H. Islam, O. Prakash, *"Quasi-twisted codes and their Galois duals over finite chain rings,"* *Finite Fields and Their Applications*, Vol. 120 (2027, in progress), Article 102955, DOI: `https://doi.org/10.1016/j.ffa.2026.102955`, PII: `S1071579726001668` (published online 2026-11-25).

---

## 1. Explicit Availability Disclosure (Missing Full Text — No Fabrication)

**CRITICAL FACT:** The full text / PDF of Article 102955 is **NOT supplied** in the repository `/home/user/Skew-Twist`, **NOT inside** `Skew-Twist-final-package.zip`, **NOT present** in any of the accessible GitHub repositories/branches of `arunyadav0307-stack`, and **NOT present** in the connected Google Drive (all drives, file listings, searches, and both accessible ZIP archives were inspected). Furthermore, the article is **closed-access** (`is_oa: false`, `oa_status: "closed"`, `any_repository_has_fulltext: false` per OpenAlex record `W7239742207`) and the publisher ScienceDirect landing page (`https://www.sciencedirect.com/science/article/abs/pii/S1071579726001668`) is paywalled.

**Strict integrity statement:** We **DO NOT** fabricate, guess, or copy any uninspected tables, generator matrices, parameter lists, worked examples, or text from Article 102955. Every fact reported below about Article 102955 comes strictly from verified public metadata, abstract, and published section/theorem snippets retrieved from ScienceDirect and OpenAlex during this audit. Items requiring the full-text PDF are explicitly marked **`UNVERIFIABLE WITHOUT FULL TEXT`**.

---

## 2. Verified Public Metadata, Abstract, and Structural Outline of Article 102955

### 2.1 Verified Bibliographic Metadata
- **Title:** *Quasi-twisted codes and their Galois duals over finite chain rings*
- **Authors & Affiliations (OpenAlex `W7239742207`):**
  1. Samya Chatterjee (ORCID `0009-0009-0895-0856`, IIT Patna)
  2. Habibul Islam (ORCID `0000-0002-2196-1586`, IIIT Bhopal)
  3. Om Prakash (ORCID `0000-0002-6512-4229`, IIT Patna, corresponding author)
- **Journal / Volume / Article:** *Finite Fields and Their Applications*, Vol. 120 (2027, in progress), Article 102955 (online date 2026-11-25).
- **DOI / PII:** `10.1016/j.ffa.2026.102955` / `S1071579726001668`.
- **MSC 2020:** `94B60; 94B15; 94B05; 13E10`.
- **Keywords:** Finite chain ring; Quasi-twisted code; Galois product; LCD code; MDS code; EAQECCs.

### 2.2 Verified Mathematical Scope from Public Abstract & Publisher Snippets
From the publicly displayed abstract and ScienceDirect section/theorem snippets:
- **Algebraic setting:** One-generated $(\ell,\lambda)$-quasi-twisted codes over a finite commutative chain ring $R$ with maximal ideal $M = \langle\pi\rangle$ and canonical residue homomorphism $\phi : R \to R/M$. *(Note the direct contrast with Skew-Twist: Article 102955 works over a finite **chain ring** $R$, whereas `main_research_paper.tex` works over the **non-chain, non-reduced** mixed alphabet $\mathfrak{A} = \mathbb{F}_q \times \mathbb{F}_q[v]/\langle v^2\rangle$, $v^2=0$.)*
- **Main theoretical components visible in public snippets:**
  - **Introduction**
  - **Preliminary** (references Lemma 1 from [18])
  - **One-generated quasi-twisted codes over finite chain ring** (necessary and sufficient freeness condition — Thm 1 / Thm 3)
  - **Galois LCD quasi-twisted codes over chain ring** (Galois LCD lifting from residue code $\phi(C)$ to $C$ — Thms 4, 5, 6; Lemma 11; MDS codes)
  - **Generalized Galois hull of two one-generated quasi-twisted codes over chain ring** (dimension formula for $C \cap D^{\perp_\alpha}$ under freeness, $\gcd(m,q)=1$, $\lambda\sigma(\lambda)=1$ — Thm 8)
  - **Application to EAQECCs** (via Gray map for $R = \mathbb{F}_q + u\mathbb{F}_q, u^2=0$, $\gamma(r+uw) = (w, r+w)M$ with $M \in GL_2(\mathbb{F}_q)$, yielding EAQECCs with improved parameters)
  - **Conclusion and future work** (relaxing $\lambda\sigma(\lambda)=1$, multi-twisted extension).

---

## 3. Item-by-Item Audit of Requested Presentation Aspects (Article 102955)

| Requested Aspect | Verified Status from Public Sources | What Cannot Be Verified Without Full Text |
|---|---|---|
| **Example organization** | **PARTIAL (section placement only):** Public snippets confirm a dedicated **"Application to EAQECCs"** section (plus an **"MDS codes"** subsection/topic) positioned *after* the algebraic/Galois-hull theorems and *before* Conclusion and future work. | Exact numbering of Examples/Tables, how many examples are included, whether examples appear inline inside the hull-theory section or in a standalone numerical section — **UNVERIFIABLE WITHOUT FULL TEXT**. |
| **Parameter families** | **PARTIAL (scope only):** Public abstract & snippets confirm one-generated $(\ell,\lambda)$-QT codes over finite chain ring $R$ with $R=\mathbb{F}_q+u\mathbb{F}_q$ ($u^2=0$) and invertible Gray-map matrix $M \in GL_2(\mathbb{F}_q)$, producing EAQECCs with improved parameters and MDS codes. | Exact parameter formulas/families tabulated (e.g., specific $q$, block lengths $m$, twist scalars $\lambda$, hull dimensions, quantum parameters) — **UNVERIFIABLE WITHOUT FULL TEXT**. |
| **Tabulated mathematical data** | **NOT VISIBLE in public abstract/snippets** (ScienceDirect abstract page does not expose body tables). | Exact table columns, number of tables, notation for $\ell, m, n, q, k, d, h, c, K, d_Q$, comparison tables against prior EAQECCs — **UNVERIFIABLE WITHOUT FULL TEXT**. |
| **Generator matrix display** | **PARTIAL (concept only):** Public snippets confirm emphasis on **one-generated** $(\ell,\lambda)$-QT codes (consistent with FFA coding-theory convention of specifying a code via compact generator polynomial / generator matrix $G$). | Exact visual layout of generator matrices (bracket style, block rows, basis representation over $R$ vs Gray image) — **UNVERIFIABLE WITHOUT FULL TEXT**. |
| **Exact distances and hull dimensions reporting** | **PARTIAL (thematic only):** Public snippets confirm hull-dimension formula for $C \cap D^{\perp_\alpha}$ (Thm 8), MDS codes, and EAQECCs with improved parameters. | Whether distances are reported as exact vs lower bounds, whether hull dimensions are verified computationally, whether both classical and quantum distances are tabulated — **UNVERIFIABLE WITHOUT FULL TEXT**. |
| **Connection between tables and worked examples** | **UNVERIFIABLE WITHOUT FULL TEXT.** (Standard FFA papers cross-reference example numbers and generator data inside table rows or directly preceding each table, but we do not assert this for Article 102955 without reading it.) | Exact linkage between worked examples and summary tables in Article 102955 — **UNVERIFIABLE WITHOUT FULL TEXT**. |

---

## 4. Adaptable Original Presentation Ideas for Skew-Twist (No Copying)

Because Article 102955's full text is absent, we draw **original, FFA-appropriate presentation principles** strictly from: (a) the verified high-level FFA structure of Article 102955 (clear separation of algebraic theory from dedicated application/examples section, explicit EAQECC parameter reporting), (b) standard *Finite Fields and Their Applications* conventions, and (c) the repository's own `source_paper/main.tex` (`tab:nomenclature`, `tab:F8`, `tab:validation`), adapted originally for `main_research_paper.tex` without copying any published tables, examples, or text:

1. **Dedicated, Cleanly Organized Worked-Example Architecture (Original to Skew-Twist):**
   - Keep the algebraic theory (§§2–3) and EAQECC framework (§4) cleanly separated from the **explicit worked examples and summary tables**, mirroring FFA's standard flow (*Algebraic Setting $\to$ Duality & Hull Theorems $\to$ EAQECC Conversion $\to$ Explicit Verified Examples & Parameter Tables $\to$ Conclusion*).
   - Present **distinct thematic groups of examples** rather than a single homogeneous $\mathbb{F}_9$ pair:
     - *Group I (Classical $\kappa$-Galois hulls & $\sigma^2 \ne \mathrm{id}$ / $\varphi_3$ phenomena across diverse fields and regimes)*: explicit generator matrices $G$, explicit Gram blocks $\Gamma_1, \Gamma_2, \Gamma_3$, combined coupling-inclusive matrix $\widetilde{\Gamma}$, exact ranks, and exact hull dimensions verified independently against direct $\mathfrak{A}$-pairing.
     - *Group II (Coupling form $\varphi_3$ and $h_A \subsetneq \operatorname{rad}_\Omega$ separation)*: explicit $\lambda$-QT codes where omitting $\varphi_3$ or confusing $h_A$ with $\operatorname{rad}_\Omega$ provably changes the hull dimension or entanglement $c$.
     - *Group III (Eligible $\kappa = 0$ EAQECCs with useful nontrivial parameters $d_Q \ge 2$)*: across multiple finite fields $\mathbb{F}_q$ ($q \in \{4, 8, 9, 16, 25, 27\}$) and block lengths $n$, reporting full classical-to-quantum data and exact $d_Q$.
2. **Explicit Generator Matrix Display (Currently Missing in `main_research_paper.tex`):**
   - For every new worked example in the text, display the explicit generator vector(s) $g$ (and explicit $k \times 3n$ profile generator matrix $G$ in $\Phi$-coordinates, clearly labeling the $u \mid d^0 \mid d^1$ blocks) along with the field representation (e.g. $\mathbb{F}_q = \mathbb{F}_p[t]/\langle f(t)\rangle$ and element encoding table or polynomial notation).
3. **Structured Original Summary Tables (Currently 0 Tables in `main_research_paper.tex`):**
   - **Table 1 (Notation & Parameter Conventions — optional or compact):** Clear definitions of $\mathfrak{A}, D, \Phi, \varphi_1,\varphi_2,\varphi_3, \Gamma, \widetilde{\Gamma}, \Omega, h_\kappa, h_\Omega, c, K, d_{\mathfrak{A}}, d_{\mathrm{Gray}}, d_Q$ so zero convention ambiguity exists.
   - **Table 2 (Diverse Classical $\kappa$-Galois Hull Examples across Regimes A, B, C and $\kappa \ne 0$):** Columns: `Ex. # | \mathbb{F}_q | n | \lambda (Regime) | \kappa (\sigma^2=\mathrm{id}?) | Generator / Matrix G | k | \operatorname{rank}\Gamma | \operatorname{rank}\widetilde{\Gamma} | \dim h_\kappa(C) | \dim h_{\Omega} / Notes`.
   - **Table 3 (Coupling-Form $\varphi_3$ & Hull–$\Omega$-Radical Separation Witnesses):** Columns: `Ex. # | \mathbb{F}_q | n | \lambda | G | k | (\dim h_A, \dim\operatorname{rad}_\Omega) | (\dim h_{\text{no-}\varphi_3}) | \operatorname{rank}\Gamma_\Omega (c) | Effect of \varphi_3`.
   - **Table 4 (Verified $\kappa = 0$ EAQECC Constructions from Mixed-Alphabet $\lambda$-QT Codes):** Columns: `Ex. # | \mathbb{F}_q | n (N=3n) | \lambda (Regime) | Generator G | k_E | d_{\mathfrak{A}} / d_{\mathrm{Gray}} | (\dim h_A, \dim h_\Omega) | c=\operatorname{rank}\Gamma_\Omega | K | d_Q | EAQECC [[N,K,d_Q;c]]_q | Bound Status (BDH / Strict EA / MDS)`.
4. **Tight Cross-Linking Between Worked Examples and Tables:**
   - Every row of Tables 2–4 carries an explicit Example identifier (e.g. `Ex. 4.5`, `Ex. 4.7`, `Ex. 4.8`...) corresponding 1-to-1 with its displayed generator matrix $G$, explicit Gram matrix ($\Gamma_1, \Gamma_2, \Gamma_3, \widetilde{\Gamma}, \Gamma_\Omega$), explicit distance witness codeword(s), and deterministic script check ID.
   - Existing examples `[[6,5,2;1]]_9` (Ex. 4.5) and `[[6,4,1]]_9` (Ex. 4.7) are cleanly integrated/labeled as existing baseline examples so readers immediately see how the new examples extend the existing $\mathbb{F}_9, n=2$ baseline in field size, length, regime, $\kappa \ne 0$, and nontrivial EAQECC parameters.
5. **Reproducibility Footnote / Cross-Reference:**
   - Explicitly note in every table caption which verification script and check IDs regenerate every number in that table, strictly adhering to FFA rigor and the manuscript's existing proof-vs-computation discipline (`Remark 4.8`).
6. **Supervisor Action Item (Optional):**
   - If the supervisor has institutional/publisher access to *Finite Fields and Their Applications* Vol. 120, Article 102955 (`doi:10.1016/j.ffa.2026.102955`), uploading its PDF to the workspace will allow a direct presentation-layout comparison before manuscript revision.

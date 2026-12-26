# Phase 1A — Hostile Audit of Gram Matrices, Coupling $\varphi_3$-Omission, and $v^2=v$ Ablations (§5)

**Audit Scope:** Independently verify Gram matrices and coupling ablations across `EX-01`–`EX-15`, specifically auditing (a) $\varphi_3$-omission cases (`EX-01, EX-04, EX-05, EX-06`, and all other examples) and (b) $v^2=v$ ablations (`EX-01, EX-02, EX-03, EX-05, EX-15`, and all other examples), plus exposing the false $v^2 = \lambda$ ring statement and the mismatch between Phase 1's `v^2=v` ablation and true Remark 2.8(ii) $D_{\mathrm{idem}} = \mathbb{F}_q[u]/\langle u^2 - u \rangle$.

---

## 1. Gram Matrix Convention Audit (Right-Slot $\widetilde{\Gamma}$ vs Untransposed $\Gamma$)

In `main_research_paper.tex` Definition 2.6 (`L427–443`) and Theorem 3.5 (`L666–725`):
- $(\Gamma_i)_{a,b} = \varphi_i(b_a, b_b)$ for $i \in \{1,2,3\}$.
- $\Gamma = (\Gamma_1 \mid \Gamma_2 \mid \Gamma_3) \in \mathbb{F}^{k \times 3k}$ (vertical stacking $[\Gamma_1; \Gamma_2; \Gamma_3]$ has the exact same rank as $\Gamma$).
- $\widetilde{\Gamma} = (\Gamma_1^{\mathsf T} \mid \Gamma_2^{\mathsf T} \mid \Gamma_3^{\mathsf T}) \in \mathbb{F}^{k \times 3k}$ is the **right-slot** Gram matrix of Theorem 3.5(b): $t^\sigma \cdot \widetilde{\Gamma} = 0$.
- Note that $\Gamma$ and $\widetilde{\Gamma}$ have equal entries iff $\Gamma_1, \Gamma_2, \Gamma_3$ are all symmetric, and always have equal rank ($\operatorname{rank}\widetilde{\Gamma} = \operatorname{rank}\Gamma$).
- **Independent Verification on `EX-01`–`EX-15`:** Our third-route engine independently computed $\Gamma_1, \Gamma_2, \Gamma_3, \Gamma, \widetilde{\Gamma}$ and verified:
  - $\Gamma \ne \widetilde{\Gamma}$ on exactly the 4 non-involutory $\sigma^2 \ne \mathrm{id}$ examples where $\Gamma_i$ is non-symmetric: **`EX-01`, `EX-04`, `EX-05`, `EX-06`**. On all other 11 examples, $\Gamma = \widetilde{\Gamma}$ identically.
  - **Minor presentation check in `REGISTER` Item 13:** On `EX-01, EX-04, EX-05, EX-06`, `generate_phase1_reports.py` L343 correctly printed both $\widetilde{\Gamma}$ and $\Gamma$ separately; on the other 11 examples it printed `"identical to \widetilde{\Gamma} on this code"` — verified exact on all 15.

---

## 2. Complete Independent Verification of Coupling Ablations ($\varphi_3, \varphi_2, \varphi_1$) and Ring Ablations

Our independent engine computed SIX distinct ablation dimensions on every single example `EX-01`–`EX-15`:
1. **True manuscript ring $D = \mathbb{F}_q[v]/\langle v^2\rangle$** ($v^2 = 0$ always): $\dim h_\kappa(C) = k - \operatorname{rank}(\widetilde{\Gamma})$.
2. **Omit coupling $\varphi_3$ (field corner $v = 0$, keep only $\varphi_1, \varphi_2$):** $\dim h_{\text{omit }\varphi_3} = k - \operatorname{rank}(\Gamma_1^{\mathsf T} \mid \Gamma_2^{\mathsf T})$.
3. **Omit $\varphi_2$:** $k - \operatorname{rank}(\Gamma_1^{\mathsf T} \mid \Gamma_3^{\mathsf T})$.
4. **Omit $\varphi_1$:** $k - \operatorname{rank}(\Gamma_2^{\mathsf T} \mid \Gamma_3^{\mathsf T})$.
5. **Phase 1's `"idempotent v^2=v"` ablation** (replacing $\varphi_3$ by $\langle d^1, (d')^1 \rangle_\sigma$, leaving $\varphi_1, \varphi_2$ unchanged).
6. **TRUE Remark 2.8(ii) idempotent ring $D_{\mathrm{idem}} = \mathbb{F}_q[u]/\langle u^2 - u \rangle$** (direct $\mathfrak{A}_{\mathrm{idem}} = \mathbb{F}_q \times D_{\mathrm{idem}}$ multiplication $(a+ub)(c+ud) = (ac+bd) + u(ad+bc+bd)$, which modifies **BOTH** $\varphi_2^{\text{idem}} = \langle d^0, (d')^0\rangle_\sigma + \langle d^1, (d')^1\rangle_\sigma$ AND $\varphi_3^{\text{idem}} = \varphi_3$!).
7. **Erroneous $v^2 = \lambda$ ring $D_{\text{alt}} = \mathbb{F}_q[v]/\langle v^2 - \lambda \rangle$** (the relation falsely printed in Phase 1's `item_4`!).

| ID | $\mathbb{F}_q, n, \lambda, \kappa$ | **True $v^2=0$ $\dim h$** | **Omit $\varphi_3$** ($\Delta$) | Omit $\varphi_2$ | Omit $\varphi_1$ | **Phase 1 `v^2=v`** | **TRUE $D_{\mathrm{idem}}$ (Rem 2.8(ii))** ($\Delta$ vs True!) | **Erroneous $v^2=\lambda$ ring** ($\Delta$ vs True!) | Phase 1 Claim Correct? |
|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| **EX-01** | $\mathbb{F}_8, 2, 3, 1$ | **1** | **2** (`+1`) | 1 | 1 | **0** (`-1`) | **0** (`-1`) | **0** (`-1`) | $\varphi_3$ **YES**; $v^2=v$ **PARTIAL** |
| **EX-02** | $\mathbb{F}_8, 2, 3, 1$ | **1** | 1 (`0`) | 1 | **3** (`+2`) | **0** (`-1`) | **0** (`-1`) | **0** (`-1`) | $\varphi_3$ **YES**; $v^2=v$ **PARTIAL** |
| **EX-03** | $\mathbb{F}_4, 2, 2, 1$ | **2** | 2 (`0`) | 2 | **4** (`+2`) | **0** (`-2`) | **0** (`-2`) | **0** (`-2`) | $\varphi_3$ **YES**; $v^2=v$ **PARTIAL** |
| **EX-04** | $\mathbb{F}_9, 2, 3, 1$ | **2** | **4** (`+2`) | 2 | 2 | 2 (`0`) | **1** (**`-1`!**) | **1** (**`-1`!**) | $\varphi_3$ **YES**; $v^2=v$ **INCORRECT!** |
| **EX-05** | $\mathbb{F}_{27}, 3, 2, 1$ | **1** | **2** (`+1`) | 1 | 1 | **0** (`-1`) | **0** (`-1`) | **0** (`-1`) | $\varphi_3$ **YES**; $v^2=v$ **PARTIAL** |
| **EX-06** | $\mathbb{F}_{16}, 2, 1, 1$ | **1** | **3** (`+2`) | 1 | 1 | 1 (`0`) | **0** (**`-1`!**) | **0** (**`-1`!**) | $\varphi_3$ **YES**; $v^2=v$ **INCORRECT!** |
| **EX-07** | $\mathbb{F}_4, 4, 1, 0$ | **1** | 1 (`0`) | 1 | 1 | 1 (`0`) | 1 (`0`) | 1 (`0`) | **YES** |
| **EX-08**–**EX-14** | (7 LCD codes, $\kappa=0$) | **0** | 0 (`0`) | 0 | 0 | 0 (`0`) | 0 (`0`) | 0 (`0`) | **YES** |
| **EX-15** | $\mathbb{F}_4, 3, 1, 0$ | **3** | 3 (`0`) | 3 | **5** (`+2`) | **0** (`-3`) | **0** (`-3`) | **0** (`-3`) | $\varphi_3$ **YES**; $v^2=v$ **PARTIAL** |

---

## 3. Hostile Findings on $\varphi_3$-Omission (`EX-01, EX-04, EX-05, EX-06`)

1. **Verified Exact:** Omitting the mixed-slot coupling $\varphi_3(x,y) = \langle d^0, (d')^1\rangle_\sigma + \langle d^1, (d')^0\rangle_\sigma$ **strictly increases** $\dim h_\kappa(C)$ on **4/15 examples**, and those 4 examples are **EXACTLY `EX-01` ($1\to 2$), `EX-04` ($2\to 4$), `EX-05` ($1\to 2$), and `EX-06` ($1\to 3$)**!
2. **Additional Omission Findings Verified:** Omitting $\varphi_1$ strictly increases $\dim h_\kappa(C)$ on `EX-02` ($1\to 3$), `EX-03` ($2\to 4$), and `EX-15` ($3\to 5$). Omitting $\varphi_2$ changes $\dim h_\kappa(C)$ on 0/15 examples.
3. **Crucial Conceptual Nuance:** Notice that ALL 4 examples where omitting $\varphi_3$ changes $\dim h_\kappa(C)$ (`EX-01, EX-04, EX-05, EX-06`) have **$\kappa = 1$ ($\sigma \ne \mathrm{id}$)**! On all 9 $\kappa=0$ examples (`EX-07`–`EX-15`), omitting $\varphi_3$ changed $\dim h$ on **0/9** examples! Does $\varphi_3$ EVER change $\dim h_0(C)$ when $\kappa=0$? Let us note that in $\kappa=0$, $\Omega = \varphi_1 + \varphi_2 + \varphi_3$ IS a single scalar form, so $h_0(C) = C \cap C^{\perp_\Omega}$ has dimension $k - \operatorname{rank}(\Gamma_\Omega)$, whereas omitting $\varphi_3$ replaces $\Omega$ by $\varphi_1 + \varphi_2 = \langle u, u'\rangle + \langle d^0, (d')^0\rangle$ (which still differs from $\Omega$ whenever $C$ couples $d^0$ and $d^1$!). Phase 1's 9 $\kappa=0$ examples simply happened to not exhibit a $\kappa=0$ $\varphi_3$-omission jump, though Theorem 3.5's coupling $\varphi_3$ IS essential in general (both at $\kappa\ne0$ and $\kappa=0$).

---

## 4. Hostile Findings on $v^2=v$ Ablations (`EX-01, EX-02, EX-03, EX-05, EX-15`) — TWO MAJOR DEFECTS

1. **Defect A — Misidentification of Remark 2.8(ii) $D_{\mathrm{idem}}$:**
   - In `main_research_paper.tex` Remark 2.8(ii), the idempotent dual-number ring is $D_{\mathrm{idem}} = \mathbb{F}_q[u]/\langle u^2 - u \rangle$, whose multiplication is
     $$(a + ub)(c + ud) = (ac + bd) + u(ad + bc + bd),$$
     so the pairing in $\mathfrak{A}_{\mathrm{idem}} = \mathbb{F}_q \times D_{\mathrm{idem}}$ is
     $$\langle x, y \rangle_0^{\text{idem}} = \Big(\varphi_1 \;\Big|\; (\varphi_2 + \langle d^1, (d')^1\rangle_\sigma) + u\,\varphi_3\Big).$$
   - Phase 1 (`engine_a.py`, `engine_b.py`, `PHASE1_FINAL_REPORT.md` L154, `generate_phase1_reports.py` L661) instead replaced ONLY $\varphi_3$ by $\langle d^1, (d')^1\rangle_\sigma$ while leaving $\varphi_2$ unchanged!
   - **Consequence proved by our independent third-route audit:** Phase 1 falsely claimed that the idempotent ring does **NOT** change hull dimension on `EX-04` ($2\to 2$) and `EX-06` ($1\to 1$). In fact, under the **TRUE Remark 2.8(ii) ring $D_{\mathrm{idem}}$**, the hull dimension **STRICTLY CHANGES on 7/15 examples**, including **`EX-04` ($2 \to 1$)** and **`EX-06` ($1 \to 0$)**! (The 5 examples highlighted by the supervisor — `EX-01` $1\to 0$, `EX-02` $1\to 0$, `EX-03` $2\to 0$, `EX-05` $1\to 0$, `EX-15` $3\to 0$ — ARE verified to drop to $0$ under BOTH Phase 1's ablation AND true $D_{\mathrm{idem}}$!)
2. **Defect B — False `v^2 = \lambda` Ring Statement Printed in ALL 15 Phase 1 Examples:**
   - `main_research_paper.tex` L272 strictly defines $D = \mathbb{F}_q[v]/\langle v^2 \rangle$ (**$v^2 = 0$ ALWAYS**!). The parameter $\lambda \in \mathbb{F}_q^\times$ is the $\lambda$-constacyclic shift parameter $T_\lambda$, **NOT** the defining ideal of $D$!
   - Yet `verify_phase1_suite.py` L276 wrote `"ideal_relation": f"v^2 = {fmt_elem_a(FA, lam)} in D = F_{FA.q} + v F_{FA.q}"`, which appears in **`phase1_examples_data.json` AND `PHASE1_EXAMPLES_REGISTER.md` Item 5 for ALL 15 EXAMPLES** (e.g., `EX-01`: `v^2 = 3 (α + 1) in D = F_8 + v F_8`, `EX-03`: `v^2 = 2 (α) in D = F_4 + v F_4`, etc.)!
   - Even more damningly, our independent computation (`err_v2eqlam` column above) proves that if one actually used $v^2 = \lambda$ in $D_{\text{alt}} = \mathbb{F}_q[v]/\langle v^2 - \lambda\rangle$, the hull dimension would differ from Phase 1's own reported values on **`EX-04` ($2\to 1$), `EX-06` ($1\to 0$), and `EX-15` ($3\to 0$)**! Thus Item 4/5 is **factually false and internally inconsistent with Phase 1's own computations**.

---

## 5. Verdict on §5

- **$\varphi_3$-omission on `EX-01, EX-04, EX-05, EX-06`:** **VERIFIED EXACTLY** by independent third route.
- **$v^2=v$ ablation on `EX-01, EX-02, EX-03, EX-05, EX-15`:** **VERIFIED** (hull collapses to $0$ in all 5 under both ablations), **HOWEVER** Phase 1's implementation of the $v^2=v$ ablation does NOT match true Remark 2.8(ii) $D_{\mathrm{idem}}$ (falsely missing jumps on `EX-04` and `EX-06`), AND Phase 1's JSON/Register falsely assert `v^2 = \lambda in D` on all 15 examples!

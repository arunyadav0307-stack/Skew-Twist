# Phase 5.2 — Independent Verification of the General Hull-Dimension Theorem

Date: 2026-12-24 (UTC). Branch: `arena/acd50401-skew-twist`. Base at start: `0578b60` (= origin). Scope, as commissioned: a narrowly scoped independent mathematical confirmation of Theorem 3.5(a) — no rewriting of the paper, no broad audit, no new literature search. **The manuscript was not changed: no genuine mathematical defect was found.** One wrong equation number in the Phase 5.1 document (not in the manuscript) is corrected in place; see §6.

---

## 1. Independent reconstruction of the proof (from the definitions, not from the manuscript proof)

Definitions used, quoted from the current manuscript text as found (Definition 2.1 and the setting paragraphs): 𝔽 = 𝔽_q, q = p^m, m ≥ 2, κ with 0 ≤ κ < m, σ = σ_κ : x ↦ x^{p^κ} ∈ Aut(𝔽); D = 𝔽[v]/⟨v²⟩; 𝔄 = 𝔽 × D; M = 𝔽ⁿ × Dⁿ; the pairing

  ⟨x,y⟩_κ = Σᵢ aᵢ(a'ᵢ)^σ + Σᵢ dᵢ(d'ᵢ)^σ ∈ 𝔄,  x = (a|d), y = (a'|d'),

C^{⊥_κ} = {y ∈ M : ⟨c,y⟩_κ = 0 for all c ∈ C} (c in the left slot, the hull element y in the right slot), h_κ(C) = C ∩ C^{⊥_κ}; Φ(a|d⁰+vd¹) = (a, d⁰, d¹) is the profile map, an 𝔽-linear bijection M → 𝔽^{3n}; ⟨u,w⟩_σ = Σᵢ uᵢwᵢ^σ; and the forms on 𝔽^{3n}, additive in both slots, 𝔽-linear in the left slot, σ-semilinear in the right slot:

  φ₁(x,y) = ⟨x¹,y¹⟩_σ,  φ₂(x,y) = ⟨x²,y²⟩_σ,  φ₃(x,y) = ⟨x²,y³⟩_σ + ⟨x³,y²⟩_σ.

The derivation below was written before comparing with the manuscript proof.

**Setting.** Let C ⊆ M be 𝔽-linear, dim_𝔽 C = k. Choose an 𝔽-basis c₁,…,c_k of C and put bₐ := Φcₐ; since Φ is an 𝔽-linear bijection, {bₐ} is an 𝔽-basis of Φ(C). For x ∈ C write x = Σₐ tₐ cₐ with unique t = (tₐ) ∈ 𝔽^{1×k} (the coefficient vector); since Φ is 𝔽-**linear** (immediate from its formula: Φ(αx+α'x') = αΦx + α'Φx′), z := Φx = Σₐ tₐ bₐ with **untwisted** coefficients.

**Step 1 (hull condition).** By the definition of the dual, x ∈ h_κ(C) ⟺ x ∈ C and ⟨c,x⟩_κ = 0 for all c ∈ C. The hull element x occupies the **right** slot; c ranges over C in the **left** slot.

**Step 2 (from 𝔄-vanishing to the three forms).** For c = (α | γ⁰+vγ¹) and x = (a | d⁰+vd¹), the two summands of the pairing are Σᵢ αᵢaᵢ^σ ∈ 𝔽 and Σᵢ γᵢdᵢ^σ ∈ D with γᵢ = γ⁰ᵢ+vγ¹ᵢ, dᵢ = d⁰ᵢ+vd¹ᵢ, where σ acts on D by (d⁰+vd¹)^σ = (d⁰)^σ + v(d¹)^σ. Expanding the D-product and using v² = 0:

  ⟨c,x⟩_κ = ( Σᵢ αᵢaᵢ^σ  |  Σᵢ γ⁰ᵢ(d⁰ᵢ)^σ + v·Σᵢ (γ⁰ᵢ(d¹ᵢ)^σ + γ¹ᵢ(d⁰ᵢ)^σ) ).

With Φc = (α,γ⁰,γ¹) and Φx = (a,d⁰,d¹) this is exactly ( φ₁(Φc,Φx) | φ₂(Φc,Φx) + v·φ₃(Φc,Φx) ). Since 𝔄 = 𝔽 × D is a product ring, the element vanishes iff its 𝔽-part vanishes and its D-part vanishes; and g⁰ + vg¹ = 0 in D iff g⁰ = g¹ = 0 (1, v is an 𝔽-basis of D). Hence ⟨c,x⟩_κ = 0 ⟺ φᵢ(Φc,Φx) = 0 for i = 1,2,3 — re-derivation of Lemma 2.5, valid for every κ, with no slot exchange. **Slot check:** c is the left argument of each φᵢ, x the right argument — the same slot order as in the pairing.

So: x ∈ h_κ(C) ⟺ x ∈ C and φᵢ(Φc,Φx) = 0 for all c ∈ C and i = 1,2,3. (∗)

**Step 3 (reduction to basis pairs).** {Φc : c ∈ C} = Φ(C) = span_𝔽{b₁,…,b_k} (Φ linear, {cₐ} a basis). Each φᵢ(·,Φx) is additive and 𝔽-linear in the left slot (definition of the forms). Therefore φᵢ(Φc,Φx) = 0 for all c ∈ C ⟺ φᵢ(b_b,z) = 0 for all b ∈ {1,…,k} and i ∈ {1,2,3}, where z = Φx. (Note this step uses left-slot **linearity**, never semilinearity — the left slot is untwisted.)

**Step 4 (the coefficient expansion — where σ enters).** φᵢ is additive and σ-semilinear in the right slot: φᵢ(u,αv) = α^σ φᵢ(u,v) — check on the definitions: φ₁(u,αv) = Σuⱼ(αvⱼ)^σ = α^σφ₁(u,v); likewise φ₂; φ₃(u,αv) = ⟨u²,αv³⟩_σ+⟨u³,αv²⟩_σ = α^σφ₃(u,v). Since z = Σₐ tₐ bₐ sits in the **right** slot of φᵢ(b_b,·):

  φᵢ(b_b,z) = φᵢ(b_b, Σₐ tₐ bₐ) = Σₐ (tₐ)^σ φᵢ(b_b,bₐ).

The coefficients therefore become **tₐ^σ** — one application of σ, because a coefficient in the right slot of a σ-semilinear form is extracted twisted: ⟨u,αv⟩_σ = Σuⱼ(αvⱼ)^σ = α^σ⟨u,v⟩_σ. Not tₐ (that would require the coefficient in the left slot) and not tₐ^{σ⁻¹} (σ⁻¹ appears only as the inverse of the coefficient map t ↦ t^σ, never in the condition itself).

**Step 5 (the kernel condition and the matrix Γ̃).** Define the Gram blocks Γᵢ = (φᵢ(bₐ,b_b))_{a,b} (i = 1,2,3) — entry in row a, column b is φᵢ(bₐ,b_b): first index = left argument, second index = right argument, exactly as "(φᵢ(bₐ,b_b))_{a,b}" is standardly read. In Step 4 the value φᵢ(b_b,bₐ) has left argument b_b (row index **b**) and right argument bₐ (column index **a**), i.e. φᵢ(b_b,bₐ) = (Γᵢ)_{ba}. Hence the hull condition of (∗) becomes: for every i and b,

  Σₐ tₐ^σ (Γᵢ)_{ba} = 0.  (∗∗)

Collect these into a matrix: (∗∗) says precisely t^σ·Γ̃ = 0, where Γ̃ = (Γ₁ᵀ | Γ₂ᵀ | Γ₃ᵀ) ∈ 𝔽^{k×3k}. Dimensional and index check: each Γᵢᵀ is k×k, so Γ̃ is k×3k; (Γ̃)_{a,(i,b)} = (Γᵢᵀ)_{ab} = (Γᵢ)_{ba}; for the row vector t^σ ∈ 𝔽^{1×k} the product t^σ·Γ̃ ∈ 𝔽^{1×3k} is well formed, and its (i,b)-entry is Σₐ tₐ^σ (Γ̃)_{a,(i,b)} = Σₐ tₐ^σ (Γᵢ)_{ba} — exactly (∗∗). So, for x = Σₐ tₐ cₐ:

  x ∈ h_κ(C) ⟺ t^σ·Γ̃ = 0.  (∗∗∗)

**Step 6 (the dimension count).** The map λ : 𝔽^k → C, t ↦ Σₐ tₐ cₐ is an 𝔽-linear isomorphism (basis), so dim_𝔽 h_κ(C) = dim_𝔽 S where S := {t ∈ 𝔽^{1×k} : t^σ·Γ̃ = 0}. Consider the map

  μ : 𝔽^{1×k} → 𝔽^{1×3k},  μ(s) = s·Γ̃.

μ is 𝔽-linear: μ(s+s′) = s·Γ̃+s′·Γ̃ and μ(αs) = (αs)·Γ̃ = α(s·Γ̃), matrix multiplication being 𝔽-linear in the left factor. Its domain has dimension k and its codimension… its codomain is 𝔽^{1×3k}; its image is the span of the rows of Γ̃ (the row space), so rank(μ) = row rank(Γ̃) = rank(Γ̃). Rank–nullity for μ (an 𝔽-linear map between finite-dimensional 𝔽-spaces) gives dim_𝔽 ker(μ) = k − rank_𝔽(Γ̃), where ker(μ) = {s : s·Γ̃ = 0} =: T.

Now the coefficient map τ : 𝔽^{1×k} → 𝔽^{1×k}, τ(t) = t^σ (entrywise σ). It is **additive and σ-semilinear** — τ(αt) = (αt)^σ = α^σ t^σ = α^στ(t) — hence not 𝔽-linear unless σ = id, but it is a **bijection** with inverse τ⁻¹(s) = s^{σ⁻¹} entrywise (σ ∈ Aut(𝔽)). By (∗∗∗), S = τ⁻¹(T). S is an 𝔽-subspace: (t+t′)^σ·Γ̃ = (t^σ+t′^σ)·Γ̃ = 0 and (αt)^σ·Γ̃ = α^σ(t^σ·Γ̃) = 0. Its dimension equals that of T: if s¹,…,s^d is an 𝔽-basis of T (d = dim T), put tʲ := (sʲ)^{σ⁻¹}; then span_𝔽{t¹,…,t^d} ⊆ S because (Σαⱼtʲ)^σ = Σαⱼ^σ sʲ ∈ T, and conversely t ∈ S ⟹ t^σ = Σcⱼsʲ ⟹ t = Σcⱼ^{σ⁻¹}tʲ; and {tʲ} is 𝔽-independent (Σαⱼtʲ = 0 ⟹ Σαⱼ^σ sʲ = 0 ⟹ αⱼ^σ = 0 ⟹ αⱼ = 0). Hence dim_𝔽 S = d = dim_𝔽 T = k − rank_𝔽(Γ̃), and therefore

  dim_𝔽 h_κ(C) = k − rank_𝔽(Γ̃).

**Basis-independence.** The argument used an arbitrary basis {cₐ} of C (equivalently {bₐ} of Φ(C)), and the left-hand side dim_𝔽 h_κ(C) is defined without any basis; hence k − rank_𝔽(Γ̃), and in particular rank_𝔽(Γ̃), is independent of the chosen basis. No property of λ, n, xⁿ−λ, T_λ-invariance, freeness or coprimality was used anywhere: the derivation holds for **every 𝔽-linear C ⊆ M, every κ, in Regimes A, B and C**. The generator form (b) follows from (∗∗∗) and z = Σtₐbₐ. The σ² = id clause checks out independently: (φᵢ(u,v))^σ = Σ(uⱼ)^σ vⱼ^{σ²} and φᵢ(v,u) = Σ(uⱼ)^σ vⱼ agree for all u,v iff σ² = id; then (Γᵢ)_{ba} = (φᵢ(bₐ,b_b))^σ, so Γ̃ = Γ^σ entrywise; entrywise σ preserves rank, and (t·Γ)^σ = t^σ·Γ̃, so t^σ·Γ̃ = 0 ⟺ t·Γ = 0. ∎

**Verdict of the reconstruction:** the formula dim_𝔽 h_κ(C) = k − rank_𝔽(Γ̃) with Γ̃ = (Γ₁ᵀ|Γ₂ᵀ|Γ₃ᵀ) is proved for every 𝔽-linear C ⊆ M, every κ, every regime, by an argument that is complete on its face.

## 2. The semilinear coefficient step — item-by-item

- **Correct slot throughout:** yes. The hull element x is in the right slot of ⟨c,x⟩_κ (Definition 2.1); after expansion, x is the right argument of each φᵢ(Φc,Φx); the coefficient vector t is the coordinate vector of x, so its entries sit in the **right** argument of φᵢ(b_b,·) and pick up σ. The basis elements b_b sit in the left (linear) argument and stay untwisted. Every occurrence of σ in (∗∗)/(∗∗∗) is accounted for by the right-slot placement, once.
- **t^σ, not t or t^{σ⁻¹}:** yes — derived in Step 4 directly from φᵢ(u,αv) = α^σφᵢ(u,v). The inverse twist t^{σ⁻¹} appears only as τ⁻¹(s) = s^{σ⁻¹} in the dimension argument, where it is correct and necessary.
- **t ↦ t^σ linear or semilinear as appropriate:** it is σ-**semilinear** (additive, τ(αt) = α^στ(t)), hence not 𝔽-linear unless σ = id; it is a bijection with inverse entrywise σ⁻¹; and the solution set S = {t : t^σ·Γ̃ = 0} is nevertheless an 𝔽-subspace (checked directly above), which is what rank–nullity needs after transport through the bijection.
- **Inverse correctly identified:** τ⁻¹(s) = s^{σ⁻¹} entrywise — correct (τ(s^{σ⁻¹}) = s).
- **Kernel dimension exactly k − rank Γ̃:** yes, via the explicit 𝔽-linear map μ : 𝔽^{1×k} → 𝔽^{1×3k}, μ(s) = s·Γ̃ (domain 𝔽^{1×k}, codomain 𝔽^{1×3k}), rank(μ) = rank(Γ̃) (image = row space of Γ̃), rank–nullity dim ker μ = k − rank Γ̃, and dim S = dim ker μ by the explicit basis transport {sʲ} ↦ {tʲ = (sʲ)^{σ⁻¹}}.
- **Matrix dimensions and row/column indexing at every step:** Γᵢ ∈ 𝔽^{k×k}; Γ̃ = (Γ₁ᵀ|Γ₂ᵀ|Γ₃ᵀ) ∈ 𝔽^{k×3k}; (Γᵢ)_{ab} = φᵢ(bₐ,b_b) (row a = left argument); φᵢ(b_b,bₐ) = (Γᵢ)_{ba}; (Γ̃)_{a,(i,b)} = (Γᵢᵀ)_{ab} = (Γᵢ)_{ba}; t^σ ∈ 𝔽^{1×k}; t^σ·Γ̃ ∈ 𝔽^{1×3k} with (i,b)-entry Σₐtₐ^σ(Γᵢ)_{ba}. All consistent, and the entry formula matches the matrix size — so the product is well formed and the identification (∗∗) ⟺ t^σ·Γ̃ = 0 is exact.

## 3. Independent verification of the counterexample (hand calculation and fresh implementation)

Data reported in Phase 5.1: 𝔽₂₇ = 𝔽₃[w]/⟨w³ − w + 1⟩, κ = 1, σ : x ↦ x³ (so σ² ≠ id), n = 2; b₁ = (0,w,0), b₂ = (0,0,u) in profile coordinates, with w = ((0,0,1),(1,2,1)) and u = ((0,0,1),(0,1,0)) ∈ 𝔽₂₇² (elements written as coefficient triples in the basis 1, w, w²); C = Φ⁻¹(span{b₁,b₂}).

**Hand calculation.** σ on triples: (a+bw+cw²)³ = a + bw³ + cw⁶ (Frobenius, char 3); w³ = w−1 = 2+w, w⁶ = (w³)² = w²+w+1, so σ((a,b,c)) = (a+2b+c, b+c, c). Then w₀^σ = σ((0,0,1)) = (1,1,1), w₁^σ = σ((1,2,1)) = (0,0,1), u₀^σ = (1,1,1), u₁^σ = σ((0,1,0)) = (2,1,0). Hence q := ⟨w,w⟩_σ = w₀w₀^σ + w₁w₁^σ = w²·w⁶ + (1+2w+w²)·w² = w⁸ + (w²+2w³+w⁴) = (2,0,2) + (1,1,2) = (0,1,1); ⟨w,u⟩_σ = w₀u₀^σ + w₁u₁^σ = w⁸ + (1+2w+w²)(2+w) = (2,0,2)+(1,0,1) = 0; ⟨u,w⟩_σ = u₀w₀^σ + u₁w₁^σ = w⁸ + w·w² = w⁸+w³ = (2,0,2)+(2,1,0) = (1,1,2). Therefore Γ₁ = 0, Γ₂ = [[q,0],[0,0]] with q = (0,1,1), Γ₃ = [[0,0],[r,0]] with r = (1,1,2), and as 2×6 matrices Γ has rows (0,0,q,0,0,0), (0,0,0,0,r,0) — rank 2 — while Γ̃ has rows (0,0,q,0,0,r), (0,…,0) — rank 1. Hull by hand: (∗∗) reads t₁^σ·(q,r-combination)… explicitly t^σ·Γ̃ = t₁^σ·(0,0,q,0,0,r), which vanishes iff t₁ = 0 (q, r ≠ 0); so h = span{b₂}, dim h = 1 = 2 − 1 = k − rank Γ̃. Left-slot set: φᵢ(x,Φc)-conditions read t·Γ = (0,0,t₁q,0,t₂r,0) = 0 iff t₁ = t₂ = 0; so L = 0, dim L = 0 = k − rank Γ, and h ≠ L. Every value matches the Phase 5.1 report.

**Fresh implementation** (`phase52/verify52.py`, written from scratch for this phase; field inverse by brute-force scan over all 27 elements — no exponentiation; rank computed by two independent methods, Leibniz determinants of all minors and incremental column-span enumeration; the hull computed by direct membership tests with the 𝔄-valued pairing of Definition 2.1, never through the forms). Results:

- Field polynomial w³ − w + 1: no root in 𝔽₃, hence irreducible (cubic) ✓; 27 elements; every nonzero element has a unique brute-force inverse; commutative, associative, distributive (400 random triples); Fermat x²⁶ = 1 for x ≠ 0 (consistency check) ✓.
- σ : x ↦ x³ is a ring automorphism of 𝔽₂₇; σ² ≠ id; σ³ = id — so κ = 1 is within the standing range 0 ≤ κ < m = 3 ✓.
- Code: dim C = 2, |C| = 729 (enumerated) ✓; the pairing of Definition 2.1 is 𝔽-linear in the left slot and σ-semilinear in the right slot (spot-checked) ✓.
- **Hull by direct membership tests over all 729×729 pairs**: |h| = 27, dim h = 1, and h = span{b₂} exactly ✓.
- Lemma 2.5 re-checked independently: the 𝔄-valued pairing equals (φ₁,φ₂,φ₃) on 200 random pairs ✓.
- **Old left-slot set**: |L| = 1, dim L = 0; h ≠ L ✓.
- **Γ and Γ̃** (from the forms on the basis): Γ₁ = 0, Γ₂ = [[(0,1,1),0],[0,0]], Γ₃ = [[0,0],[(1,1,2),0]] ✓ — identical to the hand calculation; Γ rows = [(0,0,(0,1,1),0,0,0),(0,0,0,0,(1,1,2),0)], Γ̃ rows = [(0,0,(0,1,1),0,0,(1,1,2)), 0-row] ✓.
- **Ranks, two independent methods**: rank Γ = 2 (minors: 2; span enumeration: 2); rank Γ̃ = 1 (minors: 1; span enumeration: 1) ✓.
- Theorem 3.5(a) on this code: dim h = 1 = k − rank Γ̃ = 1 ✓ (true); old Γ-form: k − rank Γ = 0 ≠ 1 = dim h ✓ (false here); left-slot identity: dim L = 0 = k − rank Γ ✓.
- **λ and QT invariance** (settled for every λ, not just tested values): the profile image W = span{b₁,b₂} is T_λ^{⊕3}-invariant iff T_λw = αw and T_λu = βu (immediate from the block structure and w,u ≠ 0), which holds iff λ = (w₀/w₁)² = (u₀/u₁)². The two candidates are (1,1,2) and (0,0,1) — different — and direct tests over **all 26 λ ∈ 𝔽₂₇^×** confirm: **no λ makes C T_λ-invariant**. The example is therefore not λ-QT for any λ ∈ 𝔽₂₇^×; this strengthens the Phase 5.1 wording ("not T_λ-invariant for the tested λ") to a complete determination and confirms the Phase 5.1 conclusion that this example by itself does not refute the old formula inside the λ-QT class — the manuscript asserts no λ-QT claim for it, and none is needed.

Additional independent corroboration of the theorem with the manuscript's exact conventions: on 58 random λ-QT codes over 𝔽₂₇ at κ = 1 (σ² ≠ id), k = 2, with the hull computed by direct 𝔄-valued pairing membership over all c ∈ C, dim h = k − rank Γ̃ held in 58/58 cases (rank by fresh minors computation), and the generator set {Σtₐbₐ : t^σ·Γ̃ = 0} with (Γ̃)_{a,(i,b)} = (Γᵢ)_{ba} equalled Φ(h) in 58/58 cases (0 failures, 0 mismatches). These computations corroborate the index conventions in action; they do not replace the proof in §1, which is complete on its own.

## 4. Comparison with the current manuscript

Read in their actual current form: Definition 2.1 (pairing, dual, hull; and Definition 2.6 for the Gram matrices), the forms (2.4) with the shorthand declaration, Lemma 2.5, Theorem 3.3 with the slot-convention remark, Theorem 3.5 (statement and proof), Proposition 3.12(a). The compiled document’s `.aux` confirms the numbering exactly as stated in Phase 5.1: def:pairing → 2.1, eq:forms → 2.4, eq:Gamma → 2.6, thm:radical → 3.3, lem:dual-dim → 3.4, thm:dim → 3.5, rem:dim-status → 3.6, thm:regimeA → 3.9, cor:regimeA → 3.10, prop:sharp → 3.11, prop:criteria → 3.12, rem:criteria-status → 3.13, and the slot-convention remark correctly has **no** number. (An apparent "Then16(a)" in my PDF text extraction was investigated and is an artifact of crude stream concatenation: the sentence spans the page-15/16 boundary and the folio 16 is extracted between the fragments; the `.aux` is authoritative and correct.)

- **Does the independent derivation match every step of the manuscript proof?** Yes, step for step. Manuscript proof steps ↔ derivation above: (i) parametrisation z = Σtₐbₐ = Btᵀ, t unique ↔ Step 4; (ii) "Φ 𝔽-linear bijection, Φ(h) = Φ(C)∩Φ(C^{⊥_κ})" ↔ Step 6/Step 1; (iii) "Φ⁻¹(z) ∈ C^{⊥_κ} iff ⟨c,Φ⁻¹(z)⟩_κ = 0 ∀c" ↔ Step 1, correct slots (c left, hull element right); (iv) "by Lemma 2.5 … iff φᵢ(Φc,z) = 0 ∀c,i" ↔ Step 2; (v) "{Φc} = Φ(C) = span{bₐ}, φᵢ additive and 𝔽-linear in the left slot ⟺ φᵢ(b_b,z) = 0 ∀b,i" ↔ Step 3 (left-slot linearity, untwisted — correct); (vi) "by additivity and right-slot σ-semilinearity, φᵢ(b_b,z) = Σtₐ^σφᵢ(b_b,bₐ) = Σtₐ^σ(Γᵢ)_{ba} = 0 ⟺ t^σ·Γ̃ = 0, because (t^σ·Γ̃)_{(i,b)} = Σtₐ^σ(Γᵢ)_{ba}" ↔ Steps 4–5 (coefficients tₐ^σ once, right slot; (Γᵢ)_{ba} matches (Γᵢ)_{ab} = φᵢ(bₐ,b_b); (Γ̃)_{a,(i,b)} = (Γᵢ)_{ba} matches Γ̃ = (Γ₁ᵀ|Γ₂ᵀ|Γ₃ᵀ); product dimensions (1×k)(k×3k) = (1×3k) correct); (vii) "t ↦ t^σ bijection with inverse s ↦ s^{σ⁻¹}, S is an 𝔽-subspace, τ maps S onto ker μ, basis transport tʲ = (sʲ)^{σ⁻¹}, rank–nullity dim S = k − rank Γ̃" ↔ Step 6 (including the semilinearity caveat and its resolution — correct); (viii) "Φ(h) image of S, dim h = dim Φ(h) = k − rank Γ̃" ↔ Step 6; (ix) basis-independence sentence ↔ derivation's last paragraph. No discrepancy of any kind.
- **Is the general theorem truly established?** Yes. The statement holds for every 𝔽-linear C ⊆ M, every κ, Regimes A, B, C, with no invariance, freeness or coprimality hypothesis, and the proof in §1 (which the manuscript proof matches) is complete and valid. The counterexample and the 58 corroborating codes agree with it at σ² ≠ id.
- **Is the old Γ-form restricted or removed everywhere it should be?** Yes. A full search of the manuscript shows "rank_𝔽(Γ)" and "t·Γ" occur only in three places, each correct: (i) Definition 2.6's corrected sentence, as a caution that rank Γ̃ "need not agree with rank_𝔽(Γ) when σ² ≠ id" — true, per the counterexample; (ii) Theorem 3.5's σ² = id clause ("in that case the statements read …"), proved correct in §1; (iii) Proposition 3.12(a)'s "(when σ² = id this reads rank_𝔽(Γ) = k)". The old form appears nowhere unqualified; no statement asserts dim h = k − rank Γ for σ² ≠ id. The false "vertical stacking has the same rank" sentence and the "(Γ̃)_{(i,b),a}" index error and the "φᵢ(C,x)" set-application are all gone (searched).
- **Any remaining slot-convention or index errors?** None found. Two harmless presentational points are recorded for completeness, neither a mathematical defect: (a) the proof's phrase "the 𝔽-linear map s ↦ s·Γ̃ on 𝔽^{1×3k}" names the codomain of the map rather than its domain; the domain is forced by the product to be 𝔽^{1×k}, and rank–nullity is applied correctly (verified in §1 Step 6); (b) the pairing (2.2) writes the 𝔄-value as a sum of an 𝔽-element and a D-element rather than an ordered pair; Lemma 2.5's concrete form (φ₁, φ₂ + vφ₃) removes any ambiguity. No manuscript change is warranted or made.

## 5. Classification

**PROOF INDEPENDENTLY CONFIRMED.**

The formula dim_𝔽 h_κ(C) = k − rank_𝔽(Γ̃), Γ̃ = (Γ₁ᵀ|Γ₂ᵀ|Γ₃ᵀ), is proved for every 𝔽-linear code C ⊆ M, every κ, and every regime, by an independent derivation from the definitions that is complete at every step; the manuscript’s Theorem 3.5 and its proof match that derivation step for step; the semilinear coefficient step is correct exactly as stated (t^σ, right slot, τ σ-semilinear bijection with inverse s^{σ⁻¹}, explicit 𝔽-linear map s ↦ s·Γ̃ on 𝔽^{1×k} → 𝔽^{1×3k}, kernel dimension k − rank Γ̃ by rank–nullity with basis transport); the reported 𝔽₂₇ counterexample was reconstructed by hand and by a fresh implementation with independently designed arithmetic and rank computations, and every reported value — field, σ and κ, code dimension 2, the Γ and Γ̃ entries, rank Γ = 2 ≠ 1 = rank Γ̃, dim h = 1 = k − rank Γ̃ via direct membership tests with the 𝔄-valued pairing, dim L = 0 = k − rank Γ with h ≠ L — is confirmed; and the old Γ-form is restricted to σ² = id everywhere it appears. No correction to the manuscript was needed and none was made.

## 6. Changes made in this phase

- **Manuscript sources and PDF: none.** No defect was found (per the commission: change the manuscript only if a genuine mathematical defect is found).
- `PHASE_5_1_SCOPE_CLOSURE.md`: two equation-number quotations corrected in place — "with Γ as in (2.5)" now reads "with Γ as in (2.6)" (the theorem quotation in §2) and the E17 edit description now says (2.6) twice, since the compiled document’s `.aux` shows eq:Gamma is numbered (2.6) and eq:forms (2.4); the manuscript itself contains no literal "(2.5)" anywhere and uses `\eqref{eq:Gamma}` throughout (verified, including E17’s strings in `build/assemble.py`). (These are citation-number corrections in the Phase 5.1 document, not in the manuscript.)
- New: `phase52/verify52.py` (the fresh independent implementation described in §3) and this document.
- Git: committed and pushed on `arena/acd50401-skew-twist`; the hash is reported in the session report. No journal submission; no Phase 6.

# CT2 — COUPLING ANALYSIS

**Date:** 2026-12-22 · **Branch:** arena/acd50401-skew-twist. How the v² = 0 coupling term enters every CT2 criterion.

---

## 1. The coupling block

Over 𝔄 = F × (F + vF), v² = 0, the pairing's D-component is
  ⟨c|d⟩_D = c₂d₂^σ + v(c₂d₃^σ + c₃d₂^σ).
The v-coordinate φ₃(c, d) = Σ_k (c₂)_k(d₃)_k^σ + (c₃)_k(d₂)_k^σ is the **coupling**: it pairs the c₂-slot of one word with the c₃-slot of the other and vice versa. The term ⟨c₃, d₃⟩ is **absent** (killed by v² = 0). In the Gram matrix Γ₃(ab) = ⟨b_a², b_b³⟩_σ + ⟨b_a³, b_b²⟩_σ.

**Consequences of the v² = 0 shape:**
1. Pure-v elements (0|vβ) pair to zero against everything with zero c₂-part — pure-v codes are self-orthogonal (CT2 Lemma 2a) regardless of W.
2. Pure-d₀ elements (0|d₀ + v·0) pair against pure-v elements only through φ₃ — the coupling is the ONLY channel between the d₀- and v-slots.
3. The v² = v alphabet would replace Γ₃ by the decoupled ⟨b³, b³⟩ block — completely different rank behaviour (witnesses below).

---

## 2. Role in each CT2 criterion

**LCD (CT2-T1: rank_F(Γ) = k).** Γ = (Γ₁|Γ₂|Γ₃): the coupling block contributes rows that can raise the rank and shrink the hull. Two codes with identical (Γ₁, Γ₂)-data can have different LCD status purely through Γ₃ (the v² = 0 coupling). Conversely a nonzero hull can be carried entirely by the coupling degeneracy. Smallest illustration: C = v·e₁S (CT2-C1): Γ₁ = Γ₂ = 0 and Γ₃ = 0 (pure-v), rank 0, hull = C (k = 1): maximal coupling-induced hull.

**Self-orthogonality (CT2-T2: Γ = 0).** Γ₃ = 0 is one of three independent conditions. For C = v·W it vanishes identically; for codes with both d₀- and v-parts it is the constraint Σ_k (a_k b_k^σ + b_k a_k^σ)-cross = 0 on the module — the coupling congruence.

**Self-duality (CT2-T3).** Γ = 0 includes Γ₃ = 0; the coupling is part of the isotropy obstruction that (empirically) keeps maximal self-orthogonal dimension below 3n/2.

**One-generator (CT2-C1).** The three equations of C1b are the Γ-column conditions at rank 1; the third, g₂(g₃s)^* + g₃(g₂s)^* = 0, is the coupling congruence. It does NOT reduce to two independent principal-ideal conditions — the coupling entangles g₂ and g₃ (C1c).

---

## 3. What the coupling is NOT

- It is not a field-code Gram correction: any transfer of classical (Euclidean/Hermitian) hull criteria without the Γ₃ term gives wrong ranks (Phase 1A CE1–CE2; N1–N3 machine tests).
- It does not decouple over the CRT decomposition of C (CT1 T3e, CE4): the coupling mixes each CRT component with its σ-reciprocal partner — so no componentwise LCD criterion exists in general; the Gram-rank criterion is the exact form.

---

## 4. Alphabet-change witnesses (v² = 0 vs v² = v)

- CE2 (Phase 1A, machine N2/N3): n = 3, λ = 1, κ = 1, components (0, 0, span{(0,0,1)}), k = 1: correct v² = 0 hull dim 1; v² = v hull dim 0. The same code changes LCD/non-LCD status between alphabets.
- n = 1, κ = 0, C = span{(0|v)}: v² = 0: h = C (dim 1); v² = v: the d¹d'¹ = 1 term kills the hull (dim 0). Hand-verified (Phase 1B anchors).
Any CT2 criterion is therefore alphabet-specific; the coupling term may not be dropped, replaced, or "simplified" without a new audit.

---

## 5. Interaction with the dichotomy boundary

In the field-S dichotomy regime the coupling's degeneracy on pure-v elements produces exactly the exceptional hull V (h = V ⟺ C = A₀ × V, where the coupling vanishes identically on V). In the split-S regime the same mechanism produces the extra hulls v·W for proper ideals W (CT2-C1) — the coupling degeneracy is "spread" across the ideal lattice of S. The dichotomy's irreducibility hypothesis is therefore a statement about how many pure-v submodules exist, i.e. about the coupling's degeneracy submodules.

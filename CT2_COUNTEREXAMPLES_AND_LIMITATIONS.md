# CT2 — COUNTEREXAMPLES AND LIMITATIONS

**Date:** 2026-12-22 · **Branch:** arena/acd50401-skew-twist. Task 6 of Phase 2A: falsification attempts against every CT2 claim and against the CT1 statements CT2 rests on. Smallest counterexamples where found; weakest repairs identified; search scope stated; **no universal verification is claimed**.

---

## 1. Falsification attempts against CT2 claims — outcomes

| Claim attacked | Method | Outcome |
|---|---|---|
| CT2-T1 (LCD ⟺ rank_F(Γ) = k) | 960 random modules across 8 regimes (char 2/3; λ = ν and λ ≠ ν; field-S, split-S, non-semisimple; n = 2, 3); full censuses 33,856 + 13,287 + (Phase 1A) 85,184 codes; brute-force cross-checks | NO COUNTEREXAMPLE (0 violations; 0 gram-vs-brute mismatches) |
| CT2-T2 (self-orth ⟺ Γ = 0) | same scope | NO COUNTEREXAMPLE |
| CT2-T3 criterion (self-dual ⟺ Γ = 0 ∧ 2k = 3n) | same scope | NO COUNTEREXAMPLE (the criterion is an equivalence; existence is the open part — §4) |
| CT2-C1 (1-gen LCD ⟺ W = Ann(g)) | 200 random 1-generator codes | NO COUNTEREXAMPLE |
| CT2-D1 (field-S LCD ⟺ C ≠ A₀ × V) | exhaustive field-S census 13,287 codes | NO COUNTEREXAMPLE (0 violations), subject to the dichotomy proof caveat (§3) |
| CT1-T2b as originally stated (no irreducibility hypothesis) | split-S census + hand constructions | **FALSIFIED — §2** |
| CT1-T2c as originally stated | split-S census | **FALSIFIED — §2** |
| CT1-T0c as originally stated | hand example | **FALSIFIED — §2** |
| CT1-T0b/T3b/T3c/T1/C1 | re-verified across all regimes | NO COUNTEREXAMPLE |

---

## 2. The Phase 2A counterexamples to CT1-T2b/T2c/T0c (split-S regime)

Setting for C1–C3: F = 𝔽₉ (char 3, m = 2), κ = 0 (σ = id), n = 2, λ = 3. Then x² − 3 = (x − 7)(x + 7) splits; S = 𝔽₉[x]/⟨x² − 3⟩ ≅ 𝔽₉ × 𝔽₉; λ^{1+σ^{−1}} = λ² = 2 ≠ 1 (dichotomy regime). Idempotents e₁ = 2 + 4x, e₂ = 2 + 8x. V = (0|vS), dim_F V = 2.

**CT2-C1 (falsifies T2b and T0c; smallest).** C = v·e₁S = {(0 | v·t e₁) : t ∈ 𝔽₉}, dim_F C = 1. This is an S-module (e₁S is an ideal). Every pairing of two pure-v elements vanishes in all three forms (φ₁ = φ₂ = φ₃ = 0), so C ⊆ C^{⊥κ} and h = C, dim_F h = 1 ∉ {0, 2} = {0, dim V}: **T2b violated**. Moreover T_ν(h) ⊄ h (ν = λ^{−1} = 6; the wrap-6 shift of (2,4)-word is (7,2) ∉ 𝔽₉·(2,4)): **T0c violated**. Hand-verified; machine: `CT2_INDEPENDENT_VERIFICATION_OUTPUT.txt` V1 (gram = full brute on all 9 members). Weakest repair: add "x^n − λ irreducible" to T2b (and T0c).

**CT2-C2 (falsifies T2c).** C = S·(1|ve₁) + S·(0|ve₂) = {(s | ve₁s) + (0|ve₂t)}, k = 2, π₁(C) = 𝔽₉·(1,0)-ish rank 1, π_d(C) = ve₁S + ve₂S rank 2: 2 < 1 + 2: **non-separable**. Elements (0|ve₂t) ∈ C pair to zero against all of C (φ₃ = e₂t·0 = 0 as all d₀-parts of C vanish... precisely: C's d₀-part is 0, so φ₃ = c₂d₃ + c₃d₂ = 0 on C × C for v-elements), so h ⊇ ve₂S ≠ 0 (machine: h = v·e₂S exactly, dim 1). **T2c violated** (non-separable with nonzero hull). Weakest repair: same irreducibility hypothesis.

**CT2-C3 (T0c standalone).** Any h from C1–C2: h is T_λ-invariant but not T_ν-invariant. Root cause in the CT1 proof: h = C ∩ C^{⊥κ} is the intersection of a λ-invariant and a ν-invariant set; T_ν(h) ⊆ C^{⊥κ} holds (T1) but T_ν(h) ⊆ C does not follow. The proof line "(T0c) h is T_λ-invariant (C is) and T_ν-invariant (C^⊥ is, by (T1))" is the exact defect.

**Census evidence (correct-pairing semantics):** split-S (n = 2, 𝔽₉, λ = 3): 80 codes with h ∉ {0, V} and 64 non-separable codes with h ≠ 0, among all 33,856 codes. Field-S (n = 2, 𝔽₉, λ = 4): 0 violations among all 13,287 codes — the boundary is exactly the irreducibility of x^n − λ. The pure-v mechanism (Lemma 2a) is pairing-semantics-independent (all three forms vanish on pure-v pairs), so these counterexamples are immune to the pairing-adjudication issue of §3.

---

## 3. Audit note: the pairing-adjudication episode (self-caught error)

During Phase 2A an alternative reading of the pairing (summing the F-factor and D-factor F-components, i.e. treating 𝔄 as F + D rather than the product ring F × D) produced 50 apparent "discrepancies" between the A-pairing hull and the three-forms radical, and apparent field-S dichotomy violations (48). Full brute-force adjudication (`ct2_hull_identity_adjudicator.py`, output `CT2_HULL_IDENTITY_ADJUDICATOR.txt`) showed the two systems differ **under that misreading**; under the correct product-ring semantics (zero in 𝔄 = all three components vanish) Phase 1A/1B's three-forms system is exactly the 𝔄-pairing hull, and T0b/T3b stand. The witness "φ₁ = 1, φ₂ = 2 = −1" is a cancellation that does not occur in the product ring. **Disposition:** `ct2_prerequisite_check.py` + `CT2_PREREQUISITE_CHECK_OUTPUT.txt` are retained (never deleted) but SUPERSEDED — their 180/166/102/6 counts used the misread pairing and must not be cited; the C₁/C₂ constructions in them are valid (pure-v / zero-d₀ phenomena) and are re-verified with correct semantics in `CT2_INDEPENDENT_VERIFICATION.py`. This episode is recorded as an example of the audit catching its own error before publication.

---

## 4. CT2-C4 (char-2 self-orthogonal code outside V) and self-duality limitations

**CT2-C4.** F = 𝔽₄, κ = 0, n = 2, λ = 1 (self-dual constant), S = 𝔽₄[x]/(x²−1) = 𝔽₄[x]/((x+1)²) non-semisimple. C = S·(0 | 1 + x), k = 1, d₀-word a = (1, 1). φ₂(a, a) = 1 + 1 = 0 and the shifted autocorrelation carries a factor 2 = 0: Γ = 0, so C is self-orthogonal with h = C = 1-dim and C ⊄ V (verified: `pair(g,g) = (0,0,0)`, "self-orthogonal: True", "C subset V: False"). Consequence: the structural classification "self-orthogonal ⟺ C ⊆ V" is characteristic-sensitive; CT2-T2's Γ = 0 is the correct general criterion.

**Self-duality: what is proved and what is not.** Proved: no self-dual codes in the field-S dichotomy regime, in the one-generator family (dim bound), or when 3n/2 ∉ ℤ. Not proved: general nonexistence. Search scope: full censuses n = 2 over 𝔽₉ (33,856 + 13,287 codes; max self-orthogonal dim 2 < 3), 2,000 random modules (n ∈ {2,3,4}, 8 regimes), Phase 1A's 85,184-code census (n = 3, 3n/2 ∉ ℤ). If self-dual codes exist, they require a totally isotropic S-module of dimension 3n/2 — none found.

---

## 5. Search scope and honest limits (all CT2 statements)

- Exhaustive: n = 2, 𝔽₉, λ ∈ {1, 3, 4} (all codes); n = 1–2, 𝔽₄ small cases; Phase 1A n = 3, 𝔽₄, λ = 1 (all 85,184).
- Sampled: 120 random modules × 8 regimes; 200 1-generator codes; 2,000 self-dual-search modules.
- NOT covered: n ≥ 4 exhaustive; q ≥ 16; κ ≥ 2; 𝔽₈ beyond the adjoint tests; parameters with σ ≠ σ^{−1} at n ≥ 4.
- **Computation is verification, never proof.** The CT2 criteria have proofs (`CT2_FULL_PROOFS.md`); the boundary counterexamples are proved by hand and machine-checked; everything else is finite evidence with the scope above.
- The dichotomy (CT2-D1) carries the proof caveat of `CT2_FULL_PROOFS.md` §5 (the field-S T0c argument is not closed non-circularly); the main criteria do not depend on it.

---

## 6. Weakest repairs (register)

1. CT1-T2b/T2c: add hypothesis "x^n − λ irreducible over F" (⟺ S a field). Counterexamples C1/C2 show this is necessary; the field-S census shows it is sufficient for the verified statement. (Applies to CT2-D1 likewise.)
2. CT1-T0c: weaken to "h is T_λ-invariant" in general; bi-invariance only under the same irreducibility hypothesis (or λ = ν).
3. No repair needed for T0b, T1, T3a–f, C1, or any CT2 criterion.

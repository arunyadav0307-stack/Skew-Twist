# CT1_INDEPENDENT_VERIFICATION

Independent computational verification of CT1. Program: `ct1_verification.py` (new code base — **not** a patch of `pilot_verification.py`/`pilot_audit.py`). Verbatim output: `CT1_VERIFICATION_OUTPUT.txt`. Date 2026-12-22. **Result: 23/23 test groups PASS, 0 FAIL.** Computation verifies and exhibits; it is not the proof (`CT1_FULL_PROOF.md`).

## Reproducibility

```
python3 ct1_verification.py > CT1_VERIFICATION_OUTPUT.txt   # Python 3, stdlib only, seed 20261222
```
Deterministic. Environment-independent arithmetic (𝔽₄ = 2-bit, w² = w+1; D = pair representation with v² = 0; S = F₄[x]/⟨x^n−λ⟩; F₆₄ = F₄[x]/⟨x³−ω⟩). Runtime ~10–15 min (two exhaustive sweeps of 85,184 codes).

## Independence of the three hull paths

- **Path A:** φ₁, φ₂, φ₃ exactly as in `HULL_INTERTWINEMENT_LEMMA.md`, Gram matrices, kernel.
- **Path B:** direct 𝔞-ring arithmetic — multiply in D = F₄[v]/⟨v²⟩ via pairs (a,b), sum coordinate products; the constraint kernel.
- **Path C:** enumerate **all** codewords and test the 𝔞-valued pairing on **all** pairs (small codes).
Agreement A = B everywhere; A = C wherever C ran. Two independent linear-algebra routines (RREF vs kernel parametrisation) are used.

## Case table

| Group | Parameters | Scope | Checked | Result |
|---|---|---|---|---|
| T1a/b | κ ∈ {0,1}; (n,λ) ∈ {(3,1),(3,2),(2,1),(4,2),(1,1)} | 80 random pairs each | ⟨T_λc,b⟩ = ⟨c,S b⟩; S = T_ν^{−1}, ν = λ^{−σ^{−1}} | PASS ×10 |
| Set A | n = 3, λ = 1, κ = 0, F₄ (S splits) | **all 44³ = 85,184 codes** | T3b dim formula vs kernel; T3c hull sets A = B; QT invariance of every code; path C on 2000 codes with k ≤ 4 | PASS ×4, 0 failures |
| Set B | n = 3, λ = 1, κ = 1 (σ = sq) | all 85,184 codes | T3b/c A = B | PASS, 0 failures |
| Set C | n = 3, λ = ω, κ = 0 (λ^{1+σ^{−1}} = ω² ≠ 1) | **all 8,324 codes** (all F₆₄-subspaces of F₆₄³) | T2 dichotomy h ∈ {0, V}; non-separable ⇒ h = 0; h = V ⇒ C = A₀ × V; formula A = B | PASS ×3, 0 violations |
| Set D | n = 3, λ = ω, κ = 1 (self-dual: ω³ = 1) | 600 codes | T3b/c | PASS, 0 failures |
| Set E | n = 2 (p | n, non-semisimple S = F₄[x]/⟨(x−1)²⟩), κ = 0 | 300 random S-modules (197 with full pair enumeration) | T3b/c beyond the semisimple regime (formula claimed for all n) | PASS, 0 failures |
| N1 | n = 1, C = span{(1\|v)} | exact | naive intertwinement: naive dual dim 2 ≠ true dual dim 1 | PASS (counterexample confirmed) |
| N2/N3 | all 85,184 Set-B codes searched | exact | v² = v pairing gives different hull (coupling indispensable) | PASS (witness found) |
| T1c | κ ∈ {0,1}, λ ∈ {1,ω}, n = 3 | 30 random codes | C^{⊥κ} invariant under T_ν (dual closure) | PASS |

## Key extracted facts

1. **Set A statistics (structural sanity):** of 85,184 codes — separable 2,744 (so **82,440 non-separable**: the tested family is overwhelmingly the target family); hull trivial in 68,880; **free 18,524 vs weakly free 66,660** (both module types exercised exhaustively; the free criterion of (T3e) — equal CRT component ranks — was checked on every code).
2. **Dichotomy sharpness (Set C):** exactly **2** codes have hull V: C = V itself and C = S × V (= {(a | v d¹)}), precisely the family A₀ × V with A₀ ∈ {0, S} (S = F₆₄ is a field, so its only submodules are 0, S) — matching (T2b) exactly. All 8,322 other codes — including **every non-separable one** — have hull 0. Zero violations.
3. **N2/N3 witness (concrete):** n = 3, λ = 1, κ = 1; CRT components (0, 0, span{(0,0,1)}): the code C = span{e₃·(0,0,1)} (k = 1). Correct v² = 0 hull: dim 1 (the element is isotropic since v² = 0). With the v² = v pairing: hull dim 0. The coupling form changes hulls; recorded as CE2 in `CT1_COUNTEREXAMPLES_AND_LIMITATIONS.md`.
4. **Non-semisimple boundary (Set E):** the formula (T3b) held on all 300 random S-modules over F₄[x]/⟨(x−1)²⟩ (free and non-free mixed), 197 verified against full pair enumeration. The (T3e) module classification remains unclaimed there — consistent with the theorem's scope.
5. **No failed tests.** The two earlier harness defects (int-vs-field multiplication in a scratch check; a zero-element inverse-table entry) were bugs of the *test code*, found and fixed before this record; no mathematical claim was adjusted to fit data.

## Coverage and honest limits of the computation

- Exhaustive over: all codes of the split family (n = 3, λ = 1, both κ) and all codes of the dichotomy family (n = 3, λ = ω, κ = 0). Sampled: Set D (600), Set E (300), T1c (30). Brute-force path C capped at 2,000 + 197 + 197 small codes (exact per code; caps are runtime bounds, not statistical claims).
- Not computationally exhaustible here: n ≥ 4 families; large k full pair enumeration (path A/B cover these exactly on all tested codes).
- The verification does **not** substitute for `CT1_FULL_PROOF.md`; it exists to expose errors and exhibit the counterexamples.

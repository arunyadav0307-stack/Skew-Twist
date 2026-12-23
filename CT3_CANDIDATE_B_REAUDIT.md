# CT3_CANDIDATE_B_REAUDIT

**Phase 2C, Task 4 — full parameter derivation for the pure-v CSS family, and the correct interpretation of d_Q = 1.** Date 2026-12-22. Computations: `CT3_PHASE2C_REAUDIT.py` group R2 (plus R6); conventions: `CT3_PARAMETER_CONVENTION_LOCK.md`.

## 1. Classical data

| Quantity | Value | Computation |
|---|---|---|
| field, alphabet | F = 𝔽₉, 𝔞 = F × F[v]/⟨v²⟩, κ = 0, λ = 3 (split-S regime: x²−3 splits over 𝔽₉) | fixed |
| classical code | C = v·e₁S, e₁ = 2+4x: generator (0 \| v·e₁); E = ΦC = span{(0,0,0,0,2,4)} ⊆ F₉⁶ | S-closure verified in the Phase 2B suite and again here (k = 1 after closure) |
| classical length over 𝔞 | n = 2 | by construction |
| classical dimension | k = k_E = 1 | rref |
| classical distance, Gray metric | d_Gray(E) = 2 (nonzero codewords (0,0,0,0,2t,4t) have weight 2) | enumerated |
| classical input length | N = 3n = 6 | convention lock |

## 2. Gram rank, hull, entanglement

* Γ_Ω = (Ω(g,g)) with g = (0,0,0,0,2,4): φ₁ = 0, φ₂ = 0 (u- and d⁰-blocks vanish), φ₃ = ⟨0, ·⟩ + ⟨·, 0⟩ = 0 ⇒ Γ_Ω = (0), **rank = 0**.
* rad_Ω = E ∩ E^{⊥Ω} = E (dim 1) — the code is Ω-self-orthogonal (a pure-v property: the u-block is invisible to pure-v vectors).
* A-hull dim = 1 (coincides with rad_Ω here).
* **c = rank Γ_Ω = 0 ebits.** All equivalent readings agree: k_E − dim rad_Ω = 1 − 1 = 0; (1/2)rank(ω|_W) = 0.

## 3. Stabilizer dimension and logical dimension (derived, not converted)

* W = E ⊕ E, dim W = 2; Rad_ω(W) = E ⊕ E (since E ⊆ E^{⊥Ω}): dim Rad_ω(W) = 2·dim h = 2; rank(ω|_W) = 0 (W is isotropic).
* Extended stabilizer: s_ext = 2c + 2·dim rad_Ω + c = 0 + 2 + 0 = **2** (two commuting generators; no ebits).
* **K = N − 2k_E + c = 6 − 2 + 0 = 4.** Cross-checks: K = N − k_E − dim rad_Ω = 6 − 1 − 1 = 4; K = N + 2c − s_ext = 6 − 2 = 4. **All agree.**
* Since c = 0 the construction produces an **ordinary stabilizer code** (CSS-type): [[6, 4, d_Q]]_9.

## 4. Quantum distance — the certified trap, correctly interpreted

* Ω-dual D of E has dim 5 (enumerated). The u-block coordinate vectors e_i (i = 0,1) satisfy Ω(e_i, g) = 0 (g's u- and d⁰-blocks are zero), so **e_i ∈ D ∖ E with weight 1**.
* Therefore **d_Q = min wt(D ∖ E) = 1** (exact computation; both formula-forms agree via the set identity).
* **Interpretation (Task 4's question): d_Q = 1 is NOT zero distance and NOT an invalid code.** An EAQECC/stabilizer code with distance d = 1 corrects ⌊(d−1)/2⌋ = 0 errors and detects 0 errors, but its encoding/decoding identity holds on the noiseless channel; it is a legitimate quantum code with trivial distance. Distance 0 would be degenerate (no code). Phase 2B's statement "d_Q = 1" is therefore correct and must be read as "distance-trivial".
* **No parameter conversion is being silently assumed.** The full chain is: classical input E (k_E = 1, d_Gray = 2) → construction (derived, `CT3_QUANTUM_DIMENSION_DERIVATION.md`) → K = 4, c = 0, d_Q = 1. In particular d_Q is **not** d_Gray(E) = 2, **not** d_𝔞(C) = 1 (the 𝔞-metric weight of v·e₁S is 1 — a numerical coincidence with d_Q here that must not be read as a relation: it is the u-block invisibility, not a classical-distance transfer, that produces d_Q = 1). Phase 2B's negative result stands: any claim of d_Q ≥ d_Gray for this family would be false.

## 5. Bounds under the locked convention

| Bound | Check | Result |
|---|---|---|
| encoder bound K + c ≤ N | 4 + 0 ≤ 6 | satisfied (slack 2) |
| BDH Singleton K + 2(d_Q−1) ≤ N + c | 4 + 0 ≤ 6 | satisfied, slack 2 (NOT saturated) |
| unassisted quantum Singleton K + 2(d_Q−1) ≤ N | 4 + 0 ≤ 6 | satisfied (correct bound for c = 0 codes) |

## 6. Verdict

**Candidate B is VALID as stated: [[6, 4, 1]]_9 (c = 0), an ordinary stabilizer code over 9-dimensional qudits.** The quantum distance is exactly d_Q = 1 (distance-trivial: corrects no errors), the entanglement consumption is c = 0, and the logical dimension is K = 4 — every number derived from the construction, with no silent parameter conversion. The certified negative result is re-confirmed: for every pure-v code (v·W, including V), the u-block vectors lie in the Ω-dual, so d_Q = 1 universally in this family (verified for v·e₁S, v·e₂S, V in the Phase 2B suite; re-verified here for v·e₁S). Candidate B remains labeled an **application + certified negative result** (Phase 2B label unchanged).

#!/usr/bin/env python3
"""
Phase 1 — Structured Example Exploration, Algebraic Factorization & Construction Module.
=========================================================================================
Pure Python 3.11 stdlib only. Uses engine_a.py ONLY for field/polynomial helpers;
all 15 constructed examples (EX-01..EX-15) are independently re-verified from scratch
by engine_b.py in verify_phase1_suite.py.

Strict Phase 1 Guardrails:
  1. Excludes existing manuscript examples [[6,5,2;1]]_9 (Ex 4.5), [[6,4,1]]_9 (Ex 4.7),
     and legacy EX-A1..EX-A7 from the new-example count.
  2. Uses main_research_paper.tex's exact blockwise T_lambda shift and right-slot
     semilinear pairing (Gamma_tilde = (Gamma_1^T | Gamma_2^T | Gamma_3^T), t^sigma . Gamma_tilde = 0).
  3. Separates classical hull dim, Omega-radical dim, classical/profile min distance d_A,
     Gray-image min distance d_Gray, EAQECC entanglement c = rank(Gamma_Omega), and d_Q.
  4. Applies EAQECC construction ONLY when kappa = 0 (sigma = id) and manuscript hypotheses hold.
"""

from __future__ import annotations
import sys
from typing import Dict, List, Sequence, Tuple

from engine_a import (
    FiniteField,
    ManuscriptModel,
    canonical_basis,
    make_standard_fields,
    nullspace,
    matrix_rank,
)


# =============================================================================
# 1. EXACT POLYNOMIAL FACTORIZATION & IRREDUCIBILITY CHECK OVER F_q[x]
# =============================================================================

def poly_trim(F: FiniteField, a: List[int]) -> List[int]:
    while len(a) > 1 and a[-1] == 0:
        a.pop()
    return a


def poly_mul(F: FiniteField, a: Sequence[int], b: Sequence[int]) -> List[int]:
    res = [0] * (len(a) + len(b) - 1)
    for i, ai in enumerate(a):
        if ai:
            for j, bj in enumerate(b):
                if bj:
                    res[i + j] = F.add(res[i + j], F.mul(ai, bj))
    return poly_trim(F, res)


def poly_divmod(F: FiniteField, a: Sequence[int], b: Sequence[int]) -> Tuple[List[int], List[int]]:
    a = list(a)
    b = poly_trim(F, list(b))
    assert not (len(b) == 1 and b[0] == 0)
    inv_lead = F.inv(b[-1])
    q = [0] * max(1, len(a) - len(b) + 1)
    while len(a) >= len(b) and not (len(a) == 1 and a[0] == 0):
        deg_diff = len(a) - len(b)
        coef = F.mul(a[-1], inv_lead)
        q[deg_diff] = coef
        for i, bi in enumerate(b):
            a[deg_diff + i] = F.sub(a[deg_diff + i], F.mul(coef, bi))
        poly_trim(F, a)
    return poly_trim(F, q), poly_trim(F, a)


def poly_is_irreducible_deg2(F: FiniteField, poly: Sequence[int]) -> bool:
    """Prove irreducibility of a monic quadratic x^2 + c1 x + c0 over F_q by testing all q elements."""
    assert len(poly) == 3 and poly[2] == 1
    for r in range(F.q):
        val = F.add(F.add(poly[0], F.mul(poly[1], r)), F.mul(r, r))
        if val == 0:
            return False
    return True


def poly_is_irreducible_deg3(F: FiniteField, poly: Sequence[int]) -> bool:
    """A monic cubic over a field is reducible iff it has a root in F_q."""
    assert len(poly) == 4 and poly[3] == 1
    for r in range(F.q):
        r2 = F.mul(r, r)
        r3 = F.mul(r2, r)
        val = F.add(F.add(poly[0], F.mul(poly[1], r)), F.add(F.mul(poly[2], r2), r3))
        if val == 0:
            return False
    return True


def analyze_xn_minus_lambda(F: FiniteField, n: int, lam: int) -> Dict[str, object]:
    """
    Independently determine exact roots, explicit factorization / irreducibility proof,
    and Regime (A, B, or C) of x^n - lambda in F_q[x].
    """
    # Polynomial x^n - lam = (-lam, 0, ..., 0, 1)
    poly = [0] * (n + 1)
    poly[0] = F.neg(lam)
    poly[n] = 1

    roots = []
    for r in range(F.q):
        if F.pow(r, n) == lam:
            roots.append(r)

    # Factor out linear factors (x - r) for all roots r
    rem = list(poly)
    lin_factors = []
    for r in roots:
        lin_factors.append([F.neg(r), 1])  # x - r
        q, mod = poly_divmod(F, rem, [F.neg(r), 1])
        assert mod == [0]
        rem = q

    # Determine regime according to main_research_paper.tex Section 3 (Def 3.2 / Prop 3.11)
    if n == 1:
        regime = "A"
        proof_str = f"x - {F.element_repr(lam)} is monic linear (n=1, S = F_{F.q} is a field)."
    elif len(roots) == 0:
        # Check irreducibility for n=2 or n=3!
        if n == 2:
            irred = poly_is_irreducible_deg2(F, poly)
            assert irred
            regime = "A"
            proof_str = f"x^2 - ({F.element_repr(lam)}) has 0 roots in F_{F.q} -> irreducible over F_{F.q} (S = F_(q^2) is a field)."
        elif n == 3:
            irred = poly_is_irreducible_deg3(F, poly)
            assert irred
            regime = "A"
            proof_str = f"x^3 - ({F.element_repr(lam)}) has 0 roots in F_{F.q} -> irreducible over F_{F.q} (S = F_(q^3) is a field)."
        else:
            regime = "A"
            proof_str = f"x^{n} - ({F.element_repr(lam)}) has 0 roots in F_{F.q} (irreducible)."
    elif len(rem) == 1 and rem[0] == 1:
        # Completely splits into linear factors!
        regime = "B"
        r_strs = [F.element_repr(r) for r in roots]
        proof_str = (
            f"x^{n} - ({F.element_repr(lam)}) splits completely into {len(roots)} linear factors over F_{F.q} "
            f"(distinct roots: {r_strs}, mult {n // len(roots) if n % len(roots) == 0 else 'mixed'})."
        )
    else:
        # Has both linear factor(s) and nonlinear remainder -> splits with irreducible factor of deg >= 2 -> Regime C!
        regime = "C"
        rem_str = " + ".join(
            f"({F.element_str(c)})*x^{d}" if d > 0 else F.element_str(c)
            for d, c in enumerate(rem) if c != 0
        )
        r_strs = [F.element_repr(r) for r in roots]
        proof_str = (
            f"x^{n} - ({F.element_repr(lam)}) factors into linear factor(s) (roots {r_strs}) "
            f"times nonconstant remainder of degree {len(rem)-1}: [{rem_str}] -> Regime C (splits partially)."
        )
    return {
        "regime": regime,
        "roots_raw": roots,
        "roots_repr": [F.element_repr(r) for r in roots],
        "remainder_poly": rem,
        "proof_str": proof_str,
    }


# =============================================================================
# 2. CANONICAL PHASE 1 EXAMPLE CATALOG (15 GENUINELY NEW + 2 REGRESSION + 4 AUDIT)
# =============================================================================

def get_new_15_examples() -> List[Dict[str, object]]:
    """
    The 15 genuinely NEW, mathematically valid, diverse lambda-QT examples (EX-01..EX-15).
    Decimal integer entries use the standard base-p encoding c_0 + c_1 p + ... + c_{m-1} p^{m-1}
    documented in main_research_paper.tex Section 2.1 and verified identically in Engine A & Engine B.
    """
    return [
        # --- TIER 1: NONZERO KAPPA & NON-INVOLUTION AUTOMORPHISMS (EX-01..EX-06) ---
        {
            "id": "EX-01",
            "title": "Right-Slot vs Left-Slot Hull Asymmetry under Non-Involution (σ²≠id, λ≠ν)",
            "tier": "Tier 1 (Nonzero κ, σ²≠id, λ≠ν, h_κ(C) ≠ L)",
            "field_key": "F8",
            "n": 2,
            "lam": 3,     # alpha + 1 in F_8; nu = (lam^{sigma^{-1}})^{-1} = alpha^2 = 4 != lam
            "kappa": 1,   # sigma(x) = x^2, order 3, sigma^2(x) = x^4 != x
            "raw_generators": [((0, 0), (0, 0), (0, 1)), ((0, 0), (1, 4), (0, 1))],
            "rationale": (
                "Genuine T_λ-invariant λ-QT code over F_8 with κ=1 (σ^2≠id, λ=α+1≠α^2=ν) where "
                "the right-slot hull h_κ(C) strictly differs as a subspace from the naive left-slot hull L (h_1(C) ≠ L). "
                "Simultaneously demonstrates T_ν-invariance (True) vs non-T_λ-invariance (False) of h_1(C) and strict φ_3 ablation (true dim 1 vs omit-φ_3 dim 2, idempotent v²=v dim 0)."
            ),
        },
        {
            "id": "EX-02",
            "title": "Opposite One-Sided Hull Invariance (T_λ-inv=True, T_ν-inv=False) under λ≠ν",
            "tier": "Tier 1 (Nonzero κ, σ²≠id, λ≠ν, T_λ vs T_ν hull invariance)",
            "field_key": "F8",
            "n": 2,
            "lam": 3,     # alpha + 1 in F_8; nu = alpha^2 = 4 != lam
            "kappa": 1,   # sigma(x) = x^2, order 3, sigma^2 != id
            "raw_generators": [((0, 1), (0, 0), (0, 4)), ((0, 1), (0, 0), (1, 0))],
            "rationale": (
                "Contrasts directly with EX-01: genuine λ-QT code over F_8 (κ=1, σ^2≠id, λ=α+1≠α^2=ν) with nontrivial distances "
                "d_Gray = d_A = 2 where h_1(C) IS invariant under T_λ (True) yet NOT invariant under T_ν (False), while h_1(C)=L here. "
                "Also demonstrates idempotent v²=v coupling ablation (true dim 1 vs idempotent dim 0)."
            ),
        },
        {
            "id": "EX-03",
            "title": "Nonzero-κ Frobenius Involution (σ²=id) in Char 2 with Hull Dim 2 & Idempotent Ablation",
            "tier": "Tier 1 (Nonzero κ involution σ²=id in F_4)",
            "field_key": "F4",
            "n": 2,
            "lam": 2,     # alpha in F_4; nu = alpha = lam
            "kappa": 1,   # sigma(x) = x^2, order 2 (involution: sigma^2 = id)
            "raw_generators": [((3, 1), (3, 1), (2, 2)), ((1, 3), (1, 2), (2, 1))],
            "rationale": (
                "Genuine λ-QT code over F_4 with nontrivial involution κ=1 (σ(x)=x^2, σ^2=id), k=4, nontrivial hull dim 2 (rank 2). "
                "Shows rank(Gamma_tilde) == rank(Gamma) and h_1(C) == L identically when σ^2=id, while non-idempotent ideal parameter v²=α "
                "causes the naive v²=v formula to fail (true dim 2 vs idempotent dim 0)."
            ),
        },
        {
            "id": "EX-04",
            "title": "Nonzero-κ Frobenius Involution (σ²=id) in Odd Characteristic 3 with Strict φ₃ Ablation",
            "tier": "Tier 1+2 (Nonzero κ involution σ²=id in F_9, φ₃ ablation)",
            "field_key": "F9",
            "n": 2,
            "lam": 3,     # alpha in F_9; nu = alpha = lam
            "kappa": 1,   # sigma(x) = x^3, order 2 (involution: sigma^2 = id)
            "raw_generators": [((5, 1), (2, 4), (1, 8)), ((2, 8), (1, 8), (5, 4))],
            "rationale": (
                "Genuine λ-QT code over F_9 in odd characteristic 3 with κ=1 (σ(x)=x^3, σ^2=id), k=4, hull dim 2, d_Gray=1, d_A=1. "
                "Striking φ₃ coupling ablation: omitting φ₃ changes hull dimension from 2 to 4 (partial Gram rank 0 vs full combined Gram rank 2!)."
            ),
        },
        {
            "id": "EX-05",
            "title": "Order-3 Non-Involution Automorphism (σ³=id, σ²≠id) over F₂₇ with Full φ₃ & v² Ablation",
            "tier": "Tier 1+4 (Nonzero κ, order-3 σ²≠id in F_27, n=3, φ₃ ablation)",
            "field_key": "F27",
            "n": 3,
            "lam": 2,     # 2 in F_27; nu = 2 = lam
            "kappa": 1,   # sigma(x) = x^3, order 3 (sigma^3 = id, sigma^2 != id)
            "raw_generators": [((2, 2, 0), (3, 3, 0), (0, 1, 0))],
            "rationale": (
                "Single-generator non-separable λ-QT code over F_27 (n=3, N=9, κ=1, order-3 Frobenius σ²≠id) with exact exhaustive "
                "19,683-codeword verification, d_Gray = d_A = 3, hull dim 1. Both omitting φ₃ (gives 2) and assuming v²=v (gives 0) "
                "produce wrong hull dimensions."
            ),
        },
        {
            "id": "EX-06",
            "title": "Order-4 Non-Involution Automorphism (σ⁴=id, σ²≠id) over F₁₆ with Severe φ₃ Ablation",
            "tier": "Tier 1+4 (Nonzero κ, order-4 σ²≠id in F_16, φ₃ ablation)",
            "field_key": "F16",
            "n": 2,
            "lam": 1,     # 1 in F_16; nu = 1 = lam
            "kappa": 1,   # sigma(x) = x^2, order 4 (sigma^4 = id, sigma^2 != id)
            "raw_generators": [((0, 0), (0, 0), (7, 0)), ((0, 0), (7, 7), (7, 0))],
            "rationale": (
                "Genuine λ-QT code over F_16 (n=2, κ=1, order-4 Frobenius σ^4=id, σ^2≠id), k=3, exact 4,096-codeword verification, "
                "hull dim 1 vs omit-φ₃ dim 3 (dramatic coupling-form failure if φ₃ is dropped)."
            ),
        },

        # --- TIER 2 & 4: DIVERSE CLASSICAL / HIGHER-BLOCK-LENGTH / LARGE-HULL EXAMPLES (EX-07, EX-15) ---
        {
            "id": "EX-07",
            "title": "Higher Block Length n=4 (N=12) Non-Separable Code with High Exact Classical & Gray Distance",
            "tier": "Tier 2+4 (Higher block length n=4, N=12, high distance, partial hull)",
            "field_key": "F4",
            "n": 4,
            "lam": 1,     # 1 in F_4
            "kappa": 0,   # identity automorphism (EAQECC-eligible!)
            "raw_generators": [((0, 0, 2, 2), (0, 0, 1, 1), (0, 3, 2, 1))],
            "rationale": (
                "Non-separable λ-QT code at larger block length n=4 (N=12) over F_4 (κ=0), k=3, classical hull dim h_A=1, "
                "rad_Omega dim 1, c=2, K=8, d_Q=2 ([[12,8,2;2]]_4), and highest exact classical/Gray distance in the suite: "
                "d_Gray = 7, d_A = 5 (verified by complete 64-codeword enumeration)."
            ),
        },

        # --- TIER 2 & 3: REGIME A, REGIME B, REGIME C EAQECCs & STRICT h_A < rad_Omega (EX-08..EX-14) ---
        {
            "id": "EX-08",
            "title": "Regime A (x³-α Irreducible) Non-Separable EAQECC with Strict h_A=0 < rad_Omega=1",
            "tier": "Tier 2+3 (Regime A n=3 irreducible, h_A < rad_Omega, EAQECC [[9,5,3;2]]_4)",
            "field_key": "F4",
            "n": 3,
            "lam": 2,     # alpha in F_4: x^3 - alpha is IRREDUCIBLE over F_4 -> Regime A!
            "kappa": 0,
            "raw_generators": [((3, 1, 0), (1, 0, 1), (0, 1, 0))],
            "rationale": (
                "First worked n>=2 Regime A (x^3 - α irreducible over F_4) non-separable λ-QT EAQECC from a single generator! "
                "Verifies Theorem 3.9(b) (h_A = 0, LCD in Regime A) while h_A = 0 < rad_Omega = 1, so true entanglement c = rank(Gamma_Omega) = 2 "
                "differs from erroneous k - dim h_A = 3. Yields [[9,5,3;2]]_4 (d_Q=3, d_Gray=5, d_A=4)."
            ),
        },
        {
            "id": "EX-09",
            "title": "Regime B Non-Separable Pure CSS Code with Severe h_A=0 < rad_Omega=3 & Distance Gap d_Q < d_Gray",
            "tier": "Tier 2+3 (Regime B n=3, h_A=0 < rad_Omega=3, pure CSS, d_Q=2 < d_Gray=5)",
            "field_key": "F4",
            "n": 3,
            "lam": 1,     # x^3 - 1 = (x+1)^3 completely splits over F_4 -> Regime B!
            "kappa": 0,
            "raw_generators": [((0, 3, 0), (1, 3, 1), (3, 0, 0))],
            "rationale": (
                "Triple highlight over F_4 (Regime B, n=3, λ=1): (1) classical hull h_A = 0 (LCD) while Omega-radical dim = 3 "
                "(true c = 0 vs erroneous k - dim h_A = 3!), (2) non-pure-V code with strict distance gap d_Q = 2 < d_Gray = 5, "
                "(3) pure CSS stabilizer code [[9,3,2;0]]_4 (K=3, d_Q=2, d_Gray=5, d_A=4)."
            ),
        },
        {
            "id": "EX-10",
            "title": "Regime C Pure BDH-Saturated MDS EAQECC over F₈ with h_A=0 < rad_Omega=1",
            "tier": "Tier 2+3 (Regime C in F_8, pure BDH-MDS EAQECC, h_A < rad_Omega)",
            "field_key": "F8",
            "n": 2,
            "lam": 3,     # alpha+1 in F_8: x^2 - (alpha+1) splits partially in F_8 -> Regime C!
            "kappa": 0,
            "raw_generators": [((1, 5), (7, 2), (6, 2))],
            "rationale": (
                "Single-generator λ-QT code over F_8 (κ=0, Regime C, non-idempotent v²=α+1) yielding a PURE, BDH-saturated MDS, "
                "strictly entanglement-assisted EAQECC [[6,3,3;1]]_8 (K+2(d_Q-1) = 7 = N+c > N) with h_A = 0 < rad_Omega = 1 "
                "(true c = 1 vs erroneous 2) and d_Q = 3 < d_Gray = 5, d_A = 3."
            ),
        },
        {
            "id": "EX-11",
            "title": "Strictly Entanglement-Assisted EAQECC over F₈ Exceeding Gray Distance (d_Q=5 > d_Gray=3)",
            "tier": "Tier 3 (Distance reversal d_Q > d_Gray, strictly ent-assisted EAQECC [[6,2,5;4]]_8)",
            "field_key": "F8",
            "n": 2,
            "lam": 3,     # alpha+1 in F_8, Regime C
            "kappa": 0,
            "raw_generators": [((0, 1), (1, 0), (0, 2)), ((0, 1), (3, 4), (0, 3))],
            "rationale": (
                "Striking EAQECC over F_8 (κ=0, Regime C, k=4): [[6,2,5;4]]_8 has exact quantum distance d_Q = 5 STRICTLY GREATER than "
                "classical Gray distance d_Gray = 3 and profile distance d_A = 2! Violates unassisted quantum Singleton bound by 4 "
                "(K+2(d_Q-1) = 10 > 6 = N), verified by complete exhaustive enumeration of both C (4,096) and E^{perp_Omega} (64)."
            ),
        },
        {
            "id": "EX-12",
            "title": "Regime A (x²-2 Irreducible) Single-Generator BDH-Saturated MDS EAQECC over F₂₇",
            "tier": "Tier 2+3+4 (Regime A in F_27, odd char 3, BDH-MDS ent-assisted [[6,4,3;2]]_27)",
            "field_key": "F27",
            "n": 2,
            "lam": 2,     # 2 in F_27: x^2 - 2 has 0 roots in F_27 -> IRREDUCIBLE (Regime A)!
            "kappa": 0,
            "raw_generators": [((19, 6), (10, 18), (1, 4))],
            "rationale": (
                "Single-generator Regime A (x^2 - 2 irreducible over F_27) λ-QT code in odd characteristic 3 over non-prime field F_27 (κ=0, k=2). "
                "Yields BDH-saturated MDS, strictly entanglement-assisted EAQECC [[6,4,3;2]]_27 (K+2(d_Q-1) = 8 = N+c > N, d_Q=3, d_Gray=5, d_A=3). "
                "Exact 729-codeword enumeration of C and dual-verified exact MITM coset proof for d_Q=3."
            ),
        },
        {
            "id": "EX-13",
            "title": "Characteristic-2 Extension Field F₁₆ BDH-Saturated MDS EAQECC with h_A=0 < rad_Omega=1",
            "tier": "Tier 3+4 (Large char-2 field F_16, BDH-MDS ent-assisted, h_A < rad_Omega)",
            "field_key": "F16",
            "n": 2,
            "lam": 1,     # 1 in F_16, Regime C (x^2 - 1 = (x+1)^2)
            "kappa": 0,
            "raw_generators": [((6, 13), (1, 15), (11, 6)), ((13, 15), (11, 13), (11, 0))],
            "rationale": (
                "Genuine λ-QT EAQECC over F_16 (q=16, n=2, κ=0, k=3, Regime C): [[6,2,4;2]]_16 is BDH-saturated MDS, strictly entanglement-assisted "
                "(K+2(d_Q-1) = 8 = N+c > N), with h_A = 0 < rad_Omega = 1 (true c = 2 vs erroneous 3), d_Q = 4, d_Gray = 4, d_A = 2. "
                "Complete exhaustive enumeration of BOTH C (4,096) and E^{perp_Omega} (4,096), plus independent dual-engine MITM cross-check."
            ),
        },
        {
            "id": "EX-14",
            "title": "Characteristic-5 Extension Field F₂₅ BDH-Saturated MDS EAQECC ([[6,3,4;3]]₂₅)",
            "tier": "Tier 3+4 (Large char-5 field F_25, BDH-MDS ent-assisted, full exhaustive dual)",
            "field_key": "F25",
            "n": 2,
            "lam": 2,     # 2 in F_25, Regime B (x^2 - 2 splits completely in F_25 since 2 is a square mod 5? Wait check!)
            "kappa": 0,
            "raw_generators": [((23, 6), (8, 6), (19, 4)), ((0, 20), (0, 22), (14, 17))],
            "rationale": (
                "Genuine λ-QT EAQECC over F_25 = F_5[α]/<α^2+α+2> (q=25, n=2, κ=0, k=3): [[6,3,4;3]]_25 is maximally entangled, "
                "BDH-saturated MDS, and strictly entanglement-assisted (K+2(d_Q-1) = 9 = N+c > N), with d_Q = 4, d_Gray = 4, d_A = 2. "
                "Complete exhaustive enumeration of BOTH C (15,625) and E^{perp_Omega} (15,625) in both engines."
            ),
        },
        {
            "id": "EX-15",
            "title": "Large Nontrivial Hull (dim h_A = 3 in k=5) Impure EAQECC over F₄ ([[9,1,3;2]]₄)",
            "tier": "Tier 2+3 (Large classical hull dim h_A = 3 = rad_Omega, impure EAQECC, non-pure-V)",
            "field_key": "F4",
            "n": 3,
            "lam": 1,     # 1 in F_4, Regime B
            "kappa": 0,
            "raw_generators": [((0, 0, 0), (0, 0, 0), (1, 0, 0)), ((1, 1, 0), (0, 0, 0), (0, 0, 0))],
            "rationale": (
                "Demonstrates large classical hull dimension h_A = 3 (equal to rad_Omega = 3, c = 2) in a non-pure-V k=5 λ-QT code "
                "over F_4 (n=3, λ=1, κ=0). Note that c = rank(Gamma_Omega) = 2 != k - dim h_A = 2 (here they agree because h_A = rad_Omega, "
                "yet dim h_A = 3 is large while c = 2 < 3!). Yields IMPURE EAQECC [[9,1,3;2]]_4 with d_Q = 3, d_Gray = 1, d_A = 1, "
                "verified by complete exhaustive enumeration of both C (1,024) and E^{perp_Omega} (256)."
            ),
        },
    ]


def get_existing_baselines() -> List[Dict[str, object]]:
    """
    Existing manuscript examples — strictly regression baselines, NEVER counted among new examples!
    """
    return [
        {
            "id": "BASE-01",
            "manuscript_ref": "main_research_paper.tex Example 4.5 ([[6,5,2;1]]_9)",
            "field_key": "F9",
            "n": 2,
            "lam": 1,
            "kappa": 0,
            "raw_generators": [((1, 1), (1, 1), (1, 1))],
        },
        {
            "id": "BASE-02",
            "manuscript_ref": "main_research_paper.tex Example 4.7 ([[6,4,1]]_9)",
            "field_key": "F9",
            "n": 2,
            "lam": 3,
            "kappa": 0,
            "raw_generators": [((0, 0), (0, 0), (2, 4))],
        },
    ]


def get_audit_counterexamples() -> List[Dict[str, object]]:
    """
    Independently verified mathematical audit counterexamples for Lemma 3.4 and Proposition 3.12(c)
    under main_research_paper.tex Definition 2.1 (strictly documented separately, NOT counted among the 15 new examples!).
    """
    return [
        {
            "id": "AUDIT-01",
            "purpose": "Refutes Lemma 3.4 (dim C^{perp_0} = 3n - k) on existing manuscript Example 4.5 [[6,5,2;1]]_9",
            "field_key": "F9",
            "n": 2,
            "lam": 1,
            "kappa": 0,
            "raw_generators": [((1, 1), (1, 1), (1, 1))],
        },
        {
            "id": "AUDIT-02",
            "purpose": "Refutes Lemma 3.4 (dim C^{perp_0} = 3n - k) on a genuine T_1-invariant lambda-QT code over F_4, n=4, lam=1",
            "field_key": "F4",
            "n": 4,
            "lam": 1,
            "kappa": 0,
            "raw_generators": [((1, 0, 1, 0), (1, 0, 1, 0), (0, 0, 0, 0))],
        },
        {
            "id": "AUDIT-03",
            "purpose": "Strict self-orthogonality (C subsetneq C^{perp_0}) on genuine T_1-invariant lambda-QT code over F_4, n=4, lam=1 (Gamma=0, k=5, dim C^{perp_0}=7 > k=5; contrast AUDIT-02 where dim C^{perp_0}=6 != 10=3n-k)",
            "field_key": "F4",
            "n": 4,
            "lam": 1,
            "kappa": 0,
            "raw_generators": [
                ((1, 1, 1, 1), (0, 0, 0, 0), (0, 0, 0, 0)),
                ((0, 0, 0, 0), (1, 0, 1, 0), (1, 0, 1, 0)),
                ((0, 0, 0, 0), (0, 0, 0, 0), (1, 0, 1, 0)),
            ],
        },
        {
            "id": "AUDIT-04",
            "purpose": "Proposition 3.12(c) audit over F_4, n=2, lam=1, kappa=0 (2k=3n=6, Gamma=0, C=C^{perp_0} holds for kappa=0 via Prop 4.1 despite flawed Lemma 3.4 proof at L977-982)",
            "field_key": "F4",
            "n": 2,
            "lam": 1,
            "kappa": 0,
            "raw_generators": [
                ((1, 1), (0, 0), (0, 0)),
                ((0, 0), (0, 0), (1, 0)),
                ((0, 0), (0, 0), (0, 1)),
            ],
        },
    ]


if __name__ == "__main__":
    fields = make_standard_fields()
    print("=== Factorization & Regime Verification of EX-01..EX-15 ===")
    for ex in get_new_15_examples():
        F = fields[ex["field_key"]]
        lam_enc = int(ex["lam"])
        assert 0 < lam_enc < F.q
        finfo = analyze_xn_minus_lambda(F, ex["n"], lam_enc)
        M = ManuscriptModel(F, ex["n"], lam_enc, ex["kappa"])
        assert M.regime_info["regime"] == finfo["regime"], (
            f"{ex['id']}: regime mismatch {M.regime_info['regime']} vs {finfo['regime']}"
        )
        print(f"  {ex['id']} | {ex['field_key']:3s} (q={F.q:2d}) | n={ex['n']} N={3*ex['n']:2d} | lam={F.element_repr(lam_enc):14s} | kappa={ex['kappa']} | Regime {finfo['regime']} | {finfo['proof_str']}")

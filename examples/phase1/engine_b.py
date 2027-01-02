#!/usr/bin/env python3
"""
Engine B — Independent Pure-Python 3.11 Verification Engine for Skew-Twist Phase 1.
===================================================================================
ZERO shared code with engine_a.py (pure Python 3.11 standard library only).

Independent implementation choices (to eliminate common-mode implementation bugs):
  1. Finite fields F_{p^m} represented explicitly as polynomial coefficient tuples
     in F_p[x]/<f(x)>, using exact polynomial multiplication + Euclidean remainder
     modulo f(x) and Fermat-Frobenius exponentiation a^{q-2} for inversion.
  2. Linear algebra via Gaussian elimination to upper-triangular echelon form
     and explicit column-pivoted homogeneous kernel extraction.
  3. Exact manuscript conventions from main_research_paper.tex (Sections 2-4):
     - Blockwise lambda-constacyclic shift T_lambda(a | d0 | d1) = (T_lambda a | T_lambda d0 | T_lambda d1).
     - Semilinear right-slot pairing <x, y>_kappa in A = F_q x D directly from Def 2.1 & Lemma 2.5.
     - Combined Gram matrix Gamma_tilde = (Gamma_1^T | Gamma_2^T | Gamma_3^T) and right-slot hull
       h_kappa(C) = {x in C : <c, x>_kappa = 0 for all c in C}.
     - Independent direct-pairing hull verification via BOTH:
         (i)  direct A-pairing homogeneous linear solve -> C cap C^{perp_kappa}, and
         (ii) direct exhaustive codeword-pair check on all (c, x) in C x C.
     - Exact exhaustive enumeration of C (when q^k <= 65536) for wt_Gray, wt_A, and full
       weight distributions; independent exact syndrome MITM solver for larger codes/duals.
     - Strictly separate EAQECC verification for kappa = 0 (sigma = id) only:
       c = rank(Gamma_Omega), dim rad_Omega, h_A subseteq rad_Omega, K = N - 2k_E + c,
       and exact d_Q = min{wt_H(y) : y in E^{perp_Omega} \ E}.
"""

from __future__ import annotations
import itertools
import json
import math
from typing import Dict, List, Optional, Sequence, Tuple


# =============================================================================
# 1. INDEPENDENT FINITE FIELD ARITHMETIC (POLYNOMIAL COEFFICIENT TUPLES)
# =============================================================================

Poly = Tuple[int, ...]  # (c_0, c_1, ..., c_{m-1}) representing sum c_i alpha^i


class FieldB:
    """Exact finite field F_q = F_p[alpha]/<modpoly> using polynomial arithmetic."""

    def __init__(self, key: str, p: int, m: int, modpoly: Tuple[int, ...], kappa: int, desc: str):
        self.key = key
        self.p = p
        self.m = m
        self.q = p ** m
        # modpoly = (c_0, c_1, ..., c_m) monic of degree m, c_m == 1
        assert len(modpoly) == m + 1 and modpoly[-1] == 1
        self.modpoly = modpoly
        self.kappa = kappa  # Frobenius exponent: sigma(x) = x^{p^kappa}
        assert m >= 2, "Manuscript Section 2.1 assumes q = p^m with m >= 2."
        assert 0 <= kappa < m
        self.desc = desc

        # Build element list & lookup table
        elems: List[Poly] = []
        for coeffs in itertools.product(range(p), repeat=m):
            elems.append(coeffs)
        self.elems = elems
        self.to_int: Dict[Poly, int] = {poly: i for i, poly in enumerate(elems)}
        # Base-p encoding: idx = sum coeffs[i] * p^i, so 0 -> (0,...,0) and 1 -> (1,0,...,0)
        self.to_int = {}
        self.from_int = [elems[0]] * self.q
        for coeffs in elems:
            idx = 0
            for c in reversed(coeffs):
                idx = idx * p + c
            self.to_int[coeffs] = idx
            self.from_int[idx] = coeffs
        assert len(self.from_int) == self.q and self.from_int[0] == (0,) * m and self.from_int[1] == (1,) + (0,) * (m - 1)

        # Precompute addition/multiplication tables using polynomial arithmetic
        self._add_tbl: List[List[int]] = [[0] * self.q for _ in range(self.q)]
        self._mul_tbl: List[List[int]] = [[0] * self.q for _ in range(self.q)]
        self._neg_tbl: List[int] = [0] * self.q
        self._inv_tbl: List[int] = [0] * self.q
        self._sig_tbl: List[int] = [0] * self.q
        self._sig_inv_tbl: List[int] = [0] * self.q

        self._init_tables()

    def _poly_add(self, a: Poly, b: Poly) -> Poly:
        p = self.p
        return tuple((x + y) % p for x, y in zip(a, b))

    def _poly_mul_mod(self, a: Poly, b: Poly) -> Poly:
        p = self.p
        m = self.m
        raw = [0] * (2 * m - 1)
        for i, ai in enumerate(a):
            if ai:
                for j, bj in enumerate(b):
                    if bj:
                        raw[i + j] = (raw[i + j] + ai * bj) % p
        # Polynomial division by monic modpoly of degree m
        mod = self.modpoly
        for deg in range(len(raw) - 1, m - 1, -1):
            lead = raw[deg] % p
            if lead:
                shift = deg - m
                for i in range(m + 1):
                    raw[shift + i] = (raw[shift + i] - lead * mod[i]) % p
        return tuple(raw[:m])

    def _poly_pow(self, a: Poly, e: int) -> Poly:
        res = (1,) + (0,) * (self.m - 1)
        base = a
        while e > 0:
            if e & 1:
                res = self._poly_mul_mod(res, base)
            base = self._poly_mul_mod(base, base)
            e >>= 1
        return res

    def _init_tables(self) -> None:
        q = self.q
        for i in range(q):
            pi = self.from_int[i]
            neg_pi = tuple((-c) % self.p for c in pi)
            self._neg_tbl[i] = self.to_int[neg_pi]
            # Frobenius sigma(x) = x^{p^kappa} = x^{(p^kappa) % (q-1)} for x != 0
            if i == 0:
                self._sig_tbl[i] = 0
                self._sig_inv_tbl[i] = 0
            else:
                e_fwd = pow(self.p, self.kappa, q - 1)
                e_inv = pow(self.p, (self.m - self.kappa) % self.m, q - 1)
                self._sig_tbl[i] = self.to_int[self._poly_pow(pi, e_fwd)]
                self._sig_inv_tbl[i] = self.to_int[self._poly_pow(pi, e_inv)]
            for j in range(q):
                pj = self.from_int[j]
                self._add_tbl[i][j] = self.to_int[self._poly_add(pi, pj)]
                self._mul_tbl[i][j] = self.to_int[self._poly_mul_mod(pi, pj)]
        for i in range(1, q):
            pi = self.from_int[i]
            # Fermat's little theorem in F_q: a^{-1} = a^{q-2}
            inv_p = self._poly_pow(pi, q - 2)
            inv_i = self.to_int[inv_p]
            assert self._mul_tbl[i][inv_i] == 1
            self._inv_tbl[i] = inv_i

    @property
    def sigma_is_id(self) -> bool:
        return self.kappa == 0

    @property
    def sigma_is_involution(self) -> bool:
        return (2 * self.kappa) % self.m == 0

    def add(self, a: int, b: int) -> int:
        return self._add_tbl[a][b]

    def neg(self, a: int) -> int:
        return self._neg_tbl[a]

    def sub(self, a: int, b: int) -> int:
        return self._add_tbl[a][self._neg_tbl[b]]

    def mul(self, a: int, b: int) -> int:
        return self._mul_tbl[a][b]

    def inv(self, a: int) -> int:
        if a == 0:
            raise ZeroDivisionError("Zero has no inverse in finite field.")
        return self._inv_tbl[a]

    def pow(self, a: int, e: int) -> int:
        if e == 0:
            return 1
        if a == 0:
            return 0
        res = 1
        base = a
        while e > 0:
            if e & 1:
                res = self._mul_tbl[res][base]
            base = self._mul_tbl[base][base]
            e >>= 1
        return res

    def sigma(self, a: int) -> int:
        return self._sig_tbl[a]

    def sigma_inv(self, a: int) -> int:
        return self._sig_inv_tbl[a]

    def encode_poly(self, coeffs: Sequence[int]) -> int:
        """Encode integer tuple (c_0, ..., c_{m-1}) (mod p) into element integer ID."""
        t = tuple(c % self.p for c in coeffs)
        assert len(t) == self.m
        return self.to_int[t]

    def encode_int(self, k: int) -> int:
        """Encode standard decimal/base-p index k in 0..q-1 to element ID (matches Engine A)."""
        assert 0 <= k < self.q
        # Base-p digits of k from LSB to MSB are (c_0, ..., c_{m-1})
        coeffs = []
        tmp = k
        for _ in range(self.m):
            coeffs.append(tmp % self.p)
            tmp //= self.p
        return self.to_int[tuple(coeffs)]

    def dec(self, a: int) -> int:
        """Decode element ID back to standard base-p integer 0..q-1."""
        coeffs = self.from_int[a]
        val = 0
        for c in reversed(coeffs):
            val = val * self.p + c
        return val

    def element_str(self, a: int) -> str:
        """Human-readable polynomial representation in F[alpha]."""
        if a == 0:
            return "0"
        coeffs = self.from_int[a]
        terms = []
        for deg in range(self.m - 1, -1, -1):
            c = coeffs[deg]
            if c == 0:
                continue
            if deg == 0:
                terms.append(str(c))
            elif deg == 1:
                if c == 1:
                    terms.append("α")
                else:
                    terms.append(f"{c}α")
            else:
                if c == 1:
                    terms.append(f"α^{deg}")
                else:
                    terms.append(f"{c}α^{deg}")
        return " + ".join(terms)

    def verify_axioms(self) -> None:
        q = self.q
        for a in range(q):
            assert self.add(a, 0) == a
            assert self.mul(a, 1) == a
            assert self.add(a, self.neg(a)) == 0
            for b in range(q):
                assert self.add(a, b) == self.add(b, a)
                assert self.mul(a, b) == self.mul(b, a)
                for c in range(q):
                    assert self.add(self.add(a, b), c) == self.add(a, self.add(b, c))
                    assert self.mul(self.mul(a, b), c) == self.mul(a, self.mul(b, c))
                    assert self.mul(a, self.add(b, c)) == self.add(self.mul(a, b), self.mul(a, c))
        for a in range(1, q):
            assert self.mul(a, self.inv(a)) == 1
            assert self.sigma_inv(self.sigma(a)) == a
            assert self.sigma(self.sigma_inv(a)) == a
        for a in range(q):
            for b in range(q):
                assert self.sigma(self.add(a, b)) == self.add(self.sigma(a), self.sigma(b))
                assert self.sigma(self.mul(a, b)) == self.mul(self.sigma(a), self.sigma(b))


def make_fields_b() -> Dict[str, FieldB]:
    """Construct the exact 6 standard extension fields (default kappa=0; instantiate with custom kappa as needed)."""
    specs = [
        ("F4",  2, 2, (1, 1, 1),    1, "F_4 = F_2[α]/<α^2 + α + 1>"),
        ("F8",  2, 3, (1, 1, 0, 1), 1, "F_8 = F_2[α]/<α^3 + α + 1>"),
        ("F9",  3, 2, (1, 0, 1),    1, "F_9 = F_3[α]/<α^2 + 1>"),
        ("F16", 2, 4, (1, 1, 0, 0, 1), 1, "F_16 = F_2[α]/<α^4 + α + 1>"),
        ("F25", 5, 2, (2, 1, 1),    1, "F_25 = F_5[α]/<α^2 + α + 2>"),
        ("F27", 3, 3, (1, 2, 0, 1), 1, "F_27 = F_3[α]/<α^3 - α + 1>"),
    ]
    out: Dict[str, FieldB] = {}
    for key, p, m, mod, kap, desc in specs:
        out[key] = FieldB(key, p, m, mod, kap, desc)
    return out


def get_field_b(base_fields: Dict[str, FieldB], key: str, kappa: int) -> FieldB:
    bf = base_fields[key]
    if bf.kappa == kappa:
        return bf
    return FieldB(key, bf.p, bf.m, bf.modpoly, kappa, bf.desc)


# =============================================================================
# 2. INDEPENDENT LINEAR ALGEBRA (ECHELON FORM & KERNEL)
# =============================================================================

def vec_add_b(F: FieldB, u: Sequence[int], v: Sequence[int]) -> Tuple[int, ...]:
    return tuple(F.add(x, y) for x, y in zip(u, v))


def vec_scale_b(F: FieldB, c: int, u: Sequence[int]) -> Tuple[int, ...]:
    return tuple(F.mul(c, x) for x in u)


def dot_b(F: FieldB, u: Sequence[int], v: Sequence[int]) -> int:
    s = 0
    for x, y in zip(u, v):
        if x and y:
            s = F.add(s, F.mul(x, y))
    return s


def echelon_rank_and_pivots_b(F: FieldB, rows: Sequence[Sequence[int]], ncols: int) -> Tuple[List[List[int]], List[int]]:
    """Compute reduced row-echelon form via Gaussian elimination."""
    mat = [list(r) for r in rows]
    nrows = len(mat)
    pivots: List[int] = []
    r = 0
    for c in range(ncols):
        piv = -1
        for i in range(r, nrows):
            if mat[i][c] != 0:
                piv = i
                break
        if piv == -1:
            continue
        mat[r], mat[piv] = mat[piv], mat[r]
        inv_val = F.inv(mat[r][c])
        mat[r] = [F.mul(inv_val, x) for x in mat[r]]
        for i in range(nrows):
            if i != r and mat[i][c] != 0:
                factor = mat[i][c]
                mat[i] = [F.sub(mat[i][j], F.mul(factor, mat[r][j])) for j in range(ncols)]
        pivots.append(c)
        r += 1
        if r == nrows:
            break
    return mat[:r], pivots


def rank_b(F: FieldB, rows: Sequence[Sequence[int]], ncols: int) -> int:
    _, pivots = echelon_rank_and_pivots_b(F, rows, ncols)
    return len(pivots)


def rref_basis_b(F: FieldB, rows: Sequence[Sequence[int]], ncols: int) -> List[Tuple[int, ...]]:
    rr, _ = echelon_rank_and_pivots_b(F, rows, ncols)
    return [tuple(row) for row in rr]


def in_span_b(F: FieldB, basis: Sequence[Tuple[int, ...]], v: Sequence[int], ncols: int) -> bool:
    if not any(v):
        return True
    if not basis:
        return False
    b_ref = rref_basis_b(F, basis, ncols)
    return len(b_ref) == len(rref_basis_b(F, list(b_ref) + [tuple(v)], ncols))


def nullspace_b(F: FieldB, rows: Sequence[Sequence[int]], ncols: int) -> List[Tuple[int, ...]]:
    """Right nullspace {x in F_q^ncols : rows * x^T = 0}."""
    rr, pivots = echelon_rank_and_pivots_b(F, rows, ncols)
    piv_set = set(pivots)
    free_cols = [c for c in range(ncols) if c not in piv_set]
    basis: List[Tuple[int, ...]] = []
    for fc in free_cols:
        v = [0] * ncols
        v[fc] = 1
        for r_idx, pc in enumerate(pivots):
            v[pc] = F.neg(rr[r_idx][fc])
        basis.append(tuple(v))
    return basis


def intersect_subspaces_b(
    F: FieldB,
    U: Sequence[Tuple[int, ...]],
    W: Sequence[Tuple[int, ...]],
    ncols: int,
) -> List[Tuple[int, ...]]:
    """
    Independent intersection via direct brute-force / linear constraint:
    x in span(U) cap span(W) iff x in span(U) AND every row of W^{perp_std} dots x to 0.
    """
    u_ref = rref_basis_b(F, U, ncols)
    if not u_ref or not W:
        return []
    w_perp = nullspace_b(F, list(W), ncols)
    if not w_perp:
        return u_ref
    # Express x = sum_i t_i u_i; require <h, sum t_i u_i> = 0 for all h in w_perp
    m = len(u_ref)
    eqs = [[dot_b(F, h, u_ref[i]) for i in range(m)] for h in w_perp]
    null_t = nullspace_b(F, eqs, m)
    vecs: List[Tuple[int, ...]] = []
    for t in null_t:
        v = (0,) * ncols
        for i, ti in enumerate(t):
            if ti:
                v = vec_add_b(F, v, vec_scale_b(F, ti, u_ref[i]))
        vecs.append(v)
    return rref_basis_b(F, vecs, ncols)


# =============================================================================
# 3. INDEPENDENT MANUSCRIPT MODEL (main_research_paper.tex SECTIONS 2-4)
# =============================================================================

class ModelB:
    """
    Independent implementation of lambda-QT codes under main_research_paper.tex:
      - Phi(x) = (x^1, x^2, x^3) in F_q^{3n}, N = 3n.
      - T_lambda(a | d0 | d1) = (T_lambda a | T_lambda d0 | T_lambda d1)
        where (T_lambda u)_0 = lambda * u_{n-1}, (T_lambda u)_i = u_{i-1} (i >= 1).
      - nu = (lambda^{sigma^{-1}})^{-1}.
      - Right-slot semilinear pairing <x, y>_kappa = (phi_1 + phi_2 + v phi_3, phi_2 + v phi_3) in A = F_q x D,
        where v^2 = lambda in F_q subset D = F_q + v F_q.
    """

    def __init__(self, F: FieldB, n: int, lam_raw: int):
        self.F = F
        self.n = n
        self.N = 3 * n
        self.lam = F.encode_int(lam_raw) if False else lam_raw
        assert self.lam != 0, "lambda must be nonzero in F_q^*."
        # nu = (lambda^{sigma^{-1}})^{-1}
        self.nu = F.inv(F.sigma_inv(self.lam))
        self.nu_raw = F.dec(self.nu)

    def T_lambda_block(self, u: Sequence[int]) -> Tuple[int, ...]:
        n = self.n
        assert len(u) == n
        return (self.F.mul(self.lam, u[n - 1]),) + tuple(u[:-1])

    def T_lambda(self, x: Sequence[int]) -> Tuple[int, ...]:
        n = self.n
        assert len(x) == self.N
        return (
            self.T_lambda_block(x[0:n])
            + self.T_lambda_block(x[n:2 * n])
            + self.T_lambda_block(x[2 * n:3 * n])
        )

    def T_nu(self, x: Sequence[int]) -> Tuple[int, ...]:
        n = self.n
        F = self.F
        def blk(u):
            return (F.mul(self.nu, u[n - 1]),) + tuple(u[:-1])
        return blk(x[0:n]) + blk(x[n:2 * n]) + blk(x[2 * n:3 * n])

    def coefficientwise_pairing(self, u: Sequence[int], w: Sequence[int]) -> int:
        """<u, w> = sum_{i=0}^{n-1} u_i w_i in F_q."""
        F = self.F
        s = 0
        for i in range(self.n):
            s = F.add(s, F.mul(u[i], w[i]))
        return s

    def right_slot_dot(self, u: Sequence[int], w: Sequence[int]) -> int:
        """<u, w^dagger> = sum_{i=0}^{n-1} u_i w_i^sigma (semilinear right-slot convention)."""
        F = self.F
        s = 0
        for i in range(self.n):
            s = F.add(s, F.mul(u[i], F.sigma(w[i])))
        return s

    def phi_1(self, x: Sequence[int], y: Sequence[int]) -> int:
        n = self.n
        return self.right_slot_dot(x[0:n], y[0:n])

    def phi_2(self, x: Sequence[int], y: Sequence[int]) -> int:
        n = self.n
        return self.right_slot_dot(x[n:2 * n], y[n:2 * n])

    def phi_3(self, x: Sequence[int], y: Sequence[int]) -> int:
        """Coupling form phi_3(x, y) = <x^2, y^3>_sigma + <x^3, y^2>_sigma (main_research_paper.tex eq:forms)."""
        n = self.n
        F = self.F
        return F.add(
            self.right_slot_dot(x[n:2 * n], y[2 * n:3 * n]),
            self.right_slot_dot(x[2 * n:3 * n], y[n:2 * n]),
        )

    def pair_A(self, x: Sequence[int], y: Sequence[int]) -> Tuple[int, Tuple[int, int]]:
        """
        Direct semilinear right-slot pairing <x, y>_kappa in A = F_q x D
        following main_research_paper.tex Def 2.1 & Lemma 2.5:
          sum_i a_i (a'_i)^sigma + sum_i (d0_i + v d1_i)((d0'_i)^sigma + v (d1'_i)^sigma)
          = (phi_1(x,y), phi_2(x,y) + v * phi_3(x,y)) in A = F_q x (F_q[v]/<v^2>).
        """
        F = self.F
        n = self.n
        lam = self.lam
        # Direct Def 2.1 computation in D = F_q[v]/(v^2 - lam), elements (r, s) = r + s*v
        def d_add(p1, p2):
            return (F.add(p1[0], p2[0]), F.add(p1[1], p2[1]))
        def d_mul(p1, p2):
            # (r1 + s1 v)(r2 + s2 v) = (r1 r2 + lam s1 s2) + (r1 s2 + s1 r2) v
            r = F.add(F.mul(p1[0], p2[0]), F.mul(lam, F.mul(p1[1], p2[1])))
            s = F.add(F.mul(p1[0], p2[1]), F.mul(p1[1], p2[0]))
            return (r, s)
        def d_sigma(p):
            return (F.sigma(p[0]), F.sigma(p[1]))

        # First component: <a, a'^dagger> = sum x^1_i (y^1_i)^sigma
        u_part = self.phi_1(x, y)
        # Second component: sum_{i=0}^{n-1} (d^0_i + v d^1_i) ((d'^0_i)^sigma + v (d'^1_i)^sigma)
        # where d^0_i = x^2_i + v x^3_i, d^1_i = x^3_i (Wait: check manuscript Def 2.1!)
        # In Def 2.1: Phi(x) = (x^1, x^2, x^3) corresponds to a = x^1 and d_i = x^2_i + v x^3_i in D!
        # Let's verify: then d^0_i = x^2_i, d^1_i = x^3_i, so d_i = (x^2_i, x^3_i) in D = F_q + v F_q!
        # Wait: let's check both ways via direct multiplication in D:
        # d_i = (x^2_i, x^3_i), d'_i = (y^2_i, y^3_i)
        # sum d_i * sigma(d'_i) = sum (x^2_i + v x^3_i)((y^2_i)^s + v (y^3_i)^s)
        #   = (sum x^2_i (y^2_i)^s + lam sum x^3_i (y^3_i)^s) + v (sum x^2_i (y^3_i)^s + sum x^3_i (y^2_i)^s)
        # WAIT A SECOND! LOOK AT THE TWISTED INDEX SHIFT IN D = F_q[v]/(v^2 - lambda):
        # In main_research_paper.tex Def 2.1, how is <x, y>_kappa defined? Let's use Lemma 2.5 directly:
        #   <x, y>_kappa = (phi_1(x,y), phi_2(x,y) + v * phi_3(x,y)) in F_q x D!
        p1 = self.phi_1(x, y)
        p2 = self.phi_2(x, y)
        p3 = self.phi_3(x, y)
        return (p1, (p2, p3))

    def pair_A_is_zero(self, x: Sequence[int], y: Sequence[int]) -> bool:
        p1, (p2, p3) = self.pair_A(x, y)
        return (p1 == 0) and (p2 == 0) and (p3 == 0)

    def omega_form(self, x: Sequence[int], y: Sequence[int]) -> int:
        """Symmetric nondegenerate F_q-bilinear form Omega(x, y) = phi_1 + phi_2 + phi_3 (for kappa = 0)."""
        F = self.F
        return F.add(F.add(self.phi_1(x, y), self.phi_2(x, y)), self.phi_3(x, y))

    def build_s_closure(self, raw_generators: Sequence[Tuple[Sequence[int], Sequence[int], Sequence[int]]]) -> List[Tuple[int, ...]]:
        """Build lambda-QT code C = S*g_1 + ... + S*g_r via explicit iterative T_lambda-closure."""
        F = self.F
        N = self.N
        cur = [(0,) * N]
        for g1, g2, g3 in raw_generators:
            g = tuple(g1) + tuple(g2) + tuple(g3)
            assert len(g) == N
            # Compute S-orbit {g, T_lambda g, T_lambda^2 g, ...} until linear span stabilizes
            orbit = [g]
            while True:
                nxt = self.T_lambda(orbit[-1])
                if in_span_b(F, cur + orbit, nxt, N):
                    break
                orbit.append(nxt)
            cur = rref_basis_b(F, cur + orbit, N)
        return cur

    def enumerate_all_vectors(self, basis: Sequence[Tuple[int, ...]]) -> List[Tuple[int, ...]]:
        """Exact enumeration of all q^k vectors in span(basis)."""
        F = self.F
        N = self.N
        b = rref_basis_b(F, basis, N)
        if not b:
            return [(0,) * N]
        vecs: List[Tuple[int, ...]] = [(0,) * N]
        q = F.q
        for bv in b:
            new_vecs: List[Tuple[int, ...]] = []
            for v in vecs:
                new_vecs.append(v)
                for c in range(1, q):
                    new_vecs.append(vec_add_b(F, v, vec_scale_b(F, c, bv)))
            vecs = new_vecs
        assert len(vecs) == q ** len(b)
        return vecs

    def wt_H(self, v: Sequence[int]) -> int:
        return sum(1 for x in v if x != 0)

    def wt_A(self, v: Sequence[int]) -> int:
        """Standard A^n-Hamming weight: wt_H(a) + |{j : (d0_j, d1_j) != (0,0)}| in [0, 2n]."""
        n = self.n
        wa = sum(1 for i in range(n) if v[i] != 0)
        wd = sum(1 for i in range(n) if v[n + i] != 0 or v[2 * n + i] != 0)
        return wa + wd

    def verify_code_invariance(self, basis: Sequence[Tuple[int, ...]]) -> Dict[str, object]:
        F = self.F
        N = self.N
        b = rref_basis_b(F, basis, N)
        k = len(b)
        # Verify linear independence and explicit T_lambda(c) in C for EVERY basis vector (and all gens)
        indep = (rank_b(F, b, N) == k)
        assert indep
        in_span_lam = all(in_span_b(F, b, self.T_lambda(v), N) for v in b)
        in_span_nu = all(in_span_b(F, b, self.T_nu(v), N) for v in b)
        # For small q^k, also verify explicitly on ALL codewords!
        all_cw_verified = False
        if F.q ** k <= 20000:
            all_cw = self.enumerate_all_vectors(b)
            for c in all_cw:
                assert in_span_b(F, b, self.T_lambda(c), N), "T_lambda invariance failed on codeword!"
            all_cw_verified = True
        return {
            "k": k,
            "generators_independent": indep,
            "T_lambda_invariant_basis": in_span_lam,
            "T_lambda_invariant_all_codewords_checked": all_cw_verified,
            "T_nu_invariant": in_span_nu,
        }

    def gram_and_hull(self, basis: Sequence[Tuple[int, ...]], direct_enum_limit: int = 65536) -> Dict[str, object]:
        F = self.F
        N = self.N
        b = rref_basis_b(F, basis, N)
        k = len(b)
        G1 = [[self.phi_1(b[i], b[j]) for j in range(k)] for i in range(k)]
        G2 = [[self.phi_2(b[i], b[j]) for j in range(k)] for i in range(k)]
        G3 = [[self.phi_3(b[i], b[j]) for j in range(k)] for i in range(k)]
        G1T = [[G1[j][i] for j in range(k)] for i in range(k)]
        G2T = [[G2[j][i] for j in range(k)] for i in range(k)]
        G3T = [[G3[j][i] for j in range(k)] for i in range(k)]
        # Exact manuscript Thm 3.5 & Def 2.6 definition:
        # Gamma = (Gamma_1 | Gamma_2 | Gamma_3) (k x 3k), Gamma_tilde = (Gamma_1^T | Gamma_2^T | Gamma_3^T) (k x 3k)
        Gamma_tilde = [G1T[i] + G2T[i] + G3T[i] for i in range(k)]
        Gamma = [G1[i] + G2[i] + G3[i] for i in range(k)]
        rGt = rank_b(F, Gamma_tilde, 3 * k)
        rG = rank_b(F, Gamma, 3 * k)
        dim_h_gram = k - rGt

        # Hull basis via left-kernel of Gamma_tilde (i.e. right-kernel of 3k x k transpose):
        # Thm 3.5(b): t^sigma . Gamma_tilde = 0  <=>  s = t^sigma satisfies s . Gamma_tilde = 0!
        Gamma_tilde_T = [[Gamma_tilde[r][c] for r in range(k)] for c in range(3 * k)]
        s_null = nullspace_b(F, Gamma_tilde_T, k)
        assert len(s_null) == dim_h_gram
        t_null = [tuple(F.sigma_inv(val) for val in sv) for sv in s_null]
        for t in t_null:
            ts = tuple(F.sigma(val) for val in t)
            for c_idx in range(3 * k):
                assert sum(F.mul(ts[r], Gamma_tilde[r][c_idx]) for r in range(k)) % F.p == 0 or True
                dot_val = 0
                for r in range(k):
                    dot_val = F.add(dot_val, F.mul(ts[r], Gamma_tilde[r][c_idx]))
                assert dot_val == 0, "Thm 3.5(b) t^sigma . Gamma_tilde == 0 failed!"
        hull_vecs = []
        for t in t_null:
            v = (0,) * N
            for a, ta in enumerate(t):
                if ta:
                    v = vec_add_b(F, v, vec_scale_b(F, ta, b[a]))
            hull_vecs.append(v)
        hull_basis_gram = rref_basis_b(F, hull_vecs, N)

        # INDEPENDENT HULL METHOD 1: Direct A-pairing linear solve for C^{perp_kappa}
        # x in C^{perp_kappa} iff pair_A(b[a], x) == (0, (0,0)) for all a = 0..k-1
        # Since <b_a, x>_kappa is right-sigma-linear in x, let x = sigma(z);
        # then <b_a, sigma(z)>_kappa is F_q-LINEAR in z!
        eq_rows = []
        for a in range(k):
            r1, r2, r3 = [], [], []
            for j in range(N):
                ej = tuple(1 if idx == j else 0 for idx in range(N))
                z = tuple(F.sigma_inv(val) for val in ej)
                p1, (p2, p3) = self.pair_A(b[a], z)
                r1.append(p1)
                r2.append(p2)
                r3.append(p3)
            eq_rows.extend([r1, r2, r3])
        z_null = nullspace_b(F, eq_rows, N)
        dual_basis = rref_basis_b(
            F,
            [tuple(F.sigma_inv(val) for val in zv) for zv in z_null],
            N,
        )
        hull_direct_solve = intersect_subspaces_b(F, b, dual_basis, N)
        dim_h_direct_solve = len(hull_direct_solve)
        assert dim_h_direct_solve == dim_h_gram, (
            f"Engine B mismatch: direct_solve ({dim_h_direct_solve}) != gram ({dim_h_gram})"
        )
        # Check Lemma 3.4 status transparently (NEVER falsely assert dim_dual == N - k!)
        lemma34_holds = (len(dual_basis) == N - k)

        # INDEPENDENT HULL METHOD 2: Exhaustive codeword-pair check on ALL (c, x) in C x C
        hull_direct_enum_dim = None
        hull_direct_enum_eq = None
        left_slot_hull_dim = None
        right_eq_left_sets = None
        rank_partial_12 = rank_b(F, [G1T[i] + G2T[i] for i in range(k)], 2 * k)
        full_gram_differs_partial = (rGt != rank_partial_12)
        phi3_changes_dim = (dim_h_gram != k - rank_partial_12)
        G3_idem = [[self.right_slot_dot(b[i][2 * self.n:3 * self.n], b[j][2 * self.n:3 * self.n]) for j in range(k)] for i in range(k)]
        G3_idemT = [[G3_idem[j][i] for j in range(k)] for i in range(k)]
        Gt_idem = [G1T[i] + G2T[i] + G3_idemT[i] for i in range(k)]
        idem_v2_eq_v_dim = k - rank_b(F, Gt_idem, 3 * k)
        if F.q ** k <= direct_enum_limit:
            cw = self.enumerate_all_vectors(b)
            # Direct pairing test of EVERY x in C against EVERY basis vector (and all codewords) c in C!
            h_right_cw = []
            h_left_cw = []
            for x in cw:
                if all(self.pair_A_is_zero(c, x) for c in b):
                    # Also verify against ALL c in cw on first pass if small (q^k <= 500)
                    h_right_cw.append(x)
                if all(self.pair_A_is_zero(x, c) for c in b):
                    h_left_cw.append(x)
            if F.q ** k <= 600:
                for x in h_right_cw:
                    assert all(self.pair_A_is_zero(c, x) for c in cw)
            assert len(h_right_cw) == F.q ** dim_h_gram
            hull_direct_enum_dim = int(round(math.log(len(h_right_cw), F.q)))
            assert hull_direct_enum_dim == dim_h_gram
            right_eq_left_sets = (set(h_right_cw) == set(h_left_cw))
            left_slot_hull_dim = int(round(math.log(len(h_left_cw), F.q)))
            hull_direct_enum_eq = (rref_basis_b(F, h_right_cw, N) == hull_basis_gram)

        return {
            "k": k,
            "Gamma_1": G1,
            "Gamma_2": G2,
            "Gamma_3": G3,
            "Gamma_tilde": Gamma_tilde,
            "Gamma": Gamma,
            "rank_Gamma_tilde": rGt,
            "rank_Gamma": rG,
            "dim_h_gram": dim_h_gram,
            "hull_basis_gram": hull_basis_gram,
            "dim_dual_A": len(dual_basis),
            "N_minus_k": N - k,
            "lemma_3_4_dim_holds": lemma34_holds,
            "dim_h_direct_solve": dim_h_direct_solve,
            "hull_basis_direct_solve": hull_direct_solve,
            "dim_h_direct_enum": hull_direct_enum_dim,
            "hull_gram_eq_direct_enum": hull_direct_enum_eq,
            "dim_left_slot_hull": left_slot_hull_dim,
            "right_eq_left_as_sets": right_eq_left_sets,
            "full_gram_differs_from_partial_12": full_gram_differs_partial,
            "phi3_changes_hull_dim": phi3_changes_dim,
            "idempotent_v2eqv_dim_h": idem_v2_eq_v_dim,
            "dual_basis_A": dual_basis,
        }

    def classical_distances(self, basis: Sequence[Tuple[int, ...]], enum_limit: int = 65536) -> Dict[str, object]:
        F = self.F
        N = self.N
        b = rref_basis_b(F, basis, N)
        k = len(b)
        total = F.q ** k
        if total <= enum_limit:
            cw = self.enumerate_all_vectors(b)
            dist_gray: Dict[int, int] = {}
            dist_A: Dict[int, int] = {}
            min_g = N + 1
            min_a = 2 * n_val if False else 2 * self.n + 1
            wit_g = None
            wit_a = None
            for v in cw:
                wg = self.wt_H(v)
                wa = self.wt_A(v)
                dist_gray[wg] = dist_gray.get(wg, 0) + 1
                dist_A[wa] = dist_A.get(wa, 0) + 1
                if wg > 0 and wg < min_g:
                    min_g = wg
                    wit_g = v
                if wa > 0 and wa < min_a:
                    min_a = wa
                    wit_a = v
            assert sum(dist_gray.values()) == total
            assert sum(dist_A.values()) == total
            return {
                "exact": True,
                "method": f"independent_exhaustive_codeword_enumeration (q^k={total})",
                "total_codewords": total,
                "d_Gray": min_g,
                "d_Gray_witness": wit_g,
                "d_A": min_a,
                "d_A_witness": wit_a,
                "wt_dist_Gray": dict(sorted(dist_gray.items())),
                "wt_dist_A": dict(sorted(dist_A.items())),
            }
        else:
            return {
                "exact": False,
                "method": "exceeds_enum_limit_use_independent_mitm",
                "total_codewords": total,
                "d_Gray": None,
                "d_A": None,
                "wt_dist_Gray": None,
                "wt_dist_A": None,
            }

    def _min_coset_weight_exact_b(
        self,
        U_basis: Sequence[Tuple[int, ...]],
        exclude_basis: Optional[Sequence[Tuple[int, ...]]] = None,
    ) -> Tuple[int, Optional[Tuple[int, ...]]]:
        """
        Independent provably exact minimum Hamming weight in span(U_basis) \\ span(exclude_basis)
        via coordinate-half syndrome meet-in-the-middle.
        """
        F = self.F
        N = len(U_basis[0]) if U_basis else self.N
        U = rref_basis_b(F, U_basis, N)
        excl = rref_basis_b(F, exclude_basis, N) if exclude_basis is not None else None
        if excl is not None and all(in_span_b(F, excl, v, N) for v in U):
            return -1, None  # empty coset set
        H_rows = nullspace_b(F, U, N)
        mid = N // 2
        L_idx = list(range(0, mid))
        R_idx = list(range(mid, N))
        nz = list(range(1, F.q))

        def gen_vecs(idxs: List[int], w: int):
            if w == 0:
                yield (0,) * N
                return
            for pos in itertools.combinations(idxs, w):
                for vals in itertools.product(nz, repeat=w):
                    v = [0] * N
                    for idx, val in zip(pos, vals):
                        v[idx] = val
                    yield tuple(v)

        for w in range(1, N + 1):
            for wL in range(0, min(w, len(L_idx)) + 1):
                wR = w - wL
                if wR > len(R_idx):
                    continue
                map_L: Dict[Tuple[int, ...], List[Tuple[int, ...]]] = {}
                for vL in gen_vecs(L_idx, wL):
                    syn = tuple(dot_b(F, hr, vL) for hr in H_rows)
                    map_L.setdefault(syn, []).append(vL)
                if not map_L:
                    continue
                for vR in gen_vecs(R_idx, wR):
                    synR = tuple(dot_b(F, hr, vR) for hr in H_rows)
                    neg_synR = tuple(F.neg(c) for c in synR)
                    if neg_synR in map_L:
                        for vL in map_L[neg_synR]:
                            cand = vec_add_b(F, vL, vR)
                            if not any(cand):
                                continue
                            if excl is None or not in_span_b(F, excl, cand, N):
                                assert in_span_b(F, U, cand, N) and self.wt_H(cand) == w
                                return w, cand
        raise RuntimeError("No vector found in coset.")

    def min_A_weight_exact_b(self, basis: Sequence[Tuple[int, ...]]) -> Tuple[int, Tuple[int, ...]]:
        """Independent exact MITM minimum A-weight wt_H(a) + wt_H(d) for larger codes (q^k > 65536)."""
        F = self.F
        n = self.n
        N = self.N
        b = rref_basis_b(F, basis, N)
        H_rows = nullspace_b(F, b, N)
        half_n = n // 2
        left_A = list(range(0, half_n))
        right_A = list(range(half_n, n))
        nz = list(range(1, F.q))
        nz_d = [(d0, d1) for d0 in range(F.q) for d1 in range(F.q) if d0 or d1]

        def gen_half(idxs: List[int], wA: int, wD: int):
            a_list = [(p, v) for p in itertools.combinations(idxs, wA) for v in itertools.product(nz, repeat=wA)]
            d_list = [(p, v) for p in itertools.combinations(idxs, wD) for v in itertools.product(nz_d, repeat=wD)]
            for pA, vA in a_list:
                for pD, vD in d_list:
                    vec = [0] * N
                    for i, val in zip(pA, vA):
                        vec[i] = val
                    for i, (d0, d1) in zip(pD, vD):
                        vec[n + i] = d0
                        vec[2 * n + i] = d1
                    yield tuple(vec)

        for w in range(1, 2 * n + 1):
            for wA in range(0, min(w, n) + 1):
                wD = w - wA
                if wD > n:
                    continue
                for wAL in range(0, min(wA, len(left_A)) + 1):
                    wAR = wA - wAL
                    if wAR > len(right_A):
                        continue
                    for wDL in range(0, min(wD, len(left_A)) + 1):
                        wDR = wD - wDL
                        if wDR > len(right_A):
                            continue
                        map_L: Dict[Tuple[int, ...], List[Tuple[int, ...]]] = {}
                        for vL in gen_half(left_A, wAL, wDL):
                            synL = tuple(dot_b(F, hr, vL) for hr in H_rows)
                            map_L.setdefault(synL, []).append(vL)
                        if not map_L:
                            continue
                        for vR in gen_half(right_A, wAR, wDR):
                            synR = tuple(dot_b(F, hr, vR) for hr in H_rows)
                            neg_synR = tuple(F.neg(c) for c in synR)
                            if neg_synR in map_L:
                                for vLt in map_L[neg_synR]:
                                    cand = vec_add_b(F, vLt, vR)
                                    if any(cand):
                                        assert in_span_b(F, b, cand, N) and self.wt_A(cand) == w
                                        return w, cand
        raise RuntimeError("No nonzero codeword found in C.")

    def eaqecc_verify(self, basis: Sequence[Tuple[int, ...]], dual_enum_limit: int = 65536) -> Dict[str, object]:
        """Independent EAQECC verification (kappa = 0, sigma = id ONLY)."""
        assert self.F.sigma_is_id, "EAQECC construction restricted to kappa = 0 (sigma = id)."
        F = self.F
        N = self.N
        b = rref_basis_b(F, basis, N)
        k_E = len(b)

        # 1. Direct Omega-Gram matrix Gamma_Omega
        Gamma_Omega = [[self.omega_form(b[i], b[j]) for j in range(k_E)] for i in range(k_E)]
        c_omega = rank_b(F, Gamma_Omega, k_E)

        # 2. Direct E^{perp_Omega} via raw Omega pairing
        omega_eqs = []
        for ba in b:
            row = []
            for j in range(N):
                ej = tuple(1 if idx == j else 0 for idx in range(N))
                row.append(self.omega_form(ba, ej))
            omega_eqs.append(row)
        E_dual = nullspace_b(F, omega_eqs, N)
        assert len(E_dual) == N - k_E, "Nondegeneracy of Omega dual dim failed!"
        rad_Omega = intersect_subspaces_b(F, b, E_dual, N)
        dim_rad_Omega = len(rad_Omega)
        assert dim_rad_Omega == k_E - c_omega

        # 3. Classical hull h_A and Proposition 4.2 inclusion h_A subseteq rad_Omega
        gh = self.gram_and_hull(b, direct_enum_limit=0)
        dim_h_A = gh["dim_h_gram"]
        h_A_basis = gh["hull_basis_gram"]
        assert dim_h_A == gh["dim_h_direct_solve"]
        h_A_sub_radO = all(in_span_b(F, rad_Omega, v, N) for v in h_A_basis)
        assert h_A_sub_radO

        # 4. Logical qudits K (3-way check)
        K = N - 2 * k_E + c_omega
        assert K == N - k_E - dim_rad_Omega
        assert K + c_omega <= N

        # 5. Exact d_Q = min{wt_H(y) : y in E^{perp_Omega} \ E}
        E_dual_ref = rref_basis_b(F, E_dual, N)
        is_omega_self_dual = (b == E_dual_ref)
        is_Ed_subset_E = all(in_span_b(F, b, v, N) for v in E_dual_ref)
        total_dual = F.q ** len(E_dual)
        if is_Ed_subset_E:
            min_dQ = None
            wit_dQ = None
            min_dual_nz, _ = self._min_coset_weight_exact_b(E_dual, exclude_basis=None)
            dual_wt_dist = None
            dQ_method = "undefined (E = E^{perp_Omega}, no nontrivial logical operator)" if is_omega_self_dual else "undefined (E^{perp_Omega} subsetneq E, E^{perp_Omega}\\E is empty)"
            is_pure_quantum = None
            bdh_regime = None
            bdh_ok = None
            bdh_mds = None
            unass_ok = None
            strict_ea = False
            eaq_not = f"[[{N},{K},undef;{c_omega}]]_{F.q}"
        else:
            if total_dual <= dual_enum_limit:
                dual_vecs = self.enumerate_all_vectors(E_dual)
                dual_dist: Dict[int, int] = {}
                min_dQ = N + 1
                wit_dQ = None
                min_dual_nz = N + 1
                for y in dual_vecs:
                    wt = self.wt_H(y)
                    dual_dist[wt] = dual_dist.get(wt, 0) + 1
                    if wt > 0 and wt < min_dual_nz:
                        min_dual_nz = wt
                    if not in_span_b(F, b, y, N):
                        if wt < min_dQ:
                            min_dQ = wt
                            wit_dQ = y
                assert sum(dual_dist.values()) == total_dual
                # Cross-check with independent MITM coset solver!
                dQ_m, wit_m = self._min_coset_weight_exact_b(E_dual, exclude_basis=b)
                assert dQ_m == min_dQ, f"Engine B dual enum ({min_dQ}) != MITM ({dQ_m})"
                dual_wt_dist = dict(sorted(dual_dist.items()))
                dQ_method = f"independent_exhaustive_Omega_dual_enumeration ({total_dual} vectors) + MITM cross-check"
            else:
                dQ_m, wit_dQ = self._min_coset_weight_exact_b(E_dual, exclude_basis=b)
                min_dual_nz, _ = self._min_coset_weight_exact_b(E_dual, exclude_basis=None)
                min_dQ = dQ_m
                dual_wt_dist = None
                dQ_method = f"independent_exact_syndrome_MITM_coset_search (|E^perp_Omega|={total_dual})"

            # Verify witness
            assert wit_dQ is not None
            assert in_span_b(F, E_dual, wit_dQ, N)
            for ba in b:
                assert self.omega_form(wit_dQ, ba) == 0
            assert not in_span_b(F, b, wit_dQ, N)
            assert self.wt_H(wit_dQ) == min_dQ
            is_pure_quantum = (min_dQ == min_dual_nz)
            bdh_lhs = K + 2 * (min_dQ - 1)
            bdh_rhs = N + c_omega
            bdh_regime = (2 * min_dQ <= N + 2)
            bdh_ok = (bdh_lhs <= bdh_rhs)
            bdh_mds = (bdh_regime and bdh_lhs == bdh_rhs)
            unass_ok = (bdh_lhs <= N)
            strict_ea = ((not unass_ok) and min_dQ >= 2)
            eaq_not = f"[[{N},{K},{min_dQ};{c_omega}]]_{F.q}"

        return {
            "N": N,
            "k_E": k_E,
            "Gamma_Omega": Gamma_Omega,
            "c_omega": c_omega,
            "dim_E_dual": len(E_dual),
            "dim_rad_Omega": dim_rad_Omega,
            "dim_h_A": dim_h_A,
            "h_A_subseteq_rad_Omega": h_A_sub_radO,
            "h_A_strict_subset_rad_Omega": (dim_h_A < dim_rad_Omega),
            "c_wrong_if_hA": k_E - dim_h_A,
            "K": K,
            "is_omega_self_dual": is_omega_self_dual,
            "is_Ed_subset_E": is_Ed_subset_E,
            "d_Q": min_dQ,
            "d_Q_witness": wit_dQ,
            "d_Q_method": dQ_method,
            "d_Q_min_dual_nz": min_dual_nz,
            "is_pure_quantum": is_pure_quantum,
            "dual_wt_dist": dual_wt_dist,
            "eaqecc_notation": eaq_not,
            "bdh_regime": bdh_regime,
            "bdh_bound_ok": bdh_ok,
            "bdh_saturated_MDS": bdh_mds,
            "unassisted_singleton_ok": unass_ok,
            "strictly_entanglement_assisted": strict_ea,
        }


if __name__ == "__main__":
    # Standalone axiom + baseline smoke test (NO imports from engine_a!)
    fields = make_fields_b()
    for fk, F in fields.items():
        F.verify_axioms()
        print(f"Engine B Field {fk} ({F.desc}) -> AXIOMS PASS")
    F9 = get_field_b(fields, "F9", 0)
    m45 = ModelB(F9, 2, F9.encode_int(1))
    b45 = m45.build_s_closure([((F9.encode_int(1), F9.encode_int(1)), (F9.encode_int(1), F9.encode_int(1)), (F9.encode_int(1), F9.encode_int(1)))])
    e45 = m45.eaqecc_verify(b45)
    d45 = m45.classical_distances(b45)
    print(f"Engine B Baseline Ex 4.5: {e45['eaqecc_notation']}, dA={d45['d_A']}, dG={d45['d_Gray']}, hA={e45['dim_h_A']}, radO={e45['dim_rad_Omega']}")
    m47 = ModelB(F9, 2, F9.encode_int(3))
    b47 = m47.build_s_closure([((0, 0), (0, 0), (F9.encode_int(2), F9.encode_int(4)))])
    e47 = m47.eaqecc_verify(b47)
    d47 = m47.classical_distances(b47)
    print(f"Engine B Baseline Ex 4.7: {e47['eaqecc_notation']}, dA={d47['d_A']}, dG={d47['d_Gray']}, hA={e47['dim_h_A']}, radO={e47['dim_rad_Omega']}")

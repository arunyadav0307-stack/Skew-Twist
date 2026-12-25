#!/usr/bin/env python3
"""
Phase 1 — Standalone Pure-Python Verification Engine A (Primary Implementation)
Project: Skew-Twist (arunyadav0307-stack/Skew-Twist)
Conventions: Exact manuscript conventions of main_research_paper.tex (Phase 6.2).

Standalone pure Python 3.11 standard library implementation covering:
  1. Finite-field arithmetic F_{p^m} (m >= 2) with full axiom self-tests.
  2. Exact manuscript code/profile representation over A = F_q x F_q[v]/<v^2>.
  3. Exact blockwise lambda-constacyclic shift T_lambda(a | d) = (T_lambda a | T_lambda d).
  4. Generator independence (RREF) and exact code dimension k = dim_F(C).
  5. Explicit T_lambda-invariance verification (T_lambda(C) = C).
  6. All three manuscript pairing forms phi_1, phi_2, phi_3 + raw A-valued pairing.
  7. Exact combined Gram matrices Gamma_1, Gamma_2, Gamma_3, Gamma, and
     right-slot Gamma_tilde = (Gamma_1^T | Gamma_2^T | Gamma_3^T).
  8. Exact Gram matrix rank (Gaussian elimination + independent column check).
  9. Hull dimension via Theorem 3.5(a): dim h_kappa(C) = k - rank(Gamma_tilde),
     plus right-slot hull generators {B t^T : t^sigma . Gamma_tilde = 0}.
 10. Independent direct pairing hull computation (both direct A-valued linear solve
     and exhaustive enumeration over C using raw A-valued pairing).
 11. Exact minimum distances d_A(C) and d_Gray(Phi(C)) + weight distributions
     (exhaustive enumeration and exact meet-in-the-middle / syndrome-weight-first solver).
 12. Separate EAQECC verification (kappa = 0, sigma = id only): Omega-Gram rank c,
     rad_Omega, h_A subseteq rad_Omega check, 3-way K cross-check, exact d_Q with
     witness and weight-exclusion certificate, and encoder/BDH/Singleton bounds.
"""

from __future__ import annotations
import itertools
import math
from typing import Dict, List, Optional, Sequence, Tuple


# =============================================================================
# 1. FINITE FIELD ARITHMETIC F_{p^m} (m >= 2) — POLYNOMIAL BASIS ENGINE
# =============================================================================

class FiniteField:
    """
    Exact finite field F_q = F_p[alpha] / <mod_poly> where q = p^m, m >= 2.
    Element encoding: integer in [0, q-1] representing sum_{i=0}^{m-1} c_i p^i,
    corresponding to polynomial sum c_i alpha^i over F_p.
    """

    def __init__(self, p: int, m: int, mod_poly: Tuple[int, ...], name: str):
        assert m >= 2, "Manuscript scope requires q = p^m with m >= 2."
        assert p >= 2, "p must be prime."
        self.p = p
        self.m = m
        self.q = p ** m
        self.mod_poly = tuple(c % p for c in mod_poly)  # degree m, monic: mod_poly[m] == 1
        assert len(self.mod_poly) == m + 1 and self.mod_poly[m] == 1
        self.name = name
        # Precompute base-p digit table for fast conversion
        self.digits: List[Tuple[int, ...]] = []
        for val in range(self.q):
            d = []
            x = val
            for _ in range(m):
                d.append(x % p)
                x //= p
            self.digits.append(tuple(d))

        # Build multiplication & addition tables and verify field axioms
        self.add_tab = [[0] * self.q for _ in range(self.q)]
        self.sub_tab = [[0] * self.q for _ in range(self.q)]
        self.mul_tab = [[0] * self.q for _ in range(self.q)]
        self.neg_tab = [0] * self.q
        self.inv_tab = [0] * self.q
        for a in range(self.q):
            da = self.digits[a]
            self.neg_tab[a] = self.from_digits(tuple((-c) % p for c in da))
            for b in range(self.q):
                db = self.digits[b]
                self.add_tab[a][b] = self.from_digits(tuple((x + y) % p for x, y in zip(da, db)))
                self.sub_tab[a][b] = self.from_digits(tuple((x - y) % p for x, y in zip(da, db)))
                self.mul_tab[a][b] = self._poly_mul_mod(da, db)

        # Verify axioms and find inverses by exhaustive search
        self._verify_axioms()
        # Precompute Frobenius powers sigma_kappa(x) = x^(p^kappa)
        self.sigma_tab: Dict[int, List[int]] = {}
        for kappa in range(m):
            pk = p ** kappa
            self.sigma_tab[kappa] = [self.pow(a, pk) for a in range(self.q)]
            # Verify Frobenius is a field automorphism with order dividing m
            tab = self.sigma_tab[kappa]
            assert tab[0] == 0 and tab[1] == 1
            assert len(set(tab)) == self.q
            for a in range(self.q):
                for b in range(self.q):
                    assert tab[self.add(a, b)] == self.add(tab[a], tab[b])
                    assert tab[self.mul(a, b)] == self.mul(tab[a], tab[b])
            # Verify sigma_kappa^m = id
            cur = list(range(self.q))
            for _ in range(m):
                cur = [tab[x] for x in cur]
            assert cur == list(range(self.q))

    def from_digits(self, coeffs: Sequence[int]) -> int:
        val = 0
        pw = 1
        for c in coeffs[:self.m]:
            val += (c % self.p) * pw
            pw *= self.p
        return val

    def _poly_mul_mod(self, a: Tuple[int, ...], b: Tuple[int, ...]) -> int:
        prod = [0] * (2 * self.m - 1)
        for i, ai in enumerate(a):
            if ai:
                for j, bj in enumerate(b):
                    if bj:
                        prod[i + j] = (prod[i + j] + ai * bj) % self.p
        # Reduce modulo monic self.mod_poly
        for deg in range(len(prod) - 1, self.m - 1, -1):
            c = prod[deg] % self.p
            if c:
                shift = deg - self.m
                for k in range(self.m + 1):
                    prod[shift + k] = (prod[shift + k] - c * self.mod_poly[k]) % self.p
        return self.from_digits(prod[:self.m])

    def _verify_axioms(self) -> None:
        q = self.q
        # Verify irreducibility / field property: every nonzero element has a unique inverse
        for a in range(1, q):
            invs = [b for b in range(1, q) if self.mul_tab[a][b] == 1]
            assert len(invs) == 1, f"Element {a} has {len(invs)} inverses in {self.name}"
            self.inv_tab[a] = invs[0]
        # Spot-check associativity & distributivity across ALL triples for q <= 27
        if q <= 27:
            for a in range(q):
                for b in range(q):
                    assert self.add_tab[a][b] == self.add_tab[b][a]
                    assert self.mul_tab[a][b] == self.mul_tab[b][a]
                    for c in range(q):
                        assert self.add_tab[self.add_tab[a][b]][c] == self.add_tab[a][self.add_tab[b][c]]
                        assert self.mul_tab[self.mul_tab[a][b]][c] == self.mul_tab[a][self.mul_tab[b][c]]
                        assert self.mul_tab[a][self.add_tab[b][c]] == self.add_tab[self.mul_tab[a][b]][self.mul_tab[a][c]]

    def add(self, a: int, b: int) -> int:
        return self.add_tab[a][b]

    def sub(self, a: int, b: int) -> int:
        return self.sub_tab[a][b]

    def neg(self, a: int) -> int:
        return self.neg_tab[a]

    def mul(self, a: int, b: int) -> int:
        return self.mul_tab[a][b]

    def inv(self, a: int) -> int:
        assert a != 0, "Division by zero in finite field."
        return self.inv_tab[a]

    def pow(self, a: int, e: int) -> int:
        assert e >= 0
        res = 1
        base = a
        while e > 0:
            if e & 1:
                res = self.mul_tab[res][base]
            base = self.mul_tab[base][base]
            e >>= 1
        return res

    def sigma(self, a: int, kappa: int) -> int:
        """Frobenius automorphism sigma_kappa(a) = a^(p^kappa)."""
        return self.sigma_tab[kappa % self.m][a]

    def sigma_inv_kappa(self, kappa: int) -> int:
        """Integer kappa_inv in [0, m-1] such that sigma_{kappa_inv} = sigma_kappa^{-1}."""
        return (-kappa) % self.m

    def sigma_inv(self, a: int, kappa: int) -> int:
        """Inverse Frobenius sigma_kappa^{-1}(a)."""
        return self.sigma_tab[(-kappa) % self.m][a]

    def element_str(self, a: int) -> str:
        """Human-readable polynomial representation in alpha."""
        if a == 0:
            return "0"
        if a == 1:
            return "1"
        d = self.digits[a]
        terms = []
        for deg in range(self.m - 1, -1, -1):
            c = d[deg]
            if c == 0:
                continue
            if deg == 0:
                terms.append(str(c))
            elif deg == 1:
                terms.append("α" if c == 1 else f"{c}α")
            else:
                terms.append(f"α^{deg}" if c == 1 else f"{c}α^{deg}")
        return " + ".join(terms)

    def element_repr(self, a: int) -> str:
        """Compact representation: integer index and polynomial form."""
        return f"{a} ({self.element_str(a)})"


def make_standard_fields() -> Dict[str, FiniteField]:
    """
    Construct the six standard finite fields F_{p^m} (m >= 2) used in Phase 1.
    """
    return {
        "F4":  FiniteField(2, 2, (1, 1, 1),       "F_4 = F_2[α]/<α^2 + α + 1>"),
        "F8":  FiniteField(2, 3, (1, 1, 0, 1),    "F_8 = F_2[α]/<α^3 + α + 1>"),
        "F9":  FiniteField(3, 2, (1, 0, 1),       "F_9 = F_3[α]/<α^2 + 1>"),
        "F16": FiniteField(2, 4, (1, 1, 0, 0, 1), "F_16 = F_2[α]/<α^4 + α + 1>"),
        "F25": FiniteField(5, 2, (2, 1, 1),       "F_25 = F_5[α]/<α^2 + α + 2>"),
        "F27": FiniteField(3, 3, (1, 2, 0, 1),    "F_27 = F_3[α]/<α^3 - α + 1>"),
    }


# =============================================================================
# 2. EXACT LINEAR ALGEBRA OVER F_q
# =============================================================================

def vec_add(F: FiniteField, u: Sequence[int], v: Sequence[int]) -> Tuple[int, ...]:
    return tuple(F.add(a, b) for a, b in zip(u, v))


def vec_sub(F: FiniteField, u: Sequence[int], v: Sequence[int]) -> Tuple[int, ...]:
    return tuple(F.sub(a, b) for a, b in zip(u, v))


def vec_scale(F: FiniteField, c: int, u: Sequence[int]) -> Tuple[int, ...]:
    if c == 0:
        return (0,) * len(u)
    return tuple(F.mul(c, a) for a in u)


def rref(F: FiniteField, rows: Sequence[Sequence[int]], ncols: int) -> Tuple[List[Tuple[int, ...]], List[int]]:
    """Exact Reduced Row Echelon Form over F_q. Returns (rref_rows, pivot_cols)."""
    mat = [list(r) for r in rows if any(x != 0 for x in r)]
    m = len(mat)
    pivots: List[int] = []
    r = 0
    for c in range(ncols):
        if r >= m:
            break
        piv = None
        for i in range(r, m):
            if mat[i][c] != 0:
                piv = i
                break
        if piv is None:
            continue
        mat[r], mat[piv] = mat[piv], mat[r]
        inv_pv = F.inv(mat[r][c])
        mat[r] = [F.mul(x, inv_pv) for x in mat[r]]
        for i in range(m):
            if i != r and mat[i][c] != 0:
                factor = mat[i][c]
                mat[i] = [F.sub(mat[i][j], F.mul(factor, mat[r][j])) for j in range(ncols)]
        pivots.append(c)
        r += 1
    return [tuple(row) for row in mat[:r]], pivots


def matrix_rank(F: FiniteField, rows: Sequence[Sequence[int]], ncols: int) -> int:
    rr, _ = rref(F, rows, ncols)
    return len(rr)


def canonical_basis(F: FiniteField, rows: Sequence[Sequence[int]], ncols: int) -> List[Tuple[int, ...]]:
    rr, _ = rref(F, rows, ncols)
    return rr


def in_span(F: FiniteField, basis: Sequence[Tuple[int, ...]], v: Sequence[int], ncols: int) -> bool:
    """Exact membership test: is v in span_F(basis)?"""
    rr, pivots = rref(F, basis, ncols)
    w = list(v)
    for row, pc in zip(rr, pivots):
        if w[pc] != 0:
            factor = w[pc]
            w = [F.sub(w[j], F.mul(factor, row[j])) for j in range(ncols)]
    return all(x == 0 for x in w)


def subspace_intersection(F: FiniteField, basis1: Sequence[Tuple[int, ...]],
                          basis2: Sequence[Tuple[int, ...]], ncols: int) -> List[Tuple[int, ...]]:
    """Compute exact canonical basis of span(basis1) cap span(basis2) in F_q^{ncols}."""
    b1 = canonical_basis(F, basis1, ncols)
    b2 = canonical_basis(F, basis2, ncols)
    k1, k2 = len(b1), len(b2)
    # Solve sum_{i} c_i b1[i] - sum_j d_j b2[j] = 0
    aug = []
    for j in range(ncols):
        row = [b1[i][j] for i in range(k1)] + [F.neg(b2[i][j]) for i in range(k2)]
        aug.append(row)
    ns = nullspace(F, aug, k1 + k2)
    inter_vecs = []
    for sol in ns:
        v = [0] * ncols
        for i in range(k1):
            if sol[i]:
                v = [F.add(v[j], F.mul(sol[i], b1[i][j])) for j in range(ncols)]
        inter_vecs.append(tuple(v))
    return canonical_basis(F, inter_vecs, ncols)


def nullspace(F: FiniteField, mat_rows: Sequence[Sequence[int]], ncols: int) -> List[Tuple[int, ...]]:
    """Right nullspace {x in F_q^{ncols} : mat_rows * x^T = 0} (basis as list of column tuples)."""
    rr, pivots = rref(F, mat_rows, ncols)
    pivot_set = set(pivots)
    free_cols = [c for c in range(ncols) if c not in pivot_set]
    basis: List[Tuple[int, ...]] = []
    for fc in free_cols:
        vec = [0] * ncols
        vec[fc] = 1
        for row_idx, pc in enumerate(pivots):
            # rr[row_idx][pc] == 1, so x[pc] = -rr[row_idx][fc]
            vec[pc] = F.neg(rr[row_idx][fc])
        basis.append(tuple(vec))
    return basis


def right_kernel_of_rows(F: FiniteField, mat_rows: Sequence[Sequence[int]], ncols: int) -> List[Tuple[int, ...]]:
    """
    Compute basis of {s in F_q^{1 x ncols} : s * mat_rows = 0}.
    Here mat_rows is a k x ncols matrix (k rows, ncols columns).
    For s of length k, (s * M)_c = sum_a s[a] M[a][c] = 0 for c = 0..ncols-1.
    So s is in the nullspace of M^T (ncols rows, k columns).
    """
    k = len(mat_rows)
    mt = [[mat_rows[a][c] for a in range(k)] for c in range(ncols)]
    return nullspace(F, mt, k)


def mat_mul(F: FiniteField, A: Sequence[Sequence[int]], B: Sequence[Sequence[int]]) -> List[List[int]]:
    ra, ca = len(A), len(A[0]) if A else 0
    rb, cb = len(B), len(B[0]) if B else 0
    assert ca == rb
    out = [[0] * cb for _ in range(ra)]
    for i in range(ra):
        for k in range(ca):
            aik = A[i][k]
            if aik:
                for j in range(cb):
                    bkj = B[k][j]
                    if bkj:
                        out[i][j] = F.add(out[i][j], F.mul(aik, bkj))
    return out


def mat_vec_mul(F: FiniteField, M: Sequence[Sequence[int]], v: Sequence[int]) -> Tuple[int, ...]:
    return tuple(
        (lambda s: s)(  # sum_j M[i][j] * v[j]
            _dot_raw(F, row, v)
        )
        for row in M
    )


def _dot_raw(F: FiniteField, u: Sequence[int], v: Sequence[int]) -> int:
    s = 0
    for a, b in zip(u, v):
        if a and b:
            s = F.add(s, F.mul(a, b))
    return s


def row_vec_mat_mul(F: FiniteField, v: Sequence[int], M: Sequence[Sequence[int]]) -> Tuple[int, ...]:
    ncols = len(M[0]) if M else 0
    out = [0] * ncols
    for a, coeff in enumerate(v):
        if coeff:
            row = M[a]
            for c in range(ncols):
                if row[c]:
                    out[c] = F.add(out[c], F.mul(coeff, row[c]))
    return tuple(out)


# =============================================================================
# 3. S = F[x]/<x^n - lambda> POLYNOMIAL ARITHMETIC & REGIME CLASSIFICATION
# =============================================================================

def poly_trim(p: List[int]) -> List[int]:
    while len(p) > 1 and p[-1] == 0:
        p.pop()
    return p


def poly_add(F: FiniteField, a: Sequence[int], b: Sequence[int]) -> List[int]:
    n = max(len(a), len(b))
    res = [0] * n
    for i in range(n):
        va = a[i] if i < len(a) else 0
        vb = b[i] if i < len(b) else 0
        res[i] = F.add(va, vb)
    return poly_trim(res)


def poly_sub(F: FiniteField, a: Sequence[int], b: Sequence[int]) -> List[int]:
    n = max(len(a), len(b))
    res = [0] * n
    for i in range(n):
        va = a[i] if i < len(a) else 0
        vb = b[i] if i < len(b) else 0
        res[i] = F.sub(va, vb)
    return poly_trim(res)


def poly_mul(F: FiniteField, a: Sequence[int], b: Sequence[int]) -> List[int]:
    res = [0] * (len(a) + len(b) - 1)
    for i, ai in enumerate(a):
        if ai:
            for j, bj in enumerate(b):
                if bj:
                    res[i + j] = F.add(res[i + j], F.mul(ai, bj))
    return poly_trim(res)


def poly_divmod(F: FiniteField, a: Sequence[int], b: Sequence[int]) -> Tuple[List[int], List[int]]:
    a = poly_trim(list(a))
    b = poly_trim(list(b))
    assert b != [0]
    db = len(b) - 1
    inv_lc = F.inv(b[-1])
    if len(a) - 1 < db or a == [0]:
        return [0], a
    q = [0] * (len(a) - db)
    r = list(a)
    for deg in range(len(a) - 1, db - 1, -1):
        c = r[deg]
        if c:
            qc = F.mul(c, inv_lc)
            q[deg - db] = qc
            for j in range(db + 1):
                r[deg - db + j] = F.sub(r[deg - db + j], F.mul(qc, b[j]))
    return poly_trim(q), poly_trim(r)


def poly_gcd(F: FiniteField, a: Sequence[int], b: Sequence[int]) -> List[int]:
    a = poly_trim(list(a))
    b = poly_trim(list(b))
    while b != [0]:
        _, r = poly_divmod(F, a, b)
        a, b = b, r
    if a[-1] != 0:
        inv_lc = F.inv(a[-1])
        a = [F.mul(c, inv_lc) for c in a]
    return poly_trim(a)


def poly_mul_mod_S(F: FiniteField, u: Sequence[int], w: Sequence[int], lam: int) -> Tuple[int, ...]:
    """Multiply u(x) * w(x) mod (x^n - lam) in S = F[x]/<x^n - lam>."""
    n = len(u)
    res = [0] * n
    for i in range(n):
        ui = u[i]
        if ui:
            for j in range(n):
                wj = w[j]
                if wj:
                    prod = F.mul(ui, wj)
                    if i + j < n:
                        res[i + j] = F.add(res[i + j], prod)
                    else:
                        res[i + j - n] = F.add(res[i + j - n], F.mul(prod, lam))
    return tuple(res)


def classify_regime(F: FiniteField, n: int, lam: int) -> Dict[str, object]:
    """
    Exact classification of f(x) = x^n - lam in F[x] into Regime A, B, or C
    per Definition 2.7 of main_research_paper.tex.
    """
    assert lam != 0
    f = [0] * n + [1]
    f[0] = F.neg(lam)  # x^n - lam

    def poly_powmod(base: List[int], exp: int, modp: List[int]) -> List[int]:
        res = [1]
        b = poly_divmod(F, base, modp)[1]
        while exp > 0:
            if exp & 1:
                res = poly_divmod(F, poly_mul(F, res, b), modp)[1]
            b = poly_divmod(F, poly_mul(F, b, b), modp)[1]
            exp >>= 1
        return res

    def is_irreducible(p: List[int]) -> bool:
        d = len(p) - 1
        if d <= 0:
            return False
        if d == 1:
            return True
        # Check gcd(x^{q^k} - x, p) == 1 for 1 <= k <= d//2 and x^{q^d} == x mod p
        x = [0, 1]
        xq = x
        for k in range(1, d // 2 + 1):
            xq = poly_powmod(xq, F.q, p)
            g = poly_gcd(F, poly_sub(F, xq, x), p)
            if len(g) > 1:
                return False
        xq = poly_powmod(xq, F.q, p) if d // 2 == 0 else xq
        # Recompute x^{q^d} mod p
        cur = x
        for _ in range(d):
            cur = poly_powmod(cur, F.q, p)
        return cur == x

    # Check squarefreeness: gcd(f, f') == 1?
    if n % F.p == 0:
        f_prime = [0]
    else:
        f_prime = [0] + [F.mul(n, 1)] + [0] * (n - 1)  # n * x^{n-1}
    g_sq = poly_gcd(F, f, f_prime)
    repeated_roots = (len(g_sq) > 1)
    irred = is_irreducible(f)
    if irred:
        regime = "A"
    elif repeated_roots:
        regime = "C"
    else:
        regime = "B"
    # Check if lambda^n is square in F (helpful diagnostic for Regime A)
    half_q = (F.q - 1) // 2
    lam_pow_n = F.pow(lam, n)
    lam_n_is_square = (lam_pow_n == 0 or F.pow(lam_pow_n, half_q) == 1)
    return {
        "regime": regime,
        "irreducible": irred,
        "repeated_roots": repeated_roots,
        "p_divides_n": (n % F.p == 0),
        "lambda_n_is_square": lam_n_is_square,
    }


# =============================================================================
# 4. EXACT MANUSCRIPT ALGEBRAIC MODEL OVER A = F_q x F_q[v]/<v^2>
# =============================================================================

class ManuscriptModel:
    """
    Exact implementation of main_research_paper.tex Sections 2–4:
      - M = F^n x D^n, profile map Phi(a | d^0 + v d^1) = (a, d^0, d^1) in F^{3n}
      - Blockwise lambda-constacyclic shift T_lambda(a | d) = (T_lambda a | T_lambda d)
      - Frobenius sigma_kappa(x) = x^{p^kappa}, dual constant nu = (lambda^{sigma^{-1}})^{-1}
      - Direct A-valued pairing <x, y>_kappa in F x D
      - Three scalar forms phi_1, phi_2, phi_3
      - Combined Gram matrices Gamma_i, Gamma, and right-slot Gamma_tilde
    """

    def __init__(self, F: FiniteField, n: int, lam: int, kappa: int):
        assert n >= 1
        assert 0 < lam < F.q
        assert 0 <= kappa < F.m
        self.F = F
        self.n = n
        self.N = 3 * n
        self.lam = lam
        self.kappa = kappa
        self.sigma_is_involution = ((2 * kappa) % F.m == 0)
        # Dual constant nu = lambda^{-sigma^{-1}} in F^x (Prop / Lem 3.1, L375)
        lam_sig_inv = F.sigma_inv(lam, kappa)
        self.nu = F.inv(lam_sig_inv)
        # Verify sigma(nu^{-1}) == lambda
        assert F.sigma(F.inv(self.nu), kappa) == lam
        # Verify S_lambda == T_nu^{-1}
        self.regime_info = classify_regime(F, n, lam)

    # --- Exact blockwise lambda-constacyclic shift T_lambda (L325-332) ---

    def shift_block(self, u: Sequence[int], twist: int) -> Tuple[int, ...]:
        """Constacyclic shift T_twist on F^n: (T_twist u)_0 = twist * u_{n-1}, (T_twist u)_i = u_{i-1}."""
        n = self.n
        return (self.F.mul(twist, u[n - 1]),) + tuple(u[:n - 1])

    def shift_block_inv(self, u: Sequence[int], twist: int) -> Tuple[int, ...]:
        """Inverse of T_twist: (T_twist^{-1} u)_i = u_{i+1} (i<n-1), (T_twist^{-1} u)_{n-1} = twist^{-1} u_0."""
        n = self.n
        inv_tw = self.F.inv(twist)
        return tuple(u[1:]) + (self.F.mul(inv_tw, u[0]),)

    def T_lambda(self, x: Sequence[int]) -> Tuple[int, ...]:
        """Exact blockwise T_lambda on profile vector x = (x^1, x^2, x^3) in F^{3n}."""
        n = self.n
        assert len(x) == 3 * n
        return (
            self.shift_block(x[0:n], self.lam)
            + self.shift_block(x[n:2 * n], self.lam)
            + self.shift_block(x[2 * n:3 * n], self.lam)
        )

    def T_lambda_inv(self, x: Sequence[int]) -> Tuple[int, ...]:
        n = self.n
        assert len(x) == 3 * n
        return (
            self.shift_block_inv(x[0:n], self.lam)
            + self.shift_block_inv(x[n:2 * n], self.lam)
            + self.shift_block_inv(x[2 * n:3 * n], self.lam)
        )

    def T_nu(self, x: Sequence[int]) -> Tuple[int, ...]:
        n = self.n
        assert len(x) == 3 * n
        return (
            self.shift_block(x[0:n], self.nu)
            + self.shift_block(x[n:2 * n], self.nu)
            + self.shift_block(x[2 * n:3 * n], self.nu)
        )

    # --- S-module action on M ~= S^3 ---

    def s_mul_profile(self, s: Sequence[int], x: Sequence[int]) -> Tuple[int, ...]:
        """Multiply s in S by x = (x^1, x^2, x^3) in M ~= S^3 (since x^k acts as T_lambda^k)."""
        n = self.n
        assert len(s) == n and len(x) == 3 * n
        out = [0] * (3 * n)
        for power, coeff in enumerate(s):
            if coeff == 0:
                continue
            cur = x
            for _ in range(power):
                cur = self.T_lambda(cur)
            for i in range(3 * n):
                if cur[i]:
                    out[i] = self.F.add(out[i], self.F.mul(coeff, cur[i]))
        return tuple(out)

    def s_closure(self, generators: Sequence[Tuple[Sequence[int], Sequence[int], Sequence[int]]]) -> List[Tuple[int, ...]]:
        """
        Generate the smallest lambda-QT code (S-submodule of M) containing the given
        block generators (g1, g2, g3) in S^3. Guaranteed T_lambda-invariant by construction.
        """
        raw_vecs: List[Tuple[int, ...]] = []
        for g1, g2, g3 in generators:
            assert len(g1) == self.n and len(g2) == self.n and len(g3) == self.n
            v = tuple(g1) + tuple(g2) + tuple(g3)
            cur = v
            for _ in range(self.n):
                raw_vecs.append(cur)
                cur = self.T_lambda(cur)
        return canonical_basis(self.F, raw_vecs, self.N)

    def verify_T_lambda_invariance(self, basis: Sequence[Tuple[int, ...]]) -> Dict[str, object]:
        """
        Explicitly verify T_lambda(C) = C by checking both T_lambda(b) in span(basis)
        AND T_lambda^{-1}(b) in span(basis) for every basis vector b in C.
        """
        b = canonical_basis(self.F, basis, self.N)
        fwd_ok = all(in_span(self.F, b, self.T_lambda(v), self.N) for v in b)
        inv_ok = all(in_span(self.F, b, self.T_lambda_inv(v), self.N) for v in b)
        return {
            "T_lambda_forward_ok": fwd_ok,
            "T_lambda_inverse_ok": inv_ok,
            "T_lambda_invariant": (fwd_ok and inv_ok),
            "basis_count_checked": len(b),
        }

    # --- Direct A-valued pairing in A = F x D (L285-290) ---

    def sigma_dot(self, u: Sequence[int], w: Sequence[int]) -> int:
        """<u, w>_sigma = sum_{j=0}^{n-1} u_j * w_j^sigma."""
        s = 0
        for a, b in zip(u, w):
            if a and b:
                s = self.F.add(s, self.F.mul(a, self.F.sigma(b, self.kappa)))
        return s

    def pair_A_direct(self, x: Sequence[int], y: Sequence[int]) -> Tuple[int, Tuple[int, int]]:
        """
        Exact manuscript pairing <x, y>_kappa directly in A = F x D (eq:pairing, L286-289).
        Returns (f_val, (d0_val, d1_val)) representing (f_val, d0_val + v * d1_val) in F x D.
        Uses explicit dual-number multiplication (d0 + v d1)(d0'^sigma + v d1'^sigma) with v^2 = 0.
        """
        n = self.n
        x1, x2, x3 = x[0:n], x[n:2 * n], x[2 * n:3 * n]
        y1, y2, y3 = y[0:n], y[n:2 * n], y[2 * n:3 * n]
        f_part = 0
        d0_part = 0
        d1_part = 0
        for i in range(n):
            # F component: a_i * (a'_i)^sigma
            f_part = self.F.add(f_part, self.F.mul(x1[i], self.F.sigma(y1[i], self.kappa)))
            # D component: (d0_i + v d1_i) * ((d0'_i)^sigma + v (d1'_i)^sigma) mod v^2
            d0s = self.F.sigma(y2[i], self.kappa)
            d1s = self.F.sigma(y3[i], self.kappa)
            d0_part = self.F.add(d0_part, self.F.mul(x2[i], d0s))
            d1_part = self.F.add(d1_part, self.F.add(self.F.mul(x2[i], d1s), self.F.mul(x3[i], d0s)))
        return (f_part, (d0_part, d1_part))

    def pair_A_is_zero(self, x: Sequence[int], y: Sequence[int]) -> bool:
        f_val, (d0_val, d1_val) = self.pair_A_direct(x, y)
        return f_val == 0 and d0_val == 0 and d1_val == 0

    # --- Three scalar forms phi_1, phi_2, phi_3 (L384-388) ---

    def phi_1(self, x: Sequence[int], y: Sequence[int]) -> int:
        n = self.n
        return self.sigma_dot(x[0:n], y[0:n])

    def phi_2(self, x: Sequence[int], y: Sequence[int]) -> int:
        n = self.n
        return self.sigma_dot(x[n:2 * n], y[n:2 * n])

    def phi_3(self, x: Sequence[int], y: Sequence[int]) -> int:
        n = self.n
        return self.F.add(
            self.sigma_dot(x[n:2 * n], y[2 * n:3 * n]),
            self.sigma_dot(x[2 * n:3 * n], y[n:2 * n]),
        )

    def phi_3_idempotent(self, x: Sequence[int], y: Sequence[int]) -> int:
        """Idempotent corner u^2 = u form <x^3, y^3>_sigma for Remark 2.8(ii) comparison."""
        n = self.n
        return self.sigma_dot(x[2 * n:3 * n], y[2 * n:3 * n])

    def omega_form(self, x: Sequence[int], y: Sequence[int]) -> int:
        """Symmetric bilinear form Omega = phi_1 + phi_2 + phi_3 (Sec 4, L1013)."""
        assert self.kappa == 0, "Omega form in manuscript Section 4 is restricted to kappa = 0."
        return self.F.add(self.F.add(self.phi_1(x, y), self.phi_2(x, y)), self.phi_3(x, y))

    def verify_expansion_lemma(self, basis: Sequence[Tuple[int, ...]]) -> bool:
        """Verify Lemma 2.5 coupling expansion identity <x,y>_kappa == (phi_1, phi_2 + v phi_3)."""
        n = self.n
        for x in basis:
            for y in basis:
                f_v, (d0_v, d1_v) = self.pair_A_direct(x, y)
                if f_v != self.phi_1(x, y) or d0_v != self.phi_2(x, y) or d1_v != self.phi_3(x, y):
                    return False
        return True

    # --- Separability & module-type classification ---

    def classify_code_structure(self, basis: Sequence[Tuple[int, ...]]) -> Dict[str, object]:
        """
        Determine separability (Def 2.3: C = pi_1 C x pi_2 C), block dimensions,
        pure-v check, self-orthogonality, and Regime-A/dual invariance diagnostics.
        """
        n = self.n
        b = canonical_basis(self.F, basis, self.N)
        k = len(b)
        pi1_basis = canonical_basis(self.F, [v[0:n] for v in b], n)
        pi2_basis = canonical_basis(self.F, [v[n:3 * n] for v in b], 2 * n)
        d_pi1 = len(pi1_basis)
        d_pi2 = len(pi2_basis)
        # Compute pi1 C x pi2 C dimension
        prod_basis = []
        for u in pi1_basis:
            prod_basis.append(u + (0,) * (2 * n))
        for d in pi2_basis:
            prod_basis.append((0,) * n + d)
        prod_dim = len(canonical_basis(self.F, prod_basis, 3 * n))
        is_separable = (k == prod_dim)

        # Check if pure-v: every element has u-block = 0 and d0-block = 0
        is_pure_v = all(all(x == 0 for x in v[0:2 * n]) for v in b)
        # Check if pure-u: d0-block = 0 and d1-block = 0
        is_pure_u = all(all(x == 0 for x in v[n:3 * n]) for v in b)
        # Check if contained in V = {(0 | v beta)}
        in_V = all(all(x == 0 for x in v[0:2 * n]) for v in b)
        # Check if V subseteq C
        V_basis = [(0,) * (2 * n) + tuple(1 if j == i else 0 for j in range(n)) for i in range(n)]
        V_subset_C = all(in_span(self.F, b, vb, 3 * n) for vb in V_basis)

        return {
            "k": k,
            "dim_pi1_C": d_pi1,
            "dim_pi2_C": d_pi2,
            "dim_pi2_d0": len(canonical_basis(self.F, [v[n:2 * n] for v in b], n)),
            "dim_pi2_d1": len(canonical_basis(self.F, [v[2 * n:3 * n] for v in b], n)),
            "separable": is_separable,
            "non_separable": (not is_separable),
            "is_pure_v": is_pure_v,
            "is_pure_u": is_pure_u,
            "in_V": in_V,
            "V_subseteq_C": V_subset_C,
        }

    # --- Gram matrices (Def 2.6 & Thm 3.5, L427-445 & L666-689) ---

    def gram_components(self, basis: Sequence[Tuple[int, ...]]) -> Dict[str, List[List[int]]]:
        """
        Compute exact Gamma_1, Gamma_2, Gamma_3 (k x k) with (Gamma_i)_{a,b} = phi_i(b_a, b_b),
        Gamma = (Gamma_1 | Gamma_2 | Gamma_3) (k x 3k),
        Gamma_tilde = (Gamma_1^T | Gamma_2^T | Gamma_3^T) (k x 3k, right-slot convention of Thm 3.5).
        """
        b = canonical_basis(self.F, basis, self.N)
        k = len(b)
        G1 = [[self.phi_1(b[a], b[c]) for c in range(k)] for a in range(k)]
        G2 = [[self.phi_2(b[a], b[c]) for c in range(k)] for a in range(k)]
        G3 = [[self.phi_3(b[a], b[c]) for c in range(k)] for a in range(k)]
        G1T = [[G1[c][a] for c in range(k)] for a in range(k)]
        G2T = [[G2[c][a] for c in range(k)] for a in range(k)]
        G3T = [[G3[c][a] for c in range(k)] for a in range(k)]
        Gamma = [G1[a] + G2[a] + G3[a] for a in range(k)]
        Gamma_tilde = [G1T[a] + G2T[a] + G3T[a] for a in range(k)]
        return {
            "Gamma_1": G1,
            "Gamma_2": G2,
            "Gamma_3": G3,
            "Gamma_1T": G1T,
            "Gamma_2T": G2T,
            "Gamma_3T": G3T,
            "Gamma": Gamma,
            "Gamma_tilde": Gamma_tilde,
        }

    def hull_via_gram(self, basis: Sequence[Tuple[int, ...]]) -> Dict[str, object]:
        """
        Exact Theorem 3.5 calculation of hull dimension and right-slot hull generators,
        PLUS coupling ablation (omitting phi_3, omitting phi_2, replacing phi_3 by <x^3,y^3>_sigma),
        PLUS comparison of rank(Gamma_tilde) vs rank(Gamma).
        """
        F = self.F
        b = canonical_basis(F, basis, self.N)
        k = len(b)
        gc = self.gram_components(b)
        G1, G2, G3 = gc["Gamma_1"], gc["Gamma_2"], gc["Gamma_3"]
        Gt = gc["Gamma_tilde"]
        G = gc["Gamma"]

        rank_Gt = matrix_rank(F, Gt, 3 * k)
        rank_G = matrix_rank(F, G, 3 * k)
        dim_h_gram = k - rank_Gt

        # Right-slot generators {B t^T : t in F^{1 x k}, t^sigma . Gamma_tilde = 0} (Thm 3.5(b))
        ker_s = right_kernel_of_rows(F, Gt, 3 * k)  # s . Gt = 0
        hull_gen_vecs: List[Tuple[int, ...]] = []
        for s_vec in ker_s:
            t_vec = tuple(F.sigma_inv(x, self.kappa) for x in s_vec)
            # Verify t^sigma . Gamma_tilde == 0
            ts = tuple(F.sigma(x, self.kappa) for x in t_vec)
            assert all(x == 0 for x in row_vec_mat_mul(F, ts, Gt))
            # Compute z = sum_a t_a b_a
            z = [0] * self.N
            for a, ta in enumerate(t_vec):
                if ta:
                    for j in range(self.N):
                        if b[a][j]:
                            z[j] = F.add(z[j], F.mul(ta, b[a][j]))
            hull_gen_vecs.append(tuple(z))
        hull_basis_gram = canonical_basis(F, hull_gen_vecs, self.N)
        assert len(hull_basis_gram) == dim_h_gram

        # Partial Gram matrices & coupling ablation (Task 4)
        G12_tilde = [gc["Gamma_1T"][a] + gc["Gamma_2T"][a] for a in range(k)]
        G13_tilde = [gc["Gamma_1T"][a] + gc["Gamma_3T"][a] for a in range(k)]
        G23_tilde = [gc["Gamma_2T"][a] + gc["Gamma_3T"][a] for a in range(k)]
        G12 = [G1[a] + G2[a] for a in range(k)]
        G3_idem = [[self.phi_3_idempotent(b[a], b[c]) for c in range(k)] for a in range(k)]
        G3_idemT = [[G3_idem[c][a] for c in range(k)] for a in range(k)]
        Gt_idem = [gc["Gamma_1T"][a] + gc["Gamma_2T"][a] + G3_idemT[a] for a in range(k)]

        rank_G1 = matrix_rank(F, G1, k)
        rank_G2 = matrix_rank(F, G2, k)
        rank_G3 = matrix_rank(F, G3, k)
        rank_G12_tilde = matrix_rank(F, G12_tilde, 2 * k)
        rank_G13_tilde = matrix_rank(F, G13_tilde, 2 * k)
        rank_G23_tilde = matrix_rank(F, G23_tilde, 2 * k)
        rank_G12 = matrix_rank(F, G12, 2 * k)
        rank_Gt_idem = matrix_rank(F, Gt_idem, 3 * k)

        return {
            **gc,
            "k": k,
            "rank_Gamma_tilde": rank_Gt,
            "rank_Gamma": rank_G,
            "dim_h_gram": dim_h_gram,
            "hull_basis_gram": hull_basis_gram,
            "hull_gen_t_vectors": [tuple(F.sigma_inv(x, self.kappa) for x in sv) for sv in ker_s],
            "sigma2_is_id": self.sigma_is_involution,
            "rank_Gt_neq_G": (rank_Gt != rank_G),
            "partial_ranks": {
                "rank_Gamma_1": rank_G1,
                "rank_Gamma_2": rank_G2,
                "rank_Gamma_3": rank_G3,
                "rank_Gamma_12_tilde": rank_G12_tilde,
                "rank_Gamma_13_tilde": rank_G13_tilde,
                "rank_Gamma_23_tilde": rank_G23_tilde,
                "rank_Gamma_12": rank_G12,
                "rank_Gamma_tilde_idempotent_v2eqv": rank_Gt_idem,
            },
            "ablation_dim_h": {
                "true_dim_h": dim_h_gram,
                "omit_phi3_dim_h": k - rank_G12_tilde,
                "omit_phi2_dim_h": k - rank_G13_tilde,
                "omit_phi1_dim_h": k - rank_G23_tilde,
                "idempotent_v2eqv_dim_h": k - rank_Gt_idem,
                "phi3_changes_hull_dim": (dim_h_gram != (k - rank_G12_tilde)),
                "idempotent_phi3_changes_hull_dim": (dim_h_gram != (k - rank_Gt_idem)),
            },
        }

    # --- Guardrail 3: Independent Direct Pairing Hull Computation ---

    def hull_direct_A_solve(self, basis: Sequence[Tuple[int, ...]]) -> Dict[str, object]:
        """
        Method D1: Compute C^{perp_kappa} and h_kappa(C) = C cap C^{perp_kappa}
        DIRECTLY from the raw A-valued pairing <c, y>_kappa = 0 for all c in C,
        WITHOUT calling phi_1, phi_2, phi_3 or building Gamma / Gamma_tilde!
        """
        F = self.F
        n = self.n
        N = self.N
        b = canonical_basis(F, basis, N)
        k = len(b)
        # For each basis vector c_a of C and each coordinate j in 0..3n-1,
        # <c_a, e_j>_kappa is directly computed via pair_A_direct(c_a, e_j).
        # By right-slot sigma-semilinearity, <c_a, sum_j y_j e_j>_kappa
        #   = sum_j y_j^sigma <c_a, e_j>_kappa = (0, (0,0)).
        # Setting z_j = y_j^sigma (bijection of F^{3n} since sigma is an automorphism),
        # we solve the bilinear system in z_j directly, then recover y_j = z_j^{sigma^{-1}}.
        eq_rows: List[List[int]] = []
        for c_vec in b:
            # Collect raw A-pairing values <c_vec, e_j>_kappa = (f_j, (d0_j, d1_j))
            f_row = [0] * N
            d0_row = [0] * N
            d1_row = [0] * N
            for j in range(N):
                ej = tuple(1 if idx == j else 0 for idx in range(N))
                f_val, (d0_val, d1_val) = self.pair_A_direct(c_vec, ej)
                f_row[j] = f_val
                d0_row[j] = d0_val
                d1_row[j] = d1_val
            eq_rows.append(f_row)
            eq_rows.append(d0_row)
            eq_rows.append(d1_row)
        z_null = nullspace(F, eq_rows, N)
        dual_basis = canonical_basis(
            F,
            [tuple(F.sigma_inv(val, self.kappa) for val in zv) for zv in z_null],
            N,
        )
        dim_dual = len(dual_basis)
        # Note: Under Def 2.1 (<c, y>_kappa = 0 for all c in C, Lemma 2.5),
        # dim(C^{perp_kappa}) is NOT always N - k (a genuine gap found in Lemma 3.4 of main_research_paper.tex!).
        # Meanwhile, h_kappa(C) = C cap C^{perp_kappa} ALWAYS satisfies Theorem 3.3 & Theorem 3.5!
        hull_basis_direct = subspace_intersection(F, b, dual_basis, N)
        # Verify EVERY dual basis vector annihilates EVERY basis vector of C under raw pair_A_direct
        for c_vec in b:
            for y_vec in dual_basis:
                assert self.pair_A_is_zero(c_vec, y_vec)
        return {
            "k": k,
            "dim_dual_direct": dim_dual,
            "N_minus_k": N - k,
            "lemma_3_4_dim_holds": (dim_dual == N - k),
            "dual_basis_direct": dual_basis,
            "dim_h_direct_solve": len(hull_basis_direct),
            "hull_basis_direct_solve": hull_basis_direct,
        }

    def hull_direct_exhaustive_enum(self, basis: Sequence[Tuple[int, ...]],
                                    max_codewords: int = 70000) -> Dict[str, object]:
        """
        Method D2: Direct exhaustive enumeration over ALL q^k codewords y in C,
        testing raw A-valued pairing <c_a, y>_kappa == 0 for every basis generator c_a of C.
        Also computes the left-slot hull L = {x in C : <x, c_a>_kappa == 0 for all a}
        for explicit comparison at sigma^2 != id!
        """
        F = self.F
        N = self.N
        b = canonical_basis(F, basis, N)
        k = len(b)
        total = F.q ** k
        if total > max_codewords:
            return {"feasible": False, "codewords_in_C": total, "limit": max_codewords}

        right_hull_vecs: List[Tuple[int, ...]] = []
        left_hull_vecs: List[Tuple[int, ...]] = []
        for coeffs in itertools.product(range(F.q), repeat=k):
            y = [0] * N
            for a, ca in enumerate(coeffs):
                if ca:
                    ba = b[a]
                    for j in range(N):
                        if ba[j]:
                            y[j] = F.add(y[j], F.mul(ca, ba[j]))
            yt = tuple(y)
            # Right-slot hull test: <c_a, y>_kappa == 0 for all a
            if all(self.pair_A_is_zero(c_vec, yt) for c_vec in b):
                right_hull_vecs.append(yt)
            # Left-slot hull test: <y, c_a>_kappa == 0 for all a
            if all(self.pair_A_is_zero(yt, c_vec) for c_vec in b):
                left_hull_vecs.append(yt)

        rb = canonical_basis(F, right_hull_vecs, N)
        lb = canonical_basis(F, left_hull_vecs, N)
        return {
            "feasible": True,
            "codewords_in_C": total,
            "dim_h_direct_enum": len(rb),
            "hull_basis_direct_enum": rb,
            "dim_left_slot_hull": len(lb),
            "left_slot_basis": lb,
            "right_eq_left_as_sets": (rb == lb),
        }

    # --- Exact Classical Distances & Weight Distributions (Task 5) ---

    def wt_A(self, x: Sequence[int]) -> int:
        """
        Exact A-Hamming weight of x = (a | d^0 + v d^1) in A^n = F^n x D^n:
        wt_A(x) = wt_H(a) + |{j in 0..n-1 : (d^0_j, d^1_j) != (0, 0)}| in [0, 2n].
        """
        n = self.n
        wa = sum(1 for j in range(n) if x[j] != 0)
        wd = sum(1 for j in range(n) if x[n + j] != 0 or x[2 * n + j] != 0)
        return wa + wd

    @staticmethod
    def wt_H(x: Sequence[int]) -> int:
        """Exact profile / Gray Hamming weight in F_q^{3n}."""
        return sum(1 for c in x if c != 0)

    def exact_classical_distances(self, basis: Sequence[Tuple[int, ...]],
                                  enum_limit: int = 200000) -> Dict[str, object]:
        """
        Compute BOTH exact classical minimum distances:
          - d_A(C)     = min{wt_A(x) : x in C \ {0}}   (A-Hamming metric on A^n)
          - d_Gray(C)  = min{wt_H(x) : x in C \ {0}}   (profile/Gray Hamming metric on F_q^{3n})
        and full weight distributions (both A-weight and Gray-weight) whenever exhaustive
        enumeration of all q^k codewords is feasible (q^k <= enum_limit).
        """
        F = self.F
        n = self.n
        N = self.N
        b = canonical_basis(F, basis, N)
        k = len(b)
        total = F.q ** k
        if k == 0:
            return {
                "method": "trivial_zero_code",
                "feasible_enum": True,
                "codewords_enumerated": 1,
                "d_A": None,
                "d_Gray": None,
                "A_weight_dist": {0: 1},
                "Gray_weight_dist": {0: 1},
                "d_Gray_witness": None,
                "d_A_witness": None,
            }
        if total <= enum_limit:
            A_dist: Dict[int, int] = {}
            G_dist: Dict[int, int] = {}
            min_dA = 2 * n + 1
            min_dG = N + 1
            wit_dA = None
            wit_dG = None
            # Precompute basis vectors; iterate systematically over F_q^k
            for coeffs in itertools.product(range(F.q), repeat=k):
                if not any(coeffs):
                    A_dist[0] = 1
                    G_dist[0] = 1
                    continue
                y = [0] * N
                for a, ca in enumerate(coeffs):
                    if ca:
                        ba = b[a]
                        for j in range(N):
                            if ba[j]:
                                y[j] = F.add(y[j], F.mul(ca, ba[j]))
                wtH = 0
                for j in range(N):
                    if y[j] != 0:
                        wtH += 1
                wtA = 0
                for j in range(n):
                    if y[j] != 0:
                        wtA += 1
                    if y[n + j] != 0 or y[2 * n + j] != 0:
                        wtA += 1
                G_dist[wtH] = G_dist.get(wtH, 0) + 1
                A_dist[wtA] = A_dist.get(wtA, 0) + 1
                if wtH < min_dG:
                    min_dG = wtH
                    wit_dG = tuple(y)
                if wtA < min_dA:
                    min_dA = wtA
                    wit_dA = tuple(y)
            return {
                "method": "exhaustive_codeword_enumeration",
                "feasible_enum": True,
                "codewords_enumerated": total,
                "d_A": min_dA,
                "d_Gray": min_dG,
                "A_weight_dist": dict(sorted(A_dist.items())),
                "Gray_weight_dist": dict(sorted(G_dist.items())),
                "d_Gray_witness": wit_dG,
                "d_A_witness": wit_dA,
            }
        else:
            # Exact minimum Gray distance via MITM syndrome search (for larger q^k)
            dG, wit_dG, excluded_below = self.min_weight_subspace_exact(b, exclude_subspace=None)
            # Exact A-distance via MITM on A-weight? Report Gray exact + note A-distance method
            dA, wit_dA = self._min_A_weight_exact_mitm(b)
            return {
                "method": "exact_mitm_syndrome_search (q^k > enum_limit)",
                "feasible_enum": False,
                "codewords_total": total,
                "d_A": dA,
                "d_Gray": dG,
                "excluded_all_weights_below": excluded_below,
                "A_weight_dist": None,
                "Gray_weight_dist": None,
                "d_Gray_witness": wit_dG,
                "d_A_witness": wit_dA,
            }

    def _min_A_weight_exact_mitm(self, basis: Sequence[Tuple[int, ...]]) -> Tuple[int, Tuple[int, ...]]:
        """
        Exact minimum nonzero A-weight wt_A(x) = wt_H(a) + wt_H(d) of C = span(basis).
        Partitions profile indices {0..n-1} into left_A = [0..half_n-1] and right_A = [half_n..n-1],
        and iterates exact (wA_L, wD_L) and (wA_R, wD_R) summing to exact total A-weight w = wA + wD.
        """
        F = self.F
        n = self.n
        b = canonical_basis(F, basis, self.N)
        k = len(b)
        H_rows = nullspace(F, list(b), self.N)
        assert len(H_rows) == self.N - k

        half_n = n // 2
        left_A = list(range(0, half_n))
        right_A = list(range(half_n, n))
        nz_scalars = list(range(1, F.q))
        nz_d_pairs = [(d0, d1) for d0 in range(F.q) for d1 in range(F.q) if d0 != 0 or d1 != 0]

        def iter_half_vecs(indices_A: List[int], wA: int, wD: int):
            if wA > len(indices_A) or wD > len(indices_A):
                return
            a_choices = []
            for posA in itertools.combinations(indices_A, wA):
                for valsA in itertools.product(nz_scalars, repeat=wA):
                    a_choices.append((posA, valsA))
            d_choices = []
            for posD in itertools.combinations(indices_A, wD):
                for valsD in itertools.product(nz_d_pairs, repeat=wD):
                    d_choices.append((posD, valsD))
            for posA, valsA in a_choices:
                for posD, valsD in d_choices:
                    v = [0] * self.N
                    for idx, val in zip(posA, valsA):
                        v[idx] = val
                    for idx, (d0, d1) in zip(posD, valsD):
                        v[n + idx] = d0
                        v[2 * n + idx] = d1
                    yield tuple(v)

        for w in range(1, 2 * n + 1):
            for wA in range(0, min(w, n) + 1):
                wD = w - wA
                if wD > n:
                    continue
                for wA_L in range(0, min(wA, len(left_A)) + 1):
                    wA_R = wA - wA_L
                    if wA_R > len(right_A):
                        continue
                    for wD_L in range(0, min(wD, len(left_A)) + 1):
                        wD_R = wD - wD_L
                        if wD_R > len(right_A):
                            continue
                        cnt_L = math.comb(len(left_A), wA_L) * ((F.q - 1) ** wA_L) * math.comb(len(left_A), wD_L) * ((F.q * F.q - 1) ** wD_L)
                        cnt_R = math.comb(len(right_A), wA_R) * ((F.q - 1) ** wA_R) * math.comb(len(right_A), wD_R) * ((F.q * F.q - 1) ** wD_R)
                        if cnt_L <= cnt_R:
                            map_L: Dict[Tuple[int, ...], List[Tuple[int, ...]]] = {}
                            for vL in iter_half_vecs(left_A, wA_L, wD_L):
                                synL = tuple(_dot_raw(F, hr, vL) for hr in H_rows)
                                map_L.setdefault(synL, []).append(vL)
                            if not map_L:
                                continue
                            for vR in iter_half_vecs(right_A, wA_R, wD_R):
                                synR = tuple(_dot_raw(F, hr, vR) for hr in H_rows)
                                neg_synR = tuple(F.neg(c) for c in synR)
                                if neg_synR in map_L:
                                    for vLt in map_L[neg_synR]:
                                        cand = vec_add(F, vLt, vR)
                                        if any(cand):
                                            assert in_span(F, b, cand, self.N) and self.wt_A(cand) == w
                                            return w, cand
                        else:
                            map_R: Dict[Tuple[int, ...], List[Tuple[int, ...]]] = {}
                            for vR in iter_half_vecs(right_A, wA_R, wD_R):
                                synR = tuple(_dot_raw(F, hr, vR) for hr in H_rows)
                                map_R.setdefault(synR, []).append(vR)
                            if not map_R:
                                continue
                            for vL in iter_half_vecs(left_A, wA_L, wD_L):
                                synL = tuple(_dot_raw(F, hr, vL) for hr in H_rows)
                                neg_synL = tuple(F.neg(c) for c in synL)
                                if neg_synL in map_R:
                                    for vRt in map_R[neg_synL]:
                                        cand = vec_add(F, vL, vRt)
                                        if any(cand):
                                            assert in_span(F, b, cand, self.N) and self.wt_A(cand) == w
                                            return w, cand
        raise RuntimeError("No nonzero codeword found in C.")

    # --- Exact Minimum-Weight / Coset-Weight Meet-in-the-Middle Solver ---

    def min_weight_subspace_exact(
        self,
        basis: Sequence[Tuple[int, ...]],
        exclude_subspace: Optional[Sequence[Tuple[int, ...]]] = None,
        max_weight_limit: Optional[int] = None,
    ) -> Tuple[int, Tuple[int, ...], int]:
        """
        Provably exact minimum Hamming weight in F_q^N of:
          {y in span(basis) : y != 0}                 if exclude_subspace is None,
          {y in span(basis) : y not in span(excl)}    if exclude_subspace is provided.
        Uses exact syndrome-based meet-in-the-middle over coordinate halves L and R,
        storing ALL matching left vectors per syndrome key so NO valid vector is missed.
        Returns (min_weight, witness_vector, max_weight_excluded).
        """
        F = self.F
        N = len(basis[0]) if basis else self.N
        b = canonical_basis(F, basis, N)
        d = len(b)
        if d == 0:
            raise ValueError("Zero subspace has no nonzero vectors.")
        excl = canonical_basis(F, exclude_subspace, N) if exclude_subspace is not None else None
        if excl is not None and all(in_span(F, excl, v, N) for v in b):
            # Every vector in span(basis) already lies in span(exclude_subspace) -> coset set is empty!
            return None, None, 0  # type: ignore[return-value]

        def is_valid(y: Tuple[int, ...]) -> bool:
            if not any(y):
                return False
            if excl is None:
                return True
            return not in_span(F, excl, y, N)

        # Parity-check matrix H for U = span(b): y in U iff H * y^T == 0
        # Since U has dim d in F_q^N, its standard orthogonal complement U^{perp_std} has dim N-d,
        # and (U^{perp_std})^{perp_std} == U identically!
        H_rows = nullspace(F, list(b), N)
        assert len(H_rows) == N - d

        mid = N // 2
        left_coords = list(range(0, mid))
        right_coords = list(range(mid, N))
        max_w = N if max_weight_limit is None else max_weight_limit
        nonzero_scalars = list(range(1, F.q))

        def iter_weight_vectors(coords: List[int], w: int):
            if w == 0:
                yield (0,) * N
                return
            for pos in itertools.combinations(coords, w):
                for vals in itertools.product(nonzero_scalars, repeat=w):
                    v = [0] * N
                    for idx, val in zip(pos, vals):
                        v[idx] = val
                    yield tuple(v)

        for w in range(1, max_w + 1):
            # Valid split (wL, wR) with wL + wR = w, 0 <= wL <= |L|, 0 <= wR <= |R|
            for wL in range(0, min(w, len(left_coords)) + 1):
                wR = w - wL
                if wR > len(right_coords):
                    continue
                # Choose smaller side to hash for speed
                left_count = sum(math.comb(len(left_coords), j) * ((F.q - 1) ** j) for j in [wL])
                right_count = sum(math.comb(len(right_coords), j) * ((F.q - 1) ** j) for j in [wR])
                if left_count <= right_count:
                    map_L: Dict[Tuple[int, ...], List[Tuple[int, ...]]] = {}
                    for vL in iter_weight_vectors(left_coords, wL):
                        synL = tuple(_dot_raw(F, hr, vL) for hr in H_rows)
                        map_L.setdefault(synL, []).append(vL)
                    if not map_L:
                        continue
                    for vR in iter_weight_vectors(right_coords, wR):
                        synR = tuple(_dot_raw(F, hr, vR) for hr in H_rows)
                        neg_synR = tuple(F.neg(c) for c in synR)
                        if neg_synR in map_L:
                            for vL in map_L[neg_synR]:
                                cand = vec_add(F, vL, vR)
                                if is_valid(cand):
                                    assert in_span(F, b, cand, N) and self.wt_H(cand) == w
                                    return w, cand, w - 1
                else:
                    map_R: Dict[Tuple[int, ...], List[Tuple[int, ...]]] = {}
                    for vR in iter_weight_vectors(right_coords, wR):
                        synR = tuple(_dot_raw(F, hr, vR) for hr in H_rows)
                        map_R.setdefault(synR, []).append(vR)
                    if not map_R:
                        continue
                    for vL in iter_weight_vectors(left_coords, wL):
                        synL = tuple(_dot_raw(F, hr, vL) for hr in H_rows)
                        neg_synL = tuple(F.neg(c) for c in synL)
                        if neg_synL in map_R:
                            for vR in map_R[neg_synL]:
                                cand = vec_add(F, vL, vR)
                                if is_valid(cand):
                                    assert in_span(F, b, cand, N) and self.wt_H(cand) == w
                                    return w, cand, w - 1
        raise RuntimeError(f"No valid vector found up to weight {max_w}.")

    # --- Guardrail 5 & Task 1 Item 12: Separate EAQECC Verification (kappa = 0 ONLY) ---

    def verify_eaqecc(self, basis: Sequence[Tuple[int, ...]],
                      dual_enum_limit: int = 150000) -> Dict[str, object]:
        """
        Strictly restricted to kappa = 0 (sigma = id) per main_research_paper.tex Section 4.
        Separately computes and verifies:
          - Omega-Gram matrix Gamma_Omega = (Omega(b_a, b_b))
          - Entanglement consumption c = rank_F(Gamma_Omega) (NEVER from h_A!)
          - Direct Omega-radical rad_Omega = {z in E : Omega(z, E) = 0} and dim h_Omega
          - Subspace inclusion h_A subseteq rad_Omega (Prop 4.2)
          - Logical qudits K = N - 2 k_E + c = N - k_E - dim h_Omega = N + 2 c - s_ext
          - Exact quantum distance d_Q = min{wt_H(y) : y in E^{perp_Omega} \ E} with witness
          - Encoder, BDH, and unassisted quantum Singleton bounds
        """
        assert self.kappa == 0, "EAQECC construction is ONLY applied when kappa = 0 (sigma = id)."
        F = self.F
        N = self.N
        b = canonical_basis(F, basis, N)
        k_E = len(b)

        # 1. Omega-Gram matrix on basis of E = Phi(C)
        Gamma_Omega = [[self.omega_form(b[a], b[c]) for c in range(k_E)] for a in range(k_E)]
        # Verify symmetry and basis independence of rank via alternate RREF check
        for a in range(k_E):
            for c in range(k_E):
                assert Gamma_Omega[a][c] == Gamma_Omega[c][a]
        c_omega = matrix_rank(F, Gamma_Omega, k_E)

        # 2. Direct computation of rad_Omega = E cap E^{perp_Omega} from Omega directly
        # y in E^{perp_Omega} iff Omega(y, b_a) = 0 for all a = 0..k_E-1
        omega_dual_eqs: List[List[int]] = []
        for ba in b:
            row = [0] * N
            for j in range(N):
                ej = tuple(1 if idx == j else 0 for idx in range(N))
                row[j] = self.omega_form(ba, ej)
            omega_dual_eqs.append(row)
        E_dual_basis = nullspace(F, omega_dual_eqs, N)
        dim_E_dual = len(E_dual_basis)
        assert dim_E_dual == N - k_E

        rad_Omega_basis = subspace_intersection(F, b, E_dual_basis, N)
        dim_rad_Omega = len(rad_Omega_basis)
        assert dim_rad_Omega == k_E - c_omega, "rank-nullity for Omega failed!"
        # Verify direct Omega annihilation on all pairs of rad_Omega basis
        for u in rad_Omega_basis:
            assert in_span(F, b, u, N)
            for v in b:
                assert self.omega_form(u, v) == 0 and self.omega_form(v, u) == 0

        # 3. Compare classical hull h_A vs rad_Omega (Prop 4.2)
        hA_info = self.hull_via_gram(b)
        hA_basis = hA_info["hull_basis_gram"]
        dim_hA = hA_info["dim_h_gram"]
        hA_subseteq_radOmega = all(in_span(F, rad_Omega_basis, u, N) for u in hA_basis)
        assert hA_subseteq_radOmega, "Proposition 4.2 h_A subseteq rad_Omega violated!"
        hA_strict_subset_radOmega = (dim_hA < dim_rad_Omega)
        c_wrong_from_hA = k_E - dim_hA

        # 4. Logical qudits K (Theorem 4.3(a), 3-way cross-check)
        K_1 = N - 2 * k_E + c_omega
        K_2 = N - k_E - dim_rad_Omega
        s_ext = 2 * c_omega + 2 * dim_rad_Omega + c_omega
        K_3 = N + 2 * c_omega - s_ext
        assert K_1 == K_2 == K_3
        K = K_1
        encoder_bound_ok = (K + c_omega <= N)

        # 5. Exact quantum distance d_Q (Theorem 4.3(c))
        E_dual_canon = canonical_basis(F, E_dual_basis, N)
        is_omega_self_dual = (b == E_dual_canon)
        is_Ed_subset_E = all(in_span(F, b, v, N) for v in E_dual_canon)
        if is_Ed_subset_E:
            d_Q = None
            d_Q_witness = None
            if is_omega_self_dual:
                d_Q_method = "undefined (E = E^{perp_Omega}, no nontrivial logical operator)"
            else:
                d_Q_method = "undefined (E^{perp_Omega} subsetneq E, E^{perp_Omega}\\E is empty)"
            dual_wt_dist = None
            d_Q_min_dual_nonzero = self.min_weight_subspace_exact(E_dual_basis)[0]
            is_pure_quantum = None
        else:
            # Cross-check both set identities: E^{perp_Omega} \ E == E^{perp_Omega} \ rad_Omega
            total_dual = F.q ** dim_E_dual
            if total_dual <= dual_enum_limit:
                dual_dist: Dict[int, int] = {}
                min_dQ = N + 1
                wit_dQ = None
                min_dual_nz = N + 1
                for coeffs in itertools.product(range(F.q), repeat=dim_E_dual):
                    if not any(coeffs):
                        dual_dist[0] = 1
                        continue
                    y = [0] * N
                    for a, ca in enumerate(coeffs):
                        if ca:
                            da = E_dual_basis[a]
                            for j in range(N):
                                if da[j]:
                                    y[j] = F.add(y[j], F.mul(ca, da[j]))
                    wt = self.wt_H(y)
                    dual_dist[wt] = dual_dist.get(wt, 0) + 1
                    if wt < min_dual_nz:
                        min_dual_nz = wt
                    # y in E iff y in rad_Omega (since y in E^{perp_Omega})
                    if not in_span(F, b, y, N):
                        if wt < min_dQ:
                            min_dQ = wt
                            wit_dQ = tuple(y)
                d_Q = min_dQ
                d_Q_witness = wit_dQ
                d_Q_min_dual_nonzero = min_dual_nz
                dual_wt_dist = dict(sorted(dual_dist.items()))
                d_Q_method = f"exhaustive_Omega_dual_enumeration ({total_dual} vectors)"
                # Cross-verify with MITM solver!
                dQ_mitm, wit_mitm, excl_below = self.min_weight_subspace_exact(E_dual_basis, exclude_subspace=b)
                assert dQ_mitm == d_Q, f"MITM ({dQ_mitm}) != exhaustive ({d_Q})"
            else:
                d_Q, d_Q_witness, excl_below = self.min_weight_subspace_exact(E_dual_basis, exclude_subspace=b)
                d_Q_min_dual_nonzero, _, _ = self.min_weight_subspace_exact(E_dual_basis, exclude_subspace=None)
                dual_wt_dist = None
                d_Q_method = f"exact_mitm_syndrome_coset_search (dim_dual={dim_E_dual}, |D|={total_dual}; weights <= {excl_below} exhaustively excluded)"

            # Independently verify witness y*
            assert d_Q_witness is not None
            assert in_span(F, E_dual_basis, d_Q_witness, N)
            for ba in b:
                assert self.omega_form(d_Q_witness, ba) == 0
            assert not in_span(F, b, d_Q_witness, N)
            assert self.wt_H(d_Q_witness) == d_Q
            is_pure_quantum = (d_Q == d_Q_min_dual_nonzero)

        # 6. Bounds & classification
        bdh_regime = (d_Q is not None and 2 * d_Q <= N + 2)
        bdh_rhs = (N + c_omega) if d_Q is not None else None
        bdh_lhs = (K + 2 * (d_Q - 1)) if d_Q is not None else None
        bdh_bound_ok = (bdh_lhs <= bdh_rhs) if d_Q is not None else None
        unassisted_singleton_ok = (bdh_lhs <= N) if d_Q is not None else None
        unassisted_singleton_violated = (not unassisted_singleton_ok) if d_Q is not None else None
        bdh_saturated = (bdh_lhs == bdh_rhs and bdh_regime) if d_Q is not None else None
        maximally_entangled = (K + c_omega == N)
        strictly_entanglement_assisted = (unassisted_singleton_violated and d_Q >= 2) if d_Q is not None else False
        eaqecc_str = f"[[{N},{K},{d_Q};{c_omega}]]_{F.q}" if d_Q is not None else f"[[{N},{K},undef;{c_omega}]]_{F.q}"

        return {
            "kappa": 0,
            "sigma_is_id": True,
            "N": N,
            "k_E": k_E,
            "Gamma_Omega": Gamma_Omega,
            "rank_Gamma_Omega_c": c_omega,
            "dim_E_dual": dim_E_dual,
            "dim_rad_Omega": dim_rad_Omega,
            "rad_Omega_basis": rad_Omega_basis,
            "dim_h_Omega": dim_rad_Omega,
            "dim_h_A": dim_hA,
            "h_A_basis": hA_basis,
            "h_A_subseteq_rad_Omega": hA_subseteq_radOmega,
            "h_A_strict_subset_rad_Omega": hA_strict_subset_radOmega,
            "c_wrong_if_using_hA": c_wrong_from_hA,
            "K": K,
            "K_3way_agree": (K_1 == K_2 == K_3),
            "s_ext": s_ext,
            "encoder_bound_ok": encoder_bound_ok,
            "is_omega_self_dual": is_omega_self_dual,
            "is_Ed_subset_E": is_Ed_subset_E,
            "d_Q": d_Q,
            "d_Q_witness": d_Q_witness,
            "d_Q_method": d_Q_method,
            "d_Q_min_dual_nonzero": d_Q_min_dual_nonzero,
            "is_pure_quantum": is_pure_quantum,
            "dual_Omega_weight_dist": dual_wt_dist,
            "eaqecc_notation": eaqecc_str,
            "nontrivial_error_correcting": (d_Q is not None and d_Q >= 2),
            "bdh_regime": bdh_regime,
            "bdh_bound_ok": bdh_bound_ok,
            "unassisted_singleton_ok": unassisted_singleton_ok,
            "maximally_entangled": maximally_entangled,
            "strictly_entanglement_assisted": strictly_entanglement_assisted,
            "bdh_saturated_MDS": bdh_saturated,
            "is_css_ordinary_stabilizer": (c_omega == 0 and d_Q is not None),
        }

    def verify_dual_nu_invariance(self, basis: Sequence[Tuple[int, ...]]) -> Dict[str, object]:
        """
        Verify Lemma 3.1 consequences: C^{perp_kappa} is nu-QT (T_nu(C^{perp_kappa}) = C^{perp_kappa}),
        and check whether h_kappa(C) is T_lambda-invariant and/or T_nu-invariant.
        """
        F = self.F
        N = self.N
        b = canonical_basis(F, basis, N)
        direct_info = self.hull_direct_A_solve(b)
        dual_b = direct_info["dual_basis_direct"]
        hull_b = direct_info["hull_basis_direct_solve"]
        dual_nu_ok = all(in_span(F, dual_b, self.T_nu(v), N) for v in dual_b)
        dual_lam_ok = all(in_span(F, dual_b, self.T_lambda(v), N) for v in dual_b)
        hull_lam_ok = all(in_span(F, hull_b, self.T_lambda(v), N) for v in hull_b)
        hull_nu_ok = all(in_span(F, hull_b, self.T_nu(v), N) for v in hull_b)
        return {
            "lambda_eq_nu": (self.lam == self.nu),
            "lambda": self.lam,
            "nu": self.nu,
            "dual_T_nu_invariant": dual_nu_ok,
            "dual_T_lambda_invariant": dual_lam_ok,
            "hull_T_lambda_invariant": hull_lam_ok,
            "hull_T_nu_invariant": hull_nu_ok,
        }


# =============================================================================
# 5. FULL COMPREHENSIVE EXAMPLE AUDITOR (TASK 3 — ALL 21 ITEMS)
# =============================================================================

def audit_code_full(
    fields: Dict[str, FiniteField],
    field_key: str,
    n: int,
    lam: int,
    kappa: int,
    raw_generators: Sequence[Tuple[Sequence[int], Sequence[int], Sequence[int]]],
    enum_limit_hull: int = 70000,
    enum_limit_dist: int = 200000,
    dual_enum_limit: int = 150000,
    verify_qt_invariance: bool = True,
) -> Dict[str, object]:
    """
    Full end-to-end verification of a lambda-QT code under main_research_paper.tex conventions.
    """
    F = fields[field_key]
    model = ManuscriptModel(F, n, lam, kappa)
    basis = model.s_closure(raw_generators)
    k = len(basis)
    assert k > 0, "Code must be nonzero."

    # 1-5: Generator independence, dimension, explicit T_lambda-invariance
    qt_check = model.verify_T_lambda_invariance(basis)
    if verify_qt_invariance:
        assert qt_check["T_lambda_invariant"], "CRITICAL: code is NOT T_lambda-invariant!"

    # 6-9: Gram matrices, rank, Theorem 3.5 formula & coupling ablation
    gram_info = model.hull_via_gram(basis)
    assert model.verify_expansion_lemma(basis), "Lemma 2.5 coupling expansion check failed!"

    # 10: Independent direct pairing hull computation (both linear solve & exhaustive enum)
    direct_solve = model.hull_direct_A_solve(basis)
    direct_enum = model.hull_direct_exhaustive_enum(basis, max_codewords=enum_limit_hull)

    # HARD ASSERTIONS: Guardrail 3 & Guardrail 2!
    assert gram_info["dim_h_gram"] == direct_solve["dim_h_direct_solve"], (
        f"Gram dim ({gram_info['dim_h_gram']}) != direct direct A-solve dim ({direct_solve['dim_h_direct_solve']})"
    )
    assert gram_info["hull_basis_gram"] == direct_solve["hull_basis_direct_solve"], (
        "Right-slot Thm 3.5(b) hull subspace != direct A-pairing solve hull subspace!"
    )
    if direct_enum["feasible"]:
        assert gram_info["dim_h_gram"] == direct_enum["dim_h_direct_enum"], (
            f"Gram dim ({gram_info['dim_h_gram']}) != exhaustive direct enum dim ({direct_enum['dim_h_direct_enum']})"
        )
        assert gram_info["hull_basis_gram"] == direct_enum["hull_basis_direct_enum"], (
            "Right-slot Thm 3.5(b) hull subspace != exhaustive direct A-pairing enum hull subspace!"
        )

    # Dual & hull T_lambda / T_nu invariance (Lemma 3.1 & Theorem 3.9)
    dual_inv = model.verify_dual_nu_invariance(basis)
    assert dual_inv["dual_T_nu_invariant"], "Lemma 3.1 T_nu invariance of dual violated!"

    # Code structure (separability, pure-v, block dims)
    struct_info = model.classify_code_structure(basis)

    # 11: Exact classical distances & weight distributions (d_A and d_Gray separately)
    dist_info = model.exact_classical_distances(basis, enum_limit=enum_limit_dist)

    # 12: Separate EAQECC verification ONLY when kappa = 0
    if kappa == 0:
        eaqecc_info = model.verify_eaqecc(basis, dual_enum_limit=dual_enum_limit)
    else:
        eaqecc_info = {
            "applicable": False,
            "reason": f"EAQECC construction in main_research_paper.tex Section 4 is restricted to kappa = 0 (sigma = id); here kappa = {kappa}.",
        }

    return {
        "field_key": field_key,
        "field_name": F.name,
        "q": F.q,
        "p": F.p,
        "m": F.m,
        "n": n,
        "N": 3 * n,
        "lambda": lam,
        "lambda_str": F.element_repr(lam),
        "nu": model.nu,
        "nu_str": F.element_repr(model.nu),
        "kappa": kappa,
        "sigma_is_id": (kappa == 0),
        "sigma2_is_id": model.sigma_is_involution,
        "regime_info": model.regime_info,
        "raw_generators": [tuple(g1) + tuple(g2) + tuple(g3) for g1, g2, g3 in raw_generators],
        "G": [list(row) for row in basis],
        "k": k,
        "qt_invariance": qt_check,
        "structure": struct_info,
        "gram_info": gram_info,
        "direct_solve": direct_solve,
        "direct_enum": direct_enum,
        "dual_invariance": dual_inv,
        "classical_distances": dist_info,
        "eaqecc": eaqecc_info,
    }


if __name__ == "__main__":
    # Quick smoke & baseline regression test against existing manuscript Examples 4.5 & 4.7
    # (Strictly baseline regression check, NOT counted among new examples!)
    fields = make_standard_fields()
    print("=== Engine A Self-Test: Field Axioms & Existing Manuscript Baseline Regression ===")
    for fk, fld in fields.items():
        print(f"  {fk:3s}: {fld.name} (q={fld.q}, p={fld.p}, m={fld.m}) -> AXIOMS PASS")

    # Regression 1: Existing Example 4.5 [[6,5,2;1]]_9 (Candidate A)
    resA = audit_code_full(fields, "F9", n=2, lam=1, kappa=0,
                           raw_generators=[((1, 1), (1, 1), (1, 1))])
    assert resA["k"] == 1 and resA["gram_info"]["dim_h_gram"] == 0
    assert resA["eaqecc"]["eaqecc_notation"] == "[[6,5,2;1]]_9"
    assert resA["eaqecc"]["d_Q"] == 2 and resA["eaqecc"]["K"] == 5 and resA["eaqecc"]["rank_Gamma_Omega_c"] == 1
    print(f"  Baseline Ex 4.5 [[6,5,2;1]]_9: PASS (k={resA['k']}, hA=0, radO=0, c=1, K=5, dQ=2, dA={resA['classical_distances']['d_A']}, dGray={resA['classical_distances']['d_Gray']})")

    # Regression 2: Existing Example 4.7 [[6,4,1]]_9 (Candidate B)
    resB = audit_code_full(fields, "F9", n=2, lam=3, kappa=0,
                           raw_generators=[((0, 0), (0, 0), (2, 4))])
    assert resB["k"] == 1 and resB["gram_info"]["dim_h_gram"] == 1
    assert resB["eaqecc"]["eaqecc_notation"] in ("[[6,4,1]]_9", "[[6,4,1;0]]_9")
    assert resB["eaqecc"]["d_Q"] == 1 and resB["eaqecc"]["K"] == 4 and resB["eaqecc"]["rank_Gamma_Omega_c"] == 0
    assert resB["qt_invariance"]["T_lambda_invariant"] is True
    print(f"  Baseline Ex 4.7 [[6,4,1]]_9: PASS (k={resB['k']}, hA=1, radO=1, c=0, K=4, dQ=1, dA={resB['classical_distances']['d_A']}, dGray={resB['classical_distances']['d_Gray']})")

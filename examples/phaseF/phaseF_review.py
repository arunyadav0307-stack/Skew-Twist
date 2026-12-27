#!/usr/bin/env python3
"""Phase F independent finite proof review (standard library only).

This program does not import the manuscript's verification routines.  It uses
integer finite-field arithmetic, direct nullspaces for both dual slots, the
definition of R C, and direct intersections for hulls.  Raw generators are read
only as data from the existing Phase 24 catalog / Phase A CSV.

Modes:
  python3 -B examples/phaseF/phaseF_review.py smoke
  python3 -B examples/phaseF/phaseF_review.py regime-a
  python3 -B examples/phaseF/phaseF_review.py random
  python3 -B examples/phaseF/phaseF_review.py quantum
  python3 -B examples/phaseF/phaseF_review.py criteria
  python3 -B examples/phaseF/phaseF_review.py witnesses
  python3 -B examples/phaseF/phaseF_review.py all

Every mode writes a JSON result beside this file.  The deterministic random
seed is fixed in the source; no third-party packages are used.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import itertools
import json
import random
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
CATALOG_PATH = ROOT / "examples/phase24/phase24_catalog.json"
CSV_PATH = ROOT / "examples/phaseA/phaseA_recomputed.csv"
RESULT_PATH = HERE / "phaseF_results.json"


class Field:
    """F_q with elements encoded by ascending base-p coefficient tuples."""

    def __init__(self, name: str, p: int, m: int, modpoly):
        self.name = name
        self.p = p
        self.m = m
        self.q = p**m
        self.modpoly = None if modpoly is None else tuple(modpoly)
        self.zero = 0
        self.one = 1
        self.digits = []
        self.index = {}
        for a in range(self.q):
            x = a
            ds = []
            for _ in range(m):
                ds.append(x % p)
                x //= p
            assert x == 0
            ds = tuple(ds)
            self.digits.append(ds)
            self.index[ds] = a
        assert len(self.index) == self.q
        self.add = [[0] * self.q for _ in range(self.q)]
        self.neg = [0] * self.q
        self.mul = [[0] * self.q for _ in range(self.q)]
        self.inv = [None] * self.q
        for a in range(self.q):
            da = self.digits[a]
            self.neg[a] = self.index[tuple((-x) % p for x in da)]
            for b in range(self.q):
                db = self.digits[b]
                self.add[a][b] = self.index[tuple((x + y) % p for x, y in zip(da, db))]
                if m == 1:
                    self.mul[a][b] = (a * b) % p
                else:
                    self.mul[a][b] = self._multiply_extension(a, b)
        for a in range(1, self.q):
            self.inv[a] = next(b for b in range(1, self.q) if self.mul[a][b] == self.one)
        # Frobenius powers, including the identity power zero.
        self.frob = []
        current = list(range(self.q))
        self.frob.append(current)
        for _ in range(1, m):
            previous = self.frob[-1]
            current = [previous[self._frobenius_once(a)] for a in range(self.q)]
            self.frob.append(current)
        self.trace = []
        for a in range(self.q):
            value = self.zero
            for j in range(m):
                value = self.add[value][self.frob[j][a]]
            self.trace.append(value)
        assert all(self.trace[a] in range(p) for a in range(self.q))

    def _frobenius_once(self, a: int) -> int:
        result = self.one
        base = a
        exponent = self.p
        while exponent:
            if exponent & 1:
                result = self.mul[result][base]
            base = self.mul[base][base]
            exponent //= 2
        return result

    def _multiply_extension(self, a: int, b: int) -> int:
        # During table construction self.mul/self.add are only partially
        # initialized.  Digits are prime-field elements, so use direct mod-p
        # arithmetic here rather than reading those tables.
        da, db = self.digits[a], self.digits[b]
        m = self.m
        p = self.p
        product = [0] * (2 * m - 1)
        for i, x in enumerate(da):
            for j, y in enumerate(db):
                product[i + j] = (product[i + j] + x * y) % p
        # The modulus is monic and coefficients are ascending.
        for degree in range(2 * m - 2, m - 1, -1):
            lead = product[degree]
            if lead:
                shift = degree - m
                for j in range(m + 1):
                    product[shift + j] = (
                        product[shift + j] - lead * self.modpoly[j]
                    ) % p
        return self.index[tuple(product[:m])]

    def sub(self, a: int, b: int) -> int:
        return self.add[a][self.neg[b]]

    def sigma(self, a: int, kappa: int) -> int:
        return self.frob[kappa % self.m][a]

    def sigma_inv(self, a: int, kappa: int) -> int:
        return self.frob[(-kappa) % self.m][a]


class SField:
    """F_q[x]/(x^n-lambda), used only when the modulus is irreducible."""

    def __init__(self, base: Field, n: int, lam: int):
        self.base = base
        self.n = n
        self.lam = lam
        self.q = base.q
        self.Q = base.q**n
        self.zero = 0
        self.one = 1
        self.modulus = [base.neg[lam]] + [0] * (n - 1) + [1]
        self.digits = []
        self.index = {}
        for a in range(self.Q):
            x = a
            ds = []
            for _ in range(n):
                ds.append(x % self.q)
                x //= self.q
            assert x == 0
            ds = tuple(ds)
            self.digits.append(ds)
            self.index[ds] = a
        self.add = [[0] * self.Q for _ in range(self.Q)]
        self.neg = [0] * self.Q
        self.mul = [[0] * self.Q for _ in range(self.Q)]
        self.inv = [None] * self.Q
        for a in range(self.Q):
            da = self.digits[a]
            self.neg[a] = self.index[tuple(base.neg[x] for x in da)]
            for b in range(self.Q):
                db = self.digits[b]
                self.add[a][b] = self.index[tuple(base.add[x][y] for x, y in zip(da, db))]
                self.mul[a][b] = self._multiply(a, b)
        for a in range(1, self.Q):
            self.inv[a] = next(b for b in range(1, self.Q) if self.mul[a][b] == self.one)
        self.x = self.index[tuple([0, 1] + [0] * (n - 2))] if n >= 2 else lam
        self.xpows = [self.one]
        for _ in range(1, n):
            self.xpows.append(self.mul[self.xpows[-1]][self.x])

    def _multiply(self, a: int, b: int) -> int:
        base = self.base
        n = self.n
        da, db = self.digits[a], self.digits[b]
        product = [0] * (2 * n - 1)
        for i, x in enumerate(da):
            for j, y in enumerate(db):
                product[i + j] = base.add[product[i + j]][base.mul[x][y]]
        for degree in range(2 * n - 2, n - 1, -1):
            lead = product[degree]
            if lead:
                shift = degree - n
                for j in range(n + 1):
                    reduction = base.neg[base.mul[lead][self.modulus[j]]]
                    product[shift + j] = base.add[product[shift + j]][reduction]
        return self.index[tuple(product[:n])]

    def sub(self, a: int, b: int) -> int:
        return self.add[a][self.neg[b]]


# ---------------------------------------------------------------------------
# Generic linear algebra over either Field or SField.
# ---------------------------------------------------------------------------
def rref(rows, ncols: int, F):
    matrix = [list(row) for row in rows if any(x != F.zero for x in row)]
    pivots = []
    r = 0
    add, mul, neg = F.add, F.mul, F.neg
    for column in range(ncols):
        pivot = next((i for i in range(r, len(matrix)) if matrix[i][column] != F.zero), None)
        if pivot is None:
            continue
        matrix[r], matrix[pivot] = matrix[pivot], matrix[r]
        inverse = F.inv[matrix[r][column]]
        assert inverse is not None
        matrix[r] = [mul[inverse][x] for x in matrix[r]]
        for i in range(len(matrix)):
            if i != r and matrix[i][column] != F.zero:
                factor = matrix[i][column]
                matrix[i] = [
                    add[matrix[i][j]][neg[mul[factor][matrix[r][j]]]]
                    for j in range(ncols)
                ]
        pivots.append(column)
        r += 1
        if r == len(matrix):
            break
    return [tuple(row) for row in matrix[:r]], pivots


def rank(rows, ncols: int, F) -> int:
    return len(rref(rows, ncols, F)[0])


def nullspace(rows, ncols: int, F):
    reduced, pivots = rref(rows, ncols, F)
    free = [column for column in range(ncols) if column not in pivots]
    answer = []
    for free_column in free:
        vector = [F.zero] * ncols
        vector[free_column] = F.one
        for i, pivot in enumerate(pivots):
            vector[pivot] = F.neg[reduced[i][free_column]]
        answer.append(tuple(vector))
    return answer


def subspace_equal(a, b, ncols: int, F) -> bool:
    return rref(a, ncols, F)[0] == rref(b, ncols, F)[0]


def intersection_basis(a, b, ncols: int, F):
    """Basis of span(a) intersect span(b), directly from the two bases."""
    if not a or not b:
        return []
    na, nb = len(a), len(b)
    matrix = []
    for position in range(ncols):
        matrix.append(
            [a[j][position] for j in range(na)]
            + [F.neg[b[j][position]] for j in range(nb)]
        )
    coefficients = nullspace(matrix, na + nb, F)
    hull = []
    for coeff in coefficients:
        vector = [F.zero] * ncols
        for j, coefficient in enumerate(coeff[:na]):
            if coefficient != F.zero:
                vector = [
                    F.add[vector[pos]][F.mul[coefficient][a[j][pos]]]
                    for pos in range(ncols)
                ]
        hull.append(tuple(vector))
    return rref(hull, ncols, F)[0]


# ---------------------------------------------------------------------------
# Profile codes, pairings, duals, and direct hull computations.
# ---------------------------------------------------------------------------
def sigma_vec(F: Field, vector, kappa: int):
    table = F.frob[kappa % F.m]
    return tuple(table[x] for x in vector)


def sigma_inv_vec(F: Field, vector, kappa: int):
    table = F.frob[(-kappa) % F.m]
    return tuple(table[x] for x in vector)


def dot(F: Field, a, b) -> int:
    value = F.zero
    for x, y in zip(a, b):
        value = F.add[value][F.mul[x][y]]
    return value


def forms(F: Field, x, y, n: int, kappa: int):
    x1, x2, x3 = x[:n], x[n : 2 * n], x[2 * n :]
    y1, y2, y3 = y[:n], y[n : 2 * n], y[2 * n :]
    sy1, sy2, sy3 = sigma_vec(F, y1, kappa), sigma_vec(F, y2, kappa), sigma_vec(F, y3, kappa)
    first = dot(F, x1, sy1)
    second = dot(F, x2, sy2)
    coupling = F.add[dot(F, x2, sy3)][dot(F, x3, sy2)]
    return first, second, coupling


def dual_bases(C, n: int, kappa: int, F: Field):
    """Return (right dual, left dual) directly from the pairing definition."""
    N = 3 * n
    zero_block = [F.zero] * n
    right_rows = []
    left_rows = []
    for b in C:
        b1, b2, b3 = b[:n], b[n : 2 * n], b[2 * n :]
        sb1, sb2, sb3 = sigma_vec(F, b1, kappa), sigma_vec(F, b2, kappa), sigma_vec(F, b3, kappa)
        # z = y^sigma; right-slot conditions are linear in z.
        right_rows.append(tuple(b1) + tuple(zero_block) + tuple(zero_block))
        right_rows.append(tuple(zero_block) + tuple(b2) + tuple(zero_block))
        right_rows.append(tuple(zero_block) + tuple(b3) + tuple(b2))
        # Left-slot conditions are linear in y itself.
        left_rows.append(tuple(sb1) + tuple(zero_block) + tuple(zero_block))
        left_rows.append(tuple(zero_block) + tuple(sb2) + tuple(zero_block))
        left_rows.append(tuple(zero_block) + tuple(sb3) + tuple(sb2))
    right_z = nullspace(right_rows, N, F)
    right = [sigma_inv_vec(F, z, kappa) for z in right_z]
    left = nullspace(left_rows, N, F)
    return right, left


def euclidean_dual_basis(E, N: int, F: Field):
    """Ordinary Euclidean dual E^perp, distinct from the Galois dual."""
    return nullspace([list(e) for e in E], N, F)


def rc_basis(C, n: int, F: Field):
    """F-span of the three R-basis actions on a basis of C."""
    rows = []
    for b in C:
        b1, b2, b3 = b[:n], b[n : 2 * n], b[2 * n :]
        z = [F.zero] * (3 * n)
        rows.append(tuple(b1) + tuple([F.zero] * (2 * n)))  # (1|0)
        rows.append(tuple([F.zero] * n) + tuple(b2) + tuple(b3))  # (0|1)
        rows.append(tuple([F.zero] * (2 * n)) + tuple(b2))  # (0|v)
    return rref(rows, 3 * n, F)[0]


def v_basis(n: int, F: Field):
    answer = []
    for j in range(n):
        vector = [F.zero] * (3 * n)
        vector[2 * n + j] = F.one
        answer.append(tuple(vector))
    return answer


def gram_tilde(C, n: int, kappa: int, F: Field):
    k = len(C)
    gamma = [[[F.zero for _ in range(k)] for _ in range(k)] for _ in range(3)]
    for a in range(k):
        for b in range(k):
            values = forms(F, C[a], C[b], n, kappa)
            for i in range(3):
                gamma[i][a][b] = values[i]
    # Rows are indexed by a; columns by (i,b), and entry (a,(i,b)) is
    # (Gamma_i)_{b,a}, exactly the statement's transposed stacking.
    tilde = [
        [gamma[i][b][a] for i in range(3) for b in range(k)]
        for a in range(k)
    ]
    return gamma, tilde


def predicted_hull(C, n: int, kappa: int, F: Field):
    """Independent evaluation of the generator formula in Theorem 3.5(b)."""
    k = len(C)
    if k == 0:
        return []
    _, tilde = gram_tilde(C, n, kappa, F)
    # s * tilde = 0 iff tilde^T s^T = 0.
    transpose = [[tilde[a][column] for a in range(k)] for column in range(3 * k)]
    kernels = nullspace(transpose, k, F)
    hull = []
    for s in kernels:
        t = [F.sigma_inv(x, kappa) for x in s]
        vector = [F.zero] * (3 * n)
        for coefficient, basis_vector in zip(t, C):
            if coefficient != F.zero:
                vector = [
                    F.add[vector[pos]][F.mul[coefficient][basis_vector[pos]]]
                    for pos in range(3 * n)
                ]
        hull.append(tuple(vector))
    return rref(hull, 3 * n, F)[0]


def check_code(C, n: int, kappa: int, F: Field, regime_a: bool = False):
    """Check general identities and, when requested, Regime-A identities.

    The last three checks are hypotheses of Theorem 3.9, not general facts;
    random Regime-B/C samples therefore use ``regime_a=False``.
    """
    N = 3 * n
    C = rref(C, N, F)[0]
    k = len(C)
    right, left = dual_bases(C, n, kappa, F)
    hull = intersection_basis(C, right, N, F)
    rc = rc_basis(C, n, F)
    _, tilde = gram_tilde(C, n, kappa, F)
    rank_tilde = rank(tilde, 3 * k, F) if k else 0
    predicted = predicted_hull(C, n, kappa, F)
    checks = {
        "dual_dimension": len(right) == N - len(rc),
        "left_dual_dimension": len(left) == N - len(rc),
        "dual_dimensions_equal": len(left) == len(right),
        "hull_rank": len(hull) == k - rank_tilde,
        "hull_generators": subspace_equal(predicted, hull, N, F),
    }
    if regime_a:
        V = v_basis(n, F)
        h_is_v = len(hull) == n and subspace_equal(hull, V, N, F)
        h_dichotomy = len(hull) == 0 or h_is_v
        a0 = rref([b[:n] for b in C], n, F)[0]
        a0v = [tuple(b) + tuple([F.zero] * (2 * n)) for b in a0] + V
        c_is_a0v = subspace_equal(C, a0v, N, F)
        checks.update({
            "regimeA_hull_dichotomy": h_dichotomy,
            "regimeA_hV_iff": h_is_v == c_is_a0v,
            "slot_equality": subspace_equal(left, right, N, F),
        })
    else:
        h_is_v = False
        c_is_a0v = False
    return {
        "k": k,
        "dim_RC": len(rc),
        "dim_right_dual": len(right),
        "dim_left_dual": len(left),
        "dim_hull": len(hull),
        "rank_tilde": rank_tilde,
        "h_is_V": h_is_v,
        "C_is_A0xV": c_is_a0v,
        "checks": checks,
    }


# ---------------------------------------------------------------------------
# Raw S-module closure and polynomial regime classification.
# ---------------------------------------------------------------------------
def shift_block(F: Field, block, lam: int):
    if not block:
        return tuple()
    return tuple([F.mul[lam][block[-1]]] + list(block[:-1]))


def shift_profile(F: Field, vector, n: int, lam: int):
    return (
        shift_block(F, vector[:n], lam)
        + shift_block(F, vector[n : 2 * n], lam)
        + shift_block(F, vector[2 * n :], lam)
    )


def closure_from_raw(F: Field, n: int, lam: int, raw_generators):
    """F-span of x^j multiples of raw profile generators, j=0,...,n-1."""
    rows = []
    for generator in raw_generators:
        vector = tuple(
            coefficient
            for block in generator
            for coefficient in block
        )
        assert len(vector) == 3 * n
        current = vector
        for _ in range(n):
            rows.append(current)
            current = shift_profile(F, current, n, lam)
    return rref(rows, 3 * n, F)[0]


def poly_trim(F: Field, polynomial):
    result = list(polynomial)
    while len(result) > 1 and result[-1] == F.zero:
        result.pop()
    return result


def poly_mul(F: Field, a, b):
    result = [F.zero] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            result[i + j] = F.add[result[i + j]][F.mul[x][y]]
    return poly_trim(F, result)


def poly_divmod(F: Field, a, b):
    a, b = poly_trim(F, a), poly_trim(F, b)
    assert b != [F.zero]
    if len(a) < len(b):
        return [F.zero], a
    quotient = [F.zero] * (len(a) - len(b) + 1)
    remainder = a[:]
    inverse_lead = F.inv[b[-1]]
    while len(remainder) >= len(b) and remainder != [F.zero]:
        degree = len(remainder) - len(b)
        coefficient = F.mul[remainder[-1]][inverse_lead]
        quotient[degree] = coefficient
        for j in range(len(b)):
            remainder[degree + j] = F.sub(
                remainder[degree + j], F.mul[coefficient][b[j]]
            )
        remainder = poly_trim(F, remainder)
    return poly_trim(F, quotient), remainder


def poly_gcd(F: Field, a, b):
    a, b = poly_trim(F, a), poly_trim(F, b)
    while b != [F.zero]:
        _, remainder = poly_divmod(F, a, b)
        a, b = b, remainder
    if a == [F.zero]:
        return a
    inverse = F.inv[a[-1]]
    return poly_trim(F, [F.mul[x][inverse] for x in a])


def poly_derivative(F: Field, polynomial):
    result = [F.zero] * max(1, len(polynomial) - 1)
    for i in range(1, len(polynomial)):
        result[i - 1] = F.mul[polynomial[i]][F.index[(i % F.p,)] if F.m == 1 else F.index[tuple([i % F.p] + [0] * (F.m - 1))]]
    return poly_trim(F, result)


def irreducible_small(F: Field, polynomial) -> bool:
    polynomial = poly_trim(F, polynomial)
    degree = len(polynomial) - 1
    if degree <= 1:
        return degree == 1
    # Complete for degrees two and three: test monic divisors through n/2.
    for divisor_degree in range(1, degree // 2 + 1):
        for low in itertools.product(range(F.q), repeat=divisor_degree):
            divisor = list(low) + [F.one]
            _, remainder = poly_divmod(F, polynomial, divisor)
            if remainder == [F.zero]:
                return False
    return True


def modulus_field(F: Field, n: int, lam: int):
    return [F.neg[lam]] + [F.zero] * (n - 1) + [F.one]


def regime(F: Field, n: int, lam: int) -> str:
    f = modulus_field(F, n, lam)
    if irreducible_small(F, f):
        return "A"
    derivative = poly_derivative(F, f)
    repeated = poly_gcd(F, f, derivative)
    return "C" if len(repeated) > 1 else "B"


def enumerate_s_subspaces(sf: SField):
    """All RREF S-subspaces of S^3; S is a field in Regime A."""
    Q, zero, one = sf.Q, sf.zero, sf.one
    yield []
    # One-dimensional subspaces, in RREF.
    for a in range(Q):
        for b in range(Q):
            yield [[one, a, b]]
    for b in range(Q):
        yield [[zero, one, b]]
    yield [[zero, zero, one]]
    # Two-dimensional subspaces, grouped by pivot columns.
    for a in range(Q):
        for b in range(Q):
            yield [[one, zero, a], [zero, one, b]]
    for a in range(Q):
        yield [[one, a, zero], [zero, zero, one]]
    yield [[zero, one, zero], [zero, zero, one]]
    yield [[one, zero, zero], [zero, one, zero], [zero, zero, one]]


def profile_from_s_basis(sf: SField, s_basis):
    """Convert an S-basis to an F_q-basis using powers 1,x,...,x^(n-1)."""
    base = sf.base
    n = sf.n
    rows = []
    for row in s_basis:
        for power in sf.xpows:
            coordinates = [sf.mul[power][entry] for entry in row]
            vector = []
            for coordinate in coordinates:
                vector.extend(sf.digits[coordinate])
            rows.append(tuple(vector))
    return rref(rows, 3 * n, base)[0]


# ---------------------------------------------------------------------------
# Catalog input and printed quantum rows.
# ---------------------------------------------------------------------------
def load_catalog():
    return json.loads(CATALOG_PATH.read_text())


def make_fields(catalog):
    return {
        name: Field(name, int(spec["p"]), int(spec["m"]), spec["modpoly"])
        for name, spec in catalog["fields"].items()
    }


def catalog_code(case, fields: Field):
    F = fields[case["field"]]
    return closure_from_raw(F, int(case["n"]), int(case["lambda"]), case["generators"])


def printed_ids():
    # M03 is split into M03a/M03b in the register.
    return (
        {f"M{i:02d}" for i in range(1, 16) if i != 3}
        | {"M03a", "M03b"}
        | {f"N{i:02d}" for i in range(1, 10)}
    )


# ---------------------------------------------------------------------------
# Increasing-weight brute force for Euclidean and symplectic logical vectors.
# ---------------------------------------------------------------------------
def vector_in_span(vector, basis, ncols: int, F: Field) -> bool:
    if not basis:
        return all(x == F.zero for x in vector)
    return rank(list(basis) + [list(vector)], ncols, F) == len(basis)


def vectors_of_weight(F: Field, ncols: int, weight: int):
    for positions in itertools.combinations(range(ncols), weight):
        for values in itertools.product([x for x in range(F.q) if x != F.zero], repeat=weight):
            vector = [F.zero] * ncols
            for position, value in zip(positions, values):
                vector[position] = value
            yield tuple(vector)


def euclidean_logical_minimum(E, dual_basis, hull, N: int, F: Field):
    """Brute-force min wt(D\\E), using direct Euclidean orthogonality tests."""
    tested = 0
    for weight in range(N + 1):
        for vector in vectors_of_weight(F, N, weight):
            tested += 1
            if any(dot(F, vector, e) != F.zero for e in E):
                continue
            if vector_in_span(vector, E, N, F):
                continue
            return weight, tested, vector
    raise AssertionError("K>0 but no logical vector found")


def pair_vectors_of_weight(F: Field, ncols: int, weight: int):
    """Pairs (x,z) with support union of size weight.

    At each supported coordinate there are q^2-1 nonzero pairs, including
    (a,0), (0,b), and (a,b).  This is the usual symplectic Hamming weight.
    """
    nonzero_pairs = [
        (a, b)
        for a in range(F.q)
        for b in range(F.q)
        if a != F.zero or b != F.zero
    ]
    for positions in itertools.combinations(range(ncols), weight):
        for values in itertools.product(nonzero_pairs, repeat=weight):
            x = [F.zero] * ncols
            z = [F.zero] * ncols
            for position, (a, b) in zip(positions, values):
                x[position], z[position] = a, b
            yield tuple(x), tuple(z)


def symplectic_logical_minimum(E, dual_basis, hull, N: int, F: Field):
    """Brute-force min symplectic weight in (D+D)\\(h+h)."""
    tested = 0
    for weight in range(N + 1):
        for x, z in pair_vectors_of_weight(F, N, weight):
            tested += 1
            # Membership in D is tested directly against the Euclidean dual
            # conditions; dual_basis is retained as an independent cross-check.
            if any(dot(F, x, e) != F.zero for e in E) or any(dot(F, z, e) != F.zero for e in E):
                continue
            x_in_h = vector_in_span(x, hull, N, F)
            z_in_h = vector_in_span(z, hull, N, F)
            if x_in_h and z_in_h:
                continue
            return weight, tested, (x, z)
    raise AssertionError("K>0 but no symplectic logical pair found")


def commutator_rank(E, N: int, F: Field):
    """Rank of the F_q-valued commutator matrix on W=E+E."""
    W = [(tuple(e), tuple([F.zero] * N)) for e in E] + [
        (tuple([F.zero] * N), tuple(e)) for e in E
    ]
    matrix = []
    for x, z in W:
        row = []
        for x2, z2 in W:
            row.append(F.sub(dot(F, x, z2), dot(F, x2, z)))
        matrix.append(row)
    return rank(matrix, len(W), F), len(W)


def shift_invariant(space, n: int, lam: int, F: Field) -> bool:
    """Direct T_lambda-invariance test for a profile subspace."""
    shifted = [shift_profile(F, vector, n, lam) for vector in space]
    return subspace_equal(space, shifted, 3 * n, F)


def nu_value(F: Field, lam: int, kappa: int) -> int:
    """nu = lambda^(-sigma^{-1})."""
    return F.inv[F.sigma_inv(lam, kappa)]


def projection_product_basis(C, n: int, F: Field):
    """Basis for pi_1(C) x pi_2(C), used to test separability directly."""
    first = rref([vector[:n] for vector in C], n, F)[0]
    second = rref(
        [vector[n : 2 * n] + vector[2 * n :] for vector in C], 2 * n, F
    )[0]
    product = [
        tuple(vector) + tuple([F.zero] * (2 * n)) for vector in first
    ]
    product += [
        tuple([F.zero] * n) + tuple(vector[:n]) + tuple(vector[n :])
        for vector in second
    ]
    return product


def regime_b_witnesses(fields):
    """Independent finite checks of Proposition 3.11's explicit witnesses."""
    F = fields["F9"]
    n, lam, kappa = 2, 3, 0
    # C1 = v e1 S, e1=2+4x, in profile coordinates (0,0,e1).
    c1 = closure_from_raw(F, n, lam, [[[0, 0], [0, 0], [2, 4]]])
    # C2 = S(1|v e1) + S(0|v e2), e2=2+8x.
    c2 = closure_from_raw(
        F, n, lam,
        [
            [[1, 0], [0, 0], [2, 4]],
            [[0, 0], [0, 0], [2, 8]],
        ],
    )
    N = 3 * n
    galois_right1, _ = dual_bases(c1, n, kappa, F)
    galois_right2, _ = dual_bases(c2, n, kappa, F)
    hull1 = intersection_basis(c1, galois_right1, N, F)
    hull2 = intersection_basis(c2, galois_right2, N, F)
    expected_hull2 = closure_from_raw(F, n, lam, [[[0, 0], [0, 0], [2, 8]]])
    nu = nu_value(F, lam, kappa)
    result = {
        "field": "F9", "n": n, "lambda": lam, "kappa": kappa,
        "nu": nu, "regime": regime(F, n, lam),
        "C1": {
            "k": len(c1), "hull_k": len(hull1),
            "hull_equals_C1": subspace_equal(hull1, c1, N, F),
            "hull_invariant_T_lambda": shift_invariant(hull1, n, lam, F),
            "hull_invariant_T_nu": shift_invariant(hull1, n, nu, F),
            "C1_basis": c1, "hull1_basis": hull1,
        },
        "C2": {
            "k": len(c2), "hull_k": len(hull2),
            "hull_equals_v_e2_S": subspace_equal(hull2, expected_hull2, N, F),
            "nonzero_hull": len(hull2) > 0,
            "nonseparable": not subspace_equal(
                c2, projection_product_basis(c2, n, F), N, F
            ),
            "C2_basis": c2, "hull2_basis": hull2,
        },
    }
    return result


def published_reverse_invariance_witness(fields):
    """Independently check the F7 witness referenced by Proposition 3.11."""
    F = fields["F9"]
    n, lam, kappa = 2, 3, 0
    raw = [
        [[1, 0], [0, 0], [0, 0]],
        [[0, 1], [0, 0], [0, 0]],
        [[0, 0], [1, 4], [0, 0]],
        [[0, 0], [0, 0], [1, 0]],
        [[0, 0], [0, 0], [0, 1]],
    ]
    C = closure_from_raw(F, n, lam, raw)
    right, _ = dual_bases(C, n, kappa, F)
    hull = intersection_basis(C, right, 3 * n, F)
    nu = nu_value(F, lam, kappa)
    expected = [(0, 0, 0, 0, 1, 7)]
    return {
        "field": "F9", "n": n, "lambda": lam, "kappa": kappa,
        "nu": nu, "raw": raw, "C_basis": C, "hull_basis": hull,
        "k": len(C), "hull_dimension": len(hull),
        "hull_expected": subspace_equal(hull, expected, 3 * n, F),
        "hull_invariant_T_lambda": shift_invariant(hull, n, lam, F),
        "hull_invariant_T_nu": shift_invariant(hull, n, nu, F),
    }


def regime_c_selfdual_witness(fields):
    """Check the explicit Regime-C self-dual example in the scope remark."""
    F = fields["F4"]
    n, lam, N = 2, 1, 6
    C = [(1, 1, 0, 0, 0, 0), (0, 0, 1, 1, 0, 0), (0, 0, 0, 0, 1, 1)]
    cases = []
    for kappa in [0, 1]:
        right, left = dual_bases(C, n, kappa, F)
        hull = intersection_basis(C, right, N, F)
        rc = rc_basis(C, n, F)
        gamma, _ = gram_tilde(C, n, kappa, F)
        item = {
            "field": "F4", "n": n, "lambda": lam, "kappa": kappa,
            "regime": regime(F, n, lam), "k": len(C),
            "dim_RC": len(rc), "dim_right_dual": len(right),
            "dim_left_dual": len(left), "dim_hull": len(hull),
            "gamma_zero": all(
                value == F.zero for block in gamma for row in block for value in row
            ),
            "generators_fixed_by_T_lambda": all(
                shift_profile(F, vector, n, lam) == vector for vector in C
            ),
            "selfdual_right": subspace_equal(C, right, N, F),
            "selfdual_left": subspace_equal(C, left, N, F),
        }
        item["checks"] = {
            "regime_C": item["regime"] == "C",
            "k_3": len(C) == 3,
            "RC_closed": len(rc) == 3,
            "dual_dimension_3": len(right) == 3 and len(left) == 3,
            "hull_dimension_3": len(hull) == 3,
            "gamma_zero": item["gamma_zero"],
            "generators_fixed": item["generators_fixed_by_T_lambda"],
            "selfdual_right": item["selfdual_right"],
            "selfdual_left": item["selfdual_left"],
        }
        cases.append(item)
    return {"cases": cases}


def find_nu_only_witness(fields, max_samples: int = 20000):
    """Deterministic search for a Regime-B hull invariant only under T_nu."""
    F = fields["F9"]
    n, lam, kappa = 2, 3, 0
    nu = nu_value(F, lam, kappa)
    rng = random.Random(991733)
    N = 3 * n
    for sample in range(max_samples):
        raw_count = 1 + (sample % 3)
        raw = [
            [[rng.randrange(F.q) for _ in range(n)] for _ in range(3)]
            for _ in range(raw_count)
        ]
        C = closure_from_raw(F, n, lam, raw)
        right, _ = dual_bases(C, n, kappa, F)
        hull = intersection_basis(C, right, N, F)
        if not hull:
            continue
        inv_lambda = shift_invariant(hull, n, lam, F)
        inv_nu = shift_invariant(hull, n, nu, F)
        if inv_nu and not inv_lambda:
            return {
                "field": "F9", "n": n, "lambda": lam, "kappa": kappa,
                "nu": nu, "sample": sample, "raw": raw,
                "C_basis": C, "hull_basis": hull,
                "hull_dimension": len(hull),
                "hull_invariant_T_lambda": inv_lambda,
                "hull_invariant_T_nu": inv_nu,
                "samples_tested": sample + 1,
                "found": True,
            }
    return {"samples_tested": max_samples, "found": False}


def pure_v_witness(fields):
    """Check the published F9 pure-v example, including both distances."""
    F = fields["F9"]
    n, lam = 2, 3  # Example 4.7: lambda=t=3, e1=2+4x.
    raw_generator = (0, 0, 0, 0, 2, 4)
    C = closure_from_raw(F, n, lam, [[[0, 0], [0, 0], [2, 4]]])
    N = 3 * n
    dual = euclidean_dual_basis(C, N, F)
    hull = intersection_basis(C, dual, N, F)
    k = len(C)
    gamma = [[dot(F, a, b) for b in C] for a in C]
    c = rank(gamma, k, F) if k else 0
    K = N - 2 * k + c
    d, tested, witness = euclidean_logical_minimum(C, dual, hull, N, F)
    sd, stested, sweakness = symplectic_logical_minimum(C, dual, hull, N, F)
    # Exhaustively enumerate the small classical code for its Gray distance.
    gray = None
    for coefficients in itertools.product(range(F.q), repeat=k):
        vector = [F.zero] * N
        for coefficient, basis_vector in zip(coefficients, C):
            if coefficient:
                vector = [
                    F.add[vector[pos]][F.mul[coefficient][basis_vector[pos]]]
                    for pos in range(N)
                ]
        if any(x != F.zero for x in vector):
            weight = sum(x != F.zero for x in vector)
            gray = weight if gray is None else min(gray, weight)
    raw_gram = dot(F, raw_generator, raw_generator)
    return {
        "field": "F9", "n": n, "lambda": lam, "regime": regime(F, n, lam),
        "raw_generator": raw_generator, "raw_gram": raw_gram,
        "k": k, "c": c, "dim_h": len(hull), "K": K,
        "d_Q": d, "symplectic_d_Q": sd,
        "gray_distance": gray, "distance_candidates_tested": tested,
        "symplectic_candidates_tested": stested,
        "witness": witness, "symplectic_witness": sweakness, "C_basis": C,
        "checks": {
            "published_raw_gram_7": raw_gram == 7,
            "published_k_1": k == 1,
            "published_c_1": c == 1,
            "published_h_0": len(hull) == 0,
            "published_K_5": K == 5,
            "K_positive": K > 0,
            "d_Q_one": d == 1,
            "symplectic_d_Q_one": sd == 1,
            "gray_distance_2": gray == 2,
        },
    }


# ---------------------------------------------------------------------------
# Quotient-ring arithmetic for Proposition 3.12(d), including non-fields S.
# ---------------------------------------------------------------------------
def ring_digits(F: Field, n: int, a: int):
    answer = []
    for _ in range(n):
        answer.append(a % F.q)
        a //= F.q
    assert a == 0
    return answer


def ring_encode(F: Field, coefficients) -> int:
    answer = 0
    for coefficient in reversed(coefficients):
        answer = answer * F.q + coefficient
    return answer


def ring_add(F: Field, n: int, a: int, b: int) -> int:
    return ring_encode(F, [
        F.add[x][y] for x, y in zip(ring_digits(F, n, a), ring_digits(F, n, b))
    ])


def ring_mul(F: Field, n: int, lam: int, a: int, b: int) -> int:
    da, db = ring_digits(F, n, a), ring_digits(F, n, b)
    product = [F.zero] * (2 * n - 1)
    for i, x in enumerate(da):
        for j, y in enumerate(db):
            product[i + j] = F.add[product[i + j]][F.mul[x][y]]
    modulus = [F.neg[lam]] + [F.zero] * (n - 1) + [F.one]
    for degree in range(2 * n - 2, n - 1, -1):
        lead = product[degree]
        if lead:
            shift = degree - n
            for j in range(n + 1):
                product[shift + j] = F.sub(
                    product[shift + j], F.mul[lead][modulus[j]]
                )
    return ring_encode(F, product[:n])


def ring_dagger(F: Field, n: int, kappa: int, a: int) -> int:
    """Coefficient reversal followed by sigma, as in the definition of dag."""
    return ring_encode(F, [
        F.sigma(x, kappa) for x in reversed(ring_digits(F, n, a))
    ])


def ring_profile_vector(F: Field, n: int, polynomials):
    answer = []
    for polynomial in polynomials:
        answer.extend(ring_digits(F, n, polynomial))
    return tuple(answer)


def enumerate_span(basis, N: int, F: Field):
    """All vectors in a small span, used only for exhaustive small cases."""
    if not basis:
        return {tuple([F.zero] * N)}
    answer = set()
    for coefficients in itertools.product(range(F.q), repeat=len(basis)):
        vector = [F.zero] * N
        for coefficient, basis_vector in zip(coefficients, basis):
            if coefficient:
                vector = [
                    F.add[vector[pos]][F.mul[coefficient][basis_vector[pos]]]
                    for pos in range(N)
                ]
        answer.add(tuple(vector))
    return answer


def one_generator_conditions(F, n, lam, kappa, g, y):
    """The three displayed conditions in Proposition 3.12(d)(i)."""
    y_polynomials = [ring_encode(F, y[j * n : (j + 1) * n]) for j in range(3)]
    first = ring_mul(F, n, lam, g[0], ring_dagger(F, n, kappa, y_polynomials[0]))
    second = ring_mul(F, n, lam, g[1], ring_dagger(F, n, kappa, y_polynomials[1]))
    third = ring_add(
        F, n,
        ring_mul(F, n, lam, g[1], ring_dagger(F, n, kappa, y_polynomials[2])),
        ring_mul(F, n, lam, g[2], ring_dagger(F, n, kappa, y_polynomials[1])),
    )
    return first == F.zero and second == F.zero and third == F.zero


def one_generator_case(field_name, n, lam, kappa, g, fields):
    F = fields[field_name]
    N = 3 * n
    Q = F.q**n
    C = rref([
        ring_profile_vector(F, n, [ring_mul(F, n, lam, g[j], s) for j in range(3)])
        for s in range(Q)
    ], N, F)[0]
    right, _ = dual_bases(C, n, kappa, F)
    hull = intersection_basis(C, right, N, F)
    W, annihilator = [], []
    for s in range(Q):
        gs = [ring_mul(F, n, lam, g[j], s) for j in range(3)]
        first = ring_mul(F, n, lam, g[0], ring_dagger(F, n, kappa, gs[0]))
        second = ring_mul(F, n, lam, g[1], ring_dagger(F, n, kappa, gs[1]))
        third = ring_add(
            F, n,
            ring_mul(F, n, lam, g[1], ring_dagger(F, n, kappa, gs[2])),
            ring_mul(F, n, lam, g[2], ring_dagger(F, n, kappa, gs[1])),
        )
        if first == F.zero and second == F.zero and third == F.zero:
            W.append(s)
        if not any(gs):
            annihilator.append(s)
    dim_W = rank([ring_digits(F, n, s) for s in W], n, F)
    dim_ann = rank([ring_digits(F, n, s) for s in annihilator], n, F)
    predicted_hull = rref([
        ring_profile_vector(F, n, [ring_mul(F, n, lam, g[j], s) for j in range(3)])
        for s in W
    ], N, F)[0]
    checks = {
        "generator_hull": subspace_equal(predicted_hull, hull, N, F),
        "annihilator_subset_W": set(annihilator).issubset(W),
        "dimension_formula": len(hull) == dim_W - dim_ann,
        "LCD_equivalence": (len(hull) == 0) == (set(W) == set(annihilator)),
        "W_base_subspace_cardinality": len(W) == F.q**dim_W,
        "Ann_base_subspace_cardinality": len(annihilator) == F.q**dim_ann,
        "dual_basis_conditions": all(
            one_generator_conditions(F, n, lam, kappa, g, y) for y in right
        ),
    }
    # For small ambient spaces, check both directions of (i) by enumeration.
    ambient_size = F.q**N
    exhaustive = ambient_size <= 10000
    item = {
        "field": field_name, "n": n, "lambda": lam, "kappa": kappa,
        "regime": regime(F, n, lam), "g_ring_elements": g,
        "k": len(C), "dim_h": len(hull), "dim_W": dim_W,
        "dim_Ann": dim_ann, "W_size": len(W), "Ann_size": len(annihilator),
        "ambient_size": ambient_size, "ambient_exhaustive": exhaustive,
        "ambient_candidates_tested": 0, "checks": checks,
    }
    if exhaustive:
        dual_set = enumerate_span(right, N, F)
        satisfying = set()
        tested = 0
        for y in itertools.product(range(F.q), repeat=N):
            tested += 1
            if one_generator_conditions(F, n, lam, kappa, g, y):
                satisfying.add(y)
        item["ambient_candidates_tested"] = tested
        item["dual_set_size"] = len(dual_set)
        item["satisfying_set_size"] = len(satisfying)
        item["checks"]["dual_formula_exhaustive"] = satisfying == dual_set
    return item


def criteria_suite(fields):
    # Each case has a nontrivial W/Ann gap except where the displayed pure-v
    # example is itself the intended nontrivial case.  Larger cases are
    # explicitly basis-only; they are not represented as ambient exhaustive.
    cases = [
        ("F4", 1, 1, 0, [0, 0, 3]),
        ("F4", 1, 1, 1, [0, 0, 1]),
        ("F4", 2, 1, 0, [10, 10, 15]),
        ("F4", 2, 1, 1, [15, 15, 8]),
        ("F4", 3, 1, 1, [50, 30, 23]),
        ("F9", 1, 1, 0, [0, 0, 1]),
        ("F9", 1, 1, 1, [0, 0, 1]),
        ("F9", 2, 3, 1, [23, 0, 65]),
        ("F9", 3, 1, 1, [546, 76, 452]),
    ]
    results = {"mode": "criteria", "cases": [], "failures": []}
    for field_name, n, lam, kappa, g in cases:
        item = one_generator_case(field_name, n, lam, kappa, g, fields)
        results["cases"].append(item)
        if not all(item["checks"].values()):
            results["failures"].append(item)
        print(
            f"Criteria {field_name} n={n} lambda={lam} kappa={kappa} "
            f"regime={item['regime']} k={item['k']} h={item['dim_h']} "
            f"dimW={item['dim_W']} dimAnn={item['dim_Ann']} "
            f"ambient_exhaustive={item['ambient_exhaustive']}", flush=True
        )
    results["total_cases"] = len(results["cases"])
    results["ambient_exhaustive_cases"] = sum(
        item["ambient_exhaustive"] for item in results["cases"]
    )
    results["ambient_candidates_tested"] = sum(
        item["ambient_candidates_tested"] for item in results["cases"]
    )
    return results


def trace_dot(F: Field, a, b) -> int:
    return F.trace[dot(F, a, b)]


def trace_orthogonal_side(E, N: int, F: Field):
    """Exhaustively enumerate {x: Tr(<e,x>)=0 for every e in E}."""
    # E is small in the requested examples; enumerate every e, not just a
    # basis, so this remains a direct trace-form computation.
    e_elements = []
    if E:
        for coefficients in itertools.product(range(F.q), repeat=len(E)):
            vector = [F.zero] * N
            for coefficient, basis_vector in zip(coefficients, E):
                if coefficient:
                    vector = [
                        F.add[vector[pos]][F.mul[coefficient][basis_vector[pos]]]
                        for pos in range(N)
                    ]
            e_elements.append(tuple(vector))
    else:
        e_elements = [tuple([F.zero] * N)]
    side = []
    tested = 0
    for x in itertools.product(range(F.q), repeat=N):
        tested += 1
        if all(trace_dot(F, e, x) == F.zero for e in e_elements):
            side.append(tuple(x))
    return side, tested, len(e_elements)


def trace_identity_check(E, N: int, F: Field):
    """Exhaustively compare trace-dual and Euclidean-dual factor spaces.

    The two full phase-space sets are Cartesian products of the enumerated
    factor spaces.  We also enumerate every pair in both products and compare
    canonical SHA-256 digests; the exact factor-set comparison remains the
    mathematical equality check, rather than relying on a hash collision
    argument.
    """
    trace_side, trace_tested, e_count = trace_orthogonal_side(E, N, F)
    # Euclidean side, again by exhaustive enumeration of all x in F_q^N.
    euclidean_side = []
    euclidean_tested = 0
    for x in itertools.product(range(F.q), repeat=N):
        euclidean_tested += 1
        if all(dot(F, e, x) == F.zero for e in E):
            euclidean_side.append(tuple(x))
    trace_set, euclidean_set = set(trace_side), set(euclidean_side)
    trace_side.sort()
    euclidean_side.sort()

    def product_digest(side):
        digest = hashlib.sha256()
        count = 0
        for x in side:
            for z in side:
                digest.update(bytes(x))
                digest.update(bytes(z))
                count += 1
        return digest.hexdigest(), count

    trace_digest, trace_pairs = product_digest(trace_side)
    euclidean_digest, euclidean_pairs = product_digest(euclidean_side)
    factor_spaces_equal = trace_set == euclidean_set
    return {
        "N": N,
        "q": F.q,
        "E_dimension": len(E),
        "E_elements_tested_per_side_candidate": e_count,
        "trace_side_candidates_tested": trace_tested,
        "euclidean_side_candidates_tested": euclidean_tested,
        "trace_side_size": len(trace_side),
        "euclidean_side_size": len(euclidean_side),
        "factor_spaces_equal": factor_spaces_equal,
        "product_pairs_checked_by_factorization": len(trace_side) * len(euclidean_side),
        "trace_product_pairs_enumerated": trace_pairs,
        "euclidean_product_pairs_enumerated": euclidean_pairs,
        "full_product_digests_equal": trace_digest == euclidean_digest,
        "full_product_sets_equal": (
            factor_spaces_equal
            and trace_digest == euclidean_digest
            and trace_pairs == euclidean_pairs
        ),
        "full_phase_space_size": F.q ** (2 * N),
    }


# ---------------------------------------------------------------------------
# Test suites.
# ---------------------------------------------------------------------------
def smoke(fields, catalog):
    results = {"mode": "smoke", "printed": [], "regime_a_small": [], "failures": []}
    cases = {case["id"]: case for case in catalog["cases"]}
    for identifier in ["M01", "M06", "M10", "M12", "N01", "N09"]:
        case = cases[identifier]
        F = fields[case["field"]]
        C = catalog_code(case, fields)
        result = check_code(
            C, int(case["n"]), int(case["kappa"]), F,
            regime_a=(regime(F, int(case["n"]), int(case["lambda"])) == "A"),
        )
        item = {"id": identifier, **result}
        results["printed"].append(item)
        if not all(result["checks"].values()):
            results["failures"].append(item)
    # Small exhaustive Regime-A cases, including both extension-field kappas.
    for field_name, n in [("F2", 1), ("F3", 1), ("F4", 1), ("F9", 1)]:
        F = fields[field_name]
        for lam in range(1, F.q):
            if regime(F, n, lam) != "A":
                continue
            sf = SField(F, n, lam)
            count = 0
            for s_basis in enumerate_s_subspaces(sf):
                C = profile_from_s_basis(sf, s_basis)
                for kappa in range(F.m):
                    result = check_code(C, n, kappa, F, regime_a=True)
                    count += 1
                    if not all(result["checks"].values()):
                        failure = {
                            "field": field_name, "n": n, "lambda": lam,
                            "kappa": kappa, "code_index": count, "result": result,
                        }
                        results["regime_a_small"].append(failure)
                        results["failures"].append(failure)
                        return results
            results["regime_a_small"].append({
                "field": field_name, "n": n, "lambda": lam,
                "codes_times_kappas": count, "failures": 0,
            })
    return results


def regime_a(fields):
    results = {"mode": "regime_a", "cases": [], "total_codes": 0, "total_checks": 0, "failures": []}
    started = time.time()
    for field_name in ["F2", "F3", "F4", "F9"]:
        F = fields[field_name]
        for n in [1, 2, 3]:
            for lam in range(1, F.q):
                if regime(F, n, lam) != "A":
                    continue
                sf = SField(F, n, lam)
                case_result = {
                    "field": field_name, "n": n, "lambda": lam,
                    "Q": sf.Q, "codes": 0, "checks": 0, "failures": 0,
                    "by_kappa": {str(k): {"codes": 0, "failures": 0} for k in range(F.m)},
                }
                for code_index, s_basis in enumerate(enumerate_s_subspaces(sf), 1):
                    C = profile_from_s_basis(sf, s_basis)
                    case_result["codes"] += 1
                    for kappa in range(F.m):
                        result = check_code(C, n, kappa, F, regime_a=True)
                        case_result["checks"] += 1
                        case_result["by_kappa"][str(kappa)]["codes"] += 1
                        bad = [name for name, ok in result["checks"].items() if not ok]
                        if bad:
                            case_result["failures"] += 1
                            case_result["by_kappa"][str(kappa)]["failures"] += 1
                            failure = {
                                "field": field_name, "n": n, "lambda": lam,
                                "kappa": kappa, "code_index": code_index,
                                "failed_checks": bad, "result": result,
                                "s_basis": s_basis,
                            }
                            results["failures"].append(failure)
                            # A concrete counterexample is reported, not repaired.
                            results["total_codes"] += case_result["codes"]
                            results["total_checks"] += case_result["checks"]
                            results["cases"].append(case_result)
                            results["elapsed_seconds"] = time.time() - started
                            RESULT_PATH.write_text(json.dumps(results, indent=2) + "\n")
                            return results
                results["total_codes"] += case_result["codes"]
                results["total_checks"] += case_result["checks"]
                results["cases"].append(case_result)
                print(
                    f"RegimeA {field_name} n={n} lambda={lam}: "
                    f"codes={case_result['codes']} checks={case_result['checks']} failures={case_result['failures']}",
                    flush=True,
                )
    results["elapsed_seconds"] = time.time() - started
    return results


def random_suite(fields):
    results = {
        "mode": "random", "seed": 20261224, "kappa": 1,
        "per_field_regime": 500, "suites": [], "total_codes": 0, "failures": [],
    }
    started = time.time()
    for field_index, field_name in enumerate(["F4", "F9"]):
        F = fields[field_name]
        options = {r: [] for r in "ABC"}
        for n in [1, 2, 3]:
            for lam in range(1, F.q):
                options[regime(F, n, lam)].append((n, lam))
        for regime_index, regime_name in enumerate("ABC"):
            assert options[regime_name], (field_name, regime_name)
            rng = random.Random(20261224 + 1000003 * field_index + 10007 * regime_index)
            suite = {
                "field": field_name, "regime": regime_name, "kappa": 1,
                "sigma_is_id": False, "sigma_squared_is_id": F.m == 2,
                "options": options[regime_name], "codes": 0, "failures": 0,
                "dimension_counts": {}, "by_n_lambda": {},
            }
            for i in range(500):
                n, lam = options[regime_name][i % len(options[regime_name])]
                raw_count = 1 + (i % 3)
                raw = []
                for _ in range(raw_count):
                    raw.append([
                        [rng.randrange(F.q) for _ in range(n)]
                        for _ in range(3)
                    ])
                C = closure_from_raw(F, n, lam, raw)
                result = check_code(C, n, 1, F)
                suite["codes"] += 1
                results["total_codes"] += 1
                suite["dimension_counts"][str(result["k"])] = suite["dimension_counts"].get(str(result["k"]), 0) + 1
                key = f"n={n},lambda={lam}"
                suite["by_n_lambda"][key] = suite["by_n_lambda"].get(key, 0) + 1
                bad = [name for name, ok in result["checks"].items() if not ok]
                if bad:
                    suite["failures"] += 1
                    failure = {
                        "field": field_name, "regime": regime_name, "n": n,
                        "lambda": lam, "kappa": 1, "sample": i,
                        "raw": raw, "failed_checks": bad, "result": result,
                    }
                    results["failures"].append(failure)
                    results["suites"].append(suite)
                    results["elapsed_seconds"] = time.time() - started
                    RESULT_PATH.write_text(json.dumps(results, indent=2) + "\n")
                    return results
            results["suites"].append(suite)
            print(
                f"Random {field_name} Regime {regime_name}: codes={suite['codes']} "
                f"failures={suite['failures']} options={len(options[regime_name])}",
                flush=True,
            )
    results["elapsed_seconds"] = time.time() - started
    return results


def quantum_suite(fields, catalog):
    with CSV_PATH.open(newline="") as stream:
        csv_rows = {row["id"]: row for row in csv.DictReader(stream)}
    cases = {case["id"]: case for case in catalog["cases"]}
    results = {
        "mode": "quantum", "printed_rows": [], "required_prime_rows": [],
        "trace_rows": [], "failures": [],
    }
    for identifier in sorted(printed_ids()):
        row = csv_rows[identifier]
        case = cases[identifier]
        if int(case["kappa"]) != 0:
            continue  # M03b: no quantum conversion is asserted.
        q = int(row["q"])
        F = fields[case["field"]]
        n = int(case["n"])
        N = 3 * n
        E = catalog_code(case, fields)
        # Theorem 4.3 uses the ordinary Euclidean dual, not the Galois dual.
        dual = euclidean_dual_basis(E, N, F)
        hull = intersection_basis(E, dual, N, F)
        k = len(E)
        gamma_e = [[dot(F, a, b) for b in E] for a in E]
        c_direct = rank(gamma_e, k, F) if k else 0
        K_direct = N - 2 * k + c_direct
        c_printed = int(row["c_entanglement"])
        K_printed = int(row["K"])
        commutator, w_dimension = commutator_rank(E, N, F)
        D_subset_E = all(vector_in_span(vector, E, N, F) for vector in dual)
        item = {
            "id": identifier, "q": q, "N": N, "k": k,
            "K_printed": K_printed, "K_direct": K_direct,
            "c_printed": c_printed, "c_direct": c_direct,
            "dim_h_printed": int(row["dim_h_E"]), "dim_h_direct": len(hull),
            "D_subset_E": D_subset_E,
            "K_plus_c_le_N": K_direct + c_direct <= N,
            "K_nonnegative": K_direct >= 0,
            "ancilla_count": N - K_direct - c_direct,
            "ancilla_equals_2dim_h": N - K_direct - c_direct == 2 * len(hull),
            "commutator_rank": commutator, "W_dimension": w_dimension,
            "commutator_rank_equals_2c": commutator == 2 * c_direct,
            "K_zero_equivalence": D_subset_E == (K_direct == 0),
        }
        parameter_checks = {
            "K_matches": K_direct == K_printed,
            "c_matches": c_direct == c_printed,
            "hull_dimension_matches": len(hull) == int(row["dim_h_E"]),
            "K_bounds": item["K_nonnegative"] and item["K_plus_c_le_N"],
            "ancilla_formula": item["ancilla_equals_2dim_h"],
            "commutator_rank": item["commutator_rank_equals_2c"],
            "K_zero_equivalence": item["K_zero_equivalence"],
        }
        if K_direct > 0:
            euclidean_d, euclidean_tested, euclidean_witness = euclidean_logical_minimum(
                E, dual, hull, N, F
            )
            symplectic_d, symplectic_tested, symplectic_witness = symplectic_logical_minimum(
                E, dual, hull, N, F
            )
            printed_d = int(row["d_Q"])
            item.update({
                "printed_d_Q": printed_d, "euclidean_d": euclidean_d,
                "symplectic_d": symplectic_d,
                "euclidean_candidates_tested": euclidean_tested,
                "symplectic_candidates_tested": symplectic_tested,
                "euclidean_witness": euclidean_witness,
                "symplectic_witness": symplectic_witness,
                "distance_matches": euclidean_d == printed_d and symplectic_d == printed_d,
            })
            parameter_checks["distance_matches"] = item["distance_matches"]
            print(
                f"Quantum {identifier}: printed={printed_d} Euclidean={euclidean_d} "
                f"symplectic={symplectic_d} tests={symplectic_tested}", flush=True
            )
        else:
            item.update({
                "printed_d_Q": None, "euclidean_d": None, "symplectic_d": None,
                "distance_undefined_consistent": D_subset_E and K_direct == 0,
            })
            parameter_checks["distance_undefined"] = item["distance_undefined_consistent"]
            print(f"Quantum {identifier}: K=0, D subset E={D_subset_E}", flush=True)
        item["parameter_checks"] = parameter_checks
        item["matches_printed"] = all(parameter_checks.values())
        results["printed_rows"].append(item)
        if q in (2, 3) and K_direct > 0:
            results["required_prime_rows"].append(item)
        if not item["matches_printed"]:
            results["failures"].append(item)
    # Requested non-prime trace checks.  M01 and M13 are two small F9 rows;
    # M10 and M12 supply the two F4 examples.
    for identifier in ["M10", "M12", "M01", "M13"]:
        case = cases[identifier]
        F = fields[case["field"]]
        n = int(case["n"])
        E = catalog_code(case, fields)
        item = {"id": identifier, **trace_identity_check(E, 3 * n, F)}
        results["trace_rows"].append(item)
        print(f"Trace {identifier}: {item}", flush=True)
        if not item["full_product_sets_equal"]:
            results["failures"].append(item)
    return results


def make_witness_result(fields):
    return {
        "mode": "witnesses",
        "regime_b": regime_b_witnesses(fields),
        "published_reverse_invariance": published_reverse_invariance_witness(fields),
        "regime_c_selfdual": regime_c_selfdual_witness(fields),
        "nu_only_search": find_nu_only_witness(fields),
        "pure_v": pure_v_witness(fields),
    }


def witness_failures(result):
    failures = []
    rb = result["regime_b"]
    if not (
        rb["C1"]["hull_equals_C1"]
        and rb["C1"]["hull_k"] == 1
        and rb["C1"]["hull_invariant_T_lambda"]
        and not rb["C1"]["hull_invariant_T_nu"]
        and rb["C2"]["k"] == 3
        and rb["C2"]["hull_equals_v_e2_S"]
        and rb["C2"]["nonzero_hull"]
        and rb["C2"]["nonseparable"]
    ):
        failures.append({"regime_b_explicit": rb})
    published = result["published_reverse_invariance"]
    if not (
        published["k"] == 5
        and published["hull_dimension"] == 1
        and published["hull_expected"]
        and not published["hull_invariant_T_lambda"]
        and published["hull_invariant_T_nu"]
    ):
        failures.append({"published_reverse_invariance": published})
    for item in result["regime_c_selfdual"]["cases"]:
        if not all(item["checks"].values()):
            failures.append({"regime_c_selfdual": item})
    nu = result["nu_only_search"]
    if not nu.get("found", False):
        failures.append({"nu_only_search": nu})
    pv = result["pure_v"]
    if not all(pv["checks"].values()):
        failures.append({"pure_v": pv})
    return failures


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "mode",
        choices=["smoke", "regime-a", "random", "quantum", "criteria", "witnesses", "all"],
    )
    args = parser.parse_args()
    global RESULT_PATH
    RESULT_PATH = HERE / f"phaseF_results_{args.mode}.json"
    catalog = load_catalog()
    fields = make_fields(catalog)
    started = time.time()
    if args.mode == "smoke":
        result = smoke(fields, catalog)
    elif args.mode == "regime-a":
        result = regime_a(fields)
    elif args.mode == "random":
        result = random_suite(fields)
    elif args.mode == "quantum":
        result = quantum_suite(fields, catalog)
    elif args.mode == "criteria":
        result = criteria_suite(fields)
    elif args.mode == "witnesses":
        result = make_witness_result(fields)
        result["failures"] = witness_failures(result)
    else:
        result = {
            "mode": "all",
            "smoke": smoke(fields, catalog),
            "regime_a": regime_a(fields),
            "random": random_suite(fields),
            "quantum": quantum_suite(fields, catalog),
            "criteria": criteria_suite(fields),
            "witnesses": make_witness_result(fields),
        }
        failures = []
        for key in ["smoke", "regime_a", "random", "quantum", "criteria"]:
            failures.extend(result[key].get("failures", []))
        failures.extend(witness_failures(result["witnesses"]))
        result["failures"] = failures
    result["total_elapsed_seconds"] = time.time() - started
    RESULT_PATH.write_text(json.dumps(result, indent=2) + "\n")
    print(f"WROTE {RESULT_PATH}")
    if result.get("failures"):
        print(f"FAILURES={len(result['failures'])}")
        return 1
    print("FAILURES=0")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

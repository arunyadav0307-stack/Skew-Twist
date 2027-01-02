#!/usr/bin/env python3
"""Independent Phase G computations for Proposition 3.11 and its scope remark.

This program is deliberately self-contained.  It does not import verify_all.py,
Phase F, or any other manuscript verification routine.  Finite-field arithmetic,
S-closures, duals, hulls, and shifts are computed directly from the definitions.

Run from the repository root:
    python3 -B examples/phaseG/phaseG_proof.py

The printed values are also written to phaseG_results.json beside this script.
Only the Python standard library is used.
"""
from __future__ import annotations

import itertools
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
RESULT_PATH = HERE / "phaseG_results.json"


class Field:
    """A small prime-power field with ascending base-p digit encoding."""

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
            value = a
            digits = []
            for _ in range(m):
                digits.append(value % p)
                value //= p
            assert value == 0
            digits = tuple(digits)
            self.digits.append(digits)
            self.index[digits] = a
        self.add = [[0] * self.q for _ in range(self.q)]
        self.neg = [0] * self.q
        self.mul = [[0] * self.q for _ in range(self.q)]
        for a in range(self.q):
            da = self.digits[a]
            self.neg[a] = self.index[tuple((-x) % p for x in da)]
            for b in range(self.q):
                db = self.digits[b]
                self.add[a][b] = self.index[
                    tuple((x + y) % p for x, y in zip(da, db))
                ]
                if m == 1:
                    self.mul[a][b] = (a * b) % p
                else:
                    self.mul[a][b] = self._multiply_extension(a, b)
        self.inv = [None] * self.q
        for a in range(1, self.q):
            self.inv[a] = next(
                b for b in range(1, self.q) if self.mul[a][b] == self.one
            )
        self.frob = [
            [self._power(a, p**j) for a in range(self.q)] for j in range(m)
        ]

    def _multiply_extension(self, a: int, b: int) -> int:
        da, db = self.digits[a], self.digits[b]
        p, m = self.p, self.m
        product = [0] * (2 * m - 1)
        for i, x in enumerate(da):
            for j, y in enumerate(db):
                product[i + j] = (product[i + j] + x * y) % p
        # The modulus is monic and its coefficients are in ascending order.
        for degree in range(2 * m - 2, m - 1, -1):
            lead = product[degree]
            if lead:
                shift = degree - m
                for j in range(m + 1):
                    product[shift + j] = (
                        product[shift + j] - lead * self.modpoly[j]
                    ) % p
        return self.index[tuple(product[:m])]

    def _power(self, a: int, exponent: int) -> int:
        result = self.one
        base = a
        while exponent:
            if exponent & 1:
                result = self.mul[result][base]
            base = self.mul[base][base]
            exponent //= 2
        return result

    def sigma(self, a: int, kappa: int) -> int:
        return self.frob[kappa % self.m][a]

    def sigma_inv(self, a: int, kappa: int) -> int:
        return self.frob[(-kappa) % self.m][a]


# ---------------------------------------------------------------------------
# Linear algebra over a Field.
# ---------------------------------------------------------------------------
def rref(rows, ncols: int, F: Field):
    matrix = [list(row) for row in rows if any(x != F.zero for x in row)]
    pivots = []
    r = 0
    for column in range(ncols):
        pivot = next(
            (i for i in range(r, len(matrix)) if matrix[i][column] != F.zero),
            None,
        )
        if pivot is None:
            continue
        matrix[r], matrix[pivot] = matrix[pivot], matrix[r]
        inverse = F.inv[matrix[r][column]]
        assert inverse is not None
        matrix[r] = [F.mul[inverse][x] for x in matrix[r]]
        for i in range(len(matrix)):
            if i != r and matrix[i][column] != F.zero:
                factor = matrix[i][column]
                matrix[i] = [
                    F.add[matrix[i][j]][F.neg[F.mul[factor][matrix[r][j]]]]
                    for j in range(ncols)
                ]
        pivots.append(column)
        r += 1
        if r == len(matrix):
            break
    return [tuple(row) for row in matrix[:r]], pivots


def rank(rows, ncols: int, F: Field) -> int:
    return len(rref(rows, ncols, F)[0])


def nullspace(rows, ncols: int, F: Field):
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


def same_space(a, b, ncols: int, F: Field) -> bool:
    return rref(a, ncols, F)[0] == rref(b, ncols, F)[0]


def intersection_basis(a, b, ncols: int, F: Field):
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
# Profile pairings, duals, closures, and shifts.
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
    sy1, sy2, sy3 = (
        sigma_vec(F, y1, kappa),
        sigma_vec(F, y2, kappa),
        sigma_vec(F, y3, kappa),
    )
    return (
        dot(F, x1, sy1),
        dot(F, x2, sy2),
        F.add[dot(F, x2, sy3)][dot(F, x3, sy2)],
    )


def dual_bases(C, n: int, kappa: int, F: Field):
    """Return right and left dual bases directly from the pairing definition."""
    N = 3 * n
    zero_block = [F.zero] * n
    right_rows = []
    left_rows = []
    for b in C:
        b1, b2, b3 = b[:n], b[n : 2 * n], b[2 * n :]
        sb1, sb2, sb3 = (
            sigma_vec(F, b1, kappa),
            sigma_vec(F, b2, kappa),
            sigma_vec(F, b3, kappa),
        )
        # For the right slot put z=y^sigma; the conditions are linear in z.
        right_rows.append(tuple(b1) + tuple(zero_block) + tuple(zero_block))
        right_rows.append(tuple(zero_block) + tuple(b2) + tuple(zero_block))
        right_rows.append(tuple(zero_block) + tuple(b3) + tuple(b2))
        left_rows.append(tuple(sb1) + tuple(zero_block) + tuple(zero_block))
        left_rows.append(tuple(zero_block) + tuple(sb2) + tuple(zero_block))
        left_rows.append(tuple(zero_block) + tuple(sb3) + tuple(sb2))
    right_z = nullspace(right_rows, N, F)
    right = [sigma_inv_vec(F, z, kappa) for z in right_z]
    left = nullspace(left_rows, N, F)
    return right, left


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


def flatten_generator(generator):
    return tuple(coefficient for block in generator for coefficient in block)


def closure_from_raw(F: Field, n: int, lam: int, raw_generators):
    """F-span of all x^j multiples, j=0,...,n-1, of raw generators."""
    rows = []
    for generator in raw_generators:
        vector = flatten_generator(generator)
        assert len(vector) == 3 * n
        current = vector
        for _ in range(n):
            rows.append(current)
            current = shift_profile(F, current, n, lam)
    return rref(rows, 3 * n, F)[0]


def rc_basis(C, n: int, F: Field):
    rows = []
    for b in C:
        b1, b2, b3 = b[:n], b[n : 2 * n], b[2 * n :]
        rows.append(tuple(b1) + tuple([F.zero] * (2 * n)))
        rows.append(tuple([F.zero] * n) + tuple(b2) + tuple(b3))
        rows.append(tuple([F.zero] * (2 * n)) + tuple(b2))
    return rref(rows, 3 * n, F)[0]


def v_basis(n: int, F: Field):
    answer = []
    for j in range(n):
        vector = [F.zero] * (3 * n)
        vector[2 * n + j] = F.one
        answer.append(tuple(vector))
    return answer


def projection_product_basis(C, n: int, F: Field):
    first = rref([vector[:n] for vector in C], n, F)[0]
    second = rref(
        [vector[n : 2 * n] + vector[2 * n :] for vector in C], 2 * n, F
    )[0]
    product = [tuple(vector) + tuple([F.zero] * (2 * n)) for vector in first]
    product += [
        tuple([F.zero] * n) + tuple(vector[:n]) + tuple(vector[n:])
        for vector in second
    ]
    return rref(product, 3 * n, F)[0]


def shift_invariant(space, n: int, lam: int, F: Field) -> bool:
    shifted = [shift_profile(F, vector, n, lam) for vector in space]
    return same_space(space, shifted, 3 * n, F)


def scalar_multiple(vector, image, F: Field):
    """Return c with image=c*vector, or None when no such scalar exists."""
    if not any(vector):
        return 0 if not any(image) else None
    for c in range(1, F.q):
        if tuple(F.mul[c][x] for x in vector) == tuple(image):
            return c
    return None


def s_mul(F: Field, a, b, lam: int):
    """Multiply two elements of F[x]/(x^2-lam), coefficients low-to-high."""
    assert len(a) == len(b) == 2
    product = [F.zero] * 3
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            product[i + j] = F.add[product[i + j]][F.mul[x][y]]
    product[0] = F.add[product[0]][F.mul[lam][product[2]]]
    return tuple(product[:2])


def poly_mul(F: Field, a, b):
    result = [F.zero] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            result[i + j] = F.add[result[i + j]][F.mul[x][y]]
    return result


def poly_eval(F: Field, polynomial, point: int) -> int:
    value = F.zero
    power = F.one
    for coefficient in polynomial:
        value = F.add[value][F.mul[coefficient][power]]
        power = F.mul[power][point]
    return value


def gram_blocks(C, n: int, kappa: int, F: Field):
    k = len(C)
    gamma = [[[F.zero for _ in range(k)] for _ in range(k)] for _ in range(3)]
    for a in range(k):
        for b in range(k):
            values = forms(F, C[a], C[b], n, kappa)
            for i in range(3):
                gamma[i][a][b] = values[i]
    return gamma


def vector_text(vector) -> str:
    return "(" + ",".join(str(x) for x in vector) + ")"


def basis_text(basis) -> str:
    return "{" + ", ".join(vector_text(v) for v in basis) + "}"


def shift_record(F: Field, hull, n: int, lam: int):
    image = shift_profile(F, hull[0], n, lam)
    return {
        "image": image,
        "scalar": scalar_multiple(hull[0], image, F),
        "invariant": same_space(hull, [image], 3 * n, F),
    }


def main() -> int:
    # F9=F3[t]/(t^2+1), with a+bt encoded as a+3b; F4=F2[u]/(u^2+u+1).
    F9 = Field("F9", 3, 2, [1, 0, 1])
    F4 = Field("F4", 2, 2, [1, 1, 1])
    n, lam, kappa = 2, 3, 0
    N = 3 * n
    nu = F9.inv[F9.sigma_inv(lam, kappa)]
    assert nu == 6
    assert F9.digits[3] == (0, 1)  # t=3 in the manuscript encoding

    # The modulus splits, and e1,e2 are the two complementary idempotents.
    modulus = [F9.neg[lam], F9.zero, F9.one]
    roots = [r for r in range(F9.q) if poly_eval(F9, modulus, r) == F9.zero]
    e1, e2 = (2, 4), (2, 8)
    one_s = (F9.one, F9.zero)
    zero_s = (F9.zero, F9.zero)
    assert roots == [5, 7]
    assert s_mul(F9, e1, e1, lam) == e1
    assert s_mul(F9, e2, e2, lam) == e2
    assert tuple(F9.add[a][b] for a, b in zip(e1, e2)) == one_s
    assert s_mul(F9, e1, e2, lam) == zero_s
    x_e1 = shift_block(F9, e1, lam)
    x_e2 = shift_block(F9, e2, lam)
    assert x_e1 == tuple(F9.mul[7][z] for z in e1)
    assert x_e2 == tuple(F9.mul[5][z] for z in e2)

    raw_c1 = [[[0, 0], [0, 0], [2, 4]]]
    raw_c2 = [
        [[1, 0], [0, 0], [2, 4]],
        [[0, 0], [0, 0], [2, 8]],
    ]
    raw_c7 = [
        [[1, 0], [0, 0], [0, 0]],
        [[0, 1], [0, 0], [0, 0]],
        [[0, 0], [1, 4], [0, 0]],
        [[0, 0], [0, 0], [1, 0]],
        [[0, 0], [0, 0], [0, 1]],
    ]
    C1 = closure_from_raw(F9, n, lam, raw_c1)
    C2 = closure_from_raw(F9, n, lam, raw_c2)
    C7 = closure_from_raw(F9, n, lam, raw_c7)
    D1, L1 = dual_bases(C1, n, kappa, F9)
    D2, L2 = dual_bases(C2, n, kappa, F9)
    D7, L7 = dual_bases(C7, n, kappa, F9)
    H1 = intersection_basis(C1, D1, N, F9)
    H2 = intersection_basis(C2, D2, N, F9)
    H7 = intersection_basis(C7, D7, N, F9)
    H2_expected = closure_from_raw(F9, n, lam, [[[0, 0], [0, 0], [2, 8]]])
    V = v_basis(n, F9)

    # Exact printed bases and the mathematical properties used in the proof.
    assert C1 == [(0, 0, 0, 0, 1, 8)]
    assert H1 == C1 and len(H1) == 1 and len(V) == 2
    assert not same_space(H1, V, N, F9)
    assert C2 == [
        (1, 0, 0, 0, 0, 8),
        (0, 1, 0, 0, 0, 1),
        (0, 0, 0, 0, 1, 4),
    ]
    assert D2 == [(0, 0, 0, 0, 1, 0), (0, 0, 0, 0, 0, 1)]
    assert H2 == H2_expected == [(0, 0, 0, 0, 1, 4)]
    assert C7 == [
        (1, 0, 0, 0, 0, 0),
        (0, 1, 0, 0, 0, 0),
        (0, 0, 1, 4, 0, 0),
        (0, 0, 0, 0, 1, 0),
        (0, 0, 0, 0, 0, 1),
    ]
    assert D7 == [(0, 0, 0, 0, 8, 1)]
    assert H7 == [(0, 0, 0, 0, 1, 7)]
    assert same_space(D7, H7, N, F9)
    for C in (C1, C2, C7):
        assert shift_invariant(C, n, lam, F9)

    pi1 = rref([v[:n] for v in C2], n, F9)[0]
    pi2 = rref([v[n : 2 * n] + v[2 * n :] for v in C2], 2 * n, F9)[0]
    product = projection_product_basis(C2, n, F9)
    nonseparable = not same_space(C2, product, N, F9)
    assert (len(C2), len(pi1), len(pi2), len(product)) == (3, 2, 2, 4)
    assert nonseparable

    shifts = {
        "C1": {
            "T_lambda": shift_record(F9, H1, n, lam),
            "T_nu": shift_record(F9, H1, n, nu),
        },
        "C2": {
            "T_lambda": shift_record(F9, H2, n, lam),
            "T_nu": shift_record(F9, H2, n, nu),
        },
        "C7": {
            "T_lambda": shift_record(F9, H7, n, lam),
            "T_nu": shift_record(F9, H7, n, nu),
        },
    }
    assert shifts["C1"]["T_lambda"]["image"] == (0, 0, 0, 0, 7, 1)
    assert shifts["C1"]["T_lambda"]["scalar"] == 7
    assert shifts["C1"]["T_lambda"]["invariant"]
    assert shifts["C1"]["T_nu"]["image"] == (0, 0, 0, 0, 5, 1)
    assert not shifts["C1"]["T_nu"]["invariant"]
    assert shifts["C7"]["T_lambda"]["image"] == (0, 0, 0, 0, 4, 1)
    assert not shifts["C7"]["T_lambda"]["invariant"]
    assert shifts["C7"]["T_nu"]["image"] == (0, 0, 0, 0, 8, 1)
    assert shifts["C7"]["T_nu"]["scalar"] == 8
    assert shifts["C7"]["T_nu"]["invariant"]

    # Regime-C witness in Remark rem:criteria-status, for both kappa=0 and 1.
    witness = [
        (1, 1, 0, 0, 0, 0),
        (0, 0, 1, 1, 0, 0),
        (0, 0, 0, 0, 1, 1),
    ]
    # In characteristic two, (x-1)^2=x^2+1=x^2-1 as polynomials.
    x_minus_one = [F4.neg[F4.one], F4.one]
    regime_c_factor = poly_mul(F4, x_minus_one, x_minus_one)
    assert regime_c_factor == [F4.neg[F4.one], F4.zero, F4.one]
    regime_c_cases = []
    for kappa_c in (0, 1):
        right, left = dual_bases(witness, n, kappa_c, F4)
        hull = intersection_basis(witness, right, N, F4)
        gamma = gram_blocks(witness, n, kappa_c, F4)
        gamma_zero = all(
            value == F4.zero for block in gamma for row in block for value in row
        )
        fixed = all(shift_profile(F4, v, n, 1) == v for v in witness)
        case = {
            "kappa": kappa_c,
            "k": len(witness),
            "dim_right_dual": len(right),
            "dim_left_dual": len(left),
            "dim_hull": len(hull),
            "dim_RC": len(rc_basis(witness, n, F4)),
            "gamma_zero": gamma_zero,
            "two_k_equals_3n": 2 * len(witness) == 3 * n,
            "generators_fixed_by_T_lambda": fixed,
            "selfdual_right": same_space(witness, right, N, F4),
            "selfdual_left": same_space(witness, left, N, F4),
        }
        assert case["k"] == 3
        assert case["dim_right_dual"] == case["dim_left_dual"] == 3
        assert case["dim_hull"] == case["dim_RC"] == 3
        assert gamma_zero and case["two_k_equals_3n"] and fixed
        assert case["selfdual_right"] and case["selfdual_left"]
        regime_c_cases.append(case)

    result = {
        "field_F9": "F3[t]/(t^2+1), a+bt -> a+3b",
        "n": n,
        "lambda": lam,
        "kappa": kappa,
        "nu": nu,
        "modulus_roots": roots,
        "e1": e1,
        "e2": e2,
        "e1_squared": s_mul(F9, e1, e1, lam),
        "e2_squared": s_mul(F9, e2, e2, lam),
        "e1_plus_e2": tuple(F9.add[a][b] for a, b in zip(e1, e2)),
        "e1_times_e2": s_mul(F9, e1, e2, lam),
        "x_times_e1": x_e1,
        "x_times_e2": x_e2,
        "raw_C1": raw_c1,
        "C1_basis": C1,
        "C1_right_dual_basis": D1,
        "C1_hull_basis": H1,
        "C1_dim_V": len(V),
        "C1_hull_equals_C1": same_space(H1, C1, N, F9),
        "C1_hull_is_V": same_space(H1, V, N, F9),
        "raw_C2": raw_c2,
        "C2_basis": C2,
        "C2_right_dual_basis": D2,
        "C2_hull_basis": H2,
        "C2_hull_equals_v_e2_S": same_space(H2, H2_expected, N, F9),
        "C2_pi1_basis": pi1,
        "C2_pi2_basis": pi2,
        "C2_projection_product_basis": product,
        "C2_nonseparable": nonseparable,
        "raw_C7": raw_c7,
        "C7_basis": C7,
        "C7_right_dual_basis": D7,
        "C7_hull_basis": H7,
        "C7_hull_equals_right_dual": same_space(H7, D7, N, F9),
        "shift_images": shifts,
        "regime_C": {
            "field": "F4",
            "n": n,
            "lambda": 1,
            "factorization": "x^2-1=(x-1)^2 in characteristic 2",
            "generators": witness,
            "cases": regime_c_cases,
        },
    }
    RESULT_PATH.write_text(json.dumps(result, indent=2) + "\n")

    print("PHASE_G_INDEPENDENT_PROOF=PASS")
    print("FIELD=F9; encoding=a+3b; n=2; lambda=3; kappa=0; nu=6")
    print("MODULUS_ROOTS=" + str(roots))
    print("IDEMPOTENTS: e1^2=e1; e2^2=e2; e1+e2=1; e1*e2=0")
    print(
        f"X_E1={vector_text(x_e1)}=7*e1; X_E2={vector_text(x_e2)}=5*e2"
    )
    for name, C, D, H in (
        ("C1", C1, D1, H1),
        ("C2", C2, D2, H2),
        ("C7", C7, D7, H7),
    ):
        print(f"{name}_BASIS={basis_text(C)}; k={len(C)}")
        print(f"{name}_RIGHT_DUAL_BASIS={basis_text(D)}; dim={len(D)}")
        print(f"{name}_HULL_BASIS={basis_text(H)}; dim={len(H)}")
        print(
            f"{name}_SHIFTS: "
            + "; ".join(
                f"{key}: image={vector_text(value['image'])}, "
                f"scalar={value['scalar']}, invariant={value['invariant']}"
                for key, value in shifts[name].items()
            )
        )
    print(f"C1_HULL_EQUALS_C1={same_space(H1, C1, N, F9)}; dim_V={len(V)}")
    print(f"C2_HULL_EQUALS_V_E2_S={same_space(H2, H2_expected, N, F9)}")
    print(
        f"C2_NONSEPARABLE={nonseparable}; k={len(C2)}; "
        f"dim_pi1={len(pi1)}; dim_pi2={len(pi2)}; "
        f"dim_projection_product={len(product)}"
    )
    print("REGIME_C_FACTOR=x^2-1=(x-1)^2 in characteristic 2")
    for case in regime_c_cases:
        print(
            f"REGIME_C_KAPPA_{case['kappa']}: k={case['k']}; "
            f"dim_dual={case['dim_right_dual']}; dim_hull={case['dim_hull']}; "
            f"Gamma_zero={case['gamma_zero']}; 2k=3n={case['two_k_equals_3n']}; "
            f"fixed={case['generators_fixed_by_T_lambda']}; "
            f"selfdual_right={case['selfdual_right']}; "
            f"selfdual_left={case['selfdual_left']}"
        )
    print(f"RESULT_JSON={RESULT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

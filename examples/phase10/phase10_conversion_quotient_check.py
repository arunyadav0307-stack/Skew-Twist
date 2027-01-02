#!/usr/bin/env python3
"""Independent finite check of the Euclidean EA conversion quotient.

This script deliberately uses a small standalone finite-field/linear-algebra
implementation.  It enumerates every F_q-linear subspace for q=4,9 and N=1,2,
then compares the symplectic centralizer/radical quotient with the Euclidean
minimum used in Theorem 4.3.  It is exact finite evidence, not a proof of the
universal theorem and not a novelty or optimality check.
"""
import itertools


class Field:
    def __init__(self, q, add, mul, inv, neg):
        self.q, self.add, self.mul, self.inv, self.neg = q, add, mul, inv, neg

    def sub(self, x, y):
        return self.add(x, self.neg(y))


def f4mul(a, b):
    r = 0
    for i in range(2):
        for j in range(2):
            if ((a >> i) & 1) and ((b >> j) & 1):
                r ^= 1 << (i + j)
    if r & 4:
        r ^= 0b100
        r ^= 0b011
    return r


def f4inv(a):
    for y in range(4):
        if f4mul(a, y) == 1:
            return y
    raise ZeroDivisionError(a)


def f9add(x, y):
    return ((x % 3 + y % 3) % 3) + 3 * (((x // 3) + (y // 3)) % 3)


def f9neg(x):
    return ((-(x % 3)) % 3) + 3 * ((-(x // 3)) % 3)


def f9mul(x, y):
    a, b, c, d = x % 3, x // 3, y % 3, y // 3
    return ((a * c + 2 * b * d) % 3) + 3 * ((a * d + b * c) % 3)


def f9inv(x):
    for y in range(9):
        if f9mul(x, y) == 1:
            return y
    raise ZeroDivisionError(x)


F4 = Field(4, lambda x, y: x ^ y, f4mul, f4inv, lambda x: x)
F9 = Field(9, f9add, f9mul, f9inv, f9neg)


def rref(F, rows, ncols):
    R = [list(row) for row in rows if any(row)]
    pivots, r = [], 0
    for col in range(ncols):
        p = next((i for i in range(r, len(R)) if R[i][col] != 0), None)
        if p is None:
            continue
        R[r], R[p] = R[p], R[r]
        scale = F.inv(R[r][col])
        R[r] = [F.mul(x, scale) for x in R[r]]
        for i in range(len(R)):
            if i != r and R[i][col] != 0:
                a = R[i][col]
                R[i] = [F.sub(R[i][j], F.mul(a, R[r][j]))
                        for j in range(ncols)]
        pivots.append(col)
        r += 1
        if r == len(R):
            break
    return [tuple(row) for row in R[:r]]


def rank(F, rows, ncols):
    return len(rref(F, rows, ncols))


def nullspace(F, equations, ncols):
    R = rref(F, equations, ncols)
    pivots = [next(j for j, x in enumerate(row) if x != 0) for row in R]
    free = [j for j in range(ncols) if j not in pivots]
    basis = []
    for f in free:
        x = [0] * ncols
        x[f] = 1
        for row, p in zip(R, pivots):
            value = 0
            for j in free:
                value = F.add(value, F.mul(row[j], x[j]))
            x[p] = F.neg(value)
        basis.append(tuple(x))
    return basis


def members(F, rows, ncols):
    result = []
    for coeff in itertools.product(range(F.q), repeat=len(rows)):
        x = [0] * ncols
        for a, row in zip(coeff, rows):
            if a:
                for j in range(ncols):
                    x[j] = F.add(x[j], F.mul(a, row[j]))
        result.append(tuple(x))
    return result


def dot(F, x, y):
    value = 0
    for a, b in zip(x, y):
        value = F.add(value, F.mul(a, b))
    return value


def subspaces(F, n):
    """All subspaces for the small n=1,2 cases used here."""
    found = {()}
    for x in itertools.product(range(F.q), repeat=n):
        if any(x):
            found.add(tuple(rref(F, [x], n)))
    if n == 2:
        found.add(tuple(rref(F, [(1, 0), (0, 1)], n)))
    return [list(rows) for rows in sorted(found)]


def symplectic_weight(pair, n):
    x, z = pair
    return sum(x[i] != 0 or z[i] != 0 for i in range(n))


def check_field(F):
    total = 0
    for n in (1, 2):
        count = 0
        for rows in subspaces(F, n):
            k = len(rows)
            D = nullspace(F, rows, n)
            G = [[dot(F, x, y) for y in rows] for x in rows]
            c = rank(F, G, k) if k else 0
            hcoeff = nullspace(F, G, k) if k else []
            dh = len(hcoeff)
            K = n - 2 * k + c
            assert c == k - dh
            assert K == n - k - dh
            assert K >= 0 and K + c <= n
            assert n - K - c == 2 * dh

            E_members = set(members(F, rows, n))
            D_members = set(members(F, D, n))
            h_members = E_members & D_members
            if K > 0:
                best = min(
                    symplectic_weight((y, z), n)
                    for y in D_members for z in D_members
                    if not (y in h_members and z in h_members)
                )
                euclidean = min(
                    sum(x != 0 for x in y)
                    for y in D_members if y not in E_members
                )
                assert best == euclidean, (F.q, n, rows, best, euclidean)
            else:
                assert all(y in h_members and z in h_members
                           for y in D_members for z in D_members)
            count += 1
        total += count
        print("CONVERSION_QUOTIENT_PASS q=%d N=%d subspaces=%d" %
              (F.q, n, count))
    return total


if __name__ == "__main__":
    total = check_field(F4) + check_field(F9)
    assert total == 23
    print("ALL_SMALL_SPACE_CONVERSION_CHECKS=PASS (23 subspaces)")
    print("Scope: exact finite evidence only; not a universal proof.")

#!/usr/bin/env python3
"""Independent Phase 6 referee check for Theorem 3.9(c), F_9, n=1.

This file deliberately imports nothing from the Phase 4 or Phase 5 checkers.
It uses its own F_9 arithmetic, RREF implementation, subspace enumeration, and
original ring-valued pairing.  The R-action is computed directly from

    (f | g0 + v*g1) * (a | d0 + v*d1)
      = (f*a | g0*d0 + v*(g0*d1 + g1*d0)),

not from the three operators in the manuscript proof.

The computation is finite supporting evidence, not a universal proof.
"""

from itertools import combinations, product


# F_9 = F_3[t]/(t^2+1), encoded as a + 3*b for a + b*t.
F = tuple(range(9))
ZERO = 0
ONE = 1


def add(x, y):
    return ((x % 3 + y % 3) % 3) + 3 * (((x // 3) + (y // 3)) % 3)


def neg(x):
    return ((-x) % 3) + 3 * ((-(x // 3)) % 3)


def mul(x, y):
    a, b = x % 3, x // 3
    c, d = y % 3, y // 3
    return ((a * c - b * d) % 3) + 3 * ((a * d + b * c) % 3)


def power(x, exponent):
    result = ONE
    while exponent:
        if exponent & 1:
            result = mul(result, x)
        x = mul(x, x)
        exponent //= 2
    return result


def inverse(x):
    assert x != ZERO
    for y in F:
        if y != ZERO and mul(x, y) == ONE:
            return y
    raise AssertionError("missing inverse")


def sigma(x):
    # The kappa=1 Frobenius on F_9.
    return power(x, 3)


def check_field():
    for x in F:
        if x != ZERO:
            assert mul(x, inverse(x)) == ONE
    for x in F:
        for y in F:
            assert sigma(add(x, y)) == add(sigma(x), sigma(y))
            assert sigma(mul(x, y)) == mul(sigma(x), sigma(y))
    assert any(sigma(x) != x for x in F)


# Vector and exact linear-algebra routines, implemented independently here.
def vadd(x, y):
    return tuple(add(a, b) for a, b in zip(x, y))


def vscale(a, x):
    return tuple(mul(a, b) for b in x)


def rref(rows):
    """Return the canonical nonzero RREF rows of a subspace of F_9^3."""
    matrix = [list(row) for row in rows if any(row)]
    pivot_count = 0
    for column in range(3):
        pivot = next((i for i in range(pivot_count, len(matrix))
                      if matrix[i][column] != ZERO), None)
        if pivot is None:
            continue
        matrix[pivot_count], matrix[pivot] = matrix[pivot], matrix[pivot_count]
        scale = inverse(matrix[pivot_count][column])
        matrix[pivot_count] = [mul(x, scale) for x in matrix[pivot_count]]
        for i in range(len(matrix)):
            if i != pivot_count and matrix[i][column] != ZERO:
                factor = matrix[i][column]
                matrix[i] = [add(matrix[i][j],
                                 neg(mul(factor, matrix[pivot_count][j])))
                             for j in range(3)]
        pivot_count += 1
        if pivot_count == len(matrix):
            break
    return tuple(tuple(row) for row in matrix[:pivot_count])


def span(rows):
    """Enumerate the F_9-span of the supplied rows."""
    if not rows:
        return frozenset({(ZERO, ZERO, ZERO)})
    result = set()
    for coefficients in product(F, repeat=len(rows)):
        vector = [ZERO, ZERO, ZERO]
        for coefficient, row in zip(coefficients, rows):
            vector = list(vadd(vector, vscale(coefficient, row)))
        result.add(tuple(vector))
    return frozenset(result)


def all_subspaces():
    """Enumerate every RREF subspace of F_9^3 without using an earlier checker."""
    spaces = {()}
    for rank in range(1, 4):
        for pivots in combinations(range(3), rank):
            pivot_set = set(pivots)
            # In RREF, entries before a row's pivot and entries in other pivot
            # columns vanish.  Only nonpivot columns after the pivot are free.
            free_columns = [
                [column for column in range(pivot + 1, 3)
                 if column not in pivot_set]
                for pivot in pivots
            ]
            choices = [list(product(F, repeat=len(columns)))
                       for columns in free_columns]
            for row_values in product(*choices):
                rows = []
                for i, pivot in enumerate(pivots):
                    row = [ZERO, ZERO, ZERO]
                    row[pivot] = ONE
                    for column, value in zip(free_columns[i], row_values[i]):
                        row[column] = value
                    rows.append(tuple(row))
                canonical = rref(rows)
                assert canonical == tuple(rows)
                spaces.add(canonical)
    return spaces


# R = F x (F[v]/(v^2)); a profile triple is (a,d0,d1).
R_ELEMENTS = tuple(product(F, repeat=3))
R_BASIS = ((ONE, ZERO, ZERO), (ZERO, ONE, ZERO), (ZERO, ZERO, ONE))
AMBIENT = tuple(product(F, repeat=3))
ZERO_VECTOR = (ZERO, ZERO, ZERO)
E1 = (ONE, ZERO, ZERO)
E2 = (ZERO, ONE, ZERO)
E3 = (ZERO, ZERO, ONE)
V_SET = span((E3,))


def ring_action(r, x):
    """Direct profile action of r in R on x in the mixed alphabet."""
    f, g0, g1 = r
    a, d0, d1 = x
    return (
        mul(f, a),
        mul(g0, d0),
        add(mul(g0, d1), mul(g1, d0)),
    )


def pairing_vanishes(c, y):
    """Original kappa=1 pairing, with c in the left slot and y in the right."""
    a, d0, d1 = c
    ap, e0, e1 = y
    first = mul(a, sigma(ap))
    second_real = mul(d0, sigma(e0))
    second_v = add(mul(d0, sigma(e1)), mul(d1, sigma(e0)))
    return first == ZERO and second_real == ZERO and second_v == ZERO


def expected_closure(bits):
    """Independently reconstructed coordinate form of RC from the bits."""
    a, b, c0 = bits
    if b:
        second = (E2, E3)
        delta = a + 2
    else:
        second = (E3,) if c0 else ()
        delta = a + int(c0)
    first = (E1,) if a else ()
    return rref(first + second), delta


def coordinate_dual(bits):
    """The coordinate dual predicted by Theorem 3.9(a), for comparison."""
    a, b, c0 = bits
    result = set()
    for y in AMBIENT:
        if a and y[0] != ZERO:
            continue
        if (b or c0) and y[1] != ZERO:
            continue
        if b and y[2] != ZERO:
            continue
        result.add(y)
    return frozenset(result)


def main():
    check_field()
    spaces = all_subspaces()
    assert len(spaces) == 184, len(spaces)
    assert sum(len(rows) == 0 for rows in spaces) == 1
    assert sum(len(rows) == 1 for rows in spaces) == 91
    assert sum(len(rows) == 2 for rows in spaces) == 91
    assert sum(len(rows) == 3 for rows in spaces) == 1

    six = {
        rref(()), rref((E1,)), rref((E3,)), rref((E1, E3)),
        rref((E2, E3)), rref((E1, E2, E3)),
    }
    assert len(six) == 6
    nonzero_hull_forms = {rref((E3,)), rref((E1, E3))}
    closed_bit_patterns = set()
    for rows in six:
        code = span(rows)
        closed_bit_patterns.add(tuple(
            int(any(vector[j] != ZERO for vector in code)) for j in range(3)
        ))
    assert closed_bit_patterns == {
        (0, 0, 0), (1, 0, 0), (0, 0, 1),
        (1, 0, 1), (0, 1, 1), (1, 1, 1),
    }, closed_bit_patterns
    bit_counts = {}
    closed_count = 0

    for rows in spaces:
        code = span(rows)
        rank = len(rows)
        assert len(code) == 9 ** rank
        bits = tuple(int(any(vector[j] != ZERO for vector in code))
                     for j in range(3))
        bit_counts[bits] = bit_counts.get(bits, 0) + 1
        delta = bits[0] + bits[1] + int(bool(bits[1] or bits[2]))

        # Every R-element times every basis vector.  Since R is an F-algebra
        # and C is F-linear, their F-span is exactly the R-submodule RC.
        products = [ring_action(r, vector)
                    for r in R_ELEMENTS for vector in rows]
        rc_rows = rref(products)
        rc_code = span(rc_rows)
        expected_rows, expected_delta = expected_closure(bits)
        assert expected_delta == delta
        assert rc_rows == expected_rows, (rows, bits, rc_rows, expected_rows)
        assert len(rc_rows) == delta, (rows, bits, rc_rows, delta)
        assert code <= rc_code
        # The computed RC is itself R-closed; checking the three R-basis
        # elements suffices because rc_code is an F-subspace.
        assert all(ring_action(r, vector) in rc_code
                   for r in R_BASIS for vector in rc_code), (rows, "RC closure")

        closed = rc_code == code
        assert closed == (rank == delta), (rows, "dimension closure criterion")
        assert closed == (rows in six), (rows, "six-form classification")
        if closed:
            # If b=1, R-closure forces the third projection to be nonzero.
            assert not bits[1] or bits[2], (rows, bits, "closed bit pattern")
        closed_count += int(closed)

        # Compute the dual directly from the original ring-valued pairing.
        # Basis rows suffice by additivity in the left slot; the coordinate
        # dual comparison below independently checks the resulting subspace.
        dual = frozenset(
            y for y in AMBIENT
            if all(pairing_vanishes(c, y) for c in rows)
        )
        dual_rows = rref(dual)
        assert dual == span(dual_rows)
        assert len(dual_rows) == 3 - delta, (rows, bits, dual_rows, delta)
        assert dual == coordinate_dual(bits), (rows, bits, "coordinate dual")

        hull = code & dual
        assert hull == frozenset({ZERO_VECTOR}) or hull == V_SET, (
            rows, bits, "hull dichotomy")
        if closed:
            expected_hull = V_SET if rows in nonzero_hull_forms else frozenset({ZERO_VECTOR})
            assert hull == expected_hull, (rows, "closed-code hull")

    assert closed_count == 6, closed_count
    expected_bit_counts = {
        (0, 0, 0): 1, (1, 0, 0): 1, (0, 0, 1): 1,
        (1, 0, 1): 9, (0, 1, 0): 1, (0, 1, 1): 9,
        (1, 1, 0): 9, (1, 1, 1): 153,
    }
    assert bit_counts == expected_bit_counts, bit_counts
    print("F9_N1_INDEPENDENT: 184 subspaces; 6 R-closed; 178 non-closed")
    print("F9_N1_INDEPENDENT: bit patterns=%d; direct RC, dual, and hull checks PASS"
          % len(bit_counts))
    print("F9_N1_INDEPENDENT: bit counts=%s" % sorted(bit_counts.items()))
    print("F9_N1_INDEPENDENT: closed bit patterns=%s; RC closure PASS"
          % sorted(closed_bit_patterns))
    print("PHASE6_INDEPENDENT_F9_CHECK=PASS")


if __name__ == "__main__":
    main()

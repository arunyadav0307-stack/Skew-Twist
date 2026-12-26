#!/usr/bin/env python3
"""Targeted Phase 5 checks for the Regime-A R-closure strengthening.

This is not a census.  It tests the six R-closed coordinate forms and seven
selected non-closed lines/planes in each of three small settings.  The R-span
is computed directly from the three profile operators, independently of the
Phase 4 structural enumeration.  The n=1 dual and hull computations are also
cross-checked by ambient-vector enumeration.
"""

import importlib.util
from itertools import product
from pathlib import Path


# Reuse only the exact finite-field and linear-algebra routines, not any Phase 4
# overlap classification or enumeration.
_spec = importlib.util.spec_from_file_location(
    "phase4_overlap_check",
    Path(__file__).resolve().parents[1] / "phase4" / "phase4_overlap_check.py",
)
p4 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(p4)


def make_rows(basis, S, F, n):
    """An F-basis of the S-span of the supplied S-block vectors."""
    raw = [p4.profile(p4.vsmul(s, b, S), S)
           for b in basis for s in S.basis]
    return p4.rref(raw, 3 * n, F)[0]


def op(b, k, S):
    """P1, P2, N on an S-block vector."""
    z = S.zero
    if k == 0:
        return (b[0], z, z)
    if k == 1:
        return (z, b[1], b[2])
    return (z, z, b[1])


def profile_op(row, k, n, F):
    """The same operators after profile decoding."""
    z = (F.zero,) * n
    if k == 0:
        return row[:n] + z + z
    if k == 1:
        return z + row[n:2 * n] + row[2 * n:]
    return z + z + row[n:2 * n]


def brute_n1(Crows, dm, hm, F):
    """Independent ambient-vector check of the manuscript dual and hull."""
    ambient = list(product(F.elements, repeat=3))
    zero3 = (F.zero,) * 3
    Cset = p4.span_F(Crows, 3, F)
    dm_set = {y for y in ambient
              if all(p4.ours_forms(c, y, F, 1) == zero3 for c in Crows)}
    assert dm_set == p4.span_F(dm, 3, F)
    assert (Cset & dm_set) == p4.span_F(hm, 3, F)


def check_field(S, F, n, label):
    z, o = S.zero, S.one
    e1, e2, e3 = (o, z, z), (z, o, z), (z, z, o)
    closed_bases = [
        [], [e1], [e3], [e1, e3], [e2, e3], [e1, e2, e3],
    ]
    # Six closed forms plus seven suspicious non-closed lines/planes.  Together
    # these cover all eight projection-bit patterns.
    cases = [
        ("zero", []), ("e1", [e1]), ("e3", [e3]),
        ("e1+e3", [e1, e3]), ("e2+e3", [e2, e3]),
        ("full", [e1, e2, e3]),
        ("e2", [e2]), ("line13", [(o, z, o)]),
        ("line23", [(z, o, o)]), ("line12", [(o, o, z)]),
        ("line123", [(o, o, o)]), ("plane12", [e1, e2]),
        ("plane123line", [(o, o, z), e3]),
    ]
    six_rows = [make_rows(b, S, F, n) for b in closed_bases]
    Vrows = p4.standard_basis(3 * n, F)[2 * n:]
    bit_patterns = set()
    closed_count = 0
    for name, basis in cases:
        Crows = make_rows(basis, S, F, n)
        assert len(Crows) % n == 0
        r = len(Crows) // n
        bits = p4.predicted_dual(Crows, F, n)[1]
        bit_patterns.add(tuple(int(x) for x in bits))
        a, b, c0 = (int(x) for x in bits)
        delta = a + b + int(bool(b or c0))

        # Direct R-span computation: R has F-basis (1|0),(0|1),(0|v),
        # whose profile operators are P1,P2,N.  Taking the S-span is valid
        # because these operators are S-linear.
        generators = [op(b, k, S) for b in basis for k in range(3)]
        RCrows = make_rows(generators, S, F, n)
        assert len(RCrows) % n == 0
        assert len(RCrows) // n == delta, (label, name, "RC dimension")
        assert all(p4.in_span(RCrows, row, 3 * n, F) for row in Crows)
        assert all(
            p4.in_span(RCrows, profile_op(row, k, n, F), 3 * n, F)
            for row in RCrows for k in range(3)
        ), (label, name, "RC is not R-closed")

        closed = Crows == RCrows
        assert closed == (r == delta), (label, name, "closure criterion")
        assert closed == any(Crows == rows for rows in six_rows), (
            label, name, "six-form classification")
        closed_count += int(closed)

        predicted, _ = p4.predicted_dual(Crows, F, n)
        dm, _ = p4.duals(Crows, F, n)
        assert p4.rref(dm, 3 * n, F)[0] == p4.rref(predicted, 3 * n, F)[0], (
            label, name, "coordinate dual")
        assert len(dm) == (3 - delta) * n, (label, name, "dual dimension")
        hm = p4.intersection(Crows, dm, 3 * n, F)
        assert not hm or p4.rref(hm, 3 * n, F)[0] == p4.rref(Vrows, 3 * n, F)[0]
        if closed:
            expected_V = name in {"e3", "e1+e3"}
            assert bool(hm) == expected_V, (label, name, "closed hull")
        if n == 1:
            brute_n1(Crows, dm, hm, F)

    assert len(bit_patterns) == 8, (label, bit_patterns)
    assert closed_count == 6, (label, closed_count)
    print("%s: 13 targeted cases, 6 R-closed, 7 non-closed, "
          "8 bit patterns, PASS" % label)


def exhaustive_f9_n1():
    """Check every F9-subspace of F9^3 (184 spaces, not a code census)."""
    F = p4.f9_field()
    N = 3
    # Since n=1 and S=F, the S-subspaces are precisely the F-subspaces.
    # Adding ambient vectors to all known spaces generates every subspace;
    # RREF makes the set canonical and avoids enumerating codeword lists.
    spaces = {(): []}
    for vector in product(F.elements, repeat=N):
        for rows in list(spaces.values()):
            new = tuple(p4.rref(list(rows) + [vector], N, F)[0])
            if new not in spaces:
                spaces[new] = list(new)
    assert len(spaces) == 184, len(spaces)

    closed_forms = [
        [], [(F.one, F.zero, F.zero)], [(F.zero, F.zero, F.one)],
        [(F.one, F.zero, F.zero), (F.zero, F.zero, F.one)],
        [(F.zero, F.one, F.zero), (F.zero, F.zero, F.one)],
        [(F.one, F.zero, F.zero), (F.zero, F.one, F.zero),
         (F.zero, F.zero, F.one)],
    ]
    closed_forms = {
        tuple(p4.rref(rows, N, F)[0]) for rows in closed_forms
    }
    Vrows = p4.standard_basis(N, F)[2:]
    nonclosed = 0
    for rows in spaces.values():
        bits = p4.predicted_dual(rows, F, 1)[1]
        a, b, c0 = (int(x) for x in bits)
        delta = a + b + int(bool(b or c0))
        raw = [profile_op(row, k, 1, F)
               for row in rows for k in range(3)]
        RCrows = p4.rref(raw, N, F)[0]
        assert len(RCrows) == delta, (rows, RCrows, delta)
        closed = tuple(rows) == tuple(RCrows)
        assert closed == (len(rows) == delta), (rows, "closure criterion")
        assert closed == (tuple(rows) in closed_forms), (rows, "six forms")
        nonclosed += int(not closed)

        predicted, _ = p4.predicted_dual(rows, F, 1)
        dm, _ = p4.duals(rows, F, 1)
        assert p4.rref(dm, N, F)[0] == p4.rref(predicted, N, F)[0]
        assert len(dm) == 3 - delta
        hm = p4.intersection(rows, dm, N, F)
        assert not hm or p4.rref(hm, N, F)[0] == p4.rref(Vrows, N, F)[0]
        if closed:
            expected_V = tuple(rows) in {
                tuple(p4.rref(list(form), N, F)[0])
                for form in [[(F.zero, F.zero, F.one)],
                             [(F.one, F.zero, F.zero),
                              (F.zero, F.zero, F.one)]]
            }
            assert bool(hm) == expected_V, (rows, "closed hull")
    assert nonclosed == 178, nonclosed
    print("F9_n1_exhaustive: 184 subspaces, 6 R-closed, "
          "178 non-closed, PASS")


def main():
    F9 = p4.f9_field()
    F16 = p4.f16_field()
    for F in (F9, F16):
        assert all(F.mul(x, F.inv(x)) == F.one for x in F.elements if x != 0)
    check_field(F9, F9, 1, "F9_n1_kappa1")
    check_field(F16, F16, 1, "F16_n1_kappa1_sigma2_not_id")
    S81 = p4.extension_field(F9, 4)
    assert all(S81.mul(x, S81.inv(x)) == S81.one
               for x in S81.elements if x != 0)
    check_field(S81, F9, 2, "F81_n2_lambda4_kappa1")
    exhaustive_f9_n1()
    print("PHASE5_REGIME_A_CLOSURE_CHECK=PASS")


if __name__ == "__main__":
    main()

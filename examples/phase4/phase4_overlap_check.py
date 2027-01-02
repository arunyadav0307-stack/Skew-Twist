#!/usr/bin/env python3
"""Bounded Phase 4 overlap checks, using only the Python standard library.

The natural overlap considered here is

    R = D = F[v]/(v^2),  check(R) = F,  e = 2,  s = 1,  gamma = v,
    a = b = n,

with the Jose--Sharma blocks swapped relative to the manuscript profile
order (a | d0 | d1).  The JS pairing then expands as

    phi2(x,y) + v (phi1(x,y) + phi3(x,y)),

whereas the manuscript pairing is

    (phi1(x,y), phi2(x,y) + v phi3(x,y)).

The JS dual also puts its candidate in the left slot, while the manuscript
puts the code in the left slot.  These are different dual tests.

The finite samples are exact checks on the stated structural overlap class,
not universal proofs and not novelty proofs.  In particular, the old F4,
n=2 sample is deliberately not used: in characteristic 2, x^2-lambda is
not irreducible over F4.
"""

from itertools import product


class Field:
    """A small finite field with an optional Frobenius automorphism."""

    def __init__(self, elements, add, mul, neg, inv, sigma=None,
                 decode=None, basis=None, n=1, base_q=None, name=""):
        self.elements = tuple(elements)
        self.q = len(self.elements)
        self.base_q = self.q if base_q is None else base_q
        self.zero = 0
        self.one = 1
        self.add = add
        self.mul = mul
        self.neg = neg
        self.inv = inv
        self.sigma = sigma
        self.decode = decode or (lambda x: (x,))
        self.basis = basis or (1,)
        self.n = n
        self.name = name

    def siginv(self, x):
        if self.sigma is None:
            raise ValueError("no Frobenius map on this field")
        for y in self.elements:
            if self.sigma(y) == x:
                return y
        raise ValueError("Frobenius map is not bijective")


def f9_field():
    # F9 = F3[t]/(t^2+1), with a+b*t encoded as a+3*b.
    def add(x, y):
        return ((x % 3 + y % 3) % 3) + 3 * (((x // 3) + (y // 3)) % 3)

    def mul(x, y):
        a, b = x % 3, x // 3
        c, d = y % 3, y // 3
        return ((a * c - b * d) % 3) + 3 * ((a * d + b * c) % 3)

    def neg(x):
        return ((-x) % 3) + 3 * ((-(x // 3)) % 3)

    def inv(x):
        for y in range(1, 9):
            if mul(x, y) == 1:
                return y
        raise ZeroDivisionError(x)

    def power(x, n):
        z = 1
        while n:
            if n & 1:
                z = mul(z, x)
            x = mul(x, x)
            n //= 2
        return z

    return Field(range(9), add, mul, neg, inv, lambda x: power(x, 3),
                 name="F9")


def f16_field():
    # F16 = F2[z]/(z^4+z+1), with polynomial coefficients as bits.
    modulus = 0b10011

    def mul(x, y):
        r = 0
        for i in range(4):
            if (y >> i) & 1:
                r ^= x << i
        for i in range(7, 3, -1):
            if (r >> i) & 1:
                r ^= modulus << (i - 4)
        return r & 15

    def inv(x):
        for y in range(1, 16):
            if mul(x, y) == 1:
                return y
        raise ZeroDivisionError(x)

    return Field(range(16), lambda x, y: x ^ y, mul, lambda x: x, inv,
                 lambda x: mul(x, x), name="F16")


def extension_field(F, lam):
    """Return S=F[X]/(X^2-lam), encoded a+q*b for a+b*X."""
    q = F.q
    assert all(F.add(F.mul(x, x), F.neg(lam)) != 0 for x in F.elements), \
        "the quadratic modulus must be irreducible"

    def add(x, y):
        return F.add(x % q, y % q) + q * F.add(x // q, y // q)

    def mul(x, y):
        a, b = x % q, x // q
        c, d = y % q, y // q
        real = F.add(F.mul(a, c), F.mul(lam, F.mul(b, d)))
        imag = F.add(F.mul(a, d), F.mul(b, c))
        return real + q * imag

    def neg(x):
        return F.neg(x % q) + q * F.neg(x // q)

    def inv(x):
        for y in range(1, q * q):
            if mul(x, y) == 1:
                return y
        raise ZeroDivisionError(x)

    return Field(range(q * q), add, mul, neg, inv,
                 decode=lambda x: (x % q, x // q), basis=(1, q), n=2,
                 base_q=q, name="S=F%d[X]/(X^2-%d)" % (q, lam))


def vsmul(a, x, S):
    return tuple(S.mul(a, b) for b in x)


def span_F(basis, dim, F):
    """The F-linear span of rows, by incremental exact enumeration."""
    zero = (F.zero,) * dim
    out = {zero}
    for b in basis:
        out |= {tuple(F.add(v[i], F.mul(a, b[i])) for i in range(dim))
                for v in list(out) for a in F.elements}
    return frozenset(out)


def profile(v, S):
    return tuple(z for s in v for z in S.decode(s))


def n_map(p, n):
    # v-action after the JS block swap: (s1,s2,s3) -> (0,0,s2).
    return (0,) * (2 * n) + p[n:2 * n]


# ---------------------------------------------------------------------------
# Exact linear algebra over the base field F.


def rref(rows, ncols, F):
    R = [list(r) for r in rows if any(r)]
    pivots = []
    r = 0
    for c in range(ncols):
        p = next((i for i in range(r, len(R)) if R[i][c] != F.zero), None)
        if p is None:
            continue
        R[r], R[p] = R[p], R[r]
        iv = F.inv(R[r][c])
        R[r] = [F.mul(v, iv) for v in R[r]]
        for i in range(len(R)):
            if i != r and R[i][c] != F.zero:
                a = R[i][c]
                R[i] = [F.add(R[i][j], F.neg(F.mul(a, R[r][j])))
                        for j in range(ncols)]
        pivots.append(c)
        r += 1
        if r == len(R):
            break
    return [tuple(row) for row in R[:r]], pivots


def nullspace(equations, ncols, F):
    R, pivots = rref(equations, ncols, F)
    pivot_set = set(pivots)
    out = []
    for free in range(ncols):
        if free in pivot_set:
            continue
        v = [F.zero] * ncols
        v[free] = F.one
        for i, p in enumerate(pivots):
            v[p] = F.neg(R[i][free])
        out.append(tuple(v))
    return out


def intersection(A, B, ncols, F):
    """A basis for the intersection of two row spaces."""
    A = rref(A, ncols, F)[0]
    B = rref(B, ncols, F)[0]
    if not A or not B:
        return []
    # a*A-b*B=0, with unknown coefficient vector (a,b).
    equations = [tuple([A[i][j] for i in range(len(A))] +
                       [F.neg(B[l][j]) for l in range(len(B))])
                 for j in range(ncols)]
    solutions = nullspace(equations, len(A) + len(B), F)
    out = []
    for solution in solutions:
        a = solution[:len(A)]
        v = [F.zero] * ncols
        for i, ai in enumerate(a):
            if ai != F.zero:
                for j in range(ncols):
                    v[j] = F.add(v[j], F.mul(ai, A[i][j]))
        out.append(tuple(v))
    return rref(out, ncols, F)[0]


def in_span(rows, v, ncols, F):
    return rref(list(rows) + [list(v)], ncols, F)[0] == rref(rows, ncols, F)[0]


# ---------------------------------------------------------------------------
# The two pairings in profile coordinates.


def dot(u, w, F):
    z = F.zero
    for a, b in zip(u, w):
        z = F.add(z, F.mul(a, F.sigma(b)))
    return z


def ours_forms(x, y, F, n):
    # Manuscript: (phi1, phi2+v*phi3), with code in the left slot.
    A = dot(x[:n], y[:n], F)
    B = dot(x[n:2 * n], y[n:2 * n], F)
    C = F.add(dot(x[n:2 * n], y[2 * n:], F),
              dot(x[2 * n:], y[n:2 * n], F))
    return A, B, C


def js_forms(x, y, F, n):
    # JS after block swap: phi2(x,y)+v*(phi1(x,y)+phi3(x,y)).
    A, B, C = ours_forms(x, y, F, n)
    return B, F.add(A, C)


def standard_basis(ncols, F):
    return [tuple(F.one if j == e else F.zero for j in range(ncols))
            for e in range(ncols)]


def duals(Crows, F, n):
    """Return bases for the manuscript and JS duals.

    For the manuscript equations, z=y^sigma makes them linear; since
    sigma is bijective, applying sigma^{-1} to a kernel basis gives the
    dual in the original y-coordinates.  The JS equations are already
    linear in its left-slot candidate y.
    """
    N = 3 * n
    std = standard_basis(N, F)
    equations = []
    for c in Crows:
        for i in range(3):
            equations.append(tuple(ours_forms(c, e, F, n)[i] for e in std))
    z_basis = nullspace(equations, N, F)
    manuscript = [tuple(F.siginv(z) for z in row) for row in z_basis]

    js_equations = []
    for c in Crows:
        for i in range(2):
            js_equations.append(tuple(js_forms(e, c, F, n)[i] for e in std))
    js = nullspace(js_equations, N, F)
    return rref(manuscript, N, F)[0], rref(js, N, F)[0]


def predicted_dual(Crows, F, n):
    a = any(any(row[j] != F.zero for j in range(0, n)) for row in Crows)
    b = any(any(row[j] != F.zero for j in range(n, 2 * n)) for row in Crows)
    c0 = any(any(row[j] != F.zero for j in range(2 * n, 3 * n))
             for row in Crows)
    free = []
    if not a:
        free.extend(range(0, n))
    if not (b or c0):
        free.extend(range(n, 2 * n))
    if not b:
        free.extend(range(2 * n, 3 * n))
    rows = [tuple(F.one if j == e else F.zero for j in range(3 * n))
            for e in free]
    return rows, (a, b, c0)


def structural_cases(S):
    """All S-subspaces of S^3 invariant under N(s1,s2,s3)=(0,0,s2).

    If the second projection is zero, these are the subspaces of
    S*e1+S*e3.  Otherwise N(C)=S*e3, so e3 is in C and the remaining
    two-block part is either a line with nonzero second coordinate or
    all of S^2.  Since S is a field, this is a complete classification.
    """
    z, o = S.zero, S.one
    yield "zero", ()
    for t in S.elements:
        yield "I line (1,0,%s)" % t, ((o, z, t),)
    yield "I line e3", ((z, z, o),)
    yield "I full plane", ((o, z, z), (z, z, o))
    for t in S.elements:
        yield "II line (%s,1,0)+e3" % t, ((t, o, z), (z, z, o))
    yield "II full S^3", ((o, z, z), (z, o, z), (z, z, o))


def brute_force_n1(Crows, dm, dj, hm, hj, F):
    """Independent ambient-vector check for the n=1 samples."""
    N = 3
    ambient = list(product(F.elements, repeat=N))
    zero3 = (F.zero,) * 3
    zero2 = (F.zero,) * 2
    Cset = span_F(Crows, N, F)
    dm_set = {y for y in ambient
              if all(ours_forms(c, y, F, 1) == zero3 for c in Crows)}
    dj_set = {y for y in ambient
              if all(js_forms(y, c, F, 1) == zero2 for c in Crows)}
    assert dm_set == span_F(dm, N, F)
    assert dj_set == span_F(dj, N, F)
    assert (Cset & dm_set) == span_F(hm, N, F)
    assert (Cset & dj_set) == span_F(hj, N, F)


def explicit_f9(F):
    n = 1
    g = (1, 0, 1)  # manuscript profile of (1 | v)
    Crows = [g]
    Cset = span_F(Crows, 3, F)
    ambient = list(product(F.elements, repeat=3))
    zero3 = (F.zero,) * 3
    zero2 = (F.zero,) * 2
    dm = {y for y in ambient if ours_forms(g, y, F, n) == zero3}
    dj = {y for y in ambient if js_forms(y, g, F, n) == zero2}
    hm, hj = Cset & dm, Cset & dj
    assert len(dm) == 9 and len(dj) == 81
    assert len(hm) == 1 and len(hj) == 1
    # This vector is in the JS dual but not in the manuscript dual.
    witness = (1, 2, 0)
    assert witness in dj and witness not in dm
    print("EXPLICIT_F9: manuscript_dual=%d JS_dual=%d "
          "manuscript_hull=%d JS_hull=%d; witness=(1,2,0)" %
          (len(dm), len(dj), len(hm), len(hj)))


def bounded_sample(S, F, n, label, expected_cases, expected_pairs,
                   brute=False):
    count = 0
    differences = []
    hull_pairs = {}
    N = 3 * n
    Vrows = standard_basis(N, F)[2 * n:]
    for name, basis in structural_cases(S):
        raw_rows = [profile(vsmul(s, b, S), S)
                    for b in basis for s in S.basis]
        Crows = rref(raw_rows, N, F)[0]
        # N-closure on an F-basis implies closure on the whole F-span;
        # together with F-scalar closure this is the JS D-submodule test.
        assert all(in_span(Crows, n_map(row, n), N, F) for row in Crows), name
        dm, dj = duals(Crows, F, n)
        predicted, bits = predicted_dual(Crows, F, n)
        assert rref(dm, N, F)[0] == rref(predicted, N, F)[0], (name, bits)
        hm = intersection(Crows, dm, N, F)
        hj = intersection(Crows, dj, N, F)
        # Check the manuscript Regime-A dichotomy and its biconditional.
        h_is_zero = not hm
        h_is_V = rref(hm, N, F)[0] == rref(Vrows, N, F)[0]
        assert h_is_zero or h_is_V, name
        C_is_A0xV = (all(all(row[j] == F.zero for j in range(n, 2 * n))
                         for row in Crows) and
                     all(in_span(Crows, row, N, F) for row in Vrows))
        assert h_is_V == C_is_A0xV, name
        sm = F.q ** len(hm)
        sj = F.q ** len(hj)
        hull_pairs[(sm, sj)] = hull_pairs.get((sm, sj), 0) + 1
        if (sm == 1) != (sj == 1):
            differences.append((name, sm, sj))
        if brute:
            assert n == 1
            brute_force_n1(Crows, dm, dj, hm, hj, F)
        count += 1
    assert count == expected_cases, (count, expected_cases)
    assert hull_pairs == expected_pairs, (hull_pairs, expected_pairs)
    assert not differences, differences
    print("%s: cases=%d LCD_status_differences=0 hull_size_pairs=%s" %
          (label, count, sorted(hull_pairs.items())))


def main():
    F9 = f9_field()
    F16 = f16_field()
    for F in (F9, F16):
        assert all(F.mul(x, F.inv(x)) == F.one for x in F.elements if x != 0)
    assert any(F9.sigma(x) != x for x in F9.elements)
    assert all(F9.sigma(F9.sigma(x)) == x for x in F9.elements)
    assert any(F16.sigma(x) != x for x in F16.elements)
    assert any(F16.sigma(F16.sigma(x)) != x for x in F16.elements)
    assert all(F16.sigma(F16.sigma(F16.sigma(F16.sigma(x)))) == x
               for x in F16.elements)
    print("FIELD_CHECKS: F9 sigma^2=id; F16 sigma^2!=id (sigma has order 4)")

    explicit_f9(F9)
    bounded_sample(F9, F9, 1, "OVERLAP_F9_n1",
                   22, {(1, 1): 20, (9, 9): 2}, brute=True)
    bounded_sample(F16, F16, 1, "OVERLAP_F16_n1_sigma2_not_id",
                   36, {(1, 1): 34, (16, 16): 2}, brute=True)

    # A valid nontrivial Regime-A extension sample: x^2-4 is irreducible
    # over F9, so S=F81 is a field.  This is the linear-algebra route; the
    # n=1 samples additionally use the independent brute-force route above.
    S81 = extension_field(F9, 4)
    assert all(S81.mul(x, S81.inv(x)) == S81.one
               for x in S81.elements if x != 0)
    bounded_sample(S81, F9, 2, "OVERLAP_F81_n2_lambda4",
                   166, {(1, 1): 164, (81, 81): 2})
    print("PHASE4_OVERLAP_CHECK=PASS")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Phase 7 supporting checks for Regime-A left/right slot symmetry.

This file is deliberately self-contained: it does not import the Phase 4, 5,
or 6 checkers.  Finite-field arithmetic and linear algebra are implemented
here with the Python standard library.  The computations are supporting
evidence for the proof in PHASE7_NEW_MATHEMATICAL_RESULT.md, not a proof of
the universal statement.

The exhaustive checks are over all S-subspaces of S^3 in the displayed small
settings.  The F27 check is a deterministic small-entry sample, not an
exhaustive census.  The final F8 example is a direct Regime-C counterexample
to extending slot symmetry outside Regime A.
"""

from itertools import product


class PolyField:
    """A prime-power field represented by polynomial coefficients.

    An integer encodes the coefficient tuple in little-endian base p.  The
    modulus is monic and is supplied in the same coefficient order.
    """

    def __init__(self, name, p, modulus, kappa=1):
        self.name = name
        self.p = p
        self.modulus = tuple(modulus)
        self.m = len(self.modulus) - 1
        assert self.modulus[-1] == 1
        self.q = p ** self.m
        self.elements = tuple(range(self.q))
        self.zero = 0
        self.one = 1
        self.n = 1
        self.basis = (1,)
        self.base_q = self.q
        self.kappa = kappa
        self._add_table = [[self._raw_add(x, y) for y in self.elements]
                           for x in self.elements]
        self._neg_table = [self._raw_neg(x) for x in self.elements]
        self._mul_table = [[self._raw_mul(x, y) for y in self.elements]
                           for x in self.elements]
        self._sigma_table = [self._raw_power(x, p ** kappa)
                             for x in self.elements]
        self._inv_table = [0] * self.q
        for x in self.elements[1:]:
            self._inv_table[x] = next(
                y for y in self.elements[1:] if self._raw_mul(x, y) == 1
            )

    def _digits(self, x):
        out = []
        for _ in range(self.m):
            out.append(x % self.p)
            x //= self.p
        return out

    def _encode(self, digits):
        x = 0
        for a in reversed(digits):
            x = self.p * x + a
        return x

    def _raw_add(self, x, y):
        a, b = self._digits(x), self._digits(y)
        return self._encode([(u + v) % self.p for u, v in zip(a, b)])

    def _raw_neg(self, x):
        return self._encode([(-a) % self.p for a in self._digits(x)])

    def _raw_mul(self, x, y):
        a, b = self._digits(x), self._digits(y)
        raw = [0] * (2 * self.m - 1)
        for i, u in enumerate(a):
            for j, v in enumerate(b):
                raw[i + j] = (raw[i + j] + u * v) % self.p
        # Eliminate high terms using the monic modulus.
        for d in range(2 * self.m - 2, self.m - 1, -1):
            coeff = raw[d] % self.p
            if coeff:
                for i in range(self.m + 1):
                    raw[d - self.m + i] = (
                        raw[d - self.m + i] - coeff * self.modulus[i]
                    ) % self.p
        return self._encode(raw[:self.m])

    def _raw_power(self, x, exponent):
        out = self.one
        while exponent:
            if exponent & 1:
                out = self._raw_mul(out, x)
            x = self._raw_mul(x, x)
            exponent //= 2
        return out

    def add(self, x, y):
        return self._add_table[x][y]

    def neg(self, x):
        return self._neg_table[x]

    def sub(self, x, y):
        return self.add(x, self.neg(y))

    def mul(self, x, y):
        return self._mul_table[x][y]

    def inv(self, x):
        if x == 0:
            raise ZeroDivisionError(x)
        return self._inv_table[x]

    def sigma(self, x):
        return self._sigma_table[x]

    def siginv(self, x):
        return next(y for y in self.elements if self.sigma(y) == x)

    def decode(self, x):
        return (x,)


class QuadraticField:
    """S=F[X]/(X^2-lambda), with S-elements encoded as a+q*b."""

    def __init__(self, base, lam, name):
        self.base = base
        self.lam = lam
        self.q = base.q
        self.elements = tuple(range(self.q * self.q))
        self.zero = 0
        self.one = 1
        self.n = 2
        self.basis = (1, self.q)
        self.base_q = self.q
        self.name = name
        assert all(base.add(base.mul(x, x), base.neg(lam)) != 0
                   for x in base.elements), "quadratic modulus is reducible"
        self._inv_cache = {}

    def decode(self, x):
        return (x % self.q, x // self.q)

    def add(self, x, y):
        return (self.base.add(x % self.q, y % self.q)
                + self.q * self.base.add(x // self.q, y // self.q))

    def neg(self, x):
        return (self.base.neg(x % self.q)
                + self.q * self.base.neg(x // self.q))

    def sub(self, x, y):
        return self.add(x, self.neg(y))

    def mul(self, x, y):
        a, b = x % self.q, x // self.q
        c, d = y % self.q, y // self.q
        real = self.base.add(
            self.base.mul(a, c), self.base.mul(self.lam, self.base.mul(b, d))
        )
        imag = self.base.add(
            self.base.mul(a, d), self.base.mul(b, c)
        )
        return real + self.q * imag

    def inv(self, x):
        if x == 0:
            raise ZeroDivisionError(x)
        if x in self._inv_cache:
            return self._inv_cache[x]
        a, b = x % self.q, x // self.q
        norm = self.base.sub(
            self.base.mul(a, a), self.base.mul(self.lam, self.base.mul(b, b))
        )
        assert norm != 0
        ni = self.base.inv(norm)
        out = (self.base.mul(a, ni)
               + self.q * self.base.mul(self.base.neg(b), ni))
        assert self.mul(x, out) == 1
        self._inv_cache[x] = out
        return out


def canonical(rows, ncols, F):
    """RREF row-space canonical form over an arbitrary field object."""
    R = [list(row) for row in rows if any(v != F.zero for v in row)]
    pivots = []
    r = 0
    for c in range(ncols):
        pivot = next((i for i in range(r, len(R)) if R[i][c] != F.zero), None)
        if pivot is None:
            continue
        R[r], R[pivot] = R[pivot], R[r]
        iv = F.inv(R[r][c])
        R[r] = [F.mul(v, iv) for v in R[r]]
        for i in range(len(R)):
            if i != r and R[i][c] != F.zero:
                a = R[i][c]
                R[i] = [F.sub(R[i][j], F.mul(a, R[r][j]))
                        for j in range(ncols)]
        pivots.append(c)
        r += 1
        if r == len(R):
            break
    return tuple(tuple(row) for row in R[:r])


def nullspace(equations, ncols, F):
    """An exact nullspace basis from the RREF of the equation rows."""
    R = [list(row) for row in equations if any(v != F.zero for v in row)]
    pivots = []
    r = 0
    for c in range(ncols):
        pivot = next((i for i in range(r, len(R)) if R[i][c] != F.zero), None)
        if pivot is None:
            continue
        R[r], R[pivot] = R[pivot], R[r]
        iv = F.inv(R[r][c])
        R[r] = [F.mul(v, iv) for v in R[r]]
        for i in range(len(R)):
            if i != r and R[i][c] != F.zero:
                a = R[i][c]
                R[i] = [F.sub(R[i][j], F.mul(a, R[r][j]))
                        for j in range(ncols)]
        pivots.append(c)
        r += 1
        if r == len(R):
            break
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
    """Basis for the intersection of two row spaces."""
    A = canonical(A, ncols, F)
    B = canonical(B, ncols, F)
    if not A or not B:
        return ()
    equations = [
        tuple([A[i][j] for i in range(len(A))]
              + [F.neg(B[l][j]) for l in range(len(B))])
        for j in range(ncols)
    ]
    out = []
    for solution in nullspace(equations, len(A) + len(B), F):
        v = [F.zero] * ncols
        for i, ai in enumerate(solution[:len(A)]):
            if ai != F.zero:
                for j in range(ncols):
                    v[j] = F.add(v[j], F.mul(ai, A[i][j]))
        out.append(tuple(v))
    return canonical(out, ncols, F)


def span_F(basis, dim, F):
    """Exact F-span by incremental enumeration (used for small direct checks)."""
    out = {(F.zero,) * dim}
    for b in basis:
        out |= {
            tuple(F.add(v[i], F.mul(a, b[i])) for i in range(dim))
            for v in list(out) for a in F.elements
        }
    return frozenset(out)


def dot(u, w, F):
    out = F.zero
    for a, b in zip(u, w):
        out = F.add(out, F.mul(a, F.sigma(b)))
    return out


def forms(x, y, F, n):
    """The manuscript's (phi_1,phi_2,phi_3), directly from coordinates."""
    a = dot(x[:n], y[:n], F)
    b = dot(x[n:2 * n], y[n:2 * n], F)
    c = F.add(dot(x[n:2 * n], y[2 * n:], F),
              dot(x[2 * n:], y[n:2 * n], F))
    return a, b, c


def standard_basis(ncols, F):
    return [tuple(F.one if j == e else F.zero for j in range(ncols))
            for e in range(ncols)]


def dual_bases(Crows, F, n):
    """Return (right dual, left dual) bases, with explicit slot conventions.

    For the right dual, z=y^sigma makes the equations linear; a kernel basis
    in z is transported back by sigma^{-1}.  For the left dual, the candidate
    y is already in the linear left slot, so no such transport is applied.
    """
    N = 3 * n
    std = standard_basis(N, F)
    right_equations = []
    left_equations = []
    for c in Crows:
        for i in range(3):
            right_equations.append(
                tuple(forms(c, e, F, n)[i] for e in std)
            )
            left_equations.append(
                tuple(forms(e, c, F, n)[i] for e in std)
            )
    z_basis = nullspace(right_equations, N, F)
    right = [tuple(F.siginv(v) for v in row) for row in z_basis]
    left = nullspace(left_equations, N, F)
    return canonical(right, N, F), canonical(left, N, F)


def predicted_dual(Crows, F, n):
    """Coordinate dual predicted by the three projection bits."""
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
    return rows, (int(a), int(b), int(c0))


def vsmul(a, x, S):
    return tuple(S.mul(a, b) for b in x)


def profile(v, S):
    return tuple(z for s in v for z in S.decode(s))


def rows_for_srows(srows, S, F):
    """Convert an S-row space to an F-basis of its profile image."""
    n = S.n
    raw = [profile(vsmul(s, b, S), S) for b in srows for s in S.basis]
    return canonical(raw, 3 * n, F)


def subspaces_with_entries(S, values):
    """Generate RREF row spaces of S^3 with free entries in values.

    With values=S.elements this is every S-subspace of S^3.  The pivot
    patterns are enumerated directly, avoiding a brute-force ambient census.
    """
    z, o = S.zero, S.one
    values = tuple(values)
    yield ()
    for a in values:
        for b in values:
            yield ((o, a, b),)
    for a in values:
        yield ((z, o, a),)
    yield ((z, z, o),)
    for a in values:
        for b in values:
            yield ((o, z, a), (z, o, b))
    for a in values:
        yield ((o, a, z), (z, z, o))
    yield ((z, o, z), (z, z, o))
    yield ((o, z, z), (z, o, z), (z, z, o))


def check_case(Crows, S, F, n, label, ambient=None):
    """Check both duals, the coordinate formula, and both hulls for one code."""
    N = 3 * n
    Crows = canonical(Crows, N, F)
    right, left = dual_bases(Crows, F, n)
    predicted, bits = predicted_dual(Crows, F, n)
    assert canonical(right, N, F) == canonical(predicted, N, F), label
    assert canonical(left, N, F) == canonical(predicted, N, F), label
    assert canonical(right, N, F) == canonical(left, N, F), label
    zero3 = (F.zero,) * 3
    # Directly check the defining membership of every returned basis vector.
    assert all(forms(c, y, F, n) == zero3 for c in Crows for y in right), label
    assert all(forms(y, c, F, n) == zero3 for c in Crows for y in left), label
    hr = intersection(Crows, right, N, F)
    hl = intersection(Crows, left, N, F)
    assert hr == hl, label
    if ambient is not None:
        # Independent ambient-vector enumeration for length one.
        Cset = span_F(Crows, N, F)
        drset = {y for y in ambient
                 if all(forms(c, y, F, n) == zero3 for c in Crows)}
        dlset = {y for y in ambient
                 if all(forms(y, c, F, n) == zero3 for c in Crows)}
        assert drset == span_F(right, N, F), label
        assert dlset == span_F(left, N, F), label
        assert (Cset & drset) == span_F(hr, N, F), label
        assert (Cset & dlset) == span_F(hl, N, F), label
    return bits, len(hr)


def check_exhaustive(S, F, n, label, brute=False):
    """Check every S-subspace of S^3 in a small setting."""
    N = 3 * n
    ambient = list(product(F.elements, repeat=N)) if brute else None
    seen = set()
    patterns = set()
    nonzero_hulls = 0
    for srows in subspaces_with_entries(S, S.elements):
        Crows = rows_for_srows(srows, S, F)
        key = canonical(Crows, N, F)
        if key in seen:
            continue
        seen.add(key)
        bits, hull_dim = check_case(Crows, S, F, n, label, ambient)
        patterns.add(bits)
        nonzero_hulls += int(hull_dim > 0)
    size = len(S.elements)
    expected = 2 * (size ** 2 + size + 1) + 2
    assert len(seen) == expected, (label, len(seen), expected)
    assert len(patterns) == 8, (label, patterns)
    suffix = ", ambient-vector cross-check" if brute else ""
    print("%s: %d S-subspaces, all 8 projection-bit patterns, "
          "%d nonzero hulls%s, PASS" %
          (label, len(seen), nonzero_hulls, suffix))


def check_targeted(S, F, n, label, probe):
    """Deterministic small-entry sample, including all projection-bit patterns."""
    N = 3 * n
    seen = set()
    patterns = set()
    for srows in subspaces_with_entries(S, probe):
        Crows = rows_for_srows(srows, S, F)
        key = canonical(Crows, N, F)
        if key in seen:
            continue
        seen.add(key)
        bits, _ = check_case(Crows, S, F, n, label)
        patterns.add(bits)
    assert len(patterns) == 8, (label, patterns)
    print("%s: %d deterministic small-entry S-subspaces, all 8 "
          "projection-bit patterns, PASS" % (label, len(seen)))


def shift(v, lam, F, n):
    """Blockwise lambda-constacyclic shift."""
    out = []
    for start in range(0, 3 * n, n):
        block = v[start:start + n]
        out.extend([F.mul(lam, block[-1])] + list(block[:-1]))
    return tuple(out)


def check_regime_C_counterexample():
    """Directly verify a lambda-QT Regime-C slot-asymmetry example."""
    F = PolyField("F8", 2, [1, 1, 0, 1], kappa=1)
    n = 2
    N = 3 * n
    # Polynomial-basis integer encoding: 1, x, x^2 have encodings 1,2,4.
    b1 = (0, 0, 1, 4, 0, 0)
    b2 = (0, 0, 0, 0, 1, 0)
    b3 = (0, 0, 0, 0, 0, 1)
    Crows = canonical([b1, b2, b3], N, F)
    Cset = span_F(Crows, N, F)
    assert len(Cset) == 512
    assert all(shift(c, 3, F, n) in Cset for c in Cset)
    zero3 = (F.zero,) * 3
    # Direct membership over all 512 codewords, not a Gram-matrix shortcut.
    hr = {x for x in Cset
          if all(forms(c, x, F, n) == zero3 for c in Crows)}
    hl = {x for x in Cset
          if all(forms(x, c, F, n) == zero3 for c in Crows)}
    xright = (0, 0, 0, 0, 1, 5)
    xleft = (0, 0, 0, 0, 1, 3)
    assert len(hr) == len(hl) == 8
    assert hr == span_F([xright], N, F)
    assert hl == span_F([xleft], N, F)
    assert hr != hl
    right, left = dual_bases(Crows, F, n)
    assert canonical(right, N, F) != canonical(left, N, F)
    assert forms(b1, xright, F, n) == zero3
    assert forms(xright, b1, F, n) == (0, 0, 2)
    print("F8_n2_lambda3_kappa1_RegimeC_counterexample: "
          "|C|=512, hull sizes 8/8, distinct hulls and duals, PASS")


def validate_field(F):
    for x in F.elements:
        if x != F.zero:
            assert F.mul(x, F.inv(x)) == F.one, (F.name, x)
        for y in F.elements:
            assert F.sigma(F.add(x, y)) == F.add(F.sigma(x), F.sigma(y))
            assert F.sigma(F.mul(x, y)) == F.mul(F.sigma(x), F.sigma(y))


def main():
    F9 = PolyField("F9", 3, [1, 0, 1], kappa=1)
    F16 = PolyField("F16", 2, [1, 1, 0, 0, 1], kappa=1)
    F27 = PolyField("F27", 3, [1, 2, 0, 1], kappa=1)
    for F in (F9, F16, F27):
        validate_field(F)
    assert F16.sigma(F16.sigma(2)) != 2
    assert any(F27.sigma(F27.sigma(x)) != x for x in F27.elements)

    # n=1: S=F, so these are exhaustive over all subspaces of F^3.
    check_exhaustive(F9, F9, 1, "F9_n1_exhaustive", brute=True)
    check_exhaustive(F16, F16, 1,
                     "F16_n1_exhaustive_sigma2_not_id", brute=True)

    # A quadratic extension gives a length-two Regime-A setting with S=F81.
    S81 = QuadraticField(F9, 4, "F81=F9[X]/(X^2-4)")
    check_exhaustive(S81, F9, 2, "F81_n2_exhaustive")

    # Non-involutory Frobenius at length two: choose a nonsquare lambda in F27.
    lam = next(x for x in F27.elements[1:]
               if all(F27.mul(y, y) != x for y in F27.elements))
    S729 = QuadraticField(F27, lam, "F729=F27[X]/(X^2-%d)" % lam)
    q = F27.q
    probe = (0, 1, 2, q, q + 1, 2 * q + 1)
    check_targeted(S729, F27, 2,
                   "F729_n2_lambda%d_kappa1_sigma2_not_id" % lam, probe)

    check_regime_C_counterexample()
    print("PHASE7_SLOT_SYMMETRY_CHECK=PASS")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
# verify_all.py — Phase 10 consolidated reproducibility script for Sections 2-4
# of the mixed-alphabet lambda-QT manuscript.
#
# Purpose
# -------
# Deterministically regenerate the finite values in the documented checks:
# classical pairing/hull computations, standard Euclidean EAQECC check-space
# parameters and exact distances, and the Phase 10 regression cases.  The
# script uses only the Python standard library:
#
#     python3 -B verify_all.py
#
# IMPORTANT — computation versus proof
# ------------------------------------
# These are COMPUTATIONAL CHECKS (exact finite computations).  A check can
# certify a printed number or verify an explicit object, but it NEVER proves a
# universal statement.  Universal statements rely on the proofs in the
# manuscript.  No random search is performed.  The exact dual enumerations are
# over at most 9^5 = 59049 vectors (a Euclidean dual of a length-6 code).
#
# Provenance
# ----------
# The finite-field arithmetic and classical linear-algebra routines are retained
# from the earlier audited Phase 2C implementation.  Phase 10 adds separate
# Euclidean dual, Gram, hull, and distance routines; omega_dual/dQ_exact remain
# only for classical Omega comparisons and the explicit old-rule regression.
# This script is not a substitute for the mathematical proofs.
#
# Exit code 0 iff every check passes.

import itertools
import sys

# ----------------------------------------------------------------------------
# Classical finite-field and linear-algebra routines (see provenance header)
# ----------------------------------------------------------------------------
def f4mul(a, b):
    r = 0
    for i in range(2):
        for j in range(2):
            if (a >> i) & 1 and (b >> j) & 1:
                r ^= 1 << (i + j)
    if (r >> 2) & 1:
        r ^= 0b100
        r ^= 0b011
    return r
def f4inv(a):
    for y in range(4):
        if f4mul(a, y) == 1:
            return y
    raise ZeroDivisionError(a)
F4 = (4, lambda x, y: x ^ y, f4mul, f4inv, lambda x: x)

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
F9 = (9, f9add, f9mul, f9inv, f9neg)

class Fl:
    def __init__(self, t):
        self.q, self.add, self.mul, self.inv, self.neg = t
    def sub(self, x, y):
        return self.add(x, self.neg(y))

f4f, f9f = Fl(F4), Fl(F9)
assert f4f.mul(2, 2) == 3 and f9f.mul(4, 4) == 6 and f9f.mul(7, 7) == 3

def rref(F, rows, ncols):
    R = [list(r) for r in rows if any(c != 0 for c in r)]
    pivs, r = [], 0
    for c in range(ncols):
        p = next((i for i in range(r, len(R)) if R[i][c] != 0), None)
        if p is None:
            continue
        R[r], R[p] = R[p], R[r]
        iv = F.inv(R[r][c])
        R[r] = [F.mul(v, iv) for v in R[r]]
        for i in range(len(R)):
            if i != r and R[i][c] != 0:
                a = R[i][c]
                R[i] = [F.sub(R[i][j], F.mul(a, R[r][j])) for j in range(ncols)]
        pivs.append(c)
        r += 1
        if r == len(R):
            break
    return [tuple(v) for v in R[:r]]
def rank(F, rows, ncols):
    return len(rref(F, rows, ncols))
def ke(F, eqs, m):
    R = [list(e) for e in eqs if any(c != 0 for c in e)]
    pivs, r = [], 0
    for c in range(m):
        p = next((i for i in range(r, len(R)) if R[i][c] != 0), None)
        if p is None:
            continue
        R[r], R[p] = R[p], R[r]
        iv = F.inv(R[r][c])
        R[r] = [F.mul(v, iv) for v in R[r]]
        for i in range(len(R)):
            if i != r and R[i][c] != 0:
                a = R[i][c]
                R[i] = [F.sub(R[i][j], F.mul(a, R[r][j])) for j in range(m)]
        pivs.append(c)
        r += 1
        if r == len(R):
            break
    out = []
    for f in range(m):
        if f in pivs:
            continue
        t = [0] * m
        t[f] = 1
        for i, p in enumerate(pivs):
            t[p] = F.neg(R[i][f])
        out.append(tuple(t))
    return out

class Model:
    def __init__(self, F, n, lam, kappa):
        self.F, self.n, self.lam, self.kappa = F, n, lam, kappa
        self.nu = F.inv(lam) if lam != 0 else None
    def mulx(self, u):
        return (self.F.mul(self.lam, u[self.n - 1]),) + u[: self.n - 1]
    def vec(self, m):
        return m[0] + m[1] + m[2]
    def unvec(self, v):
        n = self.n
        return (v[:n], v[n:2 * n], v[2 * n:])
    def pair3(self, x, y):
        F, n = self.F, self.n
        p1 = p2 = p3 = 0
        for k in range(n):
            p1 = F.add(p1, F.mul(x[0][k], y[0][k]))
            p2 = F.add(p2, F.mul(x[1][k], y[1][k]))
            p3 = F.add(p3, F.add(F.mul(x[1][k], y[2][k]), F.mul(x[2][k], y[1][k])))
        return (p1, p2, p3)
    def Omega(self, x, y):
        p = self.pair3(x, y)
        return self.F.add(self.F.add(p[0], p[1]), p[2])
    def rho(self, m):
        return (self.mulx(m[0]), self.mulx(m[1]), self.mulx(m[2]))
    def rho_nu(self, m):  # T_nu, blockwise with wrap nu = 1/lam (kappa = 0 here)
        F, n, nu = self.F, self.n, self.nu
        def sh(u):
            return (F.mul(nu, u[n - 1]),) + u[: n - 1]
        return (sh(m[0]), sh(m[1]), sh(m[2]))
    def pair_kappa(self, x, y):  # A-valued pairing as (phi1, phi2, v-part=phi2? no:)
        # Returns the pair (first component, (d0-part, d1-part)) per the definition:
        # <x,y>_kappa = sum a_i a'_i^sigma + sum d_i d'_i^sigma in F x D; kappa = 0.
        F, n = self.F, self.n
        first = 0
        d0 = 0
        d1 = 0
        for k in range(n):
            first = F.add(first, F.mul(x[0][k], y[0][k]))
            d0 = F.add(d0, F.mul(x[1][k], y[1][k]))
            d1 = F.add(d1, F.mul(x[1][k], y[2][k]) if False else F.mul(x[1][k], y[1][k]))
        # The D-part of the pairing, expanded with v^2 = 0, is
        # (d0 . d0') + v (d0 . d1' + d1 . d0')  -> components phi2 and phi3.
        p = self.pair3(x, y)
        return (p[0], (p[1], p[2]))  # (phi1 ; phi2 + v phi3)

class Code:
    def __init__(self, M, basisvecs):
        self.M, self.F = M, M.F
        self.rows = rref(self.F, [M.vec(b) for b in basisvecs], 3 * M.n)
        self.k = len(self.rows)
    def members(self):
        F, n3 = self.F, 3 * self.M.n
        out = []
        for t in itertools.product(range(F.q), repeat=self.k):
            v = [0] * n3
            for a, row in zip(t, self.rows):
                if a:
                    for j in range(n3):
                        v[j] = F.add(v[j], F.mul(a, row[j]))
            out.append(tuple(v))
        return out

def omega_dual(M, C):
    F, N = C.F, 3 * M.n
    std = [tuple(1 if j == e else 0 for j in range(N)) for e in range(N)]
    eqs = [tuple(M.Omega(M.unvec(C.rows[i]), M.unvec(e)) for e in std) for i in range(C.k)]
    return ke(F, eqs, N)

def hull_A(M, C):
    F, k = C.F, C.k
    eqs = [tuple(M.pair3(M.unvec(C.rows[i]), M.unvec(C.rows[j]))[c] for j in range(k))
           for i in range(k) for c in range(3)]
    return ke(F, eqs, k)   # coefficient-space basis; nonzero rows -> A-hull

def gram_omega(M, C):
    return [[M.Omega(M.unvec(C.rows[i]), M.unvec(C.rows[j])) for j in range(C.k)] for i in range(C.k)]

def canon(F, rows, N):
    return [tuple(t) for t in rref(F, [list(x) for x in rows if any(x)], N)]

def in_span(F, rows, v, N):
    base = canon(F, rows, N)
    ext = canon(F, list(base) + [list(v)], N)
    return ext == base

def dQ_exact(M, C, exclude):
    """Exact min Hamming weight over Omega-dual vectors NOT in span(exclude)."""
    F, N = C.F, 3 * M.n
    db = omega_dual(M, C)
    dim_d = len(db)
    if dim_d > 5:
        return None, dim_d
    ex_base = canon(F, exclude, N)
    best = 99
    for t in itertools.product(range(F.q), repeat=dim_d):
        if not any(t):
            continue
        v = [0] * N
        for a, row in zip(t, db):
            if a:
                for j in range(N):
                    v[j] = F.add(v[j], F.mul(a, row[j]))
        tv = tuple(v)
        if in_span(F, ex_base, tv, N):
            continue
        w = sum(1 for x in tv if x != 0)
        if w and w < best:
            best = w
    return (best if best < 99 else None), dim_d

def rad_omega_rows(M, C):
    """Classical Omega-radical = E cap E^{perp_Omega}, as ambient rows."""
    F, N = C.F, 3 * M.n
    ms = C.members()
    return canon(F, [x for x in ms if all(M.Omega(M.unvec(x), M.unvec(y)) == 0 for y in ms)], N)

# ----------------------------------------------------------------------------
# Phase 10 standard Euclidean quantum routines.  These are deliberately
# separate from omega_dual/dQ_exact: the latter retain the classical Omega
# formalism and are used only for classical comparisons and the regression
# counterexample below.
# ----------------------------------------------------------------------------
def dot(F, x, y):
    """Ordinary coordinate dot product (not the manuscript's Omega form)."""
    out = 0
    for a, b in zip(x, y):
        out = F.add(out, F.mul(a, b))
    return out

def trace9(x):
    """Tr_{F9/F3}(a+bt) = 2a in the a+3b numeral encoding."""
    return (2 * (x % 3)) % 3

def trace4(x):
    """Tr_{F4/F2}(x) = x+x^2, represented by an integer in {0,1}."""
    return x ^ f4mul(x, x)

def raw_omega(F, x, z, xp, zp):
    """The F_q-valued symplectic product <x,z'>-<x',z>."""
    return F.sub(dot(F, x, zp), dot(F, xp, z))

def trace_dual_matches_raw(F, tr, rows, N):
    """Exhaustively compare trace and raw symplectic duals for small W.

    rows is an F_q-basis of E and W=E⊕E.  Testing all scalar multiples of
    each basis vector suffices by additivity; this is important for nonprime
    q, where an individual additive character can have a nontrivial kernel.
    """
    zero = (0,) * N
    W = [(tuple(row), zero) for row in rows] + [(zero, tuple(row)) for row in rows]
    scaled_W = [(tuple(F.mul(a, x) for x in wx),
                 tuple(F.mul(a, z) for z in wz))
                for wx, wz in W for a in range(F.q)]
    raw_dual = set()
    trace_dual = set()
    for v in itertools.product(range(F.q), repeat=2 * N):
        x, z = v[:N], v[N:]
        raw_ok = all(raw_omega(F, x, z, wx, wz) == 0 for wx, wz in W)
        trace_ok = all(tr(raw_omega(F, x, z, wx, wz)) == 0
                       for wx, wz in scaled_W)
        if raw_ok:
            raw_dual.add(v)
        if trace_ok:
            trace_dual.add(v)
    return raw_dual == trace_dual, len(raw_dual), len(trace_dual)

def euclidean_dual(F, rows, N):
    """Euclidean dual basis, computed directly from the generator rows."""
    return ke(F, [tuple(row) for row in rows], N)

def gram_euclidean(F, rows):
    return [[dot(F, x, y) for y in rows] for x in rows]

def hull_euclidean(F, rows):
    """Coefficient basis of E cap E^perp from the Euclidean Gram matrix."""
    return ke(F, gram_euclidean(F, rows), len(rows))

def standard_distance(F, rows, exclude, N):
    """Exact min weight in E^perp \\ span(exclude), by full enumeration."""
    db = euclidean_dual(F, rows, N)
    dim_d = len(db)
    if dim_d > 5:
        return None, dim_d
    ex_base = canon(F, exclude, N)
    best = None
    for coeff in itertools.product(range(F.q), repeat=dim_d):
        if not any(coeff):
            continue
        v = [0] * N
        for a, row in zip(coeff, db):
            if a:
                for j in range(N):
                    v[j] = F.add(v[j], F.mul(a, row[j]))
        tv = tuple(v)
        if in_span(F, ex_base, tv, N):
            continue
        weight = sum(x != 0 for x in tv)
        if weight and (best is None or weight < best):
            best = weight
    return best, dim_d

def omega_image(F, M, x):
    """B*x for Omega(x,y)=<B*x,y> in profile coordinates.

    For n blocks, B has block rows (I,0,0), (0,I,I), (0,I,0).
    This is used only to demonstrate why the old exponent-weight assertion
    was invalid; it is not part of the repaired quantum construction.
    """
    n = M.n
    return (x[:n]
            + tuple(F.add(x[n + j], x[2 * n + j]) for j in range(n))
            + x[n:2 * n])

def pair3_sigma(F, x, y, n, sigma):
    """Three scalar pairing components with an explicit right-slot sigma."""
    p1 = p2 = p3 = 0
    for k in range(n):
        p1 = F.add(p1, F.mul(x[k], sigma(y[k])))
        p2 = F.add(p2, F.mul(x[n + k], sigma(y[n + k])))
        p3 = F.add(p3, F.add(F.mul(x[n + k], sigma(y[2 * n + k])),
                             F.mul(x[2 * n + k], sigma(y[n + k]))))
    return p1, p2, p3

CHECKS = []
def check(name, ok, detail=""):
    CHECKS.append((name, bool(ok)))
    print("  [%s] %s%s" % ("PASS" if ok else "FAIL", name, ("  -- " + detail) if detail else ""))

print("=" * 74)
print("verify_all.py — consolidated reproducibility script (Phase 10)")
print("Regenerates the finite values in its documented checks (Sections 2-4).")
print("All checks are deterministic exact computations; see the header on checks vs proofs.")
print("=" * 74)

# ----------------------------------------------------------------------------
print()
print("A. Finite-field arithmetic sanity (spot checks; axiom-level assurance for all below)")
# ----------------------------------------------------------------------------
check("F4: 2*2 = 3, inverses exist", f4f.mul(2, 2) == 3 and all(f4f.mul(x, f4f.inv(x)) == 1 for x in range(1, 4)))
check("F9 = F3[t]/(t^2+1): 2*2 = 1, -1 = 2, inverses exist",
      f9f.mul(2, 2) == 1 and f9f.neg(1) == 2 and all(f9f.mul(x, f9f.inv(x)) == 1 for x in range(1, 9)))
check("F9: 2+2 = 1 (characteristic 3), 3^{-1} = 6", f9f.add(2, 2) == 1 and f9f.inv(3) == 6)

# ----------------------------------------------------------------------------
print()
print("B. Manuscript Example 4.5 (Candidate A): standard Euclidean check space")
print("   F9, n = 2, lam = 1, kappa = 0; C = g*S with g = (1,1 | 1,1 | 1,1)")
# ----------------------------------------------------------------------------
M = Model(f9f, 2, 1, 0)
g = ((1, 1), (1, 1), (1, 1))
C = Code(M, [g])
gv = M.vec(g)
p = M.pair3(g, g)
Om = M.Omega(g, g)
N, kE = 6, C.k
GE = gram_euclidean(f9f, C.rows)
cE = rank(f9f, GE, C.k)
hE = hull_euclidean(f9f, C.rows)
K1 = N - 2 * kE + cE
K2 = N - kE - len(hE)
print("   classical pair3=%s, Omega=%d; Euclidean Gram=%s" % (p, Om, GE))
check("B1 classical comparison values phi1=2, phi2=2, phi3=1, Omega=2=-1",
      (p[0], p[1], p[2], Om) == (2, 2, 1, 2))
check("B2 C is T_lambda-invariant (lambda-QT) and k_E = 1",
      canon(f9f, [M.vec(M.rho(M.unvec(r))) for r in C.rows], 6) == canon(f9f, C.rows, 6) and C.k == 1)
check("B3 Euclidean Gamma_E=[[0]], c=0, h=E (dim 1); classical Omega Gram=[[2]] (comparison only)",
      GE == [[0]] and cE == 0 and len(hE) == 1 and gram_omega(M, C) == [[2]])
check("B4 K=4 by K=N-2k_E+c and K=N-k_E-dim h (the check-space dimension count)",
      K1 == K2 == 4)
ei_dot = [dot(f9f, tuple(1 if j == i else 0 for j in range(N)), gv) for i in range(N)]
check("B5 Euclidean weight-1 exclusion: <e_i,g>=1 for every i", ei_dot == [1] * N,
      "values %s" % (ei_dot,))
dQ, dimd = standard_distance(f9f, C.rows, C.rows, N)
realizer = (2, 0, 0, 0, 0, 1)
realizer_ok = (dot(f9f, realizer, gv) == 0
               and not in_span(f9f, C.rows, realizer, N)
               and sum(1 for x in realizer if x) == 2)
check("B6 exact Euclidean d_Q=2: full dual enumerated (dim 5, 59049 vectors); weight 2 realized by (2,0,0,0,0,1)",
      dQ == 2 and dimd == 5 and realizer_ok)
check("B7 parameters [[6,4,2]]_9: c=0, K=4, d_Q=2; quantum Singleton equality K+2(d_Q-1)=N+c in the stated regime; not maximally entangled",
      (K1, cE, dQ) == (4, 0, 2) and K1 + cE <= N
      and K1 + 2 * (dQ - 1) == N + cE and K1 + cE < N
      and dQ <= (N + 2) / 2)

# ----------------------------------------------------------------------------
print()
print("C. Manuscript Example 4.7 (Candidate B) and Proposition 4.6 (pure-v family)")
print("   Standard Euclidean quantum checks; classical Omega values are comparisons only")
# ----------------------------------------------------------------------------
M = Model(f9f, 2, 3, 0)     # x^2 - 3 splits over F9 (Regime B)
gB = ((0, 0), (0, 0), (2, 4))   # C = v*e1*S, e1 = 2 + 4x
CB = Code(M, [gB])
GB = gram_euclidean(f9f, CB.rows)
cB = rank(f9f, GB, CB.k)
hB = hull_euclidean(f9f, CB.rows)
NB, kEB = 6, CB.k
KB = NB - 2 * kEB + cB
dQB, dimdB = standard_distance(f9f, CB.rows, CB.rows, NB)
# The printed code is v*e1*S, not merely an arbitrary F-span.  Invariance of
# its one-dimensional F-span under the generating shift proves S-closure.
gB_shift_in_span = in_span(f9f, CB.rows, M.vec(M.rho(gB)), NB)
check("C1 Candidate B: S-closed line, Euclidean Gamma_E=[[7]], c=1, h=0, K=5, exact d_Q=1 -> [[6,5,1;1]]_9",
      CB.k == 1 and gB_shift_in_span and GB == [[7]] and cB == 1 and len(hB) == 0
      and KB == 5 and dQB == 1 and dimdB == 5)
# The classical Gray distance and classical Omega Gram are separate comparisons.
dGrayB = min(sum(1 for x in v if x) for v in CB.members() if any(v))
check("C2 distance trap: classical Gray distance of E is 2, Euclidean quantum distance is 1; classical Omega Gram=[[0]]",
      dGrayB == 2 and dQB == 1 and gram_omega(M, CB) == [[0]])
# Pure-v family instances: Candidate B itself, V over F9, and span{(0|v)} over F4.
M2 = Model(f9f, 2, 1, 0)
CV = Code(M2, [((0, 0), (0, 0), (1, 0)), ((0, 0), (0, 0), (0, 1))])
dQV, dimdV = standard_distance(f9f, CV.rows, CV.rows, 6)
M3 = Model(f4f, 1, 1, 0)
Cv = Code(M3, [((0,), (0,), (1,))])
dQv, dimdv = standard_distance(f4f, Cv.rows, Cv.rows, 3)
check("C3 pure-v family: Euclidean d_Q=1 for C=V (F9, n=2) and span{(0|v)} (F4, n=1)",
      dQV == 1 and dQv == 1 and dimdV == 4 and dimdv == 2)

# ----------------------------------------------------------------------------
print()
print("D. Manuscript Proposition 4.2 (strictness of h_A inside rad_Omega) and its count")
print("   [COMPUTATIONAL CHECK of the corrected printed example; strictness is proved in the")
print("   manuscript, Proposition 4.2]")
# ----------------------------------------------------------------------------
M = Model(f9f, 1, 1, 0)   # F9, n = 1, lam = 1, kappa = 0
gs = ((0,), (1,), (1,))   # g = (0 | 1+v)
Cs = Code(M, [gs])
ps = M.pair3(gs, gs)
Oms = M.Omega(gs, gs)
dhA = len(hull_A(M, Cs))
drad = len(rad_omega_rows(M, Cs))
cs_true = rank(f9f, gram_omega(M, Cs), Cs.k)
GE_strict = gram_euclidean(f9f, Cs.rows)
cE_strict = rank(f9f, GE_strict, Cs.k)
print("   g = (0 | 1+v): pair3(g,g) = %s, Omega(g,g) = %d; dim h_A = %d, dim rad_Omega = %d"
      % (ps, Oms, dhA, drad))
check("D1 printed classical values: pair3(g,g) = (0,1,2), Omega(g,g) = 0, h_A = 0, rad_Omega = C (dim 1)",
      ps == (0, 1, 2) and Oms == 0 and dhA == 0 and drad == 1)
check("D2 classical forms are not interchangeable: rank(Gamma_Omega)=0 but Euclidean rank(Gamma_E)=1",
      cs_true == 0 and GE_strict == [[2]] and cE_strict == 1)
# Corrected family count (precision correction S9, Phase 3): over F9, n = 1, among the 91
# one-dimensional codes, exactly 9 satisfy h_A = 0 strictly inside rad_Omega = C, and their
# nonzero generator vectors number 72.  The historical phrase "72 such codes exist" counted
# generator vectors; the number of distinct codes is 9.  Both counts are regenerated here.
vecs = [t for t in itertools.product(range(9), repeat=3) if any(t)]
def line_rep(v):
    i = next(j for j in range(3) if v[j] != 0)
    iv = f9f.inv(v[i])
    return tuple(f9f.mul(x, iv) for x in v)
codes1 = sorted({line_rep(t) for t in vecs})
strict_codes = []
for cc in codes1:
    p3 = M.pair3((cc[0],), (cc[1],), ) if False else None
    p3 = M.pair3(((cc[0],), (cc[1],), (cc[2],)), ((cc[0],), (cc[1],), (cc[2],)))
    dhA1 = 1 if (p3[0] == 0 and p3[1] == 0 and p3[2] == 0) else 0
    drad1 = 1 if M.Omega(((cc[0],), (cc[1],), (cc[2],)), ((cc[0],), (cc[1],), (cc[2],))) == 0 else 0
    if dhA1 < drad1:
        strict_codes.append(cc)
n_vec_strict = 8 * len(strict_codes)   # each line has 8 nonzero vectors
print("   strictness family over F9, n = 1: %d distinct one-dimensional codes; %d nonzero generator vectors"
      % (len(strict_codes), n_vec_strict))
check("D3 corrected count (S9): 9 distinct one-dimensional codes, 72 generator vectors (91 lines total)",
      len(codes1) == 91 and len(strict_codes) == 9 and n_vec_strict == 72)

# ----------------------------------------------------------------------------
print()
print("E. Reduction sanity checks (manuscript Remark 2.8 and Proposition 3.2)")
print("   [COMPUTATIONAL CHECKS of the printed small examples; the general statements are")
print("   proved in the manuscript]")
# ----------------------------------------------------------------------------
# R1: field corner v = 0 (manuscript Remark 2.8(i)): phi3 vanishes when the d1-blocks are zero.
M = Model(f9f, 2, 1, 0)
zero3 = True
for t in list(itertools.product(range(9), repeat=6))[:40]:
    x = (t[:2], t[2:4], (0, 0))
    y = (t[:2], t[2:4], (0, 0))
    if M.pair3(x, y)[2] != 0:
        zero3 = False
check("E1 field corner: with d1-blocks zero, phi3 = 0 identically on the sample (pairing decouples)", zero3)
# R2: idempotent corner (manuscript Remark 2.8(ii)): with u^2 = u a bb'-type term survives; with v^2 = 0 it does not.
# Explicit computation in the two rings, kappa = 0, sigma = id:
#   v^2 = 0:  (d0 + v d1)(d0' + v d1') = d0 d0' + v (d0 d1' + d1 d0')      [no d1 d1' term]
#   u^2 = u:  (a + u b)(a' + u b')      = a a' + u (a b' + b a' + b b')    [b b' term present]
F = f9f
# Values chosen so that the b*b'-term is visible in characteristic 3: a = a' = 0, b = b' = 1.
#   v^2 = 0:  (0 + v)(0 + v) = 0 + v(0*1 + 1*0) = 0        [the d1*d1' term is annihilated]
#   u^2 = u:  (0 + u)(0 + u) = 0 + u(0*1 + 1*0 + 1*1) = u  [the b*b' term survives]
a, b, ap, bp = 0, 1, 0, 1
v2_0 = (F.mul(a, ap), F.add(F.mul(a, bp), F.mul(b, ap)))            # coefficients of 1 and v
u2_u = (F.mul(a, ap), F.add(F.add(F.mul(a, bp), F.mul(b, ap)), F.mul(b, bp)))  # coefficients of 1 and u
check("E2 idempotent corner: expansion differs (with a=a'=0, b=b'=1: v^2=0 gives v-coefficient %d, "
      "u^2=u gives u-coefficient %d -- the b*b'-term survives only for u^2=u)"
      % (v2_0[1], u2_u[1]), v2_0[1] == 0 and u2_u[1] == 1)
# Proposition 3.2: naive transport counterexample. n = 1, C = span{(1|v)}, any q, kappa = 0.
M = Model(f9f, 1, 1, 0)
Cn = Code(M, [((1,), (0,), (1,))])   # C = span{(1 | v)}
true_dual_dim = None
# true A-dual: y with phi_i(c, y) = 0 for c = (1|v): phi1 = y_F = y^1; phi2 = 0; phi3 = y^0
# as ambient vectors over F9^3: Phi(y) = (y1, y2, y3); conditions y1 = 0, y2 = 0 -> dim 1
std = [(1, 0, 0), (0, 1, 0), (0, 0, 1)]
eqs_true = [tuple(M.pair3(((1,), (0,), (1,)), ((e[0],), (e[1],), (e[2],)))[i] for i in range(3)) for e in std]
true_dual_dim = len(ke(f9f, eqs_true, 3))
# naive field-style dual of Phi(C) = span{(1,0,1)} w.r.t. sum x_i y_i: z1 + z3 = 0 -> dim 2
eqs_naive = [tuple(f9f.mul(z, 1) for z in (1, 0, 1))]
naive_dual_dim = len(ke(f9f, [(1, 0, 1)], 3))
check("E3 naive transport (Proposition 3.2): true dual of span{(1|v)} has dim 1, naive dual of Phi(C) has dim 2",
      true_dual_dim == 1 and naive_dual_dim == 2, "dims %d vs %d" % (true_dual_dim, naive_dual_dim))

# ----------------------------------------------------------------------------
print()
print("F. Regime-A structure spot-check and Regime-B counterexamples (manuscript Theorem 3.9,")
print("   Proposition 3.11) [SPOT-CHECKS of proved statements and VERIFICATIONS of explicit")
print("   counterexamples; neither constitutes the general proof, which is in the manuscript]")
# ----------------------------------------------------------------------------
M = Model(f9f, 2, 4, 0)   # x^2 - 4 irreducible over F9 (Regime A)
check("F1 x^2 - 4 is irreducible over F9 (S a field, Regime A)",
      all(f9f.mul(t, t) != 4 for t in range(9)))
# deterministic fixed sample of Regime-A codes (no randomness): spans of small generator sets
sample = [
    [((1, 0), (0, 0), (0, 0))],
    [((0, 0), (1, 0), (0, 0))],
    [((0, 0), (0, 0), (1, 0))],
    [((1, 0), (0, 0), (0, 1))],
    [((0, 1), (0, 0), (0, 1))],
    [((1, 0), (0, 0), (0, 0)), ((0, 1), (0, 0), (0, 0))],
    [((1, 0), (0, 0), (0, 0)), ((0, 0), (0, 0), (1, 0))],
    [((0, 0), (1, 0), (1, 0))],
    [((1, 0), (1, 0), (1, 0))],
    [((0, 0), (0, 0), (1, 0)), ((0, 0), (0, 0), (0, 1))],
]
def code_from_gens(M, gens):
    """T_lambda-closure of the span of gens (audited pattern, cf. PHASE_2E_ADJUDICATION.py):
    the theorems apply to lambda-QT codes, i.e. T_lambda-invariant F-subspaces."""
    F, n = M.F, M.n; N = 3 * n
    basis = canon(F, [M.vec(g) for g in gens], N)
    changed = True
    while changed:
        changed = False
        for b in list(basis):
            nb = M.vec(M.rho(M.unvec(tuple(b))))
            if not in_span(F, list(basis), nb, N):
                basis = canon(F, list(basis) + [nb], N)
                changed = True
    return [M.unvec(tuple(b)) for b in basis]
N6 = 6
def is_coord_subspace(M, C, dualrows):
    # Theorem 3.8(a): the dual is the coordinate subspace predicted by the three projection bits.
    F, n = M.F, M.n
    pat = (any(any(v != 0 for v in r[:n]) for r in C.rows),
           any(any(v != 0 for v in r[n:2*n]) for r in C.rows),
           any(any(v != 0 for v in r[2*n:]) for r in C.rows))
    a_, b_, c_ = pat
    pred = []
    for i, free in enumerate([not a_, not (b_ or c_), not b_]):
        if free:
            for k in range(n):
                v = [0] * (3 * n); v[i * n + k] = 1
                pred.append(tuple(v))
    return canon(F, dualrows, 3 * n) == canon(F, pred, 3 * n)
ok_dual = ok_dich = ok_iff = True
Vrows = [tuple(1 if j == 4 + k else 0 for j in range(6)) for k in range(2)]  # d1-block unit vectors
for gens in sample:
    gens = code_from_gens(M, gens)   # close under T_lambda: genuine lambda-QT codes only
    C = Code(M, gens)
    db = omega_dual(M, C) if False else None
    # A-dual (not Omega-dual): y with phi_i(c, y) = 0 for all c in C
    std = [tuple(1 if j == e else 0 for j in range(N6)) for e in range(N6)]
    eqs = []
    for i in range(C.k):
        for j in range(N6):
            pass
    # build equations over ambient y: for each basis row c_j of C, for each i in 0..2:
    # phi_i(c_j, y) = 0 for y in std basis -> coefficients per coordinate of y
    eqs = []
    for j in range(C.k):
        for i in range(3):
            row = []
            for e in std:
                p3 = M.pair3(M.unvec(C.rows[j]), M.unvec(e))
                row.append(p3[i])
            eqs.append(tuple(row))
    dualrows = ke(f9f, eqs, N6)
    if not is_coord_subspace(M, C, dualrows):
        ok_dual = False
    # hull h = C cap dual; computed by intersecting member sets (small dims)
    dualset = set()
    for t in itertools.product(range(9), repeat=len(dualrows)):
        v = [0] * N6
        for a_, row in zip(t, dualrows):
            if a_:
                for jj in range(N6):
                    v[jj] = f9f.add(v[jj], f9f.mul(a_, row[jj]))
        dualset.add(tuple(v))
    hmembers = [v for v in C.members() if v in dualset]
    # h in {0, V}
    Vset = set()
    for t in itertools.product(range(9), repeat=2):
        v = [0] * N6
        for k in range(2):
            v[4 + k] = t[k]
        Vset.add(tuple(v))
    h_is_0 = all(all(x == 0 for x in v) for v in hmembers)
    h_is_V = set(hmembers) == Vset
    if not (h_is_0 or h_is_V):
        ok_dich = False
    # h = V iff C = A0 x V  (A0 = pi1 C in {0, F^n}); C = A0 x V iff every element has zero d0-block
    # and C contains V
    C_is_A0xV = all(all(x == 0 for x in v[2:4]) for v in C.members()) and Vset.issubset(set(C.members()))
    if (h_is_V != C_is_A0xV):
        ok_iff = False
inv_ok = all(canon(f9f, [M.vec(M.rho(M.unvec(r))) for r in Code(M, code_from_gens(M, g_)).rows], 6)
             == canon(f9f, Code(M, code_from_gens(M, g_)).rows, 6) for g_ in sample)
check("F2a each sample code is genuinely lambda-QT (T_lambda-invariant) - hypothesis of Theorem 3.9", inv_ok)
check("F2 Regime-A sample (10 fixed codes, F9 n=2 lam=4): dual is the predicted coordinate subspace (Theorem 3.9(a))", ok_dual)
check("F3 Regime-A sample: h in {0, V} (Theorem 3.9(b) dichotomy)", ok_dich)
check("F4 Regime-A sample: h = V iff C = A0 x V (Theorem 3.9(b) biconditional)", ok_iff)
# Regime-B counterexamples (explicit objects; verifying their properties proves the existential claims)
M = Model(f9f, 2, 3, 0)   # x^2 - 3 splits over F9
g1 = ((0, 0), (0, 0), (2, 4))   # C1 = v*e1*S, e1 = 2 + 4x (Phase 2A anchor)
C1 = Code(M, [g1])
# hull of C1 = C1 (pure-v, self-orthogonal): check C1 subset of its own A-dual
std = [tuple(1 if j == e else 0 for j in range(N6)) for e in range(N6)]
eqs = []
for j in range(C1.k):
    for i in range(3):
        eqs.append(tuple(M.pair3(M.unvec(C1.rows[j]), M.unvec(e))[i] for e in std))
dualC1 = ke(f9f, eqs, N6)
dualset = set()
for t in itertools.product(range(9), repeat=len(dualC1)):
    v = [0] * N6
    for a_, row in zip(t, dualC1):
        if a_:
            for jj in range(N6):
                v[jj] = f9f.add(v[jj], f9f.mul(a_, row[jj]))
    dualset.add(tuple(v))
hC1 = [v for v in C1.members() if v in dualset]
hC1_is_C1 = (set(hC1) == set(C1.members()))
Vset = set()
for t in itertools.product(range(9), repeat=2):
    v = [0] * N6
    for k in range(2):
        v[4 + k] = t[k]
    Vset.add(tuple(v))
hC1_not_0V = (not all(all(x == 0 for x in v) for v in hC1)) and (set(hC1) != Vset)
check("F5 Regime-B counterexample C1 = v*e1*S (F9, n=2, lam=3): h = C1, dim 1, h not in {0, V} (Proposition 3.11(a))",
      hC1_is_C1 and hC1_not_0V)
# CE-T0c(a): h not invariant under T_nu.  h = C1 = span{(0|v e1)}; T_nu(h) = span{(0|v T_nu e1)}.
nu = f9f.inv(3)
def sh(u, lam_):
    return (f9f.mul(lam_, u[1]), u[0])
h_basis = ((0, 0), (0, 0), (2, 4))
Tnu_h = (sh(h_basis[0], nu), sh(h_basis[1], nu), sh(h_basis[2], nu))
Tlam_h = (sh(h_basis[0], 3), sh(h_basis[1], 3), sh(h_basis[2], 3))
span_h = canon(f9f, [M.vec(h_basis)], 6)
span_Tnu = canon(f9f, [M.vec(Tnu_h)], 6)
span_Tlam = canon(f9f, [M.vec(Tlam_h)], 6)
check("F6 CE-T0c(a): T_nu(h) != h while T_lambda(h) = h (one-sided invariance fails; Proposition 3.11(b))",
      span_Tnu != span_h and span_Tlam == span_h,
      "T_nu(h) = span%s vs h = span%s" % (Tnu_h[2], h_basis[2]))

# F7: CE-T0c(b): hull invariant under T_nu but NOT under T_lambda (the other one-sided failure).
# Certified anchor (CT1_REPAIR_REGISTER R-T0c; PHASE_2E_ADJUDICATION (A)):
# F9, n=2, lam=3, kappa=0, generators (1,0|0,0|0,0), (0,1|0,0|0,0), (0,0|1+4x|0,0), (0,0|0,0|1,0), (0,0|0,0|0,1);
# h = span{(0|v(1+7x))} (dim 1); T_lambda(h) != h, T_nu(h) = h.
gb7 = [((1, 0), (0, 0), (0, 0)), ((0, 1), (0, 0), (0, 0)), ((0, 0), (1, 4), (0, 0)),
       ((0, 0), (0, 0), (1, 0)), ((0, 0), (0, 0), (0, 1))]
C7 = Code(M, code_from_gens(M, gb7))
eqs7 = []
for j in range(C7.k):
    for i in range(3):
        eqs7.append(tuple(M.pair3(M.unvec(C7.rows[j]), M.unvec(e))[i] for e in std))
db7 = ke(f9f, eqs7, N6)
dset7 = set()
for t in itertools.product(range(9), repeat=len(db7)):
    v = [0] * N6
    for a_, row in zip(t, db7):
        if a_:
            for jj in range(N6):
                v[jj] = f9f.add(v[jj], f9f.mul(a_, row[jj]))
    dset7.add(tuple(v))
h7 = [v for v in C7.members() if v in dset7]
h7span = canon(f9f, h7, N6)
Tlam_h7 = [M.vec(M.rho(M.unvec(v))) for v in h7span]
Tnu_h7 = [M.vec(M.rho_nu(M.unvec(v))) for v in h7span]
h7_basis = canon(f9f, h7, N6)
check("F7 CE-T0c(b) (k = 5 code): dim h = 1, h = span{(0|v(1+7x))}, T_lambda(h) != h while T_nu(h) = h (Proposition 3.11(b))",
      C7.k == 5 and len(h7_basis) == 1 and h7_basis[0] == (0, 0, 0, 0, 1, 7)
      and canon(f9f, Tlam_h7, N6) != h7_basis and canon(f9f, Tnu_h7, N6) == h7_basis)

# F8: C2 = S(1|v e1) + S(0|v e2), e1 = 2+4x, e2 = 2+8x (the idempotents; CT2-C2 / R-T2c anchor).
# CORRECTION S10 (Phase 3, 2026-12-22): the genuine lambda-QT code (S-closed) has k = 3, not k = 2;
# the historical k = 2 was computed for the F-span of the two generators, which is not T_lambda-
# invariant and hence not a lambda-QT code.  The genuine code is T_lambda-invariant, non-separable
# (3 < 2 + 2 forces C2 != pi1(C2) x pi2(C2)) and has h = v*e2*S of dimension 1 != 0, so the
# substantive sharpness claims stand (T2c false in Regime B; manuscript Proposition 3.10(a)).
e2 = (2, 8)
g2a = ((1, 0), (0, 0), (2, 4))   # (1 | v e1)
g2b = ((0, 0), (0, 0), e2)       # (0 | v e2)
C2 = Code(M, code_from_gens(M, [g2a, g2b]))
eqs2 = []
for j in range(C2.k):
    for i in range(3):
        eqs2.append(tuple(M.pair3(M.unvec(C2.rows[j]), M.unvec(e))[i] for e in std))
db2 = ke(f9f, eqs2, N6)
dset2 = set()
for t in itertools.product(range(9), repeat=len(db2)):
    v = [0] * N6
    for a_, row in zip(t, db2):
        if a_:
            for jj in range(N6):
                v[jj] = f9f.add(v[jj], f9f.mul(a_, row[jj]))
    dset2.add(tuple(v))
h2 = [v for v in C2.members() if v in dset2]
h2_basis = canon(f9f, h2, N6)
# v*e2*S = { (0,0|0,0| c*e2 ) : c in F9 }  (e2 idempotent -> e2*S = F*e2)
ve2S = set((0, 0, 0, 0, f9f.mul(c, 2), f9f.mul(c, 8)) for c in range(9))
# non-separable: dim C < dim pi1(C) + dim pi2(C) forces C != pi1(C) x pi2(C)
pi1_rows = [M.vec((M.unvec(r)[0], (0, 0), (0, 0))) for r in C2.rows]
pi2_rows = [M.vec(((0, 0), M.unvec(r)[1], M.unvec(r)[2])) for r in C2.rows]
nonsep = C2.k < rank(f9f, pi1_rows, N6) + rank(f9f, pi2_rows, N6)
C2_invariant = (canon(f9f, [M.vec(M.rho(M.unvec(r))) for r in C2.rows], N6) == canon(f9f, C2.rows, N6))
check("F8 C2 = S(1|v e1) + S(0|v e2) (F9, n=2, lam=3): genuine lambda-QT (T_lambda-invariant), k = 3 (correction S10), non-separable, h = v*e2*S of dim 1 != 0 (Proposition 3.11(a))",
      C2_invariant and C2.k == 3 and nonsep and set(h2) == ve2S and len(h2_basis) == 1,
      "k = %d, dim pi1 = %d, dim pi2 = %d, dim h = %d" % (C2.k, rank(f9f, pi1_rows, N6), rank(f9f, pi2_rows, N6), len(h2_basis)))

# ----------------------------------------------------------------------------
print()
print("G. One-generator closed form spot-check (manuscript Proposition 3.12(d))")
print("   [COMPUTATIONAL CHECK of the proved statement on one explicit code]")
# ----------------------------------------------------------------------------
M = Model(f9f, 2, 3, 0)   # Regime B, n = 2, lam = 3: Ann(g) nontrivial possible
e1 = (2, 4)
gC1 = (e1, (0, 0), (0, 0))   # C = g*S, g = (e1 | 0 | 0), e1 = 2 + 4x idempotent
C1g = Code(M, [gC1])
# S = F9[x]/(x^2-3): multiplication by x is mulx; the ring elements are pairs (a0, a1).
# W = { s in S : g1 (g1 s)^dag = 0, ... } with dag for kappa = 0, sigma = id:
# w^dag = x^{n-1} w^sigma(x^{-1}) = a1 + a0 x  (n = 2, sigma = id)  -> (w0,w1)^dag = (w1, w0)
def dag(w): return (w[1], w[0])
def smul(s, w):   # s * w in S = F9[x]/(x^2 - 3)
    a0, a1 = s; b0, b1 = w
    # (a0 + a1 x)(b0 + b1 x) = a0b0 + (a0b1 + a1b0) x + a1b1 x^2, x^2 = 3
    return (f9f.add(f9f.mul(a0, b0), f9f.mul(3, f9f.mul(a1, b1))),
            f9f.add(f9f.mul(a0, b1), f9f.mul(a1, b0)))
Sall = [(a0, a1) for a0 in range(9) for a1 in range(9)]
W = []
Ann = []
for s in Sall:
    gs_ = (smul(gC1[0], s), smul(gC1[1], s), smul(gC1[2], s))   # g*s blockwise
    # conditions: g1 (g1 s)^dag = 0 ; g2 (g2 s)^dag = 0 ; g2 (g3 s)^dag + g3 (g2 s)^dag = 0
    c1 = smul(gC1[0], dag(gs_[0]))
    c2 = smul(gC1[1], dag(gs_[1]))
    c3 = smul(gC1[1], dag(gs_[2]))
    c4 = smul(gC1[2], dag(gs_[1]))
    third = (f9f.add(c3[0], c4[0]), f9f.add(c3[1], c4[1]))
    if c1 == (0, 0) and c2 == (0, 0) and third == (0, 0):
        W.append(s)
    if gs_[0] == (0, 0) and gs_[1] == (0, 0) and gs_[2] == (0, 0):
        Ann.append(s)
# h = g.W : span of g*s over s in W, computed in ambient coordinates
Wset = set(W)
h_members = set()
for s in W:
    gs_ = (smul(gC1[0], s), smul(gC1[1], s), smul(gC1[2], s))
    v = M.vec(gs_)
    for t in range(9):
        h_members.add(tuple(f9f.mul(t, x) for x in v))
# hull independently by member intersection
std = [tuple(1 if j == e else 0 for j in range(N6)) for e in range(N6)]
eqs = []
for j in range(C1g.k):
    for i in range(3):
        eqs.append(tuple(M.pair3(M.unvec(C1g.rows[j]), M.unvec(e))[i] for e in std))
dualrows = ke(f9f, eqs, N6)
dualset = set()
for t in itertools.product(range(9), repeat=len(dualrows)):
    v = [0] * N6
    for a_, row in zip(t, dualrows):
        if a_:
            for jj in range(N6):
                v[jj] = f9f.add(v[jj], f9f.mul(a_, row[jj]))
    dualset.add(tuple(v))
h_indep = set(v for v in C1g.members() if v in dualset)
dimh = rank(f9f, [list(v) for v in h_indep if any(v)], 6) if h_indep else 0
dimW = len(canon(f9f, [list(s) for s in W if any(s)], 2)) if W else 0
dimAnn = len(canon(f9f, [list(s) for s in Ann if any(s)], 2)) if Ann else 0
check("G1 C = g*S with g = (e1|0|0), e1 = 2+4x (F9, n=2, lam=3): h = g*W (Proposition 3.12(d)(ii))",
      h_members == h_indep and len(h_indep) > 0)
check("G2 Ann(g) subset W and dim h = dim W - dim Ann(g) (%d = %d - %d); Ann(g) nontrivial (dim %d)"
      % (dimh, dimW, dimAnn, dimAnn),
      set(Ann) <= set(W) and dimh == dimW - dimAnn and dimAnn == 1)

# ----------------------------------------------------------------------------
print()
print("H. Phase 10 regression checks (counterexample, boundary, Regime-C witness)")
# ----------------------------------------------------------------------------
# The old proof identified the Pauli exponent with its untransformed weight.
# This explicit F9 object shows why that identification was invalid.  It is a
# regression test of the old argument, not a parameter check for Theorem 4.3.
Mold = Model(f9f, 1, 1, 0)
gOld = ((3,), (1,), (0,))       # profile (t,1,0), t=3 in the F9 encoding
COld = Code(Mold, [gOld])
gOldVec = Mold.vec(gOld)
bOld = (0, 1, 2)               # (0,1,-1)
oldDistance, oldDim = dQ_exact(Mold, COld, COld.rows)
transformedOld = omega_image(f9f, Mold, bOld)
omega_identity = all(
    dot(f9f, omega_image(f9f, Mold, x), y)
    == Mold.Omega(Mold.unvec(x), Mold.unvec(y))
    for x, y in [(gOldVec, gOldVec), (bOld, gOldVec), (gOldVec, bOld)]
)
check("H1 old-rule regression: Omega(g,g)=0, old Omega-dual distance=2, but b=(0,1,-1) is in that dual\\E and B*b=(0,0,1) has weight 1",
      Mold.Omega(Mold.unvec(gOldVec), Mold.unvec(gOldVec)) == 0
      and oldDistance == 2 and oldDim == 2 and omega_identity
      and Mold.Omega(Mold.unvec(bOld), Mold.unvec(gOldVec)) == 0
      and not in_span(f9f, COld.rows, bOld, 3)
      and transformedOld == (0, 0, 1)
      and sum(x != 0 for x in transformedOld) == 1,
      "old distance=%s, transformed=%s" % (oldDistance, transformedOld))

# A proper-boundary example: N=3, dim E=2, dim E^perp=1, and E^perp is a
# proper subspace of E.  Thus K=0 without E^perp=E.
Mb = Model(f9f, 1, 1, 0)
Cb = Code(Mb, [((1,), (0,), (0,)), ((0,), (1,), (3,))])
Gb = gram_euclidean(f9f, Cb.rows)
cb = rank(f9f, Gb, Cb.k)
hb = hull_euclidean(f9f, Cb.rows)
db = euclidean_dual(f9f, Cb.rows, 3)
Kb = 3 - 2 * Cb.k + cb
dQb, dimdb = standard_distance(f9f, Cb.rows, Cb.rows, 3)
boundary_subset = all(in_span(f9f, Cb.rows, v, 3) for v in db)
check("H2 K=0 boundary: N=3, k_E=2, c=1, dim h=1, dim E^perp=1, E^perp proper subset E, and no nontrivial logical operator",
      Cb.k == 2 and Gb == [[1, 0], [0, 0]] and cb == 1 and len(hb) == 1
      and Kb == 0 and len(db) == 1 and dimdb == 1 and dQb is None
      and boundary_subset and len(canon(f9f, Cb.rows, 3)) == 2)

# The full-space corner also has dual zero and K=0.
full_rows = [tuple(1 if j == i else 0 for j in range(3)) for i in range(3)]
full_dual = euclidean_dual(f9f, full_rows, 3)
full_c = rank(f9f, gram_euclidean(f9f, full_rows), 3)
full_K = 3 - 2 * 3 + full_c
check("H3 full-space boundary: Euclidean dual is zero, c=3, and K=0",
      full_dual == [] and full_c == 3 and full_K == 0)

# Remark 3.13's Regime-C self-dual witness was omitted from the old script.
# Check all pairing components, not only the diagonal, for both kappa values.
witness = [(1, 1, 0, 0, 0, 0), (0, 0, 1, 1, 0, 0), (0, 0, 0, 0, 1, 1)]
def sigma4(x):
    return f4mul(x, x)
def shift4(u):
    return (u[1], u[0])
witness_fixed = all(
    tuple(x for block in (row[:2], row[2:4], row[4:]) for x in shift4(block)) == row
    for row in witness
)
witness_ok = {}
for kappa in (0, 1):
    sigma = (lambda x: x) if kappa == 0 else sigma4
    witness_ok[kappa] = all(
        pair3_sigma(f4f, witness[i], witness[j], 2, sigma) == (0, 0, 0)
        for i in range(3) for j in range(3)
    )
check("H4 Regime-C witness: rank=3=3n/2, shift fixes all generators, and all three pairing components vanish for kappa=0,1",
      witness_fixed and rank(f4f, witness, 6) == 3
      and witness_ok[0] and witness_ok[1])

# Nonprime-field convention regression.  These are exhaustive small-space
# checks of the trace-dual identity used in Theorem 4.3, not a proof of the
# universal construction.  The F9 line (1,1) has nonzero Euclidean Gram value
# 2, so it also exercises a non-isotropic check space.
trace_f9_full = trace_dual_matches_raw(f9f, trace9, [(1,)], 1)
trace_f9_line = trace_dual_matches_raw(f9f, trace9, [(1, 1)], 2)
trace_f4_full = trace_dual_matches_raw(f4f, trace4, [(1,)], 1)
check("H5 trace-symplectic dual equals the raw F_q-dual for exhaustive F9 full-line and non-isotropic-line check spaces",
      trace_f9_full == (True, 1, 1) and trace_f9_line == (True, 81, 81),
      "full=%s, line=%s" % (trace_f9_full, trace_f9_line))
check("H6 trace conventions and F4 full-line dual: Tr(F9/F3)(t)=0, Tr(F9/F3)(1)=2, and the F4 full-line dual is trivial",
      trace_f4_full == (True, 1, 1) and trace9(3) == 0 and trace9(1) == 2
      and trace4(1) == 0 and trace4(2) == 1 and trace4(3) == 1,
      "F4 full=%s" % (trace_f4_full,))

# ----------------------------------------------------------------------------
print()
print("I. Summary")
# ----------------------------------------------------------------------------

# ----------------------------------------------------------------------------
n_pass = sum(1 for _, ok in CHECKS if ok)
for name, ok in CHECKS:
    if not ok:
        print("  FAILED:", name)
print("  %d/%d checks PASS" % (n_pass, len(CHECKS)))
print()
print("  Scope statement: every item above is a deterministic exact computation.  B and C")
print("  certify the Euclidean quantum parameters/distances; D retains classical Omega")
print("  comparisons; H checks the old-rule regression, boundary cases, Regime-C witness,")
print("  and exhaustive small-space trace-symplectic dual identities.")
print("  Universal statements (including Theorem 4.3) are PROVED in the manuscript; F and G")
print("  only spot-check proved statements on fixed inputs and verify explicit counterexamples.")
print("  Nothing in this script is a proof of a universal statement.")
sys.exit(0 if n_pass == len(CHECKS) else 1)

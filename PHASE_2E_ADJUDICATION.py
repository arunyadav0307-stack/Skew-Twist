#!/usr/bin/env python3
# PHASE_2E_ADJUDICATION.py  (complete version)
# Phase 2E - focused adjudication for Tasks 1-2. Deterministic, small, targeted.
#  (A) Reproduce CE-T0c(a),(b) and test invariance properties (done below).
#  (B) Adjudicate the (T1) adjoint identity as stated in CT1_AMENDED_THEOREMS.md
#      section 1 vs the identity proved in CT1_FULL_PROOF.md section 3.
#  (C) Adjudicate Lemma (dagger) of CT1_FULL_PROOF.md section 6:
#      "(ab)^dag = lambda^{-1} x a^dag b^dag".  Test in Regime A and Regime B.
#  (D) Adjudicate (C1b)/(C1c): h = g.W, W S-submodule, dim h = dim W - dim Ann(g).
#  (E) Test the NEW Regime-A claim: C^{perp} is a coordinate subspace determined
#      by (pi_1 C, pi_2 C, pi_3 C); h in {0,V}; h=V iff C = A0 x V; h bi-invariant.
#  (F) Test whether nu != lambda is needed for the Regime-A dichotomy (nu = lambda case).
#
#   python3 PHASE_2E_ADJUDICATION.py > PHASE_2E_ADJUDICATION_OUTPUT.txt

import itertools, random
random.seed(20261222)

# ---------------- finite fields ----------------
class GF:
    def __init__(self, p, poly):
        self.p = p; self.poly = poly; self.m = len(poly) - 1
        self.q = p ** self.m
    def add(self, x, y):
        p, m = self.p, self.m; r = 0; d = 1
        for i in range(m):
            r += ((x // d + y // d) % p) * d; d *= p
        return r
    def neg(self, x):
        p, m = self.p, self.m; r = 0; d = 1
        for i in range(m):
            r += ((-(x // d)) % p) * d; d *= p
        return r
    def mul(self, x, y):
        p, m = self.p, self.m
        c = [0] * (2 * m - 1)
        xd = [(x // (p ** i)) % p for i in range(m)]
        yd = [(y // (p ** i)) % p for i in range(m)]
        for i in range(m):
            for j in range(m):
                c[i + j] = (c[i + j] + xd[i] * yd[j]) % p
        for k in range(2 * m - 2, m - 1, -1):
            ck = c[k] % p
            if ck:
                for j in range(m):
                    c[k - m + j] = (c[k - m + j] - ck * self.poly[j]) % p
                c[k] = 0
        r = 0; d = 1
        for i in range(m):
            r += c[i] * d; d *= p
        return r
    def inv(self, x):
        for y in range(1, self.q):
            if self.mul(x, y) == 1:
                return y
        raise ZeroDivisionError(x)
    def ppow(self, x):
        r = 1
        for _ in range(self.p):
            r = self.mul(r, x)
        return r
    def sigma(self, x, kappa):
        r = x
        for _ in range(kappa % self.m):
            r = self.ppow(r)
        return r

F3 = GF(3, (0, 1))      # F3
F4 = GF(2, (1, 1, 1))   # F4 = F2[t]/(t^2+t+1)
F9 = GF(3, (1, 0, 1))   # F9 = F3[t]/(t^2+1)
for F in (F3, F4, F9):
    assert all(F.mul(x, F.inv(x)) == 1 for x in range(1, F.q))
assert F4.mul(2, 2) == 3 and F9.mul(2, 2) == 1 and F9.neg(1) == 2

# ---------------- linear algebra helpers ----------------
def rref(F, rows, ncols):
    R = [list(r) for r in rows if any(v != 0 for v in r)]
    pivs, r = [], 0
    for c in range(ncols):
        p = next((i for i in range(r, len(R)) if R[i][c] != 0), None)
        if p is None: continue
        R[r], R[p] = R[p], R[r]
        iv = F.inv(R[r][c])
        R[r] = [F.mul(v, iv) for v in R[r]]
        for i in range(len(R)):
            if i != r and R[i][c] != 0:
                a = R[i][c]
                R[i] = [F.add(R[i][j], F.neg(F.mul(a, R[r][j]))) for j in range(ncols)]
        pivs.append(c); r += 1
        if r == len(R): break
    return [tuple(v) for v in R[:r]], pivs

def span_basis(F, vecs, ncols):
    R, _ = rref(F, vecs, ncols)
    return list(R)

def nullspace(F, eqs, ncols):
    R, pivs = rref(F, eqs, ncols)
    out = []
    for f in range(ncols):
        if f in pivs: continue
        t = [0] * ncols; t[f] = 1
        for i, p in enumerate(pivs):
            t[p] = F.neg(R[i][f])
        out.append(tuple(t))
    return out

def in_span(F, basis, v):
    ncols = len(v)
    return len(span_basis(F, list(basis) + [v], ncols)) == len(basis)

def inter_basis(F, A, B, ncols):
    k, l = len(A), len(B)
    eqs = []
    for j in range(ncols):
        eqs.append([A[i][j] for i in range(k)] + [F.neg(B[i][j]) for i in range(l)])
    ns = nullspace(F, eqs, k + l)
    vecs = []
    for v in ns:
        x = [0] * ncols
        for i in range(k):
            if v[i]:
                for j in range(ncols):
                    x[j] = F.add(x[j], F.mul(v[i], A[i][j]))
        vecs.append(tuple(x))
    return span_basis(F, vecs, ncols)

# ---------------- the mixed-alphabet model (general kappa) ----------------
class Model:
    def __init__(self, F, n, lam, kappa=0):
        self.F, self.n, self.lam, self.kappa = F, n, lam, kappa
        self.nu = self._nu()
    def _nu(self):
        # nu^sigma = lam^{-1}  =>  nu = (lam^{-1})^{sigma^{-1}}
        F = self.F
        linv = F.inv(self.lam)
        # find nu with sigma(nu, kappa) == lam^{-1}; sigma is x -> x^{p^kappa}, bijective
        for y in range(1, F.q):
            if F.sigma(y, self.kappa) == linv:
                return y
        raise ValueError("no nu")
    def T(self, mu, v):
        F, n = self.F, self.n
        return (F.mul(mu, v[n - 1]),) + v[:n - 1]
    def Tlam(self, v): return self.T(self.lam, v)
    def Tnu(self, v):  return self.T(self.nu, v)
    def rho(self, mu, w):
        n = self.n
        return self.T(mu, w[:n]) + self.T(mu, w[n:2*n]) + self.T(mu, w[2*n:])
    def rho_lam(self, w): return self.rho(self.lam, w)
    def rho_nu(self, w):  return self.rho(self.nu, w)
    def sig(self, x): return self.F.sigma(x, self.kappa)
    def dagger(self, w):
        """w^dag on S: w^dag_i = sigma(w_{n-1-i}) (kappa-twisted reciprocal)."""
        F, n = self.F, self.n
        return tuple(self.sig(w[n - 1 - i]) for i in range(n))
    def inner(self, u, w):
        """<u,w>_sigma = sum u_i sigma(w_i)."""
        F, n = self.F, self.n
        s = 0
        for i in range(n):
            s = F.add(s, F.mul(u[i], self.sig(w[i])))
        return s
    def phi(self, x, y):
        F, n = self.F, self.n
        p1 = p2 = p3 = 0
        for k in range(n):
            p1 = F.add(p1, F.mul(x[k], self.sig(y[k])))
            p2 = F.add(p2, F.mul(x[n+k], self.sig(y[n+k])))
            p3 = F.add(p3, F.add(F.mul(x[n+k], self.sig(y[2*n+k])),
                                F.mul(x[2*n+k], self.sig(y[n+k]))))
        return (p1, p2, p3)
    def dual_basis(self, C):
        F, n = self.F, self.n; N = 3 * n
        eqs = []
        for c in C:
            for i in range(3):
                eq = []
                for j in range(N):
                    e = tuple(1 if t == j else 0 for t in range(N))
                    eq.append(self.phi(c, e)[i])
                eqs.append(eq)
        return nullspace(F, eqs, N)
    def hull(self, C):
        F, n = self.F, self.n; N = 3 * n
        return inter_basis(F, C, self.dual_basis(C), N)

def code_from_gens(M, gens):
    F, n = M.F, M.n; N = 3 * n
    basis = span_basis(F, gens, N)
    changed = True
    while changed:
        changed = False
        for b in list(basis):
            nb = M.rho_lam(b)
            if not in_span(F, basis, nb):
                basis = span_basis(F, basis + [nb], N); changed = True
    return basis

def is_invariant(F, basis, op):
    return all(in_span(F, basis, op(b)) for b in basis)

def mk(u, d0, d1): return tuple(u) + tuple(d0) + tuple(d1)

def S_mul(M, a, w):
    """S-product of polynomial-tuples a and w (both length n) in S = F[x]/(x^n - lam)."""
    F, n, lam = M.F, M.n, M.lam
    r = [0] * n
    for i in range(n):
        for j in range(n):
            e = i + j
            if e < n:
                r[e] = F.add(r[e], F.mul(a[i], w[j]))
            else:
                r[e - n] = F.add(r[e - n], F.mul(lam, F.mul(a[i], w[j])))
    return tuple(r)

def S_add(M, a, w):
    F, n = M.F, M.n
    return tuple(F.add(a[i], w[i]) for i in range(n))

def S_x(M):
    n = M.n
    return tuple([0] * (n - 1) + [1])

def S_one(M):
    return tuple([1] + [0] * (M.n - 1))

def S_inv(M, a):
    F, n = M.F, M.n
    for b in itertools.product(range(F.q), repeat=n):
        if S_mul(M, a, b) == S_one(M):
            return b
    return None

def irr_xn_minus_lam(M):
    """is x^n - lam irreducible over F? (n=2: no root in F; n=1: always)."""
    F, n, lam = M.F, M.n, M.lam
    if n == 1:
        return True
    if n == 2:
        return all(F.mul(x, x) != lam for x in range(F.q))
    raise NotImplementedError

# =====================================================================
import sys
START = sys.argv[1] if len(sys.argv) > 1 else "A"

if START <= "A":
    print("==== (A) CE-T0c(a),(b) reproduction: F9, n=2, kappa=0, lam=3, nu=6 ====")
M = Model(F9, 2, 3, 0)
assert M.nu == 6
ga = mk((0,0), (0,0), (1,8))
Ca = code_from_gens(M, [ga]); ha = M.hull(Ca)
print("(a) dimC=%d dimh=%d Tlam(h)=h: %s  Tnu(h)=h: %s" % (len(Ca), len(ha),
      is_invariant(F9, ha, M.rho_lam), is_invariant(F9, ha, M.rho_nu)))
gb = [mk((1,0),(0,0),(0,0)), mk((0,1),(0,0),(0,0)), mk((0,0),(1,4),(0,0)),
      mk((0,0),(0,0),(1,0)), mk((0,0),(0,0),(0,1))]
Cb = code_from_gens(M, gb); hb = M.hull(Cb)
print("(b) dimC=%d dimh=%d h=%s" % (len(Cb), len(hb), list(hb)))
print("    Tlam(h)=h: %s (docs claim False)   Tnu(h)=h: %s (docs claim True)" % (
      is_invariant(F9, hb, M.rho_lam), is_invariant(F9, hb, M.rho_nu)))

# =====================================================================
print()
print("==== (B) adjoint identity: stated vs correct ====")
M3 = Model(F4, 3, 1, 0)   # F4, n=3, lam=1, kappa=0 (cyclic); nu = 1
assert M3.nu == 1
# stated (CT1_AMENDED_THEOREMS s1): <T_l x, y> = lam * <x, T_nu y>
# correct (CT1_FULL_PROOF s3):   <T_l x, y> = <x, T_nu^{-1} y>  =  <T_l x, T_nu y> with y->T_nu y
bad_stated = 0; bad_correct = 0; bad_twisted = 0; cnt = 0
F, n = F4, 3
N3 = 3 * n
for trial in range(300):
    x = tuple(random.randrange(4) for _ in range(N3))
    y = tuple(random.randrange(4) for _ in range(N3))
    for blk in range(3):
        u = x[blk*n:(blk+1)*n]; w = y[blk*n:(blk+1)*n]
        lhs = M3.inner(M3.Tlam(u), w)
        rhs_stated = F4.mul(1, M3.inner(u, M3.Tnu(w)))
        # T_nu^{-1}: up-shift with wrap nu^{-1}
        def Tnuinv(v):
            return tuple(list(v[1:]) + [F4.mul(F4.inv(1), v[0])])
        rhs_correct = M3.inner(u, Tnuinv(w))
        rhs_twisted = M3.inner(M3.Tlam(u), M3.Tnu(w))   # = <u,w>
        cnt += 1
        if lhs != rhs_stated: bad_stated += 1
        if lhs != rhs_correct: bad_correct += 1
        if rhs_twisted != M3.inner(u, w): bad_twisted += 1
print("F4, n=3, lam=1, kappa=0, 300 random pairs x 3 blocks (%d checks):" % cnt)
print("  stated '<T_l x,y> = lam<x,T_nu y>'        FAILS %d times" % bad_stated)
print("  correct '<T_l x,y> = <x,T_nu^{-1} y>'     FAILS %d times" % bad_correct)
print("  '<T_l x, T_nu y> = <x,y>'                FAILS %d times" % bad_twisted)
# and the conclusion C^{perp} is nu-QT, on a code
gens3 = [tuple(random.randrange(4) for _ in range(N3)) for _ in range(2)]
C3 = code_from_gens(M3, gens3)
D3 = M3.dual_basis(C3)
print("  C^{perp} is T_nu-invariant (nu-QT): %s" % is_invariant(F4, D3, M3.rho_nu))
# n=1 check of the stated identity
M1 = Model(F4, 1, 2, 0)   # n=1, lam=2, nu = lam^{-1} = 3
u = (1,); w = (1,)
lhs = M1.inner(M1.Tlam(u), w)
print("  n=1, lam=2: stated lhs=%d, stated rhs=%d (equal? %s); correct rhs=%d (equal? %s)" % (
      lhs, F4.mul(2, M1.inner(u, M1.Tnu(w))), lhs == F4.mul(2, M1.inner(u, M1.Tnu(w))),
      M1.inner(u, tuple([F4.mul(F4.inv(3), w[0])])), lhs == M1.inner(u, tuple([F4.mul(F4.inv(3), w[0])]))))

# =====================================================================
print()
print("==== (C) Lemma (dagger): (ab)^dag = lam^{-1} x a^dag b^dag ? ====")
def test_dagger(M, label, trials=200):
    F, n, lam = M.F, M.n, M.lam
    ok = 0; bad = 0; ex = None
    for _ in range(trials):
        a = tuple(random.randrange(F.q) for _ in range(n))
        b = tuple(random.randrange(F.q) for _ in range(n))
        lhs = M.dagger(S_mul(M, a, b))
        rhs = S_mul(M, S_mul(M, S_inv(M, (lam,) + (0,)*(n-1)) if False else tuple([F.inv(lam)] + [0]*(n-1)), S_x(M)), S_mul(M, M.dagger(a), M.dagger(b)))
        # lam^{-1} * x * (a^dag * b^dag)
        lam_inv_x = S_mul(M, tuple([F.inv(lam)] + [0]*(n-1)), S_x(M))
        rhs = S_mul(M, lam_inv_x, S_mul(M, M.dagger(a), M.dagger(b)))
        if lhs == rhs: ok += 1
        else:
            bad += 1
            if ex is None: ex = (a, b, lhs, rhs)
    print("%s (lam=%d, n=%d, kappa=%d): holds %d, FAILS %d" % (label, lam, n, M.kappa, ok, bad))
    if ex:
        print("   counterexample a=%s b=%s: (ab)^dag=%s vs formula=%s" % ex)
    return bad
test_dagger(Model(F9, 2, 3, 0), "Regime B  F9 n=2")
# find Regime A lambdas for F9 n=2
regA = [l for l in range(1, 9) if irr_xn_minus_lam(Model(F9, 2, l, 0))]
print("F9 n=2: x^2 - lam irreducible for lam in", regA)
for l in regA[:3]:
    test_dagger(Model(F9, 2, l, 0), "Regime A  F9 n=2")
test_dagger(Model(F9, 1, 4, 0), "n=1       F9 n=1")
test_dagger(Model(F4, 3, 1, 0), "n=3 cyc   F4 n=3")

# =====================================================================
print()
print("==== (C2) what IS the true dagger rule? (Regime A, F9 n=2) ====")
if regA:
    lA = regA[0]
    MA = Model(F9, 2, lA, 0)
    print("lam = %d (Regime A), S = F9[x]/(x^2-%d), a field." % (lA, lA))
    ratios = {}
    for _ in range(8):
        a = tuple(random.randrange(9) for _ in range(2))
        b = tuple(random.randrange(9) for _ in range(2))
        if a == (0,0) or b == (0,0): continue
        lhs = MA.dagger(S_mul(MA, a, b))
        ab = S_mul(MA, a, b)
        ad, bd = MA.dagger(a), MA.dagger(b)
        # try lhs = c * a^dag * b^dag for some c in S? check c = lam^{-1}x
        prod = S_mul(MA, ad, bd)
        if prod == (0,0): continue
        # solve c*prod = lhs in the field S (n=2, F9[x]/irreducible)
        # c = lhs / prod
        c = S_mul(MA, lhs, S_inv(MA, prod))
        print("   a=%s b=%s: (ab)^dag=%s  a^dag b^dag=%s  ratio c=%s  (lam^{-1}x=%s)" % (
            a, b, lhs, prod, c, S_mul(MA, tuple([F9.inv(lA),0]), S_x(MA))))

# =====================================================================
print()
print("==== (D) (C1b)/(C1c) adjudication: h = g.W ? W S-submodule ? dim h = dim W - dim Ann(g) ? ====")
def W_set(M, g):
    """W = {s in S : g1(g1 s)^dag = 0, g2(g2 s)^dag = 0, g2(g3 s)^dag + g3(g2 s)^dag = 0}"""
    F, n = M.F, M.n
    out = []
    for s in itertools.product(range(F.q), repeat=n):
        if s == (0,)*n:
            out.append(s); continue
        gs1 = S_mul(M, g[0], s); gs2 = S_mul(M, g[1], s); gs3 = S_mul(M, g[2], s)
        c1 = S_mul(M, g[0], M.dagger(gs1))
        c2 = S_mul(M, g[1], M.dagger(gs2))
        c3 = S_add(M, S_mul(M, g[1], M.dagger(gs3)), S_mul(M, g[2], M.dagger(gs2)))
        if c1 == (0,)*n and c2 == (0,)*n and c3 == (0,)*n:
            out.append(s)
    return out

def test_C1(M, label, trials=60):
    F, n = M.F, M.n; N = 3*n
    ok_h = bad_h = 0; ok_sub = bad_sub = 0; ok_dim = bad_dim = 0
    for _ in range(trials):
        g = [tuple(random.randrange(F.q) for _ in range(n)) for _ in range(3)]
        if all(x == (0,)*n for x in g): continue
        gvec = mk(*g)
        C = code_from_gens(M, [gvec])
        h = M.hull(C)
        W = W_set(M, g)
        # g.W as vectors
        gW = span_basis(F, [mk(S_mul(M, g[0], s), S_mul(M, g[1], s), S_mul(M, g[2], s)) for s in W], N)
        if span_basis(F, list(h) + list(gW), N) == span_basis(F, list(h), N) == span_basis(F, list(gW), N):
            ok_h += 1
        else:
            bad_h += 1
        # is W an S-submodule? (closed under multiplication by x = S_x)
        Wb = span_basis(F, list(W), n)
        xW = [S_mul(M, S_x(M), w) for w in Wb]
        if all(in_span(F, Wb, v) for v in xW): ok_sub += 1
        else: bad_sub += 1
        # dim h = dim W - dim Ann(g)
        Ann = [s for s in itertools.product(range(F.q), repeat=n)
               if S_mul(M, g[0], s) == (0,)*n and S_mul(M, g[1], s) == (0,)*n and S_mul(M, g[2], s) == (0,)*n]
        dimW = len(Wb); dimAnn = len(span_basis(F, Ann, n))
        if len(h) == dimW - dimAnn: ok_dim += 1
        else: bad_dim += 1
    print("%s: h=g.W ok %d / bad %d ; W S-submodule ok %d / bad %d ; dim h = dimW - dimAnn(g) ok %d / bad %d" % (
        label, ok_h, bad_h, ok_sub, bad_sub, ok_dim, bad_dim))
test_C1(Model(F9, 2, 3, 0), "Regime B F9 n=2 lam=3", 40)
if regA:
    test_C1(Model(F9, 2, regA[0], 0), "Regime A F9 n=2 lam=%d" % regA[0], 40)

# =====================================================================
print()
print("==== (E) NEW Regime-A claim: C^{perp} coordinate structure; dichotomy; bi-invariance ====")
def coord_pattern(M, C):
    """(a,b,c) = (pi_i C != 0) for an S-subspace C of S^3 (generator span suffices)."""
    F, n = M.F, M.n; N = 3*n
    a = any(any(v != 0 for v in g[:n]) for g in C)
    b = any(any(v != 0 for v in g[n:2*n]) for g in C)
    c = any(any(v != 0 for v in g[2*n:]) for g in C)
    return (a, b, c)

def expected_dual_basis(M, pat):
    """predicted C^{perp} basis from pattern (a,b,c): coordinate subspace."""
    F, n = M.F, M.n; N = 3*n
    a, b, c = pat
    free1 = not a
    free2 = not (b or c)
    free3 = not b
    out = []
    for i, free in enumerate([free1, free2, free3]):
        if free:
            for k in range(n):
                v = [0] * N; v[i*n + k] = 1
                out.append(tuple(v))
    return out

def is_V(F, n, H):
    """H == V = {(0|v beta)} = {(0,0,beta)} in Phi-coords: y1=0, y2=0, y3 free."""
    V = span_basis(F, [tuple(1 if j == 2*n + k else 0 for j in range(3*n)) for k in range(n)], 3*n)
    return (len(H) == len(V) and
            span_basis(F, list(H) + list(V), 3*n) == span_basis(F, list(V), 3*n))

def is_A0xV(M, C):
    """C == A0 x V for some lambda-QT code A0 <= F^n, i.e. C = {(a|v d1): a in A0}
    <=> every c in C has zero d0-part and C = pi1(C) x V."""
    F, n = M.F, M.n; N = 3*n
    if any(any(v != 0 for v in g[n:2*n]) for g in C):
        return False   # some element has nonzero d0-part
    # C <= {y: y^2 = 0}; need C = {(a, 0, d1): a in A0} where A0 = pi1(C) S-submodule
    # since S is a field here (Regime A), A0 in {0, F^n}; check C == pi1(C) x S^... :
    # C = A0 x V means for all a in A0, all d1: (a,0,d1) in C.
    # A0 = projection of C; since C is S-subspace and <= {y2=0}:
    # C = pi1(C) x pi3(C) automatically (S-subspace with y2=0).
    # A0 x V requires pi3(C) = S (whole) and C = pi1(C) x S.
    pi1 = span_basis(F, [tuple(g[:n]) for g in C], n)
    pi3 = span_basis(F, [tuple(g[2*n:]) for g in C], n)
    # C = A0 x V  <=>  C == span{ (a,0,d1) : a in A0, d1 in S } where A0 = pi1(C)
    gens = []
    for a in pi1:
        for d1 in itertools.product(range(F.q), repeat=n):
            gens.append(tuple(a) + tuple([0]*n) + tuple(d1))
    if not gens:
        # A0 = 0: C must be 0? but C = V has pi1 = 0, pi3 = S -> A0 x V = V != 0
        return False
    AV = span_basis(F, gens, N)
    return span_basis(F, list(C) + list(AV), N) == span_basis(F, list(C), N) == AV

def test_regimeA(M, label, trials=150, exhaustive_small=True):
    F, n = M.F, M.n; N = 3*n
    assert irr_xn_minus_lam(M)
    ok_dual = bad_dual = 0; ok_dich = bad_dich = 0; ok_iff = bad_iff = 0
    ok_bi = bad_bi = 0; tested = 0
    def check(C):
        nonlocal ok_dual, bad_dual, ok_dich, bad_dich, ok_iff, bad_iff, ok_bi, bad_bi, tested
        tested += 1
        D = M.dual_basis(C)
        pat = coord_pattern(M, C)
        exp = expected_dual_basis(M, pat)
        if span_basis(F, list(D) + list(exp), N) == span_basis(F, list(D), N) == span_basis(F, list(exp), N):
            ok_dual += 1
        else:
            bad_dual += 1
            if bad_dual <= 3:
                print("   DUAL MISMATCH C=%s pat=%s dual=%s expected=%s" % (C, pat, list(D), exp))
        h = M.hull(C)
        Vcase = is_V(F, n, h); zero = (len(h) == 0)
        if Vcase or zero: ok_dich += 1
        else:
            bad_dich += 1
            if bad_dich <= 3: print("   DICHOTOMY FAIL C=%s h=%s" % (C, list(h)))
        if Vcase == is_A0xV(M, C): ok_iff += 1
        else:
            bad_iff += 1
            if bad_iff <= 3: print("   IFF FAIL C=%s h=%s isV=%s isA0xV=%s" % (C, list(h), Vcase, is_A0xV(M, C)))
        if is_invariant(F, h, M.rho_lam) and is_invariant(F, h, M.rho_nu): ok_bi += 1
        else: bad_bi += 1
    # exhaustive for tiny cases
    if exhaustive_small and F.q ** N <= 800:
        allv = [tuple(v) for v in itertools.product(range(F.q), repeat=N)]
        for k in range(0, 3):
            for combo in itertools.combinations(allv, k):
                C = code_from_gens(M, list(combo))
                check(C)
    else:
        for _ in range(trials):
            r = random.randint(1, 3)
            gens = [tuple(random.randrange(F.q) for _ in range(N)) for _ in range(r)]
            C = code_from_gens(M, gens)
            check(C)
    print("%s: %d codes | dual-coord ok %d bad %d | dichotomy ok %d bad %d | iff ok %d bad %d | bi-inv ok %d bad %d" % (
        label, tested, ok_dual, bad_dual, ok_dich, bad_dich, ok_iff, bad_iff, ok_bi, bad_bi))

if regA:
    test_regimeA(Model(F9, 2, regA[0], 0), "Regime A F9 n=2 lam=%d kappa=0" % regA[0])
# exhaustive n=1 Regime A over F9 (lam arbitrary, kappa=0)
test_regimeA(Model(F9, 1, 4, 0), "Regime A F9 n=1 lam=4 kappa=0 (random 400)", 400, exhaustive_small=False)
test_regimeA(Model(F3, 1, 2, 0), "Regime A F3 n=1 lam=2 kappa=0 (EXHAUSTIVE k<=2)")
test_regimeA(Model(F4, 1, 3, 0), "Regime A F4 n=1 lam=3 kappa=0 (EXHAUSTIVE k<=2)")
# Regime A with kappa != 0: F9 has m=2, kappa=1 -> sigma(x) = x^3
if regA:
    test_regimeA(Model(F9, 2, regA[0], 1), "Regime A F9 n=2 lam=%d kappa=1" % regA[0], 100)
test_regimeA(Model(F9, 1, 4, 1), "Regime A F9 n=1 lam=4 kappa=1 (random 400)", 400, exhaustive_small=False)

# =====================================================================
print()
print("==== (F) nu = lambda case in Regime A (kappa=0, lam^2 = 1, lam != 1) ====")
# need x^n - lam irreducible and lam^2 = 1, lam != 1: lam = -1 in char != 2
for Fq_, lam_ in [(F3, 2), (F9, 2)]:
    Mn = Model(Fq_, 2, lam_, 0)
    print("F%s n=2 lam=%d: nu=%d (nu==lam: %s), x^2-lam irreducible: %s" % (
        "3" if Fq_ is F3 else "9", lam_, Mn.nu, Mn.nu == lam_, irr_xn_minus_lam(Mn)))
    if irr_xn_minus_lam(Mn) and Mn.nu == lam_:
        test_regimeA(Mn, "Regime A nu=lam F%s n=2 lam=%d" % ("3" if Fq_ is F3 else "9", lam_), 80)

print()
print("==== done ====")

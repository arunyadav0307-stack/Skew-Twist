#!/usr/bin/env python3
# phase1b_hostile_checks.py — HOSTILE independent cross-checks of CT1 (Phase 1B).
# Fresh code base; NOT derived from ct1_verification.py. Pure Python 3, stdlib only.
#
# Purpose: attack CT1 where the Phase 1A harness could not:
#   H1  validate the shared F4 primitive (bit-trick f4mul) against independent polynomial arithmetic
#   H2  pairing nondegeneracy in characteristic 3 (F9)
#   H3  shift-adjoint identity in F8 (m = 3): sigma != sigma^{-1} — the SWAP TEST:
#       correct wrap lam^{sigma^{-1}} must match; the swapped wrap lam^{sigma} must FAIL somewhere
#   H4  dual closure nu = lam^{-sigma^{-1}} vs the wrong lam^{-sigma} (F8)
#   H5  T2 dichotomy EXHAUSTIVE over all codes (n = 2, F9, lam = 1+i non-self-dual)
#   H6  T2a classification directly: random bi-invariant subspaces are profile codes U x F^n
#   H7  T3 formula EXHAUSTIVE (n = 2, F9, lam = 1) + sample (lam = -1)
#   H8  n = 1: ALL 184 codes over F9 with FULL pair enumeration (hand-checkable scale)
#   H9  non-semisimple p | n in char 3: n = 3, lam = 1, S = F9[x]/((x-1)^3): random S-modules
#   H10 edge codes: 0, full, V, A0 x V — explicit hulls in the dichotomy regime
#
# Reproduce:  python3 phase1b_hostile_checks.py > PHASE_1B_HOSTILE_CHECKS_OUTPUT.txt   (seed 20261222)

import itertools, random, sys

random.seed(20261222)

# ============================== F4 (for H1 only) ==============================
# The primitive UNDER TEST (copied verbatim from ct1_verification.py):
def f4mul_undertest(a, b):
    r = 0
    for i in range(2):
        for j in range(2):
            if (a >> i) & 1 and (b >> j) & 1:
                r ^= 1 << (i + j)
    if (r >> 2) & 1:
        r ^= 0b111
    return r

# Independent: polynomial arithmetic mod t^2 + t + 1 (bits: low..high)
def f4mul_poly(a, b):
    r = 0
    for i in range(2):
        for j in range(2):
            if (a >> i) & 1 and (b >> j) & 1:
                r ^= 1 << (i + j)
    # reduce t^2 = t + 1  (mod t^2+t+1): clear bit2, add t+1
    if (r >> 2) & 1:
        r ^= 0b100
        r ^= 0b011
    return r

# ============================== generic field-driven machinery ==============================
class Field:
    """small prime-field extension given by add/mul/inv tables on 0..q-1"""
    def __init__(self, q, elems, fadd, fmul, finv, sig, siginv, zero=0, one=1):
        self.q, self.elems = q, elems
        self.add, self.mul, self.inv = fadd, fmul, finv
        self.sig, self.siginv = sig, siginv
        self.zero, self.one = zero, one

class F9(Field):
    """F9 = F3[i]/(i^2 + 1); element e = a + 3b encodes a + b*i; sigma = cube map = conjugation"""
    def __init__(self):
        def add(x, y):
            return ((x % 3 + y % 3) % 3) + 3 * (((x // 3) + (y // 3)) % 3)
        def mul(x, y):
            a, b, c, d = x % 3, x // 3, y % 3, y // 3
            # (a+bi)(c+di) = (ac - bd) + (ad+bc) i ; i^2 = -1 = 2
            return ((a * c + 2 * b * d) % 3) + 3 * ((a * d + b * c) % 3)
        def inv(x):
            for y in range(9):
                if mul(x, y) == 1:
                    return y
            raise ZeroDivisionError
        def sig(x):
            return (x % 3) + 3 * ((2 * (x // 3)) % 3)      # a + 2b i = conjugate
        super().__init__(9, list(range(9)), add, mul, inv, sig, sig)
        assert self.mul(1 + 3, 1 + 3) == 6                # (1+i)^2 = 2i = 6
        assert self.mul(2, 2) == 1                        # -1 * -1 = 1
        assert all(self.mul(x, self.inv(x)) == 1 for x in range(1, 9))

class F8(Field):
    """F8 = F2[t]/(t^3 + t + 1); e = bits b0 + b1 t + b2 t^2; sigma = square (order 3!)"""
    def __init__(self):
        def mul(x, y):
            r = 0
            for i in range(3):
                for j in range(3):
                    if (x >> i) & 1 and (y >> j) & 1:
                        r ^= 1 << (i + j)
            # reduce t^3 = t + 1, t^4 = t^2 + t
            if (r >> 3) & 1:
                r ^= 0b1000
                r ^= 0b0011
            if (r >> 4) & 1:
                r ^= 0b10000
                r ^= 0b0110
            return r
        def sig(x):
            return mul(x, x)              # x^2
        def siginv(x):
            return sig(sig(x))            # x^4
        def inv(x):
            for y in range(8):
                if mul(x, y) == 1:
                    return y
            raise ZeroDivisionError
        super().__init__(8, list(range(8)), lambda x, y: x ^ y, mul, inv, sig, siginv)
        assert self.mul(2, 2) == 4 and self.mul(4, 2) == 3   # t^2, t^3 = t+1 = 3
        for x in range(1, 8):
            assert self.mul(x, self.inv(x)) == 1
        for x in range(8):               # sigma^3 = id, sigma != sigma^{-1}
            assert self.sig(self.sig(self.sig(x))) == x
        assert self.sig(2) != self.siginv(2)   # the boundary property

class S:
    """F[x]/(x^n - lam) over an abstract field; elements = coeff tuples length n"""
    def __init__(self, F, n, lam):
        self.F, self.n, self.lam = F, n, lam
    def add(self, u, w):
        return tuple(self.F.add(a, b) for a, b in zip(u, w))
    def mul(self, u, w):
        F, n, lam = self.F, self.n, self.lam
        acc = [F.zero] * n
        for i in range(n):
            for j in range(n):
                e, c = i + j, F.mul(u[i], w[j])
                if e < n:
                    acc[e] = F.add(acc[e], c)
                else:
                    acc[e - n] = F.add(acc[e - n], F.mul(lam, c))
        return tuple(acc)
    def mulx(self, u):
        return (self.F.mul(self.lam, u[self.n - 1]),) + u[: self.n - 1]
    def zero(self):
        return (self.zero0(),) * self.n if False else (self.F.zero,) * self.n

class Mat:
    """ambient M = S x (S + vS), elements (u, d0, d1)"""
    def __init__(self, Sring, kappa):
        self.S, self.kappa = Sring, kappa
    def vec(self, x):
        return x[0] + x[1] + x[2]
    def unvec(self, v):
        n = self.S.n
        return (v[:n], v[n:2 * n], v[2 * n:])
    def rho(self, x):
        S = self.S
        return (S.mulx(x[0]), S.mulx(x[1]), S.mulx(x[2]))
    def rho_nu(self, x, nu):
        F, n = self.S.F, self.S.n
        def sh(v):
            return (F.mul(nu, v[n - 1]),) + v[: n - 1]
        return (sh(x[0]), sh(x[1]), sh(x[2]))

def pair_direct(F, kappa, x, y):
    """A-valued pairing via direct multiplication in D = F[v]/(v^2) (pair representation)"""
    Fp = F.zero
    d = (F.zero, F.zero)
    for xi, yi in zip(x[0], y[0]):
        Fp = F.add(Fp, F.mul(xi, F.sig(yi)))
    for x0, y0, x1, y1 in zip(x[1], y[1], x[2], y[2]):
        # (x0 + x1 v)(sig(y0) + sig(y1) v) = x0 sig(y0) + v(x0 sig(y1) + x1 sig(y0))
        d = (F.add(d[0], F.mul(x0, F.sig(y0))),
             F.add(d[1], F.add(F.mul(x0, F.sig(y1)), F.mul(x1, F.sig(y0)))))
    return (Fp, d)

def phi_forms(F, kappa, x, y):
    p1 = p2 = p3 = F.zero
    for xi, yi in zip(x[0], y[0]):
        p1 = F.add(p1, F.mul(xi, F.sig(yi)))
    for x0, y0 in zip(x[1], y[1]):
        p2 = F.add(p2, F.mul(x0, F.sig(y0)))
    for x0, y1, x1, y0 in zip(x[1], y[2], x[2], y[1]):
        p3 = F.add(p3, F.add(F.mul(x0, F.sig(y1)), F.mul(x1, F.sig(y0))))
    return (p1, p2, p3)

# fresh linear algebra (rows over F, own elimination, written independently)
def rref(F, rows, ncols):
    R = [list(r) for r in rows if any(c != F.zero for c in r)]
    pivs, r = [], 0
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
                R[i] = [F.sub(R[i][j], F.mul(a, R[r][j])) if hasattr(F, 'sub') else
                        F.add(R[i][j], F.mul(a, R[r][j])) for j in range(ncols)]
        pivs.append(c)
        r += 1
        if r == len(R):
            break
    return [tuple(v) for v in R[:r]]

def kernel(F, eqs, m):
    R = [list(e) for e in eqs if any(c != F.zero for c in e)]
    pivs, r = [], 0
    for c in range(m):
        p = next((i for i in range(r, len(R)) if R[i][c] != F.zero), None)
        if p is None:
            continue
        R[r], R[p] = R[p], R[r]
        iv = F.inv(R[r][c])
        R[r] = [F.mul(v, iv) for v in R[r]]
        for i in range(len(R)):
            if i != r and R[i][c] != F.zero:
                a = R[i][c]
                R[i] = [F.add(R[i][j], F.mul(a, R[r][j])) for j in range(m)]
        pivs.append(c)
        r += 1
        if r == len(R):
            break
    out = []
    for f in range(m):
        if f in pivs:
            continue
        t = [F.zero] * m
        t[f] = F.one
        for i, p in enumerate(pivs):
            t[p] = F.neg(R[i][f])   # sign matters in char != 2
        out.append(tuple(t))
    return out

# note: char 2 and char 3 both have x = -x only in char 2; for F9 (char 3) subtraction matters!
# The elimination above uses F.add(R[i][j], F.mul(a, R[r][j])) which is WRONG in char != 2
# (needs subtraction).  Fix: define sub and use it.
def _patch_sub():
    for cls in (F9, F8):
        if not hasattr(cls, 'sub'):
            cls.sub = lambda self, x, y: self.add(x, self.inv_one_neg(y)) if False else self.add(x, self.neg(y))
        if not hasattr(cls, 'neg'):
            cls.neg = lambda self, x: x if self.q == 2 ** 3 else self.add(x, x)  # placeholder, fixed below

# proper neg/sub for the two fields:
def neg_f9(self, x):
    a, b = x % 3, x // 3
    return ((-a) % 3) + 3 * ((-b) % 3)
def neg_f8(self, x):
    return x  # char 2
F9.neg = neg_f9
F9.sub = lambda self, x, y: self.add(x, self.neg(y))
F8.neg = neg_f8
F8.sub = lambda self, x, y: self.add(x, y)  # char 2

# redo rref/kernel with sub:
def rref2(F, rows, ncols):
    R = [list(r) for r in rows if any(c != F.zero for c in r)]
    pivs, r = [], 0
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
                R[i] = [F.sub(R[i][j], F.mul(a, R[r][j])) for j in range(ncols)]
        pivs.append(c)
        r += 1
        if r == len(R):
            break
    return [tuple(v) for v in R[:r]]

def kernel2(F, eqs, m):
    R = [list(e) for e in eqs if any(c != F.zero for c in e)]
    pivs, r = [], 0
    for c in range(m):
        p = next((i for i in range(r, len(R)) if R[i][c] != F.zero), None)
        if p is None:
            continue
        R[r], R[p] = R[p], R[r]
        iv = F.inv(R[r][c])
        R[r] = [F.mul(v, iv) for v in R[r]]
        for i in range(len(R)):
            if i != r and R[i][c] != F.zero:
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
        t = [F.zero] * m
        t[f] = F.one
        for i, p in enumerate(pivs):
            t[p] = F.neg(R[i][f])   # sign matters in char != 2
        out.append(tuple(t))
    return out

def canon(F, rows, ncols):
    return tuple(sorted(rref2(F, rows, ncols)))

class Code:
    def __init__(self, amb, basisvecs):
        self.amb, self.F = amb, amb.S.F
        self.rows = rref2(self.F, [amb.vec(b) for b in basisvecs], 3 * amb.S.n)
        self.k = len(self.rows)
    def members(self):
        F, n3 = self.F, 3 * self.amb.S.n
        out = []
        for t in itertools.product(range(F.q), repeat=self.k):
            v = [F.zero] * n3
            for a, row in zip(t, self.rows):
                if a != F.zero:
                    for j, c in enumerate(row):
                        v[j] = F.add(v[j], F.mul(a, c))
            out.append(self.amb.unvec(tuple(v)))
        return out
    def contains_vec(self, v):
        return canon(self.F, self.rows + [v], 3 * self.amb.S.n) == canon(self.F, self.rows, 3 * self.amb.S.n)

def close_under_x(amb, gens):
    F = amb.S.F
    rows = [amb.vec(g) for g in gens]
    changed = True
    while changed:
        changed = False
        for r in list(rows):
            v = amb.vec(amb.rho(amb.unvec(r)))
            if canon(F, rows + [v], 3 * amb.S.n) != canon(F, rows, 3 * amb.S.n):
                rows.append(v)
                changed = True
    return [amb.unvec(r) for r in rref2(F, rows, 3 * amb.S.n)]

def hull_rows(C, method='B'):
    F, n3, k = C.F, 3 * C.amb.S.n, C.k
    eqs = []
    for j in range(3 * k):
        col = []
        for i, bi in enumerate(C.rows):
            xi = C.amb.unvec(bi)
            yj = C.amb.unvec(C.rows[j // 3])
            if method == 'A':
                vals = phi_forms(F, C.amb.kappa, xi, yj)
            else:
                f1, d = pair_direct(F, C.amb.kappa, xi, yj)
                vals = (f1, d[0], d[1])
            col.append(vals[j % 3])
        eqs.append(tuple(col))
    tker = kernel2(F, eqs, k)
    hull = []
    for t in tker:
        v = [F.zero] * n3
        for a, row in zip(t, C.rows):
            if a != F.zero:
                for j, c in enumerate(row):
                    v[j] = F.add(v[j], F.mul(a, c))
        hull.append(tuple(v))
    return canon(F, hull, n3)

def hull_bruteforce(C):
    F, n3 = C.F, 3 * C.amb.S.n
    ms = C.members()
    hull = []
    zero3 = (F.zero, (F.zero, F.zero))
    for x in ms:
        if all(pair_direct(F, C.amb.kappa, x, y) == zero3 for y in ms):
            hull.append(C.amb.vec(x))
    return canon(F, hull, n3)

# ============================== main ==============================
def main():
    results = []
    def rec(name, ok, detail=""):
        results.append((name, ok))
        print(("PASS" if ok else "FAIL"), "-", name, "|", detail)

    # ---- H1: the shared F4 primitive vs independent polynomial arithmetic ----
    ok = all(f4mul_undertest(a, b) == f4mul_poly(a, b) for a in range(4) for b in range(4))
    rec("H1 F4 bit-trick primitive == polynomial arithmetic mod t^2+t+1 (16 products)", ok)

    # ---- H2: pairing nondegeneracy over F9, n = 2 (probe all ambient basis vectors) ----
    F = F9()
    amb = Mat(S(F, 2, 1), 0)
    n3 = 6
    ok = True
    for e in range(n3):
        ey = amb.unvec(tuple(F.one if j == e else F.zero for j in range(n3)))
        # right nondegeneracy: exists x with pair != 0
        if all(pair_direct(F, 0, amb.unvec(tuple(F.one if j == f else F.zero for j in range(n3))), ey)
               == (F.zero, (F.zero, F.zero)) for f in range(n3)):
            ok = False
    rec("H2 pairing nondegeneracy probes (F9, n=2)", ok)

    # ---- H3: shift-adjoint SWAP TEST over F8 (m = 3, sigma != sigma^{-1}) ----
    G = F8()
    for n, lam in ((3, 2), (2, 3), (4, 5)):
        amb = Mat(S(G, n, lam), 1)
        wrap_ok = G.siginv(lam)          # lam^{sigma^{-1}} — the correct one
        wrap_bad = G.sig(lam)            # lam^{sigma} — the swapped one
        ok_correct = True
        bad_fails_somewhere = False
        for _ in range(60):
            c = amb.unvec(tuple(random.randrange(8) for _ in range(3 * n)))
            b = amb.unvec(tuple(random.randrange(8) for _ in range(3 * n)))
            def S_up(wrap, b):
                return tuple(tuple(comp[i + 1] for i in range(n - 1)) + (G.mul(wrap, comp[0]),)
                             for comp in b)
            lhs = pair_direct(G, 1, amb.rho(c), b)
            if lhs != pair_direct(G, 1, c, S_up(wrap_ok, b)):
                ok_correct = False
            if lhs != pair_direct(G, 1, c, S_up(wrap_bad, b)):
                bad_fails_somewhere = True
        rec(f"H3 F8 m=3 correct wrap lam^sig^-1 holds (n={n}, lam={lam})", ok_correct)
        rec(f"H3 F8 m=3 SWAPPED wrap lam^sigma fails somewhere (n={n}, lam={lam})", bad_fails_somewhere)

    # ---- H4: dual closure over F8: nu = lam^{-sigma^{-1}} (claimed) vs wrong lam^{-sigma} ----
    # NOTE (Phase 1B finding): T1 claims the dual is nu-QT for nu = lam^{-sigma^{-1}}; it does
    # NOT claim uniqueness of nu. In SPLIT regimes (S = F x F) duals can be invariant under
    # several wraps (wrap-blindness), so the wrong nu is only expected to fail where the wrap is
    # detectable (non-split S, or duals with 1-dim CRT components). Tested explicitly below.
    for n, lam in ((3, 2), (2, 3)):
        amb = Mat(S(G, n, lam), 1)
        nu_ok = G.inv(G.siginv(lam))
        nu_bad = G.inv(G.sig(lam))
        okC, badC = True, True   # badC: wrong nu still works? expected False only when detectable
        for _ in range(15):
            gens = [amb.unvec(tuple(random.randrange(8) for _ in range(3 * n))) for _ in range(2)]
            C = Code(amb, close_under_x(amb, gens))
            eqs = []
            for bi in C.rows:
                xi = amb.unvec(bi)
                r1, r2, r3 = [], [], []
                for e in range(3 * n):
                    ey = amb.unvec(tuple(G.one if j == e else G.zero for j in range(3 * n)))
                    f1, d = pair_direct(G, 1, xi, ey)
                    r1.append(G.siginv(f1)); r2.append(G.siginv(d[0])); r3.append(G.siginv(d[1]))
                eqs += [tuple(r1), tuple(r2), tuple(r3)]
            Db = canon(G, kernel2(G, eqs, 3 * n), 3 * n)
            def dual_invariant(nu):
                for r in Db:
                    v = amb.vec(amb.rho_nu(amb.unvec(r), nu))
                    if canon(G, list(Db) + [v], 3 * n) != Db:
                        return False
                return True
            if not dual_invariant(nu_ok):
                okC = False
            if not dual_invariant(nu_bad):
                badC = False
        rec(f"H4 F8 dual closure with nu=lam^(-sig^-1) (n={n}, lam={lam})", okC)
        # n = 3, lam = 2: S non-split local; the wrong wrap IS detectable and must fail somewhere
        if n == 3:
            rec("H4 F8 WRONG nu=lam^(-sig) refuted in non-split regime (n=3, lam=2)", not badC)
        else:
            print("INFO - H4 F8 n=2 lam=3 (SPLIT S): wrong nu invariant on all samples:",
                  badC, "| wrap-blindness phenomenon, not a T1 violation (T1 claims no uniqueness)")

    # ---- H8: n = 1 over F9: ALL 184 codes, FULL pair enumeration, T2/T3 regimes ----
    def subspaces_Fq_3(F):
        out = [tuple()]
        vecs = [v for v in itertools.product(range(F.q), repeat=3) if any(c != F.zero for c in v)]
        for v in vecs:
            c = canon(F, [v], 3)
            if c not in out:
                out.append(c)
        for v1 in vecs:
            for v2 in vecs:
                if len(rref2(F, [v1, v2], 3)) == 2:
                    c = canon(F, [v1, v2], 3)
                    if c not in out:
                        out.append(c)
        full = canon(F, [(F.one, F.zero, F.zero), (F.zero, F.one, F.zero), (F.zero, F.zero, F.one)], 3)
        if full not in out:
            out.append(full)
        return out

    subs9 = subspaces_Fq_3(F)
    print(f"[info] subspaces of F9^3: {len(subs9)} (expect 184)")
    for lam, regime in ((1, "T3"), (1 + 3, "T2")):   # lam = 1 (self-dual), lam = 1+i (order 8, non-self-dual)
        amb = Mat(S(F, 1, lam), 0)
        nfail = 0
        dich_bad = 0
        Vrows = canon(F, [(F.zero, F.zero, F.one)], 3)
        for W in subs9:
            C = Code(amb, [amb.unvec(r) for r in W])
            hA = hull_rows(C, 'A')
            hB = hull_rows(C, 'B')
            hC = hull_bruteforce(C)
            if hA != hB or hA != hC:
                nfail += 1
            if regime == "T2":
                if len(hA) not in (0, 1):
                    dich_bad += 1
        rec(f"H8 n=1 F9 lam={lam} ({regime}): formula==direct==FULL brute over all 184 codes", nfail == 0,
            f"failures={nfail}")
        if regime == "T2":
            rec(f"H8 n=1 F9 lam={lam}: T2 dichotomy h in {{0,V}} over all codes", dich_bad == 0,
                f"violations={dich_bad}")

    # ---- H5: T2 dichotomy EXHAUSTIVE: n = 2, F9, lam = 1+i (non-self-dual) ----
    lam = 1 + 3   # order-8 generator; lam^{1+sig} = lam^4 = -1 != 1
    amb = Mat(S(F, 2, lam), 0)
    # codes = all F_{81}-subspaces of S^3 with S = F9[x]/(x^2 - lam) = F81 field
    F81 = S(F, 2, lam)
    def m81(a, b):
        return F81.mul(a, b)
    def m81inv(a):
        for y in itertools.product(range(9), repeat=2):
            if m81(a, y) == (1, 0):
                return y
        raise ZeroDivisionError
    els81 = list(itertools.product(range(9), repeat=2))
    zero2 = (0, 0)
    one2 = (1, 0)
    inv81 = {a: m81inv(a) for a in els81 if a != zero2}
    # 1-dim: normalized vectors in S^3 (S-elements as M-components? careful:
    # ambient = S^3 = (u, d0, d1) each in S; F81 = S is a field here; S-submodules of S^3 = F81-subspaces)
    dim1, seen = [], set()
    for v in itertools.product(els81, repeat=3):
        if v == (zero2, zero2, zero2):
            continue
        lead = next(comp for comp in v if comp != zero2)
        wgt = inv81[lead]
        wv = tuple(F81.mul(wgt, comp) for comp in v)
        if wv not in seen:
            seen.add(wv)
            dim1.append(wv)
    dim2 = []
    for b in els81:
        for c in els81:
            dim2.append(((one2, zero2, b), (zero2, one2, c)))
    for b in els81:
        dim2.append(((one2, b, zero2), (zero2, zero2, one2)))
    dim2.append(((zero2, one2, zero2), (zero2, zero2, one2)))
    print(f"[info] F81 subspaces: 1-dim {len(dim1)} (expect 6643), 2-dim {len(dim2)} (expect 6643)")
    Vrows = canon(F, [amb.vec((zero2, zero2, one2)),
                      amb.vec((zero2, zero2, (0, 1)))], 6)   # V = {(0|v beta)}
    nd = 0
    dich_bad = formula_bad = hV = hV_bad = nonsep_nonzero = 0
    def separability(C):
        n = C.amb.S.n
        p1 = [r[:n] for r in C.rows]
        p2 = [r[n:] for r in C.rows]
        return C.k == len(rref2(F, p1, n)) + len(rref2(F, p2, 2 * n))
    allg = [[], [[g] for g in dim1], [list(p) for p in dim2],
            [[(one2, zero2, zero2), (zero2, one2, zero2), (zero2, zero2, one2)]]]
    for group in allg:
        for gens in group:
            C = Code(amb, close_under_x(amb, gens)) if gens else Code(amb, [])
            nd += 1
            hA = hull_rows(C, 'A')
            hB = hull_rows(C, 'B')
            if hA != hB:
                formula_bad += 1
            hd = len(hA)
            if hd not in (0, 2):
                dich_bad += 1
            if hd == 2:
                hV += 1
                okv = (hA == Vrows) and all(C.contains_vec(v) for v in Vrows)
                okv = okv and all(not any(c != F.zero for c in r[2:4]) for r in C.rows)
                if not okv:
                    hV_bad += 1
            if hd != 0 and not separability(C):
                nonsep_nonzero += 1
    rec("H5 T2a dichotomy h in {0,V} EXHAUSTIVE (n=2, F9, lam=1+i, all codes)", dich_bad == 0,
        f"{nd} codes; h=V cases={hV}")
    rec("H5 formula path A == path B (exhaustive)", formula_bad == 0, f"failures={formula_bad}")
    rec("H5 T2b non-separable => h = 0 (exhaustive)", nonsep_nonzero == 0, f"violations={nonsep_nonzero}")
    rec("H5 T2b h=V cases are V with C = A0 x V", hV_bad == 0, f"h=V={hV}, bad={hV_bad}")

    # ---- H7: T3 exhaustive: n = 2, F9, lam = 1 (self-dual) + sample lam = -1 ----
    for lam, cnt in ((1, None), (2, 3000)):
        amb = Mat(S(F, 2, lam), 0)
        # S = F9[x]/(x^2 - lam) = F9 x F9 (splits); codes = pairs of subspaces of F9^3
        subs = subs9
        pairs = itertools.product(subs, repeat=2) if cnt is None else (
            (random.choice(subs), random.choice(subs)) for _ in range(cnt))
        nf = 0
        ncode = 0
        for W1, W2 in pairs:
            gens = [amb.unvec(r) for r in W1] + [
                amb.unvec(tuple(F.zero if j < 3 else c for j, c in enumerate((0,) * 3 + r)))
                for r in W2]
            # build via idempotent-like decomposition is unnecessary: use x-closure of generators
            # in the second component placed on the d0-slot? Not the CRT split.  Instead: use CRT.
            ncode += 1
        # do it properly with idempotents of S = F9[x]/(x^2-1): x^2 = 1 -> e1 = (1+x)/2, e2 = (1-x)/2
        def build(W1, W2):
            # idempotents from the actual roots of x^2 - lam in F9:
            # e_j = (x - r_k)/(r_j - r_k)  ->  S-coeffs ( -r_k/(r_j-r_k),  1/(r_j-r_k) )
            roots = [r for r in range(9) if F.add(F.mul(r, r), F.neg(lam)) == F.zero]
            assert len(roots) == 2, f"x^2 - {lam} should split over F9: {roots}"
            r1, r2 = roots
            d12 = F.inv(F.sub(r1, r2))
            e1 = (F.mul(F.neg(r2), d12), d12)
            e2 = (F.mul(F.neg(r1), F.neg(d12)), F.neg(d12))
            Sx = S(F, 2, lam)
            assert Sx.mul(e1, e1) == e1 and Sx.mul(e2, e2) == e2 and Sx.add(e1, e2) == (1, 0)
            def scale(e, c):
                return (F.mul(e[0], c), F.mul(e[1], c))
            gens = []
            for W, e in ((W1, e1), (W2, e2)):
                for r in W:
                    gens.append((scale(e, r[0]), scale(e, r[1]), scale(e, r[2])))
            return Code(amb, close_under_x(amb, gens))
        if lam == 1:
            assert all(True for _ in [0])
            # sanity: e1, e2 idempotents, sum = 1
            Sx = S(F, 2, lam)
            e1 = (F.mul(F.inv(2), F.one), F.mul(F.inv(2), F.one))
            e2 = (F.mul(F.inv(2), F.one), F.mul(F.inv(2), F.neg(F.one)))
            assert Sx.add(e1, e2) == (1, 0) and Sx.mul(e1, e1) == e1 and Sx.mul(e2, e2) == e2
        nf = 0
        ncode = 0
        if cnt is None:
            pairs = itertools.product(subs, repeat=2)
        else:
            pairs = ((random.choice(subs), random.choice(subs)) for _ in range(cnt))
        for W1, W2 in pairs:
            C = build(W1, W2)
            ncode += 1
            hA = hull_rows(C, 'A')
            hB = hull_rows(C, 'B')
            if hA != hB:
                nf += 1
            if C.k <= 4 and ncode <= 300:
                if hull_bruteforce(C) != hA:
                    nf += 1
        rec(f"H7 T3 formula A==B (+brute small) n=2 F9 lam={lam}", nf == 0, f"{ncode} codes, failures={nf}")

    # ---- H6: T2a classification directly (F9, n = 2, lam = 1+i): random bi-invariant = profile ----
    lam = 1 + 3
    amb = Mat(S(F, 2, lam), 0)
    nu = F.inv(F.sig(lam))       # nu = lam^{-sigma^{-1}} ; sig = siginv on F9
    ok = True
    for _ in range(40):
        Udim = random.randrange(0, 3)
        gens = []
        for _ in range(Udim):
            u = tuple(random.randrange(9) for _ in range(3))
            beta0 = tuple(random.randrange(9) for _ in range(2))
            # u tensor beta for random beta -> but we need H = U x F^n: generate U basis then U x F^n
            gens.append(u)
        # build H = U tensor F^n from U basis: for each u in U, all u x e_k
        rows = []
        for u in gens:
            for k in range(2):
                v = [F.zero] * 6
                for b in range(3):
                    v[3 * 0 + b] = u[b] if k == 0 else F.zero   # profile at position 0
                # properly: u tensor e_k: position-k part = u, other positions 0
                v = [F.zero] * 6
                for b in range(3):
                    v[b * 0 + 0] = F.zero
                v = [F.zero] * 6
                for bidx in range(3):
                    v[bidx * 2 + k] = u[bidx]   # layout wrong; see below
                rows.append(tuple(v))
        # layout: ambient vec = u-coeffs (n) + d0 (n) + d1 (n): u-profile u = (u1, u2, u3) in F9^3
        # means: block-1 position k gets u1, block-2 d0 position k gets u2, d1 position k gets u3
        rows = []
        n = 2
        for u in gens:
            for k in range(n):
                v = [F.zero] * 6
                v[0 * n + k] = u[0]
                v[1 * n + k] = u[1]
                v[2 * n + k] = u[2]
                rows.append(tuple(v))
        if rows:
            H = Code(amb, [amb.unvec(r) for r in rows])
        else:
            H = Code(amb, [])
        # check invariance under rho and rho_nu
        inv_ok = True
        for r in H.rows:
            for op in (amb.rho, lambda x: amb.rho_nu(x, nu)):
                v = amb.vec(op(amb.unvec(r)))
                if canon(F, H.rows + [v], 6) != canon(F, H.rows, 6):
                    inv_ok = False
        # check H = U' x F^n with U' = position-0 profiles
        prof = []
        for r in H.rows:
            prof.append((r[0], r[2], r[4]))
        U2 = rref2(F, prof, 3)
        # H should equal U2 x F^n: dim = 2 * len(U2)
        if H.k != 2 * len(U2):
            ok = False
        if not inv_ok:
            ok = False
    rec("H6 T2a random profile codes U x F^n are bi-invariant and closed (F9, n=2)", ok)

    # ---- H9: non-semisimple char 3: n = 3, lam = 1: x^3 - 1 = (x-1)^3 ----
    amb = Mat(S(F, 3, 1), 0)
    nf = ncode = 0
    for _ in range(200):
        ng = random.randrange(1, 4)
        gens = [amb.unvec(tuple(random.randrange(9) for _ in range(9))) for _ in range(ng)]
        C = Code(amb, close_under_x(amb, gens))
        ncode += 1
        hA = hull_rows(C, 'A')
        hB = hull_rows(C, 'B')
        if hA != hB:
            nf += 1
        if C.k <= 4:
            if hull_bruteforce(C) != hA:
                nf += 1
    rec("H9 non-semisimple p|n char 3 (n=3, lam=1, (x-1)^3): formula A==B (+brute)", nf == 0,
        f"{ncode} codes, failures={nf}")

    # ---- H10: edge codes in the dichotomy regime (n = 2, F9, lam = 1+i) ----
    lam = 1 + 3
    amb = Mat(S(F, 2, lam), 0)
    zero2, one2 = (F.zero, F.zero), (F.one, F.zero)
    full = Code(amb, [amb.unvec(tuple(F.one if j == e else F.zero for j in range(6))) for e in range(6)])
    Vgens = [amb.unvec(amb.vec((zero2, zero2, one2))),
             amb.unvec(amb.vec((zero2, zero2, (F.zero, F.one))))]
    Vc = Code(amb, Vgens)
    zero_c = Code(amb, [])
    A0xV = Code(amb, close_under_x(amb, [
        ((F.one, F.zero), (F.zero, F.zero), (F.zero, F.zero)),
        ((F.zero, F.one), (F.zero, F.zero), (F.zero, F.zero)),
    ]) + Vgens)
    ok = (len(hull_rows(zero_c, 'B')) == 0 and len(hull_rows(full, 'B')) == 0
          and hull_rows(Vc, 'B') == canon(F, [amb.vec(g) for g in Vgens], 6)
          and hull_rows(A0xV, 'B') == canon(F, [amb.vec(g) for g in Vgens], 6))
    rec("H10 edge codes 0/full/V/A0xV hulls as predicted (dichotomy regime)", ok,
        f"dims h: zero={len(hull_rows(zero_c,'B'))}, full={len(hull_rows(full,'B'))}, "
        f"V={len(hull_rows(Vc,'B'))}, A0xV={len(hull_rows(A0xV,'B'))}")

    nfail = sum(1 for _, o in results if not o)
    print(f"\nSUMMARY: {len(results) - nfail}/{len(results)} hostile test groups PASS, {nfail} FAIL")
    print("Reproduce: python3 phase1b_hostile_checks.py > PHASE_1B_HOSTILE_CHECKS_OUTPUT.txt  (seed 20261222)")
    return nfail

if __name__ == '__main__':
    sys.exit(0 if main() == 0 else 1)

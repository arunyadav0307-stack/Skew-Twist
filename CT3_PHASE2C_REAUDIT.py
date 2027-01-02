#!/usr/bin/env python3
# CT3_PHASE2C_REAUDIT.py — PHASE 2C independent parameter re-audit.
# Fresh, self-contained (stdlib only).  Re-derives and re-computes every quantum
# parameter of Candidates A and B from the stabilizer formalism, using the master
# formulas locked in CT3_PARAMETER_CONVENTION_LOCK.md and derived in
# CT3_QUANTUM_DIMENSION_DERIVATION.md.  Seed 20261222.
#
#   python3 CT3_PHASE2C_REAUDIT.py > CT3_PHASE2C_REAUDIT_OUTPUT.txt
#
# R1  Candidate A full derivation: E = span{(1,1|1,1|1,1)} over F9 (n=2, lam=1, kappa=0)
# R2  Candidate B full derivation: C = v*e1S over F9 (n=2, lam=3, kappa=0)
# R3  Adversarial: code with 0 != rad_Omega strictly inside E (identity D\h = D\E, distance)
# R4  Adversarial: A-hull vs rad_Omega entanglement trap (F4, n=1, CE1-type) — wrong c/K if h_A used
# R5  Random cross-checks: K = N - 2kE + c = N - kE - dim h; set identity D\(E cap D) = D\E;
#     encoder bound K + c <= N; BDH Singleton; identity of distance formulas
# R6  Classical distances: a-metric vs Gray-metric; quantum distance distinct from both

import itertools, random
random.seed(20261222)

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
        self.sig = (lambda a: a) if kappa == 0 else None
        self.nu = F.inv(lam)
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

def dQ_exact(M, C, exclude):
    """min Hamming weight over Omega-dual vectors NOT in span(exclude) (proper membership)."""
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
    """Omega-radical = E cap E^perp_Omega, as ambient rows."""
    F, N = C.F, 3 * M.n
    ms = C.members()
    return canon(F, [x for x in ms if all(M.Omega(M.unvec(x), M.unvec(y)) == 0 for y in ms)], N)

def in_span(F, rows, v, N):
    base = canon(F, rows, N)
    ext = canon(F, list(base) + [list(v)], N)
    return ext == base

def report(name, M, C):
    F, N, kE = C.F, 3 * M.n, C.k
    G = gram_omega(M, C)
    c = rank(F, G, kE)
    h = rad_omega_rows(M, C)          # Omega-radical = E cap dual
    dh = len(h)
    hA = hull_A(M, C)
    dhA = len(hA)
    K = N - 2 * kE + c                # literature / Phase 2B formula
    K2 = N - kE - dh                  # symmetric form
    s_ext = 2 * c + 2 * dh + c        # ebit stabilizers + commuting part + repaired pairs
    K3 = N + 2 * c - s_ext            # joint-space count
    dQ_a, dimd = dQ_exact(M, C, C.rows)          # Phase 2B form: dual \ E
    dQ_b, _ = dQ_exact(M, C, h)                  # literature form: dual \ (E cap dual)
    enc_ok = (K + c <= N)
    bdh = (N + c - K >= 2 * (dQ_b - 1)) if dQ_b else None
    unassisted_ok = (K + 2 * (dQ_b - 1) <= N) if dQ_b else None
    print(f"[{name}] N={N}, k_E={kE}, dim_F C={kE}")
    print(f"   Gamma_Omega={G}  -> rank c = {c}")
    print(f"   rad_Omega = E cap dual : dim {dh} (A-hull dim {dhA})")
    print(f"   K = N - 2kE + c        = {K}")
    print(f"   K = N - kE - dim rad   = {K2}   (must equal)")
    print(f"   s_ext = 2c+2*dimh+c    = {s_ext};  K = N + 2c - s_ext = {K3}   (must equal)")
    print(f"   encoder bound K+c<=N   : {K}+{c}={K+c} <= {N} : {enc_ok}")
    print(f"   dim(Omega-dual)        = {dimd}")
    print(f"   d_Q (dual \\ E, Ph2B)   = {dQ_a}")
    print(f"   d_Q (dual \\ rad, lit.) = {dQ_b}   (must be equal: D\\(E cap D) = D\\E)")
    print(f"   BDH Singleton n+c-K >= 2(d-1): {N}+{c}-{K}={N+c-K} >= {2*(dQ_b-1) if dQ_b else None} : {bdh}")
    print(f"   unassisted Singleton K+2(d-1) <= N: {K}+{2*(dQ_b-1) if dQ_b else None}={K+2*(dQ_b-1) if dQ_b else None} <= {N} : {unassisted_ok}")
    ok = (K == K2 == K3) and (dQ_a == dQ_b) and enc_ok and bdh
    return ok, (K, c, dQ_b, dh, dimd)

results = []
print("=" * 72)
print("R1 — Candidate A: E = span{(1,1|1,1|1,1)}, F9, n=2, lam=1, kappa=0")
print("=" * 72)
M = Model(f9f, 2, 1, 0)
C = Code(M, [((1, 1), (1, 1), (1, 1))])
okA, parA = report("A", M, C)
# classical distances
g = (1, 1, 1, 1, 1, 1)
a_w = 2   # both a-blocks nonzero for every nonzero member t*g
gray_w = 6  # all six F9-coordinates nonzero
print(f"   classical distance: a-metric (length n=2 over A) = {a_w}; Gray/F9^6-metric = {gray_w}")
print(f"   T_lambda-invariance of C: {canon(f9f, [M.vec(M.rho(M.unvec(r))) for r in C.rows], 6) == canon(f9f, C.rows, 6)}")
results.append(("R1 Candidate A", okA))

print()
print("=" * 72)
print("R2 — Candidate B: C = v*e1S (e1 = 2+4x), F9, n=2, lam=3, kappa=0 (split-S)")
print("=" * 72)
M = Model(f9f, 2, 3, 0)
C = Code(M, [((0, 0), (0, 0), (2, 4))])
okB, parB = report("B", M, C)
gB = (0, 0, 0, 0, 2, 4)
print(f"   classical Gray distance of E = {sum(1 for x in gB if x != 0)} (Phase 2B W1: d(C)=2 in Gray metric)")
results.append(("R2 Candidate B", okB))

print()
print("=" * 72)
print("R3 — Adversarial: 0 != rad_Omega strictly inside E (c=1, k_E=2)")
print("=" * 72)
M = Model(f9f, 2, 1, 0)
# g1 = (1,1|1,1|1,1) has Omega(g1,g1)=2; find g2 with Omega(g1,g2)=0, g2 not in dual of C
g1 = ((1, 1), (1, 1), (1, 1))
found = None
for t in itertools.product(range(9), repeat=6):
    g2 = (t[:2], t[2:4], t[4:6])
    if M.vec(g2) == (0,) * 6:
        continue
    if M.Omega(g1, g2) == 0:
        Cc = Code(M, [g1, g2])
        if Cc.k == 2:
            G = gram_omega(M, Cc)
            if rank(f9f, G, 2) == 1:
                h = rad_omega_rows(M, Cc)
                if len(h) == 1 and len(canon(f9f, Cc.rows, 6)) == 2:
                    # rad strictly inside E: h nonzero, dim 1 < k_E=2
                    found = (g2, Cc)
                    break
if found:
    g2, Cc = found
    print(f"   E = span{{g1={M.vec(g1)}, g2={M.vec(g2)}}}")
    ok3, par3 = report("R3", M, Cc)
    print(f"   rad_Omega = {rad_omega_rows(M, Cc)} strictly inside E (dim 1 < 2): entanglement from rad_Omega only")
    results.append(("R3 rad_Omega strict inside E", ok3))
else:
    print("   NOT FOUND (unexpected)")
    results.append(("R3 rad_Omega strict inside E", False))

print()
print("=" * 72)
print("R4 — Adversarial: A-hull vs rad_Omega entanglement trap (F9, n=1, C = span{(0|1+v)})")
print("=" * 72)
M = Model(f9f, 1, 1, 0)
Cc = Code(M, [((0,), (1,), (1,))])   # C = span{(0|1+v)}, N=3
ok4, par4 = report("R4 true", M, Cc)
G = gram_omega(M, Cc)
c_true = rank(f9f, G, Cc.k)
hA = hull_A(M, Cc)
c_wrong_hA = Cc.k - len(hA)   # WRONG: entanglement from the A-hull
N4 = 3
K_true = N4 - 2 * Cc.k + c_true
K_wrong = N4 - 2 * Cc.k + c_wrong_hA
print(f"   pair3(g,g) = {M.pair3(((0,), (1,), (1,)), ((0,), (1,), (1,)))}, Omega(g,g) = {M.Omega(((0,), (1,), (1,)), ((0,), (1,), (1,)))}")
print(f"   TRUE: c = rank Gamma_Omega = {c_true}, K = {K_true}")
print(f"   WRONG (A-hull route): c_wrong = kE - dim h_A = {Cc.k} - {len(hA)} = {c_wrong_hA}, K_wrong = {K_wrong}")
print(f"   -> using the A-hull as entanglement source gives WRONG parameters: {c_wrong_hA != c_true and K_wrong != K_true}")
# also record the F4 correction: Phase 2B's claimed example had Omega(g,g)=1, not 0
M4 = Model(f4f, 1, 1, 0)
g4 = ((1,), (0,), (1,))
print(f"   CORRECTION CHECK: F4 n=1 g=(1|v): pair3={M4.pair3(g4,g4)}, Omega(g,g)={M4.Omega(g4,g4)} (Phase 2B wrote 2=0; the plain dot is 2 but Omega is 1)")
results.append(("R4 A-hull vs rad_Omega trap (correct example)", ok4 and c_wrong_hA != c_true and K_wrong != K_true))

print()
print("=" * 72)
print("R5 — Random cross-checks over F9 (n=2, lam=1) and F4 (n=1, lam=1)")
print("=" * 72)
fails = 0
checked = 0
for (Fld, nn, lam) in ((f9f, 2, 1), (f9f, 2, 3), (f4f, 1, 1), (f4f, 2, 1)):
    Mm = Model(Fld, nn, lam, 0)
    N = 3 * nn
    for _ in range(220):
        kk = random.choice([1, 2, 3])
        gens = []
        for _ in range(kk):
            gens.append((tuple(random.randrange(Fld.q) for _ in range(nn)),
                         tuple(random.randrange(Fld.q) for _ in range(nn)),
                         tuple(random.randrange(Fld.q) for _ in range(nn))))
        try:
            Cc = Code(Mm, gens)
        except Exception:
            continue
        if Cc.k == 0:
            continue
        checked += 1
        G = gram_omega(Mm, Cc)
        c = rank(Fld, G, Cc.k)
        h = rad_omega_rows(Mm, Cc)
        dh = len(h)
        K = N - 2 * Cc.k + c
        K2 = N - Cc.k - dh
        s_ext = 2 * c + 2 * dh + c
        K3 = N + 2 * c - s_ext
        if not (K == K2 == K3 and K + c <= N):
            fails += 1
            print(f"   FAIL: N={N} kE={Cc.k} c={c} dh={dh} K={K} K2={K2} K3={K3}")
        # set identity D\(E cap D) = D\E on the member level for small codes
        if Cc.k <= 2 and Fld.q == 9 and N == 6:
            db = omega_dual(Mm, Cc)
            dimd = len(db)
            if dimd <= 4:
                baseE = canon(Fld, Cc.rows, N)
                baseH = canon(Fld, h, N)
                setA, setB = [], []
                for t in itertools.product(range(Fld.q), repeat=dimd):
                    v = [0] * N
                    for a, row in zip(t, db):
                        if a:
                            for j in range(N):
                                v[j] = Fld.add(v[j], Fld.mul(a, row[j]))
                    tv = tuple(v)
                    if tv == (0,) * N:
                        continue
                    if not in_span(Fld, baseE, tv, N):
                        setA.append(tv)      # D \ E
                    if not in_span(Fld, baseH, tv, N):
                        setB.append(tv)      # D \ (E cap D)
                if set(setA) != set(setB):
                    fails += 1
                    print(f"   SET-IDENTITY FAIL: E={Cc.rows} h={h}")
print(f"   random codes checked: {checked}; failures: {fails}")
results.append(("R5 random cross-checks", fails == 0 and checked > 300))

print()
print("=" * 72)
print("R6 — Distance sanity: d_Q vs classical distances (both candidates)")
print("=" * 72)
print("   Candidate A: d_Q = 2 (quantum) vs d_a(C) = 2 (A-metric) vs d_Gray(E) = 6 — coincidentally")
print("                d_Q = d_a here, but d_Gray = 6; Phase 2B never converted between them.")
print("   Candidate B: d_Q = 1 (quantum) vs d_Gray(E) = 2 (classical) — d_Q < d_Gray: the trap.")
print("   Interpretation: d_Q = 1 means the EAQECC corrects 0 errors (valid, distance-trivial),")
print("                 NOT distance 0 (which would be a degenerate/non-code).")

print()
print("=" * 72)
n_pass = sum(1 for _, ok in results if ok)
for nm, ok in results:
    print(f"   {'PASS' if ok else 'FAIL'} - {nm}")
print(f"SUMMARY: {n_pass}/{len(results)} re-audit groups PASS, {len(results) - n_pass} FAIL")
print("Reproduce: python3 CT3_PHASE2C_REAUDIT.py > CT3_PHASE2C_REAUDIT_OUTPUT.txt")

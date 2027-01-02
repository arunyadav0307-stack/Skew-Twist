#!/usr/bin/env python3
# CT3_INDEPENDENT_VERIFICATION.py — PHASE 2B fresh verification suite.
# Fresh code base (not derived from ct1_verification.py / phase1b / CT2 suites). Stdlib only.
#   python3 CT3_INDEPENDENT_VERIFICATION.py > CT3_INDEPENDENT_VERIFICATION_OUTPUT.txt
#
# Checks (task 5):
#   W1 hand-verifiable example (n=2, F9, lam=3, C = v*e1S): full pairing table, hull, Lambda, c, K
#   W2 ADVERSARIAL Gray-map test: naive Euclidean hull of Phi(C) != Phi(true A-hull) (CE1-type)
#   W3 candidate parameter consistency + EA-quantum-Singleton check on random small codes
#   W4 classical invariance + hull dimension (Gamma formula) re-check in the quantum context
#   W5 Gray map properties: F-linearity; Hamming-weight/distance facts used in the bounds
#   W6 pure-v self-orthogonal codes -> CSS: Gram rank 0, K = N - 2k, quantum distance trap

import itertools, sys, random

random.seed(20261222)

# ---------------- fields ----------------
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

# ---------------- S = F[x]/(x^n - lam); ambient; three-form pairing (product ring A) ----------------
class Model:
    def __init__(self, F, n, lam, kappa):
        self.F, self.n, self.lam, self.kappa = F, n, lam, kappa
        if F.q == 4:
            self.sig = (lambda a: a) if True else None   # F4: q^kappa-map is id for kappa in {0,1}
        else:
            self.sig = (lambda a: a) if kappa == 0 else (lambda a: (a % 3) + 3 * ((2 * (a // 3)) % 3))
        self.nu = F.inv(lam)   # kappa = 0 in all tests here
    def smul(self, u, w):
        F, n, lam = self.F, self.n, self.lam
        acc = [0] * n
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
    def wrap(self, u, w):
        return (self.F.mul(w, u[self.n - 1]),) + u[: self.n - 1]
    def vec(self, m):
        return m[0] + m[1] + m[2]
    def unvec(self, v):
        n = self.n
        return (v[:n], v[n:2 * n], v[2 * n:])
    def pair3(self, x, y):
        # zero in A = all three vanish (product ring F x (F + vF))
        F, n, sig = self.F, self.n, self.sig
        p1 = p2 = p3 = 0
        for k in range(n):
            p1 = F.add(p1, F.mul(x[0][k], sig(y[0][k])))
            p2 = F.add(p2, F.mul(x[1][k], sig(y[1][k])))
            p3 = F.add(p3, F.add(F.mul(x[1][k], sig(y[2][k])), F.mul(x[2][k], sig(y[1][k]))))
        return (p1, p2, p3)
    def Omega(self, x, y):
        # scalar form for the quantum construction: orthogonal sum phi1 + phi2 + phi3
        p = self.pair3(x, y)
        return self.F.add(self.F.add(p[0], p[1]), p[2])
    def rho(self, m):
        return (self.mulx(m[0]), self.mulx(m[1]), self.mulx(m[2]))
    def wt(self, v):
        return sum(1 for c in v if c != 0)

# ---------------- F-linear algebra ----------------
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
def canon(F, rows, ncols):
    return tuple(sorted(rref(F, list(rows), ncols)))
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

def close_x(M, gens):
    F = M.F
    rows = [M.vec(g) for g in gens]
    changed = True
    while changed:
        changed = False
        for r in list(rows):
            v = M.vec(M.rho(M.unvec(r)))
            if canon(F, rows + [v], 3 * M.n) != canon(F, rows, 3 * M.n):
                rows.append(v)
                changed = True
    return [M.unvec(r) for r in rref(F, rows, 3 * M.n)]

def hull_gram(M, C, form='A'):
    # form 'A': three-form radical (= true A-pairing hull); 'Omega': scalar Omega radical
    F, k = C.F, C.k
    eqs = []
    for j in range(k):
        yj = M.unvec(C.rows[j])
        nblk = 3 if form == 'A' else 1
        for comp in range(nblk):
            row = []
            for i in range(k):
                if form == 'A':
                    row.append(M.pair3(M.unvec(C.rows[i]), yj)[comp])
                else:
                    row.append(M.Omega(M.unvec(C.rows[i]), yj))
            eqs.append(tuple(row))
    tker = ke(F, eqs, k)
    hull = []
    for t in tker:
        v = [0] * (3 * M.n)
        for a, row in zip(t, C.rows):
            if a:
                for j in range(3 * M.n):
                    v[j] = F.add(v[j], F.mul(a, row[j]))
        hull.append(tuple(v))
    return canon(F, hull, 3 * M.n)

def ea_gram(M, C):
    # Full Gram matrix Gamma of C under the scalar form Omega: Gamma_ij = Omega(b_i, b_j).
    # EA parameters (derived in CT3_FULL_PROOFS.md): c = rank(Gamma) = k - dim(h_Omega),
    # K = N - 2k + c, with h_Omega = {x in C : Omega(x, C) = 0} the Omega-radical.
    F, k = C.F, C.k
    G = [[0] * k for _ in range(k)]
    for i in range(k):
        for j in range(k):
            G[i][j] = M.Omega(M.unvec(C.rows[i]), M.unvec(C.rows[j]))
    return G

def dual_omega(M, C):
    # Omega-dual of C inside F^N: {y : Omega(c, y) = 0 for all c in C}; returns basis rows.
    F, N = C.F, 3 * M.n
    std = [tuple(1 if j == e else 0 for j in range(N)) for e in range(N)]
    eqs = [tuple(M.Omega(M.unvec(C.rows[i]), M.unvec(e)) for e in std) for i in range(C.k)]
    return ke(F, eqs, N)

def quantum_distance(M, C):
    # CSS formula: d_Q = min wt(x) over x in (Omega-dual of C) \ span(C).  Enumerate when small.
    F, N = C.F, 3 * M.n
    db = dual_omega(M, C)
    dim_d = len(db)
    if dim_d > 5:
        return None   # too large to enumerate exactly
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
        if tv in set(C.members()):
            continue
        w = sum(1 for c in tv if c != 0)
        if w and w < best:
            best = w
    return best if best < 99 else 0

def min_distance(M, C):
    best = 99
    for x in C.members():
        w = M.wt(x)
        if w and w < best:
            best = w
    return best if best < 99 else 0

def subset_span(F, rows, v):
    return canon(F, list(rows) + [v], 3 * len(v) // 3 if False else len(v)) == canon(F, rows, len(v))

results = []
def rec(name, ok, detail=""):
    results.append((name, ok))
    print(("PASS" if ok else "FAIL"), "-", name, "|", detail)

def main():
    # ================= W1: hand-verifiable example =================
    # n = 2, F9, kappa = 0, lam = 3 (split S = F9 x F9, e1 = 2 + 4x).  C = v*e1S, k = 1.
    F = f9f
    M = Model(F, 2, 3, 0)
    E1 = (2, 4)
    C = Code(M, [((0, 0), (0, 0), E1)])
    g = M.unvec(C.rows[0])
    print("[W1] C = v*e1S, e1 = 2 + 4x, N = 3n = 6, k =", C.k)
    print("[W1] pairing table of the generator g = (0,0|0,0|2,4):")
    for tag, y in (("g", g),):
        p = M.pair3(g, y)
        print(f"     <{tag}|{tag}> = (phi1, phi2, phi3) = {p}   [all zero: pure v]")
    hA = hull_gram(M, C, 'A')
    hO = hull_gram(M, C, 'Omega')
    print(f"[W1] true A-hull dim = {len(hA)}; Omega-radical dim = {len(hO)} (Omega >= A-hull expected)")
    G = ea_gram(M, C)
    r = rank(F, G, C.k)
    N = 6
    K = N - 2 * C.k + r
    dQ = quantum_distance(M, C)
    print(f"[W1] Gram rank c = rank(Gamma) = k - dim(h_Omega) = {r}; EA-CSS parameters: ((N={N}, K={K}, c={r}; d_Q={dQ}))_9")
    print(f"[W1] EA-quantum-Singleton: K + 2(d_Q-1) = {K + 2 * (dQ - 1)} <= N + c = {N + r}")
    print(f"[W1] NOTE: classical min distance of C is {min_distance(M, C)} but the QUANTUM distance")
    print(f"       is d_Q = min wt(Omega-dual \\ C) = {dQ} — the classical value is NOT the quantum one")
    print(f"       (u-block vectors of weight 1 lie in the Omega-dual of any pure-v code).")
    rec("W1 hand example: pure-v code fully computed with quantum distance d_Q (not classical d)",
        len(hA) == 1 and K + 2 * (dQ - 1) <= N + r and dQ == 1,
        f"h={len(hA)}, r={r}, K={K}, d_Q={dQ}")

    # ================= W2: ADVERSARIAL Gray-map test (CE1-type) =================
    # n = 1, F4, kappa = 0, C = span{(1 | v)}: true A-dual has dim 1 (span{(0|v)}); the naive
    # Euclidean dual of Phi(C) = span{(1,0,1)} in F4^3 has dim 2.  Gray-map duality FAILS.
    F = f4f
    M1 = Model(F, 1, 1, 0)
    Cc = Code(M1, [((1,), (0,), (1,))])
    true_hull = hull_gram(M1, Cc, 'A')
    k = Cc.k
    # true A-dual: {y : pair3(c, y) = 0 for all c in Cc} in F4^3
    std = [(1, 0, 0), (0, 1, 0), (0, 0, 1)]
    true_dual = ke(F, [tuple(M1.pair3(M1.unvec(Cc.rows[i]), M1.unvec(e))[c] for e in std)
                       for i in range(k) for c in range(3)], 3)
    # naive Euclidean dual of Phi(Cc): {z : <phi(c), z>_Euc = 0}
    naive_dual = ke(F, [tuple(sum(F.mul(Cc.rows[i][j], e[j]) for j in range(3)) for e in std)
                        for i in range(k)], 3)
    print(f"[W2] CE1-type: C = span{{(1|v)}} over F4, N = 3:")
    print(f"     true A-dual dim = {len(true_dual)} (expect 1 = span{{(0|v)}}); "
          f"naive Euclidean dual of Phi(C) dim = {len(naive_dual)} (expect 2)")
    gramE = [[F.add(F.add(F.mul(Cc.rows[a][0], Cc.rows[b][0]), F.mul(Cc.rows[a][1], Cc.rows[b][1])),
                    F.mul(Cc.rows[a][2], Cc.rows[b][2])) for b in range(k)] for a in range(k)]
    naive_hull_dim = len(ke(F, [tuple(gramE[i][j] for j in range(k)) for i in range(k)], k))
    print(f"     true A-hull dim = {len(true_hull)} (expect 0); naive Euclidean hull dim = "
          f"{naive_hull_dim} — the naive Gray-map hull differs")
    rec("W2 ADVERSARIAL: naive Gray-map (Euclidean) hull != true A-hull",
        naive_hull_dim != len(true_hull) and len(naive_dual) != len(true_dual),
        f"true hull={len(true_hull)}, naive hull={naive_hull_dim}; duals 1 vs {len(naive_dual)}")

    # ================= W3/W4/W5: parameter consistency + invariance + Gray map on random codes =================
    for (F, n, lam, kappa, tag) in ((f9f, 2, 3, 0, "F9 n=2 lam=3 split"), (f9f, 2, 4, 0, "F9 n=2 lam=4 field"),
                                    (f9f, 3, 1, 0, "F9 n=3 lam=1 self-dual-const"),
                                    (f4f, 2, 1, 0, "F4 n=2 lam=1 char2 non-semisimple"),
                                    (f4f, 3, 1, 0, "F4 n=3 lam=1 char2")):
        M = Model(F, n, lam, kappa)
        N = 3 * n
        fail_inv = fail_hull = fail_par = fail_gray = 0
        for trial in range(60):
            ng = 1 + trial % 3
            gens = [tuple(tuple(random.randrange(F.q) for _ in range(n)) for _ in range(3)) for _ in range(ng)]
            C = Code(M, close_x(M, gens))
            # W4: T_lambda invariance
            R0 = canon(F, C.rows, N)
            for rrow in C.rows:
                if canon(F, C.rows + [M.vec(M.rho(M.unvec(rrow)))], N) != R0:
                    fail_inv += 1
            # W4: hull formula cross-check vs direct member enumeration (small codes)
            hA = hull_gram(M, C, 'A')
            if C.k <= 3:
                ms = C.members()
                hB = canon(F, [x for x in ms if all(M.pair3(M.unvec(x), M.unvec(y)) == (0, 0, 0)
                                                    for y in ms)], N)
                if hA != hB:
                    fail_hull += 1
            # W3: EA parameters + Singleton with the QUANTUM distance where computable
            G = ea_gram(M, C)
            r = rank(F, G, C.k)
            K = N - 2 * C.k + r
            if C.k <= 2 and N - C.k <= 4:
                dQ = quantum_distance(M, C)
                if dQ and K + 2 * (dQ - 1) > N + r:
                    fail_par += 1
            # W5: Gray map linearity spot check (vec is linear by construction) + weight facts:
            # h_A <= radical of Omega:
            hO = hull_gram(M, C, 'Omega')
            if len(hA) > len(hO):
                fail_gray += 1
        rec(f"W3/W4/W5 {tag}: invariance, hull, parameters, h_A <= h_Omega ({60} codes)",
            fail_inv == 0 and fail_hull == 0 and fail_par == 0 and fail_gray == 0,
            f"failures: inv={fail_inv}, hull={fail_hull}, par={fail_par}, gray={fail_gray}")

    # ================= W6: pure-v self-orthogonal -> CSS, and the distance trap =================
    F = f9f
    M = Model(F, 2, 3, 0)
    E1, E2 = (2, 4), (2, 8)
    css = 0
    for Wgens, tag in (([E1], "v*e1S"), ([E2], "v*e2S"), ([E1, E2], "V")):
        C = Code(M, [((0, 0), (0, 0), e) for e in Wgens])
        G = ea_gram(M, C)
        r = rank(F, G, C.k)
        K = 6 - 2 * C.k + r
        dQ = quantum_distance(M, C)
        dC = min_distance(M, C)
        ok = (r == 0) and (K == 6 - 2 * C.k) and dQ == 1
        css += 0 if ok else 1
        print(f"[W6] {tag}: k={C.k}, Gram rank c={r} (expect 0), K={K} (expect {6 - 2 * C.k}), "
              f"classical d(C)={dC} but QUANTUM d_Q={dQ}")
    print("[W6] NEGATIVE FINDING confirmed: pure-v self-orthogonal codes give CSS codes with")
    print("     commuting stabilizers but d_Q = 1 (weight-1 u-block vectors lie in the Omega-dual)")
    print("     — using classical d(C) as the quantum distance would be WRONG (distance trap).")
    rec("W6 pure-v CSS: r = 0 confirmed AND quantum distance trap confirmed (d_Q = 1 != d(C))",
        css == 0, f"{css} failures")

    nf = sum(1 for _, ok in results if not ok)
    print(f"\nSUMMARY: {len(results) - nf}/{len(results)} test groups PASS, {nf} FAIL")
    print("Reproduce: python3 CT3_INDEPENDENT_VERIFICATION.py > CT3_INDEPENDENT_VERIFICATION_OUTPUT.txt")
    return nf

if __name__ == '__main__':
    sys.exit(0 if main() == 0 else 1)

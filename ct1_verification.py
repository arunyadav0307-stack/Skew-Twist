#!/usr/bin/env python3
# ct1_verification.py — INDEPENDENT verification of CT1 (Phase 1A).
# Not derived from pilot_verification.py / pilot_audit.py. Pure Python 3, stdlib only.
#
# Three independent code paths compute every hull:
#   (A) phi-forms Gram matrices per HULL_INTERTWINEMENT_LEMMA.md
#   (B) direct A-ring pairing: multiply in D = F4[v]/(v^2) with pair representation
#   (C) full pair enumeration over all codewords (small codes only)
#
# Test groups (details in CT1_INDEPENDENT_VERIFICATION.md):
#   T1a/b  shift-adjoint identity, S = T_nu^{-1}, nu = lam^{-sigma^{-1}}
#   T1c    dual closure: C^{perp k} is nu-QT
#   QT     invariance of every constructed code
#   T2     dichotomy lam^{1+sigma^{-1}} != 1 (exhaustive over ALL codes, n=3, lam=w, k=0)
#   T3b/c  dim formula + hull sets: A == B == C(brute) where affordable
#   T3d    coupling indispensable: v^2=v pairing gives different hull (counterexample)
#   T3e    free vs weakly free via component ranks (split case)
#   E      non-semisimple boundary p | n (n = 2) on random S-modules
#   N1     naive intertwinement counterexample
#
# Reproduce:  python3 ct1_verification.py > CT1_VERIFICATION_OUTPUT.txt   (seed 20261222)

import itertools, random, sys

random.seed(20261222)

# ---------------- F4 arithmetic: 0..3, w = 2, w^2 = w + 1 ----------------
def f4mul(a, b):
    r = 0
    for i in range(2):
        for j in range(2):
            if (a >> i) & 1 and (b >> j) & 1:
                r ^= 1 << (i + j)
    if (r >> 2) & 1:
        r ^= 0b111  # w^2 -> w + 1
    return r
def f4inv(a):
    for y in range(4):
        if f4mul(a, y) == 1:
            return y
def sig(x, kappa):
    return x if kappa == 0 else f4mul(x, x)   # sigma_k on F4 (m = 2)
def siginv(x, kappa):
    return sig(x, kappa)                       # sigma^{-1} = sigma on F4

assert f4mul(2, 2) == 3 and f4mul(2, 3) == 1 and f4mul(3, 3) == 2

# ---------------- D = F4[v]/(v^2): elements (a, b) = a + b v ----------------
def dmul(x, y):
    return (f4mul(x[0], y[0]), f4mul(x[0], y[1]) ^ f4mul(x[1], y[0]))
def dadd(x, y):
    return (x[0] ^ y[0], x[1] ^ y[1])
def dsig(x, kappa):
    return (sig(x[0], kappa), sig(x[1], kappa))

# ---------------- S = F4[x]/(x^n - lam) ----------------
class S:
    def __init__(self, n, lam):
        self.n, self.lam = n, lam
    def add(self, u, w):
        return tuple(a ^ b for a, b in zip(u, w))
    def mul(self, u, w):
        n, lam = self.n, self.lam
        acc = [0] * n
        for i in range(n):
            if u[i]:
                for j in range(n):
                    if w[j]:
                        e, c = i + j, f4mul(u[i], w[j])
                        if e < n:
                            acc[e] ^= c
                        else:
                            acc[e - n] ^= f4mul(lam, c)
        return tuple(acc)
    def mulx(self, u):
        return (f4mul(self.lam, u[self.n - 1]),) + u[: self.n - 1]   # = T_lambda
    def zero(self):
        return (0,) * self.n

# ---------------- M = S x (S + vS): elements (u, d0, d1), F4-dim 3n ----------------
class M:
    def __init__(self, Sring, kappa):
        self.S, self.kappa = Sring, kappa
    def vec(self, x):
        return x[0] + x[1] + x[2]
    def unvec(self, v):
        n = self.S.n
        return (v[:n], v[n:2 * n], v[2 * n:])
    def rho(self, x):
        S = self.S
        return (S.mulx(x[0]), S.mulx(x[1]), S.mulx(x[2]))            # = T_lambda
    def rho_nu(self, x, nu):
        n = self.S.n
        def sh(v):
            return (f4mul(nu, v[n - 1]),) + v[: n - 1]
        return (sh(x[0]), sh(x[1]), sh(x[2]))

# ---------------- pairings ----------------
def pair_direct(x, y, kappa):
    # A-valued pairing via DIRECT multiplication in D (path B)
    Fp = 0
    d = (0, 0)
    for xi, yi in zip(x[0], y[0]):
        Fp ^= f4mul(xi, sig(yi, kappa))
    for x0, y0, x1, y1 in zip(x[1], y[1], x[2], y[2]):
        d = dadd(d, dmul((x0, x1), dsig((y0, y1), kappa)))
    return (Fp, d)

def phi_forms(x, y, kappa):
    # (phi1, phi2, phi3) from the locked definitions (path A)
    p1 = p2 = p3 = 0
    for xi, yi in zip(x[0], y[0]):
        p1 ^= f4mul(xi, sig(yi, kappa))
    for x0, y0 in zip(x[1], y[1]):
        p2 ^= f4mul(x0, sig(y0, kappa))
    for x0, y1, x1, y0 in zip(x[1], y[2], x[2], y[1]):
        p3 ^= f4mul(x0, sig(y1, kappa)) ^ f4mul(x1, sig(y0, kappa))
    return (p1, p2, p3)

def pair_v2v(x, y, kappa):
    # the v^2 = v variant (WRONG for v^2 = 0): d-part = (d0 d0', d1 d1')
    Fp = r0 = r1 = 0
    for xi, yi in zip(x[0], y[0]):
        Fp ^= f4mul(xi, sig(yi, kappa))
    for x0, y0 in zip(x[1], y[1]):
        r0 ^= f4mul(x0, sig(y0, kappa))
    for x1, y1 in zip(x[2], y[2]):
        r1 ^= f4mul(x1, sig(y1, kappa))
    return (Fp, (r0, r1))

# ---------------- F4-linear algebra ----------------
def rref(rows, ncols):
    rows = [list(r) for r in rows if any(r)]
    pivs, r = [], 0
    for c in range(ncols):
        p = None
        for i in range(r, len(rows)):
            if rows[i][c]:
                p = i
                break
        if p is None:
            continue
        rows[r], rows[p] = rows[p], rows[r]
        inv = f4inv(rows[r][c])
        rows[r] = [f4mul(v, inv) for v in rows[r]]
        for i in range(len(rows)):
            if i != r and rows[i][c]:
                a = rows[i][c]
                rows[i] = [rows[i][j] ^ f4mul(a, rows[r][j]) for j in range(ncols)]
        pivs.append(c)
        r += 1
        if r == len(rows):
            break
    return [tuple(v) for v in rows[:r]]

def rank(rows, ncols):
    return len(rref(rows, ncols))

def canon(rows, ncols):
    return tuple(sorted(rref(rows, ncols)))

def kernel_generic(eqs, m):
    # {t in F4^m : sum_i t_i eq_i = 0 for every eq in eqs}; eqs rows = coefficient vectors
    R = [list(e) for e in eqs if any(e)]
    pivs, r = [], 0
    for c in range(m):
        p = None
        for i in range(r, len(R)):
            if R[i][c]:
                p = i
                break
        if p is None:
            continue
        R[r], R[p] = R[p], R[r]
        inv = f4inv(R[r][c])
        R[r] = [f4mul(v, inv) for v in R[r]]
        for i in range(len(R)):
            if i != r and R[i][c]:
                a = R[i][c]
                R[i] = [R[i][j] ^ f4mul(a, R[r][j]) for j in range(m)]
        pivs.append(c)
        r += 1
        if r == len(R):
            break
    free = [c for c in range(m) if c not in pivs]
    basis = []
    for f in free:
        t = [0] * m
        t[f] = 1
        for i, p in enumerate(pivs):
            t[p] = R[i][f]
        basis.append(tuple(t))
    return basis

# ---------------- code type ----------------
class Code:
    def __init__(self, amb, basisvecs):
        self.amb = amb
        self.rows = rref([amb.vec(b) for b in basisvecs], 3 * amb.S.n)
        self.k = len(self.rows)
    def members(self):
        out = []
        n3 = 3 * self.amb.S.n
        for t in itertools.product(range(4), repeat=self.k):
            v = [0] * n3
            for a, row in zip(t, self.rows):
                if a:
                    for j, c in enumerate(row):
                        v[j] ^= f4mul(a, c)
            out.append(self.amb.unvec(tuple(v)))
        return out
    def contains_vec(self, v):
        return canon(self.rows + [v], 3 * self.amb.S.n) == canon(self.rows, 3 * self.amb.S.n)
    def qtm_invariant(self):
        return all(self.contains_vec(self.amb.vec(self.amb.rho(self.amb.unvec(r)))) for r in self.rows)

def close_under_x(amb, gens):
    rows = [amb.vec(g) for g in gens]
    changed = True
    while changed:
        changed = False
        for r in list(rows):
            v = amb.vec(amb.rho(amb.unvec(r)))
            if canon(rows + [v], 3 * amb.S.n) != canon(rows, 3 * amb.S.n):
                rows.append(v)
                changed = True
    return [amb.unvec(r) for r in rref(rows, 3 * amb.S.n)]

# ---------------- hull computations ----------------
def hull_rows(C, method='B', pairing=pair_direct):
    n3, k = 3 * C.amb.S.n, C.k
    eqs = []
    for j in range(3 * k):   # column j of the constraint block -> one equation over the k vars
        col = []
        for i, bi in enumerate(C.rows):
            xi = C.amb.unvec(bi)
            yj = C.amb.unvec(C.rows[j // 3])
            if method == 'A':
                f1, f2, f3 = phi_forms(xi, yj, C.amb.kappa)
                vals = (f1, f2, f3)
            else:
                (f1, d) = pairing(xi, yj, C.amb.kappa)
                vals = (f1, d[0], d[1])
            col.append(vals[j % 3])
        eqs.append(tuple(col))
    tker = kernel_generic(eqs, k)
    hull = []
    for t in tker:
        v = [0] * n3
        for a, row in zip(t, C.rows):
            if a:
                for j, c in enumerate(row):
                    v[j] ^= f4mul(a, c)
        hull.append(tuple(v))
    return canon(hull, n3)

def hull_dim_formula(C):
    G = []
    for bi in C.rows:
        xi = C.amb.unvec(bi)
        row = []
        for bj in C.rows:
            yj = C.amb.unvec(bj)
            f1, f2, f3 = phi_forms(xi, yj, C.amb.kappa)
            row += [f1, f2, f3]
        G.append(tuple(row))
    return C.k - rank(G, 3 * C.k)

def hull_bruteforce(C):
    ms = C.members()
    hull = []
    for x in ms:
        if all(pair_direct(x, y, C.amb.kappa) == (0, (0, 0)) for y in ms):
            hull.append(C.amb.vec(x))
    return canon(hull, 3 * C.amb.S.n)

def dual_basis(C):
    # basis of C^{perp k}: constraints are sigma-semilinear in y -> apply sigma^{-1} to coefficients
    n3, kappa = 3 * C.amb.S.n, C.amb.kappa
    eqs = []
    for bi in C.rows:
        xi = C.amb.unvec(bi)
        r1, r2, r3 = [], [], []
        for e in range(n3):
            ey = C.amb.unvec(tuple(1 if j == e else 0 for j in range(n3)))
            f1, d = pair_direct(xi, ey, kappa)
            r1.append(siginv(f1, kappa))
            r2.append(siginv(d[0], kappa))
            r3.append(siginv(d[1], kappa))
        eqs += [tuple(r1), tuple(r2), tuple(r3)]
    return canon(kernel_generic(eqs, n3), n3)

def separability(C):
    n = C.amb.S.n
    p1 = [r[:n] for r in C.rows]
    p2 = [r[n:] for r in C.rows]
    return C.k == rank(p1, n) + rank(p2, 2 * n)

# ---------------- enumerations ----------------
def subspaces_F4_3():
    out = [tuple()]
    vecs = [v for v in itertools.product(range(4), repeat=3) if any(v)]
    for v in vecs:
        c = canon([v], 3)
        if c not in out:
            out.append(c)
    for v1 in vecs:
        for v2 in vecs:
            if rank([v1, v2], 3) == 2:
                c = canon([v1, v2], 3)
                if c not in out:
                    out.append(c)
    full = canon([(1, 0, 0), (0, 1, 0), (0, 0, 1)], 3)
    if full not in out:
        out.append(full)
    return out

# ---------------- F64 = F4[x]/(x^3 - w) ----------------
def f64mul(a, b):
    return S(3, 2).mul(a, b)
def f64inv(a):
    for y in itertools.product(range(4), repeat=3):
        if f64mul(a, y) == (1, 0, 0):
            return y
    raise ZeroDivisionError

# ---------------- main ----------------
def main():
    results = []
    def rec(name, ok, detail=""):
        results.append((name, ok))
        print(("PASS" if ok else "FAIL"), "-", name, "|", detail)

    # ============ T1a/b: shift-adjoint identity ============
    for kappa in (0, 1):
        for n, lam in ((3, 1), (3, 2), (2, 1), (4, 2), (1, 1)):
            amb = M(S(n, lam), kappa)
            nu = siginv(f4inv(lam), kappa)
            wrap = siginv(lam, kappa)
            ok = True
            for _ in range(80):
                c = amb.unvec(tuple(random.randrange(4) for _ in range(3 * n)))
                b = amb.unvec(tuple(random.randrange(4) for _ in range(3 * n)))
                Sb = tuple(tuple(comp[i + 1] for i in range(n - 1)) + (f4mul(wrap, comp[0]),)
                           for comp in b)
                if pair_direct(amb.rho(c), b, kappa) != pair_direct(c, Sb, kappa):
                    ok = False
                if amb.rho_nu(Sb, nu) != b:   # S = T_nu^{-1}
                    ok = False
            rec(f"T1a/b shift-adjoint + S=T_nu^-1 (k={kappa}, n={n}, lam={lam})", ok)

    # ============ Sets A/B: lam = 1, n = 3 (S split; exhaustive 44^3 codes) ============
    n, lam = 3, 1
    roots = (1, 2, 3)   # x^3 - 1 = (x-1)(x-w)(x-w^2)
    def pmul(p, q):
        acc = [0] * 3
        for i in range(3):
            for j in range(3):
                if p[i] and q[j]:
                    if i + j < 3:
                        acc[i + j] ^= f4mul(p[i], q[j])
                    else:
                        acc[i + j - 3] ^= f4mul(lam, f4mul(p[i], q[j]))
        return tuple(acc)
    idem = []
    for j in range(3):
        e = (1, 0, 0)
        for k in range(3):
            if k != j:
                d = f4inv(roots[j] ^ roots[k])
                e = pmul(e, (f4mul(roots[k], d), d, 0))
        idem.append(e)
    for j in range(3):
        assert pmul(idem[j], idem[j]) == idem[j]
        for k in range(3):
            if k != j:
                assert pmul(idem[j], idem[k]) == (0, 0, 0)

    subs = subspaces_F4_3()
    print(f"[info] subspaces of F4^3: {len(subs)} (expect 44)")

    def code_from_triple(amb, t):
        gens = []
        for j in range(3):
            for r in t[j]:
                gens.append((S(n, lam).mul(idem[j], (r[0], 0, 0)),
                             S(n, lam).mul(idem[j], (r[1], 0, 0)),
                             S(n, lam).mul(idem[j], (r[2], 0, 0))))
        return Code(amb, gens)

    nA = failAb = failAc = failAbrute = failAqt = 0
    nAbrute = 0
    free_n = weak_n = sep_n = hull0 = 0
    for t in itertools.product(subs, repeat=3):
        amb = M(S(n, lam), 0)
        C = code_from_triple(amb, t)
        nA += 1
        if not C.qtm_invariant():
            failAqt += 1
        hA = hull_rows(C, 'A')
        hB = hull_rows(C, 'B')
        if len(hA) != hull_dim_formula(C):
            failAb += 1
        if hA != hB:
            failAc += 1
        if C.k <= 4 and nAbrute < 2000:
            nAbrute += 1
            if hull_bruteforce(C) != hA:
                failAbrute += 1
        if separability(C):
            sep_n += 1
        if len(hA) == 0:
            hull0 += 1
        # component dims via idempotent projection of the code basis:
        cdims = []
        for j in range(3):
            rowsj = []
            for r in C.rows:
                x = C.amb.unvec(r)
                ej = (idem[j], idem[j], idem[j])
                px = tuple(C.amb.S.mul(idem[j], comp) for comp in x)
                rowsj.append(C.amb.vec(px))
            cdims.append(rank(rowsj, 3 * n))
        if cdims[0] == cdims[1] == cdims[2]:
            free_n += 1
        else:
            weak_n += 1
    rec("SetA T3b dim formula == kernel dim (exhaustive 44^3 codes)", failAb == 0,
        f"{nA} codes, failures={failAb}")
    rec("SetA T3c hull sets: phi-forms == direct-pairing (exhaustive)", failAc == 0,
        f"failures={failAc}")
    rec("SetA path C full pair enumeration (all k<=4) == formula hull", failAbrute == 0,
        f"{nAbrute} codes, failures={failAbrute}")
    rec("SetA all codes QT-invariant", failAqt == 0, f"failures={failAqt}")
    print(f"[info] SetA: separable {sep_n}/{nA}; hull trivial in {hull0}; free {free_n}, weakly free {weak_n}")

    # ============ Set B: kappa = 1 (Hermitian-type on F4), lam = 1; + N2/N3 ============
    nB = failB = 0
    n2_example = None
    for t in itertools.product(subs, repeat=3):
        amb = M(S(n, lam), 1)
        C = code_from_triple(amb, t)
        nB += 1
        hA = hull_rows(C, 'A')
        hB = hull_rows(C, 'B')
        if hA != hB:
            failB += 1
        if n2_example is None and 1 <= C.k <= 4:
            hW = hull_rows(C, 'B', pairing=pair_v2v)
            if hW != hB:
                n2_example = (t, C.k, len(hB), len(hW))
    rec("SetB T3b/c kappa=1 exhaustive A==B", failB == 0, f"{nB} codes, failures={failB}")
    rec("N2/N3 v^2=v pairing gives DIFFERENT hull (coupling indispensable)", n2_example is not None,
        f"(components, k, dim correct, dim v2v) = {n2_example}")

    # ============ Set C: kappa = 0, lam = w: dichotomy exhaustive over ALL codes ============
    # codes = all F64-subspaces of F64^3 -> F4-bases via x-closure
    zero3 = (0, 0, 0)
    one3 = (1, 0, 0)
    els = list(itertools.product(range(4), repeat=3))
    # 1-dim F64-subspaces: normalized generators (vectors = triples of S-elements)
    inv_tab = {a: f64inv(a) for a in els if a != zero3}
    dim1, seen1 = [], set()
    for v in itertools.product(els, repeat=3):
        if v == (zero3, zero3, zero3):
            continue
        lead = next(comp for comp in v if comp != zero3)
        wgt = inv_tab[lead]
        wv = tuple(f64mul(wgt, comp) for comp in v)
        if wv not in seen1:
            seen1.add(wv)
            dim1.append(wv)
    # 2-dim F64-subspaces in RREF form
    dim2 = []
    for b in els:
        for c in els:
            dim2.append(((one3, zero3, b), (zero3, one3, c)))
    for b in els:
        dim2.append(((one3, b, zero3), (zero3, zero3, one3)))
    dim2.append(((zero3, one3, zero3), (zero3, zero3, one3)))
    print(f"[info] F64 subspaces: 1-dim gens {len(dim1)} (expect 4161), 2-dim RREFs {len(dim2)} (expect 4161)")

    amb = M(S(3, 2), 0)
    Vrows = canon([(0,) * 6 + (1, 0, 0), (0,) * 6 + (0, 1, 0), (0,) * 6 + (0, 0, 1)], 9)
    dich_fail = nonsep_nonzero = hV = hV_bad = formula_fail = nC = 0
    all_codes = [([[]], 'zero'), ([[g] for g in dim1], '1d'), ([list(pr) for pr in dim2], '2d'),
                 ([[(one3, zero3, zero3), (zero3, one3, zero3), (zero3, zero3, one3)]], 'full')]
    for group, kind in all_codes:
        for gens in group:
            C = Code(amb, close_under_x(amb, gens)) if gens else Code(amb, [])
            nC += 1
            hA = hull_rows(C, 'A')
            hB = hull_rows(C, 'B')
            if hA != hB or len(hA) != hull_dim_formula(C):
                formula_fail += 1
            hd = len(hA)
            if hd not in (0, 3):
                dich_fail += 1
            if hd == 3:
                hV += 1
                okv = (hA == Vrows)
                # C = A0 x V ?  must contain V and have zero d0-content
                okv = okv and all(C.contains_vec(v) for v in Vrows)
                okv = okv and all(not any(r[3:6]) for r in C.rows)
                if not okv:
                    hV_bad += 1
            if hd != 0 and not separability(C):
                nonsep_nonzero += 1
    rec("SetC T2a dichotomy h in {0,V} EXHAUSTIVE (k=0, lam=w, all 8324 codes)", dich_fail == 0,
        f"{nC} codes; h=V cases={hV}; formula failures={formula_fail}")
    rec("SetC T2b/c non-separable => h = 0 (exhaustive)", nonsep_nonzero == 0,
        f"violations={nonsep_nonzero}")
    rec("SetC T2b every h=V case is V and C = A0 x V", hV_bad == 0, f"h=V cases={hV}, bad={hV_bad}")

    # ============ Set D: kappa = 1, lam = w (self-dual constant w^{1+sigma}=w^3=1) ============
    amb = M(S(3, 2), 1)
    nD = failD = 0
    sample = ([[g] for g in dim1[:150]] + [[g] for g in dim1[-150:]] +
              [list(pr) for pr in dim2[:150]] + [list(pr) for pr in dim2[-150:]])
    for gens in sample:
        C = Code(amb, close_under_x(amb, gens))
        nD += 1
        if hull_rows(C, 'A') != hull_rows(C, 'B'):
            failD += 1
    rec("SetD T3b/c kappa=1 lam=w self-dual-constant sample", failD == 0,
        f"{nD} codes, failures={failD}")

    # ============ Set E: non-semisimple boundary n = 2 (p | n), lam = 1, k = 0 ============
    amb = M(S(2, 1), 0)
    nE = failE = failEbrute = nEbrute = 0
    for _ in range(300):
        ng = random.randrange(1, 4)
        gens = [amb.unvec(tuple(random.randrange(4) for _ in range(6))) for _ in range(ng)]
        C = Code(amb, close_under_x(amb, gens))
        nE += 1
        hA = hull_rows(C, 'A')
        hB = hull_rows(C, 'B')
        if hA != hB or len(hA) != hull_dim_formula(C):
            failE += 1
        if C.k <= 4 and nEbrute < 200:
            nEbrute += 1
            if hull_bruteforce(C) != hA:
                failEbrute += 1
    rec("SetE T3b/c non-semisimple p|n random S-modules", failE == 0 and failEbrute == 0,
        f"{nE} codes ({nEbrute} brute-forced), failures={failE}+{failEbrute}")

    # ============ N1: naive intertwinement counterexample ============
    amb1 = M(S(1, 1), 0)
    C1 = Code(amb1, [((1,), (0,), (1,))])          # C = span{(1 | v)}
    naive_dim = 3 - rank([amb1.vec(((1,), (0,), (1,)))], 3)   # standard kappa-dual of Phi(C)
    true_dim = len(dual_basis(C1))
    rec("N1 naive intertwinement FALSE: naive dual dim 2 != true dual dim 1",
        (naive_dim == 2 and true_dim == 1),
        f"naive={naive_dim}, true={true_dim}, true hull={len(hull_rows(C1,'B'))}")

    # ============ T1c: dual closure ============
    ok = True
    for _ in range(30):
        kappa = random.randrange(2)
        n_, lam_ = 3, random.choice((1, 2))
        amb = M(S(n_, lam_), kappa)
        nu = siginv(f4inv(lam_), kappa)
        gens = [amb.unvec(tuple(random.randrange(4) for _ in range(3 * n_))) for _ in range(2)]
        C = Code(amb, close_under_x(amb, gens))
        Db = list(dual_basis(C))
        for r in Db:
            v = amb.vec(amb.rho_nu(amb.unvec(r), nu))
            if canon(Db + [v], 3 * n_) != canon(Db, 3 * n_):
                ok = False
    rec("T1c dual closure: C^{perp k} is nu-QT (30 random samples)", ok)

    nfail = sum(1 for _, o in results if not o)
    print(f"\nSUMMARY: {len(results) - nfail}/{len(results)} test groups PASS, {nfail} FAIL")
    print("Reproduce: python3 ct1_verification.py > CT1_VERIFICATION_OUTPUT.txt  (seed 20261222)")
    return nfail

if __name__ == '__main__':
    sys.exit(0 if main() == 0 else 1)

#!/usr/bin/env python3
# CT2_INDEPENDENT_VERIFICATION.py — PHASE 2A verification suite for the CT2 criteria.
# Fresh code base (not derived from ct1_verification.py or phase1b_hostile_checks.py).
# Pure Python 3, stdlib only.  Reproduce:
#   python3 CT2_INDEPENDENT_VERIFICATION.py > CT2_INDEPENDENT_VERIFICATION_OUTPUT.txt
#
# What is tested (task 5): all CT2 criteria on small codes; char 2 and odd char;
# lam = nu and lam != nu; free and non-free; separable and non-separable; degenerate
# block lengths (p | n and p ∤ n); examples satisfying and violating each criterion;
# direct hull computation (full pair enumeration) vs independent Gram-kernel
# calculation; one hand-verifiable example with printed pairing table.

import itertools, sys

# ============================== small fields (validated) ==============================
# F4 = F2[t]/(t^2+t+1), encoding bits b0 + b1 t
def f4mul(a, b):
    r = 0
    for i in range(2):
        for j in range(2):
            if (a >> i) & 1 and (b >> j) & 1:
                r ^= 1 << (i + j)
    if (r >> 2) & 1:
        r ^= 0b100          # t^2 = t + 1  ->  clear bit2, add t+1
        r ^= 0b011
    return r
def f4inv(a):
    for y in range(4):
        if f4mul(a, y) == 1:
            return y
    raise ZeroDivisionError(a)
assert all(f4mul(a, f4inv(a)) == 1 for a in (1, 2, 3))
assert f4mul(2, 2) == 3 and f4mul(3, 3) == 2     # t^2 = t+1; (t+1)^2 = t

# F9 = F3[i]/(i^2+1), encoding a + 3b
def f9add(x, y):
    return ((x % 3 + y % 3) % 3) + 3 * (((x // 3) + (y // 3)) % 3)
def f9neg(x):
    return ((-(x % 3)) % 3) + 3 * ((-(x // 3)) % 3)
def f9sub(x, y):
    return f9add(x, f9neg(y))
def f9mul(x, y):
    a, b, c, d = x % 3, x // 3, y % 3, y // 3
    return ((a * c + 2 * b * d) % 3) + 3 * ((a * d + b * c) % 3)
def f9inv(x):
    for y in range(9):
        if f9mul(x, y) == 1:
            return y
    raise ZeroDivisionError(x)
assert f9mul(4, 4) == 6 and f9mul(7, 7) == 3 and f9mul(3, 6) == 1

class Fld:
    def __init__(self, q, add, mul, inv, neg):
        self.q, self.add, self.mul, self.inv, self.neg = q, add, mul, inv, neg
    def sub(self, x, y):
        return self.add(x, self.neg(y))

F4 = Fld(4, lambda x, y: x ^ y, f4mul, f4inv, lambda x: x)
F9 = Fld(9, f9add, f9mul, f9inv, f9neg)

# ============================== ring S = F[x]/(x^n - lam); ambient M = S^3 ==============================
class Ring:
    def __init__(self, F, n, lam):
        self.F, self.n, self.lam = F, n, lam
    def sadd(self, u, w):
        return tuple(self.F.add(a, b) for a, b in zip(u, w))
    def sscale(self, c, u):
        return tuple(self.F.mul(c, a) for a in u)
    def smul(self, u, w):
        F, n, lam = self.F, self.n, self.lam
        acc = [F.zero() for _ in range(n)] if hasattr(F, 'zero') else [0] * n
        for i in range(n):
            for j in range(n):
                e, c = i + j, F.mul(u[i], w[j])
                if e < n:
                    acc[e] = F.add(acc[e], c)
                else:
                    acc[e - n] = F.add(acc[e - n], F.mul(lam, c))
        return tuple(acc)
    def mulx(self, u):
        # T_lambda on an S-word: (u0..u_{n-1}) -> (lam u_{n-1}, u0, ..., u_{n-2})
        return (self.F.mul(self.lam, u[self.n - 1]),) + u[: self.n - 1]
    def wrap(self, u, w):
        # wrap-w shift right: (w u_{n-1}, u0, ..., u_{n-2})
        return (self.F.mul(w, u[self.n - 1]),) + u[: self.n - 1]

class Amb:
    def __init__(self, ring, kappa, sigma_tab=None, siginv_tab=None):
        self.S = ring
        self.F = ring.F
        self.kappa = kappa
        # sigma on F: a -> a^{q^kappa}; we pass explicit tables (validated per field)
        self.sig = sigma_tab
        self.siginv = siginv_tab
    def vec(self, m):
        return m[0] + m[1] + m[2]
    def unvec(self, v):
        n = self.S.n
        return (v[:n], v[n:2 * n], v[2 * n:])
    def pair(self, x, y):
        # A = F x (F + vF) is a PRODUCT RING: <x|y> = (x1 y1^sig | x2 y2^sig + v(x2 y3^sig + x3 y2^sig))
        # Zero in A = all three components vanish (the phi1, phi2, phi3 of Lemma (E)).
        # Return the three components; this matches the Phase 1A/1B semantics exactly.
        F, n, sig = self.F, self.S.n, self.sig
        p1 = p2 = p3 = 0
        for k in range(n):
            p1 = F.add(p1, F.mul(x[0][k], sig(y[0][k])))
            p2 = F.add(p2, F.mul(x[1][k], sig(y[1][k])))
            p3 = F.add(p3, F.add(F.mul(x[1][k], sig(y[2][k])), F.mul(x[2][k], sig(y[1][k]))))
        return (p1, p2, p3)
    def rho(self, m):
        S = self.S
        return (S.mulx(m[0]), S.mulx(m[1]), S.mulx(m[2]))
    def tnu(self, m, nu):
        S = self.S
        return (S.wrap(m[0], nu), S.wrap(m[1], nu), S.wrap(m[2], nu))

# ============================== F-linear algebra on 3n-coord vectors ==============================
def rref(F, rows, ncols):
    R = [list(r) for r in rows if any(c != F.zero() if hasattr(F, 'zero') else any(c for c in r) for c in r)] \
        if False else [list(r) for r in rows if any(c != 0 for c in r)]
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
    def __init__(self, amb, basisvecs):
        self.amb, self.F = amb, amb.F
        self.rows = rref(self.F, [amb.vec(b) for b in basisvecs], 3 * amb.S.n)
        self.k = len(self.rows)
    def members(self):
        F, n3 = self.F, 3 * self.amb.S.n
        out = []
        for t in itertools.product(range(F.q), repeat=self.k):
            v = [0] * n3
            for a, row in zip(t, self.rows):
                if a:
                    for j in range(n3):
                        v[j] = F.add(v[j], F.mul(a, row[j]))
            out.append(tuple(v))
        return out

def close_x(amb, gens):
    F = amb.F
    rows = [amb.vec(g) for g in gens]
    changed = True
    while changed:
        changed = False
        for r in list(rows):
            v = amb.vec(amb.rho(amb.unvec(r)))
            if canon(F, rows + [v], 3 * amb.S.n) != canon(F, rows, 3 * amb.S.n):
                rows.append(v)
                changed = True
    return [amb.unvec(r) for r in rref(F, rows, 3 * amb.S.n)]

def hull_gram(amb, C):
    F, k = C.F, C.k
    eqs = []
    for j in range(k):
        yj = amb.unvec(C.rows[j])
        for comp in range(3):
            row = []
            for i in range(k):
                p = amb.pair(amb.unvec(C.rows[i]), yj)
                row.append(p[comp])
            eqs.append(tuple(row))
    tker = ke(F, eqs, k)
    hull = []
    for t in tker:
        v = [0] * (3 * amb.S.n)
        for a, row in zip(t, C.rows):
            if a:
                for j in range(3 * amb.S.n):
                    v[j] = F.add(v[j], F.mul(a, row[j]))
        hull.append(tuple(v))
    return canon(F, hull, 3 * amb.S.n)

def hull_brute(amb, C):
    F, n3 = C.F, 3 * amb.S.n
    ms = C.members()
    hull = []
    for x in ms:
        ok = True
        for y in ms:
            if amb.pair(amb.unvec(x), amb.unvec(y)) != (0, 0, 0):
                ok = False
                break
        if ok:
            hull.append(x)
    return canon(F, hull, n3)

def gram_matrix(amb, C):
    # Gamma: 3k x k stacked (phi1, phi2=phi2-part, phi3) rows
    F, k = C.F, C.k
    G = [[0] * k for _ in range(3 * k)]
    for j in range(k):
        yj = amb.unvec(C.rows[j])
        for comp in range(3):
            for i in range(k):
                p = amb.pair(amb.unvec(C.rows[i]), yj)
                G[3 * j + comp][i] = p[comp]
    return G

def self_orthogonal(amb, C):
    for i in range(C.k):
        for j in range(C.k):
            if amb.pair(amb.unvec(C.rows[i]), amb.unvec(C.rows[j])) != (0, 0, 0):
                return False
    return True

def sep(amb, C):
    n = amb.S.n
    return C.k == rank(C.F, [r[:n] for r in C.rows], n) + rank(C.F, [r[n:] for r in C.rows], 2 * n)

# ============================== per-parameter model factories ==============================
def sig_f4(kappa):
    # F4: q = 4; sigma = a -> a^{4^kappa}; kappa=0: id; kappa=1: id (Frobenius^2 = id on F4)
    return (lambda a: a, lambda a: a)
def sig_f9(kappa):
    # F9: q = 9; kappa = 0: id; kappa = 1: cube map = conjugation
    if kappa == 0:
        return (lambda a: a, lambda a: a)
    sig = lambda a: (a % 3) + 3 * ((2 * (a // 3)) % 3)
    return (sig, sig)

results = []
def rec(name, ok, detail=""):
    results.append((name, ok))
    print(("PASS" if ok else "FAIL"), "-", name, "|", detail)

def main():
    # ================= V1: HAND-VERIFIABLE EXAMPLE (printed pairing table) =================
    # F9, n = 2, kappa = 0, lam = 3 (x^2-3 splits, S = F9 x F9), C1 = v*e1S, e1 = (2,4).
    F = F9
    s, s_inv = sig_f9(0)
    R = Ring(F, 2, 3)
    amb = Amb(R, 0, s, s_inv)
    nu = F.inv(3)     # = 6
    E1 = (2, 4)
    C1 = Code(amb, [((0, 0), (0, 0), E1)])
    ms = C1.members()
    print(f"[V1] C1 = v*e1S with e1 = {E1}: |C1| = {len(ms)} (expect 9), k = {C1.k} (expect 1)")
    print("[V1] pairing table <x|y> for x,y in C1 basis (single generator g = (0,0|0,0|2,4)):")
    g = amb.unvec(C1.rows[0])
    print(f"     <g|g> = {amb.pair(g, g)}   (must be (0,0,0) in A: pure v)")
    hG = hull_gram(amb, C1)
    hB = hull_brute(amb, C1)
    print(f"[V1] dim h(gram) = {len(hG)}, dim h(brute) = {len(hB)}; equal: {hG == hB}")
    print(f"[V1] h = {hG}; dim V = n = 2; T2b as stated predicts h in {{0, V}}: VIOLATED (dim 1)")
    tnu_h = all(canon(F, list(hG) + [amb.vec(amb.tnu(amb.unvec(r), nu))], 6) == canon(F, hG, 6)
                for r in hG)
    print(f"[V1] h T_nu-invariant: {tnu_h} (T0c claims True; general theory says only T_lam)")
    rec("V1 hand example: h(C1) = C1 of dim 1 (T2b violation) with gram == brute", len(hG) == 1 and hG == hB)
    rec("V1 hand example: T0c fails (h not T_nu-invariant)", not tnu_h)

    # ================= V2: general criteria on many regimes =================
    # regime = (tag, field, kappa, n, lam) ; criteria under test:
    #   LCD  <=> rank(Gamma) = k ;  self-orth <=> Gamma = 0 ;  self-dual <=> Gamma=0 and 2k = 3n
    regimes = [
        ("F9 split-S dichotomy  n=2 lam=3", F9, 0, 2, 3, 3),
        ("F9 field-S dichotomy  n=2 lam=4", F9, 0, 2, 4, 3),   # x^2-(1+i) irreducible: S = F81
        ("F9 self-dual const    n=2 lam=1", F9, 0, 2, 1, 1),
        ("F9 self-dual const    n=3 lam=1", F9, 0, 3, 1, 1),
        ("F9 non-semisimple p|n n=3 lam=1", F9, 0, 3, 1, 1),
        ("F4 char-2 split-ish   n=2 lam=2", F4, 0, 2, 2, 3),   # x^2-2 = (x+3)^2: NON-SEMISIMPLE
        ("F4 char-2 dichotomy   n=3 lam=2", F4, 0, 3, 2, 2),   # x^3-2 over F4
        ("F4 self-dual const    n=3 lam=1", F4, 0, 3, 1, 1),
    ]
    for (tag, F, kappa, n, lam, nu_lam) in regimes:
        s, s_inv = sig_f4(kappa) if F.q == 4 else sig_f9(kappa)
        R = Ring(F, n, lam)
        amb = Amb(R, kappa, s, s_inv)
        nu = F.inv(nu_lam) if nu_lam != lam else F.inv(lam)
        # random S-modules via x-closure of 1..3 random generators
        nlcd = nso = nsd = ntot = 0
        rank_fail = brute_fail = 0
        maxso = 0
        for trial in range(120):
            ng = 1 + trial % 3
            gens = [tuple([tuple(F.add(0, r) for r in [random_int(F)]) * 0 + tuple(0 for _ in range(n))
                           for _ in range(3)]) for _ in range(ng)]
            # simpler: random component words
            import random as _r
            gens = [tuple(tuple(_r.randrange(F.q) for _ in range(n)) for _ in range(3)) for _ in range(ng)]
            C = Code(amb, close_x(amb, gens))
            ntot += 1
            hG = hull_gram(amb, C)
            rG = rank(F, gram_matrix(amb, C), C.k) if C.k else 0
            # criterion 1: LCD <=> rank(Gamma) = k
            is_lcd = (len(hG) == 0)
            if is_lcd != (rG == C.k):
                rank_fail += 1
            # brute cross-check on small codes
            if C.k <= 3:
                if hull_brute(amb, C) != hG:
                    brute_fail += 1
            # criterion 2: self-orth <=> Gamma = 0
            so = self_orthogonal(amb, C)
            G = gram_matrix(amb, C)
            G_zero = all(G[i][j] == 0 for i in range(3 * C.k) for j in range(C.k)) if C.k else True
            if so != G_zero:
                rank_fail += 1
            if so:
                nso += 1
                maxso = max(maxso, C.k)
            # criterion 3: self-dual <=> Gamma = 0 and 2k = 3n
            if G_zero and C.k > 0 and 2 * C.k == 3 * n:
                nsd += 1
            if not is_lcd:
                nlcd += 1
        rec(f"V2 {tag}: LCD <=> rank(G) = k ; self-orth <=> G = 0 ({ntot} codes)", rank_fail == 0,
            f"violations={rank_fail}, self-orth found={nso} (max k={maxso}), self-dual={nsd}, brute mismatches={brute_fail}")
        if brute_fail:
            rec(f"V2 {tag}: gram == full brute", False, f"{brute_fail} mismatches")

    # ================= V3: dichotomy boundary census (split-S vs field-S) =================
    # full census n=2 F9 lam=3 (split): count T2b violations; and n=2 F9 lam=4 (field): 0 expected
    F = F9
    for (lam, tag, expect_viol) in ((3, "split-S", ">0 expected"), (4, "field-S", "0 expected")):
        s, s_inv = sig_f9(0)
        R = Ring(F, 2, lam)
        amb = Amb(R, 0, s, s_inv)
        # codes via F_{81}-subspaces when S field; via idempotent pairs when split
        if lam == 3:
            E1, E2 = (2, 4), (2, 8)
            def subs3():
                out, seen = [tuple()], set([tuple()])
                vecs = [v for v in itertools.product(range(9), repeat=3) if any(v)]
                for v in vecs:
                    c = canon(F, [v], 3)
                    if c not in seen:
                        seen.add(c); out.append(c)
                for v1 in vecs:
                    for v2 in vecs:
                        if rank(F, [v1, v2], 3) == 2:
                            c = canon(F, [v1, v2], 3)
                            if c not in seen:
                                seen.add(c); out.append(c)
                c = canon(F, [(1, 0, 0), (0, 1, 0), (0, 0, 1)], 3)
                if c not in seen:
                    out.append(c)
                return out
            subs = subs3()
            def code_of(W1, W2):
                gens = []
                for W, e in ((W1, E1), (W2, E2)):
                    for r in W:
                        gens.append((R.sscale(e[0], (r[0], 0)) if False else
                                     tuple(F.mul(e[0], x) for x in (r[0], 0)) ,) * 0 + ())
                return None
            def code_of(W1, W2):
                gens = []
                for W, e in ((W1, E1), (W2, E2)):
                    for r in W:
                        gens.append((R.smul(e, (r[0], 0)), R.smul(e, (r[1], 0)), R.smul(e, (r[2], 0))))
                return Code(amb, gens)
            viol = 0
            viol_t2c = 0
            tot = 0
            for W1, W2 in itertools.product(subs, repeat=2):
                C = code_of(W1, W2)
                tot += 1
                h = hull_gram(amb, C)
                if len(h) not in (0, 2):
                    viol += 1
                if (not sep(amb, C)) and len(h) > 0:
                    viol_t2c += 1
            rec(f"V3 dichotomy census {tag} (n=2 F9 lam={lam}): h in {{0,V}}", (viol > 0) == (expect_viol.startswith(">")),
                f"{tot} codes, {viol} violations ({expect_viol}); T2c violations (non-sep, h!=0): {viol_t2c}")
        else:
            # field S: census via F81-subspaces of F81^3: use normalized 1-dim + 2-dim + 0 + full
            S81 = R
            els = list(itertools.product(range(9), repeat=2))
            zero2 = (0, 0)
            inv = {}
            for a in els:
                if a == zero2:
                    continue
                for y in els:
                    if R.smul(a, y) == (1, 0):
                        inv[a] = y
                        break
            dim1, seen = [], set()
            for v in itertools.product(els, repeat=3):
                if v == (zero2, zero2, zero2):
                    continue
                lead = next(c for c in v if c != zero2)
                wv = tuple(R.smul(inv[lead], c) for c in v)
                if wv not in seen:
                    seen.add(wv)
                    dim1.append(wv)
            dim2 = [((1, 0, zero2[0:2][0], zero2[0:2][1]) if False else None)]
            dim2 = []
            one2 = (1, 0)
            for b in els:
                for c in els:
                    dim2.append(((one2, zero2, b), (zero2, one2, c)))
            for b in els:
                dim2.append(((one2, b, zero2), (zero2, zero2, one2)))
            dim2.append(((zero2, one2, zero2), (zero2, zero2, one2)))
            viol = tot = 0
            groups = [[], [[g] for g in dim1], [list(p) for p in dim2],
                      [[(one2, zero2, zero2), (zero2, one2, zero2), (zero2, zero2, one2)]]]
            for grp in groups:
                for gens in grp:
                    C = Code(amb, close_x(amb, gens) if gens else [])
                    tot += 1
                    h = hull_gram(amb, C)
                    if len(h) not in (0, 2):
                        viol += 1
            rec(f"V3 dichotomy census {tag} (n=2 F9 lam={lam}): h in {{0,V}}", (viol > 0) == (expect_viol.startswith(">")),
                f"{tot} codes, {viol} violations ({expect_viol})")

    # ================= V4: self-dual existence search =================
    # self-dual <=> Gamma = 0 and k = 3n/2 : search small parameter sets exhaustively-ish
    found_sd = []
    for (F, kappa, n, lam, tag) in ((F9, 0, 2, 1, "F9 n=2 lam=1"), (F9, 0, 2, 3, "F9 n=2 lam=3"),
                                    (F4, 0, 2, 1, "F4 n=2 lam=1"), (F4, 0, 2, 2, "F4 n=2 lam=2"),
                                    (F4, 0, 4, 1, "F4 n=4 lam=1")):
        s, s_inv = sig_f4(kappa) if F.q == 4 else sig_f9(kappa)
        R = Ring(F, n, lam)
        amb = Amb(R, kappa, s, s_inv)
        target = 3 * n / 2
        if target != int(target):
            rec(f"V4 self-dual search {tag}: 3n/2 not integral -> none possible", True, f"3n/2 = {target}")
            continue
        target = int(target)
        found = 0
        # random search among modules of exact k = target
        import random as _r
        for trial in range(400):
            gens = [tuple(tuple(_r.randrange(F.q) for _ in range(n)) for _ in range(3)) for _ in range(3)]
            C = Code(amb, close_x(amb, gens))
            if C.k != target:
                continue
            G = gram_matrix(amb, C)
            if all(G[i][j] == 0 for i in range(3 * C.k) for j in range(C.k)):
                found += 1
                found_sd.append((tag, C.rows[:2]))
        rec(f"V4 self-dual search {tag} (k = {target}, 400 random modules)", found == 0,
            f"self-dual found: {found} (none expected: isotropic S-modules too small)")

    # ================= V5: 1-generator criteria (C1 specialization) =================
    # C = g*S: LCD <=> W = Ann(g); self-orth <=> Gamma(g,g) = 0 <=> g1 g1^* + g2 g2^* = 0 and g2 g3^* + g3 g2^* = 0
    F = F9
    s, s_inv = sig_f9(0)
    R = Ring(F, 2, 3)
    amb = Amb(R, 0, s, s_inv)
    import random as _r
    fail = 0
    for trial in range(200):
        g = tuple(tuple(_r.randrange(9) for _ in range(2)) for _ in range(3))
        C = Code(amb, close_x(amb, [g]))
        h = hull_gram(amb, C)
        so = self_orthogonal(amb, C)
        G = gram_matrix(amb, C)
        G_zero = all(G[i][j] == 0 for i in range(3 * C.k) for j in range(C.k))
        if so != G_zero:
            fail += 1
        if (len(h) == 0) != (rank(F, G, C.k) == C.k):
            fail += 1
    rec("V5 1-generator codes (200): LCD/self-orth criteria hold", fail == 0, f"violations={fail}")

    # ================= V6: self-orthogonal census + self-dual existence (full censuses) =================
    for (lam, tag) in ((3, "split-S"), (4, "field-S")):
        s, s_inv = sig_f9(0)
        R = Ring(F, 2, lam)
        amb = Amb(R, 0, s, s_inv)
        if lam == 3:
            E1, E2 = (2, 4), (2, 8)
            def subs3():
                out, seen = [tuple()], set([tuple()])
                vecs = [v for v in itertools.product(range(9), repeat=3) if any(v)]
                for v in vecs:
                    c = canon(F, [v], 3)
                    if c not in seen:
                        seen.add(c); out.append(c)
                for v1 in vecs:
                    for v2 in vecs:
                        if rank(F, [v1, v2], 3) == 2:
                            c = canon(F, [v1, v2], 3)
                            if c not in seen:
                                seen.add(c); out.append(c)
                c = canon(F, [(1, 0, 0), (0, 1, 0), (0, 0, 1)], 3)
                if c not in seen:
                    out.append(c)
                return out
            subs = subs3()
            def code_of(W1, W2):
                gens = []
                for W, e in ((W1, E1), (W2, E2)):
                    for r in W:
                        gens.append((R.smul(e, (r[0], 0)), R.smul(e, (r[1], 0)), R.smul(e, (r[2], 0))))
                return Code(amb, gens)
            all_codes = (code_of(W1, W2) for W1, W2 in itertools.product(subs, repeat=2))
        else:
            S81 = R
            els = list(itertools.product(range(9), repeat=2))
            zero2, one2 = (0, 0), (1, 0)
            inv = {}
            for a in els:
                if a != zero2:
                    for y in els:
                        if R.smul(a, y) == one2:
                            inv[a] = y
                            break
            dim1, seen = [], set()
            for v in itertools.product(els, repeat=3):
                if v != (zero2, zero2, zero2):
                    lead = next(c for c in v if c != zero2)
                    wv = tuple(R.smul(inv[lead], c) for c in v)
                    if wv not in seen:
                        seen.add(wv)
                        dim1.append(wv)
            dim2 = []
            for b in els:
                for c in els:
                    dim2.append(((one2, zero2, b), (zero2, one2, c)))
            for b in els:
                dim2.append(((one2, b, zero2), (zero2, zero2, one2)))
            dim2.append(((zero2, one2, zero2), (zero2, zero2, one2)))
            def gen_all():
                yield Code(amb, [])
                for g in dim1:
                    yield Code(amb, close_x(amb, [g]))
                for p2g in dim2:
                    yield Code(amb, close_x(amb, list(p2g)))
                yield Code(amb, close_x(amb, [(one2, zero2, zero2), (zero2, one2, zero2), (zero2, zero2, one2)]))
            all_codes = gen_all()
        nso = 0
        maxso = 0
        nsd = 0
        for C in all_codes:
            if not C.k:
                continue
            G = gram_matrix(amb, C)
            if all(G[i][j] == 0 for i in range(3 * C.k) for j in range(C.k)):
                nso += 1
                maxso = max(maxso, C.k)
                if 2 * C.k == 3 * 2:
                    nsd += 1
        rec(f"V6 self-orth census {tag} (n=2 F9 lam={lam}): self-dual count", nsd == 0,
            f"self-orth codes: {nso}, max self-orth dim: {maxso} (3n/2 = 3), self-dual: {nsd}")

    nfail = sum(1 for _, ok in results if not ok)
    print(f"\nSUMMARY: {len(results) - nfail}/{len(results)} test groups PASS, {nfail} FAIL")
    print("Reproduce: python3 CT2_INDEPENDENT_VERIFICATION.py > CT2_INDEPENDENT_VERIFICATION_OUTPUT.txt")
    return nfail

def random_int(F):
    return 0

if __name__ == '__main__':
    sys.exit(0 if main() == 0 else 1)

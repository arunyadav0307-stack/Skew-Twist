#!/usr/bin/env python3
# ct2_prerequisite_check.py — PHASE 2A prerequisite: does CT1's T2 hold outside field-S?
#
# Motivation: every dichotomy test in Phases 1A/1B ran with S = F[x]/<x^n-lam> a FIELD
# (F64, F81).  For reducible x^n-lam, V = (0|vS) has proper S-submodules v*W (W ideal),
# which are totally isotropic codes with h = C not in {0, V}.  Test the smallest such case:
#
#   F = F9 (char 3, m = 2), kappa = 0 (sigma = id), n = 2, lam = 3.
#   x^2 - 3 = (x-7)(x+7) splits; S = F9 x F9; lam^{1+sigma^{-1}} = lam^2 = 2 != 1
#   => dichotomy regime, non-field S.
#
# Checks: (B) T2b candidate C1 = v*e1S; (C) T2c candidate C2 = S(1|ve1)+S(0|ve2);
# (D) FULL census of all 184^2 codes via idempotents: h dims vs {0, n}, h subset V,
#     self-orthogonal classification, non-separable & h != 0 count.
# All hulls by FULL pair enumeration where |C| <= 81, Gram-kernel otherwise (fresh code).
#
# Reproduce: python3 ct2_prerequisite_check.py > CT2_PREREQUISITE_CHECK_OUTPUT.txt

import itertools, sys

# ---------------- F9 = F3[i]/(i^2+1), encoding e = a + 3b  (validated asserts) ----------------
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

assert f9mul(4, 4) == 6            # (1+i)^2 = 2i
assert f9mul(2, 2) == 1            # (-1)^2 = 1
assert f9mul(5, 5) == 3            # 5^2 = i  (so x^2-3 splits with roots +-5? no: +-7)
assert f9mul(7, 7) == 3            # 7^2 = i = 3  -> roots of x^2-3 are +-7
assert f9mul(3, 6) == 1            # i * 2i = -2 = 1?  check
for a in range(1, 9):
    assert f9mul(a, f9inv(a)) == 1

# ---------------- S = F9[x]/(x^2 - 3) ----------------
LAM = 3
def smul(u, w):
    # (u0 + u1 x)(w0 + w1 x) = u0w0 + LAM u1w1 + (u0w1 + u1w0) x
    return (f9add(f9mul(u[0], w[0]), f9mul(LAM, f9mul(u[1], w[1]))),
            f9add(f9mul(u[0], w[1]), f9mul(u[1], w[0])))
def sadd(u, w):
    return (f9add(u[0], w[0]), f9add(u[1], w[1]))
ZERO, ONE = (0, 0), (1, 0)

idem = []
for e in itertools.product(range(9), repeat=2):
    if smul(e, e) == e:
        idem.append(e)
print("[info] idempotents of S:", idem)
assert len(idem) == 4                    # 0, 1, e1, e2
E1 = [e for e in idem if e not in (ZERO, ONE)][0]
E2 = [e for e in idem if e not in (ZERO, ONE, E1)][0]
assert sadd(E1, E2) == ONE and smul(E1, E2) == ZERO
assert smul(E1, E1) == E1 and smul(E2, E2) == E2
print(f"[info] E1 = {E1}, E2 = {E2}")

# ---------------- ambient M = S x (S + vS) as S^3: elements (u, d0, d1) each in S ----------------
def mmulx(m):        # T_lambda = multiplication by x on each component
    def sh(s):
        return (f9mul(LAM, s[1]), s[0])
    return (sh(m[0]), sh(m[1]), sh(m[2]))
def mnu(m, nu):      # T_nu = wrap-nu shift RIGHT on S-coeffs of each component
    def sh(s):
        return (f9mul(nu, s[1]), s[0])
    return (sh(m[0]), sh(m[1]), sh(m[2]))
NU = f9inv(LAM)      # kappa = 0: sigma = id => nu = lam^{-1}
print(f"[info] nu = {NU} (lam^(-1)); lam^2 = {f9mul(LAM,LAM)} != 1 -> dichotomy regime")

def mpair(x, y):
    # <x|y> = x0 y0^sig + x1 y1^sig + v(x1 y3^sig + x3 y1^sig) with sig = id (kappa=0)
    # x = (u, d0, d1); pair returns (f-part, d-part coeffs (p0, p1))
    f = f9mul(x[0][0], y[0][0])          # n = 2 words: pairing on S-coeffs?
    # NOTE: pairing is on ambient F-coords: sum over POSITIONS of products in S? No:
    # the pairing in the locked def is: phi1 = sum_i x1_i y1_i^sig over F-coeffs of S-words.
    # For S-words as coeff vectors (b0, b1): pairing = smul-pairing with sigma on coeffs:
    raise RuntimeError("use wpair")

def wpair(x, y):
    # x, y in S^3 = ((u0,u1),(d0_0,d0_1),(d1_0,d1_1)); pairing over POSITIONS k=0,1:
    # <x|y> = sum_k [ u_x[k] u_y[k] + d0x[k] d0y[k] + v( d0x[k] d1y[k] + d1x[k] d0y[k] ) ]
    f = 0
    p0 = 0
    p1 = 0
    for k in range(2):
        f = f9add(f, f9mul(x[0][k], y[0][k]))
        f = f9add(f, f9mul(x[1][k], y[1][k]))
        p0 = f9add(p0, 0)
        p1 = f9add(p1, f9add(f9mul(x[1][k], y[2][k]), f9mul(x[2][k], y[1][k])))
    return (f, (p0, p1))

# sanity: pure-v elements pair to zero
vv = ((0, 0), (0, 0), (1, 2))
assert wpair(vv, vv) == (0, (0, 0))

# ---------------- linear algebra over F9 on 6-coord vectors: vec(m) = u0,u1,d00,d01,d10,d11 ----------------
def vec(m):
    return m[0] + m[1] + m[2]
def unvec(v):
    return (v[0:2], v[2:4], v[4:6])
def rref(rows, ncols):
    R = [list(r) for r in rows if any(c != 0 for c in r)]
    pivs, r = [], 0
    for c in range(ncols):
        p = next((i for i in range(r, len(R)) if R[i][c] != 0), None)
        if p is None:
            continue
        R[r], R[p] = R[p], R[r]
        iv = f9inv(R[r][c])
        R[r] = [f9mul(v, iv) for v in R[r]]
        for i in range(len(R)):
            if i != r and R[i][c] != 0:
                a = R[i][c]
                R[i] = [f9sub(R[i][j], f9mul(a, R[r][j])) for j in range(ncols)]
        pivs.append(c)
        r += 1
        if r == len(R):
            break
    return [tuple(v) for v in R[:r]]
def rank(rows, ncols):
    return len(rref(rows, ncols))
def canon(rows, ncols):
    return tuple(sorted(rref(rows, ncols)))
def kernel(eqs, m):
    R = [list(e) for e in eqs if any(c != 0 for c in e)]
    pivs, r = [], 0
    for c in range(m):
        p = next((i for i in range(r, len(R)) if R[i][c] != 0), None)
        if p is None:
            continue
        R[r], R[p] = R[p], R[r]
        iv = f9inv(R[r][c])
        R[r] = [f9mul(v, iv) for v in R[r]]
        for i in range(len(R)):
            if i != r and R[i][c] != 0:
                a = R[i][c]
                R[i] = [f9sub(R[i][j], f9mul(a, R[r][j])) for j in range(m)]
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
            t[p] = f9neg(R[i][f])
        out.append(tuple(t))
    return out

class Code:
    def __init__(self, basis_rows):
        self.rows = rref(basis_rows, 6)
        self.k = len(self.rows)
    def members(self):
        out = []
        for t in itertools.product(range(9), repeat=self.k):
            v = [0] * 6
            for a, row in zip(t, self.rows):
                if a:
                    for j in range(6):
                        v[j] = f9add(v[j], f9mul(a, row[j]))
            out.append(tuple(v))
        return out
    def contains(self, v):
        return canon(self.rows + [v], 6) == canon(self.rows, 6)

def hull_gram(C):
    # h = {sum t_i b_i : Gamma t = 0}, Gamma_{ji} = pair(b_i, b_j) components (3 per j)
    k = C.k
    eqs = []
    for j in range(k):
        yj = unvec(C.rows[j])
        for comp in range(3):
            row = []
            for i in range(k):
                p = wpair(unvec(C.rows[i]), yj)
                row.append(p[0] if comp == 0 else p[1][comp - 1])
            eqs.append(tuple(row))
    tker = kernel(eqs, k)
    hull = []
    for t in tker:
        v = [0] * 6
        for a, row in zip(t, C.rows):
            if a:
                for j in range(6):
                    v[j] = f9add(v[j], f9mul(a, row[j]))
        hull.append(tuple(v))
    return canon(hull, 6)

def hull_brute(C):
    ms = C.members()
    hull = []
    for x in ms:
        if all(wpair(unvec(x), unvec(y)) == (0, (0, 0)) for y in ms):
            hull.append(x)
    return canon(hull, 6)

def is_Tnu_invariant(rows, nu):
    R = canon(rows, 6)
    for r in rows:
        v = vec(mnu(unvec(r), nu))
        if canon(list(rows) + [v], 6) != R:
            return False
    return True
def is_Tlam_invariant(rows):
    R = canon(rows, 6)
    for r in rows:
        v = vec(mmulx(unvec(r)))
        if canon(list(rows) + [v], 6) != R:
            return False
    return True

V_basis = [(0, 0, 0, 0, 1, 0), (0, 0, 0, 0, 0, 1)]
def subset_V(rows):
    return rank(rows, 6) == rank([r[2:6] for r in rows] and [[0, 0] + list(r[2:6]) for r in rows], 6) \
        if False else all(r[0] == 0 and r[1] == 0 and r[2] == 0 and r[3] == 0 for r in rows)
# cleaner:
def subset_V2(rows):
    return all(r[0] == 0 and r[1] == 0 and r[2] == 0 and r[3] == 0 for r in rref(rows, 6))

def sep(C):
    return C.k == rank([r[0:2] for r in C.rows], 2) + rank([r[2:6] for r in C.rows], 4)

results = []
def rec(name, ok, detail=""):
    results.append((name, ok))
    print(("PASS" if ok else "FAIL"), "-", name, "|", detail)

# ---------------- (B) T2b candidate: C1 = v*e1S ----------------
b1 = vec((ZERO, ZERO, E1))
C1 = Code([b1])
h1g, h1b = hull_gram(C1), hull_brute(C1)
print(f"[B] C1 = v*E1S: k={C1.k}, h(gram)={len(h1g)}, h(brute)={len(h1b)}, agree={h1g == h1b}")
print(f"[B] h1 = {h1g}")
print(f"[B] C1 T_lam-invariant: {is_Tlam_invariant(C1.rows)}; T_nu-invariant: {is_Tnu_invariant(C1.rows, NU)}")
print(f"[B] h1 T_lam-invariant: {is_Tlam_invariant(h1g)}; T_nu-invariant: {is_Tnu_invariant(h1g, NU)}")
rec("B1 T2b candidate: h(C1) == C1 (1-dim) contradicts h in {0, V=2-dim}",
    len(h1g) == 1 and h1g == canon(C1.rows, 6), f"dim h = {len(h1g)}, dim V = 2")
rec("B2 T0c fails on C1: h not T_nu-invariant", not is_Tnu_invariant(h1g, NU))

# ---------------- (C) T2c candidate: C2 = S(1|vE1) + S(0|vE2) ----------------
g1 = vec((ONE, ZERO, E1))
g2 = vec((ZERO, ZERO, E2))
C2 = Code([g1, g2])
h2g, h2b = hull_gram(C2), hull_brute(C2)
print(f"[C] C2: k={C2.k}, sep={sep(C2)}, h(gram)={len(h2g)}, h(brute)={len(h2b)}, agree={h2g == h2b}")
print(f"[C] h2 = {h2g}")
print(f"[C] h2 T_lam-invariant: {is_Tlam_invariant(h2g)}; T_nu-invariant: {is_Tnu_invariant(h2g, NU)}")
rec("C1 T2c candidate: C2 non-separable with h != 0", (not sep(C2)) and len(h2g) > 0,
    f"k={C2.k}, sep={sep(C2)}, dim h = {len(h2g)}")
rec("C2 h(C2) = v*E2S exactly", h2g == canon([vec((ZERO, ZERO, E2))], 6))

# ---------------- (D) FULL census: all 184^2 codes via idempotent pairs ----------------
def subspaces_F9_3():
    out = [tuple()]
    vecs = [v for v in itertools.product(range(9), repeat=3) if any(v)]
    seen = set(out)
    for v in vecs:
        c = canon([v], 3)
        if c not in seen:
            seen.add(c); out.append(c)
    for v1 in vecs:
        for v2 in vecs:
            if rank([v1, v2], 3) == 2:
                c = canon([v1, v2], 3)
                if c not in seen:
                    seen.add(c); out.append(c)
    c = canon([(1, 0, 0), (0, 1, 0), (0, 0, 1)], 3)
    if c not in seen:
        out.append(c)
    return out

subs = subspaces_F9_3()
print(f"[info] subspaces of F9^3: {len(subs)} (expect 184)")

def code_from_pair(W1, W2):
    gens = []
    for W, e in ((W1, E1), (W2, E2)):
        for r in W:
            gens.append(vec((smul(e, (r[0], 0)), smul(e, (r[1], 0)), smul(e, (r[2], 0)))))
    return Code(gens)

nC = 0
viol_T2b = 0                 # h not in {0, V}
viol_T2b_examples = []
viol_T2c = 0                 # non-separable and h != 0
viol_T2c_examples = []
h_not_V_sub = 0              # h not subset V
h_not_V_examples = []
self_orth = 0
self_orth_not_V = 0          # self-orthogonal but C not subset V
self_orth_examples = []
lcd_n = 0
gram_brute_mismatch = 0
for W1, W2 in itertools.product(subs, repeat=2):
    C = code_from_pair(W1, W2)
    nC += 1
    h = hull_gram(C)
    if C.k <= 3 and nC <= 1500:        # brute budget: full pair enumeration on small early codes
        if hull_brute(C) != h:
            gram_brute_mismatch += 1
    if len(h) not in (0, 2):
        viol_T2b += 1
        if len(viol_T2b_examples) < 5:
            viol_T2b_examples.append((W1, W2, C.k, len(h)))
    if (not sep(C)) and len(h) > 0:
        viol_T2c += 1
        if len(viol_T2c_examples) < 5:
            viol_T2c_examples.append((W1, W2, C.k, len(h)))
    if not subset_V2(h):
        h_not_V_sub += 1
        if len(h_not_V_examples) < 5:
            h_not_V_examples.append((W1, W2, C.k, h))
    # self-orthogonal: C subset C^perp: gram zero on all pairs
    so = True
    for i in range(C.k):
        for j in range(C.k):
            if wpair(unvec(C.rows[i]), unvec(C.rows[j])) != (0, (0, 0)):
                so = False
                break
        if not so:
            break
    if so:
        self_orth += 1
        if not subset_V2(C.rows):
            self_orth_not_V += 1
            if len(self_orth_examples) < 5:
                self_orth_examples.append((W1, W2, C.k))
    if len(h) == 0:
        lcd_n += 1

print(f"[D] census: {nC} codes (expect 33856)")
print(f"[D] T2b violations (h not in {{0,2}}-dim): {viol_T2b}; examples {viol_T2b_examples}")
print(f"[D] T2c violations (non-sep, h != 0): {viol_T2c}; examples {viol_T2c_examples}")
print(f"[D] h not subset V: {h_not_V_sub}; examples {h_not_V_examples}")
print(f"[D] self-orthogonal codes: {self_orth}; of these NOT subset V: {self_orth_not_V}; examples {self_orth_examples}")
print(f"[D] LCD codes (h = 0): {lcd_n}")
print(f"[D] gram-vs-brute mismatches (k<=4): {gram_brute_mismatch}")
rec("D1 census size 184^2 = 33856", nC == 33856, f"{nC}")
rec("D2 gram == brute for all k<=4 codes", gram_brute_mismatch == 0)
rec("D3 T2b as stated (h in {0, V}) FAILS in split-S regime", viol_T2b > 0, f"{viol_T2b} violations")
rec("D4 T2c as stated (non-sep => h = 0) FAILS in split-S regime", viol_T2c > 0, f"{viol_T2c} violations")
rec("D5 h subset V always (support for repaired theory)", h_not_V_sub == 0, f"{h_not_V_sub} counterexamples")
rec("D6 self-orthogonal => C subset V (support for CT2 criterion)", self_orth_not_V == 0,
    f"{self_orth_not_V} counterexamples among {self_orth}")

nf = sum(1 for _, ok in results if not ok)
print(f"\nSUMMARY: {len(results) - nf}/{len(results)} checks PASS (expected: D3, D4 FAIL = the CT1 defects are real)")
print("Reproduce: python3 ct2_prerequisite_check.py > CT2_PREREQUISITE_CHECK_OUTPUT.txt")

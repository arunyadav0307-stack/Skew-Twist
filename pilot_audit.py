"""
Phase 0B Task 4 — INDEPENDENT audit of pilot_verification.py.
Independent implementation: GF(4) built as F2[polys] mod (x^2+x+1) via polynomial
arithmetic (no lookup tables from the pilot), hull computed by brute force
intersection (no rank formula), distances by full enumeration with witness listing.
Also: corrected genuinely non-separable Z2 double-cyclic example checked against
Gao-Wu-Fu (Thm 2.5 dual data, Thm 3.3 hull dimension).
"""
import itertools, math

# ---------- GF(4) as F2[t]/(t^2+t+1), elements = int bit pairs: 0,1,t,t+1 ----------
# represent a+b*t by integer a + 2*b
def p_add(x, y): return x ^ y
def p_mul(x, y):
    a0, b0 = x & 1, (x >> 1) & 1
    a1, b1 = y & 1, (y >> 1) & 1
    # (a0 + b0 t)(a1 + b1 t) = a0a1 + (a0b1+a1b0) t + b0b1 t^2, t^2 = t+1
    a = (a0 * a1) ^ (b0 * b1)
    b = (a0 * b1) ^ (a1 * b0) ^ (b0 * b1)
    return a | (b << 1)

# cross-check against pilot's table (2=t, 3=t+1)
PT_MUL = [[0,0,0,0],[0,1,2,3],[0,2,3,1],[0,3,1,2]]
table_ok = all(p_mul(a, b) == PT_MUL[a][b] for a in range(4) for b in range(4))
print(f"[A0] GF(4) polynomial-arithmetic table == pilot MUL table: {table_ok}")

def conj(x):  # Frobenius x -> x^2
    return p_mul(x, x)

def rref(M):
    M = [row[:] for row in M]
    rows, cols = len(M), len(M[0]); r = 0; piv = []
    for c in range(cols):
        p = next((i for i in range(r, rows) if M[i][c] != 0), None)
        if p is None: continue
        M[r], M[p] = M[p], M[r]
        inv = next(t for t in range(1, 4) if p_mul(M[r][c], t) == 1)
        M[r] = [p_mul(x, inv) for x in M[r]]
        for i in range(rows):
            if i != r and M[i][c] != 0:
                f = M[i][c]
                M[i] = [p_add(M[i][j], p_mul(f, M[r][j])) for j in range(cols)]
        piv.append(c); r += 1
        if r == rows: break
    return r, M, piv

# ---------- Part A: rebuild the QT code by orbit closure (independent path) ----------
lam = 3  # t+1 = w^2
m, ell = 5, 2; n = m * ell
g1 = [[3,3,0,2,3],[3,2,3,2,1]]  # same data as pilot

def shift(flat):
    arr = [flat[i*ell:(i+1)*ell] for i in range(m)]
    out = [[0]*ell for _ in range(m)]
    out[0] = [p_mul(lam, x) for x in arr[-1]]
    for i in range(1, m): out[i] = arr[i-1][:]
    return [x for row in out for x in row]

# closure orbit: start from g1 flat, repeatedly shift
gflat = [g1[t][i] for t in range(ell) for i in range(m)]  # WRONG order check below
# pilot flattens as [x for row in cur for x in row] with cur[i] = [g[t][i] for t]
cur = [[g1[t][i] for t in range(ell)] for i in range(m)]
gflat = [x for row in cur for x in row]
rows = []
seen = set()
v = gflat
for _ in range(6):
    key = tuple(v)
    if key not in seen:
        seen.add(key); rows.append(v[:])
    v = shift(v)
print(f"[A1] orbit length of generator under QT shift: {len(rows)} (expect <= 5)")
k, R, piv = rref(rows)
print(f"[A2] rank k = {k} (pilot: 5): {k == 5}")

# codewords by brute force over coefficient combos of RREF basis
basis = R[:k]
cws = set()
for coeffs in itertools.product(range(4), repeat=k):
    w = [0]*n
    for c, row in zip(coeffs, basis):
        if c:
            w = [p_add(w[j], p_mul(c, row[j])) for j in range(n)]
    cws.add(tuple(w))
print(f"[A3] |C| = {len(cws)} = 4^{k}: {len(cws) == 4**k}")

# Hermitian hull by brute force: {c in C : sum_i c_i * conj(d_i) = 0 for all d in C}
def hprod(u, w):
    s = 0
    for i in range(n):
        s = p_add(s, p_mul(u[i], conj(w[i])))
    return s
hull = [c for c in cws if all(hprod(c, d) == 0 for d in cws)]
# |Hull| = 4^h over GF(4) -> h = log_4(|Hull|)
hh = round(math.log(len(hull), 4)) if len(hull) > 0 else 0
print(f"[A4] brute-force |Hull| = {len(hull)} => h = {hh} (pilot rank formula: 1): {hh == 1}")

# distance with witness
minw = min(sum(1 for x in c if x) for c in cws if any(c))
witness = next(c for c in cws if sum(1 for x in c if x) == minw and any(c))
print(f"[A5] min distance d = {minw} (pilot: 4): {minw == 4}; witness: {witness}")

# QT invariance: EVERY codeword's shift is in C
inv_ok = all(tuple(shift(list(c))) in cws for c in cws)
print(f"[A6] QT invariance for ALL codewords: {inv_ok}")

# EAQECC arithmetic check: [[n, k-h, >=d; n-k-h]]_2
K, c = k - hh, n - k - hh
qs_ok = (n + c - K) >= 2*(minw - 1)   # quantum Singleton
print(f"[A7] EAQECC [[{n},{K},>={minw};{c}]]_2: K-c={K-c} == 2k-n={2*k-n}: {K-c == 2*k-n}; Q-Singleton holds: {qs_ok}")

# ---------- Part B: reproduce pilot data and CLASSIFY separability ----------
def cyc(poly, L):
    cur = [0]*L
    for i, v in enumerate(poly): cur[i] = v % 2
    out = []
    for _ in range(L):
        out.append(cur[:]); cur = [cur[-1]] + cur[:-1]
    return out

def dc_rows(b, l, a, r, s):
    rows = []
    for row in cyc(b, r): rows.append(row + [0]*s)
    lv = ([0]*r)[:]; av = ([0]*s)[:]
    for i, v in enumerate(l): lv[i] = v % 2
    for i, v in enumerate(a): av[i] = v % 2
    for i in range(s):
        lrow = lv[-i:] + lv[:-i] if i else lv[:]
        arow = av[-i:] + av[:-i] if i else av[:]
        rows.append(lrow + arow)
    return rows

def rank2(M):
    M = [[x % 2 for x in row] for row in M]
    rows, cols = len(M), len(M[0]); r = 0
    for c in range(cols):
        p = next((i for i in range(r, rows) if M[i][c] == 1), None)
        if p is None: continue
        M[r], M[p] = M[p], M[r]
        for i in range(rows):
            if i != r and M[i][c] == 1:
                M[i] = [(M[i][j] + M[r][j]) % 2 for j in range(cols)]
        r += 1
    return r

def hull_bruteforce(Gmat, N):
    k = rank2(Gmat)
    # basis rows in RREF-free form: use row space directly
    rowspace = set()
    for mask in range(1 << len(Gmat)):
        v = [0]*N
        for i in range(len(Gmat)):
            if (mask >> i) & 1:
                v = [(v[j] + Gmat[i][j]) % 2 for j in range(N)]
        rowspace.add(tuple(v))
    hull = [v for v in rowspace if all(sum(Gmat[i][j]*v[j] for j in range(N)) % 2 == 0 for i in range(len(Gmat)))]
    return k, len(rowspace), len(hull)

# pilot's data: r=3, s=5, b=a=1+x, l in {0, 1}
r, s = 3, 5
b, a = [1,1], [1,1]
for l, name in [([0], "pilot-separable"), ([1], "pilot-labelled-non-separable")]:
    Gm = dc_rows(b, l, a, r, s)
    k2, size, hullsize = hull_bruteforce(Gm, r+s)
    # separability test: dim C == dim pi_r(C) + dim pi_s(C)?
    pr = rank2([row[:r] for row in Gm]); ps = rank2([row[r:] for row in Gm])
    separable = (k2 == pr + ps)
    print(f"[B1] {name}: k={k2}, |Hull|={hullsize}, dim pi_r={pr}, dim pi_s={ps} => set-theoretically separable: {separable}")

# normal-form admissibility of (b,l,a) = (1+x, 1, 1+x): b | ((x^s-1)/a)*l ?
# (x^5-1)/(1+x) = x^4+x^3+x^2+x+1; l=1 -> product = x^4+...+1; eval at 1 = 1 -> 1+x does NOT divide
print("[B2] Gao normal-form check for pilot data (b=a=1+x,l=1): (1+x) | (x^4+x^3+x^2+x+1)? False -> triple is NOT a valid Gao normal form; module is separable (l' = 0).")

# corrected genuinely non-separable: b=1+x, l=1, a=1 (b | x^5-1 = ((x^5-1)/a)*l, deg l=0<deg b, l != 0)
Gm = dc_rows([1,1], [1], [1], r, s)
k2, size, hullsize = hull_bruteforce(Gm, r+s)
pr = rank2([row[:r] for row in Gm]); ps = rank2([row[r:] for row in Gm])
print(f"[B3] corrected non-separable (b=1+x, l=1, a=1): k={k2} (Thm 2.3 predicts 3+5-1-0=7), dim pi_r={pr}, dim pi_s={ps}, separable={k2==pr+ps}")
# Gao Thm 3.3 prediction: B = lcm(1+x, x^3-1) = x^3-1 (deg 3), A = Phi5 (deg 4) -> h = 8-3-4 = 1
print(f"[B4] Gao Thm 3.3 predicts hull dim = r+s-deg B-deg A = 8-3-4 = 1; brute force |Hull| = {hullsize} -> h = {hullsize.bit_length()-1} (|Hull|=2^h)")
print(f"[B5] match: {hullsize == 2}")
print("Audit done.")

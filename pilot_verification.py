"""
Phase 0.6 pilot verification (small, honest, reproducible). Pure Python, no galois.
GF(4) = F2[w]/(w^2+w+1), elements 0,1,2=w,3=w^2=w+1. Addition = XOR.
Part A: lambda-QT over GF(4), Hermitian hull via rank formula, invariance, distance.
Part B: Z2 double-cyclic (separable + non-separable), Euclidean hull brute force.
"""
import itertools, math

# ---------- GF(4) ----------
ADD = [[a ^ b for b in range(4)] for a in range(4)]
MUL = [[0]*4 for _ in range(4)]
for a in range(4):
    for b in range(4):
        if a == 0 or b == 0:
            MUL[a][b] = 0
        elif a == 1:
            MUL[a][b] = b
        elif b == 1:
            MUL[a][b] = a
        elif a == 2 and b == 2:
            MUL[a][b] = 3
        elif (a == 2 and b == 3) or (a == 3 and b == 2):
            MUL[a][b] = 1
        elif a == 3 and b == 3:
            MUL[a][b] = 2
def gf_add(a, b): return ADD[a][b]
def gf_mul(a, b): return MUL[a][b]
def gf_conj(a): return {0:0, 1:1, 2:3, 3:2}[a]  # Frobenius x->x^2
def gf_inv(a):
    return {1:1, 2:3, 3:2}[a]
def gf_sub(a, b): return ADD[a][b]  # char 2

def gf_rref(M):
    M = [row[:] for row in M]
    rows, cols = len(M), len(M[0])
    r = 0; piv = []
    for c in range(cols):
        p = None
        for i in range(r, rows):
            if M[i][c] != 0:
                p = i; break
        if p is None: continue
        M[r], M[p] = M[p], M[r]
        inv = gf_inv(M[r][c])
        M[r] = [gf_mul(x, inv) for x in M[r]]
        for i in range(rows):
            if i != r and M[i][c] != 0:
                f = M[i][c]
                M[i] = [gf_sub(M[i][j], gf_mul(f, M[r][j])) for j in range(cols)]
        piv.append(c); r += 1
        if r == rows: break
    return r, M, piv

def gf_rank(M): return gf_rref(M)[0]

print("=== Part A: QT code over GF(4) ===")
w = 2; lam = 3  # w^2, lam^3=1
print(f"GF(4): w=2, lambda=w^2=3, lambda^3={gf_mul(gf_mul(lam,lam),lam)} (expect 1)")
m, ell = 5, 2; n = m*ell

def qt_shift(arr):
    # arr: list of m rows, each list of ell GF4 ints
    out = [[0]*ell for _ in range(m)]
    out[0] = [gf_mul(lam, x) for x in arr[-1]]
    for i in range(1, m):
        out[i] = arr[i-1][:]
    return out

def gen_from_gens(gens):
    rows = []
    for g in gens:
        # g: list of ell polys (each list of m coeffs) -> m x ell array
        arr = [[g[t][i] for t in range(ell)] for i in range(m)]
        cur = arr
        for _ in range(m):
            rows.append([x for row in cur for x in row])
            cur = qt_shift(cur)
    return rows

# 1-generator QT code found by random search (seed 0, trial 0): k=5, h=1 (nontrivial hull)
g1 = [[3,3,0,2,3],[3,2,3,2,1]]
G = gen_from_gens([g1])
k, R, piv = gf_rref(G)
print(f"Generator rows={len(G)}, n={n}, rank k={k}, pivots={piv}")
Gk = R[:k]
# G G^dagger
def mat_mul(A, B):
    return [[__import__('functools').reduce(lambda s, t: gf_add(s, gf_mul(A[i][t], B[t][j])), range(len(B)), 0) for j in range(len(B[0]))] for i in range(len(A))]
Gd = [[gf_conj(Gk[j][i]) for j in range(k)] for i in range(n)]  # n x k? careful: Gk is k x n, G^dagger is n x k
# Build G^dagger (n x k): entry (i,j) = conj(Gk[j][i])
GGd = mat_mul(Gk, Gd)
rGG = gf_rank(GGd)
h = k - rGG
print(f"rank(G G^dagger)={rGG} => Hermitian hull dim h={h}")

def in_span(vec):
    v = vec[:]
    for i in range(k):
        row = R[i]
        pc = next((c for c in range(n) if row[c] != 0), None)
        if pc is not None and v[pc] != 0:
            f = v[pc]
            v = [gf_sub(v[j], gf_mul(f, row[j])) for j in range(n)]
    return all(x == 0 for x in v)

arr0 = [Gk[0][i*ell:(i+1)*ell] for i in range(m)]
sh = qt_shift(arr0)
sh_flat = [x for row in sh for x in row]
print("QT invariance (row0 shifted in code):", in_span(sh_flat))

minw = n+1
for coeffs in itertools.product(range(4), repeat=k):
    if all(c == 0 for c in coeffs): continue
    cw = [0]*n
    for c, row in zip(coeffs, Gk):
        if c:
            cw = [gf_add(cw[j], gf_mul(c, row[j])) for j in range(n)]
    minw = min(minw, sum(1 for x in cw if x != 0))
print(f"min distance d={minw} (enumeration over 4^{k})")
print(f"Classical [{n},{k},{minw}]_4, h={h} => EAQECC [[{n},{k-h},>={minw};{n-k-h}]]_2 (Guenda/Galindo hull construction), K-c={2*k-n}")

print()
print("=== Part B: Z2 double-cyclic ===")
def gf2_rank(M):
    M = [[x % 2 for x in row] for row in M]
    rows, cols = len(M), len(M[0]); r = 0
    for c in range(cols):
        p = None
        for i in range(r, rows):
            if M[i][c] == 1: p = i; break
        if p is None: continue
        M[r], M[p] = M[p], M[r]
        for i in range(rows):
            if i != r and M[i][c] == 1:
                M[i] = [(M[i][j] + M[r][j]) % 2 for j in range(cols)]
        r += 1
    return r

def cyclic_expand(poly, length):
    cur = [0]*length
    for i, v in enumerate(poly): cur[i] = v % 2
    rows = []
    for _ in range(length):
        rows.append(cur[:]); cur = [cur[-1]] + cur[:-1]
    return rows

def dc_gen(b, l, a, r, s):
    rows = []
    for row in cyclic_expand(b, r):
        rows.append(row + [0]*s)
    lv = [0]*r
    for i, v in enumerate(l): lv[i] = v % 2
    av = [0]*s
    for i, v in enumerate(a): av[i] = v % 2
    for i in range(s):
        lrow = lv[-i:] + lv[:-i] if i else lv[:]
        arow = av[-i:] + av[:-i] if i else av[:]
        rows.append(lrow + arow)
    return rows

def hull_dim(Gmat):
    k = gf2_rank(Gmat)
    GGT = [[sum(Gmat[i][t]*Gmat[j][t] for t in range(len(Gmat[0]))) % 2 for j in range(len(Gmat))] for i in range(len(Gmat))]
    return k, k - gf2_rank(GGT)

r, s = 3, 5
b, a = [1,1], [1,1]
Gsep = dc_gen(b, [0], a, r, s)
ksep, hsep = hull_dim(Gsep)
print(f"Separable (b=1+x,a=1+x): k={ksep}, h={hsep}; Gao-Wu-Fu predicts h=0 => match={hsep==0}")
Gns = dc_gen(b, [1], a, r, s)
kns, hns = hull_dim(Gns)
print(f"Non-separable (l=1): k={kns}, h={hns}")

def is_dc(Gmat, r, s):
    base = gf2_rank(Gmat)
    for row in Gmat:
        sh = row[:r][-1:] + row[:r][:-1] + row[r:][-1:] + row[r:][:-1]
        if gf2_rank(Gmat + [sh]) != base: return False
    return True
print("Double-cyclic invariance: separable", is_dc(Gsep, r, s), " non-separable", is_dc(Gns, r, s))

# brute force hull size for non-separable
seen = set()
for mask in range(1 << len(Gns)):
    v = [0]*(r+s)
    for i in range(len(Gns)):
        if (mask >> i) & 1:
            v = [(v[j] + Gns[i][j]) % 2 for j in range(r+s)]
    seen.add(tuple(v))
hull = {v for v in seen if all(sum(Gns[i][j]*v[j] for j in range(r+s)) % 2 == 0 for i in range(len(Gns)))}
hh = int(round(math.log2(len(hull)))) if hull else 0
print(f"Brute force: |C|={len(seen)}, |Hull|={len(hull)} => h={hh}, matches rank formula={hh==hns}")
print("Pilot done.")

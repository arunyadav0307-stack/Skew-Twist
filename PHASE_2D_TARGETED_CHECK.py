#!/usr/bin/env python3
# PHASE_2D_TARGETED_CHECK.py
# Phase 2D — targeted, independent consistency check of the corrected F9 arithmetic
# for Candidate A (and the surrounding certified values), written from a SEPARATE
# code path: F9 is built here from scratch as F3[a]/(a^2+1) with polynomial
# arithmetic; nothing is imported or exec'd from CT3_PHASE2C_REAUDIT.py.
# Purpose: certify the Phase 2D correction of the false intermediate value
# "Omega(g,g) = 2+2+4 = 8 = -1" (Z/9 arithmetic) stated in
# CT3_CANDIDATE_CONSTRUCTIONS.md (Phase 2B) and CT3_CANDIDATE_A_REAUDIT.md (Phase 2C).
# True F9 (characteristic 3) value: phi3(g,g) = 1, Omega(g,g) = 2 = -1.
# The certified parameters [[6,5,2;1]]_9 must be shown UNAFFECTED.
# Minimal necessary test only — no new search campaign. Date 2026-12-22.
#
#   python3 PHASE_2D_TARGETED_CHECK.py > PHASE_2D_TARGETED_CHECK_OUTPUT.txt

# ---- F3 arithmetic -------------------------------------------------------
def f3add(x, y): return (x + y) % 3
def f3mul(x, y): return (x * y) % 3

# ---- F9 = F3[a]/(a^2+1); element (a, b) <-> a + b*a, encoded a + 3*b ----
def f9add(x, y):
    a1, b1 = x % 3, x // 3
    a2, b2 = y % 3, y // 3
    return f3add(a1, a2) + 3 * f3add(b1, b2)
def f9neg(x):
    a, b = x % 3, x // 3
    return ((-a) % 3) + 3 * ((-b) % 3)
def f9sub(x, y): return f9add(x, f9neg(y))
def f9mul(x, y):
    a1, b1 = x % 3, x // 3
    a2, b2 = y % 3, y // 3
    # (a1 + b1 t)(a2 + b2 t) = (a1a2 - b1b2) + (a1b2 + b1a2) t, t^2 = -1
    return f3add(f3mul(a1, a2), f3mul(2, f3mul(b1, b2))) + 3 * f3add(f3mul(a1, b2), f3mul(b1, a2))
def f9inv(x):
    for y in range(9):
        if f9mul(x, y) == 1:
            return y
    raise ZeroDivisionError(x)

# ---- sanity: field axioms actually hold (quick, targeted) ---------------
assert f9add(2, 2) == 1, "char 3: 2+2 must be 1"
assert f9neg(1) == 2, "-1 in F9 must be 2"
assert all(f9mul(x, f9inv(x)) == 1 for x in range(1, 9))
assert all(f9add(x, f9neg(x)) == 0 for x in range(9))
print("F9 axioms (spot): 2+2 =", f9add(2, 2), "; -1 =", f9neg(1), "; inverses OK")

# ---- the three forms phi1, phi2, phi3 (kappa = 0, sigma = id) ----------
# x = (u | d0 + v d1), Phi(x) = (x1, x2, x3) = (u, d0, d1) in F^{3n}
def phi1(x, y, n):  # block 1 (u/u)
    s = 0
    for k in range(n):
        s = f9add(s, f9mul(x[0][k], y[0][k]))
    return s
def phi2(x, y, n):  # block 2 (d0/d0)
    s = 0
    for k in range(n):
        s = f9add(s, f9mul(x[1][k], y[1][k]))
    return s
def phi3(x, y, n):  # coupling: d0-d1 cross terms
    s = 0
    for k in range(n):
        s = f9add(s, f9add(f9mul(x[1][k], y[2][k]), f9mul(x[2][k], y[1][k])))
    return s
def Omega(x, y, n):
    return f9add(f9add(phi1(x, y, n), phi2(x, y, n)), phi3(x, y, n))

# ---- Candidate A: F9, n = 2, lam = 1, kappa = 0, g = (1,1|1,1|1,1) ------
n = 2
g = ((1, 1), (1, 1), (1, 1))
p1, p2, p3 = phi1(g, g, n), phi2(g, g, n), phi3(g, g, n)
Om = Omega(g, g, n)
print()
print("Candidate A: g = (1,1 | 1,1 | 1,1) in M, Phi(g) = (1,1,1,1,1,1)")
print("  phi1(g,g) =", p1, "  phi2(g,g) =", p2, "  phi3(g,g) =", p3)
print("  Omega(g,g) = phi1+phi2+phi3 =", Om, " (= -1 in F9: ", f9neg(1), ")")
assert (p1, p2, p3, Om) == (2, 2, 1, 2), (p1, p2, p3, Om)
assert Om == f9neg(1) and Om != 0
print("  CORRECTED VALUES CONFIRMED: phi3 = 1 (2+2=1 in char 3), Omega = 2 = -1 != 0")
print("  The written '2+2+4 = 8 = -1' is Z/9 arithmetic and is FALSE in F9.")

# rank Gamma_Omega, c, K (all routes), d_Q by direct enumeration of the dual
def vec(m): return m[0] + m[1] + m[2]
def unvec(v, n): return (v[:n], v[n:2*n], v[2*n:])
gv = vec(g)
def Om_xy(xv, yv):
    return Omega(unvec(xv, n), unvec(yv, n), n)
# Gamma_Omega = [[Omega(g,g)]] -> rank 1
assert Om_xy(gv, gv) != 0
c = 1
kE = 1
N = 3 * n
rad_dim = 0          # E cap dual_Omega: g not in its own dual since Omega(g,g)!=0
s_ext = 2*c + 2*rad_dim + c
K1 = N - 2*kE + c
K2 = N - kE - rad_dim
K3 = N + 2*c - s_ext
K4 = N - 2*kE + c  # Wilde-Brun Thm 1 form, k_WB = 4
assert K1 == K2 == K3 == K4 == 5
# dual D = {y : Omega(g,y) = 0}; enumerate all 9^6 vectors (targeted, single code)
import itertools
dual = []
for t in itertools.product(range(9), repeat=N):
    if Om_xy(gv, t) == 0:
        dual.append(t)
assert len(dual) == 9**5, len(dual)
def wt(t): return sum(1 for c_ in t if c_ != 0)
def in_span_E(t):  # E = span{gv}
    return any(all(f9mul(s, gv[i]) == t[i] for i in range(N)) for s in range(9))
dQ = min(wt(t) for t in dual if not in_span_E(t))
min_wt_dual = min(wt(t) for t in dual if any(c_ != 0 for c_ in t))
assert dQ == 2 and min_wt_dual == 2
# weight-1 check: Omega(e_i, g) values for i = 0..5
ei_vals = []
for i in range(N):
    e = tuple(1 if j == i else 0 for j in range(N))
    ei_vals.append(Om_xy(e, gv))
assert all(v != 0 for v in ei_vals) and ei_vals == [1, 1, 2, 2, 1, 1], ei_vals
print("  Gamma_Omega = [[%d]] -> rank 1 -> c = 1" % Om)
print("  K routes: N-2kE+c = %d, N-kE-dimrad = %d, N+2c-s_ext = %d -> K = 5" % (K1, K2, K3))
print("  |Omega-dual| = 9^5 = %d enumerated; d_Q = min wt(D\\E) = %d; min nonzero wt(D) = %d" % (len(dual), dQ, min_wt_dual))
print("  Omega(e_i, g) for i=0..5 (u|d0|d1 blocks):", ei_vals, "-> all nonzero, no wt-1 dual vector")
print("  K+c = %d = N: maximally entangled; BDH: K+2(d-1) = 7 = N+c saturated; unassisted 7 > 6" % (K1+c))
print("  CERTIFIED [[6,5,2;1]]_9 UNAFFECTED by the correction (rank [[2]] = rank [[8]] = 1).")

# ---- Candidate B spot check: gB = (0,0|0,0|2,4), lam = 3 ----------------
gB = ((0, 0), (0, 0), (2, 4))
OmB = Omega(gB, gB, n)
assert OmB == 0, OmB   # phi3 = d0.d1 + d1.d0 with d0 = (0,0) -> 0
print()
print("Candidate B: gB = (0,0 | 0,0 | 2,4): Omega(gB,gB) =", OmB, "-> Gamma_Omega = (0), c = 0, K = 4 (unchanged)")

# ---- S1-corrected F4 strictness example: F4 = F2[b]/(b^2+b+1) ------------
# element (a1,b1) <-> a1 + b1*b encoded a1 + 2*b1; char 2.
def f4add(x, y): return x ^ y
def f4mul(x, y):
    r = 0
    for i in range(2):
        for j in range(2):
            if (x >> i) & 1 and (y >> j) & 1:
                r ^= 1 << (i + j)
    if (r >> 2) & 1:
        r ^= 0b100
        r ^= 0b011          # b^2 = b + 1
    return r
# g = (1 | v): a = (1), d0 = (0), d1 = (1), n = 1
gf4 = ((1,), (0,), (1,))
p1f = f4mul(gf4[0][0], gf4[0][0])
p2f = f4mul(gf4[1][0], gf4[1][0])
p3f = f4add(f4mul(gf4[1][0], gf4[2][0]), f4mul(gf4[2][0], gf4[1][0]))
Omf = f4add(f4add(p1f, p2f), p3f)
assert (p1f, p2f, p3f, Omf) == (1, 0, 0, 1), (p1f, p2f, p3f, Omf)
print()
print("S1-corrected F4 example: g = (1 | v): phi = (1, 0, 0), Omega =", Omf, "!= 0 (S1 value re-confirmed)")

print()
print("=" * 70)
print("TARGETED CHECK PASS: corrected F9 values confirmed via independent code;")
print("certified parameters of Candidates A and B unaffected; S1 value re-confirmed.")
print("Reproduce: python3 PHASE_2D_TARGETED_CHECK.py > PHASE_2D_TARGETED_CHECK_OUTPUT.txt")

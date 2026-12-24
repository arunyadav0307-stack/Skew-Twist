#!/usr/bin/env python3
# ct2_hull_identity_adjudicator.py (fast): detect discrepancies via Gram kernels,
# brute-force-verify ONLY small discrepancy cases (k <= 3).
import itertools
exec(open('CT2_INDEPENDENT_VERIFICATION.py').read().split('results = []')[0])

F = F9
s, s_inv = sig_f9(0)
R = Ring(F, 2, 4)
amb = Amb(R, 0, s, s_inv)

def pair3(x, y):
    p1 = p2 = p3 = 0
    for k in range(R.n):
        p1 = F.add(p1, F.mul(x[0][k], s(y[0][k])))
        p2 = F.add(p2, F.mul(x[1][k], s(y[1][k])))
        p3 = F.add(p3, F.add(F.mul(x[1][k], s(y[2][k])), F.mul(x[2][k], s(y[1][k]))))
    return (p1, p2, p3)

def hull_by(amb, C, mode):
    # mode 'merged': conditions (phi1+phi2, phi3); mode 'three': (phi1, phi2, phi3)
    Fp, k = C.F, C.k
    eqs = []
    for j in range(k):
        yj = amb.unvec(C.rows[j])
        for i in range(k):
            xi = amb.unvec(C.rows[i])
            p3v = pair3(xi, yj)
            if mode == 'merged':
                eqs.append((Fp.add(p3v[0], p3v[1]), p3v[2]))  # per (i,j): not right shape
    # proper: rows indexed by (j, condition), columns by i
    eqs = []
    for j in range(k):
        yj = amb.unvec(C.rows[j])
        if mode == 'merged':
            for cond in range(2):
                row = []
                for i in range(k):
                    p = amb.pair(amb.unvec(C.rows[i]), yj)
                    row.append(p[0] if cond == 0 else p[1])
                eqs.append(tuple(row))
        else:
            for cond in range(3):
                row = []
                for i in range(k):
                    p = pair3(amb.unvec(C.rows[i]), yj)
                    row.append(p[cond])
                eqs.append(tuple(row))
    tker = ke(Fp, eqs, k)
    hull = []
    for t in tker:
        v = [0] * 6
        for a, row in zip(t, C.rows):
            if a:
                for j in range(6):
                    v[j] = Fp.add(v[j], Fp.mul(a, row[j]))
        hull.append(tuple(v))
    return canon(Fp, hull, 6)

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

def hull_merged_brute(C):
    ms = C.members()
    return canon(F, [x for x in ms if all(amb.pair(amb.unvec(x), amb.unvec(y)) == (0, 0) for y in ms)], 6)
def hull_three_brute(C):
    ms = C.members()
    return canon(F, [x for x in ms if all(pair3(amb.unvec(x), amb.unvec(y)) == (0, 0, 0) for y in ms)], 6)

tot = diff = 0
verified = 0
groups = [[], [[g] for g in dim1], [list(p) for p in dim2],
          [[(one2, zero2, zero2), (zero2, one2, zero2), (zero2, zero2, one2)]]]
for grp in groups:
    for gens in grp:
        C = Code(amb, close_x(amb, gens) if gens else [])
        tot += 1
        hM = hull_by(amb, C, 'merged')
        hT = hull_by(amb, C, 'three')
        if hM != hT:
            diff += 1
            if C.k <= 3 and verified < 3:
                bM, bT = hull_merged_brute(C), hull_three_brute(C)
                ok = (bM == hM) and (bT == hT)
                verified += 1
                print(f"[case {verified}] k = {C.k}, |C| = {len(C.members())}, gram==brute both systems: {ok}")
                print("  basis rows:", C.rows)
                print(f"  hull MERGED (true C ∩ C^perp): dim {len(hM)}: {hM}")
                print(f"  hull THREE-forms (T0b's RHS) : dim {len(hT)}: {hT}")
                for x in hM:
                    if x not in hT:
                        xv = amb.unvec(x)
                        for y in C.rows:
                            p = pair3(xv, amb.unvec(y))
                            if p[0] != 0 or p[1] != 0:
                                print(f"  witness x = {x}: phi1 = {p[0]}, phi2 = {p[1]}, sum = {F.add(p[0], p[1])}, phi3 = {p[2]}")
                                break
                        break
                print()
print(f"[total] {tot} codes; discrepancies (merged != three-forms): {diff}; brute-verified small cases: {verified}")

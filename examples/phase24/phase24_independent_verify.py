#!/usr/bin/env python3
"""Independent Phase 24 verifier.

This file does not import phase24_verify.py.  It reconstructs codes by explicit
polynomial multiplication in S, uses a separate polynomial-tuple field
implementation and echelon elimination, and certifies quantum distance by
increasing-weight search rather than full dual enumeration.

Run:
    python3 -B examples/phase24/phase24_independent_verify.py
"""
from __future__ import annotations

import itertools
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
CAT = json.loads((HERE / "phase24_catalog.json").read_text())
PRIMARY = json.loads((HERE / "phase24_results.json").read_text())
EXPECTED = {r["id"]: r for r in PRIMARY["cases"]}


class BF:
    """Independent finite-field engine using coefficient tuples internally."""

    def __init__(self, spec):
        self.p = spec["p"]
        self.m = spec["m"]
        self.q = self.p ** self.m
        self.mod = spec["modpoly"]
        self.polys = []
        for a in range(self.q):
            x, ds = a, []
            for _ in range(self.m):
                ds.append(x % self.p)
                x //= self.p
            self.polys.append(tuple(ds))
        self.index = {v: i for i, v in enumerate(self.polys)}

    def enc(self, ds):
        return self.index[tuple(x % self.p for x in ds)]

    def add(self, a, b):
        return self.enc([(x + y) % self.p for x, y in zip(self.polys[a], self.polys[b])])

    def neg(self, a):
        return self.enc([(-x) % self.p for x in self.polys[a]])

    def sub(self, a, b):
        return self.add(a, self.neg(b))

    def mul(self, a, b):
        if self.m == 1:
            return (a * b) % self.p
        aa, bb = self.polys[a], self.polys[b]
        z = [0] * (2 * self.m - 1)
        for i, x in enumerate(aa):
            for j, y in enumerate(bb):
                z[i + j] = (z[i + j] + x * y) % self.p
        for d in range(len(z) - 1, self.m - 1, -1):
            lead = z[d]
            for j in range(self.m + 1):
                z[d - self.m + j] = (z[d - self.m + j] - lead * self.mod[j]) % self.p
        return self.enc(z[: self.m])

    def inv(self, a):
        assert a != 0
        # Exhaustive inverse search is intentionally different from the primary
        # implementation's Fermat exponentiation.
        for b in range(1, self.q):
            if self.mul(a, b) == 1:
                return b
        raise ZeroDivisionError(a)

    def pow(self, a, e):
        out = 1
        while e:
            if e & 1:
                out = self.mul(out, a)
            a = self.mul(a, a)
            e //= 2
        return out

    def sigma(self, a, kappa):
        if self.m == 1 or kappa == 0:
            return a
        return self.pow(a, self.p ** kappa)


FIELDS = {name: BF(spec) for name, spec in CAT["fields"].items()}


# Separate echelon implementation: forward elimination followed by back
# substitution, rather than the primary full-RREF routine.
def echelon(F, rows, ncols):
    R = [list(x) for x in rows if any(x)]
    piv = []
    r = 0
    for c in range(ncols):
        p = next((i for i in range(r, len(R)) if R[i][c]), None)
        if p is None:
            continue
        R[r], R[p] = R[p], R[r]
        z = F.inv(R[r][c])
        R[r] = [F.mul(x, z) for x in R[r]]
        for i in range(r + 1, len(R)):
            if R[i][c]:
                z = R[i][c]
                R[i] = [F.sub(R[i][j], F.mul(z, R[r][j])) for j in range(ncols)]
        piv.append(c)
        r += 1
        if r == len(R):
            break
    return R[:r], piv


def reduced(F, rows, ncols):
    R, piv = echelon(F, rows, ncols)
    for i in range(len(R) - 1, -1, -1):
        p = piv[i]
        for j in range(i):
            if R[j][p]:
                z = R[j][p]
                R[j] = [F.sub(R[j][t], F.mul(z, R[i][t])) for t in range(ncols)]
    return [tuple(x) for x in R]


def frank(F, rows, ncols):
    return len(echelon(F, rows, ncols)[0])


def kernel(F, rows, ncols):
    R, piv = echelon(F, rows, ncols)
    # Back-substitute to reduced form for simple free-variable extraction.
    R = [list(x) for x in reduced(F, rows, ncols)]
    free = [c for c in range(ncols) if c not in piv]
    ans = []
    for f in free:
        v = [0] * ncols
        v[f] = 1
        for i, p in enumerate(piv):
            v[p] = F.neg(R[i][f])
        ans.append(tuple(v))
    return ans


def inside(F, rows, v, ncols):
    a = reduced(F, rows, ncols)
    return reduced(F, a + [list(v)], ncols) == a


def dot(F, a, b):
    z = 0
    for x, y in zip(a, b):
        z = F.add(z, F.mul(x, y))
    return z


def all_words(F, basis, ncols):
    ans = []
    for co in itertools.product(range(F.q), repeat=len(basis)):
        v = [0] * ncols
        for a, row in zip(co, basis):
            for j in range(ncols):
                if a:
                    v[j] = F.add(v[j], F.mul(a, row[j]))
        ans.append(tuple(v))
    return ans


def smul(F, s, block, lam, n):
    """Multiply two S representatives by explicit polynomial reduction."""
    z = [0] * (2 * n - 1)
    for i, a in enumerate(s):
        for j, b in enumerate(block):
            z[i + j] = F.add(z[i + j], F.mul(a, b))
    # x^n=lambda, so a high term c*x^deg becomes c*lambda*x^(deg-n).
    for d in range(len(z) - 1, n - 1, -1):
        if z[d]:
            z[d - n] = F.add(z[d - n], F.mul(z[d], lam))
    return tuple(z[:n])


def construct(F, n, lam, generators):
    rows = []
    for g in generators:
        for s in itertools.product(range(F.q), repeat=n):
            blocks = [smul(F, s, list(block), lam, n) for block in g]
            rows.append(tuple(itertools.chain.from_iterable(blocks)))
    return reduced(F, rows, 3 * n)


def shift(F, n, lam, v, inverse=False):
    ans = []
    if not inverse:
        for b in range(3):
            u = v[b * n : (b + 1) * n]
            ans.extend([F.mul(lam, u[-1])] + list(u[:-1]))
    else:
        il = F.inv(lam)
        for b in range(3):
            u = v[b * n : (b + 1) * n]
            ans.extend(list(u[1:]) + [F.mul(il, u[0])])
    return tuple(ans)


def pair_direct(F, n, x, y, kappa):
    """Direct A-valued pairing, returning (F-component,d^0,d^1)."""
    first = d0 = d1 = 0
    for i in range(n):
        first = F.add(first, F.mul(x[i], F.sigma(y[i], kappa)))
        a, b = x[n + i], x[2 * n + i]
        c, d = F.sigma(y[n + i], kappa), F.sigma(y[2 * n + i], kappa)
        d0 = F.add(d0, F.mul(a, c))
        d1 = F.add(d1, F.add(F.mul(a, d), F.mul(b, c)))
    return first, d0, d1


def om(F, n, x, y):
    a, b, c = pair_direct(F, n, x, y, 0)
    return F.add(F.add(a, b), c)


def bw(n, v):
    a = sum(1 for i in range(n) if v[i])
    d = sum(1 for i in range(n) if v[n + i] or v[2 * n + i])
    return a + d


def gw(v):
    return sum(1 for x in v if x)


# Independent polynomial arithmetic for regime classification.
def trim(a):
    a = list(a)
    while len(a) > 1 and not a[-1]:
        a.pop()
    return a


def pdiv(F, a, b):
    a, b = trim(a), trim(b)
    if len(a) < len(b):
        return [0], a
    q = [0] * (len(a) - len(b) + 1)
    r = a[:]
    while len(r) >= len(b) and r != [0]:
        d = len(r) - len(b)
        z = F.mul(r[-1], F.inv(b[-1]))
        q[d] = z
        for j in range(len(b)):
            r[d + j] = F.sub(r[d + j], F.mul(z, b[j]))
        r = trim(r)
    return trim(q), r


def pgcd(F, a, b):
    while trim(b) != [0]:
        _, r = pdiv(F, a, b)
        a, b = trim(b), r
    z = F.inv(a[-1])
    return trim([F.mul(x, z) for x in a])


def irreducible(F, f):
    n = len(f) - 1
    if n == 1:
        return True
    for d in range(1, n // 2 + 1):
        for low in itertools.product(range(F.q), repeat=d):
            if pdiv(F, f, list(low) + [1])[1] == [0]:
                return False
    return True


def regime(F, n, lam):
    f = [F.neg(lam)] + [0] * (n - 1) + [1]
    if irreducible(F, f):
        return "A"
    der = [0] * n
    for i in range(1, n + 1):
        der[i - 1] = F.mul(f[i], i % F.p)
    return "B" if len(pgcd(F, f, trim(der))) == 1 else "C"


def weight_vectors(F, N, w):
    for pos in itertools.combinations(range(N), w):
        for vals in itertools.product(range(1, F.q), repeat=w):
            v = [0] * N
            for j, a in zip(pos, vals):
                v[j] = a
            yield tuple(v)


def quantum_by_weight(F, basis, N, K):
    """Return exact d_Q and a complete lower-weight exclusion certificate."""
    dual = kernel(F, basis, N)
    if K == 0:
        assert all(inside(F, basis, v, N) for v in dual)
        return None, None, [], len(dual)
    excluded = []
    for w in range(1, N + 1):
        tested = 0
        witness = None
        for v in weight_vectors(F, N, w):
            tested += 1
            if all(dot(F, v, b) == 0 for b in basis) and not inside(F, basis, v, N):
                witness = v
                break
        if witness is not None:
            return w, witness, excluded, len(dual)
        # No logical vector of this weight exists; all vectors were tested.
        excluded.append({"weight": w, "tested": tested, "logical": 0})
    raise AssertionError("K>0 but no vector in Euclidean dual minus E")


def check_case(case):
    F = FIELDS[case["field"]]
    exp = EXPECTED[case["id"]]
    n, lam, kappa = case["n"], case["lambda"], case["kappa"]
    N = 3 * n
    basis = construct(F, n, lam, case["generators"])
    assert [list(x) for x in basis] == exp["canonical_basis"], case["id"] + ": canonical basis"
    k = len(basis)
    assert k == exp["k"]
    words = all_words(F, basis, N)
    assert len(words) == exp["codeword_count"]
    for v in basis:
        assert inside(F, basis, shift(F, n, lam, v), N)
        assert inside(F, basis, shift(F, n, lam, v, True), N)
    exhaustive_shift = len(words) <= 1000
    if exhaustive_shift:
        for v in words:
            assert inside(F, basis, shift(F, n, lam, v), N)
            assert inside(F, basis, shift(F, n, lam, v, True), N)
    assert exp["codewords_shift_checked"] == (len(words) if exhaustive_shift else k)

    G1 = [[0] * k for _ in range(k)]
    G2 = [[0] * k for _ in range(k)]
    G3 = [[0] * k for _ in range(k)]
    for i in range(k):
        for j in range(k):
            G1[i][j], G2[i][j], G3[i][j] = pair_direct(F, n, basis[i], basis[j], kappa)
    G = [G1[i] + G2[i] + G3[i] for i in range(k)]
    GT = [[G1[j][i] for j in range(k)] + [G2[j][i] for j in range(k)] + [G3[j][i] for j in range(k)] for i in range(k)]
    GE = [[dot(F, basis[i], basis[j]) for j in range(k)] for i in range(k)]
    assert frank(F, G, 3 * k) == exp["rank_Gamma"]
    assert frank(F, GT, 3 * k) == exp["rank_Gamma_tilde"]
    assert frank(F, GE, k) == exp["rank_Gram_E"]
    assert G1 == exp["Gamma1"] and G2 == exp["Gamma2"] and G3 == exp["Gamma3"]
    assert GE == exp["Gram_E"]

    hull = [v for v in words if all(pair_direct(F, n, b, v, kappa) == (0, 0, 0) for b in basis)]
    hb = reduced(F, hull, N)
    assert len(hb) == exp["dim_h_kappa"] == k - frank(F, GT, 3 * k)
    assert [list(x) for x in hb] == exp["hull_basis"]
    assert regime(F, n, lam) == exp["regime"]

    nz = [v for v in words if any(v)]
    db = min(bw(n, v) for v in nz)
    dg = min(gw(v) for v in nz)
    assert db == exp["d_block_alphabet"]
    assert dg == exp["d_gray_profile"]

    if kappa == 0:
        GO = [[om(F, n, basis[i], basis[j]) for j in range(k)] for i in range(k)]
        assert GO == exp["Gamma_Omega"]
        assert frank(F, GO, k) == exp["rank_Gamma_Omega"]
        rad = [v for v in words if all(om(F, n, v, b) == 0 for b in basis)]
        rb = reduced(F, rad, N)
        assert len(rb) == exp["dim_rad_Omega"] == k - frank(F, GO, k)
        eh = [v for v in words if all(dot(F, v, b) == 0 for b in basis)]
        eb = reduced(F, eh, N)
        assert len(eb) == exp["dim_h_E"] == k - frank(F, GE, k)
        c = frank(F, GE, k)
        K = N - 2 * k + c
        assert c == exp["c_entanglement"] and K == exp["K"]
        assert K == N - k - len(eb) and K + c <= N
        dQ, witness, excluded, dual_dim = quantum_by_weight(F, basis, N, K)
        q = exp["quantum"]
        assert dual_dim == q["dual_dimension"] == N - k
        assert q["dual_vectors_enumerated"] == F.q ** (N - k)
        # |D\E|=|D|-|D intersect E|, with D intersect E equal to the
        # Euclidean hull.  This independently checks the primary enumeration count.
        assert q["logical_vectors"] == F.q ** (N - k) - F.q ** len(eb)
        assert dQ == q["d_Q"], (case["id"], dQ, q["d_Q"])
        if dQ is None:
            assert K == 0 and q["eaqecc"] is None
        else:
            assert gw(witness) == dQ
            assert all(dot(F, witness, b) == 0 for b in basis)
            assert not inside(F, basis, witness, N)
            assert q["eaqecc"] == f"[[{N},{K},{dQ};{c}]]_{F.q}"
        cert = "; ".join(f"w={x['weight']}:{x['tested']} tested/0 logical" for x in excluded) or "none needed"
    else:
        assert exp["quantum"] is None
        cert = "not applicable (kappa != 0)"
    return f"{case['id']}: PASS; canonical basis, S-multiples, forms, ranks, hulls, distances, and parameters agree; quantum certificate [{cert}]"


def main():
    lines = ["Phase 24 independent verification"]
    for case in CAT["cases"]:
        lines.append(check_case(case))
    new = [c for c in CAT["cases"] if c["role"] == "new"]
    existing = [c for c in CAT["cases"] if c["role"] == "existing"]
    audit = [c for c in CAT["cases"] if c["role"] == "audit"]
    assert len(new) == 9
    lines.append(f"Independent verification PASS: {len(existing)} existing pairing cases ({len(audit)} additional audit samples) and {len(new)} new examples")
    lines.append("The independent route used explicit S-polynomial multiples and increasing-weight Euclidean-dual certificates, not the primary full-dual enumerator.")
    (HERE / "phase24_independent_verification.txt").write_text("\n".join(lines) + "\n")
    print("\n".join(lines[-3:]))


if __name__ == "__main__":
    main()

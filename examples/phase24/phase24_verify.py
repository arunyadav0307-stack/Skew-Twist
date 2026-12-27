#!/usr/bin/env python3
"""Phase 24 deterministic construction and exact verification.

Run from the repository root:
    python3 -B examples/phase24/phase24_verify.py

The input is the raw profile-generator catalog in phase24_catalog.json.  This
script deliberately uses full Euclidean-dual enumeration.  The companion
phase24_independent_verify.py uses a separate field/linear-algebra implementation
and increasing-weight certificates instead.

No theorem is proved by this finite computation.  The script certifies the
printed finite objects and their parameters; universal statements remain in the
manuscript proofs.
"""
from __future__ import annotations

import csv
import hashlib
import itertools
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
CATALOG_PATH = HERE / "phase24_catalog.json"
CATALOG = json.loads(CATALOG_PATH.read_text())


class Field:
    """Exact F_{p^m}, with base-p integer element encoding.

    For m=1 arithmetic is simply arithmetic modulo p.  For m>1, elements are
    polynomial coefficient tuples modulo the catalog's monic modulus.
    """

    def __init__(self, name: str, spec: dict):
        self.name = name
        self.p = int(spec["p"])
        self.m = int(spec["m"])
        self.q = self.p ** self.m
        self.modpoly = spec["modpoly"]
        if self.m == 1:
            assert self.modpoly is None
        else:
            assert len(self.modpoly) == self.m + 1
            assert self.modpoly[-1] == 1
            self.modpoly = [int(x) % self.p for x in self.modpoly]
        self.digits = []
        for a in range(self.q):
            x, ds = a, []
            for _ in range(self.m):
                ds.append(x % self.p)
                x //= self.p
            self.digits.append(tuple(ds))
        self.from_digits_cache = {ds: a for a, ds in enumerate(self.digits)}

    def from_digits(self, ds) -> int:
        return self.from_digits_cache[tuple(int(x) % self.p for x in ds)]

    def add(self, a: int, b: int) -> int:
        if self.m == 1:
            return (a + b) % self.p
        return self.from_digits([(x + y) % self.p for x, y in zip(self.digits[a], self.digits[b])])

    def neg(self, a: int) -> int:
        if self.m == 1:
            return (-a) % self.p
        return self.from_digits([(-x) % self.p for x in self.digits[a]])

    def sub(self, a: int, b: int) -> int:
        return self.add(a, self.neg(b))

    def mul(self, a: int, b: int) -> int:
        if self.m == 1:
            return (a * b) % self.p
        aa, bb = self.digits[a], self.digits[b]
        prod = [0] * (2 * self.m - 1)
        for i, x in enumerate(aa):
            if x:
                for j, y in enumerate(bb):
                    if y:
                        prod[i + j] = (prod[i + j] + x * y) % self.p
        # Ascending modulus coefficients, with a monic leading coefficient.
        for deg in range(len(prod) - 1, self.m - 1, -1):
            lead = prod[deg] % self.p
            if lead:
                shift = deg - self.m
                for j in range(self.m + 1):
                    prod[shift + j] = (prod[shift + j] - lead * self.modpoly[j]) % self.p
        return self.from_digits(prod[: self.m])

    def pow(self, a: int, e: int) -> int:
        if e == 0:
            return 1
        if a == 0:
            return 0
        out, base = 1, a
        while e:
            if e & 1:
                out = self.mul(out, base)
            base = self.mul(base, base)
            e >>= 1
        return out

    def inv(self, a: int) -> int:
        if a == 0:
            raise ZeroDivisionError("zero has no inverse")
        return self.pow(a, self.q - 2)

    def sigma(self, a: int, kappa: int) -> int:
        if self.m == 1 or kappa == 0:
            return a
        return self.pow(a, self.p ** kappa)

    def check_field(self) -> None:
        assert self.q == self.p ** self.m
        for a in range(self.q):
            assert self.add(a, 0) == a and self.mul(a, 1) == a
            assert self.add(a, self.neg(a)) == 0
            if a:
                assert self.mul(a, self.inv(a)) == 1
            for b in range(self.q):
                assert self.add(a, b) == self.add(b, a)
                assert self.mul(a, b) == self.mul(b, a)
                for c in range(self.q):
                    assert self.mul(self.add(a, b), c) == self.add(self.mul(a, c), self.mul(b, c))
        for kappa in range(self.m):
            tab = [self.sigma(a, kappa) for a in range(self.q)]
            assert len(set(tab)) == self.q
            assert tab[0] == 0 and tab[1] == 1
            cur = list(range(self.q))
            for _ in range(self.m):
                cur = [tab[x] for x in cur]
            assert cur == list(range(self.q))


FIELDS = {name: Field(name, spec) for name, spec in CATALOG["fields"].items()}
for _F in FIELDS.values():
    _F.check_field()


# ---------------------------------------------------------------------------
# Linear algebra and finite enumerations
# ---------------------------------------------------------------------------
def rref_with_pivots(F: Field, rows, ncols: int):
    R = [list(map(int, row)) for row in rows if any(row)]
    pivots, r = [], 0
    for col in range(ncols):
        pivot = next((i for i in range(r, len(R)) if R[i][col] != 0), None)
        if pivot is None:
            continue
        R[r], R[pivot] = R[pivot], R[r]
        iv = F.inv(R[r][col])
        R[r] = [F.mul(x, iv) for x in R[r]]
        for i in range(len(R)):
            if i != r and R[i][col] != 0:
                a = R[i][col]
                R[i] = [F.sub(R[i][j], F.mul(a, R[r][j])) for j in range(ncols)]
        pivots.append(col)
        r += 1
        if r == len(R):
            break
    return [tuple(row) for row in R[:r]], pivots


def rref(F: Field, rows, ncols: int):
    return rref_with_pivots(F, rows, ncols)[0]


def rank(F: Field, rows, ncols: int) -> int:
    return len(rref(F, rows, ncols))


def nullspace(F: Field, rows, ncols: int):
    R, pivots = rref_with_pivots(F, rows, ncols)
    free = [j for j in range(ncols) if j not in pivots]
    out = []
    for f in free:
        v = [0] * ncols
        v[f] = 1
        for i, p in enumerate(pivots):
            v[p] = F.neg(R[i][f])
        out.append(tuple(v))
    return out


def in_span(F: Field, rows, v, ncols: int) -> bool:
    base = rref(F, rows, ncols)
    return rref(F, list(base) + [list(v)], ncols) == base


def dot(F: Field, x, y) -> int:
    out = 0
    for a, b in zip(x, y):
        out = F.add(out, F.mul(a, b))
    return out


def members(F: Field, basis, ncols: int):
    out = []
    for coeff in itertools.product(range(F.q), repeat=len(basis)):
        v = [0] * ncols
        for a, row in zip(coeff, basis):
            if a:
                for j in range(ncols):
                    v[j] = F.add(v[j], F.mul(a, row[j]))
        out.append(tuple(v))
    return out


def shift(F: Field, n: int, lam: int, v, inverse: bool = False):
    if not inverse:
        out = []
        for b in range(3):
            u = v[b * n : (b + 1) * n]
            out.extend([F.mul(lam, u[-1])] + list(u[:-1]))
        return tuple(out)
    il = F.inv(lam)
    out = []
    for b in range(3):
        u = v[b * n : (b + 1) * n]
        out.extend(list(u[1:]) + [F.mul(il, u[0])])
    return tuple(out)


def closure(F: Field, n: int, lam: int, generators):
    # Since T_lambda^n=lambda*I, shifts 0,...,n-1 of each raw generator
    # already give an invariant F-span.  This is an exact S-closure.
    raw = []
    for g in generators:
        v = tuple(itertools.chain.from_iterable(g))
        assert len(v) == 3 * n
        cur = v
        for _ in range(n):
            raw.append(cur)
            cur = shift(F, n, lam, cur)
    return rref(F, raw, 3 * n)


def forms(F: Field, n: int, x, y, kappa: int):
    sy = [F.sigma(z, kappa) for z in y]
    x1, x2, x3 = x[:n], x[n : 2 * n], x[2 * n :]
    y1, y2, y3 = sy[:n], sy[n : 2 * n], sy[2 * n :]
    p1 = dot(F, x1, y1)
    p2 = dot(F, x2, y2)
    p3 = F.add(dot(F, x2, y3), dot(F, x3, y2))
    return p1, p2, p3


def omega(F: Field, n: int, x, y) -> int:
    a, b, c = forms(F, n, x, y, 0)
    return F.add(F.add(a, b), c)


def block_weight(n: int, v) -> int:
    # Explicit block-alphabet convention, also recorded in the catalog.
    return sum(v[i] != 0 for i in range(n)) + sum(
        1 for i in range(n) if v[n + i] != 0 or v[2 * n + i] != 0
    )


def gray_weight(v) -> int:
    return sum(x != 0 for x in v)


# ---------------------------------------------------------------------------
# Small polynomial routines used only to classify x^n-lambda.
# ---------------------------------------------------------------------------
def ptrim(a):
    a = list(a)
    while len(a) > 1 and a[-1] == 0:
        a.pop()
    return a


def padd(F: Field, a, b):
    n = max(len(a), len(b))
    return ptrim([F.add(a[i] if i < len(a) else 0, b[i] if i < len(b) else 0) for i in range(n)])


def psub(F: Field, a, b):
    n = max(len(a), len(b))
    return ptrim([F.sub(a[i] if i < len(a) else 0, b[i] if i < len(b) else 0) for i in range(n)])


def pmul(F: Field, a, b):
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] = F.add(out[i + j], F.mul(x, y))
    return ptrim(out)


def pdivmod(F: Field, a, b):
    a = ptrim(a)
    b = ptrim(b)
    assert b != [0]
    if len(a) < len(b):
        return [0], a
    q = [0] * (len(a) - len(b) + 1)
    r = a[:]
    ib = F.inv(b[-1])
    while len(r) >= len(b) and r != [0]:
        d = len(r) - len(b)
        coeff = F.mul(r[-1], ib)
        q[d] = coeff
        for j in range(len(b)):
            r[d + j] = F.sub(r[d + j], F.mul(coeff, b[j]))
        r = ptrim(r)
    return ptrim(q), r


def pgcd(F: Field, a, b):
    a, b = ptrim(a), ptrim(b)
    while b != [0]:
        _, r = pdivmod(F, a, b)
        a, b = b, r
    if a == [0]:
        return a
    iv = F.inv(a[-1])
    return ptrim([F.mul(x, iv) for x in a])


def irreducible_small(F: Field, f) -> bool:
    # The catalog has n<=3, so trial division by monic factors of degree
    # <=n/2 is a complete irreducibility test.
    n = len(f) - 1
    if n == 1:
        return True
    for d in range(1, n // 2 + 1):
        for low in itertools.product(range(F.q), repeat=d):
            g = list(low) + [1]
            _, r = pdivmod(F, f, g)
            if r == [0]:
                return False
    return True


def regime(F: Field, n: int, lam: int):
    f = [F.neg(lam)] + [0] * (n - 1) + [1]
    if irreducible_small(F, f):
        return "A", "x^n-lambda is irreducible (trial division)"
    derivative = [0] * n
    for i in range(1, n + 1):
        derivative[i - 1] = F.mul(f[i], i % F.p)
    derivative = ptrim(derivative)
    g = pgcd(F, f, derivative)
    if len(g) == 1:
        return "B", "squarefree reducible (gcd(f,f')=1)"
    return "C", "repeated factor (gcd(f,f') nonconstant)"


# ---------------------------------------------------------------------------
# Exact code analysis
# ---------------------------------------------------------------------------
def exact_quantum(F: Field, basis, N: int):
    """Full enumeration of the ordinary Euclidean dual, excluding E."""
    dual = nullspace(F, basis, N)
    logical = []
    dual_count = 0
    for coeff in itertools.product(range(F.q), repeat=len(dual)):
        dual_count += 1
        if not any(coeff):
            continue
        v = [0] * N
        for a, row in zip(coeff, dual):
            if a:
                for j in range(N):
                    v[j] = F.add(v[j], F.mul(a, row[j]))
        tv = tuple(v)
        if not in_span(F, basis, tv, N):
            logical.append(tv)
    if not logical:
        return {
            "dual_dimension": len(dual), "dual_vectors_enumerated": dual_count,
            "logical_vectors": 0, "d_Q": None, "witness": None,
            "logical_weight_distribution": {}, "method": "full Euclidean-dual enumeration; empty difference",
        }
    best = min(gray_weight(v) for v in logical)
    witness = next(v for v in logical if gray_weight(v) == best)
    dist = {}
    for v in logical:
        w = gray_weight(v)
        dist[w] = dist.get(w, 0) + 1
    return {
        "dual_dimension": len(dual), "dual_vectors_enumerated": dual_count,
        "logical_vectors": len(logical), "d_Q": best, "witness": list(witness),
        "logical_weight_distribution": dict(sorted(dist.items())),
        "method": "full Euclidean-dual enumeration over F_q^(N-k)",
    }


def analyze(case: dict):
    F = FIELDS[case["field"]]
    n, lam, kappa = case["n"], case["lambda"], case["kappa"]
    assert 0 <= kappa < F.m
    N = 3 * n
    basis = closure(F, n, lam, case["generators"])
    k = len(basis)
    assert k > 0
    mem = members(F, basis, N)
    # T_lambda is linear and invertible.  Checking both shift directions on a
    # basis is therefore an exact proof of T_lambda(C)=C.  Exhaustively check
    # every codeword for small codes as an additional regression, and record
    # precisely which scope was used for larger codes.
    for v in basis:
        assert in_span(F, basis, shift(F, n, lam, v), N)
        assert in_span(F, basis, shift(F, n, lam, v, inverse=True), N)
    exhaustive_shift = len(mem) <= 1000
    if exhaustive_shift:
        for v in mem:
            assert in_span(F, basis, shift(F, n, lam, v), N)
            assert in_span(F, basis, shift(F, n, lam, v, inverse=True), N)

    G1 = [[0] * k for _ in range(k)]
    G2 = [[0] * k for _ in range(k)]
    G3 = [[0] * k for _ in range(k)]
    for a in range(k):
        for b in range(k):
            G1[a][b], G2[a][b], G3[a][b] = forms(F, n, basis[a], basis[b], kappa)
    Gamma = [G1[a] + G2[a] + G3[a] for a in range(k)]
    Gamma_tilde = [
        [G1[b][a] for b in range(k)]
        + [G2[b][a] for b in range(k)]
        + [G3[b][a] for b in range(k)]
        for a in range(k)
    ]
    GE = [[dot(F, basis[a], basis[b]) for b in range(k)] for a in range(k)]
    rGamma = rank(F, Gamma, 3 * k)
    rGammaT = rank(F, Gamma_tilde, 3 * k)
    rGE = rank(F, GE, k)

    # Direct right-slot hull enumeration is independent of the Gram formula.
    hull = [v for v in mem if all(forms(F, n, b, v, kappa) == (0, 0, 0) for b in basis)]
    hull_basis = rref(F, hull, N)
    hdim = len(hull_basis)
    assert hdim == k - rGammaT, (case["id"], hdim, k, rGammaT)
    if (2 * kappa) % F.m == 0:
        assert rGamma == rGammaT

    # R-closure operators P1,P2,N from the manuscript's Regime-A proof.
    rc_rows = []
    for v in basis:
        rc_rows.append(tuple(list(v[:n]) + [0] * (2 * n)))
        rc_rows.append(tuple([0] * n + list(v[n:])))
        rc_rows.append(tuple([0] * (2 * n) + list(v[n : 2 * n])))
    rc_basis = rref(F, rc_rows, N)
    rc_dim = len(rc_basis)
    assert rc_dim >= k and all(in_span(F, rc_basis, v, N) for v in basis)

    # Separability is a dimension comparison with the product of projections.
    pi1 = rref(F, [v[:n] for v in basis], n)
    pi2 = rref(F, [list(v[n : 2 * n]) + list(v[2 * n :]) for v in basis], 2 * n)
    separable = k == len(pi1) + len(pi2)

    # Classical distances, with two explicitly different metrics.
    nonzero = [v for v in mem if any(v)]
    d_block = min(block_weight(n, v) for v in nonzero)
    block_witness = next(v for v in nonzero if block_weight(n, v) == d_block)
    d_gray = min(gray_weight(v) for v in nonzero)
    gray_witness = next(v for v in nonzero if gray_weight(v) == d_gray)

    reg, reg_reason = regime(F, n, lam)
    result = {
        "id": case["id"], "role": case["role"],
        "inventory": case.get("inventory", "manuscript" if case["role"] == "existing" else case["role"]),
        "source": case["source"], "field": case["field"], "q": F.q, "p": F.p, "m": F.m,
        "n": n, "N": N, "lambda": lam, "kappa": kappa, "regime": reg,
        "regime_reason": reg_reason, "raw_generators": case["generators"],
        "canonical_basis": [list(v) for v in basis], "k": k,
        "codeword_count": len(mem), "lambda_QT_invariant": True,
        "codewords_shift_checked": len(mem) if exhaustive_shift else len(basis),
        "shift_check_scope": "all codewords in both directions" if exhaustive_shift else "both shift directions on a basis (exact by linearity and invertibility)",
        "separable": separable,
        "projection_dimensions": [len(pi1), len(pi2)],
        "R_closure_dimension": rc_dim, "R_closed": rc_dim == k,
        "Gamma1": G1, "Gamma2": G2, "Gamma3": G3,
        "Gamma": Gamma, "Gamma_tilde": Gamma_tilde,
        "rank_Gamma": rGamma, "rank_Gamma_tilde": rGammaT,
        "hull_basis": [list(v) for v in hull_basis], "dim_h_kappa": hdim,
        "Gram_E": GE, "rank_Gram_E": rGE,
        "d_block_alphabet": d_block, "block_alphabet_witness": list(block_witness),
        "d_gray_profile": d_gray, "gray_witness": list(gray_witness),
        "quantum": None,
    }

    if kappa == 0:
        GO = [[omega(F, n, basis[a], basis[b]) for b in range(k)] for a in range(k)]
        rGO = rank(F, GO, k)
        rad = [v for v in mem if all(omega(F, n, v, b) == 0 for b in basis)]
        rad_basis = rref(F, rad, N)
        rad_dim = len(rad_basis)
        assert rad_dim == k - rGO
        assert all(in_span(F, rad_basis, v, N) for v in hull_basis)
        ehull = [v for v in mem if all(dot(F, v, b) == 0 for b in basis)]
        ehull_basis = rref(F, ehull, N)
        hE = len(ehull_basis)
        assert hE == k - rGE
        c = rGE
        K = N - 2 * k + c
        assert K >= 0 and K + c <= N
        assert K == N - k - hE
        assert N - K - c == 2 * hE
        quant = exact_quantum(F, basis, N)
        if K == 0:
            assert quant["logical_vectors"] == 0 and quant["d_Q"] is None
            quant.update({
                "K": K, "c": c, "dim_h_E": hE, "eaqecc": None,
                "status": "K=0: no nontrivial logical operators; d_Q undefined",
            })
        else:
            assert quant["d_Q"] is not None and quant["logical_vectors"] > 0
            dQ = quant["d_Q"]
            quant.update({
                "K": K, "c": c, "dim_h_E": hE,
                "eaqecc": f"[[{N},{K},{dQ};{c}]]_{F.q}",
                "status": "exact; ordinary Euclidean Gram and Euclidean dual",
            })
            if 2 * dQ <= N + 2:
                quant["BDH_regime"] = True
                quant["BDH_lhs"] = K + 2 * (dQ - 1)
                quant["BDH_rhs"] = N + c
                assert quant["BDH_lhs"] <= quant["BDH_rhs"]
            else:
                quant["BDH_regime"] = False
        result.update({
            "Gamma_Omega": GO, "rank_Gamma_Omega": rGO,
            "rad_Omega_basis": [list(v) for v in rad_basis], "dim_rad_Omega": rad_dim,
            "Euclidean_hull_basis": [list(v) for v in ehull_basis], "dim_h_E": hE,
            "c_entanglement": c, "K": K, "quantum": quant,
            "h_A_subset_rad_Omega": True,
        })
    else:
        result["quantum_status"] = "not applicable: kappa != 0; no EAQECC parameters are asserted"
    return result


def code_signature(r: dict):
    return (r["field"], r["n"], r["lambda"], tuple(map(tuple, r["canonical_basis"])))


def inventory_counts(results):
    groups = {}
    for r in results:
        groups.setdefault(code_signature(r), []).append(r)
    existing_groups = [rs for rs in groups.values() if any(r["role"] == "existing" for r in rs)]
    new_groups = [rs for rs in groups.values() if any(r["role"] == "new" for r in rs)]
    audit_groups = [rs for rs in groups.values() if all(r["role"] == "audit" for r in rs)]
    duplicate_audit_groups = [[r["id"] for r in rs] for rs in audit_groups if len(rs) > 1]
    return {
        "existing_pairing_cases": sum(r["role"] == "existing" for r in results),
        "manuscript_cases": sum(r["role"] == "existing" and r.get("inventory", "manuscript") != "script" for r in results),
        "script_only_cases": sum(r["role"] == "existing" and r.get("inventory") == "script" for r in results),
        "new_examples": sum(r["role"] == "new" for r in results),
        "audit_cases": sum(r["role"] == "audit" for r in results),
        "distinct_existing_canonical_codes": len(existing_groups),
        "distinct_new_canonical_codes": len(new_groups),
        "distinct_audit_canonical_codes": len(audit_groups),
        "duplicate_audit_groups": duplicate_audit_groups,
    }


def summary_row(r: dict):
    q = r["quantum"]
    return {
        "id": r["id"], "role": r["role"],
        "inventory": r.get("inventory", "manuscript" if r["role"] == "existing" else r["role"]),
        "field": r["field"], "q": r["q"],
        "n": r["n"], "N": r["N"], "lambda": r["lambda"], "kappa": r["kappa"],
        "regime": r["regime"], "k": r["k"],
        "rank_Gamma": r["rank_Gamma"], "rank_Gamma_tilde": r["rank_Gamma_tilde"],
        "rank_Gamma_Omega": r.get("rank_Gamma_Omega", ""),
        "dim_h_kappa": r["dim_h_kappa"], "dim_rad_Omega": r.get("dim_rad_Omega", ""),
        "dim_h_E": r.get("dim_h_E", ""), "c_entanglement": r.get("c_entanglement", ""),
        "K": r.get("K", ""), "d_block_alphabet": r["d_block_alphabet"],
        "d_gray_profile": r["d_gray_profile"], "d_Q": q.get("d_Q") if q else "",
        "eaqecc": q.get("eaqecc") if q and q.get("eaqecc") else ("K=0" if q and q.get("K") == 0 else ""),
        "separable": r["separable"], "R_closed": r["R_closed"], "source": r["source"],
    }


def write_outputs(results):
    rows = [summary_row(r) for r in results]

    def write_csv(name, selected):
        with (HERE / name).open("w", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=list(rows[0]))
            writer.writeheader()
            writer.writerows(selected)

    def selected(predicate):
        return [row for row, r in zip(rows, results) if predicate(r)]

    write_csv("phase24_table.csv", selected(lambda r: r["role"] == "new" or (r["role"] == "existing" and r.get("inventory", "manuscript") != "script")))
    write_csv("phase24_script_table.csv", selected(lambda r: r["role"] == "existing" and r.get("inventory") == "script"))
    write_csv("phase24_audit_table.csv", selected(lambda r: r["role"] == "audit"))
    write_csv("phase24_all_inventory.csv", rows)
    with (HERE / "phase24_gram_data.csv").open("w", newline="") as f:
        fields = ["id", "object", "data"]
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        for r in results:
            objects = {
                "canonical_basis": r["canonical_basis"], "Gamma1": r["Gamma1"],
                "Gamma2": r["Gamma2"], "Gamma3": r["Gamma3"],
                "Gamma": r["Gamma"], "Gamma_tilde": r["Gamma_tilde"],
                "Gamma_E": r["Gram_E"], "hull_basis": r["hull_basis"],
                "block_distance_witness": r["block_alphabet_witness"],
                "gray_distance_witness": r["gray_witness"],
            }
            for key in ("Gamma_Omega", "rad_Omega_basis", "Euclidean_hull_basis"):
                if key in r:
                    objects[key] = r[key]
            if r["quantum"] and r["quantum"].get("witness"):
                objects["quantum_witness"] = r["quantum"]["witness"]
            for name, data in objects.items():
                writer.writerow({"id": r["id"], "object": name, "data": json.dumps(data, separators=(",", ":"))})
    payload = {
        "schema": "phase24-results-v1",
        "catalog_sha256": hashlib.sha256(CATALOG_PATH.read_bytes()).hexdigest(),
        "distance_conventions": CATALOG["distance_conventions"],
        "counts": inventory_counts(results),
        "cases": results,
    }
    (HERE / "phase24_results.json").write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n")
    log = []
    log.append("Phase 24 deterministic verification: PASS")
    log.append(f"catalog SHA-256: {payload['catalog_sha256']}")
    log.append(f"manuscript pairing cases: {payload['counts']['manuscript_cases']}")
    log.append(f"script-only existing cases: {payload['counts']['script_only_cases']}")
    log.append(f"new examples: {payload['counts']['new_examples']}")
    log.append(f"audit-only fixed samples: {payload['counts']['audit_cases']}")
    log.append(f"duplicate audit groups (not distinct counts): {payload['counts']['duplicate_audit_groups']}")
    log.append("Distance conventions: block alphabet = wt(u)+nonzero D-coordinates; Gray = full profile Hamming; quantum = Euclidean dual difference.")
    for r in results:
        q = r["quantum"]
        log.append(
            f"{r['id']}: {r['field']} n={r['n']} lambda={r['lambda']} kappa={r['kappa']} "
            f"Regime {r['regime']} k={r['k']} rank(Gamma)={r['rank_Gamma']} "
            f"rank(Gamma_tilde)={r['rank_Gamma_tilde']} dim_h={r['dim_h_kappa']} "
            f"d_block={r['d_block_alphabet']} d_Gray={r['d_gray_profile']}"
        )
        if q:
            log.append(
                f"  Euclidean: rank(Gamma_E)={r['rank_Gram_E']} c={q['c']} dim_h_E={q['dim_h_E']} "
                f"K={q['K']} d_Q={q['d_Q']} dual_vectors={q['dual_vectors_enumerated']} "
                f"logical_vectors={q['logical_vectors']} tuple={q['eaqecc'] or 'K=0/undefined'}"
            )
        else:
            log.append("  Quantum conversion not applicable (kappa != 0).")
    log.append("All lambda-QT, Gram-rank, direct-hull, Euclidean-rank, K-identity, distance, and enumeration assertions passed.")
    log.append("Limitations: finite computations certify only the listed objects; no optimality or record claim is made. K=0 has no defined d_Q; kappa!=0 has no quantum conversion.")
    (HERE / "phase24_verification.txt").write_text("\n".join(log) + "\n")


def main():
    results = [analyze(case) for case in CATALOG["cases"]]
    # Canonical-code uniqueness is lambda-aware.  M03a/M03b intentionally
    # retain the same profile code under two pairing parameters.  Duplicate
    # fixed audit samples are reported, but never enter a distinct-code count.
    groups = {}
    for r in results:
        groups.setdefault(code_signature(r), []).append(r)
    for rs in groups.values():
        ids = {r["id"] for r in rs}
        if len(rs) > 1 and ids != {"M03a", "M03b"} and not all(r["role"] == "audit" for r in rs):
            raise AssertionError(("duplicate canonical code", [r["id"] for r in rs]))
    counts = inventory_counts(results)
    assert counts["distinct_new_canonical_codes"] == 9
    assert counts["new_examples"] == 9
    write_outputs(results)
    print(f"Phase 24 verification PASS: {counts['manuscript_cases']} manuscript cases, {counts['script_only_cases']} script-only cases, {counts['new_examples']} new examples, {counts['audit_cases']} audit samples")
    print("Wrote phase24_results.json, phase24_table.csv, phase24_script_table.csv, phase24_audit_table.csv, phase24_all_inventory.csv, phase24_gram_data.csv, phase24_verification.txt")


if __name__ == "__main__":
    main()

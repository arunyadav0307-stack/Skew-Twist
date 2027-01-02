#!/usr/bin/env python3
"""Independent exact verification for the Phase A consolidated table.

This script intentionally does not import phase24_verify.py or
phase24_independent_verify.py.  It uses coefficient-tuple field arithmetic,
explicit S-polynomial multiples, direct hull enumeration, and full Euclidean
 dual enumeration.  The catalog supplies only the raw generators and field
specifications; phase24_table.csv supplies the values being audited.

Run from the repository root:
    python3 -B examples/phaseA/phaseA_verify.py
"""
from __future__ import annotations

import csv
import itertools
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
CATALOG = json.loads((ROOT / "examples/phase24/phase24_catalog.json").read_text())
with (ROOT / "examples/phase24/phase24_all_inventory.csv").open(newline="") as stream:
    EXPECTED = {row["id"]: row for row in csv.DictReader(stream)}
CASES = {case["id"]: case for case in CATALOG["cases"]}
IDS = [case["id"] for case in CATALOG["cases"]]
assert len(IDS) == 35 and set(IDS) == set(EXPECTED)


class GF:
    """A finite field with elements represented by ascending coefficient tuples."""

    def __init__(self, name: str, p: int, m: int, modulus):
        self.name = name
        self.p = p
        self.m = m
        self.q = p**m
        self.modulus = None if modulus is None else tuple(x % p for x in modulus)
        if m == 1:
            assert self.modulus is None
        else:
            assert self.modulus is not None and len(self.modulus) == m + 1
            assert self.modulus[-1] == 1
        self.elements = list(itertools.product(range(p), repeat=m))
        self.zero = (0,) * m
        self.one = (1,) + (0,) * (m - 1)

    def code(self, value: int):
        """Decode the catalog's base-p integer element representation."""
        value = int(value)
        assert 0 <= value < self.q
        digits = []
        for _ in range(self.m):
            digits.append(value % self.p)
            value //= self.p
        assert value == 0
        return tuple(digits)

    def is_zero(self, a) -> bool:
        return all(x == 0 for x in a)

    def add(self, a, b):
        return tuple((x + y) % self.p for x, y in zip(a, b))

    def neg(self, a):
        return tuple((-x) % self.p for x in a)

    def sub(self, a, b):
        return self.add(a, self.neg(b))

    def mul(self, a, b):
        if self.m == 1:
            return ((a[0] * b[0]) % self.p,)
        product = [0] * (2 * self.m - 1)
        for i, x in enumerate(a):
            for j, y in enumerate(b):
                product[i + j] = (product[i + j] + x * y) % self.p
        # Reduce by the monic modulus, whose coefficients are ascending.
        for degree in range(len(product) - 1, self.m - 1, -1):
            lead = product[degree] % self.p
            if lead:
                shift = degree - self.m
                for j in range(self.m + 1):
                    product[shift + j] = (product[shift + j] - lead * self.modulus[j]) % self.p
        return tuple(product[: self.m])

    def power(self, a, exponent: int):
        result = self.one
        base = a
        while exponent:
            if exponent & 1:
                result = self.mul(result, base)
            base = self.mul(base, base)
            exponent //= 2
        return result

    def inverse(self, a):
        if self.is_zero(a):
            raise ZeroDivisionError("zero has no inverse")
        # Brute-force inversion is deliberate: it is independent of Fermat
        # exponentiation in the earlier verifier.
        for candidate in self.elements:
            if not self.is_zero(candidate) and self.mul(a, candidate) == self.one:
                return candidate
        raise ZeroDivisionError("no inverse exists")

    def sigma(self, a, kappa: int):
        if self.m == 1 or kappa == 0:
            return a
        return self.power(a, self.p**kappa)

    def check(self) -> None:
        assert self.q == self.p**self.m
        for a in self.elements:
            assert self.add(a, self.zero) == a
            assert self.mul(a, self.one) == a
            assert self.is_zero(self.add(a, self.neg(a)))
            if not self.is_zero(a):
                assert self.mul(a, self.inverse(a)) == self.one
            for b in self.elements:
                assert self.add(a, b) == self.add(b, a)
                assert self.mul(a, b) == self.mul(b, a)
                for c in self.elements:
                    assert self.mul(self.add(a, b), c) == self.add(self.mul(a, c), self.mul(b, c))
        for kappa in range(self.m):
            image = list(self.elements)
            for _ in range(self.m):
                image = [self.sigma(a, kappa) for a in image]
            assert image == self.elements
            assert len(set(image)) == self.q


FIELDS = {
    name: GF(name, int(spec["p"]), int(spec["m"]), spec["modpoly"])
    for name, spec in CATALOG["fields"].items()
}
assert set(FIELDS) == {"F2", "F3", "F4", "F9"}
for field in FIELDS.values():
    field.check()


def lambda_text(field: str, raw_code: int) -> str:
    """Human-readable field-element notation, including the F9 code-3=t case."""
    if field == "F9":
        return {
            0: "0", 1: "1", 2: "2", 3: "t", 4: "1+t", 5: "2+t",
            6: "2t", 7: "1+2t", 8: "2+2t",
        }[raw_code]
    if field == "F4":
        return {0: "0", 1: "1", 2: "alpha", 3: "alpha+1"}[raw_code]
    return str(raw_code)


# ---------------------------------------------------------------------------
# Polynomial and linear-algebra routines over the coefficient-tuple fields.
# ---------------------------------------------------------------------------
def trim(F: GF, polynomial):
    result = list(polynomial)
    while len(result) > 1 and F.is_zero(result[-1]):
        result.pop()
    return result


def zero_poly(F: GF, polynomial) -> bool:
    return len(polynomial) == 1 and F.is_zero(polynomial[0])


def poly_mul(F: GF, a, b):
    result = [F.zero] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            result[i + j] = F.add(result[i + j], F.mul(x, y))
    return trim(F, result)


def poly_divmod(F: GF, a, b):
    a, b = trim(F, a), trim(F, b)
    assert not zero_poly(F, b)
    if len(a) < len(b):
        return [F.zero], a
    quotient = [F.zero] * (len(a) - len(b) + 1)
    remainder = a[:]
    inverse_lead = F.inverse(b[-1])
    while len(remainder) >= len(b) and not zero_poly(F, remainder):
        degree = len(remainder) - len(b)
        coefficient = F.mul(remainder[-1], inverse_lead)
        quotient[degree] = coefficient
        for j in range(len(b)):
            remainder[degree + j] = F.sub(
                remainder[degree + j], F.mul(coefficient, b[j])
            )
        remainder = trim(F, remainder)
    return trim(F, quotient), remainder


def poly_gcd(F: GF, a, b):
    a, b = trim(F, a), trim(F, b)
    while not zero_poly(F, b):
        _, remainder = poly_divmod(F, a, b)
        a, b = b, remainder
    if zero_poly(F, a):
        return a
    inverse_lead = F.inverse(a[-1])
    return trim(F, [F.mul(x, inverse_lead) for x in a])


def irreducible_small(F: GF, polynomial) -> bool:
    degree = len(polynomial) - 1
    if degree == 1:
        return True
    # For degrees at most three, testing monic divisors through degree n/2
    # is a complete irreducibility test.
    for divisor_degree in range(1, degree // 2 + 1):
        for low in itertools.product(F.elements, repeat=divisor_degree):
            divisor = list(low) + [F.one]
            _, remainder = poly_divmod(F, polynomial, divisor)
            if zero_poly(F, remainder):
                return False
    return True


def regime(F: GF, n: int, lam) -> str:
    polynomial = [F.neg(lam)] + [F.zero] * (n - 1) + [F.one]
    if irreducible_small(F, polynomial):
        return "A"
    derivative = [F.zero] * n
    for i in range(1, n + 1):
        derivative[i - 1] = F.mul(polynomial[i], F.code(i % F.p))
    derivative = trim(F, derivative)
    repeated = poly_gcd(F, polynomial, derivative)
    return "B" if len(repeated) == 1 else "C"


def rref(F: GF, rows, ncols: int):
    matrix = [list(row) for row in rows if any(not F.is_zero(x) for x in row)]
    pivots = []
    r = 0
    for column in range(ncols):
        pivot = next((i for i in range(r, len(matrix)) if not F.is_zero(matrix[i][column])), None)
        if pivot is None:
            continue
        matrix[r], matrix[pivot] = matrix[pivot], matrix[r]
        inverse = F.inverse(matrix[r][column])
        matrix[r] = [F.mul(x, inverse) for x in matrix[r]]
        for i in range(len(matrix)):
            if i != r and not F.is_zero(matrix[i][column]):
                factor = matrix[i][column]
                matrix[i] = [
                    F.sub(matrix[i][j], F.mul(factor, matrix[r][j]))
                    for j in range(ncols)
                ]
        pivots.append(column)
        r += 1
        if r == len(matrix):
            break
    return [tuple(row) for row in matrix[:r]], pivots


def rank(F: GF, rows, ncols: int) -> int:
    return len(rref(F, rows, ncols)[0])


def nullspace(F: GF, rows, ncols: int):
    reduced, pivots = rref(F, rows, ncols)
    free = [column for column in range(ncols) if column not in pivots]
    answer = []
    for free_column in free:
        vector = [F.zero] * ncols
        vector[free_column] = F.one
        for i, pivot in enumerate(pivots):
            vector[pivot] = F.neg(reduced[i][free_column])
        answer.append(tuple(vector))
    return answer


def in_span(F: GF, rows, vector, ncols: int) -> bool:
    basis = rref(F, rows, ncols)[0]
    return rref(F, list(basis) + [list(vector)], ncols)[0] == basis


def dot(F: GF, x, y):
    result = F.zero
    for a, b in zip(x, y):
        result = F.add(result, F.mul(a, b))
    return result


def members(F: GF, basis, ncols: int):
    result = []
    for coefficients in itertools.product(F.elements, repeat=len(basis)):
        vector = [F.zero] * ncols
        for coefficient, row in zip(coefficients, basis):
            if not F.is_zero(coefficient):
                for j in range(ncols):
                    vector[j] = F.add(vector[j], F.mul(coefficient, row[j]))
        result.append(tuple(vector))
    return result


def s_multiply(F: GF, s, block, lam, n: int):
    """Multiply two degree-<n representatives modulo x^n-lambda."""
    product = [F.zero] * (2 * n - 1)
    for i, a in enumerate(s):
        for j, b in enumerate(block):
            product[i + j] = F.add(product[i + j], F.mul(a, b))
    for degree in range(2 * n - 2, n - 1, -1):
        coefficient = product[degree]
        if not F.is_zero(coefficient):
            product[degree - n] = F.add(
                product[degree - n], F.mul(coefficient, lam)
            )
    return tuple(product[:n])


def construct(F: GF, n: int, lam, generators):
    """Construct the F-span of all explicit S-polynomial multiples."""
    decoded = [
        [tuple(F.code(coefficient) for coefficient in block) for block in generator]
        for generator in generators
    ]
    rows = []
    for generator in decoded:
        for s in itertools.product(F.elements, repeat=n):
            vector = []
            for block in generator:
                vector.extend(s_multiply(F, s, block, lam, n))
            rows.append(tuple(vector))
    return rref(F, rows, 3 * n)[0]


def shift(F: GF, n: int, lam, vector, inverse: bool = False):
    result = []
    if not inverse:
        for block in range(3):
            u = vector[block * n : (block + 1) * n]
            result.extend([F.mul(lam, u[-1])] + list(u[:-1]))
    else:
        inverse_lambda = F.inverse(lam)
        for block in range(3):
            u = vector[block * n : (block + 1) * n]
            result.extend(list(u[1:]) + [F.mul(inverse_lambda, u[0])])
    return tuple(result)


def forms(F: GF, n: int, x, y, kappa: int):
    transformed = [F.sigma(z, kappa) for z in y]
    x1, x2, x3 = x[:n], x[n : 2 * n], x[2 * n :]
    y1, y2, y3 = transformed[:n], transformed[n : 2 * n], transformed[2 * n :]
    first = dot(F, x1, y1)
    second = dot(F, x2, y2)
    coupling = F.add(dot(F, x2, y3), dot(F, x3, y2))
    return first, second, coupling


def gray_weight(vector) -> int:
    return sum(any(coefficient != 0 for coefficient in element) for element in vector)


def vectors_of_weight(F: GF, ncols: int, weight: int):
    """Enumerate every vector of one exact Hamming weight."""
    for positions in itertools.combinations(range(ncols), weight):
        for values in itertools.product(
            [a for a in F.elements if not F.is_zero(a)], repeat=weight
        ):
            vector = [F.zero] * ncols
            for position, value in zip(positions, values):
                vector[position] = value
            yield tuple(vector)


def quantum_certificate(F: GF, basis, dual, ncols: int, K: int):
    """Return exact d_Q and a complete lower-weight exclusion certificate.

    A vector is logical precisely when it lies in the Euclidean dual but not
    in the code.  Testing every vector of increasing weight therefore proves
    both the lower bound (no earlier logical vector) and the upper bound (the
    exhibited witness).  K=0 is handled by a dual-containment span check.
    """
    if K == 0:
        # K=0 says E^perp is contained in E; it does not require the dual to
        # have the same dimension as E (M15 is the zero-dual full-space case).
        assert len(dual) <= len(basis)
        assert all(in_span(F, basis, vector, ncols) for vector in dual)
        return None, None, [], 0
    excluded = []
    tested_total = 0
    for weight in range(1, ncols + 1):
        tested = 0
        witness = None
        for vector in vectors_of_weight(F, ncols, weight):
            tested += 1
            if all(dot(F, vector, b) == F.zero for b in basis) and not in_span(
                F, basis, vector, ncols
            ):
                witness = vector
                break
        tested_total += tested
        if witness is not None:
            assert gray_weight(witness) == weight
            return weight, witness, excluded, tested_total
        excluded.append({"weight": weight, "tested": tested, "logical": 0})
    raise AssertionError("K>0 but no vector in the Euclidean dual minus the code")


def analyze(identifier: str):
    case = CASES[identifier]
    expected = EXPECTED[identifier]
    F = FIELDS[case["field"]]
    n = int(case["n"])
    raw_lambda = int(case["lambda"])
    # The register's base-p code is decoded to an actual field element.  In
    # particular F9 code 3 = (0,1) = t, not the integer 3 in characteristic 3.
    lam = F.code(raw_lambda)
    assert not F.is_zero(lam)
    kappa = int(case["kappa"])
    N = 3 * n
    basis = construct(F, n, lam, case["generators"])
    k = len(basis)
    assert k == int(expected["k"]), (identifier, "k", k, expected["k"])
    assert F.q == int(expected["q"])
    assert n == int(expected["n"])
    assert raw_lambda == int(expected["lambda"])
    assert kappa == int(expected["kappa"])
    codewords = members(F, basis, N)
    assert len(codewords) == F.q**k

    # Check both shift directions on a basis for every case.  This is exact by
    # linearity and invertibility; for the smaller codes also enumerate every
    # codeword as an additional regression.
    for vector in basis:
        assert in_span(F, basis, shift(F, n, lam, vector), N), (identifier, "basis forward shift")
        assert in_span(F, basis, shift(F, n, lam, vector, inverse=True), N), (identifier, "basis inverse shift")
    exhaustive_shift = len(codewords) <= 1000
    if exhaustive_shift:
        for vector in codewords:
            assert in_span(F, basis, shift(F, n, lam, vector), N), (identifier, "forward shift")
            assert in_span(F, basis, shift(F, n, lam, vector, inverse=True), N), (identifier, "inverse shift")

    G1 = [[F.zero for _ in range(k)] for _ in range(k)]
    G2 = [[F.zero for _ in range(k)] for _ in range(k)]
    G3 = [[F.zero for _ in range(k)] for _ in range(k)]
    for a in range(k):
        for b in range(k):
            G1[a][b], G2[a][b], G3[a][b] = forms(F, n, basis[a], basis[b], kappa)
    # k x 3k stacked matrix, with rows indexed by the left basis vector.
    gamma = [G1[a] + G2[a] + G3[a] for a in range(k)]
    gamma_tilde = [
        [G1[b][a] for b in range(k)]
        + [G2[b][a] for b in range(k)]
        + [G3[b][a] for b in range(k)]
        for a in range(k)
    ]
    rank_gamma = rank(F, gamma, 3 * k)
    rank_tilde = rank(F, gamma_tilde, 3 * k)
    assert rank_gamma == int(expected["rank_Gamma"])
    zero_form = (F.zero, F.zero, F.zero)
    hull = [
        vector for vector in codewords
        if all(forms(F, n, b, vector, kappa) == zero_form for b in basis)
    ]
    hull_dimension = len(rref(F, hull, N)[0])
    assert hull_dimension == k - rank_tilde, (identifier, "classical hull/rank")
    assert hull_dimension == int(expected["dim_h_kappa"])
    assert rank_tilde == int(expected["rank_Gamma_tilde"])
    assert regime(F, n, lam) == expected["regime"]

    nonzero = [vector for vector in codewords if any(not F.is_zero(x) for x in vector)]
    d_block = min(
        sum(vector[i] != F.zero for i in range(n))
        + sum(1 for i in range(n) if vector[n + i] != F.zero or vector[2 * n + i] != F.zero)
        for vector in nonzero
    )
    d_gray = min(sum(not F.is_zero(x) for x in vector) for vector in nonzero)
    assert d_block == int(expected["d_block_alphabet"])
    assert d_gray == int(expected["d_gray_profile"])

    if kappa == 0:
        gram_e = [[dot(F, basis[a], basis[b]) for b in range(k)] for a in range(k)]
        rank_e = rank(F, gram_e, k)
        euclidean_hull = [
            vector for vector in codewords
            if all(dot(F, vector, b) == F.zero for b in basis)
        ]
        h_e = len(rref(F, euclidean_hull, N)[0])
        assert h_e == k - rank_e
        c = rank_e
        K = N - 2 * k + c
        assert K == N - k - h_e
        dual = nullspace(F, basis, N)
        d_q, quantum_witness, excluded, tested = quantum_certificate(
            F, basis, dual, N, K
        )
        if K == 0:
            eaqecc = "K=0"
        else:
            eaqecc = f"[[{N},{K},{d_q};{c}]]_{F.q}"
        assert h_e == int(expected["dim_h_E"])
        assert c == int(expected["c_entanglement"])
        assert K == int(expected["K"])
        assert (expected["d_Q"] == "" and d_q is None) or d_q == int(expected["d_Q"])
        assert eaqecc == expected["eaqecc"]
    else:
        h_e = c = K = d_q = None
        quantum_witness = None
        excluded = []
        tested = 0
        eaqecc = ""
        assert expected["dim_h_E"] == expected["c_entanglement"] == expected["K"] == expected["d_Q"] == expected["eaqecc"] == ""

    return {
        "id": identifier,
        "role": case["role"],
        "inventory": expected["inventory"],
        "field": case["field"],
        "q": F.q,
        "n": n,
        "N": N,
        "lambda": raw_lambda,
        "lambda_poly": lambda_text(case["field"], raw_lambda),
        "kappa": kappa,
        "regime": regime(F, n, lam),
        "k": k,
        "rank_Gamma_tilde": rank_tilde,
        "dim_h_kappa": hull_dimension,
        "dim_h_E": h_e,
        "c_entanglement": c,
        "K": K,
        "d_block_alphabet": d_block,
        "d_gray_profile": d_gray,
        "d_Q": d_q,
        "eaqecc": eaqecc,
        "raw_generators": json.dumps(case["generators"], separators=(",", ":")),
        "quantum_witness": quantum_witness,
        "quantum_excluded": excluded,
        "quantum_tested": tested,
        "codewords": len(codewords),
        "dual_vectors": None if kappa != 0 else F.q ** (N - k),
        "shift_scope": "both directions on every codeword" if exhaustive_shift else "both directions on a basis (exact by linearity and invertibility)",
    }


def main() -> int:
    here = Path(__file__).resolve().parent
    failures = []
    results = []
    lines = [
        "Phase A independent from-scratch verification",
        "Input: phase24_catalog.json raw generators and phase24_all_inventory.csv expected values",
        "Implementation: standalone coefficient-tuple fields; explicit S-polynomial multiples; direct hulls; increasing-weight Euclidean-dual certificates",
        "F9 notation: F_3[t]/(t^2+1), a+bt, register code a+3b; code 3=(0,1)=t",
        "F4 notation: F_2[alpha]/(alpha^2+alpha+1), a+b*alpha, register code a+2b",
        "",
    ]

    def emit(text: str) -> None:
        lines.append(text)
        print(text)

    for identifier in IDS:
        try:
            result = analyze(identifier)
            results.append(result)
            emit(
                f"{identifier}: PASS; lambda={result['lambda_poly']}; regime={result['regime']}; "
                f"k={result['k']}; rank_tilde={result['rank_Gamma_tilde']}; "
                f"h_kappa={result['dim_h_kappa']}; h_E={result['dim_h_E']}; "
                f"d_A={result['d_block_alphabet']}; d_Gray={result['d_gray_profile']}; "
                f"c={result['c_entanglement']}; K={result['K']}; d_Q={result['d_Q']}; "
                f"EAQECC={result['eaqecc'] or '--'}; codewords={result['codewords']}; "
                f"shift_scope={result['shift_scope']}"
            )
            if result["kappa"] == 0:
                emit(
                    f"  quantum_certificate: tested={result['quantum_tested']}; "
                    f"excluded={json.dumps(result['quantum_excluded'], separators=(',', ':'))}; "
                    f"witness={json.dumps(result['quantum_witness'], separators=(',', ':'))}"
                )
        except Exception as error:
            failures.append((identifier, error))
            emit(f"{identifier}: FAIL: {type(error).__name__}: {error}")
    emit("FIELD_ARITHMETIC=PASS (F2, F3, F4, F9)")
    if failures:
        emit("SHIFT_CHECKS=SEE ROW FAILURES ABOVE")
    else:
        emit("SHIFT_CHECKS=PASS (basis checks for all; exhaustive codeword checks when <=1000 codewords)")
    emit(f"ROWS_PASS={len(results)}")
    emit(f"ROWS_FAIL={len(failures)}")
    emit(f"TOTAL_ROWS={len(IDS)}")
    emit("LIMITATION=finite computations certify the listed explicit objects only; no novelty, record, or optimality claim")

    # Save the actual output, including certificates, as the audit attachment.
    (here / "phaseA_verification.txt").write_text("\n".join(lines) + "\n")
    if not failures:
        fieldnames = [
            "id", "role", "inventory", "field", "q", "n", "N", "lambda",
            "lambda_poly", "kappa", "regime", "k", "rank_Gamma_tilde",
            "dim_h_kappa", "dim_h_E", "c_entanglement", "K",
            "d_block_alphabet", "d_gray_profile", "d_Q", "eaqecc",
            "raw_generators", "quantum_witness", "quantum_excluded",
            "quantum_tested", "codewords", "dual_vectors", "shift_scope",
        ]
        with (here / "phaseA_recomputed.csv").open("w", newline="") as stream:
            writer = csv.DictWriter(stream, fieldnames=fieldnames, extrasaction="ignore")
            writer.writeheader()
            for result in results:
                row = dict(result)
                row["quantum_witness"] = json.dumps(result["quantum_witness"], separators=(",", ":"))
                row["quantum_excluded"] = json.dumps(result["quantum_excluded"], separators=(",", ":"))
                writer.writerow(row)
        print(f"Wrote {here / 'phaseA_recomputed.csv'}")
        print(f"Wrote {here / 'phaseA_verification.txt'}")
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())

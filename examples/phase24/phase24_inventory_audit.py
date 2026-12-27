#!/usr/bin/env python3
"""Audit Phase 24 new codes against the structured historical inventory.

This is an inventory/distinctness check, not a literature-wide novelty proof.
It deliberately does not import the primary verifier: field arithmetic and RREF
are implemented here so that the comparison has an independent arithmetic path.

Outputs:
  phase24_old_inventory.csv
  phase24_old_new_comparison.csv
  phase24_inventory_audit.json
"""
from __future__ import annotations

import csv
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
RESULTS = json.loads((HERE / "phase24_results.json").read_text())
PHASE1 = json.loads((ROOT / "examples/phase1/phase1_examples_data.json").read_text())
REGISTER = (ROOT / "examples/phase0/EXISTING_EXAMPLES_REGISTER.md").read_text()

# Ascending monic modulus coefficients, using the same base-p element encoding
# as the Phase 1 data.  Prime fields have no modulus polynomial.
FIELD_SPECS = {
    "F2": (2, 1, None),
    "F3": (3, 1, None),
    "F4": (2, 2, [1, 1, 1]),
    "F8": (2, 3, [1, 1, 0, 1]),
    "F9": (3, 2, [1, 0, 1]),
    "F16": (2, 4, [1, 1, 0, 0, 1]),
    "F25": (5, 2, [2, 1, 1]),
    "F27": (3, 3, [1, 2, 0, 1]),
}


class Field:
    def __init__(self, name: str):
        self.name = name
        self.p, self.m, self.modpoly = FIELD_SPECS[name]
        self.q = self.p ** self.m
        self.digits = []
        for value in range(self.q):
            x, ds = value, []
            for _ in range(self.m):
                ds.append(x % self.p)
                x //= self.p
            self.digits.append(tuple(ds))
        self.index = {ds: i for i, ds in enumerate(self.digits)}

    def from_digits(self, ds) -> int:
        return self.index[tuple(int(x) % self.p for x in ds)]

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
        product = [0] * (2 * self.m - 1)
        for i, x in enumerate(aa):
            for j, y in enumerate(bb):
                product[i + j] = (product[i + j] + x * y) % self.p
        for degree in range(len(product) - 1, self.m - 1, -1):
            lead = product[degree] % self.p
            if lead:
                shift = degree - self.m
                for j in range(self.m + 1):
                    product[shift + j] = (product[shift + j] - lead * self.modpoly[j]) % self.p
        return self.from_digits(product[: self.m])

    def pow(self, a: int, exponent: int) -> int:
        result, base = 1, a
        while exponent:
            if exponent & 1:
                result = self.mul(result, base)
            base = self.mul(base, base)
            exponent >>= 1
        return result

    def inv(self, a: int) -> int:
        if not a:
            raise ZeroDivisionError(a)
        return self.pow(a, self.q - 2)

    def check(self) -> None:
        for a in range(1, self.q):
            assert self.mul(a, self.inv(a)) == 1
        for a in range(self.q):
            assert self.add(a, self.neg(a)) == 0
            assert self.mul(a, 1) == a


FIELDS = {name: Field(name) for name in FIELD_SPECS}
for field in FIELDS.values():
    field.check()


def rref(field: Field, rows, ncols: int):
    matrix = [list(map(int, row)) for row in rows if any(row)]
    pivots, rank = [], 0
    for col in range(ncols):
        pivot = next((i for i in range(rank, len(matrix)) if matrix[i][col]), None)
        if pivot is None:
            continue
        matrix[rank], matrix[pivot] = matrix[pivot], matrix[rank]
        inverse = field.inv(matrix[rank][col])
        matrix[rank] = [field.mul(x, inverse) for x in matrix[rank]]
        for i in range(len(matrix)):
            if i != rank and matrix[i][col]:
                factor = matrix[i][col]
                matrix[i] = [field.sub(matrix[i][j], field.mul(factor, matrix[rank][j])) for j in range(ncols)]
        pivots.append(col)
        rank += 1
        if rank == len(matrix):
            break
    return [tuple(row) for row in matrix[:rank]]


def signature(field_name: str, n: int, lam: int, rows):
    field = FIELDS[field_name]
    if len(rows) and len(rows[0]) != 3 * n:
        raise ValueError((field_name, n, len(rows[0])))
    basis = rref(field, rows, 3 * n)
    return field_name, n, lam, tuple(basis)


def phase1_records():
    records = []
    groups = [("phase1-new", PHASE1["new_examples"]), ("phase1-baseline", PHASE1["existing_baselines_regression_only"])]
    for group, items in groups:
        for item in items:
            identifier = item["item_1_id"]
            records.append({
                "id": identifier,
                "source": f"examples/phase1/phase1_examples_data.json:{group}/{identifier}",
                "field": item["item_2_field"]["key"],
                "n": item["item_3_block_length"]["n"],
                "lambda": item["item_4_qt_parameter_lambda"]["lambda_dec"],
                "kappa": item["item_8_kappa"]["kappa"],
                "basis": item["item_9_generator_matrix"]["canonical_basis_dec"],
                "status": "structured historical λ-QT record; metrics are not reused",
            })
    return records


def current_records():
    records = []
    for case in RESULTS["cases"]:
        if case["role"] == "new":
            continue
        records.append({
            "id": case["id"],
            "source": f"examples/phase24/phase24_results.json:{case['id']}",
            "field": case["field"],
            "n": case["n"],
            "lambda": case["lambda"],
            "kappa": case["kappa"],
            "basis": case["canonical_basis"],
            "status": "current existing/audit inventory; audited by phase24_verify.py",
        })
    return records


# These Phase 0 records are retained in the inventory report but are not
# silently converted into comparable λ-QT basis records.  In particular EX-A7
# is a census/stress-test entry, not a complete explicit code-by-code register.
UNSTRUCTURED = [
    {"id": "EX-A1", "reason": "F27 general linear counterexample; no λ-QT for any λ; excluded from λ-QT deduplication."},
    {"id": "EX-A2", "reason": "F27, κ=1 slot-asymmetry example; no field overlap with the prime-field new rows."},
    {"id": "EX-A3", "reason": "F4 CT2-C4 self-orthogonal witness; represented by current M12."},
    {"id": "EX-A4", "reason": "F9 pure-v sister/V examples; represented by current M04/M09/M11 as applicable."},
    {"id": "EX-A5", "reason": "Not λ-QT under the current definition; excluded from new-code deduplication."},
    {"id": "EX-A6", "reason": "Different pilot/double-cyclic frameworks; not comparable to this manuscript's alphabet."},
    {"id": "EX-A7", "reason": "F3/F4/F8/F9 census and stress tests; no complete explicit basis register, so it cannot prove or disprove literature-wide novelty."},
    {"id": "source_paper:F2/F3 benchmarks", "reason": "Different alphabet/framework and separate earlier paper; excluded rather than relabeled."},
]


def main() -> None:
    old = phase1_records() + current_records()
    for record in old:
        record["signature"] = signature(record["field"], record["n"], record["lambda"], record["basis"])
    new = [case for case in RESULTS["cases"] if case["role"] == "new"]
    for case in new:
        case["signature"] = signature(case["field"], case["n"], case["lambda"], case["canonical_basis"])

    comparisons = []
    matches = {case["id"]: [] for case in new}
    for case in new:
        for record in old:
            same_parameters = case["signature"][:3] == record["signature"][:3]
            equal = same_parameters and case["signature"][3] == record["signature"][3]
            if equal:
                matches[case["id"]].append(record["id"])
            comparisons.append({
                "new_id": case["id"], "old_id": record["id"],
                "new_field": case["field"], "old_field": record["field"],
                "new_n": case["n"], "old_n": record["n"],
                "new_lambda": case["lambda"], "old_lambda": record["lambda"],
                "same_field_n_lambda": same_parameters,
                "same_canonical_code": equal,
            })

    # Ensure the Phase 0 register's explicit IDs were not accidentally dropped
    # from the limitation inventory.  EX-M5 is an alias of EX-M5a/b/c.
    register_ids = set(re.findall(r"EX-[A-Z]+[0-9]+[a-z]?", REGISTER))
    expected_phase0 = {"EX-A1", "EX-A2", "EX-A3", "EX-A4", "EX-A5", "EX-A6", "EX-A7",
                       "EX-M1", "EX-M2", "EX-M3", "EX-M4", "EX-M5a", "EX-M5b", "EX-M5c", "EX-M6"}
    assert expected_phase0 <= register_ids, sorted(expected_phase0 - register_ids)
    for identifier in expected_phase0:
        if identifier.startswith("EX-M"):
            continue
        assert any(item["id"] == identifier for item in UNSTRUCTURED), identifier

    duplicates = {identifier: ids for identifier, ids in matches.items() if ids}
    assert not duplicates, duplicates
    # Check new/new uniqueness independently of the primary verifier.
    new_signatures = [case["signature"] for case in new]
    assert len(set(new_signatures)) == len(new_signatures) == 9

    old_rows = []
    for record in old:
        old_rows.append({
            "id": record["id"], "source": record["source"], "field": record["field"],
            "n": record["n"], "lambda": record["lambda"], "kappa": record["kappa"],
            "canonical_basis": json.dumps(record["signature"][3], separators=(",", ":")),
            "status": record["status"],
        })
    with (HERE / "phase24_old_inventory.csv").open("w", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(old_rows[0]))
        writer.writeheader()
        writer.writerows(old_rows)
    with (HERE / "phase24_old_new_comparison.csv").open("w", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(comparisons[0]))
        writer.writeheader()
        writer.writerows(comparisons)

    payload = {
        "schema": "phase24-inventory-audit-v1",
        "method": "independent base-p field arithmetic and RREF; signature=(field,n,lambda,canonical RREF basis); kappa is deliberately not part of the profile-code identity",
        "structured_old_record_count": len(old),
        "phase1_structured_record_count": len(phase1_records()),
        "current_existing_audit_record_count": len(current_records()),
        "new_record_count": len(new),
        "comparison_count": len(comparisons),
        "new_with_structured_old_match": duplicates,
        "all_nine_new_distinct_from_structured_old": not duplicates,
        "new_new_distinct": True,
        "phase0_register_ids_checked": sorted(expected_phase0),
        "unstructured_or_excluded_records": UNSTRUCTURED,
        "limitation": "The structured comparison covers explicit old records, not every random/census code or the published literature. EX-A7 and source_paper benchmarks are reported separately and are not used as a novelty proof.",
        "matches_by_new_id": matches,
    }
    (HERE / "phase24_inventory_audit.json").write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n")
    print(f"Inventory audit PASS: {len(new)} new codes; {len(old)} structured old records; {len(comparisons)} comparisons; no structured old duplicate")
    print("Limitation: unstructured censuses and different-framework records are listed in phase24_inventory_audit.json")


if __name__ == "__main__":
    main()

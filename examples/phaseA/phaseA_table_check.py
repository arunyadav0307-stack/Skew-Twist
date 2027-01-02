#!/usr/bin/env python3
"""Check the six generated Phase A tables against the recomputed CSV.

Run from the repository root after phaseA_make_tables.py and build/assemble.py:
    python3 -B examples/phaseA/phaseA_table_check.py

The checker deliberately uses only the Python standard library.  It parses the
six table environments in examples/phaseA/phaseA_section.tex, verifies that the
same fragment is embedded in main_research_paper.tex, and compares every data
cell with the corresponding CSV row.  Generator cells are decoded back to the
CSV's nested integer representation, so their coefficients are checked too.
"""
from __future__ import annotations

import csv
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
FRAGMENT = HERE / "phaseA_section.tex"
CSV_PATH = HERE / "phaseA_recomputed.csv"
MANUSCRIPT = ROOT / "main_research_paper.tex"

MAIN_IDS = ["M01", "M02", "M03a", "M03b", "M04", "M05", "M06"] + [
    f"N{i:02d}" for i in range(1, 10)
]
SUPPLEMENTARY_IDS = [f"M{i:02d}" for i in range(7, 16)]

# label, expected IDs, kind.  The order is the printed Table 1--6 order.
TABLE_SPECS = [
    ("tab:consolidated-code-parameters", MAIN_IDS, "classical"),
    ("tab:consolidated-quantum-parameters", MAIN_IDS, "quantum"),
    ("tab:consolidated-generators", MAIN_IDS, "generator"),
    ("tab:supplementary-classical-parameters", SUPPLEMENTARY_IDS, "classical"),
    ("tab:supplementary-quantum-parameters", SUPPLEMENTARY_IDS, "quantum"),
    ("tab:supplementary-generators", SUPPLEMENTARY_IDS, "generator"),
]

CLASSICAL_COLUMNS = [
    "id", "q", "n", "lambda", "kappa", "k", "regime",
    "rank_Gamma_tilde", "dim_h_kappa", "d_block_alphabet", "d_gray_profile",
]
QUANTUM_COLUMNS = [
    "id", "N", "k", "c_entanglement", "dim_h_E", "K", "d_Q", "eaqecc",
]


class TableCheckError(Exception):
    """A table/fragment/CSV mismatch."""


def require(condition, message):
    if not condition:
        raise TableCheckError(message)


def compact(value: str) -> str:
    """Canonicalize insignificant TeX whitespace and alpha spelling."""
    value = re.sub(r"\s+", "", value)
    return value.replace(r"\alpha", "alpha")


def unwrap_math(value: str) -> str:
    value = value.strip()
    if value.startswith(r"\(") and value.endswith(r"\)"):
        return value[2:-2].strip()
    if value.startswith("$") and value.endswith("$"):
        return value[1:-1].strip()
    return value


def expected_lambda(row: dict) -> str:
    """Return the plain polynomial spelling implied by field and lambda code."""
    field = row["field"]
    code = int(row["lambda"])
    if field == "F9":
        names = {
            0: "0", 1: "1", 2: "2", 3: "t", 4: "1+t",
            5: "2+t", 6: "2t", 7: "1+2t", 8: "2+2t",
        }
    elif field == "F4":
        names = {0: "0", 1: "1", 2: "alpha", 3: "alpha+1"}
    elif field in {"F2", "F3"}:
        names = {i: str(i) for i in range(int(row["q"]))}
    else:
        raise TableCheckError(f"{row['id']}: unsupported field {field}")
    require(code in names, f"{row['id']}: lambda code {code} is outside {field}")
    expected = names[code]
    require(row["lambda_poly"] == expected,
            f"{row['id']}: CSV lambda_poly {row['lambda_poly']!r} != {expected!r}")
    return expected


def parse_tables(text: str):
    tables = []
    pattern = re.compile(r"\\begin\{table\}(?:\[[^\]]*\])?(.*?)\\end\{table\}", re.S)
    for match in pattern.finditer(text):
        body = match.group(1)
        label_match = re.search(r"\\label\{([^}]+)\}", body)
        require(label_match is not None, "table without a label")
        tables.append((label_match.group(1), body))
    expected_labels = [spec[0] for spec in TABLE_SPECS]
    actual_labels = [label for label, _ in tables]
    require(actual_labels == expected_labels,
            f"table labels/order {actual_labels!r} != {expected_labels!r}")
    return tables


def parse_rows(body: str):
    rows = []
    for line in body.splitlines():
        match = re.match(r"\s*\\texttt\{([A-Za-z0-9]+)\}", line)
        if not match:
            continue
        identifier = match.group(1)
        line = line.rstrip()
        require(line.endswith(r"\\"), f"{identifier}: data row lacks trailing \\\\")
        line = line[:-2]
        cells = [cell.strip() for cell in re.split(r"\s+&\s+", line)]
        rows.append((identifier, cells))
    return rows


def check_identifier(cell: str, identifier: str):
    match = re.match(r"\\texttt\{([A-Za-z0-9]+)\}(.*)$", cell.strip(), re.S)
    require(match is not None and match.group(1) == identifier,
            f"{identifier}: bad identifier cell {cell!r}")
    suffix = match.group(2).strip()
    expected_suffix = r"$^{\dagger}$" if identifier in {"M03a", "M03b"} else ""
    require(suffix == expected_suffix,
            f"{identifier}: identifier suffix {suffix!r} != {expected_suffix!r}")


def compare_cell(identifier: str, column: str, actual: str, expected: str):
    actual_normalized = compact(unwrap_math(actual))
    expected_normalized = compact(expected)
    require(actual_normalized == expected_normalized,
            f"{identifier} {column}: {actual!r} != CSV {expected!r}")


def parse_element(token: str, row: dict) -> int:
    token = compact(token).replace("*", "")
    field = row["field"]
    if field == "F9":
        values = {
            "0": 0, "1": 1, "2": 2, "t": 3, "1+t": 4,
            "2+t": 5, "2t": 6, "1+2t": 7, "2+2t": 8,
        }
    elif field == "F4":
        values = {"0": 0, "1": 1, "alpha": 2, "alpha+1": 3}
    elif field in {"F2", "F3"}:
        require(re.fullmatch(r"[0-9]+", token) is not None,
                f"{row['id']}: non-numeric prime-field coefficient {token!r}")
        value = int(token)
        require(0 <= value < int(row["q"]),
                f"{row['id']}: coefficient {value} outside {field}")
        return value
    else:
        raise TableCheckError(f"{row['id']}: unsupported field {field}")
    require(token in values,
            f"{row['id']}: unknown {field} coefficient {token!r}")
    return values[token]


def parse_generators(cell: str, row: dict):
    """Decode TeX \bigl((...)\mid(...)\mid(...)\bigr) groups to CSV integers."""
    groups = re.findall(r"\\bigl\((.*?)\\bigr\)", cell, re.S)
    require(groups, f"{row['id']}: no generator groups found")
    decoded = []
    coefficient_count = 0
    for group in groups:
        blocks = re.findall(r"\(([^()]*)\)", group)
        require(len(blocks) == 3,
                f"{row['id']}: generator has {len(blocks)} blocks, expected 3")
        generator = []
        for block in blocks:
            tokens = [token.strip() for token in block.split(",") if token.strip()]
            require(tokens, f"{row['id']}: empty generator block")
            vector = [parse_element(token, row) for token in tokens]
            generator.append(vector)
            coefficient_count += len(vector)
        decoded.append(generator)
    expected = json.loads(row["raw_generators"])
    require(decoded == expected,
            f"{row['id']}: generator coefficients {decoded!r} != CSV {expected!r}")
    return coefficient_count


def check_tables(fragment_path=FRAGMENT, csv_path=CSV_PATH, manuscript_path=MANUSCRIPT):
    fragment_text = Path(fragment_path).read_text()
    manuscript_text = Path(manuscript_path).read_text()
    begin = "% BEGIN PHASE A CONSOLIDATED TABLES"
    end = "% END PHASE A CONSOLIDATED TABLES"
    embedded_pattern = re.compile(
        re.escape(begin) + r"\n(.*?)\n" + re.escape(end), re.S
    )
    embedded = embedded_pattern.findall(manuscript_text)
    require(len(embedded) == 1, "generated manuscript does not have one Phase A block")
    require(embedded[0].strip() == fragment_text.strip(),
            "generated manuscript Phase A block differs from phaseA_section.tex")

    with Path(csv_path).open(newline="") as stream:
        csv_rows = list(csv.DictReader(stream))
    by_id = {row["id"]: row for row in csv_rows}
    require(len(csv_rows) == 35 and len(by_id) == 35,
            f"expected 35 unique CSV rows, got {len(csv_rows)}/{len(by_id)}")

    tables = parse_tables(fragment_text)
    printed_ids = set()
    row_instances = 0
    total_cells = 0
    total_coefficients = 0
    table_summaries = []
    for table_number, (label, expected_ids, kind) in enumerate(TABLE_SPECS, 1):
        body = dict(tables)[label]
        rows = parse_rows(body)
        actual_ids = [identifier for identifier, _ in rows]
        require(actual_ids == expected_ids,
                f"Table {table_number}: IDs {actual_ids!r} != {expected_ids!r}")
        require(len(rows) == len(expected_ids),
                f"Table {table_number}: wrong row count")
        table_cells = 0
        table_coefficients = 0
        for identifier, cells in rows:
            row = by_id[identifier]
            if kind == "classical":
                require(len(cells) == len(CLASSICAL_COLUMNS),
                        f"Table {table_number} {identifier}: {len(cells)} cells")
                check_identifier(cells[0], identifier)
                table_cells += 1
                # Field and lambda need semantic decoding, not just text comparison.
                field_match = re.fullmatch(r"\\F_\{([0-9]+)\}", unwrap_math(cells[1]).strip())
                require(field_match is not None,
                        f"{identifier} q: bad field cell {cells[1]!r}")
                require(field_match.group(1) == row["q"],
                        f"{identifier} q: {field_match.group(1)} != {row['q']}")
                require(row["field"] == "F" + row["q"],
                        f"{identifier}: field/q mismatch in CSV")
                table_cells += 1
                compare_cell(identifier, "n", cells[2], row["n"])
                compare_cell(identifier, "lambda", cells[3], expected_lambda(row))
                table_cells += 2
                for index, column in enumerate(CLASSICAL_COLUMNS[4:], 4):
                    compare_cell(identifier, column, cells[index], row[column])
                table_cells += len(CLASSICAL_COLUMNS) - 4
            elif kind == "quantum":
                require(len(cells) == len(QUANTUM_COLUMNS),
                        f"Table {table_number} {identifier}: {len(cells)} cells")
                check_identifier(cells[0], identifier)
                table_cells += 1
                for index, column in enumerate(QUANTUM_COLUMNS[1:], 1):
                    expected = row[column] if row[column] != "" else "--"
                    compare_cell(identifier, column, cells[index], expected)
                table_cells += len(QUANTUM_COLUMNS) - 1
            else:
                require(len(cells) == 2,
                        f"Table {table_number} {identifier}: {len(cells)} cells")
                check_identifier(cells[0], identifier)
                table_cells += 1
                table_coefficients += parse_generators(cells[1], row)
                table_cells += 1
        printed_ids.update(actual_ids)
        row_instances += len(rows)
        total_cells += table_cells
        total_coefficients += table_coefficients
        table_summaries.append(
            f"TABLE_{table_number}=PASS rows={len(rows)} cells={table_cells}"
            + (f" generator_coefficients={table_coefficients}" if kind == "generator" else "")
        )

    require(len(printed_ids) == 25, f"printed case total {len(printed_ids)} != 25")
    require(row_instances == 75, f"table row instances {row_instances} != 75")
    for summary in table_summaries:
        print(summary)
    print(
        f"TABLES_1_6=PASS tables=6 rows={len(printed_ids)} "
        f"row_instances={row_instances} cells={total_cells} "
        f"generator_coefficients={total_coefficients}"
    )
    print("TABLES_PASS=6 TABLES_FAIL=0")
    return 0


def main() -> int:
    try:
        return check_tables()
    except (OSError, ValueError, KeyError, json.JSONDecodeError, TableCheckError) as error:
        print(f"TABLES_1_6=FAIL: {type(error).__name__}: {error}")
        print("TABLES_PASS=0 TABLES_FAIL=1")
        return 1


if __name__ == "__main__":
    sys.exit(main())

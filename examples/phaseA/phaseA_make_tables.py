#!/usr/bin/env python3
"""Generate the Phase A LaTeX tables from independent recomputation.

Run after phaseA_verify.py:
    python3 -B examples/phaseA/phaseA_make_tables.py

The historical Phase 24 report generator is deliberately not used here.  The
input is examples/phaseA/phaseA_recomputed.csv, produced by the standalone
Phase A verifier, plus the raw-generator catalog.
"""
from __future__ import annotations

import csv
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
VERIFICATION = (HERE / "phaseA_verification.txt").read_text()
assert "ROWS_PASS=35" in VERIFICATION and "ROWS_FAIL=0" in VERIFICATION
assert "TOTAL_ROWS=35" in VERIFICATION
with (HERE / "phaseA_recomputed.csv").open(newline="") as stream:
    ROWS = list(csv.DictReader(stream))
BY_ID = {row["id"]: row for row in ROWS}
CATALOG = json.loads((ROOT / "examples/phase24/phase24_catalog.json").read_text())
CATALOG_BY_ID = {case["id"]: case for case in CATALOG["cases"]}
MAIN_IDS = ["M01", "M02", "M03a", "M03b", "M04", "M05", "M06"] + [
    f"N{i:02d}" for i in range(1, 10)
]
SCRIPT_ONLY_IDS = [f"M{i:02d}" for i in range(7, 16)]
AUDIT_IDS = [f"A{i:02d}" for i in range(1, 11)]
SUPPLEMENTARY_IDS = SCRIPT_ONLY_IDS + AUDIT_IDS
PRINTED_SUPPLEMENTARY_IDS = SCRIPT_ONLY_IDS
assert len(ROWS) == 35 and len(BY_ID) == 35
assert set(BY_ID) == set(CATALOG_BY_ID)
assert len(MAIN_IDS) == 16 and len(SUPPLEMENTARY_IDS) == 19
assert len(SCRIPT_ONLY_IDS) == 9 and len(AUDIT_IDS) == 10
assert len(PRINTED_SUPPLEMENTARY_IDS) == 9
assert not (set(MAIN_IDS) & set(SUPPLEMENTARY_IDS))
assert set(MAIN_IDS + SUPPLEMENTARY_IDS) == set(BY_ID)


def element(field: str, raw: int) -> str:
    """Polynomial element notation, not the register's integer code."""
    raw = int(raw)
    if field == "F9":
        return {
            0: "0", 1: "1", 2: "2", 3: "t", 4: "1+t", 5: "2+t",
            6: "2t", 7: "1+2t", 8: "2+2t",
        }[raw]
    if field == "F4":
        return {0: "0", 1: "1", 2: r"\alpha", 3: r"\alpha+1"}[raw]
    return str(raw)


def vector_tex(field: str, vector) -> str:
    return "(" + ",".join(element(field, coefficient) for coefficient in vector) + ")"


def generators_tex(row: dict) -> str:
    field = row["field"]
    raw_generators = json.loads(row["raw_generators"])
    # Check that the CSV and catalog describe the same raw objects.
    assert raw_generators == CATALOG_BY_ID[row["id"]]["generators"]
    chunks = []
    for generator in raw_generators:
        assert len(generator) == 3
        chunks.append(
            r"\bigl("
            + r"\mid".join(vector_tex(field, block) for block in generator)
            + r"\bigr)"
        )
    if len(chunks) == 1:
        return r"\(" + chunks[0] + r"\)"
    # [t] is important: the p-column and all other cells then share the same
    # top baseline instead of vertically centering a multiline generator cell.
    return (
        r"\(\begin{gathered}[t]"
        + r"\\[2pt]".join(chunks)
        + r"\end{gathered}\)"
    )


def ident_tex(identifier: str) -> str:
    result = r"\texttt{" + identifier + "}"
    if identifier in {"M03a", "M03b"}:
        result += r"$^{\dagger}$"
    return result


def value(row: dict, key: str) -> str:
    return row[key] if row[key] != "" else "--"


def lambda_tex(row: dict) -> str:
    # Validate the independent script's plain-text notation against the TeX
    # renderer, so a future mapping change cannot make the two disagree.
    plain = element(row["field"], int(row["lambda"]))
    expected_plain = {
        "F9": {0: "0", 1: "1", 2: "2", 3: "t", 4: "1+t", 5: "2+t", 6: "2t", 7: "1+2t", 8: "2+2t"},
        "F4": {0: "0", 1: "1", 2: "alpha", 3: "alpha+1"},
    }.get(row["field"], {i: str(i) for i in range(4)})[int(row["lambda"])]
    assert row["lambda_poly"] == expected_plain
    return r"\(" + plain + r"\)"


def classical_rows(items):
    answer = []
    for row in items:
        answer.append([
            ident_tex(row["id"]),
            r"\(\F_{" + row["q"] + r"}\)",
            row["n"], lambda_tex(row), row["kappa"], row["k"], row["regime"],
            row["rank_Gamma_tilde"], row["dim_h_kappa"],
            row["d_block_alphabet"], row["d_gray_profile"],
        ])
    return answer


def quantum_rows(items):
    answer = []
    for row in items:
        if row["kappa"] == "0":
            assert row["dim_h_E"] and row["c_entanglement"] and row["K"]
            dq = value(row, "d_Q")
            final = row["eaqecc"]
            if final == "K=0":
                final = r"\(K=0\)"
            else:
                assert final.startswith("[[") and "]]_" in final
                final = r"\(" + final + r"\)"
        else:
            assert row["eaqecc"] == "" and row["d_Q"] == ""
            dq = final = "--"
        answer.append([
            ident_tex(row["id"]), row["N"], row["k"], value(row, "c_entanglement"),
            value(row, "dim_h_E"), value(row, "K"), dq, final,
        ])
    return answer


def generator_rows(items):
    return [[ident_tex(row["id"]), generators_tex(row)] for row in items]


def make_table(caption: str, label: str, headers, colspec: str, rows) -> str:
    assert all(len(row) == len(headers) for row in rows), (label, "column count")
    lines = [
        r"\begin{table}[!htbp]",
        r"\centering",
        r"\caption{" + caption + "}",
        r"\label{" + label + "}",
        r"{\footnotesize\setlength{\tabcolsep}{2pt}",
        r"\begin{tabular}{" + colspec + "}",
        r"\hline",
        " & ".join(headers) + r" \\",
        r"\hline",
    ]
    lines += [" & ".join(row) + r" \\" for row in rows]
    lines += [r"\hline", r"\end{tabular}}", r"\end{table}", ""]
    return "\n".join(lines)


def classical_table(items, caption: str, label: str) -> str:
    headers = [
        "ID", r"$\F_q$", "$n$", r"$\lambda$", r"$\kappa$", "$k$",
        "Regime", r"$\operatorname{rank}(\widetilde\Gamma)$",
        r"$\dim h_\kappa$", "$d_A$", r"$d_{\mathrm{Gray}}$",
    ]
    return make_table(
        caption, label, headers, "@{}lccccccc ccc@{}", classical_rows(items)
    )


def quantum_table(items, caption: str, label: str) -> str:
    headers = [
        "ID", "$N$", "$k$", "$c$", r"$\dim h_E$", "$K$", "$d_Q$", "EAQECC",
    ]
    return make_table(
        caption, label, headers, "@{}lcccccc l@{}", quantum_rows(items)
    )


def generator_table(items, caption: str, label: str) -> str:
    return make_table(
        caption, label, ["ID", "Raw $S$-module generators"],
        r"@{}l p{0.72\linewidth}@{}", generator_rows(items)
    )


def build_section() -> str:
    main = [BY_ID[identifier] for identifier in MAIN_IDS]
    # Audit rows remain in ROWS/CSV/verification, but only the nine distinct
    # script-only witnesses are printed as supplementary manuscript cases.
    supplementary = [BY_ID[identifier] for identifier in PRINTED_SUPPLEMENTARY_IDS]
    # The notation is deliberately elementwise: code 3 is t, code 4 is 1+t,
    # and a genuine lambda=1 remains 1.  In particular no F9 row is assigned
    # a different mathematical lambda merely to make its spelling uniform.
    for row in ROWS:
        if row["field"] == "F9" and int(row["lambda"]) == 3:
            assert row["lambda_poly"] == "t"
        if row["field"] == "F9":
            assert lambda_tex(row) != r"\(3\)"

    parts = [
        r"\noindent Table~\ref{tab:consolidated-code-parameters} below collects the seven manuscript pairing cases and nine additional computed examples.  The computational field conventions are \(\F_{9}=\F_{3}[t]/\langle t^{2}+1\rangle\), with elements \(a+bt\) and register code \(a+3b\) (so code \(3\) is \(t\), and code \(4\) is \(1+t\)), and \(\F_{4}=\F_{2}[\alpha]/\langle\alpha^{2}+\alpha+1\rangle\), with elements \(a+b\alpha\) and register code \(a+2b\).  The table uses these polynomial names elementwise; a genuine \(\lambda=1\) remains \(1\).  For a nonzero profile vector \((u\mid d^{0}\mid d^{1})\), \(d_{A}\) minimizes \(\operatorname{wt}(u)+\#\{i:(d^{0}_{i},d^{1}_{i})\ne(0,0)\}\), whereas \(d_{\mathrm{Gray}}\) is the classical Gray distance: the minimum ordinary Hamming weight in \(\F^{3n}\).",
        "",
        r"Regime (A/B/C) is determined by \(f=x^{n}-\lambda\): A means that \(f\) is irreducible; B means that \(f\) is squarefree reducible (\(\gcd(f,f')=1\)); and C means that \(f\) has a repeated factor (\(\gcd(f,f')\) is nonconstant).  The classical rank column uses only the stacked matrix \(\widetilde\Gamma=(\Gamma_{1}^{\mathsf T}\mid\Gamma_{2}^{\mathsf T}\mid\Gamma_{3}^{\mathsf T})\), and \(\operatorname{rank}(\widetilde\Gamma)=k-\dim h_{\kappa}\), with hull dimension taken over the field.",
        "",
        classical_table(
            main,
            "Classical parameters for seven manuscript pairing cases and nine additional computed examples.",
            "tab:consolidated-code-parameters",
        ),
        quantum_table(
            main,
            "Euclidean quantum-conversion parameters for the same 16 cases.",
            "tab:consolidated-quantum-parameters",
        ),
        r"Here \(N=3n\).  For \(\kappa=0\), \(c=\operatorname{rank}(\Gamma_{E})\), \(K=N-2k+c=N-k-\dim h_{E}\), and \(d_{Q}\) is the minimum ordinary Hamming weight in \(E^{\perp}\setminus E\); \(d_{Q}\) is undefined when \(K=0\), and no quantum conversion is asserted for \(\kappa\ne0\).  The distance columns use the \(d_{A}\) and classical Gray \(d_{\mathrm{Gray}}\) definitions above.  The dagger marks M03a and M03b, which share a profile code but have different \(\kappa\).",
        "",
        generator_table(
            main,
            "Raw generators for the 16 main cases; multiline cells are top-aligned.",
            "tab:consolidated-generators",
        ),
        r"Each generator is written \((u\mid d^{0}\mid d^{1})\) in the power basis of \(S\); multiple generators are stacked in one cell.  The element notation is the polynomial notation defined above, not a new numerical parameter convention.",
        "",
        r"\noindent The full verified register contains 35 cases.  The printed manuscript tables contain 25 cases: the 16 main rows comprise seven existing manuscript pairing cases and nine additional computed examples, and the supplementary tables add M07--M15.  The remaining ten audit-only cases stay in the CSV and verification output, not in these printed tables.  Duplicate audit codes remain visible in those audit outputs but are not counted as distinct canonical codes.",
        "",
        classical_table(
            supplementary,
            "Supplementary classical parameters for script-only M07--M15.",
            "tab:supplementary-classical-parameters",
        ),
        quantum_table(
            supplementary,
            "Supplementary Euclidean quantum-conversion parameters for the 9 supplementary cases.",
            "tab:supplementary-quantum-parameters",
        ),
        generator_table(
            supplementary,
            "Raw generators for the 9 supplementary cases.",
            "tab:supplementary-generators",
        ),
        r"These supplementary rows use the same regime, stacked-rank, distance, and quantum conventions as the main tables.  They are finite exact computations on explicit objects, not claims of literature novelty, records, or optimality.",
        "",
    ]
    return "\n".join(parts)


def main() -> None:
    section = build_section().rstrip() + "\n"
    assert r"\tiny" not in section
    assert "nine new constructions" not in section
    assert section.count(r"\label{tab:consolidated-code-parameters}") == 1
    for identifier in AUDIT_IDS:
        assert f"\\texttt{{{identifier}}}" not in section
    (HERE / "phaseA_section.tex").write_text(section)
    print(f"Wrote {HERE / 'phaseA_section.tex'}")
    print("Main rows: 16; printed supplementary rows: 9; printed cases: 25; verification rows: 35")
    print("Layout: footnotesize; narrow parameter tables; top-aligned generator appendix")


if __name__ == "__main__":
    main()

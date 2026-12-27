#!/usr/bin/env python3
"""Generate Phase 24 Markdown/LaTeX deliverables from verified results.

Usage:
    python3 -B examples/phase24/phase24_make_report.py
    python3 -B examples/phase24/phase24_make_report.py --insert-manuscript

The optional second command replaces only the marked Phase 24 block in
main_research_paper.tex; all existing theorem and proof bodies are untouched.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
R = json.loads((HERE / "phase24_results.json").read_text())
CASES = R["cases"]
CAT = json.loads((HERE / "phase24_catalog.json").read_text())
INVENTORY_AUDIT = json.loads((HERE / "phase24_inventory_audit.json").read_text())
BUILD_AUDIT = json.loads((HERE / "phase24_build_audit.json").read_text())


def q(s):
    return str(s).replace("&", "\\&").replace("%", "\\%").replace("_", "\\_")


def element(field: str, a: int) -> str:
    if field == "F4":
        return {0: "0", 1: "1", 2: "\\alpha", 3: "\\alpha+1"}[a]
    if field == "F9":
        return {
            0: "0", 1: "1", 2: "2", 3: "t", 4: "1+t", 5: "2+t",
            6: "2t", 7: "1+2t", 8: "2+2t",
        }[a]
    return str(a)


def vec_tex(field: str, v) -> str:
    return "(" + ",".join(element(field, x) for x in v) + ")"


def generators_tex(r: dict) -> str:
    chunks = []
    for g in r["raw_generators"]:
        chunks.append("\\bigl(" + "\\mid".join(vec_tex(r["field"], block) for block in g) + "\\bigr)")
    return "; ".join(chunks)


def canonical_tex(r: dict) -> str:
    return "; ".join(vec_tex(r["field"], row) for row in r["canonical_basis"])


def md_table(rows, headers):
    out = ["| " + " | ".join(headers) + " |", "|" + "|".join(["---"] * len(headers)) + "|"]
    for row in rows:
        out.append("| " + " | ".join(str(x) for x in row) + " |")
    return "\n".join(out)


def summary_rows(items):
    ans = []
    for r in items:
        ans.append([
            r["id"], r["field"], r["n"], r["lambda"], r["kappa"], r["k"], r["regime"],
            r["rank_Gamma_tilde"], r["dim_h_kappa"], r.get("dim_rad_Omega", "--"),
            r["d_block_alphabet"], r["d_gray_profile"],
        ])
    return ans


def tex_summary(items, caption, label):
    headers = ["ID", "q", "n", "$\\lambda$", "$\\kappa$", "$k$", "Reg", "$r_{\\tilde\\Gamma}$", "$\\dim h_\\kappa$", "$\\dim\\operatorname{rad}_\\Omega$", "$d_{\\mathfrak A}$", "$d_{\\mathrm{Gray}}$"]
    body = []
    for r in items:
        body.append([
            "\\texttt{" + r["id"] + "}", str(r["q"]), str(r["n"]), str(r["lambda"]),
            str(r["kappa"]), str(r["k"]), r["regime"], str(r["rank_Gamma_tilde"]),
            str(r["dim_h_kappa"]), str(r.get("dim_rad_Omega", "--")),
            str(r["d_block_alphabet"]), str(r["d_gray_profile"]),
        ])
    colspec = "@{}l" + "c" * (len(headers) - 1) + "@{}"
    lines = [
        "\\begin{table}[htbp]", "\\centering", "\\caption{" + caption + "}",
        "\\label{" + label + "}", "{\\scriptsize\\setlength{\\tabcolsep}{2.5pt}",
        "\\begin{tabular}{" + colspec + "}", "\\hline",
        " & ".join(headers) + " \\\\", "\\hline",
    ]
    lines += [" & ".join(row) + " \\\\" for row in body]
    lines += ["\\hline", "\\end{tabular}}", "\\end{table}", ""]
    return "\n".join(lines)


def tex_quantum(items, caption="Quantum parameters for the $\\kappa=0$ cases. The entanglement $c$ is $\\rank\\Gamma_E$, using the ordinary Euclidean Gram matrix; $\\Omega$ is not substituted.", label="tab:phase24-quantum"):
    headers = ["ID", "$N$", "$k$", "$c$", "$\\dim h_E$", "$K$", "$d_Q$", "EAQECC"]
    body = []
    for r in items:
        qt = r["quantum"]
        if qt is None:
            continue
        tuple_tex = "K=0" if qt.get("K") == 0 else "\\(" + qt["eaqecc"] + "\\)"
        body.append([
            "\\texttt{" + r["id"] + "}", str(r["N"]), str(r["k"]), str(qt["c"]),
            str(qt["dim_h_E"]), str(qt["K"]), str(qt["d_Q"]) if qt["d_Q"] is not None else "--",
            tuple_tex,
        ])
    colspec = "@{}l" + "c" * (len(headers) - 2) + "l@{}"
    lines = [
        "\\begin{table}[htbp]", "\\centering",
        "\\caption{" + caption + "}",
        "\\label{" + label + "}", "{\\scriptsize\\setlength{\\tabcolsep}{3pt}",
        "\\begin{tabular}{" + colspec + "}", "\\hline",
        " & ".join(headers) + " \\\\", "\\hline",
    ]
    lines += [" & ".join(row) + " \\\\" for row in body]
    lines += ["\\hline", "\\end{tabular}}", "\\end{table}", ""]
    return "\n".join(lines)


def generator_paragraphs(items):
    out = []
    for r in items:
        out.append("\\noindent\\textbf{" + r["id"] + ".} \\(" + generators_tex(r) + "\\).\\par")
    return "\n".join(out)


def build_section():
    old = [r for r in CASES if r["role"] == "existing" and r.get("inventory", "manuscript") != "script"]
    script = [r for r in CASES if r["role"] == "existing" and r.get("inventory") == "script"]
    new = [r for r in CASES if r["role"] == "new"]
    core = old + new
    parts = [r"""\section{Consolidated examples and parameter tables}\label{sec:consolidated-examples}

The two numbered examples and the explicitly instantiated codes in
Proposition~\ref{prop:naive}, Proposition~\ref{prop:sharp},
Proposition~\ref{prop:strict}, Proposition~\ref{prop:criteria},
Proposition~\ref{prop:purev}, and Remark~\ref{rem:criteria-status} are
collected here.  Explicit script-only
witnesses supporting the existential and closed-form statements are listed in
a separate supplement.  The code $C_{1}$ in Proposition~\ref{prop:sharp}(a) and
Candidate~B are the same code and are counted once.  The two rows M03a and
M03b are the same profile code with different pairing parameters.  The
numerical rows M01 and M02 are representatives of statements whose general
parameters are arbitrary; they are not additional new examples.

For a profile vector $(u\mid d^{0}\mid d^{1})$, this table uses the explicitly
stated block-alphabet weight
$\wt(u)+\#\{i:(d^{0}_{i},d^{1}_{i})\ne(0,0)\}$ and denotes its minimum by
$d_{\mathfrak A}$.  The Gray/profile distance $d_{\mathrm{Gray}}$ is instead
the minimum ordinary Hamming weight in $\F^{3n}$.  These two classical metrics
are not identified with quantum distance.  The regime is computed directly
from $x^{n}-\lambda$; no historical regime label is imported.

For $\kappa=0$, put $E=\Phi(C)$ and let $\Gamma_{E}$ be the ordinary Euclidean
Gram matrix.  The entanglement is $c=\rank\Gamma_{E}$, and
$K=N-2k_{E}+c$; neither $c$ nor $d_{Q}$ is computed from $\Omega$ or from the
classical hull.  If $K=0$, $d_{Q}$ is undefined.  No quantum parameters are
asserted for $\kappa\ne0$.  The current setting permits $m\ge1$, so the prime
fields in the new rows are within the manuscript's scope.  Values from
superseded historical \(\Omega\)-based registers are not carried forward;
in particular, Candidate~A is \([[6,4,2]]_{9}\) with \(c=0\), and
Candidate~B is \([[6,5,1;1]]_{9}\) with \(c=1\), as in the current
Euclidean verification.

"""]
    parts.append(tex_summary(old, "Existing explicitly instantiated manuscript codes and pairing cases.", "tab:phase24-existing"))
    parts.append(tex_summary(new, "Nine new Phase 24 constructions. All distances are exact finite computations.", "tab:phase24-new"))
    parts.append(tex_quantum(core))
    parts.append("\\subsection*{Script-only witnesses}\nThe following explicit constructions occur in the verification/audit material supporting the manuscript's existential and closed-form statements; they are not counted as additional numbered manuscript examples or as new Phase 24 examples. Full Gram data, quantum parameters, and distance certificates are in the accompanying CSV/JSON files.\n")
    parts.append(tex_summary(script, "Explicit script-only witnesses and regression constructions.", "tab:phase24-script"))
    parts.append(tex_quantum(script, "Quantum parameters for the $\\kappa=0$ script-only witnesses; $K=0$ has no defined $d_Q$.", "tab:phase24-script-quantum"))
    parts.append("Regression rows are retained for audit only; in particular, M13's Euclidean tuple does not validate the rejected old \\(\\Omega\\)-dual argument. The ten fixed Regime-A samples in \\texttt{verify\\_all.py} section F are retained as audit benchmarks in \\texttt{phase24\\_audit\\_table.csv}; A01/A06 and A03/A10 are duplicate canonical codes and are not counted as distinct examples.\n")
    parts.append(r"""\subsection*{Profile generators}
Generators below are written in the power basis of $S$ as
$(u\mid d^{0}\mid d^{1})$; the field encoding is $a+bt\mapsto a+3b$ for
$\F_{9}$ and $\alpha$ for $\F_{4}$.  Canonical RREF bases, all Gram matrices,
hull bases, and distance witnesses are given in
\path{examples/phase24/phase24_gram_data.csv} and
\path{examples/phase24/phase24_results.json}.

\textbf{Existing manuscript codes.}
""" + generator_paragraphs(old) + "\n\n\\textbf{Script-only witnesses.}\n" + generator_paragraphs(script) + "\n\n\\textbf{New codes.}\n" + generator_paragraphs(new) + r"""

\subsection*{Verification and scope}
The deterministic primary script enumerates the full ordinary Euclidean dual
for every $\kappa=0$ row.  An independent script reconstructs the codes by
explicit $S$-polynomial multiples and certifies distance by increasing-weight
search.  For example, N09 excludes all $18$ weight-one and all $144$
weight-two vectors from $E^{\perp}\setminus E$ before exhibiting a weight-three
witness.  The six symbolic Regime-A $R$-closed forms, the trivial $0,V$
families, and the pure-$v$ family in the theorem statements are general
families rather than additional finite examples; the accompanying inventory
report lists them separately.  An independent inventory audit compared the
nine new codes with 43 structured old records (387 pairwise checks) using
\((q,n,\lambda)\) and canonical RREF bases; no structured old duplicate was
found.  Unstructured census/stress tests and different-framework examples
are limitations, not a literature-wide novelty proof.  Rejected or
non-unique candidates and the limits of the computations are recorded in
\texttt{examples/phase24/PHASE24\_REPORT.md}.  No optimality, record, or
universal finite-computation claim is made.
""")
    return "\n".join(parts)


def build_report():
    old = [r for r in CASES if r["role"] == "existing" and r.get("inventory", "manuscript") != "script"]
    script = [r for r in CASES if r["role"] == "existing" and r.get("inventory") == "script"]
    new = [r for r in CASES if r["role"] == "new"]
    audit = [r for r in CASES if r["role"] == "audit"]
    counts = R["counts"]
    lines = [
        "# Phase 24 — consolidated example inventory and verification",
        "",
        "**Status:** computational construction and independent verification complete; the marked manuscript section is inserted; hosted clean compilation and automated PDF audit passed. Human visual review remains pending.",
        "",
        "## Scope and conventions",
        "",
        "The numerical inventory contains the two numbered `example` environments and every explicitly instantiated code in the surrounding propositions/remark, plus explicitly identified script-only witnesses supporting existential/closed-form statements. Candidate B and the code C1 in Proposition `prop:sharp(a)` are the same code and are consolidated. M03a/M03b are the same profile code with κ=0 and κ=1, respectively. M01 and M02 are explicitly labeled numerical representatives of more general statements. The ten fixed Regime-A samples are audit benchmarks, not additional manuscript examples.",
        "",
        "The current manuscript permits `m >= 1`; therefore F2 and F3 are in scope. Regime labels are recomputed from `x^n-lambda`, rather than copied from historical reports.",
        "",
        "* **Block-alphabet distance** `d_block`: minimum of `wt(u) + #{i : (d0_i,d1_i) != (0,0)}` over nonzero codewords.",
        "* **Gray/profile distance** `d_gray`: minimum ordinary Hamming weight of the full profile vector in F^(3n).",
        "* **Quantum distance** `d_Q`: minimum Hamming weight on `E^perp \\ E`, only for κ=0 and K>0, using the ordinary Euclidean dual. It is undefined for K=0.",
        "* `c` is always `rank(Gamma_E)`, the ordinary Euclidean Gram rank. `rank(Gamma_Omega)` and `dim(rad_Omega)` are retained only as classical comparisons. No quantum conversion is asserted for κ≠0.",
        "",
        "## Existing manuscript inventory",
        "",
        md_table(summary_rows(old), ["ID", "field", "n", "λ", "κ", "k", "Reg", "rank Γ̃", "dim hκ", "dim radΩ", "d_block", "d_Gray"]),
        "",
        "Seven manuscript pairing cases represent six distinct underlying codes: M03a/M03b share a profile code, and M04 consolidates C1 with Candidate B. M01 and M02 are numerical representatives of general statements, not extra novel constructions.",
        "",
        "## Script-only existing witnesses",
        "",
        md_table(summary_rows(script), ["ID", "field", "n", "λ", "κ", "k", "Reg", "rank Γ̃", "dim hκ", "dim radΩ", "d_block", "d_Gray"]),
        "",
        "These nine rows support `prop:sharp(b)`, `prop:criteria(d)`, the pure-v instances, and regression/boundary checks. They are existing script/audit constructions, not new Phase 24 claims.",
        "",
        "## Fixed audit samples (not promoted)",
        "",
        md_table(summary_rows(audit), ["ID", "field", "n", "λ", "κ", "k", "Reg", "rank Γ̃", "dim hκ", "dim radΩ", "d_block", "d_Gray"]),
        "",
        f"The audit register has {counts['audit_cases']} rows but {counts['distinct_audit_canonical_codes']} distinct canonical codes. Duplicate groups: {counts['duplicate_audit_groups']}. These samples are not counted as new examples.",
        "",
        "## New inventory (nine distinct canonical codes)",
        "",
        md_table(summary_rows(new), ["ID", "field", "n", "λ", "κ", "k", "Reg", "rank Γ̃", "dim hκ", "dim radΩ", "d_block", "d_Gray"]),
        "",
        "## Quantum parameters (κ=0 only)",
        "",
    ]
    qrows = []
    for r in CASES:
        qt = r["quantum"]
        if qt is None:
            continue
        qrows.append([r["id"], r["N"], r["k"], qt["c"], qt["dim_h_E"], qt["K"], qt["d_Q"] if qt["d_Q"] is not None else "undefined", qt["eaqecc"] or "K=0; no distance"])
    lines += [md_table(qrows, ["ID", "N", "k", "c=rank ΓE", "dim hE", "K", "d_Q", "parameters"]), ""]
    lines += [
        "## General families and historical exclusions",
        "",
        "The following are general theorem families, not additional finite rows: the six Regime-A R-closed profile forms `0`, `S e1`, `S e3`, `S e1 + S e3`, `S e2 + S e3`, and `S^3`; the trivial `0` and `V` families; the general pure-v family; and the general one-generator closed form in `prop:criteria(d)`. Their explicit numerical instances, where present, are listed above.",
        "",
        "Historical Phase 1 EX-01--EX-06 use nonzero κ and are not eligible for the manuscript's κ=0 quantum conversion. Historical EX-07--EX-15 use old Ω-based quantum conventions and/or Phase 1 engines with `m>=2` assertions; they are not silently reaccepted as Phase 24 quantum results. Phase 51's F27, κ=1 computations likewise do not imply κ=0 conversion. EX-A1 is a non-λ-QT counterexample, EX-A5 is not λ-QT, EX-A6 concerns a different framework, and EX-A7 consists of census/stress tests rather than curated worked examples. These records are retained for rejection/scope reporting, not relabeled as new examples.",
        "",
        "The structured Phase 1 EX/BASE register contains F4, F8, F9, F16, F25, and F27, while the nine new rows use F2 and F3. The independent inventory audit therefore finds no structured old duplicate. Phase 0 EX-A7 also documents F3 census/stress tests, but it is not a complete explicit basis register; it is retained as a limitation rather than used to claim field-level or literature-wide novelty. The source_paper F2/F3 benchmarks use a different framework and are excluded.",
        "",
        "## Old-versus-new inventory audit",
        "",
        f"The independent script compared {INVENTORY_AUDIT['new_record_count']} new codes with {INVENTORY_AUDIT['structured_old_record_count']} structured old records ({INVENTORY_AUDIT['phase1_structured_record_count']} Phase 1 EX/BASE records and {INVENTORY_AUDIT['current_existing_audit_record_count']} current existing/audit rows), for {INVENTORY_AUDIT['comparison_count']} pairwise checks. A signature is `(field,n,lambda,canonical RREF basis)`; κ is not part of profile-code identity. No new code matched a structured old record, and the nine new signatures are mutually distinct.",
        "",
        md_table([[case["id"], case["field"], case["n"], case["lambda"], "none", "distinct"] for case in CASES if case["role"] == "new"], ["new ID", "field", "n", "λ", "structured old match", "status"]),
        "",
        "Machine-readable evidence: `phase24_old_inventory.csv`, `phase24_old_new_comparison.csv`, and `phase24_inventory_audit.json`. Unstructured Phase 0 censuses, non-λ-QT counterexamples, and different-framework source_paper examples are listed in the JSON audit; they are not silently promoted or used as a novelty proof.",
        "",
        "## Historical value reconciliation",
        "",
        "* Candidate A (M06): the canonical manuscript and `verify_all.py` B checks give `Gamma_E=(0)`, `c=0`, `K=4`, `d_Q=2`, hence `[[6,4,2]]_9`. The older register's `[[6,5,2;1]]_9`/`c=1` values are superseded and are not used.",
        "* Candidate B/C1 (M04): the canonical manuscript and `verify_all.py` C checks give `Gamma_E=(7)`, `c=1`, `K=5`, `d_Q=1`, hence `[[6,5,1;1]]_9`. The older register's `[[6,4,1]]_9`/`c=0` values are superseded and are not used.",
        "* The pure-v sister M11 is recomputed directly with the Euclidean Gram matrix: `c=1`, `K=5`, `d_Q=1`; the historical `[[6,4,1]]_9` entry is not carried forward. C2 uses the corrected S-closed dimension `k=3`, not the historical non-invariant-span value `k=2`.",
        "* Regime labels are recomputed from the polynomial. In particular, Candidate A has `x^2-1` with distinct roots in characteristic three and is Regime B, notwithstanding older register labels.",
        "* M13 is an old-rule regression only. Its displayed Euclidean tuple is a separate computation and does not validate the rejected old Omega-dual distance argument.",
        "",
        "## Raw generators and canonical profile bases",
        "",
        "Raw generators use `(u | d^0 | d^1)` in the power basis of S. Integer field elements use base-`p` encoding; for F9, `a+bt` is encoded as `a+3b`. Full matrices and witnesses are in `phase24_gram_data.csv`.",
        "",
    ]
    for r in CASES:
        lines += [
            f"### {r['id']}",
            "",
            "Raw: `" + json.dumps(r["raw_generators"], separators=(",", ":")) + "`",
            "",
            "Canonical: `" + json.dumps(r["canonical_basis"], separators=(",", ":")) + "`",
            "",
        ]
    lines += [
        "## Exact verification and certificates",
        "",
        "The primary script performs full Euclidean-dual enumeration. The independent script uses explicit S-polynomial multiples and increasing-weight search. Both passed all cases.",
        "",
    ]
    independent = (HERE / "phase24_independent_verification.txt").read_text().splitlines()
    lines += ["```text", *independent, "```", ""]
    lines += [
        "## Old-versus-new, rejections, and limitations",
        "",
        f"* The nine new rows have nine distinct `(field,n,lambda,canonical basis)` signatures and no duplicate among the {INVENTORY_AUDIT['structured_old_record_count']} structured old records audited independently. The full inventory has {counts['existing_pairing_cases']} existing pairing cases ({counts['manuscript_cases']} manuscript and {counts['script_only_cases']} script-only), representing {counts['distinct_existing_canonical_codes']} distinct existing canonical codes; M03a/M03b is the intentional pairing-parameter duplicate. This is not a claim that every historical random/census code or every published paper has been exhausted.",
        "* Earlier curated Phase 1/Phase 0 catalogs were not copied or relabeled. Prime-field constructions are new explicit worked examples under the current manuscript's `m>=1` scope; exhaustive historical audit censuses are not treated as curated examples.",
        "* Duplicate fixed samples A01/A06 and A03/A10 were identified by canonical RREF bases with λ included in the signature. They remain visible in the audit CSV but are not counted as distinct codes.",
        "* Candidates with no exact distance were not promoted to the core table. In particular, a dual dimension above the enumerator's limit is never reported as an exact distance. All rows retained here have exact finite distances; no heuristic bound is labeled exact.",
        "* Historical quantum values based on an Ω-dual/Ω-Gram convention were rejected. All Phase 24 quantum values use ΓE and the Euclidean dual.",
        "* K=0 gives no defined d_Q (M03a, M14, and M15; the full-space case is also K=0). κ=1 gives no quantum conversion (M03b). No distance bound is presented as an exact distance.",
        "* Earlier exploratory screens with incorrect rank slicing, mixed-weight definitions, or λ-omitting deduplication were rejected rather than used as accepted candidates. Corrected weights are wt_H(u)+#{i:(d0_i,d1_i)≠(0,0)} for the block alphabet and ordinary profile Hamming weight for Gray distance.",
        "* The six symbolic Regime-A R-closed forms, the trivial 0/V families, and the pure-v family are general families, not additional numerical examples. They are not silently counted in the old/new totals.",
        "* These are finite exact computations on explicit objects, not proofs of universal statements and not optimality or record claims. Newness means distinct from the canonical manuscript and the explicit repository inventory audited here, not a claim of exhaustive literature novelty.",
        "",
        "## Reproduction",
        "",
        "```bash",
        "python3 -B examples/phase24/phase24_verify.py",
        "python3 -B examples/phase24/phase24_independent_verify.py",
        "python3 -B examples/phase24/phase24_inventory_audit.py",
        "python3 -B examples/phase24/phase24_make_report.py",
        "python3 -B verify_all.py",
        "```",
        "",
        f"Catalog SHA-256: `{R['catalog_sha256']}`",
        "",
        "## Manuscript/build status",
        "",
        "The consolidated section is generated in `phase24_section.tex`; insertion into the marked manuscript block is reproducible with `phase24_make_report.py --insert-manuscript`. The hosted Phase 24 build used a temporary flat source ZIP made from the canonical files, leaving the preserved Phase 18/23 ZIP and reference PDFs unchanged.",
        "",
        f"- Hosted run: [`{BUILD_AUDIT['ci_run_id']}`]({BUILD_AUDIT['ci_url']}), job `{BUILD_AUDIT['ci_job_id']}`, CI head `{BUILD_AUDIT['ci_head_sha']}`; conclusion **{BUILD_AUDIT['ci_conclusion']}**.",
        f"- Canonical manuscript SHA-256: `{BUILD_AUDIT['manuscript_sha256']}`. {BUILD_AUDIT['evidence_scope']}.",
        f"- Generated PDF SHA-256: `{BUILD_AUDIT['pdf_sha256']}`; **{BUILD_AUDIT['pdf_pages']} pages**, **{BUILD_AUDIT['rendered_pages']} rendered pages**.",
        f"- Automated audit: **{BUILD_AUDIT['automated_flagged_pages']} flagged pages** and **{len(BUILD_AUDIT['global_flags'])} global flags**. Extracted text contains M01--M15 and N01--N09 and no unresolved `??` markers.",
        "- TeX layout annotations: no Phase 24-specific overfull-box warning remains. Three pre-existing overfull-box warnings remain at manuscript lines 344, 553, and 779--786; human visual review must still assess them.",
        "- Visual inspection: **NOT PERFORMED / PENDING_HUMAN**. Automated metrics are not a visual pass; table spacing, math alignment, glyph rendering, page breaks, and references still require human review.",
        "- The generated PDF and rendered page images are CI artifacts, not committed repository files. Artifact blob downloads were blocked in this sandbox; the values above were read from the successful run's GitHub check-run annotations and are recorded in `phase24_build_audit.json`.",
        "",
    ]
    return "\n".join(lines)


def insert_section(section: str):
    path = ROOT / "main_research_paper.tex"
    text = path.read_text()
    begin = "% BEGIN PHASE 24 CONSOLIDATED EXAMPLES"
    end = "% END PHASE 24 CONSOLIDATED EXAMPLES"
    pattern = re.compile(re.escape(begin) + r"\n.*?" + re.escape(end), re.S)
    if not pattern.search(text):
        raise SystemExit("Phase 24 markers are missing from main_research_paper.tex")
    replacement = begin + "\n" + section.rstrip() + "\n" + end
    path.write_text(pattern.sub(lambda _match: replacement, text, count=1))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--insert-manuscript", action="store_true")
    args = parser.parse_args()
    section = build_section()
    (HERE / "phase24_section.tex").write_text(section.rstrip() + "\n")
    (HERE / "PHASE24_REPORT.md").write_text(build_report())
    if args.insert_manuscript:
        insert_section(section)
    print("Wrote phase24_section.tex and PHASE24_REPORT.md")
    if args.insert_manuscript:
        print("Updated only the marked Phase 24 block in main_research_paper.tex")


if __name__ == "__main__":
    main()

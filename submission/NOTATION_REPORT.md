# Notation report — Phase C (report only)

Source audited: generated `main_research_paper.tex` (1,850 lines).  Line numbers refer to that file.  This report makes **no additional notation edits**.  The separately requested abstract rewrite and the two optional example-title changes are not notation corrections to protected bodies.  Theorem, proposition, lemma, proof, remark, and example bodies remain protected; findings inside them are reported rather than rewritten.

## 1. kappa and sigma

### κ first-use gap

- The abstract uses `κ`-Galois pairing at **lines 69 and 81**, but does not define `κ` there.
- The introduction uses `κ` at **lines 130, 151, 178, and 197**, before the definition in the algebraic setting at **lines 213–217**.
- The definition is `0 ≤ κ < m`, with `κ = 0` when `m = 1`, at **lines 213–217**.  The conclusion later uses `κ` at **lines 1620, 1652, 1671, and 1674**, after that definition.
- The classical dimension `k` is defined separately at **line 296**.  The table headers at **lines 1441 and 1534** contain both `k` and `κ`, so the table columns themselves distinguish them.

This is a first-use/documentation inconsistency, not a claim that the mathematical definition is wrong.  The bibliography title at **line 1815** uses `$k$-Galois`; it is a cited title, not an active notation definition, and was not changed.

### h_A versus h_kappa

- The general hull is written `h_{κ}(C)` at **lines 252 and 395**.
- The classical-hull proposition instead introduces `h_A` at **lines 1242, 1246, and 1248**, and its proof reuses it at **lines 1253 and 1260**.
- That proposition assumes `κ = 0` at **line 1241**, and the quantum section states `κ = 0`, hence `σ = id`, at **lines 1200–1201**.  The proposition does not explicitly say that `h_A` is the `κ = 0` specialization of `h_κ(C)`.

This is an unannounced notation change in a protected proposition/proof.  It is reported only; no protected text was changed.  The active verification text also uses `h_A` at `verify_all.py:448,462,464,469` and `verify_all_output.txt:30,33,34`; those strings were not part of the notation cleanup.

### Sigma

- `σ = σ_κ` and its Frobenius meaning are defined at **lines 215–217**, and its extension to the dual-number component is given at **lines 229–235**.
- The `σ² = id` special-case discussion at **lines 405–408, 589–592, and 671–675** is consistent with that definition.  The quantum section repeats `κ = 0`, so `σ = id`, at **lines 1200–1201**.
- The classical tables have a `κ` column but no separate `σ` column at **lines 1441 and 1534**.  This is a documentation dependency on the earlier definition, not a conflicting sigma definition.

No independent conflicting `σ` definition was found in the abstract, introduction, theorems, examples, tables, or conclusion.

## 2. F versus F_q

- The preamble defines `\F` as `\mathbb{F}` and `\Fq` as `\mathbb{F}_{q}` at **lines 23–24**.  The defined `\Fq` macro is not used; the active text instead uses `\F_q` at **lines 1298–1331** and in the classical table headers at **lines 1441 and 1534**.
- The scalar-field identification `F = F_q` appears at **lines 213 and 1271**.  Elsewhere the text uses `\F_{q}` at **lines 213, 1271, and 1756**, while the bibliography also contains `\mathbb{F}_{q}` at **line 1767**.

These are mixed TeX spellings/macro choices, not evidence of two different fields.  The occurrences in the conversion proof at **lines 1298–1331** are protected and were not edited.  The bibliography spellings at **lines 1756–1767** were also left unchanged.

## 3. R versus S

- The abstract defines `R = A` and `S = F[x]/<x^n − λ>` at **lines 66–67**; the introduction gives the corresponding definitions at **lines 117–120**.  The body defines `S` at **line 283**, `R` and `RC` at **lines 310–316**, and repeats the quotient-ring definition at **line 424**.  The conclusion uses the same distinction at **lines 1618–1620 and 1633–1642**.
- **Actual symbol collision:** the protected proof of the hull-dimension theorem reuses `S` for a solution set, `S = {t : t^σ · Γ̃ = 0}`, at **lines 696–702**, then writes `dim_F S` and “the image of S” at **lines 706–708**.  This collides with the already defined polynomial quotient ring `S` at **lines 283 and 424**.
- The up-shift operator `S_λ` at **lines 485–522** is a separate indexed operator, not the quotient ring, but its use increases the potential for readers to confuse the two meanings of `S`.

The `S` solution-set collision is reported only because it occurs in a protected proof.  No general R/S mathematical inconsistency was found in the abstract, introduction, examples, tables, or conclusion.

## 4. d_A, d_Gray, and d_Q

### d_Q

- `d_Q` is defined as quantum distance at **lines 1212–1213**, and its minimum-weight formula is given at **lines 1283–1288**.
- The worked examples use it at **lines 1368–1426**.  The table note at **line 1492** gives the same minimum-weight convention and says it is undefined when `K = 0`; the quantum table headers at **lines 1467 and 1556** use `d_Q` consistently.

No conflicting `d_Q` definition was found in the abstract, introduction, theorems, examples, tables, or conclusion.  The conclusion refers to the displayed parameter tuples and distance-one phenomenon at **lines 1661–1663**.

### d_A and d_Gray

- `d_A` appears in the classical table headers at **lines 1441 and 1534**.  Its only explicit definition in the generated manuscript is the table note at **line 1492**, which defines it using the profile blocks `(u | d^0 | d^1)`.
- That definition does not appear in the abstract (**lines 63–89**), introduction (**lines 97–209**), theorem/example body (**lines 211–1426**), or conclusion (**lines 1613–1678**).  Thus the symbol has a table-local definition and no earlier manuscript definition.
- The examples use prose “classical (Gray) distance” at **lines 1394–1395** and “classical Gray distance” at **lines 1417–1425**, whereas the tables use the symbol `d_{Gray}` at **lines 1441, 1492, and 1534**.  The prose and symbol are not explicitly equated.
- The generated table source has the same locations: `examples/phaseA/phaseA_section.tex:12,63,105` and `examples/phaseA/phaseA_make_tables.py:168,220`.

These are notation-coverage inconsistencies, not changes to any distance value.  No current-manuscript `d_{mathfrak A}` definition was found; historical audit files using that older notation were not treated as current evidence.

## 5. rank Gamma versus rank Gamma-tilde

- The horizontal matrix `Γ` and the stacked/transposed matrix `Γ̃` are defined at **lines 394–421**.  The text explicitly says their ranks need not agree when `σ² ≠ id` and must not be conflated.
- The general hull theorem uses `rank(Γ̃)` at **lines 655–675**, with `rank(Γ)` only in the stated `σ² = id` special case.  The criteria proposition likewise uses `Γ̃` generally and `Γ` only for that special case at **lines 1043–1053**.
- The classical table note and headers use `rank(Γ̃)` at **lines 1432, 1441, and 1534**.  The quantum tables instead use the separate Euclidean Gram matrix `Γ_E` at **lines 1211, 1277, 1316–1325, and 1492**; the conclusion also names `Γ_E` at **line 1656**.

The `Γ`/`Γ̃` and `Γ_E` distinctions are intentional and consistent; they are not reported as errors.  The `h_A` reference to the hull-dimension theorem at **line 1260** is separately covered by the protected-notation finding above.

## Section coverage summary

| Section | Lines | Audit result |
|---|---:|---|
| Abstract | 63–89 | Required lambda-QT, R, S, and Regime A definitions are present; κ is used before its later definition; no Γ or distance-symbol definition is given. |
| Introduction | 97–209 | R and S are distinguished; κ is used before its definition; Γ_E is mentioned without a new definition. |
| Theorems and examples | 211–1426 | Contains the protected S collision and h_A/h_κ shift; Γ/Γ̃ and d_Q have explicit scoped definitions. |
| Tables | 1429–1593 | Use κ, Γ̃, d_A, d_Gray, and d_Q; d_A is defined only in the note at line 1492. |
| Conclusion | 1613–1678 | Uses the established R/S and κ notation and Γ_E; no new conflicting definition was found. |

All findings above are report-only.  No labels, declarations, mathematical claims, or protected environment bodies were changed by this report.

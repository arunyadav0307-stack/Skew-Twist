# Clean reproduction bundle

## Command and artifact

Run from the repository root:

```bash
bash submission/make_clean_bundle.sh
```

The script writes `submission/clean_bundle.zip`.  This generated clean-bundle
ZIP is intentionally **not committed**.  The script uses a fixed allowlist and
fixed ZIP metadata, so unchanged inputs produce identical ZIP bytes.

- Members: **22**
- Bytes: **179915**
- SHA-256: `b22bcbe10517f1bed22c0eb7cbcaa1ac44b9b4dfba6aaf8e3d3168eb51557603`
- Read-back and CRC check: **PASS**

## ZIP contents

```text
VERIFIED_REFERENCES.bib
build/assemble.py
build/bib.tex
build/conclusion.tex
build/intro.tex
build/manuscript_body.tex
examples/phase10/phase10_conversion_quotient_check.py
examples/phase24/phase24_all_inventory.csv
examples/phase24/phase24_catalog.json
examples/phaseA/phaseA_make_tables.py
examples/phaseA/phaseA_recomputed.csv
examples/phaseA/phaseA_section.tex
examples/phaseA/phaseA_table_check.py
examples/phaseA/phaseA_verification.txt
examples/phaseA/phaseA_verify.py
main_research_paper.tex
phase52/verify52.py
reproduce_all.py
source_paper/elsarticle-num.bst
source_paper/elsarticle.cls
submission/latex_source_flat.zip
verify_all.py
```

The nested `submission/latex_source_flat.zip` is a required input to the flat
source TeX freshness guard; it is not the generated clean-bundle ZIP.  The
bundle preserves repository paths so the reproduction entry point works after
extraction:

```bash
python3 -B reproduce_all.py
```

A fresh extraction was tested with that command: **8/8 steps passed, 0 failed**
(36/36 consolidated checks, 35/35 Phase A rows, 25 printed cases, 6/6 tables,
23/23 Phase 10 subspaces, and the flat-source byte-identity guard).

## Exclusions and status

The allowlist excludes `archive/`, phase reports, historical PDFs, generated
build products, and the clean-bundle ZIP itself.  The two Phase 24 JSON/CSV
files and the Phase A CSV/log are included because current scripts read them as
data inputs; they are not included as phase reports.

This is a reproducibility bundle, not a visual inspection, author approval, or
submission-readiness claim.  PR #1 remains open and unmerged.

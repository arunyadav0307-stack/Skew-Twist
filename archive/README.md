# Historical output archive

The files in this directory are **historical or superseded outputs, not current evidence**.  Current reproducibility evidence is produced by `python3 -B reproduce_all.py`; see the root `README.md` and the current Phase A/10/24 records.

The former root `verify_all_output.txt` was preserved as `verify_all_output_phase3.txt` before the root file was replaced with the current 36/36 output.  The other moved files are:

- Root early-phase logs: `CT1_*`, `CT2_*`, `CT3_*`, `PHASE_1B_*`, `PHASE_2D_*`, `PHASE_2E_*`, `PHASE_4_COMPILATION_LOG.txt`, `pilot_audit_results.txt`, and `pilot_results.txt`.
- `build/verify_all_phase4_run.txt` -> `archive/verify_all_phase4_run.txt` (duplicate old Phase 3 output).
- `examples/phase1a/legacy_verify_all_output.txt` -> `archive/legacy_verify_all_output.txt` (old 30/30 output).
- `examples/phase2/phase2_verification.txt` -> `archive/phase2_verification.txt` (old 30/30 output).
- `examples/phase4/PHASE4_VERIFICATION.txt` -> `archive/PHASE4_VERIFICATION.txt` (old 30/30 output).
- Remaining Phase 1/Phase 1A output logs and JSON results were moved to `archive/` with their basenames preserved (`phase1_verification_log.txt`, `PHASE1A_AUDIT_LOG.txt`, `phase1a_correction_verification.txt`, `phase1a_independent_audit_results.json`, and `verify_prop312c_output.{json,txt}`).

Other phase-specific source records and current Phase A/10/24 evidence remain in `examples/`; historical records are not current evidence. Original path names in older documents are retained as provenance; use this archive for the moved files.

## Current-script references to moved files

The following complete list covers every archived file still named by a current
`.py`, `.sh`, or `.js` script.  The scripts are historical and were deliberately
not edited.  They expect the former root or phase-directory paths, so historical
scripts will not run unchanged as reproducible workflows against this archive
layout; some may instead write new outputs at those former locations.

| Archived file | Current script reference and former expected location |
|---|---|
| `CT1_VERIFICATION_OUTPUT.txt` | `ct1_verification.py`; root `CT1_VERIFICATION_OUTPUT.txt` |
| `CT2_INDEPENDENT_VERIFICATION_OUTPUT.txt` | `CT2_INDEPENDENT_VERIFICATION.py`; root `CT2_INDEPENDENT_VERIFICATION_OUTPUT.txt` |
| `CT2_PREREQUISITE_CHECK_OUTPUT.txt` | `ct2_prerequisite_check.py`; root `CT2_PREREQUISITE_CHECK_OUTPUT.txt` |
| `CT3_INDEPENDENT_VERIFICATION_OUTPUT.txt` | `CT3_INDEPENDENT_VERIFICATION.py`; root `CT3_INDEPENDENT_VERIFICATION_OUTPUT.txt` |
| `CT3_PHASE2C_REAUDIT_OUTPUT.txt` | `CT3_PHASE2C_REAUDIT.py`; root `CT3_PHASE2C_REAUDIT_OUTPUT.txt` |
| `PHASE_1B_HOSTILE_CHECKS_OUTPUT.txt` | `phase1b_hostile_checks.py`; root `PHASE_1B_HOSTILE_CHECKS_OUTPUT.txt` |
| `PHASE_2D_TARGETED_CHECK_OUTPUT.txt` | `PHASE_2D_TARGETED_CHECK.py`; root `PHASE_2D_TARGETED_CHECK_OUTPUT.txt` |
| `PHASE_2E_ADJUDICATION_OUTPUT.txt` | `PHASE_2E_ADJUDICATION.py`; root `PHASE_2E_ADJUDICATION_OUTPUT.txt` |
| `phase1_verification_log.txt` | `examples/phase1/verify_phase1_suite.py` and `examples/phase1/generate_phase1_reports.py`; `examples/phase1/phase1_verification_log.txt` |
| `PHASE1A_AUDIT_LOG.txt` | `examples/phase1a/run_phase1a_full_audit.py`; `examples/phase1a/PHASE1A_AUDIT_LOG.txt` |
| `phase1a_independent_audit_results.json` | `examples/phase1a/run_phase1a_full_audit.py`; `examples/phase1a/phase1a_independent_audit_results.json` |

Use `python3 -B reproduce_all.py` for the current reproducibility sequence.  The
historical scripts and their archived outputs are not current evidence.

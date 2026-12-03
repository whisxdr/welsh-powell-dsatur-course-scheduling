# COMMAND_LOG.md — Round 4

All commands run from `D:\.1Kuliah\Semester 3\MTK. Diskrit\project` on 2026-11-29. Exit codes are as observed; no failure was silently ignored.

| # | command | result |
|---|---|---|
| 1 | `python round4/diag.py`, `diag2.py`, `diag3.py` | read-only diagnostics of frozen v7 artefacts; outputs in `round4/*.out` |
| 2 | `python round4/q05_streams.py`, `q05_counts.py`, `q05_compare.py` | streams differ (0/20 overlap), totals equal 1029/1800; `.out` files |
| 3 | `python round4/rerun_tiebreak.py` with `PYTHONHASHSEED=1` then `=2` | exit 0 both; byte-identical CSV/JSON |
| 4 | `python round4/compare_v7.py` | v7 vs corrected cell table, max 1.5 pp; `round4/compare_v7.out` |
| 5 | `python round4/paired_contrast.py` | Δ=−29.5000 pp, CI [−39.1111,−20.3889]; `round4/paired_contrast.out` |
| 6 | `python round4/rebuild_statistics.py` | first run failed `KeyError: 'holm_family_size'`; fixed to read `sign_test`; rerun OK |
| 7 | `python src/make_tables.py --results results` | tables written to `paper\tables`; four new/updated tables |
| 8 | `python src/freeze_results.py --version v8` | 23 artefacts frozen; `round4/freeze_v8.log` |
| 9 | `python src/freeze_results.py --verify --version v6/v7/v8` | all three "23 files", exit 0 |
| 10 | `python src/verify_claims.py --version v8` | exit 0, 117 claims, all match |
| 11 | `python -m pytest -o addopts="" -q *> round4\pytest.log` | exit 0, **332 passed in 108.54s** |
| 12 | `python round4/claim_ledger.py` | 116 claims captured, 0 mismatches, wrote `round4/CLAIM_LEDGER.csv` |
| 13 | `python round4/write_findings.py` | 26 rows in `round4/ROUND4_FINDINGS.csv` |
| 14 | `pdflatex` ×3 + `bibtex` for main; `pdflatex` ×3 for supplement | main 11 pp / 367309 B; supplement 7 pp / 270862 B; 0 undefined refs |
| 15 | `pdftotext -layout` + `pdftoppm -r 100 -png` | `round4/qa/main.txt`, `supp.txt`, `main-04.png`, `supp-4.png`, `supp-5.png`; visually inspected |
| 16 | `python -c` recount of `raw_results.csv` small_program | m values [84, 87×29]; `optimality.csv` chi all 6.0 → Q26 lemma verified but intentionally unused |

Failures encountered: (a) `rebuild_statistics.py` `KeyError: 'holm_family_size'` — fixed; (b) the first supplementary build warned `Reference tab:adjusted undefined` — resolved by the third pdflatex pass; (c) one PowerShell here-string write failed `The string is missing the terminator: '@` — replaced with the `write` tool. None of these remain unresolved.

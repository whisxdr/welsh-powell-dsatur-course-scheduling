# Command Log — V8 release (round 5)

Commands actually run this round, with exit codes.

| # | Command | Result |
|---|---------|--------|
| 1 | `python src/make_tables.py --results results` | tables written; exit 0 |
| 2 | `python -m pytest -o addopts="" -q` | 332 passed in 102.49 s; exit 0 (`pytest.log`) |
| 3 | `python src/verify_claims.py --version v8` | 117 claims all match; exit 0 |
| 4 | `python src/freeze_results.py --verify --version v8` | 23 files verified; exit 0 |
| 5 | `pdflatex main.tex` ×3 + `bibtex main` + `pdflatex supplementary.tex` ×3 | main 11 pp / 368143 B; supp 7 pp / 282170 B; 0 undefined refs, 0 overfull |
| 6 | `pdftoppm -r 100 -png` main + supp | 18 page images in `round5/qa/` |
| 7 | `pdftotext` main + supp | `round5/qa/main.txt`, `supp.txt` |
| 8 | `python round5/claim_ledger.py` | 116 claims, 0 mismatches → `CLAIM_LEDGER.csv` |
| 9 | `python round5/phase_a_check.py` | all Holm families, arithmetic, counts PASS → `phase_a_check.out` |
| 10 | `python round5/regression_check.py` | all PASS except recorded digest-uniqueness finding → `regression_check.out` |
| 11 | re-run `pdflatex main.tex` after V8-10 disclosure | main 11 pp / 368143 B |
| 12 | re-run `verify_claims.py --version v8` | exit 0 |
| 13 | `Get-FileHash` run_a/run_b tiebreak | byte-identical (SHA `3550612d…`) |

## Encountered failures and fixes

- First local Holm reimplementation in `regression_check.py` used a wrong step-down index → replaced with the repository's tested `analysis.holm_family`.
- `relabel_certification.csv` read with wrong assumption (`certified_base` treated as float) → it is a boolean string; corrected to `1.0 if "True"`.
- `optimality.csv` has no `proof_reason` column → proof counts read from `PROOF_STATUS.csv`.
- Digest uniqueness assertion failed (662/690 unique) → investigated: one digest `4ec9597fce0f63e6` shared by 29 B-small rows; disclosed honestly in manuscript (V8-10), frozen data left immutable.

Full hashes: `round5/RELEASE_MANIFEST.json`.

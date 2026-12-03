# Round-6 Command Log

All commands executed 2026-11-29 from repository root. Exit codes as observed.

1. `python round6/f601_regression.py` (first run) — EXIT 1, `KeyError: 'scenario'` (optimality.csv uses `block`).
2. `python -c "import csv; ..."` inspect optimality.csv columns — `['experiment','block','n','p','seed',...]`.
3. Fixed script (`block`, `int(float(chi))`), reran — EXIT 1, `ValueError: invalid literal for int(): '6.0'`.
4. Fixed `int(float(...))`, reran — **EXIT 0**: `seeds=30 m_range=[84,87] complete_windows_min=6 chi6_frozen=30/30 counterexample_edges=84 counterexample_windows=1 / F6-01 REGRESSION: ALL PASS`.
5. `Copy-Item round5/PROOF_STATUS.csv round6/PROOF_STATUS.csv` — SHA-256 `02922ff953dacd14cae70dc4deaa23f38462fb5e8c055b06a81e560f3a45a3e7`.
6. `python round6/audit.py` (first run) — EXIT 1, paired contrast n=690 (did not filter Experiment B).
7. `python -c "..."` inspect relabel_certification.csv — columns include `experiment`, `block`; counts A=600, B=90.
8. Added `if r["experiment"] == "B"` filter, reran — **EXIT 0**: all identity/certificate/statistics checks PASS (identity 690/690, 1:1 join 690/690, digest 662/690 unique with one 29-row collision; 184+32+232=448; 2 unresolved; Holm 3 families; paired −29.5 pp).
9. PDF build via `cmd /c` pdflatex×3 main + bibtex + pdflatex×3 supplementary — BUILD_EXIT 0: main 11 pp/368546 B, supplementary 7 pp/282447 B; 0 overfull, 0 undefined refs; only cosmetic `T1/ptm/m/scit` font warnings.
10. `python -m pytest -o addopts="" -q` — **EXIT 0, 332 passed in 104.01s**.
11. `python src/verify_claims.py --version v8` — **EXIT 0**: "23 artefacts, checked 117 claims / all claims match".
12. `pdftoppm -r 100` + `pdftotext -layout` — RENDER_EXIT 0: 18 PNGs + 2 text dumps.
13. Visual inspection of `round6/qa/main-09.png` and `round6/qa/supp-5.png` — corrected lemma and Table IX render correctly, no clipping.
14. `python round6/claim_ledger.py` — EXIT 0: "verifier exit: 0 claims captured: 116"; CLAIM_LEDGER.csv 117 lines (header + 116), 0 mismatches.
15. Hash computation — final PDF hashes: main `3e93fe0f...da316`, supplementary `1a5df4b5...e191`.

## Failures and fixes

- `KeyError: 'scenario'` — optimality.csv uses `block`; fixed.
- `ValueError: int('6.0')` — chi stored as float string; fixed with `int(float())`.
- Paired contrast n=690 — forgot Experiment-B filter; fixed.
- `Copy-Item` cannot rename in place on this FS (round-5 lesson); used direct copy to a new filename instead.
- No frozen snapshot was rewritten; v1–v8 remain byte-immutable.

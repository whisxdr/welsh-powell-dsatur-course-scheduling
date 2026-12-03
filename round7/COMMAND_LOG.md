# Round-7 Command Log (actually executed this session, 2026-11-29 Asia/Jakarta)

| # | Command | Exit | Output summary |
|---|---|---|---|
| 1 | read `strict_round7_v8_release_closure_ZH_BW.md` (477 lines) + re-supplied round-4 prompt | 0 | Round-7 task registered; round-4 copy = no new requirement. |
| 2 | `python round7/estimators.py` | 0 | T_median=3.091213→3.09 is the only estimator matching frozen 3.0912. |
| 3 | text edits main.tex (R7-01/02/05) + supplementary.tex (R7-03), verified by grep | 0 | All 6 target sentences present; no stale wording. |
| 4 | rewrite `src/plot_figures.py`, `src/visualization.py` to B&W; regenerate 8 figures | 0 | All palettes removed; WP/DS linestyles + digit labels. |
| 5 | `python src/make_tables.py --results results` | 0 | `tables written to paper\tables`. |
| 6 | `python round7/bw_check.py` | 0 | 8/8 figures BW_PASS, 0 coloured pixels. |
| 7 | PDF build (pdflatex/bibtex chain, both docs) | 0 | main 11pp, supp 7pp, 0 undefined refs (pre-§43 pass). |
| 8 | `python src/verify_claims.py --version v8` | 0 | 23 artefacts, 117 claims, all match. |
| 9 | `python -m pytest -o addopts="" -q *> round7\pytest.log` | 0 | 332 passed in 94.87s. |
| 10 | `python round7/audit.py` → 4 CSVs + audit.out | 0 | runtime/id/proof/small-structure audits all PASS. |
| 11 | §43 main-test-policy text edit (paper/main.tex:504-512), last prose change | 0 | "primary" = reporting role, no preregistration claim. |
| 12 | FINAL PDF rebuild (pdflatex/bibtex chain) | 0 | main 11pp (397561 B, SHA 0bb314b8…), supp 7pp (282739 B, SHA e5d2ff4b…), 0 undefined refs. |
| 13 | `python src/verify_claims.py --version v8` (re-run after §43) | 0 | 23 artefacts, 117 claims, all match (round7/verify_v8.log). |
| 14 | render all pages `pdftoppm -r 110 -png` + pdftotext → round7/qa/ | 0 | 18 PNG + 2 TXT. |
| 15 | pixel monochrome scan of 18 pages (PIL/numpy R==G==B) | 0 | 0 coloured pages — all pure B&W. |
| 16 | `python round7/claim_ledger.py` | 0 | 116 claims captured, 0 mismatches. |
| 17 | copy PROOF_STATUS.csv → round7/ | 0 | 450 rows. |
| 18 | stale-wording / decimal-comma / language grep | 0 | No "386 dari 600", "empat dari tujuh", "3.09" period-form, "pengenal baris"; "kedua keluarga sintetis" legitimate. |
| 19 | `sha256sum` PDFs; git rev-parse HEAD; figure/table inventory | 0 | hashes above; HEAD `33750e66...`, 108 dirty files; 8 figures / 13 tables. |

## Encountered issues / fixes
- `Select-String | ForEach-Object { $_.LineNumber+':'+$_.Line }` raised a cast error
  ("Cannot convert ':' to Int32"). Fix: use `"$($_.LineNumber):$($_.Line)"`.
- Chaining pytest + verifiers in one shell risks the tool timeout; run as separate calls.
- main.pdf grew to 397 561 B (from 368 546 B in round-6) because B&W hatch/fill patterns add
  vector content; page count and ref integrity unchanged.
- `tab_params` is inline in `paper/supplementary.tex:286-295`, not a generated `.tex` file
  (corrected in MONOCHROME_VISUAL_AUDIT.csv).

# PDF_VISUAL_QA.md — Round 4

Rendered from the final rebuilt PDFs with `pdftotext -layout` and `pdftoppm -r 100 -png` (MiKTeX bin). Files in `round4/qa/`.

| page | file | checked |
|---|---|---|
| main p4 | `main-04.png` | body text and equations; no clipping or gutter crossing |
| supp p4 | `supp-4.png` | Tables II–VI (composition, A by-p, A by-size, B sign test, raw-vs-Holm); all single-column, no gutter crossing; Table VI now shows B kecil NA/NA, menengah 0.500/1.000, besar 1.000/1.000 |
| supp p5 | `supp-5.png` | Tables VII–IX (certified headroom, optimality, tiebreak); deterministic-protocol paragraph visible at 52.3% and 8.8%; §XI text intact |

Text-level checks on `round4/qa/main.txt` and `round4/qa/supp.txt`:
- `386 dari 600` absent.
- `benar-benar diambil` absent; `nisbah penjelasan ruang` present.
- `pembulatan dua desimal` present; `pembulatan tiga desimal` absent.
- `round3/PROOF_STATUS.csv` absent; `round4/PROOF_STATUS.csv` present.
- All `Tabel~\ref{...}` references resolve (build logs: 0 undefined refs).

Build logs: `paper/build_main.log` 11 pages / 367309 B, 0 overfull, 0 undefined refs; `paper/build_supp.log` 7 pages / 270862 B, 0 overfull, 0 undefined refs (font-shape warnings `T1/ptm/m/scit` are cosmetic).

No automated overlap detector was run this round; the check is visual on the final rendered pages, which is what the reviewer sees.
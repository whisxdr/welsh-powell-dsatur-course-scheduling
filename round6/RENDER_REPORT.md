# Round-6 Render Inspection Report

Date: 2026-11-29. Rendered with `pdftoppm -r 100 -png` (18 PNGs) and `pdftotext -layout` (2 text dumps) into `round6/qa/`.

## Compile diagnostics

- `paper/build_main.log`: Output `main.pdf (11 pages, 368546 bytes)` ×3; **0 Overfull**, **0 undefined references/citations**.
- `paper/build_supp.log`: Output `supplementary.pdf (7 pages, 282447 bytes)` ×3; **0 Overfull**, **0 undefined references**; only cosmetic `LaTeX Font Warning: Font shape T1/ptm/m/scit undefined`.

## Pages inspected (images)

- `round6/qa/main-09.png` — two-column page. Left column shows F6-01 corrected explanation: "ada tujuh jendela sedemikian. Satu sisi yang hilang merusak paling banyak dua jendela ... paling sedikit 7 − 2 · 3 = 1 jendela tetap utuh dan ω(G) ≥ 6. Pewarnaan sah dengan enam warna (blok ganjil memakai warna 1,2,3 dan blok genap 4,5,6) menunjukkan χ(G) ≤ 6; jadi χ(G) = 6 pada seluruh 30 graf." Right column shows DSATUR 385/600, 7719/12000=0.64325 and the portfolio/verification sections. No clipping, no gutter overlap.
- `round6/qa/supp-5.png` — Table IX header reads "R̄ (%)" (mean relative reduction vs WP), not rho; caption defines it as `100·n⁻¹Σ(k_WP−k_DS)/k_WP`. §XI-C shows the same corrected K6 lemma. §XI-B shows the honest "proporsi sertifikat agregatnya (57.1% berbanding 57.2%), bukan undiannya" text and the deterministic `instance_seed(20240517, benih_graf, id_protokol)` statement. No clipping.

## Text-dump checks

- `round6/qa/main.txt`: runtime ratio appears as "3,09" (comma) in abstract, RQ3, conclusion; corrected lemma phrase "tujuh jendela", "blok ganjil" present.
- No stray period-decimal "3.09" remains in `paper/main.tex`.
- No "empat dari tujuh klika" (the old wrong claim) remains in either PDF.

## Conclusion

G7 render inspection PASS. Both corrected sections typeset correctly; no font/margin tricks; page counts honest (main 11 pp, supplementary 7 pp).

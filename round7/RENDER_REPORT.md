# Round-7 Render & Visual Inspection Report

Rendered final PDFs with `pdftoppm -r 110 -png` (18 pages → `round7/qa/main-01..11.png`,
`round7/qa/supp-1..7.png`) and extracted text with `pdftotext` (`round7/qa/main.txt`,
`round7/qa/supp.txt`). A programmatic pixel scan (PIL/numpy, R==G==B for every pixel) confirmed
all 18 pages are pure black & white — zero coloured pixels.

## Monochrome (§九-A)
- All 8 generated figures: 0 coloured pixels (`round7/bw_check.out`).
- All 18 PDF pages: 0 coloured pixels.
- Figure 1 (fig_certified_headroom) in main p8: WP solid black + hollow circle, DS dashed
  black + filled square; comma decimal labels. No grey fills, gradients or colour semantics.
- Six-colour example graph: colours encoded as digit labels 1–6 in white nodes with black
  edges — never collapsed to two categories.
- Tables I (main) and I–XI (supp): black text on white, no colour highlight.

## Page layout
- main.pdf: 11 pages, 0 overfull hboxes, 0 undefined references/citations.
- supplementary.pdf: 7 pages, 0 undefined references; only cosmetic font-shape warnings
  (T1/ptm/m/scit) and 3× Overfull \vbox 5.53pt (no text clipping observed).
- No authoritative venue page cap exists (JISEBI guideline: "typically 3000–6000 words, no
  rigorous restrictions"). Pages 11/7 are disclosed, not artificially compressed.

## Stale-wording / language scan (over pdftotext)
- Absent: "386 dari 600", "0.514", "empat dari tujuh", "pengenal baris", "3.09" (period form
  for the 3.09 estimator).
- "kedua keluarga sintetis" on main p9 retained — legitimate (real graph between synthetic
  families A and B), not the Holm-family wording.
- Decimal comma consistent for 3,09 / 2,92 / 3,13; real-case "3.75" is a separate, pre-existing
  statistic and not in this round's scope.

Verdict: layout and monochrome PASS (G9). Independent final visual sign-off remains G10
(BLOCKED_EVIDENCE — no independent reviewer in session).

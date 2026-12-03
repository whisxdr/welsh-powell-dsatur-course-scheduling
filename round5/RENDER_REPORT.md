# Rendered-Page Inspection Report — V8 release

Rendered with `pdftoppm -r 100 -png`; page images in `round5/qa/main-01..11.png`, `round5/qa/supp-1..7.png`; text in `round5/qa/main.txt`, `supp.txt`.

## main.pdf (11 pages)

- p1: title, abstract (runtime phrasing and direct equivalence conclusion correct), intro. No clipping.
- p9: structural explanation (V8-14) renders cleanly; "3.09 ratio of medians" real-case ratio intact.
- Cross-references resolved: main.log reports 0 undefined refs; corrected refs (Table XI, Tables III–VI, Bagian VII, PROOF_STATUS round4) verified in text.
- V8-10 fingerprint disclosure at §environment renders with the 29-row collision statement.
- 0 overfull boxes. No table crosses the column gutter.

## supplementary.pdf (7 pages)

- p4: Table III (A-density), Table IV (A-size, points to Table VI), Table V (B sign test with sign-balance r definition), Table VI (adjusted-p, three families A-d/A-s/B) all render correctly; no gutter crossing.
- p5: Table IX with R̄ header and formula (no rho column); structural paragraph present; near-equal aggregate-proportion text (V8-05) present; 3.09 ratio qualifier in report.
- Reproduction block shows `--version v9` generation path and v8 verification path.
- 0 overfull boxes, 0 undefined refs (three pdflatex passes required for tab:adjusted). Cosmetic T1/ptm/m/scit font-shape warnings only.

## Conclusion

All pages inspected; no clipping, overlap, or unresolved references. G8 PASS. See `round5/RENDER_REPORT.md` hashes in `RELEASE_MANIFEST.json`.

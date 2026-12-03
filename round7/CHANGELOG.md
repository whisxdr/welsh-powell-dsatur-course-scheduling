# Round-7 Changelog (relative to round-6 V8 outputs)

All changes are text or figure-rendering only. Frozen v1–v8, all tabulated statistics and the
V8 canonical snapshot are unchanged.

## Manuscript text (Indonesian)
- `paper/main.tex:53-56` abstract + `:1006-1008` conclusion: runtime wording → "rasio median
  dari median waktu per instans DSATUR terhadap Welsh--Powell adalah 3,09 ..." (R7-01, §18).
- `paper/main.tex:865-877`: ideal-graph G* wording; clique-3 / fully-connected limited to G*;
  real graphs E(G)⊆E(G*); union bound 7−2·3=1 (R7-02).
- `paper/main.tex:829-834`: §46 → descriptive +2.5/0.0 pp, no formal equivalence test (R7-05).
- `paper/main.tex:990`: §41 "kedua keluarga" → "ketiga keluarga eksploratif" (R7-05).
- `paper/main.tex:504-512`: §43 main-test = reporting role, no preregistration claim (R7-05).
- `paper/supplementary.tex:351-355`: 16-hex digest = auxiliary fingerprint, key=(eksperimen,
  sel, benih); 29-row collision disclosed (R7-03).

## Figures (black & white, §九-A)
- `src/plot_figures.py`, `src/visualization.py`: removed all colour palettes; WP solid/hollow,
  DS dashed/filled, six colours → digit labels 1–6; 8 figures regenerated. Values unchanged.

## Deliverables (new in round7/)
FINDINGS.md, RUNTIME_ESTIMANDS.csv, INSTANCE_ID_AUDIT.csv, PROOF_UNION.csv,
SMALL_STRUCTURE_CHECK.csv, CLAIM_LEDGER.csv, MONOCHROME_VISUAL_AUDIT.csv, RELEASE_GATES.md,
STATISTICAL_PLAN.md, REPRODUCE.md, COMMAND_LOG.md, RENDER_REPORT.md, RELEASE_MANIFEST.json,
PROOF_STATUS.csv (copied), qa/ (18 PNG + 2 TXT), plus audit/regression/estimator/BW scripts.

## Deliberately NOT changed
- No new experiments, algorithms, datasets, seeds or platforms (§05/§06).
- Master-prompt wish list (counterbalanced timing rerun, scalability |V|∈{250,500,1000,2000},
  Toronto/Carter datasets, RLF algorithm, adaptive-portfolio timing, GitHub/Zenodo DOI,
  Fig.2/Fig.3, freeze v9) remains OPEN — needs author resources/decision; not fabricable here.
- "kedua keluarga sintetis" (main p9) retained: legitimate reference to synthetic families A/B.
- "jalankan" / "peregangan garbage collector" text retained: no confirmed inaccuracy (§59;
  do not fabricate GC behaviour claims).
- v1–v8 frozen snapshots byte-immutable; V8 canonical; no V9.

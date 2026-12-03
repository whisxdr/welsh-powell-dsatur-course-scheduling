# Round-7 Finding Closure — V8 canonical

Prompt: `strict_round7_v8_release_closure_ZH_BW.md`. Reviewed PDFs (input lock §02) = round-6
outputs, hashes matched before any edit. Evidence levels (§03): CONFIRMED_PDF / CLOSED_PDF /
REQUIRES_REPO / CONDITIONAL. "Data changed" = frozen v1–v8 or tabulated statistic altered; all
edits this round are text/figure-rendering only, no frozen artefact and no number changed.

| ID | Evidence level | Disposition | Data changed? | Evidence location | Result (this session) |
|---|---|---|---|---|---|
| R7-01 | REQUIRES_REPO | VERIFIED_CLOSED | No | `round7/RUNTIME_ESTIMANDS.csv`, `round7/estimators.out`; abstract `paper/main.tex:53-56`, conclusion `paper/main.tex:1006-1008` | Source `src/analysis.py:127-128` = median of per-instance 7-repeat medians. Only T_median=3.091213→3.09 matches frozen 3.0912; T_mean 3.12, T_paired 3.06, T_colmean 3.13. §12 counterexample reproduces (mean≈1.068, median 4, paired≈2.333). Wording aligned to §18 median form. |
| R7-02 | REQUIRES_REPO | VERIFIED_CLOSED | No | `paper/main.tex:865-877`; `round7/SMALL_STRUCTURE_CHECK.csv`, `round7/f601_regression.out` | Ideal-graph wording applied: clique-3/fully-connected limited to G*; real graphs only E(G)⊆E(G*). Union bound 7−2·3=1 K6 window; parity 6-colouring; 30/30 graphs pass, counterexample 84 edges/1 window. |
| R7-03 | REQUIRES_REPO | VERIFIED_CLOSED | No | `paper/supplementary.tex:351-355`; `round7/INSTANCE_ID_AUDIT.csv` | Truncated 16-hex reframed as auxiliary graph fingerprint, key=(experiment,sel,benih). 690/690 key-unique, 690/690 WP/DS 1:1; 29-row digest collision = identical canonical edge sets (legitimate), verified not inferred. |
| R7-04 | REQUIRES_REPO | VERIFIED_CLOSED | No | `round7/PROOF_UNION.csv`; `round7/PROOF_STATUS.csv` | P_all=P_exact∪P_clique=448; P_exact=448, P_clique=184, clique_only=0. 448 exact-study proven (184+32 clique, 232 exhaustive), 2 unresolved (L=23,U=24,nodes=2,000,001), 240 not attempted. All clique certificates inside proven set → 242 unproven consistent with global coverage; no denominator change. |
| R7-05 | CONFIRMED_PDF | VERIFIED_CLOSED | No | `paper/main.tex:829-834` (§46), `:990` (§41), `:504-512` (§43) | §46 → descriptive +2.5/0.0 pp, no formal equivalence test; §41 "kedua" → "ketiga keluarga eksploratif"; §43 main-test = reporting role, no preregistration claim without evidence. Holm values unchanged. |
| R7-06 | REQUIRES_REPO | VERIFIED_CLOSED | No | `round7/REPRODUCE.md`, `round7/COMMAND_LOG.md`; round4 run_a/run_b hashes | RNG/log evidence: PYTHONHASHSEED byte-identical run_a/run_b (SHA `3550612d…`/`9f0d57ca…`); read-only verify vs regeneration (v9 unused) paths documented; v8 manifest diff (19 byte-identical) recorded. |
| R7-07 | CONDITIONAL | CLOSED_EXCEPT_G10 | No | `round7/RELEASE_GATES.md` G9/G10; `round7/RENDER_REPORT.md`, `round7/MONOCHROME_VISUAL_AUDIT.csv` | Pages 11/7, no authoritative venue cap (conditional on author confirming rule). High-res page-by-page QA done, 18 pages B&W. Language: "kedua keluarga sintetis" retained (legitimate), "jalankan"/GC text unchanged (no confirmed inaccuracy — not fabricated). Remaining item = G10 independent audit only. |
| §九-A | CONFIRMED_PDF | VERIFIED_CLOSED | No | `src/plot_figures.py`, `src/visualization.py`, `round7/bw_check.out`, `round7/MONOCHROME_VISUAL_AUDIT.csv` | All plotting palettes removed; WP solid/hollow, DS dashed/filled, six colours→digits 1–6. All 8 figures 0 coloured pixels; all 18 PDF pages 0 coloured pixels; 21 objects recorded. No intentional non-B&W colour. |

**No frozen artefact v1–v8 was modified.** No tabulated statistic changed this round. All 116
claim-verifier needles match (0 mismatches, `round7/CLAIM_LEDGER.csv`). G10 remains
BLOCKED_EVIDENCE (independent reviewer not available in-session); see RELEASE_GATES.md.

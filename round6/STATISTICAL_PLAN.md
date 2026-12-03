# Round-6 Statistical Plan (v8 canonical, unchanged data)

Recomputed in `round6/audit.py` from immutable `results/frozen/v8`; all values PASS. No new frozen snapshot.

## Primary outcomes

- **E1** mean per-graph relative reduction R̄ = 7.1693 % (from `key_numbers.json`).
- **E2** reduction of means = 6.68 % (distinct estimand, reported separately).
- **E3** ratio-of-sums k_WP/k_DS = 1.07 — NOT a reduction.
- Wins/ties/losses = 390/285/15 (sum 690). 7719/12000 = 0.64325 = mean per-graph DSATUR win share over 20 relabellings.
- Runtime: ratio of medians of per-instance 7-repeat medians = 3,09; range 2,92–3,13 by density; one machine, fixed order; not portable.

## Holm families (repository's tested `analysis.holm_family`)

| Family | m | Corrected p-values |
|--------|---|--------------------|
| A by density p∈{0.1,0.3,0.5,0.7} | 4 | all ≤ 8.822e-18, p≤adj≤1 |
| A by size |V|∈{20,40,60,80,100} | 5 | 6.776e-7, 8.718e-13, 6.341e-17, 2.042e-15, 5.977e-18 |
| B by program (exact sign) | 2 | medium/large adj→1.0; small NA (0 informative pairs) |

## Direction and effect

- d = k_DS − k_WP (negative favours DSATUR).
- Sign balance r = (n_WP − n_DS)/(n_WP + n_DS), ties discarded. Medium: 2 DS wins, r = −1. Large: 3 DS wins / 2 WP wins, r = −0.2.
- B Wilcoxon is context-only (0/2/5 informative pairs); exact sign test is the reported test.

## Paired certification contrast (Experiment B, n=90)

- Base proportion certified 86.67 % (78/90); relabelled mean 57.17 %.
- Paired Δ = −29.5 pp, bootstrap 95 % CI [−39.1, −20.4] pp; 32 graphs worsen / 54 unchanged / 4 improve.
- Paired Δ equals difference of means exactly (linearity) — round-5 V8-01 fix preserved.

## Certificate accounting

- Attempted 450, proven 448 (184 clique pre-search + 32 clique post-search + 232 exhaustive infeasibility), unresolved 2 (B/large L=23 U=24 nodes=2000001), not attempted 240. 448+2+240=690. No timeout-based proof.

## Scope

- Non-significant ≠ equivalence. Subgroup analyses are exploratory, corrected within families; pooled B sign test (5W/2L, p=0.453) is descriptive and uncorrected.
- Frozen v8 manifest SHA-256 `3c224ee5a98389acb1b70da74174b655d7352003622c198607b22cf0ec983ea4`; `verify_claims --version v8` exit 0.

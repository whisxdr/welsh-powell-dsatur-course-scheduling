# Round-7 Statistical Plan (V8 canonical; numbers unchanged)

Scope: documents the verified estimands and inference policy used for the V8 frozen dataset.
No number in this plan was recomputed with a different definition this round — the three
runtime estimators are shown only to identify which one produces 3.09 (R7-01).

## Runtime estimator (R7-01)
Source of truth `src/analysis.py:127-128`:
`runtime_ratio_ds_over_wp = frame["ds_time_median_s"].median() / frame["wp_time_median_s"].median()`.
Per instance, 7 repeats → median; then median across instances.

| Estimator | Formula | Value (2 dp) | = 3.09? |
|---|---|---|---|
| T_mean | Σ t_DS / Σ t_WP (ratio of sums of per-instance medians) | 3.12 | no |
| T_median | med(t_DS) / med(t_WP) — **source** | **3.09** | yes |
| T_paired | mean(t_DS / t_WP) | 3.06 | no |
| T_colmean | mean(t_DS)/mean(t_WP) | 3.13 | no |

Frozen `key_numbers.json` `overall_runtime_ratio` = 3.0912. §12 counterexample
WP=[1,2,100], DS=[2,8,100]: mean≈1.068, median 4, paired≈2.333 — only median-of-medians
distinguishes the definitions, confirming the §18 "rasio median dari median" wording.

## Holm families (three, corrected separately)
- A-density: m=4 (p 0.1/0.3/0.5/0.7) — raw 4.4e-18/2.0e-18/5.4e-19/7.9e-18 → Holm 8.8e-18/6.0e-18/2.2e-18/8.8e-18.
- A-size: m=5 (|V| 20/40/60/80/100) — raw 6.8e-7/4.4e-13/1.6e-17/6.8e-16/1.2e-18 → Holm 6.8e-7/8.7e-13/6.3e-17/2.0e-15/6.0e-18.
- B-sign: m=2 (medium/large) — raw 0.500/1.000 → Holm 1.000/1.000; small n=0 → NA.
Method: scipy.stats.wilcoxon(x, y, zero_method="wilcox", alternative="two-sided"), method="auto",
SciPy 1.18.1; ties discarded; n = non-zero pairs. Sign balance r=(n_WP−n_DS)/(n_WP+n_DS),
direction d=k_DS−k_WP (negative = DS better) — not a rank-biserial statistic.

## Inference policy
- Two primary contrasts (colour, time) reported separately, not pooled into one family (§43);
  Holm applied within each subgroup family. No time-stamped preregistration record exists, so
  "primary" denotes reporting role, not preregistration.
- Paired certification contrast Δ=−29.5000 pp, 95% bootstrap CI [−39.1, −20.4] pp (unit=graph,
  10 000 resamples, seed 20240517); 32 down / 54 same / 4 up. Non-significant sign tests are not
  equivalence claims.

## Certificate coverage (R7-04)
P_exact=448/450 (99.56%), P_clique=184, union=448, clique_only=0. 2 unresolved at node cap
(L=23, U=24, nodes=2,000,001); 240 not attempted. 448/690 = 64.93% of full benchmark.

## Provenance
Frozen V8 (`results/frozen/v8/FROZEN_MANIFEST.json`) is canonical; v1–v8 immutable. No new
snapshot created this round; text/figure-only changes do not require V9 (§60).

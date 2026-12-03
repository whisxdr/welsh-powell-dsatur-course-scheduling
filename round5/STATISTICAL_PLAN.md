# Statistical Plan — V8 release

Source of truth: `results/frozen/v8`. All recomputation via the repository's own `src/analysis.py` (`holm_family`) and `round5/phase_a_check.py` / `round5/regression_check.py`. No new frozen version was created: §6 of the release prompt forbids it for reporting-only fixes, and the underlying statistics are unchanged.

## Primary and secondary outcomes

- Primary colour outcome: per-graph relative reduction `R_i = 100·(k_WP,i − k_DS,i)/k_WP,i`. E1 = mean(R_i) = 7.1693 %; E2 = reduction of sums = 6.6780 %; E3 = ratio of sums = 1.0716 (a ratio, not a reduction).
- Primary inference: paired Wilcoxon signed-rank on colours, `scipy.stats.wilcoxon(x, y, zero_method="wilcox", alternative="two-sided")`, method default `auto` (SciPy 1.18.1: `auto`→`exact` when no ties/zeros, PermutationMethod for ≤13, asymptotic otherwise; >50 always asymptotic). Ties discarded via `zero_method="wilcox"`, so `n` = informative pairs, not instance count.
- Experiment B has too few non-zero pairs (0 small / 2 medium / 5 large) for Wilcoxon; inference there uses the exact sign test, with Wilcoxon reported only as context.
- Runtime: ratio of medians DSATUR/WP = 3.09 on one machine, fixed order (WP first), never counterbalanced; not transferable to other hardware.

## Three Holm families (all exploratory)

| Family | m | raw p | Holm-adjusted p |
|--------|---|-------|-----------------|
| A colour by density p=0.1/0.3/0.5/0.7 | 4 | 4.411e-18 / 1.993e-18 / 5.398e-19 / 7.908e-18 | 8.822e-18 / 5.979e-18 / 2.159e-18 / 8.822e-18 |
| A colour by size |V|=20/40/60/80/100 | 5 | 6.776e-7 / 4.359e-13 / 1.585e-17 / 6.806e-16 / 1.195e-18 | 6.776e-7 / 8.718e-13 / 6.341e-17 / 2.042e-15 / 5.977e-18 |
| B exact sign test small/medium/large | 2 | NA / 0.500 / 1.000 | NA / 1.000 / 1.000 |

`p ≤ adjusted ≤ 1` verified for every defined p in `round5/regression_check.out`. NA means no informative pairs; it is not p=1. The all-synthetic pooled sign test (5 vs 2, p=0.453) lies outside these families and is uncorrected/descriptive.

## Paired certification contrast (V8-01)

`P_original = 78/90 = 86.667 %`, `P_random = mean per-graph proportion over 20 relabelings = 57.167 %`, paired `Δ = −29.500 pp`, 95 % graph-bootstrap CI `[−39.111, −20.389] pp` (10 000 resamples, seed 20240517, unit = graph). The two columns of Table I are the same estimand under two conditions, so the difference is exact by linearity. Recomputed in `round4/paired_contrast.py` and re-verified in `round5/regression_check.out` (paired mean = difference of means = −29.5000 pp).

## Headroom decomposition (V8-15)

On the 448 proven instances (360 A, 88 B): true improvement A 15.0652 % + slack 10.9054 % = total 25.9707 %; B 0.4575 % + 0.2222 % = 0.6797 %. True-improvement share 0.580 (A) and 0.673 (B), rounded from full precision; these are not the fraction of instances improved.

## Artifact provenance

`results/frozen/v8/statistics.json` carries the corrected three-family Holm values; `stat_supplement.json["source_snapshot"]` is a stale internal label (`results\frozen\v2`) that names no numeric result and is disclosed as such. `round5/STATISTICAL_PLAN.md` is documentation only; it does not change frozen data.

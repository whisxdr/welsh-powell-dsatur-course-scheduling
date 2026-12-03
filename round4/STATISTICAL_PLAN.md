# STATISTICAL_PLAN.md — Round 4 (V8)

Status of every statistical choice, with the source that fixes it. The leading analysis plan (two primary outcomes, colours and time, pooled over 690 instances) is stated once in `paper/main.tex` §Analisis Statistik and once here; the two statements agree (Q02).

## 1. Primary outcomes (declared before inspection)

- colours: paired colour difference `k_WP − k_DS` over all 690 synthetic instances, plus one real instance reported separately.
- runtime: paired per-instance median of 7 repeated timings, over the same 690 instances.
- Test: two-sided Wilcoxon signed-rank, alpha = 0.05, SciPy 1.18.1, `wilcoxon(x, y, zero_method="wilcox", alternative="two-sided")`, `method="auto"`. Effect: rank-biserial r. CI: percentile bootstrap, 10 000 resamples, unit = graph, seed 20240517.
- Result: colours p = 4.151e-66, r = −0.95, mean per-graph relative reduction 7.1693 %; runtime p = 1.227e-114, r = 1.00, median ratio 3.09 on this machine. The 3.09 is a machine-specific ratio of medians, not an algorithm constant (Q15).

## 2. Method=`auto` resolved (Q14)

Read from the installed SciPy 1.18.1 source: ties or zeros present → if `d.shape[-1] <= 13` use permutation, else asymptotic; no ties/zeros → exact; and independently, if `d.shape[-1] > 50` → asymptotic. `zero_method="wilcox"` drops zero differences, so `n` in the tables is the count of non-zero pairs, not the instance count. This is printed in `paper/main.tex:509-514`.

## 3. Subgroup families and Holm correction (Q01, Q13)

Three separate exploratory families; no family is re-used for a second outcome:

| family | k | tests | raw p | Holm p |
|---|---:|---|---|---|
| by_probability (A, colours) | 4 | 0.1/0.3/0.5/0.7 | 4.41e-18 / 1.99e-18 / 5.40e-19 / 7.91e-18 | 8.82e-18 / 5.98e-18 / 2.16e-18 / 8.82e-18 |
| by_size (A, colours) | 5 | 20/40/60/80/100 | 6.78e-07 / 4.36e-13 / 1.59e-17 / 6.81e-16 / 1.20e-18 | 6.78e-07 / 8.72e-13 / 6.34e-17 / 2.04e-15 / 5.98e-18 |
| by_scenario (B, exact sign test) | 2 | kecil/menengah/besar where usable | 1.0 / 0.5 / undefined | 1.0 / 1.0 / undefined |

Q01: the v7 table printed the B sign-test raw value 0.500 beside a Holm value of 0.472 taken from the *Wilcoxon* family — internally impossible. Fixed at source: `src/analysis.py` now has `holm_family()` (asserts monotonicity `adjusted >= raw`, excludes undefined tests from the family size) and `exact_sign_test()` (returns None for n=0); the B blocks carry `sign_test` (wins, losses, n, p_value, holm_adjusted_p, significant_holm, holm_family="by_scenario_sign", holm_family_size=2), and the B Wilcoxon values are explicitly `holm_adjusted_p=None`, `significant_holm=False`, `holm_family=None` (context only). New tables: `tab_stats.tex` (A by p), `tab_size.tex` (A by size), `tab_statsb.tex` (B sign test), `tab_adjusted.tex` (raw vs Holm for both families). All four are included in both PDFs.

Q13: `by_size` statistics existed in `statistics.json` but were never tabulated; they now appear in Table IV.

## 4. Undefined p-values (Q12, Q13)

n=0 → p is `undefined`, never 1. The B small scenario has n=0 (all 30 pairs tied). B overall sign test is 5 wins / 2 losses, p = 0.453125, uncorrected and descriptive (outside both families). A "tie" in the sensitivity flags is a different event and must not be confused with an undefined p-value (Q25).

## 5. Degenerate bootstrap intervals (Q12)

`tab_tiebreak.tex` prints `[100.00, 100.00]` for small/ascending and small/shuffle_within_semester. This is not a bootstrap failure: all 30 small graphs are certified on every draw, so every resample has mean 1.0. The caption now says so; no wider interval is invented.

## 6. Estimands kept distinct (Q06, Q07, Q20, Q21)

- `h_f = (k_WP − L)/k_WP`, `h = 100 h_f` — the certified *potential* improvement domain (all 690 instances + real case). Intro now uses `h_f`, not `h` (Q07).
- E1 = mean per-graph relative reduction = 7.1693 %; E2 = reduction of means 6.6780 %; E3 = ratio of sums 1.071559 (not a reduction); E5 = ratio of means of certified headroom 0.2420 (A) / 0.2439 (B). Each is named where it is printed.
- Decomposition on the proven subset: A n=360, true 15.0652 / slack 10.9054 / total 25.9707, share 0.5801; B n=88, 0.4575 / 0.2222 / 0.6797, share 0.6731. The shares are ratios of *potentially improvable* space, not proportions of instances that improved (Q21).
- `rho` is a dimensionless ratio of two differences, only defined when k_WP > L; the two summaries (mean per instance 0.2628, aggregate ratio 0.2438 on A) answer different questions and are described as "nisbah penjelasan ruang", not an absorption rate (Q20).

## 7. Frozen-provenance discipline (Q22, Q18)

Read-only verifier `verify_claims.py --version v8` checks 117 claims against 23 frozen v8 artefacts. v8 differs from v7 in exactly four artefacts (`key_numbers.json`, `statistics.json`, `tiebreak_interventions.csv`, `tiebreak_interventions.json`); 19 are byte-identical. v1–v7 remain byte-immutable; `freeze_results.py` refuses to overwrite an existing version. Full command list: `round4/COMMAND_LOG.md`.

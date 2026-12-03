# Statistical estimands, denominators and conventions

Round-3 remediation, issue IDs R05, R06, R07, R08, R09, R10, R14, R24, R26, R27.
Every number below was recomputed in this session from `results/frozen/v7/raw_results.csv`
(690 rows) and the frozen JSON artefacts, with `round3/estimands.py`. Nothing here is
copied from the manuscript; the manuscript is checked against this file, not the reverse.

Run:

```
python round3/estimands.py
```

## 1. Per-graph primitives

| Quantity | Value |
|---|---|
| Instances | 690 (600 A + 90 B) |
| Sum k_WP | 8206 |
| Sum k_DSATUR | 7658 |
| Mean k_WP | 11.892754 |
| Mean k_DSATUR | 11.098551 |
| Bootstrap 95% CI for mean colour difference (graph-level, 10 000 resamples, seed 20240517) | [−0.8623, −0.7261] |

## 2. The six distinct estimators

They are **not** interchangeable, and the manuscript now names each one at the point of
use. Writing `D_i = k_WP,i − k_DS,i`, `R_i = 100·D_i/k_WP,i`, `H_i = k_WP,i − L_i`,
`h_i = 100·H_i/k_WP,i`:

| # | Estimator | Formula | Value | Where it appears |
|---|---|---|---|---|
| E1 | Mean per-graph relative reduction | `mean(R_i)` | **7.1693 %** | abstract, RQ1, conclusion |
| E2 | Reduction of means | `100·ΣD_i / Σk_WP,i` | **6.6780 %** | RQ1 and conclusion, labelled "reduksi rata-rata" |
| E3 | Ratio of sums (not a reduction) | `Σk_WP / Σk_DS` | **1.071559** | RQ1, only to state what E2 is *not* |
| E4 | Mean certified headroom | `mean(h_i)` | A 33.9542 %, B 0.7998 % | Fig. 1, RQ2, §Pensertifikatan |
| E5 | Ratio of percentage means | `mean(R_i) / mean(h_i)` | A 0.2420, B 0.2439 | §"Mengapa keunggulannya menyusut" |
| E6 | Decomposition (proven subset only) | `h_i = 100(k_WP−χ)/k_WP + 100(χ−L)/k_WP` | A 15.0652 + 10.9054 = 25.9707; B 0.4575 + 0.2222 = 0.6797 | Eq. (decomp) |

Notes that the text must respect:

- **E2 is not a ratio.** `Σk_WP/Σk_DS = 1.0716` is a ratio; `6.6780 %` is a percentage
  reduction of a mean. Calling 6.68 % "the ratio k_WP/k_DS" (as an earlier draft did) is
  arithmetically wrong by a factor of ~16.
- **E2 is computed from unrounded rows**, not from the displayed 11.89 and 11.10. The
  displayed means give 6.6780 % as well, so the printed pair is consistent to four
  decimals; the manuscript states this.
- **E4 and E5 are percentages per graph**, not percentage points, and not aggregate ratios.
- **E6's printed parts do not add exactly** because each part is rounded independently:
  15.0652 + 10.9054 = 25.9706 against a printed total of 25.9707, a 0.0001 pp rounding
  residual. The manuscript discloses this explicitly rather than hiding it.
- `h_i = 0` implies `D_i ≤ 0`; `H_i > 0` does **not** imply Welsh–Powell is suboptimal.
- `R_i ≤ h_i` for every valid colouring and every valid lower bound, so `E5 ≤ 1` always.

## 3. Multiplicity: two Holm families, one uncorrected summary

| Family | Members | Test | Raw p | Holm-adjusted p |
|---|---|---|---|---|
| Primary, Experiment A by density | p = 0.1, 0.3, 0.5, 0.7 | Wilcoxon signed-rank, two-sided | 4.4e-18, 2.0e-18, 5.4e-19, 7.9e-18 | **8.822e-18, 5.979e-18, 2.159e-18, 8.822e-18** |
| Secondary, Experiment B testable scenarios | medium (n=2), large (n=5) | exact two-sided sign test | 0.500, 1.000 | **0.4719, 1.000** |
| No family | all-B pooled (5 vs 2) | exact sign test | 0.4531 | not adjusted (descriptive) |

- B/small has **zero** informative pairs, so both the sign test and the rank-biserial
  correlation are **NA**, not 1 and not 0. Table III prints `NA` and the caption defines it.
- `n` in Table III is the count of **informative (non-tied) pairs**, not the cell size:
  A p=0.1 → 83, p=0.3 → 95, p=0.5 → 114, p=0.7 → 106, pooled → 405; B → 0, 2, 5.
- The all-B pooled test is deliberately outside both families; it is reported, uncorrected,
  and labelled descriptive.

## 4. Test configuration actually used

| Item | Value | Source |
|---|---|---|
| Wilcoxon implementation | `scipy.stats.wilcoxon(x, y, zero_method="wilcox", alternative="two-sided")`, `method` left at default `auto` | `src/analysis.py:102-103` |
| SciPy version | 1.18.1 | `results/frozen/v7/environment.json` |
| Zero handling | `zero_method="wilcox"` — zero differences discarded | call above |
| Rank-biserial | computed from the signed ranks of the paired differences | `src/analysis.py` |
| Exact sign test | `p = min{1, 2·Σ_{i≤min(n₊,n₋)} C(n,i) (1/2)^n}`, ties dropped | `paper/main.tex` Eq. (signtest) |
| Bootstrap | percentile, 10 000 resamples, **unit = graph**, `numpy.random.default_rng(20240517)` | `src/analysis.py:39-40, 71-77` |
| Clustered bootstrap (relabelling, tie-break) | 10 000 resamples, unit = graph, seed 20240517 | `src/relabel_certification.py`, `src/tiebreak_interventions.py` |
| α | 0.05 | `paper/main.tex` §Analisis Statistik |

Resampling **graphs**, not the 20 relabellings, is what keeps the intervals honest: the
20 relabellings of one graph share its vertex set, edge set, χ(G) and ω(G), so they are
not independent observations.

## 5. Equivalence: not claimed anywhere

No equivalence margin was pre-specified, so no equivalence test is reported. Failing to
reject a null is reported as "not significant", never as "equivalent". This applies to
B/small (0 informative pairs), to B/medium (n=2) and to B/large (n=5).

## 6. Exact-coverage numbers (R16, G5)

| Quantity | Value | Check |
|---|---|---|
| Attempted | 450 | 20 A cells × 30 + 3 B scenarios × 30 |
| Proven | 448 | 216 clique certificates + 232 exhaustive infeasibility |
| Unresolved | 2 | both B/large, L=23, U=24, node limit 2 000 001 |
| Not attempted | 240 | 690 − 450 |
| Share of attempted | 99.56 % | 448/450 |
| Share of benchmark | 64.93 % | 448/690 |
| Mean gap to optimum, WP | 15.7311 % | proven subset only |
| Mean gap to optimum, DSATUR | 7.0647 % | proven subset only |

Gaps are **never** extrapolated to the 242 instances without a proof; the manuscript says
so in §Verifikasi Optimalitas and in §Keterbatasan.

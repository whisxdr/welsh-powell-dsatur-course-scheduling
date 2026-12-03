# Graph-level statistical table (round 2)

Unit of analysis = graph (690 synthetic; one real case excluded). Exact sign test ignores ties;
p is two-sided; NA when usable pairs = 0. Holm family = the two testable B scenarios only
(small is NA and stays NA). Effect sizes from the frozen `stat_supplement.json`;
p-values recomputed from raw W/T/L as a strict sanity check.

| Population | n graphs | W/T/L | n usable | sign p (recomputed) | Holm p (2 B tests) | r (frozen) |
|---|---:|---:|---:|---:|---:|---:|
| A | 600 | 385/202/13 | 398 | 0.000000 | - | NA |
| small_program | 30 | 0/30/0 | 0 | NA (0 usable) | NA | +0.000 |
| medium_program | 30 | 2/28/0 | 2 | 0.500000 | 1.000 | -1.000 |
| large_program | 30 | 3/25/2 | 5 | 1.000000 | 1.000 | -0.200 |
| B_all | 90 | 5/83/2 | 7 | 0.453125 | - | NA |
| all_synthetic | 690 | 390/285/15 | 405 | 0.000000 | - | NA |

Notes:
- A: 398 usable pairs, DS wins 385, WP wins 13, p=2.655e-96 (frozen).
- B pooled: 5 vs 2, exact sign p=0.453125 (verified by recomputation).
- B medium: 2 vs 0 gives p=0.500; B large: 3 vs 2 gives p=1.000; B small 0 usable -> NA, not p=1.
- Effect r is rank-biserial from the frozen Wilcoxon statistics (statistics.json), not recomputed from W/T/L; NA when the frozen test itself is undefined.
- Frozen exact-sign values agree with recomputation for A, B, all, medium and large.
- All 690 graphs are synthetic; the one real examination graph is not in the inferential pool.
- Dominant paired mean difference CI (bootstrap 10,000, graph unit, seed 20240517): [-0.8623,-0.7261] colors.

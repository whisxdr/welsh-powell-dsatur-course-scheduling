# RELABEL_PROTOCOLS.md — Round 4 (V8)

Scope: Q03 (historical RNG), Q04 (paired distribution-shift contrast), Q05 (two module-level relabelling protocols), Q18 (what is and is not reproducible), Q25 (sensitivity flags). All numbers recomputed from `results/frozen/v8` on 2026-11-29; no frozen snapshot v1–v7 was modified.

## 1. Two distinct protocols, same estimand

P1 (`src/relabel_certification.py`) draws R=20 random permutations of the vertex labels for every graph and records, for each graph, the fraction of the 20 replittings on which Welsh–Powell reaches the *same* clique lower bound L(G) obtained on the original labelling. The reported statistic is the mean over the 90 Experiment-B graphs. This is `relabel_certification.csv` and the "random" column of `tab_relabelcert.tex`.

P2 (`src/tiebreak_interventions.py`, protocol `shuffle_all`) draws 20 permutations per graph with the same seed family and applies them to both algorithms; the table column reports the fraction of graphs whose Welsh–Powell result changes under any relabelling (and, separately, the fraction where DSATUR changes).

The two protocols use the same estimand for the paired contrast (mean per-graph proportion), but **do not share a random stream**. `round4/q05_streams.py`: P1 seed `225734308`, P2 `shuffle_all` seed `1891731129`, different first permutation, **0 of 20** permutations overlap. Without a shared stream the per-graph results differ on 27/90 graphs (max +4, min −5 draws certified out of 20), but both P1 and P2 sum to **1029/1800 certified draws** (=57.17 %), so the equal aggregate is a coincidence of totals, not evidence of identical draws. The equality was earlier misattributed to shared seeding; that explanation is withdrawn (WITHDRAWN_VERIFIED).

## 2. Q03 — the historical `hash(name)` defect, disclosed and corrected

The frozen v7 tiebreak table was produced by a source revision that seeded each protocol's permutation stream with `hash(name) & 0xFFFF`. CPython salts string hashes per process, so the exact v7 cell values cannot be reproduced from any fixed source state: three separate processes produced `hash('shuffle_all') & 0xFFFF` = 51674, 65019, 60538. `src/tiebreak_interventions.py` now uses a documented constant map `PROTOCOL_STREAM={"shuffle_within_semester":1,"shuffle_blocks":2,"shuffle_all":3}` inside `instance_seed(DRAW_SEED, graph_seed, PROTOCOL_STREAM[name])`. Verified: `PYTHONHASHSEED=1` and `=2` runs (`round4/rerun_tiebreak.py`) produce byte-identical `tiebreak_interventions.csv` (sha `3550612d643be318`) and `.json` (sha `9f0d57ca3408c26f`).

Corrected v8 cells vs frozen v7 (difference in percentage points; bootstrap unit is the graph, 10 000 resamples, seed 20240517):

| blok | protokol | v7 | v8 | Δ (pp) | v7 95 % CI |
|---|---|---:|---:|---:|---|
| kecil | shuffle_blocks | 51.2 | 52.3 | +1.2 | [47.8, 54.5] |
| kecil | shuffle_all | 8.2 | 8.8 | +0.7 | [5.5, 11.2] |
| besar | shuffle_all | 81.8 | 79.2 | −1.5 | [67.3, 93.7] |
| semua | shuffle_all | 57.2 | 57.1 | −0.1 | [47.8, 66.6] |

Ascending and descending cells are identical in v7 and v8 (deterministic order). Largest absolute cell shift is 1.5 pp; every v8 aggregate lies inside the frozen v7 CI. Substantive reading survives, but the exact v7 cells are **not reproducible** and are superseded by v8. Frozen v7 remains byte-immutable; the discrepancy is disclosed in `paper/supplementary.tex` and `round4/ROUND4_CLOSURE.md`.

## 3. Q04 — the paired distribution-shift contrast

The two columns of `tab_relabelcert.tex` are different estimands (base P0 = fraction of the 90 graphs whose original labelling certifies; random PR = mean per-graph fraction over 20 relabellings), so subtracting the *marginal* percentages without pairing would be invalid. The **paired** contrast is well defined and is now reported: Δ = PR − P0 over the same 90 graphs. Recomputed from `results/frozen/v8/relabel_certification.csv` with `round4/paired_contrast.py`:

| kuantitas | nilai |
|---|---|
| P0, original labelling | 78/90 = 86.6667 % |
| PR, mean per-graph over 20 relabellings | 57.1667 % |
| Paired Δ = mean(PR_i − P0_i) | −29.5000 pp |
| Graph-level paired bootstrap 95 % CI (10 000 resamples, seed 20240517) | [−39.1111, −20.3889] pp |
| Graphs worse / unchanged / better under relabelling | 32 / 54 / 4 |
| Graphs never certified under any of the 20 draws | 13 |
| Graphs certified under all 20 draws | 46 |
| Graphs with at least one failed draw | 44 |

Mean-of-means equals the pooled proportion exactly (57.1666667 % both ways). The earlier claim that the two columns "must not be read as a directly comparable percentage-point difference" is withdrawn (WITHDRAWN_VERIFIED): that is true of unpaired marginals but false of the paired contrast, which is now printed in `paper/main.tex` (abstract and §RQ4) with its CI.

## 4. Q25 — sensitivity flags count tie→win transitions

`relabel_robustness.csv` records, for each graph, the outcome for each of 20 relabellings. Flag `changed_for_at_least_one_relabelling` includes a transition from tie to DSATUR win (and vice versa). Counts: 52/90 graphs never DSATUR win, 6/90 always, 87/90 never Welsh–Powell win, 1/90 always, 49/90 never vary. These flags are a sensitivity diagnostic, not a continue/discontinue rule; they are labelled as such in `paper/main.tex` and `paper/supplementary.tex`.

## 5. Evidence locators

- `round4/q05_streams.py`, `round4/q05_counts.py`, `round4/q05_compare.py` + `.out` — module stream comparison and per-graph draw counts.
- `round4/rerun_tiebreak.py`, `round4/run_a/`, `round4/run_b/`, `round4/compare_v7.py` + `.out` — deterministic rerun and v7-vs-v8 cell table.
- `round4/paired_contrast.py` + `.out` — P0, PR, Δ, bootstrap CI, per-graph transitions.
- `results/frozen/v8/FROZEN_MANIFEST.json` — hashes of both tiebreak artefacts and both relabel files.

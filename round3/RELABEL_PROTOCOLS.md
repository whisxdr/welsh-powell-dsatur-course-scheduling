# Relabelling and intervention protocols: maps, streams, denominators

Round-3 remediation, issue IDs R12, R13, R14, R19, R23, R28 (phases D1, D2; gates G4, G5).
Everything below was read or executed in this session from the source tree and
`results/frozen/v7`; nothing is reconstructed from the manuscript prose.

## 1. Two different experiments, two different questions

| | P1 — relabelling robustness | P2 — tie-break intervention |
|---|---|---|
| Module | `src/relabel_robustness.py` | `src/tiebreak_interventions.py` |
| Question | Does the *winner* survive a renaming of the vertices? | Does a *deliberate reordering* of the tie-break priority change the colour count? |
| Perturbation | random permutation of vertex labels | deterministic order (ascending/descending) or random permutation of the priority key |
| Repeats | `DEFAULT_RELABELINGS = 20` | `DEFAULT_DRAWS = 20` per randomised protocol |
| Denominator | 90 graphs (Experiment B) / 600 (A, `--include-a`) | 90 graphs (Experiment B) |
| Headline | 42.2 % of graphs change the Welsh–Powell count, 1.1 % change DSATUR | 57.2 % of graphs change the winner under at least one relabelling |
| Seed | `RELABEL_SEED = 20240517` | `DRAW_SEED = 20240517` |

The two headline rates (42.2 % and 57.2 %) coincide numerically with the *DSATUR win
share under relabelling* (64.3 %) and the *tie-break flip share* (57.2 %) only because they
are different estimands that happen to land near each other. They are **not** the same
number and must never be substituted for one another.

## 2. Permutation maps

`src/relabel_robustness.py:113` `random_permutation(n, rng)` draws a uniform permutation of
`0..n-1` with `rng.shuffle`; `n == 0` yields the empty permutation, `n == 1` the identity.
`src/relabel_robustness.py:125` `relabel_graph(graph, perm)` rebuilds the graph with vertex
`perm[i]` mapped to `i` and raises `ValueError("perm must be a permutation of 0 .. n-1")`
if `perm` is not a bijection. Both properties that matter are therefore enforced by the
code, not asserted by the prose:

- **bijection** — `random_permutation` returns a shuffle of `range(n)`, and `relabel_graph`
  rejects anything else;
- **structure preservation** — the rebuild copies the edge set through the inverse map, so
  `n`, `m`, the degree multiset and the component count are invariant. A colouring obtained
  on the relabelled graph is mapped back through the same inverse before being recorded, so
  every recorded colour count is a valid colouring of the *original* graph.

## 3. Random streams — and the defect found this round

Both modules seed from the repository helper, not from Python's `hash()`:

```
src/relabel_robustness.py:244   rng = random.Random(instance_seed(relabel_seed, seed))
src/relabel_certification.py:106 rng = random.Random(instance_seed(relabel_seed, instance_seed_value))
```

Because both take the *instance's own generator seed* as the key (and both call the same
`random_permutation`), the permutation streams are **byte-identical** across the two
modules. Verified this round by `round3/perm_stream.py`:

```
instance seeds: [1848569321, 924003312, 1513419208, 212429893, 154597172, 1447009635]
1848569321 identical streams: True first perm head: [12, 20, 2, 11, 17, 18]
924003312 identical streams: True first perm head: [17, 7, 16, 3, 6, 18]
different instance seeds differ: True
```

So the agreement between the two modules is a consequence of a shared stream, not a
coincidence — and that is exactly the row-level equality evidence R13 asks for.

**Defect (fixed this round).** `src/tiebreak_interventions.py` used
`random.Random(instance_seed(DRAW_SEED, graph_seed, hash(name) & 0xFFFF))`. CPython salts
`hash()` per process, so the frozen v7 tie-break cells were **not** reproducible from
source: three separate interpreter runs of `python -c "print(hash('shuffle_all') & 0xFFFF)"`
returned 51674, 65019 and 60538. This violated R13 and gate G4.

Fix: an explicit, documented constant map now replaces the hash,

```
PROTOCOL_STREAM = {"shuffle_within_semester": 1, "shuffle_blocks": 2, "shuffle_all": 3}
rng = random.Random(instance_seed(DRAW_SEED, graph_seed, PROTOCOL_STREAM[name]))
```

Determinism verified across hash seeds: with `PYTHONHASHSEED=1` and `PYTHONHASHSEED=2`,
`shuffle_all(9, [0,0,0,1,1,1,2,2,2])` produced the identical stream seed `244301423` and the
identical order `[7, 8, 6, 3, 4, 2, 0, 1, 5]`. `tests/test_tiebreak_interventions.py`
(11 tests) passes. The supplementary text now documents the construction: "Aliran acak tiap
protokol dibenihkan dari `instance_seed(20240517, benih_graf, id_protokol)` dengan
`id_protokol` ∈ {1, 2, 3} … ketiga id itu konstanta eksplisit, bukan nilai `hash()` Python
yang bergantung pada proses."

## 4. What the corrected rerun changed, and why v7 is kept

The corrected module was rerun into `round3/scratch/` (never over v7):

```
python src/tiebreak_interventions.py --results round3\scratch
```

Comparison over all 20 cells (`round3/tiebreak_compare.py`):

| Protocol | Largest shift | Direction |
|---|---|---|
| ascending | 0.0 pp | identical by construction (deterministic order) |
| descending | 0.0 pp | identical by construction |
| shuffle_within_semester | 0.2 pp | −0.2 … 0.0 |
| shuffle_blocks | 1.2 pp | +0.3 … +1.2 |
| shuffle_all | 1.5 pp | +0.7 (small), −1.5 (large), −0.1 (total) |
| **Aggregate** | 57.2 % → **57.1 %** | — |

Every rerun value falls inside the frozen cell's 95 % graph-bootstrap CI. Disposition:
the frozen v7 artefact is **kept immutable** (Phase E1 forbids rewriting a snapshot), the
defect is recorded here and in the report, and the substantive reading — roughly 57 % of
graphs are tie-break sensitive — is unchanged. Re-freezing would be a v8 operation, which
this round does not perform.

## 5. Denominators and counting conventions

`results/frozen/v7/relabel_robustness.json` (`configuration`): `experiment_b_relabelings`
20, `permutation_seed` 20240517, `instances` 90, `timer` "no-op (colour counts only)",
`baseline_reproduction` "matches results/frozen/v2/raw_results.csv", wall clock 10.84 s.

Per-block shares (`by_block`), all over 30 graphs each:

| Block | WP count varied | DSATUR count varied | Winner flipped | Flipped, relabel-only |
|---|---|---|---|---|
| large_program | 16.67 % | 0.00 % | 16.67 % | 16.67 % |
| medium_program | 10.00 % | 3.33 % | 13.33 % | 13.33 % |
| small_program | 100.00 % | 0.00 % | 100.00 % | 83.33 % |
| **overall (90)** | **42.22 %** | **1.11 %** | **43.33 %** | **37.78 %** |

- "winner flipped" includes the comparison against the original labelling; "relabel-only"
  excludes it. 43.33 % − 37.78 % = 5.56 % = 5/90 is the count of graphs that flip *only*
  when the original run is admitted — that is the arithmetic behind the manuscript's
  "39/90 (43.3 %) including the original vs 34/90 (37.8 %) relabel-only".
- `mean_wp_span` 0.756, `max_wp_span` 3; `mean_ds_span` 0.011, `max_ds_span` 1 — i.e. the
  instability is overwhelmingly on the Welsh–Powell side.
- The 30/30 figure in the manuscript refers to the small-program block, where **every** graph
  changes its Welsh–Powell count under relabelling. It is verified per graph from
  `results/frozen/v7/relabel_robustness.csv`, not from the aggregate.

## 6. The certification column is a different estimand

`results/frozen/v7/relabel_certification.json` (`configuration`): `relabelings_a` 20,
`relabelings_b` 20, `permutation_seed` 20240517, `bootstrap_resamples` 10 000,
`bootstrap_seed` 20240517, `unit_of_analysis` "graph".

| Block | certified, base | certified, relabelled |
|---|---|---|
| A n20_p0.1 | 66.67 % | 76.17 % |
| A n20_p0.3 | 53.33 % | 48.33 % |
| B large_program | 80.00 % | 80.00 % |
| B medium_program | 80.00 % | 82.50 % |
| B small_program | **100.00 %** | **9.00 %** |

The small-program row is the one that matters and the one an earlier draft got wrong by
subtracting the two columns. "Certified on the base labelling" is the proportion of graphs
whose headroom closes on one particular labelling; "certified under relabelling" is the mean
per-graph proportion of the 20 relabellings on which it closes. A graph can be certified on
the base labelling and on almost none of its relabellings — small programs are exactly that
case, because their headroom is 0 on the base labelling and opens up (mean 15.82 pp) as soon
as the labels move. The table caption in `paper/tables/tab_relabelcert.tex` now states this
and forbids subtracting the columns.

## 7. Invariance of L under each protocol — what actually holds

The clique lower bound `L` is computed from the graph structure only, and every protocol in
both modules preserves `n`, `m` and the edge set up to renaming. Therefore `L` is invariant
under **P1 and P2 alike**, not only under P1. The claim in the manuscript is limited to what
the frozen artefacts show: `certified_base_rate` and `certified_relabelled_rate` differ
because the *colouring* moves, never because `L` moves.

## 8. What this evidence does not support

- It does not establish seed stability. A single permutation seed (20240517) is used. A
  seven-seed sweep over 33–37 graphs was run earlier but is **not frozen** and is not cited
  as evidence in the manuscript.
- It does not license causal language. "Tie-break sensitivity" is a description of the
  observed reordering effect on these 90 instances, not a claim that tie-breaking *causes*
  the gap in general.
- The 30-graph blocks are small. Percentages in the tables are reported to one decimal with
  graph-level bootstrap intervals precisely so that the reader does not read 80.0 % as a
  precise population value.

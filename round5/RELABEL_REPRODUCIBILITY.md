# Relabel / Intervention Reproducibility — V8 release

## Deterministic intervention streams (V8-06 / G4)

`src/tiebreak_interventions.py` previously seeded each protocol's permutation stream with `hash(name)`, which is salted per process and therefore unreproducible. It now uses the explicit constant map `PROTOCOL_STREAM = {"shuffle_within_semester":1, "shuffle_blocks":2, "shuffle_all":3}` inside `instance_seed(DRAW_SEED, graph_seed, id)`.

Verification: `round4/rerun_tiebreak.py` ran the module twice in separate processes with `PYTHONHASHSEED=1` and `PYTHONHASHSEED=2`; outputs are byte-identical — `round4/run_a/tiebreak_interventions.{csv,json}` vs `round4/run_b/…` (CSV SHA `3550612d643be318…`, both `True`). The frozen v8 tiebreak artefacts use these deterministic values.

Frozen v7 → v8 cell shifts (max |Δ| = 1.5 pp, all within the frozen 95 % graph-bootstrap CI): `shuffle_all` on small 8.17→8.83 %, `shuffle_blocks` on small 51.17→52.33 %, aggregate `shuffle_all` 57.17→57.11 %. The manuscript's v8 tiebreak table (`tab:tiebreak`) and the 8.8 %/52.3 % text come from v8, not v7.

## Relabelling modules are distinct streams (V8-05)

`round4/q05_streams.py`: `relabel_certification` seed `225734308` vs `tiebreak shuffle` seed `1891731129`; first permutations differ; `streams identical = False`; permutation-set overlap `0 of 20`. `round4/q05_counts.py`: both modules sum to 1029/1800 certified draws, but 27/90 graphs differ per graph (max +4, min −5) — the equal aggregate is coincidental, not a shared stream. Neither is a bug; both estimate the same estimand (mean per-graph certification rate over 20 relabelings) by different draws.

## Paired contrast (V8-01)

Per graph, `certified_base ∈ {True, False}` and `certified_relabelled_share ∈ [0,1]` from `results/frozen/v8/relabel_certification.csv` (90 rows). `P_original = 78/90 = 86.667 %`, `P_random = 57.167 %`, paired `Δ = −29.500 pp`, bootstrap CI `[−39.111, −20.389] pp` (`round4/paired_contrast.py`). The two Table I columns are the same estimand under two conditions, so the subtraction is valid by linearity; the earlier prohibition was withdrawn.

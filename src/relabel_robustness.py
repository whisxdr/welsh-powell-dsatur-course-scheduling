"""Label-permutation robustness of the two coloring heuristics.

Motivation
----------
Both heuristics are deterministic, but both break ties by smallest vertex
identifier: Welsh--Powell sorts by ``(-degree, vertex)`` and DSATUR selects by
``(-saturation, -degree, vertex)``.  The identifier is an artefact of how the
instance happens to be written down, not a property of the graph.  A graph and
any relabelling of it are isomorphic and therefore have the same chromatic
number, yet a greedy heuristic may return a different number of colours for the
two labellings.

This module measures that dependence directly.  For every instance it draws
``R`` random permutations of the vertex labels, rebuilds the graph under each
permutation, reruns both heuristics, and records the distribution of colour
counts.  A heuristic whose colour count is constant across relabellings is
label-invariant on that instance; a heuristic whose count varies has a result
that is partly an artefact of the input encoding.

Scope
-----
The default scope is Experiment B (the 90 structured enrolment graphs), because
that is where the study's claims are made and where the frozen counts are
available for the faithfulness check.  ``--include-a`` adds the 600
Erdős--Rényi instances of Experiment A.  Experiment A defaults to a smaller
number of relabelings (``--a-relabelings``, default 5) purely for runtime: it
has 600 graphs, and although it turns out to be *more* label-sensitive per graph
than Experiment B, five draws already expose the effect there.  Raising it is
allowed and only costs runtime.

Reproducibility
---------------
The permutation stream for each instance is seeded from :data:`RELABEL_SEED`
combined with that instance's own generator seed via the repository's
``instance_seed`` helper.  Keying on the instance seed rather than on a position
in the run means a B-only run and a B+A run agree exactly on every Experiment B
graph.  The same inputs always produce byte-identical output (apart from the
recorded wall-clock time).  The seed is fixed and documented; it is **not**
chosen to make any headline number match a target.

Faithfulness check
------------------
Before writing anything, the as-labelled (identity) run on Experiment B is
compared against the frozen snapshot ``results/frozen/v2/raw_results.csv``.
Those counts are a fixed fact about the benchmark, so a mismatch means the
instance reconstruction in this module is wrong, and the script aborts rather
than publishing numbers derived from the wrong graphs.

    python src/relabel_robustness.py                     # Experiment B, R=20
    python src/relabel_robustness.py --include-a         # add Experiment A
    python src/relabel_robustness.py --relabelings 50    # more relabelings

Writes ``results/relabel_robustness.csv`` (one row per instance) and
``results/relabel_robustness.json`` (summary by block and overall).  Nothing is
written under ``results/frozen/``.
"""

from __future__ import annotations

import argparse
import json
import random
import statistics
import time
from collections.abc import Sequence
from pathlib import Path

import pandas as pd

from dsatur import dsatur
from enrollment_generator import REPETITIONS_PER_SCENARIO, SCENARIOS, generate_enrollment_instance
from graph_generator import erdos_renyi, experiment_a_configs, instance_seed
from graph_model import ConflictGraph
from welsh_powell import welsh_powell

#: Relabelings per Experiment B graph.  Twenty is enough to see the spread
#: without dominating runtime (the full B run takes about ten seconds).
DEFAULT_RELABELINGS = 20

#: Relabelings per Experiment A graph when ``--include-a`` is given.  Experiment
#: A has 600 graphs, and its Erdős--Rényi instances are much more label-sensitive
#: than the structured ones, so a smaller default keeps the full run near half a
#: minute.  Raise it with ``--a-relabelings`` if a tighter estimate is wanted.
DEFAULT_A_RELABELINGS = 5

#: Fixed seed for the permutation stream.  Matches the bootstrap seed already
#: documented in ``analysis.py``; any fixed value would do.
RELABEL_SEED = 20240517

#: Upper bounds, so a typo cannot start an effectively unbounded run.
MAX_RELABELINGS = 10_000
MAX_A_RELABELINGS = 10_000

#: As-labelled Experiment B counts from ``results/frozen/v2/raw_results.csv``.
#: These are a fixed property of the frozen benchmark, not a target to tune to.
B_EXPECTED_DS_WINS = 5
B_EXPECTED_TIES = 83
B_EXPECTED_WP_WINS = 2
B_EXPECTED_MEAN_WP = 14.48
B_EXPECTED_MEAN_DS = 14.44

WIN_TIE_LOSS_MODES = ("baseline", "best_of_r", "worst_of_r")


def _untimed() -> float:
    """Timer stub: this study counts colours, so timing overhead is unwanted."""
    return 0.0


# ----------------------------------------------------------------------
# Relabelling
# ----------------------------------------------------------------------
def random_permutation(n: int, rng: random.Random) -> list[int]:
    """Return ``perm`` with ``perm[old_vertex] = new_vertex``.

    ``perm`` is a shuffled copy of ``range(n)``, so it is a bijection on
    ``0 .. n-1``.  ``n == 0`` yields the empty permutation and ``n == 1`` the
    trivial one.
    """
    perm = list(range(n))
    rng.shuffle(perm)
    return perm


def relabel_graph(graph: ConflictGraph, perm: Sequence[int]) -> ConflictGraph:
    """Rebuild ``graph`` with vertex ``u`` renamed to ``perm[u]``.

    The result is isomorphic to ``graph``: same vertex count, same edge count,
    same degree multiset.  Raises :class:`ValueError` if ``perm`` is not a
    permutation of ``0 .. n-1``.
    """
    if len(perm) != graph.n:
        raise ValueError(f"perm has length {len(perm)}, expected {graph.n}")
    if sorted(perm) != list(range(graph.n)):
        raise ValueError("perm must be a permutation of 0 .. n-1")
    return ConflictGraph.from_edges(graph.n, [(perm[u], perm[v]) for u, v in graph.edges()])


# ----------------------------------------------------------------------
# Per-instance measurement
# ----------------------------------------------------------------------
def winner_sign(k_wp: int, k_ds: int) -> int:
    """Sign of ``k_DS - k_WP``: ``-1`` WP better, ``0`` tie, ``+1`` DS better."""
    return (k_ds > k_wp) - (k_ds < k_wp)


def spread(values: Sequence[int]) -> tuple[float, float, float, float]:
    """Return ``(min, max, mean, population_sd)``; ``nan`` for an empty sample.

    The population standard deviation is used rather than the sample one so
    that a single relabeling has a defined spread of ``0.0`` instead of being
    undefined.
    """
    if not values:
        nan = float("nan")
        return (nan, nan, nan, nan)
    return (
        float(min(values)),
        float(max(values)),
        float(statistics.fmean(values)),
        float(statistics.pstdev(values)),
    )


def build_record(
    *,
    experiment: str,
    block: str,
    n: int,
    p: float,
    seed: int,
    k_wp_base: int,
    k_ds_base: int,
    wp_counts: Sequence[int],
    ds_counts: Sequence[int],
) -> dict[str, object]:
    """Assemble one per-instance record from the relabeling colour counts.

    ``wp_counts`` and ``ds_counts`` are the colour counts observed on the ``R``
    random relabelings, in the same order; they exclude the as-labelled run.
    """
    wp_min, wp_max, wp_mean, wp_sd = spread(wp_counts)
    ds_min, ds_max, ds_mean, ds_sd = spread(ds_counts)
    signs = {winner_sign(wp, ds) for wp, ds in zip(wp_counts, ds_counts, strict=True)}
    # Two defensible definitions of "the comparison reversed", reported side by
    # side because they answer different questions and differ in stability:
    #   relabel_only     - does the sign vary among the R relabellings alone?
    #                      Seed-dependent: a graph where exactly one draw crosses
    #                      zero flips or not depending on the permutation stream.
    #   including_baseline - does the sign vary once the as-labelled run is
    #                      included? This is the claim the manuscript makes, and
    #                      it is stable across permutation seeds because the
    #                      baseline is fixed rather than resampled.
    signs_with_baseline = signs | {winner_sign(k_wp_base, k_ds_base)}
    # With no relabelings there is no sample to take a min/max over, so the only
    # observation left is the as-labelled run itself.
    wp_best = k_wp_base if not wp_counts else wp_min
    wp_worst = k_wp_base if not wp_counts else wp_max
    return {
        "experiment": experiment,
        "block": block,
        "n": n,
        "p": p,
        "seed": seed,
        "k_wp_base": k_wp_base,
        "k_ds_base": k_ds_base,
        "k_wp_min": wp_min,
        "k_wp_max": wp_max,
        "k_wp_mean": wp_mean,
        "k_wp_sd": wp_sd,
        "k_ds_min": ds_min,
        "k_ds_max": ds_max,
        "k_ds_mean": ds_mean,
        "k_ds_sd": ds_sd,
        "wp_span": wp_max - wp_min,
        "ds_span": ds_max - ds_min,
        "wp_varied": bool(wp_max > wp_min),
        "ds_varied": bool(ds_max > ds_min),
        "winner_flip": len(signs_with_baseline) > 1,
        "winner_flip_relabel_only": len(signs) > 1,
        "k_wp_best": wp_best,
        "k_wp_worst": wp_worst,
        "relabelings": len(wp_counts),
    }


def analyse_instance(
    graph: ConflictGraph,
    *,
    experiment: str,
    block: str,
    p: float,
    seed: int,
    relabelings: int,
    relabel_seed: int,
) -> dict[str, object]:
    """Run both heuristics on the graph and on ``relabelings`` relabellings."""
    wp_base = welsh_powell(graph, _untimed).num_colors
    ds_base = dsatur(graph, _untimed).num_colors

    # Key the permutation stream on the instance's own generator seed, so the
    # draws for a graph do not depend on which other graphs are in the run
    # (a B-only run and a B+A run must agree on every Experiment B graph).
    rng = random.Random(instance_seed(relabel_seed, seed))
    wp_counts: list[int] = []
    ds_counts: list[int] = []
    for _ in range(relabelings):
        perm = random_permutation(graph.n, rng)
        relabeled = relabel_graph(graph, perm)
        wp_counts.append(welsh_powell(relabeled, _untimed).num_colors)
        ds_counts.append(dsatur(relabeled, _untimed).num_colors)

    return build_record(
        experiment=experiment,
        block=block,
        n=graph.n,
        p=p,
        seed=seed,
        k_wp_base=wp_base,
        k_ds_base=ds_base,
        wp_counts=wp_counts,
        ds_counts=ds_counts,
    )


# ----------------------------------------------------------------------
# Instance enumeration
# ----------------------------------------------------------------------
def experiment_b_instances() -> list[dict[str, object]]:
    """The 90 structured enrolment graphs, in generator order."""
    items: list[dict[str, object]] = []
    for scenario_index, scenario in enumerate(SCENARIOS):
        for rep in range(REPETITIONS_PER_SCENARIO):
            seed = instance_seed(7_000_000 + scenario_index, scenario.n_courses, rep)
            instance = generate_enrollment_instance(scenario, seed)
            items.append(
                {
                    "experiment": "B",
                    "block": scenario.name,
                    "p": float("nan"),
                    "seed": seed,
                    "graph": instance.graph,
                }
            )
    return items


def experiment_a_instances() -> list[dict[str, object]]:
    """The 600 Erdős--Rényi graphs, in generator order."""
    items: list[dict[str, object]] = []
    for config in experiment_a_configs():
        for rep in range(config.repetitions):
            seed = instance_seed(config.n, int(round(config.p * 1000)), rep)
            items.append(
                {
                    "experiment": "A",
                    "block": config.label,
                    "p": config.p,
                    "seed": seed,
                    "graph": erdos_renyi(config.n, config.p, seed),
                }
            )
    return items


# ----------------------------------------------------------------------
# Aggregation
# ----------------------------------------------------------------------
def win_tie_loss(records: pd.DataFrame, mode: str) -> dict[str, int]:
    """Count DSATUR wins / ties / WP wins under one comparison rule.

    ``baseline``  compares the as-labelled runs.
    ``best_of_r`` compares the best (smallest) WP count over the relabelings
                  against the as-labelled DSATUR count.
    ``worst_of_r`` compares the worst (largest) WP count against the same
                  as-labelled DSATUR baseline.
    """
    if mode == "baseline":
        wp = records["k_wp_base"]
    elif mode == "best_of_r":
        wp = records["k_wp_best"]
    elif mode == "worst_of_r":
        wp = records["k_wp_worst"]
    else:
        raise ValueError(f"unknown mode {mode!r}; expected one of {WIN_TIE_LOSS_MODES}")
    ds = records["k_ds_base"]
    return {
        "dsatur_wins": int((ds < wp).sum()),
        "ties": int((ds == wp).sum()),
        "wp_wins": int((ds > wp).sum()),
    }


def _mean_or_none(series: pd.Series) -> float | None:
    """Mean rounded to four places, or ``None`` when the sample is empty/NaN.

    A ``None`` (rather than ``NaN``) keeps the JSON valid and makes the
    degenerate ``R = 0`` case explicit instead of emitting an unparsable token.
    """
    value = series.mean()
    return None if pd.isna(value) else round(float(value), 4)


def _max_or_none(series: pd.Series) -> int | None:
    """Maximum as an int, or ``None`` when the sample is empty/NaN."""
    value = series.max()
    return None if pd.isna(value) else int(value)


def block_summary(records: pd.DataFrame) -> dict[str, object]:
    """Summarise one group of per-instance records."""
    # Records produced before the second flip definition existed lack the
    # column; fall back to the original definition so old frames still summarise.
    relabel_only = records.get("winner_flip_relabel_only", records["winner_flip"])
    return {
        "instances": int(len(records)),
        "wp_varied_share": round(float(records["wp_varied"].mean()), 4),
        "ds_varied_share": round(float(records["ds_varied"].mean()), 4),
        "winner_flip_share": round(float(records["winner_flip"].mean()), 4),
        "winner_flip_share_relabel_only": round(float(relabel_only.mean()), 4),
        "mean_wp_span": _mean_or_none(records["wp_span"]),
        "mean_ds_span": _mean_or_none(records["ds_span"]),
        "max_wp_span": _max_or_none(records["wp_span"]),
        "max_ds_span": _max_or_none(records["ds_span"]),
        "mean_k_wp": _mean_or_none(records["k_wp_mean"]),
        "mean_k_ds": _mean_or_none(records["k_ds_mean"]),
        "mean_k_wp_base": round(float(records["k_wp_base"].mean()), 4),
        "mean_k_ds_base": round(float(records["k_ds_base"].mean()), 4),
        "win_tie_loss": {mode: win_tie_loss(records, mode) for mode in WIN_TIE_LOSS_MODES},
    }


def summarise(frame: pd.DataFrame) -> dict[str, object]:
    """Aggregate by ``(experiment, block)`` and overall."""
    by_block: list[dict[str, object]] = []
    for (experiment, block), group in frame.groupby(["experiment", "block"], dropna=False):
        summary = block_summary(group)
        summary["experiment"] = experiment
        summary["block"] = block
        by_block.append(summary)
    return {"overall": block_summary(frame), "by_block": by_block}


# ----------------------------------------------------------------------
# Faithfulness check
# ----------------------------------------------------------------------
def verify_baseline(frame: pd.DataFrame) -> None:
    """Abort unless the as-labelled Experiment B run reproduces the frozen counts."""
    experiment_b = frame[frame["experiment"] == "B"]
    if experiment_b.empty:
        return
    counts = win_tie_loss(experiment_b, "baseline")
    mean_wp = round(float(experiment_b["k_wp_base"].mean()), 2)
    mean_ds = round(float(experiment_b["k_ds_base"].mean()), 2)
    observed = (
        counts["dsatur_wins"],
        counts["ties"],
        counts["wp_wins"],
        mean_wp,
        mean_ds,
    )
    expected = (
        B_EXPECTED_DS_WINS,
        B_EXPECTED_TIES,
        B_EXPECTED_WP_WINS,
        B_EXPECTED_MEAN_WP,
        B_EXPECTED_MEAN_DS,
    )
    if observed != expected:
        raise RuntimeError(
            "as-labelled Experiment B reproduction failed: "
            f"got (ds_wins, ties, wp_wins, mean_wp, mean_ds) = {observed}, "
            f"expected {expected}. The instance reconstruction is not faithful to "
            "results/frozen/v2/raw_results.csv; refusing to write results."
        )


# ----------------------------------------------------------------------
# Reporting
# ----------------------------------------------------------------------
def summary_table(summary: dict[str, object]) -> pd.DataFrame:
    """Flatten the block summaries into a printable table."""
    rows: list[dict[str, object]] = []
    blocks = [*summary["by_block"], {**summary["overall"], "experiment": "all", "block": "all"}]
    for block in blocks:
        row = {
            "experiment": block["experiment"],
            "block": block["block"],
            "instances": block["instances"],
            "wp_varied": block["wp_varied_share"],
            "ds_varied": block["ds_varied_share"],
            "flip": block["winner_flip_share"],
            "wp_span": block["mean_wp_span"],
            "ds_span": block["mean_ds_span"],
        }
        for mode in WIN_TIE_LOSS_MODES:
            counts = block["win_tie_loss"][mode]
            row[f"{mode}_ds"] = counts["dsatur_wins"]
            row[f"{mode}_tie"] = counts["ties"]
            row[f"{mode}_wp"] = counts["wp_wins"]
        rows.append(row)
    return pd.DataFrame(rows)


# ----------------------------------------------------------------------
# Entry point
# ----------------------------------------------------------------------
def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--outdir", type=Path, default=Path("results"))
    parser.add_argument(
        "--relabelings",
        type=int,
        default=DEFAULT_RELABELINGS,
        help=f"relabelings per Experiment B graph (default {DEFAULT_RELABELINGS})",
    )
    parser.add_argument(
        "--include-a",
        action="store_true",
        help="also run Experiment A (600 graphs)",
    )
    parser.add_argument(
        "--a-relabelings",
        type=int,
        default=DEFAULT_A_RELABELINGS,
        help=(
            "relabelings per Experiment A graph when --include-a is given "
            f"(default {DEFAULT_A_RELABELINGS}; A has 600 graphs, so this is "
            "smaller than the Experiment B default)"
        ),
    )
    parser.add_argument(
        "--seed",
        type=int,
        default=RELABEL_SEED,
        help=f"permutation seed (default {RELABEL_SEED})",
    )
    args = parser.parse_args(argv)

    if not 0 <= args.relabelings <= MAX_RELABELINGS:
        parser.error(f"--relabelings must lie in [0, {MAX_RELABELINGS}]")
    if not 0 <= args.a_relabelings <= MAX_A_RELABELINGS:
        parser.error(f"--a-relabelings must lie in [0, {MAX_A_RELABELINGS}]")

    started = time.perf_counter()
    items = experiment_b_instances()
    b_relabelings = args.relabelings
    if args.include_a:
        items = [*experiment_a_instances(), *items]
        a_relabelings = args.a_relabelings
    else:
        a_relabelings = 0

    records: list[dict[str, object]] = []
    for item in items:
        is_a = item["experiment"] == "A"
        records.append(
            analyse_instance(
                item["graph"],  # type: ignore[arg-type]
                experiment=item["experiment"],  # type: ignore[arg-type]
                block=item["block"],  # type: ignore[arg-type]
                p=item["p"],  # type: ignore[arg-type]
                seed=item["seed"],  # type: ignore[arg-type]
                relabelings=a_relabelings if is_a else b_relabelings,
                relabel_seed=args.seed,
            )
        )

    frame = pd.DataFrame(records)
    verify_baseline(frame)
    summary = summarise(frame)
    elapsed = time.perf_counter() - started

    args.outdir.mkdir(parents=True, exist_ok=True)
    frame.to_csv(args.outdir / "relabel_robustness.csv", index=False)

    payload = {
        "configuration": {
            "experiment_b_relabelings": b_relabelings,
            "experiment_a_relabelings": a_relabelings if args.include_a else None,
            "include_experiment_a": bool(args.include_a),
            "permutation_seed": args.seed,
            "instances": int(len(frame)),
            "timer": "no-op (colour counts only)",
            "baseline_reproduction": "matches results/frozen/v2/raw_results.csv",
            "wall_clock_seconds": round(elapsed, 2),
        },
        "overall": summary["overall"],
        "by_block": summary["by_block"],
        "notes": [
            "A heuristic whose colour count is constant across relabelings is "
            "label-invariant on that instance; variation means the result depends "
            "on the arbitrary vertex numbering.",
            "best_of_r compares the smallest WP count over the R random "
            "relabelings with the as-labelled DSATUR count. The as-labelled "
            "labelling is not one of the R draws, so best_of_r can be worse than "
            "the baseline comparison for a finite R.",
            "winner_flip means the sign of k_DS - k_WP is not constant once the "
            "as-labelled run is included alongside the R relabelings, which is "
            "the definition matching the manuscript's claim that the as-labelled "
            "comparison changes. winner_flip_relabel_only considers the R "
            "relabelings alone and is seed-dependent.",
        ],
    }
    (args.outdir / "relabel_robustness.json").write_text(
        json.dumps(payload, indent=2), encoding="utf-8"
    )

    print(json.dumps(payload["configuration"], indent=2))
    print(summary_table(summary).to_string(index=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

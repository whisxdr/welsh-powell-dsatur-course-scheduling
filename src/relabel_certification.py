"""Certified headroom under randomised relabelling, with graph-level inference.

Why this module exists
----------------------
Two separate analyses each hold half of the explanation.

``bound_certification`` measures, on the as-labelled graph, how much room any
algorithm has left to improve on Welsh--Powell: with ``L`` a greedy clique
lower bound, ``L <= chi(G) <= k_WP``, so ``k_WP - L`` bounds the colours that
any algorithm could still save.  On the structured enrolment graphs that
headroom is almost zero, which explains why DSATUR has nothing to gain there.

``relabel_robustness`` shows that the colour counts themselves depend on the
arbitrary vertex numbering, because both heuristics break ties by smallest
vertex identifier.

Combining them answers the question that decides how much of the original
conclusion survives: **is the certified headroom a property of the graph, or a
property of the labelling?**  If ``k_WP == L`` holds on the as-labelled graph
but not under relabelling, then the "there is no room to improve" explanation
is partly an artefact of how the instance happened to be written down.

What is invariant and what is not
---------------------------------
Every individual certificate remains valid under any relabelling.  ``L`` is a
clique size found in the graph, and a clique of size ``L`` proves
``chi(G) >= L`` whatever the vertex names are.  So ``k_WP == L`` always proves
optimality.  What is *not* invariant is the rate at which that happens: ``k_WP``
depends on the tie-breaking order, and the greedy clique search starts from
vertex ``0`` upwards, so both sides of the equality move when the labels move.

Statistical unit
----------------
The graph is the unit of analysis.  ``R`` relabellings of one graph are not
``R`` independent observations: they share the same edge set and therefore the
same ``chi`` and ``omega``.  Every aggregate in this module is computed per
graph first and only then averaged across graphs, and the confidence intervals
come from a bootstrap that resamples *graphs*, not relabellings.  Treating the
``n_graphs * R`` relabelled runs as independent would understate the standard
error by roughly ``sqrt(R)``.

    python src/relabel_certification.py
    python src/relabel_certification.py --include-a --relabelings 5

Writes ``results/relabel_certification.csv`` and
``results/relabel_certification.json``.
"""

from __future__ import annotations

import argparse
import json
import random
import statistics
from collections.abc import Sequence
from pathlib import Path

import pandas as pd

from dsatur import dsatur
from enrollment_generator import SCENARIOS, generate_enrollment_instance
from exact_coloring import greedy_clique
from graph_generator import erdos_renyi, experiment_a_configs, instance_seed
from graph_model import ConflictGraph
from relabel_robustness import random_permutation, relabel_graph
from welsh_powell import welsh_powell

RESULTS = Path("results")
#: Fixed permutation seed, matching ``relabel_robustness`` so the two analyses
#: describe the same draws.
RELABEL_SEED = 20240517
#: Bootstrap resamples over graphs.  The graph is the resampling unit.
BOOTSTRAP_RESAMPLES = 10_000
BOOTSTRAP_SEED = 20240517
#: Wall-clock-free runs: this analysis compares colour counts only.
_untimed = lambda: 0.0  # noqa: E731


def _sign(k_wp: int, k_ds: int) -> int:
    """Sign of ``k_DS - k_WP``: ``-1`` WP better, ``0`` tie, ``+1`` DS better."""
    return (k_ds > k_wp) - (k_ds < k_wp)


def _headroom_pct(k_wp: int, lower_bound: int) -> float:
    """Relative certified headroom ``100 * (k_WP - L) / k_WP``; 0 for ``k_WP == 0``."""
    return 100.0 * (k_wp - lower_bound) / k_wp if k_wp else 0.0


def measure_graph(
    graph: ConflictGraph,
    *,
    relabelings: int,
    relabel_seed: int = RELABEL_SEED,
    instance_seed_value: int,
) -> dict[str, object]:
    """As-labelled and relabelled certification statistics for one graph.

    Returns graph-level aggregates only.  The per-relabelling values are used
    to compute those aggregates and then discarded, so no downstream step can
    accidentally treat them as independent observations.
    """
    wp_base = welsh_powell(graph, _untimed).num_colors
    ds_base = dsatur(graph, _untimed).num_colors
    lower_base = len(greedy_clique(graph))

    rng = random.Random(instance_seed(relabel_seed, instance_seed_value))
    certified: list[bool] = []
    headrooms: list[float] = []
    gains: list[float] = []
    ds_win_share: list[float] = []
    tie_share: list[float] = []
    wp_win_share: list[float] = []
    lower_bounds: list[int] = []
    for _ in range(relabelings):
        perm = random_permutation(graph.n, rng)
        relabeled = relabel_graph(graph, perm)
        wp = welsh_powell(relabeled, _untimed).num_colors
        ds = dsatur(relabeled, _untimed).num_colors
        lower = len(greedy_clique(relabeled))
        lower_bounds.append(lower)
        certified.append(wp == lower)
        headrooms.append(_headroom_pct(wp, lower))
        gains.append(_headroom_pct(wp, wp - ds))
        # _sign returns the sign of k_DS - k_WP, so a DSATUR win is -1.
        ds_win_share.append(1.0 if _sign(wp, ds) < 0 else 0.0)
        # Both algorithms see the SAME relabelled graph here, so these shares
        # are a fair paired comparison.  The asymmetric "best of R for WP only"
        # statistic in ``relabel_robustness`` answers a different question and
        # must not be used to claim that WP's aggregate win rate is stable.
        tie_share.append(1.0 if _sign(wp, ds) == 0 else 0.0)
        wp_win_share.append(1.0 if _sign(wp, ds) > 0 else 0.0)

    return {
        "n": graph.n,
        "k_wp_base": wp_base,
        "k_ds_base": ds_base,
        "lower_bound_base": lower_base,
        "certified_base": bool(wp_base == lower_base),
        "headroom_base_pct": _headroom_pct(wp_base, lower_base),
        "certified_relabelled_share": statistics.fmean(certified) if certified else None,
        "headroom_relabelled_pct": statistics.fmean(headrooms) if headrooms else None,
        "gain_relabelled_pct": statistics.fmean(gains) if gains else None,
        "ds_win_share": statistics.fmean(ds_win_share) if ds_win_share else None,
        "tie_share": statistics.fmean(tie_share) if tie_share else None,
        "wp_win_share": statistics.fmean(wp_win_share) if wp_win_share else None,
        "lower_bound_varies": bool(lower_bounds and max(lower_bounds) > min(lower_bounds)),
        "lower_bound_min": min(lower_bounds) if lower_bounds else None,
        "lower_bound_max": max(lower_bounds) if lower_bounds else None,
        "relabelings": len(certified),
    }


def clustered_bootstrap(
    values: Sequence[float],
    *,
    resamples: int = BOOTSTRAP_RESAMPLES,
    seed: int = BOOTSTRAP_SEED,
) -> dict[str, float | int | None]:
    """Percentile bootstrap CI for the mean of a **graph-level** statistic.

    ``values`` must already contain one number per graph.  Resampling these is
    the clustered bootstrap: each draw is a graph, so within-graph correlation
    between relabellings is preserved rather than averaged away.
    """
    clean = [v for v in values if v is not None]
    if not clean:
        return {"n_graphs": 0, "mean": None, "ci_low": None, "ci_high": None}
    rng = random.Random(seed)
    n = len(clean)
    means = []
    for _ in range(resamples):
        draw = [clean[rng.randrange(n)] for _ in range(n)]
        means.append(statistics.fmean(draw))
    means.sort()
    low = means[int(0.025 * resamples)]
    high = means[int(0.975 * resamples) - 1]
    return {
        "n_graphs": n,
        "mean": statistics.fmean(clean),
        "ci_low": low,
        "ci_high": high,
        "resamples": resamples,
    }


def summarise(records: pd.DataFrame) -> dict[str, object]:
    """Aggregate graph-level records into per-block and overall summaries."""
    blocks: list[dict[str, object]] = []
    for (experiment, block), group in records.groupby(["experiment", "block"], sort=True):
        blocks.append(_summarise_group(group, experiment, block))
    overall = _summarise_group(records, "(all)", "(all)")
    return {"by_block": blocks, "overall": overall}


def _summarise_group(group: pd.DataFrame, experiment: str, block: str) -> dict[str, object]:
    certified_base = clustered_bootstrap(group["certified_base"].astype(float).tolist())
    certified_relabelled = clustered_bootstrap(
        group["certified_relabelled_share"].dropna().tolist()
    )
    headroom_base = clustered_bootstrap(group["headroom_base_pct"].tolist())
    headroom_relabelled = clustered_bootstrap(group["headroom_relabelled_pct"].dropna().tolist())
    ds_win = clustered_bootstrap(group["ds_win_share"].dropna().tolist())
    tie = clustered_bootstrap(group["tie_share"].dropna().tolist())
    wp_win = clustered_bootstrap(group["wp_win_share"].dropna().tolist())
    # As-labelled paired outcome, for the direct protocol-to-protocol contrast.
    base_abs = group["k_wp_base"] - group["k_ds_base"]
    base_ds_share = float((base_abs > 0).mean())
    base_tie_share = float((base_abs == 0).mean())
    base_wp_share = float((base_abs < 0).mean())
    return {
        "experiment": experiment,
        "block": block,
        "graphs": int(len(group)),
        "relabelings_per_graph": int(group["relabelings"].iloc[0]),
        "certified_base_rate": float(group["certified_base"].mean()),
        "certified_relabelled_rate": float(group["certified_relabelled_share"].mean()),
        "certified_relabelled_ci": [
            certified_relabelled["ci_low"],
            certified_relabelled["ci_high"],
        ],
        "certified_base_ci": [certified_base["ci_low"], certified_base["ci_high"]],
        "headroom_base_pct": float(group["headroom_base_pct"].mean()),
        "headroom_relabelled_pct": float(group["headroom_relabelled_pct"].mean()),
        "headroom_relabelled_ci": [headroom_relabelled["ci_low"], headroom_relabelled["ci_high"]],
        "headroom_base_ci": [headroom_base["ci_low"], headroom_base["ci_high"]],
        "ds_win_share_relabelled": float(group["ds_win_share"].mean()),
        "ds_win_share_ci": [ds_win["ci_low"], ds_win["ci_high"]],
        "tie_share_relabelled": float(group["tie_share"].mean()),
        "tie_share_ci": [tie["ci_low"], tie["ci_high"]],
        "wp_win_share_relabelled": float(group["wp_win_share"].mean()),
        "wp_win_share_ci": [wp_win["ci_low"], wp_win["ci_high"]],
        "ds_win_share_base": base_ds_share,
        "tie_share_base": base_tie_share,
        "wp_win_share_base": base_wp_share,
        "lower_bound_varies_graphs": int(group["lower_bound_varies"].sum()),
    }


def collect(
    *,
    relabelings: int,
    include_experiment_a: bool,
    a_relabelings: int,
) -> pd.DataFrame:
    """Measure every in-scope graph and return one row per graph."""
    rows: list[dict[str, object]] = []
    for index, scenario in enumerate(SCENARIOS):
        for repetition in range(30):
            seed = instance_seed(7_000_000 + index, scenario.n_courses, repetition)
            instance = generate_enrollment_instance(scenario, seed)
            record = measure_graph(
                instance.graph,
                relabelings=relabelings,
                instance_seed_value=seed,
            )
            record.update({"experiment": "B", "block": scenario.name, "seed": seed})
            rows.append(record)
    if include_experiment_a:
        for config in experiment_a_configs():
            for repetition in range(30):
                seed = instance_seed(config.n, int(round(config.p * 1000)), repetition)
                graph = erdos_renyi(config.n, config.p, seed)
                record = measure_graph(
                    graph,
                    relabelings=a_relabelings,
                    instance_seed_value=seed,
                )
                record.update(
                    {"experiment": "A", "block": f"n{config.n}_p{config.p:.1f}", "seed": seed}
                )
                rows.append(record)
    return pd.DataFrame(rows)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--results", type=Path, default=RESULTS)
    parser.add_argument("--relabelings", type=int, default=20)
    parser.add_argument("--include-a", action="store_true")
    parser.add_argument("--a-relabelings", type=int, default=5)
    args = parser.parse_args(argv)

    records = collect(
        relabelings=args.relabelings,
        include_experiment_a=args.include_a,
        a_relabelings=args.a_relabelings,
    )
    summary = summarise(records)
    summary["configuration"] = {
        "relabelings_b": args.relabelings,
        "relabelings_a": args.a_relabelings if args.include_a else None,
        "include_experiment_a": args.include_a,
        "permutation_seed": RELABEL_SEED,
        "bootstrap_resamples": BOOTSTRAP_RESAMPLES,
        "bootstrap_seed": BOOTSTRAP_SEED,
        "unit_of_analysis": "graph",
    }
    summary["notes"] = [
        "Every certificate is valid under any relabelling: a clique of size L "
        "proves chi(G) >= L regardless of vertex names. Only the rate at which "
        "k_WP == L holds is labelling-dependent.",
        "Confidence intervals come from a bootstrap that resamples graphs, not "
        "relabellings; the graph is the unit of analysis.",
        "The greedy clique bound is itself label-dependent in principle, so the "
        "number of graphs on which it varies is reported.",
    ]

    args.results.mkdir(parents=True, exist_ok=True)
    records.to_csv(args.results / "relabel_certification.csv", index=False)
    (args.results / "relabel_certification.json").write_text(
        json.dumps(summary, indent=2), encoding="utf-8"
    )

    print(
        f"{'block':18s} {'graphs':>6s} {'cert base':>10s} {'cert relab':>11s} "
        f"{'hr base':>8s} {'hr relab':>9s} {'DS win':>7s}"
    )
    for row in summary["by_block"] + [summary["overall"]]:
        print(
            f"{row['experiment'] + ',' + row['block']:18s} {row['graphs']:6d} "
            f"{row['certified_base_rate'] * 100:9.1f}% "
            f"{row['certified_relabelled_rate'] * 100:10.1f}% "
            f"{row['headroom_base_pct']:7.2f}% {row['headroom_relabelled_pct']:8.2f}% "
            f"{row['ds_win_share_relabelled'] * 100:6.1f}%"
        )
    print(f"\nwrote {args.results / 'relabel_certification.csv'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

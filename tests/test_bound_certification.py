"""Tests for the certified-headroom analysis.

The analysis rests on one mathematical fact: a clique of size ``L`` proves
``chi(G) >= L``, so ``k_WP - L`` is genuine slack and ``k_WP == L`` proves
Welsh--Powell optimal.  These tests pin that fact on hand-checkable graphs and
check the invariant on the frozen benchmark when it is present.
"""

from __future__ import annotations

import math
from pathlib import Path

import pandas as pd
import pytest

import graph_families as families
from bound_certification import (
    EXPECTED_SYNTHETIC_INSTANCES,
    instance_metrics,
    load_paired,
    summarise,
)
from dsatur import dsatur
from exact_coloring import greedy_clique
from welsh_powell import welsh_powell

ROOT = Path(__file__).resolve().parents[1]
SNAPSHOT = ROOT / "results" / "frozen" / "v2"


def measure(graph) -> dict[str, float | int]:
    """Run both heuristics plus the clique bound and derive the metrics."""
    wp = welsh_powell(graph)
    ds = dsatur(graph)
    row = {
        "experiment": "T",
        "block": "synthetic",
        "n": graph.n,
        "p": float("nan"),
        "seed": 0,
        "wp_colors": wp.num_colors,
        "ds_colors": ds.num_colors,
        "clique_lower_bound": len(greedy_clique(graph)),
    }
    return instance_metrics(pd.DataFrame([row])).iloc[0].to_dict()


def test_four_clique_is_certified_with_no_headroom():
    graph = families.complete(4)
    row = measure(graph)
    assert row["clique_lower_bound"] == 4
    assert row["wp_colors"] == 4
    assert row["certified"]
    assert row["absolute_headroom"] == 0
    assert row["relative_headroom_pct"] == 0.0
    # Zero headroom makes the capture ratio 0/0: undefined, not zero.
    assert math.isnan(row["capture_ratio"])


def test_path_p5_is_certified():
    graph = families.path(5)
    row = measure(graph)
    # P5 is bipartite, so a 2-clique edge is a tight lower bound.
    assert row["clique_lower_bound"] == 2
    assert row["wp_colors"] == 2
    assert row["certified"]
    assert row["absolute_headroom"] == 0
    assert math.isnan(row["capture_ratio"])


def test_odd_cycle_leaves_headroom_above_the_clique_bound():
    # C5 has omega = 2 but chi = 3, so the clique bound cannot certify WP's 3.
    graph = families.cycle(5)
    row = measure(graph)
    assert row["clique_lower_bound"] == 2
    assert row["wp_colors"] == 3
    assert not row["certified"]
    assert row["absolute_headroom"] == 1
    assert row["relative_headroom_pct"] == pytest.approx(100.0 / 3.0)
    # DSATUR also needs 3 colours here, so the slack is real but uncaptured.
    assert row["ds_gain"] == 0
    assert row["capture_ratio"] == pytest.approx(0.0)


def test_metrics_reject_bound_above_colour_count():
    bad = pd.DataFrame(
        [
            {
                "experiment": "T",
                "block": "broken",
                "n": 5,
                "p": float("nan"),
                "seed": 0,
                "wp_colors": 2,
                "ds_colors": 2,
                "clique_lower_bound": 3,
            }
        ]
    )
    with pytest.raises(ValueError, match="clique lower bound exceeds"):
        instance_metrics(bad)


def test_edgeless_graph_does_not_divide_by_zero():
    # A graph with no vertices has k_WP = 0, so every percentage is 0/0.
    row = measure(families.empty())
    assert row["wp_colors"] == 0
    assert row["absolute_headroom"] == 0
    assert math.isnan(row["relative_headroom_pct"])
    assert math.isnan(row["capture_ratio"])

    # An edgeless graph on 4 vertices still needs one colour; the bound is tight.
    flat = measure(families.edgeless(4))
    assert flat["wp_colors"] == 1
    assert flat["clique_lower_bound"] == 1
    assert flat["certified"]
    assert math.isnan(flat["capture_ratio"])


@pytest.mark.skipif(not SNAPSHOT.exists(), reason="frozen benchmark snapshot not present")
def test_join_covers_every_synthetic_instance():
    paired = load_paired(SNAPSHOT)
    assert len(paired) == EXPECTED_SYNTHETIC_INSTANCES
    assert paired["clique_lower_bound"].notna().all()
    assert set(paired["experiment"]) == {"A", "B"}


@pytest.mark.skipif(not SNAPSHOT.exists(), reason="frozen benchmark snapshot not present")
def test_lower_bound_never_exceeds_heuristic_colour_counts():
    # If this fails the stored clique bound is not a valid lower bound, which
    # would invalidate every headroom figure.
    paired = load_paired(SNAPSHOT)
    assert (paired["wp_colors"] >= paired["clique_lower_bound"]).all()
    assert (paired["ds_colors"] >= paired["clique_lower_bound"]).all()
    metrics = instance_metrics(paired)
    assert (metrics["absolute_headroom"] >= 0).all()
    # DSATUR can lose to Welsh--Powell, so the gain is signed; what must hold is
    # that neither colouring falls below the bound, checked above.


@pytest.mark.skipif(not SNAPSHOT.exists(), reason="frozen benchmark snapshot not present")
def test_capture_ratio_is_masked_where_headroom_is_zero():
    paired = load_paired(SNAPSHOT)
    metrics = instance_metrics(paired)
    zero_headroom = metrics["absolute_headroom"] == 0
    assert metrics.loc[zero_headroom, "capture_ratio"].isna().all()
    assert metrics.loc[~zero_headroom, "capture_ratio"].notna().all()


@pytest.mark.skipif(not SNAPSHOT.exists(), reason="frozen benchmark snapshot not present")
def test_summary_excludes_undefined_capture_ratios_from_the_mean():
    metrics = instance_metrics(load_paired(SNAPSHOT))
    by_block, by_experiment, overall = summarise(metrics)
    assert len(by_block) == len(metrics.groupby(["experiment", "block"]))
    assert set(by_experiment["experiment"]) == {"A", "B"}

    for row in by_block.itertuples(index=False):
        group = metrics[
            (metrics["experiment"] == row.experiment) & (metrics["block"] == row.block)
        ]
        defined = group["capture_ratio"].dropna()
        assert row.capture_instances == len(defined)
        assert row.capture_excluded == len(group) - len(defined)
        if len(defined):
            assert row.mean_capture_ratio == pytest.approx(float(defined.mean()), abs=1e-4)
        else:
            assert math.isnan(row.mean_capture_ratio)

    assert overall.iloc[0]["instances"] == len(metrics)

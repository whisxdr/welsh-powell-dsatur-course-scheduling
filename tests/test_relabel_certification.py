"""Tests for certified headroom under relabelling and graph-level inference."""

from __future__ import annotations

import random

import pytest

from graph_model import ConflictGraph
from relabel_certification import (
    _headroom_pct,
    _sign,
    clustered_bootstrap,
    measure_graph,
)


def complete_graph(n: int) -> ConflictGraph:
    return ConflictGraph.from_edges(n, [(u, v) for u in range(n) for v in range(u + 1, n)])

def test_sign_convention_matches_dsatur_win_is_negative():
    # k_DS - k_WP < 0 means DSATUR used fewer colours, i.e. it won.
    assert _sign(5, 4) == -1
    assert _sign(5, 5) == 0
    assert _sign(5, 6) == 1

def test_headroom_is_percentage_of_wp_count():
    assert _headroom_pct(10, 8) == pytest.approx(20.0)
    assert _headroom_pct(10, 10) == pytest.approx(0.0)
    # An edgeless graph has no colours, so the ratio is defined as zero.
    assert _headroom_pct(0, 0) == pytest.approx(0.0)

def test_complete_graph_is_certified_under_every_relabelling():
    # K6 needs 6 colours and the clique bound finds all 6, so k_WP == L always,
    # which proves optimality on every relabelling.
    graph = complete_graph(6)
    record = measure_graph(graph, relabelings=5, instance_seed_value=1)
    assert record["certified_base"] is True
    assert record["certified_relabelled_share"] == pytest.approx(1.0)
    assert record["headroom_base_pct"] == pytest.approx(0.0)
    assert record["headroom_relabelled_pct"] == pytest.approx(0.0)

def test_measure_graph_records_are_graph_level_only():
    # The per-relabelling lists must not leak: only aggregates are returned, so
    # downstream code cannot treat relabellings as independent observations.
    record = measure_graph(complete_graph(5), relabelings=4, instance_seed_value=1)
    assert record["relabelings"] == 4
    for key, value in record.items():
        assert not isinstance(value, (list, tuple)), key

def test_relabellings_are_deterministic_for_a_fixed_seed():
    graph = complete_graph(5)
    first = measure_graph(graph, relabelings=5, instance_seed_value=99)
    second = measure_graph(graph, relabelings=5, instance_seed_value=99)
    assert first == second

@pytest.mark.parametrize("relabelings", [0, 1])
def test_degenerate_relabeling_counts_do_not_crash(relabelings):
    record = measure_graph(complete_graph(4), relabelings=relabelings, instance_seed_value=1)
    assert record["relabelings"] == relabelings
    if relabelings == 0:
        assert record["certified_relabelled_share"] is None
        assert record["headroom_relabelled_pct"] is None

def test_clustered_bootstrap_brackets_the_mean():
    values = [0.0, 0.5, 1.0, 1.0, 0.25, 0.75]
    result = clustered_bootstrap(values, resamples=2000, seed=7)
    assert result["n_graphs"] == len(values)
    assert result["ci_low"] <= result["mean"] <= result["ci_high"]
    assert result["mean"] == pytest.approx(sum(values) / len(values))

def test_clustered_bootstrap_is_deterministic():
    values = [0.1, 0.2, 0.9, 0.4]
    first = clustered_bootstrap(values, resamples=500, seed=3)
    second = clustered_bootstrap(values, resamples=500, seed=3)
    assert first == second

def test_clustered_bootstrap_ignores_missing_values():
    result = clustered_bootstrap([0.0, None, 1.0], resamples=100, seed=1)
    assert result["n_graphs"] == 2
    assert result["mean"] == pytest.approx(0.5)

def test_clustered_bootstrap_on_empty_input():
    result = clustered_bootstrap([])
    assert result["n_graphs"] == 0
    assert result["mean"] is None

def test_bootstrap_ci_is_wider_for_remeasured_clusters():
    # A cluster bootstrap of graph-level means must not narrow just because
    # each value is itself an average over many relabellings.
    rng = random.Random(0)
    graphs = [rng.choice([0.0, 1.0]) for _ in range(40)]
    result = clustered_bootstrap(graphs, resamples=3000, seed=0)
    width = result["ci_high"] - result["ci_low"]
    # The width must reflect the between-graph variance, not 1/sqrt(40*20).
    assert width > 0.1

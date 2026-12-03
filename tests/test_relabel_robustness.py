"""Tests for the label-permutation robustness study."""

from __future__ import annotations

import math
import random

import pandas as pd
import pytest

from dsatur import dsatur
from graph_model import ConflictGraph
from relabel_robustness import (
    analyse_instance,
    build_record,
    random_permutation,
    relabel_graph,
    summarise,
    win_tie_loss,
    winner_sign,
)
from welsh_powell import welsh_powell


def path(n: int) -> ConflictGraph:
    return ConflictGraph.from_edges(n, [(i, i + 1) for i in range(n - 1)])


def path_on(sequence: tuple[int, ...]) -> ConflictGraph:
    """The same path, written down with the vertices in ``sequence`` order."""
    return ConflictGraph.from_edges(
        len(sequence), [(sequence[i], sequence[i + 1]) for i in range(len(sequence) - 1)]
    )


# ----------------------------------------------------------------------
# Relabelling preserves graph structure
# ----------------------------------------------------------------------
def test_relabelling_a_path_preserves_edges_and_degrees():
    graph = path(6)
    perm = [3, 0, 5, 1, 4, 2]
    relabeled = relabel_graph(graph, perm)
    assert relabeled.n == graph.n
    assert relabeled.m == graph.m == 5
    assert sorted(relabeled.degrees) == sorted(graph.degrees)
    # The relabelled graph must be a different object with a different edge list,
    # otherwise the test would not be exercising anything.
    assert relabeled.edges() != graph.edges()


def test_relabelling_is_isomorphic_for_many_permutations():
    graph = path(6)
    for trial in range(20):
        perm = random_permutation(graph.n, random.Random(trial))
        relabeled = relabel_graph(graph, perm)
        assert relabeled.m == graph.m
        assert sorted(relabeled.degrees) == sorted(graph.degrees)


def test_relabel_graph_rejects_non_permutations():
    graph = path(4)
    for bad in ([0, 1, 2], [0, 1, 1, 2], [0, 1, 2, 4]):
        with pytest.raises(ValueError):
            relabel_graph(graph, bad)


# ----------------------------------------------------------------------
# The documented counterexample
# ----------------------------------------------------------------------
def test_welsh_powell_depends_on_vertex_order_on_p6():
    # A genuine fact about this codebase: both paths are P6, but Welsh--Powell
    # ties degrees by vertex identifier, so the numbering decides the count.
    identity = path_on((0, 1, 2, 3, 4, 5))
    permuted = path_on((1, 0, 5, 4, 3, 2))
    assert welsh_powell(identity).num_colors == 2
    assert welsh_powell(permuted).num_colors == 3


def test_dsatur_is_invariant_on_complete_graphs():
    graph = ConflictGraph.from_edges(6, [(i, j) for i in range(6) for j in range(i + 1, 6)])
    for trial in range(30):
        perm = random_permutation(graph.n, random.Random(1000 + trial))
        assert dsatur(relabel_graph(graph, perm)).num_colors == 6


# ----------------------------------------------------------------------
# Aggregate helpers on hand-built records
# ----------------------------------------------------------------------
def test_winner_sign_is_the_sign_of_ds_minus_wp():
    assert winner_sign(7, 6) == -1  # WP uses fewer colours
    assert winner_sign(6, 6) == 0
    assert winner_sign(5, 6) == 1  # DSATUR uses fewer colours


def test_build_record_computes_span_and_flip():
    record = build_record(
        experiment="B",
        block="synthetic",
        n=6,
        p=float("nan"),
        seed=1,
        k_wp_base=6,
        k_ds_base=6,
        wp_counts=[5, 7, 6],
        ds_counts=[6, 6, 6],
    )
    assert record["k_wp_min"] == 5.0
    assert record["k_wp_max"] == 7.0
    assert record["wp_span"] == 2.0
    assert record["ds_span"] == 0.0
    assert record["wp_varied"] is True
    assert record["ds_varied"] is False
    # signs are +1 (6-5), -1 (6-7) and 0, so the winner is not stable.
    assert record["winner_flip"] is True


def test_build_record_reports_no_flip_when_sign_is_constant():
    record = build_record(
        experiment="B",
        block="synthetic",
        n=6,
        p=float("nan"),
        seed=1,
        k_wp_base=6,
        k_ds_base=6,
        wp_counts=[6, 6, 6],
        ds_counts=[6, 6, 6],
    )
    assert record["wp_span"] == 0.0
    assert record["wp_varied"] is False
    assert record["winner_flip"] is False


def test_build_record_handles_zero_relabelings():
    record = build_record(
        experiment="B",
        block="synthetic",
        n=4,
        p=float("nan"),
        seed=1,
        k_wp_base=2,
        k_ds_base=2,
        wp_counts=[],
        ds_counts=[],
    )
    # No relabelings: the spread is undefined and nothing can have varied.
    assert math.isnan(record["k_wp_min"])
    assert record["wp_varied"] is False
    assert record["winner_flip"] is False
    # With no sample, best/worst fall back to the only observation available.
    assert record["k_wp_best"] == 2
    assert record["k_wp_worst"] == 2


def test_win_tie_loss_modes_use_the_right_wp_count():
    frame = pd.DataFrame(
        [
            # baseline tie, WP can reach 5, worst relabeling 7
            {"k_wp_base": 6, "k_ds_base": 6, "k_wp_best": 5, "k_wp_worst": 7},
            # baseline DSATUR win, WP cannot improve, worst relabeling ties
            {"k_wp_base": 7, "k_ds_base": 6, "k_wp_best": 7, "k_wp_worst": 6},
        ]
    )
    assert win_tie_loss(frame, "baseline") == {"dsatur_wins": 1, "ties": 1, "wp_wins": 0}
    assert win_tie_loss(frame, "best_of_r") == {"dsatur_wins": 1, "ties": 0, "wp_wins": 1}
    assert win_tie_loss(frame, "worst_of_r") == {"dsatur_wins": 1, "ties": 1, "wp_wins": 0}


def test_summarise_aggregates_shares_and_counts():
    frame = pd.DataFrame(
        [
            {
                "experiment": "B",
                "block": "synthetic",
                "k_wp_base": 6,
                "k_ds_base": 6,
                "k_wp_best": 5,
                "k_wp_worst": 7,
                "k_wp_mean": 6.0,
                "k_ds_mean": 6.0,
                "wp_varied": True,
                "ds_varied": False,
                "winner_flip": True,
                "wp_span": 2,
                "ds_span": 0,
            },
            {
                "experiment": "B",
                "block": "synthetic",
                "k_wp_base": 4,
                "k_ds_base": 4,
                "k_wp_best": 4,
                "k_wp_worst": 4,
                "k_wp_mean": 4.0,
                "k_ds_mean": 4.0,
                "wp_varied": False,
                "ds_varied": False,
                "winner_flip": False,
                "wp_span": 0,
                "ds_span": 0,
            },
        ]
    )
    summary = summarise(frame)
    block = summary["by_block"][0]
    assert block["instances"] == 2
    assert block["wp_varied_share"] == 0.5
    assert block["ds_varied_share"] == 0.0
    assert block["winner_flip_share"] == 0.5
    assert block["mean_wp_span"] == 1.0
    assert block["win_tie_loss"]["baseline"] == {"dsatur_wins": 0, "ties": 2, "wp_wins": 0}
    assert summary["overall"]["instances"] == 2


def test_summarise_tolerates_an_empty_relabeling_sample():
    # A degenerate R = 0 run has no spread to summarise; the summary must stay
    # JSON-serialisable (None, not NaN) instead of raising.
    frame = pd.DataFrame(
        [
            {
                "experiment": "B",
                "block": "synthetic",
                "k_wp_base": 3,
                "k_ds_base": 3,
                "k_wp_best": 3,
                "k_wp_worst": 3,
                "k_wp_mean": float("nan"),
                "k_ds_mean": float("nan"),
                "wp_varied": False,
                "ds_varied": False,
                "winner_flip": False,
                "wp_span": float("nan"),
                "ds_span": float("nan"),
            }
        ]
    )
    summary = summarise(frame)
    assert summary["overall"]["mean_wp_span"] is None
    assert summary["overall"]["max_wp_span"] is None
    assert summary["overall"]["win_tie_loss"]["baseline"] == {
        "dsatur_wins": 0,
        "ties": 1,
        "wp_wins": 0,
    }


# ----------------------------------------------------------------------
# Edge cases in the per-instance driver
# ----------------------------------------------------------------------
def test_analyse_instance_handles_small_and_isolated_graphs():
    graphs = [
        ConflictGraph.from_edges(0, []),
        ConflictGraph.from_edges(1, []),
        ConflictGraph.from_edges(5, []),  # five isolated vertices
    ]
    for graph in graphs:
        record = analyse_instance(
            graph,
            experiment="B",
            block="edge",
            p=float("nan"),
            seed=1,
            relabelings=5,
            relabel_seed=20240517,
        )
        assert record["wp_varied"] is False
        assert record["ds_varied"] is False
        assert record["winner_flip"] is False


def test_analyse_instance_with_zero_relabelings_keeps_the_baseline():
    graph = path_on((1, 0, 5, 4, 3, 2))
    record = analyse_instance(
        graph,
        experiment="B",
        block="edge",
        p=float("nan"),
        seed=1,
        relabelings=0,
        relabel_seed=20240517,
    )
    assert record["k_wp_base"] == 3
    assert record["relabelings"] == 0
    assert record["wp_varied"] is False


def test_analyse_instance_is_reproducible_for_a_fixed_seed():
    graph = path(6)
    # p is a passthrough label here, so a non-NaN value keeps the dict
    # comparison meaningful (NaN never compares equal to itself).
    first = analyse_instance(
        graph, experiment="B", block="x", p=0.0, seed=7, relabelings=10, relabel_seed=1
    )
    second = analyse_instance(
        graph, experiment="B", block="x", p=0.0, seed=7, relabelings=10, relabel_seed=1
    )
    assert first == second

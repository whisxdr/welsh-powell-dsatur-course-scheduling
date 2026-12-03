"""Tests for the headroom decomposition."""

from __future__ import annotations

import pandas as pd
import pytest

from headroom_decomposition import DEFAULT_SNAPSHOT, clustered_bootstrap, decompose


def make_frame(rows: list[dict[str, object]]) -> pd.DataFrame:
    defaults = {
        "experiment": "A",
        "block": "n20_p0.1",
        "proven": True,
        "chi": None,
        "lower_bound": 0,
        "k_wp": 10,
    }
    return pd.DataFrame([{**defaults, **row} for row in rows])

def test_components_sum_to_headroom():
    # k_WP=10, chi=8, L=6  ->  true improvement 20%, slack 20%, total 40%.
    frame = make_frame([{"k_wp": 10, "chi": 8.0, "lower_bound": 6}])
    proved = decompose(frame)
    row = proved.iloc[0]
    assert row["true_improvement_pct"] == pytest.approx(20.0)
    assert row["bound_slack_pct"] == pytest.approx(20.0)
    assert row["total_headroom_pct"] == pytest.approx(40.0)
    # h = (k_WP - L)/k_WP = (10-6)/10 = 40%.
    assert row["total_headroom_pct"] == pytest.approx((10 - 6) / 10 * 100)

def test_when_bound_is_tight_all_headroom_is_true_improvement():
    # chi == L, so there is no slack: everything available is real improvement.
    frame = make_frame([{"k_wp": 10, "chi": 7.0, "lower_bound": 7}])
    row = decompose(frame).iloc[0]
    assert row["bound_slack_pct"] == pytest.approx(0.0)
    assert row["true_improvement_pct"] == pytest.approx(30.0)
    assert row["total_headroom_pct"] == pytest.approx(30.0)

def test_when_wp_is_optimal_all_headroom_is_slack():
    # k_WP == chi, so the only reason h > 0 is a weak bound.
    frame = make_frame([{"k_wp": 9, "chi": 9.0, "lower_bound": 6}])
    row = decompose(frame).iloc[0]
    assert row["true_improvement_pct"] == pytest.approx(0.0)
    assert row["bound_slack_pct"] == pytest.approx((9 - 6) / 9 * 100)

def test_unproved_instances_are_excluded():
    frame = make_frame(
        [
            {"proven": True, "k_wp": 10, "chi": 8.0, "lower_bound": 6},
            {"proven": False, "k_wp": 10, "chi": None, "lower_bound": 6},
        ]
    )
    proved = decompose(frame)
    assert len(proved) == 1

def test_zero_colour_graphs_are_excluded():
    # Division by k_WP would be undefined; such instances must not appear.
    frame = make_frame([{"k_wp": 0, "chi": 0.0, "lower_bound": 0}])
    assert len(decompose(frame)) == 0

def test_decomposition_rejects_inconsistent_data():
    # chi below the clique bound is impossible. The sum identity still holds
    # (the two errors cancel), so the guard must be on the sign of each term.
    frame = make_frame([{"k_wp": 10, "chi": 5.0, "lower_bound": 7}])
    with pytest.raises(AssertionError):
        decompose(frame)

def test_clustered_bootstrap_brackets_the_mean():
    result = clustered_bootstrap([10.0, 20.0, 30.0])
    assert result["n_graphs"] == 3
    assert result["ci_low"] <= result["mean"] <= result["ci_high"]
    assert result["mean"] == pytest.approx(20.0)

@pytest.mark.skipif(
    not (DEFAULT_SNAPSHOT / "optimality.csv").exists(),
    reason="frozen snapshot not present",
)
def test_decomposition_on_frozen_snapshot_reconstructs_headroom():
    frame = pd.read_csv(DEFAULT_SNAPSHOT / "optimality.csv")
    proved = decompose(frame)
    assert len(proved) == 448
    # Every row must satisfy the identity to numerical precision.
    expected = (proved["k_wp"] - proved["lower_bound"]) / proved["k_wp"] * 100.0
    assert ((proved["total_headroom_pct"] - expected).abs() < 1e-9).all()
    # Both components are non-negative because L <= chi <= k_WP.
    assert (proved["true_improvement_pct"] >= -1e-9).all()
    assert (proved["bound_slack_pct"] >= -1e-9).all()

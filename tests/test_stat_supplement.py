"""Tests for the absolute-versus-relative reduction supplement and sign tests."""

from __future__ import annotations

import pandas as pd
import pytest

from stat_supplement import DEFAULT_SNAPSHOT, build, exact_sign_test, reduction_block


def make_frame(rows: list[dict[str, object]]) -> pd.DataFrame:
    """Minimal paired-results frame with only the columns the module reads."""
    defaults = {"experiment": "A", "scenario": "n20_p0.1", "p": 0.1, "n": 20}
    return pd.DataFrame([{**defaults, **row} for row in rows])

def test_sign_test_matches_worked_binomial_tail():
    # Five DSATUR wins against two Welsh-Powell wins: the two-sided exact
    # tail is 2 * (C(7,0) + C(7,1) + C(7,2)) / 2**7 = 58 / 128.
    result = exact_sign_test(wins=5, losses=2)
    assert result["usable_pairs"] == 7
    assert result["p_value"] == pytest.approx(58 / 128)

def test_sign_test_balanced_counts_give_one():
    assert exact_sign_test(wins=3, losses=3)["p_value"] == pytest.approx(1.0)

def test_sign_test_unanimous_counts_hit_the_floor():
    # All seven pairs favour one algorithm: 2 * (1/128) = 1/64.
    assert exact_sign_test(wins=7, losses=0)["p_value"] == pytest.approx(2 / 128)

def test_sign_test_without_usable_pairs_is_undefined_not_one():
    # Zero information must not be reported as a p-value of one, which would
    # read as evidence of equivalence.
    result = exact_sign_test(wins=0, losses=0)
    assert result["p_value"] is None
    assert result["usable_pairs"] == 0

def test_reduction_block_reports_both_metrics():
    frame = make_frame(
        [
            {"wp_colors": 10, "ds_colors": 9},
            {"wp_colors": 10, "ds_colors": 10},
        ]
    )
    block = reduction_block(frame)
    assert block["mean_absolute_colors_saved"] == pytest.approx(0.5)
    # Relative reduction uses each instance's own denominator: (1/10 + 0/10)/2.
    assert block["mean_relative_reduction_pct"] == pytest.approx(5.0)
    assert block["dsatur_wins"] == 1
    assert block["ties"] == 1
    assert block["wp_wins"] == 0

def test_reduction_block_ignores_zero_colour_denominators():
    frame = make_frame([{"wp_colors": 0, "ds_colors": 0}])
    block = reduction_block(frame)
    assert block["instances"] == 1
    assert block["mean_absolute_colors_saved"] == pytest.approx(0.0)

def test_absolute_and_relative_reductions_disagree_in_shape():
    # The review's M4 point in miniature: relative reduction can fall while
    # absolute reduction rises, so one metric cannot stand in for the other.
    frame = make_frame(
        [
            {"p": 0.1, "wp_colors": 100, "ds_colors": 90},  # 10 absolute, 10%
            {"p": 0.7, "wp_colors": 20, "ds_colors": 5},  # 15 absolute, 75%
        ]
    )
    sparse = reduction_block(frame[frame["p"] == 0.1])
    dense = reduction_block(frame[frame["p"] == 0.7])
    assert sparse["mean_absolute_colors_saved"] < dense["mean_absolute_colors_saved"]
    assert sparse["mean_relative_reduction_pct"] < dense["mean_relative_reduction_pct"]

@pytest.mark.skipif(
    not (DEFAULT_SNAPSHOT / "raw_results.csv").exists(),
    reason="frozen snapshot not present",
)
def test_supplement_on_frozen_snapshot_is_internally_consistent():
    frame = pd.read_csv(DEFAULT_SNAPSHOT / "raw_results.csv")
    supplement = build(frame)

    for name, block in supplement["by_probability"].items():
        assert block["instances"] == 150, name
        assert block["dsatur_wins"] + block["ties"] + block["wp_wins"] == 150

    assert supplement["by_family"]["all_synthetic"]["instances"] == 690
    assert supplement["by_family"]["random_experiment_a"]["instances"] == 600
    assert supplement["by_family"]["structured_experiment_b"]["instances"] == 90

    # Relative reduction decreases with density; absolute reduction does not
    # follow the same shape, which is the reason both are reported.
    assert supplement["reduction_shape"]["relative_monotone_decreasing"] is True
    assert supplement["reduction_shape"]["absolute_monotone_decreasing"] is False

    # The structured family has too few non-tied pairs for a normal
    # approximation, so the sign test must report that count explicitly.
    structured = supplement["exact_sign_tests"]["experiment_b"]
    assert structured["usable_pairs"] == 7

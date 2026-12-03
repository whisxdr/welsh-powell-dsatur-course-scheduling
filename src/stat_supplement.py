"""Supplementary statistics that the primary analysis does not report.

Two review concerns motivate this module:

*Absolute versus relative colour reduction.*  The manuscript reports the mean
relative reduction ``R_i = (k_WP - k_DS) / k_WP``, which falls monotonically as
density rises.  The absolute reduction ``D_i = k_WP - k_DS`` follows a different
pattern, so a conclusion phrased only in relative terms is incomplete.  Both are
reported here, per density cell and per graph family.

*Tests on subgroups with very few non-zero differences.*  The structured
enrolment family has only seven instances where the two heuristics differ in
colour count.  The normal approximation behind the Wilcoxon signed-rank test is
not reliable at that size.  An exact two-sided sign test is reported instead,
together with the exact number of usable pairs and an explicit statement that
failure to reject is not evidence of equivalence.

Writes ``results/stat_supplement.json``.  Nothing here re-runs the heuristics;
every number is derived from the frozen paired results.

    python src/stat_supplement.py
"""

from __future__ import annotations

import argparse
import json
from math import comb
from pathlib import Path

import pandas as pd

RESULTS = Path("results")
DEFAULT_SNAPSHOT = RESULTS / "frozen" / "v2"
PROBABILITIES = (0.1, 0.3, 0.5, 0.7)
SCENARIOS = ("small_program", "medium_program", "large_program")

def exact_sign_test(wins: int, losses: int) -> dict[str, float | int | None]:
    """Two-sided exact sign test ignoring ties.

    ``wins`` and ``losses`` count the pairs whose difference is non-zero.  The
    null hypothesis is that each non-tied pair is equally likely to favour
    either algorithm, so the test statistic is binomial with ``p = 1/2``.

    Returns ``p_value`` as ``None`` when there are no usable pairs: with zero
    information the test is undefined rather than equal to one.
    """
    n = wins + losses
    if n == 0:
        return {"usable_pairs": 0, "wins": wins, "losses": losses, "p_value": None}
    tail = sum(comb(n, i) for i in range(min(wins, losses) + 1))
    p_value = min(1.0, 2.0 * tail / 2**n)
    return {"usable_pairs": n, "wins": wins, "losses": losses, "p_value": p_value}

def reduction_block(frame: pd.DataFrame) -> dict[str, float | int]:
    """Absolute and relative colour reduction for one group of paired results.

    Relative reduction is undefined when ``k_WP == 0`` (an edgeless graph needs
    no colours).  Those instances are excluded from the relative mean only, and
    the number excluded is reported so the denominator stays visible.
    """
    n = len(frame)
    absolute = (frame["wp_colors"] - frame["ds_colors"]).astype(float)
    denominator = frame["wp_colors"].astype(float)
    relative = (absolute / denominator.where(denominator > 0) * 100.0).dropna()
    return {
        "instances": int(n),
        "mean_absolute_colors_saved": float(absolute.mean()),
        "median_absolute_colors_saved": float(absolute.median()),
        "mean_relative_reduction_pct": float(relative.mean()),
        "relative_denominator_instances": int(len(relative)),
        "relative_excluded_zero_denominator": int(n - len(relative)),
        "mean_wp_colors": float(frame["wp_colors"].mean()),
        "mean_ds_colors": float(frame["ds_colors"].mean()),
        "dsatur_wins": int((absolute > 0).sum()),
        "ties": int((absolute == 0).sum()),
        "wp_wins": int((absolute < 0).sum()),
    }

def build(frame: pd.DataFrame) -> dict[str, object]:
    """Assemble the full supplement from the frozen paired results."""
    experiment_a = frame[frame["experiment"] == "A"]
    experiment_b = frame[frame["experiment"] == "B"]

    by_probability = {
        f"{p:g}": reduction_block(experiment_a[experiment_a["p"] == p])
        for p in PROBABILITIES
    }
    by_scenario = {
        name: reduction_block(experiment_b[experiment_b["scenario"] == name])
        for name in SCENARIOS
    }

    # Absolute reduction is not monotone in density, so record its shape
    # explicitly rather than leaving the reader to infer a trend from a table.
    absolute_series = [by_probability[f"{p:g}"]["mean_absolute_colors_saved"] for p in PROBABILITIES]
    relative_series = [by_probability[f"{p:g}"]["mean_relative_reduction_pct"] for p in PROBABILITIES]
    shape = {
        "relative_monotone_decreasing": all(
            later <= earlier
            for earlier, later in zip(relative_series, relative_series[1:], strict=False)
        ),
        "absolute_monotone_decreasing": all(
            later <= earlier
            for earlier, later in zip(absolute_series, absolute_series[1:], strict=False)
        ),
        "absolute_peak_p": PROBABILITIES[absolute_series.index(max(absolute_series))],
    }

    families = {
        "random_experiment_a": reduction_block(experiment_a),
        "structured_experiment_b": reduction_block(experiment_b),
        "all_synthetic": reduction_block(frame),
    }

    # Sign tests for every family and subgroup, since the Wilcoxon normal
    # approximation is weakest exactly where the ties are most numerous.
    sign_tests: dict[str, object] = {}
    for name, subset in [
        ("experiment_a", experiment_a),
        ("experiment_b", experiment_b),
        ("all_synthetic", frame),
    ]:
        absolute = subset["wp_colors"] - subset["ds_colors"]
        sign_tests[name] = exact_sign_test(int((absolute > 0).sum()), int((absolute < 0).sum()))
    for name in SCENARIOS:
        subset = experiment_b[experiment_b["scenario"] == name]
        absolute = subset["wp_colors"] - subset["ds_colors"]
        sign_tests[name] = exact_sign_test(int((absolute > 0).sum()), int((absolute < 0).sum()))

    return {
        "source_snapshot": str(DEFAULT_SNAPSHOT),
        "by_probability": by_probability,
        "by_scenario": by_scenario,
        "by_family": families,
        "reduction_shape": shape,
        "exact_sign_tests": sign_tests,
        "notes": [
            "Absolute and relative reductions are different quantities; neither "
            "supersedes the other and both are reported.",
            "The sign test ignores ties, so a small number of usable pairs means "
            "low power, not evidence that the algorithms are equivalent.",
            "Subgroup results are exploratory and are not corrected for multiplicity here.",
        ],
    }

def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--snapshot",
        type=Path,
        default=DEFAULT_SNAPSHOT,
        help="frozen results directory to read raw_results.csv from",
    )
    parser.add_argument("--out", type=Path, default=RESULTS / "stat_supplement.json")
    args = parser.parse_args(argv)

    frame = pd.read_csv(args.snapshot / "raw_results.csv")
    supplement = build(frame)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(supplement, indent=2), encoding="utf-8")

    print(f"{'group':24s} {'abs saved':>10s} {'rel %':>8s} {'sign p':>10s}")
    for name, block in [
        ("A, p=0.1", supplement["by_probability"]["0.1"]),
        ("A, p=0.3", supplement["by_probability"]["0.3"]),
        ("A, p=0.5", supplement["by_probability"]["0.5"]),
        ("A, p=0.7", supplement["by_probability"]["0.7"]),
    ]:
        print(
            f"{name:24s} {block['mean_absolute_colors_saved']:10.3f} "
            f"{block['mean_relative_reduction_pct']:8.2f} {'':>10s}"
        )
    for name in SCENARIOS:
        block = supplement["by_scenario"][name]
        p_value = supplement["exact_sign_tests"][name]["p_value"]
        rendered = "undefined" if p_value is None else f"{p_value:.4f}"
        print(
            f"{name:24s} {block['mean_absolute_colors_saved']:10.3f} "
            f"{block['mean_relative_reduction_pct']:8.2f} {rendered:>10s}"
        )
    print(f"\nwrote {args.out}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())

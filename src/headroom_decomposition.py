"""Decompose certified headroom into true improvement potential and bound slack.

Why this module exists
----------------------
The certified headroom ``h = (k_WP - L) / k_WP`` is an upper bound on how much
any algorithm could still save relative to Welsh--Powell, where ``L`` is a
greedy clique lower bound.  A large ``h`` can arise for two very different
reasons, and the manuscript's argument is only complete if they are separated:

* Welsh--Powell is genuinely far from the optimum (a real improvement is
  available), or
* the clique bound is weak, so ``L`` understates ``chi(G)`` and the "room" is
  partly an artefact of the bound rather than of the colouring.

On the subset where ``chi(G)`` was proved exactly (see ``optimality_study``),
both components are observable.  Inserting the true chromatic number splits the
numerator:

    k_WP - L = (k_WP - chi) + (chi - L)

so that

    h = (k_WP - chi)/k_WP   +   (chi - L)/k_WP
        \\_______________/       \\___________/
         true improvement        lower-bound slack

Both terms are relative to ``k_WP``, so they add to ``h`` exactly.  The first is
the part an optimal algorithm could actually take; the second is the part that
would remain even if some algorithm reached ``chi(G)``, because the bound itself
never gets that high.

Scope and caveat
----------------
This decomposition requires ``chi(G)``, so it is computable only on the proved
subset, not on all 691 instances.  It therefore describes the proved subset and
must not be extrapolated to the full benchmark.  The subset is not a random
sample: it is biased toward smaller and sparser graphs because those are the
ones the exact search can finish.

    python src/headroom_decomposition.py

Writes ``results/headroom_decomposition.csv`` and
``results/headroom_decomposition.json``.
"""

from __future__ import annotations

import argparse
import json
import statistics
from pathlib import Path

import pandas as pd

RESULTS = Path("results")
DEFAULT_SNAPSHOT = RESULTS / "frozen" / "v6"
#: Resamples for the graph-level clustered bootstrap.
BOOTSTRAP_RESAMPLES = 10_000
BOOTSTRAP_SEED = 20240517


def decompose(frame: pd.DataFrame) -> pd.DataFrame:
    """Add the two headroom components to each proved instance."""
    proved = frame[frame["proven"]].copy()
    proved = proved[proved["chi"].notna() & (proved["k_wp"] > 0)]
    proved["true_improvement_pct"] = (proved["k_wp"] - proved["chi"]) / proved["k_wp"] * 100.0
    proved["bound_slack_pct"] = (proved["chi"] - proved["lower_bound"]) / proved["k_wp"] * 100.0
    proved["total_headroom_pct"] = proved["true_improvement_pct"] + proved["bound_slack_pct"]
    # Guard the identity: the two components must reconstruct h exactly.
    expected = (proved["k_wp"] - proved["lower_bound"]) / proved["k_wp"] * 100.0
    if not ((proved["total_headroom_pct"] - expected).abs() < 1e-9).all():
        raise AssertionError("decomposition does not reconstruct the headroom")
    # The identity alone cannot detect corrupt input, because a negative slack
    # and an inflated improvement cancel.  Both terms are non-negative for any
    # valid graph because L <= chi <= k_WP, so check them separately.
    if (proved["true_improvement_pct"] < -1e-9).any():
        raise AssertionError("k_WP below chi(G): impossible for a valid colouring")
    if (proved["bound_slack_pct"] < -1e-9).any():
        raise AssertionError("clique bound above chi(G): invalid lower bound")
    return proved


def clustered_bootstrap(values: list[float]) -> dict[str, float | int | None]:
    """Percentile bootstrap CI for a mean of one value per graph."""
    clean = [v for v in values if v is not None]
    if not clean:
        return {"n_graphs": 0, "mean": None, "ci_low": None, "ci_high": None}
    import random

    rng = random.Random(BOOTSTRAP_SEED)
    n = len(clean)
    means = sorted(
        statistics.fmean(clean[rng.randrange(n)] for _ in range(n))
        for _ in range(BOOTSTRAP_RESAMPLES)
    )
    return {
        "n_graphs": n,
        "mean": statistics.fmean(clean),
        "ci_low": means[int(0.025 * BOOTSTRAP_RESAMPLES)],
        "ci_high": means[int(0.975 * BOOTSTRAP_RESAMPLES) - 1],
    }


def summarise(proved: pd.DataFrame) -> dict[str, object]:
    """Per-family and overall means of both components, with CIs."""
    rows: list[dict[str, object]] = []
    for experiment, group in proved.groupby("experiment", sort=True):
        rows.append(_summarise_group(group, experiment))
    overall = _summarise_group(proved, "(all)")
    return {"by_experiment": rows, "overall": overall}


def _summarise_group(group: pd.DataFrame, experiment: str) -> dict[str, object]:
    true_ci = clustered_bootstrap(group["true_improvement_pct"].tolist())
    slack_ci = clustered_bootstrap(group["bound_slack_pct"].tolist())
    total_ci = clustered_bootstrap(group["total_headroom_pct"].tolist())
    total = total_ci["mean"]
    return {
        "experiment": experiment,
        "instances": int(len(group)),
        "true_improvement_pct": true_ci["mean"],
        "true_improvement_ci": [true_ci["ci_low"], true_ci["ci_high"]],
        "bound_slack_pct": slack_ci["mean"],
        "bound_slack_ci": [slack_ci["ci_low"], slack_ci["ci_high"]],
        "total_headroom_pct": total,
        "total_headroom_ci": [total_ci["ci_low"], total_ci["ci_high"]],
        # Share of the headroom attributable to each component.  Undefined when
        # the headroom is zero, which happens on instances already at the bound.
        "true_improvement_share": (
            true_ci["mean"] / total if total and total > 0 else None
        ),
        "bound_slack_share": (slack_ci["mean"] / total if total and total > 0 else None),
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--snapshot", type=Path, default=DEFAULT_SNAPSHOT)
    parser.add_argument("--out", type=Path, default=RESULTS / "headroom_decomposition.json")
    args = parser.parse_args(argv)

    frame = pd.read_csv(args.snapshot / "optimality.csv")
    proved = decompose(frame)
    summary = summarise(proved)
    summary["configuration"] = {
        "snapshot": str(args.snapshot),
        "bootstrap_resamples": BOOTSTRAP_RESAMPLES,
        "bootstrap_seed": BOOTSTRAP_SEED,
        "unit_of_analysis": "graph",
        "scope": "instances with chi(G) proved exactly",
    }
    summary["notes"] = [
        "h = (k_WP - chi)/k_WP + (chi - L)/k_WP; both terms are relative to k_WP "
        "and sum to h exactly.",
        "The first term is improvement an optimal algorithm could take; the "
        "second is slack left by the clique bound even if chi(G) were reached.",
        "Only instances with proved chi(G) are included, so the result describes "
        "that subset and is biased toward smaller, sparser graphs.",
    ]

    proved.to_csv(RESULTS / "headroom_decomposition.csv", index=False)
    args.out.write_text(json.dumps(summary, indent=2), encoding="utf-8")

    print(f"{'family':10s} {'n':>5s} {'true impr':>10s} {'bound slack':>12s} {'total':>8s}")
    for row in summary["by_experiment"] + [summary["overall"]]:
        print(
            f"{row['experiment']:10s} {row['instances']:5d} "
            f"{row['true_improvement_pct']:9.2f}% {row['bound_slack_pct']:11.2f}% "
            f"{row['total_headroom_pct']:7.2f}%"
        )
    print(f"\nwrote {args.out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

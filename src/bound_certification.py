"""How much room a certified clique bound leaves above Welsh--Powell.

Research question
-----------------
Welsh--Powell (WP) carries no optimality guarantee, so a smaller colour count
reported by another algorithm only counts as an improvement if it beats the best
*certified* bound.  For an instance with ``k_WP`` colours and a validated clique
lower bound ``L``, the sandwich ``L <= omega(G) <= chi(G) <= k_WP`` holds, so the
space in which any algorithm could still win is exactly ``k_WP - L``.

This module measures, per instance:

``certified``
    ``k_WP == L``, which proves ``chi(G) = k_WP`` and therefore that WP is
    optimal on that instance.
``absolute_headroom``
    ``k_WP - L``: the most colours any algorithm could possibly save.
``relative_headroom_pct``
    The same quantity as a percentage of ``k_WP``.
``ds_gain`` / ``ds_relative_gain_pct``
    The colours DSATUR actually saves against WP.
``capture_ratio``
    The share of the available headroom that DSATUR captures; undefined (NaN)
    when there is no headroom.

The clique bound is not recomputed for all 690 instances: the frozen graph audit
already stores it, computed by ``exact_coloring.greedy_clique``.  A deterministic
sample is regenerated here and checked against the stored column so the audit
cannot drift silently from the bound it claims to report.

    python src/bound_certification.py            # Experiments A and B, plus real graph
    python src/bound_certification.py --quick    # Experiment A only (fast path)

Writes ``results/bound_certification.csv`` (per instance) and
``results/bound_certification.json`` (summary by block, by experiment, overall).
"""

from __future__ import annotations

import argparse
import json
import math
from pathlib import Path

import pandas as pd

from dsatur import dsatur
from enrollment_generator import SCENARIOS, generate_enrollment_instance
from exact_coloring import greedy_clique
from graph_generator import erdos_renyi
from graph_model import ConflictGraph
from real_dataset import load_real_dataset
from welsh_powell import welsh_powell

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_SNAPSHOT = ROOT / "results" / "frozen" / "v2"
DEFAULT_OUTDIR = ROOT / "results"

#: The frozen benchmark has 600 random graphs (A) and 90 structured ones (B).
EXPECTED_SYNTHETIC_INSTANCES = 690
#: Experiment C is the single real registration graph.
REAL_EXPERIMENT = "C"
REAL_BLOCK = "etp_registration"
#: Number of instances whose clique bound is recomputed to audit the stored column.
CLIQUE_VERIFY_SAMPLE = 20

INSTANCE_COLUMNS = (
    "experiment",
    "block",
    "n",
    "p",
    "seed",
    "wp_colors",
    "ds_colors",
    "clique_lower_bound",
    "certified",
    "absolute_headroom",
    "relative_headroom_pct",
    "ds_gain",
    "ds_relative_gain_pct",
    "capture_ratio",
)

SUMMARY_COLUMNS = (
    "experiment",
    "block",
    "instances",
    "certified",
    "certification_rate",
    "mean_wp_colors",
    "mean_lower_bound",
    "mean_headroom",
    "mean_relative_headroom_pct",
    "mean_ds_gain",
    "mean_ds_relative_gain_pct",
    "capture_instances",
    "capture_excluded",
    "mean_capture_ratio",
    "median_capture_ratio",
    "pooled_capture_ratio",
    "corr_headroom_gain",
    "corr_relative_headroom_gain",
)


def _require(condition: bool, message: str) -> None:
    """Validity gate: raise instead of silently reporting an impossible bound."""
    if not condition:
        raise ValueError(message)


def _rebuild_graph(
    experiment: str, block: str, n: int, p: float, seed: int
) -> ConflictGraph:
    """Regenerate one benchmark graph from its provenance triple."""
    if experiment == "A":
        return erdos_renyi(int(n), float(p), int(seed))
    names = [scenario.name for scenario in SCENARIOS]
    _require(block in names, f"unknown structured block {block!r}")
    return generate_enrollment_instance(SCENARIOS[names.index(block)], int(seed)).graph


def load_paired(snapshot: Path = DEFAULT_SNAPSHOT) -> pd.DataFrame:
    """Join the frozen colour counts to the frozen clique bounds.

    ``raw_results.csv`` keys an instance by ``scenario`` while ``graph_audit.csv``
    keys it by ``block``; both are the same label.  Every one of the 690
    synthetic rows must join, otherwise the headroom column would be incomplete.
    """
    raw = pd.read_csv(snapshot / "raw_results.csv")
    audit = pd.read_csv(snapshot / "graph_audit.csv")
    audit = audit[["experiment", "block", "seed", "clique_lower_bound"]]

    joined = raw.merge(
        audit,
        left_on=["experiment", "scenario", "seed"],
        right_on=["experiment", "block", "seed"],
        how="inner",
        validate="one_to_one",
    )
    _require(
        len(raw) == EXPECTED_SYNTHETIC_INSTANCES,
        f"expected {EXPECTED_SYNTHETIC_INSTANCES} synthetic rows, found {len(raw)}",
    )
    _require(
        len(joined) == len(raw),
        f"join lost {len(raw) - len(joined)} of {len(raw)} instances",
    )
    _require(
        joined["clique_lower_bound"].notna().all(),
        "clique_lower_bound is missing for some joined instances",
    )
    return joined


def verify_clique_bounds(frame: pd.DataFrame, sample: int = CLIQUE_VERIFY_SAMPLE) -> int:
    """Recompute the stored clique bound on a deterministic sample.

    The audit column is reused for speed, so this guards against the column no
    longer matching ``len(greedy_clique(graph))``.  Sampling is a fixed stride,
    not RNG, so the check is reproducible.
    """
    if frame.empty:
        return 0
    step = max(1, len(frame) // sample)
    subset = frame.iloc[::step].head(sample)
    checked = 0
    for row in subset.itertuples(index=False):
        graph = _rebuild_graph(row.experiment, row.block, row.n, row.p, row.seed)
        recomputed = len(greedy_clique(graph))
        _require(
            recomputed == int(row.clique_lower_bound),
            f"{row.experiment}/{row.block}/seed={row.seed}: audit stores "
            f"{int(row.clique_lower_bound)} but greedy_clique returns {recomputed}",
        )
        checked += 1
    return checked


def load_real_instance(snapshot: Path = DEFAULT_SNAPSHOT) -> dict[str, object] | None:
    """Colour counts for the real graph, from the frozen case study if present.

    Falls back to recomputing from the pinned dataset; returns ``None`` when
    neither is available so the synthetic analysis can still run.
    """
    frozen = snapshot / "real_case_study.json"
    if frozen.exists():
        payload = json.loads(frozen.read_text(encoding="utf-8"))
        dataset = payload.get("dataset", {})
        return {
            "experiment": REAL_EXPERIMENT,
            "block": REAL_BLOCK,
            "n": int(dataset.get("n_courses", 0)),
            "p": float("nan"),
            "seed": -1,
            "wp_colors": int(payload["k_wp"]),
            "ds_colors": int(payload["k_ds"]),
            "clique_lower_bound": int(payload["clique_lower_bound"]),
        }

    dataset_path = ROOT / "data" / "external" / "StudentSubjectUnique.csv"
    if not dataset_path.exists():
        return None
    graph = load_real_dataset(dataset_path).graph
    return {
        "experiment": REAL_EXPERIMENT,
        "block": REAL_BLOCK,
        "n": graph.n,
        "p": float("nan"),
        "seed": -1,
        "wp_colors": welsh_powell(graph).num_colors,
        "ds_colors": dsatur(graph).num_colors,
        "clique_lower_bound": len(greedy_clique(graph)),
    }


def instance_metrics(frame: pd.DataFrame) -> pd.DataFrame:
    """Add the headroom and capture columns, after checking the bound is valid.

    A clique lower bound larger than a heuristic's colour count would mean the
    stored bound is wrong (or the colouring is invalid), so that case is fatal
    rather than reported.
    """
    out = frame.copy()
    wp = out["wp_colors"].astype(float)
    ds = out["ds_colors"].astype(float)
    lower = out["clique_lower_bound"].astype(float)

    violations = out[(wp < lower) | (ds < lower)]
    _require(
        violations.empty,
        "clique lower bound exceeds a heuristic colour count on "
        f"{len(violations)} instance(s): "
        + ", ".join(
            f"{row.experiment}/{row.block}/seed={row.seed}"
            for row in violations.head(5).itertuples(index=False)
        ),
    )

    headroom = wp - lower
    gain = wp - ds
    # An edgeless graph has k_WP = 0, where every percentage is undefined.
    wp_nonzero = wp.where(wp > 0)
    relative_headroom = headroom / wp_nonzero * 100.0
    relative_gain = gain / wp_nonzero * 100.0

    out["certified"] = headroom == 0
    out["absolute_headroom"] = headroom.astype(int)
    out["relative_headroom_pct"] = relative_headroom
    out["ds_gain"] = gain.astype(int)
    out["ds_relative_gain_pct"] = relative_gain
    # Zero headroom makes the ratio 0/0; mask it to NaN rather than dividing.
    out["capture_ratio"] = relative_gain / relative_headroom.where(relative_headroom > 0)
    return out


def _correlation(x: pd.Series, y: pd.Series) -> float:
    """Pearson correlation, NaN when it is undefined (too few points or constant)."""
    if len(x) < 2 or x.nunique(dropna=True) < 2 or y.nunique(dropna=True) < 2:
        return float("nan")
    return float(x.corr(y))


def _group_summary(experiment: str, block: str, subset: pd.DataFrame) -> dict[str, object]:
    """Aggregate one group of instances."""
    capture = subset["capture_ratio"].dropna()
    with_headroom = subset[subset["relative_headroom_pct"] > 0]
    # Group-level capture: total relative gain over total relative headroom.  It
    # weights instances by the slack available, unlike the unweighted mean of
    # per-instance ratios, so both are reported.
    pooled = float("nan")
    if len(with_headroom):
        pooled = float(
            with_headroom["ds_relative_gain_pct"].sum()
            / with_headroom["relative_headroom_pct"].sum()
        )
    return {
        "experiment": experiment,
        "block": block,
        "instances": int(len(subset)),
        "certified": int(subset["certified"].sum()),
        "certification_rate": float(subset["certified"].mean()),
        "mean_wp_colors": float(subset["wp_colors"].mean()),
        "mean_lower_bound": float(subset["clique_lower_bound"].mean()),
        "mean_headroom": float(subset["absolute_headroom"].mean()),
        "mean_relative_headroom_pct": float(subset["relative_headroom_pct"].mean()),
        "mean_ds_gain": float(subset["ds_gain"].mean()),
        "mean_ds_relative_gain_pct": float(subset["ds_relative_gain_pct"].mean()),
        # Capture ratio is only defined where there is headroom; the excluded
        # count is reported so the denominator of the mean stays visible.
        "capture_instances": int(len(capture)),
        "capture_excluded": int(len(subset) - len(capture)),
        "mean_capture_ratio": float(capture.mean()) if len(capture) else float("nan"),
        "median_capture_ratio": float(capture.median()) if len(capture) else float("nan"),
        "pooled_capture_ratio": pooled,
        "corr_headroom_gain": _correlation(subset["absolute_headroom"], subset["ds_gain"]),
        "corr_relative_headroom_gain": _correlation(
            subset["relative_headroom_pct"], subset["ds_relative_gain_pct"]
        ),
    }


def _summary_frame(rows: list[dict[str, object]]) -> pd.DataFrame:
    """Assemble the aggregate table with stable column order and rounding."""
    summary = pd.DataFrame(rows, columns=list(SUMMARY_COLUMNS))
    numeric = [column for column in SUMMARY_COLUMNS if column not in ("experiment", "block")]
    summary[numeric] = summary[numeric].astype(float).round(4)
    counts = ["instances", "certified", "capture_instances", "capture_excluded"]
    summary[counts] = summary[counts].astype(int)
    return summary


def summarise(frame: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    """Per-block, per-experiment and overall aggregates as three frames."""
    by_block = _summary_frame(
        [
            _group_summary(str(experiment), str(block), subset)
            for (experiment, block), subset in frame.groupby(["experiment", "block"], sort=True)
        ]
    )
    by_experiment = _summary_frame(
        [
            _group_summary(str(experiment), "(all)", subset)
            for experiment, subset in frame.groupby("experiment", sort=True)
        ]
    )
    overall = _summary_frame([_group_summary("(all)", "(all)", frame)])
    return by_block, by_experiment, overall


def _json_safe(value: object) -> object:
    """Replace non-finite floats with ``None`` so the output is valid JSON."""
    if isinstance(value, float) and not math.isfinite(value):
        return None
    return value


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--snapshot", type=Path, default=DEFAULT_SNAPSHOT)
    parser.add_argument("--outdir", type=Path, default=DEFAULT_OUTDIR)
    parser.add_argument("--quick", action="store_true", help="Experiment A only")
    args = parser.parse_args(argv)

    paired = load_paired(args.snapshot)
    checked = verify_clique_bounds(paired)
    print(f"clique bound recomputed on {checked} sampled instances: all match the audit")

    if args.quick:
        paired = paired[paired["experiment"] == "A"].copy()

    metrics = instance_metrics(paired)
    if not args.quick:
        real = load_real_instance(args.snapshot)
        if real is not None:
            metrics = pd.concat([metrics, instance_metrics(pd.DataFrame([real]))], ignore_index=True)
        else:
            print("real graph unavailable: Experiment C omitted")

    summary, by_experiment, overall = summarise(metrics)

    args.outdir.mkdir(parents=True, exist_ok=True)
    metrics[list(INSTANCE_COLUMNS)].to_csv(args.outdir / "bound_certification.csv", index=False)

    def _records(frame: pd.DataFrame) -> list[dict[str, object]]:
        return [
            {key: _json_safe(value) for key, value in row.items()}
            for row in frame.to_dict(orient="records")
        ]

    payload = {
        "source_snapshot": str(args.snapshot),
        "quick": bool(args.quick),
        "instances": int(len(metrics)),
        "real_graph_included": bool((metrics["experiment"] == REAL_EXPERIMENT).any()),
        "clique_verification_sample": checked,
        "definitions": {
            "certified": "k_WP == clique_lower_bound, so chi(G) = k_WP",
            "absolute_headroom": "k_WP - clique_lower_bound",
            "relative_headroom_pct": "100 * (k_WP - L) / k_WP",
            "capture_ratio": "ds_relative_gain_pct / relative_headroom_pct, NaN if headroom = 0",
            "pooled_capture_ratio": "sum(ds_relative_gain_pct) / sum(relative_headroom_pct) "
            "over instances with headroom > 0",
        },
        "by_block": _records(summary),
        "by_experiment": _records(by_experiment),
        "overall": _records(overall)[0],
        "notes": [
            "Capture ratios are averaged only over instances with headroom > 0; "
            "the excluded count is reported alongside each mean.",
            "A certified instance proves Welsh--Powell optimal, so no algorithm "
            "can improve on it there.",
        ],
    }
    (args.outdir / "bound_certification.json").write_text(
        json.dumps(payload, indent=2), encoding="utf-8"
    )

    display = pd.concat([summary, by_experiment, overall], ignore_index=True)[
        [
            "experiment",
            "block",
            "instances",
            "certified",
            "certification_rate",
            "mean_relative_headroom_pct",
            "mean_ds_relative_gain_pct",
            "capture_instances",
            "mean_capture_ratio",
            "pooled_capture_ratio",
        ]
    ]
    print(display.to_string(index=False))
    print(f"\nwrote {args.outdir / 'bound_certification.csv'}")
    print(f"wrote {args.outdir / 'bound_certification.json'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

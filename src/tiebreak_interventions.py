"""Controlled tie-breaking interventions on the enrolment graphs.

Why this module exists
----------------------
The manuscript reports that the ``small_program`` block's 30-of-30 tie does not
survive vertex relabelling, and offers an explanation: the generator numbers
courses in semester order, Welsh--Powell breaks ties by smallest vertex id, so
the induced ordering happens to align with the curriculum structure.  That
explanation was labelled a hypothesis because random relabelling destroys *all*
id-dependent structure at once, not only the semester alignment.

This module isolates the mechanism with targeted interventions.  Graph topology
and the degree sequence are never touched; only the mapping from course to
vertex id changes.  Five protocols:

``ascending``
    The generator's own numbering (the baseline already reported).
``descending``
    Ids reversed.  Tests whether the *direction* of the ordering matters, while
    preserving every within-semester adjacency relation exactly.
``shuffle_within_semester``
    Ids permuted independently inside each semester block.  Preserves the block
    order and the block sizes; destroys only the exact id order within a block.
``shuffle_blocks``
    Semester blocks permuted as units.  Preserves within-block order; changes
    only which block comes first.
``shuffle_all``
    A completely random permutation (equivalent to one draw from the existing
    relabelling study).

Interpretation is stated in advance and not chosen after the fact:

* If ``shuffle_within_semester`` alone collapses certification, the exact id
  order *inside* a semester is what matters, which supports the tie-break
  mechanism.
* If ``shuffle_blocks`` alone collapses it, the block ordering matters, which
  points at the degree structure induced by semester windows instead.
* If ``descending`` performs as well as ``ascending``, direction is irrelevant
  and only "adjacency of ids" matters.

Statistical unit
----------------
The graph is the unit of analysis, as everywhere else in this study: each
protocol yields one colour count per graph, and the comparison is paired across
protocols on the same graph.  Repeated draws within a randomised protocol are
averaged per graph before any aggregate is formed, and confidence intervals come
from a bootstrap that resamples graphs.

    python src/tiebreak_interventions.py
    python src/tiebreak_interventions.py --draws 20

Writes ``results/tiebreak_interventions.csv`` and
``results/tiebreak_interventions.json``.
"""

from __future__ import annotations

import argparse
import json
import random
import statistics
from pathlib import Path

import pandas as pd

from dsatur import dsatur
from enrollment_generator import SCENARIOS, generate_enrollment_instance
from exact_coloring import greedy_clique
from graph_generator import instance_seed
from graph_model import ConflictGraph
from welsh_powell import welsh_powell

RESULTS = Path("results")
#: Random draws per graph for the three randomised protocols.
DEFAULT_DRAWS = 20
#: Fixed seed for those draws.
DRAW_SEED = 20240517
#: Resamples for the graph-level clustered bootstrap.
BOOTSTRAP_RESAMPLES = 10_000
BOOTSTRAP_SEED = 20240517

_untimed = lambda: 0.0  # noqa: E731


def apply_ids(graph: ConflictGraph, order: list[int]) -> ConflictGraph:
    """Rebuild ``graph`` so that old vertex ``order[i]`` becomes new vertex ``i``."""
    inverse = [0] * len(order)
    for new, old in enumerate(order):
        inverse[old] = new
    return ConflictGraph.from_edges(
        graph.n, [(inverse[u], inverse[v]) for u, v in graph.edges()]
    )


def ascending_order(n: int, semesters: list[int]) -> list[int]:
    """The generator's own numbering."""
    return list(range(n))


def descending_order(n: int, semesters: list[int]) -> list[int]:
    """Reversed ids: keeps adjacency relations, reverses their direction."""
    return list(range(n - 1, -1, -1))


def _blocks(semesters: list[int]) -> dict[int, list[int]]:
    out: dict[int, list[int]] = {}
    for course, semester in enumerate(semesters):
        out.setdefault(semester, []).append(course)
    return out


def shuffle_within_semester(n: int, semesters: list[int], rng: random.Random) -> list[int]:
    """Permute ids inside each semester block; block order is untouched."""
    order: list[int] = []
    for semester in sorted(_blocks(semesters)):
        members = list(_blocks(semesters)[semester])
        rng.shuffle(members)
        order.extend(members)
    return order


def shuffle_blocks(n: int, semesters: list[int], rng: random.Random) -> list[int]:
    """Permute semester blocks as units; within-block order is untouched."""
    blocks = _blocks(semesters)
    keys = sorted(blocks)
    rng.shuffle(keys)
    order: list[int] = []
    for key in keys:
        order.extend(blocks[key])
    return order


def shuffle_all(n: int, semesters: list[int], rng: random.Random) -> list[int]:
    """A completely random permutation of all ids."""
    order = list(range(n))
    rng.shuffle(order)
    return order


PROTOCOLS = {
    "ascending": None,
    "descending": None,
    "shuffle_within_semester": shuffle_within_semester,
    "shuffle_blocks": shuffle_blocks,
    "shuffle_all": shuffle_all,
}
#: Protocols that are randomised and therefore averaged over ``draws``.
RANDOMISED = ("shuffle_within_semester", "shuffle_blocks", "shuffle_all")

#: Stable per-protocol stream identifiers.
#:
#: ``hash(name)`` is salted per process unless ``PYTHONHASHSEED`` is fixed, so it
#: cannot be used to derive a reproducible seed: two runs of the same script would
#: draw different permutations.  These explicit integers replace it, keeping the
#: permutation stream for a protocol a function of the documented seed alone.
PROTOCOL_STREAM = {
    "shuffle_within_semester": 1,
    "shuffle_blocks": 2,
    "shuffle_all": 3,
}


def measure(
    graph: ConflictGraph,
    semesters: list[int],
    *,
    draws: int,
    graph_seed: int,
) -> dict[str, object]:
    """Run both heuristics under every protocol for one graph."""
    record: dict[str, object] = {"n": graph.n}
    for name, sampler in PROTOCOLS.items():
        if sampler is None:
            order = (
                ascending_order(graph.n, semesters)
                if name == "ascending"
                else descending_order(graph.n, semesters)
            )
            relabelled = apply_ids(graph, order)
            record[f"{name}_wp"] = welsh_powell(relabelled, _untimed).num_colors
            record[f"{name}_ds"] = dsatur(relabelled, _untimed).num_colors
            record[f"{name}_certified"] = (
                record[f"{name}_wp"] == len(greedy_clique(relabelled))
            )
            continue

        wp_counts: list[int] = []
        ds_counts: list[int] = []
        certified: list[bool] = []
        rng = random.Random(instance_seed(DRAW_SEED, graph_seed, PROTOCOL_STREAM[name]))
        for _ in range(draws):
            relabelled = apply_ids(graph, sampler(graph.n, semesters, rng))
            wp = welsh_powell(relabelled, _untimed).num_colors
            ds = dsatur(relabelled, _untimed).num_colors
            wp_counts.append(wp)
            ds_counts.append(ds)
            certified.append(wp == len(greedy_clique(relabelled)))
        record[f"{name}_wp"] = statistics.fmean(wp_counts) if wp_counts else None
        record[f"{name}_ds"] = statistics.fmean(ds_counts) if ds_counts else None
        record[f"{name}_certified"] = (
            statistics.fmean(certified) if certified else None
        )
    return record


def clustered_bootstrap(values: list[float]) -> dict[str, float | int | None]:
    """Percentile bootstrap CI for a mean of one value per graph."""
    clean = [v for v in values if v is not None]
    if not clean:
        return {"n_graphs": 0, "mean": None, "ci_low": None, "ci_high": None}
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


def summarise(frame: pd.DataFrame) -> dict[str, object]:
    """Per-block and overall certification and win rates for every protocol."""
    rows: list[dict[str, object]] = []
    for (scenario,), group in frame.groupby(["scenario"], sort=True):
        rows.append(_summarise_group(group, scenario))
    overall = _summarise_group(frame, "(all)")
    return {"by_scenario": rows, "overall": overall}


def _summarise_group(group: pd.DataFrame, scenario: str) -> dict[str, object]:
    out: dict[str, object] = {"scenario": scenario, "graphs": int(len(group))}
    for name in PROTOCOLS:
        cert = clustered_bootstrap(group[f"{name}_certified"].tolist())
        ds_win = [
            1.0 if (ds is not None and wp is not None and ds < wp) else 0.0
            for wp, ds in zip(group[f"{name}_wp"], group[f"{name}_ds"], strict=True)
        ]
        out[name] = {
            "certified_rate": cert["mean"],
            "certified_ci": [cert["ci_low"], cert["ci_high"]],
            "ds_win_rate": statistics.fmean(ds_win) if ds_win else None,
            "mean_wp_colors": (
                statistics.fmean(group[f"{name}_wp"].dropna())
                if group[f"{name}_wp"].notna().any()
                else None
            ),
        }
    return out


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--results", type=Path, default=RESULTS)
    parser.add_argument("--draws", type=int, default=DEFAULT_DRAWS)
    args = parser.parse_args(argv)

    rows: list[dict[str, object]] = []
    for index, scenario in enumerate(SCENARIOS):
        for repetition in range(30):
            seed = instance_seed(7_000_000 + index, scenario.n_courses, repetition)
            instance = generate_enrollment_instance(scenario, seed)
            record = measure(
                instance.graph,
                instance.course_semester,
                draws=args.draws,
                graph_seed=seed,
            )
            record.update({"scenario": scenario.name, "seed": seed})
            rows.append(record)

    frame = pd.DataFrame(rows)
    summary = summarise(frame)
    summary["configuration"] = {
        "draws_per_randomised_protocol": args.draws,
        "draw_seed": DRAW_SEED,
        "bootstrap_resamples": BOOTSTRAP_RESAMPLES,
        "protocols": list(PROTOCOLS),
        "unit_of_analysis": "graph",
    }
    summary["notes"] = [
        "Topology and degree sequence are never altered; only the course-to-id map changes.",
        "descending preserves every adjacency relation and reverses only its direction.",
        "shuffle_within_semester preserves block order and block sizes.",
        "shuffle_blocks preserves within-block order and permutes blocks as units.",
        "Randomised protocols are averaged per graph before aggregation; the graph "
        "remains the unit of analysis and CIs resample graphs.",
    ]

    args.results.mkdir(parents=True, exist_ok=True)
    frame.to_csv(args.results / "tiebreak_interventions.csv", index=False)
    (args.results / "tiebreak_interventions.json").write_text(
        json.dumps(summary, indent=2), encoding="utf-8"
    )

    header = f"{'scenario':16s} {'graphs':>6s} " + " ".join(
        f"{name[:11]:>11s}" for name in PROTOCOLS
    )
    print(header + "   (certified %)")
    for row in summary["by_scenario"] + [summary["overall"]]:
        cells = " ".join(
            f"{100.0 * row[name]['certified_rate']:10.1f}%"
            if row[name]["certified_rate"] is not None
            else f"{'n/a':>11s}"
            for name in PROTOCOLS
        )
        print(f"{row['scenario']:16s} {row['graphs']:6d} {cells}")
    print(f"\nwrote {args.results / 'tiebreak_interventions.json'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

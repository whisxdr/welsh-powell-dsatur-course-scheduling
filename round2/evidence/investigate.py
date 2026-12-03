"""Round-2 independent evidence reconstruction from frozen raw rows (no printed outputs).

Reads: results/frozen/v7/{raw_results.csv,optimality.csv,bound_certification.csv,
relabel_certification.csv,relabel_robustness.csv,tiebreak_interventions.csv,
real_dataset.json}.
Writes: round2/evidence/reconstruction.json with explicitly named estimators.
"""
import csv
import json
import math
import statistics as st
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
F = ROOT / "results" / "frozen" / "v7"
OUT = Path(__file__).resolve().parent / "reconstruction.json"


def rows(name: str) -> list[dict]:
    with (F / name).open(encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


def num(x, default=None):
    if x in (None, "", "NA", "None"):
        return default
    return float(x)


def ci_mean(vals, resamples=20000, seed=20240517):
    """Percentile bootstrap CI for a mean, deterministic RNG, graph is unit."""
    import random
    if not vals:
        return None
    rng = random.Random(seed)
    n = len(vals)
    means = sorted(sum(rng.choices(vals, k=n)) / n for _ in range(resamples))
    return [means[int(0.025 * resamples)], means[int(0.975 * resamples) - 1]]


raw = rows("raw_results.csv")
opt = rows("optimality.csv")
bound = rows("bound_certification.csv")
relab = rows("relabel_certification.csv")
robust = rows("relabel_robustness.csv")
tie = rows("tiebreak_interventions.csv")
real = json.loads((F / "real_dataset.json").read_text(encoding="utf-8"))

A = [r for r in raw if r["experiment"] == "A"]
B = [r for r in raw if r["experiment"] == "B"]

result = {}
result["populations"] = {
    "A": len(A), "B": len(B), "synthetic_total": len(raw),
    "real_case": 1,
    "sum_attempted_exact": len(opt),
    "sum_bound_rows": len(bound),
    "sum_relab_rows": len(relab),
}

# --- N03: two different reduction estimators -------------------------------
def wp_mean_subset(rs):
    return sum(num(r["wp_colors"]) for r in rs) / len(rs)


def ds_mean_subset(rs):
    return sum(num(r["ds_colors"]) for r in rs) / len(rs)


def mean_relative(rs):
    vals = [num(r["reduction_pct"]) for r in rs]
    return sum(vals) / len(vals)


for label, rs in [("A", A), ("B", B), ("all", raw)]:
    wp, ds = wp_mean_subset(rs), ds_mean_subset(rs)
    w = sum(r["winner"] == "dsatur" for r in rs)
    t = sum(r["winner"] == "tie" for r in rs)
    l = sum(r["winner"] == "welsh_powell" for r in rs)
    result[f"reduction_{label}"] = {
        "n": len(rs),
        "mean_wp_colors": wp,
        "mean_ds_colors": ds,
        "ratio_of_means_reduction_pct": 100 * (wp - ds) / wp,
        "mean_of_per_graph_relative_reduction_pct": mean_relative(rs),
        "wins": w,
        "ties": t,
        "wp_wins": l,
    }

# --- N04: five distinct headroom/absorption estimators ---------------------
H_pos = []
for r in bound:
    wp, ds = num(r["wp_colors"]), num(r["ds_colors"])
    L = num(r["clique_lower_bound"])
    H = num(r["absolute_headroom"])
    D = num(r["ds_gain"])
    cap_v = num(r["capture_ratio"])
    if H is not None and H > 0:
        H_pos.append((wp, ds, L, H, D, cap_v))
cap = [x[5] for x in H_pos if x[5] is not None]
bound_H = [num(r["absolute_headroom"]) for r in bound]
bound_R = [num(r["relative_headroom_pct"]) for r in bound]
bound_D = [num(r["ds_gain"]) for r in bound]
bound_G = [num(r["ds_relative_gain_pct"]) for r in bound]
result["headroom_absorbers"] = {
    "positive_H_instances": len(H_pos),
    "mean_capture_ratio_among_positive_H": sum(cap) / len(cap) if cap else None,
    "capture_ratio_ci": ci_mean(cap) if cap else None,
    "capture_ratio_range": [min(cap), max(cap)] if cap else None,
    "mean_h_pct_all_bound_rows": sum(bound_R) / len(bound_R),
    "mean_R_pct_all_bound_rows": sum(bound_G) / len(bound_G),
    "ratio_of_mean_R_over_mean_h_all_bound_rows": sum(bound_G) / sum(bound_R),
    "ratio_of_sum_D_over_sum_H_colors_all_bound_rows": sum(bound_D) / sum(bound_H),
    "mean_h_pct_A_from_bound": sum(num(r["relative_headroom_pct"]) for r in bound if r["experiment"] == "A") / 600,
    "mean_gain_pct_A_from_bound": sum(num(r["ds_relative_gain_pct"]) for r in bound if r["experiment"] == "A") / 600,
    "ratio_of_mean_gain_over_mean_h_A": (
        sum(num(r["ds_relative_gain_pct"]) for r in bound if r["experiment"] == "A")
        / sum(num(r["relative_headroom_pct"]) for r in bound if r["experiment"] == "A")
    ),
    "ratio_of_mean_gain_over_mean_h_B": (
        sum(num(r["ds_relative_gain_pct"]) for r in bound if r["experiment"] == "B")
        / sum(num(r["relative_headroom_pct"]) for r in bound if r["experiment"] == "B")
    ),
    "mean_h_pct_A": sum(num(r["relative_headroom_pct"]) for r in bound if r["experiment"] == "A") / 600,
    "mean_gain_pct_A": sum(num(r["ds_relative_gain_pct"]) for r in bound if r["experiment"] == "A") / 600,
    "mean_h_pct_B": sum(num(r["relative_headroom_pct"]) for r in bound if r["experiment"] == "B") / 90,
    "mean_gain_pct_B": sum(num(r["ds_relative_gain_pct"]) for r in bound if r["experiment"] == "B") / 90,
    "estimator_names": [
        "mean h_pct", "mean R_pct", "ratio(mean R_pct, mean h_pct)",
        "mean rho among H>0", "ratio(sum D_colors, sum H_colors)"
    ],
    "note": "bound_certification.csv has 691 rows (A=600,B=90,C=1); positive-H ratios exclude zero-denominator rows; C is not part of A/B means above.",
}

# --- relabel estimator definitions (N07) -----------------------------------
A_block = Counter(r["scenario"] for r in A)
relab_by_block = defaultdict(list)
for r in relab:
    relab_by_block[r["block"]].append(r)
win_counts = Counter()
for r in A:
    win_counts[r["winner"]] += 1
result["relabel_estimators"] = {
    "A_base_from_raw": dict(win_counts),
    "A_base_ds_win_fraction": win_counts["dsatur"] / len(A),
    "A_relabelled_graph_mean_win_share": (
        sum(num(r["ds_win_share"]) for r in relab if r["experiment"] == "A") / 600
    ),
    "A_relabelled_graph_majority_count": sum(
        num(r["ds_win_share"]) > 0.5 for r in relab if r["experiment"] == "A"
    ),
    "B_relabelled_graph_mean_win_share_by_scenario": {
        b: sum(num(r["ds_win_share"]) for r in rs) / len(rs)
        for b, rs in relab_by_block.items() if b in {"small_program", "medium_program", "large_program"}
    },
    "note": "These are different statistics; graph-mean win share may be fractional and is not an integer count.",
}

# --- exact proof status (N12) ----------------------------------------------
by_block = defaultdict(lambda: {"attempted": 0, "proven": 0, "unproven": 0, "chi": 0.0})
for r in opt:
    b = by_block[(r["experiment"], r["block"])]
    b["attempted"] += 1
    if r["proven"].lower() == "true":
        b["proven"] += 1
    else:
        b["unproven"] += 1
    b["chi"] += num(r["chi"], 0)
result["exact_cells"] = {
    f"{e}|{blk}": {"attempted": v["attempted"], "proven": v["proven"], "unproven": v["unproven"],
                   "mean_chi_from_full_precision": v["chi"] / v["attempted"]}
    for (e, blk), v in sorted(by_block.items())
}
result["exact_overall"] = {
    "attempted": sum(v["attempted"] for v in by_block.values()),
    "proven": sum(v["proven"] for v in by_block.values()),
    "unproven": sum(v["unproven"] for v in by_block.values()),
    "not_attempted": len(raw) - sum(v["attempted"] for v in by_block.values()),
}

# --- N10 conditional lemma data check (edge counts only; not full structural proof)
small_m = [num(r["m"]) for r in raw if r["scenario"] == "small_program"]
result["small_program_edge_counts"] = {
    "n_graphs": len(small_m),
    "min_edges": min(small_m) if small_m else None,
    "max_edges": max(small_m) if small_m else None,
    "allowed_supergraph_max_edges": 87,
    "source": "results/frozen/v7/raw_results.csv column m; maximal graph 8*C(3,2)+7*3*3=87 per review N10 assumption",
}

# --- runtime aggregation (N06/G6) ------------------------------------------
rt_wp = [num(r["wp_time_median_s"]) for r in raw]
rt_ds = [num(r["ds_time_median_s"]) for r in raw]
result["runtime"] = {
    "ratio_of_mean_medians": (sum(rt_wp) / len(rt_wp)) / (sum(rt_ds) / len(rt_ds)),
    "mean_of_per_graph_ratios": sum(w / d for w, d in zip(rt_wp, rt_ds)) / len(rt_wp),
    "raw_repetitions_available": False,
    "available_field": "wp_time_median_s and ds_time_median_s; seven raw repetitions not in frozen CSV",
}

# --- real case --------------------------------------------------------------
density = 2 * real["n_edges"] / (real["n_courses"] * (real["n_courses"] - 1))
result["real_case"] = {
    "density_recomputed": density,
    "density_reported": real["density"],
    "match": abs(density - real["density"]) < 1e-6,
    "chi_proven": real.get("chromatic_number_proven"),
}

OUT.write_text(json.dumps(result, indent=2, ensure_ascii=False), encoding="utf-8")
print("wrote", OUT)
print(json.dumps({
    "A_ratio_of_means": result["reduction_A"]["ratio_of_means_reduction_pct"],
    "A_mean_per_graph": result["reduction_A"]["mean_of_per_graph_relative_reduction_pct"],
    "all_ratio_of_means": result["reduction_all"]["ratio_of_means_reduction_pct"],
    "all_mean_per_graph": result["reduction_all"]["mean_of_per_graph_relative_reduction_pct"],
    "exact": result["exact_overall"],
}, indent=2))

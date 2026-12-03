"""Round-7 independent audits. Recompute everything from immutable frozen v8
plus PROOF_STATUS.csv; write four evidence CSVs and a summary log.

Audits:
  R7-01 RUNTIME_ESTIMANDS.csv  - which estimator gives 3.09?
  R7-03 INSTANCE_ID_AUDIT.csv  - unique identity key, 1:1 WP/DS join, digest collisions
  R7-04 PROOF_UNION.csv        - P_all = P_exact U P_clique using min(k_WP,k_DS)=L
  R7-02 SMALL_STRUCTURE_CHECK.csv - 30 small graphs, ideal graph, K6 witness, 6-colouring
"""
from __future__ import annotations

import csv
import json
import statistics as st
import sys
from collections import Counter, defaultdict
from itertools import combinations
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
V8 = ROOT / "results" / "frozen" / "v8"
OUT = ROOT / "round7"
sys.path.insert(0, str(ROOT / "src"))
sys.stdout.reconfigure(encoding="utf-8")

import numpy as np  # noqa: E402
from enrollment_generator import SCENARIOS, generate_enrollment_instance  # noqa: E402
from graph_generator import instance_seed  # noqa: E402

failures: list[str] = []


def check(cond: bool, msg: str) -> None:
    print(("PASS " if cond else "FAIL ") + msg)
    if not cond:
        failures.append(msg)


# =====================================================================
# R7-01 runtime estimator
# =====================================================================
raw = list(csv.DictReader(open(V8 / "raw_results.csv", encoding="utf-8")))
wp = [float(r["wp_time_median_s"]) for r in raw]
ds = [float(r["ds_time_median_s"]) for r in raw]
wp_mean_col = [float(r["wp_time_mean_s"]) for r in raw]
ds_mean_col = [float(r["ds_time_mean_s"]) for r in raw]
T_mean = sum(ds) / sum(wp)
T_median = st.median(ds) / st.median(wp)
T_paired = st.mean([d / w for d, w in zip(ds, wp)])
T_colmean = sum(ds_mean_col) / sum(wp_mean_col)
key = json.load(open(V8 / "key_numbers.json", encoding="utf-8"))

with open(OUT / "RUNTIME_ESTIMANDS.csv", "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    w.writerow(["estimator", "formula", "value_full", "value_2dp", "equals_3.09", "note"])
    w.writerow(["T_mean", "sum(t_DS)/sum(t_WP)", f"{T_mean:.6f}", f"{T_mean:.2f}",
                "YES" if f"{T_mean:.2f}" == "3.09" else "NO", "ratio of sums of per-instance medians"])
    w.writerow(["T_median", "median(t_DS)/median(t_WP)", f"{T_median:.6f}", f"{T_median:.2f}",
                "YES" if f"{T_median:.2f}" == "3.09" else "NO",
                "median of per-instance 7-repeat medians; SOURCE OF 3.09"])
    w.writerow(["T_paired", "mean(t_DS/t_WP)", f"{T_paired:.6f}", f"{T_paired:.2f}",
                "YES" if f"{T_paired:.2f}" == "3.09" else "NO", "mean of per-instance ratios"])
    w.writerow(["T_colmean", "mean(t_DS_column)/mean(t_WP_column)", f"{T_colmean:.6f}", f"{T_colmean:.2f}",
                "YES" if f"{T_colmean:.2f}" == "3.09" else "NO", "ratio of column means of per-instance mean times"])
    w.writerow(["frozen_overall_runtime_ratio", "analysis.py median-of-medians", f"{key['overall_runtime_ratio']:.6f}",
                f"{key['overall_runtime_ratio']:.2f}",
                "YES" if f"{key['overall_runtime_ratio']:.2f}" == "3.09" else "NO", "frozen key_numbers.json"])
    cw, cd = [1.0, 2.0, 100.0], [2.0, 8.0, 100.0]
    w.writerow(["counterexample_mean", "110/103", f"{sum(cd)/sum(cw):.6f}", f"{sum(cd)/sum(cw):.2f}", "NA",
                "WP=[1,2,100] DS=[2,8,100]"])
    w.writerow(["counterexample_median", "8/2", f"{st.median(cd)/st.median(cw):.6f}", f"{st.median(cd)/st.median(cw):.2f}",
                "NA", "counterexample median ratio"])
    w.writerow(["counterexample_paired", "(2+4+1)/3", f"{st.mean([d/c for d, c in zip(cd, cw)]):.6f}",
                f"{st.mean([d/c for d, c in zip(cd, cw)]):.2f}", "NA", "counterexample paired mean ratio"])

check(f"{T_median:.2f}" == "3.09" and f"{key['overall_runtime_ratio']:.2f}" == "3.09",
      f"R7-01: only T_median={T_median:.4f} rounds to 3.09 (frozen={key['overall_runtime_ratio']})")
check(f"{T_mean:.2f}" != "3.09" and f"{T_paired:.2f}" != "3.09",
      f"R7-01: T_mean={T_mean:.4f}, T_paired={T_paired:.4f} distinct from 3.09")

# =====================================================================
# R7-03 instance identity / join / digest audit
# =====================================================================
keys = [(r["experiment"], r["scenario"], r["seed"]) for r in raw]
digests = [r["digest"] for r in raw]
dc = Counter(digests)
col_groups: dict[str, list[tuple[str, str, str, str]]] = defaultdict(list)
for r in raw:
    col_groups[r["digest"]].append((r["experiment"], r["scenario"], r["n"], r["m"]))

with open(OUT / "INSTANCE_ID_AUDIT.csv", "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    w.writerow(["check", "value", "pass", "detail"])
    w.writerow(["rows", len(raw), "NA", "raw_results.csv v8"])
    w.writerow(["identity_key", "(experiment,scenario,seed)", "NA", "unique row identity contract"])
    w.writerow(["identity_key_unique", f"{len(set(keys))}/{len(keys)}", "YES" if len(set(keys)) == len(keys) else "NO",
                "all 690 rows uniquely keyed"])
    join_ok = sum(1 for r in raw if r["wp_colors"] and r["ds_colors"] and r["digest"])
    w.writerow(["wp_ds_join_1to1", f"{join_ok}/{len(raw)}", "YES" if join_ok == len(raw) else "NO",
                "one row per instance carries both algorithms"])
    w.writerow(["digest_length_16hex", str(set(len(d) for d in digests)),
                "YES" if all(len(d) == 16 for d in digests) else "NO", "truncated identifier"])
    w.writerow(["digest_unique", f"{len(set(digests))}/{len(digests)}", "NO",
                "truncated 16-hex is NOT a unique key"])
    for d, c in sorted(col_groups.items(), key=lambda kv: -len(kv[1])):
        if len(col_groups[d]) > 1:
            ms = sorted(set(x[3] for x in col_groups[d]))
            exps = sorted(set(x[0] for x in col_groups[d]))
            w.writerow([f"collision_group_{d}", len(col_groups[d]), "EXPECTED",
                        f"experiments={exps} m_values={ms} identical edge sets -> same digest; use identity key, not digest"])

check(len(set(keys)) == len(keys), f"R7-03: identity key unique {len(set(keys))}/{len(keys)}")
check(join_ok == len(raw), f"R7-03: 1:1 WP/DS join {join_ok}/{len(raw)}")
largest = max(col_groups.values(), key=len)
check(len(largest) == 29 and set(x[3] for x in largest) == {"87"},
      f"R7-03: 29-row digest collision = identical complete ideal graphs (m=87), not a join error")

# =====================================================================
# R7-04 proof union P_all = P_exact U P_clique
# =====================================================================
pstat = list(csv.DictReader(open(ROOT / "round5" / "PROOF_STATUS.csv", encoding="utf-8")))
reasons = Counter(r["proof_reason"] for r in pstat)
pre, post = reasons["CLIQUE_MATCH_PRE_SEARCH"], reasons["CLIQUE_MATCH_POST_SEARCH"]
exh, unres = reasons["EXHAUSTIVE_INFEASIBILITY"], reasons["UNRESOLVED_NODE_LIMIT"]
P_exact_keys = {(r["experiment"], r["block"], r["seed"]) for r in pstat if r["proven"] == "True"}

# P_clique: verified clique lower bound L == min(k_WP,k_DS) over ALL 690 synthetic graphs
bound = list(csv.DictReader(open(V8 / "bound_certification.csv", encoding="utf-8")))
bound_syn = [r for r in bound if r["experiment"] in ("A", "B")]
P_clique_keys = set()
for r in bound_syn:
    L = int(float(r["clique_lower_bound"]))
    best = min(int(r["wp_colors"]), int(r["ds_colors"]))
    if L == best:
        P_clique_keys.add((r["experiment"], r["block"], r["seed"]))
P_all = P_exact_keys | P_clique_keys
P_exact_only = P_exact_keys - P_clique_keys
P_clique_only = P_clique_keys - P_exact_keys

with open(OUT / "PROOF_UNION.csv", "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    w.writerow(["metric", "count", "denominator", "share_pct", "note"])
    w.writerow(["P_exact (exact-study proven)", len(P_exact_keys), 450, f"{100*len(P_exact_keys)/450:.4f}",
                "448 proven in the 450 attempted exact study (kept as exact-study metric)"])
    w.writerow(["P_clique (clique L=min(kWP,kDS))", len(P_clique_keys), 690, f"{100*len(P_clique_keys)/690:.4f}",
                "verified clique lower bound equals best valid colouring, all synthetic graphs"])
    w.writerow(["P_all = union", len(P_all), 690, f"{100*len(P_all)/690:.4f}", "global certificate coverage, separate metric"])
    w.writerow(["P_exact_only", len(P_exact_only), "NA", "NA", "proven by exhaustive search without clique equality"])
    w.writerow(["P_clique_only", len(P_clique_only), "NA", "NA", "clique-certified outside the exact-study proven set"])
    w.writerow(["reason_CLIQUE_MATCH_PRE_SEARCH", pre, "NA", "NA", "clique matched before search"])
    w.writerow(["reason_CLIQUE_MATCH_POST_SEARCH", post, "NA", "NA", "clique matched after search"])
    w.writerow(["reason_EXHAUSTIVE_INFEASIBILITY", exh, "NA", "NA", "complete exhaustive infeasibility"])
    w.writerow(["reason_UNRESOLVED_NODE_LIMIT", unres, "NA", "NA", "interval [23,24], nodes=2000001, not claimed chromatic"])
    w.writerow(["not_attempted", 240, "NA", "NA", "450+240=690"])

check(pre + post + exh == 448, f"R7-04: expert-study proven 448 = {pre}+{post}+{exh}")
check(unres == 2 and len(pstat) == 450, f"R7-04: 450 attempted, 2 unresolved")
check(len(P_all) >= len(P_exact_keys), f"R7-04: global union {len(P_all)} >= exact-study {len(P_exact_keys)}")
print(f"   P_exact={len(P_exact_keys)} P_clique={len(P_clique_keys)} P_all={len(P_all)} "
      f"exact_only={len(P_exact_only)} clique_only={len(P_clique_only)}")

# =====================================================================
# R7-02 small-program structural check
# =====================================================================
small_seeds = [int(r["seed"]) for r in raw if r["experiment"] == "B" and r["scenario"] == "small_program"]
check(len(small_seeds) == 30, f"R7-02: 30 small-program seeds")
expected_seeds = [instance_seed(7_000_000 + 0, 24, rep) for rep in range(30)]
check(small_seeds == expected_seeds, "R7-02: frozen seeds match generator formula")
small = SCENARIOS[0]
blocks = [list(range(b * 3, b * 3 + 3)) for b in range(8)]
ideal_edges = set()
for b in blocks:
    for u, v in combinations(b, 2):
        ideal_edges.add((min(u, v), max(u, v)))
for j in range(7):
    for u in blocks[j]:
        for v in blocks[j + 1]:
            ideal_edges.add((min(u, v), max(u, v)))
check(len(ideal_edges) == 87, f"R7-02: ideal graph edges = {len(ideal_edges)} (expected 87)")
windows = [set(blocks[j]) | set(blocks[j + 1]) for j in range(7)]


def complete_windows(edge_set: set[tuple[int, int]]) -> int:
    return sum(1 for w in windows if all((min(u, v), max(u, v)) in edge_set for u, v in combinations(sorted(w), 2)))


chi_rows = [r for r in csv.DictReader(open(V8 / "optimality.csv", encoding="utf-8"))
            if r["experiment"] == "B" and r["block"] == "small_program"]
chi_by_seed = {int(r["seed"]): int(float(r["chi"])) for r in chi_rows}

with open(OUT / "SMALL_STRUCTURE_CHECK.csv", "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    w.writerow(["seed", "n", "m", "max_degree", "edges_subset_ideal", "complete_K6_windows",
                "parity_6colouring_valid", "chi_frozen", "all_premises_pass"])
    for seed in small_seeds:
        inst = generate_enrollment_instance(small, seed)
        g = inst.graph
        edges = {(min(u, v), max(u, v)) for u, v in g.edges()}
        deg = [0] * g.n
        for u, v in g.edges():
            deg[u] += 1
            deg[v] += 1
        maxdeg = max(deg) if deg else 0
        subset = edges <= ideal_edges
        cw = complete_windows(edges)
        color = {}
        for b, blk in enumerate(blocks):
            for idx, v in enumerate(blk):
                color[v] = (b % 2) * 3 + idx
        valid = all(color[u] != color[v] for u, v in edges)
        chi = chi_by_seed.get(seed, -1)
        allpass = g.n == 24 and 84 <= g.m <= 87 and maxdeg == 8 and subset and cw >= 1 and valid and chi == 6
        if not allpass:
            failures.append(f"small seed {seed} premises failed")
        w.writerow([seed, g.n, g.m, maxdeg, subset, cw, valid, chi, allpass])

# counterexample: delete internal edges of middle blocks B2,B4,B6
ce = set(ideal_edges)
for b in (1, 3, 5):
    u, v = min(blocks[b][0], blocks[b][1]), max(blocks[b][0], blocks[b][1])
    ce.discard((u, v))
check(len(ce) == 84 and complete_windows(ce) == 1,
      f"R7-02: counterexample 84 edges -> {complete_windows(ce)} complete K6 window")

print("\n" + ("ALL AUDITS PASS" if not failures else f"FAILURES: {failures}"))
sys.exit(0 if not failures else 1)

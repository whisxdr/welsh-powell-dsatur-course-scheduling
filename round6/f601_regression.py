"""Round-6 F6-01 regression: verify the corrected K6 structural lemma.

Regenerates the 30 Experiment-B small-program conflict graphs from frozen
seeds and checks every premise of the manuscript's structural explanation:

  1. n=24, m in [84,87], max degree 8;
  2. every edge lies inside some 2-semester window of the ideal graph G*
     (8 internal K3 + 7 adjacent K3xK3 blocks = 87 edges);
  3. at least one of the 7 adjacent-block windows induces a complete K6
     (the corrected union bound: <=3 missing edges each destroy <=2 windows
     => >= 7 - 2*3 = 1 window survives);
  4. the parity coloring (odd blocks colors 1,2,3; even blocks 4,5,6) is
     valid on all 30 graphs => chi <= 6;
  5. frozen optimality.csv reports chi = 6 for all 30 => chi = 6.

Also verifies the counterexample construction (delete one internal edge in
each of three middle blocks) leaves exactly one complete K6.
"""
from __future__ import annotations

import csv
import sys
from itertools import combinations
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

import numpy as np
from enrollment_generator import SCENARIOS, generate_enrollment_instance
from graph_generator import instance_seed
from graph_model import ConflictGraph

failures: list[str] = []


def check(cond: bool, msg: str) -> None:
    if not cond:
        failures.append(msg)


def max_degree(graph: ConflictGraph) -> int:
    deg = [0] * graph.n
    for u, v in graph.edges():
        deg[u] += 1
        deg[v] += 1
    return max(deg) if deg else 0


# reconstruct small_program seeds from frozen raw_results.csv
small_seeds: list[int] = []
with (ROOT / "results" / "frozen" / "v8" / "raw_results.csv").open(newline="", encoding="utf-8") as fh:
    for row in csv.DictReader(fh):
        if row["experiment"] == "B" and row["scenario"] == "small_program":
            small_seeds.append(int(row["seed"]))
check(len(small_seeds) == 30, f"expected 30 small seeds, got {len(small_seeds)}")
expected_seeds = [instance_seed(7_000_000 + 0, 24, rep) for rep in range(30)]
check(small_seeds == expected_seeds, "frozen seeds do not match generator formula")

small = SCENARIOS[0]
check(small.name == "small_program" and small.n_courses == 24, "small scenario params")

ideal_edges = set()
blocks = [list(range(b * 3, b * 3 + 3)) for b in range(8)]
for b in blocks:
    for u, v in combinations(b, 2):
        ideal_edges.add((min(u, v), max(u, v)))
for j in range(7):
    for u in blocks[j]:
        for v in blocks[j + 1]:
            ideal_edges.add((min(u, v), max(u, v)))
check(len(ideal_edges) == 87, f"ideal edge count {len(ideal_edges)} != 87")

windows = [set(blocks[j]) | set(blocks[j + 1]) for j in range(7)]


def complete_windows(edge_set: set[tuple[int, int]]) -> int:
    count = 0
    for w in windows:
        if all((min(u, v), max(u, v)) in edge_set for u, v in combinations(sorted(w), 2)):
            count += 1
    return count


m_values = []
complete_counts = []
for seed in small_seeds:
    inst = generate_enrollment_instance(small, seed)
    g = inst.graph
    m_values.append(g.m)
    check(g.n == 24, f"seed {seed}: n={g.n} != 24")
    check(84 <= g.m <= 87, f"seed {seed}: m={g.m} not in [84,87]")
    check(max_degree(g) == 8, f"seed {seed}: maxdeg={max_degree(g)} != 8")
    edges = {(min(u, v), max(u, v)) for u, v in g.edges()}
    check(edges <= ideal_edges, f"seed {seed}: edges outside ideal G*")
    cw = complete_windows(edges)
    complete_counts.append(cw)
    check(cw >= 1, f"seed {seed}: no complete K6 window (union bound violated)")
    # parity 6-coloring validity
    color = {}
    for b, blk in enumerate(blocks):
        for idx, v in enumerate(blk):
            color[v] = (b % 2) * 3 + idx
    check(all(color[u] != color[v] for u, v in edges), f"seed {seed}: parity 6-coloring invalid")

# frozen proven chi = 6 for all 30
chi6 = 0
with (ROOT / "results" / "frozen" / "v8" / "optimality.csv").open(newline="", encoding="utf-8") as fh:
    for row in csv.DictReader(fh):
        if row["experiment"] == "B" and row["block"] == "small_program":
            chi6 += int(float(row["chi"])) == 6
check(chi6 == 30, f"frozen chi=6 count {chi6} != 30")

# counterexample: delete internal edges of middle blocks B2,B4,B6 (0-indexed 1,3,5)
ce_edges = set(ideal_edges)
for b in (1, 3, 5):
    u, v = min(blocks[b][0], blocks[b][1]), max(blocks[b][0], blocks[b][1])
    ce_edges.discard((u, v))
check(len(ce_edges) == 84, f"counterexample edge count {len(ce_edges)} != 84")
check(complete_windows(ce_edges) == 1, f"counterexample complete windows != 1")

print(f"seeds=30 m_range=[{min(m_values)},{max(m_values)}] complete_windows_min={min(complete_counts)}")
print(f"chi6_frozen={chi6}/30 counterexample_edges={len(ce_edges)} counterexample_windows={complete_windows(ce_edges)}")
if failures:
    print("FAILURES:")
    for f in failures:
        print("  " + f)
    sys.exit(1)
print("F6-01 REGRESSION: ALL PASS")

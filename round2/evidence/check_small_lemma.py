"""Verify N10 conditional lemma on the 30 small-program graphs.
Checks generator support, edge counts, explicit K6 witnesses and parity coloring.
Reads frozen raw rows and the actual generator code; no new graphs are invented.
"""
import json
from pathlib import Path
import networkx as nx
import numpy as np

ROOT = Path(__file__).resolve().parents[2]
F = ROOT / "results" / "frozen" / "v7"
raw_rows = list(csv_read := __import__("csv").DictReader((F / "raw_results.csv").open(encoding="utf-8")))
small = [r for r in raw_rows if r["scenario"] == "small_program"]
manifest = json.loads((F / "run_manifest.json").read_text(encoding="utf-8"))
cfg = next(c for c in manifest["experiment_b_scenarios"] if c["name"] == "small_program")
W = cfg["window"]; S = cfg["n_semesters"]; per = cfg["n_courses"] // S
allowed = {(i, j) for i in range(24) for j in range(i + 1, 24)
           if max(i // per, j // per) - min(i // per, j // per) <= W - 1}
assert per == 3 and S == 8 and W == 2
max_edges = len(allowed)  # expected 8*C(3,2)+7*3*3 = 87

def semester(v): return v // per

def parity_coloring():
    c = {}
    for s in range(S):
        for j in range(per):
            c[s * per + j] = (s % 2) * per + j
    return c

pc = parity_coloring()
report = {"generator": cfg, "allowed_edges": max_edges,
          "parity_coloring_colors": len(set(pc.values())), "graphs": [], "all_pass": True}
for r in small:
    gid = r["digest"]
    g = nx.Graph(); g.add_nodes_from(range(24))
    # reconstruct edge set from frozen artifact when present; else record blocked
    edge_file = F / "graph_edges" / f"{gid}.json"
    if edge_file.exists():
        edges = json.loads(edge_file.read_text())["edges"]
    else:
        report["graphs"].append({"graph_id": gid, "status": "BLOCKED_EDGES_NOT_FROZEN",
                                 "m_reported": int(r["m"])})
        report["all_pass"] = False
        continue
    g.add_edges_from(tuple(e) for e in edges)
    support_ok = set(map(frozenset, map(tuple, g.edges()))) <= set(map(frozenset, allowed))
    proper = all(pc[u] != pc[v] for u, v in g.edges())
    cliques = [cl for cl in nx.find_cliques(g) if len(cl) >= 6]
    rep = {"graph_id": gid, "m": g.number_of_edges(), "support_ok": support_ok,
           "parity_proper": proper, "k6_witness": sorted(cliques[0]) if cliques else None,
           "chi_upper": len(set(pc.values())), "chi_lower": len(cliques[0]) if cliques else None}
    rep["pass"] = support_ok and proper and rep["chi_lower"] == 6
    report["all_pass"] &= rep["pass"]
    report["graphs"].append(rep)
out = Path(__file__).resolve().parent / "small_lemma_check.json"
out.write_text(json.dumps(report, indent=2), encoding="utf-8")
print(json.dumps({"allowed_edges": max_edges, "n_graphs": len(small),
                  "pass": sum(g.get("pass", False) for g in report["graphs"]),
                  "blocked": sum(g.get("status", "").startswith("BLOCKED") for g in report["graphs"]),
                  "all_pass": report["all_pass"]}, indent=2))

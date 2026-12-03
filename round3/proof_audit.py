"""Round-3 R02/R17: derive proof reasons from the frozen exact-solver records.

Reconstructs, for every attempted instance, which valid proof path the solver
used, and distinguishes node-limit from wall-clock-limit exhaustion.
Reads only frozen artefacts (read-only, no writes to results/).
"""

import csv
import json
from collections import Counter
from pathlib import Path

ROOT = Path(r"D:\.1Kuliah\Semester 3\MTK. Diskrit\project")
V7 = ROOT / "results" / "frozen" / "v7"
OUT = ROOT / "round3"
OUT.mkdir(exist_ok=True)

NODE_LIMIT = 2_000_000  # src/exact_coloring.py default node_limit
TIME_LIMIT_S = 60.0     # src/optimality_study.py configuration

opt = list(csv.DictReader(open(V7 / "optimality.csv", encoding="utf-8")))
print("optimality.csv rows:", len(opt))

records = []
for r in opt:
    lower = int(r["lower_bound"])
    upper = int(r["upper_bound"])
    nodes = int(r["nodes"])
    secs = float(r["exact_seconds"])
    proven = r["proven"] == "True"
    chi = r["chi"].strip()

    if proven:
        if nodes == 0 and lower == upper:
            reason = "CLIQUE_MATCH_PRE_SEARCH"
        elif lower == upper:
            reason = "CLIQUE_MATCH_POST_SEARCH"
        elif lower < upper:
            reason = "EXHAUSTIVE_INFEASIBILITY"
        else:
            reason = "INCONSISTENT_BOUNDS"
    else:
        if nodes > NODE_LIMIT:
            reason = "UNRESOLVED_NODE_LIMIT"
        elif secs >= TIME_LIMIT_S:
            reason = "UNRESOLVED_TIMEOUT"
        else:
            reason = "UNRESOLVED_OTHER"

    records.append(
        {
            "experiment": r["experiment"],
            "block": r["block"],
            "n": r["n"],
            "seed": r["seed"],
            "k_wp": r["k_wp"],
            "k_ds": r["k_ds"],
            "lower_bound": lower,
            "upper_bound": upper,
            "chromatic_number": chi,
            "proven": proven,
            "nodes": nodes,
            "exact_seconds": round(secs, 3),
            "proof_reason": reason,
        }
    )

c = Counter(x["proof_reason"] for x in records)
print("\nproof reasons:", dict(c))
print("attempted:", len(records))

inv = [x for x in records if x["lower_bound"] > x["upper_bound"]]
print("inverted bounds:", len(inv))

bad = [
    x
    for x in records
    if x["proven"] and not (x["lower_bound"] <= float(x["chromatic_number"]) <= x["upper_bound"])
]
print("proven records violating L<=chi<=U:", len(bad))

# proven must have chi == upper_bound (witness colouring validated)
bad2 = [x for x in records if x["proven"] and float(x["chromatic_number"]) != x["upper_bound"]]
print("proven records with chi != U:", len(bad2))

cells = {}
for x in records:
    key = f"{x['experiment']}/{x['block']}"
    d = cells.setdefault(
        key,
        {
            "attempted": 0,
            "proven": 0,
            "unresolved": 0,
            "CLIQUE_MATCH_PRE_SEARCH": 0,
            "CLIQUE_MATCH_POST_SEARCH": 0,
            "EXHAUSTIVE_INFEASIBILITY": 0,
            "UNRESOLVED_NODE_LIMIT": 0,
            "UNRESOLVED_TIMEOUT": 0,
        },
    )
    d["attempted"] += 1
    d["proven" if x["proven"] else "unresolved"] += 1
    d[x["proof_reason"]] += 1

print("\nper-cell accounting:")
for k in sorted(cells):
    print(" ", k, cells[k])

with open(OUT / "proof_status.csv", "w", newline="", encoding="utf-8") as fh:
    w = csv.DictWriter(fh, fieldnames=list(records[0].keys()))
    w.writeheader()
    w.writerows(records)
print("\nwrote", OUT / "proof_status.csv")

summary = {
    "solver": "src/exact_coloring.py:exact_chromatic",
    "node_limit": NODE_LIMIT,
    "time_limit_s": TIME_LIMIT_S,
    "attempted": len(records),
    "proven": sum(1 for x in records if x["proven"]),
    "unresolved": sum(1 for x in records if not x["proven"]),
    "benchmark_instances": 690,
    "not_attempted": 690 - len(records),
    "proof_reason_counts": dict(c),
    "per_cell": cells,
}
(OUT / "proof_status_summary.json").write_text(
    json.dumps(summary, indent=2), encoding="utf-8"
)
print(
    "proven:",
    summary["proven"],
    "unresolved:",
    summary["unresolved"],
    "not attempted:",
    summary["not_attempted"],
)

"""Round-3 audit: derive proof reasons, estimands, and claim values from frozen v7."""
import csv, json, collections
from pathlib import Path

ROOT = Path(r"D:\.1Kuliah\Semester 3\MTK. Diskrit\project")
V7 = ROOT / "results" / "frozen" / "v7"

opt = list(csv.DictReader(open(V7 / "optimality.csv", encoding="utf-8")))
print("=== R02/R17 PROOF REASONS (derived from data) ===")
reasons = collections.Counter()
for r in opt:
    lb, ub, prov, nodes = int(r["lower_bound"]), int(r["upper_bound"]), r["proven"] == "True", int(r["nodes"])
    if not prov:
        reasons["UNRESOLVED_INTERVAL"] += 1
    elif lb == ub:
        reasons["CLIQUE_MATCH" if nodes == 0 else "CLIQUE_MATCH_POST_SEARCH"] += 1
    else:
        reasons["EXHAUSTIVE_INFEASIBILITY"] += 1
print(dict(reasons))
exh = [r for r in opt if r["proven"] == "True" and int(r["lower_bound"]) < int(r["upper_bound"])]
print(f"proven-but-lower<upper (exhaustive proofs): {len(exh)}")
for r in exh[:5]:
    print("   ", r["experiment"], r["block"], "seed", r["seed"], "L", r["lower_bound"], "chi", r["chi"], "U", r["upper_bound"], "nodes", r["nodes"])
print("instances where lower>upper (invalid):", sum(1 for r in opt if int(r["lower_bound"]) > int(r["upper_bound"])))

print("\n=== R05 / R24 full-precision totals ===")
raw = list(csv.DictReader(open(V7 / "raw_results.csv", encoding="utf-8")))
print("raw cols:", list(raw[0].keys())[:16])
k = "k_wp" if "k_wp" in raw[0] else None
print("k_wp present:", bool(k))

print("\n=== graph_audit edge-set availability (R11, N10 lemma) ===")
ga = list(csv.DictReader(open(V7 / "graph_audit.csv", encoding="utf-8")))
print("cols:", list(ga[0].keys()))
print("rows:", len(ga))
small = [g for g in ga if g.get("experiment") == "B" or g.get("block", "").startswith("small")]
print("small-program rows:", len(small))
print("sample small:", small[0] if small else None)

print("\n=== key_numbers.json ===")
print(json.dumps(json.load(open(V7 / "key_numbers.json", encoding="utf-8")), indent=1)[:1500])

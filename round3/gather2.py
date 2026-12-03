"""Round-3: exact values needed for R01-R30 fixes."""
import csv, json, collections
from pathlib import Path

V7 = Path(r"D:\.1Kuliah\Semester 3\MTK. Diskrit\project\results\frozen\v7")

print("=== run_manifest.json ===")
rm = json.load(open(V7 / "run_manifest.json", encoding="utf-8"))
print(json.dumps(rm, indent=1)[:2500])

print("\n=== relabel_certification overall ===")
rc = json.load(open(V7 / "relabel_certification.json", encoding="utf-8"))
print(json.dumps(rc["overall"], indent=1)[:1800])
print("by_block B rows:")
for b in rc["by_block"]:
    if b.get("experiment") == "B":
        print(" ", b["block"], "graphs", b["graphs"],
              "base", b["certified_base_rate"], b["certified_base_ci"],
              "relab", b["certified_relabelled_rate"], b["certified_relabelled_ci"],
              "ds_win", b.get("ds_win_share_relabelled"))

print("\n=== B mean h and mean R from raw (R06) ===")
raw = list(csv.DictReader(open(V7 / "raw_results.csv", encoding="utf-8")))
# need experiment tag: use graph_audit to map (n,seed)->experiment
ga = list(csv.DictReader(open(V7 / "graph_audit.csv", encoding="utf-8")))
exp = {(g["n"], g["seed"]): g["experiment"] for g in ga}
lb = {(g["n"], g["seed"]): int(g["clique_lower_bound"]) for g in ga}
print("raw has seed?", "seed" in raw[0], "| cols:", list(raw[0].keys()))

opt = list(csv.DictReader(open(V7 / "optimality.csv", encoding="utf-8")))
print("\n=== optimality by_block B ===")
for r in opt[:1]:
    pass
bb = collections.defaultdict(lambda: {"att": 0, "prov": 0})
for r in opt:
    k = (r["experiment"], r["block"])
    bb[k]["att"] += 1
    if r["proven"] == "True":
        bb[k]["prov"] += 1
for k in sorted(bb):
    print(" ", k, bb[k])

print("\n=== headroom B/A means (for R06 ratio) ===")
hd = json.load(open(V7 / "headroom_decomposition.json", encoding="utf-8"))
for e in hd["by_experiment"]:
    print(" ", e["experiment"], "instances", e["instances"], "h_total", e["total_headroom_pct"])

print("\n=== key_numbers reductions by scenario ===")
kn = json.load(open(V7 / "key_numbers.json", encoding="utf-8"))
print(json.dumps({k: kn[k] for k in kn if "scenario" in k or "reduction" in k}, indent=1)[:1200])

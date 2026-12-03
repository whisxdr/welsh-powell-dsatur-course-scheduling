"""Round-3: gather every number needed to fix R01-R30."""
import csv, json, collections, statistics as st
from pathlib import Path

V7 = Path(r"D:\.1Kuliah\Semester 3\MTK. Diskrit\project\results\frozen\v7")
out = {}

# --- R08: Holm family for A (4 p-levels) from statistics.json ---
s = json.load(open(V7 / "statistics.json", encoding="utf-8"))
print("=== R08 Holm A family (from statistics.json by_probability) ===")
for p, d in s["by_probability"].items():
    w = d["colors_wilcoxon"]
    print(f"  p={p}: n_inst={d['instances']} raw_p={w['p_value']:.6e} holm={w.get('holm_adjusted_p')} sig={w.get('significant_holm')} r={w['rank_biserial']:.4f}")
print("=== by_scenario ===")
for k, d in s["by_scenario"].items():
    w = d.get("colors_wilcoxon", {})
    print(f"  {k}: n={d['instances']} ds_wins={d.get('dsatur_wins')} ties={d.get('ties')} wp_wins={d.get('wp_wins')} mean_red={d.get('mean_reduction_pct')} p={w.get('p_value')} r={w.get('rank_biserial')}")
print("=== secondary_status / family def ===")
print(" ", s.get("secondary_status"), "|", s.get("test"), "|", s.get("unit_of_analysis"))

# --- R12/R29: relabel per-graph records ---
print("\n=== R12/R29 relabel_certification.json keys ===")
rc = json.load(open(V7 / "relabel_certification.json", encoding="utf-8"))
print(" ", list(rc)[:10])
print(json.dumps(rc, indent=1)[:900])

print("\n=== R12 relabel_robustness.json ===")
rr = json.load(open(V7 / "relabel_robustness.json", encoding="utf-8"))
print(json.dumps(rr, indent=1)[:1500])

# --- R11 block structure ---
print("\n=== R11 tiebreak_interventions.json ===")
tb = json.load(open(V7 / "tiebreak_interventions.json", encoding="utf-8"))
print(json.dumps(tb, indent=1)[:1800])

# --- R16 per-cell counts, R24 counts A360/B88 ---
print("\n=== R16/R24 exact-subset counts ===")
opt = list(csv.DictReader(open(V7 / "optimality.csv", encoding="utf-8")))
print("  attempted", len(opt), "proven", sum(1 for r in opt if r["proven"] == "True"))
print("  by experiment:", collections.Counter(r["experiment"] for r in opt))
prov = [r for r in opt if r["proven"] == "True"]
print("  proven by experiment:", collections.Counter(r["experiment"] for r in prov))

# --- R05/R06 full precision ---
raw = list(csv.DictReader(open(V7 / "raw_results.csv", encoding="utf-8")))
print("\n=== R05/R06 full precision ===")
wp = [int(r["wp_colors"]) for r in raw]; ds = [int(r["ds_colors"]) for r in raw]
print(f"  sum kWP={sum(wp)} sum kDS={sum(ds)} reduction_of_means={100*(sum(wp)-sum(ds))/sum(wp):.6f}%")
print(f"  ratio sum kWP/sum kDS = {sum(wp)/sum(ds):.6f}")
print(f"  mean kWP={sum(wp)/len(wp):.6f} mean kDS={sum(ds)/len(ds):.6f}")

# --- R04: edgeless / zero-degree check ---
print("\n=== R04 edgeless / isolated checks ===")
ga = list(csv.DictReader(open(V7 / "graph_audit.csv", encoding="utf-8")))
print("  graphs with m==0:", sum(1 for g in ga if int(g["m"]) == 0))
print("  min m:", min(int(g["m"]) for g in ga), " min n:", min(int(g["n"]) for g in ga))

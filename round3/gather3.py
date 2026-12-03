"""Round-3: numbers for R07, R10, R12, R13, R29."""
import csv, json
from pathlib import Path

V7 = Path(r"D:\.1Kuliah\Semester 3\MTK. Diskrit\project\results\frozen\v7")
SRC = Path(r"D:\.1Kuliah\Semester 3\MTK. Diskrit\project\src")

print("=== R07: A relabelled DS-win numerator/denominator ===")
rc = json.load(open(V7 / "relabel_certification.json", encoding="utf-8"))
tot = 0.0
n = 0
for b in rc["by_block"]:
    if b.get("experiment") == "A":
        tot += b["ds_win_share_relabelled"] * b["graphs"]
        n += b["graphs"]
print(f"  A blocks n={n}, weighted mean ds_win_share_relabelled={tot/n:.6f}")
print(f"  -> (1/(600*20)) * sum(indicators) = {tot/n:.6f}; x600 = {tot/n*600:.2f}")

print("\n=== R10: tiebreak CIs all cells ===")
tb = json.load(open(V7 / "tiebreak_interventions.json", encoding="utf-8"))
print(" keys:", list(tb.keys()))
for sc in tb["by_scenario"]:
    print(" scenario:", sc["scenario"] if "scenario" in sc else sc.get("name"))
    for p in sc["protocols"]:
        print("   ", p["protocol"], "cert", round(p["certified_rate"], 4),
              "ci", [round(x, 4) for x in p["certified_ci"]],
              "ds_win", round(p["ds_win_rate"], 4),
              "mean_wp", round(p["mean_wp_colors"], 4))

print("\n=== R12/R29: relabel_robustness detail ===")
rr = json.load(open(V7 / "relabel_robustness.json", encoding="utf-8"))
print(" keys:", list(rr.keys()))
print(json.dumps(rr["overall"], indent=1))
if "per_graph" in rr:
    rows = rr["per_graph"]
    print(" per_graph rows:", len(rows), "keys:", list(rows[0].keys()))
    changed = [r for r in rows if r.get("winner_flip") or r.get("sign_change")]
    print(" graphs with sign change:", len(changed))

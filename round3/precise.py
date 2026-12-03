"""Round-3: precise values for R05-R07, R14, R24, R26."""
import csv, json, statistics as st
from pathlib import Path

V7 = Path(r"D:\.1Kuliah\Semester 3\MTK. Diskrit\project\results\frozen\v7")
raw = list(csv.DictReader(open(V7 / "raw_results.csv", encoding="utf-8")))

A = [r for r in raw if r["experiment"] == "A"]
B = [r for r in raw if r["experiment"] == "B"]

def stats(rows, label):
    wp = [int(r["wp_colors"]) for r in rows]
    ds = [int(r["ds_colors"]) for r in rows]
    red = [100 * (a - b) / a for a, b in zip(wp, ds)]
    ga = list(csv.DictReader(open(V7 / "graph_audit.csv", encoding="utf-8")))
    lb = {(g["n"], g["seed"]): int(g["clique_lower_bound"]) for g in ga}
    h = [100 * (a - lb[(r["n"], r["seed"])]) / a for r, a in zip(rows, wp) if (r["n"], r["seed"]) in lb]
    print(f"\n{label}: n={len(rows)}")
    print(f"  sum kWP={sum(wp)} sum kDS={sum(ds)}")
    print(f"  mean R (per-graph reduction) = {st.fmean(red):.6f}%")
    print(f"  reduction of means = {100*(sum(wp)-sum(ds))/sum(wp):.6f}%")
    print(f"  mean kWP={st.fmean(wp):.6f} mean kDS={st.fmean(ds):.6f}")
    print(f"  mean h = {st.fmean(h):.6f}%  (n_h={len(h)})")
    print(f"  ratio meanR/meanh = {st.fmean(red)/st.fmean(h):.6f} -> {100*st.fmean(red)/st.fmean(h):.2f}%")
    wins = sum(1 for a, b in zip(wp, ds) if a > b)
    ties = sum(1 for a, b in zip(wp, ds) if a == b)
    loss = sum(1 for a, b in zip(wp, ds) if b > a)
    print(f"  W/T/L (WP wins / tie / DS wins) = {wins}/{ties}/{loss}")
    return dict(n=len(rows), meanR=st.fmean(red), meanh=st.fmean(h))

stats(A, "A (600 random graphs)")
stats(B, "B (90 registration graphs)")
stats(raw, "ALL (690)")

# R07: relabelled win share numerator/denominator
rc = json.load(open(V7 / "relabel_certification.json", encoding="utf-8"))
print("\n=== R07 relabelled win share ===")
tot = 0.0
nb = 0
for b in rc["by_block"]:
    if b.get("experiment") == "B":
        print("  B", b["block"], "ds_win_share_relabelled", b["ds_win_share_relabelled"], "graphs", b["graphs"])
        tot += b["ds_win_share_relabelled"] * b["graphs"]
        nb += b["graphs"]
print(f"  B weighted mean = {tot/nb:.6f}  (x600 = {tot/nb*600:.1f})")

# R14: Table I small-program 82 vs 82.5
print("\n=== R14 relabel cert B rows (Table I precision) ===")
for b in rc["by_block"]:
    if b.get("experiment") == "B":
        print(f"  {b['block']}: base {100*b['certified_base_rate']:.4f}% relab {100*b['certified_relabelled_rate']:.4f}%")

# R26: Fig 1 right panel values
print("\n=== R26 figure values (mean h and mean R per experiment) ===")
hd = json.load(open(V7 / "headroom_decomposition.json", encoding="utf-8"))
for e in hd["by_experiment"]:
    print("  ", e["experiment"], "h", e["total_headroom_pct"])

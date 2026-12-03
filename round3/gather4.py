import csv, json
from pathlib import Path

V7 = Path(r"D:\.1Kuliah\Semester 3\MTK. Diskrit\project\results\frozen\v7")
rows = list(csv.DictReader(open(V7 / "relabel_certification.csv", encoding="utf-8")))
print("rows:", len(rows), "| cols:", len(rows[0]))

A = [r for r in rows if r["experiment"] == "A"]
B = [r for r in rows if r["experiment"] == "B"]
print("A:", len(A), "B:", len(B))

# R07: exact numerator for relabelled DS-win share on A
sA = sum(float(r["ds_win_share"]) for r in A)
print(f"\nR07: A sum(ds_win_share) = {sA:.4f} over {len(A)} graphs x20 = {sA*20:.1f} indicators / {len(A)*20} = {sA/len(A):.6f}")
print(f"     weighted mean = {sA/len(A):.6f} -> x600 = {sA/len(A)*600:.3f}")

# base certification counts
base_cert_A = sum(1 for r in A if r["certified_base"] == "True")
print(f"R07: A base certified graphs = {base_cert_A}/600 = {base_cert_A/600:.4f}")

# R12: small program: graphs certified at base but with at least one relabeling NOT certified
small = [r for r in B if r["block"] == "small_program"]
print(f"\nR12: small_program graphs = {len(small)}")
base_cert = [r for r in small if r["certified_base"] == "True"]
print(f"  certified at base = {len(base_cert)}")
fully = [r for r in base_cert if float(r["certified_relabelled_share"]) == 1.0]
print(f"  of those, certified in ALL 20 relabelings = {len(fully)}")
lose = [r for r in base_cert if float(r["certified_relabelled_share"]) < 1.0]
print(f"  of those, at least one relabeling NOT certified = {len(lose)}  <-- '30 dari 30 seri gugur'")
shares = sorted(float(r["certified_relabelled_share"]) for r in base_cert)
print("  per-graph relabelled certified share distribution:",
      "min", shares[0], "max", shares[-1], "mean", sum(shares)/len(shares))
# strict: zero certified relabelings
zero = [r for r in base_cert if float(r["certified_relabelled_share"]) == 0.0]
print(f"  graphs where NO relabeling is certified = {len(zero)}")

# how many graphs change win/tie/loss vs base (need base outcome) - use ds_win_share vs baseline sign
print("\nR29: B win/tie/loss")
base_w = sum(1 for r in B if float(r["ds_win_share"]) == 0 and float(r["wp_win_share"]) == 0)
print("  B graphs where all 20 relabelings tie:", base_w)

# per-block certified_relabelled share means (graph-weighted)
for blk in ("small_program", "medium_program", "large_program"):
    g = [r for r in B if r["block"] == blk]
    m = sum(float(r["certified_relabelled_share"]) for r in g) / len(g)
    b = sum(1 for r in g if r["certified_base"] == "True") / len(g)
    print(f"  {blk}: base {100*b:.1f}%  relabelled mean {100*m:.2f}%")

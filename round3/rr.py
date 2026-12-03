import json
from pathlib import Path

V7 = Path(r"D:\.1Kuliah\Semester 3\MTK. Diskrit\project\results\frozen\v7")
rr = json.load(open(V7 / "relabel_robustness.json", encoding="utf-8"))
print("top keys:", list(rr.keys()))
for k, v in rr.items():
    if isinstance(v, dict):
        print(k, "-> dict keys:", list(v.keys())[:12])
    elif isinstance(v, list):
        print(k, "-> list len", len(v), "first:", json.dumps(v[0])[:300] if v else None)
    else:
        print(k, "->", v)
print("\n--- overall ---")
print(json.dumps(rr.get("overall"), indent=1))
print("\n--- per_graph sample ---")
pg = rr.get("per_graph") or rr.get("graphs") or []
if pg:
    print("n rows", len(pg))
    print(json.dumps(pg[0], indent=1)[:800])
    flips = [r for r in pg if r.get("sign_changed") or r.get("winner_flip") or r.get("sign_change")]
    print("rows with flip flag:", len(flips))

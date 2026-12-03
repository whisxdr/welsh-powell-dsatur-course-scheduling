import json
from pathlib import Path

V7 = Path(r"D:\.1Kuliah\Semester 3\MTK. Diskrit\project\results\frozen\v7")
rc = json.load(open(V7 / "relabel_certification.json", encoding="utf-8"))
print("keys:", list(rc.keys()))
print("configuration:", json.dumps(rc.get("configuration"), indent=1))
print("notes:", json.dumps(rc.get("notes"), indent=1))
for b in rc["by_block"]:
    if b.get("experiment") == "B":
        print("\n---", b["block"])
        print(json.dumps(b, indent=1))

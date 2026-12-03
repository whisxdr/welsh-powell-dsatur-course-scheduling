import json
from pathlib import Path

V7 = Path(r"D:\.1Kuliah\Semester 3\MTK. Diskrit\project\results\frozen\v7")
tb = json.load(open(V7 / "tiebreak_interventions.json", encoding="utf-8"))
sc = tb["by_scenario"][0]
print("scenario keys:", list(sc.keys()))
print(json.dumps(sc, indent=1)[:1500])
print("--- notes ---")
print(json.dumps(tb["notes"], indent=1)[:900])
print("--- overall ---")
print(json.dumps(tb["overall"], indent=1)[:1200])
print("--- configuration ---")
print(json.dumps(tb["configuration"], indent=1)[:900])

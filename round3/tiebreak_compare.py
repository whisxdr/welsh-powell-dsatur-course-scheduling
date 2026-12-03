"""Round-3 R13/R19: compare frozen tiebreak table against a deterministic rerun.

The frozen v7 artefact was produced by a version of ``src/tiebreak_interventions.py``
that derived each protocol's RNG stream from ``hash(name) & 0xFFFF``.  CPython salts
``hash()`` per process, so those streams are not reproducible from source.  The
current source uses explicit ``PROTOCOL_STREAM`` ids; this script quantifies the
difference between the frozen table and a rerun of the corrected code.
"""

import json
from pathlib import Path

ROOT = Path(r"D:\.1Kuliah\Semester 3\MTK. Diskrit\project")
frozen = json.loads(
    (ROOT / "results" / "frozen" / "v7" / "tiebreak_interventions.json").read_text(encoding="utf-8")
)
rerun = json.loads((ROOT / "round3" / "scratch" / "tiebreak_interventions.json").read_text(encoding="utf-8"))

PROTOCOLS = ["ascending", "descending", "shuffle_within_semester", "shuffle_blocks", "shuffle_all"]


def index(summary: dict) -> dict:
    out = {}
    for row in summary["by_scenario"]:
        out[row["scenario"]] = row
    out["all"] = summary["overall"]
    return out


f_idx, r_idx = index(frozen), index(rerun)

print(f"{'scenario':10s} {'protocol':24s} {'frozen':>8s} {'rerun':>8s} {'delta_pp':>9s}  CI(frozen)")
worst = 0.0
for scenario in ("small_program", "medium_program", "large_program", "all"):
    for name in PROTOCOLS:
        f = 100.0 * f_idx[scenario][name]["certified_rate"]
        r = 100.0 * r_idx[scenario][name]["certified_rate"]
        lo, hi = f_idx[scenario][name]["certified_ci"]
        delta = r - f
        worst = max(worst, abs(delta))
        inside = "inside" if lo <= r / 100.0 <= hi else "OUTSIDE"
        print(
            f"{scenario:10s} {name:24s} {f:8.1f} {r:8.1f} {delta:+9.1f}  "
            f"[{100*lo:.1f},{100*hi:.1f}] {inside}"
        )

print(f"\nlargest absolute difference: {worst:.1f} percentage points")
print("draw_seed frozen:", frozen["configuration"]["draw_seed"], "rerun:", rerun["configuration"]["draw_seed"])

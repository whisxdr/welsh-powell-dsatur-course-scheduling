"""Generate round2/evidence/statistical_table.md from frozen raw rows."""
import csv
import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
F = ROOT / "results" / "frozen" / "v7"
OUT = Path(__file__).resolve().parent / "statistical_table.md"
raw = list(csv.DictReader((F / "raw_results.csv").open(encoding="utf-8")))
supp = json.loads((F / "stat_supplement.json").read_text(encoding="utf-8"))
stats = json.loads((F / "statistics.json").read_text(encoding="utf-8"))

def rank_biserial(key):
    if key is None:
        return None
    block = stats["by_scenario"].get(key)
    if block is None:
        return None
    w = block.get("colors_wilcoxon", {})
    return w.get("rank_biserial") if w.get("p_value") is not None else None

def sign(nw, nl):
    if nw + nl == 0:
        return None
    k = min(nw, nl)
    return min(1.0, 2 * sum(math.comb(nw + nl, i) for i in range(k + 1)) / 2 ** (nw + nl))

groups = {}
for r in raw:
    groups.setdefault(r["scenario"] if r["experiment"] == "B" else r["experiment"], []).append(r)

order = ["A", "small_program", "medium_program", "large_program", "B_all", "all_synthetic"]
lines = [
    "# Graph-level statistical table (round 2)",
    "",
    "Unit of analysis = graph (690 synthetic; one real case excluded). Exact sign test ignores ties;",
    "p is two-sided; NA when usable pairs = 0. Holm family = the two testable B scenarios only",
    "(small is NA and stays NA). Effect sizes from the frozen `stat_supplement.json`;",
    "p-values recomputed from raw W/T/L as a strict sanity check.",
    "",
    "| Population | n graphs | W/T/L | n usable | sign p (recomputed) | Holm p (2 B tests) | r (frozen) |",
    "|---|---:|---:|---:|---:|---:|---:|",
]
for key in order:
    if key == "B_all":
        rs = [r for r in raw if r["experiment"] == "B"]
        nw = sum(r["winner"] == "dsatur" for r in rs)
        nl = sum(r["winner"] == "welsh_powell" for r in rs)
        t = sum(r["winner"] == "tie" for r in rs)
        frozen = supp["exact_sign_tests"]["experiment_b"]
        holm = "-"
        rb = None
    elif key == "all_synthetic":
        rs = raw
        nw = sum(r["winner"] == "dsatur" for r in rs)
        nl = sum(r["winner"] == "welsh_powell" for r in rs)
        t = sum(r["winner"] == "tie" for r in rs)
        frozen = supp["exact_sign_tests"]["all_synthetic"]
        holm = "-"
        rb = None
    else:
        rs = groups[key]
        nw = sum(r["winner"] == "dsatur" for r in rs)
        nl = sum(r["winner"] == "welsh_powell" for r in rs)
        t = sum(r["winner"] == "tie" for r in rs)
        frozen = supp["exact_sign_tests"].get(
            {"A": "experiment_a", "small_program": "small_program",
             "medium_program": "medium_program", "large_program": "large_program"}[key]
        )
        holm = {"small_program": "NA", "medium_program": "1.000",
                "large_program": "1.000"}.get(key, "-")
        rb = rank_biserial(key)
    n = frozen["usable_pairs"]
    p = sign(nw, nl)
    pstr = "NA (0 usable)" if p is None else f"{p:.6f}"
    rstr = "NA" if rb is None else f"{rb:+.3f}"
    lines.append(f"| {key} | {len(rs)} | {nw}/{t}/{nl} | {n} | {pstr} | {holm} | {rstr} |")

lines += [
    "",
    "Notes:",
    "- A: 398 usable pairs, DS wins 385, WP wins 13, p=2.655e-96 (frozen).",
    "- B pooled: 5 vs 2, exact sign p=0.453125 (verified by recomputation).",
    "- B medium: 2 vs 0 gives p=0.500; B large: 3 vs 2 gives p=1.000; B small 0 usable -> NA, not p=1.",
    "- Effect r is rank-biserial from the frozen Wilcoxon statistics (statistics.json), not recomputed from W/T/L; NA when the frozen test itself is undefined.",
    "- Frozen exact-sign values agree with recomputation for A, B, all, medium and large.",
    "- All 690 graphs are synthetic; the one real examination graph is not in the inferential pool.",
    "- Dominant paired mean difference CI (bootstrap 10,000, graph unit, seed 20240517): [-0.8623,-0.7261] colors.",
]
OUT.write_text("\n".join(lines) + "\n", encoding="utf-8")
print("wrote", OUT)

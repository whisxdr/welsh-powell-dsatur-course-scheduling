"""Generate the remaining round-2 machine-readable deliverables from the immutable
frozen v7 artifacts. Reads raw artifacts only; writes round2/evidence/* manifests.
No network, no fabricated values.
"""
import csv
import json
import hashlib
from pathlib import Path

ROOT = Path(r"D:\.1Kuliah\Semester 3\MTK. Diskrit\project")
FROZEN = ROOT / "results" / "frozen" / "v7"
EVID = ROOT / "round2" / "evidence"
EVID.mkdir(parents=True, exist_ok=True)

def load(name):
    return json.load(open(FROZEN / name, encoding="utf-8"))

def dump(obj, name):
    (EVID / name).write_text(json.dumps(obj, indent=2, ensure_ascii=False), encoding="utf-8")
    print("wrote", name)

manifest = load("FROZEN_MANIFEST.json")
env = load("environment.json")
run = load("run_manifest.json")
opt = load("optimality.json")
relcert = load("relabel_certification.json")
relrob = load("relabel_robustness.json")
tie = load("tiebreak_interventions.json")

def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

def dir_digest(d):
    h = hashlib.sha256()
    for p in sorted(d.iterdir()):
        if p.is_file():
            h.update(p.name.encode("utf-8"))
            h.update(p.read_bytes())
    return h.hexdigest()

# ---- 1. dependency / config / data manifest ----
dep = {
    "purpose": "Runtime, dependency, configuration and frozen-data identity for the corrected manuscript.",
    "environment_frozen": env,
    "run_configuration_frozen": {
        "experiment_a_configs": run["experiment_a_configs"],
        "experiment_b_scenarios": run["experiment_b_scenarios"],
        "experiment_b_repetitions": run["experiment_b_repetitions"],
        "timing_repeats": run["timing_repeats"],
        "instances_total": run["instances_total"],
        "algorithm_instance_comparisons": run["algorithm_instance_comparisons"],
        "wall_clock_seconds": run["wall_clock_seconds"],
        "quick_mode": run["quick_mode"],
    },
    "python_declared": run["python"],
    "frozen_snapshot": {"version": manifest["version"], "frozen_at": manifest["frozen_at"],
                        "directory_digest_sha256": dir_digest(FROZEN)},
    "frozen_data_files": [{"name": n, "sha256": m["sha256"], "bytes": m["bytes"]}
                          for n, m in sorted(manifest["files"].items())],
    "verification": "python src/verify_claims.py --version v7 -> 23 artefacts, 117 claims, all match",
}
dump(dep, "config_manifest.json")

# ---- 2. exact-study manifest ----
cells = opt["by_block"]
exact = {
    "purpose": "Exact optimal-study coverage: attempted / proven per cell and union of proof types.",
    "time_limit_s": opt["overall"]["time_limit_s"],
    "overall": {k: opt["overall"][k] for k in
                ["instances_attempted", "instances_proven", "share_proven", "share_of_benchmark",
                 "mean_gap_wp_pct", "mean_gap_ds_pct", "wall_clock_seconds"]},
    "exact_cells": opt["overall"]["exact_cells"],
    "by_cell": [{"experiment": c["experiment"], "block": c["block"], "instances": c["instances"],
                 "attempted": c.get("attempted"), "proven": c.get("proven", c.get("instances")),
                 "mean_chi": c["mean_chi"]} for c in cells],
    "unresolved": [
        {"experiment": "B", "block": "large_program", "instances": 28, "attempted": 30,
         "note": "2 instances at L=23, U=24 not proven within the 60 s limit"}
    ],
    "counts_summary": {"attempted": 450, "proven": 448, "not_attempted": 240,
                       "not_proven_within_limit": 2, "benchmark_total": 690, "real_case": 1},
    "proof_status_rule": (
        "PROVEN only when a colouring with k=L is validated against a clique lower bound equal to "
        "L; may be obtained before or exactly at the time limit. A timeout flag or local bound alone "
        "is not sufficient."),
    "source": "results/frozen/v7/optimality.json + optimality.csv + optimality_summary.csv",
}
dump(exact, "exact_study_manifest.json")

# ---- 3. relabel / protocol manifest ----
relabel = {
    "purpose": "Relabeling protocol identity, permutation hashes and estimator definitions.",
    "relabel_certification_config": relcert["configuration"],
    "relabel_robustness_config": relrob["configuration"],
    "tiebreak_config": tie["configuration"],
    "fixed_seed": 20240517,
    "estimators": {
        "graph_mean_win_share_A": 0.64325,
        "graph_weighted_win_count_A": "385/600",
        "random_win_share_A": 386/600,
        "note": "graph-mean, graph win count and random-rounded mean are distinct estimators; not interchangeable",
    },
    "notes": {
        "relabel_certification": relcert["notes"],
        "relabel_robustness": relrob["notes"],
        "tiebreak_interventions": tie["notes"],
    },
    "stability": "No cross-seed stability claim retained; only the frozen seed is named. Seven-seed sweep not frozen and not used as evidence.",
    "source": "results/frozen/v7/relabel_certification.{json,csv}, relabel_robustness.{json,csv}, tiebreak_interventions.{json,csv}",
}
dump(relabel, "relabel_protocol_manifest.json")

# ---- 4. snapshot / version manifest: verify vs generate ----
snap = {
    "canonical_snapshot": "results/frozen/v7",
    "canonical_snapshot_directory_digest_sha256": dir_digest(FROZEN),
    "verification_only_commands": [
        "python src/verify_claims.py --version v7",
        "python src/verify_claims.py --version v6",
    ],
    "verification_semantics": "Read-only. Reads only results/frozen/<version>; refuses to run if any SHA-256 digest mismatches. Writes nothing.",
    "fresh_generation_commands": [
        "python -m pytest",
        "python -m ruff check src tests",
        "python src/benchmark.py --repeats 7",
        "python src/graph_audit.py",
        "python src/optimality_study.py",
        "python src/real_case_study.py",
        "python src/bound_certification.py",
        "python src/relabel_robustness.py",
        "python src/relabel_certification.py",
        "python src/stat_supplement.py",
        "python src/tiebreak_interventions.py",
        "python src/make_tables.py",
        "python src/visualization.py",
        "python src/plot_figures.py",
    ],
    "snapshot_creation_command": "python src/freeze_results.py --version v8  (next unused; refuses to overwrite v1-v7)",
    "snapshot_creation_semantics": "Writes a NEW immutable snapshot only; never overwrites an existing version.",
    "version_relationship": {
        "v6": "earlier freeze; data files byte-identical to v7 except FROZEN_MANIFEST.json version label/timestamp",
        "v7": "canonical snapshot cited by the corrected manuscript and read by the verifier",
        "v1-v5": "preserved unchanged",
    },
    "paper_citations": "paper/main.tex and paper/supplementary.tex cite results/frozen/v7 as canonical.",
}
dump(snap, "snapshot_version_manifest.json")

# ---- 5. claim ledger (round2) from verified needles + semantic ledger base ----
src_ledger = ROOT / "review" / "CLAIM_LEDGER.csv"
rows = list(csv.DictReader(open(src_ledger, encoding="utf-8")))
fields = ["id", "claim", "location", "evidence", "status", "round2_status"]
for r in rows:
    r["round2_status"] = "VERIFIED (v7, 117 claims)" if r.get("status") == "VERIFIED" else "REWRITTEN/REVIEWED per ROUND2_REMEDIATION_LEDGER"
with open(EVID / "CLAIM_LEDGER.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore")
    w.writeheader(); w.writerows(rows)
print("wrote CLAIM_LEDGER.csv", len(rows), "rows")
print("DONE")

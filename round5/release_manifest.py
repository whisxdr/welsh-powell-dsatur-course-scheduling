"""Build round5/RELEASE_MANIFEST.json with real SHA-256 of every release file."""
import hashlib, json, subprocess
from pathlib import Path
ROOT = Path(r"D:\.1Kuliah\Semester 3\MTK. Diskrit\project")
files = [
    "paper/main.pdf", "paper/supplementary.pdf",
    "paper/main.tex", "paper/supplementary.tex", "paper/references.bib",
    "src/make_tables.py", "src/analysis.py", "src/verify_claims.py",
    "src/tiebreak_interventions.py", "src/exact_coloring.py", "src/benchmark.py",
    "src/freeze_results.py",
    "paper/tables/tab_relabelcert.tex", "paper/tables/tab_certification.tex",
    "paper/tables/tab_adjusted.tex", "paper/tables/tab_size.tex",
    "paper/tables/tab_statsb.tex", "paper/tables/tab_stats.tex",
    "paper/tables/tab_tiebreak.tex", "paper/tables/tab_optimality.tex",
    "results/frozen/v8/FROZEN_MANIFEST.json",
    "results/frozen/v7/FROZEN_MANIFEST.json",
    "round5/ROUND5_FINDINGS.csv", "round5/ROUND5_CLOSURE.md",
    "round5/STATISTICAL_PLAN.md", "round5/PROOF_WITNESS_REPORT.md",
    "round5/RELABEL_REPRODUCIBILITY.md", "round5/CHANGELOG.md",
    "round5/REPRODUCE.md", "round5/COMMAND_LOG.md", "round5/RENDER_REPORT.md",
    "round5/CLAIM_LEDGER.csv", "round5/PROOF_STATUS.csv",
    "round5/regression_check.out", "round5/phase_a_check.out",
    "round5/pytest.log",
]
manifest, missing = {}, []
for rel in files:
    p = ROOT / rel
    if not p.is_file():
        missing.append(rel); continue
    manifest[rel] = {"sha256": hashlib.sha256(p.read_bytes()).hexdigest(), "bytes": p.stat().st_size}
head = subprocess.run(["git","rev-parse","HEAD"], cwd=ROOT, capture_output=True, text=True).stdout.strip()
out = {
    "release": "v8", "round": 5, "date": "2026-11-29",
    "baseline_commit": head,
    "decision": "HOLD",
    "gate_g10": "BLOCKED_MISSING_EVIDENCE",
    "frozen_versions_untouched": ["v1","v2","v3","v4","v5","v6","v7","v8"],
    "missing_files": missing,
    "file_count": len(manifest),
    "files": manifest,
}
(ROOT/"round5"/"RELEASE_MANIFEST.json").write_text(json.dumps(out, indent=2, ensure_ascii=False), encoding="utf-8")
print("files hashed:", len(manifest), "missing:", len(missing))

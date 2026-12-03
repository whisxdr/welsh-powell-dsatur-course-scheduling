"""Round-3 hash manifest: SHA-256 of every artefact the report cites.

Read-only over the repository; writes only ``round3/HASH_MANIFEST.json``.
"""

import hashlib
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(r"D:\.1Kuliah\Semester 3\MTK. Diskrit\project")
sys.stdout.reconfigure(encoding="utf-8")

TARGETS = [
    "paper/main.tex",
    "paper/supplementary.tex",
    "paper/main.pdf",
    "paper/supplementary.pdf",
    "paper/references.bib",
    "paper/tables/tab_stats.tex",
    "paper/tables/tab_relabelcert.tex",
    "paper/tables/tab_relabel.tex",
    "paper/tables/tab_optimality.tex",
    "paper/figures/fig_certified_headroom.pdf",
    "paper/figures/fig_runtime_growth.pdf",
    "paper/figures/fig_optimality.pdf",
    "paper/figures/fig_example.pdf",
    "src/verify_claims.py",
    "src/make_tables.py",
    "src/tiebreak_interventions.py",
    "src/exact_coloring.py",
    "src/analysis.py",
    "src/relabel_robustness.py",
    "src/relabel_certification.py",
    "src/freeze_results.py",
    "tests/test_exact_coloring.py",
    "tests/test_tiebreak_interventions.py",
    "results/frozen/v6/FROZEN_MANIFEST.json",
    "results/frozen/v7/FROZEN_MANIFEST.json",
    "results/frozen/v7/raw_results.csv",
    "results/frozen/v7/key_numbers.json",
    "results/frozen/v7/optimality.csv",
    "results/frozen/v7/optimality.json",
    "results/frozen/v7/bound_certification.json",
    "results/frozen/v7/headroom_decomposition.json",
    "results/frozen/v7/relabel_robustness.json",
    "results/frozen/v7/relabel_certification.json",
    "results/frozen/v7/stat_supplement.json",
    "results/frozen/v7/tiebreak_interventions.json",
    "results/frozen/v7/environment.json",
    "results/frozen/v7/run_manifest.json",
    "round3/PROOF_STATUS.csv",
    "round3/proof_status_summary.json",
    "round3/CLAIM_LEDGER.csv",
    "round3/REMEDIATION_REPORT.md",
    "round3/RELABEL_PROTOCOLS.md",
    "round3/STATISTICAL_ESTIMANDS.md",
    "round3/REPRODUCE.md",
    "round3/pytest.log",
    "round3/verify_v6.log",
    "round3/verify_v7.log",
]


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(1 << 20), b""):
            digest.update(chunk)
    return digest.hexdigest()


entries = []
for rel in TARGETS:
    path = ROOT / rel
    if path.exists():
        entries.append({"path": rel, "bytes": path.stat().st_size, "sha256": sha256(path)})
    else:
        entries.append({"path": rel, "bytes": None, "sha256": None, "status": "MISSING"})

try:
    git_head = subprocess.run(
        ["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True, text=True, timeout=20
    ).stdout.strip()
    git_status = subprocess.run(
        ["git", "status", "--porcelain"], cwd=ROOT, capture_output=True, text=True, timeout=30
    ).stdout
    dirty_files = [line for line in git_status.splitlines() if line.strip()]
except (OSError, subprocess.SubprocessError):  # pragma: no cover - environment dependent
    git_head, dirty_files = None, []

manifest = {
    "generated_by": "round3/hash_manifest.py",
    "git_head": git_head,
    "git_dirty_file_count": len(dirty_files),
    "note": (
        "Frozen snapshots v1-v7 are unchanged by this round: only the v6 and v7 "
        "manifest files are hashed here, and both still verify through "
        "src/verify_claims.py --version v6/v7."
    ),
    "files": entries,
}

out = ROOT / "round3" / "HASH_MANIFEST.json"
out.write_text(json.dumps(manifest, indent=2), encoding="utf-8")
missing = [e["path"] for e in entries if e["sha256"] is None]
print("hashed", len(entries) - len(missing), "files")
print("missing:", missing)
print("git head:", git_head, "| dirty files:", len(dirty_files))
print("wrote", out)

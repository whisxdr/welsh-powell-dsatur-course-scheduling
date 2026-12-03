import hashlib
import json
import subprocess
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(r"D:\.1Kuliah\Semester 3\MTK. Diskrit\project")

TARGETS = [
    "paper/main.pdf", "paper/supplementary.pdf",
    "paper/main.tex", "paper/supplementary.tex", "paper/references.bib",
    "paper/tables/tab_stats.tex", "paper/tables/tab_size.tex",
    "paper/tables/tab_statsb.tex", "paper/tables/tab_adjusted.tex",
    "paper/tables/tab_tiebreak.tex", "paper/tables/tab_certification.tex",
    "paper/tables/tab_relabelcert.tex", "paper/tables/tab_relabel.tex",
    "paper/tables/tab_optimality.tex",
    "paper/figures/fig_certified_headroom.pdf", "paper/figures/fig_runtime_growth.pdf",
    "paper/figures/fig_optimality.pdf", "paper/figures/fig_example.pdf",
    "src/analysis.py", "src/make_tables.py", "src/tiebreak_interventions.py",
    "src/verify_claims.py", "src/exact_coloring.py", "src/freeze_results.py",
    "tests/test_tiebreak_interventions.py", "tests/test_exact_coloring.py",
    "results/frozen/v6/FROZEN_MANIFEST.json",
    "results/frozen/v7/FROZEN_MANIFEST.json",
    "results/frozen/v8/FROZEN_MANIFEST.json",
    "round4/ROUND4_CLOSURE.md", "round4/ROUND4_FINDINGS.csv",
    "round4/CLAIM_LEDGER.csv", "round4/PROOF_STATUS.csv",
    "round4/STATISTICAL_PLAN.md", "round4/RELABEL_PROTOCOLS.md",
    "round4/REPRODUCE.md", "round4/COMMAND_LOG.md", "round4/PDF_VISUAL_QA.md",
    "round4/pytest.log", "round4/compare_v7.out", "round4/paired_contrast.out",
]

files = {}
missing = []
for rel in TARGETS:
    p = ROOT / rel
    if not p.is_file():
        missing.append(rel)
        continue
    data = p.read_bytes()
    files[rel] = {
        "sha256": hashlib.sha256(data).hexdigest(),
        "bytes": len(data),
    }

head = subprocess.run(
    ["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True, text=True
).stdout.strip()
dirty = subprocess.run(
    ["git", "status", "--porcelain"], cwd=ROOT, capture_output=True, text=True
).stdout.strip().splitlines()

manifest = {
    "round": 4,
    "generated_at": datetime.now(timezone.utc).isoformat(),
    "git_head": head,
    "git_dirty_file_count": len(dirty),
    "canonical_snapshot": "results/frozen/v8",
    "decision": "HOLD",
    "gate_g10": "BLOCKED",
    "files": files,
    "missing": missing,
    "note": "v1-v7 frozen snapshots are byte-immutable; v8 differs from v7 in 4 artefacts. No submission performed.",
}

out = ROOT / "round4" / "RELEASE_MANIFEST.json"
out.write_text(json.dumps(manifest, indent=2, ensure_ascii=False), encoding="utf-8")
print("wrote", out)
print("files", len(files), "missing", len(missing))
for m in missing:
    print("MISSING", m)

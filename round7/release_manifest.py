"""Round-7 release manifest: hashes of deliverables, sources, PDFs and frozen canonical."""
import hashlib
import json
import subprocess
from datetime import datetime, timezone, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

TARGETS = [
    # final PDFs
    "paper/main.pdf", "paper/supplementary.pdf",
    # canonical frozen manifests (immutable)
    "results/frozen/v8/FROZEN_MANIFEST.json", "results/frozen/v7/FROZEN_MANIFEST.json",
    "results/frozen/v6/FROZEN_MANIFEST.json",
    # sources changed this round
    "src/plot_figures.py", "src/visualization.py", "src/make_tables.py",
    "src/verify_claims.py", "src/analysis.py",
    # manuscripts
    "paper/main.tex", "paper/supplementary.tex",
    # figures (regenerated B&W)
    "paper/figures/fig_certified_headroom.pdf", "paper/figures/fig_runtime_growth.pdf",
    "paper/figures/fig_optimality.pdf", "paper/figures/fig_example.pdf",
    "paper/figures/fig_density_effect.pdf", "paper/figures/fig_size_effects.pdf",
    "paper/figures/fig_outcomes.pdf", "paper/figures/fig_relabel_robustness.pdf",
    # generated tables
    "paper/tables/tab_relabelcert.tex", "paper/tables/tab_adjusted.tex",
    "paper/tables/tab_certification.tex", "paper/tables/tab_statsb.tex",
    "paper/tables/tab_tiebreak.tex", "paper/tables/tab_optimality.tex",
    # round7 deliverables
    "round7/FINDINGS.md", "round7/RELEASE_GATES.md", "round7/MONOCHROME_VISUAL_AUDIT.csv",
    "round7/RUNTIME_ESTIMANDS.csv", "round7/INSTANCE_ID_AUDIT.csv",
    "round7/PROOF_UNION.csv", "round7/SMALL_STRUCTURE_CHECK.csv",
    "round7/CLAIM_LEDGER.csv", "round7/PROOF_STATUS.csv",
    "round7/STATISTICAL_PLAN.md", "round7/CHANGELOG.md", "round7/REPRODUCE.md",
    "round7/COMMAND_LOG.md", "round7/RENDER_REPORT.md",
    "round7/pytest.log", "round7/verify_v8.log", "round7/audit.out", "round7/bw_check.out",
]

files = {}
missing = []
for rel in TARGETS:
    p = ROOT / rel
    if not p.is_file():
        missing.append(rel)
        continue
    b = p.read_bytes()
    files[rel] = {"sha256": hashlib.sha256(b).hexdigest(), "bytes": len(b)}

head = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT).decode().strip()
dirty = subprocess.check_output(["git", "status", "--porcelain"], cwd=ROOT).decode().splitlines()
now = datetime.now(timezone(timedelta(hours=7))).isoformat()

manifest = {
    "round": 7,
    "canonical_snapshot": "v8",
    "frozen_snapshots_immutable": "v1-v8 (no snapshot rewritten this round)",
    "generated_at": now,
    "git_head": head,
    "git_dirty_file_count": len(dirty),
    "decision": "HOLD_EVIDENCE",
    "gate_g10": "BLOCKED_EVIDENCE (independent reviewer not available in session)",
    "file_count": len(files),
    "missing_count": len(missing),
    "missing": missing,
    "files": files,
}

out = ROOT / "round7" / "RELEASE_MANIFEST.json"
out.write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
print("wrote", out, "files:", len(files), "missing:", len(missing))
if missing:
    print("MISSING:", missing)

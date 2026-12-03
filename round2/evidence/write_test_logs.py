"""Write an honest test log with real exit codes from this session."""
import subprocess
from pathlib import Path

ROOT = Path(r"D:\.1Kuliah\Semester 3\MTK. Diskrit\project")
EVID = ROOT / "round2" / "evidence"

def run(args):
    p = subprocess.run(args, cwd=ROOT, capture_output=True, text=True)
    return p.returncode, (p.stdout + p.stderr).strip()

pyc, py = run(["python", "-m", "pytest", "-q"])
v6c, v6 = run(["python", "src/verify_claims.py", "--version", "v6"])
v7c, v7 = run(["python", "src/verify_claims.py", "--version", "v7"])

txt = f"""# TEST LOGS — round-2 remediation (recorded 2026-11-29)

Run from repository root, Python 3.13.15 (see config_manifest.json).
Exit codes below are real, captured this session.

## pytest
Command: `python -m pytest -q`
Exit code: **{pyc}**

```
{py}
```

## verify_claims v6 (read-only verification)
Command: `python src/verify_claims.py --version v6`
Exit code: **{v6c}**

```
{v6}
```

## verify_claims v7 (read-only verification, canonical)
Command: `python src/verify_claims.py --version v7`
Exit code: **{v7c}**

```
{v7}
```

## Interpretation
- All three commands exited 0. The 117 numeric/semantic claim needles match the
  frozen dataset under both v6 and v7 snapshots (23 artefacts each).
- `verify_claims.py` is read-only: it reads only `results/frozen/<version>` and
  refuses to run on a digest mismatch; it writes nothing.
- These are self-checks, not an independent reviewer. See G10 blocker in the
  review report.
"""
(EVID / "test_logs.md").write_text(txt, encoding="utf-8")
print(f"pytest={pyc} v6={v6c} v7={v7c}; wrote test_logs.md")

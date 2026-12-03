"""Q03: regenerate the affected intervention experiment twice in clean processes.

Run 1 and run 2 use different PYTHONHASHSEED values.  If the fixed seeding is
correct the two outputs must be byte-identical, which is exactly what the
historical ``hash(name)`` seeding could not guarantee.
"""
from __future__ import annotations

import hashlib
import os
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRATCH = ROOT / "round4"


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def run(tag: str, hashseed: str) -> Path:
    out = SCRATCH / f"run_{tag}"
    if out.exists():
        shutil.rmtree(out)
    out.mkdir(parents=True)
    env = dict(os.environ)
    env["PYTHONHASHSEED"] = hashseed
    env["PYTHONIOENCODING"] = "utf-8"
    cmd = [sys.executable, "src/tiebreak_interventions.py", "--results", str(out)]
    print(f"[run {tag}] PYTHONHASHSEED={hashseed} -> {out}", flush=True)
    proc = subprocess.run(cmd, cwd=ROOT, env=env, capture_output=True, text=True)
    print(f"[run {tag}] exit {proc.returncode}", flush=True)
    if proc.returncode != 0:
        print(proc.stdout[-3000:], flush=True)
        print(proc.stderr[-3000:], flush=True)
    return out


def main() -> int:
    a = run("a", "1")
    b = run("b", "2")
    print("\n=== determinism across processes ===", flush=True)
    ok = True
    for name in ("tiebreak_interventions.csv", "tiebreak_interventions.json"):
        ha, hb = sha(a / name), sha(b / name)
        same = ha == hb
        ok &= same
        print(f"  {name:32s} {ha[:16]} vs {hb[:16]}  identical={same}", flush=True)
    print(f"\nDETERMINISTIC={ok}", flush=True)

    if ok:
        # Promote run a into the working results directory so a new immutable
        # snapshot can be frozen from it.
        for name in ("tiebreak_interventions.csv", "tiebreak_interventions.json"):
            shutil.copy2(a / name, ROOT / "results" / name)
        print("promoted run a into results/", flush=True)
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())

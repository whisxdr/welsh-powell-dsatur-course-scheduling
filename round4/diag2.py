"""Round-4 diagnostics part 2: B-only paired contrast, tiebreak provenance, Q07/Q09 wording."""
from __future__ import annotations

import json
import random
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
V7 = ROOT / "results" / "frozen" / "v7"


def boot(vals, resamples=10000, seed=20240517):
    rng = random.Random(seed)
    n = len(vals)
    means = sorted(sum(vals[rng.randrange(n)] for _ in range(n)) / n for _ in range(resamples))
    return means[int(0.025 * resamples)], means[int(0.975 * resamples) - 1]


def main() -> None:
    df = pd.read_csv(V7 / "relabel_certification.csv")
    b = df[df["experiment"] == "B"].copy()
    print("=== Q04: Experiment B paired protocol contrast (N=90) ===")
    base = b["certified_base"].astype(float)
    rel = b["certified_relabelled_share"].astype(float)
    d = (rel - base).tolist()
    lo, hi = boot(d)
    print(f"  N              = {len(b)}")
    print(f"  P_original     = {base.mean():.6f}  ({100*base.mean():.2f}%)")
    print(f"  P_random       = {rel.mean():.6f}  ({100*rel.mean():.2f}%)")
    print(f"  Delta paired   = {100*sum(d)/len(d):.4f} pp")
    print(f"  Delta CI 95%   = [{100*lo:.4f}, {100*hi:.4f}] pp")
    print(f"  graphs never certified under any of 20 relabelings = {(rel==0).sum()}")
    print(f"  graphs certified under all 20                      = {(rel==1).sum()}")
    print(f"  graphs with >=1 failed relabeling                  = {(rel<1).sum()}")
    # algebraic identity check: pooled == mean of graph means
    pooled = b["certified_relabelled_share"].sum() / len(b)
    print(f"  identity check: mean-of-means {rel.mean():.10f} vs pooled {pooled:.10f}")

    print()
    print("=== Q05: tiebreak_interventions.json ===")
    tj = V7 / "tiebreak_interventions.json"
    obj = json.loads(tj.read_text(encoding="utf-8"))
    print("  top keys:", list(obj))
    print("  configuration:", json.dumps(obj.get("configuration"), indent=2))
    for k, v in obj.items():
        if k in ("configuration", "notes"):
            continue
        print(f"  -- {k}")
        print("    ", json.dumps(v, indent=2)[:900])

    print()
    print("=== Q05: tiebreak CSV head ===")
    tc = V7 / "tiebreak_interventions.csv"
    if tc.exists():
        t = pd.read_csv(tc)
        print("  columns:", list(t.columns))
        print("  rows:", len(t))
        print(t.head(8).to_string())
    else:
        print("  MISSING", tc)


if __name__ == "__main__":
    main()

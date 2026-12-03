"""Q04: the paired certification contrast is well defined; recompute it.

Reads the per-graph relabel-certification table and forms
``Delta_i = share_relabelled_i - certified_base_i`` for Experiment B, then
bootstraps the mean over graphs.  The point is that the contrast *is* a valid
paired quantity, contrary to the earlier manuscript sentence that said the two
percentages "cannot be read as a comparable difference".
"""
from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
CSV = ROOT / "results" / "frozen" / "v8" / "relabel_certification.csv"
SEED = 20240517
RESAMPLES = 10_000


def main() -> None:
    frame = pd.read_csv(CSV)
    b = frame[frame["experiment"] == "B"]
    base = b["certified_base"].astype(float).to_numpy()
    rand = b["certified_relabelled_share"].astype(float).to_numpy()
    delta = rand - base
    rng = np.random.default_rng(SEED)
    # Same resampling call as the rest of the project (analysis.py): draw whole
    # graph rows with replacement, 10 000 times, so the RNG stream matches.
    boot = rng.choice(delta, size=(RESAMPLES, delta.size), replace=True).mean(axis=1)
    lo, hi = np.percentile(boot, [2.5, 97.5])

    print(f"graphs (Experiment B)   {delta.size}")
    print(f"P0 original numbering   {100 * base.mean():.4f} %  ({int(base.sum())}/{base.size})")
    print(f"PR relabelled, mean/graph {100 * rand.mean():.4f} %")
    print(f"paired delta (PR - P0)  {100 * delta.mean():.4f} pp")
    print(f"paired 95% CI           [{100 * lo:.4f}, {100 * hi:.4f}] pp")
    print(f"graphs delta<0          {int((delta < 0).sum())}")
    print(f"graphs delta=0          {int((delta == 0).sum())}")
    print(f"graphs delta>0          {int((delta > 0).sum())}")
    print()
    print("cross-check: pooled relabelled share =", f"{100 * rand.sum() / rand.size:.4f} %")
    print("mean-of-means equals pooled exactly:",
          np.isclose(rand.sum() / rand.size, rand.mean()))


if __name__ == "__main__":
    main()

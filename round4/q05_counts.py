"""Q05: integer-level certification counts, both relabelling modules."""
from __future__ import annotations

from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
V7 = ROOT / "results" / "frozen" / "v7"


def main() -> None:
    rc = pd.read_csv(V7 / "relabel_certification.csv")
    rc = rc[rc["experiment"] == "B"].reset_index(drop=True)
    tb = pd.read_csv(V7 / "tiebreak_interventions.csv")
    a = (rc["certified_relabelled_share"].astype(float) * 20).round().astype(int)
    b = (tb["shuffle_all_certified"].astype(float) * 20).round().astype(int)
    print(f"sum of certified draws  relabel_certification = {a.sum()} / {90 * 20}")
    print(f"sum of certified draws  tiebreak shuffle_all  = {b.sum()} / {90 * 20}")
    print(f"graphs with different counts = {(a != b).sum()} / 90")
    print(f"max per-graph excess (A - B) = {int((a - b).max())}")
    print(f"min per-graph excess (A - B) = {int((a - b).min())}")
    print(f"net difference over all graphs = {int((a - b).sum())}")
    print()
    print("Interpretation: identical mean 57.17% arises because the two sums agree,")
    print("not because the two permutation streams coincide (they do not).")


if __name__ == "__main__":
    main()

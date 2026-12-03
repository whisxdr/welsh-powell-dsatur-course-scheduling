"""Q05: are the two relabelling modules the same estimator, and same draws?"""
from __future__ import annotations

from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
V7 = ROOT / "results" / "frozen" / "v7"


def main() -> None:
    rc = pd.read_csv(V7 / "relabel_certification.csv")
    tb = pd.read_csv(V7 / "tiebreak_interventions.csv")
    rc_b = rc[rc["experiment"] == "B"].reset_index(drop=True)
    print("relabel_certification B rows:", len(rc_b))
    print("tiebreak rows:", len(tb))
    print("seeds equal (order-preserving):", (rc_b["seed"].values == tb["seed"].values).all())

    a = rc_b["certified_relabelled_share"].astype(float)
    b = tb["shuffle_all_certified"].astype(float)
    d = (a - b).abs()
    print(f"per-graph max |P_relab - P_tiebreak| = {d.max():.6f}")
    print(f"graphs with exact equality          = {(d < 1e-12).sum()} / {len(d)}")
    print(f"mean P_relab      = {a.mean():.10f}")
    print(f"mean P_tiebreak   = {b.mean():.10f}")
    print(f"difference of means = {a.mean() - b.mean():.10f}")

    # Also compare with the relabel_robustness module: it reports mean_k_wp over
    # the same style of draws, not a certification rate.  Show that the
    # certified rate is a function of mean_k_wp only through L.
    print()
    print("=== same estimand check ===")
    print("relabel_certification.certified_relabelled_share = mean_r 1[k_WP(pi_r G) == L(G)]")
    print("tiebreak.shuffle_all_certified                   = mean_d 1[k_WP(pi_d G) == L(G)]")
    print("Both are graph-level proportions over 20 draws; they coincide per graph")
    print("iff the draws coincide.  Row-level agreement above answers that.")


if __name__ == "__main__":
    main()

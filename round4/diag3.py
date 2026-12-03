"""Round-4: Q08 off-by-one, Q12 boundary bootstrap, Q13 size stats, Q25 flags."""
from __future__ import annotations

import json
import random
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
V7 = ROOT / "results" / "frozen" / "v7"


def main() -> None:
    print("=== Q08: node counter off-by-one ===")
    opt = pd.read_csv(V7 / "optimality.csv")
    print("  columns:", list(opt.columns))
    unresolved = opt[opt["proven"] == False]  # noqa: E712
    print("  unresolved rows:")
    print(unresolved.to_string())
    print("  max nodes over proven rows:", opt.loc[opt["proven"] == True, "nodes"].max())  # noqa: E712
    cut = opt[opt["nodes"] > 2_000_000]
    print("  rows with nodes > 2,000,000:", len(cut))
    print(cut[["experiment", "block", "seed", "lower_bound", "upper_bound",
               "chi", "proven", "nodes"]].to_string())
    print("  proven rows with nodes == 2,000,001:",
          int(((opt["proven"] == True) & (opt["nodes"] == 2_000_001)).sum()))  # noqa: E712

    print()
    print("=== Q12: boundary-degenerate CIs in tiebreak ===")
    tb = json.loads((V7 / "tiebreak_interventions.json").read_text(encoding="utf-8"))
    for row in tb["by_scenario"] + [tb["overall"]]:
        name = row["scenario"]
        for proto in ("ascending", "descending", "shuffle_within_semester",
                      "shuffle_blocks", "shuffle_all"):
            cell = row[proto]
            rate = cell["certified_rate"]
            lo, hi = cell["certified_ci"]
            flag = "  <-- DEGENERATE" if lo == hi else ""
            print(f"  {name:>14s} {proto:24s} {rate*100:6.2f}%  "
                  f"[{lo*100:6.2f}, {hi*100:6.2f}]{flag}")

    print()
    print("=== Q25: relabel sensitivity flags recomputed from per-graph records ===")
    rc = pd.read_csv(V7 / "relabel_certification.csv")
    b = rc[rc["experiment"] == "B"].copy()
    # certified_base vs certified_relabelled_share
    print("  certified_base true  :", int(b["certified_base"].sum()))
    print("  certified_base false :", int((~b["certified_base"]).sum()))
    never = int((b["certified_relabelled_share"] == 0).sum())
    always = int((b["certified_relabelled_share"] == 1).sum())
    print(f"  never certified under any relabeling: {never}")
    print(f"  always certified under all relabelings: {always}")
    print(f"  at least one failed relabeling: {int((b['certified_relabelled_share'] < 1).sum())}")
    print(f"  at least one success: {int((b['certified_relabelled_share'] > 0).sum())}")

    print()
    print("=== Q25: winner-sign variation (original + 20 relabelings) ===")
    print("  ds_win_share / tie_share / wp_win_share are per-graph fractions over 20 draws")
    print("  graphs where DS never wins:", int((b["ds_win_share"] == 0).sum()))
    print("  graphs where DS always wins:", int((b["ds_win_share"] == 1).sum()))
    print("  graphs where WP never wins:", int((b["wp_win_share"] == 0).sum()))
    print("  graphs where WP always wins:", int((b["wp_win_share"] == 1).sum()))
    print("  graphs where outcome never varies:",
          int(((b["ds_win_share"] == 0) & (b["wp_win_share"] == 0)).sum()))

    print()
    print("=== Q13: size-family statistics present in statistics.json ===")
    st = json.loads((V7 / "statistics.json").read_text(encoding="utf-8"))
    for key, blk in st["by_size"].items():
        print(f"  n={key:>4s} p_W={blk['colors_wilcoxon']['p_value']:.3e} "
              f"holm={blk['colors_wilcoxon']['holm_adjusted_p']:.3e} "
              f"R={blk['mean_reduction_pct']:.2f} n_nonzero="
              f"{blk['dsatur_wins'] + blk['wp_wins']}")


if __name__ == "__main__":
    main()

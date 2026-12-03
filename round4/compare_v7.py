"""Q03: compare the deterministic regeneration against the frozen v7 snapshot."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
V7 = ROOT / "results" / "frozen" / "v7"
NEW = ROOT / "round4" / "run_a"
PROTOCOLS = (
    "ascending",
    "descending",
    "shuffle_within_semester",
    "shuffle_blocks",
    "shuffle_all",
)


def main() -> None:
    old = json.loads((V7 / "tiebreak_interventions.json").read_text(encoding="utf-8"))
    new = json.loads((NEW / "tiebreak_interventions.json").read_text(encoding="utf-8"))

    print(f"{'scenario':>14s} {'protocol':24s} {'v7 %':>7s} {'rerun %':>8s} {'delta':>7s}")
    worst = 0.0
    for o_row, n_row in zip(old["by_scenario"], new["by_scenario"], strict=True):
        for proto in PROTOCOLS:
            a = 100.0 * o_row[proto]["certified_rate"]
            b = 100.0 * n_row[proto]["certified_rate"]
            delta = b - a
            worst = max(worst, abs(delta))
            print(f"{o_row['scenario']:>14s} {proto:24s} {a:7.2f} {b:8.2f} {delta:+7.2f}")
    o_all, n_all = old["overall"], new["overall"]
    print()
    for proto in PROTOCOLS:
        a = 100.0 * o_all[proto]["certified_rate"]
        b = 100.0 * n_all[proto]["certified_rate"]
        delta = b - a
        worst = max(worst, abs(delta))
        lo, hi = (100.0 * v for v in o_all[proto]["certified_ci"])
        inside = lo <= b <= hi
        print(
            f"{'(all)':>14s} {proto:24s} {a:7.2f} {b:8.2f} {delta:+7.2f}"
            f"   inside v7 CI [{lo:.2f},{hi:.2f}]: {inside}"
        )
    print(f"\nmax |delta| over all cells = {worst:.2f} pp")

    # Which headline claims change?
    print("\n=== headline values ===")
    print(f"  aggregate shuffle_all  v7 {100*o_all['shuffle_all']['certified_rate']:.4f}%"
          f"  rerun {100*n_all['shuffle_all']['certified_rate']:.4f}%")
    small_o = next(r for r in old["by_scenario"] if r["scenario"] == "small_program")
    small_n = next(r for r in new["by_scenario"] if r["scenario"] == "small_program")
    for proto in PROTOCOLS:
        print(f"  small {proto:24s} v7 {100*small_o[proto]['certified_rate']:6.2f}"
              f"  rerun {100*small_n[proto]['certified_rate']:6.2f}")


if __name__ == "__main__":
    main()

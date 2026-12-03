"""Rebuild statistics.json from a frozen raw_results.csv (Q01 correction).

Only the Holm fields change: ``holm_family`` now excludes undefined tests from
the family size, and the scenario family is adjusted over the sign-test
p-values it actually reports.  Every other number is a deterministic function of
``raw_results.csv``, so this can be regenerated without re-running the
benchmark.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import pandas as pd

from analysis import paired_analysis


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--snapshot", type=Path, default=Path("results/frozen/v7"))
    parser.add_argument("--out", type=Path, default=Path("results/statistics.json"))
    args = parser.parse_args(argv)

    frame = pd.read_csv(args.snapshot / "raw_results.csv")
    stats = paired_analysis(frame)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(stats, indent=2), encoding="utf-8")

    print(f"wrote {args.out} from {len(frame)} instances")
    for family in ("by_probability", "by_size", "by_scenario"):
        print(f"-- {family}")
        for key, block in stats[family].items():
            cw = block["colors_wilcoxon"]
            st = block.get("sign_test")
            if st is not None:
                print(
                    f"   {key:>14s} sign raw={st['p_value']!r:<22} "
                    f"holm={st['holm_adjusted_p']!r:<22} m={st['holm_family_size']}"
                    f"   (wilcoxon raw={cw['p_value']!r})"
                )
            else:
                print(
                    f"   {key:>14s} wilcox raw={cw['p_value']!r:<22} "
                    f"holm={cw['holm_adjusted_p']!r:<22} m={cw['holm_family_size']}"
                )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

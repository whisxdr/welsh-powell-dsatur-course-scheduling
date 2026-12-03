"""Round-4 diagnostics: Q01 Holm provenance, Q04 paired contrast, Q05 estimator identity."""
from __future__ import annotations

import json
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
V7 = ROOT / "results" / "frozen" / "v7"


def holm(pvals: list[float]) -> list[float]:
    order = sorted(range(len(pvals)), key=lambda i: pvals[i])
    m = len(pvals)
    out = [0.0] * m
    running = 0.0
    for rank, idx in enumerate(order):
        cand = min(1.0, (m - rank) * pvals[idx])
        running = max(running, cand)
        out[idx] = running
    return out


def main() -> None:
    stats = json.loads((V7 / "statistics.json").read_text(encoding="utf-8"))
    print("=== Q01: holm values stored in statistics.json ===")
    for fam in ("by_probability", "by_size", "by_scenario"):
        if fam not in stats:
            continue
        print(f"-- {fam}")
        for key, block in stats[fam].items():
            cw = block.get("colors_wilcoxon", {})
            sign = block.get("sign", {})
            print(
                f"   {key:>12s}  wilcox_p={cw.get('p_value')!r:<24} "
                f"holm={cw.get('holm_adjusted_p')!r:<24} "
                f"sign_p={sign.get('p_value')!r:<12} n_nonzero={sign.get('usable_pairs')}"
            )

    print()
    print("=== Q01: Holm over the B sign-test family [0.5, 1.0] ===")
    raw = [0.5, 1.0]
    print("   raw", raw, "-> holm", holm(raw))

    print()
    print("=== Q01: Holm over the B wilcoxon family (what the code actually adjusted) ===")
    b = stats["by_scenario"]
    wraw = [blk["colors_wilcoxon"]["p_value"] for blk in b.values()]
    print("   keys", list(b), "raw", wraw, "-> holm", holm(wraw))

    print()
    print("=== Q04: paired certification contrast from per-graph records ===")
    rc = V7 / "relabel_certification.csv"
    if rc.exists():
        df = pd.read_csv(rc)
        print("   columns:", list(df.columns))
        print("   rows:", len(df))
        base = df["certified_base"].astype(float)
        rel = df["certified_relabelled_share"].astype(float)
        d = rel - base
        print(f"   P0 (base rate)      = {base.mean():.6f}")
        print(f"   PR (relabelled mean) = {rel.mean():.6f}")
        print(f"   delta (paired)       = {d.mean():.6f}  = {100*d.mean():.4f} pp")
        print(f"   N graphs             = {len(df)}")
        # graph-level paired bootstrap
        import random

        rng = random.Random(20240517)
        vals = d.tolist()
        n = len(vals)
        means = []
        for _ in range(10000):
            means.append(sum(vals[rng.randrange(n)] for _ in range(n)) / n)
        means.sort()
        print(
            f"   paired graph bootstrap 95% CI = "
            f"[{100*means[int(0.025*10000)]:.4f}, {100*means[int(0.975*10000)-1]:.4f}] pp"
        )
        # small-program detail
        if "block" in df.columns:
            for blk, g in df.groupby("block"):
                print(
                    f"   block {blk:>14s}: n={len(g):3d} base={g['certified_base'].mean()*100:6.2f}% "
                    f"relab={g['certified_relabelled_share'].mean()*100:6.2f}% "
                    f"never_cert={(g['certified_relabelled_share']==0).sum():3d} "
                    f"always_cert={(g['certified_relabelled_share']==1).sum():3d}"
                )
    else:
        print("   MISSING", rc)

    print()
    print("=== Q05: relabel_robustness.json structure ===")
    rr = V7 / "relabel_robustness.json"
    if rr.exists():
        obj = json.loads(rr.read_text(encoding="utf-8"))
        print("   top keys:", list(obj))
        print("   configuration:", json.dumps(obj.get("configuration"), indent=2)[:600])
        blk = obj.get("by_block")
        if isinstance(blk, list) and blk:
            print("   by_block[0] keys:", list(blk[0]))
            print("   by_block[0]:", json.dumps(blk[0], indent=2)[:800])
        print("   overall:", json.dumps(obj.get("overall"), indent=2)[:600])
    else:
        print("   MISSING", rr)


if __name__ == "__main__":
    main()

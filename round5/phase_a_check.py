"""Round-5 Phase A: reconstruct statistics/metrics from frozen v8. Evidence only."""
import csv, json, math
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
V8 = ROOT / "results" / "frozen" / "v8"


def holm(pairs):
    """pairs: list of (label, p or None). Returns dict label->adjusted."""
    valid = [(i, p) for i, (_, p) in enumerate(pairs) if p is not None]
    m = len(valid)
    order = sorted(valid, key=lambda t: t[1])
    out = {}
    prev = 0.0
    for rank, (idx, p) in enumerate(order):
        adj = min(1.0, (m - rank) * p)
        prev = max(prev, adj)
        out[idx] = prev
    res = {}
    for i, (label, _) in enumerate(pairs):
        res[label] = out.get(i)
    return res


def main():
    stats = json.loads((V8 / "statistics.json").read_text(encoding="utf-8"))
    print("== HOLM FAMILIES (recomputed from raw p in v8/statistics.json) ==")
    fams = {}
    fams["A_density_m4"] = [(k, v["colors_wilcoxon"]["p_value"]) for k, v in stats["by_probability"].items()]
    fams["A_size_m5"] = [(k, v["colors_wilcoxon"]["p_value"]) for k, v in stats["by_size"].items()]
    fams["B_sign_m2"] = [(k, (v.get("sign_test") or {}).get("p_value")) for k, v in stats["by_scenario"].items()]
    for name, pairs in fams.items():
        adj = holm(pairs)
        print(f"\n[{name}]")
        for label, p in pairs:
            a = adj[label]
            print(f"  {label:14s} raw={p!r:24s} holm={a!r}")
            if p is not None and a is not None:
                assert p <= a <= 1.0, (label, p, a)

    print("\n== A SIZE table values (raw p, holm p) ==")
    for k in ["20", "40", "60", "80", "100"]:
        cw = stats["by_size"][k]["colors_wilcoxon"]
        print(f"  n={k:3s} raw={cw['p_value']:.6e} holm={cw['holm_adjusted_p']:.6e} n_nonzero={stats['by_size'][k]['instances']-stats['by_size'][k]['ties']}")

    print("\n== PAIRED CONTRAST (v8 relabel_certification.json) ==")
    rc = json.loads((V8 / "relabel_certification.json").read_text(encoding="utf-8"))
    print("  keys:", list(rc))
    print("  overall:", json.dumps(rc.get("overall"), ensure_ascii=False)[:600])

    print("\n== ARITHMETIC (V8-15) ==")
    kn = json.loads((V8 / "key_numbers.json").read_text(encoding="utf-8"))
    w, t, l = kn["overall_dsatur_wins"], kn["overall_ties"], kn["overall_wp_wins"]
    print("  wins/ties/losses:", w, t, l, "sum=", w+t+l)
    assert w+t+l == 690
    opt = kn["optimality"]
    print("  proven share:", opt["instances_proven"]/opt["instances_attempted"], "benchmark share:", opt["instances_proven"]/690)
    print("  7719/12000 =", 7719/12000)

    print("\n== EXACT PROOF ACCOUNTING ==")
    import csv as _c
    rows = list(_c.DictReader(open(V8/"optimality.csv", encoding="utf-8")))
    proven = [r for r in rows if str(r.get("proven")).lower() in ("true","1")]
    unres = [r for r in rows if str(r.get("proven")).lower() in ("false","0")]
    print("  rows:", len(rows), "proven:", len(proven), "unresolved:", len(unres))
    print("  184+32+232 =", 184+32+232, "; 448+2+240 =", 448+2+240)
    assert 184+32+232 == 448 and 448+2+240 == 690
    print("\nALL ASSERTIONS PASSED")


if __name__ == "__main__":
    main()

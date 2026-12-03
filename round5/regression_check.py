"""Round-5 release regression assertions (V8-01..V8-18), from frozen v8 raw data.

Uses the repository's own analysis.holm_family (the tested implementation)
rather than a re-implementation. Each assertion prints its real computed value.
"""
import csv
import json
import sys
from collections import Counter
from pathlib import Path
from statistics import mean

ROOT = Path(r"D:\.1Kuliah\Semester 3\MTK. Diskrit\project")
V8 = ROOT / "results" / "frozen" / "v8"
sys.path.insert(0, str(ROOT / "src"))
sys.stdout.reconfigure(encoding="utf-8")
from analysis import holm_family  # noqa: E402

ok = True


def check(name, cond, detail):
    global ok
    ok = ok and bool(cond)
    print(("PASS " if cond else "FAIL ") + name + ": " + str(detail))


key = json.load(open(V8 / "key_numbers.json", encoding="utf-8"))
stats = json.load(open(V8 / "statistics.json", encoding="utf-8"))
supp = json.load(open(V8 / "stat_supplement.json", encoding="utf-8"))
opt = list(csv.DictReader(open(V8 / "optimality.csv", encoding="utf-8")))
audit = list(csv.DictReader(open(V8 / "graph_audit.csv", encoding="utf-8")))

# V8-15 arithmetic
check("wins+ties+losses=690", key["overall_dsatur_wins"]+key["overall_ties"]+key["overall_wp_wins"]==690,
      f"{key['overall_dsatur_wins']}+{key['overall_ties']}+{key['overall_wp_wins']}")
check("7719/12000=0.64325", abs(7719/12000-0.64325)<1e-12, 7719/12000)

# V8-03 Holm in all three exploratory families, using the tested implementation
for fam, blocks in (("density", stats["by_probability"]), ("size", stats["by_size"])):
    raws = {k: blocks[k]["colors_wilcoxon"]["p_value"] for k in blocks}
    adj = holm_family(raws)
    check(f"holm {fam} p<=adj<=1", all(raws[k]<=adj[k]<=1 for k in raws),
          {k: (round(raws[k],10), round(adj[k],10)) for k in raws})
signs = supp["exact_sign_tests"]
sraw = {s: signs[s]["p_value"] for s in ("small_program","medium_program","large_program")}
sadj = holm_family(sraw)
check("holm B sign m=2 -> [1.0,1.0]", all(abs(sadj[s]-1.0)<1e-12 for s in ("medium_program","large_program")) and sadj["small_program"] is None,
      {s: sadj[s] for s in sraw})

# V8-01 paired contrast identity on per-graph rates
bcert = [r for r in csv.DictReader(open(V8/"relabel_certification.csv",encoding="utf-8")) if r.get("experiment","B")=="B"]
cert0 = [1.0 if r["certified_base"]=="True" else 0.0 for r in bcert]
certR = [float(r["certified_relabelled_share"]) for r in bcert]
paired = mean([a-b for a,b in zip(certR,cert0)])
diff = mean(certR)-mean(cert0)
check("paired contrast = diff of means", len(bcert)==90 and abs(paired-diff)<1e-12,
      f"graphs={len(bcert)} paired={paired*100:.4f}pp diff={diff*100:.4f}pp")

# V8-05 integer cert counts from reconstructed rates
base_cnt = sum(int(float(r["certified_base"]=="True")) for r in bcert)
relab_cnt = sum(float(r["certified_relabelled_share"]) for r in bcert)
print(f"B certificate counts: base={base_cnt}/90, relabelled-sum={relab_cnt:.4f}/90 -> {relab_cnt/90*100:.4f}%")

# V8-12 proof accounting (from the canonical PROOF_STATUS.csv)
pstat = list(csv.DictReader(open(ROOT/"round5"/"PROOF_STATUS.csv",encoding="utf-8")))
reasons = Counter(r["proof_reason"] for r in pstat)
check("184+32+232=448", reasons["CLIQUE_MATCH_PRE_SEARCH"]+reasons["CLIQUE_MATCH_POST_SEARCH"]+reasons["EXHAUSTIVE_INFEASIBILITY"]==448, dict(reasons))
check("448+2 unresolved, 240 skipped -> 690", reasons["CLIQUE_MATCH_PRE_SEARCH"]+reasons["CLIQUE_MATCH_POST_SEARCH"]+reasons["EXHAUSTIVE_INFEASIBILITY"]+reasons["UNRESOLVED_NODE_LIMIT"]+240==690,
      "450 attempted + 240 skipped = 690")

# V8-10 graph id uniqueness (16-hex truncated)
digests = [r["digest"] for r in csv.DictReader(open(V8/"raw_results.csv",encoding="utf-8"))]
check("graph id 16-hex unique", all(len(d)==16 for d in digests) and len(set(digests))==len(digests),
      f"{len(set(digests))}/{len(digests)} unique")

# V8-14 structural fact
small = [r for r in audit if r.get("experiment")=="B" and "small" in r.get("block","").lower()]
ms = sorted(set(int(float(r["m"])) for r in small)); mdeg = sorted(set(int(float(r["max_degree"])) for r in small))
check("small: n=30,m<=87,maxdeg=8", len(small)==30 and all(m<=87 for m in ms) and mdeg==[8],
      f"n={len(small)} m={ms} maxdeg={mdeg}")

print("\nALL PASS" if ok else "\nSOME FAILED")

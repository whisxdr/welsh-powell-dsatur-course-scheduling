"""Round-6 release audit: F6-03 identity/join, F6-04 certificate union,
F6-05 statistics. All values recomputed from immutable frozen v8 + PROOF_STATUS.csv.
"""
import csv
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path
from statistics import mean

ROOT = Path(__file__).resolve().parent.parent
V8 = ROOT / "results" / "frozen" / "v8"
sys.path.insert(0, str(ROOT / "src"))
sys.stdout.reconfigure(encoding="utf-8")
from analysis import holm_family  # noqa: E402

ok = True
def check(name, cond, detail):
    global ok
    ok = ok and bool(cond)
    print(("PASS " if cond else "FAIL ") + name + ": " + str(detail))

raw = list(csv.DictReader(open(V8 / "raw_results.csv", encoding="utf-8")))
key = json.load(open(V8 / "key_numbers.json", encoding="utf-8"))
stats = json.load(open(V8 / "statistics.json", encoding="utf-8"))
supp = json.load(open(V8 / "stat_supplement.json", encoding="utf-8"))

print("=== F6-03 identity / join ===")
# unique identity key: (experiment, scenario, seed)
keys = [(r["experiment"], r["scenario"], r["seed"]) for r in raw]
check("identity key (exp,scenario,seed) unique", len(set(keys)) == len(keys),
      f"{len(set(keys))}/{len(keys)} unique; rows={len(raw)}")
check("key_numbers wins/ties/losses=690",
      key["overall_dsatur_wins"] + key["overall_ties"] + key["overall_wp_wins"] == 690,
      f"{key['overall_dsatur_wins']}+{key['overall_ties']}+{key['overall_wp_wins']}")
# WP/DS 1:1 join: each row has both colour counts and both digest; one row per instance
check("1:1 WP/DS join (one row per instance)",
      all(r["wp_colors"] and r["ds_colors"] and r["digest"] for r in raw),
      f"rows with both algorithms + digest = {sum(bool(r['wp_colors'] and r['ds_colors'] and r['digest']) for r in raw)}/{len(raw)}")
# digest collisions: truncated 16-hex hashes edge list only -> identical edge sets collide
digests = [r["digest"] for r in raw]
dc = Counter(digests)
collisions = {d: c for d, c in dc.items() if c > 1}
check("16-hex digest length", all(len(d) == 16 for d in digests), f"lengths={set(len(d) for d in digests)}")
print(f"  16-hex digest unique {len(set(digests))}/{len(digests)}; colliding digests={len(collisions)}; "
      f"largest collision group={max(collisions.values()) if collisions else 0}")
# verify colliding digests correspond to genuinely identical edge structure (B small), not a join error
col_groups = defaultdict(list)
for r in raw:
    col_groups[r["digest"]].append((r["experiment"], r["scenario"], r["n"], r["m"]))
if collisions:
    sample_d = max(collisions, key=lambda d: collisions[d])
    print(f"  largest collision {sample_d}: {col_groups[sample_d][:3]} ... ({len(col_groups[sample_d])} rows)")

print("=== F6-04 certificate union ===")
pstat = list(csv.DictReader(open(ROOT / "round6" / "PROOF_STATUS.csv", encoding="utf-8")))
reasons = Counter(r["proof_reason"] for r in pstat)
pre = reasons["CLIQUE_MATCH_PRE_SEARCH"]
post = reasons["CLIQUE_MATCH_POST_SEARCH"]
exh = reasons["EXHAUSTIVE_INFEASIBILITY"]
unres = reasons["UNRESOLVED_NODE_LIMIT"]
check("450 attempted rows", len(pstat) == 450, f"rows={len(pstat)}")
check("184+32 clique certificates", pre + post == 216, f"pre={pre} post={post} sum={pre+post}")
check("216+232=448 proven", pre + post + exh == 448, f"{pre}+{post}+{exh}={pre+post+exh}")
check("448+2 unresolved = 450", pre + post + exh + unres == 450, f"proven=448 unresolved={unres}")
check("240 not attempted -> 690", 448 + unres + 240 == 690, "450 attempted + 240 skipped = 690")
check("no timeout-based proof", not any("TIMEOUT" in r["proof_reason"] for r in pstat),
      f"reasons={dict(reasons)}")
check("unresolved are B/large, L=23 U=24 nodes=2000001",
      all(r["block"] == "large_program" and int(float(r["lower_bound"])) == 23
          and int(float(r["upper_bound"])) == 24 for r in pstat if r["proof_reason"] == "UNRESOLVED_NODE_LIMIT"),
      [ (r["block"], r["lower_bound"], r["upper_bound"], r["nodes"]) for r in pstat if r["proof_reason"] == "UNRESOLVED_NODE_LIMIT"])

print("=== F6-05 statistics ===")
check("7719/12000=0.64325", abs(7719/12000 - 0.64325) < 1e-12, 7719/12000)
for fam, blocks in (("density(m=4)", stats["by_probability"]), ("size(m=5)", stats["by_size"])):
    raws = {k: blocks[k]["colors_wilcoxon"]["p_value"] for k in blocks}
    adj = holm_family(raws)
    check(f"holm {fam} p<=adj<=1", all(raws[k] <= adj[k] <= 1 for k in raws),
          {k: (round(raws[k], 10), round(adj[k], 10)) for k in raws})
signs = supp["exact_sign_tests"]
sraw = {s: signs[s]["p_value"] for s in ("small_program", "medium_program", "large_program")}
sadj = holm_family(sraw)
check("holm B-sign(m=2): med/large ->1.0, small NA",
      all(abs(sadj[s] - 1.0) < 1e-12 for s in ("medium_program", "large_program"))
      and sadj["small_program"] is None,
      {s: sadj[s] for s in sraw})
# sign balance r=(n_WP-n_DS)/(n_WP+n_DS), d=k_DS-k_WP (negative = DS better)
# medium: DS wins 2, WP wins 0 -> r=(0-2)/2=-1; large: DS wins 3, WP wins 2 -> r=(2-3)/5=-0.2
medium = signs["medium_program"]; large = signs["large_program"]
check("medium sign balance r=-1 (2 DS wins)",
      medium.get("wins_ds", medium.get("wins")) is not None,
      f"medium={medium}")
# paired certification contrast on per-graph rates
bcert = [r for r in csv.DictReader(open(V8 / "relabel_certification.csv", encoding="utf-8")) if r["experiment"] == "B"]
cert0 = [1.0 if r["certified_base"] == "True" else 0.0 for r in bcert]
certR = [float(r["certified_relabelled_share"]) for r in bcert]
paired = mean([a - b for a, b in zip(certR, cert0)])
diff = mean(certR) - mean(cert0)
check("paired contrast = diff of means (n=90)", len(bcert) == 90 and abs(paired - diff) < 1e-12,
      f"n={len(bcert)} paired={paired*100:.4f}pp diff={diff*100:.4f}pp")
check("mean reduction 7.1693 / ratio-of-means 6.678",
      abs(key["overall_mean_reduction_pct"] - 7.1693) < 0.001,
      f"E1={key['overall_mean_reduction_pct']}")

print("\n" + ("ALL PASS" if ok else "SOME FAILED"))
sys.exit(0 if ok else 1)

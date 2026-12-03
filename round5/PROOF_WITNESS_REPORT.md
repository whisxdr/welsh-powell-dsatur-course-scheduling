# Proof Status and Witness Report — V8 release

Canonical: `round5/PROOF_STATUS.csv` (450 rows, copy of `round4/PROOF_STATUS.csv`, SHA `02922ff9…`). Recount via `round5/regression_check.out`.

## Accounting (exact)

| Category | Count | Witness |
|----------|-------|---------|
| CLIQUE_MATCH_PRE_SEARCH | 184 | bounds met before search (nodes=0) |
| CLIQUE_MATCH_POST_SEARCH | 32 | bounds met during search (nodes>0, lower=upper) |
| EXHAUSTIVE_INFEASIBILITY | 232 | search exhausted, lower<upper at start, incumbent validated |
| UNRESOLVED_NODE_LIMIT | 2 | B/large_program seeds 1818928548, 581360080; L=23, U=24, nodes=2000001 |
| Proven total | 448 | 184+32+232 |
| Attempted | 450 | 448 proven + 2 unresolved |
| Skipped (`without_proof`) | 240 | never attempted |
| Benchmark total | 690 | 450 attempted + 240 skipped |

`share_proven = 448/450 = 0.9956` (of attempted); `448/690 = 0.6493` (of benchmark). Mean gap on proven subset only: WP 15.7311 %, DS 7.0647 %. No instance reached the 60 s wall clock (max `exact_seconds` 35.52 s among proven); the two unresolved stopped at the 2 000 000-node limit, where `nodes=2000001` is the post-increment stop marker, not a count of explored nodes. One B/medium instance also hit the node marker but stayed proven because bounds had met.

## Proof semantics (V8-12)

The solver (`src/exact_coloring.py`) proves `k_WP = χ(G)` only when it exhausts every branch that could improve the incumbent or prunes such branches by a valid bound; runtime/node cutoff returns UNPROVEN. Pruning by `used ≥ best` and root-colour symmetry is a valid inference step, not a resource cut. The manuscript wording now states that all potentially improving branches were explored or legally pruned, with no resource stop leaving such a branch open.

## Structural explanation (V8-14, verified facts only)

All 30 B/small instances have n=24 courses (8 blocks of 3), `m ∈ {84, 87}` of the theoretical maximum `8·C(3,2) + 7·(3·3) = 87`, max degree 8, and proven `χ = 6 = k_WP` (`round5/regression_check.out`). With ≤3 missing edges, at least four of the seven K6 cross-block subgraphs survive, which forces `χ ≥ 6`; the greedy clique witness gives `χ = 6`. This is reported as a hypothesis consistent with the data, not as proof of a unique mechanism (the strict prompt §6 excludes adding an unrequested lemma, and the Indonesian review did not establish uniqueness).

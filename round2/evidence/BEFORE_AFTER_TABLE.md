# BEFORE / AFTER TABLE — round-2 remediation

Every changed or withdrawn result, with the mechanism of change. Three classes are
kept distinct: **(N)** numerical/estimand correction, **(I)** interpretation-only
change where the number is unchanged, **(W)** withdrawal, **(S)** structural /
reproducibility change. Data were NOT modified: all 21 data files in frozen v6 and
v7 are byte-identical (see `hash_audit.json`); only prose, labels, tables and
figures changed. Frozen v6 and v7 snapshots were left untouched.

## (N) Numerical / estimand corrections

| # | Quantity | Before | After | Why |
|---|---|---|---|---|
| N1 | 7.17% (RQ1, abstract, conclusion) | implied ratio of means | mean of per-graph relative reductions (7.1693%); ratio of means reported separately as 6.6780% all / 7.8950% A | two distinct estimands; recomputed from `raw_results.csv` in `reconstruction.json` |
| N2 | A relabelled win share | 385/600 (count) vs 386/600 (rounded graph mean) equated | count 385/600 kept; graph-mean share 0.64325 labelled as a different estimator | N07; count and graph-mean are not the same quantity |
| N3 | Headroom / absorption | 8.22%/0.20% called "share of headroom absorbed" | five estimators named and separated: mean h (A 33.95%, B 0.80%), mean R (8.22%/0.20%), ratio-of-means R/h (~24%), mean rho among H>0 (0.265, CI [0.238,0.292], 565 inst.), ratio-of-sums D/H (0.1996) | F06/N04; no universal absorption coefficient |
| N4 | B-small statistical table | r = 0, p treated as 0/1 | p = NA (zero denominator, no usable pairs), exact sign p shown for testable scenarios; Holm family = 2 testable B scenarios gives 1.000/1.000; B pooled 5 vs 2, p = 0.453125; effective n per row | N08/F03/F16; signed-rank with all-zero denominator is undefined, not p=1 |
| N5 | Exact-study counts | 58% / 25.97 vs 25.98 with no per-cell counts | 450 attempted, 448 proven, 2 unresolved (B large, L=23/U=24), 240 not attempted; per-cell attempted/proven counts added; PROVEN = validated witness with k=L regardless of termination flag | F11/N12/F19; termination flag ≠ proof state |
| N6 | Decomposition identity (Eq. 17) | fraction/percent inconsistent | written for h_pct with explicit ×100 factor; full-precision 15.065215+10.905435=25.97065 (25.97 displayed) | F09/N05; dimensional consistency |
| N7 | Denominators | 690 / 691 / 448 used interchangeably | prose separated: A600+B90+C1=691 graphs; exact subset 448+2=450; 690 for the inferential pool (one real case excluded) | F30; distinct populations |
| N8 | 42.2% / 9.0 vs 91.0 in abstract | unlabelled | 42.2% explicitly labelled as scenario B; 9.0/91.0 labelled as graph-weighted across 20 permutations; examination dataset named | F31/abstract requirements |
| N9 | Fig. 1 vertical scale | broken/nonlinear scale | two linear-axis panels: certification 0–100%, headroom/gain 0–40 pp | F26/N11; misleading axis removed |

## (I) Interpretation-only changes (number unchanged)

| # | Claim | Before | After |
|---|---|---|---|
| I1 | Win/tie/loss distribution | presented as basis for an equivalence conclusion | descriptive ties only (A 385/202/13, B 5/83/2); no equivalence claimed — withdrawn because no justified margin/test |
| I2 | Tie-break mechanism | "uniquely determined" / "what matters is not fine order" | narrows explanations only; one internal mechanism not isolated — hypothesis support, tentative |
| I3 | 9.0 / 82.5 / 80.0 vs 8.2 / 82.7 / 80.7 | treated as validation that modules measure the same quantity | distinct protocols labelled; equal aggregate rates are descriptive coincidence, not implementation equality (row-level permutation maps not frozen) |
| I4 | Block mapping | equal-length vs equal-size contradiction | contiguous ranges by original unequal block sizes (7 or 8 courses); qualified as a hypothesis, not an isolated mechanism |
| I5 | DSATUR tie-break | residual vs static degree ambiguous | static original degree named; heap key (−saturation, −degree, vertex) documented |
| I6 | Complexity | bit-mask and stale heap entries asserted generally | word-size caveat added; lazy heap entries counted |
| I7 | Extrapolation | broad claims to ready-to-use scheduling | narrowed to synthetic benchmark plus one examination graph, not a deployable university timetable |
| I8 | "heuristics only" | categorical | qualified to practical option given NP-complete/polynomial boundary |
| I9 | Novelty / fairness / frequency | broad assertions | scoped to empirical comparison of checked references |

## (W) Withdrawals

| # | Claim | Reason |
|---|---|---|
| W1 | 0.514 ms / 64.2% end-to-end portfolio saving | no end-to-end timing artifact; portfolio retained only as a proposed procedure |
| W2 | 39/90 stable across seeds | seven-seed sweep unfrozen; only the single frozen seed 20240517 is named |
| W3 | cross-seed stability of the definition ("stabil lintas benih") | same reason; removed from supplement |
| W4 | conditional chi = 6 lemma (N10) | per-graph edge sets were never frozen; all 30 small graphs BLOCKED — omitted, not guessed |

## (S) Structural / reproducibility changes

| # | Item | Before | After |
|---|---|---|---|
| S1 | Snapshot version | PDFs and prose named v6 while reproduction commands freeze/verify v7 | v7 established as the canonical frozen snapshot (`5a34ef6b…8241`); v6 preserved as a byte-identical earlier freeze; v1–v6 retained; read-only verify separated from new generation |
| S2 | Reproduction commands | freeze and plot described as read-only; "last two commands read-only" under a 16-command list | freeze_results and plot_figures correctly marked as writing; only verify_claims is read-only; freeze refuses to overwrite an existing version |
| S3 | Draft history | "draft sebelumnya" phrases, "pernyataan tentang pernyataan", near-linear "naik hampir linear", capitalization issues | replaced with current scientific wording; near-linear softened to a descriptive trend; revision history kept out of the manuscript |
| S4 | Worked example | "manually verifiable" with no edge list or enrolment trace | full enrolments S1–S5, nine edges, triangle witness, WP order and DSATUR colorings printed; source-script provenance recorded (trace freeze still BLOCKED) |
| S5 | Zero-denominator domain (h, gap) | claimed computable on every graph | NA convention defined in the supplement; empty-graph convention stated |
| S6 | Cross-references | hardcoded section numbers | LaTeX labels; build shows no undefined refs |

## Verification status

- All 117 numeric/semantic claim needles still match under both v6 and v7
  (`verify_claims.py`, exit 0); pytest 332 passed (exit 0).
- Data unchanged: 21/21 data files byte-identical between v6 and v7.
- Items marked BLOCKED above are documented in `ROUND2_REVIEW_REPORT.md` and were
  not fabricated.

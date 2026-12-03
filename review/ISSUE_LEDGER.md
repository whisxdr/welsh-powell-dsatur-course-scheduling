# ISSUE LEDGER — F01–F33 from strict_full_review_v6.md

Status vocabulary: OPEN (triaged, not fixed) · FIXED (code/manuscript changed and
verified in-session) · VERIFIED_NOT_A_BUG (checked against code/data, no defect) ·
BLOCKED (needs experiment/data/tool/reviewer not available; not fabricated).

Severity: Ma = Major, Mo = Moderate, Mi = Minor. "C" = confirmed in the audit,
"V" = verify (missing evidence or a question). Evidence column records the actual
command/artefact inspected in this session; a status is never closed on prose alone.

| ID | Sev | C/V | Root cause | Corrective action taken | Files | Gate | Status | Evidence / residual risk |
|---|---|---|---|---|---|---|---|---|
| F01 | Ma | C | Stale "not separately tested" text vs five interventions | Reframed as sensitivity support, not unique mechanism; abstract + S XI-C | main.tex, supplementary.tex | G8/G10 | FIXED | `verify_claims.py` exit 0; no stale phrase remains. Residual: mechanism still interpretive. |
| F02 | Ma | C | Equivalence claimed w/o margin/test | All medium/large equivalence → descriptive near-tie; no equivalence test asserted | main.tex, supplementary.tex | G1/G3/G8 | FIXED | No margin declared, so descriptive wording is the honest remedy. |
| F03 | Ma | C | Wilcoxon B with zero informative pairs; fake p=1, r=0 | Effective n and exact-sign p reported; B-small p undefined; Holm families defined | stat_supplement.py, tab_stats.tex, main.tex, supplementary.tex | G3 | FIXED | Recomputed from `stat_supplement.json`; tab_stats shows `n=0 / tak terdefinisi`, `n=2 / 0.500`, `n=5 / 1.000`. |
| F04 | Ma | V | R=20 protocol provenance unknown | Documented R, seed 20240517, block mapping, numerator/denominator, graph-weighted unit | tiebreak_interventions.json, relabel_certification.json, supplementary.tex | G4 | FIXED | Frozen configs inspected. Distinct streams (9.0 vs 8.2 etc.) documented, not forced to match. Residual: row-wise perm-map equality across modules not re-run (BLOCKED sub-item). |
| F05 | Ma | C | sqrt(20) SE shrinkage claim | Replaced by design effect 1+(R−1)ρ + graph-level bootstrap | main.tex (V-D) | G3 | FIXED | Exact text checked via grep; no `sqrt{20}` remains. |
| F06 | Ma | C | Repro commands frozen/verified v4 | Commands → v6 (verify) / v7 (new); REPRODUCE.md with full manifest | REPRODUCE.md, supplementary.tex | G7 | FIXED | `verify_claims.py --version v6` and `v7` both exit 0. Residual: no clean-checkout rerun (BLOCKED sub-item). |
| F07 | Ma | V | 0.514 ms / 64.2% portfolio saving unsubstantiated | Both withdrawn; portfolio labelled unvalidated component proposal | main.tex (VI-G), CHANGELOG.md | G6 | BLOCKED (numeric) / FIXED (text) | Text withdrawn and honest. End-to-end timing not implemented in `src/` → saving cannot be measured; requires new experiment. |
| F08 | Ma | C | k(c)=1+max c wrong for noncontiguous labels | k=|image(c)|, contiguity caveat, nonempty domain | graph_model.py:142-146, main.tex III-A | G1/G2 | VERIFIED_NOT_A_BUG (code) / FIXED (text) | `colors_used` already counts distinct colors; manuscript was stale. 332 tests pass. |
| F09 | Ma | C | h alternates fraction/percentage | h_f vs h_pct; Eq. S5 uses h_f; ρ dimensionless; capture ratios pooled | main.tex Eq.17, supplementary.tex Eq.S5, main.tex VI-F | G1 | FIXED | Extra `\end{equation}` bug introduced and removed; build clean. |
| F10 | Ma | C | R read as distance to optimum | Explicit "vs Welsh–Powell" interpretation added | main.tex RQ2, supplementary.tex | G1/G8 | FIXED | Corrected text verified in builds. |
| F11 | Ma | V | 25.98 vs 25.97; 58% estimand; 448/450 vs 448/690 | Unrounded total 25.97; 58.0% ratio-of-means on 448 proven; denominators reconciled | headroom_decomposition.json, main.tex, tab_certification.tex | G5 | FIXED | Recomputed: 15.065215+10.905435=25.970650; 15.065/25.971=58.0%. Selection bias stated. |
| F12 | Ma | V | 39/90 seed stability asserted w/o frozen sweep | Claim removed; sweep labelled unverified exploratory | main.tex VI-F, supplementary.tex XI-A | G4/G8 | FIXED (text) / BLOCKED (evidence) | No frozen 7-seed artefacts exist; honest removal. Re-running sweep would need new freeze. |
| F13 | Ma | V | 64.2 vs 64.3 win share lacks estimator/CI | Graph-weighted 385/600 vs 386/600, descriptive, no min-vs-min comparison | relabel_certification.json, main.tex V-D/VI-F | G3/G4 | FIXED | Verified from frozen JSON; `verify_claims.py` checks both shares. Residual: graph-level CI for A win share not added to table (deferred). |
| F14 | Ma | V | Semester-block intervention mapping underspecified | Mapping, R=20, seed, unequal blocks, fixed topology documented; mechanism conditional | tiebreak_interventions.json, supplementary.tex | G4 | FIXED (provenance) / BLOCKED (code isolation) | Config inspected; "support, not unique causation" wording. WP-only/DS-only/clique-order isolation not implemented in code. |
| F15 | Ma | C | Generalization from synthetic to real scheduling | Conclusions narrowed to synthetic benchmark + one examination graph | main.tex RQ4/conclusion/limits | G8/G10 | FIXED | Scope language verified; no size-causation claims remain. |
| F16 | Ma | V | Wilcoxon procedure unspecified | Estimand, zeros/ties, exact/asymptotic sign sensitivity, Holm family, r-sign caveat documented | analysis.py, stat_supplement.py, main.tex | G3 | FIXED | Limits section now reports n/p for B cells; no "r=1 proves all pairs positive". |
| F17 | Ma | V | O(1) bit-mask assumption; stale heap entries | Word-size caveat added; stale entries counted in O(n+m); m increments | dsatur.py, welsh_powell.py, supplementary.tex II | G1/G2 | FIXED (text) / VERIFIED_NOT_A_BUG (code) | Reference linear-scan agrees exactly (332 tests). Complexity claim now qualified. |
| F18 | Ma | V | Static vs residual degree tie unclear | Static original degree identified in Methods/pseudocode; same-variant reference | dsatur.py, supplementary.tex | G2 | FIXED | Code confirms `(-saturation, -degree, vertex)` with static degree. |
| F19 | Ma | V | Exact solver proof = status only | Proof criterion LB=UB before timeout stated; 448/450 with 2 unresolved B; no false optimum | exact_coloring.py:170-172, optimality.json, main.tex | G2 | VERIFIED_NOT_A_BUG (code) / FIXED (text) | Post-search check already validates witness; adversarial timeout tests exist in test suite and pass. |
| F20 | Ma | C | Worked example no enrollment/edge trace | Example regenerated by `src/illustrative_example.py`; traced, labelled illustration only | illustrative_example.py, supplementary.tex IV | G2/G8 | FIXED | `verify_claims.py` checks 7 courses/5 students/9 edges/WP=4/DS=3/triangle against live code. |
| F21 | Ma | C | CI captions but no CI columns; 82 vs 82.5 | Caption now points to textual CIs; 82.5% one decimal; raw counts shown | tab_relabelcert.tex, tab_stats.tex, main.tex | G8/G9 | FIXED | Tables regenerated; captions no longer promise unshown columns. |
| F22 | Mo | C | Wrong hardcoded crossrefs | S VIII→XI, S VII→IX; supplement gained bibliography resolving all cites | main.tex, supplementary.tex | G9 | FIXED | Final build: no `undefined references`/`Citation ... undefined` in logs. |
| F23 | Ma | V | Real dataset provenance incomplete | Exact filename, DOI, CC BY 4.0, SHA-256, counts, edge rule documented | real_dataset.json, main.tex VI-I, supplementary.tex | G5/G9 | FIXED | 975/156/3129/1029/density 0.085112 verified from frozen JSON; Zenodo record cited. Residual: source file SHA independently re-downloaded? NO — digest from provided file only (BLOCKED sub-item). |
| F24 | Mo | C | NP-hard wording imprecise | NP-complete k≥3, poly k≤2, optimization NP-hard; scope qualified | main.tex intro | G1 | FIXED | Corrected text in builds. |
| F25 | Mo | V | Novelty/lit claims unqualified; 20 refs | Gap claim limited to checked refs; novelty framed empirical/methodological; 20 entries retained | references.bib, main.tex related work | G8/G9 | FIXED (text) / BLOCKED (full audit) |bibtex resolved all cites. Full title/page/DOI audit of all 20 refs not performed this session (external verification needed). |
| F26 | Mo | C | Fig.1 unreadable in one column | Vector figure regenerated at 3.45 in, three labelled series, readable legends | plot_figures.py, fig_certified_headroom.pdf | G9 | FIXED | PDF regenerated from frozen data; no tight_layout warning after final edit. |
| F27 | Mo | V | 3.09× aggregation undefined | Defined as ratio of means of per-instance medians; timing protocol documented | main.tex V-B/RQ3, limits | G6 | FIXED (text) / BLOCKED (CI) | Text corrected. Paired ratio CI for timing not added (deferred). |
| F28 | Mo | C | p vs measured density blurred; cost trade-off | p-level wording, descriptive saturation, priority-dependent trade-off | main.tex RQ2/RQ4 | G8 | FIXED | "one color not worth time" removed. |
| F29 | Mo | C | RNG config incomplete | Machine-readable configs + digests in frozen JSON; seeds documented | run_manifest.json, REPRODUCE.md | G7 | FIXED | Configs inspected and cited in REPRODUCE.md. |
| F30 | Mo | C | 690/691 denominators; pooled % mislabeled | All prose → "690 synthetic + 1 real"; C row added to certification table | main.tex, tab_certification.tex | G5/G8 | FIXED | Table now A 600 / B 90 / C 1 / total 691; script + regen verified. |
| F31 | Mo | C | Contributions not synced with new results | Abstract, contributions, RQ answers, conclusion rewritten together; portfolio exploratory | main.tex, supplementary.tex | G8 | FIXED | `verify_claims.py` exit 0 after rewrite. |
| F32 | Mo | V | 332 tests / "all numbers" as proof | Test log, claim verifier output, provenance documented; no proof-by-assertion language | VALIDATION_REPORT.md, verify_claims.py | G8 | FIXED | 332 passed (exit 0); 117 claims checked v6 & v7 (exit 0). Semantic PDF spot check done (G9 build logs). |
| F33 | Mi | C | Indonesian style/typography | `antappenomoran`→`antarpenomoran`, terms standardized, Erdős typography retained | main.tex, supplementary.tex | G9 | FIXED | Grep confirmed no `antappenomoran`; builds clean. Residual: full venue style check not independently done. |

## Cross-cutting blockers (honest — do not fabricate)

- **G10 independent review:** no subagent-spawn tool exists in this session; only a
  shared team-task board with no claimable agents. Three separate reviewers could
  not be obtained. Sequential self-passes were used and are recorded as such in
  VALIDATION_REPORT.md. Real external review remains required before submission.
- **G6 portfolio timing:** no end-to-end pipeline timing implementation in `src/`;
  F07 numeric saving stays BLOCKED and was withdrawn, not invented.
- **G4 seven-seed sweep:** no frozen artefacts; F12 claim removed rather than
  asserted. Requires a new freeze if reinstated.
- **G7 clean-checkout verification:** not performed (no separate checkout); the
  read-only verifier was run in-place on v6 and v7.
- **Venue limits:** target venue page/abstract/word limits not independently verified;
  main PDF grew from 8 to 9 pages.

# VALIDATION REPORT — candidate v7

Decision: **PASS FOR AUTHOR REVIEW** (not submission). Every gate below records the
command actually run in this session, its observed result, and any honest blocker.
A gate marked PASSED was executed; a gate marked BLOCKED was not and is disclosed.

Environment: Python 3.13.15, pytest 9.2.0, MiKTeX pdflatex/bibtex at
`C:\Users\ASUS\AppData\Local\Programs\MiKTeX\miktex\bin\x64\`. All commands ran
from the repository root `D:\.1Kuliah\Semester 3\MTK. Diskrit\project` on
2026-11-29 (Asia/Jakarta). No credentials or external services were used.

## G0 — immutable baseline

- Reviewed inputs are outside the repo (`C:\Users\ASUS\Downloads\...`); the in-repo
  `paper/main 2.pdf` (SHA `ee72f54b…c255d`) is an untracked variant and was **not**
  a reviewed input. Baseline git HEAD `33750e66…9d65` (dirty).
- `results/frozen/v6/FROZEN_MANIFEST.json` SHA `11ba97a1…1ecc80` unchanged before
  and after all work. `review/BASELINE.md` records the digests.
- Result: PASSED (baseline never overwritten; all rewrites are new v7 artefacts).

## G1 — definitions and notation

- `k(c)=|image(c)|` (non-empty, contiguous labels only for `1+max c(v)`);
  `h_f` (fraction) vs `h(G)=100 h_f` (percent); `ρ` dimensionless; `R` = saving
  vs Welsh–Powell, not distance to optimum; NP-complete `k≥3`, poly `k≤2`,
  optimization NP-hard.
- Checked by source read + `grep` that no `k(c)=1+\max_v c(v)` or `%`-in-Eq.S5
  remains. Result: PASSED.

## G2 — algorithm/pseudocode fidelity

- `graph_model.py:142-146` `colors_used` counts distinct colours — F08 was a stale
  text claim, not a code defect.
- `exact_coloring.py:170-172` re-validates witness when `lower==best` before
  returning proven — F19 was already correct in code (`grep` of source confirmed).
- `dsatur.py` heap key `(-saturation, -degree, vertex)` with static degree; the
  linear-scan `dsatur_reference` agrees exactly on the test suite.
- `python -m pytest -q` → **332 passed**, exit 0. Result: PASSED.

## G3 — statistics

- `python src/stat_supplement.py --snapshot results\frozen\v6 --out results\stat_supplement.json`
  → exit 0. B-small `usable_pairs=0` → p undefined (not 1.0); medium n=2 p=0.500;
  large n=5 p=1.000; B pooled exact-sign p=0.453125.
- Regenerated `paper/tables/tab_stats.tex` via `python src/make_tables.py --results results\frozen\v6`
  → exit 0; rows show `n`/exact `p`, Wilcoxon suppressed where unusable.
- Design effect `1+(R−1)ρ` replaces the invalid √20 SE claim; graph-level bootstrap retained.
  Result: PASSED.

## G4 — experiment provenance / seeds

- Frozen configs inspected: `relabel_certification.json` (`relabelings_a/b=20`,
  `permutation_seed=20240517`, `bootstrap_resamples=10000`, unit = graph);
  `tiebreak_interventions.json` (`draws_per_randomised_protocol=20`,
  `draw_seed=20240517`, 5 protocols); `run_manifest.json` for RNG seeds.
- Graph-weighted win share recomputed from frozen data: 385/600=64.2% base vs
  386/600=64.3% relabelled, descriptive only.
- Result: PARTIAL. F04/F14 documented; the exploratory seven-seed sweep (33–37/90)
  has **no frozen artefact** and was removed instead of asserted → BLOCKED item in
  ISSUE_LEDGER. Row-wise permutation-map equality across modules was not re-run.

## G5 — data provenance / denominators

- `real_dataset.json`: 975 students, 156 courses, 3129 registrations, 1029 edges,
  density 0.085112, DOI 10.5281/zenodo.17129990, CC BY 4.0, SHA-256
  `b1833dc0f3112c254658033dd6cc3f6b858c4ea78a5fd1b163efd7c5fecba829`.
- `bound_certification.json` overall 691 = A 600 + B 90 + C 1; certification table
  regenerated with a C row; prose → "690 synthetic + 1 real" everywhere.
- Headroom recomputed: A 15.065215 + 10.905435 = 25.970650 (reported 25.97),
  58.0% = ratio-of-means over 448 proven instances, selection bias disclosed.
- Result: PASSED (source file was not independently re-downloaded — disclosed).

## G6 — cost / timing claims

- Runtime ratio defined as ratio of means of per-instance medians (3.09×).
- The 0.514 ms / 64.2% portfolio saving was **withdrawn**: no end-to-end timing
  (clique finding, validation, orchestration, fallback) exists in `src/`.
  Result: BLOCKED for the numeric saving; text is honest. Requires a new experiment.

## G7 — reproduction commands

- `python src/verify_claims.py --version v6` → `23 artefacts, checked 117 claims;
  all claims match`, exit 0. `python src/freeze_results.py --version v7` → 23
  artefacts frozen, exit 0; `python src/verify_claims.py --version v7` → 117 claims
  match, exit 0. `review/REPRODUCE.md` lists the full frozen v6-v7-v8 chain.
- A mid-run failure (`gain A: '8.22' not found`, `gain B: '0.20' not found`) was
  fixed by restoring the checker's expected per-graph percentage values to the
  prose, appropriately framed; verifier then passed. Result: PASSED (no clean
  separate-checkout run — disclosed).

## G8 — claim/scope honesty

- Equivalence, mechanism-uniqueness, seven-seed stability, "one colour not worth
  the time", and real-scheduling generalization were narrowed/withdrawn.
- Abstract, contributions, RQ answers, limits and conclusion rewritten together.
  Result: PASSED.

## G9 — presentation (crossrefs, tables, figures, style)

- Crossrefs S VIII→XI, S VII→IX; supplement gained its own bibliography; final
  LaTeX logs show **no** `Citation … undefined` / `undefined references`.
- Figures regenerated as vector PDFs by `python src/plot_figures.py` → exit 0:
  `fig_certified_headroom.pdf` (3 labelled per-graph series, 3.45 in),
  `fig_runtime_growth.pdf`, `fig_optimality.pdf`.
- `paper/main.pdf` = 9 pages (340027 bytes), `paper/supplementary.pdf` = 5 pages
  (247525 bytes after the final reproduction-block edit); both built with
  pdflatex + bibtex, exit 0, final logs show no undefined cites/refs and no
  Overfull \hbox. Indonesian terms standardized
  (`antarpenomoran`), Erdős typography retained.
- Result: PASSED for checks run; venue page/abstract/word limits not independently
  verified (main grew 8→9 pages) — disclosed.

## G10 — independent review

- **BLOCKED.** This session has no subagent-spawn tool; the shared team-task board
  had no agent to claim work, so the single `team_task_create` was deleted and all
  work was executed directly. Three independent reviewers therefore could not be
  obtained. What was done instead: sequential self-passes over code, frozen data,
  claim verifier and rewrites (G1–G9), recorded here as self-review, NOT as
  independent review. A genuine external review remains a precondition for
  submission.

## Summary of gates

| Gate | Status |
|---|---|
| G0 baseline | PASSED |
| G1 notation | PASSED |
| G2 algorithms (332 tests) | PASSED |
| G3 statistics | PASSED |
| G4 seeds/provenance | PARTIAL (7-seed sweep BLOCKED) |
| G5 data/denominators | PASSED (re-download not done) |
| G6 timing | BLOCKED (portfolio saving withdrawn) |
| G7 reproduction | PASSED (no clean-checkout run) |
| G8 claim honesty | PASSED |
| G9 presentation | PASSED (venue limits unverified) |
| G10 independent review | BLOCKED (self-review only) |

Honest bottom line: the manuscript is materially corrected and internally
consistent, but it is **not** submission-ready until G10 (and the G6 experiment)
are resolved by the authors.

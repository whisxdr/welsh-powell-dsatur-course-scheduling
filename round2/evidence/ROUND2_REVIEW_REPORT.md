# ROUND-2 REVIEW REPORT — strict round-2 remediation

Task: remediate the Indonesian IEEE manuscript per
`strict_round2_review_and_correction_prompt.md` (paper-orchestra, native Mode A,
no API keys). Work performed directly in this session; no subagent tool exists
here and no submission was made.

## Disposition

**SUBMISSION_HOLD** (not READY_FOR_AUTHOR_REVIEW).

Reason: several first-class items are genuinely blocked, not merely unresolved
prose — the two reviewed PDFs named in the prompt do not exist on disk; the
N10 conditional lemma cannot be verified because per-graph edge sets were never
frozen; the main paper is still 9 pages against the working 8-page constraint;
and no independent reviewer was available. These cannot be closed by editing
text and must be disclosed rather than fabricated.

## What was actually verified (exit codes recorded)

- `python -m pytest -q` → 332 passed, exit 0.
- `python src/verify_claims.py --version v6` and `--version v7` →
  `23 artefacts, checked 117 claims; all claims match`, exit 0.
- `python src/make_tables.py --results results\frozen\v6` → exit 0 (all tables
  regenerated from frozen data).
- `python src/plot_figures.py` → exit 0 (`fig_certified_headroom.pdf` rebuilt
  with two linear panels, plus runtime and optimality figures).
- Both PDFs rebuilt with pdflatex + bibtex (4 passes each) → `main.pdf`
  9 pages / 344077 bytes, `supplementary.pdf` 5 pages / 253119 bytes; no
  undefined citations or references; one residual Overfull \hbox in the
  supplementary title block (lines 8–26, 63pt) — cosmetic, disclosed.
  Final builds copied to `round2/latex_writeup/` together with source `.tex`,
  `references.bib`, build logs, figures/ and tables/. Page-by-page rendered
  inspection: `round2/evidence/RENDERED_PAGE_INSPECTION.md`.
- Independent reconstruction from frozen **raw** rows (not printed numbers):
  `round2/evidence/investigate.py` → `reconstruction.json`.
- Test logs with real exit codes: `round2/evidence/test_logs.md`
  (pytest 332 passed; verify_claims v6/v7 both exit 0).

## Key numerical findings (recomputed, not quoted)

| Quantity | Value | Consequence |
|---|---|---|
| 7.17% | mean of per-graph relative reductions | N03: NOT ratio of means |
| ratio of means, all 690 | 6.678% | distinct estimand, now reported |
| ratio of means, A | 7.895% | |
| A W/T/L | 385/202/13 | graph-weighted win count |
| A relabelled win share | 0.64325 graph-mean vs 385/600 count | N07: different estimators |
| exact proven | 448/450 attempted; 240 not attempted | N12 counts now in table |
| headroom h, A / B | 33.95% / 0.80% | |
| gain R, A / B | 8.22% / 0.20% | N04: gains, not absorption |
| ratio of means gain/h | ~24% A and B | labelled as ratio of two means |
| pooled capture rho (H>0) | 0.265, CI [0.238,0.292], 565 instances | separate estimator |
| sum-based absorption | 0.1996 | separate estimator |

## Corrections applied to the manuscript

- N03/F10: 7.17% relabelled as mean per-graph reduction everywhere (abstract,
  RQ1, conclusion); 6.68% ratio-of-means added as a distinct quantity.
- N04/N05: five headroom/absorption estimators separated by name, unit and
  denominator; Eq.17 keeps the explicit ×100 percent factor, `h_f` fraction
  defined in the supplement; NA convention for zero-denominator graphs.
- N06/F12: all cross-seed stability claims removed; only the frozen seed
  20240517 is named; the seven-seed sweep is explicitly not used as evidence.
- N07/F13: 385/600 (graph win count) distinguished from 386/600 (rounded
  graph-mean win share); no equivalence claim.
- N08/F03/F16: `tab_stats.tex` regenerated with `n` usable pairs, exact sign
  p, Holm-adjusted p (two testable B scenarios) and NA where p is undefined;
  `round2/evidence/statistical_table.md` documents the full computation.
- N11/F26: `fig_certified_headroom.pdf` uses two linear panels (0–100% and
  0–40 percentage points); broken scale removed.
- N12/F11/F19: per-cell attempted/proven counts added to the optimality table;
  PROVEN status defined as validated witness with k=L (before or at timeout),
  not as a termination flag; two unresolved B-large instances named.
- N09/F01/F14/F20: intervention language reduced to hypothesis support;
  block mapping clarified as unequal 7/8-course contiguous blocks; worked
  example now printed in full (enrolments, nine edges, both colorings).
- N14/F22/F33: crossrefs point to labels; draft-history phrasing and duplicate
  words removed; table captions no longer promise absent columns.
- F06/N02 (this session): the canonical snapshot is now v7 everywhere (`main.tex`
  and the supplement abstract previously said v6); v6 is documented as an earlier
  byte-identical freeze and v1–v5 are preserved. The 16-command reproduction block
  was corrected: `freeze_results` and `plot_figures` are explicitly labelled as
  writing, and only `verify_claims` is read-only (previously the freeze was mislabelled
  read-only).
- F01/F02/F04/F12/F33 (this session): residual overstatements narrowed — W/T/L is
  described as descriptive only (no equivalence), the tie-break mechanism as
  tentative hypothesis support, equal aggregate rates as descriptive coincidence
  (not implementation equality), the seven-seed "stability" claim removed, the
  near-linear claim softened to a descriptive trend, and all "draft sebelumnya"
  phrasing replaced with current scientific wording. Every numeric needle was
  preserved so `verify_claims.py` still passes.

## Deliverables index

All under `round2/evidence/` unless noted: `ROUND2_REMEDIATION_LEDGER.csv`
(48 findings), `CLAIM_LEDGER.csv` (30 claims + round2_status), `reconstruction.json`,
`statistical_table.md`, `hash_audit.json`, `small_lemma_check.json`,
`config_manifest.json`, `exact_study_manifest.json`, `relabel_protocol_manifest.json`,
`snapshot_version_manifest.json`, `test_logs.md`, `RENDERED_PAGE_INSPECTION.md`,
`BEFORE_AFTER_TABLE.md`, and this report. Final PDFs and their sources, figures,
tables and build logs are in `round2/latex_writeup/`.

## Honest blockers (disposition SUBMISSION_HOLD)

1. **Source mismatch (N02):** the reviewed PDFs
   `main(20261129-031359).pdf` (`515b51a0…ab3c3`) and `supplementary(2).pdf`
   (`3211d553…5445`) are absent from Downloads; all round-2 judgments are
   PDF-visible only and cannot be tied to repository source lineage.
   Recorded in `hash_audit.json` as `BLOCKED_SOURCE_MISMATCH`.
2. **N10 conditional lemma:** omitted. The frozen snapshot stores no per-graph
   edge sets; all 30 small-program graphs are marked BLOCKED in
   `small_lemma_check.json`. The frozen v7 directory digest is
   `5a34ef6b…8241`.
3. **N01 page limit:** main remains 9 pages; no venue policy supplied, so the
   eight-page constraint is unresolved. Nothing was cut that is needed for the
   scientific conclusions, and margins/geometry/references were not altered.
4. **F04/F27/F29:** row-level permutation-map equality, raw seven timing
   repetitions and exact RNG operation order are not frozen; these claims stay
   PARTIAL/BLOCKED rather than being invented.
5. **G10 independent review:** unavailable in this session; all checks above
   are self-checks, not external review.
6. **Timing:** one residual Overfull \hbox in the supplement title block.

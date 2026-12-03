# Round-5 Release Closure: V8 Review

Repository: `D:\.1Kuliah\Semester 3\MTK. Diskrit\project`
Prompt: `C:\Users\ASUS\Downloads\strict_round5_v8_release_closure.md`
Companion review: `C:\Users\ASUS\Downloads\laporan_telaah_sejawat_panduan_revisi_lengkap.md`
Reviewed baseline: `paper/main.pdf` 11 pp / `f8f41f47…`, `paper/supplementary.pdf` 7 pp / `61dc9f94…` (round-4 outputs)
Date: 2026-11-29. Canonical snapshot: `results/frozen/v8`. Baseline commit: `33750e66890b9ed09b5fe3a06af4bbcaffba9d65`.

## Decision

**HOLD.** 17 of 18 release findings resolved and verified; V8-18 (independent reviewer gate G10) is BLOCKED because no independent reviewer ran in this session. A blocked gate is not PASS. The release is ready for author review once G10 is satisfied.

## Findings summary

| ID | Severity | Disposition |
|----|----------|-------------|
| V8-01 | HIGH | VERIFIED_FIXED |
| V8-02 | HIGH | VERIFIED_FIXED |
| V8-03 | HIGH | VERIFIED_FIXED |
| V8-04 | MEDIUM | VERIFIED_FIXED |
| V8-05 | MEDIUM | VERIFIED_FIXED |
| V8-06 | HIGH | VERIFIED_FIXED |
| V8-07 | MEDIUM | VERIFIED_FIXED |
| V8-08 | MEDIUM | VERIFIED_FIXED |
| V8-09 | MEDIUM | VERIFIED_FIXED |
| V8-10 | MEDIUM | VERIFIED_FIXED (caveat) |
| V8-11 | MEDIUM | VERIFIED_FIXED |
| V8-12 | MEDIUM | VERIFIED_FIXED |
| V8-13 | MEDIUM | VERIFIED_FIXED |
| V8-14 | MEDIUM | VERIFIED_FIXED |
| V8-15 | PASS | NOT_APPLICABLE_WITH_REASON |
| V8-16 | HIGH | VERIFIED_FIXED |
| V8-17 | LOW | VERIFIED_FIXED |
| V8-18 | HIGH | BLOCKED_MISSING_EVIDENCE |

Per-finding exact diff, artifact path and regression test: `round5/ROUND5_FINDINGS.csv`.

The Indonesian companion review requested three new experiments (counterbalanced timing, |V|≥500 scalability, adaptive portfolio) and more real ETP instances. These are recorded as OPEN in `round5/CHANGELOG.md` and are **not** performed here: the strict release prompt §6 excludes new experiments from final closure, and fabricating them would violate academic integrity. No numerical reviewer score was chased.

## Gate disposition

| Gate | Status | Evidence |
|------|--------|----------|
| G0 frozen inputs immutable | PASS | `freeze_results.py --verify --version v8`: 23 files, exit 0; v1–v8 untouched |
| G1 evidence reconstruction | PASS | `round5/phase_a_check.out`: Holm in all families, arithmetic, proof counts |
| G2 algorithm/solver correctness | PASS | `round5/pytest.log`: 332 passed, exit 0 |
| G3 statistical estimands | PASS | `round5/STATISTICAL_PLAN.md`; Holm m=4/5/2 reproduced |
| G4 deterministic provenance | PASS | `round4/run_a` vs `run_b` byte-identical (SHA `3550612d…`) |
| G5 manuscript corrections | PASS | all V8-01..V8-17 edits applied + rendered |
| G6 clean build | PASS | main 11 pp / 0 overfull / 0 undefined; supp 7 pp / 0 overfull / 0 undefined |
| G7 claim consistency | PASS | `verify_claims.py --version v8`: 117 claims, exit 0 |
| G8 rendered-page inspection | PASS | `round5/RENDER_REPORT.md`: all pages inspected |
| G9 release manifest | PASS | `round5/RELEASE_MANIFEST.json`: all hashes present |
| G10 independent reviewer | BLOCKED | no reviewer ran in this session |

## Verification actually run (this round)

- `python src/verify_claims.py --version v8` → exit 0, "23 artefacts, checked 117 claims / all claims match".
- `python -m pytest -o addopts="" -q` → exit 0, 332 passed in 102.49 s (`round5/pytest.log`).
- `python src/freeze_results.py --verify --version v8` → exit 0, 23 files verified.
- `python round5/regression_check.py` → all assertions PASS except the recorded digest-uniqueness finding (now disclosed in the manuscript, see V8-10).
- pdflatex builds: main 11 pp / 368143 bytes, supp 7 pp / 282170 bytes; 0 undefined refs/overfull in both logs (cosmetic T1/ptm font warnings only).

## Page-budget disposition (V8-16)

The JISEBI author guidelines impose no page limit ("between 3000 and 6000 words, but there are no rigorous restrictions"). Final layout is main 11 pp / supp 7 pp, grown from 10/7 because three correctness tables (size statistics, adjusted-p families, B sign test) were added. No font, margin or spacing trick was used. The inherited "8 pages" target is not a verified venue rule. If 8 pages is mandatory, the honest options are to move exploratory subgroup tables to the supplement or shorten the literature review — not to shrink type.

## Author actions to reach READY

1. Run an independent reviewer over `paper/main.pdf` + `paper/supplementary.pdf` and the round-5 evidence; record the result to close G10.
2. Decide whether the structural explanation (V8-14) should remain a consistent hypothesis or be upgraded by an author-designed proof.
3. Decide on the deferred new experiments (counterbalanced timing, scalability, adaptive portfolio) and any v9 snapshot that would make graph IDs unique.

No submission performed.

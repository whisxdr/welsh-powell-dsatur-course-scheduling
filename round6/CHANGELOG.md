# Round-6 Changelog

Date: 2026-11-29. Scope: strict_round6_v8_final_release_prompt (F6-01..F6-08) + master_revision_prompt.

## Changed this round

- `paper/main.tex`: F6-01 corrected K6 counting lemma (union bound 7−2·3=1, constructive parity 6-coloring, chi=6); F6-02 runtime estimator wording + decimal comma (3,09/2,92/3,13).
- `paper/supplementary.tex`: F6-01 same corrected lemma in §XI-C.
- `src/verify_claims.py`: runtime-ratio claim needles aligned to comma decimals (`3,09`, `2,92`, `3,13`).
- New `round6/` deliverables and logs (f601_regression.py/.out, audit.py/.out, claim_ledger.py/.out, CLAIM_LEDGER.csv, PROOF_STATUS.csv, pytest.log, verify_v8.log, qa/ renders, RENDER_REPORT.md, ROUND6_FINDINGS.csv, ROUND6_CLOSURE.md, REPRODUCE.md, COMMAND_LOG.md, RELEASE_MANIFEST.json, CHANGELOG.md).

## Not changed

- `results/frozen/v1`–`v8`: byte-immutable. No new frozen snapshot (stats/data unchanged this round).
- Tables (`paper/tables/`): unchanged. Round-5 V8-01..V8-17 fixes preserved.

## OPEN / BLOCKED — master-prompt wish list (not executed during release closure)

The strict prompt (P02/P26/P74/P75) forbids new experiments, new figures, and score-chasing during final release. The following master-prompt items therefore remain for a separate author-commissioned study; none was fabricated:

1. Counterbalanced (alternating) timing rerun to rule out order bias — needs new benchmark run.
2. Scalability benchmark at |V| ∈ {250, 500, 1000, 2000} — needs new experiment and compute budget.
3. Real Toronto / Carter lecture-timetabling datasets (8–10 instances) — needs real data with licence.
4. RLF algorithm comparison — needs new implementation and results.
5. Adaptive portfolio end-to-end timing (T_clique decision point) — needs instrumented study.
6. Public GitHub repository + Zenodo DOI — F6-08 BLOCKED_EVIDENCE; no DOI/URL may be invented.
7. New Fig.2 (scalability) and Fig.3 (portfolio cost) — depend on items 2 and 5.
8. Target "9.5+" reviewer score — explicitly not chased (strict prompt P75).

## Honest limits

- G10 independent reviewer BLOCKED (no reviewer executed/supplied). Decision HOLD / BLOCKED_EVIDENCE.
- Page count: main 11 pp, supplementary 7 pp; no font/margin tricks used. JISEBI guideline has no page cap (3000–6000 soft word band).
- Truncated 16-hex graph digest is a non-unique structural fingerprint (662/690 unique; one 29-row B-small collision group). The true identity key is (experiment, scenario, seed), verified unique 690/690.

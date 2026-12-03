# Round-6 Release Closure — strict_round6_v8_final_release_prompt + master_revision_prompt

Date: 2026-11-29. Repository: `D:\.1Kuliah\Semester 3\MTK. Diskrit\project`.
Reviewed baseline: round-5 `paper/main.pdf` (11 pp, SHA-256 `ba06def1210fe7d91ddd75c0da9ca20b473bc0cccfdafa8b8231905e52dc181c`) and `paper/supplementary.pdf` (7 pp, SHA-256 `64e1ec0130db37d892adbba61cdee15f149a00edaeb9011444f8bf3c26c97d61`).
Canonical frozen snapshot: `results/frozen/v8` (23 artefacts). All v1–v8 snapshots left byte-immutable.

## Decision

**HOLD / BLOCKED_EVIDENCE.** G0–G9 PASS; G10 (independent reviewer) BLOCKED — no independent-reviewer agent or fresh external review was executed in this session, and no external reviewer PDF was supplied. Per prompt §4/§6 a blocked gate is not PASS. All 8 round-6 findings are closed except F6-08's public-DOI sub-item, recorded BLOCKED_EVIDENCE (no repository/DOI may be fabricated). Master-prompt wish-list items (new timing experiments, scalability benchmark, Toronto/Carter datasets, RLF, adaptive-portfolio timing, public DOI, extra figures) are recorded OPEN in `CHANGELOG.md` — the strict prompt forbids adding new experiments/figures during final release (P02/P26/P74/P75).

## Finding dispositions (F6-01..F6-08)

| ID | Status | Evidence | Data changed? |
|----|--------|----------|---------------|
| F6-01 | VERIFIED_CLOSED | `round6/f601_regression.out` + corrected prose at `paper/main.tex:865-875`, `paper/supplementary.tex:485-492` | No — prose only; verified against regenerated graphs |
| F6-02 | VERIFIED_CLOSED | `round6/verify_v8.log`, verifier needles aligned in `src/verify_claims.py` | No — wording/separator only |
| F6-03 | VERIFIED_CLOSED | `round6/audit.out` identity section | No — disclosure only |
| F6-04 | VERIFIED_CLOSED | `round6/audit.out` certificate section + `round6/PROOF_STATUS.csv` | No |
| F6-05 | VERIFIED_CLOSED | `round6/audit.out` statistics section | No |
| F6-06 | VERIFIED_CLOSED | `round6/verify_v8.log`, `round6/CLAIM_LEDGER.csv` | No |
| F6-07 | VERIFIED_CLOSED | `round6/f601_regression.out` + mechanism-boundary prose | No |
| F6-08 | BLOCKED_EVIDENCE | `round6/RENDER_REPORT.md`; DOI absent from all evidence | No — DOI not fabricated |

Detail per finding (exact diff, artifact path + hash, regression, caveat): `round6/ROUND6_FINDINGS.csv`.

## Gate-by-gate

| Gate | Result | Evidence |
|------|--------|----------|
| G0 immutable baseline / manifest | PASS | v8 manifest SHA-256 `3c224ee5a98389acb1b70da74174b655d7352003622c198607b22cf0ec983ea4`; v1–v7 untouched |
| G1 clean rebuild | PASS | `paper/build_main.log`, `paper/build_supp.log`: 0 overfull, 0 undefined refs |
| G2 exact-solver regression | PASS | `round6/pytest.log`: 332 passed; C5/Grötzsch/wheel fixtures in `tests/test_exact_coloring.py` |
| G3 statistics recompute | PASS | `round6/audit.out`: Holm 3 families, sign balance, paired contrast |
| G4 deterministic provenance | PASS | `round6/verify_v8.log`; round-4 run_a/run_b byte-identical |
| G5 certificate accounting | PASS | `round6/audit.out`: 184+32+232=448, 2 unresolved, 240 skipped |
| G6 claim ledger | PASS | `round6/CLAIM_LEDGER.csv`: 116 claims, 0 mismatches |
| G7 render inspection | PASS | `round6/RENDER_REPORT.md`; 18 PNGs + 2 text dumps inspected |
| G8 no fabricated data | PASS | no new data/DOI/URL; master-prompt items OPEN |
| G9 reviewer fixes preserved | PASS | round-5 V8-01..V8-17 not reopened; only F6-01/F6-02 prose touched |
| G10 independent reviewer | **BLOCKED** | no independent reviewer ran; no external reviewer PDF supplied |

## Final artefacts

- `paper/main.pdf` — 11 pp, 368546 B, SHA-256 `3e93fe0fb236de323116ebb57d79bb27ff718e3cf08545b2d4a68f43a81da316`
- `paper/supplementary.pdf` — 7 pp, 282447 B, SHA-256 `1a5df4b547136a8ce46a2e00ee3656dd51360ae1653d3b0f9c8e35b39472e191`
- Full hash inventory: `round6/RELEASE_MANIFEST.json`

## Author actions remaining

1. Run an independent external reviewer and close G10 (currently the only hard blocker).
2. Confirm the venue length rule (JISEBI has no page cap; main 11 pp / supplementary 7 pp is honest, no font/margin tricks).
3. Supply a real public repository + DOI if required by the venue (F6-08) — not fabricated here.
4. Optionally commission the master-prompt new experiments (counterbalanced timing, scalability |V|∈{250,500,1000,2000}, real Toronto/Carter instances, RLF, adaptive-portfolio timing) as a separate study, not during release closure.

# Round-7 Release Gates (V8 canonical, frozen v1–v8 immutable)

Session timestamp: 2026-11-29 (Asia/Jakarta). All commands below were executed in this
session; none are copied from a prior round. Gate status vocabulary (prompt §63):
PASS / FAIL / BLOCKED_EVIDENCE / NOT_APPLICABLE. A blocked gate is **not** PASS.

| Gate | Subject | Status | Command / source | Exit | Output summary |
|---|---|---|---|---|---|
| G0 | Baseline PDFs = round-6 outputs | PASS | `sha256sum paper/main.pdf paper/supplementary.pdf` vs prompt §02 | 0 | Pre-edit PDFs matched §02 hashes `3e93fe0f…da316` (main) / `1a5df4b5…e191` (supp); V8 manifest `3c224ee5…983ea4`; v9 absent. |
| G1 | Runtime estimator behind 3.09 | PASS | `python round7/estimators.py` + `round7/audit.py`; §12 counterexample | 0 | Only median-of-medians T_median=3.091213→3.09 matches frozen 3.0912; T_mean=3.12, T_paired=3.06, T_colmean=3.13. Abstract/conclusion wording aligned to §18 median form. |
| G2 | Structure theorem + 30 small graphs | PASS | `python round7/f601_regression.py` (reused, re-run) + `round7/audit.py` SMALL_STRUCTURE_CHECK | 0 | 30/30 graphs: m∈[84,87], edges⊆ideal G*(87), ≥1 complete K6 window, parity 6-colouring valid, χ=6; union bound 7−2·3=1; counterexample 84 edges/1 window. Ideal-vs-real wording applied (main). |
| G3 | Unique identity keys + 1:1 WP/DS joins | PASS (with disclosed fingerprint non-uniqueness) | `round7/audit.py` → INSTANCE_ID_AUDIT.csv | 0 | Key (experiment,scenario,seed) unique 690/690; WP/DS join 690/690; 16-hex digest only 662/690 unique (29-row collision group, identical edge sets). Reframe in supplementary applied: digest = auxiliary fingerprint, key = triple. |
| G4 | Certificate union P_exact ∪ P_clique | PASS | `round7/audit.py` → PROOF_UNION.csv | 0 | P_exact=448, P_clique=184, P_all=448, clique_only=0 → all clique certificates ⊆ proven set; 448/450 (99.56%) exact-study, 2 unresolved (B/large L=23 U=24, nodes=2,000,001), 240 not attempted. No gap-denominator change. |
| G5 | Three Holm families + main-test policy + inference | PASS | `round7/audit.py` (Holm recompute) + `round4/STATISTICAL_PLAN.md` values | 0 | A-density m=4, A-size m=5, B-sign m=2; all p≤adj≤1; sign balance (n_WP−n_DS)/(n_WP+n_DS), d=k_DS−k_WP, paired cert Δ=−29.5 pp CI[−39.1,−20.4]; non-significant≠equivalence; main-test labelled as reporting role, not preregistration. |
| G6 | Relabel / intervention provenance | PASS | round4 run_a/run_b CSV+JSON hashes; `round7/audit.py` relabel figures | 0 | PYTHONHASHSEED byte-identical (run_a/run_b SHA `3550612d…`/`9f0d57ca…`); freeze v8 canonical; 5 interventions within-block 100%, reverse 96.7%, between 52.3%, full-random 8.8%; V8 values preserved. |
| G7 | Read-only verify vs regeneration paths | PASS | read `paper/supplementary.tex:533-568` + `python src/verify_claims.py --version v8` | 0 | verify_claims writes nothing; generation path uses v9 (unused), canonical stays v8; v1–v8 untouched this round. |
| G8 | Cross-document consistency | PASS | `grep` embedded refs; claim ledger; language checks | 0 | 116/116 claims match, 0 mismatches; table/figure crossrefs verified against .aux (main Table I/Fig 1; supp Tables I–XI); no stale "386 dari 600", "empat dari tujuh", "3.09" period-form, "pengenal baris"; "kedua keluarga sintetis" retained as legitimate. |
| G9 | Layout + page rule + ALL B&W + audit CSV | PASS | rebuild PDFs; `round7/bw_check.py`; 18-page pixel scan; MONOCHROME_VISUAL_AUDIT.csv | 0 | main 11pp / supp 7pp (no authoritative venue cap); main.log 0 overfull, 0 undefined refs; supp cosmetic vbox only; all 8 figures + 18 PDF pages pure #000000/#FFFFFF (0 coloured pixels); all 21 objects recorded in MONOCHROME_VISUAL_AUDIT.csv. |
| G10 | Independent final audit | **BLOCKED_EVIDENCE** | no independent-reviewer tool / no external reviewer PDF in this session (prompt §03, §61) | N/A | External 9.1/10 score (§03) is author-supplied, not independent: reviewer lacked source/data/logs/venue rules. Cannot pass off session tests/hashes as independent verification; must not fabricate a multi-agent review. |

**Applicable-gate outcome:** G0–G9 PASS, G10 BLOCKED_EVIDENCE. Because a blocked gate is not
PASS, the release cannot be marked RELEASE_READY. Overall decision: **HOLD_EVIDENCE** (the only
remaining blocker is independent audit; no mathematical or data defect remains open).

Author action to clear G10: have an independent reviewer (with source tree, frozen v8 data,
logs and the authoritative venue guideline) re-run §63 representative checks and sign off.

# Round 4 Closure — V7 Manuscript Remediation

Date: 2026-11-29 (Asia/Jakarta)
Input: `C:\Users\ASUS\Downloads\strict_round4_review_and_release_prompt.md`
Reviewed artefacts: `main(20261129-071112).pdf` SHA-256 `170755e...97a274`, `supplementary(4).pdf` SHA-256 `7d4bfacd...ca0f9` — both matched the round-3 output, so the review targeted the current build.
Reviewer score: 8.7/10. Reviewer verdict: HOLD.
Baseline git HEAD: `33750e66890b9ed09b5fe3a06af4bbcaffba9d65` (dirty worktree).
Canonical snapshot: `results/frozen/v8` (23 artefacts). v1–v7 byte-immutable; freeze refuses to overwrite an existing version.

## Decision: HOLD

Reason: gate G10 (independent reviewer closure) is BLOCKED. No subagent-spawn tool exists in this session and no fresh independent reviewer has reproduced the representative figures, arithmetic, or statistics. A blocked gate is not PASS. All 26 substantive findings Q01–Q26 are otherwise closed at source with evidence (22 FIXED_VERIFIED, 2 WITHDRAWN_VERIFIED, 2 NOT_APPLICABLE_WITH_EVIDENCE).

## 1. What was actually wrong

Three defects were substantive, not cosmetic:

1. **Q01 — impossible Holm value.** The B-medium cell printed raw `p=0.500` beside adjusted `p=0.472`. Holm adjustment is monotone upward; `0.472 < 0.500` is impossible. The adjusted value had been copied from the Wilcoxon family, not computed from the sign-test family. Correct pair: `0.500 → 1.000`. Fixed at source in `src/analysis.py` (`holm_family()` asserts monotonicity and excludes undefined tests; `exact_sign_test()` returns `None` for `n=0`) and propagated to four regenerated tables.
2. **Q03 — non-reproducible frozen numbers.** The v7 tiebreak table was seeded with `hash(name) & 0xFFFF`; CPython salts string hashes per process, so the exact v7 cells cannot be recovered from any fixed source. Three processes produced three different seeds. Fixed with an explicit `PROTOCOL_STREAM` map; two runs under `PYTHONHASHSEED=1` and `=2` now produce byte-identical CSV/JSON. v8 supersedes v7; max cell shift 1.5 pp, aggregate 57.2 % → 57.1 %, all shifts inside the old bootstrap CI.
3. **Q04 — overcorrected wording.** The v7 manuscript said the 86.7 % and 57.2 % certification columns "must not be subtracted". The paired contrast over the same 90 graphs is well defined: Δ = −29.5 pp, 95 % CI [−39.1, −20.4] pp, with 32/54/4 graphs worse/unchanged/better. The claim was withdrawn and the paired contrast is now printed.

A fourth item, Q05, was also a prior explanation error: the two relabelling modules do **not** share a permutation stream (0 of 20 permutations overlap); the equal 57.17 % is equality of totals, not a shared RNG. Withdrawn and documented.

## 2. Frozen-provenance change

`results/frozen/v8` differs from v7 in exactly four artefacts:

| artefact | reason |
|---|---|
| `key_numbers.json` | corrected `holm_p_by_scenario`, added `sign_p_by_scenario`, `holm_p_by_scenario_sign`, `sign_pairs_by_scenario`; stale optimality counts regenerated to 448/2/242 |
| `statistics.json` | B blocks now carry sign-test Holm fields; Wilcoxon Holm is `None` for B |
| `tiebreak_interventions.csv` | deterministic protocol-stream regeneration |
| `tiebreak_interventions.json` | same |

The other 19 artefacts are byte-identical to v7. `verify_claims.py --version v8` checks 117 claims across 23 artefacts; all match. v6 and v7 verifiers still pass unchanged.

## 3. Gate ledger

| gate | status | evidence |
|---|---|---|
| G0 frozen baseline | PASS | v8 frozen, 23 artefacts, `--verify` exit 0; v1–v7 untouched |
| G1 claim register | PASS | `round4/CLAIM_LEDGER.csv`, 116 captured claims, 0 mismatches, 1 artefact-only |
| G2 solver correctness | PASS | 332 tests pass, incl. C5/Grötzsch, time/node-limit, timeout-still-proves |
| G3 estimator consistency | PASS | `round4/STATISTICAL_PLAN.md`, E1–E5 distinct and printed with names |
| G4 reproducibility | PASS | hash-seed cross-run byte-identical; frozen v8 authoritative |
| G5 manuscript coherence | PASS | crossrefs resolved, no undefined refs, all 26 findings dispositioned |
| G6 layout / no tricks | PASS | 11 pp main / 7 pp supplement, no font/margin change, tables inspected |
| G7 arithmetic | PASS | 15.0652+10.9054=25.9707, Δ=−29.5 pp CI [−39.1,−20.4], 2 000 001 stop marker explained |
| G8 claim ledger | PASS | 117 claims, 116 captured rows + 1 test-count claim |
| G9 build / test | PASS | 332 passed; both PDFs rebuild with 0 undefined refs |
| G10 independent closure | BLOCKED | no independent reviewer executed; no subagent-spawn tool in this session |

## 4. Page budget (Q11)

The venue guideline (`Author Guidelines JISEBI 2024 [en].docx.pdf`) states "a typical paper contains between 3000 and 6000 words, but there are no rigorous restrictions" and that margins/type styles are built-in. There is **no page cap**. The manuscript is 11 pages (main) and 7 pages (supplement) after adding four statistical tables required by Q01/Q13. No font, margin, or spacing trick was used. If an external 8-page rule is imposed, two honest options remain: move §VII and RQ4 to the supplement, or shorten the literature review. Neither was done silently.

## 5. Deliverables

`paper/main.pdf`, `paper/supplementary.pdf`, `round4/ROUND4_FINDINGS.csv`, `round4/CLAIM_LEDGER.csv`, `round4/PROOF_STATUS.csv`, `round4/STATISTICAL_PLAN.md`, `round4/RELABEL_PROTOCOLS.md`, `round4/REPRODUCE.md`, `round4/COMMAND_LOG.md`, `round4/RELEASE_MANIFEST.json`, `round4/ROUND4_CLOSURE.md`, PDF visual-QA renders in `round4/qa/`.

## 6. Author actions before any release

1. Run G10: an independent reviewer reproduces at least one Wilcoxon/Holm cell, the paired contrast, and the 2 000 001-node explanation against the frozen v8 artefacts.
2. Decide whether to keep the extra statistical tables (11/7 pages) or exercise one of the two page-reduction options above.
3. Accept v8 as the canonical snapshot and retire v7 in any downstream material; v7 remains byte-immutable in the repository.

No submission or publication was performed. This round ends at HOLD.

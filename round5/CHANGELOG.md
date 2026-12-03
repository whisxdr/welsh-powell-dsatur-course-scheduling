# Changelog — V8 release (round 5)

## Fixed and verified this round

- V8-01 Table I caption: paired contrast stated rather than prohibited (`paper/tables/tab_relabelcert.tex`).
- V8-02 Table IX col5: relabeled to mean relative reduction R̄ with formula; rho column omitted for width.
- V8-03 Adjusted-p table: added A-size m=5 family; caption now "three families"; size table points to tab:adjusted.
- V8-04 Cross-references: VIII→XI, III→III–VI, VI+VII→VII, PROOF_STATUS round3→round4.
- V8-05 "jumlah sertifikat sama" replaced with near-equal aggregate proportions.
- V8-06 Generation-path freeze version v8→v9.
- V8-07 Provenance locators v7→v8.
- V8-08 B effect renamed sign balance with correct sign convention.
- V8-09 Runtime "3.09× slower" → ratio of medians with one-machine qualifier.
- V8-10 Fingerprint disclosure extended: edge-list-only, not unique; 29 B-small rows share one value.
- V8-11 Complexity wording: stale entries included in O(n+m).
- V8-12 Proof semantics: no resource cut leaving improving branches open.
- V8-13 Statistics: three Holm families, denominators, NA policy.
- V8-14 Structural explanation added as consistent hypothesis (verified edge counts, χ=6).
- V8-15 Arithmetic re-verified, no change.
- V8-16 Audit narrative minimized; abstract conclusion direct; page count reported honestly.
- V8-17 Abstract language tightened.

## Open (author decision; not performed this release)

- Counterbalanced timing rerun (Indonesian review Phase 2).
- Scalability at |V| = 500/1000/2000 (Indonesian review Phase 2).
- Adaptive portfolio end-to-end timing (Indonesian review Phase 2).
- More real ETP instances + public repository DOI (Indonesian review Phase 2).
- v9 snapshot making graph IDs unique (requires regenerating frozen data).

## Not applicable with reason

- Structural small-program lemma as a *proven* claim: strict release prompt §6 excludes it; only verified facts and a consistent hypothesis are reported.
- Numerical reviewer score target: prompt explicitly forbids chasing a score.

## Frozen data integrity

No change to `results/frozen/v1`–`v8`. `freeze_results.py --verify --version v8`: 23 files, exit 0.

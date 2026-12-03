# Round-2 peer review and strict remediation prompt

**Decision:** Major revision; submission hold. **Assessment:** 8.3/10 (qualitative PDF-level review). This is the revision of the earlier 33-finding audit, not a repository verification. M = main physical PDF page; S = supplement physical PDF page. Current source documents:

- `main(20261129-031359).pdf` (9 pages), SHA-256 `515b51a09988945bd1f8bd5e13f2a7917f37b009c4f09a5a2c61685ac80ab3c3`.
- `supplementary(2).pdf` (5 pages), SHA-256 `3211d553ae40ca97dd749ec46fe8d035ff9c3222398f1e9e2a484b8fe6bc5445`.

The earlier `strict_full_review_v6.md` is the baseline issue register. The PDFs continue to identify v6 as their data snapshot; do not assume v7 exists merely because a command mentions it. No repository, raw results, executable solver, source LaTeX, dependency lock, or verification logs were supplied. All status judgments below are confined to PDF-visible corrections; underlying implementation claims require evidence. No external bibliography or venue policy was freshly verified in this round.

## 1. Closure register against the original 33 findings

C = corrected in the visible text (not independent experimental verification); P = partial / unresolved; V = evidence required; O = open. Preserve previous issue IDs; do not falsely mark anything as closed in the repository.

| ID | Status | Round-2 evidence and mandatory next action |
|---|---|---|
| F01 | P | M1 now qualifies interventions; M7 still says mechanism tested and asserts what determines it; S4 XI-C calls the mechanism not separately tested. Distinguish intervention on labels from identification of unique internal mechanism. |
| F02 | P | M5, M7 and M9 disclaim formal equivalence, but M7 says win/tie/loss distribution is the basis for equivalence. Remove all equivalence language as a conclusion; use descriptive ties only. |
| F03 | P | S3 Table III now has exact sign p and undefined B-small p, but B-small r=0 remains ambiguous; Holm columns removed despite promises, A effective n absent, B overall absent. Specify NA, raw/adjusted results, families, exact test settings. |
| F04 | O | M7 and S4 retain 9.0/82.5/80.0 vs 8.2/82.7/80.7; S4 still treats 57.2 pooled agreement as validation. Identify random streams and compare same-label rows. |
| F05 | C | M5 removes sqrt(20) universal claim and adds exchangeable ICC design effect. Clarify that factor is relative to independent variance; keep graph bootstrap. |
| F06 | O | M5/S1/S5 say v6 while S5 commands freeze/verify v7. Freeze and plot are called read-only. Separate immutable verification from new-run generation. |
| F07 | C | M8 explicitly withdraws 0.514 ms and 64.2% end-to-end savings. Remove draft-history narrative from final paper. Retain portfolio as proposed procedure only, unless fully benchmarked. |
| F08 | P | M3 uses distinct color count correctly, but h and optimality gap still lack explicit nonempty-domain scope; S2 claims computable on every graph. Specify NA when denominator zero, and empty graph conventions. |
| F09 | O | S2 distinguishes hf and percent h, but M1/M2 use fraction and M4 Eq.13 percent; M7 Eq.17 omits factor 100. Fix all equations and captions. |
| F10 | C | M6 now correctly interprets R as baseline-relative savings, not optimum gap. M8 conclusion introduces a separate aggregation error (N03). |
| F11 | P | M7 identifies 58% ratio on proven subset; exact counts per cell remain absent, 25.97 versus 25.98 could be rounding. S4 Table VII must provide attempted/proven counts; scope all gap results to proven synthetic graphs. |
| F12 | O | M7 and S4 still assert 39/90 stable across seeds even though S4 explicitly says the seven-seed sweep is unfrozen. Remove or establish with frozen seed-specific evidence. |
| F13 | P | M7 adds 385/600 and 386/600 but does not explain whether random count is rounded effective sum of graph win fractions, majority/best-of-R graph count, or actual paired comparison. Verify exactly; report W/T/L and uncertainty. |
| F14 | P | S4 reports seed and repetitions, but says blocks have equal lengths and not equal sizes (self-contradictory); mapping unequal 7/8-sized blocks remains unspecified. Isolate WP priority and clique bound; record traces and paired contrasts. |
| F15 | C | M6 and M9 remove broad extrapolation to course scheduling and qualify scope to tested graphs. M8 still uses language suggesting patterns persist; narrow to one exam graph. |
| F16 | P | M5 gives graph bootstrap and symmetry assumptions but no zero/tie handling, exact/asymptotic setting, seed value, effect formula, primary correction rationale, or full adjusted table. Document all; add exact sign sensitivity to main contrast. |
| F17 | P | M3 qualifies WP single-word bit assumption; S1 WP proof remains unqualified and DS discussion vague. State actual data structures, bit-operation costs, mex, heap entries, stale checks, and memory model. |
| F18 | V | M3/S1 keys show static deg(v) but text should explicitly distinguish residual degree; audit code/pseudocode, initialization and stale colored pop handling. |
| F19 | P | S1–2 says bounds meet before timeout; M3 implies unfinished search always unproven; M8 allows valid bound closure near timeout. Clarify precise proof status and validated witnesses for all attempted cases. |
| F20 | O | S2 now names illustrative_example.py but still does not show the actual edges, five enrollment lists, or coloring trace. Script pointer is not a manually checkable example in the supplement. |
| F21 | P | M7 caption fixed to reference textual CIs; Table I still gives 82 instead of 82.5. S4 Table VIII still promises absent bootstrap CIs. Add intervals or remove promise and report precision uniformly. |
| F22 | O | M4 V-A points to S I instead of V; M5 V-E to S XI instead of XII; M6 VI-E points to V-D rather than V-C; M7 points to S IX instead of X; M8 cites Table S IV for sign test (actual S Table III). Use labels and validate crossrefs. |
| F23 | P | S3 names StudentSubjectUnique.csv and truncated SHA b1833dc0...; full file digest/version/processing rules and source verification still missing. Validate counts and publish appropriate graph/witness artifact. |
| F24 | P | M1 fixes NP-hardness and decision NP-completeness; M1/M3 still need consistent assumptions about identical slots, capacity, and other constraints; heuristics are not only possible solution. |
| F25 | P | M2 narrows related-work novelty scope, but M1 still makes broad unsubstantiated fairness/frequency assertions. Verify all cited sources and classify classical bound vs empirical novelty. |
| F26 | P | M7 Fig.1 replaces scatter with clearer bars, but its 86.7% bar is separated from lower range by a broken scale with no explicit explanation in caption; graph-level bound/gain relationship lost. Prefer a common linear 0–100% panel or separate panels and meaningful distribution plot in supplement. |
| F27 | P | M6 states ratio of mean per-graph medians, not mean of ratios. M5 timing scope noted, but seven repetitions start WP on every graph; report warmup, GC, ordering, uncertainty, paired timing signs, raw durations. |
| F28 | P | M6 qualifies causal and practical claims; still says near linear versus d(G) and degree, without regression or evidence. Report p-level descriptive trends or provide controlled quantitative analysis. |
| F29 | P | S3 provides generator steps, S4 some random seed metadata, but exact SeedSequence entropy/encoding, RNG operations, candidate ordering, and permutation maps absent. Do not claim exact reproducibility without code/config. |
| F30 | P | M4/M5 and S3 Table VI now distinguish synthetic/real and C row. M1/M7 sensitivity percentages still lack immediate explicit B denominator; M6 says aggregate 86.7→57.2 without specifying B; exact proven count scope needs explicit 448 synthetic plus C. |
| F31 | P | Abstract acknowledges limited intervention support, but uses long draft-style discussion and ambiguous equivalence phrasing; RQ5 heading missing and portfolio contribution not clearly scoped. Compress and synchronize. |
| F32 | V | 332 tests and snapshot checker asserted but no logs or claim ledger supplied; prove semantic coverage and lineage including final PDF claims. |
| F33 | P | Numerous draft-history phrases, repeated words, awkward 'jalankan' nouns, capitalization, mixed term conventions, cramped tables. Run editorial audit; M currently 9 pages. |

## 2. Priority residual and new findings

### N01 — page-limit regression (confirmed; submission blocker if eight-page limit applies)
M has nine physical pages, compared with eight previously. S1 abstract continues to describe the main paper as constrained to eight pages. Target eight pages unless the author establishes a different official limit. Do not alter margins, typography, IEEE geometry, references, or omit material necessary to understand scientific conclusions merely to squeeze space. Move redundant proofs, configuration detail, extended statistics and worked example into supplement; remove draft-history prose; compact references by proper style rather than truncation. Recompile and count pages.

### N02 — snapshot provenance contradiction (confirmed)
M5 and S1/S5 claim v6; S5 instructs freezing and checking v7 and calls final three commands read-only, even though freezing writes a snapshot and plotting may write figures. Do not guess which snapshot underlies PDFs. Establish exact manifest digest for each number/plot; reconcile commands with actual CLI behavior. Preserve v1–v6 and any existing v7. A new candidate must be new, immutable after creation. Existing version paths must refuse overwrite. Document read-only verification independently from regeneration. Running tests does not prove source and PDF lineage.

### N03 — conclusion reports wrong reduction estimator (confirmed)
M8: 'reduksi relatif 7.17% dari rata-rata kWP'. From the displayed rounded means, the ratio-of-means reduction is 100(11.89−11.10)/11.89 = 6.644%; rounding cannot plausibly yield 7.17%. M6/Eq.8 instead reports mean of per-graph percentage reductions. Replace with 'rata-rata reduksi relatif per graf sebesar 7,17%' (follow consistent decimal convention). Recompute both distinct estimators from raw records and store their names, units and denominators. Never change the reported numeric result simply to match incorrect wording.

### N04 — headroom/gain wording confuses percentage points and absorption (confirmed)
M6 says DSATUR takes 8.22% of headroom h on A and 0.20% on B. S Table VI shows mean headroom 33.95%, 0.80%, and gains 8.22%, 0.20% relative to WP. These gains are percentage points on the same scale, not the proportion of headroom absorbed. Ratio of means from the displayed numbers ≈24.21% and 25.0%; do not confuse these with per-instance mean rho or ratio of sums in color units (S2 reports 0.2628 and 0.2438 for A). Define four estimators separately: mean h_pct, mean R_pct, ratio mean R_pct/mean h_pct, mean rho among positive H, and ratio sum D/sum H (five quantities). Label table columns precisely; no universal absorption coefficient. Check 22 nonzero-denominator blocks means 20 A cells plus two B scenarios, and verify from data rather than assumption.

### N05 — Eq.17 still dimensionally inconsistent (confirmed)
If Eq.13 is percentage h, Eq.17 must be `h_pct = 100*(kWP−chi)/kWP + 100*(chi−L)/kWP`. Alternatively write Eq.17 for `h_f` and multiply by 100 for prose. M1/M2 and S2 must agree. Both terms nonnegative; H>0 does not imply suboptimality. Keep empty graph NA. Assert decomposition per record at full precision and only round for display. 15.07+10.91=25.98 versus 25.97 is not definitive error without unrounded values.

### N06 — sensitivity population and stability claims (confirmed ambiguity / unsupported stability)
M7 42.2%, 1.1%, 39/90 are B-specific (38/90 and 1/90 implied by rounding); define exactly whether range over R random or R+original, and whether sign changes include tie-to-win vs strict winner reversal. A fixed original sign does not make comparison seed-invariant. Remove 'stabil lintas benih' from M7 and S4, and remove unfrozen exploratory range unless frozen evidence is produced. Compare same permutations by hashes; do not treat same aggregate as row equality.

### N07 — relabeling estimator and intervention contradiction (requires raw data)
Original A: overall 390 wins minus B 5 =385/600. Random A if graph-average within-label win share is used: `p_hat = (1/600)*sum_i (1/R)*sum_j I(kDS_ij<kWP_ij)`; denominator 12,000 pair evaluations with graph clustering. 386/600 could be a rounded equivalent count or a different statistic. Do not use an integer numerator without exact equality and explicit meaning. Report raw pair wins, ties, losses, per-graph fractions and graph-cluster CIs; separately label graph-majority, mean-color and best-of-R statistics if used. For B, identify the difference between separate random protocol and intervention full random (9.0 vs 8.2; 82.5 vs 82.7; 80.0 vs 80.7), including actual map IDs and R. Check sums within rounding, e.g. medium 6.7+92.7+0.7=100.1 is explainable by rounding.

### N08 — statistical table regression and unspecified inferential target (confirmed)
S3 Table III no longer contains pHolm although M5 and M8 explicitly promise Holm adjustments. B small has no nonzero pairs but r=0; standard signed-rank rank-biserial has zero denominator. Use NA unless an explicit nonstandard convention is defined and justified. Add B pooled row (5 vs 2, p=0.453125) and per-row effective sample n for A and all. Specify zero treatment, tied-rank handling, exact/asymptotic algorithm, continuity correction, effect definition, SciPy version, bootstrap seed and strata. With B medium/large raw sign p=.5/1, Holm within the two testable scenarios gives 1/1; all-tie NA stays NA. If a different family is defined, recompute accordingly. With fixed graph-size/density/scenario design, define mixture estimand and use fixed-strata resampling as appropriate. Do not claim a p-value tests a mean if it is signed-rank. For two primary outcomes, define adjustment or justify prespecified separate questions. An r rounded to 1.00 does not prove all signs positive; verify raw signs. Explicitly state all 690 graphs are synthetic and one real case is not part of inferential pool.

### N09 — controlled intervention overinterpretation (confirmed language / requires data)
M7 says the determining factor is semester order and not within-semester order; S4 says within-block order is unimportant. The data support the tested contrasts for tested instances, not a universal causal exclusion. Labels can affect both algorithms and clique search. Separate (i) graph isomorphism, (ii) label-priority perturbation, (iii) individual algorithm traces, (iv) lower-bound witness. For unequal n=60 blocks, define a mapping based on contiguous ranges whose sizes follow the original block sizes, not an invalid fixed equal-range swap. `semester(i)=floor(i*8/n)` implies sizes 7 or 8 for n=60; n=24 gives 3, n=40 gives 5. Explicitly preserve bijections. Describe whether block shuffle permutes whole variable-sized blocks, reversal reverses within-block order too, and whether within-block randomization is uniform. Freeze paired contrast CIs and exact map witnesses. Use qualified Indonesian: 'Dalam intervensi yang diuji, pengacakan antarblok menghasilkan penurunan sertifikasi lebih besar daripada pengacakan intrablok. Temuan ini mendukung sensitivitas terhadap prioritas blok semester, tetapi tidak mengidentifikasi mekanisme internal yang unik.'

### N10 — an additional mathematical strengthening (conditional proof; independently verify before inclusion)
From S3 Table I and generator definition: small scenario n=24, eight semesters, three courses per semester, window w=2. Edges can join only courses within the same semester or adjacent semesters. The maximal possible graph is a chain of eight 3-vertex cliques with complete joins between neighbors. It has 8*C(3,2)+7*3*3=87 edges. S3 Table II reports 84–87 edges, so at most three edges are missing from this maximal graph. There are seven adjacent-semester six-vertex sets. Each missing edge can spoil at most two of these sets (within-semester edge belongs to at most two; between-semester edge to exactly one). At most six sets can be spoiled. Therefore at least one intact K6 exists, implying chi>=6. Assign the same three colors to each even semester and a disjoint three colors to each odd semester, assigning one color per course within a semester. This gives a valid six-coloring, implying chi<=6. Hence chi=6 for every small-program graph satisfying these structural and edge-count conditions, under any relabeling. This theorem is conditional on the actual generator and counts, not a claim of code verification. It is stronger than an empirical explanation of label sensitivity: the optimum remains exactly six while heuristics may vary. Verify all 30 graph edge sets against allowed supergraph, confirm edge count, enumerate explicit K6 witnesses and six-colorings, and compare exact solver and relabel records. If a condition fails, do not include or broaden theorem. Optional concise lemma in supplement; avoid adding pages to main. This does not prove WP original or DS always reaches optimum; test those separately. Generalization to other scenario sizes/windows requires a new proof, not extrapolation.

Conceptual diagram (not a measured result):

```mermaid
flowchart LR
  S0[Semester 0: 3 courses] --- S1[Semester 1: 3 courses]
  S1 --- S2[Semester 2: 3 courses]
  S2 --- S3[Semester 3: 3 courses]
  S3 --- S4[Semester 4: 3 courses]
  S4 --- S5[Semester 5: 3 courses]
  S5 --- S6[Semester 6: 3 courses]
  S6 --- S7[Semester 7: 3 courses]
  classDef even fill:#c6d9f1,color:#111
  classDef odd fill:#f8d6b5,color:#111
  class S0,S2,S4,S6 even
  class S1,S3,S5,S7 odd
```

Within each block use three distinct colors; the two palettes are disjoint. Adjacent blocks may have missing edges; the diagram depicts the allowed supergraph, not individual observed data.

### N11 — figure and table integrity (confirmed)
M7 Fig.1 uses a broken vertical scale with 86.7 detached above the lower axis. Avoid misleading visual comparisons. Use two separate aligned panels, one certification rate 0–100%, one mean headroom and mean gain on a common linear 0–40% axis. Caption both metrics and graph populations, explicitly mark percentage-point scale. A scatter of R versus h (with diagonal and R=0 line) is useful in supplement if readable. M7 Table I medium random 82 should be 82.5 if exact published value is confirmed. S4 Table VIII caption promises intervals not shown; report actual paired graph-cluster CIs or remove promise. No invented CI values.

### N12 — proof coverage and exact solver semantics (partial/verify)
M3: incomplete search is unproven; M8: timeout can coexist with valid matched bounds. Define PROVEN as valid coloring upper bound and independently established global lower bound equal, or exhaustive proof of no better coloring, regardless of termination flag. Distinguish time/node limit from proof state and record timestamps/event sequence. S1 says only before timeout; replace with precise status semantics. Provide per-cell attempted/proven counts in S Table VII. Report 450 attempted, 448 proven, 240 not attempted, 2 unresolved; C independently proven by clique witness, separately. Do not state no exact gap when solver unfinished but valid proof exists. Validate all 448 exact records, two unresolved, 126 clique certificates and actual C witnesses. If a clique witness also proves optimum outside exact-attempt subset, distinguish 'exact-study coverage' from 'all known optimum certificates' instead of asserting all other 242 have unknown chi automatically. Compute intersections and union from IDs, not summed counts.

### N13 — worked example and reproducibility completeness
S2 calls example manually verifiable but gives no edge list, enrollment table or selection order. Recover original example from actual script; print anonymized enrollment lists, edges, degree table, full WP order, DS saturation/tie trace, both colorings, K3 witness. If script is missing, remove 'manually verifiable' claim or generate a new validated example transparently. Dataset C: full SHA-256, download URL/DOI version, archive member, exact column names, dedup/NA policy, label order, 975 students/156 courses/3129 unique registrations/1029 edges; check source license. Generator config: base entropy, SeedSequence spawn keys/integers, loop and RNG ordering, label mapping, selection method, all versions. Supply a public artifact location if actually available; otherwise honest availability statement. Do not publish identifiable student data.

### N14 — manuscript language, cross-reference and scope cleanup
Correct every wrong reference listed F22, not only first occurrence. S3 contradictory 'all data synthetic' immediately after real data paragraph; scope to B. M6 repeats 'instans nyata instans'; M5 'pernyataan tentang pernyataan'; M7 'praktis berubah' ambiguous (slightly changed or materially changed?), M8 uppercase Kualitas after sentence. 'Draft sebelumnya' throughout should be replaced by current scientific wording; keep revision history in change log, not final manuscript. RQ5 should be explicitly answered in VI-F. Abstract should explicitly label 42.2% as B and explain 9.0/91.0 as graph-weighted across 20 permutations, avoid unsupported equivalence, and clearly say examination dataset. Introduction 'heuristics only' too categorical; qualify. Use consistent terminology clique/klika/klik, numbering, execution, degree, Erdős–Rényi. A 9-page build must be reduced to 8 if limit confirmed, without font/margin hacks. Supplement section headings/table float placement should be sensible; correct S1 eight-page statement after final target confirmed. Verify all references from their primary sources only when available; do not fabricate missing DOIs or metadata.

## 3. Independent checks possible from the PDFs

- All pairs: 390+285+15=690. B: 5+83+2=90. A: 385 wins, 202 ties, 13 losses; 385/600=64.1667%.
- Exact sign: B 5 vs 2: 2(1+7+21)/128=0.453125. Medium 2 vs 0: .5; large 3 vs 2: 1; small n=0 undefined under stated convention.
- 448/450=99.5556%, 448/690=64.9275%, 240+2=242 outside proven exact-study subset. 47/600=7.833%, 78/90=86.667%, 126/691=18.234%.
- Ratio of displayed overall means gives 6.644%, not 7.17%; 7.17% is mean per-instance relative reduction. From displayed family mean gains, (600*8.22+90*.20)/690≈7.174%; including C ≈7.164%.
- Headroom/absorption distinction: 8.22/33.95≈.2421; .20/.80=.25. Ratio of percentage means is not generally either mean rho or ratio of color-count sums.
- S Table VII 12 A cells × 30 =360 if all complete, B 90 attempted minus two unresolved =88. Using the printed rounded cell means and these provisional counts gives pooled WP≈15.7313% and DS≈7.0653%; consistent within rounding of inputs, not a reconstruction of exact values. Verify per-cell counts first. 15.07+10.91=25.98% vs 25.97% reported; unrounded identity may hold.
- d(C)=2*1029/(156*155)≈0.08511, consistent with reported .085. No edge-list verification possible here.
- Table VI headroom weighted by rounded family means ≈29.5832%; displayed 29.59% may follow full precision (rounding intervals allow it). Do not assert error from rounding alone.
- Small-program structural lemma above is a conditional mathematical deduction based on S3, not independently verified graph data.

## 4. Copy-ready strict instruction to repository agent

You are the senior scientific integrity reviewer and repository remediation engineer. Correct the revised manuscript and supplement, not only their prose. Treat every claim as unverified until mapped to independently computed evidence. Do not introduce new fabricated evidence, alter seeds to improve results, cherry-pick relabelings, or hide failures. The author wants a rigorous comparative study, not inflated novelty or a guaranteed score. Preserve scope: WP and greedy DSATUR, conflict-only graph coloring, 690 synthetic graphs plus one examination graph. The small-program structural lemma is optional only if verified and useful. Do not add a third experimental algorithm or claim portfolio runtime acceleration without new authorized, validated measurements.

### Phase A — establish immutable lineage and baseline
1. Locate both exact PDFs by name/hash; discover source LaTeX, actual frozen snapshot, artifact manifests and existing version directories. Record git revision, branch, status, full SHA-256, file count and environment. Do not overwrite anything under frozen/v1–v6 or existing v7. Archive a baseline manifest of the two supplied PDFs and all referenced frozen files. If the repository version differs, label `BLOCKED_SOURCE_MISMATCH`; do not assume the current source created these PDFs.
2. Read the previous F01–F33 register and this N01–N14 register. Create `ROUND2_REMEDIATION_LEDGER.csv` with finding_id, severity, status, PDF location, original claim, proposed correction, authoritative source artifact, independent check, tests, final PDF locator and reviewer disposition. Allowed statuses OPEN/PARTIAL/PASS/BLOCKED/WITHDRAWN; a withdrawal requires checking every occurrence.
3. Determine official page constraint; use eight main pages as working constraint inherited from the manuscript unless author/venue documentation establishes otherwise. Record venue evidence or unresolved status. Preserve IEEE document class and legitimate font/margins. No unsupported publication-policy claims.

### Phase B — evidence reconstruction before writing
1. Create independent analysis script that reads frozen raw rows (not copied printed outputs). Reconstruct A/B/C populations, exact attempted/proven/timeout/no-attempt status, graph hashes, paired color counts, all W/T/L, mean differences, baseline-relative percentage mean vs ratio of means, certificate rates, headroom/gain/decomposition, and every displayed numeric value. Derive exact denominators and identify intersections of clique-certified and solver-certified graphs; distinguish coverage of exact-study subset from all proven graphs.
2. Validate each original graph, all greedy colorings and certificate witnesses. Validate clique pairwise adjacency, color assignment completeness and proper coloring, and `L <= chi <= min(kWP,kDS)` where chi proven. For timeouts independently verify proof status. Do not mark proven from a local bound, a mere timeout status, or a solver flag without checkable global justification. Use independent exhaustive solver for small cases and regressions for invalid witnesses, timeout with matching/unequal valid bounds, empty graph, no-edge graph, gapped labels, and relabeling.
3. Produce graph-level statistical table with all tests and exact estimators specified in N08; compute effect correctly with all-zero as NA where mathematically undefined; add sign-test sensitivity and Holm raw/adjusted results. Use design-aware bootstrap and preserve paired graph observations. Document method and seed. Distinguish confidence intervals for mean paired effects from sign/rank-based tests. Do not label equivalence without justified margin and valid test; the preferred fix is to withdraw equivalence entirely.
4. For each relabeling record store graph_id, original/candidate label map, permutation ID/hash, RNG stream ID/seed, WP/DS colors, clique witness/size, same-label W/T/L and selection traces when required. Verify bijections, isomorphism via exact mapped edge set, unchanged degrees and true chi. Compute graph-level random mean win fraction and alternative estimators separately. Compare modules on identical maps row by row. If distinct maps, report separate protocol labels and do not force agreement. Freeze seed-sweep results if claiming stability; otherwise remove stability assertions everywhere. Test tie-to-win versus strictly opposite winner definitions separately.
5. Verify controlled intervention semantics including unequal semester sizes. Report paired differences with graph-level uncertainty; test independent tie priority while holding graph labeling/clique witness fixed where practical. Test whether observed invariance of L holds for exact set of B maps; avoid generalizing beyond tested maps. For N10 lemma, verify generator allowed-edge support and edge counts on all 30 small graphs, explicit K6 witness and parity 6-coloring, then state theorem with exact assumptions or omit if unsupported.
6. Recompute runtime aggregation from original seven raw repetitions and define timing boundaries; provide CI and sign count. If only frozen medians are available, explicitly mark missing raw runs and narrow claims. Keep adaptive portfolio quality theorem and stop-rate; no end-to-end claim unless measured with validated clique finding, certification, graph handling, orchestration and fallback, comparator baselines and paired CI. Existing withdrawn savings must not reappear.
7. Validate dataset C with exact source metadata, full digest and parsing policy. Reproduce 975/156/3129/1029 from original records, verify 13-clique and proper 13-coloring. If source unavailable, mark blocked and narrow provenance claim. Reconstruct worked example from actual script and include adjacency/enrollments and full traces; if unverifiable, remove or transparently replace with independently validated example.

### Phase C — manuscript and supplement corrections
1. Write a single notation source for k, chi, L, H, h_f, h_pct, R_pct, D, gap, rho and domain restrictions. Correct Eq.17 and abstract/intro definitions. Distinguish mean R from ratio means and absorption estimators; label all percentages and percentage points. Use identical symbols and units in tables and figures. Define static-degree DSATUR variant and precise implementation complexity assumptions; provide proof of WP variant equivalence or scope empirical validation, not both inconsistently. Explain adjacency scans, mex and heap lazy invalidation, including arbitrary-precision cost and space.
2. Replace all equivalence, stability, and mechanism-overstatement occurrences identified N06–N09. Narrow claims to observed protocols, no unsupported extrapolation to actual scheduling. Clearly state one examination graph, no room/instructor constraints. Change 'only heuristics available' to 'heuristics are a practical option'. Ensure each RQ has explicit result. Remove draft-history prose; preserve previous results/withdrawals in separate revision log. Correct crossrefs via LaTeX labels and validate actual final numbering in both PDFs.
3. Redesign Figure 1 as two linear-axis panels (certification 0–100; headroom/gain separate shared linear axis), readable font at final column width, vector output. Supplement may include R vs h scatter with diagonal bound and zero, and paired intervention point plot showing graph-level CIs. Build from frozen artifacts only, no synthetic illustration labeled as evidence. Distinguish 9.0 and 8.2 full random protocols in any plot. Include complete Table III, exact-study per-cell counts, Table VIII CIs or honest caption, and Table I precision. Ensure figure labels and captions include populations, units and estimator names. Don't use misleading axes or hidden data.
4. Compress main to eight pages if required through removing redundancy, moving supporting details to supplement, tightening related work and abstract; no illegitimate geometry changes. Keep primary results, assumptions, limitations and enough methods to assess correctness. Ensure supplement is complete and references accurate. Check abstract word count against verified venue rule if available. Verify all cited references and licenses or label unresolved; do not invent citations. Use professional Indonesian, standard terminology and typography. No 'previous draft' references in final results.
5. Generate every numeric table and figure from verified snapshot artifacts and templates; no hand-edited rounded values that break lineage. Maintain a claim ledger mapping each numeric and nonnumeric scientific assertion to artifact, source code/version, estimator and location; add negative fixtures for incorrect units, denominators, labels, stale version, misleading equivalence, and proof status. Test claim extractor against final PDF not only LaTeX source. Validate rounding tolerances with unrounded data.

### Phase D — final release gates (all mandatory or explicitly blocked)

```mermaid
flowchart TD
  A[Immutable baseline + source match] --> B[Independent evidence reconstruction]
  B --> C[Mathematics, algorithms, statistics, relabeling checks]
  C --> D{All retained claims supported?}
  D -->|No| E[Fix, narrow or withdraw; log blocker]
  E --> B
  D -->|Yes| F[Regenerate tables and manuscript]
  F --> G[Compile and visually inspect both PDFs]
  G --> H[Independent review + claim ledger]
  H --> I{All release gates passed?}
  I -->|No| E
  I -->|Yes| J[Freeze new candidate; recommend author approval]
```

| Gate | Required evidence |
|---|---|
| G0 baseline integrity | Hashes of every original frozen file unchanged; exact current snapshot identity established. |
| G1 mathematics | Eq.8/13/17 and supplement unit/domain consistency; counterexamples and valid proofs checked; N10 conditional if retained. |
| G2 algorithms/solver | Independent coloring and clique validators, static variant semantics, proof status fixtures, exact coverage and witness audit. |
| G3 statistics | Raw reconstruction, full Holm table, NA handling, graph/strata bootstrap, effect/test specifications, all denominators. |
| G4 relabeling | Same-label pairs, permutation-map hashes, row equality cross-module, sensitivity definition and block intervention details; unsupported seed stability removed. |
| G5 optimality | Complete per-cell attempted/proven counts and union of proof types, 448/450/690 and real case distinct. |
| G6 runtime | Explicit aggregation and scope; unmeasured portfolio savings absent; timed claims supported. |
| G7 reproducibility | Read-only verification of cited snapshot; fresh-run commands separate, runnable config/environment/data hashes; no freeze overwrites. |
| G8 claims | All retained numeric and semantic claims independently mapped, source and PDF checked; no stale contradictions. |
| G9 publication quality | Correct references, complete figures/tables, no clipped/overlapping content, main page count complies with documented requirement. |
| G10 independent review | Reviewer report for each finding; unresolved blockers explicit; no claim that tests alone prove scientific validity. |

### Required deliverables
- `ROUND2_REMEDIATION_LEDGER.csv`, `ROUND2_REVIEW_REPORT.md`, `CLAIM_LEDGER.csv`, exact-study manifest, statistical table and relabel/protocol manifest, independent validation outputs, dependency/config/data manifests, full hash audit and test logs.
- Corrected `main.pdf` and `supplementary.pdf` plus their source and figures, build log and rendered-page inspection report. If exact filenames differ, record real names.
- Snapshot/version manifest and explicit commands for verification only versus fresh generation. Verify actual CLI options; never run a guessed command that mutates data. New freeze only after independent reconstruction and before final compilation verification; verify after final build. If a new snapshot is necessary, select next unused version and synchronize every reference.
- Before/after table for every changed/withdrawn result and explanation; distinguish numerical corrections from interpretation changes. If data are unchanged, say so only after hash checks.
- Final disposition `SUBMISSION_HOLD` or `READY_FOR_AUTHOR_REVIEW`; not 'accepted' or 'publication guaranteed'. Block any unresolved critical claim, missing proof, contradictory version or page-limit failure. Report actual test counts and results, no invented pass numbers or fake reviewer approvals.

### Prohibited shortcuts
Do not rewrite contradictions cosmetically while leaving tables wrong; do not equate identical aggregate rates with implementation equality; do not silently convert NA to zero or p=1; do not use unverified numbers as fixture targets; do not change samples/seeds to make claims true; do not equate conditional theorem with verified generator behavior; do not sacrifice academic integrity for a target score or page count; do not add hypothetical graphs to benchmark; do not claim any inaccessible artifact was checked. If evidence unavailable, explicitly withdraw or mark blocked and state what would resolve it.


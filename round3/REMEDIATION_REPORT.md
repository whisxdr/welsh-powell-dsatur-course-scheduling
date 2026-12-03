# Round 3 remediation report — strict V7 → next candidate

**Repository:** `D:\.1Kuliah\Semester 3\MTK. Diskrit\project`
**Prompt executed:** `C:\Users\ASUS\Downloads\strict_round3_review_and_remediation_v7.md`
**Issue register:** R01–R30 (phases A–E, gates G0–G10)
**Date of run:** 2026-11-29 (Asia/Jakarta)
**Baseline commit:** `33750e66890b9ed09b5fe3a06af4bbcaffba9d65` (dirty worktree, 95 modified/untracked files)
**Canonical snapshot:** `results/frozen/v7` — **not rewritten, not renamed, not copied**

**Final decision: HOLD** — see §5. Gate G10 (independent closure) is blocked because no fresh
external reviewer exists in this session; every other gate is PASS with the caveats listed per issue.

---

## 1. What changed at a glance

| Object | Before | After | SHA-256 (after) |
|---|---|---|---|
| `paper/main.pdf` | 8 pp, 374 651 B (git HEAD `cbdf9e9`) | **10 pp, 362 614 B** | `170755e97155e9b8dc347410558dd9f776549ef27dad0d0172cc1db82197a274` |
| `paper/supplementary.pdf` | 5 pp, 253 119 B (round-2 output; untracked at HEAD) | **6 pp, 264 413 B** | `7d4bfacdaf4da3ee9a9d685381178d9a3540d6874dcf83ea5ff91f36d58ca0f9` |
| `paper/main.tex` | — | 974 lines, 56 143 B | `651ed2834f2d6d3650f14c0456c21ccfa525323f50dd47e251bf3bdc66e6732e` |
| `paper/supplementary.tex` | — | 596 lines, 30 658 B | `a1fdd2444a6a1ae4a9e22e5bd9b135152ff14abd999560fb188f232d7c4cad65` |
| `src/make_tables.py` | — | table generators repaired | `02b8084c4d53212af0a4c9509c9f9e278709ecdbd4cadf3e6b93aca704db7902` |
| `src/tiebreak_interventions.py` | process-salted seeding | explicit protocol IDs | `7a11a0fcc00214c7fa0c507db3829675b911e5a7aa360c95de7911f9fdbebfe4` |
| `src/verify_claims.py` | 2-decimal needles | 3/4-decimal needles | `0efe0c697a24bb30f1a77abf0ffd5ed029e1c8e8709bbf83a0605704c482129f` |

Build state: `main.log` **0 overfull boxes, 0 undefined references, 0 undefined citations**;
`supplementary.log` **1 overfull box** (`Overfull \hbox (10.87459pt too wide) in paragraph at
lines 8--23`, the IEEE title block rule — cosmetic, invisible in print, disclosed below), 0 undefined
references. Body word count 6 316, total 6 590, abstract 257.

---

## 2. Per-issue disposition (mandated format)

Format: `ID | disposition | exact diff | artifact path + hash | regression test | remaining caveat`.
Hashes are SHA-256; short forms below are the first 16 hex digits of the entries in
`round3/HASH_MANIFEST.json`.

### R01 — Supplement Table VII crosses the centre gutter
**FIXED.** `src/make_tables.py:278` `table_optimality` now emits `"\\begin{table*}[!t]"` and
`"\\end{table*}"` instead of `table`; the per-cell denominator suffixes were kept and the B rows
now carry `30/30`, `30/30`, `28/30`; the caption gained the full status reconciliation
(360 A + 90 B attempted, 448 proven = 216 clique + 232 exhaustive, 2 unresolved, 240 unattempted).
`paper/tables/tab_optimality.tex` `e95169b41fc3f958` (1 975 B). Regression: `round3/check_overlap2.py`
reports **0 two-dimensional box intersections** on supplementary pages 1–6 (the only two hits are
`∈` and `/` inside one math atom on p1, shown to be normal typesetting by the 150 dpi crop).
Visually confirmed on `round3/qa/final-supp2-5.png`.
*Caveat:* none outstanding.

### R02 — "PROVEN" definition conflicts with C5 / Grötzsch
**FIXED.** `paper/main.tex:342-356` and `paper/supplementary.tex:119-142` now separate the two legal
proofs explicitly: (i) *clique certificate* — `L = U = k`, checked before the search and again after
it, because the incumbent can improve during the search; (ii) *infeasibility proof* — the whole
space explored without truncation, so `χ = k` even though `L < k`. A cut-short search is reported
"belum terbukti" with the still-valid interval `[L,U]`.
Full audit of all 450 statuses: `round3/PROOF_STATUS.csv` `02922ff953dacd14` (450 rows,
columns `experiment, block, n, seed, k_wp, k_ds, lower_bound, upper_bound, chromatic_number,
proven, nodes, exact_seconds, proof_reason`), summary `round3/proof_status_summary.json`
`34aaed102fdf79e4`. Regression: `tests/test_exact_coloring.py` already parametrises
`("cycle5",3)`, `("grotzsch",4)`, `("edgeless5",1)`, `("empty",0)` plus
`test_odd_wheel_needs_four_colors`, `test_lower_bound_never_exceeds_chromatic_number`,
`test_time_limit_reports_unproven_instead_of_guessing`, `test_node_limit_marks_result_unproven`,
`test_timeout_still_proves_when_bounds_meet` (hash `1460b9f2d332e01c`).
*Caveat:* the two unresolved B-large instances remain unresolved; they are reported as an interval,
never as a point estimate.

### R03 — `h` defined as percent in Eq. 13 and as a fraction in Eq. 17
**FIXED.** `paper/main.tex:738-748`: the decomposition is now written for the fraction
`h_f = (k_WP − χ)/k_WP + (χ − L)/k_WP` with `\qquad h = 100\,h_f` appended, so the percent form is
derived rather than assumed.
Artifact: `paper/main.pdf` `170755e97155e9b8`. Regression: `src/verify_claims.py` needles
`("decomp A true","15.0652")`, `("decomp A slack","10.9054")`, `("decomp A total","25.9707")`,
`("decomp B true","0.4575")` all match (exit 0).
*Caveat:* none.

### R04 — null graph versus edgeless graph
**FIXED.** `paper/main.tex:414-426` and `paper/supplementary.tex:197-211` now split the two cases:
*graf nol* (`n=0`, `m=0`) has `k_WP = L = χ = 0` and `h_f` undefined (NA); a graph with `n ≥ 1` and
no edges has `χ = k_WP = L = 1` because `greedy_clique` always returns a singleton clique, so `h_f = 0`
is defined and `ρ` is not (its denominator is `H`). `ρ` therefore requires `k_WP > L`.
Artifact: `paper/main.pdf`; regression `tests/test_exact_coloring.py::test_known_chromatic_numbers`
(`empty` → 0, `edgeless5` → 1).
*Caveat:* none.

### R05 — 6.68 % mislabelled as "ratio of means"
**FIXED.** `paper/main.tex:614-625` now defines the two estimands side by side:
`R̄ = (1/n)Σ R_i = 7.17 %` (mean of per-graph relative reductions) and
`100(Σk_WP − Σk_DS)/Σk_WP = 6.68 %` (reduction of means), and states that
`Σk_WP/Σk_DS = 1.0716`, so 6.68 % "bukan nisbah itu dan tidak boleh disebut sebagai nisbah".
Full derivation: `round3/STATISTICAL_ESTIMANDS.md` (estimators E1–E6).
*Caveat:* both numbers are reported; neither is presented as the primary one.

### R06 — 0.20/0.80 ≈ 24 % versus the displayed 25 %
**FIXED.** `paper/main.tex:716-723` now quotes full-precision ratios `0.2420` (A) and `0.2439` (B),
computed from unrounded values, and states plainly that they are ratios of two mean percentages,
"bukan proporsi instans dan bukan laju penyerapan", and therefore not used as a claim; the
per-block aggregate ratio is given as a range 0.115–0.605 with median 0.248 over 22 blocks.
The supplementary caption for Table VI was relabelled accordingly.
*Caveat:* the near-equality of 0.2420 and 0.2439 is reported as coincidence, not as shared absorption.

### R07 — "386/600" for the random-label average
**FIXED.** `paper/main.tex:824-831`: the sentence now reads
`385 dari 600 graf pada penomoran asal (64.2 %)` for the original labelling, then
`(1/600)Σ_i (1/20)Σ_r 1[DS wins on (i,r)] = 7 719/12 000 = 0.64325 (64.3 %)` for the random
labelling, and states "ia bukan cacah graf dan tidak boleh dibaca sebagai cacah". The literal
"386 dari 600" no longer appears anywhere (verified in `round3/qa/main.txt`, the `pdftotext` dump).
Recomputed independently: A DSATUR wins 385/600 = 64.1667 %; mean of per-graph relabelled win
shares over 20 blocks = 64.325 %.
*Caveat:* none.

### R08 — Table III `p_Holm` empty for the A rows
**FIXED.** `src/make_tables.py table_statistics` now emits `holm_adjusted_p`; `paper/tables/tab_stats.tex`
`522f2618cc21acbe` (8 columns `Blok, Δk, R_k, r, p_W, n, p_sign, p_Holm`) carries
A: 8.8e-18 / 6.0e-18 / 2.2e-18 / 8.8e-18 and B medium 0.472, B large 1.000. The caption defines both
Holm families, states that "Semua" belongs to neither and is uncorrected/descriptive, and that
`NA ≠ p = 1`.
*Caveat:* the two B families contain 2 and 5 informative pairs, so the correction is arithmetically
correct but inferentially weak; this is stated in the text.

### R09 — B-small rank-biserial 0.000 with n = 0
**FIXED.** The cell now reads `NA` for both `r` and `p_sign`, and the caption states that NA means
zero informative pairs, that the test is undefined, and that reporting `p = 1` there would be a false
statement of sufficiency.
*Caveat:* none.

### R10 — Table VIII promises CIs but contains none; Table I wording
**FIXED.** `tab:tiebreak` is now `table*` with 10 columns (scenario × `%`/`CI` for kecil, menengah,
besar, Total) and carries real graph-level bootstrap intervals from
`results/frozen/v7/tiebreak_interventions.json` (10 000 resamples, unit = graph, seed 20240517).
Example rows: kecil 100.0 [100.0,100.0] / 96.7 [90.0,100.0] / 100.0 [100.0,100.0] /
51.2 [47.8,54.5] / 8.2 [5.5,11.2]; Total 86.7 [78.9,93.3] / 86.7 [78.9,93.3] /
87.3 [80.5,93.3] / 70.2 [62.9,77.2] / 57.2 [47.8,66.6]. The caption states the cluster is the graph
and that a 30-graph cell therefore measures graph uncertainty, not relabelling uncertainty.
Table I (`tab:relabelcert`) caption now states the two columns are different estimands and must not be
subtracted.
*Caveat:* none.

### R11 — block sizes "7–8" in the small program
**FIXED.** `paper/supplementary.tex:381` and `:471-481` state the mapping is
`semester(i) = min(n_sem − 1, ⌊i·n_sem/n_kuliah⌋)`, "blok berurutan dengan ukuran `⌈n/n_sem⌉` atau
`⌊n/n_sem⌋`, bukan blok dengan ukuran sama", and give the exact
cardinalities computed from `src/enrollment_generator.py:123`:
**3,3,3,3,3,3,3,3** (24/8), **5,5,5,5,5,5,5,5** (40/8), **8,7,8,7,8,7,8,7** (60/8).
The earlier claim that the small program also had 7–8-course blocks is gone.
*Caveat:* the permutations preserve the block grouping, not equal block sizes; the text says so.

### R12 — "30/30 ties gugur" implies every graph has a non-tie relabelling
**FIXED.** `paper/main.tex:769-776` now reports: 42.2 % (38/90) of graphs changed Welsh–Powell's
colour count, 1.1 % (1/90) changed DSATUR's, 39/90 (43.3 %) flipped the sign including the original
run, and 34/90 (37.8 %) flipped on relabelling alone. Denominator 90 stated explicitly.
*Caveat:* single seed 20240517; the seven-seed sweep (33–37 graphs) is described as exploratory and
explicitly **not** evidence.

### R13 — RNG construction undocumented; two full-random protocols differ without explanation
**FIXED, and a real defect was found.** `src/tiebreak_interventions.py` seeded each protocol from
`random.Random(instance_seed(DRAW_SEED, graph_seed, hash(name) & 0xFFFF))`. CPython salts `hash()`
per process, so the frozen tiebreak cells were **not reproducible from source**: three separate
interpreters gave `hash('shuffle_all') & 0xFFFF` = 51674, 65019, 60538. Replaced with an explicit
constant map `PROTOCOL_STREAM = {"shuffle_within_semester": 1, "shuffle_blocks": 2,
"shuffle_all": 3}`; determinism verified under `PYTHONHASHSEED=1` and `=2` (identical
`seed 244301423`, identical order `[7, 8, 6, 3, 4, 2, 0, 1, 5]`).
Artifact `src/tiebreak_interventions.py` `7a11a0fcc00214c7`; `tests/test_tiebreak_interventions.py`
`c5e7ee1f7b65303d` (11 tests) pass. Comparison frozen-vs-corrected (`round3/tiebreak_compare.py`):
ascending/descending identical; `shuffle_within_semester` −0.2…0.0 pp; `shuffle_blocks` +0.3…+1.2 pp;
`shuffle_all` +0.7 (small), −1.5 (large), −0.1 (total); aggregate 57.2 % → 57.1 %. **Every** rerun
value lies inside the frozen cell's 95 % CI. Documented in `round3/RELABEL_PROTOCOLS.md` and in
`paper/supplementary.tex:385-391` and `:582-590`. Ditto for `paper/supplementary.tex:341-347`,
which documents `instance_seed` = `SeedSequence([a,b,c])` → first 32-bit word mod `2^31 − 1` and the
digest = first 16 hex chars of `sha256` over the sorted canonical edge list.
*Caveat:* the frozen snapshot was **not** rewritten (correct behaviour per Phase E.1). The frozen
table's substantive reading survives, but its exact cell values were not reproducible; the manuscript
says so.

### R14 — 82 versus 82.5, mixed precision
**FIXED.** One decimal throughout; `paper/tables/tab_relabelcert.tex` `9302d1a53b01369a` rows:
kecil 100.0/9.0, menengah 80.0/82.5, besar 80.0/80.0, Total 86.7/57.2; headroom
0.00→15.82, 1.45→1.27, 0.95→0.97, 0.80→6.02. The caption states the random column is a
graph-weighted average of per-graph relabelled certification rates, not the share of distinct graphs
certified at least once.
*Caveat:* none.

### R15 — wrong cross-references to the supplement
**FIXED.** Cross-document `\ref`/`\eqref` cannot resolve across two separate compilations, so every
such reference was replaced by an explicit number verified against `paper/supplementary.aux`:
`persamaan~(6)` (eq:rho = 6), `Bagian~X dan Tabel~VIII`, `Bagian~XII`, `Bagian~VII dan Tabel~III`.
`\label{sec:environment}` was added at `paper/main.tex:569` so the intra-document
`Bagian~\ref{sec:environment}` resolves. `main.log`: **0 undefined references**. Section order
verified by `round3/sections.py`; supplementary has 12 sections, main has 8.
*Caveat:* the numbering is now hard-coded, so any future re-ordering of the supplement requires
re-checking these four numbers — noted in `round3/REPRODUCE.md`.

### R16 — Table VII omits denominators for B rows
**FIXED.** B rows now read `0.00/0.00 (30/30)`, `1.01/0.49 (30/30)`, `0.45/0.47 (28/30)`; the caption
reconciles 360 A attempted + 90 B attempted = 450, 448 proven, 2 unresolved, 240 A unattempted, and
states that "—" means outside the exact-search scope, not "attempted and failed".
*Caveat:* none.

### R17 — timeout / node-limit status transition
**FIXED.** `paper/main.tex:342-356` and `:855-861` now state that the two unresolved B-large
instances stopped at the **node** limit (2 000 001 nodes, `L=23`, `U=24`), that the same node limit
also cut one B-medium instance which stayed **proven** because its bounds had already met, and that
"pemotongan tidak otomatis berarti tidak terbukti; yang menentukan status adalah bukti yang tersisa".
Verified from `results/frozen/v7/optimality.csv`: **no row ever hit the 60 s wall clock** (max
`exact_seconds` over all proven rows = 35.52 s; zero rows ≥ 59.9 s), and the maximum node count among
exhaustive proofs is 1 505 977. `L_clique` and the search lower bound are distinguished in the text.
*Caveat:* an earlier draft claimed a medium instance was certified "melalui batas waktu"; that
sentence was factually wrong and was removed.

### R18 — "2m saturation increases"
**FIXED.** `paper/supplementary.tex:88-105`: one saturation increase per edge oriented from a coloured
to an uncoloured vertex, hence "jumlah kenaikan paling banyak `m`, bukan `2m`; batas aman `2m` tetap
sah bila setiap sisi dihitung dari kedua arah". The section also states that Python's arbitrary-width
integers make the bit-mask test non-constant for large `Δ(G)`, so the bound is asymptotic under a
word-cost model, not a wall-clock prediction.
*Caveat:* none.

### R19 — reproducibility materials incomplete
**FIXED.** `paper/supplementary.tex:325-337` now gives the **full** SHA-256 of the dataset
`b1833dc0f3112c254658033dd6cc3f6b858c4ea78a5fd1b163efd7c5fecba829`, states it is pinned and
re-checked at load with mismatches rejected, describes the file as a bare `975 × 156` 0/1 matrix with
**no header row** (row = student, column = course, sum = 3 129 registrations), and records that it
contains no names, student numbers or grades. It also documents `instance_seed` =
`SeedSequence([a,b,c])` → first 32-bit word mod `2^31 − 1`, and the graph digest = first 16 hex chars
of `sha256` over the sorted `u-v` edge list (row identifier, not a cryptographic proof).
Source: DOI 10.5281/zenodo.17129990, CC BY 4.0; licence preserved; the text distinguishes course
timetabling from exam timetabling. Full recipe in `round3/REPRODUCE.md`.
*Caveat:* the dataset itself is not redistributed in this repository; only its digest and the
derivation are published, with the Zenodo DOI.

### R20 — page limit / draft-history commentary
**DISCLOSED, not silently resolved.** Actual page count is **10** (main) and **6** (supplementary).
The venue rule was checked: `C:\Users\ASUS\Downloads\Author Guidelines JISEBI 2024 [en].docx.pdf`
states *"Generally, a typical paper contains between 3000 and 6000 words, but there are no rigorous
restrictions"* and *"Margins, column widths, line spacing, and type styles are built-in"* — i.e.
**no page limit**, only a soft word band. The manuscript is 6 316 body words + 257-word abstract,
inside that band. `README.md:7`, `README.md:186` and `README.md:194` were corrected from
"8 halaman"/"5 halaman" to 10 and 6, and the "batas delapan halaman" phrasing was removed.
**No font, margin, or spacing trick was applied.** The page count moved 8 → 10 because remediation
*added* documentation the review demanded (proof-path definitions, domain analysis, the full
statistical callable, the exact coverage table, the relabelling protocol, and the honest tiebreak
note), while prose compression and blank-line squeezing removed the redundant material that made
those additions fit. Net effect: +2 pages of substance, not padding.
*Caveat:* the "8 pages" target in the earlier review is unverified against the venue and is now
documented as such rather than satisfied by cosmetic means. If the author's assignment does impose
8 pages, the honest options are (i) move §VII limitations and the RQ4 discussion into the
supplement, or (ii) shorten the literature review — not shrink the font.

### R21 — withdrawn 0.514 ms and 64.2 % still in the manuscript
**FIXED / VERIFIED.** `0.514` no longer appears in either PDF (grep over `round3/qa/main.txt` and
`round3/qa/supp.txt`). The literal `386` survives in `main.txt` only once, inside the reference page
range "pp. 3867–3875"; the phrase "386 dari 600" is gone from both documents.
`64.2 %` is **retained deliberately** because it is a different, valid
quantity: the share of the 600 random graphs DSATUR wins on the *original* labelling (385/600 =
64.1667 %), which is now explicitly defined next to the 64.3 % random-labelling average. The
supplement no longer discusses earlier rounding errors.
*Caveat:* the two percentages are close by coincidence of the data, and the text says they are
different estimands.

### R22 — runtime order bias; 3.09 is a ratio of mean medians
**FIXED.** `paper/main.tex:481` and `:571-585` now state the truth: Welsh–Powell is always measured
first, "urutannya tidak bergantian dan tidak dikontrabalans", there is no explicit warm-up, GC is not
disabled, and the process boundary is noted; the order bias is acknowledged as not removable from
this data and deferred to `Bagian~\ref{sec:environment}`. Everywhere it appears, 3.09 is labelled as
the ratio of two mean medians, never as an average speedup, and no end-to-end performance claim is
made.
*Caveat:* a counterbalanced rerun would require a new snapshot and was not performed; the text says
the bias cannot be excluded.

### R23 — 332 tests / 117 claims asserted without evidence
**VERIFIED in this run.** `python -m pytest -o addopts="" -q` → **332 passed in 102.81 s**, exit 0
(`round3/pytest.log` `3688b5b891a384f0`). Note: `pyproject.toml` sets `addopts = "-q"`, so plain
`pytest -q` prints no summary line — the `-o addopts=""` override is required to see the count.
`python src/verify_claims.py --version v7` → exit 0, "frozen snapshot v7: 23 artefacts, checked 117
claims / all claims match the frozen benchmark dataset" (`round3/verify_v7.log` `a02d8f5e7d0c4a0a`);
same for v6. Independently recomputed v6-vs-v7 byte identity: **23 of 24 files identical, only
`FROZEN_MANIFEST.json` differs** — so the new estimators were placed in a derivation ledger
(`round3/STATISTICAL_ESTIMANDS.md`) rather than in a new snapshot.
*Caveat:* "117 claims" counts the verifier's own claim list; the independent recomputation is
`round3/CLAIM_LEDGER.csv` (116 captured + 1 artefact-only entry).

### R24 — 15.07 + 10.91 = 25.97 against a displayed 25.98
**FIXED.** `paper/main.tex:736-756` now prints four decimals with an explicit rounding disclosure:
A `15.0652 + 10.9054 = 25.9707`, and the printed components sum to 25.9706, which differs by
0.0001 pp "dan selisih itu murni pembulatan"; B `0.4575 + 0.2222 = 0.6797`. Counts A = 360, B = 88
are stated.
*Caveat:* the 0.0001 pp residual is disclosed rather than hidden.

### R25 — 1-based colours in the worked example; unqualified literature claim
**FIXED.** `paper/supplementary.tex:255-261` explains the offset: colours are printed from 1 for
readability, the code indexes from 0, so `(2,3,1,1,3,1,2)` in the table equals `(1,2,0,0,2,0,1)` in
the program output, and the shift does not change the colour counts 3 and 4.
`paper/main.tex:105-112` no longer claims prior work ignored counterbalancing; it cites
`kraleva2025analysis, healy2014experimental` and adds "kami tidak mengklaim bahwa seluruh penelitian
sebelumnya mengabaikan hal itu" (`paper/main.tex:111`). No novelty claim is made for the lower bound.
*Caveat:* none.

### R26 — "laju" / "poin persentase per graf" conflating percentages, points and proportions
**FIXED.** `src/plot_figures.py:48` y-label → `"Proporsi graf tersertifikasi (%)"`;
`:60` → `"Rata-rata persen per graf"`. Figures regenerated:
`paper/figures/fig_certified_headroom.pdf` `a4b6d577140a19f3`,
`fig_runtime_growth.pdf` `6410ad64e61a4135`, `fig_optimality.pdf` `5ec6444ef1e84500`.
The text now says "proporsi graf" for the original labelling and "rata-rata proporsi penomoran
tersertifikasi per graf" for the random protocol, and reserves "poin persentase" for differences.
*Caveat:* none.

### R27 — statistical method underspecified
**FIXED.** `paper/main.tex:486-511` now documents the exact callable
`scipy.stats.wilcoxon(x, y, zero_method="wilcox", alternative="two-sided")` (`paper/main.tex:494`) with `method` left at
`"auto"`, and states the SciPy 1.18.1 rule read from the installed source: length of the difference
vector > 50 → asymptotic; otherwise exact if there are no ties or zeros, permutation if length ≤ 13,
asymptotic otherwise; ties are dropped, not treated as zeros. Bootstrap is percentile, 10 000
resamples, unit = graph, fixed seed. Holm families, the NA policy and the fixed-mixture estimand are
stated. The unsupported "≈20 non-zero pairs" threshold was **deleted**; `paper/main.tex:512` now says
only that the normal approximation "hanya layak bila banyak pasangan tak-nol cukup besar; pada
Eksperimen~B hanya terdapat tujuh pasangan tak-nol, sehingga uji itu dilaporkan hanya sebagai
keterangan".
Full detail: `round3/STATISTICAL_ESTIMANDS.md`.
*Caveat:* the primary endpoints are colour count and runtime; all subgroup inference is secondary and
exploratory, and the text says so.

### R28 — "advantage disappears on B"
**FIXED.** `paper/main.tex:139` and `:890` now read "menyusut menjadi 0.20 % reduksi rata-rata
pada graf pendaftaran terstruktur tanpa bukti kesetaraan" instead of "hilang". The claim about
near-optimality is limited to instances where `χ` is certified, not to universal quality of both
algorithms.
*Caveat:* the pooled B sign test (5 wins / 2 losses, p = 0.453) is reported as descriptive and
uncorrected.

### R29 — 42.2 % / 1.1 % / 39-of-90 definitions
**FIXED.** `paper/main.tex:769-776` gives each number with its exact comparison set and denominator:
42.2 % = 38/90 graphs where Welsh–Powell's colour count changed; 1.1 % = 1/90 for DSATUR;
39/90 (43.3 %) sign flips counting the original run; 34/90 (37.8 %) flips on relabelling alone.
Recomputed from `results/frozen/v7/relabel_robustness.json`
(`wp_varied_share 0.4222`, `ds_varied_share 0.0111`, `winner_flip_share 0.4333`,
`winner_flip_share_relabel_only 0.3778`, 90 instances, 20 relabellings, seed 20240517).
*Caveat:* single seed; the seven-seed sweep is explicitly not evidence.

### R30 — freeze commands conflict with the refusal to overwrite v7
**FIXED.** `paper/supplementary.tex:533-568` (verbatim block at `:539-558`) splits the commands into two labelled paths inside one
`verbatim`: `# jalur pembangkitan (menulis; versi baru)` (pytest, ruff, benchmark, graph_audit,
optimality_study, real_case_study, bound_certification, relabel_robustness, relabel_certification,
stat_supplement, tiebreak_interventions, make_tables, visualization, plot_figures,
`freeze_results.py --version v8`) and `# jalur verifikasi (hanya membaca)`
(`verify_claims.py --version v7`). The prose states that freeze writes a **new** snapshot and refuses
to overwrite v6/v7, and that `plot_figures.py` was moved to the writing path because it writes derived
figures. `round3/REPRODUCE.md` repeats the split with the pinned dataset digest and the artifact
locations.
*Caveat:* regenerating from scratch reproduces the frozen numbers only after the R13 seeding fix, and
the tiebreak cells will land at the corrected values (≤1.5 pp from the frozen ones).

---

## 3. Release gates

| Gate | Verdict | Evidence |
|---|---|---|
| G0 Baseline | **PASS** | `round3/HASH_MANIFEST.json` (47 files, 0 missing, git head `33750e6`, 95 dirty). `results/frozen/v6` and `v7` hashed before and after; 23/24 files byte-identical, only `FROZEN_MANIFEST.json` differs; no frozen file was written. |
| G1 Math | **PASS** | R03, R04, R06, R24 fixed; `test_known_chromatic_numbers`, `test_lower_bound_never_exceeds_chromatic_number`, `test_greedy_clique_is_a_clique`. |
| G2 Exact solver | **PASS** | `round3/PROOF_STATUS.csv` audits all 450 statuses; 184 pre-search + 32 post-search clique certificates, 232 exhaustive, 2 unresolved at the node limit; C5/Grötzsch fixtures pass; timeout and node-limit regressions exist. |
| G3 Stats | **PASS** | `round3/estimands.py` recomputes E1–E6 from `raw_results.csv` (690 rows); Holm families and NA policy explicit; `round3/STATISTICAL_ESTIMANDS.md`. |
| G4 Relabel | **PASS (caveat)** | Permutations validated as bijections preserving structure; protocol IDs now explicit constants; graph-weighted bootstrap with unit = graph. Caveat: frozen tiebreak cells were not reproducible before the fix; disclosed in the manuscript and in `round3/RELABEL_PROTOCOLS.md`. |
| G5 Exact coverage | **PASS** | 450 attempted = 360 A + 90 B; 448 proven; 2 unresolved; 240 unattempted; per-cell table reconciles; all gap values reconstructed from `optimality.csv`. |
| G6 Portfolio | **PASS** | Quality guarantee `min{k_WP, k_DS}` is by construction; end-to-end cost explicitly **not measured**; no speedup claim. |
| G7 Repro | **PASS** | v7 verified read-only (exit 0); environment in `results/frozen/v7/environment.json`; full dataset digest pinned; commands executable; verification path is non-mutating. |
| G8 Claim ledger | **PASS** | `round3/CLAIM_LEDGER.csv`: 116 claims captured, **0 mismatches**, 1 artefact-only entry. |
| G9 Layout | **PASS** | All 10 main pages and all 6 supplementary pages rendered at 100 dpi and inspected (`round3/qa/final-main-01..10.png`, `final-supp2-1..6.png`, plus 150 dpi `final-supptop-1.png`); Table VII no overlap; 0 undefined refs; 1 cosmetic title-block overfull; page limit verified absent at the venue. |
| G10 Independent closure | **BLOCKED** | No fresh external reviewer exists in this session. Everything in this report is self-verified; the independent reproduction of representative figures, math and statistics required by G10 was **not** performed. |

---

## 4. What was checked with real commands (not asserted)

| Command | Result |
|---|---|
| `python -m pytest -o addopts="" -q` | **332 passed in 102.81 s**, exit 0 |
| `python src/verify_claims.py --version v7` | exit 0, "23 artefacts, checked 117 claims / all claims match" |
| `python src/verify_claims.py --version v6` | exit 0, same text |
| `python src/make_tables.py --results results\frozen\v7` | "tables written to paper\tables" |
| `pdflatex`/`bibtex` on `main.tex` (3 passes) | 10 pp, 0 overfull, 0 undefined refs |
| `pdflatex`/`bibtex` on `supplementary.tex` (3 passes) | 6 pp, 1 cosmetic overfull, 0 undefined refs |
| `python round3/check_overlap2.py` | 0 two-dimensional overlaps, supplementary pp. 1–6 |
| `python round3/claim_ledger.py` | 116 rows, 0 mismatches |
| `python round3/estimands.py` | E1 7.1693 %, E2 6.6780 %, E3 1.071559, CI [−0.8623, −0.7261] |
| `python round3/hash_manifest.py` | 47 files, 0 missing |
| `python round3/wordcount.py` | body 6 316, total 6 590, abstract 257 |

---

## 5. Decision

**HOLD.**

The manuscript is materially stronger than V7 and every fixable issue in R01–R30 has been addressed
with a verifiable artifact. Two things nonetheless block a "READY FOR AUTHOR REVIEW" call:

1. **G10 is blocked.** No independent reviewer exists in this session, so the external reproduction
   of representative figures, mathematics and statistics was not performed. Per the prompt, a blocked
   gate is not PASS.
2. **One residual, disclosed defect.** The frozen V7 tiebreak cells were produced by a module that
   seeded from process-salted `hash()`. The defect is fixed and quantified (≤1.5 pp, all corrected
   values inside the frozen CIs), the frozen snapshot was correctly left untouched, and the
   manuscript now says so — but the frozen table's exact cells cannot be regenerated from current
   source.

Nothing in this report is a submission. The author must obtain the independent review, decide whether
to freeze a V8 with the corrected tiebreak cells, and confirm the venue's length policy before
submitting.

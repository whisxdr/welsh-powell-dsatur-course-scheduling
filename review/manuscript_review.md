# Referee Report

**Manuscript:** *Analisis Perbandingan Algoritma Welsh–Powell dan DSATUR untuk Penjadwalan Mata Kuliah Berbasis Pewarnaan Graf*
**Reviewed version:** `paper/main.tex` SHA-256 `13914003…2dbd15` (832 lines, mtime 2026-11-25 03:21:05 +0700); `paper/main.pdf` 8 pages, SHA-256 `f3d6b2c…430a71d` (built 03:21:19); `paper/supplementary.tex` SHA-256 `44bc47a…c9f6ae`; `paper/supplementary.pdf` 4 pages.
**Recommendation:** **Major revision.**

---

## 1. Overall judgment

This is a substantially revised and, in its core, much stronger paper than the version that reported 83 of 90 ties as evidence that DSATUR's advantage "praktis menghilang" (practically disappears). The two new contributions are real: the certified-headroom bound is correctly defined and honestly caveated, and the vertex-relabelling study is designed with the right unit of analysis. The retraction of the `small_program` equivalence claim is the correct scientific call, and the paper does not bury it.

The manuscript is nevertheless not ready for acceptance. The problems are not with the central idea; they are with traceability, internal consistency, and pointer accuracy:

1. One headline robustness claim for Experiment A (64.6% vs 64.2%) has **no evidence anywhere in the frozen v4 snapshot**, and its baseline number is simply the as-labelled DSATUR win share (385/600).
2. Three supporting numbers (0.11–0.61/median 0.25; 33–37; 93.2%) are either unreproducible from any frozen artefact or contradicted by one (93.2% vs 91.0%).
3. The exact-verification count 447/450 is **wrong by one** for a provable reason: one "unproven" instance has `lower_bound == upper_bound == 13`, so χ = 13 is already certified by the solver's own bounds; the solver only checks `lower >= best` before the search and never re-checks after the incumbent improves.
4. Two "materi pendukung" pointers and one supplementary cross-reference are false in the compiled documents.
5. The abstract and supplementary state the semester-ID/tie-break mechanism as fact, while the body correctly labels it a hypothesis. The body is right; the abstract and supplementary must be harmonised.

None of these requires a new research programme. Most can be fixed in one revision; items 1–3 require re-running or re-freezing small pieces of the pipeline and updating the affected numbers. That is why the recommendation is major revision, not rejection.

---

## 2. Recommendation and justification

**Major revision.** The core contribution is sound and the retraction is largely correct, but the paper's central claim to traceability — "seluruh angka … diperiksa … tidak ada angka yang diketik manual" (supplementary.tex:33–35) — is not yet true. A referee cannot verify a headline Experiment A result, and one headline optimality count is provably off by one. These are fixable, but they must be fixed before the paper can be accepted.

I would not reject: the ideas are good, the relabelling experiment is well designed, and the body's new mechanism paragraph (main.tex:690–698) is exactly the kind of careful hedging the rest of the paper should follow.

---

## 3. Findings

### CRITICAL

#### C1. The Experiment A relabelling claim has no evidence in the frozen snapshot

**Quote (main.tex:702–704):**
> "Pada Eksperimen~A laju kemenangan berpasangan praktis tidak bergeser (64.6\% berbanding 64.2\%), sehingga kesimpulan agregatnya bertahan."

**Why this is critical.** The sentence is the only Experiment A evidence offered for the claim that the aggregate conclusion survives relabelling. It cannot be checked:

- `results/frozen/v4/relabel_robustness.json` has `"configuration": {"experiment_b_relabelings": 20, "experiment_a_relabelings": null, "include_experiment_a": false, "instances": 90, ...}`. Experiment A was not relabelled in the frozen run.
- `results/frozen/v4/relabel_robustness.csv` contains 90 rows, all `experiment=B`.
- A repository-wide grep for `64.6`, `0.646`, `64.2`, `0.642` finds only main.tex:703 and unrelated correlations (`corr_relative_headroom_gain = 0.6464`). There is no artefact with either number.
- 64.2% is exactly 385/600: the as-labelled DSATUR win share in Experiment A (`raw_results.csv` has 385 DSATUR wins among 600 A instances). So the "comparison" is between a frozen baseline statistic and an unfrozen relabelled statistic.
- `src/verify_claims.py` checks neither number.

This is not a rounding dispute. It is an empirical claim presented as a result with no evidence in the submitted snapshot, in a paper whose main methodological selling point is that every number is frozen and checked.

**Action.** Either (a) run `python src/relabel_robustness.py --include-a --a-relabelings 20` (or a justified smaller R), freeze the output in a new snapshot, and report the per-block DSATUR win shares with CIs, R, and seed; or (b) delete the sentence and the inference "sehingga kesimpulan agregatnya bertahan". Option (b) is acceptable only if the paper stops claiming Experiment A robustness.

---

### MAJOR

#### M1. The headroom explanation is protocol-conditional, but the abstract and conclusion state it unconditionally

**Quotes.**
- main.tex:56–59: "Welsh--Powell mencapai batas bawah klik pada 7.8\% instans acak dengan $h=33.95\%$, tetapi pada 86.7\% instans pendaftaran dengan $h=0.80\%$: keunggulan DSATUR hilang karena hampir tidak ada warna yang masih dapat dihemat."
- main.tex:750–753: "yang didukung data adalah bahwa pada graf pendaftaran ruang yang tersedia hampir nol."

**Why this is a major problem.** The h = 0.80% figure is an as-labelled quantity. Under the paper's own relabelling protocol, the same enrollment graphs have `headroom_relabelled_pct = 6.02%` overall and **15.82%** for `small_program` (`relabel_certification.json`; Table I reports 0.80 → 6.02 and 0.00 → 15.82). DSATUR wins 91.0% of `small_program` relabellings. So the "no room left" explanation is true of the generator's labelling, not of the graph family. The room reappears when the labels change, and DSATUR takes it. The two contributions are therefore not independent: the headroom result is itself an instance of the labelling dependence that the second contribution documents.

The paper reports both numbers, and line 379–381 explicitly warns that h depends on the numbering. That is honest. But the abstract and conclusion present the headroom explanation as the general reason DSATUR's advantage vanishes, without saying "on the as-labelled protocol". A reader is entitled to conclude that enrollment graphs have no exploitable room, when the paper's own data show 6.02%/15.82% under random labels.

**Action.** Integrate the two narratives explicitly, for example: "On the generator's labelling, WP is already at the clique bound, so the as-labelled comparison ties; under random labels the room reappears (h = 6.02% overall, 15.82% for small programs), and DSATUR takes it. The 'no room' and 'labelling artefact' explanations are the same phenomenon seen under two protocols." Report h under both protocols in the abstract or conclusion, not only in Table I. Qualify the abstract's causal sentence with "pada protokol penomoran asli".

#### M2. The causal mechanism is stated as fact in the abstract and supplementary, while the body correctly labels it a hypothesis

**Quotes.**
- Abstract (main.tex:61–64): "Pada skenario program kecil, 30 dari 30 seri tidak bertahan: pensertifikatan turun dari 100\% menjadi 9.0\% dan DSATUR memenangi 91.0\% penomoran, **karena** pembangkit memberi nomor menurut urutan semester sehingga pemecah seri menjadi selaras dengan struktur."
- Body (main.tex:690–698): "**Mekanisme yang paling mungkin** adalah pembangkit menomori mata kuliah menurut urutan semester … Mekanisme itu penjelasan yang konsisten dengan data, **bukan hasil uji tersendiri**; yang terverifikasi hanyalah bahwa hasil protokol asli tidak bertahan di bawah penomoran acak."
- Supplementary (supplementary.tex:239–243): "**Akibatnya** nomor yang berdekatan cenderung menjadi tetangga. Welsh--Powell memecah seri dengan nomor terkecil, sehingga urutannya **kebetulan selaras** dengan struktur semester."

**Assessment.** The body's wording is exactly right. The generator source supports the premise: `src/enrollment_generator.py` sets `course_semester = [min(n_semesters - 1, i * n_semesters // n_courses) for i in range(n_courses)]` and draws each student's courses from a window of consecutive semesters. So semester-ordered IDs and semester-local adjacency are real. But the specific causal channel — smallest-ID tie-break aligning WP's order with that structure — has not been isolated. Randomising labels destroys the alignment, but it also destroys any other ID-dependent structure. The evidence is consistent with the mechanism; it does not identify it.

**What would be needed.** At least one of: (i) a direct measure of ID-adjacency alignment (e.g., the share of edges with |i−j| ≤ k, compared with a random labelling); (ii) an intervention on the tie-break (run WP with largest-ID tie-break on the original labels; if the 30/30 certification collapses or reverses, that is strong evidence); (iii) permutations that preserve semester blocks but shuffle within them, separating "block order" from "exact ID order". None of these is in the repository. The paper should either add one cheap intervention (the largest-ID tie-break run is 30 graphs × 1 run) or keep the hypothesis label everywhere, including the abstract and supplementary.

**Action.** Replace "karena" in the abstract with "konsisten dengan mekanisme" or "mekanisme yang paling mungkin"; replace "Akibatnya" in the supplement with "Konsisten dengan". Do not let the abstract assert more than the body.

#### M3. The capture-ratio range 0.11–0.61 / median 0.25 is not reproducible and is misattributed to Experiment B

**Quotes.**
- main.tex:651–654: "pada Eksperimen~A ia mengambil 8.22\% dari 33.95\% ruang, pada Eksperimen~B 0.20\% dari 0.80\%. Nisbahnya tidak konstan antarsel (0.11--0.61, median 0.25), sehingga tidak dapat diklaim sebagai laju penyerapan tetap."
- supplementary.tex:182–184: "Nisbah ini tidak konstan antarsel (0.11--0.61, median 0.25 **pada Eksperimen~B**), sehingga tidak dapat diklaim sebagai laju penyerapan yang tetap."

**What the frozen data actually give** (`bound_certification.csv/json`):

| Estimator | Range | Median |
|---|---|---|
| Per-cell mean capture ratio, 22 non-null blocks | 0.1194–0.6000 | 0.2369 |
| Per-cell mean, Experiment A only (20 blocks) | 0.1194–0.6000 | 0.2369 |
| Per-instance capture ratio (565 with h > 0) | −1.0 to 1.0 | 0.20 |
| Experiment B block means | 0.4167 (large), 0.3333 (medium) | — |
| Experiment B per-instance | 0.0–1.0 | 0.0 |

No single estimator yields 0.11–0.61 with median 0.25. The closest is the per-cell mean range 0.12–0.60, median 0.24. The supplementary's attribution to Experiment B is definitively wrong: the B block means are 0.42 and 0.33, and the per-instance median is 0.0. The sentence exists precisely to show that the authors are not claiming a fixed absorption law; an unsourced range in that sentence undermines its purpose.

**Action.** Recompute the range with a stated estimator and family, or remove the parenthetical. If using per-instance ratios, disclose the negative values (11 instances where DSATUR is worse) and zeros (164), because "bagian ruang yang diambil" can be negative. State explicitly that the per-cell range is 0.12–0.60, median 0.24, if that is what is meant.

#### M4. The optimality count 447/450 is off by one for a provable reason

**Quote (main.tex:707–711):**
> "Celah optimalitas menurut \eqref{eq:gap} terukur pada 447 dari 450 instans yang dicoba (99.3\%), yaitu 64.8\% dari seluruh benchmark; … Tiga instans mencapai batas simpul $2\times10^{6}$ dan dilaporkan sebagai tidak terbukti, bukan sebagai optimum; pada ketiganya batas bawah klik tepat satu di bawah jumlah warna heuristik."

**The provable error.** `results/frozen/v4/optimality.csv` row (B, `medium_program`, seed 823880911) has:

```
k_wp = 14, k_ds = 14, lower_bound = 13, upper_bound = 13, proven = False, nodes = 2,000,001
```

A clique of size 13 is a valid lower bound, and `upper_bound = 13` is the number of colours of a complete colouring found by the search. Therefore χ = 13 is certified by matching bounds; no further search is needed. The solver only checks `lower >= best` **before** the search (`src/exact_coloring.py`, the `if lower >= best: return ExactResult(best, True, ...)` branch). When the incumbent improves to 13 during the search, it never re-checks `best == lower`, so it runs to the node limit and returns `proven = False`. I reproduced this with `node_limit = 2,000,000` and again with `node_limit = 8,000,000`; both return `proven=False, lower_bound=13, upper_bound=13`.

**Consequences.** With this certificate counted:

- proven = **448/450 (99.6%)**, not 447/450 (99.3%);
- share of the benchmark = **448/690 = 64.9%**, not 64.8%;
- the `medium_program` mean gap becomes approximately **1.01% / 0.49%** (WP/DSATUR), not 0.78%/0.25%, because the instance has k_WP = k_DS = 14 and χ = 13, i.e. a 7.69% gap;
- the B range becomes **0.00–1.01%**, not 0.00–0.78%;
- the claim that "pada ketiganya batas bawah klik tepat satu di bawah jumlah warna heuristik" is true for the heuristics, but misleading about the certificate: one of the three is solved by LB = UB; only the two large instances (LB = 23, UB = 24) are genuinely open.

This is a factual error that can be proved from the submitted artefacts, not a matter of interpretation. The qualitative conclusion (both heuristics are close to optimal on B) is unchanged, but the headline count is wrong and the solver has a fixable bug.

**Action.** Fix `exact_chromatic` to return `proven=True` when `best == lower` (and call `check_coloring` on that path), re-run and re-freeze, and update all occurrences of 447, 99.3, 64.8, and 0.78 (main.tex:55, 120, 707–708, 721–722, 776–777, 821). Report the three unproven instances by family and say that one is certified by matching bounds.

#### M5. The retraction is justified for `small_program` but asymmetrically argued for `medium`/`large`

**Quote (main.tex:681–684):**
> "Pada program menengah dan besar, tingkat pensertifikatan praktis tidak berubah di bawah penomoran acak (80.0\% menjadi 82.5\% dan 80.0\% menjadi 80.0\%), sehingga klaim bahwa kedua heuristik setara di sana bertahan."

**What the CIs say** (`relabel_certification.json`):

| Block | Base [95% CI] | Relabelled [95% CI] |
|---|---|---|
| medium | 0.800 [0.633, 0.933] | 0.825 [0.687, 0.940] |
| large | 0.800 [0.633, 0.933] | 0.800 [0.657, 0.928] |

The intervals are about 30 percentage points wide. A 10–15 pp artifact cannot be excluded with n = 30. The paper does not report these CIs in the table: `tables/tab_relabelcert.tex` caption promises "Selang kepercayaan 95% dari ''bootstrap'' yang meresampel graf" (line 4), but the table has no CI columns. The stronger evidence is the DSATUR win share under relabelling: medium 6.7% [0.5, 15.3], large 7.8% [1.5, 16.0], versus baseline 2/30 and 3/30. Those numbers show that ties still dominate (~92–93%), which supports the retention. But they are reported only in the malformed parenthetical discussed in M6, not used in the argument.

There is also a logical gap: certification rate measures whether WP is optimal, not whether the two algorithms agree. `k_WP = L = χ` implies a tie (DSATUR cannot beat χ), so certification is a sufficient condition for a tie, not a measure of equivalence. A drop in certification would not by itself prove non-equivalence. The paper should report the win/tie distribution under relabelling, not only the certification rate.

**Is the split justified by the evidence?** Yes, in substance: `small_program` shows a huge effect (100% → 9.0%, DSATUR wins 91.0%), while medium/large show no detected change and a low DSATUR win share. But the written justification is weaker than the evidence and is applied asymmetrically: a strict standard (20 permutations, full retraction) for the block that fails, a lax standard (eyeballing two percentages, no CI, no test) for the blocks that survive. A demanding referee will notice.

**Action.** Add the CI columns promised by the caption. Restructure the retention argument around the relabelling win/tie shares and their CIs. State explicitly: "with n = 30 the CIs are wide; we cannot exclude a small artifact in medium/large, but the DSATUR win share under relabelling is 6.7%/7.8%, so ties still dominate." That is both more honest and more persuasive than "praktis tidak berubah".

#### M6. The DSATUR win-share confidence-interval sentence is malformed

**Quote (main.tex:686–688):**
> "DSATUR memenangi 91.0\% penomoran acak (selang kepercayaan \emph{bootstrap} graf 95\%: 26.3--44.2\% untuk seluruh Eksperimen~B, 6.7\% program menengah, 7.8\% program besar)."

The parenthetical mixes four different quantities:

- 91.0% is the `small_program` win share; its CI is [88.5, 93.3] and is not reported.
- 26.3–44.2% is the **overall Experiment B** win share (35.2%), not a CI for 91.0%.
- 6.7% and 7.8% are point estimates for medium and large; their CIs are [0.5, 15.3] and [1.5, 16.0] and are not reported.

As written, a reader can read the sentence as saying that 91.0% has a 95% CI of 26.3–44.2%, which is impossible and would undermine the retraction. This is a reporting error, not a modelling error, but it is in the most important paragraph of the revision.

**Action.** Rewrite as a small table or separate sentences: small 91.0% [88.5, 93.3]; medium 6.7% [0.5, 15.3]; large 7.8% [1.5, 16.0]; all B 35.2% [26.3, 44.2]. All values are in `relabel_certification.json`.

#### M7. Two supplementary pointers and one cross-reference are false

**(a) Per-instance headroom figure.** main.tex:664: "Materi pendukung menampilkan ruang tersertifikasi per instans sebagai gambar." `paper/supplementary.tex` contains **no figures at all** — no `\includegraphics`, no `figure` environment. It contains `tables/tab_certification` (per family), not a per-instance figure. `paper/figures/fig_certified_headroom.pdf` exists but is not included in either document. A reader who opens the supplementary will not find the promised figure.

**(b) Hardware and test-family list.** main.tex:515–516: "Rincian perangkat keras, daftar keluarga graf uji, dan perintah reproduksi dimuat pada bagian terakhir materi pendukung." The last section (IX, "Catatan Reproduksibilitas") has the frozen-artefact note, the command list, and determinism. It has **no hardware details** and **no list of test graph families**. The hardware is in main.tex:504–509; the family list is in main.tex:383–388.

**(c) "Tabel VI pada makalah utama".** supplementary.tex:209–211: "Tabel~\ref{tab:optimality} pada makalah utama diringkas; versi per sel yang lengkap dimuat di bawah ini." The main paper contains only **Table I** (`tab:relabelcert`). `tab:optimality` is defined only in the supplementary, where it resolves to Table VI — the very table printed below the sentence. The compiled supplementary literally says "Tabel VI pada makalah utama", which is false.

**Action.** Add the missing figure (or change the pointer to "Tabel ruang tersertifikasi per keluarga"), add the hardware and family list to Section IX (or change the pointer), and fix the optimality cross-reference to "Tabel VI di bawah ini" / "tabel optimalitas per sel pada materi pendukung".

#### M8. "Setara" is asserted without the practical-equivalence margin the paper itself requires

**Quotes.**
- main.tex:683–684: "sehingga klaim bahwa kedua heuristik **setara** di sana bertahan."
- main.tex:747–748: "pada graf terstruktur menengah serta besar keduanya **setara**."
- Methods (main.tex:466–470): "setiap pernyataan tentang kesetaraan dinyatakan sebagai kesetaraan praktis dengan **margin yang ditetapkan dari aplikasi**, bukan disimpulkan dari nilai-$p$ yang besar."

No margin is defined anywhere in the paper. The observed evidence is 28/30 and 25/30 ties at baseline, and DSATUR wins 6.7%/7.8% of relabellings. That supports a descriptive statement such as "seri pada ≥92% penomoran" or "perbedaan jumlah warna nol pada mayoritas besar instans". It does not support an unqualified "setara", especially after the paper has spent a section explaining that non-significance is not equivalence. The limitations section calls the equivalence "deskriptif" (main.tex:792), which helps, but the word "setara" in the results and discussion is stronger than "deskriptif".

**Action.** Define the margin (e.g., a difference of zero colours, or at most one colour with a stated tolerance), report a CI or a TOST for the tie-rate difference, and use "seri pada …" rather than "setara" unless the margin is met.

#### M9. The seed-sweep claims 33–37 and 90.7–92.3% have no artefact

**Quotes.**
- main.tex:671–675: "Angka terakhir inilah yang relevan untuk klaim makalah dan **stabil lintas benih permutasi**; definisi yang hanya melihat ke-20 penomoran berfluktuasi **antara 33 dan 37 graf** bergantung benih."
- supplementary.tex:220–226: "Definisi alternatif … memberi angka yang bergantung pada benih permutasi, **antara 33 dan 37 dari 90 graf pada tujuh benih** yang diuji."
- supplementary.tex:248: "Angka ini stabil lintas benih permutasi (**90.7--92.3\% pada lima benih**)."

The frozen run uses one permutation seed (20240517) and yields 39/90 = 43.3% for the as-labelled definition and 34/90 = 37.8% for the relabel-only definition. There is no artefact containing seven seeds, five seeds, 33, 37, 90.7, or 92.3. The script has a `--seed` option, so the sweep is plausible, but its output was not frozen, and `verify_claims.py` does not check any of these numbers. The claim that the chosen definition is "stabil lintas benih" is therefore unverified, and the claim that the alternative is unstable rests on an unrecorded sweep.

**Action.** Add a seed-sensitivity table to the supplementary (seed, 39/90, 34/90, small-program exceedance) and freeze it, or remove the ranges and say "at the reported seed (20240517), the two definitions give 39/90 and 34/90". The latter is sufficient to make the definitional point honestly.

#### M10. "Both heuristics nearly always near optimal at n = 20" is false for Welsh–Powell

**Quote (main.tex:716–717):**
> "Pada graf acak berukuran 20, **kedua heuristik hampir selalu mendekati optimum** (celah DSATUR 1.11--4.17\%), sedangkan pada $|V|=40$ celahnya membesar …"

From `optimality.csv`, at n = 20:

- WP mean gap 9.66%, range 0–50%, and 48 of 120 instances have a gap > 5%;
- DSATUR mean gap 2.64%, range 0–33.33%, and 104 of 120 instances have a gap ≤ 5%.

The parenthetical reports only DSATUR. "Kedua heuristik hampir selalu mendekati optimum" overstates WP substantially. The contrast the paper wants (DSATUR is closer even at n = 20) is real, but it should be stated accurately.

**Action.** "DSATUR hampir selalu mendekati optimum pada $|V|=20$ (celah 1.11–4.17\% per sel); Welsh–Powell masih menyisakan celah rata-rata 9.66\% (hingga 50\%)." This is stronger evidence for the paper's thesis, not weaker.

---

### MINOR

1. **243 vs 244 unproven among 691.** main.tex:658–660 says "seluruh 691 instans, termasuk 243 instans yang $\chi(G)$-nya tidak terbukti". 243 = 690 − 447 (synthetic only). If the real graph is counted as proven (it is, main.tex:729–730), the 691-instance total has 244 not proven. Use "243 instans sintetis" or "244 dari 691".
2. **h is claimed defined on every instance.** main.tex:55 and 373–375 say h is defined on every instance, but h has denominator k_WP. The paper itself excludes empty graphs from R_k for the same reason (main.tex:272–273). Qualify: "untuk $k_{\WP}>0$". No benchmark instance is affected, but the general claim is false as written.
3. **The sign-test formula lacks the cap at 1.** main.tex:456–459: $p=2\sum_{i=0}^{\min(n_+,n_-)}\binom{n}{i}(1/2)^n$. For n = 2 with a 1–1 split this gives 1.5. The code correctly uses `min(1.0, ...)` (`src/stat_supplement.py:52`). Add the cap to the displayed formula.
4. **Holm coverage is overstated.** main.tex:443–446 says "Seluruh analisis subkelompok … disesuaikan dengan Holm". The B exact sign tests (medium p = 0.500, large p = 1.000, overall p = 0.453) are not Holm-corrected, and the `p_Holm` column in `tables/tab_stats.tex` is Wilcoxon-based, while the B conclusions rest on the sign test. Either correct the sign tests or say that only the Wilcoxon subgroup family is Holm-corrected.
5. **"Profil per sel" has no referent.** main.tex:557: "Profil per sel memperlihatkan pengaruh kepadatan pada Eksperimen~A." There is no figure or table in the main paper; the old `Tabel~\ref{tab:colors}` and `tab_stats` references were removed in this revision. Point to the supplementary table by name, or restore a small table/figure.
6. **Table caption ambiguity.** `tables/tab_certification.tex:4`: "kolom kelima adalah bagian yang benar-benar diambil DSATUR." The fifth column is `mean_ds_relative_gain_pct` (8.22), not the share of the headroom (8.22/33.95 ≈ 24.2%). A reader can mistake it for a portion of column 4. Call it "reduksi relatif DSATUR (%)" and, if desired, add a separate capture-ratio column.
7. **Table I typography.** `tables/tab_relabelcert.tex:4` uses `''bootstrap''`, which renders as ”bootstrap” (both closing quotes) in the PDF. Use ``bootstrap''.
8. **B gap range is a range of cell means, not instance gaps.** main.tex:721–722: "Pada graf pendaftaran terstruktur, celah keduanya praktis nol (0.00--0.78\%)". The per-instance maximum in the medium block is 7.69% (and the unproven medium instance adds another 7.69%); two proven B instances have exact χ below both heuristics (15→14, 25→24); the B means exclude 3 unproven graphs (29/30 medium, 28/30 large). Say "rata-rata per sel" and disclose the exclusions.
9. **Kraleva reconciliation is accurate but thin.** main.tex:195–206. The Crossref record confirms 46 graphs, 23 (50.0%) WP, 9 (19.6%) DSATUR, 14 (30.4%) ties. The explanation (different families, densities, sizes, generation, tie-break, incomparable aggregates) is honest and does not claim Kraleva is wrong. It does not mention the most direct alternative: implementation/variant differences (exact vs greedy DSATUR, tie-break, WP variant) could produce a reversed ranking. Given the paper's own finding that tie-breaks matter, this is a natural hypothesis to state. Add one sentence: "Kami juga tidak dapat mengecualikan perbedaan implementasi atau aturan pemecah seri; replikasi pada 46 graf yang sama diperlukan untuk memutuskan."
10. **Abstract scope.** main.tex:59–60: "Dengan 20 penomoran acak per graf, jumlah warna Welsh--Powell berubah pada 42.2\% graf." This is Experiment B only (90 graphs); Experiment A was not relabelled in v4. Say "pada 90 graf pendaftaran" or "pada graf pendaftaran".
11. **Writing and hedging.** Generally precise academic Indonesian. Problems: "berbeda secara kualitatif" (main.tex:629) is too strong for a difference in tie rates; "sering tidak sepadan" (main.tex:625) is an unsupported cost judgment; "Kesimpulan yang dapat dipertanggungjawabkan karena itu bersyarat" (main.tex:66–67) is convoluted; "Ini pernyataan tentang batas, bukan mekanisme internal" is repeated at 649 and 753. The abstract is 235 words, within the normal IEEEtran range; its problem is not length but the missing hedge in the mechanism sentence. Overhedges are less of a problem than missing hedges in the abstract/supplementary.
12. **Repository hygiene.** README says "18 rujukan" but `references.bib` has 19 entries; `tables/tab_wtl.tex` and `tables/tab_relabel.tex` are generated but never included in either document; the six figure PDFs in `paper/figures/` are unused in the compiled paper. The paper has no figures and one table. This is acceptable for an 8-page paper, but the orphaned files and the false figure pointer suggest the trim was not fully audited.

---

## 4. Claim-by-claim verification

All values below were read from `results/frozen/v4/` (or `raw_results.csv`); "Verified" means the value matches the frozen artefact, not that the interpretation is correct.

| # | Claim (location) | Verified? | Correct interpretation / issue |
|---|---|---|---|
| 1 | 11.89 / 11.10 colours, 7.17%, p = 4.2×10⁻⁶⁶, r = −0.95 (main.tex:48–49, 543–544) | **Yes** | Exact rounding of `key_numbers.json`; correct. |
| 2 | 390 / 285 / 15 wins/ties/losses (main.tex:548–549) | **Yes** | 390 + 285 + 15 = 690; correct. |
| 3 | 13 A wins, 10 at \|V\| ≤ 40, 12 at p ≥ 0.3 (main.tex:550–553) | **Yes** | Recomputed from `raw_results.csv`: WP wins 13 (5 at n=20, 5 at n=40, 1 each at 60/80/100); 10 at n ≤ 40; 12 at p ≥ 0.3. Correct. |
| 4 | 24/30 ties at n=20,p=0.1; WP wins 3 and 1 at n=20,p=0.5/0.7 (main.tex:621–624) | **Yes** | Recomputed: 24 ties, 0 WP wins, 6 DS wins at p=0.1; 14 ties, 3 WP wins at p=0.5; 17 ties, 1 WP win at p=0.7. Correct. |
| 5 | Max 30 WP / 29 DSATUR, both at n=100,p=0.7 (main.tex:553–554) | **Yes** | `raw_results.csv`; correct. |
| 6 | A: 47/600 (7.8%), h = 33.95%, DS gain 8.22; B: 78/90 (86.7%), h = 0.80%, gain 0.20 (main.tex:641–652) | **Yes** | `bound_certification.json`; correct. |
| 7 | Capture ratio 0.11–0.61, median 0.25 (main.tex:653; supplementary.tex:183) | **No** | No estimator in the frozen data yields this. Per-cell means: 0.1194–0.6000, median 0.2369. Per-instance: −1 to 1, median 0.20. B block means: 0.4167/0.3333; B per-instance median 0.0. The supplementary's "pada Eksperimen B" is false. |
| 8 | WP varies 38/90 (42.2%), DS 1/90 (1.1%), flip 39/90 (43.3%) (main.tex:668–671) | **Yes** | `relabel_robustness.json`; correct. 34/90 = 37.8% is the relabel-only definition at seed 20240517. |
| 9 | 100→9.0%, 0.00→15.82%, 91.0%, 80.0→82.5, 80.0→80.0, 86.7→57.2 (main.tex:681–688; Table I) | **Yes** | `relabel_certification.json`; correct. |
| 10 | "melampaui batas itu pada 93.2% pengamatan" (supplementary.tex:247) | **No** | Contradicts the frozen 9.0% certification: since k_WP ≥ L always, the exceedance share is 1 − 0.09 = 91.0%, which is also the DSATUR win share. 93.2% appears in no artefact. |
| 11 | 64.6% vs 64.2% for Experiment A relabelling (main.tex:702–703) | **No** | 64.2% = 385/600, the as-labelled DSATUR win share in A; 64.6% has no source. `include_experiment_a = false` in the frozen run. Critical (C1). |
| 12 | 447/450 (99.3%), 64.8%, 15.75/7.06, 61.3/38.7 (main.tex:707–714) | **Partially** | Faithful to `optimality.json`, but 447 is understated by one: one "unproven" instance has LB = UB = 13. Correct count 448/450 (99.6%), 448/690 (64.9%); medium gap ~1.01/0.49; B range 0.00–1.01. See M4. |
| 13 | Real case: 156 courses, 1,029 edges, d = 0.085, 13/13 colours, clique 13, χ = 13, 3.75×, 1.58/0.42 ms; 975 students, 3,129 registrations (main.tex:727–731) | **Yes** | `real_case_study.json`, `key_numbers.json`; correct. |
| 14 | 3 unproven instances, LB one below the heuristic colour count (main.tex:709–711) | **Partially** | All three hit the 2×10⁶ node limit, but one is certified by LB = UB = 13; the third large instance has k_WP = 25, k_DS = 24, LB = 23 (one below k*, two below k_WP). The sentence is true only for k* = min. |
| 15 | B gaps "praktis nol (0.00–0.78%)" (main.tex:721–722) | **Partially** | These are cell means over 29/30 medium and 28/30 large proven instances. Instance-level maximum is 7.69%; two proven B instances have exact χ below both heuristics; three B graphs are unproven. Say "rata-rata per sel". |
| 16 | "kedua heuristik hampir selalu mendekati optimum" at n = 20 (main.tex:716–717) | **No** | WP mean gap 9.66%, 48/120 > 5%, max 50%; DS mean 2.64%, 104/120 ≤ 5%. Only DSATUR is "almost always near optimal". |
| 17 | Kraleva: 46 graphs, 50.0% (23) WP, 19.6% (9) DSATUR, 30.4% (14) ties (main.tex:195–199) | **Yes** | Crossref record confirms the numbers and the title/authors/volume/pages. |
| 18 | 691 instances; 243 unproven (main.tex:658–660) | **Partially** | 691 = 690 synthetic + 1 real; 243 = 690 − 447. If the real graph is counted as proven, 244 of 691 are not proven. |
| 19 | h defined on every instance (main.tex:55, 373–375) | **Partially** | Defined for k_WP > 0; the empty graph has k_WP = 0 and h is undefined. No benchmark instance is affected, but the universal claim is false as written. |
| 20 | 312 tests, 97 claims (main.tex:518; supplementary.tex:33–35) | **Yes** | `pytest --collect-only` collects 312; `verify_claims.py --version v4` checks 97 and passes. The claim "tidak ada angka yang diketik manual" is overstated, however: items 7, 10, 11, 16, and the seed ranges are not checked. |

---

## 5. Statements that should be softened or removed

**Remove or replace (unsourced / false):**

1. main.tex:702–704 — "(64.6\% berbanding 64.2\%)" and the inference "sehingga kesimpulan agregatnya bertahan." Freeze the A run or delete.
2. main.tex:653 and supplementary.tex:183 — "(0.11--0.61, median 0.25)" and the attribution "pada Eksperimen~B". Recompute with a stated estimator or remove.
3. supplementary.tex:247 — "93.2\%". Replace with 91.0% (or explain a different denominator with an artefact).
4. main.tex:673 and supplementary.tex:222, 248 — "antara 33 dan 37 graf", "pada tujuh benih", "90.7--92.3\% pada lima benih". Freeze the sweep or remove the ranges.
5. main.tex:664 — "Materi pendukung menampilkan ruang tersertifikasi per instans sebagai gambar." Add the figure or change the pointer.
6. main.tex:515–516 — "Rincian perangkat keras, daftar keluarga graf uji, dan perintah reproduksi dimuat pada bagian terakhir materi pendukung." The last part is true only for the commands.
7. supplementary.tex:209–211 — "Tabel~\ref{tab:optimality} pada makalah utama". There is no such table in the main paper; change to "Tabel VI di bawah ini" or "tabel optimalitas per sel pada materi pendukung".

**Soften (overclaim / missing hedge):**

8. main.tex:58–59 — "keunggulan DSATUR hilang karena hampir tidak ada warna yang masih dapat dihemat." Add "pada protokol penomoran asli"; report h = 6.02%/15.82% under relabelling in the same breath.
9. main.tex:61–64 — "karena pembangkit memberi nomor menurut urutan semester…" Replace "karena" with "konsisten dengan mekanisme" or "mekanisme yang paling mungkin".
10. supplementary.tex:241–243 — "Akibatnya nomor yang berdekatan cenderung menjadi tetangga…" Replace "Akibatnya" with "Konsisten dengan".
11. main.tex:683–684 and 747–748 — "setara"/"klaim … setara … bertahan". Define the practical-equivalence margin or use "seri pada ≥92% penomoran".
12. main.tex:707–711 — "Tiga instans … tidak terbukti … pada ketiganya batas bawah klik tepat satu di bawah jumlah warna heuristik." Say that one is certified by LB = UB, and that two are genuinely open.
13. main.tex:716–717 — "kedua heuristik hampir selalu mendekati optimum." Only DSATUR is; give WP's mean gap 9.66%.
14. main.tex:721–722 — "celah keduanya praktis nol (0.00--0.78\%)". Say "rata-rata per sel" and disclose the 7.69% instance-level maximum and the 3 unproven B graphs.
15. main.tex:651–654 — "mengambil 8.22\% dari 33.95\% ruang". Report the capture ratio explicitly (A: 0.26 mean, 0.24 pooled; B: 0.38 mean, 0.37 pooled over instances with h > 0) rather than the ambiguous "X% of Y%". The paper's "0.20% of 0.80% = 0.25" is an all-instance ratio, not the pooled capture ratio.
16. main.tex:443–446 — "Seluruh analisis subkelompok … disesuaikan dengan Holm." The B sign tests are uncorrected; say so.
17. main.tex:55, 373–375 — "terdefinisi pada setiap instans". Qualify with k_WP > 0.
18. supplementary.tex:33–35 — "tidak ada angka yang diketik manual." Replace with a precise claim: "angka utama diperiksa oleh verify_claims.py; tabel dihasilkan dari artefak; beberapa angka naratif belum tercakup" (and then cover them).
19. main.tex:629 — "berbeda secara kualitatif". The difference is quantitative (tie rates, 83/90 vs 285/690). "Secara kuantitatif" or "dalam tingkat seri" is accurate.
20. main.tex:625 — "selisih satu warna pada graf kecil sering tidak sepadan dengan biaya tambahan DSATUR." This is a cost judgment without a cost model; soften to "dapat tidak sepadan" or remove.

---

## 6. What is genuinely strong (fair assessment)

1. **The certified-headroom bound is a real contribution.** The chain L ≤ ω ≤ χ ≤ k_H is correct, the derivation in supplementary Section III is careful, and the paper repeatedly says h is an upper bound, not an estimate (main.tex:377–379; supplementary.tex:175–177). The distinction between the bound, the capture ratio, and the per-instance vs pooled ratio is handled with unusual care.
2. **The relabelling design is methodologically sound.** Twenty permutations per graph, graph as the unit of analysis, a bootstrap that resamples graphs rather than relabellings, and an explicit warning that 90 × 20 i.i.d. would shrink the standard error by about √20 (main.tex:497–502). I verified the clustered bootstrap: it takes one number per graph and resamples with replacement (`relabel_certification.py:146–168`). This is exactly right.
3. **The retraction is the right scientific call and is prominently reported.** The `small_program` effect is huge (100% → 9.0% certification; DSATUR wins 91.0%), it is in the abstract, and the paper explicitly says the 30/30 ties must not be reported as evidence of equivalence. This is the kind of self-correction that deserves credit.
4. **The exact sign test is correctly implemented and correctly reported.** `exact_sign_test` returns `None` for zero usable pairs (`stat_supplement.py:50`), the JSON stores `null` for `small_program`, and the paper explicitly refuses to report p = 1 as evidence of equivalence (main.tex:460–464). This is a genuinely good statistical practice, and the p = 0.453 (5 vs 2), 0.500 (2 vs 0), and 1.000 (3 vs 2) values are all correct.
5. **The absolute vs relative reduction split is a genuine clarification.** R falls monotonically (11.14 → 5.49) while D peaks at p = 0.5 (1.153), and the paper correctly explains that the denominator grows with density. This prevents a common misinterpretation.
6. **The paper refuses to declare Kraleva wrong.** The Crossref record confirms Kraleva's 46 graphs and 23/9/14 split; the paper's response is to say the aggregates are not comparable, not that the other study is mistaken. That is scientifically mature.
7. **The reproducibility apparatus is unusually strong for this kind of paper.** Frozen v4 with SHA-256 per artefact, 97 checked claims (`verify_claims.py` passes), 312 collected tests (the four new test files pass, 44/44), and a clear statement that timing is not reproducible. The working `results/` files I compared are byte-identical to `results/frozen/v4/` for the eight key artefacts. The apparatus is good; the problem is that its coverage is not yet complete (see C1, M3, M4, M9).
8. **The limitations section is candid.** It acknowledges one real graph, one institution, no teacher/room/duration constraints, unproven χ on 243 graphs, non-reproducible timing, and exploratory subgroup inference. It is more honest than most papers at this level.
9. **The real-case proof is valid.** A 13-clique plus a 13-colouring proves χ = 13, and the paper says so correctly. The runtime ratio 3.75 and the clustering comparison 0.649 vs 0.397/0.776 are accurate.
10. **The body's new mechanism paragraph (main.tex:690–698) is exemplary.** "Mekanisme yang paling mungkin … bukan hasil uji tersendiri; yang terverifikasi hanyalah …" is exactly the distinction the paper should maintain. The abstract and supplementary should copy this wording.
11. **The paper is honest that the capture ratio is not constant.** It does not claim a general "DSATUR captures X% of headroom" law; it reports the ratio and says it is not constant (even though the specific range is wrong, the intent is right).
12. **The 8-page trim is largely successful.** The final PDF is 8 pages (not 9), the key numbers survive in prose, and the per-cell material is in the supplementary. The defects are pointer-level, not structural.

---

## 7. Answers to the ten assessment questions

**1. Is the retraction sufficient, or over-/under-stated?**
The retraction of `small_program` is sufficient and appropriately strong. The split is justified by the data: `small_program` 100% → 9.0% certification and 91.0% DSATUR wins; medium/large 80% → 82.5%/80.0% with DSATUR win shares of 6.7%/7.8%. But the written justification for keeping medium/large is asymmetric and weaker than the evidence: it relies on two percentages with no CIs, while the caption promises CIs the table does not show. The same artifact could act at smaller magnitude; the paper does not say so. The split is defensible, but the argument should be restructured around relabelling win/tie shares with CIs, and the wide CIs (about ±15 pp with n = 30) should be acknowledged.

**2. Is the causal explanation supported, or speculation presented as fact?**
The premise is supported by the generator source: course IDs are assigned by semester, and students draw courses from consecutive-semester windows. The relabelling experiment shows the effect disappears when IDs are randomized. But the specific channel — smallest-ID tie-break aligning WP with semester structure — is not isolated. Randomization destroys all ID-dependent structure, not just that channel. The body now correctly says "mekanisme yang paling mungkin … bukan hasil uji tersendiri"; the abstract and supplementary still say "karena"/"Akibatnya". So the paper distinguishes the three epistemic categories in the body, but not consistently. A cheap intervention (largest-ID tie-break, or within-semester permutations) would settle it.

**3. Does the certified-headroom framing overclaim?**
Mathematically, no: h is an upper bound, it is proved as such, and the paper never treats it as an estimate. The capture ratio is explicitly said not to be constant. Rhetorically, yes in two places: (i) the abstract/conclusion use h = 0.80% to explain the disappearance without saying "on the as-labelled protocol", while h rises to 6.02%/15.82% under relabelling; (ii) the phrase "mengambil 8.22% dari 33.95% ruang" is ambiguous (the capture ratio is 0.24), and the 0.11–0.61/median 0.25 summary is unsourced. The deeper issue is that h is loose on Experiment A (33.95% vs the A-only proven WP gap of 19.46%; the all-proven mean is 15.75%) and tighter on B (0.80% vs the B-only proven mean of 0.40%); the paper should calibrate the bound against the exact gaps on the 447/448 proven instances. The framing is honest in intent, but the two contributions need to be integrated (see M1).

**4. The Kraleva reconciliation.**
The facts are accurate (Crossref: 46 graphs, 23 WP, 9 DSATUR, 14 ties), and the paper does not claim Kraleva is wrong. The explanation is honest but thin: "different families, densities, sizes, generation, tie-break, incomparable aggregates" is a list of differences, not a demonstrated explanation. It does not consider implementation/variant differences (exact vs greedy DSATUR, tie-break, WP variant), which is the most direct possible cause of a reversed ranking. Given the paper's own finding that tie-breaks matter, the natural sentence is: "Because our results show the ranking is tie-break-sensitive, we cannot exclude that part of the Kraleva disagreement is an implementation or tie-break effect; a replication on the same 46 graphs is needed." That would be more complete, not less. The paper's refusal to adjudicate is correct; it should add the implementation hypothesis and, ideally, a direct replication or a property table.

**5. Statistical validity.**
(a) The clustered bootstrap is correct: it resamples graphs, not relabellings (`relabel_certification.py:146–168`), and the paper states the unit of analysis correctly. (b) The exact sign test is correct, and `None` is returned for zero pairs, as the paper says; the displayed formula lacks the cap at 1, but the code has it. (c) The paper states "kesetaraan bukan ketidaksignifikanan" and refuses p = 1 as evidence, but then asserts "setara" for medium/large without a margin. That is the main inconsistency. (d) Holm is implemented correctly (step-down with monotonicity; I verified the adjusted values in `tab_stats.tex`), but the B sign tests are not corrected, and the `p_Holm` column is Wilcoxon-based while the B conclusions use the sign test. (e) The seven non-zero pairs are handled properly: the sign test is the basis, the Wilcoxon is incidental, and the p = 0.453 is correct.

**6. The 39/90 vs 34/90 discrepancy.**
The explanation is clear and honest: 43.3% = 39/90 includes the as-labelled baseline; 37.8% = 34/90 is relabel-only at the frozen seed; the paper reports both and explains why the first matches the claim about the as-labelled result. This is defensible, not cherry-picking — the chosen number is larger, which supports the paper's "labelling matters" thesis, but the alternative is also reported, and the definitional reason is stated. The weakness is that the 33–37 range and the "stable across seeds" claim are not backed by a frozen sweep. Freeze the sweep or remove the range; the definitional point can be made with the two frozen numbers alone.

**7. The 8-page constraint.**
The final PDF is 8 pages, so the constraint is met. The trim moved all per-cell tables and figures to the supplementary, leaving one table and no figures in the main paper. The essential numbers survive in prose, and the supplementary is 4 pages. But two pointers are false (the per-instance figure and the hardware/test-family list) and one cross-reference is false ("Tabel VI pada makalah utama"). "Profil per sel" (main.tex:557) has no referent. The trim is structurally successful but the pointer audit failed.

**8. Claims traceability.**
`verify_claims.py` passes 97 claims against frozen v4, and most headline numbers are covered. But the coverage is not complete: 64.6/64.2, 0.11–0.61, 33–37, 90.7–92.3, 93.2, 24/30, 10/13, 3/1, 1.58/0.42, and the "120 small graphs" are not checked. Some are correct (24/30, 10/13, 3/1, 1.58/0.42); some are not (64.6/64.2, 0.11–0.61, 93.2, 33–37). The claim "tidak ada angka yang diketik manual" is overstated. The verifier is a strong idea; it needs to cover the narrative numbers or the paper needs to stop claiming universal coverage.

**9. Writing quality.**
The Indonesian is generally precise and academic. The main issue is missing hedges in the abstract and supplementary (the mechanism), not excessive hedging in the body. Minor problems: "berbeda secara kualitatif" (too strong), "sering tidak sepadan" (unsupported cost judgment), "Kesimpulan yang dapat dipertanggungjawabkan…" (convoluted), and repeated "Ini pernyataan tentang batas…". The abstract is 235 words, within the normal IEEEtran range; its problem is the missing hedge, not its length. The typography error `''bootstrap''` is visible in Table I.

**10. Missing pieces.**
Ranked in Section 8.

---

## 8. What a referee would still demand (ranked)

1. **Freeze or remove the Experiment A relabelling claim.** (C1) Without this, the paper's claim that the aggregate Experiment A conclusion survives relabelling is unverifiable.
2. **Fix the exact solver and update the optimality counts.** (M4) Return `proven=True` when `best == lower`; re-freeze; update 447 → 448, 99.3 → 99.6, 64.8 → 64.9, 0.78 → 1.01, and the medium gap. Report the three unproven instances by family.
3. **Freeze the seed-sweep results or remove 33–37 and 90.7–92.3.** (M9) A small table of seeds and both flip definitions would settle the 39/90 vs 34/90 question completely.
4. **Recompute or remove 0.11–0.61/median 0.25, and fix the "pada Eksperimen B" attribution.** (M3) State the estimator and family; disclose negative/zero capture ratios if using per-instance values.
5. **Replace 93.2% with 91.0%.** (M4/M3) This is a factual contradiction with the frozen 9.0% certification.
6. **Restructure the retraction argument around win/tie shares with CIs, and add the CI columns the Table I caption promises.** (M5) Acknowledge that n = 30 gives wide CIs and that a small artifact in medium/large cannot be excluded.
7. **Fix the supplementary pointers and the "Tabel VI" cross-reference; add the missing figure or change the text.** (M7)
8. **Harmonise the abstract and supplementary with the body's mechanism hedge; add the largest-ID or within-semester intervention if the causal claim is to be kept.** (M2)
9. **Define the practical-equivalence margin or soften "setara" to "seri pada ≥92% penomoran".** (M8)
10. **Integrate the headroom and relabelling narratives: state that "no room" is baseline-specific, report h under both protocols, and calibrate h against the exact gaps on the 447/448 proven instances.** (M1, M3)
11. **Fix the n = 20 "both near optimal" sentence.** (M10) It is false for WP and the corrected version is stronger for the paper's thesis.
12. **Fix the minor arithmetic, formula, table-caption, typography, and denominator issues.** (Minor 1–12)

---

## 9. Commands run and provenance

**Provenance.** The review applies to `main.tex` SHA-256 `1391400329fb0cb0a90a51752dfe39a2310fb6b15b4a68269017018b4e2dbd15` (832 lines, mtime 2026-11-25 03:21:05 +0700) and `main.pdf` 8 pages, SHA-256 `f3d6b2c33a3b6803504ffda10b1e30e7b53a603209a798318b70a6552430a71d` (built 03:21:19). `supplementary.tex` SHA-256 `44bc47a7f7096249b1407a7e798a9397b22782309930ac0345daa891edc9f6ae`; `supplementary.pdf` 4 pages, SHA-256 `02006ff98a84fed58e63136a15ddbd96b0acfb5e0b45affc2e517e5c129ccd58`. The source changed once during the review (03:21:05, the mechanism paragraph was improved); the PDF was rebuilt at 03:21:19 and is current. If the authors edit again, line numbers may shift by one or two.

**Commands run:**

- `pdfinfo paper/main.pdf` → 8 pages, A4, created 2026-11-25 03:21:18.
- `pdfinfo paper/supplementary.pdf` → 4 pages.
- `pdftotext -layout paper/main.pdf -` and `pdftotext -layout paper/supplementary.pdf -` → text checks; Table I caption shows ”bootstrap”; supplementary shows "Tabel VI pada makalah utama"; the final PDF is 8 pages.
- `python -m pytest --collect-only -q` → 312 tests collected.
- `python -m pytest -q tests/test_bound_certification.py tests/test_relabel_certification.py tests/test_relabel_robustness.py tests/test_stat_supplement.py` → 44 passed.
- `python src/verify_claims.py --version v4` → "frozen snapshot v4: 19 artefacts, checked 97 claims; all claims match the frozen benchmark dataset".
- Python/pandas one-liners over `results/frozen/v4/raw_results.csv`, `optimality.csv`, `bound_certification.csv/json`, `relabel_robustness.json`, `relabel_certification.json`, `stat_supplement.json`, `key_numbers.json`, `real_case_study.json` → values in the claim table.
- `python` reproduction of `exact_chromatic` on the B/`medium_program` instance with seed 823880911, `node_limit=2,000,000` and again `node_limit=8,000,000` → `proven=False, lower_bound=13, upper_bound=13` both times (nodes 2,000,001 and 8,000,001).
- `git diff HEAD -- paper/main.tex`, `git show HEAD:paper/main.tex` → the revision removed all figures and per-cell tables from the main text; the 64.6/64.2, 0.11–0.61, and 33–37 claims are new in this revision; the old real-case "kedua urutan konvergen" sentence was replaced by the current "batas bawah klik tercapai" wording.
- `grep -rn "64\.6|64\.2|0\.646|0\.642"` over the repository → only main.tex:703 and unrelated 0.6464 correlations; no artefact.
- `grep -rn "33 dan 37|90\.7|93\.2"` → only main.tex/supplementary.tex; no artefact.
- `cmp results/<file> results/frozen/v4/<file>` for raw_results.csv, statistics.json, optimality.json, relabel_robustness.json, relabel_certification.json, bound_certification.json, stat_supplement.json, key_numbers.json → all byte-identical.
- `sha256sum` on the manuscript, PDFs, and frozen artefacts (values above).
- `WebFetch https://api.crossref.org/works/10.11591/ijece.v15i4.pp3867-3875` → verified the Kraleva title, authors, IJECE 15(4):3867–3875 (2025), and the 46-graph/23/9/14 abstract.

**Limits of this review.** I did not re-run the full 690-instance benchmark or the full 312-test suite (I ran the four new test files and collected all 312). I did not inspect the real Zenodo dataset beyond the frozen metadata and SHA-256. I did not attempt to reproduce the 33–37 or 90.7–92.3 sweeps; my finding is that they are absent from the frozen artefacts, not that they are false. I did not audit every reference; I checked Kraleva because the revision foregrounds it.

---

## 10. Summary of provable factual errors

1. **93.2% vs 91.0%** (supplementary.tex:247). The frozen `small_program` certification is 9.0%; since k_WP ≥ L always, the exceedance share is 91.0%. 93.2% is not in any artefact.
2. **447/450 vs 448/450** (main.tex:707–711 and related). The B/medium instance seed 823880911 has LB = UB = 13, so χ = 13 is proven; the solver returns `proven=False` because it does not short-circuit when the incumbent reaches the lower bound. Reproduced at 2M and 8M nodes.
3. **"Tabel VI pada makalah utama"** (supplementary.tex:209–211). The main paper has only Table I; the optimality table is only in the supplementary.
4. **"Materi pendukung menampilkan … sebagai gambar"** (main.tex:664). The supplementary contains no figures.
5. **"Rincian perangkat keras, daftar keluarga graf uji … bagian terakhir"** (main.tex:515–516). The last supplementary section contains commands and determinism, but no hardware details and no family list.
6. **"0.11–0.61, median 0.25 pada Eksperimen B"** (supplementary.tex:183). The B block means are 0.4167 and 0.3333; the B per-instance median is 0.0. The range does not match any B estimator.
7. **"kedua heuristik hampir selalu mendekati optimum" at n = 20** (main.tex:716–717). WP mean gap 9.66%, 48/120 > 5%, max 50%.
8. **243 vs 244 unproven among 691** (main.tex:658–660). 243 is the synthetic-only count; the real graph is proven.
9. **64.2% = 385/600** is the as-labelled DSATUR win share in A, not a relabelled statistic; 64.6% has no artefact (main.tex:702–703).
10. **README "18 rujukan"** vs 19 entries in `references.bib` (not a manuscript error, but a reproducibility-documentation inconsistency).

None of these changes the paper's qualitative conclusions. All of them change what the paper is entitled to claim, and several are visible to a careful reader of the supplementary. They are the reason for the major-revision recommendation rather than acceptance.

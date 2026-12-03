# Welsh–Powell vs DSATUR: Graph Coloring for Course Scheduling

This repository contains the manuscript, data, code, and reproducible experiments for a paired
comparison of two graph-coloring heuristics on university course-scheduling conflict graphs.
Welsh–Powell orders vertices by degree; DSATUR orders them by saturation. Both algorithms are
run on the same graph instance, with registered measurement order, seven timing repeats, and,
where feasible, an exact branch-and-bound certificate of the chromatic number chi(G).

The manuscript is written in Indonesian and built with IEEEtran. Frozen result snapshots v1-v8
are immutable; v8 is canonical. The claim verifier checks 117 manuscript numbers against that
snapshot.

| Benchmark | Exact certificates | Automated tests | Release status |
|---|---|---|---|
| 690 graphs: 600 random Erdos-Renyi, 90 simulated registration, 1 real anonymized instance | chi(G) proven for 448 of 450 attempted | 332 tests pass; 117 claims verified | HOLD: gates G0-G9 pass, G10 requires an independent reviewer |

## What this project shows

The central question is not merely which heuristic uses fewer colors, but where the advantage
exists and can be proven. Each instance is solved by both algorithms on the identical graph.
For 450 instances, an exact DSATUR branch-and-bound search certifies the chromatic number;
448 are proven and 2 remain unresolved at the node cap.

| Measure | Result |
|---|---|
| Mean colors, Welsh–Powell / DSATUR | 11.89 / 11.10 |
| Mean relative color reduction | 7.17% |
| DSATUR wins / ties / losses | 390 / 285 / 15 of 690 |
| Wilcoxon test on color counts | p = 4.2e-66, rank-biserial r = -0.95 |
| Ratio of median execution times, DSATUR to Welsh–Powell | 3.09 (median of per-instance 7-repeat medians; machine-dependent) |
| Mean optimality gap, proven subset | Welsh–Powell 15.73%, DSATUR 7.06% |
| Real instance (156 courses, 975 students) | chi(G) = 13 proven; both heuristics optimal |

The findings are conditional. The relative advantage of DSATUR falls from 11.14% at p=0.1 to
5.49% at p=0.7. On registration graphs the certifiable headroom is nearly zero (0.80%), so the
advantage disappears there. A non-significant result is never reported as evidence of
equivalence. Release details are in round7/RELEASE_GATES.md.

## Main result figure

![Certified search space and DSATUR gain on random and registration graphs](paper/figures/fig_certified_headroom_front.png)

Left panel: DSATUR's relative gain versus the certified headroom (k_WP - L)/k_WP on 600 random
graphs (open circles) and 90 registration graphs (filled squares). The dashed diagonal is the
upper bound; a point on it means Welsh–Powell is provably optimal. Right panel: share of
instances with k_WP = L, that is, with Welsh–Powell certified optimal: 7.8% for random graphs
and 86.7% for registration graphs. The figure is pure black and white; the audit is in
round7/MONOCHROME_VISUAL_AUDIT.csv. The source PDF is paper/figures/fig_certified_headroom.pdf.

## Project flow

<details>
<summary>Expand: from graph generation to claim verification</summary>

```mermaid
flowchart LR
  A["Generate graphs<br/>A: G(n,p) 600 · B: registration 90 · C: real 1"] --> B["Paired run<br/>Welsh–Powell then DSATUR · 7 repeats · median"]
  B --> C["Exact certificate<br/>DSATUR branch-and-bound · 448 of 450"]
  C --> D["Paired analysis<br/>Wilcoxon · sign tests · bootstrap · 3 Holm families"]
  D --> E["Artifacts<br/>8 black-and-white figures · 13 LaTeX tables · PDFs 11 + 7 pages"]
  E --> F["Claim verification<br/>verify_claims.py v8 · 117 numbers"]
```

Results are frozen in results/frozen/v8/ and never overwritten. verify_claims.py checks every
manuscript number against that snapshot.

</details>

## More results

<details>
<summary>Expand: compact result table</summary>

| Measure | Value |
|---|---|
| Mean colors, Welsh–Powell / DSATUR | 11.89 / 11.10 |
| Mean relative reduction R_k | 7.17% |
| Wilcoxon test on color counts | p = 4.2e-66, r = -0.95 |
| Ratio of median execution times, DSATUR to Welsh–Powell | 3.09 |
| Mean optimality gap, proven subset | Welsh–Powell 15.73%, DSATUR 7.06% |
| Certified headroom, random / registration | 33.95% / 0.80% |
| Certification under relabeling, registration | 86.7% to 57.2% |

The interactive visual summary is at presentation/project_panel.html and on GitHub Pages.

</details>

## Running the verification

<details>
<summary>Expand: commands</summary>

```bash
python -m pip install -r requirements.txt
python -m pytest -o addopts="" -q           # 332 tests
python src/verify_claims.py --version v8   # 117 claims match
python round7/audit.py                     # runtime, identity, proof, structure audits
python round7/bw_check.py                  # all figures black and white
```

To regenerate artifacts, use a new version v9; v1-v8 remain immutable. Details are in
round7/REPRODUCE.md and round7/COMMAND_LOG.md.

</details>

## Repository structure

```text
paper/
  main.tex, supplementary.tex, references.bib   IEEEtran manuscript (Indonesian)
  main.pdf, supplementary.pdf, main_final.pdf   compiled PDFs
  figures/                                      8 vector PDF figures + PNG previews, black and white
  tables/                                       13 generated LaTeX tables
src/                                            graph model, algorithms, experiments, statistics
tests/                                          332 pytest tests
data/
  instances_metadata.csv                        metadata for 690 instances
  external/StudentSubjectUnique.csv             real registration data (CC BY 4.0, pinned SHA-256)
results/
  raw_results.csv, statistics.json, optimality.*, graph_audit.*, ...
  frozen/v1..v8/                                 frozen snapshots with FROZEN_MANIFEST.json (v8 canonical)
round2/..round7/                                peer-review audits and release Closure notes
review/                                         initial review and ledger
presentation/                                   slide script and interactive project panel
run_all.py, pyproject.toml, requirements.txt
```

Core modules in src/: graph_model.py, welsh_powell.py, dsatur.py, exact_coloring.py,
graph_generator.py, enrollment_generator.py, real_dataset.py, graph_audit.py,
illustrative_example.py, benchmark.py, optimality_study.py, real_case_study.py, analysis.py,
bound_certification.py, relabel_robustness.py, relabel_certification.py, stat_supplement.py,
tiebreak_interventions.py, headroom_decomposition.py, make_tables.py, plot_figures.py,
visualization.py, freeze_results.py, verify_claims.py.

## Requirements

- Python 3.11+ (tested on 3.13.15)
- Packages in requirements.txt
- For PDF builds: a TeX distribution with IEEEtran.cls, amsmath, booktabs, algorithm,
  algpseudocode (tested with MiKTeX 25.12)
- Poppler (pdftoppm, pdftotext) for visual PDF checks

```bash
python -m pip install -r requirements.txt
```

## Real registration data

Experiment C uses the Dataset for ETP (P. C. Le, Zenodo, 2025, doi:10.5281/zenodo.17129990,
CC BY 4.0). Download StudentSubjectUnique.csv into data/external/:

```bash
curl -L -o data/external/StudentSubjectUnique.csv \
  https://zenodo.org/api/records/17129990/files/StudentSubjectUnique.csv/content
```

The file is verified against the SHA-256 pinned in src/real_dataset.py (b1833dc0...); the loader
rejects a mismatched file. It is a headerless 975 x 156 binary matrix containing only
student-course attendance, with no names, grades, or personal attributes. Tests depending on
this file are skipped when it is absent.

Other candidates were rejected for verifiable reasons: the Cornell archive (arXiv:2409.04959)
states no license; the MUJ archives (Zenodo 23093611/23093609) are under embargo; and the
Complete Examination Dataset (Zenodo 18324561) contains already-constructed exam schedules.
This study uses one real instance; the limit on external validity is stated in the manuscript.

## Reproduction

Verification path (read-only; v1-v8 unchanged):

```bash
python -m pytest -o addopts="" -q          # 332 tests; -o addopts="" shows the summary
python src/verify_claims.py --version v8  # 23 artifacts, 117 claims match
python round7/audit.py                    # runtime, identity, proof, structure audits
python round7/bw_check.py                 # all figures black and white
```

Generation path (writes; new results must not overwrite v1-v8):

```bash
python run_all.py                                 # full pipeline: tests -> experiments -> tables -> figures -> verification
python src/make_tables.py --results results       # LaTeX tables + key_numbers.json
python src/plot_figures.py                        # 8 black-and-white figures
python src/visualization.py --results results --figures paper/figures
python src/freeze_results.py --version v9         # v9 unused; v1-v8 immutable
```

Individual stages:

```bash
python -m ruff check src tests                    # lint
python src/benchmark.py --repeats 7               # full experiment (~20-40 s)
python src/graph_audit.py                         # structure audit
python src/optimality_study.py                    # exact optimality gaps
python src/real_case_study.py                     # real case study
python src/bound_certification.py                 # certified search space
python src/relabel_robustness.py                  # relabeling sensitivity (B)
python src/relabel_certification.py               # certification x relabeling
python src/stat_supplement.py                     # absolute/relative reduction + sign tests
python src/tiebreak_interventions.py              # five tie-break interventions
python src/headroom_decomposition.py              # certified-headroom decomposition
```

Note on timing. Absolute runtimes are not exactly reproducible. Rerunning the benchmark changes
millisecond-level numbers; verify_claims.py checks the manuscript against results/frozen/v8/, not
against a new measurement, and reports any mismatch. Freeze a new snapshot (v9) instead of
overwriting an old one. Actual commands, exit codes, and outputs are in round7/COMMAND_LOG.md and
round7/REPRODUCE.md.

## Building the manuscript

From the paper/ directory (pdflatex sequence; latexmk requires Perl):

```bash
cd paper
pdflatex -interaction=nonstopmode main.tex
bibtex main
pdflatex -interaction=nonstopmode main.tex
pdflatex -interaction=nonstopmode main.tex
pdflatex -interaction=nonstopmode supplementary.tex
pdflatex -interaction=nonstopmode supplementary.tex
pdflatex -interaction=nonstopmode supplementary.tex
```

Output: main.pdf (11 pages) and supplementary.pdf (7 pages). The JISEBI guidelines impose no
hard page limit, only a typical range of 3000-6000 words; the manuscript uses no font or margin
tricks to force eight pages.

## Experimental design

- Experiment A, random graphs: Erdos-Renyi G(n,p), |V| in {20,40,60,80,100}, p in {0.1,0.3,0.5,0.7}, 30 repeats per cell = 600 instances. The PCG64 seed is derived deterministically from (|V|, p, repeat).
- Experiment B, simulated registration: registration tables are simulated with Dirichlet weights, semester windows, and random course loads, then converted to conflict graphs. Three scenarios x 30 seeds = 90 instances, all synthetic.
- Experiment C, real graph: one anonymized instance (156 courses, 975 students, 1029 edges), reported descriptively rather than as a hypothesis test.
- Certified headroom: h_f = (k_WP - L)/k_WP with L the clique lower bound; h = 100 h_f. Since L <= chi(G) <= k_H, h is an upper bound on possible improvement; h = 0 proves Welsh–Powell optimal. Defined on 691 instances, including 242 whose chi(G) is not proven.
- Relabeling sensitivity: 20 label permutations per graph; graphs are rebuilt and both heuristics rerun. The unit of analysis remains the graph, not the permutation.
- Structure audit: density, degree, components, clustering coefficient, and clique lower bound. Erdos-Renyi graphs cluster near p (0.397); registration graphs cluster much higher (0.776 synthetic, 0.649 real).
- Exact verification: DSATUR-ordered branch-and-bound with a 60-second / 2,000,000-node cap. Of 450 attempted instances, 448 are proven (99.6%) and 2 remain unresolved (lower bound 23, upper bound 24), which is not a claim of optimality.
- Timing protocol: time.perf_counter, seven repeats per algorithm per instance, median summary, Welsh–Powell then DSATUR order with no explicit warm-up; graph generation is timed separately.
- Statistical analysis: paired design; two outcomes are treated as primary (color count and time) and reported separately. Two-sided Wilcoxon with zero_method="wilcox" (ties discarded), alpha=0.05, 95% percentile bootstrap intervals (10,000 resamples, seed 20240517). Three Holm families: A-density (m=4), A-size (m=5), B-sign (m=2). Subgroups with few non-tied pairs use exact sign tests; non-significant results are not equivalence claims. Details are in round7/STATISTICAL_PLAN.md.

## Integrity and limitations

- No fabricated numbers: tables and figures are generated from results/, and src/verify_claims.py checks every manuscript number against results/frozen/v8/.
- No fabricated references: the 20 entries in references.bib were verified through Crossref, except Erdos-Renyi 1960 without a DOI; the Zenodo dataset has a registered DOI.
- Both algorithms are heuristics. Optimality gaps are reported only for instances with a proven chi(G); for the rest, omega(G) <= chi(G) <= min(k_WP, k_DS).
- The model includes only course-conflict constraints. Instructor availability, room capacity, duration, and time preferences are not modeled.
- Real evidence is limited to one institution and one registration snapshot; generalization requires conflict data from other institutions.
- Absolute times and ratios depend on the test machine (Windows 11 ARM64, Qualcomm Snapdragon, 8 logical cores), language, and implementation. The asymptotic growth pattern, not milliseconds, is the generalizable result.
- Current release status is HOLD_EVIDENCE: the only blocker is G10, independent audit. Further experiment plans (counterbalanced timing, |V| up to 2000, Toronto/Carter datasets, the RLF algorithm, an adaptive portfolio, and a public DOI) are recorded as OPEN in round7/CHANGELOG.md and require an author decision.

## Author metadata

The \author block in paper/main.tex lists a single author:

- Name: Muhammad Akbar Yurizal Saputra
- Study program: Teknik Informatika
- Faculty: Fakultas Matematika dan IPA
- Institution: Universitas Negeri Semarang
- Location: Semarang, Indonesia
- Email: akbaryurizal@students.unnes.ac.id

No IEEE membership number, ORCID, or additional affiliation is listed.

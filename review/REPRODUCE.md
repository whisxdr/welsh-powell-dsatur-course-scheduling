# REPRODUCE — Candidate v7

All commands run from the repository root `D:\.1Kuliah\Semester 3\MTK. Diskrit\project`
on Windows 11 ARM64, Python 3.13.15, CPython, NumPy 2.5.3, pandas 3.1.0,
NetworkX 3.6.1, SciPy 1.18.1, Matplotlib 3.11.2. The authoritative environment is
`results/frozen/v7/environment.json`. Timing is `time.perf_counter` (monotonic,
nanosecond). `pdflatex`/`bibtex` are MiKTeX at
`C:\Users\ASUS\AppData\Local\Programs\MiKTeX\miktex\bin\x64\`.

## 1. Verify the immutable baselines (read-only — never overwritten)

```powershell
Get-FileHash -Algorithm SHA256 "paper\main 2.pdf"            # ee72f54b…c255d  (untracked working copy; NOT the reviewed input)
Get-FileHash -Algorithm SHA256 "results\frozen\v6\FROZEN_MANIFEST.json"  # 11ba97a1…1ecc80
Get-FileHash -Algorithm SHA256 "results\frozen\v7\FROZEN_MANIFEST.json"  # written by freeze_results.py --version v7
```

The reviewed v6 PDFs are the ones identified in `strict_full_review_v6.md`:
`main(20261129-023808).pdf` SHA-256 `30977a2b1a180c5d4859250aa666d213f8806739e0d7ab7629401b976da084c1`
and `supplementary(1).pdf` SHA-256
`fb52caaf85f889804875591296c8e3dbf4a934619d89bc4dc09544d977f5966d`.
Only their digests are recorded; the PDFs themselves were supplied outside the
repository and are not rewritten by any step here.

## 2. One-command read-only verification of v6 and v7

```powershell
python src\verify_claims.py --version v6
python src\verify_claims.py --version v7
```

Both read **only** `results\frozen\<version>\`, verify every SHA-256 in the
manifest first, and check 117 manuscript claims against the frozen artefacts.
Observed output for each: `23 artefacts, checked 117 claims` then
`all claims match the frozen benchmark dataset` (exit 0). The claim verifier
re-runs `pytest --collect-only` to confirm the manuscript's "332 uji otomatis"
matches the current test count.

## 3. Test suite and lint

```powershell
python -m pytest -q                       # 332 passed in this session, exit 0
python -m ruff check src tests            # may not be installed; not required to verify claims
```

## 4. Fresh candidate generation (writes `results/`; never touches `results/frozen/v*`)

```powershell
python src\benchmark.py --repeats 7
python src\graph_audit.py
python src\optimality_study.py
python src\real_case_study.py
python src\bound_certification.py
python src\relabel_robustness.py --include-a
python src\relabel_certification.py --include-a
python src\stat_supplement.py --snapshot results\frozen\v6 --out results\stat_supplement.json
python src\tiebreak_interventions.py
python src\headroom_decomposition.py --snapshot results\frozen\v6 --out results\headroom_decomposition.json
python src\make_tables.py --results results\frozen\v6
python src\visualization.py
python src\plot_figures.py
python src\freeze_results.py --version v8      # next unused version; v6 and v7 are immutable
python src\verify_claims.py --version v8
```

Do **not** run `freeze_results.py --version v7` again: the snapshot now exists
and the script refuses to overwrite it without `--force`. Use a new version for
any later candidate.

## 5. Determinism and protocol provenance

- Experiment A: `G(n,p)` with `n ∈ {20,40,60,80,100}`, `p ∈ {0.1,0.3,0.5,0.7}`,
  30 repetitions per cell = 600 graphs. Seeds derive from `(n,p,repetition)`
  via NumPy `SeedSequence`; see `results/frozen/v7/run_manifest.json`.
- Experiment B: three simulated enrolment scenarios (24/40/60 courses;
  90/300/900 students; 8 semesters; windows 2/3/4; concentration 0.8),
  30 seeds each = 90 synthetic graphs. The enrolment→conflict-edge rule is
  Equation (1) in `paper/main.tex`.
- Experiment C: one real examination graph from Zenodo DOI 10.5281/zenodo.17129990
  (CC BY 4.0). `results/real_dataset.json`: 975 students, 156 courses,
  3,129 registrations, 1,029 edges, density 0.085112, source SHA-256
  `b1833dc0f3112c254658033dd6cc3f6b858c4ea78a5fd1b163efd7c5fecba829`.
  This is one institution's examination-registration graph, **not** a
  university course-timetable graph.
- Relabelling: `relabel_certification.json` configuration —
  `relabelings_b=20`, `relabelings_a=20`, `include_experiment_a=true`,
  `permutation_seed=20240517`, `bootstrap_resamples=10000`,
  `bootstrap_seed=20240517`, `unit_of_analysis="graph"`.
- Tie-break intervention: `tiebreak_interventions.json` configuration —
  `draws_per_randomised_protocol=20`, `draw_seed=20240517`,
  `bootstrap_resamples=10000`,
  `protocols=[ascending, descending, shuffle_within_semester, shuffle_blocks, shuffle_all]`,
  `unit_of_analysis="graph"`. Topology and degree sequence are never altered;
  only the course→ID map changes. The seven-seed sweep mentioned in older
  drafts is **not** a frozen artefact and is not used as evidence.
- Headroom decomposition: `headroom_decomposition.json` — scope = instances
  with `chi(G)` proven exactly (360 A + 88 B), 10,000 graph-level bootstrap
  resamples, seed 20240517. The 58% figure is a ratio of means on that
  selected subset, not a per-graph proportion.
- Timing: seven alternating repetitions per instance, start = Welsh–Powell;
  warm-up/GC/process load were not recorded. Reported times are algorithm
  components (median per instance), **not** measured end-to-end pipeline
  latency. The withdrawn `0.514 ms / 64.2%` portfolio saving was a component
  estimate and must not be quoted as a measured saving.

## 6. LaTeX build

```powershell
cd paper
$pdflatex='C:\Users\ASUS\AppData\Local\Programs\MiKTeX\miktex\bin\x64\pdflatex.exe'
$bibtex='C:\Users\ASUS\AppData\Local\Programs\MiKTeX\miktex\bin\x64\bibtex.exe'
cmd /c "`"$pdflatex`" -interaction=nonstopmode -halt-on-error main.tex > build_main1.log 2>&1"
cmd /c "`"$bibtex`" main > build_mainbib.log 2>&1"
cmd /c "`"$pdflatex`" -interaction=nonstopmode -halt-on-error main.tex > build_main2.log 2>&1"
cmd /c "`"$pdflatex`" -interaction=nonstopmode -halt-on-error main.tex > build_main3.log 2>&1"
cmd /c "`"$pdflatex`" -interaction=nonstopmode -halt-on-error -jobname=supplementary supplementary.tex > build_supp1.log 2>&1"
cmd /c "`"$bibtex`" supplementary > build_suppbib.log 2>&1"
cmd /c "`"$pdflatex`" -interaction=nonstopmode -halt-on-error -jobname=supplementary supplementary.tex > build_supp2.log 2>&1"
cmd /c "`"$pdflatex`" -interaction=nonstopmode -halt-on-error -jobname=supplementary supplementary.tex > build_supp3.log 2>&1"
```

`cmd /c` redirection is required because PowerShell native stderr plus
`$ErrorActionPreference='Stop'` aborts on MiKTeX's harmless "you have not
checked for updates" notice. Build logs from the final in-session run are
`paper/final_main1.log`, `paper/final_main3.log`, `paper/final_supp3.log`,
`paper/final_mainbib.log`, `paper/final_suppbib.log`.

## 7. Availability

No public archive of the candidate is created; the repository working tree is
the candidate. Historical freezes `results/frozen/v1`–`v7` are preserved
byte-for-byte; `v7` is the new immutable snapshot for this revision.

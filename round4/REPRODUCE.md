# REPRODUCE.md — Round 4 (V8)

Environment: Windows 11 ARM64, Python 3.13.15, pytest 9.2.0, SciPy 1.18.1, MiKTeX pdflatex. All commands run from the repository root `D:\.1Kuliah\Semester 3\MTK. Diskrit\project` unless stated.

## Read-only verification (does not write to `results/`)

```
python src/verify_claims.py --version v8
python src/verify_claims.py --version v7
python src/verify_claims.py --version v6
python -m pytest -o addopts="" -q
```

Expected: v8/v7/v6 each print `frozen snapshot v<N>: 23 artefacts, checked 117 claims` and `all claims match the frozen benchmark dataset`, exit 0. Pytest: 332 passed (~102–109 s). The `-o addopts=""` is required because `pyproject.toml` sets `addopts = "-q"`, which otherwise suppresses the summary line.

## Deterministic rerun of the corrected tiebreak protocol

```
$env:PYTHONHASHSEED="1"; python src/tiebreak_interventions.py --results round4/run_a
$env:PYTHONHASHSEED="2"; python src/tiebreak_interventions.py --results round4/run_b
```

Expected: `tiebreak_interventions.csv` and `.json` byte-identical between runs (sha256 of CSV `3550612d643be318...`, JSON `9f0d57ca3408c26f...`). Compare with frozen v8 using `python round4/compare_v7.py` (the script compares against whichever snapshot path is configured; the v7 baseline table remains in its output).

## Regeneration path (writes a NEW snapshot; never overwrite v6–v8)

```
python -m pytest -o addopts="" -q
python src/benchmark.py
python src/graph_audit.py
python src/optimality_study.py
python src/real_case_study.py
python src/bound_certification.py
python src/relabel_robustness.py
python src/relabel_certification.py
python src/stat_supplement.py
python src/tiebreak_interventions.py
python src/make_tables.py --results results
python src/visualization.py
python src/plot_figures.py
python src/freeze_results.py --version v9
```

`freeze_results.py` refuses to overwrite an existing version: v1–v8 are immutable. The regeneration numbers will not exactly equal v8 for timing/wall-clock fields; the deterministic colour/relabel statistics should match if the same seeds and source revision are used.

## PDF build

```
$env:PATH="C:\Users\ASUS\AppData\Local\Programs\MiKTeX\miktex\bin\x64;$env:PATH"
cmd /c "cd /d paper && pdflatex -interaction=nonstopmode main.tex > build_main.log 2>&1 & bibtex main >> build_main.log 2>&1 & pdflatex -interaction=nonstopmode main.tex >> build_main.log 2>&1 & pdflatex -interaction=nonstopmode main.tex >> build_main.log 2>&1 & pdflatex -interaction=nonstopmode supplementary.tex > build_supp.log 2>&1 & pdflatex -interaction=nonstopmode supplementary.tex >> build_supp.log 2>&1 & pdflatex -interaction=nonstopmode supplementary.tex >> build_supp.log 2>&1"
```

Three supplementary passes are needed to resolve `tab:adjusted` crossrefs. Expected: main 11 pages, supplement 7 pages, 0 undefined refs in both logs. Font-shape warnings `T1/ptm/m/scit` are cosmetic.

## Visual QA

```
cmd /c "cd /d round4\qa && pdftotext -layout ..\..\paper\main.pdf main.txt && pdftotext -layout ..\..\paper\supplementary.pdf supp.txt && pdftoppm -r 100 -png -f 4 -l 5 ..\..\paper\supplementary.pdf supp && pdftoppm -r 100 -png -f 4 -l 4 ..\..\paper\main.pdf main"
```

Inspected: `round4/qa/supp-4.png` (Tables II–VI, no gutter crossing), `round4/qa/supp-5.png` (Tables VII–IX, deterministic-protocol paragraph), `round4/qa/main-04.png`.

## Not reproducible

- Frozen v7 tiebreak cells: seeded from process-salted `hash(name)`; cannot be regenerated. v8 supersedes them.
- Wall-clock timings: machine-specific; v8 stores medians, not raw repetitions.
- Reviewed candidate PDFs from prior rounds: covered by `results/frozen` manifests; not re-created here.
- G10 independent reviewer: not executed in this session (BLOCKED).

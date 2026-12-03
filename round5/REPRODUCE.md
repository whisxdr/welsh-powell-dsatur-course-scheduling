# Reproduce — V8 release

Environment: Windows 11 ARM64, Python 3.13.15, MiKTeX pdflatex, SciPy 1.18.1. From repo root `D:\.1Kuliah\Semester 3\MTK. Diskrit\project`.

## Read-only verification (does not modify frozen data)

```
python src/verify_claims.py --version v8
python src/freeze_results.py --verify --version v8
python -m pytest -o addopts="" -q
python round5/regression_check.py
python round5/phase_a_check.py
```

Expected: first two and pytest exit 0; regression check all PASS (the digest-uniqueness line is a disclosed finding, see V8-10).

## Deterministic intervention rerun (writes to a scratch dir only)

```
python src/tiebreak_interventions.py --results round5\scratch_a
python src/tiebreak_interventions.py --results round5\scratch_b
```

With `PYTHONHASHSEED` left unset the two outputs are byte-identical; round-4 evidence (`run_a` vs `run_b`) used `PYTHONHASHSEED=1` and `=2` and was also byte-identical (SHA `3550612d…`).

## Table/snapshot regeneration (writes a NEW version; never overwrites v1–v8)

```
python src/make_tables.py --results results
python src/freeze_results.py --version v9
```

`freeze_results.py` refuses to overwrite an existing version, so v9 is the next free slot. This release deliberately did not create v9 (reporting-only fixes; prompt §6); v8 remains canonical.

## PDF build

```
$env:PATH="C:\Users\ASUS\AppData\Local\Programs\MiKTeX\miktex\bin\x64;$env:PATH"
cmd /c "cd /d paper && pdflatex -interaction=nonstopmode main.tex > build_main.log 2>&1 & bibtex main >> build_main.log 2>&1 & pdflatex -interaction=nonstopmode main.tex >> build_main.log 2>&1 & pdflatex -interaction=nonstopmode main.tex >> build_main.log 2>&1 & pdflatex -interaction=nonstopmode supplementary.tex > build_supp.log 2>&1 & pdflatex -interaction=nonstopmode supplementary.tex >> build_supp.log 2>&1 & pdflatex -interaction=nonstopmode supplementary.tex >> build_supp.log 2>&1"
```

PowerShell aborts on a MiKTeX "not checked for updates" warning; `cmd /c` avoids it. Supplementary needs three passes to resolve `tab:adjusted`.

## Render inspection

```
pdftoppm -r 100 -png paper\main.pdf round5\qa\main
pdftoppm -r 100 -png paper\supplementary.pdf round5\qa\supp
```

See `round5/RENDER_REPORT.md`.

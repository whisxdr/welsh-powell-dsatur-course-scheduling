# Round-7 Reproduction

All commands run from the repository root. Python: `C:\Users\ASUS\AppData\Local\Programs\Python\Python313\python.exe`.

## Read-only verification path (writes nothing)
```
$env:PYTHONIOENCODING="utf-8"
python src/verify_claims.py --version v8          # 23 artefacts, 117 claims, all match
python -m pytest -o addopts="" -q                  # 332 passed (addopts override shows count)
python round7/audit.py                             # runtime/id/proof/small audits → *.csv + audit.out
python round7/estimators.py                        # runtime estimator disambiguation
python round7/claim_ledger.py                      # 116-claim ledger via settrace on verify_claims
python round7/bw_check.py                          # monochrome check on 8 figures
```
`verify_claims.py --version v8` reads v8 artefacts and asserts 117 prose/artefact needles; it
does not write files. Frozen v1–v8 are never touched by verification.

## Regeneration path (writes to a NEW, unused version — do not overwrite v8)
```
python src/make_tables.py --results results        # rewrites paper/tables/*.tex
python src/plot_figures.py                         # rewrites figures B&W
python src/visualization.py --results results --figures paper/figures
python src/freeze_results.py --version v9          # v9 unused; v1–v8 frozen immutable
```
V8 stays canonical for this release. A new snapshot (v9) is only for a future author-authorized
regeneration and must not be used to silently replace v8.

## PDF build (MiKTeX on PATH)
```
$env:PATH="C:\Users\ASUS\AppData\Local\Programs\MiKTeX\miktex\bin\x64;$env:PATH"
cmd /c "cd /d paper && pdflatex -interaction=nonstopmode main.tex > build_main.log 2>&1 &
 bibtex main >> build_main.log 2>&1 & pdflatex -interaction=nonstopmode main.tex >> build_main.log 2>&1 &
 pdflatex -interaction=nonstopmode main.tex >> build_main.log 2>&1 &
 pdflatex -interaction=nonstopmode supplementary.tex > build_supp.log 2>&1 &
 pdflatex -interaction=nonstopmode supplementary.tex >> build_supp.log 2>&1 &
 pdflatex -interaction=nonstopmode supplementary.tex >> build_supp.log 2>&1"
```

## Visual QA / monochrome
```
pdftoppm -r 110 -png paper/main.pdf round7/qa/main
pdftoppm -r 110 -png paper/supplementary.pdf round7/qa/supp
pdftotext paper/main.pdf round7/qa/main.txt
pdftotext paper/supplementary.pdf round7/qa/supp.txt
```

## Environment pins
Windows 11 (ARM64, 8 logical cores), Python 3.13, SciPy 1.18.1, NumPy, Matplotlib, MiKTeX
(pdflatex/bibtex), Poppler (pdftoppm/pdftotext), IEEEtran class. Seed 20240517 for bootstrap
and instance derivation. PYTHONHASHSEED invariance evidenced by round4 run_a/run_b byte-identical
outputs. See round7/COMMAND_LOG.md for actual commands, exit codes and outputs this session.

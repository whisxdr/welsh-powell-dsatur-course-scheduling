# Round-6 Reproduce

All commands run from repository root `D:\.1Kuliah\Semester 3\MTK. Diskrit\project` with Python 3.13.15, `$env:PYTHONIOENCODING="utf-8"`.

## Read-only verification (no writes)

```
python src/verify_claims.py --version v8          # 23 artefacts, 117 claims, all match
python round6/audit.py                            # identity/certificate/statistics audits
python round6/f601_regression.py                  # F6-01 structural lemma regression
python -m pytest -o addopts="" -q                 # 332 passed
```

(`addopts=""` is needed because `pyproject.toml` sets `addopts = "-q"` which suppresses the pass count.)

## PDF build (writes paper/*.pdf)

```
$env:PATH="C:\Users\ASUS\AppData\Local\Programs\MiKTeX\miktex\bin\x64;$env:PATH"
cmd /c "cd /d paper && pdflatex -interaction=nonstopmode main.tex > build_main.log 2>&1 & bibtex main >> build_main.log 2>&1 & pdflatex -interaction=nonstopmode main.tex >> build_main.log 2>&1 & pdflatex -interaction=nonstopmode main.tex >> build_main.log 2>&1 & pdflatex -interaction=nonstopmode supplementary.tex > build_supp.log 2>&1 & pdflatex -interaction=nonstopmode supplementary.tex >> build_supp.log 2>&1 & pdflatex -interaction=nonstopmode supplementary.tex >> build_supp.log 2>&1"
```

Three supplementary passes resolve cross-references. `cmd /c` avoids MiKTeX update-warning abort under PowerShell `$ErrorActionPreference='Stop'`.

## Render inspection

```
cmd /c "cd /d round6\qa && pdftoppm -r 100 -png ..\..\paper\main.pdf main && pdftoppm -r 100 -png ..\..\paper\supplementary.pdf supp && pdftotext -layout ..\..\paper\main.pdf main.txt && pdftotext -layout ..\..\paper\supplementary.pdf supp.txt"
```

## Claim ledger regeneration

```
python round6/claim_ledger.py    # settrace on verify_claims.main line 407 -> round6/CLAIM_LEDGER.csv
```

## Freeze (NOT run this round — v1–v8 immutable)

The strict prompt forbids a new frozen snapshot for prose-only fixes. If data ever changes, `python src/freeze_results.py --version v9` writes a NEW snapshot and refuses to overwrite v6/v7/v8.

## Provenance

- Frozen snapshot: `results/frozen/v8` (23 artefacts); manifest SHA-256 `3c224ee5a98389acb1b70da74174b655d7352003622c198607b22cf0ec983ea4`.
- Git HEAD `33750e66890b9ed09b5fe3a06af4bbcaffba9d65` (dirty worktree — all changes are uncommitted deliverables).
- Full hashes: `round6/RELEASE_MANIFEST.json`.

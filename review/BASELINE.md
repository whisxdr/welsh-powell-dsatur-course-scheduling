# BASELINE — immutable v6 baseline for strict remediation

Recorded 2026-11-29 (Asia/Jakarta) from `strict_full_review_v6.md`. All hashes are
SHA-256 lowercase. Nothing in `results/frozen/v1`–`v6`, `paper/*.pdf`, or raw data was
modified to produce this file.

## Git
- HEAD: `33750e66890b9ed09b5fe3a06af4bbcaffba9d65` (2026-11-17 23:57:06 +0700)
- Working tree: DIRTY at intake (modified README, main.tex, references.bib, run_all.py,
  several `src/`/`tests/`, plus untracked `paper/supplementary.*`, `paper/main 2.pdf`,
  `results/frozen/v3`–`v6`, new result CSV/JSON, new src/tests). This dirty state IS the
  submitted v6 working baseline; it is preserved.

## Source PDFs (match the review exactly)
- `paper/main.pdf`  = `30977a2b1a180c5d4859250aa666d213f8806739e0d7ab7629401b976da084c1` (8 pages)
- `paper/supplementary.pdf` = `fb52caaf85f889804875591296c8e3dbf4a934619d89bc4dc09544d977f5966d` (5 pages)
- `paper/main 2.pdf` = `ee72f54b505571ddd95678b9a22779b482f8d65019c20a8a689999a9739c255d` (untracked variant, NOT the reviewed input)

## Frozen snapshot
- `results/frozen/v6/FROZEN_MANIFEST.json` = `11ba97a1ab88609bdad56218f80f1dfda2db99c1ad3b5e0ce2fdbac3ce1ecc80`
- 23 artefacts; `python src/verify_claims.py --version v6` → "23 artefacts, checked 117 claims; all claims match", exit 0.
- Key artefact digests (from manifest): `key_numbers.json` `09b491df…`, `optimality.csv`
  `f1c328e3…`, `bound_certification.csv` `89f590fc…`, `relabel_certification.json`
  `3d4489b7…`, `tiebreak_interventions.json` `94a85b28…`, `headroom_decomposition.json`
  `cde4d269…`.

## Environment / tooling verified in-session
- Python 3.13.15; pytest 9.2.0.
- `python -m pytest -q` → 332 passed, exit 0.
- `pdflatex` available: `C:\Users\ASUS\AppData\Local\Programs\MiKTeX\miktex\bin\x64\pdflatex.exe`.
- Page count re-checked from PDF objects: main 8, supplement 5.

## Review inputs
- `strict_full_review_v6.md` (C:\Users\ASUS\Downloads) reviewed PDF hashes equal the
  working `paper/main.pdf` and `paper/supplementary.pdf` above → v6 baseline confirmed.

## Integrity rule for the candidate
Create candidate v7; never overwrite v6 or earlier freezes. Any experiment re-run writes to
`results/` working files and is frozen into `results/frozen/v7/` with a new manifest.

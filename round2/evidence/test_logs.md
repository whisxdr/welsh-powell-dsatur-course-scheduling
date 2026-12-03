# TEST LOGS — round-2 remediation (recorded 2026-11-29)

Run from repository root, Python 3.13.15 (see config_manifest.json). Exit codes
below are real, captured this session.

## pytest
Command: `python -m pytest -q`
Exit code: 0. Result: 332 passed (332 progress dots), 0 failed.

~~~text
........................................................................ [ 21%]
........................................................................ [ 43%]
........................................................................ [ 65%]
........................................................................ [ 86%]
............................................                             [100%]
~~~

## verify_claims v6 (read-only verification)
Command: `python src/verify_claims.py --version v6`
Exit code: 0.

~~~text
frozen snapshot v6: 23 artefacts, checked 117 claims
all claims match the frozen benchmark dataset
~~~

## verify_claims v7 (read-only verification, canonical)
Command: `python src/verify_claims.py --version v7`
Exit code: 0.

~~~text
frozen snapshot v7: 23 artefacts, checked 117 claims
all claims match the frozen benchmark dataset
~~~

## Interpretation
- All three commands exited 0. The 117 numeric/semantic claim needles match the
  frozen dataset under both v6 and v7 snapshots (23 artefacts each).
- `verify_claims.py` is read-only: it reads only `results/frozen/<version>` and
  refuses to run on a digest mismatch; it writes nothing.
- These are self-checks, not an independent reviewer. See the G10 blocker in the
  review report.
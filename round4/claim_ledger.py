"""Dump the 117 claim assertions that ``verify_claims.py`` actually evaluates.

Uses ``sys.settrace`` to read the local ``claims`` list at the moment the
verification loop starts, so the dump is exactly what the verifier checks --
no re-implementation, no hand-copied needles.
"""

import csv
import sys
from pathlib import Path

ROOT = Path(r"D:\.1Kuliah\Semester 3\MTK. Diskrit\project")
sys.path.insert(0, str(ROOT / "src"))
sys.stdout.reconfigure(encoding="utf-8")

import verify_claims  # noqa: E402

captured: list[tuple] = []
seen = False


def tracer(frame, event, arg):
    global seen
    if (
        not seen
        and event == "line"
        and frame.f_code.co_name == "main"
        and frame.f_lineno == 407
    ):
        claims = frame.f_locals.get("claims")
        if claims:
            captured.extend(claims)
            seen = True
    return tracer


sys.settrace(tracer)
code = verify_claims.main(["--version", "v8"])
sys.settrace(None)

print("verifier exit:", code)
print("claims captured:", len(captured))

out = ROOT / "round4" / "CLAIM_LEDGER.csv"
with open(out, "w", newline="", encoding="utf-8") as fh:
    writer = csv.writer(fh)
    writer.writerow(["claim_id", "label", "manuscript_value", "recomputed_value", "match", "in_prose"])
    for index, claim in enumerate(captured, 1):
        label, needle, computed = claim[0], claim[1], claim[2]
        in_text = claim[3] if len(claim) > 3 else True
        writer.writerow(
            [
                f"C{index:03d}",
                label,
                needle,
                computed,
                "yes" if needle == computed else "NO",
                "yes" if in_text else "artefact-only",
            ]
        )
print("wrote", out)

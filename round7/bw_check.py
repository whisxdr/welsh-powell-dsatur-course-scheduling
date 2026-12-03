"""Verify every figure PDF renders with pure black/white ink only.

For each PDF in paper/figures, render at 200 dpi via pdftoppm and assert every
pixel has R==G==B (no coloured ink).  Anti-aliasing greys are allowed because
they are still R==G==B; the test rejects any pixel where the colour channels
differ, which is what a colour palette or colour-coded encoding would produce.
Writes round7/bw_check.out and returns nonzero if any figure has colour ink.
"""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image

FIG = Path("paper/figures")
TMP = Path("round7/_bwtmp")
TMP.mkdir(parents=True, exist_ok=True)

lines: list[str] = []
failed = False
for pdf in sorted(FIG.glob("*.pdf")):
    stem = pdf.stem
    png = TMP / f"{stem}.png"
    subprocess.run(
        ["pdftoppm", "-f", "1", "-singlefile", "-r", "200", "-png",
         str(pdf), str(TMP / stem)],
        check=True, capture_output=True,
    )
    # pdftoppm -singlefile writes <stem>.png
    img = Image.open(png).convert("RGB")
    arr = np.asarray(img).astype(int)
    diff = np.abs(arr[:, :, 0] - arr[:, :, 1]).max(), np.abs(arr[:, :, 1] - arr[:, :, 2]).max()
    coloured = int(((arr[:, :, 0] != arr[:, :, 1]) | (arr[:, :, 1] != arr[:, :, 2])).sum())
    is_gray = diff[0] == 0 and diff[1] == 0
    status = "BW_PASS" if is_gray else "BW_FAIL"
    if not is_gray:
        failed = True
    lines.append(f"{stem}: {status} size={arr.shape[1]}x{arr.shape[0]} coloured_pixels={coloured} maxdiff={diff}")
    img.close()

report = "\n".join(lines) + ("\nOVERALL: FAIL (colour ink found)" if failed else "\nOVERALL: ALL FIGURES PURE BLACK/WHITE")
Path("round7/bw_check.out").write_text(report + "\n", encoding="utf-8")
print(report)
sys.exit(1 if failed else 0)

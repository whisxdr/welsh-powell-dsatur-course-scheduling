"""Check table/column overlap on a rendered PDF page via pdftotext -bbox."""
from __future__ import annotations

import re
import subprocess
import sys

page = sys.argv[1] if len(sys.argv) > 1 else "4"
pdf = "paper/supplementary.pdf"
out = subprocess.run(
    ["pdftotext", "-f", page, "-l", page, "-bbox", pdf, "-"],
    capture_output=True,
    text=True,
    encoding="utf-8",
    errors="ignore",
    check=False,
)
html = out.stdout
words = re.findall(
    r'<word xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">([^<]*)</word>',
    html,
)
items = [(float(a), float(b), float(c), float(d), e) for a, b, c, d, e in words]
if not items:
    print("no words extracted")
    raise SystemExit(1)
width = max(w[2] for w in items)
height = max(w[3] for w in items)
print(f"page {page}: {len(items)} words, bbox {width:.1f} x {height:.1f}")
# Detect the real column boundary as the widest horizontal gap in the word
# coverage, instead of assuming the page midpoint.
spans = sorted((w[0], w[2]) for w in items)
gap_best = (0.0, 0.0, 0.0)  # width, start, end
cursor = spans[0][1]
for start, end in spans[1:]:
    if start - cursor > gap_best[0]:
        gap_best = (start - cursor, cursor, start)
    cursor = max(cursor, end)
mid = (gap_best[1] + gap_best[2]) / 2
print(f"column gutter detected at x {gap_best[1]:.1f}-{gap_best[2]:.1f} (width {gap_best[0]:.1f})")
left = [w for w in items if w[2] <= mid + 1]
right = [w for w in items if w[0] >= mid - 1]
crossing = [w for w in items if w[0] < gap_best[1] - 2 and w[2] > gap_best[2] + 2]
print(f"left words {len(left)}, right words {len(right)}, crossing the gutter: {len(crossing)}")
for w in crossing[:12]:
    print(f"  crossing: x {w[0]:.1f}-{w[2]:.1f} y {w[1]:.1f} -> {w[4]}")
# Detect two words whose boxes overlap horizontally at the same vertical band.
by_band: dict[int, list[tuple[float, float, float, str]]] = {}
for x0, y0, x1, _y1, text in items:
    by_band.setdefault(int(y0 // 6), []).append((x0, x1, y0, text))
clashes = 0
for band, group in by_band.items():
    group.sort()
    for i in range(len(group) - 1):
        if group[i][1] > group[i + 1][0] + 1.0:
            clashes += 1
            if clashes <= 8:
                print(
                    f"  overlap y~{group[i][2]:.0f}: '{group[i][3]}' "
                    f"[{group[i][0]:.1f},{group[i][1]:.1f}] vs "
                    f"'{group[i + 1][3]}' [{group[i + 1][0]:.1f},{group[i + 1][1]:.1f}]"
                )
print(f"horizontal overlaps: {clashes}")

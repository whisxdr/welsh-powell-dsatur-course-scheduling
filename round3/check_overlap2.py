"""Strict two-dimensional overlap audit for one rendered PDF page."""

from __future__ import annotations

import re
import subprocess
import sys

page = sys.argv[1] if len(sys.argv) > 1 else "4"
pdf = sys.argv[2] if len(sys.argv) > 2 else "paper/supplementary.pdf"
out = subprocess.run(
    ["pdftotext", "-f", page, "-l", page, "-bbox", pdf, "-"],
    capture_output=True,
    text=True,
    encoding="utf-8",
    errors="ignore",
    check=False,
)
words = re.findall(
    r'<word xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">([^<]*)</word>',
    out.stdout,
)
items = [(float(a), float(b), float(c), float(d), e) for a, b, c, d, e in words]
if not items:
    print("no words")
    raise SystemExit(1)

print(f"page {page}: {len(items)} words")
in_gutter = [w for w in items if w[2] > 292.5 and w[0] < 303.0]
print(f"words entering the gutter band x=292.5..303.0: {len(in_gutter)}")
for w in in_gutter[:15]:
    print(f"  {w[0]:.1f}-{w[2]:.1f} y {w[1]:.1f}-{w[3]:.1f} :: {w[4]}")

# Two-dimensional overlap: two distinct words whose boxes intersect by >1pt on
# both axes.  Same-line kerning touches are excluded by the 1pt margin.
overlaps = 0
items_sorted = sorted(items, key=lambda w: w[0])
for i, a in enumerate(items_sorted):
    for b in items_sorted[i + 1 :]:
        if b[0] >= a[2] - 1.0:
            break
        dx = min(a[2], b[2]) - max(a[0], b[0])
        dy = min(a[3], b[3]) - max(a[1], b[1])
        if dx > 1.0 and dy > 1.0:
            overlaps += 1
            if overlaps <= 12:
                print(
                    f"  OVERLAP dx={dx:.1f} dy={dy:.1f}: '{a[4]}' "
                    f"[{a[0]:.1f}-{a[2]:.1f}, y {a[1]:.1f}] vs '{b[4]}' "
                    f"[{b[0]:.1f}-{b[2]:.1f}, y {b[1]:.1f}]"
                )
print(f"total two-dimensional overlaps: {overlaps}")

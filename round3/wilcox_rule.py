"""Print how SciPy resolves method='auto' for wilcoxon, with line context."""

import inspect

import scipy.stats._wilcoxon as w

src = inspect.getsource(w)
needle = "auto"
start = 0
hits = []
while True:
    i = src.find(needle, start)
    if i < 0:
        break
    hits.append(i)
    start = i + 1
for i in hits:
    line = src.count("\n", 0, i) + 1
    print(f"--- line {line} ---")
    print(src[max(0, i - 500) : i + 500])

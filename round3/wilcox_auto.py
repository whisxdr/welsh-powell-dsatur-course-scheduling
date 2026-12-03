"""Print the exact SciPy 1.18.1 method='auto' decision branch for wilcoxon."""

import inspect

import scipy.stats._wilcoxon as w

src = inspect.getsource(w)
needle = 'if method == "auto":'
i = src.find(needle)
print(src[i : i + 1400])

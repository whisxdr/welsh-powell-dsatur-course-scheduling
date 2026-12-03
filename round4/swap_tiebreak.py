"""Replace the hand-written tiebreak float in supplementary.tex with the input."""
from __future__ import annotations

from pathlib import Path

PATH = Path("paper/supplementary.tex")
START = "\\begin{table*}[!t]\n\\centering\n\\caption{Tingkat pensertifikatan"
END = "\\end{table*}\n"
REPLACEMENT = "\\input{tables/tab_tiebreak}\n"

text = PATH.read_text(encoding="utf-8")
start = text.find(START)
if start < 0:
    raise SystemExit("start marker not found")
end = text.find(END, start)
if end < 0:
    raise SystemExit("end marker not found")
end += len(END)
old = text[start:end]
print(f"replacing {old.count(chr(10))} lines, {len(old)} chars")
PATH.write_text(text[:start] + REPLACEMENT + text[end:], encoding="utf-8")
print("done")

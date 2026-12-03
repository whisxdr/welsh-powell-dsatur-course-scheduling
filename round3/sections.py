"""List supplementary section order and table labels for cross-reference audit."""

import re
import sys
from pathlib import Path

ROOT = Path(r"D:\.1Kuliah\Semester 3\MTK. Diskrit\project")
sys.stdout.reconfigure(encoding="utf-8")

for name in ("supplementary.tex", "main.tex"):
    text = (ROOT / "paper" / name).read_text(encoding="utf-8")
    print(f"=== {name} ===")
    for i, m in enumerate(re.finditer(r"\\section\{", text), 1):
        start = m.end()
        depth, j = 1, start
        while depth and j < len(text):
            if text[j] == "{":
                depth += 1
            elif text[j] == "}":
                depth -= 1
            j += 1
        print(f"  S{i}: {text[start:j-1]}")
    for i, m in enumerate(re.finditer(r"\\label\{(tab:[^}]*)\}", text), 1):
        print(f"  Table {i}: {m.group(1)}")

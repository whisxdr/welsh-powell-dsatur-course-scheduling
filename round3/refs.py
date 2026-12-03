"""List every \\ref / \\eqref / \\cite used in the two manuscripts, with line numbers."""

import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

for name in ("paper/main.tex", "paper/supplementary.tex"):
    text = Path(name).read_text(encoding="utf-8")
    print(f"=== {name} ===")
    for match in re.finditer(r"\\(?:eq)?ref\{([^}]+)\}", text):
        line = text.count("\n", 0, match.start()) + 1
        print(f"  L{line}: {match.group(0)}")
    cites = sorted({m.group(1) for m in re.finditer(r"\\cite\{([^}]+)\}", text)})
    print(f"  cites ({len(cites)}): {', '.join(cites)}")

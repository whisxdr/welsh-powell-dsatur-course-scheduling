"""Report paragraph sizes per section of the manuscript."""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
text = (ROOT / "paper" / "main.tex").read_text(encoding="utf-8")
body = text.split("\\section{Pendahuluan}")[1].split("\\bibliographystyle")[0]
paras = [p.strip() for p in re.split(r"\n\s*\n", body) if p.strip()]
total = 0
for i, p in enumerate(paras):
    words = len([w for w in p.split() if any(c.isalnum() for c in w)])
    total += words
    if words >= 80:
        head = " ".join(p.split())[:90]
        print(f"{i:3d} {words:4d}  {head}")
print("total body words:", total)

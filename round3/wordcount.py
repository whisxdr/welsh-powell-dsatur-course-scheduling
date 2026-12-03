"""Count manuscript body words (excluding abstract, equations, references)."""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def count(path: Path, start: str, stop: str | None) -> int:
    text = path.read_text(encoding="utf-8")
    idx = text.index(start)
    body = text[idx:]
    if stop is not None:
        body = body.split(stop)[0]
    body = re.sub(r"\\begin\{(equation|aligned|verbatim|tabular)\}.*?\\end\{\1\}", " ", body, flags=re.S)
    body = re.sub(r"\\[a-zA-Z]+\*?", " ", body)
    body = re.sub(r"[{}$~&\\]", " ", body)
    words = [w for w in body.split() if any(c.isalnum() for c in w)]
    return len(words)


main = ROOT / "paper" / "main.tex"
print("main body words:", count(main, "\\section{Pendahuluan}", "\\bibliographystyle"))
print("main total words:", count(main, "\\begin{abstract}", None))
if len(sys.argv) > 1 and sys.argv[1] == "--verbose":
    print("abstract words:", count(main, "\\begin{abstract}", "\\end{abstract}"))

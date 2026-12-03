"""Dump the claim ledger that ``src/verify_claims.py`` actually asserts."""

import ast
import sys
from pathlib import Path

ROOT = Path(r"D:\.1Kuliah\Semester 3\MTK. Diskrit\project")
sys.stdout.reconfigure(encoding="utf-8")

source = (ROOT / "src" / "verify_claims.py").read_text(encoding="utf-8")
tree = ast.parse(source)

rows = []
for node in ast.walk(tree):
    if isinstance(node, ast.Call):
        func = node.func
        name = getattr(func, "attr", None) or getattr(func, "id", None)
        if name in {"expect", "claim", "check", "require"} and len(node.args) >= 2:
            first, second = node.args[0], node.args[1]
            if isinstance(first, ast.Constant) and isinstance(second, ast.Constant):
                rows.append((first.value, second.value, node.lineno))

print("call-style claims found:", len(rows))
for label, needle, line in rows:
    print(f"L{line:4d}  {label:38s} {needle}")

# Also dump every string constant that looks like a needle list entry.
print("\n--- module-level claim tuples ---")
for node in tree.body:
    if isinstance(node, ast.Assign):
        for target in node.targets:
            if isinstance(target, ast.Name):
                value = node.value
                if isinstance(value, ast.List) and value.elts:
                    first = value.elts[0]
                    if isinstance(first, ast.Tuple) and len(first.elts) >= 2:
                        print(f"{target.id}: {len(value.elts)} entries, first = "
                              f"{ast.literal_eval(first.elts[0])}, {ast.literal_eval(first.elts[1])}")

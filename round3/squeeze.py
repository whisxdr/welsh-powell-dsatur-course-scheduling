import sys

path = sys.argv[1]
with open(path, encoding="utf-8") as handle:
    lines = handle.read().split("\n")
out = []
blank = 0
for line in lines:
    if line.strip() == "":
        blank += 1
        if blank > 1:
            continue
    else:
        blank = 0
    out.append(line)
new = "\n".join(out)
with open(path, "w", encoding="utf-8", newline="\n") as handle:
    handle.write(new)
print(f"{path}: removed {len(lines) - len(out)} consecutive blank lines")

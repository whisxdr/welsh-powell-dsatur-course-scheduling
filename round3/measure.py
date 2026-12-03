import re

t = open("paper/main.tex", encoding="utf-8").read()
start = t.index("\\section{Kesimpulan}")
body = t[start:]
print("conclusion chars", len(body))
paras = [p.strip() for p in body.split("\n\n") if p.strip()]
for p in paras[:10]:
    print(len(p), "|", p[:70].replace("\n", " "))
print("total paragraphs", len(paras))

import pymupdf, re, sys
SRC, OUT = sys.argv[1], sys.argv[2]
doc = pymupdf.open(SRC)
chars = []
for pi, p in enumerate(doc):
    for b in p.get_text("rawdict")["blocks"]:
        for l in b.get("lines", []):
            for sp in l["spans"]:
                for c in sp["chars"]:
                    chars.append([pi, c["c"], c["bbox"]])
            chars.append([pi, "\n", None])
S = "".join(c[1] for c in chars)
removed = [False]*len(chars)
hits = []
for m in re.finditer(r"(PICK|IMP)-T\d{3,5}U(-[A-Z0-9]+)*;\s*", S):
    for i in range(m.start(), m.end()):
        if chars[i][2] is not None: removed[i] = True
    hits.append(m.group(0).strip())
bypage = {}
for i, c in enumerate(chars):
    if removed[i]:
        x0, y0, x1, y1 = c[2]
        bypage.setdefault(c[0], []).append(pymupdf.Rect(x0 + 0.05, (y0 + y1) / 2 - 0.6, x1 - 0.05, (y0 + y1) / 2 + 0.6))
for pi, rects in bypage.items():
    p = doc[pi]
    for r in rects:
        p.add_redact_annot(r, fill=False)
    p.apply_redactions(images=0, graphics=0, text=0)
doc.save(OUT, garbage=3, deflate=True)
print(len(hits), hits)

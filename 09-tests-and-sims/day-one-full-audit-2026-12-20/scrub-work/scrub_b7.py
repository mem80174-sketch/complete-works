import pymupdf, re, sys
SRC, OUT = sys.argv[1], sys.argv[2]
doc = pymupdf.open(SRC)
chars = []
for pi, p in enumerate(doc):
    lid = 0
    for b in p.get_text("rawdict")["blocks"]:
        for l in b.get("lines", []):
            lid += 1
            for sp in l["spans"]:
                for c in sp["chars"]:
                    chars.append([pi, c["c"], c["bbox"], c["origin"]])
            chars.append([pi, "\n", None, None])
S = "".join(c[1] for c in chars)
removed = [False]*len(chars)
inserts = []
log = []
def mark(a, b, why):
    for i in range(a, b):
        if chars[i][2] is not None: removed[i] = True
    log.append((why, S[a:b].replace("\n", " ")))
def insert_at(a, text):
    i = a
    while chars[i][2] is None: i += 1
    inserts.append((chars[i][0], chars[i][2][0], chars[i][3][1], text))

# S-A parenthetical -> neutral civilian wording
m = re.search(r"\(integrating\s+the\s+inventor's\s+sealed\s+S-A\s+civilian\s+imaging,\s+defect-testing,\s+and\s+controlled\s+annihilation\s+concepts,\s+SUN-SA-USES-7814\)", S)
assert m
insert_at(m.start(), "(integrating civilian shielded waste-neutralization and containment concepts)")
mark(m.start(), m.end(), "S-A-parenthetical")
# parts list code
m = re.search(r"\(SUN-SA-USES-7814,\s+", S)
assert m
insert_at(m.start(), "(")
mark(m.start(), m.end(), "S-A-partslist")
m = re.search(r"(?<=SUN-SA-USES-7814)\)", S)
assert m
mark(m.start(), m.end(), "S-A-closing-paren")
for pat in [r"\(PRIVATE REVIEW RECORD\)", r"\s*This record is kept private\."]:
    ms = list(re.finditer(pat, S))
    print("pat", pat, len(ms))
    for m in ms:
        mark(m.start(), m.end(), "private-review-label")
m = re.search(r"\(\),\s*(?=to\s+the\s+question)", S)
assert m
j = S.index(",", m.start(), m.end())
mark(j, j + 1, "stray-comma")
# internal label
m = re.search(r"NUC-PRIVATE-001", S)
assert m
insert_at(m.start(), "NUC-001")
mark(m.start(), m.end(), "private-label")
# chat ids
for m in re.finditer(r"\s*\(\)", S):
    mark(m.start(), m.end(), "chat-id")
for m in re.finditer(r"\s+", S):
    if not removed[m.start()]:
        mark(m.start(), m.end(), "chat-id-bare")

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
for pi, x, y, txt in inserts:
    doc[pi].insert_text((x, y), txt, fontname="helv", fontsize=9.0, color=(0, 0, 0))
doc.save(OUT, garbage=3, deflate=True)
for w, s in log: print(w, "::", s)

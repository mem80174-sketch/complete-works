import pymupdf, re, sys
SRC = sys.argv[1]; OUT = sys.argv[2]
doc = pymupdf.open(SRC)
chars = []
for pi, p in enumerate(doc):
    lid = 0
    for b in p.get_text("rawdict")["blocks"]:
        for l in b.get("lines", []):
            lid += 1
            for sp in l["spans"]:
                for c in sp["chars"]:
                    chars.append([pi, (pi, lid), c["c"], c["bbox"], c["origin"]])
            chars.append([pi, (pi, lid), "\n", None, None])
S = "".join(c[2] for c in chars)
removed = [False]*len(chars)
log = []
def mark(a, b, why):
    for i in range(a, b):
        if chars[i][3] is not None: removed[i] = True
    log.append((why, S[a:b].replace("\n", " ")))

rules = [
 (r"The\s+words:\s+open\s+civilian\s+=\s+filing\s+candidate\s+after\s+prior\s+art;\s*military\s+S-D\s+SEALED\s+/\s+keep\s+out\s+of\s+filings\s+\(\s+\"All\s+secrets\"\);\s+ITAR/EAR\s+flag\s+for\s+counsel\s*", "secret-note-318"),
 (r"\s*Same\s+row,\s+no\s+duplicate\s+\(\)\.\s+\(open\s+civilian\s+=\s+filing\s+candidate\s+after\s+prior\s+art\s+\(2026\)\)", "internal-note-318b"),
 (r"\s+\(the,\s+card\s+answer\s+\"Yes\s+to\s+#65,\s+#66,\s+#67\s+and\s+#68\s+\.\.\.\s+Yes\s+to\s+all,\s+#62\s+to\s+#72\"\)", "card-answer-note"),
 (r"\.\s+-\s+PICKED\s+=\s+the\s+\(Thu\s+Nov\s+26\s+2026\s+6:17\s+PM\s+PT\s+card\s+\"Ye(?=\s)", "picked-the-note"),
 (r"\s+\s+related,\s+Sun\s+Nov\s+22\s+2026,\s+3:04\s+PM\s+PT,\s+America/Los_Angeles:", "-stamp"),
 (r"\s*Chosen\s+by:.*?(?=\s+\d{4}\s+-?\s|\s*\u25a0|\s+9\.1\s+Prior|\s+Tier:|$)", "chosen-by"),
]
for pat, why in rules:
    for m in re.finditer(pat, S, flags=re.S):
        mark(m.start, m.end, why)

KEEP = {
    '("Try all textures and combos or hybrids", )': '("Try all textures and combos or hybrids")',
    '(; the public start-small-then-grand idea)': '(the public start-small-then-grand idea)',
    '( combine; tested FAIL as main power)': '(tested FAIL as main power)',
}
inserts = []
def keep_partial(m, keep_text):
    idx = [i for i in range(m.start, m.end) if chars[i][3] is not None]
    first = chars[idx[0]]
    inserts.append((first[0], first[3][0], first[4][1], keep_text))
    mark(m.start, m.end, "paren-kept-substance")
for pat in [r"\|\s+\s+relay\s+timestamp:\s+11:10\s+PM\s+PST;\s+words\s+unchanged\):\s+"]:
    for m in re.finditer(pat, S):
        mark(m.start, m.end, "relay-timestamp-note")
for m in re.finditer(r"-,\s+", S):
    mark(m.start, m.end, "id-range")
for m in re.finditer(r"\(([^]*)\)", S, flags=re.S):
    inner = m.group(1)
    if re.search(r"t[0-9]{3,5}u", inner) and len(inner) < 120:
        whole = re.sub(r"\s+", " ", m.group(0))
        if whole in KEEP:
            keep_partial(m, KEEP[whole]); continue
        a, b = m.start, m.end
        if a > 0 and S[a-1] == " ":
            a -= 1
        mark(a, b, "citation-paren")
for pat in [r"\s*Note:\s+request\s+for\s+HelioMesh\s+Prime\s+v2\s+max-improvement\s+pass\s+\(ref-item-30\)\.",
            r"\s*Note:\s+HelioMesh\s+Prime\s+add-ons",
            r"\s*Note:\s+the\s+X\s+post\s+\(created\s+2026-09-29\s+5:49\s+PM\s+PST\)\s+text:\s+\"Check\s+thru\s+to\s+bottom\.\"",
            r"(?<=Abstract\s)Held\s+draft:\s+"]:
    for m in re.finditer(pat, S):
        mark(m.start, m.end, "internal-note")
for m in re.finditer(r" ?t[0-9]{3,5}u\b", S):
    if not all(removed[i] or chars[i][3] is None for i in range(m.start, m.end)):
        mark(m.start, m.end, "bare-chat-id")

repl = None
m = re.search(r"\(top\s+secret\s+\+\s+outer\s+space\s+\+\s+HoldGate\)", S)
if m:
    idx = [i for i in range(m.start, m.end) if chars[i][3] is not None]
    first = chars[idx[0]]
    repl = (first[0], first[4], first[3])
    mark(m.start, m.end, "top-secret-8845")

bypage = {}
for i, c in enumerate(chars):
    if removed[i]:
        x0, y0, x1, y1 = c[3]
        bypage.setdefault(c[0], []).append(pymupdf.Rect(x0 + 0.05, (y0 + y1) / 2 - 0.6, x1 - 0.05, (y0 + y1) / 2 + 0.6))
for pi, rects in bypage.items:
    p = doc[pi]
    for r in rects:
        p.add_redact_annot(r, fill=False)
    p.apply_redactions(images=0, graphics=0, text=0)
for pi, x, y, txt in inserts:
    doc[pi].insert_text((x, y), txt, fontname="helv", fontsize=8.5, color=(0, 0, 0))
if repl:
    pi, origin, bbox = repl
    doc[pi].insert_text((origin[0], origin[1]), "(hardened space latch + HoldGate)", fontname="helv", fontsize=8.5, color=(0, 0, 0))
doc.save(OUT, garbage=3, deflate=True)
from collections import Counter
print(Counter(w for w, _ in log))
for w, s in log:
    if w not in ("chosen-by", "citation-paren"):
        print(w, "::", s[:220])
print("--- chosen-by samples")
for w, s in log:
    if w == "chosen-by":
        print("  ", s[:230])

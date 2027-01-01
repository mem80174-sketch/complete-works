s=open('scrub_b8.py').read
old='''for m in re.finditer(r"\\(([^]*)\\)", S, flags=re.S):
    inner = m.group(1)
    if re.search(r"t[0-9]{3,5}u", inner) and len(inner) < 120:
        a, b = m.start, m.end
        if a > 0 and S[a-1] == " ":
            a -= 1
        mark(a, b, "citation-paren")'''
new='''KEEP = {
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
for m in re.finditer(r"\\(([^]*)\\)", S, flags=re.S):
    inner = m.group(1)
    if re.search(r"t[0-9]{3,5}u", inner) and len(inner) < 120:
        whole = re.sub(r"\\s+", " ", m.group(0))
        if whole in KEEP:
            keep_partial(m, KEEP[whole]); continue
        a, b = m.start, m.end
        if a > 0 and S[a-1] == " ":
            a -= 1
        mark(a, b, "citation-paren")
for pat in [r"\\s*Note:\\s+request\\s+for\\s+HelioMesh\\s+Prime\\s+v2\\s+max-improvement\\s+pass\\s+\\(ref-item-30\\)\\.",
            r"\\s*Note:\\s+HelioMesh\\s+Prime\\s+add-ons",
            r"\\s*Note:\\s+the\\s+X\\s+post\\s+\\(created\\s+2026-09-29\\s+5:49\\s+PM\\s+PST\\)\\s+text:\\s+\\"Check\\s+thru\\s+to\\s+bottom\\.\\"",
            r"(?<=Abstract\\s)Held\\s+draft:\\s+"]:
    for m in re.finditer(pat, S):
        mark(m.start, m.end, "internal-note")'''
assert old in s, "old block not found"
s=s.replace(old,new)
anchor='''if repl:
    pi, origin, bbox = repl'''
assert anchor in s
s=s.replace(anchor,'''for pi, x, y, txt in inserts:
    doc[pi].insert_text((x, y), txt, fontname="helv", fontsize=8.5, color=(0, 0, 0))
'''+anchor)
open('scrub_b8.py','w').write(s)
print("patched")

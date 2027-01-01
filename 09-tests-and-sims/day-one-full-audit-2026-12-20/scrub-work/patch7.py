s=open('scrub_b7.py').read()
old='''m = re.search(r"SUN-SA-USES-7814,\\s+", S)
assert m
mark(m.start(), m.end(), "S-A-partslist")'''
assert old in s, "old missing"
new='''m = re.search(r"\\(SUN-SA-USES-7814,\\s+", S)
assert m
insert_at(m.start(), "(")
mark(m.start(), m.end(), "S-A-partslist")
m = re.search(r"(?<=SUN-SA-USES-7814)\\)", S)
assert m
mark(m.start(), m.end(), "S-A-closing-paren")
for pat in [r"\\(PRIVATE REVIEW RECORD\\)", r"\\s*This record is kept private\\."]:
    ms = list(re.finditer(pat, S))
    print("pat", pat, len(ms))
    for m in ms:
        mark(m.start(), m.end(), "private-review-label")
m = re.search(r"PT\\s*,\\s*(?=to the question)", S)
assert m
j = S.index(",", m.start())
mark(j, j + 1, "stray-comma")'''
s=s.replace(old,new)
open('scrub_b7.py','w').write(s)
print("patched")

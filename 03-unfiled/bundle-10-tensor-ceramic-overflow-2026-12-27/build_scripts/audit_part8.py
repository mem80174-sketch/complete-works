#!/usr/bin/env python3
"""Extended Part VIII audit for MYSTERIUM-BUNDLE-10: runs the base hygiene audit, then checks
Part VIII / new drawings / new claims separation, claims 1-126 unchanged, numerals, dashes, permissions."""
import os, re, subprocess, sys, stat
from pypdf import PdfReader

BASE = "/workspace/legal/bundle-10-tensor-ceramic-overflow-2026-12-27"
BK = BASE + "/backups/pre-levit-mats-71sheets"
ok = True

base = subprocess.run([sys.executable, BASE + "/build_scripts/hygiene_audit.py"], capture_output=True, text=True)
print(base.stdout.strip())
print("BASE_AUDIT:", "PASS" if base.returncode == 0 else "FAIL")
ok &= base.returncode == 0

def pages(p):
    n = len(PdfReader(p).pages)
    out = []
    for i in range(1, n + 1):
        t = subprocess.check_output(["pdftotext", "-f", str(i), "-l", str(i), p, "-"], text=True)
        lines = [l for l in t.splitlines() if l.strip() and "PROVISIONAL PATENT APPLICATION" not in l
                 and "Docket No.: MYSTERIUM-BUNDLE-10" not in l and not re.fullmatch(r"\s*-\d+-\s*", l)]
        out.append("\n".join(lines))
    return out

spec = "\n".join(pages(BASE + "/04-SPECIFICATION-BUNDLE-10.pdf"))
draw_r = PdfReader(BASE + "/03-DRAWINGS-BUNDLE-10.pdf")
draw = "\n".join((p.extract_text() or "") for p in draw_r.pages)
new_draw = "\n".join((draw_r.pages[i].extract_text() or "") for i in range(18, len(draw_r.pages)))

b1 = spec.find("FIG. 19 is"); b2 = spec.find("5. DETAILED DESCRIPTION OF PART I")
brief = spec[b1:b2]
p1 = spec.find("8E. STANDALONE PART VIII"); p2 = spec.find("9. CLAIMS")
part8 = spec[p1:p2]
c1 = spec.find("Standalone Part VIII Claims"); c2 = spec.find("ABSTRACT OF THE DISCLOSURE")
p8claims = spec[c1:c2]
print("MARKERS_FOUND:", all(x >= 0 for x in (b1, b2, p1, p2, c1, c2)), "| Part VIII before claims:", p1 < p2)
ok &= all(x >= 0 for x in (b1, b2, p1, p2, c1, c2)) and p1 < p2

civ = brief + part8 + p8claims + new_draw
syl = len(re.findall("syldrun", civ, re.I))
print("PART_VIII_SYLDRUN_HITS (brief + Part VIII + claims 127+ + FIGS 19-20):", syl)
ok &= syl == 0

restricted = re.findall(r"defen[cs]e|weapon|military|nuclear|missile|isotope|\bSMR\b|reactor", civ, re.I)
print("PART_VIII_RESTRICTED_TERM_HITS:", len(restricted), restricted)
ok &= not restricted

dash = civ.count("\u2014") + civ.count("\u2013")
print("PART_VIII_EM_EN_DASH_HITS:", dash)
ok &= dash == 0

# claims 1-126 unchanged
def cl(t):
    a = t.find("9. CLAIMS"); b = t.find("ABSTRACT OF THE DISCLOSURE")
    seg = t[a:b]
    d = {}
    for p in re.split(r"\s(?=\d+\.\s+(?:A |An |The ))", seg):
        m = re.match(r"\s*(\d+)\.\s", p)
        if m:
            v = re.sub(r"\s+", " ", re.sub(r"-\s*\d+\s*-", " ", p)).strip()
            h = v.find("Standalone Part VIII Claims")
            if h > 0:
                v = v[:h].strip()
            d[int(m.group(1))] = v
    return d
old_spec = "\n".join(pages(BK + "/04-SPECIFICATION-BUNDLE-10.pdf"))
co, cn = cl(old_spec), cl(spec)
changed = [k for k in range(1, 127) if co.get(k) != cn.get(k)]
newclaims = sorted(k for k in cn if k > 126)
print(f"CLAIMS: old={len(co)} new={len(cn)} | claims 1-126 changed={changed} | new claims={newclaims[0] if newclaims else None}-{newclaims[-1] if newclaims else None} ({len(newclaims)})")
ok &= len(co) == 126 and not changed and newclaims == list(range(127, 143))

# numerals: new numerals in both spec and drawings; and every 4-digit numeral in new drawings appears in spec
NEW = [1900,1902,1904,1906,1908,1910,1912,1914,1916,1918,1920,1922,1924,1926,1928,1930,1932,
       2000,2002,2004,2006,2008,2012,2016,2018,2020]
miss_s = [n for n in NEW if not re.search(rf"\b{n}\b", spec)]
miss_d = [n for n in NEW if not re.search(rf"\b{n}\b", new_draw)]
draw_nums = sorted({int(x) for x in re.findall(r"\b(19\d\d|20\d\d)\b", new_draw)})
extra = [n for n in draw_nums if not re.search(rf"\b{n}\b", spec)]
spec_new_nums = sorted({int(x) for x in re.findall(r"\b(19\d\d|20\d\d)\b", brief + part8 + p8claims)})
extra_s = [n for n in spec_new_nums if not re.search(rf"\b{n}\b", new_draw) and n not in (2026,)]
print(f"NEW_NUMERALS: {len(NEW)-len(miss_s)}/{len(NEW)} in spec (missing={miss_s}) | {len(NEW)-len(miss_d)}/{len(NEW)} in drawings (missing={miss_d}) | drawing numerals absent from spec={extra} | spec Part VIII numerals absent from new drawings={extra_s}")
ok &= not miss_s and not miss_d and not extra and not extra_s

# sheets
sp = len(PdfReader(BASE + "/04-SPECIFICATION-BUNDLE-10.pdf").pages)
dp = len(draw_r.pages)
total = sp + dp + 3 + 2
print(f"SHEETS: spec={sp} drawings={dp} forms=5 total={total} (<100: {total < 100})")
ok &= total < 100

# permissions
bad = []
for root, dirs, files in os.walk(BASE):
    for d in dirs:
        m = stat.S_IMODE(os.stat(os.path.join(root, d)).st_mode)
        if m & 0o077:
            bad.append((os.path.relpath(os.path.join(root, d), BASE) + "/", oct(m)))
    for f in files:
        m = stat.S_IMODE(os.stat(os.path.join(root, f)).st_mode)
        if m & 0o077:
            bad.append((os.path.relpath(os.path.join(root, f), BASE), oct(m)))
print("PERMISSION_ISSUES (group/other bits set):", len(bad), bad[:20])
ok &= not bad

print("PART VIII EXTENDED AUDIT:", "PASS 100%" if ok else "FAIL")
sys.exit(0 if ok else 1)

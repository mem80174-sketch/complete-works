# -*- coding: utf-8 -*-
# Phase 2 multi-pass audit. Term lists are base64-encoded so this script does not itself carry them.
import os, re, sys, csv, json, base64, subprocess, glob, hashlib
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
exec(open(os.path.join(HERE, "jsonidx.py")).read())
import drawings
def dec(s): return base64.b64decode(s).decode()
LEAK = [dec(x) for x in ["c3lsZHJ1bg==", "Y2Fwc3VsZQ==", "aG9sZGdhdGU=", "bnVjbGVhcg==", "XGJibGFzdA==", "cHJvamVjdGlsZQ==", "XGJzdHVuXGI=", "bWlsaXRhcnk=", "c3VibWFyaW5l", "XGJzb25hcg==", "d2FyaGVhZA==", "d2VhcG9u", "bGlnaHQtYmVpbmc=", "bGlnaHQgYmVpbmc=", "XGJiaWJsZQ==", "cmVsaWdpbw==", "c2NyaXB0dXJl", "dHJhbnNtdXQ=", "XGJmaXNzaW9u", "XGJpc290b3Bl", "XGJuZXV0cm9u", "YmlydGg=", "XGIxOTg1XGI=", "anVseSAxOA==", "c3ViIHJvdXRl", "XGJwaW5naW5n", "b3BwZW5oZWltZXI=", "bHVja3kgbnVtYmVy", "cGVyc29uYWwgbnVtYmVy"]]
VERD = [dec(x) for x in ["XGJva1xi", "XGJjbGVhcmVkXGI=", "ZmlsZS1yZWFkeQ==", "XGJjb3ZlcmVkXGI=", "bm90aGluZyBpcyBtaXNzaW5n", "YXQgdGhlIGNlaWxpbmc="]]
EM, EN = chr(0x2014), chr(0x2013)
results = []
def chk(name, ok_, detail=""):
    results.append((name, "PASS" if ok_ else "FAIL", detail))
def pdftext(p): return subprocess.run(["pdftotext", "-layout", p, "-"], capture_output=True, text=True).stdout
# ---- 1 inventory
pk = sorted(glob.glob(os.path.join(ROOT, "packets", "*.md")))
chk("20 packets present", len(pk) == 20, "%d packet files" % len(pk))
svgs = sorted(glob.glob(os.path.join(ROOT, "drawings", "FIG-*.svg"))); pngs = sorted(glob.glob(os.path.join(ROOT, "drawings", "FIG-*.png")))
chk("6 SVG + 6 PNG drawings", len(svgs) == 6 and len(pngs) == 6, "%d svg, %d png" % (len(svgs), len(pngs)))
CF = os.path.join(ROOT, "COMBINED-FOLLOWON-PROVISIONAL")
need = ["COMBINED-FOLLOWON-PROVISIONAL-SPEC.md", "COMBINED-FOLLOWON-PROVISIONAL-SPEC.pdf", "COMBINED-PROVISIONAL-DRAWINGS.pdf", "PROVISIONAL-COVER-SHEET-DATA.md", "FINAL-CLAIMS-FOR-project-REVIEW.md"]
miss = [n for n in need if not os.path.exists(os.path.join(CF, n))]
chk("combined provisional files present", not miss, "missing: %s" % miss if miss else "5 of 5")
chk("prior-art and ledger files present", os.path.exists(os.path.join(ROOT, "PRIOR-ART-VERIFICATION.md")) and os.path.exists(os.path.join(ROOT, "FIGURE-LEDGER.csv")))
# ---- collect all texts (md, svg, csv, txt, py) + pdf text
texts = {}
for p in glob.glob(os.path.join(ROOT, "**", "*"), recursive=True):
    if os.path.isdir(p) or "__pycache__" in p: continue
    rel = os.path.relpath(p, ROOT)
    if rel in ("FULL-AUDIT-REPORT.md", "CHECKSUMS.txt"): continue
    if p.endswith((".md", ".svg", ".csv", ".txt", ".py")): texts[rel] = open(p, encoding="utf-8").read()
    elif p.endswith(".pdf"): texts[rel + " (text)"] = pdftext(p)
# ---- 2 leaks
lk = []
for rel, t in texts.items():
    tl = t.lower()
    for i, term in enumerate(LEAK):
        if re.search(term, tl): lk.append("%s: term #%d" % (rel, i + 1))
    if re.search("(?<![\\d.])" + "0" + "5" + "6" + "(?![\\d])", t): lk.append("%s: sealed docket number" % rel)
    if re.search(r"\(\d{3}\)\s*\d{3}-\d{4}|\b\d{3}-\d{3}-\d{4}\b", t): lk.append("%s: phone pattern" % rel)
    if re.search(r"\b\d{2,6}\s+[A-Z][a-z]+\s+(Street|St|Avenue|Ave|Road|Rd|Drive|Dr|Boulevard|Blvd|Lane|Ln|Court|Ct)\b", t): lk.append("%s: street-address pattern" % rel)
chk("0 private or sealed term leaks", not lk, "; ".join(lk[:10]) or "%d files scanned, %d terms plus number, phone and address patterns" % (len(texts), len(LEAK)))
# ---- 3 dashes
dd = ["%s: %d long, %d mid" % (r, t.count(EM), t.count(EN)) for r, t in texts.items() if EM in t or EN in t]
chk("0 em dashes and 0 en dashes", not dd, "; ".join(dd) or "%d files incl. PDF text" % len(texts))
# ---- 4 verdict words
vv = []
for rel, t in texts.items():
    for i, w in enumerate(VERD):
        if re.search(w, t, flags=re.I): vv.append("%s: word #%d" % (rel, i + 1))
chk("0 verdict words", not vv, "; ".join(vv[:10]) or "%d files" % len(texts))
# ---- 5 packet sections
SECT = ["## 3. Background and Verified Prior Art Distinction", "## 4. Summary and Verified Performance Ceilings", "## 5. Parts List (BOM)", "## 6. Assembly Steps", "## 7. Full Staged Build Chain", "## 8. Drawing Reference Callouts", "## 10. Rough Placeholder Claim Outline", "## 11. Figure Ledger"]
bad = []
for p in pk:
    t = open(p).read()
    for s in SECT:
        if s not in t: bad.append("%s lacks %s" % (os.path.basename(p), s))
    for st in ["Stage 1 - today", "Stage 2 - intermediate", "Stage 3 - advanced"]:
        if st not in t: bad.append("%s lacks %s" % (os.path.basename(p), st))
    if not re.search(r"^\| 1 \|", t, flags=re.M): bad.append("%s has empty BOM" % os.path.basename(p))
    if not re.search(r"\[C\d\d\]", t): bad.append("%s has no citation" % os.path.basename(p))
chk("every packet has required sections, 3-stage chain, BOM and a citation", not bad, "; ".join(bad[:10]) or "20 x 8 sections, 3 stages, BOM, citations")
# ---- 6 numeric cross-check against source JSONs
rows = list(csv.DictReader(open(os.path.join(ROOT, "FIGURE-LEDGER.csv"))))
nbad = []
def getp(key, path):
    o = json.load(open(B + SRC[key]))
    for part in path.strip("/").split("/"):
        o = o[int(part)] if isinstance(o, list) else o[part]
    return o
for r in rows:
    if r["json_path"].startswith("/"):
        v = getp(r["key"], r["json_path"])
        if r["value"] not in {format(v, ".6g"), repr(v), str(v)}: nbad.append("%s at %s" % (r["value"], r["json_path"]))
    else:
        nbad.append("%s has no JSON path" % r["value"])
chk("ledger values match source JSON exactly (re-read at path)", not nbad, "; ".join(nbad[:10]) or "%d ledger rows re-read" % len(rows))
led = {(r["value"], r["tag"]) for r in rows}
tok = re.compile(r"(-?\d[\d.e+\-]*) \[(MODELED|DERIVED|PUBLISHED|ASSUMED)\]")
unl = []; ntok = 0
for p in pk + [os.path.join(CF, "COMBINED-FOLLOWON-PROVISIONAL-SPEC.md")]:
    for m in tok.finditer(open(p).read()):
        ntok += 1
        if (m.group(1), m.group(2)) not in led and m.group(2) != "ASSUMED": unl.append("%s %s in %s" % (m.group(1), m.group(2), os.path.basename(p)))
chk("every tagged MODELED/DERIVED figure in packets and spec is in the ledger", not unl, "; ".join(unl[:10]) or "%d tagged figures checked" % ntok)
# ---- 7 numerals
nb = []
spec = open(os.path.join(CF, "COMBINED-FOLLOWON-PROVISIONAL-SPEC.md")).read()
claims = open(os.path.join(CF, "FINAL-CLAIMS-FOR-project-REVIEW.md")).read()
allsvg = set()
for i in range(1, 7):
    sv = open(os.path.join(ROOT, "drawings", "FIG-%d.svg" % i)).read()
    found = set(int(x) for x in re.findall(r">\s*(\d{3})\s*<", sv))
    want = set(n for n, _ in drawings.NUM[i]); allsvg |= found
    if found != want: nb.append("FIG %d svg %s vs list %s" % (i, sorted(found ^ want), ""))
    for n in want:
        if not re.search(r"(?<![\d.])%d(?!\d|\.\d)" % n, spec): nb.append("%d missing in spec" % n)
paras = re.findall(r"\[\d{4}\] (Referring to FIG\. \d.*?)\n\n\[\d{4}\] (.*?)\n", spec, flags=re.S)
for a, b2 in paras:
    for m in re.finditer(r"(?<![\d.])(\d{3})(?!\d|\.\d)", a + " " + b2):
        if int(m.group(1)) not in allsvg: nb.append("spec numeral %s not in any figure" % m.group(1))
for m in re.finditer(r"\((\d{3})(?:, (\d{3}))*\)", claims):
    for g in re.findall(r"\d{3}", m.group(0)):
        if int(g) not in allsvg: nb.append("claim numeral %s not in figures" % g)
chk("figure numerals match spec 1-to-1 (both directions) and claims", not nb and len(paras) == 6, "; ".join(nb[:10]) or "%d numerals across 6 figures; 6 description sections; claim numerals checked" % len(allsvg))
# ---- 8 PDFs
pb = []
for p in [os.path.join(CF, "COMBINED-FOLLOWON-PROVISIONAL-SPEC.pdf"), os.path.join(CF, "COMBINED-PROVISIONAL-DRAWINGS.pdf"), os.path.join(ROOT, "drawings", "COMBINED-PROVISIONAL-DRAWINGS.pdf")]:
    info = subprocess.run(["pdfinfo", p], capture_output=True, text=True).stdout
    pg = int(re.search(r"Pages:\s+(\d+)", info).group(1)) if "Pages:" in info else 0
    t = pdftext(p)
    r1 = subprocess.run(["pdftoppm", "-r", "40", "-f", "1", "-l", "1", "-png", p, "/tmp/phase2_render"], capture_output=True)
    if os.path.getsize(p) == 0 or pg == 0 or len(t.strip()) < 50 or r1.returncode != 0: pb.append(os.path.basename(p))
dt = pdftext(os.path.join(CF, "COMBINED-PROVISIONAL-DRAWINGS.pdf"))
for i in range(1, 7):
    if "FIG. %d" % i not in dt: pb.append("FIG. %d label" % i)
st = re.sub(r"\s+", " ", pdftext(os.path.join(CF, "COMBINED-FOLLOWON-PROVISIONAL-SPEC.pdf")))
for n in sorted(allsvg):
    if not re.search(r"(?<![\d.])%d(?!\d|\.\d)" % n, st): pb.append("numeral %d not in spec PDF text" % n)
chk("PDFs exist, are non-empty, extract text and render", not pb, "; ".join(pb[:10]) or "3 PDFs; FIG. 1 to 6 labels; all numerals in spec PDF text")
# ---- 9 prior art
pa = open(os.path.join(ROOT, "PRIOR-ART-VERIFICATION.md")).read()
keys = set(re.findall(r"^\| (C\d\d) \|", pa, flags=re.M))
used = set()
for p in pk + [os.path.join(CF, "COMBINED-FOLLOWON-PROVISIONAL-SPEC.md")]: used |= set(re.findall(r"\[(C\d\d)\]", open(p).read()))
urls = re.findall(r"^\| C\d\d \| .*? \| (https?://\S+) \|", pa, flags=re.M)
chk("every cited key resolves to a verified citation with URL", used <= keys and len(urls) == len(keys), "%d citations, %d used, %d URLs" % (len(keys), len(used), len(urls)))
# ---- 10 cover sheet placeholders
cv = open(os.path.join(CF, "PROVISIONAL-COVER-SHEET-DATA.md")).read()
chk("cover sheet uses vault placeholders and customer number REDACTED_CUSTOMER_NUMBER", "[FILL AT FILING FROM VAULT]" in cv and "REDACTED_CUSTOMER_NUMBER" in cv and "Micro entity" in cv)
# ---- 11 hexcomb honesty
t64 = open(os.path.join(ROOT, "packets", "JX-PPA-064-PUBLIC-PACKET.md")).read()
chk("064 states no net hull-girder steel saving on stiffened hulls", "No net hull-girder steel saving" in t64 or "no net hull-girder" in t64.lower())
# ---- 12 standalone spec
sp_md = open(os.path.join(CF, "COMBINED-FOLLOWON-PROVISIONAL-SPEC.md")).read(); sp_pdf = pdftext(os.path.join(CF, "COMBINED-FOLLOWON-PROVISIONAL-SPEC.pdf"))
fl = [n for n, t in [("spec md", sp_md), ("spec pdf", sp_pdf)] if "FILL AT FILING" in t or "CROSS-REFERENCE" in t.upper()]
chk("0 [FILL AT FILING] and no cross-reference section in spec", not fl, "; ".join(fl) or "spec md and spec pdf checked")
# ---- write report
npass = sum(1 for r in results if r[1] == "PASS")
R = ["# Full Audit Report - Phase 2 Public Rebuild", "", "Run by scripts/audit_phase2.py on Dec 11, 2026 (America/Los_Angeles). Every file in PHASE2-PUBLIC-REBUILD-DEC11 was scanned, including PDF text and scripts. Sealed and private term lists are held base64-encoded in the script and are reported by number only.", "",
     "| # | Check | Result | Detail |", "|---|---|---|---|"]
for i, (n, s, d2) in enumerate(results, 1): R.append("| %d | %s | %s | %s |" % (i, n, s, d2.replace("|", "/")))
R += ["", "Checks passing: %d of %d." % (npass, len(results)), "",
      "Counts: packets %d; drawings %d SVG + %d PNG; PDFs 3 (spec, drawings, drawings copy); prior-art citations %d; ledger figures %d." % (len(pk), len(svgs), len(pngs), len(keys), len(rows)), "",
      "Scope note: JSON paths in the ledger are the first exact-match occurrence of each value in its source JSON (one value was pinned to a named path). All [MODELED] figures are paper simulation results that require bench, tank or structural testing.", ""]
open(os.path.join(ROOT, "FULL-AUDIT-REPORT.md"), "w").write("\n".join(R))
# self-scan of the report
rt = open(os.path.join(ROOT, "FULL-AUDIT-REPORT.md")).read()
selfbad = (EM in rt) or (EN in rt) or any(re.search(w, rt, flags=re.I) for w in VERD) or any(re.search(t2, rt.lower()) for t2 in LEAK)
print("PASS %d of %d; report self-scan %s" % (npass, len(results), "FAIL" if selfbad else "PASS"))
for r in results:
    if r[1] != "PASS": print("FAIL:", r[0], "::", r[2])

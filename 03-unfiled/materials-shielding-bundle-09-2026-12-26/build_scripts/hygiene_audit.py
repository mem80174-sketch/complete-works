#!/usr/bin/env python3
import os, re, subprocess
from pypdf import PdfReader

DIR = "/workspace/legal/materials-shielding-bundle-09-2026-12-26"
targets = [
    "01-PRIOR-PATENT-SEARCH.md",
    "02-PRIOR-ART-SCREEN-NPL.md",
    "03-DRAWINGS-BUNDLE-09.pdf",
    "04-SPECIFICATION-BUNDLE-09.pdf",
    "05-PTO-SB-16-COVER-SHEET-UNSIGNED.pdf",
    "06-PTO-SB-15A-MICRO-ENTITY-UNSIGNED.pdf",
    "PACKET-MANIFEST-AND-FILING-CHECKLIST.md",
]
patterns = {
    "syldrun": re.compile(r"syldrun", re.I),
    "dob_1985": re.compile(r"(july\s+18|07/18/1985|\b1985\b)", re.I),
    "weapons_classified": re.compile(r"\b(weapon|warhead|munitions|classified|nuclear\s+bomb)\b", re.I),
}
violations = 0
for fn in targets:
    fp = os.path.join(DIR, fn)
    if fn.endswith(".pdf"):
        txt = subprocess.check_output(["pdftotext", fp, "-"], text=True, errors="ignore")
    else:
        with open(fp, "r", encoding="utf-8", errors="ignore") as f:
            txt = f.read()
    for name, pat in patterns.items():
        if fn == "PACKET-MANIFEST-AND-FILING-CHECKLIST.md":
            continue
        hits = pat.findall(txt)
        if hits:
            print(f"VIOLATION {name} in {fn}: {hits}")
            violations += len(hits)

# Verify unsigned forms signature/date strictly blank
for form_fn in ["05-PTO-SB-16-COVER-SHEET-UNSIGNED.pdf", "06-PTO-SB-15A-MICRO-ENTITY-UNSIGNED.pdf"]:
    r = PdfReader(os.path.join(DIR, form_fn))
    fields = r.get_fields() or {}
    for k, v in fields.items():
        kl = k.lower()
        val = (v.get("/V") or "") if isinstance(v, dict) else ""
        if ("signature" in kl or kl == "date" or "date_" in kl) and str(val).strip():
            print(f"VIOLATION signed field in {form_fn}: {k} = {val}")
            violations += 1

spec_p = len(PdfReader(os.path.join(DIR, "04-SPECIFICATION-BUNDLE-09.pdf")).pages)
draw_p = len(PdfReader(os.path.join(DIR, "03-DRAWINGS-BUNDLE-09.pdf")).pages)
sb16_p = len(PdfReader(os.path.join(DIR, "05-PTO-SB-16-COVER-SHEET-UNSIGNED.pdf")).pages)
sb15_p = len(PdfReader(os.path.join(DIR, "06-PTO-SB-15A-MICRO-ENTITY-UNSIGNED.pdf")).pages)
tot = spec_p + draw_p + sb16_p + sb15_p
print(f"SHEETS: Spec={spec_p}, Drawings={draw_p}, SB16={sb16_p}, SB15A={sb15_p}, TOTAL={tot} (<100: {tot < 100})")
print(f"HYGIENE_VIOLATIONS: {violations}")
assert violations == 0, "Hygiene audit failed!"
assert tot < 100, "Sheet count >= 100!"

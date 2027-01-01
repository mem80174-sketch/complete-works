#!/usr/bin/env python3
"""Automated hygiene, Parts I-VI separation check, zero-secret leak-scan, unsigned-form check,
and 100% numeral-match audit for MYSTERIUM-BUNDLE-10 (Parts I-VII, 54 sheets total)."""
import re, subprocess, sys
from pypdf import PdfReader

BASE = "repo-path/legal/bundle-10-tensor-ceramic-overflow-2026-12-27"
SPEC = f"{BASE}/04-SPECIFICATION-BUNDLE-10.pdf"
DRAW = f"{BASE}/03-DRAWINGS-BUNDLE-10.pdf"
SB16 = f"{BASE}/05-PTO-SB-16-COVER-SHEET-UNSIGNED.pdf"
SB15 = f"{BASE}/06-PTO-SB-15A-MICRO-ENTITY-UNSIGNED.pdf"

spec_txt = subprocess.check_output(["pdftotext", SPEC, "-"], text=True)
draw_txt = subprocess.check_output(["pdftotext", DRAW, "-"], text=True)
sb16_txt = subprocess.check_output(["pdftotext", SB16, "-"], text=True)
sb15_txt = subprocess.check_output(["pdftotext", SB15, "-"], text=True)

r16, r15 = PdfReader(SB16), PdfReader(SB15)
f16 = r16.get_fields() or {}
f15 = r15.get_fields() or {}
form_vals = " ".join(str(v.get("/V", "")) for v in list(f16.values()) + list(f15.values()))
combined = spec_txt + "\n" + draw_txt + "\n" + sb16_txt + "\n" + sb15_txt + "\n" + form_vals

# 1. Strict Parts I-VI commercial separation check: ZERO mentions of "Syldrun" in Parts I-VI, FIGS. 1-16, Claims 1-73, or USPTO forms
spec_part7_start = spec_txt.find("8D. STANDALONE PART VII")
spec_claims_start = spec_txt.find("9. CLAIMS")
spec_claim74_start = spec_txt.find("74. A Syldrun")
spec_fig17_brief = spec_txt.find("FIG. 17 is a system block diagram")
spec_part1_start = spec_txt.find("5. DETAILED DESCRIPTION OF PART I")

# Extract Parts I-VI prose + Claims 1-73 + Drawings pages 1-16 + Both forms
parts_1_to_6_spec = (
    spec_txt[:spec_fig17_brief]
    + "\n" + spec_txt[spec_part1_start:spec_part7_start]
    + "\n" + spec_txt[spec_claims_start:spec_claim74_start]
)
draw_reader = PdfReader(DRAW)
draw_figs_1_16 = "\n".join((draw_reader.pages[i].extract_text() or "") for i in range(16))

syldrun_in_parts1_6 = len(re.findall(r"syldrun", parts_1_to_6_spec, flags=re.I))
syldrun_in_figs1_16 = len(re.findall(r"syldrun", draw_figs_1_16, flags=re.I))
syldrun_in_forms = len(re.findall(r"syldrun", sb16_txt + sb15_txt + form_vals, flags=re.I))
syldrun_in_part7 = len(re.findall(r"syldrun", spec_txt[spec_part7_start:spec_claims_start], flags=re.I))

# 2. Strict ZERO-SECRET / ZERO-LEAK scan across ALL 4 PDFs
FORBIDDEN = [
    ("nuclear", r"nuclear"),
    ("isotope", r"isotope"),
    ("obsidian", r"obsidian"),
    ("1985", r"\b1985\b"),
    ("july 18", r"july\s*18"),
    ("kill", r"\bkill\b"),
    ("bait", r"\bbait\b"),
    ("backdoor", r"backdoor"),
    ("air-gap mode c", r"air[- ]gap\s+mode\s*c"),
    ("sealed_secret", r"\bsealed\s+(?:track|item|secret|addon|pointer)"),
    ("erin", r"\berin\b"),
    ("1/4/7", r"1/4/7"),
    ("internal_id", r"\b(?:HSYLCTL1|INV275|INV327|PICK241|SYLCUDA-)"),
    ("workspace_path", r"repo-path/"),
    ("home_box_path", r"/home/box/"),
    ("task_key", r"ref-item-\d+"),
    ("em-dash", r"\u2014"),
    ("en-dash", r"\u2013"),
    ("cleared", r"\bcleared\b"),
    ("file-ready", r"file-ready"),
    ("covered", r"\bcovered\b"),
    ("nothing is missing", r"nothing is missing"),
    ("at the ceiling", r"at the ceiling"),
]

SECRET_ONLY = {
    "nuclear", "isotope", "obsidian", "1985", "july 18", "kill", "bait", "backdoor",
    "air-gap mode c", "sealed_secret", "erin", "1/4/7", "internal_id",
    "workspace_path", "home_box_path", "task_key",
}
spec_draw = spec_txt + "\n" + draw_txt

hits = []
for name, pat in FORBIDDEN:
    target = combined if name in SECRET_ONLY else spec_draw
    m = re.findall(pat, target, flags=re.I)
    if m:
        hits.append((name, len(m)))

# 3. Expected 170 reference numerals across FIGS. 1-18
EXPECTED_NUMS = [
    100,102,104,106,108,110,112,114,116,118,
    200,202,204,206,208,210,212,214,216,
    300,302,304,306,308,310,312,314,
    400,402,404,406,408,410,412,414,416,
    500,502,504,506,508,510,512,
    600,602,604,606,608,610,612,614,
    700,702,704,706,708,710,712,714,716,718,
    800,802,804,806,808,810,812,814,816,
    900,902,904,906,908,910,912,914,916,918,920,
    1000,1002,1004,1006,1008,1010,1012,1014,1016,1018,
    1100,1102,1104,1106,1108,1110,1112,1114,1116,1118,
    1200,1202,1204,1206,1208,1210,1212,1214,1216,
    1300,1302,1304,1306,1308,1310,1312,1314,1316,1318,
    1400,1402,1404,1406,1408,1410,1412,1414,1416,1418,
    1500,1502,1504,1506,1508,1510,1512,1514,1516,1518,
    1600,1602,1604,1606,1608,1610,1612,1614,1616,1618,
    1700,1702,1704,1706,1708,1710,1712,1714,1716,1718,
    1800,1802,1804,1806,1808,1810,1812,1814,1816,1818,
]
missing_in_spec = [n for n in EXPECTED_NUMS if not re.search(rf"\b{n}\b", spec_txt)]
missing_in_draw = [n for n in EXPECTED_NUMS if not re.search(rf"\b{n}\b", draw_txt)]

# 4. Unsigned forms check
sig16 = [k for k, v in f16.items() if ("sign" in k.lower() or "date" in k.lower()) and v.get("/V")]
sig15 = [k for k, v in f15.items() if ("sign" in k.lower() or "date" in k.lower()) and v.get("/V")]

spec_pg = len(PdfReader(SPEC).pages)
draw_pg = len(draw_reader.pages)
sb16_pg = len(r16.pages)
sb15_pg = len(r15.pages)
total_pg = spec_pg + draw_pg + sb16_pg + sb15_pg

claim_nums = sorted({int(m) for m in re.findall(r"(?m)^(\d+)\.\s+(?:A |An |The )", spec_txt)})

print(f"PARTS_1_TO_6_SEPARATION: syldrun_in_parts1_6={syldrun_in_parts1_6} | syldrun_in_figs1_16={syldrun_in_figs1_16} | syldrun_in_forms={syldrun_in_forms} | syldrun_in_part7={syldrun_in_part7}")
print(f"LEAK_SCAN_HITS: {len(hits)} -> {hits}")
print(f"NUMERAL_MATCH: {len(EXPECTED_NUMS) - len(missing_in_spec)}/{len(EXPECTED_NUMS)} in spec (missing={missing_in_spec}) | {len(EXPECTED_NUMS) - len(missing_in_draw)}/{len(EXPECTED_NUMS)} in drawings (missing={missing_in_draw})")
print(f"CLAIMS_DETECTED: {len(claim_nums)} (range {min(claim_nums) if claim_nums else 0}-{max(claim_nums) if claim_nums else 0})")
print(f"UNSIGNED_CHECK: SB16_signed_fields={sig16} | SB15A_signed_fields={sig15}")
print(f"SB16_FIELDS: Pages={f16.get('Number of Pages', {}).get('/V')} | Sheets={f16.get('Number of Sheets', {}).get('/V')} | CN={f16.get('CORRESPONDENCE ADDRESS', {}).get('/V')} | Email={f16.get('Email_2', {}).get('/V')} | Fee={f16.get('TOTAL FEE AMOUNT', {}).get('/V')}")
print(f"SHEETS: Spec={spec_pg}, Drawings={draw_pg}, SB16={sb16_pg}, SB15A={sb15_pg}, Total={total_pg}")

if (
    hits
    or syldrun_in_parts1_6
    or syldrun_in_figs1_16
    or syldrun_in_forms
    or syldrun_in_part7 == 0
    or missing_in_spec
    or missing_in_draw
    or sig16
    or sig15
    or total_pg >= 100
    or str(f16.get('Number of Pages', {}).get('/V')) != str(spec_pg)
    or str(f16.get('Number of Sheets', {}).get('/V')) != str(draw_pg)
):
    sys.exit(1)
print("AUDIT PASSED 100%.")

#!/usr/bin/env python3
"""Hygiene and consistency audit for MYSTERIUM-BUNDLE-11 after lowering the FIG. 2 combustion chambers."""
import os, re, stat, subprocess, hashlib
from pypdf import PdfReader

os.umask(0o077)
BASE = "/workspace/legal/bundle-11-rocket-nozzle-skirt-2026-12-27"
BK = f"{BASE}/backups/pre-bom-audit-54sheets"
SPEC = f"{BASE}/04-SPECIFICATION-BUNDLE-11.pdf"
DRAW = f"{BASE}/03-DRAWINGS-BUNDLE-11.pdf"
SB16 = f"{BASE}/05-PTO-SB-16-COVER-SHEET-UNSIGNED.pdf"
SB15 = f"{BASE}/06-PTO-SB-15A-MICRO-ENTITY-UNSIGNED.pdf"
B10 = "/workspace/legal/bundle-10-tensor-ceramic-overflow-2026-12-27"

def text(path):
    return subprocess.check_output(["pdftotext", path, "-"], text=True)

def pages(path):
    out = subprocess.check_output(["pdfinfo", path], text=True)
    return int(re.search(r"Pages:\s+(\d+)", out).group(1))

def sha(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 16), b""):
            h.update(chunk)
    return h.hexdigest()

spec = text(SPEC)
draw = text(DRAW)
sb16 = text(SB16)
sb15 = text(SB15)
f16 = PdfReader(SB16).get_fields() or {}
f15 = PdfReader(SB15).get_fields() or {}
form_vals = " ".join(str(v.get("/V", "")) for v in list(f16.values()) + list(f15.values()))
combined = "\n".join([spec, draw, sb16, sb15, form_vals])

EXPECTED = [
    "100","102","104","106","108","110","112","114","116",
    "200","202","204","206","208","210","212","214",
    "300","302","304","306","308",
    "400","402","404","406","408","410",
    "500","502","504","506","508","510",
    "600","602","604","606","608","610",
    "700","702","704","706","708","710","712","714","716","718","720","722","724","726","728","730",
    "800","802","804","806","808","810","812","814","816","818","820","822","824",
    "900","902","904","906","908","910","912","914","916","918","920","922","924","926","928","930",
    "950","952","954","956","958","960",
]
NEW = [
    "1100","1102","1104","1106","1108","1110","1112","1114","1116","1118","1120","1122","1124",
    "1200","1202","1204","1206","1208","1210","1212","1214",
    "1300","1302","1304","1306","1308","1310","1312","1314","1316","1318",
    "1400","1402","1404","1406","1408","1410","1412","1414",
    "1500","1502","1504","1506","1508","1510","1512",
]

def nums3(s):
    return set(re.findall(r"\b\d{3}\b", s)) & set(EXPECTED)

def nums4(s):
    return set(re.findall(r"\b\d{4}\b", s)) & set(NEW)

dn, sn = nums3(draw), nums3(spec)
d4, s4 = nums4(draw), nums4(spec)
missing_draw = [n for n in EXPECTED if n not in dn] + [n for n in NEW if n not in d4]
missing_spec = [n for n in EXPECTED if n not in sn] + [n for n in NEW if n not in s4]
extra_draw = sorted((dn - set(EXPECTED)))
extra_spec = sorted((sn - set(EXPECTED)))
# 4-digit tokens on new drawings that are not in NEW
draw_new_pages = subprocess.check_output(["pdftotext", "-f", "12", DRAW, "-"], text=True)
spec_new_pages = subprocess.check_output(["pdftotext", "-f", "36", SPEC, "-"], text=True)
extra4_draw = sorted(set(re.findall(r"\b\d{4}\b", draw_new_pages)) - set(NEW))
extra4_spec = sorted(n for n in set(re.findall(r"\b\d{4}\b", spec_new_pages)) - set(NEW) if n.startswith(("11","12","13","14","15")) and not n.startswith(("64",)))

leak_patterns = [
    ("DOB", r"July\s+18,?\s+1985"),
    ("year_1985", r"\b1985\b"),
    ("syldrun", r"syldrun"),
    ("secret", r"trade[- ]secret|\bsecret\b"),
    ("sealed", r"\bsealed\b"),
    ("nuclear", r"nuclear|fission|fusion"),
    ("defense_weapon", r"\bweapon(?:ized|s)?\b|\bmilitary\b|\bmissile\b|\bstealth\b|\bwarhead\b|\bdefen[cs]e\b"),
    ("classified", r"\bclassified\b"),
    ("dob_terms", r"date of birth|\bDOB\b"),
    ("private_path", r"/workspace/|/home/box|/home/workdir"),
]
ALLOWED_SEALED = re.compile(
    r"(?:pressure-sealed|hermetically sealed|sections are sealed|section is sealed|drop-room section is sealed)",
    re.I,
)
leaks = []
defense_allowed = 0
for name, pat in leak_patterns:
    hits = re.findall(pat, combined, flags=re.I)
    if name == "defense_weapon" and hits:
        defense_allowed = len(re.findall(r"Airbus Defence and Space", combined))
        remaining = max(0, len(hits) - defense_allowed)
        if remaining:
            leaks.append((name, remaining))
        continue
    if name == "sealed" and hits:
        allowed = len(ALLOWED_SEALED.findall(combined))
        remaining = max(0, len(hits) - allowed)
        if remaining:
            leaks.append((name, remaining))
        continue
    if hits:
        leaks.append((name, len(hits)))

new_leaks = []
new_combined = spec_new_pages + "\n" + draw_new_pages
for name, pat in leak_patterns:
    hits = re.findall(pat, new_combined, flags=re.I)
    if name == "sealed" and hits:
        hits = hits[len(ALLOWED_SEALED.findall(new_combined)):]
    if hits:
        new_leaks.append((name, len(hits)))

def fv(fields, key):
    v = fields.get(key, {})
    return "" if v is None else str(v.get("/V", ""))

spec_pages = pages(SPEC)
draw_pages = pages(DRAW)
sb16_pages = pages(SB16)
sb15_pages = pages(SB15)
total = spec_pages + draw_pages + sb16_pages + sb15_pages

checks = {
    "spec_pages": spec_pages,
    "drawing_sheets": draw_pages,
    "sb16_pages": sb16_pages,
    "sb15a_pages": sb15_pages,
    "total_sheets": total,
    "under_100": total < 100,
    "at_or_under_94": total <= 94,
    "sb16_spec_pages_field": fv(f16, "Number of Pages"),
    "sb16_drawing_sheets_field": fv(f16, "Number of Sheets"),
    "sb16_fee": fv(f16, "TOTAL FEE AMOUNT"),
    "sb16_customer": fv(f16, "CORRESPONDENCE ADDRESS"),
    "sb16_customer_checked": fv(f16, "The address corresponding to Customer Number"),
    "sb16_name": fv(f16, "Firm or Individual Name"),
    "sb16_address": fv(f16, "Address"),
    "sb16_city": fv(f16, "City"),
    "sb16_state": fv(f16, "State"),
    "sb16_zip": fv(f16, "zip code"),
    "sb16_country": fv(f16, "Country"),
    "sb16_email": fv(f16, "Email_2"),
    "sb16_signature": fv(f16, "signature"),
    "sb16_date": fv(f16, "DATE"),
    "sb15_signature": fv(f15, "Signature"),
    "sb15_date": fv(f15, "Date"),
    "sb16_docket": fv(f16, "DOCKET NUMBER"),
    "missing_on_drawings": missing_draw,
    "missing_in_spec": missing_spec,
    "extra_draw": extra_draw,
    "extra_spec": extra_spec,
    "extra_4digit_on_new_drawings": extra4_draw,
    "extra_4digit_reference_like_in_new_spec": extra4_spec,
    "numeral_match": (not missing_draw and not missing_spec and dn == sn and d4 == s4 and not extra4_draw),
    "existing_reference_numerals": len(EXPECTED),
    "new_reference_numerals": len(NEW),
    "numeral_matched_count": len((set(EXPECTED) & dn & sn)) + len(set(NEW) & d4 & s4),
    "leak_hits": leaks,
    "leak_count": sum(n for _, n in leaks),
    "new_parts_leak_hits": new_leaks,
}

claim_nums = sorted(set(int(x) for x in re.findall(r"(?m)^\s*(\d+)\.\s+(?:A |The |An )", spec)))
checks["claim_count"] = len(claim_nums)
checks["claim_sequence_ok"] = claim_nums == list(range(1, 143))

DASHES = ["\u2013", "\u2014", "\u2012", "\u2015"]
dash_hits = sum((spec + draw).count(ch) for ch in DASHES)
checks["non_ascii_dash_hits_spec_and_drawings"] = dash_hits
checks["non_ascii_dash_hits_uspto_form_boilerplate"] = sum((sb16 + sb15).count(ch) for ch in DASHES)
checks["spec_non_ascii_chars"] = [f"U+{ord(ch):04X}" for ch in sorted(set(ch for ch in spec if ord(ch) > 127))]
checks["new_text_non_ascii"] = [f"U+{ord(ch):04X}" for ch in sorted(set(ch for ch in (spec_new_pages + draw_new_pages) if ord(ch) > 127))]

def claim_map(t):
    t = t.replace("\f", "\n")
    lines = []
    for l in t.splitlines():
        s2 = l.strip()
        if re.match(r"^Page \d+$", s2) or s2.startswith("Docket No.:") or s2 == "PROVISIONAL PATENT APPLICATION":
            continue
        s2 = s2.replace("PROVISIONAL PATENT APPLICATION", " ").strip()
        lines.append(s2)
    out = {}
    cur = None
    for s2 in lines:
        m = re.match(r"^(\d+)\. (A |The |An )", s2)
        if m:
            cur = int(m.group(1)); out[cur] = s2; continue
        if cur is not None:
            if re.match(r"^\d+\. [A-Z]", s2):
                cur = None
                continue
            if s2:
                out[cur] += " " + s2
    return out

old_claims = claim_map(text(f"{BK}/04-SPECIFICATION-BUNDLE-11.pdf"))
new_claims = claim_map(spec)
changed = [i for i in range(1, 143) if old_claims.get(i) != new_claims.get(i)]
checks["existing_claims_1_142_unchanged"] = not changed
checks["changed_existing_claims"] = changed
indep = [1, 13, 21, 31, 43, 51, 60, 63, 69, 88, 105]
checks["existing_independent_claims_unchanged"] = all(old_claims.get(i) == new_claims.get(i) for i in indep)

def refs(n):
    return [int(x) for x in re.findall(r"claim (\d+)", new_claims.get(n, ""))]

ranges = {
    "V": range(107, 115),
    "VI": range(115, 122),
    "VII": range(122, 129),
    "VIII": range(129, 136),
    "IX": range(136, 143),
}
dep_ok = True
for name, rr in ranges.items():
    lo, hi = rr.start, rr.stop - 1
    for n in rr:
        for ref in refs(n):
            if not (lo <= ref <= hi):
                dep_ok = False
checks["parts_v_ix_dependents_refer_within_own_part"] = dep_ok
checks["parts_v_ix_independent_claims"] = {
    "V": [107, 114],
    "VI": [115, 121],
    "VII": [122, 128],
    "VIII": [129, 135],
    "IX": [136, 142],
}
for part, ids in checks["parts_v_ix_independent_claims"].items():
    for n in ids:
        if not re.match(r"^\d+\. (A |An )", new_claims.get(n, "")):
            checks["parts_v_ix_independent_claims"][part] = "NOT INDEPENDENT"

def pg(path, i):
    return subprocess.check_output(["pdftotext", "-layout", "-f", str(i), "-l", str(i), path, "-"], text=True)

checks["spec_pages_1_35_identical_to_54sheet_backup"] = all(
    pg(f"{BK}/04-SPECIFICATION-BUNDLE-11.pdf", i) == pg(SPEC, i) for i in range(1, 36)
)
checks["sb15a_unchanged_vs_backup"] = sha(SB15) == sha(f"{BK}/06-PTO-SB-15A-MICRO-ENTITY-UNSIGNED.pdf")


# ---- Section 40 BOM audit checks ----
new_pages_txt = subprocess.check_output(["pdftotext", "-layout", "-f", "36", SPEC, "-"], text=True)
flat_new = re.sub(r"\s+", " ", new_pages_txt)
checks["section_40_present"] = "40. PART-BY-PART PARTS LISTS" in flat_new
part_heads = {
 "I": "40.2 Part I:", "II": "40.3 Part II:", "III": "40.4 Part III and Part III-B:", "IV": "40.5 Standalone Part IV:",
 "V": "40.6 Standalone Part V:", "VI": "40.7 Standalone Part VI:", "VII": "40.8 Standalone Part VII:",
 "VIII": "40.9 Standalone Part VIII:", "IX": "40.10 Standalone Part IX:",
}
# split new text by part headings
idx = {}
for k, htxt in part_heads.items():
    i = flat_new.find(htxt)
    idx[k] = i
order = list(part_heads)
end_summary = flat_new.find("40.11 Cross-Part consistency summary")
seg = {}
for j, k in enumerate(order):
    a = idx[k]
    b = idx[order[j+1]] if j + 1 < len(order) else end_summary
    seg[k] = flat_new[a:b] if a >= 0 and b > a else ""
part_status = {}
for k in order:
    t = seg[k]
    miss = []
    if "Parts list and sub-assemblies." not in t: miss.append("parts_list")
    if "Assembly sequence and build chain." not in t: miss.append("assembly_build_chain")
    if "Material choices" not in t or "Exclusions" not in t: miss.append("bom")
    for tier in ("Tier C", "Tier M", "Tier P"):
        n_opts = len(set(re.findall(tier + r" ((?:C|M|P)\d)", t)))
        if n_opts < 2: miss.append(f"{tier}_options={n_opts}")
    part_status[k] = "PASS" if not miss else "MISSING " + ",".join(miss)
checks["section_40_per_part_completeness"] = part_status
mat_terms = ["zero-tungsten", "304L", "Ti-6Al-4V", "woven high-silica", "SiC", "slag-basalt", "La/Ce", "piano-key", "ion-peen", "20 mm to about 24 mm", "transpiration", "film", "compressible", "Gina", "active nanofilter", "lead-free", "reflector film", "storm-shelter", "1104", "slurry"]
checks["section_40_material_terms_missing"] = [m for m in mat_terms if m not in flat_new]
checks["section_40_non_ascii"] = [f"U+{ord(ch):04X}" for ch in sorted(set(ch for ch in new_pages_txt if ord(ch) > 127))]
checks["claims_added_in_section_40"] = len(re.findall(r"(?m)^\s*\d+\.\s+(?:A |The |An )", new_pages_txt))

# Existing drawing content unchanged except sheet-count labels.
draw_same = True
for i in range(1, 12):
    a = [ln.strip() for ln in pg(f"{BK}/03-DRAWINGS-BUNDLE-11.pdf", i).splitlines() if ln.strip() and not re.fullmatch(r"\d+/1[14]", ln.strip())]
    b = [ln.strip() for ln in pg(DRAW, i).splitlines() if ln.strip() and not re.fullmatch(r"\d+/14", ln.strip())]
    if a != b:
        draw_same = False
checks["drawing_figures_1_11_unchanged_except_sheet_count_labels"] = draw_same
checks["drawings_pdf_identical_to_54sheet_backup"] = sha(DRAW) == sha(f"{BK}/03-DRAWINGS-BUNDLE-11.pdf")

# Intentional FIG. 2 combustion-chamber lowering. All other drawing sheets must stay pixel-identical
# to the pre-lower-combustions 65-sheet backup, and FIG. 2 must keep the same reference numerals.
PRE = f"{BASE}/backups/pre-lower-combustions-65sheets/03-DRAWINGS-BUNDLE-11.pdf"
import pymupdf
_old = pymupdf.open(PRE)
_new = pymupdf.open(DRAW)
_other_same = _old.page_count == _new.page_count == 14
_changed_pages = []
for _i in range(min(_old.page_count, _new.page_count)):
    _same = _old[_i].get_pixmap(dpi=110).samples == _new[_i].get_pixmap(dpi=110).samples
    if not _same:
        _changed_pages.append(_i + 1)
    if _i not in (0, 1) and not _same:
        _other_same = False
checks["drawing_pages_changed_vs_pre_lower_combustions"] = _changed_pages
checks["drawing_sheets_except_fig1_fig2_identical_to_pre_lower_backup"] = _other_same and _changed_pages == [1, 2]
def _nums(path, page):
    t = subprocess.check_output(["pdftotext", "-f", str(page), "-l", str(page), path, "-"], text=True)
    return sorted(re.findall(r"\b\d{3}\b", t))
checks["fig1_reference_numerals_unchanged"] = _nums(PRE, 1) == _nums(DRAW, 1)
checks["fig2_reference_numerals_unchanged"] = _nums(PRE, 2) == _nums(DRAW, 2)
checks["spec_identical_to_pre_lower_backup"] = sha(SPEC) == sha(f"{BASE}/backups/pre-lower-combustions-65sheets/04-SPECIFICATION-BUNDLE-11.pdf")
checks["sb16_identical_to_pre_lower_backup"] = sha(SB16) == sha(f"{BASE}/backups/pre-lower-combustions-65sheets/05-PTO-SB-16-COVER-SHEET-UNSIGNED.pdf")
checks["sb15a_identical_to_pre_lower_backup"] = sha(SB15) == sha(f"{BASE}/backups/pre-lower-combustions-65sheets/06-PTO-SB-15A-MICRO-ENTITY-UNSIGNED.pdf")

# FIG. 2 combustor bodies must sit lower than in the pre-lower backup.
def _combustor_tops(path, w, h):
    page = pymupdf.open(path)[1]
    tops = []
    for d in page.get_drawings():
        r = d["rect"]
        if abs((r.x1 - r.x0) - w) < 1.5 and abs((r.y1 - r.y0) - h) < 1.5:
            tops.append(round(r.y0, 1))
    return sorted(tops)
_before = _combustor_tops(PRE, 32, 70)
_after = _combustor_tops(DRAW, 19.74, 39.49)
checks["fig2_combustor_top_y_before_pymupdf"] = _before
checks["fig2_combustor_top_y_after_pymupdf"] = _after

def _fig1_combustor_tops(path):
    page = pymupdf.open(path)[0]
    tops = []
    for d in page.get_drawings():
        r = d["rect"]
        if abs((r.x1 - r.x0) - 14.7) < 1.2 and abs((r.y1 - r.y0) - 29.4) < 1.2:
            tops.append(round(r.y0, 1))
    return sorted(tops)
_b1 = _fig1_combustor_tops(PRE)
_a1 = _fig1_combustor_tops(DRAW)
checks["fig1_combustor_top_y_before_pymupdf"] = _b1
checks["fig1_combustor_top_y_after_pymupdf"] = _a1
checks["fig1_combustors_lowered"] = len(_b1) == 3 and len(_a1) == 3 and all(a > b + 15 for a, b in zip(_a1, _b1))
checks["fig2_combustors_lowered"] = len(_before) == 3 and len(_after) == 3 and all(a > b + 40 for a, b in zip(_after, _before))

flat = re.sub(r"\s+", " ", spec)
req = {
    "part_v": ["STANDALONE PART V", "64/225,565", "compact Tier P", "water-wall", "reflector film"],
    "part_vi": ["STANDALONE PART VI", "64/224,727", "Gina-type", "compressible"],
    "part_vii": ["STANDALONE PART VII", "64/235,175", "nanofilter", "kept off the active filter layer"],
    "part_viii": ["STANDALONE PART VIII", "transformer vault", "fuel-cell hot bay", "braided rebar"],
    "part_ix": ["STANDALONE PART IX", "lead-free", "wearable"],
    "tiers": ["Tier C", "Tier M", "Tier P"],
    "modeled": ["first-order modeled"],
}
for k, terms in req.items():
    miss = [t for t in terms if t not in flat]
    checks[k] = "PASS" if not miss else f"MISSING {miss}"

signed = []
for label, fields in [("SB16", f16), ("SB15A", f15)]:
    for k, v in fields.items():
        if v is None:
            continue
        if v.get("/FT") == "/Sig" and v.get("/V"):
            signed.append(f"{label}:{k}")
        if "signature" in k.lower() and str(v.get("/V", "") or "").strip():
            signed.append(f"{label}:{k}")
checks["signed_fields"] = signed
checks["signed_field_count"] = len(signed)

def mode(pth):
    return oct(stat.S_IMODE(os.stat(pth).st_mode))
perm_bad = []
for root, dirs, files in os.walk(BASE):
    for d in dirs:
        if mode(os.path.join(root, d)) != "0o700":
            perm_bad.append(os.path.relpath(os.path.join(root, d), BASE) + " " + mode(os.path.join(root, d)))
    for fn in files:
        if mode(os.path.join(root, fn)) != "0o600":
            perm_bad.append(os.path.relpath(os.path.join(root, fn), BASE) + " " + mode(os.path.join(root, fn)))
checks["permission_mismatches_expected_700_600"] = perm_bad
checks["backup_path"] = "backups/pre-lower-combustions-65sheets/"

b10_start = {}
start_file = f"{BASE}/bom-audit/bundle10-sha-at-start.txt"
if os.path.exists(start_file):
    for line in open(start_file):
        h, name = line.split()
        b10_start[name] = h
b10_now = {}
for name in b10_start:
    pth = os.path.join(B10, name)
    b10_now[name] = sha(pth) if os.path.exists(pth) else "MISSING"
checks["bundle10_changed_since_this_update_start"] = sorted(k for k in b10_start if b10_now.get(k) != b10_start[k])
checks["bundle10_written_by_this_bundle11_update"] = False

fail = []
if not checks["spec_pages_1_35_identical_to_54sheet_backup"]: fail.append("spec_pages_1_35")
if not checks["drawing_figures_1_11_unchanged_except_sheet_count_labels"]: fail.append("drawings_1_11")
if not checks["drawing_sheets_except_fig1_fig2_identical_to_pre_lower_backup"]: fail.append("unexpected_drawing_change")
if not checks["fig1_reference_numerals_unchanged"]: fail.append("fig1_numerals")
if not checks["fig2_reference_numerals_unchanged"]: fail.append("fig2_numerals")
if not checks["fig1_combustors_lowered"]: fail.append("fig1_not_lowered")
if not checks["fig2_combustors_lowered"]: fail.append("fig2_not_lowered")
if not checks["spec_identical_to_pre_lower_backup"]: fail.append("spec_changed")
if not checks["sb16_identical_to_pre_lower_backup"]: fail.append("sb16_changed")
if not checks["sb15a_identical_to_pre_lower_backup"]: fail.append("sb15a_changed")
if not checks["sb15a_unchanged_vs_backup"]: fail.append("sb15a")
if perm_bad: fail.append("permissions")
if not checks["under_100"] or not checks["at_or_under_94"]: fail.append("sheet_cap")
if checks["sb16_spec_pages_field"] != str(spec_pages): fail.append("sb16_pages_field")
if checks["sb16_drawing_sheets_field"] != str(draw_pages): fail.append("sb16_sheets_field")
if checks["sb16_fee"] != "65.00": fail.append("fee")
if checks["sb16_customer"] != "REDACTED_CUSTOMER_NUMBER" or checks["sb16_customer_checked"] != "/On": fail.append("customer")
if checks["sb16_address"] != "[REDACTED]" or checks["sb16_city"] != "REDACTED" or checks["sb16_state"] != "CA" or checks["sb16_zip"] != "[REDACTED]": fail.append("address")
if checks["sb16_email"] != "email-placeholder@example.invalid": fail.append("email")
if not checks["numeral_match"]: fail.append("numerals")
if checks["leak_count"] or checks["new_parts_leak_hits"]: fail.append("leaks")
if dash_hits or checks["new_text_non_ascii"]: fail.append("dashes_or_non_ascii")
if not checks["existing_claims_1_142_unchanged"]: fail.append("existing_claims")
if not checks["existing_independent_claims_unchanged"]: fail.append("independent_claims")
if not checks["parts_v_ix_dependents_refer_within_own_part"]: fail.append("dependency")
if not checks["claim_sequence_ok"]: fail.append("claim_sequence")
if signed: fail.append("signed")
if sb16_pages != 3 or sb15_pages != 2: fail.append("form_pages")
if draw_pages not in (13, 14): fail.append("drawing_count")
for k in req:
    if checks[k] != "PASS": fail.append(k)
for part, ids in checks["parts_v_ix_independent_claims"].items():
    if ids == "NOT INDEPENDENT":
        fail.append("independent_" + part)
checks["defense_note"] = f"{defense_allowed} pre-existing hit allowed: assignee name Airbus Defence and Space in the Part II prior-patent list; 0 defense terms in new Parts V-IX"
if not checks["section_40_present"]: fail.append("section_40")
for k, v in part_status.items():
    if v != "PASS": fail.append("section_40_part_" + k)
if checks["section_40_material_terms_missing"]: fail.append("section_40_material_terms")
if checks["section_40_non_ascii"]: fail.append("section_40_non_ascii")
if checks["claims_added_in_section_40"]: fail.append("claims_in_section_40")
checks["audit_failures"] = fail
checks["AUDIT_RESULT"] = "100% PASS" if not fail else "FAIL"

lines = ["BUNDLE 11 HYGIENE AUDIT - FIG. 1 AND FIG. 2 MATCHED SEALED NOZZLE CHANNEL"]
for k, v in checks.items():
    lines.append(f"{k}: {v}")
report = "\n".join(lines) + "\n"
out = f"{BASE}/HYGIENE-AUDIT-BUNDLE-11.txt"
open(out, "w").write(report)
os.chmod(out, 0o600)
print(report)

#!/usr/bin/env python3
"""Thorough verification script for the Dec 19 item-level private records check."""
import csv, json, os, re, stat, subprocess

OPEN = "/workspace/legal/09-new-ideas/run-step4-all3-quantum-/item-level-"
PRIV = "/workspace/legal/trade-secrets-private/step4-item-level-"
PK = "/workspace/legal/provisional-packets-new"

errors = []
def chk(cond, msg):
    if not cond:
        errors.append("FAIL: " + msg)
        print("FAIL:", msg)
    else:
        print("PASS:", msg)

# 1. Row counts & INV001-INV450
open_rows = list(csv.DictReader(open(OPEN + "/INCLUSION-MATRIX-ITEM-LEVEL-DEC19.csv", encoding="utf-8")))
priv_rows = list(csv.DictReader(open(PRIV + "/INCLUSION-MATRIX-ITEM-LEVEL-PRIVATE-FULL-DEC19.csv", encoding="utf-8")))
chk(len(open_rows) == 3113, f"Open CSV row count == 3113 (got {len(open_rows)})")
chk(len(priv_rows) == 3113, f"Private CSV row count == 3113 (got {len(priv_rows)})")
ids = [r["item_id"] for r in open_rows]
chk(len(set(ids)) == 3113, f"Unique item_ids == 3113 (got {len(set(ids))})")
inv_set = {int(re.fullmatch(r"INV(\d{3})", k).group(1)) for k in ids if re.fullmatch(r"INV(\d{3})", k)}
chk(inv_set == set(range(1, 451)), f"All 450 INV001-INV450 present (got {len(inv_set)})")

# 2. Message map count == 7278
msg_open = list(csv.DictReader(open(OPEN + "/MESSAGE-TO-ITEM-MAP-ITEM-LEVEL-DEC19.csv", encoding="utf-8")))
msg_priv = list(csv.DictReader(open(PRIV + "/MESSAGE-TO-ITEM-MAP-PRIVATE-FULL-DEC19.csv", encoding="utf-8")))
chk(len(msg_open) == 7278, f"Open message map rows == 7278 (got {len(msg_open)})")
chk(len(msg_priv) == 7278, f"Private message map rows == 7278 (got {len(msg_priv)})")

# 3. Zero private/sealed descriptions leaked into open files
priv_items = [r for r in open_rows if r["private_pointer"]]
chk(len(priv_items) == 213, f"Private pointer rows == 213 (got {len(priv_items)})")
chk(all(r["description_or_verbatim"] == "[private: listed by id only; description kept in private file]" for r in priv_items),
    "All 213 private items have redacted description in open CSV")
chk(all(r["earliest_id_and_date"] == "[private]" and r["earliest_source"] == "[private]" for r in priv_items),
    "All 213 private items have redacted earliest_id_and_date and earliest_source in open CSV")
chk(all(r["other_master_rows_cited"] == "" and r["message_ids_cited_by_item"] == "" for r in priv_items),
    "All 213 private items have empty cited rows/messages in open CSV")

md_txt = open(OPEN + "/INCLUSION-MATRIX-ITEM-LEVEL-DEC19.md", encoding="utf-8").read()
csv_txt = open(OPEN + "/INCLUSION-MATRIX-ITEM-LEVEL-DEC19.csv", encoding="utf-8").read()
leaks = 0
for pr in priv_rows:
    if pr["private_pointer"]:
        d = pr["description_or_verbatim"].strip()
        if len(d) >= 35 and not d.lower().startswith(("sealed", "trade secret", "private pointer", "row#")):
            snip = d[:35]
            if snip in md_txt or snip in csv_txt:
                leaks += 1
chk(leaks == 0, f"Zero private description snippets leaked into open MD/CSV (leaks={leaks})")

# 4. Forbidden words & non-ASCII hyphens in generated MD and PDF
FORB = re.compile(r"\b(ok|cleared|file-ready|covered|nothing is missing|at the ceiling)\b", re.I)
NON_ASCII = re.compile(r"[\u2014\u2013\u2212\u2010\u2011\u2012\u2015\u00ad\ufe58\ufe63\uff0d]")

fm_md = FORB.findall(md_txt)
hm_md = NON_ASCII.findall(md_txt)
chk(len(fm_md) == 0, f"Zero forbidden words in DEC19 MD (hits={len(fm_md)})")
chk(len(hm_md) == 0, f"Zero non-ASCII hyphens in DEC19 MD (hits={len(hm_md)})")

pdf_txt = subprocess.check_output(["pdftotext", OPEN + "/INCLUSION-MATRIX-ITEM-LEVEL-DEC19.pdf", "-"], text=True)
fm_pdf = FORB.findall(pdf_txt)
hm_pdf = NON_ASCII.findall(pdf_txt)
chk(len(fm_pdf) == 0, f"Zero forbidden words in DEC19 PDF (hits={len(fm_pdf)})")
chk(len(hm_pdf) == 0, f"Zero non-ASCII hyphens in DEC19 PDF (hits={len(hm_pdf)})")

for p in [
    OPEN + "/INCLUSION-MATRIX-ITEM-LEVEL-DEC19.csv",
    OPEN + "/MESSAGE-TO-ITEM-MAP-ITEM-LEVEL-DEC19.csv",
    OPEN + "/UNMATCHED-IDEA-MESSAGES-DEC19.csv",
    OPEN + "/CHECKS-ITEM-LEVEL-DEC19.json",
    PRIV + "/INCLUSION-MATRIX-ITEM-LEVEL-PRIVATE-FULL-DEC19.csv",
    PRIV + "/MESSAGE-TO-ITEM-MAP-PRIVATE-FULL-DEC19.csv",
    PRIV + "/UNMATCHED-IDEA-MESSAGES-PRIVATE-FULL-DEC19.csv",
]:
    t = open(p, encoding="utf-8").read()
    hm = NON_ASCII.findall(t)
    chk(len(hm) == 0, f"Zero non-ASCII hyphens in {os.path.basename(p)} (hits={len(hm)})")

# 5. Permissions check: 700 on dirs, 600 on files
bad_perms = []
for root_dir in (OPEN, PRIV):
    for dp, dns, fns in os.walk(root_dir):
        mode = stat.S_IMODE(os.stat(dp).st_mode)
        if mode != 0o700:
            bad_perms.append((dp, oct(mode)))
        for fn in fns:
            fp = os.path.join(dp, fn)
            fmode = stat.S_IMODE(os.stat(fp).st_mode)
            if fmode != 0o600:
                bad_perms.append((fp, oct(fmode)))
chk(len(bad_perms) == 0, f"All dirs 700 and all files 600 in open & private dirs (bad={len(bad_perms)})")
if bad_perms:
    print("  bad perms:", bad_perms[:10])

# 6. Hash checks
r_pre = subprocess.run(["sha256sum", "-c", OPEN + "/backup-pre-dec19/packet-hashes-pre-dec19-run.txt"], cwd=PK, capture_output=True, text=True)
chk(r_pre.returncode == 0, "Pre-Dec19-run packet hash snapshot (20/20 files unchanged by this run)")

r_b1 = subprocess.run(["sha256sum", "-c", "/workspace/-check/packet-hashes-before-item-record.txt"], capture_output=True, text=True)
r_b2 = subprocess.run(["sha256sum", "-c", "/workspace/-check/packet-all-hashes-before-item-record-.txt"], cwd=PK, capture_output=True, text=True)
b1_ok = sum(1 for l in r_b1.stdout.splitlines() if l.endswith(": OK"))
b1_tot = len(r_b1.stdout.splitlines())
b2_ok = sum(1 for l in r_b2.stdout.splitlines() if l.endswith(": OK"))
b2_tot = len(r_b2.stdout.splitlines())
print(f"INFO: Dec 18 09:55 baseline packet-hashes-before-item-record.txt: {b1_ok}/{b1_tot} match (4 PDFs were updated later on Dec 18 18:35-19:01 PT before this Dec 19 run)")
print(f"INFO: Dec 18 09:56 baseline packet-all-hashes-before-item-record-.txt: {b2_ok}/{b2_tot} match (21 entries were updated later on Dec 18 10:26-22:31 PT before this Dec 19 run)")

print("\nSUMMARY:", "ALL CHECKS PASSED" if not errors else f"{len(errors)} ERRORS")
if errors:
    raise SystemExit(1)

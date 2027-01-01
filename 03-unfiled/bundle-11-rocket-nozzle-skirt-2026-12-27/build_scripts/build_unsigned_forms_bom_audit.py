#!/usr/bin/env python3
"""Regenerate unsigned PTO/SB/16 for MYSTERIUM-BUNDLE-11 after Section 40 BOM audit.
Source is the backed-up audited 39-sheet cover sheet. Only page/sheet counts change. Bundle 10 is not read or written."""
import os, subprocess, re
from pypdf import PdfReader, PdfWriter
from pypdf.generic import NameObject, BooleanObject

os.umask(0o077)
BASE = "/workspace/legal/bundle-11-rocket-nozzle-skirt-2026-12-27"
SRC_16 = f"{BASE}/backups/pre-bom-audit-54sheets/05-PTO-SB-16-COVER-SHEET-UNSIGNED.pdf"
OUT_16 = f"{BASE}/05-PTO-SB-16-COVER-SHEET-UNSIGNED.pdf"

def pages(path):
    out = subprocess.check_output(["pdfinfo", path], text=True)
    return int(re.search(r"Pages:\s+(\d+)", out).group(1))

spec_pages = str(pages(f"{BASE}/04-SPECIFICATION-BUNDLE-11.pdf"))
draw_sheets = str(pages(f"{BASE}/03-DRAWINGS-BUNDLE-11.pdf"))
reader = PdfReader(SRC_16)
writer = PdfWriter()
writer.append(reader)
updates = {"Number of Pages": spec_pages, "Number of Sheets": draw_sheets, "signature": "", "DATE": ""}
for pg in writer.pages:
    writer.update_page_form_field_values(pg, updates, auto_regenerate=False)
if "/AcroForm" in writer._root_object:
    writer._root_object["/AcroForm"][NameObject("/NeedAppearances")] = BooleanObject(True)
with open(OUT_16, "wb") as f:
    writer.write(f)
os.chmod(OUT_16, 0o600)
print("SB16 written; Pages=", spec_pages, "Sheets=", draw_sheets)

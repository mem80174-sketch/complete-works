#!/usr/bin/env python3
"""Generate BOTH UNSIGNED USPTO forms (PTO/SB/16 and PTO/SB/15A) for MYSTERIUM-BUNDLE-10.
Uses the verified clean templates from Bundle 07/09. Signature and Date strictly blank.
"""
import os
from pypdf import PdfReader, PdfWriter
from pypdf.generic import NameObject, BooleanObject, NumberObject, TextStringObject

os.umask(0o077)
SRC_15A = "/workspace/legal/christmas-5pillar-bundle-07-2026-12-25/05-PTO-SB-15A-UNSIGNED.pdf"
SRC_16  = "/workspace/legal/christmas-5pillar-bundle-07-2026-12-25/06-PTO-SB-16-UNSIGNED.pdf"

OUT_16  = "/workspace/legal/bundle-10-tensor-ceramic-overflow-2026-12-27/05-PTO-SB-16-COVER-SHEET-UNSIGNED.pdf"
OUT_15A = "/workspace/legal/bundle-10-tensor-ceramic-overflow-2026-12-27/06-PTO-SB-15A-MICRO-ENTITY-UNSIGNED.pdf"

TITLE = (
    "HOLDGATE TENSOR ENGINE, 3D CUBE, CERAMIC-HEX PANEL, OVERFLOW & SANDWICHED LANES, 3D CONICAL X-HUB & MORPHING EXITS, GEM-SILICON & ADAPTIVE SUBSTRATES, AND MULTI-PLANE CUDA FALLBACK, FORMAL SAFETY & DECEPTION CONTROL ARCHITECTURE"
)
DOCKET = "MYSTERIUM-BUNDLE-10"

# 1. UNSIGNED PTO/SB/15A (Gross Income Basis)
r15 = PdfReader(SRC_15A)
w15 = PdfWriter()
w15.append(r15)
f15 = r15.get_fields() or {}
updates_15 = {
    "Application Number or Control Number if applicable": "",
    "First Named Inventor": "the project",
    "Title of Invention": TITLE,
    "Name": "the project",
    "Telephone": "[REDACTED]",
    "Registration No if applicable": "",
    "Signature": "",
    "Date": "",
}
for k in f15:
    kl = k.lower()
    if "docket" in kl: updates_15[k] = DOCKET
    if "title" in kl: updates_15[k] = TITLE
    if "first named" in kl or kl == "name": updates_15[k] = "the project"
    if "sign" in kl or "date" in kl: updates_15[k] = ""

for pg in w15.pages:
    if "/Annots" in pg:
        for annot in pg["/Annots"]:
            obj = annot.get_object()
            t = str(obj.get("/T", ""))
            if "title" in t.lower():
                ff = int(obj.get("/Ff", 0))
                obj[NameObject("/Ff")] = NumberObject(ff | (1 << 12))
                obj[NameObject("/DA")] = TextStringObject("/Helv 4.5 Tf 0 g")
    w15.update_page_form_field_values(pg, updates_15, auto_regenerate=False)
if "/AcroForm" in w15._root_object:
    w15._root_object["/AcroForm"][NameObject("/NeedAppearances")] = BooleanObject(True)
with open(OUT_15A, "wb") as f:
    w15.write(f)
os.chmod(OUT_15A, 0o600)

# 2. UNSIGNED PTO/SB/16 (Provisional Application Cover Sheet)
r16 = PdfReader(SRC_16)
w16 = PdfWriter()
w16.append(r16)
updates_16 = {
    "Given Name first and middle if anyRow1": "project A.",
    "Family Name or SurnameRow1": "project",
    "Residence City and either State or Foreign CountryRow1": "California",
    "TITLE OF THE INVENTION 500 characters maxRow1": TITLE,
    "The address corresponding to Customer Number": "/On",
    "CORRESPONDENCE ADDRESS": "REDACTED_CUSTOMER_NUMBER",
    "Firm or Individual Name": "the project",
    "Address": "[REDACTED]",
    "City": "REDACTED",
    "State": "CA",
    "zip code": "[REDACTED]",
    "Country": "US",
    "Telephone_2": "[REDACTED]",
    "Email_2": "email-placeholder@example.invalid",
    "Specification eg description of the invention": "/On",
    "Number of Pages": "64",
    "Drawings": "/On",
    "Number of Sheets": "20",
    "ME": "/On",
    "TOTAL FEE AMOUNT": "65.00",
    "No": "/On",
    "TYPED OR PRINTED NAME": "the project",
    "TELEPHONE": "[REDACTED]",
    "DOCKET NUMBER": DOCKET,
}
f16 = r16.get_fields() or {}
for k in f16:
    kl = k.lower()
    if "signature" in kl or kl == "date" or "date_" in kl:
        updates_16[k] = ""

for pg in w16.pages:
    if "/Annots" in pg:
        for annot in pg["/Annots"]:
            obj = annot.get_object()
            t = str(obj.get("/T", ""))
            if "title" in t.lower():
                obj[NameObject("/DA")] = TextStringObject("/Helv 7.5 Tf 0 g")
    w16.update_page_form_field_values(pg, updates_16, auto_regenerate=False)
if "/AcroForm" in w16._root_object:
    w16._root_object["/AcroForm"][NameObject("/NeedAppearances")] = BooleanObject(True)
with open(OUT_16, "wb") as f:
    w16.write(f)
os.chmod(OUT_16, 0o600)

print(f"Generated unsigned forms: SB/16 ({len(r16.pages)} pages), SB/15A ({len(r15.pages)} pages)")

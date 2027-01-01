#!/usr/bin/env python3
from pypdf import PdfReader, PdfWriter
from pypdf.generic import NameObject, BooleanObject

SRC_15A = "/workspace/legal/christmas-5pillar-bundle-07-2026-12-25/05-PTO-SB-15A-UNSIGNED.pdf"
SRC_16  = "/workspace/legal/christmas-5pillar-bundle-07-2026-12-25/06-PTO-SB-16-UNSIGNED.pdf"

OUT_16  = "/workspace/legal/materials-shielding-bundle-09-2026-12-26/05-PTO-SB-16-COVER-SHEET-UNSIGNED.pdf"
OUT_15A = "/workspace/legal/materials-shielding-bundle-09-2026-12-26/06-PTO-SB-15A-MICRO-ENTITY-UNSIGNED.pdf"

TITLE = (
    "TUNABLE SLAG-BASALT, WOVEN HIGH-SILICA/SILICON-CARBIDE MESH, AND "
    "LANTHANIDE-DOPED NOBLE-GAS ION-PEENED STRUCTURAL, HIGH-HEAT, AND "
    "GRADED-Z RADIATION-SHIELDING CERAMIC SYSTEMS AND METHODS"
)
DOCKET = "MYSTERIUM-BUNDLE-09"

# 1. Build UNSIGNED PTO/SB/15A (Gross Income Basis)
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
    if "docket" in kl:
        updates_15[k] = DOCKET
    if "title" in kl:
        updates_15[k] = TITLE
    if "first named" in kl or kl == "name":
        updates_15[k] = "the project"
    if "sign" in kl or "date" in kl:
        updates_15[k] = ""

from pypdf.generic import NumberObject, TextStringObject
for pg in w15.pages:
    if "/Annots" in pg:
        for annot in pg["/Annots"]:
            obj = annot.get_object()
            t = str(obj.get("/T", ""))
            if "title" in t.lower():
                ff = int(obj.get("/Ff", 0))
                obj[NameObject("/Ff")] = NumberObject(ff | (1 << 12))
                obj[NameObject("/DA")] = TextStringObject("/Helv 5.5 Tf 0 g")
    w15.update_page_form_field_values(pg, updates_15, auto_regenerate=False)
if "/AcroForm" in w15._root_object:
    w15._root_object["/AcroForm"][NameObject("/NeedAppearances")] = BooleanObject(True)
with open(OUT_15A, "wb") as f:
    w15.write(f)

# 2. Build UNSIGNED PTO/SB/16 (Provisional Application Cover Sheet)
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
    "Number of Pages": "15",
    "Drawings": "/On",
    "Number of Sheets": "7",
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
    w16.update_page_form_field_values(pg, updates_16, auto_regenerate=False)
if "/AcroForm" in w16._root_object:
    w16._root_object["/AcroForm"][NameObject("/NeedAppearances")] = BooleanObject(True)
with open(OUT_16, "wb") as f:
    w16.write(f)

print("Generated unsigned forms:", OUT_16, OUT_15A)
print("SB/16 pages:", len(r16.pages), "| SB/15A pages:", len(r15.pages))

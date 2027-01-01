#!/usr/bin/env python3
from pypdf import PdfReader, PdfWriter
from pypdf.generic import NameObject, BooleanObject

SRC_15A = "/workspace/legal/christmas-5pillar-bundle-07-2026-12-25/05-PTO-SB-15A-UNSIGNED.pdf"
SRC_16  = "/workspace/legal/christmas-5pillar-bundle-07-2026-12-25/06-PTO-SB-16-UNSIGNED.pdf"

OUT_16  = "/workspace/legal/oil-family-bundle-08-2026-12-26/05-PTO-SB-16-COVER-SHEET-UNSIGNED.pdf"
OUT_15A = "/workspace/legal/oil-family-bundle-08-2026-12-26/06-PTO-SB-15A-MICRO-ENTITY-UNSIGNED.pdf"

TITLE = (
    "MODULAR HORIZONTAL STAGED-VACUUM SAWTOOTH AND CHARGED-MESH CASCADE "
    "CRUDE OIL REFINING, HIGH-TEMPERATURE CERAMIC NANOFILTRATION, AND "
    "INTEGRATED ZERO-WASTE BYPRODUCT RECOVERY SYSTEMS"
)
DOCKET = "MYSTERIUM-BUNDLE-08"

def dump_fields(path):
    r = PdfReader(path)
    print(f"=== ALL FIELDS IN {path} ===")
    for k, v in (r.get_fields() or {}).items():
        print(f"  {k!r}: ft={v.get('/FT')!r}, val={v.get('/V')!r}")

dump_fields(SRC_15A)
dump_fields(SRC_16)

# Build UNSIGNED PTO/SB/15A
r15 = PdfReader(SRC_15A)
w15 = PdfWriter()
w15.append(r15)
updates_15 = {
    "First Named Inventor": "the project",
    "Title of Invention": TITLE,
    "Name": "the project",
    "Telephone": "[REDACTED]",
    "Signature": "",
    "Date": "",
}
# Also check if Docket Number field exists
f15 = r15.get_fields() or {}
for k in f15:
    if "docket" in k.lower():
        updates_15[k] = DOCKET
    if "sign" in k.lower() or "date" in k.lower():
        updates_15[k] = ""

for pg in w15.pages:
    w15.update_page_form_field_values(pg, updates_15, auto_regenerate=False)
if "/AcroForm" in w15._root_object:
    w15._root_object["/AcroForm"][NameObject("/NeedAppearances")] = BooleanObject(True)
with open(OUT_15A, "wb") as f:
    w15.write(f)

# Build UNSIGNED PTO/SB/16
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
    "Number of Pages": "19",
    "Drawings": "/On",
    "Number of Sheets": "8",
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

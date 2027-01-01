#!/usr/bin/env python3
"""Unsigned PTO/SB/16 and PTO/SB/15A for MYSTERIUM-BUNDLE-11."""
import os
from pypdf import PdfReader, PdfWriter
from pypdf.generic import NameObject, BooleanObject

os.umask(0o077)
SRC_16 = "/workspace/legal/bundle-10-tensor-ceramic-overflow-2026-12-27/05-PTO-SB-16-COVER-SHEET-UNSIGNED.pdf"
SRC_15A = "/workspace/legal/bundle-10-tensor-ceramic-overflow-2026-12-27/06-PTO-SB-15A-MICRO-ENTITY-UNSIGNED.pdf"
OUT_16 = "/workspace/legal/bundle-11-rocket-nozzle-skirt-2026-12-27/05-PTO-SB-16-COVER-SHEET-UNSIGNED.pdf"
OUT_15A = "/workspace/legal/bundle-11-rocket-nozzle-skirt-2026-12-27/06-PTO-SB-15A-MICRO-ENTITY-UNSIGNED.pdf"
TITLE = (
    "CLUSTER-FED HULL-INTEGRATED STAGED CONVERGING-DIVERGING NOZZLE WITH SLIDE-DOWN LAMPSHADE REENTRY SKIRT, "
    "TWIST-LAYERED OUTER SHELL, OVERLAPPING LIP, POSITIVE-PRESSURE PURGE, AND DIFFERENTIAL-THROTTLE LANDING CLEARANCE"
)
DOCKET = "MYSTERIUM-BUNDLE-11"
SPEC_PAGES = "20"
DRAW_SHEETS = "11"

def fill(src, dst, updates):
    reader = PdfReader(src)
    writer = PdfWriter()
    writer.append(reader)
    for pg in writer.pages:
        writer.update_page_form_field_values(pg, updates, auto_regenerate=False)
    if "/AcroForm" in writer._root_object:
        writer._root_object["/AcroForm"][NameObject("/NeedAppearances")] = BooleanObject(True)
    with open(dst, "wb") as f:
        writer.write(f)
    os.chmod(dst, 0o600)

fill(SRC_15A, OUT_15A, {
    "Application Number or Control Number if applicable": "",
    "Patent Number if applicable": "",
    "First Named Inventor": "the project",
    "Title of Invention": TITLE,
    "Signature": "",
    "Name": "the project",
    "Date": "",
    "Telephone": "[REDACTED]",
    "Registration No": "",
})

fill(SRC_16, OUT_16, {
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
    "Number of Pages": SPEC_PAGES,
    "Drawings": "/On",
    "Number of Sheets": DRAW_SHEETS,
    "TOTAL FEE AMOUNT": "65.00",
    "ME": "/On",
    "DOCKET NUMBER": DOCKET,
    "TYPED OR PRINTED NAME": "the project",
    "TELEPHONE": "[REDACTED]",
    "signature": "",
    "DATE": "",
})
print("forms written")

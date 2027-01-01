#!/usr/bin/env python3
import os, re, subprocess, hashlib
from pypdf import PdfReader

b_chk = "/workspace/legal/provisional-packets-new/MYSTERIUM-BUNDLE-001/00-MYSTERIUM-BUNDLE-001-FILING-CHECKLIST-AND-WEB-ADS.md"
q_chk = "/workspace/legal/provisional-packets-new/MYSTERIUM-Q4K-001/FILING-CHECKLIST-AND-WEB-ADS-MYSTERIUM-Q4K-001.md"

b_add = """
---
## ALL-THREE-QUANTUM UPDATE & MASTER CHECKLIST ITEM 16a (Dec 18, 2026)

- **[x] All Three Quantum Types Included as Standalone Modular Parts:**
  - Part I (FIG. 1-FIG. 6, numerals 1100-1699): Type 1 - Solid-State Hybrid (4 K Diamond SnV- + Si T-Center)
  - Part V (FIG. 23-FIG. 25, numerals 5100-5312): Type 2 - 2D/3D Open-Middle Trapped-Ion (Stacked-Cup / Half-Pipe Cryo-UHV)
  - Part VI (FIG. 26-FIG. 28, numerals 6100-6312): Type 3 - Pure 3D All-Photonic (Zero-Vacuum + Multiplexed Fusion + Cryo SNSPD)
- **[x] Item 16a - Real Prior-Patent Search (Separate from Non-Patent Prior Art):** Completed across all three quantum types (24 patent documents reviewed across Google Patents / USPTO / WIPO) in 04A-MYSTERIUM-BUNDLE-001-PRIOR-PATENT-AND-PRIOR-ART-ALL3-QUANTUM.md (Part A: Patent Documents Only).
- **[x] Item 16 - Real Non-Patent Prior-Art Screen:** Completed separately across all three quantum types (15 peer-reviewed papers) in 04A-MYSTERIUM-BUNDLE-001-PRIOR-PATENT-AND-PRIOR-ART-ALL3-QUANTUM.md (Part B: Non-Patent Literature Only).
- **[x] Written-Out Sheet Count & Micro-Entity Size-Fee Math (Rule 24b):**
  - Specification PDF (01-MYSTERIUM-BUNDLE-001-SPECIFICATION.pdf): **71 pages**
  - Drawings PDF (02-MYSTERIUM-BUNDLE-001-DRAWINGS.pdf): **31 sheets**
  - Total sheets (cover sheet / ADS excluded): **71 + 31 = 102 sheets**
  - Sheets over 100: **2 sheets** -> **1 block** of 50 sheets (or fraction) over 100
  - Micro-entity base fee: **$65.00**
  - Micro-entity size fee: **1 x $90.00 = $90.00**
  - Total as 1 combined filing: **$65.00 + $90.00 = $155.00**
  - *Fewest-cost alternative (2 under-100-sheet filings):* File MYSTERIUM-Q4K-001 (all 3 quantum types: 21 spec + 12 drawings = **33 sheets**, **$65.00**) + separate Domes/Crater-Sea/Data-Center/Mound/Vertical City filing (~67 sheets, **$65.00**) = **$130.00 total** ($25.00 less than 1 filing at 102 sheets).
- **[ ] Form / Submission Status:** 03-MYSTERIUM-BUNDLE-001-PTO-SB-15A-UNSIGNED.pdf was NOT modified, filled out, or signed. Nothing has been submitted, paid, emailed, or uploaded.
"""

q_add = """
---
## ALL-THREE-QUANTUM UPDATE & MASTER CHECKLIST ITEM 16a (Dec 18, 2026)

- **[x] All Three Quantum Types Included as Standalone Modular Parts:**
  - Part I (FIG. 1-FIG. 6, numerals 100-612): Type 1 - Solid-State Hybrid (4 K Diamond SnV- + Si T-Center)
  - Part II (FIG. 7-FIG. 9, numerals 700-912): Type 2 - 2D/3D Open-Middle Trapped-Ion (Stacked-Cup / Half-Pipe Cryo-UHV)
  - Part III (FIG. 10-FIG. 12, numerals 1000-1212): Type 3 - Pure 3D All-Photonic (Zero-Vacuum + Multiplexed Fusion + Cryo SNSPD)
- **[x] Item 16a - Real Prior-Patent Search (Separate from Non-Patent Prior Art):** Completed across all three quantum types (24 patent documents reviewed) in REAL-PRIOR-PATENT-AND-PRIOR-ART-ALL3-QUANTUM-MYSTERIUM-Q4K-001.md (Part A).
- **[x] Item 16 - Real Non-Patent Prior-Art Screen:** Completed separately across all three quantum types (15 peer-reviewed papers) in REAL-PRIOR-PATENT-AND-PRIOR-ART-ALL3-QUANTUM-MYSTERIUM-Q4K-001.md (Part B).
- **[x] Written-Out Sheet Count & Micro-Entity Size-Fee Math (Rule 24b):**
  - Specification PDF (01-MYSTERIUM-Q4K-001-SPECIFICATION.pdf): **21 pages**
  - Drawings PDF (02-MYSTERIUM-Q4K-001-DRAWINGS.pdf): **12 sheets**
  - Total sheets (cover sheet / ADS excluded): **21 + 12 = 33 sheets**
  - Sheets over 100: **0 sheets** -> **0 blocks** -> **$0.00 size fee**
  - Micro-entity base fee: **$65.00**
  - Total fee: **$65.00**
- **[ ] Form / Submission Status:** 03-MYSTERIUM-Q4K-001-PTO-SB-15A-UNSIGNED.pdf was NOT modified, filled out, or signed. Nothing has been submitted, paid, emailed, or uploaded.
"""

for p, add in [(b_chk, b_add), (q_chk, q_add)]:
    txt = open(p).read()
    if "ALL-THREE-QUANTUM UPDATE" not in txt:
        open(p, "w").write(txt.rstrip() + "\n" + add)
        os.chmod(p, 0o600)

def sha(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()

def verify_packet(name, spec_pdf, draw_pdf, sb15a_cur, sb15a_bak, ion_base, phot_base):
    spec_txt = subprocess.check_output(["pdftotext", spec_pdf, "-"]).decode("utf-8", "ignore")
    draw_txt = subprocess.check_output(["pdftotext", draw_pdf, "-"]).decode("utf-8", "ignore")
    spec_pages = len(PdfReader(spec_pdf).pages)
    draw_pages = len(PdfReader(draw_pdf).pages)
    retained = {
        "24.4397": "24.4397" in spec_txt,
        "810 mW": "810 mW" in spec_txt,
        "8.10 mW": "8.10 mW" in spec_txt,
        "via stacked cavity and bounce recapture": "via stacked cavity and bounce recapture" in spec_txt,
        "(up from 69.44% baseline)": "(up from 69.44% baseline)" in spec_txt,
        "6.36x lower logical error": "6.36x lower logical error" in spec_txt,
    }
    ion_nums = [ion_base + off for off in [0,2,4,6,8,10,12,14,16,18,100,102,104,106,108,110,112,114,116,118,200,202,204,206,208,210,212]]
    phot_nums = [phot_base + off for off in [0,2,4,6,8,10,12,14,16,18,100,102,104,106,108,110,112,114,116,118,200,202,204,206,208,210,212]]
    miss_in_spec = [n for n in (ion_nums + phot_nums) if str(n) not in spec_txt]
    miss_in_draw = [n for n in (ion_nums + phot_nums) if str(n) not in draw_txt]
    turn_tags = len(re.findall(r"\bt\d{4}u\b", spec_txt))
    em_dashes = spec_txt.count("\u2014")
    has_claims_sec = bool(re.search(r"^\s*CLAIMS\s*$", spec_txt, re.M))
    sb15a_unchanged = (sha(sb15a_cur) == sha(sb15a_bak))
    print(f"=== VERIFY {name} ===")
    print(f"  spec_pages={spec_pages}, draw_pages={draw_pages}, total_sheets={spec_pages+draw_pages}")
    print(f"  retained_phrases={retained}")
    print(f"  bi_dir_missing_in_spec={miss_in_spec}, bi_dir_missing_in_draw={miss_in_draw}")
    print(f"  turn_tags={turn_tags}, em_dashes={em_dashes}, has_claims_section={has_claims_sec}, sb15a_unchanged={sb15a_unchanged}")

verify_packet(
    "MYSTERIUM-BUNDLE-001",
    "/workspace/legal/provisional-packets-new/MYSTERIUM-BUNDLE-001/01-MYSTERIUM-BUNDLE-001-SPECIFICATION.pdf",
    "/workspace/legal/provisional-packets-new/MYSTERIUM-BUNDLE-001/02-MYSTERIUM-BUNDLE-001-DRAWINGS.pdf",
    "/workspace/legal/provisional-packets-new/MYSTERIUM-BUNDLE-001/03-MYSTERIUM-BUNDLE-001-PTO-SB-15A-UNSIGNED.pdf",
    "/workspace/legal/provisional-packets-new/MYSTERIUM-BUNDLE-001/backups-pre-all3-quantum-/03-MYSTERIUM-BUNDLE-001-PTO-SB-15A-UNSIGNED.pdf",
    5100, 6100
)
verify_packet(
    "MYSTERIUM-Q4K-001",
    "/workspace/legal/provisional-packets-new/MYSTERIUM-Q4K-001/01-MYSTERIUM-Q4K-001-SPECIFICATION.pdf",
    "/workspace/legal/provisional-packets-new/MYSTERIUM-Q4K-001/02-MYSTERIUM-Q4K-001-DRAWINGS.pdf",
    "/workspace/legal/provisional-packets-new/MYSTERIUM-Q4K-001/03-MYSTERIUM-Q4K-001-PTO-SB-15A-UNSIGNED.pdf",
    "/workspace/legal/provisional-packets-new/MYSTERIUM-Q4K-001/backups-pre-all3-quantum-/03-MYSTERIUM-Q4K-001-PTO-SB-15A-UNSIGNED.pdf",
    700, 1000
)
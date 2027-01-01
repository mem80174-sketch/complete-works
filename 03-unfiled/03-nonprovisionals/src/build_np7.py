"""Build only NP-7. Does not regenerate NP-1..NP-6."""
import os, sys, glob, re, shutil
SRC = "/workspace/legal/03-nonprovisionals/src"
sys.path.insert(0, SRC)
from build import load, build_md, build_docx, soffice_pdf, drawings_pdf, ROOT

# Pull helper functions from gen.py without running its NP-1..6 loop.
_gen = open(os.path.join(SRC, "gen.py")).read()
_head = _gen.split("for i in range(1,7):")[0]
_ns = {}
exec(_head, _ns)
ads, decl, ids, drawlist, selfcheck = _ns["ads"], _ns["decl"], _ns["ids"], _ns["drawlist"], _ns["selfcheck"]

def sb15_np7(D):
    return f"""# Micro-entity certification (PTO/SB/15A, gross-income basis) — NP-{D['n']}

**Do not certify micro-entity on NP-7 unless a registered practitioner or the USPTO Pro Se Assistance Center (1-866-767-3848) confirms that an exception applies.**

If NP-1 through NP-6 have already been filed, or are filed first, this is typically the **seventh** US nonprovisional in which project is named as inventor. Under 37 CFR 1.29(a), micro-entity status on the gross-income basis usually requires that the owner be named on no more than **four** previously filed US nonprovisionals (provisionals do not count). USPTO guidance (https://www.uspto.gov/patents/laws/micro-entity-status, checked 12 Nov 2026) is that micro fees can usually be paid on only **five** applications: the fifth still qualifies (it has four previously filed); the sixth typically does not (it has five previously filed); a seventh does not. **False certification carries a penalty** of at least three times the unpaid fees (fee code 9302).

**Recommended path:** file NP-7 as a **small entity** (do not use PTO/SB/15A for this application). In Patent Center, claim small-entity status. Government fees for a utility nonprovisional at the small-entity rate, as used in this package on 12 Nov 2026, are about **$730** (filing $140 + search $308 + examination $352). Confirm the current schedule before paying: https://www.uspto.gov/learning-and-resources/fees-and-payment/uspto-fee-schedule . There are no excess-claim fees if the application has no more than 3 independent and 20 total claims and no multiple dependent claims (this draft is 3 independent / 20 total, with no multiple dependents). Filing the specification as DOCX avoids the non-DOCX surcharge ($172 small entity / $86 micro).

If, and only if, a practitioner confirms that micro-entity still applies (for example because some of NP-1 through NP-6 were not filed, or an exception in 37 CFR 1.29 applies), then use the official PTO/SB/15A from https://www.uspto.gov/patents/apply/forms (updated 11/2026) and check that each of the following is true on the day you pay:

1. You qualify as a small entity (37 CFR 1.27) and have not assigned, licensed or promised rights to a large entity.
2. You are named as inventor on no more than 4 previously filed US nonprovisional applications (provisionals do not count).
3. Your gross income in the previous calendar year did not exceed the limit (currently $262,380 for fees paid from 15 Sep 2026).
4. You have not assigned or licensed rights to anyone whose income exceeds that limit.

Signature if the form is used: /[project TO FILL: Full Name]/  Date: [project TO FILL]  Docket: {D['docket']}
"""

def fee_summary(D):
    return f"""# Fee summary — NP-{D['n']} ({D['docket']})

Draft only; not filed. Fees are USPTO government (Patent Center) fees as used in this package on 12 Nov 2026 (America/Los_Angeles). Confirm the current schedule before paying: https://www.uspto.gov/learning-and-resources/fees-and-payment/uspto-fee-schedule

This draft has **3 independent claims and 20 total claims, and no multiple dependent claims**, so no excess-claim fees should be due.

| Item | Micro-entity (usually not available for a 7th application) | Small entity (recommended for NP-7) |
|---|---|---|
| Utility filing (35 U.S.C. 111(a)) | $70 | $140 |
| Utility search | $154 | $308 |
| Utility examination | $176 | $352 |
| **Basic filing total** | **$400** | **$730** |
| Excess independent claims (over 3) | $0 (none) | $0 (none) |
| Excess total claims (over 20) | $0 (none) | $0 (none) |
| Multiple-dependent-claim surcharge | $0 (none) | $0 (none) |
| Non-DOCX specification surcharge | $86 if a PDF is filed as the specification; **avoid by uploading the DOCX** | $172 if a PDF is filed as the specification; **avoid by uploading the DOCX** |
| IDS fee if filed with the application or under 37 CFR 1.97(b) | $0 | $0 |
| Late IDS (after 1.97(b)) | $56 | $112 |
| Missing-declaration surcharge (37 CFR 1.16(f)), if the declaration is not filed on day one | $34 | $68 |
| Issue fee (only if a patent is later allowed) | $258 | $516 |

**Recommended payment for NP-7, if it is filed after NP-1 through NP-6:** small-entity basic total of about **$730**, specification uploaded as DOCX, declaration and IDS filed with the application (no surcharge / no IDS fee). Do not file PTO/SB/15A for NP-7 unless a practitioner confirms micro-entity eligibility. See `Micro-entity-SB15A-note.md`.

Attorney, drawing-redraw, and later prosecution costs are separate and are not included. This is not a fee quote from the USPTO.
"""

i = 7
D = load(i)
d = f"{ROOT}/NP-{i}"
os.makedirs(f"{d}/drawings", exist_ok=True)
md = build_md(D)
open(f"{d}/NP-{i}-specification-claims-abstract.md", "w").write(md)
build_docx(D, f"{d}/NP-{i}-specification-claims-abstract.docx")
os.makedirs(f"{ROOT}/pdf", exist_ok=True)
soffice_pdf(f"{d}/NP-{i}-specification-claims-abstract.docx", f"{ROOT}/pdf")
shutil.copy(f"{d}/NP-{i}-specification-claims-abstract.docx", f"{ROOT}/pdf/NP-{i}-specification-claims-abstract.docx")
svgs = sorted(glob.glob(f"{d}/drawings/*.svg"), key=lambda s: int(re.search(r"fig(\d+)", s).group(1)))
if not svgs:
    raise SystemExit("no SVGs found")
drawings_pdf(D, svgs, f"{ROOT}/pdf/NP-{i}-drawings.pdf", f"NP-{i} drawings")
shutil.copy(f"{ROOT}/pdf/NP-{i}-drawings.pdf", f"{d}/drawings/NP-{i}-drawings.pdf")
open(f"{d}/ADS-PTO-AIA-14.md", "w").write(ads(D))
open(f"{d}/Declaration-PTO-AIA-01.md", "w").write(decl(D))
open(f"{d}/Micro-entity-SB15A-note.md", "w").write(sb15_np7(D))
open(f"{d}/IDS-SB08.md", "w").write(ids(D))
open(f"{d}/Drawings-list.md", "w").write(drawlist(D))
open(f"{d}/Fee-summary.md", "w").write(fee_summary(D))
sc = selfcheck(D, md, svgs)
open(f"{d}/SELF-CHECK.md", "w").write(f"# Self-check NP-{i}\\n\\n" + sc + "\\n")
print(sc)
print("OK", d)

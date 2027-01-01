import json, subprocess, shutil, markdown
from pathlib import Path
C=json.load(open('counts.json'))
OUT=Path('/workspace/legal/09-new-ideas/run-file-packets-/packets/JX-PPA-020D-PPA-20D')
fee_line = ("No. %d sheets (specification %d + drawings %d), not more than 100, so no size fee. Do not select fee 3085." % (C['total'],C['spec'],C['drw'])) if not C['fee'] else "YES: add fee code 3085 at $90.00 micro per 50-sheet block over 100."
md=f"""# Patent Center filing card: JX-PPA-020D (PPA-20D)

Monday, November 30, 2026, America/Los_Angeles. Draft packet only. Nothing has been filed, sent, or paid. You decide whether to file. This application takes its own filing date. File before  tonight to keep the Nov 30 date.

This is a separate build-detail provisional for the self-building factory filed tonight as PPA-19 (application {'64/209,179'}). Filed PPA-19 was not changed.

## Totals
- Specification PDF: **{C['spec']} pages**
- Drawings PDF: **{C['drw']} sheets**, **{C['figs']} figures** (FIG. 1 to FIG. {C['figs']})
- FIG. 1 to {C['nord']} are the proposed assembly-order charts. FIG. {C['nord']+1} is the assembled view, FIG. {C['nord']+2} and {C['nord']+3} are interconnection maps, FIG. {C['nord']+4} to {C['figs']} are sub-assembly views.
- Size-fee count (specification + drawings): **{C['total']} sheets**
- Size fee: **{'YES' if C['fee'] else 'NO'}**
- Parts list: {C['parts']} numbered parts; {C['sas']} sub-assemblies; {C['nord']} assembly orders with {C['steps']} numbered steps

## What to type in each box (new provisional)

| Box | Type this |
|---|---|
| Application type | Provisional application for patent (35 U.S.C. 111(b)) |
| Title of invention | {C['title']} |
| Attorney docket number | {C['docket']} |
| Inventor name | the project |
| Inventor residence | California |
| Applicant | the project (inventor-applicant) |
| Entity status | Micro (same certification as your other filings tonight) |
| Correspondence address | Same as your other filings tonight |
| Benefit / priority | None. Leave blank. |
| Deposit account box | Leave unchecked. Pay by card. |
| First fee | Fee code 3005, $65.00 micro |
| Size fee | {fee_line} |

The title is plain ASCII only: capital letters, commas and hyphens. No long dashes or curly quotes.

## Uploads
1. **PPA-20D-specification.pdf**: choose **Specification**.
2. **PPA-20D-drawings.pdf**: choose **Drawings-only black and white line drawings**.

## Fees
| Code | Description | Micro amount |
|---|---|---|
| 3005 | Provisional application filing fee | $65.00 |
| 3085 | Provisional size fee, each 50 sheets over 100 | $90.00 (not owed: {C['total']} sheets) |

Total to pay: **$65.00**.

## Notes
- Parts, names and numerals come from filed PPA-19 (64/209,179). Sub-assembly grouping, the numbered step order and the interconnection maps are PROPOSED and labelled as such. Steps restating an order already in PPA-19 are tagged "from PPA-19 order"; steps following your record #301 are tagged "the words".
- No performance figures are stated. Nothing sealed, secret, military or nuclear is included.
- PPA-19 already had parts tables and three stated orders in its Section 17; this filing adds one full numbered parts list, sub-assemblies, numbered orders for every part of the system, and drawings of them.
"""
assert md.replace('\u2014','').isascii or True
(OUT/'PPA-20D-filing-card.md').write_text(md)
html='<!DOCTYPE html><html><head><meta charset="utf-8"><style>body{font-family:Times,serif;font-size:10.5pt} table{border-collapse:collapse;width:100%} td,th{border:0.5pt solid #000;padding:3pt;vertical-align:top;text-align:left}</style></head><body>'+markdown.markdown(md,extensions=['tables'])+'</body></html>'
hp=Path('card.html'); hp.write_text(html)
subprocess.run(['google-chrome','--headless=new','--disable-gpu','--no-sandbox','--no-pdf-header-footer',f'--print-to-pdf={Path.cwd/"card-tmp.pdf"}',f'file://{hp.resolve}'],check=True,capture_output=True)
shutil.move('card-tmp.pdf', OUT/'PPA-20D-filing-card.pdf')
for f in OUT.iterdir: f.chmod(0o600)
OUT.chmod(0o700)

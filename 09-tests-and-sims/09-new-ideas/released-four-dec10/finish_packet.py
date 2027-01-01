import sys, os, shutil
sys.path.insert(0, '/workspace/legal/09-new-ideas/released-four-dec10')
from build_common import *
F = chr(96)*3
def blk(label, val): return f"**{label}**\n{F}\n{val}\n{F}\n"
def finish(P, docket, item, title, spec_pdf, draw_pdf, nclaims):
    sp, sh = pages(P+'/'+spec_pdf), pages(P+'/'+draw_pdf)
    card = (f"# Patent Center filing card, {docket} ({item})\n\nThursday, Dec 10, 2026 (America/Los_Angeles). **Draft packet only. Nothing has been filed, signed, uploaded or paid.** The claims wait for the Approve / Change / Drop in chat.\n\n## Totals\n"
        f"- Specification PDF: **{sp} pages**, {nclaims} claims ({spec_pdf})\n- Drawings PDF: **{sh} sheets** ({draw_pdf})\n- Size-fee count: **{sp+sh} sheets**, under 100, so no size fee\n- Fee with micro certification: **$65.00** (code 3005)\n\n## Boxes\n"
        + blk('Application type', 'Provisional application for patent (35 U.S.C. 111(b))') + blk('Title of invention', title) + blk('Attorney docket number', docket)
        + blk('Inventor', 'the project, California, US (sole inventor)') + blk('Applicant', 'the project (inventor-applicant)')
        + blk('Entity status', 'Micro entity (PTO/SB/15A, signed by the applicant)') + blk('Correspondence address', "As on the customer number REDACTED_CUSTOMER_NUMBER")
        + blk('Domestic benefit', 'None. The specification incorporates the 34 filed provisionals by reference.')
        + blk('Uploads', f'1. Specification: {spec_pdf}\n2. Drawings-only black and white line drawings: {draw_pdf}\n3. Certification of Micro Entity Status (Gross Income Basis): PTO-SB-15A-blank-unsigned.pdf, after project fills and signs it')
        + blk('Fee', '3005 provisional filing fee, micro entity: $65.00') + "\n## Do not upload\nREADME, PRIOR-ART-CHECK, RUNS, src/.\n")
    open(P+'/FILING-CARD.md','w').write(card)
    shutil.copy('/workspace/legal/09-new-ideas/released-four-dec10/forms/sb0015a.pdf', P+'/PTO-SB-15A-blank-unsigned.pdf')
    for m in ['FILING-CARD','PRIOR-ART-CHECK']:
        md_pdf(P+f'/{m}.md', P+f'/{m}.pdf', f'{docket} {m}')
        if os.path.exists(P+f'/{m}.html'): os.replace(P+f'/{m}.html', P+f'/src/{m}.html')
    d = dash_count(P); bad = {k:v for k,v in d.items() if v and 'SB-15A' not in k}
    lk = leak_scan(P); lk = {k:v for k,v in lk.items() if 'SB-15A' not in k}
    return dict(spec_pages=sp, sheets=sh, dashes_outside_official_form=sum(bad.values()), dash_files=bad, leaks=lk)

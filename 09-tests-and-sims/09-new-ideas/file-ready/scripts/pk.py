"""Shared helpers for the  file-ready packets (PN-9B, PN-9C). Same build method as PN-9A (read-only template)."""
import os, subprocess, markdown, math
NOW = subprocess.run(['date', '+%A, %B %-d, %Y, about %-I:%M %p PT (America/Los_Angeles)'], capture_output=True, text=True).stdout.strip()
CSS = 'body{font-family:"Times New Roman",serif;font-size:11.5pt;line-height:1.45;margin:22mm 20mm}table{border-collapse:collapse;font-size:8.6pt;width:100%}td,th{border:1px solid #777;padding:2px 4px;vertical-align:top}th{background:#eee}h1{font-size:15pt}h2{font-size:12.5pt}h3{font-size:11.5pt}pre{white-space:pre-wrap;border:1px solid #999;padding:4px;font-size:10pt;background:#f6f6f6}'
import re as _re
def _fixlists(md):
    out = []; inpre = False
    for ln in md.split('\n'):
        if ln.startswith('```'): inpre = not inpre
        islist = bool(_re.match(r'\s*(- |\d+\. )', ln))
        if not inpre and islist and out and out[-1].strip() and not _re.match(r'\s*(- |\d+\. )', out[-1]) and not ln.startswith(' '):
            out.append('')
        out.append(ln)
    return '\n'.join(out)
def html(md, title): md = _fixlists(md); return f'<html><head><meta charset="utf-8"><title>{title}</title><style>{CSS}</style></head><body>' + markdown.markdown(md, extensions=['tables', 'fenced_code']) + '</body></html>'
def pages(path): return int([l for l in subprocess.run(['pdfinfo', path], capture_output=True, text=True).stdout.splitlines() if l.startswith('Pages')][0].split()[1])
def topdf(htmlpath, pdfpath):
    subprocess.run(['google-chrome', '--headless', '--no-sandbox', '--disable-gpu', '--no-pdf-header-footer', f'--print-to-pdf={pdfpath}', htmlpath], capture_output=True)
    os.chmod(htmlpath, 0o600); os.chmod(pdfpath, 0o600); return pages(pdfpath)
def mdpdf(md, pk, name, title):
    os.makedirs(pk + 'src', mode=0o700, exist_ok=True)
    open(pk + name + '.md', 'w').write(md); os.chmod(pk + name + '.md', 0o600)
    h = pk + 'src/' + name + '.html'; open(h, 'w').write(html(md, title))
    return topdf(os.path.abspath(h), os.path.abspath(pk + name + '.pdf'))
# ---- figures ----
W, H = 816, 1056
DASH = 'stroke-dasharray="6,4"'
def page(dk, fig, title, body):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="Arial" font-size="13" stroke="black" fill="none" stroke-width="1.6">
<text x="{W/2}" y="70" text-anchor="middle" font-size="20" fill="black" stroke="none">FIG. {fig}</text>
<text x="{W/2}" y="92" text-anchor="middle" font-size="12" fill="black" stroke="none">{title}</text>
{body}
<text x="{W-80}" y="{H-40}" text-anchor="end" font-size="11" fill="black" stroke="none">{dk} Sheet {fig}</text>
</svg>'''
def T(x, y, s, a='start', sz=12): return f'<text x="{x}" y="{y}" text-anchor="{a}" font-size="{sz}" fill="black" stroke="none">{s}</text>'
def L(x1, y1, x2, y2, d=''): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" {d}/>'
def R(x, y, w, h, d=''): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" {d}/>'
def C(x, y, r, d=''): return f'<circle cx="{x}" cy="{y}" r="{r}" {d}/>'
def P(pts, d=''): return '<polygon points="' + ' '.join(f'{a:.1f},{b:.1f}' for a, b in pts) + f'" {d}/>'
def lead(x, y, tx, ty, n): return L(x, y, tx, ty, 'stroke-width="0.8"') + T(tx + (4 if tx >= x else -4), ty + 4, str(n), 'start' if tx >= x else 'end', 13)
def arrow(x1, y1, x2, y2, d=''):
    a = math.atan2(y2 - y1, x2 - x1); s = 10
    return L(x1, y1, x2, y2, d) + P([(x2, y2), (x2 - s * math.cos(a - 0.4), y2 - s * math.sin(a - 0.4)), (x2 - s * math.cos(a + 0.4), y2 - s * math.sin(a + 0.4))], 'fill="black"')
def box(x, y, w, h, label, n=None, sz=12, tx=None, ty=None):
    s = R(x, y, w, h) + ''.join(T(x + w / 2, y + h / 2 + 4 + (i - (len(label.split('|')) - 1) / 2) * 15, part, 'middle', sz) for i, part in enumerate(label.split('|')))
    if n is not None: s += lead(x + w, y + h / 2, tx if tx is not None else x + w + 40, ty if ty is not None else y + h / 2 - 12, n)
    return s
def drawings(figs, pk, name):
    os.makedirs(pk + 'src', mode=0o700, exist_ok=True)
    for i, s in enumerate(figs, 1): open(pk + f'src/FIG-{i:02d}.svg', 'w').write(s); os.chmod(pk + f'src/FIG-{i:02d}.svg', 0o600)
    h = pk + 'src/' + name + '.html'
    open(h, 'w').write('<html><head><style>@page{size:8.5in 11in;margin:0}body{margin:0}div{page-break-after:always;width:8.5in;height:11in}</style></head><body>' + ''.join(f'<div>{s}</div>' for s in figs) + '</body></html>')
    return topdf(os.path.abspath(h), os.path.abspath(pk + name + '.pdf'))
CROSSREF = open(os.path.join(os.path.dirname(__file__), '../outputs/crossref_32.md')).read().split('Reference numerals')[0].rstrip()
def filing_card(dk, short, title, psp, nclaims, sheets, nfig, extra_note=''):
    tot = psp + sheets
    boxes = [('Application type', 'Provisional application for patent (35 U.S.C. 111(b))'), ('Title of invention', title), ('Attorney docket number', dk),
             ('Inventor given name', 'project'), ('Inventor middle initial', 'A.'), ('Inventor family name', 'project'), ('Inventor residence (city, state, country)', 'California, US'),
             ('Applicant', 'the project (inventor-applicant)'), ('Entity status', 'Micro entity (certify on PTO/SB/15A)'),
             ('Correspondence address', 'Your home address (until counsel\'s office or a PO box is set up)'),
             ('Domestic benefit / foreign priority', 'None. The specification incorporates the 32 filed provisionals by reference; this application takes its own filing date.'),
             ('Fee code and amount', '3005 provisional filing fee, micro entity: $65.00'),
             ('Upload 1: document description', 'Specification'), ('Upload 1: file', f'{short}-specification.pdf ({psp} pages, {nclaims} claims)'),
             ('Upload 2: document description', 'Drawings-only black and white line drawings'), ('Upload 2: file', f'{short}-drawings.pdf ({sheets} sheets, {nfig} figures)'),
             ('Upload 3: document description', 'Certification of Micro Entity Status (Gross Income Basis) — PTO/SB/15A'), ('Upload 3: file', 'your signed SB/15A (you sign it yourself)'),
             ('Total sheets for the size fee', f'{psp} + {sheets} = {tot} sheets (the SB/15A is not counted)'),
             ('Size-fee note', f'{tot} sheets is under 100, so the 3085 size fee ($90 micro per extra 50 sheets) is not due' if tot <= 100 else f'{tot} sheets is OVER 100: the 3085 size fee is due')]
    fc = f"""# Patent Center filing card — {dk} ({short})

{NOW}. **Draft packet only. Nothing has been filed, sent or paid.** Built at . **All {nclaims} claims wait for your Approve / Change / Drop in chat. File only after that.** {extra_note}

## Totals
- Specification PDF: **{psp} pages**, {nclaims} claims
- Drawings PDF: **{sheets} sheets** ({nfig} figures)
- Size-fee count: **{tot} sheets**, {'under 100, so no size fee' if tot <= 100 else 'OVER 100 — size fee due'}
- Fee with micro certification: **$65.00** (code 3005); no per-claim fees on a provisional

## Boxes (copy each block)
"""
    for b, v in boxes: fc += f"**{b}**\n```\n{v}\n```\n"
    fc += """
## Micro entity (PTO/SB/15A)
- You certify the gross-income basis: you, and anyone you have assigned rights to, are under the USPTO gross-income limit for the prior calendar year. You have not been named on more than 4 earlier non-provisional applications; provisionals do not count. You hold no obligation to assign to a company over the limit.

## Do not upload
The claim-review sheet, prior-art check, README, held list or this card.
"""
    return fc, tot

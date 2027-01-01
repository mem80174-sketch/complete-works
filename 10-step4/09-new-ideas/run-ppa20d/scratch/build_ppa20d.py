import html, subprocess, shutil, re, sys, os
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import ppa20d_data as D
from reportlab.lib.pagesizes import letter
from reportlab.lib.units import inch
from reportlab.pdfbase.pdfmetrics import stringWidth
from reportlab.pdfgen import canvas as pdfcanvas
from pypdf import PdfReader
import markdown

SCR = Path(__file__).parent
OUT = Path('/workspace/legal/09-new-ideas/run-file-packets-/packets/JX-PPA-020D-PPA-20D')
OUT.mkdir(mode=0o700, exist_ok=True); OUT.chmod(0o700)
DOCKET = 'JX-PPA-020D'
TITLE = ('BUILD DETAIL, PARTS LISTS, SUB-ASSEMBLIES AND PROPOSED ASSEMBLY ORDER FOR A MODULAR SELF-BUILDING FACTORY '
         'SYSTEM WITH ROAD-LEGAL SPLIT SECTIONS, MULTI-SIZE WORK UNITS, AERIAL CARRIER, SMALL FLYING WORK UNITS, '
         'MECHANICAL STOP, STACKED MEMORY PACKAGES, COASTAL ADD-ONS AND WASTE-FEEDSTOCK LOOP')
assert TITLE.isascii and TITLE == TITLE.upper
P19 = '64/209,179'
T = D.TABLE
def _a(v):
    v=v.strip
    if v in ('\u2014','\u2013'): return ''
    for a,b in (('\u2014','-'),('\u2013','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"'),('\u00d7','x'),('\u00a0',' ')): v=v.replace(a,b)
    assert v.isascii, v
    return v
for _r in T.values:
    for _k in _r: _r[_k]=_a(_r[_k])
def nm(r): return T[r]['name']
def e(s): return html.escape(s)

# ---------------- figure catalog ----------------
FIGS = []
for oid, otitle, steps in D.ORDERS:
    FIGS.append(dict(kind='order', oid=oid, title=otitle, steps=steps,
        cap=f'Proposed assembly order {oid}: {otitle}.'))
FIGS.append(dict(kind='assembled', cap='Proposed assembled view of factory system 100 showing its eighteen proposed sub-assemblies.'))
FIGS.append(dict(kind='inter_mech', cap='Proposed interconnection map: carrying, mounting and material connections between sub-assemblies.'))
FIGS.append(dict(kind='inter_ctrl', cap='Proposed interconnection map: control layer 128 and energy system 700 links to each sub-assembly.'))
for sid, sname, refs in D.SAS:
    FIGS.append(dict(kind='sa', sid=sid, name=sname, refs=refs, cap=f'Proposed sub-assembly view {sid}: {sname}.'))
N = len(FIGS)
for i, f in enumerate(FIGS): f['fig'] = i + 1
NORD = len(D.ORDERS)

# ---------------- drawings ----------------
def wrap(text, font, size, max_w):
    words, lines, cur = str(text).split, [], ''
    for w in words:
        t = (cur + ' ' + w).strip
        if stringWidth(t, font, size) <= max_w: cur = t
        else:
            if cur: lines.append(cur)
            cur = w
    if cur: lines.append(cur)
    return lines or ['']

def frame(c, f):
    W, H = letter
    c.setStrokeColorRGB(0,0,0); c.setFillColorRGB(0,0,0); c.setLineWidth(0.8)
    c.rect(0.45*inch, 0.45*inch, W-0.9*inch, H-0.9*inch)
    c.setFont('Times-Bold', 11); c.drawCentredString(W/2, 0.86*inch, f"FIG. {f['fig']}")
    c.setFont('Times-Roman', 7)
    note = f['cap'] + ' Proposed: grouping and order are not stated as such in the related application.'
    y = 0.72*inch
    for ln in wrap(note, 'Times-Roman', 7, W-1.2*inch)[:2]:
        c.drawCentredString(W/2, y, ln); y -= 8.5
    c.setFont('Times-Roman', 8)
    c.drawString(0.55*inch, 0.50*inch, DOCKET)
    c.drawRightString(W-0.55*inch, 0.50*inch, f"Sheet {f['fig']} of {N}")
    return (0.6*inch, 1.1*inch, W-0.6*inch, H-0.65*inch)

def box(c, x, y, w, h, lines, font='Helvetica', size=7, lw=0.7, bold_first=False):
    c.setLineWidth(lw); c.setStrokeColorRGB(0,0,0); c.setFillColorRGB(1,1,1)
    c.rect(x, y, w, h, stroke=1, fill=1); c.setFillColorRGB(0,0,0)
    th = len(lines)*(size+1.5); ty = y + h/2 + th/2 - size
    for i, ln in enumerate(lines):
        c.setFont('Helvetica-Bold' if (bold_first and i == 0) else font, size)
        c.drawCentredString(x+w/2, ty, ln); ty -= size+1.5

def arrow(c, x, y0, y1):
    c.setLineWidth(0.8); c.line(x, y0, x, y1)
    c.line(x, y1, x-4, y1+6); c.line(x, y1, x+4, y1+6)

def draw_order(c, f):
    x0,y0,x1,y1 = frame(c, f)
    cx = (x0+x1)/2
    c.setFont('Helvetica-Bold', 9)
    c.drawCentredString(cx, y1-14, f"Proposed assembly order {f['oid']}: {f['title']}")
    steps = f['steps']; n = len(steps)
    gap = 8 if n >= 10 else 11
    bw = min(500, x1-x0-28)
    bh = min(46, ((y1-y0-50)-(n-1)*gap)/n)
    size = 6.8 if bh < 32 else 7.5
    top = y1-30
    for i,(txt,tag) in enumerate(steps):
        y = top-(i+1)*bh-i*gap
        lab = f"({i+1}) {txt}" + ('  [from PPA-19 order]' if tag=='P19' else '  [the words, #301]' if tag=='JW' else '')
        lines = wrap(lab, 'Helvetica', size, bw-12)[:max(1,int(bh//(size+1.5)))]
        box(c, cx-bw/2, y, bw, bh, lines, size=size, lw=0.9)
        if i < n-1: arrow(c, cx, y, y-gap+1)
    c.setFont('Helvetica-Oblique', 7)
    c.drawCentredString(cx, y0+4, 'Steps run top to bottom in numbered order. The order is proposed; steps may be reordered where parts allow.')

def sa_of(sid): return next(s for s in D.SAS if s[0]==sid)

def draw_assembled(c, f):
    x0,y0,x1,y1 = frame(c, f)
    cx=(x0+x1)/2
    c.setFont('Helvetica-Bold', 9); c.drawCentredString(cx, y1-14, 'Proposed assembled view: factory system 100')
    # outer boundary for factory 100
    c.setLineWidth(1.2); c.rect(x0+6, y0+16, (x1-x0)-12, (y1-y0)-40)
    c.setFont('Helvetica-Bold', 8); c.drawString(x0+12, y1-36, '100  Factory system')
    cols, rows = 3, 6
    gx, gy = 10, 10
    bw = ((x1-x0)-40-(cols-1)*gx)/cols
    bh = ((y1-y0)-90-(rows-1)*gy)/rows
    for i,(sid,sname,refs) in enumerate(D.SAS):
        col, row = i%cols, i//cols
        x = x0+20+col*(bw+gx); y = y1-50-(row+1)*bh-row*gy
        lines = wrap(f'{sid}  {sname}', 'Helvetica-Bold', 7, bw-10)
        lines2 = wrap('Numerals ' + ', '.join(refs), 'Helvetica', 6.5, bw-10)
        box(c, x, y, bw, bh, lines+lines2, size=6.5, bold_first=False)
    c.setFont('Helvetica-Oblique', 7)
    c.drawCentredString(cx, y0+4, 'Each block is a proposed sub-assembly. Numerals are those of related application ' + P19 + '.')

def hub(c, f, center_label, spokes, heading, foot):
    x0,y0,x1,y1 = frame(c, f)
    cx=(x0+x1)/2; cy=(y0+y1)/2-6
    c.setFont('Helvetica-Bold', 9); c.drawCentredString(cx, y1-14, heading)
    n=len(spokes); left=spokes[:(n+1)//2]; right=spokes[(n+1)//2:]
    bw, bh = 170, 40
    cw, ch = 120, 70
    top=y1-34; bot=y0+24
    def col(items, x, side):
        m=len(items); gap=((top-bot)-m*bh)/max(m-1,1)
        busx = cx-cw/2-14 if side=='L' else cx+cw/2+14
        ys=[]
        for i,(lab,edge) in enumerate(items):
            y=top-(i+1)*bh-i*gap
            box(c, x, y, bw, bh, wrap(lab,'Helvetica',6.8,bw-8)[:2] + wrap('Link: '+edge,'Helvetica',6,bw-8)[:2], size=6.5)
            ex = x+bw if side=='L' else x
            ey = y+bh/2; ys.append(ey)
            c.setLineWidth(0.6); c.line(ex,ey,busx,ey)
        c.setLineWidth(0.8); c.line(busx, max(ys), busx, min(ys))
        tx = cx-cw/2 if side=='L' else cx+cw/2
        c.line(busx, cy, tx, cy)
    col(left, x0+8, 'L'); col(right, x1-8-bw, 'R')
    box(c, cx-cw/2, cy-ch/2, cw, ch, wrap(center_label,'Helvetica-Bold',8,cw-8), font='Helvetica-Bold', size=8, lw=1.2)
    c.setFont('Helvetica-Oblique', 7)
    for k,l in enumerate(wrap(foot,'Helvetica-Oblique',7,x1-x0-10)[:2]):
        c.drawCentredString(cx, y0+12-k*8.5, l)

def draw_inter_mech(c, f):
    x0,y0,x1,y1 = frame(c, f)
    cx=(x0+x1)/2
    c.setFont('Helvetica-Bold', 9); c.drawCentredString(cx, y1-14, 'Proposed interconnection map: carrying, mounting and material links')
    links = D.LINKS_MECH; n=len(links)
    gap=6; bh=((y1-y0)-60-(n-1)*gap)/n
    lw=170; rw=170; mid=(x1-x0)-lw-rw-40
    for i,(a,b,lab) in enumerate(links):
        y = y1-34-(i+1)*bh-i*gap
        la = sa_of(a); lb = sa_of(b)
        box(c, x0+10, y, lw, bh, wrap(f'{a}  {la[1]}','Helvetica',6.5,lw-8)[:3], size=6.5)
        box(c, x1-10-rw, y, rw, bh, wrap(f'{b}  {lb[1]}','Helvetica',6.5,rw-8)[:3], size=6.5)
        ym=y+bh/2; xa=x0+10+lw; xb=x1-10-rw
        c.setLineWidth(0.8); c.line(xa,ym,xb,ym)
        c.line(xb,ym,xb-6,ym+3); c.line(xb,ym,xb-6,ym-3)
        c.setFont('Helvetica',6.5); c.drawCentredString((xa+xb)/2, ym+3, lab)
    c.setFont('Helvetica-Oblique', 7)
    c.drawCentredString(cx, y0+4, 'Each line is a link stated in related application ' + P19 + '; its grouping into sub-assemblies is proposed.')

def draw_inter_ctrl(c, f):
    sp = [(f'{s[0]} {s[1]}', e_) for s, e_ in zip(D.SAS, [
        'gait, drive permission','interlocks 122, 124','tool-changer and kit swap','dispatch and docks 754',
        'speed-first rule 154','(centre)','trip demand; mechanical last path','sources rerouted around a failure',
        'planner 322, rule 326','mode chooser 986','shared link 752','search planner 768','detach and reconnect',
        'racks 504','take-off 816 modes','sensors 854, gates 860','rules 922, 938','lifting points 962'])]
    sp = [s for s in sp if not s[0].startswith('SA-6 ')]
    hub(c, f, '128 Control layer with SA-6 supervision (400 to 410) and 700 Energy system', sp,
        'Proposed interconnection map: control layer 128 and energy system 700',
        'Lines show which sub-assembly each control or energy link serves. Stop 600 trips without electronics; its link is a trip demand only.')

def draw_sa(c, f):
    x0,y0,x1,y1 = frame(c, f)
    cx=(x0+x1)/2
    c.setFont('Helvetica-Bold', 9); c.drawCentredString(cx, y1-12, f"Proposed sub-assembly view {f['sid']}: {f['name']}")
    refs=f['refs']; n=len(refs)
    c.setFont('Helvetica',7); c.drawCentredString(cx, y1-24, f'{n} parts from the parts list; numerals as in related application {P19}')
    # parent part box on top, child parts below, joined by lines
    parent = refs[0]; kids = refs[1:]
    pw=220; ph=34; py=y1-40-ph
    box(c, cx-pw/2, py, pw, ph, [f'{parent}  {nm(parent)}'], font='Helvetica-Bold', size=8, lw=1.1)
    m=len(kids)
    if m==0: return
    cols = 2 if m<=10 else 3
    rows=(m+cols-1)//cols
    gx, gy = 14, 10
    top = py-30; bot=y0+18
    bw=((x1-x0)-30-(cols-1)*gx)/cols
    bh=min(52, ((top-bot)-(rows-1)*gy)/rows)
    bus_y = py-14
    c.setLineWidth(0.7); c.line(cx, py, cx, bus_y)
    xs=[]
    for i,r in enumerate(kids):
        col,row=i%cols,i//cols
        x=x0+15+col*(bw+gx); y=top-(row+1)*bh-row*gy
        p=T[r]
        size=6.8
        lines=[f"{r}  {p['name']}"]+wrap('Where: '+p['where'],'Helvetica',6,bw-10)[:2]
        box(c,x,y,bw,bh,lines,size=6.3,bold_first=True)
        xs.append((x,y,col))
    # vertical bus per column from bus_y down along left side of boxes
    for col in range(cols):
        colboxes=[b for b in xs if b[2]==col]
        if not colboxes: continue
        bx=colboxes[0][0]-6
        c.line(bx, bus_y, bx, colboxes[-1][1]+bh/2)
        for (x,y,_) in colboxes: c.line(bx, y+bh/2, x, y+bh/2)
    c.line(xs[0][0]-6, bus_y, max(b[0] for b in xs)-6, bus_y)
    c.setFont('Helvetica-Oblique',7)
    c.drawCentredString(cx, y0+4, 'Lines show parts grouped under the top part of this proposed sub-assembly. Schematic; not to scale.')

def write_drawings:
    p = OUT/'PPA-20D-drawings.pdf'
    c = pdfcanvas.Canvas(str(p), pagesize=letter)
    c.setTitle('PPA-20D drawings'); c.setAuthor('the project')
    for f in FIGS:
        {'order':draw_order,'assembled':draw_assembled,'inter_mech':draw_inter_mech,
         'inter_ctrl':draw_inter_ctrl,'sa':draw_sa}[f['kind']](c, f)
        c.showPage
    c.save; p.chmod(0o600); return p

# ---------------- specification ----------------
def chrome(html_path, pdf_path):
    tmp = SCR/(pdf_path.stem+'-tmp.pdf')
    subprocess.run(['google-chrome','--headless=new','--disable-gpu','--no-sandbox','--no-pdf-header-footer',
        f'--print-to-pdf={tmp}', f'file://{html_path}'], check=True, capture_output=True, timeout=240)
    shutil.move(str(tmp), str(pdf_path)); pdf_path.chmod(0o600)

CSS = '''@page { size: letter; margin: 0.7in 0.7in 0.8in 0.7in; }
html, body { font-family: "Times New Roman", Times, serif; font-size: 10.5pt; line-height: 1.28; color: #000; }
h1 { font-size: 13pt; line-height: 1.25; margin: 0 0 10pt 0; }
h2 { font-size: 12pt; margin: 14pt 0 6pt 0; page-break-after: avoid; }
h3 { font-size: 11pt; margin: 10pt 0 4pt 0; page-break-after: avoid; }
p { margin: 0 0 6pt 0; text-align: justify; }
p.kicker { text-align: center; font-weight: bold; letter-spacing: 0.04em; margin: 0 0 8pt 0; }
p.meta { text-align: left; font-size: 10pt; margin: 0 0 7pt 0; }
ol { margin: 0 0 8pt 1.4em; padding: 0; } li { margin: 0 0 2pt 0; }
table { border-collapse: collapse; width: 100%; margin: 0 0 10pt 0; font-size: 8pt; line-height: 1.2; }
tr { page-break-inside: avoid; }
th, td { border: 0.4pt solid #000; padding: 2pt 3pt; vertical-align: top; text-align: left; }
th { font-weight: bold; background: #f3f3f3; }'''

def spec_html:
    para = [0]
    def P(t):
        para[0]+=1; return f'<p>[{para[0]:04d}] {t}</p>'
    h = [f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"/><title>{e(TITLE)}</title><style>{CSS}</style></head><body>']
    h.append('<p class="kicker">PROVISIONAL APPLICATION FOR PATENT</p>')
    h.append(f'<p class="meta"><strong>Inventor:</strong> the project &nbsp;|&nbsp; <strong>Residence:</strong> California &nbsp;|&nbsp; <strong>Attorney docket number:</strong> {DOCKET}</p>')
    h.append('<p class="meta">No benefit or priority is claimed under 35 U.S.C. 111(b)(7). This application takes its own filing date.</p>')
    h.append(f'<p class="meta">The build detail in this specification is set out in full here. The related earlier provisional of the same inventor is identified by application number. No benefit is claimed.</p>')
    h.append(f'<h1>{e(TITLE)}</h1>')
    h.append('<p>Items marked <strong>PROPOSED</strong> or <strong>OPTION</strong> (the sub-assembly grouping, the numbered order of the steps, and the interconnection maps) were arranged by an optional from disclosure. They are not new technical matter. The owner may accept or reject each one.</p>')
    h.append('<h2>CROSS-REFERENCE TO RELATED APPLICATIONS</h2>')
    h.append(P(f'This application is related to United States provisional application No. {P19}, filed November 30, 2026, by the same inventor, titled "Modular self-building factory system with road-legal split sections, additive construction of facility structures, multi-size work units, aerial carrier, and coastal protection arrangements" (the "related application"). The entire contents of the related application are incorporated herein by reference, including its drawings and the reference numerals used in those drawings. The parts, names and numerals used below are those of the related application.'))
    h.append('<h2>FIELD</h2>')
    h.append(P('The disclosure relates to build detail for a modular self-building factory system: parts lists keyed to reference numerals, groupings of the parts into sub-assemblies, and orders in which the parts and sub-assemblies may be made and put together.'))
    h.append('<h2>BACKGROUND</h2>')
    h.append(P('The related application describes a factory of self-propelled work units that travels as road-legal split sections or by aerial carrier, unpacks at a site, and builds its own facility, together with a size family of work units, a universal coupler and kits, a space-capable cluster, small flying work units, an ask-first observer, an independent mechanical stop, stacked memory packages, fuel and power assignment, coastal add-ons, growing structures, a waste-feedstock loop and mobile kit modules. The related application gives parts tables and three stated orders (a making order at a site, a fitting order for the mechanical stop, and an order for a waste-loop site), and the assembly of the small flying work unit. This application gathers those parts into one numbered parts list, groups them into sub-assemblies, and sets out a numbered assembly order for each part of the system, including those for which the related application gives no step order.'))
    h.append('<h2>SUMMARY</h2>')
    h.append(P(f'A modular self-building factory system 100 is described by a parts list of {len(T)} numbered parts, {len(D.SAS)} proposed sub-assemblies SA-1 to SA-{len(D.SAS)}, and {NORD} proposed assembly orders A to {D.ORDERS[-1][0]} totalling {sum(len(o[2]) for o in D.ORDERS)} numbered steps, each step naming the parts it uses by numeral. In words, the factory "drives itself to a site, unloads, unfolds, unpacks, opens and works fully autonomously", and "restocks arrive later to ease supply chains" (inventor\'s record #301). Order A follows that sequence and the making order already stated in the related application.'))
    h.append(P('No performance figure is stated or relied on in this application. Any first-order figure in the related application remains illustrative and open there and is not repeated here.'))
    # brief description of drawings
    h.append('<h2>BRIEF DESCRIPTION OF THE DRAWINGS</h2>')
    h.append(P('The drawings are black-and-white labelled-box schematic views and are not to scale. Like reference numerals refer to like parts of the related application. Sub-assembly grouping and order shown in the drawings are proposed.'))
    for f in FIGS:
        if f['kind']=='order': t=f"FIG. {f['fig']} is a chart of proposed assembly order {f['oid']}, {f['title'].lower if False else f['title']}, showing its numbered steps in sequence."
        elif f['kind']=='assembled': t=f"FIG. {f['fig']} is a proposed assembled view of factory system 100 showing sub-assemblies SA-1 to SA-{len(D.SAS)} and their numerals."
        elif f['kind']=='inter_mech': t=f"FIG. {f['fig']} is a proposed interconnection map of the carrying, mounting and material links between sub-assemblies."
        elif f['kind']=='inter_ctrl': t=f"FIG. {f['fig']} is a proposed interconnection map of control layer 128 and energy system 700 to each sub-assembly."
        else: t=f"FIG. {f['fig']} is a proposed sub-assembly view of {f['sid']}, {f['name'].lower}, showing top part {f['refs'][0]} and its parts {', '.join(f['refs'][1:]) or 'none'}."
        h.append(f'<p>{e(t)}</p>')
    h.append('<h2>DETAILED DESCRIPTION</h2>')
    h.append('<h3>1. Conventions</h3>')
    h.append(P('Entries name kinds of parts and materials as examples, not limits. "Made of / kind" is given where the related application gives it. Where a step is marked "from PPA-19 order" it restates an order already given in the related application; where marked "the words" it follows record; other steps are PROPOSED. Any step may be reordered where the parts allow, and any optional part may be left out.'))
    h.append('<h3>2. Parts list</h3>')
    h.append(P('The parts list below is keyed to the reference numerals of the related application, in numeral order, with the proposed sub-assembly of each part.'))
    sa_by = {r:s[0] for s in D.SAS for r in s[2]}; sa_by['100']='top level'
    h.append('<table><tr><th>No.</th><th>Ref.</th><th>Part</th><th>Where it goes</th><th>What it does</th><th>Made of / kind</th><th>Sub-assembly (proposed)</th></tr>')
    for i,r in enumerate(sorted(T, key=int)):
        p=T[r]
        h.append(f"<tr><td>{i+1}</td><td>{r}</td><td>{e(p['name'])}</td><td>{e(p['where'])}</td><td>{e(p['does'])}</td><td>{e(p['made'])}</td><td>{sa_by[r]}</td></tr>")
    h.append('</table>')
    h.append('<h3>3. Sub-assemblies (PROPOSED grouping)</h3>')
    h.append(P('The parts are grouped into the following proposed sub-assemblies. Each sub-assembly is shown in its own figure, with its top part above and its member parts below.'))
    h.append('<table><tr><th>Sub-assembly</th><th>Name</th><th>Parts (numerals)</th><th>Count</th><th>FIG.</th></tr>')
    for f in FIGS:
        if f['kind']=='sa':
            h.append(f"<tr><td>{f['sid']}</td><td>{e(f['name'])}</td><td>{', '.join(f['refs'])}</td><td>{len(f['refs'])}</td><td>{f['fig']}</td></tr>")
    h.append('</table>')
    h.append('<h3>4. Proposed assembly orders</h3>')
    h.append(P('Each order below is a PROPOSED numbered sequence. Each step names the parts it uses by numeral. The same order is drawn as a chart in the figure given.'))
    for f in FIGS:
        if f['kind']!='order': continue
        h.append(f"<p><strong>Order {f['oid']}: {e(f['title'])} (FIG. {f['fig']})</strong></p><ol>")
        for txt,tag in f['steps']:
            t = ' <em>[from PPA-19 order]</em>' if tag=='P19' else ' <em>[the words, #301]</em>' if tag=='JW' else ''
            h.append(f'<li>{e(txt)}{t}</li>')
        h.append('</ol>')
    h.append('<h3>5. Interconnection of the sub-assemblies (PROPOSED)</h3>')
    for a,b,lab in D.LINKS_MECH:
        h.append(P(f'{a} ({e(sa_of(a)[1].lower)}) connects to {b} ({e(sa_of(b)[1].lower)}) by {e(lab)}.'))
    h.append(P('Control layer 128 with the ask-first supervision of SA-6 coordinates each sub-assembly over the shared link, and energy system 700 supplies each powered sub-assembly from at least two sources rerouted around a failure. Mechanical stop 600 of SA-7 does not depend on the control layer to trip; its link is a trip demand only, and the last part of its path is mechanical.'))
    h.append('<h3>6. General provisions</h3>')
    h.append(P('The apparatus is disclosed for civilian work. Flying work units are operated within the aviation rules that apply where they fly and carry no weapon. Work that must hold machine-tool or metrology tolerances uses bought precision tools 152 rather than printed parts. Features of one order or sub-assembly may be combined with those of another unless the combination is clearly impossible. The parts list, groupings and orders are examples and do not limit the related application.'))
    h.append('<h2>ABSTRACT</h2>')
    h.append(f'<p>Build detail for a modular self-building factory system 100: a numbered parts list of {len(T)} parts keyed to the reference numerals of related provisional application {P19}, {len(D.SAS)} proposed sub-assemblies, and {NORD} proposed numbered assembly orders, covering work units, road-legal sections and interlocks, coupler and kits, hive, construction set, control layer and supervision, mechanical stop, energy system, aerial carrier, driver units, small flying work units, space-capable cluster, stacked memory packages, coastal add-ons, waste-feedstock loop and mobile kit modules.</p>')
    h.append('</body></html>')
    s='\n'.join(h)
    return s

def write_spec:
    s = spec_html
    hp = SCR/'PPA-20D-spec.html'; hp.write_text(s, encoding='utf-8'); hp.chmod(0o600)
    p = OUT/'PPA-20D-specification.pdf'; chrome(hp, p); return p, s

def main:
    dp = write_drawings
    sp, s = write_spec
    nd = len(PdfReader(str(dp)).pages); ns = len(PdfReader(str(sp)).pages)
    tot = nd+ns
    fee = tot > 100
    print('drawings', nd, 'spec', ns, 'total', tot, 'sizefee', fee)
    import json
    json.dump(dict(title=TITLE, docket=DOCKET, spec=ns, drw=nd, figs=N, nord=NORD, total=tot, fee=fee,
        parts=len(T), sas=len(D.SAS), steps=sum(len(o[2]) for o in D.ORDERS)), open(SCR/'counts.json','w'), indent=1)
main

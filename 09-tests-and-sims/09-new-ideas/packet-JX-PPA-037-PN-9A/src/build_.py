""" /  update of PN-9A (JX-PPA-037): adds #380 Rubik's-cube light-trap rooms.
Run from this src/ folder after figs.py. Edits only this packet folder. Never touches filed PN-8 packets."""
import json,os,re,subprocess,markdown,shutil,datetime
PK='../'
NOW=subprocess.run(['date','+%A, %B %-d, %Y, about %-I:%M %p PT (America/Los_Angeles)'],capture_output=True,text=True).stdout.strip
def html(md,title):
    css='body{font-family:"Times New Roman",serif;font-size:11.5pt;line-height:1.45;margin:22mm 20mm}table{border-collapse:collapse;font-size:8.6pt;width:100%}td,th{border:1px solid #777;padding:2px 4px;vertical-align:top}th{background:#eee}h1{font-size:15pt}h2{font-size:12.5pt}h3{font-size:11.5pt}pre{white-space:pre-wrap;border:1px solid #999;padding:4px;font-size:10pt;background:#f6f6f6}'
    return f'<html><head><meta charset="utf-8"><title>{title}</title><style>{css}</style></head><body>'+markdown.markdown(md,extensions=['tables','fenced_code'])+'</body></html>'
def pdf(md,path,title):
    hd=os.path.join(os.path.dirname(path),'src',os.path.basename(path).replace('.pdf','.html'))
    open(hd,'w').write(html(md,title)); subprocess.run(['google-chrome','--headless','--no-sandbox','--disable-gpu','--no-pdf-header-footer',f'--print-to-pdf={path}',hd],capture_output=True)
    os.chmod(hd,0o600); os.chmod(path,0o600)
    return pages(path)
def pages(path):
    return int([l for l in subprocess.run(['pdfinfo',path],capture_output=True,text=True).stdout.splitlines if l.startswith('Pages')][0].split[1])

# ---------- the words (verbatim, from WORDS-MASTER.txt) ----------
W={
'':('','.'),
'':('','.'),
'':('','.'),
'':('','.'),
'':('','.'),
'':('','... , ...'),
}
def q(k,lead=False): return ('"... ' if lead else '"')+W[k][1]+f'" ({k}, {W[k][0]})'

# ---------- new claims 19-29 (AWAITING APPROVAL) ----------
NEWC=[
('19','A light-trap room structure comprising: a plurality of rooms, each room having walls and a door; and, in each room, at least one catch element selected from a prism, a reverse prism, a holdgate and a PIN photodiode, positioned to catch and register light that was separated by a prism and not delivered to its output, so that the leftover light is contained within the room; wherein the door of each room is openable to pass data between that room and a neighbouring room.',['','','','']),
('20','The room structure of claim 19, wherein at least one of the rooms slides relative to a neighbouring room.',['','']),
('21','The room structure of claim 19, wherein at least one of the rooms spins.',['','']),
('22','The room structure of claim 19, wherein the rooms are cubes in a three-dimensional array, and the rooms slide, spin, or both slide and spin, in more than one direction, as the cubes of a Rubik\'s cube do.',['','','']),
('23','The room structure of claim 19, wherein each room contains its own setup of catch elements, tailored to the function of that room.',['']),
('24','The room structure of claim 19, wherein every room contains the same setup of catch elements.',['']),
('25','The room structure of claim 19, wherein each room has a plan selected from a cube, a hex, a honeycomb, a capsule and a hex-capsule, and the room is hollow or solid.',['']),
('26','The room structure of claim 19, further comprising channels or tunnels through at least one of the rooms.',['']),
('27','The room structure of claim 19, wherein the walls of a room are clear, opaque, or clear in part and opaque in part, and the room has light reflectors placed at chosen points.',['']),
('28','The room structure of claim 19, wherein the catch element is a PIN photodiode that takes stray light in the room and a registered-light output reports the light caught.',['','']),
('29','The computing unit of claim 1, further comprising the room structure of claim 19 placed at the optical edge block, so that light separated by a prism of the optical edge block and not delivered to its output is caught and registered in the rooms.',['','','']),
]

# ---------- spec ----------
sp=open('PN-9A-spec.md').read
open('/tmp/PN-9A-spec.pre-.md','w').write(sp)
def sub(old,new,count=1):
    global sp
    assert sp.count(old)>=1,old[:60]
    sp=sp.replace(old,new,count)
# title
OLDT='and altermagnetic hold, record and sensing layers'
assert sp.count(OLDT)==1
sp=sp.replace(OLDT,'altermagnetic hold, record and sensing layers, and Rubik\'s-cube light-trap rooms')
# numerals range
sub('Reference numerals in this application are 9101-9262','Reference numerals in this application are 9101-9294')
# summary
sub('Spare units sit inside, and altermagnetic layers hold state, keep records and sense. The unit is offered',
    'Spare units sit inside, and altermagnetic layers hold state, keep records and sense. Rooms with doors, each holding prisms, holdgates or PIN diodes, trap and register stray light, and may slide, spin and take several shapes (section 6.14), in words: '+q('')+' The unit is offered')
# drawings list
sub('- FIG. 16: the light path without store-and-feed stages, and a diode on a necessary wire.',
    '- FIG. 16: the light path without store-and-feed stages, and a diode on a necessary wire.\n- FIG. 17: Rubik\'s-cube rooms with doors, sliding and spinning, tailored and same-setup rooms, and the rooms at the unit edge.\n- FIG. 18: one light-trap room with its prisms, holdgate, PIN catch point, reflectors, walls and channel, and the kept room plans.')
# new section 6.14 + renumber
new614=f'''### 6.14 Rubik's-cube light-trap rooms (FIG. 17, FIG. 18)
The words on the cube idea: {q('',True)} The cube floorplan that followed is in the incorporated application JX-PPA-034. On trapping light: {q('')} On the rooms: {q('')} On shapes and walls: {q('')} On diodes: {q('',True)}

- **Room structure.** A room structure 9270 is a set of rooms 9271 laid out like the small cubes of a Rubik's cube, in a three-dimensional array (FIG. 17). Each room has room walls 9272 and a room door 9273.
- **Light trap.** Light split by a prism 9171 may leave leftover light 9284 that is not delivered to its output. Each room holds at least one of: a catch prism in the room 9274, a catch reverse prism in the room 9275, a holdgate 9276 (the hold-then-release gate of the incorporated applications) and a PIN photodiode at the room catch point 9277 (FIG. 18). The element catches and registers the leftover light. The walls contain it in the room, so it does not pass into the next room. A registered-light output 9285 reports what was caught.
- **Doors.** The room doors 9273 open to pass data between rooms.
- **Movement.** Rooms slide in a slide direction 9278 and spin in a spin direction 9279, in all ways, as the cubes of a Rubik's cube do.
- **Own setup or same setup.** A room with its own setup 9292 holds the catch elements best suited to its function; the owner prefers this ("", , ). Rooms with the same setup 9293 hold one setup of the same type in every room. Both are kept as versions.
- **Shapes.** The plans kept are the cube room plan 9287, hex room plan 9288, honeycomb room plan 9289, capsule room plan 9290 and hex-capsule room plan 9291, each hollow (hollow core of room 9286) or solid.
- **Channels and walls.** A channel or tunnel through the room 9280 may be used. A wall may have a clear wall portion 9282, an opaque wall portion 9283, or both, with a light reflector at a chosen point 9281.
- **Diodes.** A PIN photodiode (9277) in each room takes stray light.
- **Placement in the unit.** The rooms may sit at the edge optics block (room structure at the unit edge optics block 9294, FIG. 17), where the prism 9171 and reverse prism 9172 of section 6.5 split and recombine the light. The cube idea is applied to everything to see if it helps (); the rooms may be used wherever light moves in the unit. The lightly gelled "water cube" of section 6.4 is a different part: it is a heat buffer and not a room.

**Model figures (simulation only; nothing has been bench tested).** All figures in this section are first-order model estimates from a lumped integrating-cavity light balance, not ray tracing, with assumed inputs, shown as worst / mid / best. They are not measured results.

Stray light caught and registered on the room's PIN, and the leak into the next room, for a cube room with no extra reflector (1,440 room configurations were swept):

| Wall of the room | Caught | Leak into next room |
|---|---|---|
| clear, uncoated | 1 / 1 / 1 % | −3.2 / −3.2 / −3.3 dB |
| opaque black | 2 / 2 / 2 % | −39.9 / −50.0 / −60.1 dB |
| opaque metal | 18 / 25 / 31 % | −30.7 / −39.3 / −48.3 dB |
| opaque white diffuse | 18 / 28 / 36 % | −20.7 / −28.7 / −37.6 dB |
| clear core with reflective shell | 20 / 28 / 36 % | −30.3 / −38.7 / −47.6 dB |
| clear core with mirror-coated shell | 24 / 32 / 39 % | −19.4 / −28.1 / −37.2 dB |

Reflector placement on a clear cube room:

| Reflectors at | Caught |
|---|---|
| none | 1 / 1 / 1 % |
| all faces | 18 / 25 / 31 % |
| faces but not corners and edges | 10 / 12 / 13 % |
| corners only | 2 / 2 / 2 % |
| the catch point only | 2 / 4 / 6 % |
| all faces and the catch point | 30 / 57 / 73 % |

Room plan, with a clear core, a mirror-coated shell and a reflector at the catch point:

| Room plan | Caught | Leak into next room |
|---|---|---|
| capsule | 52 / 74 / 83 % | −19.7 / −31.1 / −42.4 dB |
| hex-capsule | 40 / 67 / 80 % | −20.6 / −31.3 / −42.3 dB |
| cube | 38 / 66 / 80 % | −20.4 / −31.0 / −42.0 dB |
| hex and honeycomb | 35 / 63 / 78 % | −20.9 / −31.4 / −42.2 dB |

- **Channels and hollow cores.** Open channels through a capsule room (2 % opening) lower the share caught from 52 / 74 / 83 % to 42 / 64 / 74 %. A 15 % hollow core lowers it from 52 / 74 / 83 % to 47 / 72 / 82 %.
- **Energy back.** The caught light returns only 0.03 / 0.22 / 0.92 % of the optical link energy, so the value of the rooms is clean signals and registered light, not power.
- **Doors and hops.** In a model of 512 rooms, a lattice of hex-prism rooms with 8 doors each gives a mean of 5.38 door-to-door hops against 6.0 for a cube lattice with 6 doors (−10.4 %).
- **Move time.** A mechanical room turn or slide is assumed to take 10-100 ms. That fits changes that take seconds (workload phase 0.5-10 s, compaction cadence 0.6-6.4 s) but not a per-layer read window (0.14-1.4 ms) or a per-token step (5-50 ms). In the model, mechanical turning inside a sealed processor package is a loss, and is neutral to useful at rack and tray level.

'''
for old,newn in [('6.18','6.19'),('6.17','6.18'),('6.16','6.17'),('6.15','6.16'),('6.14','6.15')]:
    sub(f'### {old} ',f'### {newn} ')
sub('### 6.15 Package sizes',new614+'### 6.15 Package sizes')
# materials row
sub('| Altermagnetic layers | CrSb-class films on hot sides; MnTe-class on cooled sides |','| Altermagnetic layers | CrSb-class films on hot sides; MnTe-class on cooled sides |\n| Room walls | clear glass or silicon nitride, opaque material, or both, with reflectors at chosen points |')
# numerals
rows=''.join(f'| {k} | {v} |\n' for k,v in __import__('figs').NUM.items if 9270<=k<=9294)
sub('| 9262 | diode on necessary wire |\n','| 9262 | diode on necessary wire |\n'+rows)
# claims
claims_txt=''.join(f"{c[0]}. {c[1]}\n\n" for c in NEWC)
i=sp.index('\n## 8. ABSTRACT')
sp=sp[:i].rstrip('\n')+'\n\n'+claims_txt.rstrip('\n')+'\n'+sp[i:]
# abstract
sub('The unit is one rung of a ladder of selectable versions, and every lower version stays available.',
    'Rooms with doors, each holding prisms, holdgates or PIN diodes, trap and register stray light. The unit is one rung of a ladder of selectable versions, and every lower version stays available.')
ab=sp.split('## 8. ABSTRACT')[1]
print('abstract words',len(ab.split))
open('PN-9A-spec.md','w').write(sp); os.chmod('PN-9A-spec.md',0o600)
psp=pdf(sp,os.path.abspath(PK+'PN-9A-specification.pdf'),'PN-9A specification')
print('spec pages',psp)

# ---------- drawings ----------
subprocess.run(['google-chrome','--headless','--no-sandbox','--disable-gpu','--no-pdf-header-footer',f'--print-to-pdf={os.path.abspath(PK+"PN-9A-drawings.pdf")}','PN-9A-drawings.html'],capture_output=True)
os.chmod(PK+'PN-9A-drawings.pdf',0o600)
sheets=pages(PK+'PN-9A-drawings.pdf'); print('drawing sheets',sheets)
tot=psp+sheets
# ---------- meta ----------
meta=json.load(open('meta.json')); meta['spec_pages']=psp; meta['drawing_sheets']=sheets
meta['claims']=[c for c in meta['claims'] if int(c[0])<=18]+[list(c) for c in NEWC]
meta['claims_status']={'1-18':'APPROVED by project in chat, , ','19-29':'AWAITING APPROVAL IN CHAT (asked for by : own independent claim 19 plus dependents)'}
json.dump(meta,open('meta.json','w'),indent=1); os.chmod('meta.json',0o600)

# ---------- claim review ----------
cr=open(PK+'PN-9A-claim-review.md').read
cr=re.sub(r'^Tuesday.*?These 18 claims are \*\*not approved yet\*\*\. To approve, project says in chat, for example, "Approve all PN-9A claims", or "Approve 1-9, drop 10-13"\. Changes and drops are recorded here\.',
 f'{NOW}. **Approval is taken in chat, not by ticking boxes**, as with PN-8A, PN-8BC and PN-8D (). **Claims 1-18 were approved by project in chat** (, : "I approve pn9a claims."). **Claims 19-29 (the Rubik\'s-cube rooms, #380) are new and are NOT approved yet.** requested for them in  ("Yes, add the Rubik\'s cube rooms to PN-9A before filing", ) and set their shape in  ("Whatever you think is best", ): claim 19 stands on its own as an independent claim, claims 20-28 are dependent on it for the variations, and claim 29 ties it to claim 1. Provisionals carry no claim fees. To approve, say in chat, for example, "Approve claims 19-29", or "Approve 19-27, drop 28". Changes and drops are recorded here.',cr,count=1,flags=re.S|re.M)
assert 'Claims 19-29' in cr
cr=cr.replace('**Status: AWAITING YOUR APPROVAL IN CHAT**','**Status: APPROVED by project in chat (, )**')
cr=cr.replace('**Status: APPROVED by project in chat (, )**','**Status: AWAITING YOUR APPROVAL IN CHAT**') if False else cr
marker='## Note on the altermagnet claims (10-13)'
add='\n'
for c in NEWC:
    kind='INDEPENDENT claim' if c[0]=='19' else ('Dependent on claim 1 and claim 19 (ties the rooms to the main claim)' if c[0]=='29' else 'Dependent on claim 19')
    add+=f"## Claim {c[0]} (NEW; {kind})\n\n> {c[1]}\n\n**Your words:**\n\n"+''.join(f"- {q(t)}\n" for t in c[2])+"\n**Status: AWAITING YOUR APPROVAL IN CHAT (Approve / Change / Drop)** — not approved.\n\n"
add+='''## Notes on the new claims 19-29
- Claim 19 is independent and does **not** require any motion, so that it keeps its width if the sliding, spinning and cube-array claims (20-22) are narrowed. Motion is in the dependents 20-22, as named it ("Sliding cubes, spinning, doors opening").
- Tailored rooms (claim 23) are the preferred version (""). The same-setup version (claim 24) is the lower tier named; the buyer-option rule keeps both.
- **Prior art to read before approving 20-22:** a 2013 public abstract (Chidambaram, Kandemir, Das, Penn State, ASPLOS 2013 WACI session) proposes a processor built as a Rubik's cube whose layers rotate to move cores and caches, with optical tile links. It is not a light-trap room and has no catch elements, but it crowds the "rotate / slide / cube array" claims 20-22. See the prior-art check, rows 11-14.
- The words "comb" () is read as honeycomb in claim 25. Say so if intended something else.
- Not in these claims: the optional own settings (mirror-coating type, light funnel, baffles, switched doors, room-score weights, move-time rule). They sit in the sealed options file as numbered options, not as the invention.
- The heat-activated split-cell use of the rooms (#379,  / ) is held and is not in PN-9A.

'''
cr=cr.replace(marker,add+marker)
open(PK+'PN-9A-claim-review.md','w').write(cr); os.chmod(PK+'PN-9A-claim-review.md',0o600)
pdf(cr,os.path.abspath(PK+'PN-9A-claim-review.pdf'),'PN-9A claim review')

# ---------- filing card ----------
title="PN-9A — Single-unit stacked processor (crystal unit) and its build-chain ladder: hex and hex-capsule stacked body with hollow coolant core, textured interlayer tunnels, gelled water burst buffer, prism and reverse-prism edge optics, memory-cooling layer, multi-side pad power feed, spare units, altermagnetic hold, record and sensing layers, and Rubik's-cube light-trap rooms"
old_title_spec="Single-unit stacked processor"
boxes=[('Application type','Provisional application for patent (35 U.S.C. 111(b))'),('Title of invention',title),('Attorney docket number','JX-PPA-037'),
('Inventor given name','project'),('Inventor middle initial','A.'),('Inventor family name','project'),('Inventor residence (city, state, country)','California, US'),
('Applicant','the project (inventor-applicant)'),('Entity status','Micro entity (certify on PTO/SB/15A)'),('Correspondence address','Your home address (until counsel\'s office or a PO box is set up)'),
('Domestic benefit / foreign priority','None. The specification incorporates the 32 filed provisionals by reference; this application takes its own filing date.'),
('Fee code and amount','3005 provisional filing fee, micro entity: $65.00'),
('Upload 1: document description','Specification'),('Upload 1: file',f'PN-9A-specification.pdf ({psp} pages, 29 claims)'),
('Upload 2: document description','Drawings-only black and white line drawings'),('Upload 2: file',f'PN-9A-drawings.pdf ({sheets} sheets, 18 figures)'),
('Upload 3: document description','Certification of Micro Entity Status (Gross Income Basis) — PTO/SB/15A'),('Upload 3: file','your signed SB/15A (you sign it yourself)'),
('Total sheets for the size fee',f'{psp} + {sheets} = {tot} sheets (the SB/15A is not counted)'),
('Size-fee note',f'{tot} sheets is under 100, so the 3085 size fee ($90 micro per extra 50 sheets) is not due')]
fc=f"""# Patent Center filing card — JX-PPA-037 (PN-9A)

{NOW}. **Draft packet only. Nothing has been filed, sent or paid.** Updated for  /  (Rubik's-cube rooms added). Claims 1-18 are approved (). **Claims 19-29 are new and wait for your Approve / Change / Drop in chat. File only after that.**

## Totals
- Specification PDF: **{psp} pages**, 29 claims (was 14 pages, 18 claims)
- Drawings PDF: **{sheets} sheets** ({sheets} figures; was 16)
- Size-fee count: **{tot} sheets**, under 100, so no size fee
- Fee with micro certification: **$65.00** (code 3005); no per-claim fees on a provisional

## Boxes (copy each block)
"""
for b,v in boxes: fc+=f"**{b}**\n```\n{v}\n```\n"
fc+="""
## Micro entity (PTO/SB/15A)
- You certify the gross-income basis: you, and anyone you have assigned rights to, are under the USPTO gross-income limit for the prior calendar year. You have not been named on more than 4 earlier non-provisional applications; provisionals do not count. You hold no obligation to assign to a company over the limit.
- Sign it yourself, download it from uspto.gov (form PTO/SB/15A), and upload it with the filing. If you cannot certify, the small-entity fee applies instead.

## Fees (USPTO fee schedule, as checked on Nov 30, 2026)
- 3005 provisional filing fee: $65.00 micro
- 3085 size fee: $90.00 micro per extra 50 sheets over 100 (not due here)

Confirm both at https://www.uspto.gov/learning-and-resources/fees-and-payment/uspto-fee-schedule when filing.

## Do not upload
The claim-review sheet, prior-art check, README, held list or this card.

## Before you press Submit
1. Approve, change or drop claims 19-29 in chat (claims 1-18 are already approved).
2. Check that the title box matches the specification title (the title now ends with "and Rubik's-cube light-trap rooms").
3. Make sure the held items (HELD-FOR-COUNSEL.md) are **not** in any upload; they are not in these PDFs.
"""
open(PK+'PN-9A-filing-card.md','w').write(fc); os.chmod(PK+'PN-9A-filing-card.md',0o600)
pdf(fc,os.path.abspath(PK+'PN-9A-filing-card.pdf'),'PN-9A filing card')

# ---------- prior-art check ----------
pa=open(PK+'PN-9A-prior-art-check.md').read
rows14='''| 11 | Chidambaram, Kandemir, Das, "Redefining the term 'Reconfigurable-Chips': Unsolving the Rubik's Cube" (Penn State; ASPLOS 2013 WACI session abstract; PDF dated Jan 2013) | a processor built as a 3D n×n×n Rubik's cube whose layers rotate to re-place core, cache and GPU tiles; optical (VCSEL/PIN) tile links | claims 20-22 (sliding, spinning, cube array) | it has no light-trap rooms, no prism / reverse prism / holdgate / PIN catch element per room and no stray-light containment; claim 19 and 23-28 are not shown. Claims 20-22 are crowded and lean on 19 |
| 12 | US 11,217,713 B2; US 11,391,627 (Ciena); US 8,025,444; US 2003/0198441 | stray-light absorbers, dummy photodiodes and light-blocking resin inside photonic chips and optical modules | claims 19, 27, 28 | rooms in an array with doors, each room holding its own catch prism, reverse prism, holdgate or PIN diode and registering the light |
| 13 | US 11,156,815 (concentrator on photodiode); US 9,772,398; EP 4,209,832 | a light concentrator bonded to a photodiode; crosstalk-dominated photodiodes switched out | claims 27-28 | catch elements per room; reflectors placed at chosen points of room walls |
| 14 | US 2020/0285524 (Google); US 2006/0062512; US 11,937,030 | reconfigurable building blocks routed by optical circuit switches; reconfigurable chip-to-chip optical links | doors passing data between rooms (claim 19) | doors between light-trap rooms that also contain the leftover light |

'''
pa=pa.replace('\n**Disclosure check:**',rows14.rstrip('\n')+'\n\n**Disclosure check:**',1) if '**Disclosure check:**' in pa else pa
# the table rows must be contiguous with the table: insert right after row 10
idx=pa.index('| 10 |'); end=pa.index('\n',idx)
pa=pa.replace(rows14.rstrip('\n')+'\n\n**Disclosure check:**','**Disclosure check:**')
pa=pa[:end+1]+rows14.rstrip('\n')+'\n'+pa[end+1:]
pa=pa.replace('**Strength (first look):**',f'*Rows 11-14 added {NOW} for the Rubik\'s-cube rooms (claims 19-29): three quick searches on generic topic words, no claim text; not a full search. counsel should run the formal search.*\n\n**Strength (first look):**')
pa=pa.rstrip('\n')+'\n**Rooms (claims 19-29):** claim 19 reads as a combination not seen in one reference (per-room catch elements with doors in a room array). Claims 20-22 are crowded by row 11. Claims 25-28 are narrow and lean on 19.\n'
open(PK+'PN-9A-prior-art-check.md','w').write(pa); os.chmod(PK+'PN-9A-prior-art-check.md',0o600)
pdf(pa,os.path.abspath(PK+'PN-9A-prior-art-check.pdf'),'PN-9A prior-art check')

# ---------- README ----------
rd=f"""# PN-9A (JX-PPA-037) — draft provisional packet, NOT FILED

{NOW}. . Built from the - runs; **updated  /  with the Rubik's-cube light-trap rooms (#380)**. No filed packet was changed. Pre-update backup: ../backups-pn9a/packet-JX-PPA-037-PN-9A-pre--20261201-173701/

| File | Upload? |
|---|---|
| PN-9A-specification.pdf ({psp} pages, 29 claims) | YES, as "Specification" |
| PN-9A-drawings.pdf ({sheets} sheets) | YES, as "Drawings-only black and white line drawings" |
| your signed PTO/SB/15A | YES, if you certify micro |
| PN-9A-claim-review.md / .pdf | no (approve in chat) |
| PN-9A-filing-card.md / .pdf | no (copy the boxes) |
| PN-9A-prior-art-check.md / .pdf | no |
| HELD-FOR-COUNSEL.md | no |
| src/ (spec markdown, SVG figures, generators) | no |

Claims 1-18 approved (). Claims 19-29 (rooms) wait for Approve / Change / Drop in chat.
Total {tot} sheets, so no size fee. Fee: $65 micro (code 3005). Next free docket after this one: JX-PPA-038.
"""
open(PK+'README.md','w').write(rd); os.chmod(PK+'README.md',0o600)
print(json.dumps(dict(psp=psp,sheets=sheets,tot=tot)))

import re,csv,json,os,subprocess,hashlib,glob
from lib import Q,H,logmsgs
from pg import pages
import reg
OUT='/workspace/legal/09-new-ideas/fsb-compare-/'
LEG='/workspace/legal/'
# ---------- spec metadata
base=[l.split(None,1) for l in open(LEG+'09-new-ideas/filed-check-/SHA256-FILED-PDFS-READ.txt')]
paths={}
for sh,p in base:
    p=p.strip; paths[os.path.basename(p).split('-specification')[0]]=(sh,p)
chk={r[0]:r for r in list(csv.reader(open(LEG+'09-new-ideas/filed-check-/FILED-CHECK--PARENT.csv')))[1:]}
rh={r[3]:r for r in list(csv.reader(open(LEG+'09-new-ideas/filed-check-/PATENT-CENTER-RECEIPT-HISTORY-.csv')))[1:]}
def pdfpages(p): return int([x for x in subprocess.check_output(['pdfinfo',p],text=True).splitlines if x.startswith('Pages')][0].split[1])
SPEC={}
for k,(sh,p) in paths.items:
    app=chk[k][1]
    t1=pages(k)[1]
    m=re.search(r'(?:Docket:|[Aa]ttorney docket number:)\s*([A-Z]{2}-[A-Z0-9-]+)',t1)
    SPEC[k]=dict(key=k,app=app,docket=m.group(1) if m else '',rh_docket=rh[app][2],sha=sh,path=p,pages=pdfpages(p),rh_date=rh[app][1])
assert hashlib.sha256(open(SPEC['PPA-FS-B']['path'],'rb').read).hexdigest==SPEC['PPA-FS-B']['sha']
assert SPEC['PPA-FS-B']['sha'].startswith('6f4b9a68588723d9')
FSB=SPEC['PPA-FS-B']
OTHERS=[k for k in reg.ORDER]
assert len(OTHERS)==33 and 'PPA-FS-B' not in OTHERS
# identification basis
def idbasis(k):
    p=SPEC[k]['path']
    if '10-filing-packet' in p:
        return 'named as upload file in 10-filing-packet/FILING-PACKET-INDEX.md; sha256 equals 10-filing-packet/SHA256SUMS.txt'
    if k in ('PPA-16','PPA-18'):
        return 'path used by earlier filed-check; folder also holds PPA-16/18-specification.pdf and COMBINED-upload-set.pdf; which one was uploaded is not recorded on disk (quotes also tested in those alternates)'
    if k in ('PPA-17',):
        return 'path used by earlier filed-check (ppa-17 packet folder); page count 56'
    if k in ('PPA-20C','PPA-20A','PPA-20B'):
        return 'path used by earlier filed-check (v2 file); v1 file of same name also on disk; which was uploaded is not recorded on disk (quotes also tested in v1)'
    return 'path used by earlier filed-check; single spec PDF in its packet folder; no sha recorded at filing'
ALT={'PPA-16':[('PPA-16-specification.pdf (21p)','alt/PPA-16-spec.txt'),('PPA-16-COMBINED-upload-set.pdf (62p)','alt/PPA-16-combined.txt')],
     'PPA-18':[('PPA-18-specification.pdf (11p)','alt/PPA-18-spec.txt'),('PPA-18-COMBINED-upload-set.pdf (26p)','alt/PPA-18-combined.txt')],
     'PPA-20C':[('PPA-20C-specification.pdf v1 (47p)','alt/PPA-20C-v1.txt')],
     'PPA-20A':[('PPA-20A-specification.pdf v1 (26p)','alt/PPA-20A-v1.txt')],
     'PPA-20B':[('PPA-20B-specification.pdf v1 (24p)','alt/PPA-20B-v1.txt')]}
def norm(s): return re.sub(r'\s+','',s)
ALTTXT={}
def alt_check(k,text):
    if k not in ALT: return ''
    res=[]
    for nm,f in ALT[k]:
        if f not in ALTTXT: ALTTXT[f]=norm(open(OUT+f).read)
        if norm(text) in ALTTXT[f]: res.append(f"{nm}: text present")
        else:
            if f+'#w' not in ALTTXT: ALTTXT[f+'#w']=re.sub(r'\s+',' ',open(OUT+f).read)
            ws=text.split; sh=[' '.join(ws[i:i+4]) for i in range(max(1,len(ws)-3))]
            frac=sum(1 for x in sh if x in ALTTXT[f+'#w'])/len(sh)
            res.append(f"{nm}: exact string NOT found; {int(round(frac*100))}% of its 4-word sequences found (table cells may extract in a different order)")
    return '; '.join(res)
# ---------- resolve registry
def resolve(spec,pg,st,en):
    s,p,t=Q(spec,pg,st,en); return t
R=[]
for e in reg.E:
    fsb=[(q[0],resolve('PPA-FS-B',*q)) for q in e['fsb']]
    oth={}
    for k,lst in e['others'].items:
        assert k in SPEC,k
        oth[k]=[]
        for x in lst:
            if len(x)==5:
                kind,pg,st,en,_=x
                t=open(OUT+f'txt/{k}.txt').read
                parts=re.split(r'=====PAGE (\d+)=====',t)
                d={int(parts[i]):re.sub(r'\s+',' ',parts[i+1]) for i in range(1,len(parts),2)}
                p=d[pg]; a=p.find(st); a2=p.find('The words:',a); b=p.find(en,a2)
                assert a>=0 and a2>=0 and b>=0
                oth[k].append((kind,pg,p[a2:b+len(en)]))
            else:
                kind,pg,st,en=x
                oth[k].append((kind,pg,resolve(k,pg,st,en)))
    R.append(dict(e,fsbq=fsb,oth=oth))
# ---------- title-only mentions
MENT={}
def M(k,pg,st,en): MENT[k]=(pg,resolve(k,pg,st,en))
for k in ['PPA-16','PPA-17','PPA-18','PPA-19','PPA-20A']:
    pass
def tryM(k,pg,st,en):
    try: M(k,pg,st,en)
    except AssertionError as ex: print('MENT fail',k,pg,st,ex)
for k in ['PPA-16','PPA-17','PPA-18','PPA-19','PPA-20A','PPA-20B']:
    for pg in range(1,6):
        t=pages(k)[pg]
        if '64/205,050 Intake cone' in t:
            tryM(k,pg,'64/205,050 Intake cone','indexing release'); break
for k in ['PN-8A','PN-8BC','PN-8D','PN-8E1','PN-8E2']:
    for pg in range(1,6):
        t=pages(k)[pg]
        if '64/205,050 Intake cone' in t:
            tryM(k,pg,'64/205,050 Intake cone','(PPA-FS-B)' if '(PPA-FS-B)' in t[t.find('64/205,050 Intake cone'):t.find('64/205,050 Intake cone')+150] else 'indexing release'); break
for k in ['PN-9A','PN-9B']:
    for pg in range(1,6):
        t=pages(k)[pg]
        if 'PPA-FS-B: U.S. Provisional Application No. 64/205,050' in t:
            tryM(k,pg,'PPA-FS-B: U.S. Provisional Application No. 64/205,050','64/205,050'); break
json.dump(MENT,open(OUT+'ment.json','w'),indent=1)
print('mentions',list(MENT))

# ---------- page-label flags
LABELPG={}
for k in OTHERS:
    LABELPG[k]={pg for pg,t in pages(k).items if re.search('optional design choice|optional PROPOSAL',t)}
# ---------- words
LM=logmsgs
def words(tids): return [(t,LM[t]['hdr'].replace(' | America/Los_Angeles',''),LM[t]['text']) for t in tids]
# ---------- method strings per element
GEN=("Searched: the full extracted text of every page of the spec (pdftotext -raw, whitespace-normalized) for the exact words, then for the concept with the patterns listed; every hit was read. ")
METHOD={
'E01':'cone, funnel, taper, tapers, throat, wide intake/opening, converge, nozzle, hopper, intake opening',
'E02':'inner door, door, gate (as door/gate at an intake/throat), airlock, shutter, valve at intake',
'E03':'takeoff, take-off, solid takeoff, short run/stub/straight-through run from a door to a path',
'E04':'store/buffer/cache at or after the inner door, "straight to the path", buffer at the beginning, source>door>path ordering',
'E05':'not assumed complete, partial delivery, incomplete delivery through a door, delivery through the door',
'E06':'index/indexing member, load station, release station, load-index-release, indexable, carousel, turret, revolver, stations',
'E07':'catch, catches, conveyor, conveyer, belt that receives a release',
'E08':'pocketed wheel, wheel with pockets, rotating door, rotary door, revolving door, spin/rotate wheel',
'E09':'holdgate, hold-gate, hold gate, hold-until-change, "semi" (whole word and substring), latch at an inner door',
'E10':'same inner door, tray or rack intake, rack + tray + package system, intake and indexing together',
'E11':'selectable-ratio, gear, gears, chain, crank, shifter, throttle, bicycle, drivetrain, spokes, sprocket, gearbox',
'E12':'pin array, pins, pin-impression, sand, granular, displacement array, pin-screen, sand-screen, jamming',
'E13':'levitation, levitate, maglev, meglev, diamagnetic, magnet float, floating on magnets, magnetic lift',
'E14':'octagon, hub, central hub, circulation, circulate, roundabout, rotary distributor, field-driven, star coupler',
'E15':'giant door, completely open side, open side, open intake, feeder, many straight roads/paths connected',
'E16':'regulator, fuse box, fuse, breaker box, inner-door regulator, admission regulator',
'E17':'push button(s), push-button, buttons not switches, fuse box with buttons',
'E18':'converter, meter, metering, measuring at the door/paths, "wherever it helps"',
'E19':'entry spot(s), designated type, admit only, bit/wave/other type filter at an entry, not admitted converted',
'E20':'prism converter, prism, lens, lenses, optics-and-lenses converter, any combination of converters',
'E21':'thin pins, pins at a station, conduct or redirect energy, measure and send right amounts',
'E22':'photodiode, photodiodes, diode, diodes in combination, bits as light or wave, C-shape lined with diodes',
'E23':'foam, gel, gelled, special foam/gel for conversion',
'E24':'analog (reduce/eliminate/improve/new analog), analog front, analog stage, minimal electronic stage',
'E25':'wall switch, tiny switches, filament(s), piano key(s), strings, spark plug, sparkplug, igniter, vehicle mechanics',
'E26':'mat, mats, "best mats", mats for all',
'E27':'"as combinations in this system only", "standing alone is not the invention", fold-in wording',
}
for e in reg.E:
    assert e['id'] in METHOD,e['id']
# ---------- claim texts in FS-B
fsbtxt=' '.join(pages('PPA-FS-B')[i] for i in range(2,7))
CLAIM={}
ms=list(re.finditer(r'(?<![\w.])(\d{1,2})\. (?=\(?[A-Z])',fsbtxt))
want=1
for i,m in enumerate(ms):
    n=int(m.group(1))
    if n==want:
        end=ms[i+1].start if i+1<len(ms) else len(fsbtxt)
        CLAIM[n]=fsbtxt[m.start:end].strip; want+=1
assert sorted(CLAIM)==list(range(1,29)),sorted(CLAIM)
print('claims',len(CLAIM))

# ---------- drawings
T=json.load(open('drw/text-pass.json'))
IH=json.load(open('drw/image-hashes.json'))
OCR={h:{'c':c} for h,c in json.load(open('drw/manual-captions.json')).items}
def captions_text(t):
    out=[]
    for ln in t.splitlines:
        if re.match(r'^\s*(?:FIG\.?\s*\d+[A-Za-z]?\s*)+$',ln):
            out+=[int(x) for x in re.findall(r'FIG\.?\s*(\d+)',ln)]
    if out: return out
    t2=re.sub(r'\s+',' ',t).strip
    m=re.search(r'((?:FIG\.?\s*\d+[A-Za-z]?\s*)+)$',t2)
    if m: return [int(x) for x in re.findall(r'FIG\.?\s*(\d+)',m.group(1))]
    return []
def captions_ocr(t):
    b=t.split('[bottom]')[-1]
    return [int(x) for x in re.findall(r'FIG\.?\s*(\d+)',b,re.I)]
DR={}
for name,v in T.items:
    n=pdfpages(v['file']); pgs={}
    for p in range(1,n+1):
        x=v['pages'].get(str(p))
        if x:
            pgs[p]=('text',captions_text(x['text']),re.sub(r'\s+',' ',x['text'])[:160])
        else:
            h=(IH.get(name,{}).get(str(p)) or [None])[0]
            r=OCR.get(h)
            if r: pgs[p]=('render',[r['c']],'caption read from a render of the page bottom strip')
            else: pgs[p]=('unread',[],'')
    DR[name]=dict(file=v['file'],pages=n,sha=hashlib.sha256(open(v['file'],'rb').read).hexdigest,pgs=pgs)
def rng(nums):
    nums=sorted(set(nums)); out=[]; i=0
    while i<len(nums):
        j=i
        while j+1<len(nums) and nums[j+1]==nums[j]+1: j+=1
        out.append(f'{nums[i]}' if i==j else f'{nums[i]}-{nums[j]}'); i=j+1
    return ','.join(out)
# hash identity of FS-B sheets in other drawings
fsbh={p:IH['PPA-FS-B'][str(p)][0] for p in (1,2)}
HASHMATCH=[]
for name,v in IH.items:
    if name=='PPA-FS-B': continue
    for pg,hs in v.items:
        for k,h in fsbh.items:
            if hs[0]==h: HASHMATCH.append((name,int(pg),k))
print('hashmatch',HASHMATCH,'ocr pages',len(OCR))

# =============== EMIT ===============
def sp(k): s=SPEC[k]; return f"{k} · {s['app']} · {s['docket']}"
def status(lst): return 'TEXT_ON_TOPIC' if any(x[0]=='ON' for x in lst) else 'RELATED_DIFFERENT_TEXT'
FSBQ_NOTE='local copy of the spec PDF (not the USPTO stored copy)'
G_STAT={}  # (eid,key)->status
for e in R:
    for k in OTHERS:
        G_STAT[(e['id'],k)]=status(e['oth'][k]) if k in e['oth'] else 'NO_TEXT_FOUND'
SHORT={'TEXT_ON_TOPIC':'T','RELATED_DIFFERENT_TEXT':'r','NO_TEXT_FOUND':'·'}
md=[]; A=md.append
A("# FS-B comparison: filed local spec texts, element by element")
A("")
A("Prepared Dec 4, 2026 (America/Los_Angeles). Read-only comparison of local PDF text. No filing, payment, email, Patent Center access, or edit to any PDF was made.")
A("")
A("**Baseline.** FS-B means the LOCAL copy of 64/205,050, docket JX-PPA-FS-B, "+FSB['path']+f", sha256 `{FSB['sha']}`, {FSB['pages']} pages, 28 claims (sha prefix 6f4b9a68588723d9 verified by recomputing the file hash). It is the local copy, not the USPTO stored copy.")
A("")
A("**How to read the status words.** `TEXT_ON_TOPIC` = the quoted sentence names the same parts or steps as the FS-B element. `RELATED_DIFFERENT_TEXT` = a sentence that shares some words or a neighbouring idea but is a different statement; it is quoted so you can compare it, and it is not called the same. `NO_TEXT_FOUND` = after the search described under each element, no sentence in that spec's extracted text describes the element. These words describe what the text contains. They are not legal conclusions.")
A("")
A("**Method.** For each of the 33 other local specs, every page was extracted with pdftotext (raw mode, whitespace normalized; layout mode for tables). Each element was searched by its exact words and by the concept patterns listed under the element; every hit was read. Every quote below was copied from that extracted text and checked as an exact substring of the page text it cites (page = PDF page number in that file). Quotes marked *layout text* come from the layout-mode extraction of a page whose raw order is interleaved. Ledger FILED columns, auto term-match output and row lists were not used as evidence. Drafts and unfiled spec.md files were not used.")
A("")
A("## 0. One-page matrix (T = TEXT_ON_TOPIC, r = RELATED_DIFFERENT_TEXT, · = NO_TEXT_FOUND)")
A("")
hdr="| spec | "+" | ".join(e['id'] for e in R)+" |"
A(hdr); A("|"+"---|"*(len(R)+1))
for k in OTHERS:
    A(f"| {k} | "+" | ".join(SHORT[G_STAT[(e['id'],k)]] for e in R)+" |")
A("")
A("Element key: "+"; ".join(f"{e['id']} {e['title']}" for e in R)+".")
A("")
# ---- 1 PDFs
A("## 1. PDFs used (specification PDFs)")
A("")
A("| spec | application | docket printed in PDF p1 | docket in Patent Center receipt list | pages | sha256 | how this file was identified | path |")
A("|---|---|---|---|---|---|---|---|")
for k in ['PPA-FS-B']+OTHERS:
    s=SPEC[k]
    A(f"| {k} | {s['app']} | {s['docket']} | {s['rh_docket']} | {s['pages']} | `{s['sha']}` | {idbasis(k) if k!='PPA-FS-B' else 'named as upload file in FILING-PACKET-INDEX.md; sha equals SHA256SUMS.txt; also matches the  copy comparison'} | {s['path']} |")
A("")
A("Identification notes (facts only):")
A("- PPA-1 through PPA-15 (10-filing-packet): the file is the one the packet index names as the upload file and its sha256 equals SHA256SUMS.txt. The box file mtime is a box-restore time, so it does not show the file predates filing; byte identity with the USPTO copy is not proven on disk.")
A("- PPA-16 and PPA-18: the packet folders hold more than one spec PDF (specification, specification-and-claims, COMBINED-upload-set). The record on disk does not say which was uploaded. Every quote taken from PPA-16/PPA-18 was also tested against the alternate files; results are in the CSV column `alt_file_check`. The alternates PPA-16-specification.pdf (21 pages) and PPA-18-specification.pdf (11 pages) contain no claim text (zero occurrences of “The system of claim”), so the PPA-16 claim quotes (claims 2 and 16) are present only in specification-and-claims and in the COMBINED-upload-set file.")
A("- PPA-20A, PPA-20B, PPA-20C: a v1 and a v2 spec PDF are on disk; no record on disk says which was uploaded. The v2 file was read; every quote was also tested against v1 (CSV column `alt_file_check`).")
A("- PPA-19, PPA-17, PN-3, PN-4, PN-6, PN-7, PPA-20D, PN-8A/8BC/8D/8E1/8E2, PN-9A/9B: one spec PDF per packet folder; page count equals the page count in the earlier filed-check record; no sha256 recorded at filing. These are identified by path and page count, not by sha.")
A("- Docket strings differ between the PDF and the Patent Center receipt list for several files (for example PPA-FS-A: PDF `JX-PPA-FS-A`, receipt list `JK-PPA-FS-A`; PPA-2 to PPA-6, PPA-14, PPA-15, PPA-20D use zero-padded numbers in the PDF and unpadded in the list). Both are shown above; no conclusion is drawn.")
A("")
A("- PN-8A, PN-8BC, PN-8D, PN-8E1 and PN-8E2 print their docket on p1 as “Attorney docket number: JX-PPA-030 (proposed)” (and -031, -033, -034, -035 with the same “(proposed)”).")
A("")
A("Drawings PDFs referenced below are listed with sha256 in section 8 and section 10.")
A("")
# ---- 2 FS-B facts
A("## 2. FS-B text facts checked against the PDF")
A("")
def fq(pg,st,en): return Q('PPA-FS-B',pg,st,en)[2]
A(f"- FS-B p1 states the arrangement: “{fq(1,'A wide intake opening','short takeoff, preferably a solid takeoff')}”. (JX-PPA-FS-B, p1)")
A(f"- FS-B p1: “{fq(1,'Delivery through the door','not assumed to be complete.')}”")
A(f"- FS-B p5 generic-components sentence: “{fq(5,'Generic components named below','known standing alone;')}”. So the words prisms, lenses, diodes, switches and meters do appear in FS-B, only in that list sentence, and no sentence in FS-B describes a prism converter, a lens converter, diode lining, or tiny wall-type switches as an arrangement.")
A(f"- FS-B p5 [S02]: “{fq(5,'[S02] Measuring and sorting','converted into the right form.')}”")
A(f"- FS-B p2 exclusion sentence: “{fq(2,'Public bicycle drivetrains','standing alone are not the invention.')}” (the word bicycle appears here and in claim 19, p3).")
A("- Words searched in the full FS-B text with zero hits: holdgate, hold-gate, semi, spoke(s), mat(s), thin pins, foam, gel, analog, piano, spark, igniter, vehicle, filament, wall, photodiode, light, funnel, store. (The word “light” has zero hits in FS-B; “wave” has one hit, in the [S02] sentence above.)")
A("")
# ---- 3 the words
A("## 3. The words (exact text from /workspace/legal/WORDS-MASTER.txt, read only)")
A("")
ALLT=['','','','','','','','','','','','','','']
for tid,hdrx,txt in words(ALLT):
    A(f"**{tid}** — {hdrx}")
    A(""); A("> "+txt.replace('\n','\n> ')); A("")
A("Item 13 (figure numbers FIG. 57, FIG. 59, FIG. 73, FIG. 1–56) is a drawing fact, not a words line; it is in section 8.")
A("")
# ---- 4 elements
A("## 4. Elements, one by one")
A("")
for e in R:
    A(f"### {e['id']} — {e['title']}")
    A("")
    A(f"FS-B claims touching this element: {e['claims']}.")
    A("")
    if e['words']:
        A("**The words:** "+", ".join(f"{t} ({h})" for t,h,_ in words(e['words']))+" — full text in section 3.")
    else:
        A("**The words:** no separate the-words line found; spec text is:")
    A("")
    A(f"**FS-B text** (JX-PPA-FS-B, 64/205,050, local copy, sha256 `{FSB['sha']}`):")
    if e['fsbq']:
        for pg,t in e['fsbq']: A(f"- p{pg}: “{t}”")
    else:
        A("- No sentence in FS-B describes this element (see search words under the element; zero hits unless stated).")
    A("")
    A("**Other filed specs with text on this element:**")
    A("")
    for k in OTHERS:
        if k in e['oth']:
            lst=e['oth'][k]
            A(f"- **{sp(k)}** — {status(lst)}")
            for kind,pg,t in lst:
                flag=' [page carries the label optional design choice]' if (isinstance(pg,int) and pg in LABELPG[k]) else ''
                A(f"  - p{pg} ({'names the same parts/steps' if kind=='ON' else 'related, different sentence'}){flag}: “{t}”")
    A("")
    if e['note']: A("Note: "+e['note']); A("")
    none=[k for k in OTHERS if k not in e['oth']]
    A(f"**Other filed specs with NO_TEXT_FOUND ({len(none)}):** "+", ".join(f"{k} ({SPEC[k]['app']})" for k in none)+".")
    A("")
    A("**Search method:** "+GEN+"Patterns for this element: "+METHOD[e['id']]+".")
    A("")
# ---- 5 claims
A("## 5. FS-B claims 1–28 mapped to the elements above")
A("")
cl2e={n:[] for n in range(1,29)}
for e in R:
    for n in re.findall(r'\d+',e['claims'].split('(')[0]):
        if 1<=int(n)<=28: cl2e[int(n)].append(e['id'])
A("| claim | elements | claim text (start, FS-B local copy) |"); A("|---|---|---|")
for n in range(1,29):
    A(f"| {n} | {', '.join(cl2e[n]) or 'none listed'} | {CLAIM[n][:170].replace('|','/')}… |")
A("")
# ---- 6 mentions
A("## 6. Specs that name 64/205,050 or FS-B (title or list entry only)")
A("")
A("These sentences name the application. They do not describe any element above; they are listed so the reader can see which texts refer to FS-B by name.")
A("")
for k,(pg,t) in MENT.items: A(f"- {sp(k)}, p{pg}: “{t}”")
def vq(k,pg,st,en): return resolve(k,pg,st,en)
A(f"- PN-4 64/209,213 JX-PPA-021, p1 (table rows): “{vq('PN-4',1,'Dampers (eddy and viscoelastic hybrid)','PPA-17, PPA-18')}” and “{vq('PN-4',1,'Latch ladder for flood, seal and release gates','PPA-16, PPA-17')}”.")
A(f"- PPA-20B 64/209,206 JX-PPA-020B, p1: “{vq('PPA-20B',1,'In this application, a reference such as','of application 64/205,050.')}”")
A(f"- PPA-FS-F 64/205,084 JX-PPA-FS-F, p1: “{vq('PPA-FS-F',1,'a computing package or rack of the kind described','PPA-FS-G.')}”")
A("")
# ---- 7 labels
A("## 7. Labels printed in some of the quoted texts (text facts only)")
A("")
A(f"- PPA-20B 64/209,206 p1 heading reads: “{vq('PPA-20B',1,'PPA-20B SPECIFICATION BODY','(UNFILED DRAFT)')}”. PPA-20A 64/209,196 p1 reads: “{vq('PPA-20A',1,'PPA-20A SPECIFICATION BODY','(UNFILED DRAFT)')}”.")
A(f"- PPA-20B p3: “{vq('PPA-20B',3,'Labels used in this dated revision','accept or reject each one.')}”")
A(f"- PPA-20B p4, FS-B sub-assembly section: “{vq('PPA-20B',4,'Assembly order. [PROPOSED / optional design choice','Mount cone 842 behind opening 840;')}”")
A("- Pages carrying the label optional design choice or optional PROPOSAL (any spec): PPA-20A (15 hits, from p1), PPA-20B (12 hits, from p3), PPA-20C (14 hits, from p1), PN-6 (4 hits), PN-7 (3 hits). Quotes from those specs in section 4 carry a bracket flag when their page carries the label.")
A(f"- PPA-20B p1 cross-reference paragraph: “{vq('PPA-20B',1,'The entire contents of each are incorporated herein by reference','used in those drawings:')}” followed by a title table that includes 64/205,050. This report draws no legal conclusion from that sentence.")
A("")

# ---- 8 drawings
A("## 8. Drawings: FIG. 57, FIG. 59, FIG. 73, FIG. 1–56")
A("")
fd=DR['PPA-FS-B']
A(f"**FS-B drawings PDF** (JX-PPA-FS-B, 64/205,050, local copy): {fd['file']}, sha256 `{fd['sha']}`, {fd['pages']} pages. All 3 pages were read.")
A("")
A("| page | sheet label | figure on the page | what is on it | how read |")
A("|---|---|---|---|---|")
A("| 1 | 57/70 | FIG. 57 | INTAKE box 840, CONE 842 (example), INNER DOOR 844 (hatched), TAKEOFF 846 (SHORT EXAMPLE), gate numeral 848, package 102 / 20; lines “PRIMARY / EXAMPLE”, “NOT TO SCALE” | image-only page; read from a render of the page |")
A("| 2 | 59/70 | FIG. 59 | LOAD at inner door 844, index member 860 with pockets (LOAD 862, INDEX 864, RELEASE 866, CATCH), CONVEYOR 868, CYCLE box (LOAD, INDEX, RELEASE, CATCH), ALTERNATE rotating door 870; “PRIMARY”, “NOT TO SCALE” | image-only page; read from a render of the page |")
A("| 3 | Suppl. 1/1 | FIG. 73 | text on the page: “straight feeder paths”, “Inner-door open regulator / side push-button fuse box”, “Converter / meter”, “bit-only wave-only other-only”, “entry spot” ×3, “Not admitted → converted” | extractable text (pdftotext) |")
A("")
A("Fact: the 3-page FS-B drawings PDF carries FIG. 57 (page 1), FIG. 59 (page 2) and FIG. 73 (page 3). No page of it carries any of FIG. 1 through FIG. 56. The sheet labels 57/70 and 59/70 are printed on pages 1 and 2.")
A("")
A("**Other filed drawings PDFs: figure captions found per file.** Method: pages with extractable text were read from that text (caption = the FIG. label at the end of the page text). Image-only pages (no extractable text) were read by eye from a render of the bottom strip of the page, where the bold FIG. caption is printed; pages whose embedded page image has the same sha256 as another file's page share that reading (91 distinct page images were read). Sheets with two captions side by side (PN-8D) list both.")
A("")
A("| drawings file | pages | sha256 | captions found | 57 | 59 | 73 | FIG 1–56 captions found | unread pages |")
A("|---|---|---|---|---|---|---|---|---|")
hits=[]
for name,d in DR.items:
    caps=[]; unread=[]
    for p,(src,c,snip) in d['pgs'].items:
        caps+=c
        if src=='unread': unread.append(p)
        for n in c:
            if n in (57,59,73): hits.append((name,p,n,src,snip))
    cs=set(caps)
    A(f"| {name} {os.path.basename(d['file'])} | {d['pages']} | `{d['sha'][:16]}…` | {rng(cs) or 'none read'} | {'yes' if 57 in cs else 'no'} | {'yes' if 59 in cs else 'no'} | {'yes' if 73 in cs else 'no'} | {len([n for n in cs if 1<=n<=56])} | {rng(unread) or 'none'} |")
A("")
A("Pages whose caption is FIG. 57, FIG. 59 or FIG. 73 in a drawings file other than FS-B's:")
A("")
for name,p,n,src,snip in hits:
    if name=='PPA-FS-B': continue
    if src=='render': A(f"- {name} drawings p{p}: FIG. {n}, caption read from a render of the page; the embedded page image is identical to FS-B drawings p{ {57:1,59:2}[n] } (see below).")
    else: A(f"- {name} drawings p{p}: FIG. {n} (read from {src}) — beginning of the page text: “{snip.strip}”")
A("")
A("**Byte-identical sheet images.** The page image embedded in FS-B drawings p1 (sha256 `"+fsbh[1]+"`) is identical to the page image embedded in PPA-FS-F drawings p57. The page image in FS-B drawings p2 (sha256 `"+fsbh[2]+"`) is identical to the one in PPA-FS-F drawings p59. No other drawings file holds a page image identical to either. FIG. 73 (FS-B p3) is a text page, not an image page; no other drawings file contains the words “feeder paths”, “push-button fuse box” or “entry spot”.")
IHm={}
for name,v in IH.items:
    for pg,hs in v.items: IHm.setdefault(hs[0],[]).append((name,int(pg)))
F=IH['PPA-FS-F']; rows=[]
for pg in sorted(F,key=int):
    o=[f"{n.replace('PPA-','')} p{q}" for n,q in IHm[F[pg][0]] if (n,q)!=('PPA-FS-F',int(pg))]
    rows.append((int(pg),o))
A("")
A("PPA-FS-F drawings (68 pages, 67 image pages plus the FIG. 78 text page) page-image identity with other files: "+"; ".join(f"p{pg}={'/'.join(o)}" for pg,o in rows if pg>=55)+"; pages 1–56 each equal the same-numbered page of PPA-FS-A drawings ("+str(sum(1 for pg,o in rows if pg<=56 and any(x==f'FS-A p{pg}' for x in o)))+" of 56 confirmed).")
A("")
A("PPA-20B p7 says in its own words: “"+vq('PPA-20B',7,'The filed FS-F drawing file','58 of 68 FS-F sheets are byte-identical to FS-A sheets)')+"”. The image-hash result above is consistent with the first part for the FS-B sheets (FIG. 57, FIG. 59).")
A("")

# ---- 9 limits
unread_total=sum(1 for d in DR.values for p,(s,c,x) in d['pgs'].items if s=='unread')
img_total=sum(1 for d in DR.values for p,(s,c,x) in d['pgs'].items if s in ('render','unread'))
A("## 9. What could not be read or is limited")
A("")
A(f"- Drawings: {img_total} drawing pages across all the drawings files read (including FS-B's two image pages) are image-only; {img_total-unread_total} have a caption read from a render and {unread_total} are unread. Only the bottom caption strip of each image-only page was read, not the whole drawing; drawing content other than the caption was not searched for the element words (except for FS-B's own three pages, which were read in full).")
A("- FS-B drawings pages 1 and 2 have no extractable text; they were read from renders, so the figure captions and numerals for FIG. 57 and FIG. 59 above come from a render, not from PDF text.")
A("- The PN-6 and PN-7 drawings PDFs are the same file by hash (7 sheets, captions FIG. 1–7): PN-6 drawings sha256 `"+DR['PN-6']['sha']+"` equals PN-7 drawings sha256 `"+DR['PN-7']['sha']+"`.")
A("- PN-8E1 p10 raw text is interleaved (an emoji from the message sits mid-sentence); that quote was taken from the layout-mode text and keeps the emoji in its place.")
A("- PPA-20B parts-table quotes read in the order the extraction returns the cells: Ref, Part, Where it goes, What it does, Made of.")
A("- Each NO_TEXT_FOUND entry means no matching sentence was found in the extracted text by the search listed. Text inside image-only drawing pages was not searched for the element words; only the caption strip was read for figure numbers.")
A("- Filed identity: see section 1. For PPA-16, PPA-18, PPA-20A/B/C the uploaded file among several on disk is not recorded.")
A("")
# ---- 10 shas
A("## 10. sha256 of every PDF quoted or read")
A("")
A("Specification PDFs:")
A("")
for k in ['PPA-FS-B']+OTHERS: A(f"- {k} `{SPEC[k]['sha']}` {SPEC[k]['path']}")
A("")
A("Alternate spec files tested (quotes only checked for presence):")
A("")
for k,l in ALT.items:
    for nm,f in l:
        A(f"- {k} {nm}: extracted text in {OUT+f}")
A("")
A("Drawings PDFs read:")
A("")
for name,d in DR.items: A(f"- {name} `{d['sha']}` {d['file']}")
A("")
open(OUT+'COMPARE-.md','w').write('\n'.join(md))
# ---------- CSV
cols=['element_id','element','his_words_tids','spec_key','application_no','docket','status','page','quote_or_statement','spec_pdf_sha256','alt_file_check','notes']
rows=[]
def row(e,k,status_,pg,q,notes='',alt=''):
    s=SPEC[k]
    rows.append([e['id'],e['title'],' '.join(e['words']) or 'no separate the-words line found',k,s['app'],s['docket'],status_,pg,q,s['sha'],alt,notes])
for e in R:
    if e['fsbq']:
        for pg,t in e['fsbq']: row(e,'PPA-FS-B','FS-B_BASELINE_TEXT',pg,t,'local copy of FS-B; claims: '+e['claims'])
    else: row(e,'PPA-FS-B','FS-B_NO_SENTENCE','', 'No sentence in FS-B describes this element (zero hits for the words listed; see MD).','claims: '+e['claims'])
    for k in OTHERS:
        if k in e['oth']:
            for kind,pg,t in e['oth'][k]:
                nt=('names the same parts/steps' if kind=='ON' else 'related, different sentence')
                if isinstance(pg,int) and pg in LABELPG[k]: nt+='; page carries the label optional design choice'
                row(e,k,'TEXT_ON_TOPIC' if kind=='ON' else 'RELATED_DIFFERENT_TEXT',pg,t,nt,alt_check(k,t))
        else:
            nt='names 64/205,050 by title/list entry only (p%s)'%MENT[k][0] if k in MENT else ''
            row(e,k,'NO_TEXT_FOUND','','No matching text found. Method: full extracted text of all pages searched by exact words and concept patterns: '+METHOD[e['id']],nt)
with open(OUT+'COMPARE-.csv','w',newline='') as f:
    w=csv.writer(f); w.writerow(cols); w.writerows(rows)
print('rows',len(rows),'md lines',len(md))

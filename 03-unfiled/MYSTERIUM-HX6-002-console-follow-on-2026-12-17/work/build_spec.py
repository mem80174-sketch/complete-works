
import docx, re, copy, json, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import content as C
W=os.path.dirname(os.path.abspath(__file__))
H=os.path.dirname(W)
SRC='/workspace/rev6-prov/merge_hx6/final/Rev6_Provisional_Specification_MYSTERIUM-HX6-001_merged.docx'
d=docx.Document(SRC)
P=d.paragraphs
assert P[12].text=='PRIOR ART CONSIDERED' and P[30].text=='SUMMARY' and P[428].text.startswith('ADDITIONAL PRIOR ART') and P[444].text.startswith('ASSEMBLY STEPS') and P[479].text=='CLAIMS' and P[42].text=='DETAILED DESCRIPTION'
lab=lambda i: re.match(r'\[(\d{4})\]',P[i].text).group(1)
L={k:lab(int(k)) for k in ['77','78','117','313']}
body=d.element.body
kids=list(body.iterchildren())
def span(a_el,b_el):
    i=kids.index(a_el); j=kids.index(b_el) if b_el is not None else len(kids)
    return [k for k in kids[i:j] if not k.tag.endswith('sectPr')]
pa1=span(P[12]._p,P[30]._p); pa2=span(P[428]._p,P[444]._p); cl=span(P[479]._p,None)
def eltext(e):
    return ''.join(t.text or '' for t in e.iter() if t.tag.endswith('}t'))
priv=os.path.join(H,'private-claims-and-counsel'); os.makedirs(priv,exist_ok=True)
open(os.path.join(priv,'REMOVED-PRIOR-ART-SECTIONS-FROM-979-TEXT.txt'),'w').write('Prior-art paragraphs removed from the follow-on specification (filed 64/219,979 [0005]-[0019] and [0365]-[0378]). For counsel and an IDS only; not part of MYSTERIUM-HX6-002.\n\n'+'\n\n'.join(eltext(e) for e in pa1+pa2 if eltext(e).strip()))
open(os.path.join(priv,'FILED-979-CLAIMS-1-452-REFERENCE-COPY.txt'),'w').write('Reference copy of the 452 claims filed with 64/219,979 on Dec 14, 2026. NOT part of MYSTERIUM-HX6-002 (no claims in that filing).\n\n'+'\n'.join(eltext(e) for e in cl))
tmpl_p=copy.deepcopy(P[6]._p); tmpl_h=copy.deepcopy(P[9]._p)
def mk(t,kind='P'):
    e=copy.deepcopy(tmpl_h if kind=='H' else tmpl_p)
    ts=[x for x in e.iter() if x.tag.endswith('}t')]
    ts[0].text=t
    for x in ts[1:]: x.text=''
    return e
# inserts
anchor=P[41]._p
for t in reversed(C.BRIEF): anchor.addnext(mk(t))
anchor=P[478]._p
for kind,t in reversed(C.sections(L)): anchor.addnext(mk(t,kind))
# docket line
P[3].runs[0].text='Attorney Docket Number: MYSTERIUM-HX6-002'
P[3]._p.addnext(mk('Follow-on to U.S. Provisional Application No. 64/219,979, filed Dec 14, 2026'))
fo=P[3]._p.getnext(); fo.getparent().replace(fo, (lambda e: e)(copy.deepcopy(P[3]._p)))
fo=P[3]._p.getnext()
[x for x in fo.iter() if x.tag.endswith('}t')][0].text='Follow-on to U.S. Provisional Application No. 64/219,979, filed Dec 14, 2026'
# deletions
for e in pa1+pa2+cl: body.remove(e)
EDITS=[
 ("(claims 116-118, 133-146; a gas medium is not used, see [0226])","(a gas medium is also selectable, see [0226])"),
 ("and gas and bare liquid fail","and gas and bare liquid fail without graphite channels or circulation"),
 ("so a gas medium is not used;","so a gas medium is used with graphite heat channels or with circulation, as in [0226];"),
 ("A gas medium is therefore not used.","A gas medium is therefore kept as a selectable option, used with the graphite channels or with circulation, as described in the section MEDIUM OPTIONS."),
 (", as in claim 163. Modeled results for this use are in VISUAL_DC_TABLES.txt.","."),
 ("Claimed range: 0.05 mm to 1.0 mm (claim for the leaf-vein width), with 0.3 mm as the width of claim 155;","Range: 0.05 mm to 1.0 mm for the leaf-vein width, with 0.3 mm as the preferred width;"),
 (" (claim 133)",""),
 ("The claim therefore places edge-facing parts in the band (claim 191), not all parts.","The design therefore places edge-facing parts in the band, not all parts."),
 (" (claim 285)",""),
 ("The movable diffuser of claim 309 and the wedge-only diffuser of claim 311","The movable diffuser and the wedge-only diffuser"),
 ("; each source is to be re-checked before any figure is relied on.","."),
 ("; source to be re-checked]","]"),
 ("; figure read from the abstract page in a search result and to be re-checked]","; figure read from the abstract page]"),
 ("(PN-9A, FIG. 7; modes","(modes"),
 ("a holdgate or a PIN photodiode","a light-hold gate or a PIN photodiode"),
 ("LightGate / HoldGate recycling","light-hold gate recycling"),
 ("gel-ring LightGate","gel-ring light-hold gate"),
 ("hex-capsule","hexagonal rounded-end"),("capsules","rounded-end cylinders"),("capsule","rounded-end cylinder"),
 ("fusion-spliced","arc-spliced"),("fusion splices","arc splices"),("fusion splice","arc splice"),
 ("anchored on the published 80 PLUS 50 percent load figures","anchored on published top-tier supply certification figures at 50 percent load"),
 ("80 PLUS Titanium 94 percent","a published top-tier supply certification level of 94 percent"),
 ("optical TOSLINK 51","optical digital audio port 51"),("TOSLINK","optical digital audio"),
 ("which are not incorporated here, so the matter is stated in full","which are incorporated by reference in [0181], and the matter is also stated in full here"),
]
BR=[(r'USB4 Version 2\.0','second-version high-speed tunneled serial bus'),(r'USB4','high-speed tunneled serial bus'),(r'USB PD Revision','serial-bus power delivery revision'),(r'USB Power Delivery','serial-bus power delivery'),(r'USB PD','serial-bus power delivery'),(r'USB Type-C','reversible serial-bus'),(r'USB-C','reversible serial-bus'),(r'USB-A','rectangular serial-bus'),(r'USB-IF','the serial-bus implementers forum'),(r'(?:the )?USB Promoter Group','the serial-bus promoter group'),(r'USB 3\.2','third-generation serial bus 3.2'),(r'\bUSB\b','serial-bus'),(r'\busb\b','serial-bus'),(r'HDMI 2\.1','digital audio-video 2.1-class'),(r'HDMI','digital audio-video'),(r'DisplayPort 2\.1','packetized digital video 2.1-class'),(r'DisplayPort','packetized digital video'),(r'Wi-Fi Direct','direct peer-to-peer wireless LAN'),(r'Wi-Fi 6','sixth-generation wireless LAN'),(r'Wi-Fi network','wireless LAN'),(r'Wi-Fi','wireless LAN'),(r'Bluetooth low energy','short-range low-energy radio'),(r'Bluetooth','short-range radio'),(r'GbE Ethernet','Gb/s wired network'),(r'GbE','Gb/s wired network'),(r'Ethernet','wired network'),(r'OCuLink','external expansion-bus cable'),(r'PCIe 5\.0','fifth-generation expansion-bus'),(r'PCIe 4\.0','fourth-generation expansion-bus'),(r'PCIe','expansion-bus'),(r'NVMe','solid-state'),(r'M\.2 modem','card-edge modem'),(r'\b[Mm]\.2 (\d{4})',r'\1-size card-edge'),(r'\b[Mm]\.2\b','card-edge'),(r'\bQi\b','inductive'),(r'\bVESA\b','standard flat-panel mounting-pattern')]
GR=[(r'\ban (card-edge|digital|serial|short|sixth|rectangular|reversible|wired|wireless|packetized|direct|high|second|third|fifth|fourth|standard)\b',r'a \1'),(r'\bAn (card-edge|digital|serial|short|sixth|rectangular|reversible|wired|wireless|packetized|direct|high|second|third|fifth|fourth|standard)\b',r'A \1'),(r'\ba (inductive|expansion|external)\b',r'an \1'),(r'\bA (inductive|expansion|external)\b',r'An \1'),(r'solid-state drive drive','solid-state drive'),(r'\bthe the\b','the'),(r'\bThe the\b','The')]
hits={}
EDITS+=[
 ("golden-ratio schedule, as in 64/209,401; this is a timing and routing method and is not claimed alone.","golden-ratio schedule, as written out in full in the section FEATURES OF EARLIER APPLICATIONS WRITTEN OUT IN FULL; this is a timing and routing method used inside the apparatus."),
 ("0.05 mm is claimed as the lower limit of the range","0.05 mm is the lower limit of the range"),
 ("They are not claims; the claims follow the drawings section.","They are illustrative only."),
 ("ADDITIONAL SUPPORT FOR CLAIMED FEATURES","ADDITIONAL DETAILS OF FEATURES"),
 (" Results are in SATLINK_REPORT.txt.",""),
]
PRE=[(r'(,\s*)?https?://(www\.)?usb\.org[^\s)]*','')]
def fix(t):
    for a_,b_ in EDITS:
        if a_ in t: hits[a_]=hits.get(a_,0)+t.count(a_); t=t.replace(a_,b_)
    for a_,b_ in PRE: t=re.sub(a_,b_,t)
    for a_,b_ in BR: t=re.sub(a_,b_,t)
    for a_,b_ in GR: t=re.sub(a_,b_,t)
    return t
from docx.oxml.ns import qn
WP=qn('w:p'); WT=qn('w:t')
pels=list(body.iter(WP))
for pe in pels:
    for te in pe.iter(WT):
        if te.text: te.text=fix(te.text)
for p in d.paragraphs:
    t=p.text
    if t.startswith('[0181] Related applications'):
        p.runs[0].text=C.REL
        for rn in p.runs[1:]: rn.text=''
    elif t.startswith('[0178] Medium version.'):
        p.runs[-1].text+=' The medium 1372 may also be a density-matched liquid, a paste or a gas, as described in the section MEDIUM OPTIONS: DENSITY-MATCHED LIQUID, PASTE, GEL AND GAS.'
    elif t.startswith('[0120] Modules that are protected.'):
        p.runs[-1].text+=' The companion screen 200, the handheld 202, each controller and the companion dock case 80 are also protected units, as described in the section TAMPER PROTECTION OF THE COMPANION SCREEN, HANDHELD, CONTROLLERS AND DOCK CASE.'
    elif t.startswith('[0286] Tamper protection (required).'):
        p.runs[-1].text+=' The important units include the companion screen 200, the handheld 202, each controller and the companion dock case 80 (secure cores 7680 to 7683).'
missing=[a_ for a_,_ in EDITS if a_ not in hits]
mp={}; n=0; labeled=set()
for pe in pels:
    ts=[te for te in pe.iter(WT)]
    if not ts or not ts[0].text: continue
    m=re.match(r'\[(\d{4}|NEW)\]',ts[0].text)
    if m and pe.getparent() is body:
        n+=1
        if m.group(1)!='NEW': mp[m.group(1)]='%04d'%n
        ts[0].text='[%04d]'%n+ts[0].text[m.end():]
        labeled.add(pe)
unknown=set()
def rref(mo):
    k=mo.group(1)
    if k in mp: return '['+mp[k]+']'
    unknown.add(k); return mo.group(0)
for pe in pels:
    ts=[te for te in pe.iter(WT)]
    for i,te in enumerate(ts):
        t=te.text
        if not t: continue
        head=t[:6] if (i==0 and pe in labeled) else ''
        te.text=head+re.sub(r'\[(\d{4})\]',rref,t[len(head):])
# header/footer
for sec in d.sections:
    for part in (sec.header,sec.footer):
        for p in part.paragraphs:
            for rn in p.runs: rn.text=rn.text.replace('MYSTERIUM-HX6-001','MYSTERIUM-HX6-002')
out=os.path.join(H,'MYSTERIUM-HX6-002_Provisional_Specification.docx')
d.save(out)
json.dump({'paragraphs':n,'map_count':len(mp),'unknown_refs':sorted(unknown),'edits_missing':missing,'L':L},open(os.path.join(W,'build_report.json'),'w'),indent=1)
print(json.dumps({'paragraphs':n,'unknown_refs':sorted(unknown),'edits_missing':missing,'L':L}))


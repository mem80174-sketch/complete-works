import json,re,html,collections,os,subprocess
from content import K,E,SEAL_RX
from variants import pick
H=html.escape
rows=json.load(open('../master_rows.json'))
L=json.load(open('../ledger-final2.json')); byid={e['id']:e for e in L}
tiers=json.load(open('/workspace/legal/09-new-ideas/run-full-phase1-/step4/TIERS-ALL-ITEMS-.json'))
VAR,SEALEDV,HOLDV=pick
OUT='/workspace/legal/09-new-ideas/chain-coverage-/packets'
FILED=[('PPA-1','64/204,907','Self-propelled long-body service and care vehicle with interlocked deployable work bay'),('PPA-2','64/204,951','Floating fibre-reinforced ice module and foam-cored cementitious pontoon'),('PPA-3','64/204,976','Lightweight hull structure for large floating structures'),('PPA-4','64/204,991','Co-located power island and modular compute campus'),('PPA-5','64/205,008','Orbital solar compute blocks and rechargeable energy-return packs'),('PPA-6','64/205,021','Multi-fab industrial park with standard modular fab-shell kit'),('PPA-FS-A','64/205,038','Optical memory hold-until-change and value-dependent path'),('PPA-FS-B','64/205,050','Intake cone, inner door, and indexing release'),('PPA-FS-C','64/205,061','Multi-lane path family, loss-map placement, and branching'),('PPA-FS-D','64/205,065','Edge-length store, front buffer, and local recycle'),('PPA-FS-E','64/205,075','Function-placed material regions, sectioned unit, and functional rack frame'),('PPA-FS-F','64/205,084','Control layer coordinating the foregoing apparatus'),('PPA-FS-G','64/205,090','Container and rack enclosures, wall-and-floor racks, housings, and flood / empty / seal'),('PPA-14','64/205,094','Compatibility-bridging GPU software platform'),('PPA-15','64/205,101','Systems and methods for marking, one-way gates and containment'),('PPA-16','64/205,358','Chambered energy and signal cable paths with full-volume carrier packing'),('PPA-17','64/206,028','Light-decoded hybrid processor core, multi-lane three-way signal converter body, and energy-conversion arrangements'),('PPA-18','64/206,175','Equal-length branching superlink with shared spare'),('PPA-19','64/209,179','Modular self-building factory system'),('PPA-20A','64/209,196','Build detail A'),('PPA-20B','64/209,206','Build detail B'),('PPA-20C','64/209,170','Build detail C'),('PPA-20D','64/209,236','Build detail D (factory)'),('PN-3','64/209,221','Standard cooling block'),('PN-4','64/209,213','Improvement families applied to earlier filings'),('PN-6','64/209,228','Steam-riser-preserving heating retrofit'),('PN-7','64/209,246','Water-side building retrofits')]
BUN={
 'A':dict(code='PN-8A',docket='JX-PPA-030',base=4000,title='Rack, path, signal and compute chain completions: rack feet, pads and whole-rack wrap; almost-closed vented stacked pipe; store-and-feed-free super path to the processing unit; no-light and small versions; and further light, timing, store and control versions',
   field='The invention relates to computing racks, rack enclosures and their accessories, to stacked carrier and light paths, to the connection of processing parts without separate stores and feeds, and to light, timing, store, coding and control versions used with the apparatus of the incorporated applications.',
   keys=['K1','K2','K3','K4','K5','K6','K7'],rows=[46,48,53,58,60,66,68,69,70,75,79,80,82,94,98,100,101,104,110,112,113,114,116,118,121,126,145,156,198,233,300,334,335,337,339,341,344,346],
   refs=[('US 10,398,046 B2','Server rack with damping post (Quanta Computer), adjustable leveling foot with damper under rack posts','https://patents.justia.com/patent/10398046'),('US 8,240,490','Anti-vibration rack, mount and feet for computer servers','https://patents.justia.com/patent/8240490'),('US 6,138,979','Isolating foot pad for heavy equipment','https://patents.justia.com/patent/6138979'),('US 10,716,400','System and method for horizontal leveling of server racks','https://exa.ai/library/legal/patent/sq6j74zn8n2'),('US 9,668,369 B2','Collapsible enclosure cover for facilitating air flow for an enclosure','https://patents.google.com/patent/US9668369B2/en'),('CN 224459119 U','Cable tray with rectangular ventilation slots at top and bottom','https://eureka.patsnap.com/patent/CN224459119U'),('CN 119093246 B','Cable tray with chute; cover opens to make a semi-enclosed tray for heat dissipation','https://eureka.patsnap.com/patent/CN119093246B')]),
 'B':dict(code='PN-8B',docket='JX-PPA-031',base=5000,title='Energy, building, vehicle and materials chain completions: power from a disconnected steam riser with tenant or owner credit; double-connected grid backup; battery-to-grid DC unit; non-conducting apartment dividers; independent drive shaft per tire; pump-free multi-loop; latch hold-closed backup store; master flush; freezer, oil-loop and materials versions',
   field='The invention relates to building heating and power retrofits, grid backup, vehicle drive layouts, pump-free loops, latch and flush safety sequences, freezers, and material classes, used with the apparatus of the incorporated applications.',
   keys=[],rows=[28,31,34,343,348,350,352,353,355,356,361,368],
   refs=[('US 4,438,340','Domestic electric generator and steam heating plant','https://www.freepatentsonline.com/4438340.html'),('US 3,913,331','Unitary auxiliary electric power, steam supply and heating plant for building construction','https://www.freepatentsonline.com/3913331.html'),('US 2016/0215656 A1','Quatro-generation system (tenant consumers, steam turbine)','https://www.patentsencyclopedia.com/app/20160215656'),('EP 0673798','Drive unit for electric vehicles: each wheel driven by its own motor through a drive shaft','https://www.freepatentsonline.com/EP0673798.html'),('US 9,914,348 B2','Electric drive motor assembly for a wheel (Nissan)','https://exa.ai/library/legal/patent/ycfqyb5q3gj'),('US 7,314,105 B2','Electric drive axle assembly with independent dual motors','https://patents.google.com/patent/US7314105B2/en')]),
 'C':dict(code='PN-8C',docket='JX-PPA-032',base=6000,title='Field platform chain completions: HelioMesh relay-chain power satellites with on-board coordination and a ground hub; water tunnel network with canal-lock section doors and surface drains; spider-family delivery, space residence, replacement chain, spare-fuel store-and-fill, cleanup reuse, bond change and unbond; oxygen kits; decontamination options',
   field='The invention relates to space solar power relay chains and ground receiving hubs, water conveyance tunnel networks, and the delivery, logistics, fuelling, resource reuse and safety of self-propelled field units of the incorporated applications.',
   keys=[],rows=[321,322,323,330,331,332,333,338,363,365,366,367,369,374,375,376,377],
   refs=[('US 4,305,555 A','Solar energy system with relay satellite (receiver satellite to relay satellite to ground)','https://patents.google.com/patent/US4305555A/en'),('Purdue SEDS 2016','Lightweight Solar Power Constellation (spoke mirrors to hub, microwave to ground)','https://purdueseds.space/wp-content/uploads/sspi/report/2016.pdf'),('US 7,077,361','Micro-optics concentrator for solar power satellites','https://www.freepatentsonline.com/7077361.html'),('DE 4008572 A1','Sea-water desalination in concrete tunnels supplied by tidal action','https://www.freepatentsonline.com/DE4008572.html'),('WO 1997/033832 A1','Seawater desalination system with pipeline to shore reservoirs and inland aqueducts','https://patents.google.com/patent/WO1997033832A1/en'),('GB 2595270 B','Intake-output assemblies for desalination plants in a single infrastructure tunnel','https://exa.ai/library/legal/patent/fmgtj99c9zs')]),
}
def clean_name(s):
    s=re.sub(r'\*\*','',s)
    s=re.sub(r'\((?:public base|honesty|t\d+u typo|working name)[^)]*\)','',s)
    s=re.split(r'\s{2,}t\d{3,4}[us]',s)[0]
    return re.sub(r'\s+',' ',s).strip(' ;,')
def trimw(s,n):
    s=re.sub(r'\s+',' ',s or '').strip
    if len(s)<=n: return s
    s=s[:n]; return s[:s.rfind(' ')].rstrip(' ,;:(')
WI=json.load(open('../words_index.json'))
STOPW=set('the a an of and or to in on for with is are be it this that as by at from into all any its the not'.split)
def quote(n):
    r=rows[str(n)]; nm=r['name']; src=r['source']
    q=re.sub(r'\s+',' ',r['quote'] or '').strip
    tid=(re.findall(r't\d{3,4}u',src) or re.findall(r't\d{3,4}u',nm) or [''])[0]
    mv=re.search(r'(?:(t\d{3,4}u)[^"]{0,60})?verbatim:? "([^"]{12,})"',nm) or re.search(r'^[^"]{0,60}: "([^"]{12,})"',nm)
    if mv and (not q or not q.startswith('"') or 'verbatim' in q[:20]):
        if mv.re.groups==2:
            q='"'+mv.group(2)+'"'; tid=mv.group(1) or tid
        else: q='"'+mv.group(1)+'"'
    q=re.sub(r'^"?\((?:verbatim)[^)]*\):\s*','',q).strip
    if q and not q.startswith('"'): q='"'+q.strip('"')+'"' if q.count('"')<=1 else q
    if q and re.match(r'"?(the|HH|open;|simmed)',q): q=''
    if not q:
        qs=re.findall(r"said '([^']{8,})'",nm)+re.findall(r"and '([^']{8,})'",nm)
        if qs: q=' … '.join(f'"{x}"' for x in qs)
        elif tid in WI:
            msg=WI[tid][1]; sents=re.split(r'(?<=[.!?])\s+',msg)
            kw={w for w in re.findall(r'[a-z]{4,}',clean_name(nm).lower) if w not in STOPW}
            sc=sorted(((len(kw&set(re.findall(r'[a-z]{4,}',x.lower))),i) for i,x in enumerate(sents)),reverse=True)
            pick=sorted(i for c,i in sc[:2] if c>0) or [0]
            q=' … '.join(f'"{sents[i].strip}"' for i in pick)
    probe=re.sub(r'\W+',' ',(re.findall(r'"([^"]{10,})',q) or [''])[0][:40].lower).strip
    if probe:
        hits=[k for k,v in WI.items if k.startswith('t') and probe in re.sub(r'\W+',' ',v[1].lower)]
        if hits and tid not in hits: tid=hits[0]
    def dt(x): return re.split(r'\s\(|;|\s\|',x)[0].strip
    if tid in WI and re.search(r'20\d\d',WI[tid][0]): when=tid+', '+dt(WI[tid][0])
    else:
        when=dt(re.sub(r'\s+',' ',src))[:70]
        if '2026' not in when: when+=' (2026)'
    if re.match(r't\d+u, \d{4}-\d\d-\d\d \d\d:\d\d$',when):
        import datetime; d=datetime.datetime.strptime(when.split(', ',1)[1],'%Y-%m-%d %H:%M'); when=when.split(', ')[0]+', '+d.strftime('%a %b %-d %Y, %-I:%M %p PT')
    when=re.sub(r'between ~(\S+ [AP]M) and ~\d+$',r'~\1 PT',when); when=re.sub(r'after ~(\S+ [AP]M) and before ~\d+$',r'after ~\1 PT',when)
    when=re.sub(r'\s*PST\s*$',' PT',when).strip
    m2=re.match(r'(t\d+u), (\d{4}-\d\d-\d\d) (\d{1,2}:\d\d)(?: ([AP]M))? PT$',when)
    if m2:
        import datetime; h,mi=map(int,m2.group(3).split(':'))
        if m2.group(4)=='PM' and h<12: h+=12
        d=datetime.datetime.strptime(m2.group(2),'%Y-%m-%d').replace(hour=h,minute=mi); when=m2.group(1)+', '+d.strftime('%a %b %-d %Y, %-I:%M %p PT')
    return q, when
PROC_RX=r'\bfto\b|erin|filing|parts tables|show first|\bdemo\b|knob only|not new|prior.art|counsel|checklist|attorney|\bppa[- ]?\d|registered|no number assigned|honest|inventorship|re-?screen|nda|lawyer|docket|sealed|military|weapon|kill|attack|lethal|missile|nuclear|shield.?reroute'
def vtext(v):
    t=re.split(r'\s\|\s',v['name'])[0]
    m=re.match(r'(.*[)\.])\s+([a-z0-9\- ]+)$',t)
    if m and len(m.group(2).split)<=14: t=m.group(1)
    return t
def keep_variant(v):
    if v['id'].startswith('P') and not v['id'].startswith('PICK'): return False
    if v.get('kind') in ('PUBLIC','SEALED','optional design choice'): return False
    return not re.search(PROC_RX,v['name'],re.I)
def short_title(s):
    s=clean_name(s)
    s=re.split(r'\s\((?:t\d|the owner |the |picked|adopted|typo)|\.\s|;\s(?:Ordinary|This is not|Honesty)|\s(?:Ordinary public|This is not a claim|Honesty:)',s)[0]
    return trimw(s,170)
def chain_names(n):
    t=tiers.get('INV%03d'%n,{}); out={}
    seen=set
    for tier in 'CMP':
        lst=[]
        for v in t.get(tier,[]):
            if v in seen: continue
            seen.add(v); e=byid.get(v)
            if e and e['name'] in seen: continue
            if e: seen.add(e['name'])
            if not e or e['status'] in('SEALED','PUBLIC (not the standing alone)') or e['kind'] in('SEALED','PUBLIC','optional design choice') or e['status'].startswith('PROCESS'): continue
            nm=trimw(re.split(r'\s\|\s',e['name'])[0],90)
            if re.search(SEAL_RX,nm,re.I): continue
            m=e.get('match') or {}
            tag=f" (filed: {m.get('app')})" if e['status']=='FILED' and m.get('app') else ''
            lst.append(f"{nm}{tag}")
        out[tier]=lst
    return out
CSS=open('/workspace/legal/09-new-ideas/run-file-packets-/scratch/PN-6-spec.html').read
CSS=re.search(r'<style>(.*?)</style>',CSS,re.S).group(1)
CSS=CSS.replace('margin: 0.7in 0.7in 0.8in 0.7in;','margin: 0.85in 0.85in 0.85in 1.05in;')
CSS+='''
body { font-size: 12pt !important; line-height: 1.5 !important; }
p, li, td, th { line-height: 1.5 !important; }
table { font-size: 11pt !important; }
.ve { margin: 0 0 8pt 0; }
.meta { font-size: 11pt !important; }
'''
def spec(b,entries=None,voff=0):
    import entries as EN
    B=BUN[b]; D=B['docket']; num=B['base']; secmap={}
    parts=[]; claims=[]; secs=[]; review=[]
    P=lambda x:secs.append(x)
    figs=[]
    # items
    items=[]
    for k in B['keys']: items.append(('K',k))
    for n in B['rows']: items.append(('R',n))
    for i,(kind,key) in enumerate(items):
        base=num+10*(i+1)
        if kind=='K':
            d=K[key]; e=byid[key]; w=e['words']; src=e['words_src']; title=d['title']
            pl=[(base+j,pn,wh,wt) for j,(_,pn,wh,wt) in enumerate(d['parts'])]
            desc=e['name']+'.'
            modes=d['modes']
        else:
            n=key; secmap[n]=(i+1,base); w,src=quote(n); title=short_title(rows[str(n)]['name'])
            el=E[n]
            pl=[(base,el,'in or on the host apparatus of the incorporated applications named in the chain below','carries out the feature in the words'),(base+1,'mode selector','at the element or in the control layer','selects the C, M or P mode; tests choose the specifics'),(base+2,'control-layer link','between the element and the control layer of 64/205,084','lets the control layer run, time and check the element')]
            ch=chain_names(n)
            modes=[]
            for tier,lab in (('C',"C (just under / equal to today's market)"),('M','M (equal to / a bit over)'),('P','P (best, above today\'s market)')):
                lst=ch.get(tier,[])
                fl=[x for x in lst if '(filed:' in x][:3]
                base_t={'C':'the element built from ordinary parts at today\'s market level, used alone or in the host apparatus','M':'the element with the C parts upgraded by the filed materials, cooling and control of the incorporated applications','P':'the element with the best filed parts and every higher combination the combine tests chose'}[tier]
                modes.append(f"{lab}: {base_t}" + (('; filed combination partners chosen by the combine tests: '+'; '.join(fl)) if fl else ''))
            desc=title+'.'
        parts+= [(p,pn,wh,wt,key) for p,pn,wh,wt in pl]
        figs.append((i+1,key,title,pl))
        lab=key if kind=='K' else f"#{key}"
        P(f'<h3>{8}.{i+1} {H(title[:220])} [{lab}]</h3>')
        P(f'<p class="meta"><b>The words:</b> {H(w[:700])} <i>({H(src)})</i></p>')
        P(f'<p>{H(desc)} Reference numerals {pl[0][0]}–{pl[-1][0]} are shown in FIG. {i+1}. '+ ' '.join(f'The {H(pn)} {p} is placed {H(wh)} and {H(wt)}.' for p,pn,wh,wt in pl)+'</p>')
        P('<p><b>Modes kept (C &lt; M &lt; P; every lesser mode stays an option; the full combination lists are kept in the chain register):</b></p><ul>'+''.join(f'<li>{H(m)}</li>' for m in modes)+'</ul>')
        if kind=='R' and byid.get('INV%03d'%key,{}).get('status')=='GENERAL':
            m=byid['INV%03d'%key].get('match') or {}
            if m.get('app'): P(f'<p class="meta">Named in general terms in {H(m["app"])} {H(m.get("appno",""))}; this section gives the specific version.</p>')
        review.append((lab,title,w,src))
    own=[];adopted=[]
    vstart=num+800+voff
    figstart=len(figs)+1
    vhtml,vparts,vfigs,vfams=EN.section(b,vstart,figstart,secmap,entries)
    nent=len(vparts)
    vpart_note=(f'<p>Section 9 numerals: each entry of section 9 is its own parts-list line (numeral, part, host it fits into, tier) and assembly step.</p>' if nent else '')
    figs+=vfigs
    html_=f'''<!doctype html><html><head><meta charset="utf-8"><title>{H(B['code'])}</title><style>{CSS.replace('JX-PPA-028',D)}</style></head><body>
<p class="kicker">PROVISIONAL APPLICATION FOR PATENT</p>
'''+B.get('held','')+f'''
<p class="meta"> &nbsp;|&nbsp; Residence: California &nbsp;|&nbsp; Attorney docket number: {D} (proposed)</p>
<p class="meta">No benefit or priority is claimed under 35 U.S.C. 111(b)(7). This application takes its own filing date.</p>
<h1>{H(B['code'])} — {H(B['title'])}</h1>
<h2>1. Incorporation by reference</h2>
<p>Each of the following United States provisional applications of the same inventor is incorporated herein by reference in its entirety, including its drawings, parts lists, assembly descriptions and optional claims: '''+'; '.join(f'{a} {H(t)} ({x})' for x,a,t in FILED)+'''. Reference numerals of those applications keep their meaning here. New numerals in this application start at '''+str(num)+'''.</p>
<h2>2. Field</h2><p>'''+H(B['field'])+'''</p>
<h2>3. Background</h2><p>'''+(('Each of the following is known on its own and is not claimed standing alone: '+'; '.join(f'{H(t)} ({H(p)})' for p,t,u in B['refs'])+'. ') if B['refs'] else 'Each feature below is named in general terms in the incorporated applications. ')+'''This application describes the versions and their combinations with the apparatus of the incorporated applications. Every lesser version that is just under, equal to, or above today's market is kept as a mode; tests choose the specifics. Figures from the calculation models are illustrative only and are not relied on.</p>
<h2>4. Summary</h2><p>Each section below records one version or link of the build chain that is not named in the incorporated applications, in the words (quoted, with date), with its parts, its assembly, and its lower and higher modes. The sections may be used alone, in any subset, or with all the others and with any apparatus of the incorporated applications, at any size from a single component to a full system.</p>
<h2>5. Definitions</h2><p><b>C, M, P modes:</b> market levels of the same feature: C is just under or equal to today's comparable product, M is equal to or a bit over, P is the best and above. <b>Host apparatus:</b> any rack, path, enclosure, unit, vehicle, building or platform of the incorporated applications. <b>Control layer:</b> the control layer of application 64/205,084.</p>
<h2>6. Brief description of the drawings</h2><p>'''+' '.join(f'FIG. {i} shows {H(t[:120])} with its reference numerals.' for i,k,t,pl in figs)+f''' FIG. {len(figs)+1} shows the assembly order common to the sections.</p>
<h2>7. Assembly</h2><p>For every section: (1) choose the host apparatus from the incorporated applications; (2) choose the C, M or P mode; (3) fit the primary element at the place stated in its parts list; (4) connect the control-layer link where the section has one; (5) run the tests or calculation models to choose sizes, materials and counts; (6) keep every lesser mode that passes as a buyer option. Steps may be reordered where a section says so. FIG. {len(figs)+1} shows this order.</p>
<h2>8. Detailed description</h2>
'''+('\n'.join(secs) if secs else '<p>The host features are the items of the incorporated applications and of chain register named under each entry of section 9. This application is a companion to the provisional application filed under attorney docket '+B.get('companion','')+' on the same day.</p>')+f'''
'''+('' if not nent else '<h2>9. Further chain versions and adopted picks</h2><p>Each entry below is a version of build chain, logged from the words with its date and the test or calculation model that chose it. Each is a further mode of the host named under it and may be combined with any section. Lesser tiers stay as options. Each entry gives its own reference numeral.</p>'+vhtml)+f'''
'''+'''<h2>10. Parts list (new numerals)</h2><table><tr><th>Ref.</th><th>Part</th><th>Where it goes</th><th>What it does</th><th>Section</th></tr>'''+''.join(f'<tr><td>{p}</td><td>{H(pn)}</td><td>{H(wh)}</td><td>{H(wt)}</td><td>{H(str(k))}</td></tr>' for p,pn,wh,wt,k in parts)+'''</table>'''+vpart_note+'''
<h2>11. Optional implementations</h2><p>The following are optional, non-limiting ways to build the sections above. '''+IMPL[b]+'''</p>
'''+('' if not CLAIMS[b] else '''<h2>12. Optional claims</h2><p>The following optional claims are provided for the review. A provisional application does not require claims.</p><ol>'''+''.join(f'<li>{H(c)}</li>' for c,_ in CLAIMS[b])+'</ol>')+f'''
<h2>13. Abstract</h2><p>{H(ABS[b])}</p>
</body></html>'''
    return html_,figs,parts,review,own,adopted
IMPL={
 'A':'Rack feet: threaded leveling feet with an elastomer pad; pad materials such as rubber, polyurethane or felt; a castor-and-foot combination. Wrap: a fabric, film, foam or aerogel-type sheet held by hook-and-loop, zips or magnets, with cut-outs for cables and air. Vent strip: a continuous slot or a row of holes along the top, with or without a mesh or flap. Super path: a direct optical or electrical connection from the source to the part with no intermediate buffer. Safety net: a fine mesh tray under parts, with a camera or weight sensor as the drop predictor. Burst timers: firmware tables keyed by colour, weight, frequency or priority.',
 'B':'Steam riser power: a small steam turbine or a thermoelectric module on the isolated riser, with a meter that books the energy as tenant or owner credit. Grid backup: a second utility feed with an automatic transfer switch and surge protection. Battery-to-grid: a bidirectional inverter tied to the DC unit. Dividers: gypsum, mineral wool or polymer sheets with low electrical and thermal conductivity. Drive shafts: a motor per wheel with a constant-velocity joint. Latch backup: a capacitor or small battery that drives latches closed on loss of power. Master flush: a valve sequence run by a timer or PLC.',
 'C':'HelioMesh: optical or microwave links between chain satellites; a rectenna or photovoltaic receiver at the ground hub; standard spacecraft radios for on-board coordination. Water tunnel: bored tunnel sections with lock gates and surface drain shafts. Airship delivery: a cargo airship with a sling or bay. Spare fuel: a vented, rated fuel cabinet near the tool store with a depot restock schedule. Decontamination: standard government protocol as baseline, with the cleaner-plus-vortex-bath and ion modes as add-ons.',
}
CLAIMS={
 'A':[('A rack system comprising: a rack having rack pieces; a plurality of rack feet under the rack; a rack pad at each foot; and a wrap that covers the feet, the pads, the rack pieces and the rack, or most of them.','K1/K2'),
      ('The rack system of claim 1, wherein the feet and pads are flexible and the rack sits in a rack container, a wall unit or a room of the incorporated applications.','K1'),
      ('The rack system of claim 1, wherein the wrap covers selected pieces only (C mode), most of the rack (M mode), or the whole rack including the feet and pads (P mode).','K2'),
      ('A carrier path comprising: an almost-closed pipe or tunnel through which carriers or light travel; and a vent strip or slot along the top of the pipe that lets heat out, wherein several such pipes are stacked to fill the space above.','K3'),
      ('The carrier path of claim 4, further comprising half-pipe lanes and closed circle tunnels kept as other modes of the same path.','K3'),
      ('A processing arrangement comprising: a source; a processing part selected from a GPU, a CPU, an HBM and an instruction-set unit; and a super path that connects the source to the processing part with no separate store and no separate feed.','K4'),
      ('The processing arrangement of claim 6, wherein several processing parts are joined as one super unit for the rack so that fewer separate HBM, GPU and CPU parts are used, and the super path is small and flexible.','K4'),
      ('A path comprising a split between a light-only path section and a stacked-cup carrier section, the path having a no-light case and a smaller version for small parts, and diodes where they make the path better.','K5'),
      ('An arrangement for tiny pieces comprising: a dense packing region in which more pieces are packed into a single space; a safety net that catches and collects pieces; and a predictor that knows when a piece is going to drop or fall off.','K7'),
      ('The rack system of claim 1, wherein the rack container is capsule-shaped, rectangular or hexagonal, chosen per enclosure by tests.','K6'),
      ('A path traffic arrangement in which burst timing is keyed by light colour, by a relevant weight, by frequency or by priority, under the control layer of application 64/205,084.','#66-#70'),
      ('A lane arrangement in which narrower, faster lanes feed a gate and wider lanes leave the gate, with lane counts and widths chosen by tests.','#98')],
 'B':[('A building energy arrangement comprising: a steam riser disconnected from a building heating system; a unit hooked to the riser that generates power from, or stores energy of, the riser steam; and an account that gives the energy to tenants or the owner as credit or uses it to run tools or hydraulics.','#343'),
      ('A vehicle comprising a plurality of tires each driven by its own independent drive shaft, with the engine, battery and other drive parts placed as in the incorporated split-body vehicle.','#352'),
      ('A pump-free loop arrangement comprising several loops and compression chambers arranged so that the loop runs without a pump.','#356'),
      ('A latch arrangement comprising latches of the incorporated applications and a stored-energy store or small battery box arranged so that when power goes out the latches can be set closed.','#361'),
      ('A safety sequence comprising a master flush, run automatically or manually, that fast-seals all parts in proper order using pumps, gravity or plumbing, whichever tests show is best.','#368'),
      ('A power arrangement comprising a battery tied to the grid, to the power supply and to the DC unit so the battery can be filled, with cooling and heat reuse.','#353'),
      ('A multi-unit building comprising non-conducting or barely conducting dividers in the walls so each apartment is boxed in.','#350'),
      ('A backup arrangement tapped into the grid and double-connected to handle a surge of energy going back through it.','#348')],
 'C':[('A space power relay system comprising: deployable satellites that go to locations near the sun, store solar  in a chain; a larger satellite orbiting the Earth that receives the chained energy; and a ground hub on Earth that catches the power beamed from the chain.','#322/#369'),
      ('The system of claim 1, wherein the satellites drive on their own and carry on-board communications that coordinate their function and movement.','#375'),
      ('The system of claim 1, further comprising a sun ring as a far-future top tier of the chain.','#323'),
      ('A water conveyance network comprising tunnels between bodies of water and drought areas, a separate storage and desalination facility, and canal-lock-style doors that close off each tunnel section, each section having surface drains so pressure is better handled and access for people or bots.','#321/#367'),
      ('A field-unit logistics arrangement comprising: line units of a spider family that form a replacement chain; a backup-unit store; and, when the family is not running, a downed unit carted off by another unit or as a ground leader decides.','#377'),
      ('A site store comprising a safe enclosure near the arms and tools storage holding fuel not already on the equipment, from which the proper machines and tools are filled when needed, restocked from a depot.','#374'),
      ('A delivery arrangement in which a big spider or hive unit is delivered by an airship and transforms on arrival.','#363'),
      ('A resource arrangement in which spider-family cleanup material is reused as biodiesel, fertilizer, or broken-down compounds and gases, and List-B materials have bonds broken or added so they can fuel or become better materials for the spider family.','#331/#330')],
}
ABS={'A':'Rack feet, rack pads and a wrap covering the feet, pads, rack pieces and whole rack; an almost-closed stacked pipe with a top vent strip; a super path with no separate store or feed connecting a source to a GPU, CPU, HBM or instruction-set unit, and a super unit for the rack; a split light-only / cup-stack path with a no-light case and small versions; tiny-piece safety nets; and further light, timing, store, coding and control versions, each with lower and higher market modes.',
     'B':'Power or stored energy taken from a disconnected steam riser and given as tenant or owner credit; double-connected grid backup; battery-to-grid tied to the DC unit; non-conducting apartment dividers; an independent drive shaft per tire; a pump-free multi-loop with compression chambers; a latch hold-closed backup store; a master flush sequence; and freezer, oil-loop and material versions, each with lower and higher market modes.',
     'C':'Chained deployable satellites that store solar energy and pass it along to an Earth-orbiting collector and a ground hub, with on-board coordination; a water tunnel network with canal-lock section doors and surface drains; and spider-family delivery by airship, space residence, replacement chains, spare-fuel store-and-fill, cleanup reuse, bond change and unbond, oxygen kits and decontamination options, each with lower and higher market modes.'}

import re,html,json
import gen
from scan_t3640u import classify,EXPORT_RX,PUBLIC_FLAG
H=html.escape
PA={
'optical':[('EP 0634854 B1','Packet switch buffering lower-priority packets in recirculation delay lines','https://data.epo.org/publication-server/rest/v1.2/publication-dates/20021009/patents/EP0634854NWB1/document.pdf'),('US 8,315,267 B2','Switch buffer releasing packets when enough wavelengths are vacant','https://patents.google.com/patent/US8315267B2/en'),('US 2007/0177871 A1','Burst transmission using wavelength separation by offset time','https://www.patents-review.com/a/20070177871-method-transmitting-burst-wavelength-separation-optical.html'),('US 4,689,793','Optical logic and memory apparatus (polarization-bistable laser)','https://exa.ai/library/legal/patent/xmv13p24vsk'),('US 7,953,307','Optical waveguide with bistable transmission states','https://exa.ai/library/legal/patent/5z15vr68t7g')],
'cooling':[('US 2023/0010514 A1','Ionic wind generator cooling inside an electronics housing','https://patents.google.com/patent/US20230010514A1/en'),('US 2010/0116460 A1','Distributed ventilation boundary using EHD fluid accelerators','https://www.freepatentsonline.com/y2010/0116460.html'),('US 8,824,142','EHD fluid mover for thin electronic devices','https://www.freepatentsonline.com/8824142.html'),('US 12,300,579 B2','Liquid-cooled interposer for an IC stack','https://exa.ai/library/legal/patent/ppvjlj9vt95'),('US 7,928,563 B2','3-D ICs with microfluidic interconnects','https://patents.google.com/patent/US7928563B2/en'),('US 11,462,512 B2','3-D microelectronic package with embedded cooling channels','https://patents.google.com/patent/US11462512B2/en')],
'qubit':[('US 11,205,133','Vibrationally isolated cryogenic shield for local high-quality vacuum (ion trap)','https://exa.ai/library/legal/patent/vff8vf334kw'),('US 11,749,518','Package comprising an ion trap with getter near the trap','https://patents.us/US11749518'),('US 12,531,227 B2 (US 2023/0298880)','Compact vacuum packaging with getter-textured inner walls for ion traps','https://www.patents-review.com/a/20230298880-compact-vacuum-packaging-technology-usable-ion-traps.html'),('US 10,998,163 B2','Cryogenic trapped-ion system','https://patents.google.com/patent/US10998163B2/fi')],
'security_hw':[('US 11,709,970','One-way communication data diode on a chip','https://patents.justia.com/patent/11709970'),('EP 3203702 A1','Optical data diode with isolated power supplies','https://exa.ai/library/legal/patent/2vtv6fhkbzt'),('US 2022/0191204 A1','Air gap-based network isolation device','https://patents.google.com/patent/US20220191204A1/en')],
'robot':[('US 2006/0161302 A1','Robotic tool coupler rapid-connect bus (tool ID on coupling)','https://www.freepatentsonline.com/y2006/0161302.html'),('WO 2017/060735 A1','Robotic arm with electronically controllable tool attachment','https://patents.google.com/patent/WO2017060735A1/en'),('US 12,447,631 B2','Automated robotic tool selection','https://patents.google.com/patent/US12447631B2/en'),('US 2022/0226994 A1','Heterogeneous multi-robot scheduling','https://patents.google.com/patent/US20220226994A1/en'),('US 9,008,839 B1','Allocating tasks to a plurality of robotic devices','https://patents.google.com/patent/US9008839B1/en')],
'materials':[('US 6,124,635','Functionally gradient integrated metal-ceramic member (AlN / Cu alloy)','https://exa.ai/library/legal/patent/s1vjj70cgp3'),('US 6,248,290','Functionally gradient material and method','https://patents.justia.com/patent/6248290'),('CN 104064478 B','Copper / aluminium nitride composite heat-conducting substrate','https://patents.google.com/patent/CN104064478B/en')],
'energy_store':[('US 12,040,471 B2','Battery cells and metal-hydride hydrogen tanks in a shared body','https://exa.ai/library/legal/patent/2jzl585d06h'),('US 11,088,401 B1','Tubular battery pack with thermal management','https://exa.ai/library/legal/patent/8p52gtwcpmj')],
'vehicle':[('US 2009/0134663 A1','Expandable mobile facility trailer with outriggers','https://www.freepatentsonline.com/y2009/0134663.html'),('US 4,055,206','Composite shop trailer','https://www.freepatentsonline.com/4055206.html'),('US 4,270,791','Expansible enclosure','https://patents.justia.com/patent/4270791')],
'soft_arm':[('US 10,889,004 B2','Soft robotic grippers with vacuum support','https://patentsdb.com/patent/US10889004B2'),('US 10,953,551','Soft actuator and gripper assembly with suction cup','https://exa.ai/library/legal/patent/8469t36jmnr'),('US 9,314,933','Robot having soft arms for locomotion and grip','https://patents.justia.com/patent/9314933'),('CN 122008302 A','Octopus sucker manipulator','https://eureka.patsnap.com/patent/CN122008302A')],
'water':[('US 2011/0220212 A1','Brine discharge assembly with outlet diffuser','https://www.patents-review.com/a/20110220212-brine-discharge-assembly.html'),('US 2010/0116726 A1','Effluent discharge through branched seabed pipeline','https://patents.justia.com/patent/20100116726'),('US 12,173,729','Brine dispersal system (multi-outlet, low pressure)','https://patents.us/US12173729'),('DE 4008572 A1','Sea-water desalination in concrete tunnels','https://www.freepatentsonline.com/DE4008572.html')],
'space_power':[('US 4,305,555 A','Solar energy system with relay satellite','https://patents.google.com/patent/US4305555A/en'),('CN 103078678 B','Satellite-borne laser wireless energy transfer between spacecraft','https://patents.google.com/patent/CN103078678B/en'),('US 7,423,767','Transmitting energy via a laser beam with alignment feedback','https://www.freepatentsonline.com/7423767.html'),('US 11,418,064','Disjointed space-based power beaming','https://exa.ai/library/legal/patent/79l0755x1hm')],
'space_station':[('NASA TOP2-299','Modular artificial-gravity orbital refinery spacecraft','https://technology.nasa.gov/patent/TOP2-299'),('NASA TOP2-311','Spacecraft with artificial gravity modules','https://technology.nasa.gov/patent/TOP2-311'),('US 10,099,805 B2','Artificial gravity system with rotating hub and rotary seals','https://patents.google.com/patent/US10099805B2/en'),('US 2015/0108280 A1','Variable gravitational field in a toroidal space station','https://patents.google.com/patent/US20150108280A1/en')],
'space_tug':[('US 2009/0101757 A1','GEO platform construction using a solar-electric propulsion tug','https://www.freepatentsonline.com/y2009/0101757.html'),('EP 4667365 A2','Multi-orbital transfer vehicle constellation','https://data.epo.org/publication-server/rest/v1.2/patents/EP4667365NWA2/document.html'),('US 5,595,360 A','Optimal transfer orbit trajectory using electric propulsion','https://patents.google.com/patent/US5595360')],
}
FAMRX=[('qubit',r'qubit|ion trap|trapped'),('security_hw',r'air.gap|data diode|light.tight|baffle'),('space_tug',r'tug|leo|geo\b|orbit transfer|ferr'),('space_station',r'station|spin ring|haven|gravity|dock|lunar|moon'),
 ('space_power',r'helio|beam|satell|space|sun ring|reflector|orbit|rectenna'),('soft_arm',r'octopus|arm|grappl|gripper|suction|claw|tentacle'),('water',r'brine|desal|water|tunnel|canal|aqueduct|diffuser|pipe'),
 ('energy_store',r'battery|h2|hydrogen|fuel|cell|charge|power cube|store'),('vehicle',r'trailer|axle|outrigger|vehicle|truck|split.?bay|wheel|tire'),('robot',r'spider|robot|unit|fleet|attach|tool|drone'),
 ('materials',r'material|mat\b|diamond|alloy|graded|sinter|skin|bond|layer|molecule|film|coat'),('cooling',r'cool|heat|thermal|vacuum|ion|airflow|fan|chamber|channel|stack|interposer|hbm|die'),('optical',r'.')]
def fam(t):
    for f,rx in FAMRX:
        if re.search(rx,t,re.I): return f
STOPW=gen.STOPW;WI=gen.WI
BADQ=re.compile(r'NOT verbatim|as a summary|paraphrase|relayed by parent as',re.I)
from content import SEAL_RX
def clean_msg(m):
    m=m.strip
    for _ in range(2):
        m=re.sub(r'^\s*"?\((?:[^]|\([^]*\))*\):\s*','',m)
        m=re.sub(r'^.{0,140}?\((?:[^]|\([^]*\))*verbatim(?:[^]|\([^]*\))*\)\s*:?\s*','',m)
    m=re.sub(r'^\[pos[^\]]*\]\s*\{[^}]*\}\s*','',m)
    mm=re.match(r'^.{0,400}?verbatim.{0,300}?\)\s*:\s*',m)
    if mm: m=m[mm.end:]
    m=re.sub(r'^\(verbatim\):\s*','',m).strip(' "')
    m=re.split(r'\[(?:SEALED|sealed)',m)[0]
    m=re.sub(r'\[[^\]]{0,80}\]','',m)
    return m.strip(' "')
def wdate(tid):
    d=WI[tid][0]
    if re.search(r'20\d\d',d): return re.split(r'\s\(|;|\s\|',d)[0].strip
    m=re.search(r'(\w{3} \d{1,2}(?:-\d{1,2})?, 20\d\d)',WI[tid][1][:250])
    return m.group(1) if m else ''
def okq(q): return len(q.strip(' "'))>=15 and not re.search(r'verbatim|relayed|SEALED|\(t\d+s\d+',q)
MANW={'H2':('',None),'ACC6':(None,('"?"',' (words master)')),
 'HGPUIMPROVE1':(None,('"?" (), applied to this pick','the pick of Nov 16, 2026'))}
def words(v,text):
    if v['id'] in MANW:
        t,fixed=MANW[v['id']]
        if fixed: return fixed
        v=dict(v); v['label']=t+' '+v.get('label','')
    tids=list(dict.fromkeys(re.findall(r't\d{3,4}u',' '.join([v.get('label',''),v['name'],str(v.get('words_src',''))]))))
    if not tids and re.search(r'\bv1\b',v.get('label','')): tids=['']
    kw={w for w in re.findall(r'[a-z]{4,}',text.lower) if w not in STOPW}
    for tid in tids:
        if tid in WI and wdate(tid) and not BADQ.search(WI[tid][1][:300]):
            msg=clean_msg(WI[tid][1]); sents=[x for x in re.split(r'(?<=[.!?])\s+',msg) if len(x.strip)>3 and not re.search(SEAL_RX,x,re.I)]
            if not sents: continue
            sc=sorted(((len(kw&set(re.findall(r'[a-z]{4,}',x.lower))),i) for i,x in enumerate(sents)),reverse=True)
            pick=sorted(i for c,i in sc[:2] if c>0) or [0]
            q='"'+gen.trimw(' … '.join(sents[i].strip for i in pick),170).strip('"')+'"'
            if okq(q): return q, tid+', '+wdate(tid)
    w=str(v.get('words') or '')
    if w and not BADQ.search(w[:300]):
        w=clean_msg(w); ws=re.findall(r'"([^"]{12,})"',w) or [w]
        q='"'+gen.trimw(ws[0],170).strip('"')+'"'
        if okq(q) and not re.search(SEAL_RX,q,re.I): return q,(tids[0]+' ' if tids else '')+re.sub(r'\s+',' ',str(v.get('words_src','')))[:60]
    nq=re.findall(r'"([^"]{12,})"',v['name'])
    if nq and not re.search(SEAL_RX,nq[0],re.I): return '"'+gen.trimw(nq[0],170)+'"',(tids[0] if tids else 'chain register')
    best=(0,None)
    for k2,(dt,msg) in WI.items:
        if not k2.startswith('t') or not re.search(r'20\d\d',dt) or BADQ.search(msg[:300]): continue
        for x in re.split(r'(?<=[.!?])\s+',clean_msg(msg)):
            sc=len(kw&set(re.findall(r'[a-z]{4,}',x.lower)))
            if sc>best[0] and len(x)>20 and not re.search(SEAL_RX,x,re.I): best=(sc,(k2,x,dt))
    # registry items: use the closest item row's own quoted words
    if 'registry' in v.get('label','') or not tids:
        rb=(0,None)
        for n,r in gen.rows.items:
            sc=len(kw&set(re.findall(r'[a-z]{4,}',gen.clean_name(r['name']).lower)))
            if sc>rb[0]: rb=(sc,n)
        if rb[0]>=4 and rb[0]>=0.4*max(1,len(kw)):
            q,w=gen.quote(int(rb[1]))
            if okq(q) and not re.search(SEAL_RX,q,re.I): return gen.trimw(q,180)+('' if q.endswith('"') else '"'), w+f' (item #{rb[1]})'
    if re.search(r'pick',v.get('label',''),re.I):
        t=tids[0] if tids else ''
        return '"?" (), applied to this pick',(t+(', '+wdate(t) if t in WI and wdate(t) else '')+' (picked)').strip
    if best[0]>=3:
        k2,x,dt=best[1]; return '"'+gen.trimw(x,170).strip('"')+'"', k2+', '+re.split(r'\s\(|;|\s\|',dt)[0].strip
    t=tids[0] if tids else ''
    d=(', '+re.split(r'\s\(|;|\s\|',WI[t][0])[0].strip) if t in WI else ''
    if re.match(r'PICK|EXP|IMP|SC',v['id']):
        return '"?" (), applied to this pick',(t+d+' (picked)').strip
    return 'GENERIC',(t+d) or 'chain register'
def chosen(v):
    c=re.sub(r'\s+',' ',str(v.get('chosen') or ''))
    sims=sorted(set(re.findall(r'\b(?:hm2?_[a-z0-9_]+|SC-T\d+U-\d+|LIB-[\w-]+|[a-z_]+_\d{3}\b)',v['name'])))
    t=re.findall(r'([CMP])-tier of (INV\d{3}|[A-Z][\w-]+)',c)
    short=('; '.join(f'{a}-tier of '+(f'item #{int(n[3:])}' if n.startswith('INV') else n) for a,n in t[:2])+' (combine run )') if t else ('scored in combine run  (all 2,536 items, both ways)' if '' in c else gen.trimw(c,80))
    return short+(('; sims: '+', '.join(sims[:3])) if sims else ''), (t[0][0] if t else (v.get('cmp') or 'M')), [int(x[1][3:]) for x in t[:2] if x[1].startswith('INV')]
def build_entries:
    ENT={'A':[],'B':[],'C':[]}; log=[]
    for b in 'ABC':
        for v in gen.VAR[b]:
            isp=bool(re.match(r'PICK|EXP',v['id']))
            if isp:
                k,why=classify(v['id'],v['name'],True)
                if k=='PLACE': ENT[b].append(dict(v=v,src='adopted pick'))
                else: log.append((v['id'],k,why,v['name']))
            elif gen.keep_variant(v): ENT[b].append(dict(v=v,src='the chain version'))
            else: pass  # handled in the 125 scan below
    pl=json.load(open('../placement.json'))
    for e in gen.L:
        if e['kind']=='VERSION' and e['status']=='GAP' and e['id'] not in pl:
            k,why=classify(e['id'],e['name'],False)
            if k=='PLACE': ENT[why].append(dict(v=e,src='the chain version ( scan)'))
            else: log.append((e['id'],k,why,e['name']))
    seen=set
    for b in ENT:
        ENT[b]=[x for x in ENT[b] if not (x['v']['id'] in seen or seen.add(x['v']['id']))]
    return ENT,log
ENT,LOG=build_entries
NOWORDS={'H5'}
for b in list(ENT):
    for x in [x for x in ENT[b] if x['v']['id'] in NOWORDS]: LOG.append((x['v']['id'],'VERIFY','the words for this version not found in the words index; held until the words are located',x['v']['name']))
    ENT[b]=[x for x in ENT[b] if x['v']['id'] not in NOWORDS]
SEALX={'HSTLCAM1','HSTLHEAT1','HSTL317','HSTLCLR1','HENDURE1','HINSERT1','HMULTITRAIT1'}
HOLDX={'HV2COOL1','HV2HEAT1','HV2DISP1','HV2SPKE1'}
PROCX={'HLOWTIERWIN'}
SRX=r'stealth|invisib|weapon|militar|missile|warhead|nuclear|kinetic strike|offensive'
for b in list(ENT):
    keep=[]
    for x in ENT[b]:
        v=x['v']
        if re.search(SRX,v['name'],re.I) or v['id'] in SEALX: LOG.append((v['id'],'SEALED','sealed-adjacent wording (stealth/military/nuclear)',v['name']))
        elif v['id'] in HOLDX or re.match(r'HV2',v['id']): LOG.append((v['id'],'HOLD','#320 storm family',v['name']))
        elif v['id'] in PROCX: LOG.append((v['id'],'PROCESS','tier note, not a product',v['name']))
        else: keep.append(x)
    ENT[b]=keep
ENT['BC']=ENT['B']+ENT['C']; ENT['D']=[]
for j,x in enumerate(ENT['A']): x['num']=4800+j
for j,x in enumerate(ENT['BC']): x['num']=5800+j
def section(b,vstart,figstart,secmap,entries=None):
    es=ENT[b] if entries is None else entries
    out=[];parts=[];figs=[];fams={}
    for j,x in enumerate(es):
        v=x['v']; num=x.get('num',vstart+j); text=gen.trimw(gen.vtext(v),170)
        q,when=words(v,text); ch,tier,hosts=chosen(v)
        when=re.sub(r'\b(t\d+u)\s+\1\b',r'\1',when)
        host=[]
        for h in hosts:
            if h in secmap: host.append(f'section 8.{secmap[h][0]} (element {secmap[h][1]})')
            elif str(h) in gen.rows: host.append(f'item #{h} ({gen.trimw(gen.short_title(gen.rows[str(h)]["name"]),50)}) of the incorporated applications')
        hs='; '.join(host[:1]) or 'any host apparatus of the incorporated applications'
        f=fam(text+' '+v['name']); fams.setdefault(f,[]).append(num)
        fig=figstart+j//12
        flags=[]
        if re.search(EXPORT_RX,text+' '+v['name'],re.I) and b in('A','B','C','BC'): flags.append('export check')
        if v['id'] in PUBLIC_FLAG: flags.append('public: '+PUBLIC_FLAG[v['id']])
        out.append(f'<p class="ve"><b>{num} — {H(text)}</b> <span class="meta">[{H(v["id"])}; {H(x["src"])}]</span><br>'
          f'<b>Tier:</b> {tier} (every lesser tier stays a selectable option). <b>Fits into:</b> {H(hs)}. '
          f'<b>Assembly:</b> fit at that host; join to its mode selector and the control-layer link; size by tests. FIG. {fig}.<br>'
          f'<b>The words:</b> {H(q)} <i>({H(when)})</i><br><b>Chosen by:</b> {H(ch)}</p>')
        parts.append((num,gen.trimw(re.split(r'[:;(—]',text)[0],60),gen.trimw(hs,60),'mode '+tier,v['id']))
    for k in range(0,len(es),12):
        figs.append((figstart+k//12,'GRP',f'chain versions {es[k].get("num",vstart+k)}–{es[min(k+12,len(es))-1].get("num",vstart+min(k+12,len(es))-1)} fitted to their host',[(es[k+i].get('num',vstart+k+i),gen.trimw(re.split(r'[:;(—,]',gen.vtext(es[k+i]['v']))[0],40),'','') for i in range(min(12,len(es)-k))]))
    pa='<h3>9.1 Prior art checked for these versions (general-term web search, Nov 30, 2026)</h3><table><tr><th>Family (numerals)</th><th>Reference</th><th>What it shows</th></tr>'
    for f,nums in fams.items:
        rs=PA.get(f,[])
        rng=f'({len(nums)} entries, {min(nums)}–{max(nums)})'
        for r in rs: pa+=f'<tr><td>{f} {rng}</td><td>{H(r[0])}</td><td>{H(r[1])}</td></tr>'
    pa+='</table><p>Each reference above shows its feature standing alone. None shows the version fitted to the host feature of apparatus with its C/M/P modes and control-layer link as described.</p>'
    return '\n'.join(out)+pa,parts,figs,fams

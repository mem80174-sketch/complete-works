import re, json, csv, collections, glob
from coverage import APP
import coverage2 as C2
BAD=re.compile(r'known on its own|none is claimed|BACKGROUND|prior art|Prior art|NEAR as above|CROWDED|US \d,\d{3},\d{3}|CN \d{6}',re.I)
C2.sents=[x for x in C2.sents if not BAD.search(x[1])]
toks=C2.toks
NI='/workspace/legal/09-new-ideas'
S4=f'{NI}/run-full-phase1-/step4'
words=json.load(open('words_index.json')); rows=json.load(open('master_rows.json')); cards=json.load(open('catalog_cards.json'))
iddesc=json.load(open(f'{S4}/IDDESC-.json')); tiers=json.load(open(f'{S4}/TIERS-ALL-ITEMS-.json'))
WRAW=open('/workspace/legal/WORDS-MASTER.txt').read
# sims serving
simserve=collections.defaultdict(list)
reg=json.load(open(f'{NI}/STEP4-SIM-LIBRARY/REGISTRY.json'))
for s in reg['sims']:
    for v in s.get('serves',[]):
        for k in re.findall(r'#(\d{1,3})\b',v): simserve['INV%03d'%int(k)].append(f"{s['id']} (sim library, added {s.get('added','')})")
        for k in re.findall(r'\b([A-Z][A-Z0-9\-]{2,})\b',v): simserve[k].append(f"{s['id']} (sim library, added {s.get('added','')})")
for f in [f'{S4}/SIM-RESULTS-.json',f'{NI}/run-fullrun-/step4/SIM-RESULTS-.json']:
    for s in json.load(open(f)):
        for v in s.get('serves',[]):
            m=re.match(r'INV-?(\d+)',v)
            k='INV%03d'%int(m.group(1)) if m else v
            simserve[k].append(f"{s['sim']} (worst/mid/best {s.get('worst')}/{s.get('mid')}/{s.get('best')} {s.get('unit','')}; model only)")
# chain membership
member=collections.defaultdict(list)  # vid -> [(item, tier)]
for it,d in tiers.items:
    for tier in 'CMP':
        for v in d.get(tier,[]):
            if tier=='C' or v not in d.get({'M':'C','P':'M'}[tier],[]):
                member[v].append((it,tier))
def kind(k):
    if re.match(r'(SEAL|MS-|TS-|NUC)',k) or k in ('INV043','INV303','INV304'): return 'SEALED'
    if k.startswith('PUB'): return 'PUBLIC'
    if k.startswith('CHOICE'): return 'optional design choice'
    if re.match(r'INV-?\d+$',k): return 'ROW'
    return 'VERSION'
PROCESS=re.compile(r'\b(fee|fees|bench|rule|process|loop|audit|report|ok to|ladder|full run|fullrun|logging|log |file today|counsel|usage|step4 run|super combine)\b',re.I)
def tids(s): return re.findall(r't\d{3,4}u',s)
def his_words(vid,desc,label,rowno=None):
    # 1 quoted segment in desc
    for src in (desc,):
        q=re.findall(r'"([^"]{12,300})"',src) or re.findall(r'“([^”]{12,300})”',src)
        if q:
            t=(tids(src+' '+label) or [''])[0]
            date=words.get(t,('',''))[0] if t else ''
            return f'"{q[0]}"', (t+(' '+date if date else '')).strip or label
    for t in tids(desc+' '+label):
        if t in words and len(words[t][1])>8:
            return '"'+words[t][1][:280]+'"', f"{t} {words[t][0]}".strip
        i=WRAW.find(t)
        if i>=0:
            seg=WRAW[i:i+400].split('\n')
            txt=' '.join(seg[:3])[len(t):].strip(' ]|:')[:280]
            if len(txt)>10: return '"'+txt+'"', t+' (words master)'
    m=re.search(r'row#(\d+)',desc) or re.search(r'#(\d{1,3})\b',desc)
    r=rowno or (int(m.group(1)) if m and 1<=int(m.group(1))<=377 else None)
    if r and str(r) in rows and rows[str(r)]['quote']:
        return rows[str(r)]['quote'][:300], f"row #{r}: {rows[str(r)]['source'][:120]}"
    m=re.search(r'#(\d{4})',desc+' '+label)
    if m and '#'+m.group(1) in words:
        return '"'+words['#'+m.group(1)][1][:280]+'"', f"#{m.group(1)} {words['#'+m.group(1)][0]}"
    return None,None
def plain(desc): return re.split(r'\s\|\s',desc)[0].replace('row#','#').strip
def classify(desc, prefer_app=None):
    r=C2.match(desc, apps=prefer_app)
    if not r or not r['top']: return 'GAP',{'score':0,'app':'','appno':'','quote':'','hit':[],'miss':r['q'] if r else [],'absent':r['absent'] if r else []}
    b=r['top'][0]; b['absent']=r['absent']; b['alt']=[(x['app'],x['score']) for x in r['top'][1:]]
    q=r['q']; rare=sorted(q,key=lambda t:-C2.idf(t))[:2]
    rarehit=sum(1 for t in rare if t in b['hit'])
    b['top_terms']=rare
    if b['score']>=0.6 and rarehit>=1: c='FILED'
    elif b['score']>=0.4: c='GENERAL'
    else: c='GAP'
    return c,b
def catalog_app(fs):
    return [a for a in re.findall(r'(PPA-FS-[A-G]|PPA-20[A-D]|PPA-\d+|PN-\d)',fs) if a in APP]
out=[]
for vid in sorted(set(tiers)|set(iddesc), key=lambda k:(kind(k)!='ROW',k)):
    if re.match(r'INV-\d+$',vid) and ('INV%03d'%int(vid[4:])) in (set(tiers)|set(iddesc)): continue
    k=kind(vid)
    d=iddesc.get(vid,['',''])
    desc,label=(d[0],d[1] if len(d)>1 else '')
    rowno=None
    m=re.match(r'INV-?(\d+)$',vid)
    if m: rowno=int(m.group(1))
    e={'id':vid,'kind':k,'label':label}
    if rowno and str(rowno) in rows:
        R=rows[str(rowno)]; e['row']=rowno
        e['name']=re.sub(r'\*\*','',R['name'])[:240]
        e['words']=R['quote'][:320] if R['quote'] else None
        e['words_src']=R['source'][:160]
        card=cards.get('#%d'%rowno,{})
        e['cmp']=card.get('cmp',''); e['catalog_filing']=card.get('filing','')
        desc_full=re.sub(r'\(public base:.*?\)|\(working names?:.*?\)','',card.get('name') or R['name'])
        e['name']=re.sub(r'\*\*','',card.get('name') or R['name'])[:240]
    else:
        e['name']=plain(desc)[:240] if desc else vid
        desc_full=re.split(r'\s\|\s',desc)[0]
    if k=='SEALED':
        e.update(status='SEALED',words='(sealed — words kept in sealed files; not repeated here)',words_src='sealed register',chosen='sealed lane (named only)')
        out.append(e); continue
    if not e.get('words'):
        w,s=his_words(vid,desc,label,rowno)
        e['words'],e['words_src']=w,s
    st,r=classify(desc_full)
    capps=catalog_app(e.get('catalog_filing',''))
    if capps and st!='FILED':
        st2,r2=classify(desc_full,prefer_app=capps)
        if r2.get('score',0)>=0.45:
            st='FILED'; r=r2; r['note']='in the catalog-named filed family (term check passed)'
    e['status']=st; e['match']=r
    if k=='PUBLIC': e['status']='PUBLIC (not the standing alone)'
    if k=='optional design choice': e['status']='optional design choice — '+st+' (needs the adopt words)'
    if k=='VERSION' and PROCESS.search(desc) and st=='GAP': e['status']='PROCESS/RULE (not a claimable feature)'
    # chosen by
    ch=[]
    for it,tier in member.get(vid,[])[:6]:
        nm=rows.get(str(int(it[3:])),{}).get('name','') if re.match(r'INV\d{3}$',it) else iddesc.get(it,[''])[0]
        ch.append(f"{tier}-tier of {it} ({re.sub(r'[*]','',nm)[:50]})")
    e['chosen']=('combine  (Q20 tiers, TIERS-ALL-ITEMS-): '+'; '.join(ch)+(f' (+{len(member[vid])-6} more)' if len(member.get(vid,[]))>6 else '')) if ch else ''
    sims=simserve.get(vid,[])+(simserve.get('INV%03d'%rowno,[]) if rowno else [])
    if sims: e['chosen']=(e['chosen']+' | sims: ' if e['chosen'] else 'sims: ')+'; '.join(dict.fromkeys(sims))[:400]
    if not e['chosen']: e['chosen']='in combine  (all 2,536 items scored both ways); not a C/M/P pick for another item'
    w=0
    for it,tier in member.get(vid,[]): w+={'C':3,'M':2,'P':1}[tier]
    e['weight']=w+(5 if k=='ROW' else 0)+(4 if e.get('cmp')=='P' else 0)
    out.append(e)
json.dump(out,open('ledger.json','w'),indent=0)
c=collections.Counter(e['status'].split(' (')[0].split(' —')[0] for e in out); print(c)
c2=collections.Counter((e['kind'],e['status'][:12]) for e in out); print(c2)
print(sum(1 for e in out if not e.get('words')))

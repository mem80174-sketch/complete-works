""": Nov 18 standing rule pass (DERATING-2026-11-18.md; the #0913 / #0914 / 7:52 AM words), run as its OWN pass over every master row in this  run.
Every result: PAPER (the saved value, cited) | WORST (handicapped) | NORMAL / MIDDLE | BEST (over-capped = every parameter better than paper) | the COUNTERS.
Inputs allowed: the numbers (row text, the words citing the row, the saved Nov 18 classes), PUBLIC filler only for parts that are not the frame or the engines (labelled).
Optional-tagged (A) loss factors from Nov 18 section 3 are NOT used (not from the design). Over-capped best uses only the better options; nothing past physics.
Over-unity: any efficiency / share above 100 % is flagged FAIL. Where the text gives one value only for a quantity, worst / best for that quantity come from the OTHER options for it
if any; otherwise the spread for that quantity is an open question (hint-free), the paper value still stands. Bench / measured is not the test."""
import sys as _gs; _gs.path.insert(0,'/workspace/legal/09-new-ideas/full-run-/step4'); import guard_t4298u  #  full write guard
import json,re,statistics as stt,time,sys,collections
S='/workspace/legal/09-new-ideas/full-run-/'
sys.path.insert(0,'/workspace/legal/09-new-ideas/full-run-/step4'); sys.path.insert(0,'/workspace/legal/09-new-ideas/full-run-/step4'); import loader_t4298u as LW
MT=open('/workspace/legal/INVENTIONS-MASTER.md').read
rows={}
for l in MT.split('\n'):
    m=re.match(r'^\| *(\d+) *\|([^|]*)\|',l)
    if m and int(m.group(1)) not in rows: rows[int(m.group(1))]=l
EXCL={43,303,304,30}|set(range(296,316))
W=[m for m in LW.load if m['id']!='']
WID={m['id']:m for m in W}
HISTXT_=lambda: '\n'.join(HISONLY(m) for m in W if re.match(r'(t\d+u|#\d{4})$',m['id']))
UNITS={'TB/s':('higher','bandwidth'),'GB/s':('higher','bandwidth'),'Tb/s':('higher','bandwidth'),'Gb/s':('higher','bandwidth'),'km':('higher','range'),'%':('higher','share'),
       'x':('higher','multiple'),'kW':('label','power'),'MW':('label','power'),'GW':('label','power'),'W':('label','power'),'kWh':('higher','energy'),'MWh':('higher','energy'),'Wh':('higher','energy'),
       'years':('higher','life'),'yr':('higher','life'),'pJ/bit':('lower','energy per bit'),'pJ':('lower','energy per bit'),'dB':('lower','loss'),'ns':('lower','latency'),'ms':('lower','latency'),
       'um':('label','size'),'µm':('label','size'),'nm':('label','size'),'mm':('label','size'),'m':('label','size'),'ft':('label','size'),'kg':('lower','mass'),'t':('label','mass'),
       '$':('lower','cost'),'C':('label','temperature'),'K':('label','temperature'),'GB':('higher','capacity'),'TB':('higher','capacity'),'MPa':('higher','strength'),'GPa':('higher','strength'),'Hz':('label','rate'),'GHz':('higher','rate')}
UR='|'.join(sorted((re.escape(u) for u in UNITS if u!='$'),key=len,reverse=True))
NUM=re.compile(r'(?<![\w.])(\d{1,3}(?:,\d{3})+|\d+(?:\.\d+)?)\s?('+UR+r')(?![\w/])')
DOL=re.compile(r'\$\s?(\d{1,3}(?:,\d{3})+|\d+(?:\.\d+)?)\s?(B|M|K|k)?')
EFF=re.compile(r'efficien|COP|recover|kept|yield|share',re.I)
PUBCTX=re.compile(r'PUBLIC|public|Micron|NVIDIA|NVL72|Starship|Falcon|Raptor|comparison|optional|derived|review',re.I)
def HISONLY(m):
    t=m['txt']
    if m['id'].startswith('#'): return t
    q=re.match(r'\s*"(.*?)"\s*(?:\n|$)',t,re.S)
    if q: return q.group(1)
    first=re.split(r'\n\s*(?:=|Decision:|optional|Count as received|the ACTION|Note:|\[optional)',t,1)[0]
    if re.match(r'\s*(=|optional|Count as received|the ACTION|Numbers traced|Decision)',first,re.I): return ''
    return first
def HISMSG(m): return bool(re.match(r'(t\d+u|#\d{4})$',m['id'])) and bool(HISONLY(m))
HISTXT=HISTXT_
def nums(txt):
    out=[]
    for m in NUM.finditer(txt):
        v=float(m.group(1).replace(',','')); u=m.group(2); ctx=txt[max(0,m.start-60):m.end+30].replace('\n',' ')
        if PUBCTX.search(txt[max(0,m.start-60):m.end+20]): continue
        out.append((u,v,ctx))
        for o in re.finditer(r'\s*(?:or|to|-|/)\s*(\d{1,3}(?:,\d{3})+|\d+(?:\.\d+)?)(?![\d.])',txt[m.end:m.end+25]):   # "1200 km or 1260"
            out.append((u,float(o.group(1).replace(',','')),ctx+' (same unit, the "or" option)')); break
    for m in DOL.finditer(txt):
        v=float(m.group(1).replace(',',''))*{'B':1e9,'M':1e6,'K':1e3,'k':1e3,None:1}[m.group(2)]; out.append(('$',v,txt[max(0,m.start-60):m.end+30].replace('\n',' ')))
    return out
# the counters from Nov 18 section 8 (tagged the) for the chip / package family
D=open('/workspace/legal/09-new-ideas/fresh-sim-2026-11-16/DERATING-2026-11-18.md').read
sec8=D.split('## 8. Counters',1)[1].split('## 9.',1)[0]
C8={}
for l in sec8.split('\n'):
    c=[x.strip for x in l.strip.strip('|').split('|')]
    if len(c)>=3 and c[0] and not c[0].startswith('---') and c[0]!='Loss': C8[c[0]]=c[2][:400]
CHIP=re.compile(r'TB/s|HBM|memory tower|latch|CPU|GPU|package|rack|NVL72|optical lane|stack',re.I)
LOSSW=['heat','cool','leak','wear','drag','loss','vibrat','wave','corros','foul','latency','power','noise','fatigue','crack','drift']
def lossset(t): t=t.lower; return {w for w in LOSSW if w in t}
import glob as _gl
PK=[]
for _f in _gl.glob('/workspace/legal/09-new-ideas/run-file-packets-/packets/*/*.md')+_gl.glob('/workspace/legal/09-new-ideas/run-file-packets-/scratch/*spec*.md'):
    if '.bak' in _f: continue
    for _p in re.split(r'\n\s*\n',open(_f,errors='replace').read): PK.append((_f.split('/')[-2]+'/'+_f.split('/')[-1],_p))
IDD=json.load(open(S+'step4/combine-/IDDESC-.json'))
STOP=set('should would could things thing which there their about using system device inventions invention option options public version versions\nentry kept tested master words'.split)
res={}; qs=[]
for n,row in sorted(rows.items):
    if n in EXCL: continue
    k='INV%03d'%n
    quoted=' | '.join(q for q in re.findall(r'"([^"]{6,})"',row) if q[:40] in HISTXT)
    ids=list(dict.fromkeys(re.findall(r'\b(t\d{3,4}u)\b',row)))
    for kn in set(re.findall(r'\b(H[A-Z0-9]+(?:-[A-Z0-9]+)*)\b',row)):          # the knobs named in the row -> the tNu each knob came from
        dd=IDD.get(kn)
        if dd: ids+=re.findall(r'\b(t\d{3,4}u)\b',' '.join(map(str,dd)))
    ids=list(dict.fromkeys(ids))
    kw=[w.lower for w in re.findall(r'[A-Za-z]{6,}',row.split('|')[2] if '|' in row else '') if w.lower not in STOP][:6]
    kwhits=[m for m in W if HISMSG(m) and len(kw)>=2 and sum(w in HISONLY(m).lower for w in kw)>=2][:40]
    srcs=([('master row #%d (the quoted words only)'%n,quoted)] if quoted else [])+[(i,HISONLY(WID[i])) for i in ids if i in WID and HISMSG(WID[i])]+[(m['id'],HISONLY(m)) for m in W if HISMSG(m) and re.search(r'#%d\b'%n,HISONLY(m))][:80]+[(m['id'],HISONLY(m)) for m in kwhits]
    pkh=[('packet:'+f,p) for f,p in PK if re.search(r'#%d\b|INV-?0*%d\b'%(n,n),p) or (len(kw)>=3 and sum(w in p.lower for w in kw)>=3)][:20]
    srcs=srcs+pkh
    srcs=list({sid+str(hash(t))[:6] if sid.startswith('packet:') else sid:(sid,t) for sid,t in srcs}.values)
    grp=collections.defaultdict(list)
    for sid,txt in srcs:
        for u,v,ctx in nums(txt): grp[u].append({'value':v,'src':sid,'context':ctx})
    quants={}
    for u,lst in grp.items:
        direc,fam=UNITS.get(u,('label','?'))
        vals=sorted({x['value'] for x in lst})
        paper=lst[0]   # first cited value (row text first) = the saved value
        over=False
        if u=='%' and EFF.search(' '.join(x['context'] for x in lst)) and max(vals)>100: over=True
        if len(vals)>=2 and direc in ('higher','lower'):
            lo,hi=vals[0],vals[-1]; worst,best=(lo,hi) if direc=='higher' else (hi,lo); mid=stt.median(vals)
            if u=='%' and best>100 and EFF.search(paper['context']): best=100.0
            q={'paper':paper['value'],'paper_src':paper['src'],'worst (handicapped: the least favourable option)':worst,'middle (median of the options)':mid,
               'best over-capped (the most favourable option; all the bests together in the item line)':best,'his_options':vals[:12],'better':direc,'all_values_from':sorted({x['src'] for x in lst})[:10],'status':'W/M/B EXECUTED from the options'}
        elif len(vals)>=2:
            q={'paper':paper['value'],'paper_src':paper['src'],'his_options (kept, none locked)':vals[:12],'better':'which end is better for this quantity is an open question','status':'options kept; direction question','all_values_from':sorted({x['src'] for x in lst})[:10]}
            qs.append({'item':k,'question':'For %s in %s, which way is better?'%(fam,k),'context':paper['context']})
        else:
            q={'paper':paper['value'],'paper_src':paper['src'],'status':'paper only: one value of the for this quantity in the sources read; worst / best spread for it is an open question','context':paper['context']}
            qs.append({'item':k,'question':'What range (worst to best) do you want tested for this value of yours: "%s"?'%paper['context'].strip[:160]})
        if over: q['over_unity_check']='FAIL: a share/efficiency above 100 % appears in the values; capped at 100 % for best'
        else: q['over_unity_check']='PASS'
        quants[u]=q
    # over-capped item line: every quantity at its best the option at once
    oc={u:q.get('best over-capped (the most favourable option; all the bests together in the item line)') for u,q in quants.items if 'best over-capped (the most favourable option; all the bests together in the item line)' in q}
    ls=lossset(row)
    ctr=[('#%d'%m_,rows[m_].split('|')[2].strip[:70]) for m_ in rows if m_!=n and m_ not in EXCL and len(ls & lossset(rows[m_]))>=2][:6] if ls else []
    c8={a:b for a,b in C8.items} if CHIP.search(row) else {}
    res[k]={'title':row.split('|')[2].strip[:140],'quantities':quants,'over_capped_item_line':oc,
            'his_counters (the items addressing the same loss words, ; options, not picks)':ctr,
            'his_counters_nov18_section8 (chip / package family, tagged the in DERATING-2026-11-18)':c8,
            'pass_status':('EXECUTED: W/M/B from the options on %d quantit%s'%(sum(1 for q in quants.values if q['status'].startswith('W/M/B')),'y' if sum(1 for q in quants.values if q['status'].startswith('W/M/B'))==1 else 'ies')) if any(q['status'].startswith('W/M/B') for q in quants.values)
                          else ('EXECUTED: paper values listed; spread is an open question' if quants else 'EXECUTED: no number+unit found in the %d the-word sources read for #%d (row quotes, tNu the row and its knobs cite, words citing #%d, title-keyword matches, the packets); this is a search limit, not a finding about the numbers; the item W/M/B runs on its executed sims over the options'%(len(srcs),n,n))}
    res[k]['sources_read']=[sid for sid,_ in srcs][:40]
L=json.load(open(S+'step4/LOOP-RESULTS-.json')) if __import__('os').path.exists(S+'step4/LOOP-RESULTS-.json') else json.load(open(S+'step4/LOOP-RESULTS-.json'))
RK={'heights_m ( "" and  179 "the same" / 180 / 178 / 176; none locked)':[120,121,122,123,124,125,126,127,128,176,178,179,180],
    'diameters_m (-; exact 9 stays; none locked)':[6,7,8,9,10,11,12,15,18,21],
    'walls_in ( ""; the steps only)':[1,2,3,4,6,8,12,16,24,32,48,64],
    'engine hole layouts':['12 holes','6 large / 2 mid / 6 small']}
for k in ('INV395','INV397','INV398'):
    if k in res:
        sims={i:{x:L['sims'][i].get(x) for x in ('worst','mid','best','unit','verdict','executed')} for i in ('needs_inout_wall_sweep_photo_','needs_inout_wall_sweep_sketch3_','needs_vehicle_requirements_','needs_inout_photo_shape_frame_engine_') if i in L['sims']}
        res[k]['rocket_his_option_sets']=RK; res[k]['rocket_executed_physics_WMB (over the options; CFRP the filed material PPA-3 cl.7, property values PUBLIC)']=sims
        res[k]['rocket_open']='engine mass and Isp stay needs_sim; not invented; no derived km/s or MN presented as the engine'
cnt=collections.Counter(('W/M/B from the options' if 'W/M/B' in v['pass_status'] else 'paper values only; spread question' if 'paper values' in v['pass_status'] else 'unit scan picked no value; question') for v in res.values)
ou=[(k,u) for k,v in res.items for u,q in v['quantities'].items if q['over_unity_check'].startswith('FAIL')]
out={'run':' run,  Nov 18 W/M/B pass (the words through the log at run time; search: row quotes, row tNu, knob tNu, words citing #N, title keywords, the packets read-only) (own pass; DERATING-2026-11-18 rule, #0913/#0914)','generated':time.strftime('%Y-%m-%d %H:%M PT'),'rule':__doc__,
     'items':res,'counts':dict(cnt),'over_unity_flags':ou,'questions_hint_free':qs,
     'not_used':'Nov 18 section 3 loss factors tagged A are not used. Nov 18 package headline (47/74/112 %) used A factors and is NOT reused as this pass.'}
json.dump(out,open(S+'NOV18-WMB-PASS-.json','w'),indent=1)
print(len(res),dict(cnt),'over-unity flags',len(ou),'questions',len(qs))

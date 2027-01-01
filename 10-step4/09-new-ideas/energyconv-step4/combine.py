import re, json, glob, os, collections, itertools
from msgs_all import load
from etopics import ROUTES, MATS
ev=json.load(open('EVIDENCE-ENERGY.json'))['ev']
INV='/workspace/legal/INVENTIONS-MASTER.md'
lines=open(INV,encoding='utf-8').read.split('\n')
rows=[];mats=[];seen=set;inmat=False
for l in lines:
    if l.startswith('## 2. The 11 sweep items'): inmat=True
    m=re.match(r'^\| *(\d+) *\|(.*)',l)
    if m:
        cells=[x.strip for x in m.group(2).split('|')]
        n=int(m.group(1))
        if not inmat and n not in seen: seen.add(n); rows.append(dict(key=f'INV{n:03d}',n=n,title=cells[0],label=cells[1] if len(cells)>1 else '',words=cells[2] if len(cells)>2 else '',src=cells[3] if len(cells)>3 else '',text=' '.join(cells)))
        elif inmat: mats.append(dict(key=f'MAT{n:02d}',n=n,title=cells[0],label=cells[2] if len(cells)>2 else '',words='',src=cells[3][:200] if len(cells)>3 else '',text=' '.join(cells)))
APPS={}
for f in sorted(glob.glob('/tmp/p17/PPA-*.txt')):
    APPS[os.path.basename(f)[:-4]]=open(f,errors='ignore').read
FORMRX={'therm':r'heat|cool|thermal|cold|\bice\b|freez|temperat|\bfins?\b|sink|hot\b','elec':r'power|electric|batter|grid|cable|current|volt|supercond|wire|energy door|store','light':r'light|laser|prism|optic|photon|diode','kin':r'vehicle|truck|drone|robot|motion|spin|wheel|pump|\bfans?\b|flow|artillery|hop|trailer|ship','pot':r'gravity|height|elevat|\blift|stack','chem':r'fuel|batter|chemical|electroly|combust|hydrogen|catalyt|exhaust','em':r'magnet|radio|induct|field|\brf\b|microwave','info':r'compute|\bcpu\b|\bcore\b|software|syldrun|security|data|\bbits?\b|\bcode|\bai\b|cuda|translat|chip|gpu|hbm'}
def forms(t): return {k for k,p in FORMRX.items if re.search(p,t,re.I)}
RIO={'R01':({'pot'},{'kin'}),'R02':({'kin'},{'elec'}),'R03':({'elec'},{'kin'}),'R04':({'chem'},{'therm'}),'R05':({'light'},{'chem'}),'R06':({'chem','elec'},{'elec','chem'}),
'R07':({'elec'},{'light'}),'R08':({'light'},{'elec'}),'R09':({'elec'},{'therm'}),'R10':({'therm'},{'elec'}),'R11':({'therm'},{'kin'}),'R12':({'therm'},{'elec','kin','therm'}),
'R13':({'therm'},{'therm'}),'R14':({'therm'},{'therm'}),'R15':({'therm'},{'light','em'}),'R16':({'kin'},{'therm'}),'R17':({'kin','pot'},{'pot','kin'}),'R18':({'chem'},{'kin','therm'}),
'R19':({'therm'},{'therm'}),'R20':({'em','elec'},{'elec','em'})}
PLAIN={'R01':'height/gravity to motion','R02':'motion to electricity (generator, regen braking)','R03':'electricity to motion (motors, pumps)','R04':'fuel burning to heat (with catalytic clean-up)','R05':'light to chemical (plants)','R06':'battery / fuel cell / electrolysis','R07':'electricity to light (lasers, LEDs)','R08':'light to electricity (solar, photodiodes)','R09':'electricity to heat (resistance)','R10':'heat to electricity (thermoelectric)','R11':'heat to work (engines, expansion)','R12':'waste-heat recapture','R13':'conduction spreading','R14':'convection (fluids, gases)','R15':'radiating heat away','R16':'friction to heat','R17':'tension / springs / constriction','R18':'metabolism / biological','R19':'melt-freeze / boil-condense storage','R20':'magnetic fields and radio'}
SIMOF={'R01':'E15','R02':'E16','R03':'E16 (motor eta OPEN)','R04':'E14','R05':'E17','R06':'E14','R07':'E6 (wall-plug OPEN)','R08':'E4, E5, E6','R09':'E8','R10':'E3, MC','R11':'E1, E2, E14','R12':'E1, E3, MC, Lean recapture','R13':'E11','R14':'E12','R15':'E7','R16':'E1 (friction heat recapture)','R17':'Lean ledger (elastic eta OPEN)','R18':'E18 (biology only)','R19':'E13','R20':'E20'}
LOWP={'R05','R18'}
rk=lambda k:k[:3]
RKEY={k[:3]:k for k in ROUTES}
MUSES={'M_solid_metal':['R13','R09','R02','R03','R06','R17','R20'],'M_solid_semi_crystal_glass':['R08','R07','R10','R13','R15'],'M_solid_polymer_composite':['R17','R13','R16'],'M_super':['R09','R20'],'M_liquid':['R14','R19','R01','R11','R06'],'M_gas':['R14','R11','R04','R19'],'M_plasma':['R07','R15','R11'],'M_gel_foam_aerogel':['R13','R14','R19'],'M_phase_change':['R19','R12'],'M_bio_organic':['R05','R18','R04'],'M_all_mats':list(RIO)}
K=[]
def add(key,kind,title,text,src,io=None,tag='the'):
    f=forms(text) if io is None else io[0]|io[1]
    K.append(dict(key=key,kind=kind,title=title,text=text,src=src,fin=(f if io is None else io[0]),fout=(f if io is None else io[1]),tag=tag))
for r in rows: add(r['key'],'invention',r['title'],r['text'],r['src'],tag=r['label'] or 'the')
for r in mats: add(r['key'],'material',r['title'],r['text'],r['src'],tag=r['label'])
add('CA','combo','Core A colour-decode hybrid core ()','light laser prism diode core cpu instruction holdgate heat syldrun',' RESULTS-CORECONV')
add('CZ','combo','Converter Z three-way honeycomb converter ()','converter adc dac serdes light laser prism diode catalytic heat syldrun',' RESULTS-CORECONV')
for a,t in APPS.items: add('APP_'+a,'filed app',a,t[:20000],'filed app text')
for k,p in ROUTES.items: add(k[:3],'route',PLAIN[k[:3]],k,' pics (PUBLIC)',io=RIO[k[:3]],tag='PUBLIC route; the apply-to-all ')
for m,us in MUSES.items:
    fi=set.union(*[RIO[u][0] for u in us]); fo=set.union(*[RIO[u][1] for u in us])
    add(m,'mat class',m,m,ev[m]['earliest'][0][0] if ev[m]['earliest'] else '',io=(fi,fo),tag='the mats ("", )')
add('HSYLCTL1','control','Syldrun control layer','syldrun control','/',io=({'info'},{'info'}),tag='the')
add('SECRETS','sealed','Trade-secrets catalog (pointer only)','','private catalog',io=(set,set),tag='the sealed')
add('NUCLEAR','sealed','Nuclear track (pointer only)','','private track',io=(set,set),tag='the sealed')
add('PENDULUM','the','Pendulum exchange, qualified (/)','pendulum kin pot','',io=({'kin','pot'},{'kin','pot'}),tag='the (qualified: not perpetual motion)')
idx={k['key']:k for k in K}
def hiswords(k,route):
    return bool(re.search(ROUTES[RKEY[route]],k['text'],re.I)) if k['kind'] in ('invention','material','filed app','combo') else False
def score(a,b):
    if a['kind']=='sealed' or b['kind']=='sealed': return None,'sealed (scored privately, not in open files)'
    note=[]
    if a['key']=='HSYLCTL1' or b['key']=='HSYLCTL1':
        o=b if a['key']=='HSYLCTL1' else a
        return (1.0 if (o['fin']|o['fout'])-{'info'} else 0.5),'Syldrun times/routes/gates it (raises use toward limits, never past)'
    feed=len(a['fout']&b['fin']); sh=len((a['fin']|a['fout'])&(b['fin']|b['fout']))/max(1,len((a['fin']|a['fout'])|(b['fin']|b['fout'])))
    s=1.0*min(feed,3)+1.0*sh
    if a['kind']=='route' and b['kind']=='route':
        if RIO[a['key']][1]>=RIO[b['key']][0] and RIO[b['key']][1]>=RIO[a['key']][0] and 'R12' not in (a['key'],b['key']):
            s-=3.0; note.append('closed loop: no gain (Lean loop_no_gain); needs outside input')
    if 'PENDULUM' in (a['key'],b['key']) and (a['kind']=='route' or b['kind']=='route'):
        note.append('qualified exchange only; losses count'); s-=0.5
    for x in (a,b):
        if x['key'] in LOWP: s-=0.5; note.append('low power density route (E17/E18)')
    if a['kind']=='route' and b['kind'] in ('invention','combo','material') and hiswords(b,a['key']): s+=0.5; note.append('already in the words')
    if b['kind']=='route' and a['kind'] in ('invention','combo','material') and hiswords(a,b['key']): s+=0.5; note.append('already in the words')
    return round(s,3),'; '.join(note)
pairs=0;neg=0;sealed=0;skipped=0;best=collections.defaultdict(list);NEG=[]
allscores=[]
for a,b in itertools.permutations(K,2):
    s,n=score(a,b); pairs+=1
    if s is None: sealed+=1; continue
    if s<0: neg+=1; NEG.append((a['key'],b['key'],s,n))
    allscores.append(s)
# per-invention headlines
PB={'R01':'E15','R02':'E16','R04':'E14','R05':'E17','R06':'E14','R08':'E4/E5','R07':'E6','R09':'E8','R10':'E3','R11':'E1','R12':'E1/E3','R13':'E11','R14':'E12','R15':'E7','R16':'E1','R17':'ledger','R18':'E18','R19':'E13','R20':'E20','R03':'E16'}
def mat_for(route,k):
    c=[m for m,us in MUSES.items if route in us and m!='M_all_mats']
    told=[m for m in c if re.search(MATS[m],k['text'],re.I)]
    return (told or c)[0]
HEAD=[]
for k in [x for x in K if x['kind'] in ('invention','combo','material')]:
    rel=[]
    for r in RIO:
        fi,fo=RIO[r]; v=(2 if fi&(k['fin']|k['fout']) else 0)+(1 if fo&(k['fin']|k['fout']) else 0)
        if r in LOWP: v-=1
        if v>=2: rel.append((v+(0.5 if hiswords(k,r) else 0),r))
    rel.sort(reverse=True)
    already=[r for _,r in rel if hiswords(k,r)]; new=[r for _,r in rel if not hiswords(k,r)]
    HEAD.append(dict(key=k['key'],title=k['title'][:140],already=already,new=new[:4],mats={r:mat_for(r,k) for r in new[:4]},n_routes=len(rel)))
# route coverage
RC={r:dict(rows_relevant=sum(1 for h in HEAD if r in h['already'] or r in h['new']),rows_already_his=sum(1 for h in HEAD if r in h['already']),
           filed_apps=[a for a,t in APPS.items if re.search(ROUTES[RKEY[r]],t,re.I)]) for r in RIO}
# message audit
M=load; allrx=re.compile('|'.join(f'(?:{p})' for p in list(ROUTES.values)+list(MATS.values)),re.I)
PER=[dict(id=m['id'],date=m['date'][:24],routes=[k[:3] for k,p in ROUTES.items if re.search(p,m['txt'],re.I)],mats=[k for k,p in MATS.items if re.search(p,m['txt'],re.I)],quote=re.sub(r'\s+',' ',m['txt'])[:240]) for m in M]
energy_msgs=sum(1 for p in PER if p['routes'] or p['mats'])
# Syldrun energy loops
SYL=[(PLAIN[r],{'R01':'level/height, flow','R02':'shaft speed, current','R03':'motor current, speed','R04':'exhaust O2/temperature (lambda-style)','R05':'light level, growth','R06':'cell voltage, temperature, state of charge','R07':'laser power monitor diode','R08':'photocurrent, irradiance','R09':'current, hot-spot temperature','R10':'hot/cold side temperatures','R11':'source/sink temperatures, pressure','R12':'outlet temperatures, unused-heat ledger','R13':'temperature gradient','R14':'flow, inlet/outlet temperature','R15':'surface + sky temperature, humidity','R16':'vibration, wear, temperature','R17':'strain, position','R18':'bio sensors (biology only)','R19':'melt fraction / store temperature','R20':'field strength, RF power'}[r],
      {'R12':'recapture_le_unused','R11':'carnot_bound, no_work_without_dT','R10':'carnot_bound','R09':'stage_out_le_in','R19':'stage_out_le_in','R13':'stage_out_le_in'}.get(r,'stage_out_le_in, chain_out_le_first_in')) for r in RIO]
OUT=dict(n_knobs=len(K),n_rows=len(rows),n_mats_rows=len(mats),n_apps=len(APPS),pairs=pairs,sealed_pairs=sealed,negative=neg,skipped=skipped,
         mean_score=sum(allscores)/len(allscores),route_cov=RC,syl=SYL,neg_examples=NEG[:60],neg_by_reason=collections.Counter(n.split(';')[0] for _,_,_,n in NEG).most_common,
         messages=len(M),energy_msgs=energy_msgs)
json.dump(OUT,open('COMBINE-ENERGY.json','w'),indent=1,default=list)
json.dump(HEAD,open('HEADLINES-PER-INVENTION.json','w'),indent=1)
json.dump(PER,open('INCLUSION-PER-MESSAGE-ENERGY.json','w'),indent=0,ensure_ascii=False)
json.dump([dict(key=k['key'],kind=k['kind'],title=k['title'][:200],src=k['src'][:200],tag=k['tag'][:120],fin=sorted(k['fin']),fout=sorted(k['fout'])) for k in K],open('KNOBS-ENERGY.json','w'),indent=0,ensure_ascii=False)
print('knobs',len(K),'rows',len(rows),'mats',len(mats),'apps',len(APPS),'pairs',pairs,'sealed',sealed,'neg',neg,'msgs',len(M),'energy msgs',energy_msgs)
print(OUT['neg_by_reason'])
for r,v in RC.items: print(r,PLAIN[r],v['rows_relevant'],v['rows_already_his'],len(v['filed_apps']))
print(sum(1 for h in HEAD if h['new']),'inventions with new routes'); print(HEAD[0]); print(HEAD[-1])

import csv, json, re, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
R='/workspace/legal/day-one-rebuild-2026-12-29/'
W=json.load(open('private/words_raw.json'))
items={i['id']:i for i in csv.DictReader(open(R+'tests/all-things/ITEMS.csv'))}
priv={int(k) for k,v in items.items if v['kind']=='dossier' and v['private']=='yes'}
N=set(range(27,35))|set(range(49,54))
def tags(s): return [int(m) for m in re.findall(r'(?:^|; )(\d+) ', s)]

# explicit mappings for key messages
E={
'':('split values too big for a format, grow values too small, codes for non-numbers','model.py split_grow'),
'':('W2 card: keep unlimited split, size shift, and split-then-shift','model.py split_grow'),
'card@4392':('W2 card: all three overflow options kept','model.py split_grow'),
'':('AC/DC and pendulum ideas; speed boosts and slowdowns along the path','model.py boost_slow'),
'':('run nonstop like a pendulum','model.py boost_slow'),
'':('speed boost and slowdown help continuous running','model.py boost_slow'),
'':('energy or bits taken when slowing are diverted to other work','model.py boost_slow'),
'':('boost without adding energy if possible','model.py boost_slow (break-even)'),
'':('pack more numbers into one space; safety nets catch lost tiny pieces','model.py safety_net'),
'':('avoid rounding; use primes, odds and evens','model.py carry_modes and banks'),
'':('rounding goes to the other side, the side takes whole','model.py carry_modes'),
'':('rounding totaled and difference taken back whole','model.py carry_modes'),
'':('padding is the rounding','model.py carry_modes'),
'':('split entries into odd and even sides with rounding filler','model.py carry_modes'),
'':('leftover ratio as rounding trick','model.py carry_modes'),
'':('rounding trick also for negatives','model.py carry_modes'),
'':('converter before a gate shrinks bits, reinstater after','model.py flashpoint'),
'':('small lanes within, above or under large lanes','model.py underlanes'),
'':('shoulder lanes used only in jams; charged lanes','model.py overflow'),
'':('emergency bridge lanes and side circles that swing bits ahead','model.py overflow'),
'':('recycle, dump or divert jams','model.py overflow'),
'':('priority traffic and throttle','model.py overflow'),
'':('half-pipe lanes on a decline widen for jams','model.py overflow (as shared spare capacity)'),
'':('lob bits over jams','model.py overflow (bypass)'),
'':('central hub feeding sized straight paths','model.py hub'),
'':('H-tree superlink sharing spare capacity','model.py hub and overflow'),
'':('solid paths for short, beamed for long','model.py interconnect'),
'':('branching tree or vein roads with switching tracks','model.py roots'),
'':('helices and tree and root concept','model.py roots'),
'':('all known trees, roots and helices','model.py roots (branching factors swept)'),
'':('lane tolls with leftover rounding carried until whole','model.py carry_modes'),
'':('multilayer lanes, open-middle pipe or light','model.py hub and interconnect'),
'':('HoldGate and crystal all-in-one','model.py carry_modes and combos'),
'':('scale down to .02 and boost, spinning trays, 1 to 64x pyramid, movie cube','model.py scale_boost, trays, pyramid, cube'),
'':('Collatz, inverse path lengths, sandwiched sub-1 lanes, Y split, in-road sensor','model.py collatz, lanes, inroad'),
'':('Collatz compression into HoldGate, rounding lane between every lane, golden/Mobius/chaos/Fibonacci/prime aids','model.py collatz, lanes, banks'),
'':('3D stacked cube or hex clusters with door pairings','model.py clusters'),
'':('HBM stacking hardware','model.py clusters'),
'':('crystal core and new materials','model.py combos (break-even)'),
'':('HoldGate-fenced rapid-fire exits','model.py exits'),
'':('cone entry spreading into 3D clusters','model.py hub'),
'':('H-tree in the cone with W overlay','model.py hub'),
'':('X, V, K, F, D, P, E, Y routes and loops','model.py letters and bypass'),
'':('rotated intersecting X-hub','model.py hub'),
'':('right-sized and morphing exits','model.py exits'),
'':('all security concepts in the code; GEM silicon hybrid','model.py security and combos'),
'':('independent multi-CUDA fallback planes','model.py security'),
'':('sub-level rounding underlanes','model.py underlanes'),
'':('underlanes under all lanes in all directions','model.py underlanes'),
'':('downstream tracing, clones, bots, shadows','model.py security'),
'':('tiny negative values multiplied then inflated','model.py negexp'),
'':('tiny -512x multiplication to giant numbers','model.py negexp'),
'':('no lower limit on scale','model.py negexp'),
'':('spread in all directions like roots or veins','model.py roots'),
'':('direct unequal paths and Flashpoints','model.py flashpoint'),
'':('laser prism crystal, hybrid copper, hop-past waves','model.py interconnect'),
'':('crystal wrap, multi streams, hardware path cut','model.py security'),
'':('temp cloud mode and undo of stolen-key actions','model.py security'),
'':('heat and energy-frequency sensing against device archives','model.py sensing'),
'':('add EM waves and light sensing','model.py sensing'),
'':('multiple laser colors','model.py sensing'),
'':('squared counts for bigger jumps','model.py power_jump'),
'':('search for the best power base','model.py power_jump'),
'':('sealed backup containers, color control, cloud-temp profiles, hopping and bait','model.py backups'),
'':('use power jumping for hopping','model.py backups'),
'':('EM waves and lasers carry b^k values','model.py carrier'),
'':('remainder-switched Collatz as a security measure','model.py security (Collatz state gate)'),
'':('uses heat measuring','model.py sensing'),
'':('movie cube rooms with HoldGates catching leftovers','model.py cube'),
'':('sliding cube rooms, tailored or identical','model.py cube'),
'':('apply cube idea everywhere','model.py cube'),
'':('movie cube, Rubik cube, folding blocks','model.py cube'),
'':('polarization stacking','model.py carrier (polarization channels)'),
'':('compression and folding methods','model.py collatz and negexp'),
'':('rotate, maze, prism bounce, hi/low short/long split','model.py lanes and security'),
'':('split traffic to pass jams and rejoin','model.py overflow'),
'':('color coding of signals','model.py backups and carrier'),
'':('cooling through the whole system','model.py combos (thermal)'),
'':('conduit box that stores, boosts and slows','model.py boost_slow'),
'':('filling in with larger and thinner lanes','model.py lanes'),
'':('failsafes for correct values','model.py safety_net'),
'':('faster goes the shorter side','model.py lanes'),
'':('temp clouds','model.py security'),
'':('separate compute for safety','model.py security'),
'':('living logs of normal and abnormal spikes','model.py sensing'),
'':('thin signals so piggybacking is easier to sense','model.py sensing'),
'':('archive and library rooms','model.py backups'),
'':('tiers by ease, speed and cost','RESULT.md tiers'),
'':('include engine, battery and fuel tech','model.py combos'),
'':('Syldrun in every test','model.py combos (control layer)'),
'':('egg-pod building security and contracts','not modeled: facility and contract layers have no numeric effect on this chip model; listed in COMBOS-OWED'),
}
RULES=[
 (r'collatz','Collatz','model.py collatz'),
 (r'golden|fib|chaos|mobius|prime','golden, Fibonacci, chaos, Mobius or prime aids','model.py banks'),
 (r'round|fraction|decimal|leftover','rounding and leftovers','model.py carry_modes'),
 (r'negative|exponent|power','negative scaling or powers','model.py negexp'),
 (r'jam|traffic|overflow|shoulder','traffic and jams','model.py overflow'),
 (r'root|vein|tree|heli','roots, veins, helices','model.py roots'),
 (r'lane','lanes','model.py lanes'),
 (r'cube|hex|stack','stacked or cube clusters','model.py clusters'),
 (r'hub|door|gate','hubs, doors, gates','model.py hub'),
 (r'laser|light|optic|prism|wave|wireless|cable|wire','optical, wave or wired links','model.py interconnect'),
 (r'heat|cool|thermal','heat and cooling','model.py combos (thermal)'),
 (r'cloud|temp|undo|bubble|revers','temp clouds and undo','model.py security'),
 (r'backup|archive|librar|color','backups, archives, color','model.py backups'),
 (r'log|sens|detect|monitor','sensing and logs','model.py sensing'),
 (r'secur|hack|encrypt|key|dmz|shadow|attack|shield|malic|filter|maze|decoy|bait','security layer','model.py security'),
 (r'cuda|code|software','code and CUDA','model.py security (CUDA bridge)'),
 (r'gem|gel|crystal|mat|ceramic|silicon','materials, GEM or crystal','model.py combos'),
 (r'energy|power|boost|speed','energy and speed','model.py boost_slow'),
]
PROC=r'combo|combine|step ?4|all my|everything|improve|max|tier|run|rerun|check|words|day one|include'
rows=[]; prows=[]
for w in W:
    t=' '.join(w['text'].split); tg=tags(w['inv']); id_=w['id']
    design=w['cat'] in ('design change/fix','invention idea','card answer')
    if w['why']!='tagged' and id_ not in E:
        if w['why']=='session' and not (design and re.search(r'bit|lane|math|round|collatz|cuda|secur|cloud|jam|path|cube|crystal|gem|heat|wave|light|laser|door|hub|code|root|tree|number|energy|speed',t,re.I)): continue
        if w['why']=='keyword' and not re.search(r'collatz|exponent|rounding|fib|golden|mobius|chaos|safety net|negative|math',t,re.I): continue
        if w['why']=='keyword' and w['cat'] not in ('design change/fix','invention idea'): continue
    ispriv = (bool(set(tg)&priv) and not (set(tg)&N)) or (59 in tg) or (183 in tg and id_ not in E) or (174 in tg and id_ not in E)
    if id_ in E: idea,where=E[id_]
    elif w['kind'] in ('card','log_card'):
        idea='card answer: '+t[:90]; where='not modeled: payment, publishing or unrelated card'
        if re.search(r'fix|F1|material',t): where='model.py combos (materials)' if 'F1' in t else 'not modeled: filing choice for another bundle'
    elif not design:
        idea='instruction: '+t[:90]; where='not modeled: process, status or question with no new design'
        if re.search(r'step ?4|all vs all|everything|tier|secrets|all my',t,re.I): where='followed as method: full inclusion, combination search, tiers'
        if 8039<=int(re.sub(r'\D','',id_) or 0)<=8058 and id_.startswith('t'): idea='Collatz exploration: '+t[:80]; where='model.py collatz (the sample values run)'
    else:
        idea=t[:110]; where=None
        for p,lab,wh in RULES:
            if re.search(p,t,re.I): idea=lab+': '+t[:90]; where=wh; break
        if where is None:
            where='followed as method: combination search' if re.search(PROC,t,re.I) else 'not modeled: no mechanism for this system stated'
        if w['why'] in ('keyword','session') and not (set(tg)&N) and where.startswith('model'):
            if not re.search(r'bit|data|number|math|round|lane|code|cuda|secur|signal|path|compute|chip|gpu|cpu',t,re.I):
                where='not modeled: about another invention ('+(w['inv'][:60] or 'untagged')+')'
    if 2858==int(re.sub(r'\D','',id_) or 0): where='not modeled: weapons-adjacent part left out'
    idea=idea.replace('\u2014','-').replace('\u2013','-')
    where=where.replace('\u2014','-').replace('\u2013','-')
    if id_ not in E and not ispriv:
        idea=idea.split(':')[0] if ':' in idea and idea.split(':')[0] in [r[1] for r in RULES]+['instruction','card answer','Collatz exploration'] else ('process or other design note' if design else 'instruction')
    where=re.sub(r'about another invention \(.*\)','about another invention',where)
    rec=[id_,idea,where,w['why'],w['time']]
    if ispriv:
        prows.append(rec); rows.append([id_,'private item, see private/WORDS-USED-PRIVATE.csv','private/WORDS-USED-PRIVATE.csv',w['why'],w['time']])
    else: rows.append(rec)
# accepted optional proposals
rows.append(['proposal-before-','accepted proposal: sensing readings also steer failover and hotspots','model.py sensing','accepted proposal','2026-12-27'])
rows.append(['proposal-before-','accepted proposal: fold four upgrades into the code','model.py backups','accepted proposal','2026-12-27'])
for fn,rr in (('WORDS-USED.csv',rows),('private/WORDS-USED-PRIVATE.csv',prows)):
    with open(fn,'w',newline='') as f:
        c=csv.writer(f); c.writerow(['id','idea','where_modeled_or_why_not','source','time_pt']); c.writerows(rr)
import collections
print(len(rows), len(prows), collections.Counter(r[3] for r in rows))
print(sum(r[2].startswith('model') for r in rows))

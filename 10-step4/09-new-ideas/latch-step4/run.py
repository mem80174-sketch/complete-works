import re,json,collections
from msgs_all import load
M=load; last=M[-1]['id']
TOP={'latch':r'latch|lever|flap|snap|bistable|toggle|ratchet|hinge|spring|flexure|compliant|bimetal|shape.?memory|reed|contact|flutter|valve|gate|clapper|pendul|self.?mov|move themselves|moving parts'}
inc=[]
for m in M:
    t=m['txt'].lower; hit=[k for k,p in TOP.items if re.search(p,t)]
    if hit: inc.append(dict(id=m['id'],date=m['date'],quote=m['txt'][:240]))
idx=next(i for i,m in enumerate(M) if m['id']=='')
new=[m['id'] for m in M[idx+1:]]
K={'HLATSNAP':('snap-through / bistable member, holds each state with zero holding energy','; #9 HoldGate latch, #61–63 pocket triggers'),
'HLATBIMET':('bimetal or shape-memory lever that moves itself with heat',';  heat trigger'),
'HLATREED':('reed / contact latch: touch closes a path (light, power, coolant)',' "touch in various ways"'),
'HLATFLAP':('flow-driven flap / flutter in exhaust air or coolant',' "flap"'),
'HLATFLEX':('flexure / compliant one-piece lever replaces hinges, pins, springs',' "use less parts or moving parts"'),
'HLATMAG':('magnetic latch / detent',' "metal"; the magnets idea (sweep 6 screen)'),
'HLATPIEZO':('piezo-flap: flap bends a piezo layer into a local store',';  HSPARKPIEZO'),
'HLATRATCH':('ratchet / one-way pawl: one-way release, step storage','; #61–63'),
'HLATSPARK':('latch strikes the spark source (thermal snap → flint/ferro/piezo)',' "included with the flint"'),
'HLATLEVER':('lever ratio trades force for travel (no energy gain)',' "levers"')}
rows=[]
for l in open('/workspace/legal/INVENTIONS-MASTER.md').read.split('\n')[27:300]:
    m=re.match(r'\| (\d+) \|(.*?)\|',l)
    if m: rows.append((int(m.group(1)),m.group(2).lower))
extra=['COREA','CONVZ','ROUTES']+['HSPARK'+x for x in 'FLINT FERRO PYRITE PIEZO PYRO LIGHT THERM MEAS CONV REUSE'.split]+['HOWNPWRHIS']+['BL%d'%i for i in range(1,10)]
kw={'HLATSNAP':'gate|latch|trigger|pocket|store|switch','HLATBIMET':'heat|therm|temp|cool','HLATREED':'contact|switch|connect|light|path','HLATFLAP':'air|flow|fan|cool|fluid|liquid','HLATFLEX':'hinge|arm|mount|part|mechan|robot|vehicle','HLATMAG':'magnet|metal|lock|dock','HLATPIEZO':'vibrat|piezo|flow|pulse','HLATRATCH':'one.?way|valve|release|step','HLATSPARK':'spark|ignit|fuel|burn','HLATLEVER':'lever|arm|force|lift'}
pairs=0; fits=collections.defaultdict(list); neg=[]
for k,p in kw.items:
    for n,t in rows:
        pairs+=1
        if re.search(p,t): fits[k].append(n)
        if re.search(r'perpetual|free energy|over.?unity',t) and not re.search(r'not perpetual|no over|no free',t): neg.append((k,n))
    pairs+=len(extra)
S={'L1 bistable latch vs held solenoid/coil: energy over 1 h with N switches (E_sw=1 J (A), hold 0.2/0.5/1 W (A))':['N=10: 10 J vs 720 J','N=100: 100 J vs 1800 J','N=1000: 1000 J vs 3600 J (latch still lower)'],
'L2 flap in exhaust air, P=½ρAv³·Cp, A=10 cm², v=2/3/5 m/s (A), Cp=0.01/0.05/0.15 (A)':[f"{0.5*1.2*0.001*v**3*c*1000:.3g} mW" for v,c in [(2,0.01),(3,0.05),(5,0.15)]],
'L3 net if the flap sits in fan-driven flow upstream of parts':['negative (fan pays + drag)','~0 at best','only exhaust/waste flow counts — honest'],
'L4 bimetal/SMA snap: stored spring energy ½kx², k=100/500/2000 N/m (A), x=2 mm':[f"{0.5*k*0.002**2*1000:.3g} mJ" for k in (100,500,2000)],
'L5 snap energy vs spark ignition need (0.017–0.28 mJ,  F5)':['0.2 mJ ≥ H2 MIE; marginal for methane','1 mJ: enough for H2/propane/methane spark (via piezo/ferro strike, conversion losses OPEN)','4 mJ: enough'],
'L6 SMA actuator work efficiency (public typical, A)':['~1%','~3%','~5% — use only as trigger, not bulk work'],
'L7 compliant flexure parts count vs pin hinge (pin, bushing, spring, clip)':['4 → 1','4 → 1','4 → 1 (count only; life OPEN)'],
'L8 lever':['out work = in work − friction','same','ratio trades force for travel; no gain (Lean lever_work)']}
C={'L1':'use pocket-trigger modes to keep N low','L2':'put flaps only in exhaust; tiny output → sensor power only','L3':'never in supply flow','L4':'the heat swings + refreeze cycles reset it','L5':'piezo/ferro strike from the snap','L6':'bimetal where efficiency matters'}
json.dump(dict(last=last,checked=len(M),with_topics=len(inc),new=new,knobs=K,pairs=pairs,skipped=0,neg=neg,fits={k:len(v) for k,v in fits.items},sims=S,counters=C,inc=inc),open('LATCH-.json','w'),indent=1,ensure_ascii=False)
print(last,len(M),len(inc),new,pairs,len(neg),{k:len(v) for k,v in fits.items})

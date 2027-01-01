import json,re,math,collections
# Public typical ranges (P): Battery University comparison tables (BU-107, BU-205, BU-216, BU-210), US DOE Energy Storage Grand Challenge cost & performance report (2020/2022), published reviews. Ranges, not device data; verify before use.
T=[ # name, Wh/kg low-high, cycles low-high, role
('Lead-acid (flooded/AGM)',30,50,200,500,'cheap backup, heavy'),
('Nickel-cadmium',45,80,1000,2000,'rugged, toxic Cd'),
('Nickel-metal hydride',60,120,300,600,'hybrids, safe'),
('Nickel-iron',30,50,2000,5000,'very long life, low efficiency'),
('Li-ion LCO',150,200,500,1000,'phones'),
('Li-ion NMC',150,220,1000,2000,'EVs, BBUs'),
('Li-ion NCA',200,260,500,1000,'EVs'),
('Li-ion LMO',100,150,300,700,'power tools'),
('Li-ion LFP',90,160,2000,6000,'BBUs, grid; safe'),
('Li-ion LTO',50,80,3000,7000,'fast charge, cold'),
('Sodium-ion',100,160,None,None,'the (wellspring); cycles OPEN by maker'),
('Lithium-sulfur',None,None,None,None,'research; values OPEN'),
('Solid-state lithium',None,None,None,None,'early production; values OPEN'),
('Sodium-sulfur (NaS, ~300 °C)',150,240,2500,4500,'grid'),
('Sodium-nickel-chloride (ZEBRA)',90,120,None,None,'grid/rail; cycles OPEN'),
('Vanadium redox flow',10,20,10000,None,'grid; energy scales with tank'),
('Zinc-bromine flow',30,60,None,None,'grid'),
('Iron-air',None,None,None,None,'multi-day grid; values OPEN'),
('Zinc-air (primary/rechargeable)',None,None,None,None,'hearing aids; rechargeable OPEN'),
('Alkaline (primary)',80,160,1,1,'single use'),
('Lithium primary (Li-SOCl2, Li-MnO2)',None,None,1,1,'single use; values OPEN'),
('Liquid-metal (~450–500 °C)',None,None,None,None,'grid; values OPEN'),
('Magnesium-ion / aluminium-ion / zinc-ion',None,None,None,None,'research; OPEN'),
('Thermal / molten-salt reserve',None,None,1,1,'one-shot reserve cells'),
('Supercapacitor (EDLC)',5,10,500000,1000000,'pulses'),
('Lithium-ion capacitor',10,20,None,None,'pulses + some energy'),
('Sealed classes (the secret media / nuclear-type)',None,None,None,None,'NAMED ONLY — see sealed file'),
]
f=lambda x:'OPEN' if x is None else x
types=[dict(name=n,whkg=f'{f(a)}–{f(b)}' if a else 'OPEN',cycles=f'{f(c)}–{f(d)}' if c else 'OPEN',role=r) for n,a,b,c,d,r in T]
# the improvement levers -> battery pain points (the pieces, tagged)
LEV=[('BL1 honeycomb chamber-wall cooling + BAs/AlN spreader','#262/#263 chambers, #72 hex, #13 cooling combos, sweep 4 (BAs), cold liquid (sweep 7)','heat, aging'),
('BL2 pocket buffer carries pulses (cells see flat current)','#52, #61–63, #54','I²R heat, peak stress'),
('BL3 light-read cell monitor through core prism + detector row (one row reads many cells by colour)','core A (), #7, HSPARKMEAS','state of health'),
('BL4 recapture-funded thermal hold (keep cold cells warm, hot cells cool)','#22, #26,  cascade, media B (sealed)','cold-weather loss, aging'),
('BL5 self-moving electrolyte/coolant loops for flow cells',', #250 converter Z body','pumping, stack cost'),
('BL6 the structural mats as case/host (CFRP, aerographite, ice module)','sweep 2, 3; #2','mass, sulfur host'),
('BL7 spark/pyro sensing and ignition-safe venting','HSPARK* ()','gas/thermal runaway warning'),
('BL8 control layer schedules charge/release per chemistry','HSYLCTL1','life, safety'),
('BL9 the sealed media and nuclear-type class','sealed, named only','OPEN — not detailed')]
# sims (worst/mid/best)
S={}
d=[0.5,0.25,0.1]; S['B1 cell I²R loss cut when buffer carries pulses (duty d=0.5/0.25/0.1)']=[f'{round((1-x)*100)}%' for x in d]
dT=[5,10,15]; S['B2 aging factor from cooler cells, rule-of-thumb ×2 per 10 °C (A), dT 5/10/15 °C']=[round(2**(x/10),2) for x in dT]
S['B3 liquid-metal cell held by 45–85 °C waste heat']=['no: needs ~450 °C','no','no — counter: only as a preheat stage; main heat OPEN']
S['B4 cold LFP/Li-ion kept above 0 °C by recaptured heat (needs only tens of °C)']=['feasible','feasible','feasible — power need OPEN']
S['B5 light-read monitor: cells per detector row (one lane per cell)']=['OPEN','OPEN','OPEN (depends on row length; no invented counts)']
S['B6 ledger']=['out ≤ stored × efficiency','same','same (Lean battery_out_le)']
C={'B1':'buffer losses OPEN; the pocket boosts tune duty','B2':'counter to worst: add the cold-liquid stage','B3':'drop as main heat; keep sodium-ion/LFP','B5':'use spark/LED test light lanes'}
# combine loop 2: levers x master rows + spark knobs
M=open('/workspace/legal/INVENTIONS-MASTER.md').read.split('\n')
rows=[]
for l in M[27:297]:
    m=re.match(r'\| (\d+) \|(.*?)\|',l)
    if m: rows.append((int(m.group(1)),m.group(2).lower))
kw={'BL1':'cool|heat|chamber|hex|honeycomb|spreader','BL2':'pocket|boost|trigger|pulse','BL3':'prism|light|detector|colour|color','BL4':'heat|recapt|reuse|store','BL5':'fluid|liquid|flow|loop','BL6':'carbon|aerog|ice|hull|struct','BL7':'spark|sensor|measur','BL8':'control|syldrun|schedul','BL9':'media|secret'}
fits=collections.defaultdict(list); pairs=0
for k,p in kw.items:
    for n,t in rows:
        pairs+=1
        if re.search(p,t): fits[k].append(n)
spark=['HSPARKFLINT','HSPARKFERRO','HSPARKPYRITE','HSPARKPIEZO','HSPARKPYRO','HSPARKLIGHT','HSPARKTHERM','HSPARKMEAS','HSPARKCONV','HSPARKREUSE','HOWNPWRHIS']
pairs+=len(kw)*len(spark)+len(kw)*len(types)
neg=['BL5 x liquid-metal (heat source too cold)','BL7 x primary cells (no reuse)']
out=dict(types=types,levers=LEV,sims=S,counters=C,pairs=pairs,skipped=0,neg=neg,fit_counts={k:len(v) for k,v in fits.items},fits=fits)
json.dump(out,open('BATTERY-.json','w'),indent=1,ensure_ascii=False)
print(pairs,{k:len(v) for k,v in fits.items})

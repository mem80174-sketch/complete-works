import json,re,sys,math,collections
sys.path.insert(0,'.')
from msgs_all import load
G='/workspace/legal/'
M=load
src=open(G+'INVENTIONS-MASTER.md').read.split('\n')
inv={}
for l in src[27:294]:
    m=re.match(r'^\| (\d+) \| ([^|]+)\|',l)
    if m: inv[int(m.group(1))]=m.group(2).strip
assert len(inv)==267,len(inv)
T={r['n']:r for r in json.load(open(G+'11-go-to-market/tiers-/TIERS--ROWS.json'))}
prev=json.load(open(G+'09-new-ideas/energyconv-step4-/INCLUSION-PER-MESSAGE-ENERGY.json'))
prev_ids=set(x['id'] if isinstance(x,dict) else x for x in (prev if isinstance(prev,list) else prev.get('rows',prev.keys)))
# ---------- 1. inclusion audit: every message ----------
TOP={'spark':r'flint|spark|ignit|igniter|starter|injector|piezo|strik|friction|static|ferro|pyrite|lighter\b(?! and)',
 'trigger':r'trigger|pocket|capacity|each time',
 'ownpower':r'extension cord|power unit|own power|battery|store|stores|power cube|charger|cube',
 'heatlight':r'excess heat|waste heat|reuse|recapture|light|laser|prism',
 'measure':r'measur|sensor|probe|gauge|detect',
 'convert':r'convert|converter|conversion'}
rows=[];cnt=collections.Counter
for m in M:
    tp=[k for k,p in TOP.items if re.search(p,m['txt'],re.I)]
    new=m['id'] not in prev_ids
    st='new message (after  run) — mapped' if new else 'checked in  run; re-scanned for spark/own-power topics'
    rows.append({'id':m['id'],'date':m['date'],'topics':tp,'status':st,'quote':m['txt'][:240]})
    cnt['checked']+=1; cnt['with topics']+=bool(tp); cnt['new since ']+=new
json.dump(rows,open('INCLUSION-PER-MESSAGE-.json','w'),ensure_ascii=False)
# ---------- 2. knobs ----------
K=[('HSPARKFLINT','flint (chert) struck on steel',''),('HSPARKFERRO','ferrocerium and akin pyrophoric alloys (cerium/mischmetal, iron, magnesium)',' "or anything akin to it"'),
('HSPARKPYRITE','pyrite striker (akin, historic)',' "akin"'),('HSPARKPIEZO','piezo igniter (quartz, PZT, AlN, PVDF)',' "like a ... starter or spark plug";  "like a sparkplug and igniter"'),
('HSPARKPYRO','pyroelectric element charged by heat change (heat-triggered)',' "excess heat to trigger the spark"'),('HSPARKLIGHT','light-triggered spark (laser or concentrated light, photo-ignition)',' "triggered ... by the various light"'),
('HSPARKTHERM','heat-triggered release via thermal actuator (bimetal, shape-memory, phase change) striking a spark source',' "heat ... trigger"'),('HSPARKMEAS','spark as a measuring tool (emission spectrum through the prism and detector row; ionization current)',' "measuring"'),
('HSPARKCONV','spark/piezo as a converter (mechanical→electrical, electrical→light/plasma, chemical→heat)',' "converting, and more"'),('HSPARKREUSE','excess heat/light routed to trigger chemical change',' ""'),
('HOWNPWRHIS','own power unit + plug-in source built from the pieces (see section 4)',', , ')]
# ---------- 3. combine: new knobs x all rows/items ----------
CAT={'ignition/heat':(r'fuel|burn|combust|engine|rocket|nozzle|heater|catalytic|vehicle|carrier|truck',2),
 'measure':(r'sensor|probe|measur|detector|prism|light|optical|spectr|loss',2),
 'trigger/pocket':(r'pocket|trigger|boost|burst|pulse|capacity|regulator',2),
 'store/own power':(r'store|battery|cube|charger|buffer|power',1),
 'reuse heat':(r'heat|cool|thermal|radiat|refreeze|waste',1),
 'convert':(r'convert|converter|piezo|transduc|magnet|generator',1),
 'security':(r'syldrun|kill|security|lock|key',0)}
NEG=r'perpetual|free energy|over.?unity'
pairs=[];neg=0
items={n:inv[n] for n in inv}
items.update({'COREA':'core A light-decoded hybrid core prism detector row pulsed sources hold-until-change','CONVZ':'converter Z honeycomb catalytic converter body lanes ADC DAC SerDes feedback warm-up heat recapture','ROUTES':'20 energy routes waste heat light to electricity fuel cell regen radiative store'})
for k,desc,_ in K:
    for n,txt in items.items:
        t=txt.lower; hits=[c for c,(p,w) in CAT.items if re.search(p,t)]
        s=sum(CAT[c][1] for c in hits)
        if re.search(NEG,t) and not re.search(r'not (a |true )?(perpetual|free energy|over.?unity)|no (perpetual|over.?unity)|never .{0,20}(perpetual|over.?unity)',t): s-=3; neg+=1
        if k in('HSPARKMEAS',) and 'measure' in hits: s+=1
        if k in('HSPARKTHERM','HSPARKPYRO','HSPARKREUSE') and 'reuse heat' in hits: s+=1
        if k=='HSPARKLIGHT' and re.search(r'light|laser|prism',t): s+=1
        if k=='HOWNPWRHIS' and 'store/own power' in hits: s+=1
        pairs.append((k,n,s,hits))
skipped=0
json.dump([p[:3] for p in pairs],open('COMBINE-.json','w'))
top=collections.defaultdict(list)
for k,n,s,h in sorted(pairs,key=lambda x:-x[2]): 
    if len(top[k])<6 and s>0: top[k].append((n,s,h))
# ---------- 4. sims (public values; (A) = scan bracket) ----------
S={}
S['F1 ferrocerium chemical energy per gram']=[round(x*7.77,2) for x in (0.45,0.50,0.55)]  # kJ/g alloy: Ce share x 7.77 kJ/g (CeO2 dHf -1088 kJ/mol / 140.1 g/mol)
S['F2 flint-steel iron oxidation per gram Fe']=[7.36]*3  # kJ/g: Fe2O3 dHf -824.2 kJ/mol / (2*55.85)
S['F3 energy per strike, J (shaved mass 0.1/1/5 mg (A), ferro mid 3.9 kJ/g)']=[round(m*1e-3*3.885e3,2) for m in (0.1,1,5)]
S['F4 piezo igniter electrical energy, mJ (C 10/20/50 pF, V 10/15/20 kV (A))']=[round(0.5*c*1e-12*(v*1e3)**2*1e3,2) for c,v in ((10,10),(20,15),(50,20))]
S['F5 minimum ignition energy, mJ (hydrogen 0.017, methane 0.28, propane 0.25; public)']=[0.017,0.25,0.28]
S['F6 trigger leverage: chemical energy in 1 g H2 (141.9 kJ/g HHV) / piezo spark (mJ)']=[round(141.9e3/(x*1e-3)) for x in S['F4 piezo igniter electrical energy, mJ (C 10/20/50 pF, V 10/15/20 kV (A))'][::-1]]
S['F7 pyroelectric charge, uC per m2 per K (PVDF 27, LiTaO3 176, PZT 380 uC/m2K; public)']=[27,176,380]
S['F8 pyro current density, uA/m2 at dT/dt 0.1/1/5 K/s with LiTaO3']=[round(176*r,1) for r in (0.1,1,5)]
S['F9 autoignition temperature, C (methane ~537, hydrogen ~500-585, diesel ~210; public) vs the waste heat 45/60/85 C']=['no direct autoignition from 45-85 C waste heat; needs a thermal actuator releasing stored spring energy, or a concentrated-light trigger']
S['F10 piezo pulses to fill 1 J store (mid 2.25 mJ, store loss OPEN)']=[round(1/(x*1e-3)) for x in (10,2.25,0.5)]
S['F11 net energy ledger']=['out <= chemical energy of consumed material + trigger input (Lean spark_out_le); no material and no trigger gives zero (spark_nothing_in)']
counters={'F1':'the recycle/recapture (FS-D) gathers spark heat into stores; consumable stays a consumable','F3':'use the spark as a trigger, not a power source; the pocket store (#56) accumulates','F4':'many small pulses stacked in the pocket-trigger store (#61-63), released at capacity','F7':'the heat swings (pulsed sources, refreeze cycles) give dT/dt; pyro harvest charges a local store','F9':'the thermal actuator plus pocket trigger releases stored spring energy at a set temperature ( "excess heat to trigger")'}
# ---------- 5. 12 sweep items ----------
V=[(1,'Iron-based superconductor wire','DERIVED-the at category level:  "supers ... all supermetals",  "materials, supers, fluids"; specific wire type came from the search','partly: category the, specific type not','OK as an example under the "supers"; do not claim the wire type; inventorship of the type: counsel','keep as example only; headline says "the supers (category)"'),
(2,'CFRP','the: PPA-3 claim 7 "the superstructure is carbon-fibre composite"','yes','OK','none needed'),
(3,'Aerographite','DERIVED-the combo: the aerogel (pykrete page) + graphite (the cooling stack) +  "all mats ... combos"','yes, as the combo of the two pieces','OK; material itself public','label the-COMBO; low-priority confirm'),
(4,'Boron arsenide film / blends','public material; the search order ; the later words  "a better boron", / ""','use and making-method direction the; material not','OK if only the use/making method is claimed; PPA-17 lists BAs only as a public material','keep as public material; open card stays (honest label)'),
(5,'Sodium-ion cell','the: wellspring line 376 "sodium-ion next";  ""','yes','OK','none'),
(6,'[REDACTED media A] liquid-metal paste base','DERIVED-the; now also the words  "The liquid metal ... "','yes for the use (); recipe sealed','OK; stays sealed (named only)','upgrade label to the (use) per '),
(7,'Cold stage in the cold liquid','DERIVED-the ADOPTED: pos 222 "deep holes ... filled with water for cooling"','yes','OK','none'),
(8,'[REDACTED media B] heat store','ADOPTED; the "feed storage unit/s" and "organic"','yes for the store; recipe sealed','OK; sealed','none'),
(9,'Radiative-cooling film','DERIVED-the: "use my stuff for the radiator or ... invent better"; the variant  "leave as light not radiation ... tiny channels ... coated"','the variant yes; generic film public','OK; claim only the coated light-channel variant','label: film PUBLIC, the variant the ()'),
(10,'Cooling stack sub-values','the idea (12 Nov "using more copper ... change the base"); two sub-values ASST-ONLY: diamond-like film k=8 stand-in; graphite-wrap thickness','stack yes; the two sub-values NO','would hurt if used as the numbers or claimed','moved to numbered choices (C1, C2); removed from headlines; the-only AlN + Cu pillars noted'),
(11,'Organic / non-organic molecule designs','families from the words ( "molecules designs"; 18 Nov "split away or add to molecules"); no specific design of the','families yes; specific designs NO','would hurt if specific designs were called the','headline "families from the words"; specific designs only as numbered choices (C3)'),
(12,'The ideas as crystal-growth process ideas','the-COMBO:  "Make by trying all possible combos"','yes','OK','none')]
json.dump({'sims':S,'counters':counters},open('SIMS-.json','w'),indent=1)
json.dump(dict(cnt=cnt,pairs=len(pairs),neg=neg,skipped=skipped,top={k:v for k,v in top.items}),open('SUMMARY-.json','w'),indent=1,default=str)
json.dump(V,open('SWEEP12-VERDICTS.json','w'),indent=1)
print(cnt,len(pairs),neg); 
for k in top: print(k,[(n,s) for n,s,h in top[k][:6]])
for k,v in S.items: print(k,v)

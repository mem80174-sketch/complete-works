import re,json,math
from msgs_all import load
M=load; last=M[-1]['id']
pat=r'vortex|tornado|swirl|cyclone|whirl|dimple|half sphere|hemispher|pocket|indent|outpocket|bubble'
inc=[dict(id=m['id'],date=m['date'],quote=m['txt'][:240]) for m in M if re.search(pat,m['txt'].lower)]
K={'HVORTSWIRL':('swirl / vortex flow in coolant and air chambers (boundary-layer break-up)',' "Vortexes and tornados ... flow or cooling"'),
'HVORTTUBE':('vortex tube (hot/cold split from compressed air, no moving parts)',' "energy ... converting"'),
'HVORTMETER':('vortex-shedding flow meter (frequency = Strouhal × v / d), no moving parts',' "measuring"'),
'HVORTCYCL':('cyclone separation of dust, droplets and foam breakdown in suction zones',' "throughput"; , '),
'HVORTRING':('vortex rings carry burst slugs farther (reservoir bursts)',' "speed";  bursts'),
'HPOCKSHAPE':('surface pockets: indents or out-pockets,  flat-enough surfaces',' ""'),
'HPOCKFILL':('pocket states: empty, filled, filled and sealed, sealed solid (phase-change, spreader, vacuum, gas, the sealed media named only)',' ""'),
'HPOCKRACK':('pockets near racks and units used for heat buffers, stores and battery cells',' "close to things like racks ... even batteries"; #61–63 pocket ideas')}
rows=[]
for l in open('/workspace/legal/INVENTIONS-MASTER.md').read.split('\n')[27:304]:
    m=re.match(r'\| (\d+) \|(.*?)\|',l)
    if m: rows.append((int(m.group(1)),m.group(2).lower))
pairs=len(K)*(len(rows)+56+3)
neg=[n for n,t in rows if re.search(r'perpetual|free energy|over.?unity',t) and not re.search(r'not perpetual|no over|no free',t)]
vol=[round(2/3*math.pi*r**3,1) for r in (1,3,10)]
pcm=[round(v*1e-3*0.8*200,2) for v in vol]
S={'V1 vortex tube (public typical: 5–7 bar air; cold-end COP ~0.1–0.3, A)':['COP 0.1','0.2','0.3 — far below a heat pump; only where compressed air already exists or for spot cooling'],
'V2 swirl / vortex generators in cold plates: heat-transfer gain vs pressure-drop penalty (public ranges, A)':['×1.2 heat transfer, ×4 pressure drop','×1.5 / ×2','×2 / ×1.5 (net benefit OPEN per geometry)'],
'V3 vortex-shedding meter f = 0.2·v/d, d = 10 mm, v 1/3/10 m/s (Hz)':[f'{0.2*v/0.01:.0f}' for v in (1,3,10)],
'V4 cyclone separator pressure-drop cost':['OPEN','OPEN','OPEN (public designs vary widely)'],
'V5 half-sphere pocket: area 2πr² vs πr² footprint':['×2 area','×2','×2 (exact geometry)'],
'V6 half-sphere pocket volume, r 1/3/10 mm (mm³)':[str(v) for v in vol],
'V7 phase-change fill (paraffin ~200 J/g, ~0.8 g/cm³, public typical) per pocket (J)':[str(p) for p in pcm],
'V8 dimpled surfaces: heat transfer ×1.2–2.5 with low pressure penalty (public literature range, A); golf-ball drag drop only for bluff bodies at high Reynolds number':['×1.2','×1.8','×2.5 (OPEN for the parts)'],
'V9 out-pocket battery cells near racks':['energy per cell OPEN','OPEN','OPEN — shape set by cell chemistry; no invented numbers'],
'V10 ledger':['vortex tube: cold + hot heat flow ≤ compressor work + inlet enthalpy','no free cooling','no over-unity (Lean)']}
C={'V1':'use only on existing compressed-air lines; feed its hot end to reuse (capped)','V2':'pick by Lean-checked net (heat gain − pump cost)','V3':'pairs with the piezo flap () as a self-powered sensor','V7':'many small pockets near hot spots; reset by refreeze cycles','V9':'use pocket-trigger release (#61–63)'}
json.dump(dict(last=last,checked=len(M),with_topics=len(inc),knobs=K,pairs=pairs,neg=len(neg)*len(K),sims=S,counters=C,inc=inc),open('VORTEX-.json','w'),indent=1,ensure_ascii=False)
print(last,len(M),len(inc),pairs,len(neg),vol,pcm)

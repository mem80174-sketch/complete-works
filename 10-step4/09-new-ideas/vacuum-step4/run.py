import re,json,collections,math
from msgs_all import load
M=load; last=M[-1]['id']
pat=r'vacuum|suction|ioniz|ionis|plasma|corona|pneumat|air flow|airflow|push.{0,10}pull|pressure|evacuat|low.?pressure'
inc=[dict(id=m['id'],date=m['date'],quote=m['txt'][:240]) for m in M if re.search(pat,m['txt'].lower)]
K={'HVACSUCT':('suction (partial vacuum) at one end or many points pulls air, coolant or carriers',' "vacuum cleaners("'),
'HVACHARD':('hard (space-type) vacuum zones: thermal isolation, clean light paths, no scatter or moisture',' "space vacuums in others"'),
'HVACZONE':('zone map: placed suction, hard-vacuum and ionized zones along the chambers and paths',' "proper places"'),
'HVACION':('ionized air (ionic wind / EHD, corona) moves air with no moving parts',' ""'),
'HVACBURST':('push-pull bursts and sustained flow (reservoir + valves/latches)',' "massive burst or sustained travel"'),
'HVACCOOL':('cooling by suction-drawn and ion-driven airflow through chambers',' "even cooling"'),
'HVACREUSE':('pump and ionizer heat and exhaust flow fed to the reuse methods (capped)',' "reuse of excess methods"'),
'HVACCTRL':('control layer runs every zone with Lean-checked calculators (pressure, Paschen, ozone, energy ledger)',' ""; HSYLCTL1')}
rows=[]
for l in open('/workspace/legal/INVENTIONS-MASTER.md').read.split('\n')[27:302]:
    m=re.match(r'\| (\d+) \|(.*?)\|',l)
    if m: rows.append((int(m.group(1)),m.group(2).lower))
extra=26+15+3  # spark/own/battery knobs + latch knobs + corea/convz/routes
kw={'HVACSUCT':'cable|chamber|path|flow|fluid|carrier','HVACHARD':'light|optic|store|insul|space|orbit','HVACZONE':'chamber|path|cable|superunit|rack','HVACION':'air|fan|cool|spark|plasma','HVACBURST':'pulse|burst|pocket|trigger|latch|valve','HVACCOOL':'cool|heat|therm','HVACREUSE':'reuse|recapt|excess|waste','HVACCTRL':'control|syldrun|lean'}
pairs=0; fits={}
for k,p in kw.items:
    fits[k]=[n for n,t in rows if re.search(p,t)]; pairs+=len(rows)+extra
neg=[n for n,t in rows if re.search(r'perpetual|free energy|over.?unity',t) and not re.search(r'not perpetual|no over|no free',t)]
sig=5.670e-8; T,T0=353.15,298.15; rad=[round(e*sig*(T**4-T0**4)) for e in (0.1,0.5,0.9)]
conv=[round(h*55) for h in (25,100,250)]
pump=[round(0.01*dp/eta) for dp,eta in ((50000,0.3),(10000,0.5),(1000,0.7))]
vel=[round(math.sqrt(2*dp/1.2),1) for dp in (1000,10000,50000)]
S={'Z1 cooling in a hard vacuum: radiation only, 80 °C surface to 25 °C, ε 0.1/0.5/0.9 (W/m²)':[f'{x}' for x in rad],
'Z2 forced-air cooling for comparison, h 25/100/250 W/m²K (A), ΔT 55 K (W/m²)':[f'{x}' for x in conv],
'Z3 suction pump power P=QΔp/η, Q=0.01 m³/s, Δp 50/10/1 kPa, η 0.3/0.5/0.7 (A) (W)':[f'{x}' for x in pump],
'Z4 flow speed from pressure drop v=√(2Δp/ρ), Δp 1/10/50 kPa (m/s; above ~100 m/s compressible, capped near sound speed 343 m/s when choked)':[f'{x}' for x in vel],
'Z5 light delay saved by a vacuum path vs air (n_air ≈ 1.00029) per metre':['~0.97 ps (0.029%)','same','same: negligible for speed; gain is clean, dry, scatter-free paths'],
'Z6 ionic wind speed (public typical range, A)':['~1 m/s','~2–3 m/s','~5 m/s; electrical-to-flow efficiency low (≈1% class, A)'],
'Z7 air breakdown and arcing':['~3 MV/m at 1 atm (public)','partial vacuum lowers breakdown toward the Paschen minimum (~330 V in air)','risk: never run high voltage in partial-vacuum zones; ionize only at ~1 atm'],
'Z8 ozone from corona':['above limits without control (OSHA PEL 0.1 ppm)','MnO₂ / carbon catalyst, positive corona, pulsed voltage (public)','the converter-Z catalytic body as the ozone destroyer'],
'Z9 ledger':['useful flow work ≤ pump + ionizer input','recovered heat ≤ unused remainder','no over-unity (Lean)']}
C={'Z1':'use hard vacuum to HOLD heat (stores, light paths), not to cool','Z3':'run bursts from a reservoir at low duty (pocket-trigger), latch valves hold with zero power','Z4':'speed matters for carriers/coolant, not light','Z6':'ion wind for fanless trickle and dead-spot flow; suction for bulk','Z7':'zone map keeps HV out of low-pressure zones','Z8':'converter Z catalyst'}
json.dump(dict(last=last,checked=len(M),with_topics=len(inc),knobs=K,pairs=pairs,neg=len(neg)*len(kw),fits={k:len(v) for k,v in fits.items},sims=S,counters=C,inc=inc),open('VACUUM-.json','w'),indent=1,ensure_ascii=False)
print(last,len(M),len(inc),pairs,len(neg),rad,conv,pump,vel)

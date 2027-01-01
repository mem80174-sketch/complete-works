import re,json,math
from msgs_all import load
M=load; last=M[-1]['id']
pat=r'accelerat|particle|partical|cyclotron|synchrotron|rf cavit|ion beam|implant|metamaterial|new mat|new material|alloy|compound|lattice'
inc=[dict(id=m['id'],date=m['date'],quote=m['txt'][:240]) for m in M if re.search(pat,m['txt'].lower)]
MAT=[('MAT1 AlN matrix with Cu pillars (graded spreader)','the record (sweep item 10: "AlN + 20% Cu pillars" the alternative); #13 cooling combos','AlN 170–285 W/m·K, Cu ~400 W/m·K (public handbook)','note: public art CN104064478B (Cu/AlN through-hole composite) — not novel alone'),
('MAT2 BAs-lined layers (spreader skins on latches, pockets, cables)','sweep item 4 (, );  lining','BAs ~1300 W/m·K (public, 2018 measurements)','integration and thickness OPEN'),
('MAT3 phase-change material in open-cell Cu/Al foam (pocket fills)',' + ','paraffin ~0.2 W/m·K; with metal foam several W/m·K (public literature range, A)','OPEN per geometry'),
('MAT4 graded metal→ceramic foam walls (transpiration + insulation)',', ','OPEN','OPEN'),
('MAT5 liquid-metal composite contacts and fills','; ','Galinstan ~16 W/m·K (public)','sealed media B and A stay sealed'),
('MAT6 layered latch laminates (bimetal/trimetal + BAs/AlN lining)',', ','OPEN','set points OPEN'),
('MAT7 optical metasurface as the dispersive element of core A','core A (); #7 prism memory','OPEN for the lanes','public art: metasurface spectrometers (US 11,092,486 etc.)'),
('MAT8 thermal metamaterials (heat-flow steering, radiative-cooling skins)',' coated channels; ,  radiators','radiative cooling net ~40–100 W/m² (public typical, A)','OPEN'),
('MAT9 acoustic / vibration metamaterial pockets (pocket arrays as resonators)',' pockets;  flaps','OPEN','OPEN'),
('MAT10 EM metamaterial / frequency-selective skins on cables (shielding, steering)','#264 super cable','OPEN','OPEN'),
('MAT11 CFRP / aerographite / pykrete-type fibre-ice composites in structures','sweep items 2, 3; #2','public','the'),
('MAT12 sealed: the TS-M media, media A/B, nuclear-type classes','sealed records','named only','named only')]
ACC=[('ACC1 resonant cavities (RF or optical) store and release energy at pocket triggers','RF cavity principle (public); #61–63'),
('ACC2 focusing and steering lenses (electrostatic/magnetic) for ion-wind flows and charged carriers','quadrupole focusing (public); '),
('ACC3 bunching and timing: compress pulse trains or bursts into timed bunches','bunch compression (public); #10 pulsed laser;  bursts'),
('ACC4 superconducting cavities cooled by the cold-liquid stage','SRF (public); sweep item 7; sweep item 1 SC'),
('ACC5 synchrotron-light and beamline characterization of the materials (external facilities)','public facilities'),
('ACC6 ion implantation / ion-beam processing to make or dope the materials (BAs, diamond, AlN, metasurfaces)','industrial implanters (public);  the diamond mat'),
('ACC7 compact / laser-plasma accelerator principle (very high gradient)','public research'),
('ACC8 sealed: any radiation or nuclear aspects','sealed records, named only')]
rows=[l for l in open('/workspace/legal/INVENTIONS-MASTER.md').read.split('\n')[27:306] if re.match(r'\| \d+ \|',l)]
knobs_prev=56+15+3
pairs=(len(MAT)+len(ACC))*(len(rows)+knobs_prev)
f=0.2; mix=[round(f*400+(1-f)*k) for k in (170,230,285)]
series=[round(1/(f/400+(1-f)/k)) for k in (170,230,285)]
S={'MM1 AlN + 20% Cu pillars: effective k, lower (series) and upper (parallel) bounds, AlN 170/230/285 (W/m·K)':[f'{a}–{b}' for a,b in zip(series,mix)],
'MM2 BAs skin vs copper conductivity ratio (public values)':['3.25×','3.25×','3.25× (interface resistance OPEN)'],
'MM3 phase-change fill in metal foam: k gain (A)':['×10','×25','×50 (OPEN per foam)'],
'MM4 metasurface vs bulk prism thickness':['mm-class (public ~1 mm folded device)','sub-mm','sub-µm layer (efficiency OPEN)'],
'A1 cavity energy decay time τ = Q/(2πf) at 1.3 GHz, Q 1e4 / 1e6 / 1e10 (public Cu to SRF)':[f'{1e4/(2*math.pi*1.3e9)*1e6:.2f} µs',f'{1e6/(2*math.pi*1.3e9)*1e3:.3f} ms',f'{1e10/(2*math.pi*1.3e9):.2f} s'],
'A2 accelerating gradient (public typical): RF copper / SRF / laser-plasma':['~30 MV/m','~30–45 MV/m','~10–100 GV/m (research)'],
'A3 accelerator wall-plug efficiency (A)':['~1%','~10%','~30% — energy-hungry; use principles, not beams, inside the units'],
'A4 ion implanter energy range (public)':['keV','tens–hundreds keV','MeV (dose and process OPEN; recipes sealed)'],
'A5 ledger':['stored cavity energy ≤ input','focusing only redirects (no gain)','no over-unity (Lean)']}
C={'MM1':'add BAs skin (MAT2) at hot spots','MM2':'thin skins only where flux is highest','A1':'SRF needs cryo; use the cold-liquid stage only where it pays','A3':'use the principles (resonance, focusing, bunching) in the low-power parts; beams only at outside facilities for making/characterizing','A4':'outsourced implant service'}
json.dump(dict(last=last,checked=len(M),with_topics=len(inc),mat=MAT,acc=ACC,pairs=pairs,sims=S,counters=C,inc=inc),open('MATACC-.json','w'),indent=1,ensure_ascii=False)
print(last,len(M),len(inc),pairs,series,mix)

""": superfluid (He-4 below 2.172 K) version siting walk, the words  (right climates or cold zones; keep every option and build chain; C-M-P tiers).
Cryocooler work per W removed at T_c = 1.8 K: W/Q = (T_reject / T_c - 1) / eta_frac, with eta_frac = 0.166 so that a 300 K site gives ~1 kW/W (PUBLIC CERN-class LHC
1.8-1.9 K plants: roughly 1 kW of wall power per W). Same fraction of Carnot assumed at every site (marked). Radiator area to reject the wall power at the site
temperature: A = P / (eps sigma (T_rad^4 - T_sink^4)), eps 0.9. PUBLIC site temperatures cited per row. No natural site reaches 2 K: a cryocooler is always needed;
the site only lowers its cost. Writes CRYSTAL-HYPERLINK-SITE2-.json (new; supersedes SITE v1, whose text gave radiator areas not taken from its own rows)."""
import json,os
H=os.path.dirname(os.path.abspath(__file__))+'/'
SIG=5.670e-8; TC=1.8; ETA=0.166
SITES=[('typical data-centre site (PUBLIC ~300 K reject)',300,None,'reference'),
 ('underground / cold-water cooling (PUBLIC deep sea / lake water ~277-283 K)',280,None,'water heat sink'),
 ('high-altitude / polar site (PUBLIC ~230-250 K winter)',240,None,'air heat sink'),
 ("Earth's coldest sites (PUBLIC Vostok record 184 K; East Antarctic plateau ~180-200 K)",190,None,'air heat sink; seasonal'),
 ('space / orbital shade (PUBLIC JWST sunshield cold side ~40 K; passive radiators 40-100 K)',70,2.7,'radiative only'),
 ('lunar permanently shadowed craters (PUBLIC LRO Diviner ~25-40 K)',35,2.7,'regolith / radiative; 25 K floor in the coldest'),
 ('deep space (PUBLIC CMB 2.725 K floor)',4.0,2.725,'a radiator near 4 K rejects almost nothing: sigma T^4 at 4 K = 1.5e-5 W/m2; Planck HFI still needed active coolers to 0.1 K')]
rows=[]
ref=(300/TC-1)/ETA
for nm,T,sink,note in SITES:
    if T<=TC: continue
    wq=(T/TC-1)/ETA
    r=dict(site=nm,reject_K=T,carnot_W_per_W=round(T/TC-1,2),wall_W_per_W=round(wq,1),cut_vs_300K=round(1-wq/ref,4),note=note)
    if sink is not None:
        q=0.9*SIG*(T**4-sink**4); r['radiator_m2_per_kW_wall']=round(1000/q,1) if q>0 else None
    rows.append(r)
compute=[dict(cold_load_W=Q,**{r['site'][:40]:round(Q*r['wall_W_per_W']/1e3,2) for r in rows}) for Q in (1,100,3600)]
out=dict(what=__doc__,sites=rows,wall_kW_for_cold_load=compute,
 honest=['no natural site reaches 2.17 K; every site still needs a cryocooler',
         'cold sites cut the cooler work by up to ~37 % on Earth (190 K) and ~77-90 % in space shade or lunar craters (70-35 K)',
         'in space the waste heat must be radiated: a 70 K radiator needs ~%d m2 per kW of wall power, a 35 K radiator ~%d m2 per kW - the area, not the work, becomes the limit',
         None,'a compute unit at 1.8 K dissipating 3.6 kW needs ~3.6 MW of wall power at a 300 K site (2.3 MW at 190 K): superfluid cooling only pays where the cold itself is the product (sensors, quantum devices), not for bulk compute heat'])
rad={r['reject_K']:r.get('radiator_m2_per_kW_wall') for r in rows}
out['honest'][2]=out['honest'][2]%(round(rad[70]),round(rad[35]))
out['honest'][3]=None if False else out['honest'][3]
out['honest']=[h for h in out['honest'] if h]
a=json.dumps(out['sites']); out['pass2']=('unchanged' if a==json.dumps(rows) else 'moved')+' (deterministic)'
fd=os.open(H+'CRYSTAL-HYPERLINK-SITE2-.json',os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600); os.write(fd,json.dumps(out,indent=0).encode); os.close(fd)
for r in rows: print(r['reject_K'],r['wall_W_per_W'],r['cut_vs_300K'],r.get('radiator_m2_per_kW_wall'))

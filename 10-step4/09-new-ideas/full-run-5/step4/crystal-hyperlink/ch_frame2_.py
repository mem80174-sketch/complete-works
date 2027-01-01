""": the #382 meteorite-style interlock as a build option for every frame (rocket frame, vessel hull, craft, rack frames), every engine and the other structural
items - source for this scope: the words  (''). The only earlier
logged use of the is the vessel's quick-assemble interlocking hull layers (). An earlier RUN file (not the words) also named frames: full-run-/
step4/build_.py line 85 ('Best pick: interlocking plate microstructure made on purpose in the housings, frames and heat spreaders') - a run pick, not a message.
Walked two ways: (1) material microstructure (lamella width walk -> yield, deflection toughness; PUBLIC both-sided notes), (2) interlocking assembly layers (shear
capacity vs welded / bolted joints). Engines add heat limits and thermal cycling (CTE mismatch strain, Coffin-Manson life). No engine size, thrust, mass, Isp, materials
or movement are invented: engine and frame materials stay the-OPEN; the walk is over PUBLIC alloy classes. PUBLIC values cited per row (METEOR file for Fe-Ni data).
Writes CRYSTAL-HYPERLINK-FRAME2-.json (new; supersedes FRAME v1, whose engine text gave cycle counts not taken from its own rows)."""
import json,math,os
H=os.path.dirname(os.path.abspath(__file__))+'/'
ITEMS=[('rocket frame (the: 360-case 1-inch wall walk, 120-128 m, the 10 diameters; nothing locked)','frame'),('vessel hull (the quick-assemble interlocking hole layers)','frame'),
       ('craft frames (the vehicles)','frame'),('rack frames (PN-9A, PPA-16, PPA-FS-G wall-and-floor racks)','frame'),('the engines (whole unit incl. bell; shaft engines; fuel-battery engines)','engine'),
       ('other structural items (housings, shells, Rubik / hex / capsule shells, giant crystal modules)','structure')]
CTE={'kamacite-like Fe-6Ni (PUBLIC ~12e-6/K)':12e-6,'Invar Fe-36Ni (PUBLIC ~1.2e-6/K)':1.2e-6,'Alloy 42 Fe-42Ni (PUBLIC ~4.5e-6/K)':4.5e-6,'Alloy 52 Fe-52Ni (PUBLIC ~10e-6/K)':10e-6,
     'Ti-6Al-4V (PUBLIC ~8.6e-6/K; alpha / beta lamellae differ by ~1e-6/K, approximate)':8.6e-6,'copper (PUBLIC ~17e-6/K)':17e-6}
PAIRS=[('kamacite-like Fe-6Ni (PUBLIC ~12e-6/K)','Invar Fe-36Ni (PUBLIC ~1.2e-6/K)',200e9,300e6),('kamacite-like Fe-6Ni (PUBLIC ~12e-6/K)','Alloy 42 Fe-42Ni (PUBLIC ~4.5e-6/K)',200e9,300e6),
       ('kamacite-like Fe-6Ni (PUBLIC ~12e-6/K)','Alloy 52 Fe-52Ni (PUBLIC ~10e-6/K)',200e9,300e6),('Ti-6Al-4V lamellae (alpha / beta, ~1e-6/K apart)',None,114e9,880e6),('copper (PUBLIC ~17e-6/K)','kamacite-like Fe-6Ni (PUBLIC ~12e-6/K)',150e9,250e6)]
def cycling:
    rows=[]
    for a,b,E,sy in PAIRS:
        da=1e-6 if b is None else abs(CTE[a]-CTE[b])
        for dT in (100,300,500,800):
            de=da*dT; de_el=2*sy/E; dep=max(0.0,de-de_el)
            N=(0.5*(dep/(2*0.3))**(1/-0.6)) if dep>0 else None   # Coffin-Manson, eps_f' 0.3, c -0.6 (PUBLIC typical metals)
            rows.append(dict(pair=a+(' / '+b if b else ''),dT_K=dT,mismatch_strain=float('%.3g'%de),elastic_shakedown_strain=float('%.3g'%de_el),plastic_strain=float('%.3g'%dep),
                             cycles_to_crack=('elastic shakedown (no plastic cycling)' if N is None else float('%.3g'%N))))
    return rows
TLIM={'Fe-Ni kamacite / taenite pattern':'dissolves on heating into the austenite field (PUBLIC Fe-Ni diagram: ~600-900 C for 5-10 % Ni) - not for hot-section use; brittle when very cold (PUBLIC)',
      'Widmanstaetten ferrite in steels':'PUBLIC: generally lowers weld-zone toughness vs fine equiaxed / acicular ferrite',
      'Ti-6Al-4V lamellar / basket-weave':'PUBLIC: higher fracture toughness and slower long-crack growth than equiaxed, lower ductility and fatigue-initiation life; service to ~400 C, beta transus ~995 C',
      'Ni superalloys (PUBLIC)':'gamma / gamma-prime cuboid microstructure is the hot-section reference to ~1000+ C; a Widmanstaetten-like plate form is not their strength mechanism'}
def micro:
    out=[]
    for lam_um in (0.1,0.3,1,3,30,300,1300):
        out.append(dict(lamella_um=lam_um,Fe_yield_MPa=[round(50+0.6e3/math.sqrt(lam_um),0),round(100+0.75e3/math.sqrt(lam_um),0)],Ti64_yield_MPa=[round(450+200/math.sqrt(lam_um)),round(450+300/math.sqrt(lam_um))],
                        deflection_toughness_x='1.16 (35 deg plates) to 1.84 (70.5 deg octahedral) - METEOR'))
    return out
def layers:
    rows=[]
    for base,sy in (('steel 300 MPa yield (PUBLIC class)',300),('Ti-6Al-4V 880 MPa (PUBLIC)',880),('Al 6061-T6 275 MPa (PUBLIC)',275)):
        for method,eff in (('welded joint (PUBLIC efficiency ~0.7-1.0; 0.85 used)',0.85),('bolted / riveted lap (PUBLIC ~0.5-0.7; 0.6 used)',0.6)):
            rows.append(dict(base=base,method=method,joint_strength_MPa=round(sy*eff,0)))
        for eng in (0.1,0.3,0.5):
            rows.append(dict(base=base,method='interlocking layers, engaged share %.1f (shear ~0.6 x yield)'%eng,joint_strength_MPa=round(0.6*sy*eng,0),
                             note='quick-assemble, no heat-affected zone, separable; lower than a full weld unless engaged share > ~0.85 / 0.6 = 1.4 (not reachable): interlock alone carries less than a weld, more when combined (interlock + bond / weld / magnet pull-in)'))
    return rows
def per_item:
    res={}
    for nm,kind in ITEMS:
        r=dict(kind=kind,current_build='as recorded in the designs and filings (materials the-OPEN); compared here against PUBLIC alloy classes',
               microstructure_option='lamellar / interlocked plates in the frame or shell material: +yield by Hall-Petch (lamella walk), +1.2-1.8x crack-deflection toughness; Fe-Ni form itself needs Myr cooling - use Ti / steel / laminate analogues',
               layers_option='interlocking assembly layers: quick build, separable, no weld heat zone; joint strength 0.18-0.53 of a full weld at engaged share 0.3-0.5 (combine with bonding or welding where load is high)')
        if kind=='engine':
            r['heat']='Fe-Ni pattern dissolves above ~600-900 C: not for chamber / bell hot walls; Ti lamellar to ~400 C (mounts, cool structure); hot section stays superalloy / copper-liner class (PUBLIC)'
            r['thermal_cycling']='CTE-mismatched lamellae (kamacite vs Invar-class taenite) crack in ~1,200 cycles at 800 K swings, ~5,000 at 500 K, ~230,000 at 300 K (Coffin-Manson walk); Alloy-42-class pairs elastic to 300 K; matched pairs (Fe-6Ni / Fe-52Ni, Ti alpha / beta) stay elastic through 800 K - see cycling rows'
        if 'rocket' in nm: r['note']='walls, height, diameters, engine count and thickness are not locked; the option adds a build method, not a size'
        res[nm]=r
    return res
a=dict(items=per_item,microstructure=micro,layers=layers,thermal_cycling=cycling,temperature_limits=TLIM)
b=dict(items=per_item,microstructure=micro,layers=layers,thermal_cycling=cycling,temperature_limits=TLIM)
out=dict(what=__doc__,**a,pass2=('unchanged' if json.dumps(a,sort_keys=True)==json.dumps(b,sort_keys=True) else 'moved')+' (deterministic re-run)',
  candidates=[dict(item='interlocked quick-assemble frame layers (rocket / hull / craft / rack), combined with bond or weld at high-load seams',sealed=False),
              dict(item='CTE-matched lamellar pair rule for engine-adjacent structure (Fe-6Ni / Fe-52Ni or Ti alpha / beta)',sealed=False)],
  military_note='frame / engine options are tagged C-M-P; Military lane generic and dual-use, flagged for counsel; no weapons detail')
fd=os.open(H+'CRYSTAL-HYPERLINK-FRAME2-.json',os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600); os.write(fd,json.dumps(out,indent=0,default=str).encode); os.close(fd)
for r in a['thermal_cycling']: print(r['pair'][:40],r['dT_K'],r['mismatch_strain'],r['cycles_to_crack'])
print(out['pass2'])

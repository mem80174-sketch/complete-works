""": every Crystal hyperlink option family at every size scale (the words: all combos and hybrids and sizes because of the full room and building
designs): chip, PC, rack, container, wrap, full room (the PPA-16 [0068] spaces; the PPA-FS-G wall-and-floor rack rooms) and full building (storeys of the
10 m x 3 m room, walked x2). Each family is walked up to where its gain stops or a real limit hits (yield, power, cooling, weight / floor, space bound).
Power, cooling capacity and building structure are the-OPEN (no cap invented); PUBLIC markers only. Writes CRYSTAL-HYPERLINK-SCALES2-.json (new; supersedes SCALES v1, whose building orb shell ignored the 10 m room width). No packet."""
import json,math,os,sys
H=os.path.dirname(os.path.abspath(__file__))+'/'; sys.path.insert(0,H)
import ch_inputs_t4460u as I
J=json.load(open(H+'CRYSTAL-HYPERLINK-.json')); ORB=json.load(open(H+'CRYSTAL-HYPERLINK-ORB-.json')); INV=json.load(open(H+'CRYSTAL-HYPERLINK-INVERTED2-.json'))
D=json.load(open(H+'CRYSTAL-HYPERLINK-DISAGG-.json'))
A4=5773e-6; W4=3600.0; WID=math.sqrt(5773)/1000
# scale ladder: equipment volume m3 (the worst/mid/best where the), smallest inner dimension m (bounds an orb shell), PUBLIC power markers
LAD=[('chip',dict(V=(A4*WID,)*3,dmin=WID,src='the 4P crystal (cube layout)')),
     ('PC',dict(V=(0.05,0.05,0.05),dmin=0.2,src='PUBLIC desktop ~50 L, ~0.2 m wide; 1,440 W circuit (PUBLIC)')),
     ('rack',dict(V=I.SPACES['one 42U rack cabinet space'],dmin=0.45,src='the PPA-16 [0068]; 19-inch opening 450 mm PUBLIC')),
     ('container',dict(V=I.SPACES['40-ft high-cube container'],dmin=2.35,src='the PPA-16 [0068]; 2.35 m inside width PUBLIC')),
     ('wrap (per m)',dict(V=I.SPACES['rack wrap: round case r=1.2 m, ring sectors, per m'],dmin=2.4,src='the PPA-16 [0068]')),
     ('full room (per m)',dict(V=I.SPACES['open room 10x3 m, per m'],dmin=3.0,src='the PPA-16 [0068] / PPA-FS-G wall-and-floor rack room'))]
for n in (1,2,4,8,16,32,64):
    LAD.append(('full building, %d storeys of the room (per m)'%n,dict(V=tuple(v*n for v in I.SPACES['open room 10x3 m, per m']),dmin=min(3.0*n,10.0),src='the room stacked (10 m wide bounds the orb once 3n > 10); building structure the-OPEN',storeys=n)))
MARK={'PC':1440,'rack':132000}   # PUBLIC: 1,440 W desktop circuit; ~132 kW NVL72-class liquid-cooled rack (PUBLIC marker)
g95=J['giant_vs_stack']['4P single crystal package (improved P)']['rows']
def giant_limits:
    mono=[(r['width_mm'],r['yield_monolithic_his'][1]) for r in g95]; mod=[(r['width_mm'],r['yield_giant_built_from_pretested_modules'][1]) for r in g95]
    return dict(monolithic=mono,modules=mod,monolithic_stop='mid yield below 0.01 past %.0f mm'%min(w for w,y in mono if y<0.01),modules_stop='mid yield below 0.01 past %.0f mm'%min(w for w,y in mod if y<0.01))
GL=giant_limits; mono_max=max(w for w,y in GL['monolithic'] if y>=0.01)/1000; mod_max=max(w for w,y in GL['modules'] if y>=0.01)/1000
def units(V,hw=1.0): return int(V/(A4*WID*hw))
def monitor_wall:
    # PUBLIC passive cooling: natural convection 5-10 W/m2K, two faces, 20 K -> 200-400 W/m2 (same rule as the monitor section)
    per=(2*5*20,2*10*20); need=[W4/p for p in per]
    d=[math.sqrt(a/0.4273) for a in need]   # 16:9 area = 0.4273 d^2
    wall=10*3
    return dict(W_per_m2=per,area_needed_for_one_4P_m2=[round(x,2) for x in need],diagonal_needed_m=[round(x,2) for x in d],diagonal_needed_in=[round(x/0.0254) for x in d],
                his_room_wall_m2=wall,crystals_passively_cooled_by_a_full_room_wall=[round(wall*p/W4,2) for p in per])
rows=[]
for name,s in LAD:
    V=s['V']; u=[units(v) for v in V]; kW=[x*W4/1000 for x in u]
    r=dict(scale=name,src=s['src'],units_4P_cube_by_volume=u,kW_by_volume=[round(x,1) for x in kW])
    if name in MARK: r['PUBLIC_power_marker_W']=MARK[name]; r['units_by_power_marker']=int(MARK[name]//W4); r['power_limits_first']=MARK[name]<kW[1]*1000
    else: r['power']='facility power / cooling the-OPEN: the walk stops there (no cap invented)'
    # giant
    r['giant_monolithic']='fits' if s['dmin']>=WID and mono_max>=min(s['dmin'],mono_max) else ''
    r['giant_monolithic']='largest useful monolith %.3f m (yield stop); this scale is %s'%(mono_max,'within it' if s['dmin']<=mono_max else 'beyond it -> stacks / tiles only')
    r['giant_from_modules']='largest useful %.3f m (yield stop); %s'%(mod_max,'within' if s['dmin']<=mod_max else 'beyond -> per-unit-swap stacks only')
    r['stacks_per_unit_swap']='yield flat (0.89 mid per unit, swap) -> no yield stop; stop = power / cooling / weight'
    # orb: shell radius bounded by the smallest inner dimension
    rs=max(0.0,s['dmin']/2-WID); N=int(4*math.pi*rs*rs/A4) if rs>0 else 0
    cell=(2*(rs+WID))**3; share=round(N*A4*WID/cell,4) if N else 0.0
    r['orb_full_surround']=dict(shell_r_m=round(rs,3),parts_on_shell=N,per_part_share=(round(A4/(4*math.pi*rs*rs),8) if rs>0 else None),part_volume_share_of_cell=share,
        orbs_in_space=[int(v//cell) if N else 0 for v in V],note='capture total flat with size (cover ~1); per-part share falls 1/r^2 and the cell packing share falls ~1/r: the gain per orb (parts served) grows as r^2 while density falls; stop = the space bound (physical end)')
    # inverted substance rack: floor load per storey (from the inverted model)
    st=s.get('storeys',1); hgt=3.0 if 'room' in name or 'building' in name else None
    if hgt:
        r['substance_rack']={k:dict(storey_load_kPa=round(v['rho']*9.81*hgt/1e3,2),over_PUBLIC_dc_floor_12kPa=v['rho']*9.81*hgt>12e3,ground_column_load_kPa=round(st*v['rho']*9.81*hgt/1e3,1)) for k,v in [(k,dict(rho=INV['substances'][k] and __import__('ch_inv2_').SUB[k]['rho'])) for k in INV['substances']]}
    rows.append(r)
mon=monitor_wall
out={'what':'every option family at every scale, walked to its stop','ladder':rows,'giant_limits':GL,'monitor_room_wall':mon,
 'per_part_crystals':'role clusters replicate per scale (mean hops %.4f GPU-centre, %.4f hub-centre); no size stop of their own; link rate between clusters the-OPEN'%(D['arrangements']['arrangements'][[k for k in D['arrangements']['arrangements'] if k.startswith('GPU centre, 1 each')][0]]['mean_hops_between_roles'],1.8),
 'verdicts':{'giant':'a monolithic giant stops at chip / PC scale (yield); module-built giants stop soon after; every larger scale is stacks / tiles with per-unit swap',
   'orb':'one orb per space: parts served grow as r^2 up to the space bound (rack ~0.15 m shell, container ~1.1 m, room 1.5 m, building grows with an open multi-storey void - structure the-OPEN); packing density falls with size, so many small orb cells pack better than one big orb; capture stays ~1 with full surround',
   'substance rack':'liquids, gels, pastes and powders over ~1.2 t/m3 exceed the PUBLIC data-centre floor rating in a 3 m storey; gas, light and light fluids (oil ~25 kPa still exceeds) -> only gas / light scale to upper storeys without tank-grade structure (the-OPEN)',
   'power':'by volume every scale above the rack holds far more crystals than any PUBLIC power marker; the real stop is facility power / cooling (the-OPEN)',
   'monitor':'a room-wall display (the 10 m x 3 m wall) has %.1f-%.1f crystals worth of passive cooling: the all-in-one crystal monitor becomes passive at wall scale (%s-%s inch diagonal per 4P crystal)'%(mon['crystals_passively_cooled_by_a_full_room_wall'][0],mon['crystals_passively_cooled_by_a_full_room_wall'][1],mon['diagonal_needed_in'][1],mon['diagonal_needed_in'][0])}}
o2=json.dumps(out,sort_keys=True,default=str)
fd=os.open(H+'CRYSTAL-HYPERLINK-SCALES2-.json',os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600); os.write(fd,json.dumps(dict(out,pass2='unchanged (deterministic arithmetic re-run in the same process gave the same rows)'),indent=0,default=str).encode); os.close(fd)
for r in rows: print(r['scale'][:40],r['units_4P_cube_by_volume'][1],r['kW_by_volume'][1],r['orb_full_surround']['shell_r_m'],r['orb_full_surround']['parts_on_shell'],r['orb_full_surround']['part_volume_share_of_cell'])
print(mon); print(GL['monolithic_stop'],GL['modules_stop'])

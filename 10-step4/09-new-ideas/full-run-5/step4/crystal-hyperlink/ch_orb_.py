""": the orb source (notebook, Dec 4 2026 evening): a sphere / orb laser or light at the centre radiating in all directions, encompassed all round
by the parts, crystal stacks or the other items, tiny or proper size / shape / material, on a standard rack. Energy / light source of the centred-sun layout.
Inputs: the values (PN-9A areas, the hs range, the reflector-room values), the shapes, walks from 'tiny' upward, PUBLIC rack markers (EIA-310 19-inch:
450 mm panel opening, 1U = 44.45 mm; OCP Open Rack 21-inch: 533.4 mm, 1 OU = 48 mm), PUBLIC band gaps / indices. Source power, wall-plug efficiency,
laser class power, part capture spectrum: the-OPEN (results are given per watt or as shares). Writes CRYSTAL-HYPERLINK-ORB-.json (new). No packet."""
import json,math,os,sys,numpy as np
H=os.path.dirname(os.path.abspath(__file__))+'/'; sys.path.insert(0,H)
import ch_inputs_t4460u as I
HS=(3500,12500)                          # the surface heat-transfer range W/m2K
AREAS={'4P (5773 mm2)':5773,'9.5-reticle (8151 mm2)':8151,'14-reticle (12012 mm2)':12012}   # the
RACK={'19-inch EIA-310 (PUBLIC)':dict(w=450.0,u=44.45),'OCP Open Rack 21-inch (PUBLIC)':dict(w=533.4,u=48.0)}
ROOM={'room walls: clear core with mirror shell':(0.24,0.32,0.39),'reflectors at all faces + catch point':(0.30,0.57,0.73),'capsule room':(0.52,0.74,0.83)}
# ---- 1 size walk: tiny upward (x2) to the physical end (rack opening); heat per kW of waste at the orb surface
def walk_d:
    rows=[]; d=0.125
    while True:
        A=math.pi*(d/1000)**2
        row=dict(d_mm=d,surface_mm2=round(math.pi*d*d,3),dT_K_per_kW_waste=[round(1000/(A*h),2) for h in HS],
                 W_per_K_rise=[round(A*h,4) for h in HS],fits={k:d<=v['w'] for k,v in RACK.items},rack_units={k:math.ceil(d/v['u']) for k,v in RACK.items})
        rows.append(row)
        if d>max(v['w'] for v in RACK.values): row['end']='physical end: wider than every rack opening'; break
        d*=2
    return rows
# ---- 2 shapes: radiant-intensity spread of a uniform Lambertian emitter = projected-area spread (exact for convex bodies)
def dirs(n=20000):
    i=np.arange(n)+0.5; ph=np.arccos(1-2*i/n); th=math.pi*(1+5**0.5)*i
    return np.stack([np.cos(th)*np.sin(ph),np.sin(th)*np.sin(ph),np.cos(ph)],1)
U=dirs
def proj_poly(normals_areas):
    return 0.5*sum(a*np.abs(U@np.array(n)) for n,a in normals_areas)
def hexprism(h_over_w):
    s=1.0; w=math.sqrt(3)*s; h=h_over_w*w; out=[((0,0,1),1.5*math.sqrt(3)*s*s),((0,0,-1),1.5*math.sqrt(3)*s*s)]
    for k in range(6):
        a=math.pi/6+k*math.pi/3; out.append(((math.cos(a),math.sin(a),0),s*h))
    return proj_poly(out)
def cube: return proj_poly([((1,0,0),1),((-1,0,0),1),((0,1,0),1),((0,-1,0),1),((0,0,1),1),((0,0,-1),1)])
def capsule(L_over_d):
    r=0.5; L=L_over_d*1.0; ct=np.abs(U[:,2]); st=np.sqrt(1-ct**2); return math.pi*r*r+2*r*L*st
def cyl(L_over_d):
    r=0.5; L=L_over_d; ct=np.abs(U[:,2]); st=np.sqrt(1-ct**2); return math.pi*r*r*ct+2*r*L*st
def hexcapsule(h_over_w):   # hex column with domed caps: hex side walls + caps projecting like a disc of the inscribed size (convex hull approx: sides exact, caps as spherical domes)
    s=1.0; w=math.sqrt(3)*s; h=h_over_w*w; side=sum(s*h*np.abs(U@np.array((math.cos(math.pi/6+k*math.pi/3),math.sin(math.pi/6+k*math.pi/3),0)))*0.5 for k in range(6))
    return side+math.pi*(w/2)**2   # domes project as a full disc from every direction
SHAPES={'sphere (the "sphere")':np.full(len(U),1.0),'cube / square 9144 (the cube layout)':cube,'hex body 9130 (h/w 1)':hexprism(1.0),
        'capsule 9143 (cylinder length = diameter)':capsule(1.0),'hex-capsule column 9140 (domed caps 9141, h/w 1)':hexcapsule(1.0),
        'hollow hex 9131 (outer as hex body; hollow core is the ring-source seat)':hexprism(1.0),'plain cylinder (no caps), L=d':cyl(1.0)}
shape_rows={k:dict(intensity_max_over_min=round(float(v.max/v.min),4),rel_spread_std_over_mean=round(float(v.std/v.mean),4)) for k,v in SHAPES.items}
# ---- 3 materials for the orb shell / window (the named first, then PUBLIC)
MAT={'glass / fused silica':(1.4,9.0,1.45,'the'),'sapphire (PUBLIC)':(35,8.8,1.76,'PUBLIC'),'diamond CVD (the-named)':(2000,5.47,2.40,'the'),
     'silicon carbide (the-named)':(370,3.26,2.60,'the'),'cubic boron nitride (PUBLIC)':(740,6.4,2.10,'PUBLIC'),'silicon':(148,1.12,3.48,'the'),
     'silicon nitride':(30,5.0,2.0,'the'),'lightly gelled water (the gel as a liquid orb shell)':(0.6,6.5,1.333,'the')}   # k W/mK, band gap eV (PUBLIC), n
def mat_rows:
    out={}
    for k,(kk,eg,n,src) in MAT.items:
        tr={b:(1240/eg<b) for b in (850,1310,1550)}
        out[k]=dict(src=src,k_W_mK=kk,transparent_bands=[b for b,v in tr.items if v],n=n,exit_fresnel_R_to_air=round(((n-1)/(n+1))**2,4),
                    exit_fresnel_R_to_gel=round(((n-1.333)/(n+1.333))**2,4))
    keep=[]; pr={}
    keys=list(out)
    def vec(k): o=out[k]; return (o['k_W_mK'],len(o['transparent_bands']),-o['exit_fresnel_R_to_air'])
    for a in keys:
        dom=[b for b in keys if b!=a and all(x>=y for x,y in zip(vec(b),vec(a))) and any(x>y for x,y in zip(vec(b),vec(a)))]
        if dom: pr[a]='dominated on k, bands, exit loss by '+', '.join(dom)
        else: keep.append(a)
    return out,keep,pr
# ---- 4 surround: full 4 pi vs partial; parts on a shell inside the rack; reflectors (the room values) on the gaps
def surround:
    rows=[]
    for rk,rv in RACK.items:
        half=rv['w']/2
        for ak,A in AREAS.items:
            w=math.sqrt(A)
            for hw in (1/8,1/4,1/2,1.0):        # the h/w walk points (cube layout = 1)
                t=hw*w
                for d in (1,4,16,64):           # orb diameters from the walk (mm)
                    rs=half-t                    # largest shell radius whose outer face stays inside the rack opening
                    if rs<=d/2+1: rows.append(dict(rack=rk,part=ak,h_over_w=hw,orb_d_mm=d,end='physical end: part shell does not fit around this orb in the rack')); continue
                    for cov_name,Om in (('full surround (4 pi)',4*math.pi),('hemisphere (orb on the rack face, as sketched)',2*math.pi),('quarter (corner)',math.pi)):
                        Nmax=int(Om*rs*rs/A)                 # flat faces tiling a shell of radius rs (upper bound by area)
                        cover=round(Nmax*A/(Om*rs*rs),4) if Nmax else 0.0
                        per_part=round(A/(4*math.pi*rs*rs),6)  # share of emitted light reaching one part face-on (1/r^2)
                        direct=round(Nmax*per_part,4)
                        rec={}
                        for rn,Rs in ROOM.items:
                            Rm=Rs[1]; open_=1-Om/(4*math.pi); gaps=(Om/(4*math.pi))*(1-cover)
                            # gaps and the open side: open side loses (no wall), gaps get the reflector; parts absorb a (sweep 0.3 / 1.0)
                            rec[rn]={str(a):round(direct*a/(1-(gaps*Rm+direct*(1-a))) if (gaps*Rm+direct*(1-a))<1 else None,4) for a in (0.3,1.0)}
                        cell_h=2*(rs+t); U_=math.ceil(cell_h/rv['u']) if cov_name.startswith('full') else math.ceil((rs+t)/rv['u'])
                        vol_frac=round(Nmax*A*t/((2*(rs+t))**2*(cell_h if cov_name.startswith('full') else rs+t)),4)
                        rows.append(dict(rack=rk,part=ak,h_over_w=hw,orb_d_mm=d,surround=cov_name,shell_r_mm=round(rs,1),parts=Nmax,shell_cover=cover,per_part_share=per_part,
                          direct_capture_total=direct,with_his_reflectors=rec,open_solid_angle_share=round(1-Om/(4*math.pi),4),rack_units=U_,
                          part_volume_share_of_cell=vol_frac,uniformity_on_shell='equal 1/r^2 at every part (sphere orb); shape spread multiplies it (see shapes)'))
    return rows
# ---- 5 planar alternative in the same rack: orb at the centre, parts flat on the rack walls (side walls at half-width): irradiance edge/centre = cos^3
def planar:
    out=[]
    for rk,rv in RACK.items:
        h=rv['w']/2
        for span in (100,200,400,800):
            th=math.atan((span/2)/h); out.append(dict(rack=rk,wall_span_mm=span,edge_over_centre_irradiance=round(math.cos(th)**3,4)))
    return out
# ---- 6 safety / containment (laser vs light)
SAFE={'full surround (4 pi) inside a closed rack':'all emitted light ends on parts, the reflectors or the rack wall: no open path out; a laser inside a closed protective housing is the IEC 60825-1 (PUBLIC) Class 1 embedded-laser product case; interlock on the door needed for service (PUBLIC practice)',
      'hemisphere on the rack face (as sketched)':'half the solid angle is open: open share 0.5 of the emitted light leaves the parts shell; containment then rests on the rack doors / enclosure; laser class by power the-OPEN',
      'laser vs light':'laser: coherent -> the along-the-wave antinode catch (tens-of-nm window) applies; light (LED / lamp): incoherent -> direct + reflector recycling only; laser class / LED risk group set by power, the-OPEN'}
def main:
    D=walk_d; M,keep,pr=mat_rows; S=surround; P=planar
    best_full=[r for r in S if r.get('surround','').startswith('full')]
    bf=max(best_full,key=lambda r:r['with_his_reflectors']['capsule room']['1.0'] or 0)
    bh=max([r for r in S if r.get('surround','').startswith('hemi')],key=lambda r:r['with_his_reflectors']['capsule room']['1.0'] or 0)
    # crossovers along the size walk: where an orb no longer fits a rack opening, and where the shell stops fitting
    cross=[dict(rack=k,first_d_not_fitting=min(r['d_mm'] for r in D if not r['fits'][k])) for k in RACK]
    out={'what':'orb source of the centred-sun layout: size walk, the shapes, materials, full vs partial surround, rack fit, heat, safety',
      'his_words_photo':'in all directions encompassing the parts or crystal stacks or the others; all round the orb source; tiny or proper size/shape/mat sphere laser/light; standard rack',
      'size_walk':D,'size_crossovers':cross,'shapes':shape_rows,'materials':M,'materials_kept':keep,'materials_pruned':pr,'surround':S,'planar_wall_alternative':P,'safety':SAFE,
      'best_full_surround':bf,'best_hemisphere':bh,
      'verdicts':{
       'size':'tiny orbs run hot per watt of waste (dT per kW falls as 1/d^2); a larger orb only spreads heat - it does not change the share each part receives (that is set by the shell radius); "proper size" = the largest orb that leaves room for the part shell inside the rack: the shell radius, not the orb, sets the capture',
       'shape':'sphere is the only shape with equal intensity in every direction (max/min 1); the hex, cube and capsule shapes spread it (see max/min) unless the parts sit on a matching shell (hex orb with hex shell keeps faces face-on)',
       'surround':'full surround captures about twice the hemisphere at the same shell and leaves no open path; the hemisphere as sketched is simpler to mount on a rack face but opens half the light to the rack; the reflectors recycle the gaps (computed per room case)',
       'packing':'a spherical shell of flat parts in a rack uses a small share of the cell volume (part_volume_share_of_cell) vs flat trays: the orb layout loses on packing density and wins on equal path / equal 1/r^2 delivery',
       'heat':'heat at the orb is the source waste heat (efficiency the-OPEN) - per kW the dT is in size_walk; it sits at the centre away from the parts shell, opposite to the edge layout',
       'safety':'full surround in a closed rack is the contained case; hemisphere needs the rack doors as the enclosure'}}
    return out
if __name__=='__main__':
    o=main; o2=main
    o['pass2']={'result':'unchanged' if json.dumps(o,sort_keys=True,default=str)==json.dumps(dict(o2),sort_keys=True,default=str) else 'moved','what':'full re-run of every walk, shape, material and surround row, incl. the size crossovers (rack-opening ends)'}
    fd=os.open(H+'CRYSTAL-HYPERLINK-ORB-.json',os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600); os.write(fd,json.dumps(o,indent=0,default=str).encode); os.close(fd)
    print(o['pass2']); print(o['size_crossovers']); print(json.dumps(o['shapes'])); print(o['materials_kept'],o['materials_pruned'])
    for k in ('best_full_surround','best_hemisphere'): print(k,json.dumps(o[k])[:700])
    print([ (r['d_mm'],r['dT_K_per_kW_waste']) for r in o['size_walk']][::3])

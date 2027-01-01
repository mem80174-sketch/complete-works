#!/usr/bin/env python3
"""SUPERUNIT /: chamber-shape packing sweep + wrap-around hop geometry.
Public geometry only ('sized from the shape via public math'). Swept sizes are labeled hypothetical. No ev change."""
import math, json, itertools
S3=math.sqrt(3)
# ---------- 2D region tests ----------
def in_rect(W,H): return lambda x,y,m: m<=x<=W-m and m<=y<=H-m
def in_circle(R): return lambda x,y,m: math.hypot(x,y)<=R-m
def in_hexenc(A):  # regular hexagon enclosure, flat-to-flat 2A? use circumradius A, pointy left/right
    def f(x,y,m):
        # distance-to-edge test for regular hexagon with circumradius A centered 0 (flat top/bottom)
        ax,ay=abs(x),abs(y); inr=A*S3/2
        return ay<=inr-m and (S3*ax+ay)<=S3*A - 2*m
    return f
def count_cells(shape,s,inside,bbox):
    """count whole cells of size s fully inside region. returns (n, cell_area)."""
    x0,y0,x1,y1=bbox; best=0
    if shape=='square':
        a=s*s
        for ox,oy in itertools.product([i*s/6 for i in range(6)],repeat=2):
            n=0; y=y0+oy+s/2
            while y<y1:
                x=x0+ox+s/2
                while x<x1:
                    if all(inside(x+dx,y+dy,0) for dx in (-s/2,s/2) for dy in (-s/2,s/2)): n+=1
                    x+=s
                y+=s
            best=max(best,n)
        return best,a
    if shape=='hex':   # flat-to-flat s, circumradius s/sqrt3, flat top
        Rh=s/S3; a=S3/2*s*s; dx=1.5*Rh; dy=s
        verts=[(Rh*math.cos(math.pi/3*k),Rh*math.sin(math.pi/3*k)) for k in range(6)]
        for ox,oy in itertools.product([i*dx/5 for i in range(5)],[i*dy/5 for i in range(5)]):
            n=0; col=0; x=x0+ox+Rh
            while x<x1:
                y=y0+oy+s/2+(s/2 if col%2 else 0)
                while y<y1:
                    if all(inside(x+vx,y+vy,0) for vx,vy in verts): n+=1
                    y+=dy
                x+=dx; col+=1
            best=max(best,n)
        return best,a
    if shape=='circle':  # diameter s, hex arrangement (capsule / round chamber cross-section)
        r=s/2; a=math.pi*r*r
        for ox,oy in itertools.product([i*s/5 for i in range(5)],[i*s*S3/2/5 for i in range(5)]):
            n=0; row=0; y=y0+oy+r
            while y<y1:
                x=x0+ox+r+(r if row%2 else 0)
                while x<x1:
                    if inside(x,y,r): n+=1
                    x+=s
                y+=s*S3/2; row+=1
            best=max(best,n)
        return best,a
def sector_fill_circle(R,s):
    """annular sectors (rings of thickness s, arcs ~s) tile a disk exactly when R is a multiple of s."""
    k=int(round(R/s,9)); return (k*s)**2/R**2
def frac(shape,s,region):
    kind,dims=region
    if kind=='rect':
        W,H=dims; ins=in_rect(W,H); bb=(0,0,W,H); area=W*H
    elif kind=='circle':
        R=dims; ins=in_circle(R); bb=(-R,-R,R,R); area=math.pi*R*R
    else:
        A=dims; ins=in_hexenc(A); bb=(-A,-A*S3/2,A,A*S3/2); area=1.5*S3*A*A
    n,a=count_cells(shape,s,ins,bb); return round(n*a/area,4),n
# ---------- spaces (public approx. internal dims, metres) ----------
SPACES={
 '20ft standard container cross-section (2.35 x 2.39 m)':('rect',(2.35,2.39)),
 '40ft high-cube container cross-section (2.35 x 2.69 m)':('rect',(2.35,2.69)),
 'the hexagonal case (circumradius 1.2 m, hypothetical)':('hex',1.2),
 'the round / best-fit case (radius 1.2 m, hypothetical)':('circle',1.2),
 'wall unit slab cross-section (0.6 m deep x 2.7 m, hypothetical)':('rect',(0.6,2.7)),
 'open room cross-section (10 x 3 m, hypothetical)':('rect',(10.0,3.0)),
 'super cable cross-section (radius 0.05 m, hypothetical)':('circle',0.05),
 'super cable cross-section (radius 0.25 m, hypothetical)':('circle',0.25),
}
def sizes_for(name):
    if 'cable' in name and '0.05' in name: return [0.01,0.02,0.025]
    if 'cable' in name: return [0.05,0.1,0.125]
    return [0.1,0.25,0.5]
shape_sweep={}
for name,reg in SPACES.items:
    rows=[]
    for s in sizes_for(name):
        r={'cell_s_m':s}
        for sh in ('square','hex','circle'): r[sh]=frac(sh,s,reg)[0]
        if reg[0]=='circle': r['annular_sector']=round(sector_fill_circle(reg[1],s),4)
        rows.append(r)
    shape_sweep[name]=rows
# ---------- public 3D ceilings ----------
def capsule_aligned_hex(L_over_r):  # spherocylinder radius r, straight length L, aligned in hex columns, end-to-end (no stagger) -> lower bound
    r=1.0; L=L_over_r; V=math.pi*r*r*L+4/3*math.pi*r**3; cell=2*S3*r*r*(L+2*r); return round(V/cell,4)
ceil3d={'hexagonal prism (honeycomb) / rectangular box / cube: space-filling':1.0,
 'equal spheres FCC/HCP (Kepler)':round(math.pi/(3*math.sqrt(2)),4),
 'equal spheres simple cubic':round(math.pi/6,4),
 'aligned capsules (spherocylinders) in hex columns, end-to-end, L=2r (lower bound, no stagger)':capsule_aligned_hex(2),
 'aligned capsules, L=6r (lower bound)':capsule_aligned_hex(6),
 'aligned capsules, L=20r (lower bound)':capsule_aligned_hex(20),
 'long aligned cylinders limit (hex circle packing)':round(math.pi/(2*S3),4)}
# ---------- racks vs superunit volume use in a 40ft HC container ----------
CONT=(12.03,2.35,2.69); Vc=CONT[0]*CONT[1]*CONT[2]
U=0.04445; PANEL=0.4826
def rack_case(depth_eq,aisle,endzone,rack_depth=1.2,rack_w=0.6,units=42):
    n=int((CONT[0]-endzone)//rack_w); 
    rows=int(CONT[1]//(rack_depth+aisle)) or 0
    Veq=n*rows*PANEL*units*U*depth_eq
    return {'racks':n*rows,'equipment_m3':round(Veq,2),'fraction_of_container':round(Veq/Vc,4),
            'assumptions':{'equipment_depth_m':depth_eq,'service_aisle_m':aisle,'end_zone_m':endzone}}
racks={'worst':rack_case(0.8,1.15,3.0),'mid':rack_case(0.9,1.0,2.0),'best':rack_case(1.0,0.9,1.0)}
def super_case(cell_fill,channel_frac,access_frac,endzone):
    Vu=(CONT[0]-endzone)*CONT[1]*CONT[2]*cell_fill*(1-channel_frac)*(1-access_frac)
    return {'equipment_m3':round(Vu,2),'fraction_of_container':round(Vu/Vc,4),
            'assumptions':{'cell_fill_of_cross_section':cell_fill,'fluid_gel_channel_fraction':channel_frac,'access_fraction':access_frac,'end_zone_m':endzone}}
cs=shape_sweep['40ft high-cube container cross-section (2.35 x 2.69 m)']
hexfill={r['cell_s_m']:r['hex'] for r in cs}; sqfill={r['cell_s_m']:r['square'] for r in cs}
superunit={'worst':super_case(hexfill[0.5],0.30,0.45,3.0),'mid':super_case(hexfill[0.25],0.20,0.20,2.0),'best':super_case(max(sqfill[0.1],hexfill[0.1]),0.10,0.0,1.0)}
ratio={k:round(superunit[k]['fraction_of_container']/racks[k]['fraction_of_container'],2) for k in racks}
# ----------  wrap-around hop geometry ----------
PART=PANEL*U*0.8  # one 1U-equivalent part volume (m^3), held equal in both layouts
a=PART**(1/3)
NR=racks['mid']['racks']; NP=NR*42
def rack_hops(mode):
    hops=[];direct=0
    for i in range(NR):
        for u in range(42):
            z=(u+0.5)*U+0.05  # slot centre height above rack floor
            top=42*U+0.1
            if mode=='worst':   # single trunk enters at container end, overhead
                h=i*0.6+0.3+(top-z)+0.45; d=(i==0 and u==41)
            elif mode=='mid':   # overhead tray along row, drop at each rack top, then down
                h=0.3+(top-z)+0.45; d=(u==41)
            else:               # vertical bus in every rack rear
                h=0.45; d=True
            hops.append(h); direct+=d
    return {'avg_m':round(sum(hops)/len(hops),3),'max_m':round(max(hops),3),'direct_share':round(direct/len(hops),4),'parts':len(hops)}
def wrap_hops(rc,Lc,phi,stagger_channels):
    hops=[];placed=0;k=0;direct=0
    while placed<NP:
        k+=1; vol=math.pi*((rc+k*a)**2-(rc+(k-1)*a)**2)*Lc*phi; n=min(int(vol/PART),NP-placed)
        hops+=[(k-0.5)*a]*n; placed+=n
        if k==1 or (stagger_channels and k==2): direct+=n
    return {'avg_m':round(sum(hops)/len(hops),3),'max_m':round(max(hops),3),'rings':k,'direct_share':round(direct/len(hops),4),'parts':len(hops),
            'assumptions':{'cable_radius_m':rc,'wrapped_cable_length_m':Lc,'ring_fill':phi,'radial_channels_between_staggered_tiles':stagger_channels}}
hop={'racks':{m:rack_hops(m) for m in ('worst','mid','best')},
     'wrap':{'worst':wrap_hops(0.25,4.0,0.75,False),'mid':wrap_hops(0.10,8.0,0.9,False),'best':wrap_hops(0.05,10.0,1.0,True)}}
out={'row':'#265 HSUPUNIT1','public_tag':'sized from the shape via public math','shape_sweep_area_fraction':shape_sweep,'public_3d_ceilings':ceil3d,
     'container_40HC_internal_m':CONT,'racks_in_40HC':racks,'superunit_in_40HC':superunit,'superunit_over_racks_ratio':ratio,
     'part_volume_m3':round(PART,5),'part_cube_edge_m':round(a,3),'parts_compared':NP,'hop_geometry':hop,
     'not_measured':['real chamber/cell size','real channel fraction','real access/service allowance','real cable radius','real part sizes','coupling efficiency','energy-door mark (unchanged)']}
json.dump(out,open('/workspace/legal/09-new-ideas/fresh-sim-2026-11-16/work-step4b-2026-11-20/SUPERUNIT--2026-11-24.json','w'),indent=1)
print(json.dumps({k:out[k] for k in ('racks_in_40HC','superunit_in_40HC','superunit_over_racks_ratio','hop_geometry','public_3d_ceilings')},indent=1))
for k,v in shape_sweep.items: print(k); [print('  ',r) for r in v]

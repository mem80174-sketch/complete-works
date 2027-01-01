#!/usr/bin/env python3
# Batch 2 (B2) runs, Thu Dec 10, 2026 (America/Los_Angeles). Labels: PUBLIC (published relation or value), DERIVED (exact math from the words or PUBLIC), MODELED (numerical model, assumptions stated), ASSUMED (input chosen for the model, not measured).
import math, json, random
import numpy as np
OUT = {}
g = 9.80665
# ---------------- VESSEL: R1 hull sections at equal submerged area and equal waterline beam ----------------
def poly_props(pts):
    # pts: closed polygon (x,y) of submerged section, y up, waterline y=0. returns area, centroid y, wetted girth (non-waterline edges)
    A=0; cy=0; n=len(pts)
    for i in range(n):
        x1,y1=pts[i]; x2,y2=pts[(i+1)%n]
        c=x1*y2-x2*y1; A+=c; cy+=(y1+y2)*c
    A/=2; cy/=(6*A)
    gir=0
    for i in range(n):
        x1,y1=pts[i]; x2,y2=pts[(i+1)%n]
        if abs(y1)<1e-12 and abs(y2)<1e-12: continue
        gir+=math.hypot(x2-x1,y2-y1)
    return abs(A), cy, gir
def wagner_cp(beta_deg):
    # PUBLIC: Wagner (1932) wedge entry peak pressure coefficient, Cp = 1 + (pi^2/4) cot^2(beta)
    if beta_deg<=0: return float('inf')
    b=math.radians(beta_deg); return 1+(math.pi**2/4)/math.tan(b)**2
def scale_to(pts_fn, B=1.0, A=0.25):
    # find depth scale so area = A with waterline beam B
    lo,hi=1e-3,50
    for _ in range(80):
        m=(lo+hi)/2; a,_,_=poly_props(pts_fn(m))
        lo,hi=(m,hi) if a<A else (lo,m)
    return pts_fn((lo+hi)/2)
def V(beta):
    t=math.tan(math.radians(beta))*0.5
    return lambda s:[(-0.5,0),(0.5,0),(0.5,-s),(0,-s-t),(-0.5,-s)]
def BOX: return lambda s:[(-0.5,0),(0.5,0),(0.5,-s),(-0.5,-s)]
def W(beta,tunnel_rise_frac):
    # two V lobes with an inverted-V crotch between them; tunnel apex raised by tunnel_rise_frac of lobe depth
    t=math.tan(math.radians(beta))*0.25
    def f(s):
        apex=-s-t+(s+t)*tunnel_rise_frac
        return [(-0.5,0),(0.5,0),(0.5,-s),(0.25,-s-t),(0,apex),(-0.25,-s-t),(-0.5,-s)]
    return f
def Wcurved(beta,tunnel_rise_frac,k=6):
    # crotch replaced by a smooth arch (the curving / sloping option) made of k segments
    t=math.tan(math.radians(beta))*0.25
    def f(s):
        bot=-s-t; apex=bot+(s+t)*tunnel_rise_frac
        arch=[(0.25*math.cos(math.pi*j/k), bot+(apex-bot)*math.sin(math.pi*j/k)) for j in range(1,k)]
        return [(-0.5,0),(0.5,0),(0.5,-s),(0.25,bot)]+arch+[(-0.25,bot),(-0.5,-s)]
    return f
def Y(beta,fin_frac):
    t=math.tan(math.radians(beta))*0.5
    def f(s):
        return [(-0.5,0),(0.5,0),(0.5,-s),(0.02,-s-t),(0.02,-s-t-fin_frac*(s+t)),(-0.02,-s-t-fin_frac*(s+t)),(-0.02,-s-t),(-0.5,-s)]
    return f
def walnut(n):
    # lower half of a regular 2n-gon: n faces from waterline edge to waterline edge (the 2-9 sided angular face)
    def f(s):
        pts=[(0.5*math.cos(math.pi*k/n), -s*math.sin(math.pi*k/n)) for k in range(n+1)]
        return [(-0.5,0),(0.5,0)]+[p for p in pts if not (abs(p[1])<1e-12)][::-1][::-1] if False else [(0.5*math.cos(math.pi*k/n)*1.0, -s*math.sin(math.pi*k/n)) for k in range(n+1)]
    return f
def hexhalf(taper):
    # lower half of a hexagon (3 faces); taper narrows the bottom face (tapered hexagon option)
    def f(s):
        b=0.25*(1-taper); return [(-0.5,0),(0.5,0),(b,-s),(-b,-s)]
    return f
def keel_deadrise(pts):
    # deadrise of the faces that meet the lowest point (degrees from horizontal); 0 for a flat bottom face
    ymin=min(p[1] for p in pts); idx=[i for i,p in enumerate(pts) if abs(p[1]-ymin)<1e-9]
    if len(idx)>1:
        xs=[pts[i][0] for i in idx]
        if max(xs)-min(xs)>0.06: return 0.0
    i=idx[0]; n=len(pts); a=pts[(i-1)%n]; b=pts[(i+1)%n]; p=pts[i]
    d=[]
    for q in (a,b):
        dx=abs(q[0]-p[0]); dy=abs(q[1]-p[1]); d.append(math.degrees(math.atan2(dy,dx)) if dx>1e-12 else 90.0)
    return min(d)
sections={}
cases=[('flat box',BOX,None)]
for b in (10,20,30,40,50): cases.append((f'V deadrise {b} deg',V(b),None))
for r in (0.25,0.5,0.75): cases.append((f'W lobes 20 deg, crotch rise {r}',W(20,r),('crotch',r)))
for r in (0.25,0.5,0.75): cases.append((f'W lobes 20 deg, curved crotch rise {r}',Wcurved(20,r),('crotchc',r)))
for fr in (0.25,0.5): cases.append((f'Y: V 20 deg + fin {fr}',Y(20,fr),None))
for n in range(2,10): cases.append((f'walnut {n} faces',walnut(n),None))
for tp in (0.0,0.5): cases.append((f'hexagon lower half, taper {tp}',hexhalf(tp),None))
B=1.0; A=0.25
for name,fn,extra in cases:
    pts=scale_to(fn,B,A); a,cy,gir=poly_props(pts)
    draft=-min(p[1] for p in pts); KB=draft+cy; BM=B**3/(12*a)
    kd=keel_deadrise(pts)
    row=dict(area=round(a,6), draft=round(draft,4), wetted_girth=round(gir,4), girth_per_root_area=round(gir/math.sqrt(a),4), KB_above_keel=round(KB,4), BM=round(BM,4), KM_above_keel=round(KB+BM,4), KM_minus_draft=round(KB+BM-draft,4), keel_deadrise_deg=round(kd,3), wagner_cp_keel=(round(wagner_cp(kd),3) if kd>0 else 'flat face: Wagner wedge form not valid'))
    if extra and extra[0]=='crotch':
        t=math.tan(math.radians(20))*0.25; s=None
        # crotch roof slope: from lobe bottom (x=0.25) to apex (x=0)
        lob=[p for p in pts if abs(p[0]-0.25)<1e-9][0]; apex=[p for p in pts if abs(p[0])<1e-9][0]
        ang=math.degrees(math.atan2(apex[1]-lob[1],0.25)); row['crotch_roof_angle_deg']=round(ang,3); row['wagner_cp_crotch_roof']=round(wagner_cp(ang),3)
        row['crotch_apex_depth_below_wl']=round(-apex[1],4)
    if extra and extra[0]=='crotchc':
        apex=max([p for p in pts if abs(p[0])<0.249 and p[1]<0], key=lambda p:p[1])
        row['crotch_apex_depth_below_wl']=round(-apex[1],4); row['crotch_note']='arch: roof slope falls to 0 only at the apex point'
    sections[name]=row
OUT['R1_sections']=dict(label='DERIVED (exact polygon geometry) + PUBLIC (BM = I/V for a prismatic section; Wagner 1932 wedge Cp)', basis='equal submerged area 0.25 and equal waterline beam 1.0 (normalized); BM is equal for all at equal beam and area', rows=sections)
# ---------------- R2 depth shelter (the 200 m start, walked up) ----------------
rows=[]
for T in (6,8,10,12,14,16,18,20,22,25):
    Lw=g*T*T/(2*math.pi); k=2*math.pi/Lw
    r=dict(T_s=T, deep_wavelength_m=round(Lw,4))
    for z in (200,250,300,400,500):
        r[f'residual_at_{z}m']=float(f'{math.exp(-k*z):.6g}')
    r['depth_for_1pct_m']=round(math.log(100)/k,3); r['depth_for_0.1pct_m']=round(math.log(1000)/k,3)
    rows.append(r)
ts=[]
for a in (0.5,1.0,2.0):
    for h in (1000,2000,4000):
        ts.append(dict(open_ocean_amplitude_m=a, water_depth_m=h, depth_uniform_current_m_per_s=round(a*math.sqrt(g/h),6)))
p200=1025*g*200
OUT['R2_depth']=dict(label='PUBLIC linear wave theory (deep water: motion ~ exp(-kz), L = gT^2/2pi; shallow-water long-wave current u = a sqrt(g/h)); periods and tsunami amplitudes are ASSUMED walk inputs', his_start='200 m to the top of the vessel, deeper as size requires', wave_rows=rows, tsunami_rows=ts, gauge_pressure_at_200m_Pa=round(p200,3), note_density='1025 kg/m3 ASSUMED reference seawater')
# Draupner published height 25.6 m (PUBLIC). Residual height at depth for walked periods:
OUT['R2_depth']['draupner_height_m']=25.6
OUT['R2_depth']['draupner_residual_height_m_at_200m_by_T']={T: float(f'{25.6*math.exp(-(4*math.pi**2/(g*T*T))*200):.6g}') for T in (10,12,14,16,18,20)}
# ---------------- R3 free shell, inner hull tilt from support friction ----------------
rows=[]
for sup,mus in (('magnetic, no contact (eddy drag not modeled)',[0.0]),('rolling elements, spokes or sprockets',[0.001,0.0025,0.005]),('screws, reverse screws or grooves, sliding lubricated',[0.05,0.1,0.15])):
    for mu in mus:
        for ratio in (0.5,1,2,5):
            s=mu*ratio
            rows.append(dict(support=sup, mu_ASSUMED=mu, bearing_radius_over_inner_GM=ratio, inner_tilt_deg=(round(math.degrees(math.asin(s)),4) if s<1 else 'inner turns with the shell')))
OUT['R3_shell']=dict(label='DERIVED statics: friction torque mu*W*r balances pendulum moment W*GM*sin(tilt); mu values ASSUMED (order of rolling-element and lubricated sliding friction)', rows=rows)
# ---------------- R4 roll: dampers first, recapture, then gyro (the order), with gyro torque limit ----------------
def roll_run(F, zd, zg, tau_max, gate, z0=0.05, w=1.0, cycles=120, dt=0.01, harvest_eff=0.5):
    phi=0.0; v=0.0; t=0.0; amp=0.0; Ed=0.0; Eg=0.0; Ein=0.0
    N=int(cycles*2*math.pi/w/dt); start=int(N*0.6)
    for i in range(N):
        def acc(phi,v,t):
            td=-2*zd*v
            tg=0.0
            if zg>0 and abs(v)>gate:
                tg=-2*zg*v; tg=max(-tau_max,min(tau_max,tg))
            return F*math.cos(w*t)-2*z0*v-phi+td+tg, td, tg
        a1,td,tg=acc(phi,v,t)
        # RK2 midpoint
        pm=phi+v*dt/2; vm=v+a1*dt/2
        a2,td,tg=acc(pm,vm,t+dt/2)
        phi+=vm*dt; v+=a2*dt; t+=dt
        if i>start:
            amp=max(amp,abs(phi)); Ed+=-td*vm*dt; Eg+=-tg*vm*dt; Ein+=F*math.cos(w*(t-dt/2))*vm*dt
    return amp, Ed*harvest_eff/(t*(1-0.6)), Eg/(t*0.4), Ein/(t*0.4)
rows=[]
for F in (0.05,0.1,0.2,0.4):
    for name,zd,zg,tm,gate in (('none',0,0,0,0),('damper with recapture',0.05,0,0,0),('gyro only',0,0.15,0.04,0),('stack: damper first, gyro above a rate gate',0.05,0.15,0.04,0.3)):
        amp,ph,pg,pin=roll_run(F,zd,zg,tm,gate)
        rows.append(dict(forcing_ASSUMED=F, config=name, steady_roll_amplitude=round(amp,4), recaptured_power=round(ph,6), gyro_absorbed_power=round(pg,6)))
OUT['R4_roll']=dict(label='MODELED 1-DOF roll at resonance, nondimensional (natural frequency 1); hull damping ratio 0.05, damper 0.05, gyro 0.15, gyro torque limit 0.04, rate gate 0.3 and harvest efficiency 0.5 are ASSUMED', his_order='part vibrates, dampers take it first, the energy is reused if possible, then the gyro takes over with a controller', rows=rows)
# ---------------- R5 cells (shared walls per unit cell area at equal cell area) ----------------
sq=2.0; hx=3*math.sqrt(2/(3*math.sqrt(3))); tr=1.5*math.sqrt(4/math.sqrt(3))
OUT['R5_cells']=dict(label='DERIVED exact geometry; matches #382 RUNS', shared_wall_per_cell_area={'square':round(sq,6),'hexagon':round(hx,6),'triangle':round(tr,6)}, vs_square_pct={'hexagon':round((hx/sq-1)*100,4),'triangle':round((tr/sq-1)*100,4)}, single_breach_flood_share={str(n):round(1/n,6) for n in (6,12,24,48,96)})
# ---------------- R6 sea-salt routes ----------------
Fc=96485.33212
mg=2*Fc/24.305/3.6; al=3*Fc/26.9815/3.6
salt_per_m3=1025*0.035
dHf=28.158/58.443*1000
evap=2257.0*(1025-salt_per_m3)
cgfb=dict(Kingsbury_2015_round_trip='21.2 to 34.0 %', van_Egmond_2017_at_40C='about 42 %')
osm=2*(salt_per_m3/58.443*1000)*8.314462618*298.15
OUT['R6_salt']=dict(label='DERIVED from PUBLIC constants (Faraday constant, molar masses); PUBLIC NaCl fusion 28.158 kJ/mol at 800.7 C (CRC Handbook); water vaporization 2257 kJ/kg at 100 C; reference seawater 35 g/kg and 1025 kg/m3 ASSUMED; osmotic pressure by ideal van t Hoff (MODELED, NaCl-equivalent)',
  Mg_anode_mAh_per_g=round(mg,4), Al_anode_mAh_per_g=round(al,4), Mg_kWh_per_kg_at_V={v:round(mg*v/1000,4) for v in (1.0,1.3,1.6)}, cell_voltage_note='1.0, 1.3, 1.6 V are ASSUMED walk values',
  salt_kg_per_m3_seawater=round(salt_per_m3,4), NaCl_latent_kJ_per_kg=round(dHf,4), latent_MJ_per_m3_seawater_salt=round(salt_per_m3*dHf/1000,4), boil_off_MJ_per_m3=round(evap/1000,4), boil_to_store_ratio=round(evap/(salt_per_m3*dHf),4),
  ideal_osmotic_pressure_MPa=round(osm/1e6,4), ideal_mixing_kWh_per_m3_fresh=round(osm/3.6e6,4), concentration_battery_published=cgfb)
# ---------------- R7 wave counter: energy passing under a barrier of draft d (deep water) ----------------
rows=[]
for dl in (0.05,0.1,0.159,0.2,0.3,0.5):
    passing=math.exp(-4*math.pi*dl)
    rows.append(dict(draft_over_wavelength=dl, blocked_one_row=round(1-passing,6), blocked_two_rows_independent=round(1-passing**2,6), blocked_three_rows_independent=round(1-passing**3,6)))
OUT['R7_wave_counter']=dict(label='PUBLIC deep-water energy flux below depth d is exp(-2kd) of the total (Wiegel 1960 power-transmission idea); rows treated as independent (ASSUMED; reflections between rows not modeled)', rows=rows)
json.dump(OUT, open('/workspace/legal/09-new-ideas/batch2-B2-work/RUNS-VESSEL-GYRO.json','w'), indent=1)
print('ok')

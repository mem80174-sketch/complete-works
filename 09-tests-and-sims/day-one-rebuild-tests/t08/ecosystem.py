import json, math, csv, random
import numpy as np
from core import *
O={}
def save(): json.dump(O,open(HERE+'/raw/ecosystem.json','w'),indent=1)

# ---- cartridges
def leadin(profile, width, mu=0.2, k=2.0, pre=1.5, rest=59.0, mouth=72.0, L=18.0):
    xs=np.linspace(0,L,400); d0=(mouth-rest)/2
    if profile=='arc':
        R=(L*L+d0*d0)/(2*d0); off=R-np.sqrt(R*R-(L-xs)**2)
    elif profile=='straight': off=d0*(1-xs/L)
    else: off=np.where(xs<L/2, d0-(d0*0.7)*xs/(L/2), d0*0.3*(1-(xs-L/2)/(L/2)))
    need=(width-rest)/2
    comp=np.maximum(0,need-off)
    slope=np.abs(np.gradient(off,xs))
    N=pre+k*comp
    th=np.arctan(slope); phi=math.atan(mu)
    F=np.where(comp>0, 2*N*np.tan(th+phi), 0)
    return float(F.max())
C={'leadin':{f'{p}_{w}_{mu}':leadin(p,w,mu) for p in ('arc','straight','two_stage') for w in (60,68) for mu in (0.2,0.3)}}
C['leadin_soft']={str(k):leadin('arc',68,0.2,k=k) for k in (0.5,0.75,1.0,2.0)}
# strap: filed 0.1 mm graphite layers at 1500 W/mK, 40 mm wide, 20 mm long
def strap(n, t=0.1e-3, k=1500, w=0.04, L=0.02): return n*t*k*w/L
C['strap_W_per_K']={str(n):strap(n) for n in (1,2,4,8,16)}
def cart_T(P, area, h=10, path=0.0, amb=35.0, sink=25.0):
    UA=h*area; return (P+UA*amb+path*sink)/(UA+path)
# front spreader to room: 0.02 m2 of aluminum facet, natural convection, or tied to the fan stream
Gfs_nat=0.02*8; Gfs_fan=0.02*40
C['front_spreader_W_per_K']={'natural':Gfs_nat,'fan_stream':Gfs_fan,'filed_assumed':3.75}
bays={}
for nm,m,drop,amb in (('drop_in',0.08,0.07,32),('flat',0.08,0.0,33),('inverted',0.08,0.0,30),('vertical_deep',0.08,0.0,38),('tilted_1mm',0.08,0.0,37.9)):
    v=math.sqrt(2*9.81*drop) if drop else 0; area=0.068*0.088*2
    def path(g,n=8): return 1/(1/strap(n)+1/g+1/2.0)  # 2 W/K pad contact, assumed
    bays[nm]=dict(land_ms=v,land_mJ=0.5*m*v*v*1000,T_8W_bare=cart_T(8,area,amb=amb),T_8W_natural_spreader=cart_T(8,area,path=path(Gfs_nat),amb=amb),
                  T_8W_fan_spreader=cart_T(8,area,path=path(Gfs_fan),amb=amb),T_8W_filed_spreader=cart_T(8,area,path=path(3.75),amb=amb),
                  lift_N=m*9.81 if nm=='inverted' else 0)
C['bays']=bays
C['hook_self_lock_deg']={str(mu):math.degrees(math.atan(mu)) for mu in (0.1,0.15,0.2,0.3)}
C['drop_load_N']=0.08*math.sqrt(2*9.81*0.5)/0.002
C['clamp']={'XL':1.5+0.25*12,'universal':1.5+0.25*7}
# shapes: area per volume for same volume
vol=60*45*8
C['shapes']={'rect':2*(60*45+60*8+45*8),'circle_disc':2*math.pi*(vol/8/math.pi)+2*math.pi*math.sqrt(vol/8/math.pi)*8,
             'hex_disc':2*vol/8+2*S3*math.sqrt(vol/8/(S3/2))*8,'sphere':4*math.pi*((3*vol/(4*math.pi))**(1/3))**2,
             'cube':6*(vol**(1/3))**2}
# actuator eject
C['eject_J']=0.08*9.81*0.088+5*0.01
C['any_way_contacts']=4
O['cartridges']=C; save()

# ---- controllers
hands=[]
for f in ('ansur_m.csv','ansur_f.csv'):
    for r in csv.DictReader(open('/workspace/legal/private-concepts/grip-hybrid-sim-2026-12-12/'+f,encoding='latin1')):
        hands.append((float(r['handlength']),float(r['handbreadth']),float(r['handcircumference'])))
H=np.array(hands)
# optimal grip diameter ~ 19.7% of hand length (Kong and Lowe 2005)
opt=0.197*H[:,0]
def fit(sizes, tol=2.0):
    s=np.array(sizes); d=np.min(np.abs(opt[:,None]-s[None,:]),axis=1); return float((d<=tol).mean())
p5,p50,p95=np.percentile(opt,[5,50,95])
K={'grip_opt_mm':[float(p5),float(p50),float(p95)]}
K['fit']={'one_size':fit([p50]),'two_sizes':fit(np.percentile(opt,[25,75])),'three_clips':fit(np.percentile(opt,[17,50,83])),
          'three_click':fit([p50-2.5,p50,p50+2.5])}
# ring geometry
ring={}
for n in (4,6,8):
    r=23.75; chord=2*r*math.sin(math.pi/n)
    ring[str(n)]=dict(chord=chord,wedge_area=math.pi*(29.75**2-17.75**2)/n,travel_from_stick=r)
ring['standard_diamond']=dict(travel_from_stick=40.0)
K['ring']=ring
# seam on cardinals: share of stick-hold time near cardinals (assumed), clearance from stick cap
cap=9.2; tilt=math.radians(20); reach=13.72*math.sin(tilt)
K['stick_clearance_mm']=17.75-(reach+cap)
K['stick_clearance_if_cap_radius']= {str(c):17.75-(reach+c) for c in (5,7,9.2)}
# tiered stick: lever arm and force
K['tiered']={str(h):dict(force_ratio=13.72/h, travel_mm=h*math.sin(tilt)) for h in (6,10,13.72)}
# trigger stress
def trig(t,w=12,L=20,F=10): return 6*F*L/(w*t*t)
K['trigger_MPa']={str(t):trig(t) for t in (1.5,2,3,4)}
# finger force gradient (relative finger strength, Li et al. 1998: index 25, middle 33, ring 22, little 20 %)
K['finger_share']={'index':0.25,'middle':0.33,'ring':0.22,'little':0.20}
# durability: Tank vs Morph
K['tank_morph']={'morph_g':276,'tank_g':276-20,'seam_cycles_rated':20000,'years_at_4_per_day':20000/4/365}
# bridge bending
K['bridge_MPa_at_50N']=6*(50*0.1335/4)/(0.021*0.019**2)/1e6
# wrist: neutral forearm rotation
K['wrist']={str(c):dict(pronation_from_neutral=90-c) for c in (0,15,25,35,45)}
# holster torque
K['holster_Nm']={str(m):m*9.81*0.15 for m in (0.138,0.276,0.9)}
# charging
K['charge_eff']={'usb_c':0.95,'wireless_best':0.81,'wireless_worst':0.55}
O['controllers']=K; save()

# ---- handheld / companion
S={}
for nm,w,h in (('companion',270,190),('handheld',190,125)):
    A=2*w*h/1e6; strip=2*(w+h)/1000*0.01
    S[nm]=dict(passive_W_at_15K=A*8*15, strip_W=strip*8*15, battery_Wh=(w*h*0.4*6/1e3)*0.5)
S['handheld_kg']=0.9; S['steam_deck_kg']=0.64
O['screens']=S

# ---- network
def rtt_fiber(km,route=1.5): return 2*km*route/204.19
def rtt_sat(km,alt=550): return 2*(2*alt+km*(6371+alt)/6371)/299.79
N={}
for km in (30,300,1000,2000,4000,9000):
    N[str(km)]=dict(fiber_prop=rtt_fiber(km),sat_prop=rtt_sat(km),fiber_total=rtt_fiber(km)+10,sat_total=rtt_sat(km)+25)
N['breakeven_km']=bisect(lambda k:(rtt_sat(k)+25)-(rtt_fiber(k)+10),10,20000)
O['satlink']=N
# mesh percolation
rng=np.random.default_rng(1)
def giant(dens,R,L=2.0):
    n=rng.poisson(dens*L*L); P=rng.random((n,2))*L
    if n<2: return 0
    par=list(range(n))
    def f(a):
        while par[a]!=a: par[a]=par[par[a]]; a=par[a]
        return a
    cell={}
    for i,(x,y) in enumerate(P): cell.setdefault((int(x/R),int(y/R)),[]).append(i)
    for (cx,cy),ids in cell.items():
        nb=[j for dx in (-1,0,1) for dy in (-1,0,1) for j in cell.get((cx+dx,cy+dy),[])]
        for i in ids:
            for j in nb:
                if j>i and (P[i,0]-P[j,0])**2+(P[i,1]-P[j,1])**2<R*R: par[f(i)]=f(j)
    from collections import Counter
    return max(Counter(f(i) for i in range(n)).values())/n
M={}
for R in (0.06,0.3):
    for deg in (2,4,6,8):
        dens=deg/(math.pi*R*R); L=R*12
        M[f'{R}_{deg}']=dict(density=dens,giant=float(np.mean([giant(dens,R,L) for _ in range(4)])))
O['mesh']=M
# drone
def hover(m,D=0.127,n=4,FM=0.45):
    A=n*math.pi*(D/2)**2; T=m*9.81; return T**1.5/math.sqrt(2*RHO*A)/FM/0.8
D={}
for m,wh,dd in ((0.25,18.96,0.152),(0.5,38,0.2),(1.0,77,0.24)):
    P=hover(m,dd)+3
    D[str(m)]=dict(W=P,minutes=wh/P*60)
D['horizon_km']=4.12*(math.sqrt(120)+math.sqrt(2))
D['beam_W_needed']=D['0.25']['W']/0.5
O['drone']=D
# offline library
O['library']={'games_100GB_in_2TB':20,'games_in_4TB_cart':40,'load_100GB_s_at_5GBs':20,'download_100GB_min_100Mbps':100*8*1000/100/60}
# legacy
O['legacy']={'three_480p_streams_gbps':3*720*480*60*24/1e9}
# keyboard
O['keyboard']={'split_extra_radio_mW':10,'slope_deg_10mm_over_120':math.degrees(math.atan(10/120))}
save()
print(json.dumps(O)[:6000])

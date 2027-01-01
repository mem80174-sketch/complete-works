
import json, math
o={}
rho=1025; g=9.81; D=9.0; R=D/2; depth=50; p=rho*g*depth; pd=1.5*p
o['fehmarn_t_per_m3_concrete']=73000/27000
o['fehmarn_concrete_m3_per_m']=27000/217
o['fehmarn_envelope_m2']=42*9
o['fehmarn_concrete_share_of_envelope']=27000/(217*42*9)
steel_price=2477/0.907185; conc_price=180/0.764555
o['steel_usd_t']=steel_price; o['conc_usd_m3']=conc_price
E=205e9; nu=0.3; fy=355e6; Lf=1.0
def wt(t): return 2.42*E*(t/D)**2.5/((1-nu**2)**0.75*(Lf/D-0.45*(t/D)**0.5))
t=0.005
while wt(t)<pd or pd*R/t>fy: t+=0.0001
o['shell_mm']=t*1000
shell=math.pi*D*t*7850
# frames: Bryant general instability for 25 m bay
def bryant(hf,tf):
    be=1.56*math.sqrt(R*t)
    A1=be*t; A2=hf*tf
    yc=(A1*t/2+A2*(t+hf/2))/(A1+A2)
    I=be*t**3/12+A1*(t/2-yc)**2+tf*hf**3/12+A2*(t+hf/2-yc)**2
    best=1e30
    for n in range(2,12):
        x=math.pi*R/25
        pc=E*(t/R)*x**4/((n*n-1+x*x/2)*(n*n+x*x)**2)+(n*n-1)*E*I/(R**3*Lf)
        best=min(best,pc)
    return best
hf=0.1
while bryant(hf,hf/10)<pd: hf+=0.005
frame=math.pi*D*hf*(hf/10)*7850/Lf
o['frame_mm']=[hf*1000,hf*100]
# bulkheads every 25 m: flat plate sized for pd, clamped circular plate
tb=R*math.sqrt(0.75*pd/fy)
bulk=math.pi*R*R*tb*7850/25
o['bulkhead_mm']=tb*1000
# trim cells
Rc=R+t; Ro=Rc+0.8
ringA=math.pi*(Ro**2-Rc**2)
s=0.4; hexA=3*math.sqrt(3)/2*s*s
wall_per_area=3*s/hexA
cells=ringA*wall_per_area*0.006*7850 + math.pi*2*Ro*0.006*7850
o['steel_t_per_m']={'shell':shell/1000,'frames':frame/1000,'bulkheads':bulk/1000,'trim_cells':cells/1000}
st=(shell+frame+bulk+cells)/1000
o['steel_total_t_per_m']=st
o['filing_shell_plus_frames_t_per_m']=5.577
o['filing_dry_structure_t_per_m']=15.92
# road deck 7 m x 0.3 m concrete both sides
deck=7*0.3
Vout=math.pi*Rc**2
steel_vol=st/7.85
# cells flooded: only their steel displaces
disp=(Vout+cells/7850)*rho/1000
struct=st+deck*2.5
# ballast concrete outside, adds its own displacement
need=(disp/0.95-struct)/(2.4-rho/1000/0.95)
o['steel_side_ballast_m3_per_m']=need
o['trim_ring_m3_per_m']=ringA
cost_s=st*steel_price+(deck+need)*conc_price
o['steel_side_usd_per_m']=cost_s
# concrete baseline
tc=0.1
def conc_ok(tc):
    Ro2=R+tc; Ac=math.pi*(Ro2**2-R**2)
    stress=pd*Ro2/tc
    mass=Ac*2.5+deck*2.5
    dsp=math.pi*Ro2**2*rho/1000
    return stress<=15e6 and dsp/mass<=0.95, Ac, stress
while not conc_ok(tc)[0]: tc+=0.005
_,Ac,stress=conc_ok(tc)
o['concrete_wall_m']=tc; o['concrete_stress_MPa']=stress/1e6; o['concrete_m3_per_m']=Ac
cost_c=(Ac+deck)*conc_price+Ac*0.15*steel_price
o['concrete_side_usd_per_m']=cost_c
o['cost_ratio_steel_over_concrete']=cost_s/cost_c
# tethered version without ballast
cost_t=st*steel_price+deck*conc_price
o['tethered_steel_usd_per_m_excl_anchors']=cost_t
o['tethered_ratio']=cost_t/cost_c
o['uplift_t_per_m_no_ballast']=disp-struct
# moving a 100 m section
L=100; De=2*Ro
F=0.5*rho*1.0*De*L*1.0**2
o['cross_current_1ms_MN_100m']=F/1e6
Athr=8*math.pi*1.25**2
o['station_keeping_ideal_MW']=F**1.5/math.sqrt(2*rho*Athr)/1e6
o['station_keeping_MW_fom0.6']=o['station_keeping_ideal_MW']/0.6
# road width inside 9 m circle at deck 1.5 m below center
o['deck_chord_m']=2*math.sqrt(R**2-1.5**2)
print(json.dumps(o,indent=1))

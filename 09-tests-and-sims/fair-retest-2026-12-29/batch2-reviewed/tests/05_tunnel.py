import json, math
o={}
rho=1025; g=9.81; D=9.0; R=D/2; depth=50; p=rho*g*depth; pd=1.5*p
o['validation_fehmarn_t_per_m3']=73000/27000
steel_price=2477/0.907185; conc_price=180/0.764555
E=205e9; nu=0.3; fy=355e6; Lf=1.0
def wt(t): return 2.42*E*(t/D)**2.5/((1-nu**2)**0.75*(Lf/D-0.45*(t/D)**0.5))
t=0.005
while wt(t)<pd or pd*R/t>fy: t+=0.0001
o['shell_mm']=t*1000
shell=math.pi*D*t*7850
def bryant(hf,tf,bay):
    be=1.56*math.sqrt(R*t)
    A1=be*t; A2=hf*tf
    yc=(A1*t/2+A2*(t+hf/2))/(A1+A2)
    I=be*t**3/12+A1*(t/2-yc)**2+tf*hf**3/12+A2*(t+hf/2-yc)**2
    best=1e30
    for n in range(2,12):
        x=math.pi*R/bay
        pc=E*(t/R)*x**4/((n*n-1+x*x/2)*(n*n+x*x)**2)+(n*n-1)*E*I/(R**3*Lf)
        best=min(best,pc)
    return best
def frames(bay):
    hf=0.1
    while bryant(hf,hf/10,bay)<pd: hf+=0.005
    return hf, math.pi*D*hf*(hf/10)*7850/Lf
hf25,f25=frames(25); hf100,f100=frames(100)
o['frame_25m_bay_mm']=hf25*1000; o['frame_100m_bay_mm']=hf100*1000
o['frame_t_per_m_25_100']=[f25/1000,f100/1000]
frame=f100
# end bulkheads: two per 100 m. Stiffened flat bulkhead: plate spanning 1 m between stiffeners.
sp=1.0
tp=sp*math.sqrt(0.5*pd/fy)   # clamped strip, M=pL^2/12
# stiffeners spanning the diameter
Mst=pd*sp*D**2/8
Z=Mst/fy
# I-beam area ~ Z/(0.4*depth)
dep=1.0
Ast=Z/(0.4*dep)
bulk_one=(math.pi*R*R*tp + math.pi*R*R*Ast/sp)*7850
bulk=2*bulk_one/100
o['bulkhead_plate_mm']=tp*1000; o['bulkhead_each_t']=bulk_one/1000
# trim cells
Rc=R+t; Ro=Rc+0.8
ringA=math.pi*(Ro**2-Rc**2)
s=0.4; hexA=3*math.sqrt(3)/2*s*s
cells=ringA*(3*s/hexA)*0.006*7850 + math.pi*2*Ro*0.006*7850
st=(shell+frame+bulk+cells)/1000
o['steel_t_per_m']={'shell':shell/1000,'frames':frame/1000,'bulkheads':bulk/1000,'trim_cells':cells/1000,'total':st}
deck=7*0.3
disp=(math.pi*Rc**2+cells/7850)*rho/1000
struct=st+deck*2.5
o['uplift_t_per_m']=disp-struct
# floor space under deck 1.5 m below center
y=1.8
seg=R*R*math.acos(y/R)-y*math.sqrt(R*R-y*y)
o['floor_space_m3_per_m']=seg
o['ring_m3_per_m']=ringA
def ballast(dens,bwr):
    # internal floor ballast displaces nothing extra; external ring ballast does
    need_w=disp/bwr-struct
    fl=min(seg, need_w/dens)
    rem=need_w-fl*dens
    ext=rem/(dens-rho/1000/bwr) if rem>0 else 0
    return fl,ext
for name,dens in [('heavy',3.5),('shot',4.5),('plain',2.4)]:
    for bwr in (0.95,1.0,1.1):
        fl,ext=ballast(dens,bwr)
        free=ringA-ext
        # refloat: blow remaining cells
        W=struct+(fl+ext)*dens
        B=disp+ext*rho/1000
        Bb=B+max(free,0)*rho/1000
        o[f'{name}_bwr{bwr}']=dict(floor=round(fl,2),ring=round(ext,2),ring_share=round(ext/ringA,3),free_ring=round(free,2),blown_net_uplift_t_per_m=round(Bb-W,2))
# heavy concrete price: magnetite aggregate. 65% Fe index $122/t. ~2.6 t magnetite per m3. Sensitivity 1.5x to 3x plain.
for mult in (1.5,2.0,3.0):
    fl,ext=ballast(3.5,0.95)
    c=st*steel_price+deck*conc_price+(fl+ext)*conc_price*mult
    o[f'steel_side_usd_m_heavy{mult}']=c
# baseline concrete tube: wall matching Fehmarnbelt concrete share of envelope (33%), checked for strength
tc=1.0
while pd*(R+tc)/tc>15e6: tc+=0.01
Ac=math.pi*((R+tc)**2-R**2)
o['concrete_wall_m']=tc; o['concrete_m3_per_m']=Ac
dsp=math.pi*(R+tc)**2*rho/1000
mass=(Ac+deck)*2.5
need=dsp/0.95-mass
flb=min(seg,need/2.4); rem=need-flb*2.4
extb=rem/(2.4-rho/1000/0.95) if rem>0 else 0
o['concrete_ballast_m3']=[flb,extb]
cost_c=(Ac+deck+flb+extb)*conc_price+Ac*0.15*steel_price
o['concrete_side_usd_m']=cost_c
for mult in (1.5,2.0,3.0):
    o[f'ratio_heavy{mult}']=o[f'steel_side_usd_m_heavy{mult}']/cost_c
# tethered steel at BWR 1.1
fl,ext=ballast(3.5,1.1)
ct=st*steel_price+deck*conc_price+(fl+ext)*conc_price*2
o['tethered_usd_m_excl_anchors']=ct; o['tethered_ratio']=ct/cost_c
# transit
o['transit_MW_1ms']=0.035
# baseline concrete element could also be refloated if its ballast is removable water ballast
o['concrete_element_net_uplift_without_ballast']=dsp-mass
for tw in (0.6,0.8,1.2,1.5):
    A2=math.pi*((R+tw)**2-R**2)
    d2=math.pi*(R+tw)**2*rho/1000
    m2=(A2+deck)*2.5
    nd=max(0,d2/0.95-m2)/2.4
    c2=(A2+deck+nd)*conc_price+A2*0.15*steel_price
    o[f'ratio_vs_concrete_wall_{tw}']=o['steel_side_usd_m_heavy2.0']/c2
# plain concrete ballast on the steel side
fl,ext=ballast(2.4,0.95)
cp=st*steel_price+(deck+fl+ext)*conc_price
o['steel_side_plain_ballast_usd_m']=cp; o['ratio_plain_ballast']=cp/cost_c
# without trim cells (C0 stage)
c0=(st-cells/1000)*steel_price+(deck+fl+ext)*conc_price
o['C0_no_cells_ratio']=c0/cost_c
print(json.dumps(o,indent=1))

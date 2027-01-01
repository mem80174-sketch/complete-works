import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','common'))
from model import *
res={}
# Shapes: fill a rectangular container with cells of equal area
def fill(shape,W,H,a):
    """Count equal-area cells of a shape inside a W x H rectangle."""
    if shape=='square':
        s=math.sqrt(a); return int(W//s)*int(H//s)
    if shape=='rect2':
        s=math.sqrt(a/2); return max(int(W//s)*int(H//(2*s)),int(W//(2*s))*int(H//s))
    if shape=='hex':
        r=math.sqrt(2*a/(3*math.sqrt(3)))  # side
        w=math.sqrt(3)*r; h=1.5*r; n=0; row=0; y=0
        while y+2*r<=H:
            off=0 if row%2==0 else w/2
            n+=max(int((W-off)//w),0); y+=h; row+=1
        return n
    if shape=='circle':
        r=math.sqrt(a/math.pi); n=0; row=0; y=0
        while y+2*r<=H:
            off=0 if row%2==0 else r
            n+=max(int((W-off)//(2*r)),0); y+=math.sqrt(3)*r; row+=1
        return n
    if shape=='triangle':
        s=math.sqrt(4*a/math.sqrt(3)); h=s*math.sqrt(3)/2
        return int((2*W/s)-1)*int(H//h)
shapes=['square','rect2','hex','circle','triangle']
res['shapes']={}
for (W,H) in ((12.0,2.35),(20,20),(3,3)):
    a=0.6*1.068
    res['shapes'][f'{W}x{H}']={s:fill(s,W,H,a)/ (W*H/a) for s in shapes}
# best-fit rectangle sized to the space
res['best_fit_rect']={f'{W}x{H}':1.0 for (W,H) in ((12.0,2.35),(20,20),(3,3))}
# wall material per unit area
res['perimeter_per_area']={'square':4.0,'rect2':2*(1+2)/math.sqrt(2),'hex':6/math.sqrt(3*math.sqrt(3)/2),'circle':2*math.sqrt(math.pi),'triangle':3/math.sqrt(math.sqrt(3)/4)}
# rectangular boards inside shaped cells
def board_fit(shape):
    if shape in ('square','rect2'): return 1.0
    if shape=='hex': return (math.sqrt(3)*1.0)/(3*math.sqrt(3)/2)  # inscribed rectangle
    if shape=='circle': return 2/math.pi
    if shape=='triangle': return 0.5
res['board_fit']={s:board_fit(s) for s in shapes}

# Container as rack: 40 ft container
C=(12.03,2.35,2.39); cv=np.prod(C)
rk=I('rack','dims_m'); rv=np.prod(rk); kW=I('rack','power_kW')
# standard: racks in one row with an aisle
nstd=int(C[0]//rk[1]); fit=min(1,C[2]/rk[2]); std_kW=nstd*kW*fit
# usable tray volume inside a rack: 19 inch x 0.9 m x 44U
tray=0.48*0.9*44*0.0445
dens=kW/tray
res['container']=dict(volume_m3=cv,standard_racks=nstd,standard_kW=std_kW,standard_kW_m3=std_kW/cv,tray_kW_m3=dens)
for svc in (0.0,0.2,0.3,0.4):
    for util in (0.1,0.2):
        v=cv*(1-svc-util); res['container'][f'packed_svc{svc}_util{util}']=dict(kW=v*dens,ratio=v*dens/std_kW)
# fair baseline: two rows of racks serviced from outside doors in the container walls
res['container']['two_rows_outside_service']=dict(kW=2*std_kW,ratio=2.0)
res['container']['breakeven_free_fraction']=1-std_kW/(cv*dens)
# Room as rack: 30 x 20 x 6 m hall
R=(30,20,6); rvol=np.prod(R)
# standard rows: rack depth 1.07 + aisle 1.2 per row
pitch=rk[0]+1.2; rows=int(R[1]//pitch); per=int(R[0]//rk[1]); nr=rows*per
res['room']=dict(volume_m3=rvol,standard_racks=nr,standard_MW=nr*kW/1000)
for svc in (0.3,0.4,0.5):
    res['room'][f'packed_svc{svc}']=dict(MW=rvol*(1-svc-0.15)*dens/1000,ratio=rvol*(1-svc-0.15)*dens/(nr*kW))
res['room']['stacked_two_high_racks']=dict(MW=2*nr*kW/1000,ratio=2.0)
res['room']['floor_kg_m2_packed_svc0.4']=I('rack','mass_kg')/tray*(R[2]*(1-0.4-0.15))
# floor loading
res['room']['floor_kg_m2_standard']=I('rack','mass_kg')/(rk[0]*rk[1])

# Submerged housings
oil=OIL()
def housing(fluid,v,wall=1e-3,kw=200,P=1000,A=0.01,D=0.005):
    h,dp,Re=channel_h(**fluid,v=v,D=D,L=0.1)
    return dict(h=h,R_conv=1/(h*A),R_wall=wall/(kw*A),dp=dp)
res['housing']={f'oil_{v}':housing(oil,v) for v in (0.1,0.5,1.0,2.0)}
res['housing']['water_0.5']=housing(WATER,0.5)
res['housing']['bare_oil_0.5']=housing(oil,0.5,wall=0)
cp=I('thermal','coldplate_KW')
res['coldplate_KW']=cp
# area needed to match cold plate
h=res['housing']['oil_0.5']['h']; res['housing_area_to_match_m2']=1/(h*cp)
# break-even fluid conductivity
def hfor(k): return channel_h(k=k,rho=oil['rho'],cp=oil['cp'],nu=oil['nu'],v=0.5,D=0.005,L=0.1)[0]
res['breakeven_fluid_k']=bisect(lambda k: 1/(hfor(k)*0.01)-cp,0.01,1000)
# liquid metal
lm=dict(k=16.5,rho=6440,cp=296,nu=3.7e-7)
Re=0.5*0.005/lm['nu']; Pe=Re*lm['nu']*lm['rho']*lm['cp']/lm['k']; hlm=(5+0.025*Pe**0.8)*lm['k']/0.005
res['housing']['liquid_metal_0.5']=dict(h=hlm,R_conv=1/(hlm*0.01),R_wall=1e-3/(200*0.01),dp=housing(lm,0.5)['dp'])
# signal through medium: capacitive coupling between strips
def cap(eps,A=1e-4,d=1e-3): return 8.854e-12*eps*A/d
res['strips']=dict(C_pF=cap(I('thermal','oil_eps'))*1e12,Z_ohm_1GHz=1/(2*math.pi*1e9*cap(I('thermal','oil_eps'))))
# conductive medium leakage
res['conductive_medium_note']='A medium conductive enough to carry signals also shorts exposed power pins, so housings must be insulated.'

# Flood empty seal: drain time
def drain(vol,D=0.025,H=1.0):
    A=math.pi*D**2/4; return vol/(0.6*A*math.sqrt(2*9.81*H/2))
res['drain_s']={v:drain(v) for v in (0.001,0.01,0.1,0.75)}

# Gravity circulation (thermosyphon)
def plate_dp(Q,m):
    # cold plates: 10 kPa at the flow that gives a 10 K rise
    m0=Q/(4180*10); return 1e4*(m/m0)**1.8
def thermo(Q,H,D,Lloop,fluid=WATER,beta=3.5e-4,plates=True):
    A=math.pi*D**2/4
    def bal(m):
        dT=Q/(m*fluid['cp']); drive=fluid['rho']*beta*dT*9.81*H
        _,dp,_=channel_h(**fluid,v=m/fluid['rho']/A,D=D,L=Lloop); return drive-dp-(plate_dp(Q,m) if plates else 0)
    m=bisect(bal,1e-4,100); return m,Q/(m*fluid['cp'])
res['thermosyphon']={}
for Q in (1000,10000,132000):
    for D in (0.02,0.05,0.1):
        m,dT=thermo(Q,2.0,D,6.0); m2,dT2=thermo(Q,2.0,D,6.0,plates=False); res['thermosyphon'][f'{Q}W_{D}m']=dict(flow=m,dT=dT,dT_no_plates=dT2)
res['thermosyphon_drive_Pa_at_10K']=994*3.5e-4*10*9.81*2.0
res['pumped_loop_W']=1e4*(132000/41800)/994/0.5
# inline turbine on thermosyphon
def turbine(Q,H,D,Lloop,frac):
    A=math.pi*D**2/4
    def bal(m):
        dT=Q/(m*WATER['cp']); drive=WATER['rho']*3.5e-4*dT*9.81*H
        _,dp,_=channel_h(**WATER,v=m/WATER['rho']/A,D=D,L=Lloop); return drive*(1-frac)-dp-plate_dp(Q,m)
    m=bisect(bal,1e-5,100); dT=Q/(m*WATER['cp']); drive=WATER['rho']*3.5e-4*dT*9.81*H
    return dict(turbine_W=0.7*frac*drive*m/WATER['rho'],dT=dT)
res['turbine']={f:turbine(132000,2.0,0.1,6.0,f) for f in (0.1,0.3,0.5)}
# refillable pump: lifting water costs at least what it returns
res['refill']=dict(J_per_L_per_m=9.81,returned_J=0.7*9.81,pump_J=9.81/0.6)
# immersion baseline density
td=I('thermal','tank_dims_m'); res['immersion_kW_m3']=I('thermal','tank_kW')/np.prod(td)
res['rack_kW_m3']=kW/rv
res['immersion_overhead']=I('thermal','tank_cdu_kW')/I('thermal','tank_kW')
# modes
res['modes']={'compute':dict(kW_per_U=kW/44),'storage':dict(kW_per_U=1.0),'mixed':dict(kW_per_U=(kW/44+1.0)/2)}
save('007',res)

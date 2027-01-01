from model import *
R={}
rk=I('rack_m'); kW=I('rack_kW'); rv=float(np.prod(rk))
tray=0.48*0.9*44*0.0445
dens=kW/tray; kgm3=I('rack_kg')/rv
# ---- shapes ----
def cell_fill(shape,W,Hh,a):
    if shape=='square': s=math.sqrt(a); return int(W//s)*int(Hh//s)*a/(W*Hh)
    if shape=='fit_rect': return 1.0
    if shape=='hex':
        r=math.sqrt(2*a/(3*math.sqrt(3))); w=math.sqrt(3)*r; n=0; row=0; y=0
        while y+2*r<=Hh: n+=max(int((W-(w/2 if row%2 else 0))//w),0); y+=1.5*r; row+=1
        return n*a/(W*Hh)
    if shape=='circle':
        r=math.sqrt(a/math.pi); n=0; row=0; y=0
        while y+2*r<=Hh: n+=max(int((W-(r if row%2 else 0))//(2*r)),0); y+=math.sqrt(3)*r; row+=1
        return n*a/(W*Hh)
    if shape=='triangle':
        s=math.sqrt(4*a/math.sqrt(3)); h=s*math.sqrt(3)/2; return max(int(2*W/s)-1,0)*int(Hh//h)*a/(W*Hh)
a=rk[0]*rk[1]
R['shapes']={f'{W}x{Hh}':{s:cell_fill(s,W,Hh,a) for s in ('square','fit_rect','hex','circle','triangle')} for W,Hh in ((12.03,2.35),(20,20),(6,4))}
R['wall_per_area']={'square':4.0,'rect_rack':2*(rk[0]+rk[1])/math.sqrt(a),'hex':6/math.sqrt(3*math.sqrt(3)/2),'circle':2*math.sqrt(math.pi),'triangle':3/math.sqrt(math.sqrt(3)/4)}
# non-uniform sizes: mixed components packed into equal cells vs cells sized to each part
r=np.random.default_rng(2); parts=r.lognormal(0,0.6,400)
def binned(k):
    edges=np.quantile(parts,np.linspace(0,1,k+1))[1:]; idx=np.searchsorted(edges,parts); return float(parts.sum()/edges[idx].sum())
def shelf(items,W):
    # 2D shelf packing of square parts into a strip of width W
    s=sorted(np.sqrt(items),reverse=True); y=0; x=0; rowh=0
    for w in s:
        if x+w>W: y+=rowh; x=0; rowh=0
        x+=w; rowh=max(rowh,w)
    return float(np.sum(items)/(W*(y+rowh)))
R['nonuniform']={'one_size':binned(1),'three_sizes':binned(3),'shared_board':shelf(parts,4*math.sqrt(parts.max())),'sized_to_part':float(1/1.1)}
# mixed-size spheres: small spheres in the gaps of large ones
R['spheres']=dict(equal=math.pi/(3*math.sqrt(2)),binary=math.pi/(3*math.sqrt(2))+(1-math.pi/(3*math.sqrt(2)))*0.5)
# surface per volume for cooling
V=0.001
R['surface_m2']={'sphere':4*math.pi*(3*V/(4*math.pi))**(2/3),'cube':6*V**(2/3),'slab_4to1':(2*16+4*4)*(V/16)**(2/3)}
save('007',R)

# ---- container as rack ----
C=I('cont_m'); cv=float(np.prod(C))
# commercial baseline includes its own power and cooling gear
base_kW=I('cont_base_kW')
# fair geometric baseline: racks filling the container with outside service doors
n_row=int(C[0]//rk[0]); rows=int(C[1]//rk[1])
geo_base=n_row*rows*kW
def packed(svc,util,d=dens):
    v=cv*(1-svc-util); p=v*d; mass=p/kW*I('rack_kg')*0.8
    lim=min(p,I('cont_payload_kg')/mass*p)
    return dict(kW=p,kW_weight_limited=lim,mass_t=mass/1000)
R['container']=dict(volume=cv,commercial_kW=base_kW,geometric_racks=n_row*rows,geometric_kW=geo_base,
  geometric_mass_t=n_row*rows*I('rack_kg')/1000,
  packed={f'{s}_{u}':packed(s,u) for s in (0.2,0.3,0.4) for u in (0.2,0.3)})
# disaggregated components: remove tray chassis air. Sweep component density gain.
R['container']['disagg']={g:packed(0.3,0.3,dens*g) for g in (1.0,1.25,1.5,2.0)}
# weight-limited ceiling independent of packing
R['container']['weight_ceiling_kW']=I('cont_payload_kg')/I('rack_kg')*kW
R['container']['weight_ceiling_light']={f:I('cont_payload_kg')/(I('rack_kg')*f)*kW for f in (0.6,0.8,1.0)}
# cooling plant outside: dry cooler area
R['container']['drycooler_m2_per_MW']=1000/10
# wall feed
P=kW*1e3
# each wall feed still needs a stub from the wall bus
stub=lambda k:k*2*CU*0.15/(I('bus_mm2')*1e-6/k)*(P/I('bus_V')/k)**2
R['wallfeed']=dict(end=bus(P,[(0,1)]),both=bus(P,[(0,0.5),(2,0.5)])+stub(2),wall=bus(P,[((i+0.5)/6*2,1/6) for i in range(6)])+stub(6))
save('007',R)

# ---- room as rack: standard warehouse ----
floor=11186.0; clear=10.06
pitch=rk[1]+1.2/2
nstd=int(floor/(rk[0]*pitch))
def room(levels,keep,d=1.0):
    n=floor*keep/(rk[0]*rk[1])*levels*d
    load_=levels*keep*I('rack_kg')/(rk[0]*rk[1])*d
    return dict(units=n,MW=n*kW/1000,kg_m2=load_)
R['room']=dict(standard_units=nstd,standard_MW=nstd*kW/1000,standard_kg_m2=I('rack_kg')/(rk[0]*pitch),
  mezzanine_2=dict(units=2*nstd,MW=2*nstd*kW/1000,kg_m2=2*I('rack_kg')/(rk[0]*pitch)),
  packed={f'L{l}_k{k}':room(l,k) for l in (1,2,3,4) for k in (0.7,0.85)})
R['room']['floor_limited_units']={fl:fl*floor/I('rack_kg') for fl in (1000,1500,2500)}
# site power: a 100 MW campus
R['room']['units_at_100MW']=100000/kW
save('007',R)

# ---- submerged housings ----
def fins(fl,v,side=0.08,gap=1e-3,fin_h=0.008,t=0.5e-3,kf=390,wall=0.5e-3,kw=390,tim=0.004):
    L=side; base=side*side; n=int(side/(gap+t)); D=2*gap*fin_h/(gap+fin_h)
    h,dp,Re=channel(fl,v,D,L)
    m=math.sqrt(2*h/(kf*t)); eta=math.tanh(m*fin_h)/(m*fin_h)
    A=base+n*2*fin_h*L*eta
    flow=n*gap*fin_h*v
    Rcal=0.5/(flow*fl['rho']*fl['cp'])
    return dict(h=h,R=1/(h*A)+wall/(kw*base)+tim+Rcal,pump_W=dp*flow/0.5,flow_Lmin=flow*6e4,Re=Re)
def bare(fl,v,A=0.0064,wall=0.5e-3,kw=390):
    h,dp,Re=channel(fl,v,0.005,0.08); return dict(h=h,R=1/(h*A)+wall/(kw*A)+0.004)
R['housing']={}
for nm,fl in (('oil',OIL),('water',WATER),('liquid_metal',LM),('air',AIR)):
    R['housing'][nm]=dict(bare=bare(fl,0.5),fins={v:fins(fl,v) for v in (0.1,0.3,0.6,1.0)})
cp=I('coldplate_KW')
# same fin model applied to a cold plate, for a like-for-like check
R['coldplate_model']=fins(WATER,0.3,gap=0.5e-3,fin_h=0.004,t=0.5e-3,wall=0)
R['boiling']={hb:1/(hb*0.0064*3)+0.004 for hb in (5000,10000,20000)}
R['gel']={k:2e-3/(k*0.0064)+0.004 for k in (0.5,2,5,10)}
ref=R['coldplate_model']['R']
def Rf(k): return fins(dict(OIL,k=k),0.6)['R']
R['breakeven_k_fins']=bisect(lambda k:Rf(k)-ref,0.05,50)
R['wall']={kw:fins(WATER,0.6,kw=kw)['R'] for kw in (1,20,200,390,1300)}
def sustained(Rth,P=I('gpu_W')):
    T=I('inlet_C')+P*Rth; return dict(T=T,leak_rel=math.exp((min(T,110)-60)/50))
R['speedup']={'coldplate':sustained(ref),'water_fins':sustained(R['housing']['water']['fins'][0.6]['R']),'oil_fins':sustained(R['housing']['oil']['fins'][0.6]['R'])}
save('007',R)

# ---- data strips ----
def strip_cap(eps,A=1e-4,d=1e-3): return 8.854e-12*eps*A/d
Cc=strip_cap(I('oil_eps'))
# capacitive link: high-pass corner with 50 ohm receiver
R['strips']=dict(C_pF=Cc*1e12,corner_GHz=1/(2*math.pi*50*Cc)/1e9,
  by_gap={d:strip_cap(I('oil_eps'),d=d)*1e12 for d in (0.1e-3,0.5e-3,1e-3,5e-3)})
# conductive medium: attenuation length
def skin(sigma,f=1e9): return 1/math.sqrt(math.pi*f*4e-7*math.pi*sigma)
R['conductive']={s:dict(skin_mm=skin(s)*1e3) for s in (0.01,1,5,1e6)}
# optical through the fluid
R['optical_fluid']={a:a*0.1 for a in (0.01,0.1,1.0)}
# contact strips touching neighbors
R['contact_strip']=dict(pJb=link_pJb(0.02))

# ---- flood, empty, seal ----
def drain(vol,D=0.025,Hh=1.0,fl=WATER):
    A=math.pi*D**2/4; v=0.6*math.sqrt(2*9.81*Hh/2)
    if fl is OIL: v*=0.8
    return vol/(A*v)
R['drain_s']={v:drain(v) for v in (0.001,0.01,0.1,1.0)}
# service: draining one compartment vs a whole tank
R['service']=dict(compartment_s=drain(0.01),tank_s=drain(0.75,0.05))
# leak containment: sealed compartments limit the fluid lost
R['leak']={n:1/n for n in (1,4,16)}

# ---- gravity circulation ----
def thermo1(Q,Hh,D,Lloop,fl=WATER,beta=3.5e-4,plate_kPa=0.0):
    A=math.pi*D**2/4; m0=Q/(fl['cp']*10)
    def bal(m):
        dT=Q/(m*fl['cp']); drive=fl['rho']*beta*dT*9.81*Hh
        _,dp,_=channel(fl,m/fl['rho']/A,D,Lloop); return drive-dp-plate_kPa*1e3*(m/m0)**1.8
    m=bisect(bal,1e-4,200); return dict(flow=m,dT=Q/(m*fl['cp']))
R['thermo1']={f'{Q}_{D}_{p}':thermo1(Q,2.0,D,6.0,plate_kPa=p) for Q in (10000,132000) for D in (0.05,0.1,0.2) for p in (0,1,10)}
# two-phase loop thermosyphon with R134a-class fluid at 40 C
TP=dict(rl=1147,rv=50,hfg=163e3,nul=1.4e-7,nuv=2.5e-7)
def thermo2(Q,Hh=1.0,D=0.05,Lloop=4.0,x=0.3,K=20,evap=2000):
    m=Q/(TP['hfg']*x); A=math.pi*D**2/4
    drive=(TP['rl']-TP['rv'])*9.81*Hh
    # vapor riser and liquid return
    vv=m*x/TP['rv']/A; vl=m/TP['rl']/A
    def fr(v,nu):
        Re=v*D/nu; return 64/Re if Re<2300 else (0.79*math.log(Re)-1.64)**-2
    dp=fr(vv,TP['nuv'])*Lloop/2/D*0.5*TP['rv']*vv**2+fr(vl,TP['nul'])*Lloop/2/D*0.5*TP['rl']*vl**2+K*0.5*TP['rl']*vl**2+evap
    return dict(flow=m,drive=drive,dp=dp,ok=drive>dp,vapor_ms=vv)
R['thermo2']={f'{Q}_{D}':thermo2(Q,D=D) for Q in (10000,132000) for D in (0.05,0.1,0.15)}
# pumped baseline
flow=132000/(4180*10)/994
R['pumped_W']={kpa:kpa*1e3*flow/0.5 for kpa in (10,50,100)}
# inline turbine
def turbine2(Q=132000,frac=0.3):
    t=thermo2(Q,D=0.1); vol=t['flow']/TP['rl']
    return dict(W=0.7*frac*t['drive']*vol,carnot_W=Q*(1-293/328))
R['turbine2']=turbine2()
t1=thermo1(132000,2.0,0.2,6.0)
R['turbine1_W']=0.7*0.3*994*3.5e-4*t1['dT']*9.81*2.0*t1['flow']/994
# refillable pump: an elevated tank refilled now and then
R['refill']=dict(J_per_L_m=9.81,returned=0.7*9.81,pump_cost=9.81/0.6,
  tank_m3_for_1h=flow*3600, head_needed_m=10e3/(994*9.81))
# open aqueduct channel
def aqueduct(Q_m3s,w=0.3,slope=0.002,n=0.012):
    def f(d):
        A=w*d; Rh=A/(w+2*d); return A/n*Rh**(2/3)*math.sqrt(slope)-Q_m3s
    return bisect(f,1e-3,2)
R['aqueduct_depth_m']=aqueduct(flow)
# heat reuse
R['reuse']=dict(teg_W=132000*teg(328,293),heat_kW=132)
# tile channels
R['tiles']={g:channel(WATER,0.3,g,0.2)[0] for g in (1e-3,2e-3,5e-3)}
save('007',R)

# ---- storage, compute, mixed ----
dvol=float(np.prod(I('drive_mm')))*1e-9
std_store_drives=I('drives_per_U')*44
store_kW_per_rack=I('server_4U_W')*11/1000
def mode(frac_store,pack=1.0,svc=0.3,util=0.3):
    v=cv*(1-svc-util)
    comp=v*(1-frac_store)*dens*pack
    # storage at the same drive density as the standard chassis times pack
    dpm3=std_store_drives/tray*pack
    drives=v*frac_store*dpm3
    skw=drives/std_store_drives*store_kW_per_rack
    return dict(compute_kW=comp,PB=drives*I('drive_TB')/1000,total_kW=comp+skw)
# storage racks weigh about the same per volume; limit both by payload
kg_per_drive=I('rack_kg')/std_store_drives
max_drives=I('cont_payload_kg')/kg_per_drive
def lim(md):
    d=md['PB']*1000/I('drive_TB'); mass=d*kg_per_drive+md['compute_kW']/kW*I('rack_kg')
    f=min(1,I('cont_payload_kg')/mass); return {k:v*f for k,v in md.items()}
std_store=min(n_row*rows*std_store_drives,max_drives)
R['modes']=dict(standard_storage_PB=std_store*I('drive_TB')/1000,standard_storage_kW=std_store/std_store_drives*store_kW_per_rack,
  standard_compute_kW=base_kW,weight_limited_compute_kW=R['container']['weight_ceiling_kW'],
  storage=lim(mode(1.0)),compute=lim(mode(0.0)),mixed=lim(mode(0.5)),
  storage_unweighted=mode(1.0),storage_dense=mode(1.0,pack=1.5))
R['modes']['drive_fill_standard']=std_store_drives*dvol/tray
save('007',R)
print(R['nonuniform']); print({k:{v:round(x['R'],4) for v,x in h['fins'].items()} for k,h in R['housing'].items()}); print({k:round(v['dT'],1) for k,v in R['thermo1'].items()}); print(R['container']['disagg'])

import math, numpy as np
from common import I, save, bisect
O={}
RHO,CP,MU,KA,PR=1.18,1007.0,1.85e-5,0.0262,0.71
Ta=I['ambient_C']
def dims(inch):
    d=inch*0.0254; w=d*16/math.hypot(16,9); h=w*9/16; return w,h,w*h
def panel_W(inch,nits=None,eff=None):
    _,_,A=dims(inch); return math.pi*(nits or I['avg_nits'])*A/(eff or I['panel_lm_per_W'])+5
def h_nat(L,dT):
    dT=max(dT,0.1); nu=MU/RHO; Ra=9.81/300*dT*L**3/(nu*nu)*PR
    Nu=(0.825+0.387*Ra**(1/6)/(1+(0.492/PR)**(9/16))**(8/27))**2
    return Nu*KA/L
def h_rad(T=40,e=0.85): return 4*e*5.67e-8*(273+T)**3
def outer(A,L,P,faces=1):
    def f(dT): return (h_nat(L,dT)+h_rad(Ta+dT))*A*faces*dT-P
    return Ta+bisect(f,0.01,500)

def chimney(inch,gap_mm,P,holes=0.0,strip=False,texture=1.0,K=None,faces=2,cell=20,wall=0.1,glass=None):
    w,h,A=dims(inch); b=gap_mm/1000; K=K or I['vent_K']
    c=cell/1000; t=wall/1000
    # vertical hex tubes: the air path is a bundle of ducts of hydraulic diameter min(cell,gap)
    Dh=min(c,b) if b<c else c
    free=0.97
    def solve(dT):
        Tw=Ta+dT
        def flow(v):
            Re=RHO*v*Dh/MU; fr=64/max(Re,1) if Re<2300 else 0.316/Re**0.25
            dp=fr*h/Dh*0.5*RHO*v*v+K*0.5*RHO*v*v
            Gz=Dh/h*Re*PR; Nu=(3.66+0.0668*Gz/(1+0.04*Gz**(2/3)))*texture
            hc=Nu*KA/Dh
            Aw=2*A+ (4*A*b/c)*(1-holes)*0.5   # walls plus fin action of tube walls
            C=RHO*CP*v*w*b*free
            eps=1-math.exp(-hc*Aw/C)
            buoy=RHO*9.81*h/300*(dT*eps*0.5)
            return buoy-dp, C*eps*dT, eps
        v=bisect(lambda v:flow(v)[0],1e-4,5)
        _,Qc,eps=flow(v)
        Qo=(h_nat(h,dT)+h_rad(Tw))*A*faces*dT
        Qs=0
        if strip:
            per=2*(w+h); As=per*0.02*2
            # spreader lateral path limits strip
            Rlat=(h/6)/(400*0.0003*w*2)
            Qs=dT/(Rlat+1/((h_nat(0.02,dT)+h_rad(Tw))*As))
        return Qc+Qo+Qs, v, Qc
    dT=bisect(lambda dT:solve(dT)[0]-P,0.01,400)
    Q,v,Qc=solve(dT)
    return dict(T=Ta+dT,v=v,chan_share=Qc/Q)

def mass_chimney(inch,gap_mm,holes=0.0,strip=False,glass=None,faces=2,cell=20,wall=0.1,panel=None):
    w,h,A=dims(inch); g=(glass if glass is not None else I['glass_mm'])/1000
    pm=(panel or I['panel_kg_m2'])*A
    gl=2500*g*A; sp=2700*0.0003*A
    core=2700*(8/3)*(wall/cell)*A*gap_mm/1000*(1-holes)
    back=0 if faces==2 else 1600*0.0008*A
    frame=1.0*2*(w+h)*(0.5+gap_mm/100)
    elec=1.5*faces
    st=(2*(w+h)*0.02*0.0005*2700) if strip else 0
    return faces*(pm+gl+sp)+core+back+frame+elec+st

def stiff(inch,gap_mm,glass=2.0,holes=0.0,faces=2):
    w,h,A=dims(inch)
    E=70e9; t=glass/1000; d=gap_mm/1000+0.006
    EI=E*w*t*d*d/2
    G=26e9*(8/3)*0.005*0.4*(1-holes)
    # deflection under own weight simply supported across width
    return EI, G*w*d

def wobble(m,EI,S,L,neck=4e4):
    # screen bending plus a neck spring sized for the stand
    kb=3*EI/L**3; ks=S/L
    k=1/(1/kb+1/ks+1/neck)
    return math.sqrt(k/(0.5*m))/(2*math.pi)
def defl(m,EI,S,L):
    q=m*9.81/L
    return (5*q*L**4/(384*EI)+q*L*L/(8*S))/L

# validation
w55,h55,A55=dims(55)
O['validate']=dict(area55=A55, h_nat_055=h_nat(0.68,15), panelW55=panel_W(55), LG=I['LG_C5_55']['W'],
   panelW32=panel_W(32), ASUS=I['ASUS_XG32']['W'],
   fullwhite55=panel_W(55,1000), fullwhite55_290=panel_W(55,290))

# chimney versions
C={}
for inch in (32,55,65,75):
    P=2*panel_W(inch)
    for gap in (6,15,40,60):
        for holes,strip in ((0,False),(0.6,False),(0,True),(0.6,True)):
            r=chimney(inch,gap,P,holes,strip)
            m=mass_chimney(inch,gap,holes,strip)
            EI,S=stiff(inch,gap,2.0,holes)
            r.update(kg=m,kg_face=m/2,mm=gap+14.6,EI=EI,hz=wobble(m,EI,S,dims(inch)[1]/2),defl=defl(m,EI,S,dims(inch)[0]))
            C[f'{inch}_{gap}_{holes}_{int(strip)}']=r
    # baseline: two commercial TVs back to back with a gap, and closed sandwich
    C[f'{inch}_closed']=dict(T=outer(dims(inch)[2],dims(inch)[1],P,2))
    C[f'{inch}_single_base']=dict(T=outer(dims(inch)[2],dims(inch)[1],panel_W(inch),2))
    s=chimney(inch,40,panel_W(inch),faces=2); s['kg']=mass_chimney(inch,40,faces=1); C[f'{inch}_single_chimney']=s
    # lighter build with baseline-like thin cover
    C[f'{inch}_light']=dict(kg=mass_chimney(inch,40,0.6,False,glass=0.5),kg_single=mass_chimney(inch,40,0.6,False,glass=0.5,faces=1))
O['chimney']=C
O['chimney_sweep']={f'K{K}_{g}':chimney(55,g,2*panel_W(55),K=K)['T'] for K in (1.5,3,8) for g in (6,40)}
O['texture']={str(t):chimney(55,40,2*panel_W(55),texture=t)['T'] for t in (1.0,1.024,1.13)}
O['peak_load']={str(n):chimney(55,40,2*panel_W(55,n))['T'] for n in (150,300,600,1000)}

# compute placement
def place(inch,kind,P=None,fan=True):
    w,h,A=dims(inch); P=P or I['core_W']
    geo={'spine':(0.1,0.7*h,0.04),'chin':(w,0.08,0.06),'ring':(2*(w+h),0.04,0.025),'core':(0.16,0.16,0.04),
         'spine+chin+ring':(w+2*(w+h)+0.7*h,0.05,0.04)}[kind]
    L,H,D=geo
    vol=L*H*D
    # finned heat sink in the zone volume
    if fan:
        # air through the zone at 1.5 m/s quiet
        Q=vol*8.0   # about 8 volume changes per second at quiet fan speed
        Cc=RHO*CP*Q; UA=vol*6000
        eps=1-math.exp(-UA/Cc); R=1/(Cc*eps)
    else:
        R=1/((h_nat(H,20)+h_rad(45))*(L*H+2*L*D+2*H*D)*1.5)
    Tj=Ta+P*(R+0.06)
    leak={'spine':0.15,'chin':0.04,'ring':0.12,'core':0.2,'spine+chin+ring':0.08}[kind]
    Tp=outer(A,h,panel_W(inch)+leak*P,2)
    cap=(I['Tj_max_C']-Ta)/(R+0.06)
    return dict(Tj=Tj,Tpanel=Tp,cap=cap,vol_L=vol*1000,cg={'spine':0.5,'chin':0.3,'ring':0.5,'core':0.5,'spine+chin+ring':0.42}[kind])
O['place']={f'{i}_{k}':place(i,k) for i in (24,32,55) for k in ('spine','chin','ring','core','spine+chin+ring')}
O['place_passive']={k:place(32,k,130,False) for k in ('spine','chin','ring','core')}

# liquid stacks
def channel(wmm,P,A,L,flow_lpm=3.0,shape='straight',depth=2.0):
    wc=wmm/1000; dc=min(depth/1000,10*wc); Dh=2*wc*dc/(wc+dc)
    n=max(1,(A/L)/(2*wc)); Q=flow_lpm/60000
    if shape=='tree':
        # Murray tree: trunk wider, leaves at wc; effective resistance lower
        Leff=L*0.35; nn=n
    elif shape=='hex':
        Leff=L*1.15; nn=n*0.8
    else: Leff=L; nn=n
    v=Q/(nn*wc*dc); Re=994*v*Dh/7.2e-4
    f=64/Re if Re<2300 else 0.316/Re**0.25
    dp=f*Leff/Dh*0.5*994*v*v
    Nu=3.66 if Re<2300 else 0.023*Re**0.8*5**0.4
    hc=Nu*0.623/Dh
    Aw=nn*L*2*(wc+dc)
    mcp=Q*994*4178
    eps=1-math.exp(-hc*Aw/mcp)
    return dict(dp=dp,pumpW=dp*Q/0.3,Re=Re,R=1/(mcp*eps),v=v)
w32,h32,A32=dims(32)
O['channels']={f'{s}_{x}':channel(x,424,A32,h32,shape=s) for s in ('straight','tree','hex') for x in (0.05,0.3,1.0,3.0)}

def stack(inch,kind,P=None,N=1,UA=None,medium='crystal',ins=0.02,nits=None):
    w,h,A=dims(inch); P=P or I['core_W']; UA=UA or I['radiator_UA']
    mult=1/I['dual_cell_T']**(N-1)
    Pp=2*panel_W(inch,nits)*mult
    ch=channel(0.3,P,A,h,shape='tree')
    Tin=Ta+(P+0.3*Pp)/UA
    kmed={'crystal':150,'liquid':0.065,'liquid_circ':5,'paste':3,'gel':0.6,'gel_graphite':60,'gas':0.026,'gas_graphite':40,'helium_graphite':60,'board':150}[medium]
    sides=2 if kind=='mirror' else 2
    if kind=='mirror':
        thick=0.010; hot=1.6
        Rcore=(thick/2)/3/(kmed*A)*hot
        Rdie=0.06
        Rins=0.003/(ins*A)
    else:
        thick=0.005; hot=1.2
        Rcore=(thick/2)/3/(kmed*A)*hot
        Rdie=0.05
        Rins=0.003/(ins*A)
    Tcore=Tin+P*(ch['R']+Rcore)
    Tj=Tcore+P*Rdie
    # panel: own heat plus leak from core
    Ro=1/((h_nat(h,15)+h_rad(40))*A)
    leak=(Tcore-Ta)/(Rins+Ro)
    Tp=Ta+(Pp/2+leak)*Ro
    if kind=='center':
        # outer cooling layer behind the panel shares panel heat with the coolant
        Rc=0.002/(0.2*A)
        Tp=(Ta/Ro+Pp/2+Tin/Rc)/(1/Ro+1/Rc)
    th=(32 if kind=='mirror' else 36)+10*(N-1)
    kg=2*A*(I['panel_kg_m2']+5+N*1.5)+A*(2700*0.002*2+1000*0.002)*(1 if kind=='mirror' else 1.5)+A*0.01*1500+4
    cap=(I['Tj_max_C']-Ta-0.3*Pp/UA)/(1/UA+ch['R']+Rcore+Rdie)
    return dict(Tj=Tj,Tp=Tp,Tin=Tin,mm=th,kg=kg,cap=cap,panelW=Pp,contrast=1000**N)
O['stack']={f'{i}_{k}_N{n}':stack(i,k,N=n) for i in (24,32,55) for k in ('mirror','center') for n in (1,2,3)}
O['media']={m:stack(32,'center',medium=m) for m in ('board','crystal','liquid','liquid_circ','paste','gel','gel_graphite','gas','gas_graphite','helium_graphite')}
O['ua_sweep']={str(u):stack(32,'center',UA=u)['cap'] for u in (12.5,25,40,60)}
O['ins']={str(k):stack(32,'mirror',ins=k)['Tp'] for k in (0.01,0.02,0.026,0.2)}

# gas circulation
def gas_flow(P,A=A32,dT=20,gas='air'):
    r,cp=(1.18,1007) if gas=='air' else (0.16,5193)
    return P/(r*cp*dT)*60000
O['gas_lpm']={'air':gas_flow(424),'helium':gas_flow(424,gas='helium')}

# DC
def cable(P,V=48,L=2,mm2=2.08,n=1):
    R=1.68e-8*2*L/(mm2*1e-6)/n; i=P/V; return i*i*R
O['dc']=dict(loss1=cable(600),loss2=cable(600,n=2),inside_heat=600*(1/0.92-1),
   Tj_inside=stack(32,'center',P=424+600*(1/0.92-1))['Tj'],Tj_out=stack(32,'center')['Tj'])

# refresh bandwidth
O['link']={str(hz):3840*2160*hz*30/1e9 for hz in (120,144,240)}

# graphics
def gpu(P):
    best=None
    for n,b,tf,ra,rt,pr in I['GPUs']:
        if P<0.6*b: continue
        c=min(1,(P/b)**(1/3)); r=dict(gpu=n,raster=ra*c,rt=rt*c)
        if not best or r['raster']>best['raster']: best=r
    return best
O['gfx']={str(p):gpu(p-I['nonGPU_W']) for p in (300,424,550,700)}

# curve
def curve(inch,R,dist=None,off=0.0):
    w,h,A=dims(inch); dist=dist or 1.2*w
    xs=np.linspace(-w/2,w/2,101)
    if R==0: z=np.zeros_like(xs); nrm=np.zeros_like(xs)
    else:
        th=xs/R; z=R-R*np.cos(th); xs=R*np.sin(th); nrm=-th
    vx=off-xs; vz=dist-z
    ang=np.degrees(np.abs(np.arctan2(vx,vz)-nrm))
    return dict(max_off=float(ang.max()),mean_off=float(ang.mean()),sag=float(z.max()))
CV={}
for i,Rs in ((24,(0.7,0.8,1.2)),(32,(0.9,1.5)),(55,(1.5,3.0)),(75,(2.3,4.0))):
    w=dims(i)[0]
    for R in (0,)+Rs:
        CV[f'{i}_{R}']=dict(solo=curve(i,R),group=curve(i,R,1.8*w,0.6*w))
O['curve']=CV

# wedge projection
def wedge(inch,R):
    w,h,A=dims(inch); sag=curve(inch,R)['sag']
    vol=2*(w*h*sag/3)
    throw=0.04+2*sag-0.06
    imgw=max(0,throw)/I['projector_throw']
    cover=min(1,2*imgw/w)
    fits=2*sag+0.04>=0.06
    nits=I['projector_lm']*2/(math.pi*A*max(cover,1e-3))*0.8
    return dict(vol_L=vol*1000,throw=throw,cover=cover,nits=nits,fits=fits,edge_mm=(0.04+2*sag)*1000)
O['wedge']={f'{i}':wedge(i,R) for i,R in ((24,0.8),(32,0.9),(43,1.2),(55,1.5),(65,1.8),(75,2.3))}

# diffusers
def diffuser(kind):
    if kind=='none': return dict(T=1,haze=0,proj=0)
    if kind=='pdlc': return dict(T=I['pdlc_T'],haze=I['pdlc_haze'],proj=1,boost=1/I['pdlc_T'])
    if kind=='moving': return dict(T=1,haze=0,proj=1)
    if kind=='wedge_only': return dict(T=1,haze=0,proj=0.3)
    o={'pinhole':0.5,'cone':0.7,'honeycomb':0.85,'hybrid':0.75}[kind]
    return dict(T=o*0.97,haze=(1-o)*0.5,proj=(1-o)*0.9)
O['diffuser']={k:diffuser(k) for k in ('none','pdlc','moving','wedge_only','pinhole','cone','honeycomb','hybrid')}

# stands
def stand(m,hc,kind,d=0.15,ms=2.0,rise=0.0):
    if kind=='disc': dmin=d; area=math.pi*d*d
    elif kind=='hex': dmin=d*math.cos(math.pi/6); area=3*math.sqrt(3)/2*d*d
    elif kind=='legs': dmin=d*0.707; area=2*d*d
    elif kind=='strip': dmin=d; area=0.6*2*d
    elif kind=='arc': dmin=d; area=0
    hcg=(m*(hc+rise)+ms*0.01)/(m+ms)
    tip=math.degrees(math.atan(dmin/hcg)); push=(m+ms)*9.81*dmin/(2*hc)
    return dict(tip=tip,push=push,need=min(0.2*(m+ms)*9.81,250),area=area)
S={}
for i in (32,55,75):
    w,h,A=dims(i); m=mass_chimney(i,40); hc=h/2+0.05
    dneed=max(hc*math.tan(math.radians(12)), 0.2*2*hc)
    for k in ('disc','hex','legs','strip'):
        dd=dneed/(math.cos(math.pi/6) if k=='hex' else 0.707 if k=='legs' else 1)
        S[f'{i}_{k}']=dict(d=dd,**stand(m,hc,k,dd))
    S[f'{i}_hex_rise']=stand(m,hc,'hex',dneed/math.cos(math.pi/6),rise=0.05)
    sag=curve(i,{32:0.9,55:1.5,75:2.3}[i])['sag']
    S[f'{i}_arc']=stand(m,hc,'arc',sag+0.02,0)
O['stand']=S

# split fold
def splitfold(inch):
    w,h,A=dims(inch); m=mass_chimney(inch,40)/2
    side=m*9.81*w/2; top_lift=m*9.81*h
    # top screen receives warm exhaust
    base=chimney(inch,20,panel_W(inch)*1.0)
    dT=base['T']-Ta
    return dict(half_kg=m,side_moment=side,lift_J=top_lift,counterweight=m,
      top_T_no_deflector=base['T']+0.5*dT, top_T_deflector=base['T']+0.1*dT, T=base['T'],
      wings_px=1920*2160)
O['split']={str(i):splitfold(i) for i in (32,55)}

# light recovery
def recover(eta,rho): return eta/(1-rho*(1-eta))
O['recover']={f'{e}_{r}':recover(e,r)/e for e in (0.8,0.93) for r in (0.4,0.675,0.92)}
O['hold_frac']={k:v*1e-9*120 for k,v in (('sin',I['lightgate']['sin_ns']),('gel',I['lightgate']['gel_ns']))}
O['teg']=dict(carnot=1-298/323, W=0.05*(1-298/323)*2*panel_W(55))

# best combination search for chimney
best=[]
for gap in (10,15,20,25,30,40,50,60):
  for gl in (0.5,1.0,1.5,2.0):
    for holes in (0,0.3,0.6):
      for st in (False,True):
        m=mass_chimney(55,gap,holes,st,glass=gl)
        EI,S_=stiff(55,gap,gl,holes)
        hz=wobble(m,EI,S_,h55/2)
        T=chimney(55,gap,2*panel_W(55),holes,st)['T']
        if hz>=5 and T<=I['panel_max_C'] and defl(m,EI,S_,w55)<=1/1000:
            best.append(dict(gap=gap,glass=gl,holes=holes,strip=st,kg=m,hz=hz,T=T))
best.sort(key=lambda r:r['kg'])
O['search']=best[:8]
O['search_filed_glass']=[r for r in best if r['glass']==2.0][:3]
O['place_flow_sweep']={str(x):None for x in ()}
def place_at(rate):
    vol=dims(32)[0]*0.08*0.06; Cc=RHO*CP*vol*rate; eps=1-math.exp(-vol*6000/Cc)
    return 70/(1/(Cc*eps)+0.06)
O['place_flow_sweep']={str(x):place_at(x) for x in (4,8,12)}
O['radiator']=dict(face_m2=I['radiator_UA']/I['rad_UA_per_m2'], kg=I['radiator_UA']/I['rad_UA_per_m2']*15)
O['eff_sweep']={str(e):dict(W55=panel_W(55,eff=e),T=chimney(55,40,2*panel_W(55,eff=e))['T']) for e in (3,4,8)}
O['mass_sweep']={str(p):mass_chimney(55,40,panel=p) for p in (4,6,9)}
# combined latest display: chimney screen, compute in chin, outside DC, center stand
def combined(inch=55,gap=40,glass=2.0,where='chin'):
    ch=chimney(inch,gap,2*panel_W(inch),0.6,True)
    pl=place(inch,where)
    m=mass_chimney(inch,gap,0.6,True,glass=glass)+pl['vol_L']*0.8
    g=gpu(min(pl['cap'],700)-I['nonGPU_W'])
    wall=(2*panel_W(inch)+min(pl['cap'],700))/0.92
    return dict(T=ch['T'],kg=m,cap=pl['cap'],gfx=g,wall=wall)
O['combined']={f'{i}_{g}':combined(i,40,g) for i in (32,55,75) for g in (2.0,0.5)}
O['combined_all_places']=combined(32,40,0.5,'spine+chin+ring')
O['combined_stack']=dict(kg=stack(32,'center')['kg']+O['radiator']['kg'], cap=stack(32,'center')['cap'], gfx=gpu(min(stack(32,'center')['cap'],700)-I['nonGPU_W']))
# baseline all-in-one: monitor plus separate PC with same heat budget
O['baseline_pc']=dict(kg32=2*I['ASUS_XG32']['kg']+2.1+8, gfx=gpu(700-I['nonGPU_W']))
save('display',O)

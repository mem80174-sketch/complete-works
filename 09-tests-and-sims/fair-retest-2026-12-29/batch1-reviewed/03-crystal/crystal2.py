import numpy as np, json, math, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
kSi=130.; kw=0.61; mu=8.0e-4; cp=4180.; rho=995.
def fRe(a): return 96*(1-1.3553*a+1.9467*a**2-1.7012*a**3+0.9564*a**4-0.2537*a**5)
def Nu(a): return 8.235*(1-2.0421*a+3.0853*a**2-2.4765*a**3+1.0578*a**4-0.1861*a**5)
R={'validation':dict(fRe0=fRe(0),fRe1=fRe(1),Nu0=Nu(0),Nu1=Nu(1))}
A=858e-6; L=math.sqrt(A)
def layer(q,Q,hgt,w,wall,nseg,nu_gain=1.0,f_gain=1.0,two_sided=True):
    # q W/m2, Q m3/s per layer. nseg parallel flow segments along the length.
    pitch=w+wall; nch=L/pitch
    Ac=w*hgt; v=Q/(nseg*nch*Ac)
    Dh=2*w*hgt/(w+hgt); a=min(w,hgt)/max(w,hgt)
    Re=rho*v*Dh/mu
    Ls=L/nseg
    dp=f_gain*fRe(a)/Re*(Ls/Dh)*0.5*rho*v*v
    h=nu_gain*Nu(a)*kw/Dh
    if wall>0:
        m=math.sqrt(2*h/(kSi*wall)); ml=m*hgt/2 if two_sided else m*hgt
        eta=math.tanh(ml)/ml
        Aw=(w+eta*hgt*(1 if two_sided else 2))/pitch  # wetted area per footprint for this face
    else:
        Aw=1.0
    Rconv=1/(h*Aw)
    Rsi=50e-6/kSi
    rise=q*A/(Q*rho*cp)
    return dict(dT=q*(Rconv+Rsi)+rise, dp=dp, pump=dp*Q, Re=Re, rise=rise)
def best(q,pump,hgt,kind,nseg,nu_gain=1,f_gain=1):
    bestv=None
    geoms=[(L,0.0)] if kind=='slot' else [(1000e-6,100e-6)] if kind=='gap' else [(w,w) for w in (25e-6,40e-6,50e-6,75e-6,100e-6,150e-6,200e-6,400e-6)]
    for w,wall in geoms:
        lo,hi=1e-9,1e-3
        for _ in range(60):
            mid=math.sqrt(lo*hi)
            if layer(q,mid,hgt,w,wall,nseg,nu_gain,f_gain)['pump']>pump: hi=mid
            else: lo=mid
        r=layer(q,lo,hgt,w,wall,nseg,nu_gain,f_gain)
        if r['Re']>2300: continue
        if bestv is None or r['dT']<bestv['dT']: bestv=dict(r,w_um=w*1e6,Q=lo)
    return bestv
out={}
q=0.8e6
for hgt in (50e-6,100e-6):
  for pump in (0.5,2.0,5.0):
    base=best(q,pump,hgt,'chan',4)
    base10=best(q,pump,hgt,'chan',10)
    slot=best(q,pump,hgt,'slot',4)
    # hollow core 5%: central feed halves path (nseg x2) but flux rises by 1/0.95
    core=best(q/0.95,pump,hgt,'slot',8)
    corec=best(q/0.95,pump,hgt,'chan',8)
    out[f'h{int(hgt*1e6)}um_pump{pump}W']=dict(known_manifold4=base,known_manifold10=base10,crystal_slot4=slot,supported_gap4=best(q,pump,hgt,'gap',4),slot10=best(q,pump,hgt,'slot',10),crystal_slot_core=core,channel_core=corec)
R['interlayer']=out
summ={}
for k_,v in out.items():
    known=min(v[n]['dT'] for n in ('known_manifold4','known_manifold10','crystal_slot4','slot10'))
    summ[k_]=dict(best_known_any_geometry=known, crystal_slot_htree=v['crystal_slot4']['dT'], crystal_slot_core=v['crystal_slot_core']['dT'], ratio=v['crystal_slot4']['dT']/known)
R['summary']=summ
# texture break-even: slot with texture to match known manifold
tex={}
for fg in (1.0,1.2,1.5):
    target=out['h50um_pump2.0W']['known_manifold4']['dT']
    g=None
    for ng in np.arange(1.0,20.01,0.1):
        b=best(q,2.0,50e-6,'slot',4,ng,fg)
        if b and b['dT']<=target: g=float(ng); break
    tex[str(fg)]=g
R['texture_gain_needed_to_match']=tex
# explain first pass: fixed total power vs fixed per layer
fp={}
for nl in (2,4,8):
    for mode in ('fixed_total_1800','fixed_per_layer_700'):
        P=1800 if mode.startswith('fixed_total') else 700*nl
        qq=P/nl/A
        r=best(qq,2.0,50e-6,'slot',4)
        fp[f'n{nl}_{mode}']=dict(q_Wmm2=qq/1e6,dT=r['dT'],total_W=P,total_pump_W=2.0*nl)
R['layer_count_check']=fp
# memory cooling: same cooling tech both sides
qm=248/6/121e-6; bond=1.2e-6
def memstack(): return sum(qm/12*bond*i for i in range(1,13))
mem={}
# 2.5D with embedded manifold microchannel on the memory's own footprint
m25=best(qm,2.0,50e-6,'chan',4)
# tunnel layer between logic and memory: memory side sees its own heat, coolant carries both
ql=0.8e6
tot=best(ql+qm,2.0,50e-6,'chan',4)
Rc=(tot['dT']-tot['rise'])/(ql+qm)
mem['2p5D_same_cooling']=m25['dT']+memstack()
mem['crystal_tunnel']=qm*Rc+tot['rise']+memstack()
mem['crystal_tunnel_dedicated_flow']=best(qm,2.0,50e-6,'chan',4)['dT']+memstack()
mem['on_logic_through_memory']=(ql+qm)*Rc+tot['rise']+sum((ql+qm/12*i)*bond for i in range(1,13))
R['memory_K']=mem
# burst buffer: composite
def buf(V_cm3,k,rc,Pb=180.,Amm2=None):
    V=V_cm3*1e-6
    Af=(Amm2*1e-6) if Amm2 else V**(2/3); s=V/Af; n=150; dx=s/n
    dt=0.2*dx*dx*rc/k; T=np.zeros(n); t=0.
    while t<60:
        fl=np.zeros(n+1); fl[0]=Pb/Af; fl[1:-1]=k*(T[:-1]-T[1:])/dx
        T+=(fl[:-1]-fl[1:])*dt/(rc*dx); t+=dt
        if T[0]>20: return t
    return t
B={}
for V in (10,100):
    B[V]=dict(gel=buf(V,0.6,4.18e6),copper=buf(V,400,3.45e6),
      copper_water_composite=buf(V,0.2*400+0.8*0.6,0.2*3.45e6+0.8*4.18e6),
      ideal_gel_s=V*1e-6*4.18e6*20/180)
R['buffer_s']=B
# power feed equal copper: vertical path 5 uohm. Moving a share of that copper to a side path 10x longer.
I=1800/0.65; pf={}
for share in (0.1,0.3,0.5):
    rv=5e-6/(1-share); rs=50e-6*1/ (share*10) if share else 1e9
    # side path: copper length 10x, so for same copper volume resistance 100x
    rs=5e-6*100/share
    par=1/(1/rv+1/rs)
    pf[str(share)]=dict(loss_W=I*I*par,change=par/5e-6-1)
R['power_feed_equal_copper']=pf
json.dump(R,open('results.json','w'),indent=1)
print(R['validation'])
for k_,v in out.items(): print(k_,{a:(round(b['dT'],2),round(b['w_um']),round(b['Re'])) if b else None for a,b in v.items()})
print(tex); print(fp); print(mem); print(B); print(pf)

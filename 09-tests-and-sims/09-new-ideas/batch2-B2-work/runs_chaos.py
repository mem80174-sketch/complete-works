#!/usr/bin/env python3
# B2 chaos-use runs, Thu Dec 10, 2026 (America/Los_Angeles). MODELED, nondimensional. Inputs marked ASSUMED.
import numpy as np, json, math
out={}
# ---- C1: alternating-direction channel flow as a sine-flow map (Liu, Muzzio, Peskin 1994 form, PUBLIC map) ----
rng=np.random.default_rng(41)
def mix(beta, periods, n=40000, grid=32):
    x=rng.random(n)*0.5; y=rng.random(n)  # left half dyed (ASSUMED start)
    col=np.r_[np.ones(n), np.zeros(n)]; x=np.r_[x, x+0.5]; y=np.r_[y, y.copy()]
    res=[]
    for p in range(1,periods+1):
        x=(x+beta*np.sin(2*np.pi*y))%1.0
        y=(y+beta*np.sin(2*np.pi*x))%1.0
        if p in (2,4,8,12,16):
            ix=(x*grid).astype(int); iy=(y*grid).astype(int); idx=ix*grid+iy
            s=np.bincount(idx,weights=col,minlength=grid*grid); t=np.bincount(idx,minlength=grid*grid)
            m=t>0; f=s[m]/t[m]
            res.append((p, float(np.var(f)/0.25)))  # intensity of segregation (1 = unmixed, 0 = mixed)
    return res
rows=[]
for beta in (0.0,0.05,0.1,0.2,0.3,0.4,0.6,0.8):
    rows.append(dict(alternation_strength_beta=beta, intensity_of_segregation_by_period=[(p,round(v,4)) for p,v in mix(beta,16)]))
out['C1_alternating_flow_mixing']=dict(label='MODELED: sine-flow map (alternating transverse shear, PUBLIC map form); grid 32 x 32; 80,000 tracers; start half dyed (ASSUMED)', rows=rows,
  reading='beta stands for how strongly each channel section turns the flow before the next section turns it the other way; 0 = straight parallel channels')
# ---- C2: bistable (snap-through) vs linear harvester over a frequency band ----
def harvester(k1,k3,A,w,zeta=0.05,lam=0.05,T=400,dt=0.02):
    # x'' + 2 zeta x' + k1 x + k3 x^3 = A cos(w t); harvested power = 2 lam x'^2 (electrical damping share, ASSUMED)
    x=1.0 if k1<0 else 0.0; v=0.0; t=0.0; P=0.0; n=0; N=int(T/dt)
    def f(x,v,t): return -2*(zeta+lam)*v-k1*x-k3*x**3+A*math.cos(w*t)
    for i in range(N):
        a1=f(x,v,t); xm=x+v*dt/2; vm=v+a1*dt/2; a2=f(xm,vm,t+dt/2)
        x+=vm*dt; v+=a2*dt; t+=dt
        if i>N//2: P+=2*lam*v*v; n+=1
    return P/n
rows=[]
ws=[0.2,0.4,0.6,0.8,1.0,1.2,1.4,1.6,2.0]
for A in (0.1,0.3,0.6):
    lin=[harvester(1.0,0.0,A,w) for w in ws]
    bi=[harvester(-1.0,1.0,A,w) for w in ws]
    pk=max(lin); band_lin=sum(1 for p in lin if p>=0.5*pk); band_bi=sum(1 for p in bi if p>=0.5*pk)
    rows.append(dict(forcing_ASSUMED=A, freqs=ws, linear=[round(p,6) for p in lin], bistable=[round(p,6) for p in bi], band_points_at_half_linear_peak={'linear':band_lin,'bistable':band_bi}, mean_power={'linear':round(sum(lin)/len(ws),6),'bistable':round(sum(bi)/len(ws),6)}))
out['C2_bistable_harvester']=dict(label='MODELED Duffing oscillator (PUBLIC equation form); linear: k1=1, k3=0; bistable: k1=-1, k3=1 (wells at +/-1, small-motion frequency sqrt(2)); damping 0.05 mechanical + 0.05 electrical ASSUMED', rows=rows)
# ---- C3: stretching rate (largest finite-time Lyapunov exponent) of the alternating protocol vs one-way shear ----
def ftle(beta,periods=200,n=2000):
    x=rng.random(n); y=rng.random(n); vx=np.ones(n); vy=np.zeros(n); acc=np.zeros(n)
    for p in range(periods):
        # x-shear
        dvx=vx+beta*2*np.pi*np.cos(2*np.pi*y)*vy; vx=dvx; x=(x+beta*np.sin(2*np.pi*y))%1.0
        # y-shear
        vy=vy+beta*2*np.pi*np.cos(2*np.pi*x)*vx; y=(y+beta*np.sin(2*np.pi*x))%1.0
        nr=np.sqrt(vx*vx+vy*vy); acc+=np.log(nr); vx/=nr; vy/=nr
    return float(np.mean(acc)/periods)
out['C3_stretching']=dict(label='MODELED: mean finite-time Lyapunov exponent per period of the alternating map (200 periods, 2,000 tracers); one-way shear of any strength stretches only linearly in time, so its exponent is 0 (DERIVED)', rows=[dict(beta=b, alternating_exponent_per_period=round(ftle(b),4), one_way_exponent=0.0) for b in (0.05,0.1,0.2,0.3,0.4,0.6,0.8)])
# ---- C4: multi-tone ambient vibration (random phases), mean harvested power ----
def harv_multi(k1,k3,A,tones,zeta=0.05,lam=0.05,T=600,dt=0.02,seed=7):
    r=np.random.default_rng(seed); ph=r.random(len(tones))*2*np.pi; amp=A/np.sqrt(len(tones))
    x=1.0 if k1<0 else 0.0; v=0.0; t=0.0; P=0.0; n=0; N=int(T/dt)
    def f(x,v,t): return -2*(zeta+lam)*v-k1*x-k3*x**3+amp*np.sum(np.cos(tones*t+ph))
    for i in range(N):
        a1=f(x,v,t); xm=x+v*dt/2; vm=v+a1*dt/2; a2=f(xm,vm,t+dt/2); x+=vm*dt; v+=a2*dt; t+=dt
        if i>N//3: P+=2*lam*v*v; n+=1
    return P/n
rows=[]
for band in ((0.2,0.8),(0.2,2.0),(0.8,1.2)):
    tones=np.linspace(band[0],band[1],12)
    for A in (0.3,0.6,1.0):
        l=harv_multi(1.0,0.0,A,tones); b=harv_multi(-1.0,1.0,A,tones)
        rows.append(dict(band=band, rms_forcing_ASSUMED=A, linear=round(l,6), bistable=round(b,6), ratio_bistable_over_linear=round(b/l,4)))
out['C4_multitone']=dict(label='MODELED: 12 equal tones with random phases across the band (ASSUMED ambient model)', rows=rows)
json.dump(out,open('/workspace/legal/09-new-ideas/batch2-B2-work/RUNS-CHAOS.json','w'),indent=1)
for r in out['C1_alternating_flow_mixing']['rows']: print(r)
for r in out['C2_bistable_harvester']['rows']: print(r['forcing_ASSUMED'], r['band_points_at_half_linear_peak'], r['mean_power'])
print(out['C3_stretching']); [print(r) for r in out['C4_multitone']['rows']]

"""Shared system for the three-tier interconnect and its partners.
Job: a compute package (crystal unit) in a rack. Data leaves a core, crosses the package,
and goes out to other units over the rack. Metric: energy per delivered value (pJ),
delay, fault delivery, and rack-level power."""
import json, math, os, random
import numpy as np
HERE=os.path.dirname(os.path.abspath(__file__))
IN=json.load(open(os.path.join(HERE,'inputs.json')))
I=IN['interconnect']
OUT={}
C0=299792458.0

def cu(L, cscale=1.0):
    w=I['copper']; n=max(0,math.ceil(L/w['seg'])-1)
    E=0.5*w['C']*cscale*1e-12*L*w['V']**2*1e15 + n*w['rep_fJ']
    seg=L/(n+1); t=(n+1)*(0.38*w['R']*seg*w['C']*cscale*1e-12*seg*1e12 + (w['rep_ps'] if n else 0))+w['drv_ps']
    return E,t
def opt(L, ov, prop=0.0, lat=100.0): return ov+prop*L, lat+L*1e-3/(C0/1.5)*1e12
def wl(L, ov): return ov+0.5*L, 20+L*1e-3/C0*1e12

def link(L, mode, ov=None, wov=None, cscale=1.0):
    """mode base: copper + CPO. the: copper + the optics + wireless."""
    c=cu(L,cscale)
    if mode=='copper': return c+('copper',)
    if mode=='base':
        o=opt(L,I['cpo_fJ']); return (c+('copper',)) if c[0]<=o[0] else o+('optical',)
    o=opt(L,ov, 5.0 if ov<I['cpo_fJ'] else 0.0, 20.0 if ov<I['cpo_fJ'] else 100.0)
    w=wl(L,wov)
    return min([c+('copper',),o+('optical',),w+('wireless',)], key=lambda x:x[0])

OUT['validation']=dict(cu_1mm_fJ=cu(1)[0], hand=0.5*0.2e-12*0.49*1e15)

# ---------- negative-exponent payloads, executed ----------
def encode(x, mbits):
    m,e=math.frexp(x)            # |m| in [0.5,1)
    q=round(m*(1<<mbits))
    if q==(1<<mbits): q>>=1; e+=1
    return q,e
def decode(q,e,mbits): return math.ldexp(q/(1<<mbits),e)
def mul(a,b,mbits):
    p=a[0]*b[0]; e=a[1]+b[1]
    # product of two mantissas <1 has 2*mbits bits
    shift=mbits
    if p < (1<<(2*mbits-1)): shift-=1; e-=1
    q=(p+(1<<(shift-1)))>>shift
    if q==(1<<mbits): q>>=1; e+=1
    return q,e
rng=random.Random(3)
from fractions import Fraction
def chain(mbits, n=200, trials=20):
    errs=[]
    for _ in range(trials):
        xs=[rng.uniform(1.5,4.0) for _ in range(n)]
        acc=(1<<(mbits-1),1); ref=Fraction(1)
        for x in xs:
            acc=mul(acc,encode(x,mbits),mbits); ref*=Fraction(x)
        val=Fraction(acc[0],1<<mbits)*(Fraction(2)**acc[1])
        errs.append(float(abs(val-ref)/ref))
    return float(np.mean(errs)), float(max(errs)), acc[1]
pay={}
for mb in (24,32,48,53):
    me,mx,e=chain(mb); pay[f'mantissa {mb} bits']=dict(mean_rel_err=me,max_rel_err=mx,exponent_after_200_mults=e)
# float64 baseline on same chain: overflows
xs=[3.0]*800
try:
    v=1.0
    for x in xs: v*=x
    pay['float64 800 mults of 3']=str(v)
except OverflowError: pay['float64 800 mults of 3']='overflow'
OUT['payload_numerics']=pay

def bits_for(wide, mb=48, eb=None):
    eb = eb or (math.ceil(math.log2(wide))+2)
    return mb+eb+1
OUT['payload_bits']={str(w):bits_for(w) for w in (64,128,256,512,1024,65536)}
# carrier-encoded b^k: a wavelength stands for a scale tier; residual exponent still travels
carrier={}
for nc in (4,8,16):
    saved=math.log2(nc); carrier[nc]=dict(bits_saved=saved, share_of_64=saved/64)
OUT['carrier_bk']=carrier

# ---------- roots, veins, Flashpoints ----------
def grid(n=16, side=10.0):
    g=(np.arange(n)+0.5)*side/n
    X,Y=np.meshgrid(g-side/2,g-side/2); return X.ravel,Y.ravel
X,Y=grid
man=np.abs(X)+np.abs(Y); euc=np.hypot(X,Y)
xroute=np.maximum(np.abs(X),np.abs(Y))+(math.sqrt(2)-1)*np.minimum(np.abs(X),np.abs(Y))
OUT['routes']=dict(manhattan_mm=float(man.mean), any_direction_mm=float(euc.mean), x_route_45deg_mm=float(xroute.mean),
   saving_any=float(1-euc.mean/man.mean), saving_x=float(1-xroute.mean/man.mean))
# Flashpoint conversion energy: barrel shift of wide word, log2(wide) stages of muxes
def flash_fJ(wide, mux_fJ): return wide*math.ceil(math.log2(wide))*mux_fJ
def value_energy(L, wide, compact, where=1.0, mode='base', ov=None, wov=None, mux=0.5, cscale=1.0):
    if compact is None: return wide*link(L,mode,ov,wov,cscale)[0]
    a=L*where; b=L-a
    e=compact*link(a,mode,ov,wov,cscale)[0] if a>0 else 0
    e+= wide*link(b,mode,ov,wov,cscale)[0] if b>0 else 0
    return e+flash_fJ(wide,mux)
fl={}
for wide in (512,1024):
    for comp in (50,64,72):
        for nm,wh in (('root',0.125),('mid',0.5),('exit bay',0.875),('exit pin',1.0)):
            for mux in (0.1,0.5,2.0):
                L=float(man.mean)
                ref=value_energy(L,wide,None)
                fl[f'{wide}/{comp}/{nm}/mux{mux}']=dict(saving=1-value_energy(L,wide,comp,wh,mux=mux)/ref, flash_share=flash_fJ(wide,mux)/ref)
OUT['flashpoints']=fl
# break-even path length where compact beats wide given flashpoint cost
be={}
for wide in (128,256,512):
    comp=bits_for(wide)
    for mux in (0.1,0.5,2.0):
        lo,hi=0.01,100
        for _ in range(60):
            mid=(lo+hi)/2
            if value_energy(mid,wide,comp,mux=mux)<value_energy(mid,wide,None): hi=mid
            else: lo=mid
        be[f'{wide} bit mux {mux}']=hi
OUT['flash_breakeven_mm']=be
# exactness: carrying every significant bit
ex={}
for sig in (48,128,256,512):
    comp=sig+12
    ex[sig]=dict(bits=comp, ratio_vs_512=comp/512)
OUT['exact_bits']=ex
# versus standard floating point with same precision
OUT['vs_float']=dict(vs_fp64=bits_for(512,53)/64, vs_fp32=bits_for(512,24)/32)

# tapered tree: power/fluid Murray vs uniform at equal volume
def tree_power(levels=4, k=4, taper=True, side=10.0):
    # lengths halve each level; flow per branch = leaves below
    L=[side/2/(2**i) for i in range(levels)]; N=[k**i for i in range(levels)]
    F=[k**(levels-1-i) for i in range(levels)]
    A=[f**(2/3) if taper else 1.0 for f in F]
    V=sum(n*l*a for n,l,a in zip(N,L,A))
    A=[a/V for a in A]
    # electrical loss I^2 L/A ; fluid laminar dP ~ F L / A^2
    el=sum(n*f*f*l/a for n,f,l,a in zip(N,F,L,A))
    fl_=sum(n*f*f*l/a**2 for n,f,l,a in zip(N,F,L,A))
    return el,fl_
def tree_opt(kind):
    levels,k,side=4,4,10.0
    L=np.array([side/2/(2**i) for i in range(levels)]); N=np.array([k**i for i in range(levels)],float); F=np.array([k**(levels-1-i) for i in range(levels)],float)
    if kind=='el': A=F.copy; p=1
    else: A=F**(2/3); p=2
    def loss(A):
        A=A/np.sum(N*L*A); return float(np.sum(N*F**2*L/A**p))
    return dict(uniform=loss(np.ones(levels)), murray=loss(F**(2/3)), optimum=loss(A))
OUT['taper']={k:tree_opt(k) for k in ('el','fluid')}
# data tree vs direct links
def data_tree:
    # trunk tree with 4-way branching: wire length and bit-distance
    side=10.0; levels=4; k=4
    Ls=[side/4/(2**i) for i in range(levels)]
    wire=sum(k**(i+1)*Ls[i] for i in range(levels))
    return dict(tree_wire_mm=wire, tree_bit_path_mm=sum(Ls), direct_wire_mm=float(euc.sum), direct_bit_path_mm=float(euc.mean))
OUT['data_tree']=data_tree

# ---------- multi-lane paths ----------
def queue(load, lanes=8, shoulder=4, mode='shoulder', ticks=40000, seed=1, idle=0.05, wake=0.0):
    r=np.random.default_rng(seed); prev=0; q=0; delay=0; served=0; energy=0; arr_tot=0; on=False
    burst=r.random(ticks)
    rate=load*lanes
    for t in range(ticks):
        # bursty arrivals
        lam=rate*(2.0 if (t//50)%4==0 else 2/3)
        a=r.poisson(lam); q+=a; arr_tot+=a
        if mode=='fixed': cap=lanes; e=min(cap,q)+idle*(cap-min(cap,q))
        elif mode=='always': cap=lanes+shoulder; e=min(cap,q)+idle*(cap-min(cap,q))
        elif mode=='lpi':
            # low-power idle: idle lanes draw a quarter of normal idle, each wake costs
            cap=lanes+shoulder; used=min(cap,q); e=used+idle/4*(cap-used)+wake*max(0,used-prev); prev=used
        else:
            # power-gated shoulders: no idle draw when off, pay wake cost when turned on
            was=on
            if q>lanes: on=True
            elif q==0: on=False
            cap=lanes+(shoulder if on else 0); used=min(cap,q)
            e=used+idle/4*max(0,lanes-used)+idle*max(0,cap-max(used,lanes))+(wake*shoulder if on and not was else 0)
        s=min(cap,q); q-=s; served+=s; delay+=q; energy+=e
    return dict(mean_delay=delay/max(arr_tot,1), energy_per_pkt=energy/max(served,1), backlog=q)
ml={}
for ld in (0.7,0.85,1.1):
    for m in ('fixed','always','lpi','shoulder'):
        for wk in (0.0,0.5):
            ml[f'{ld} {m} wake{wk}']=queue(ld,mode=m,wake=wk,idle=0.2)
OUT['multilane']=ml

# ---------- fault bypass and security ----------
def delivery(p_fail, domains, cross=False, corr=0.0, trials=200000, seed=2):
    r=np.random.default_rng(seed)
    common=r.random(trials)<p_fail*corr
    f=(r.random((trials,domains))<p_fail*(1-corr))|common[:,None]
    ok=~f.all(axis=1)
    if cross:
        nb=(r.random(trials)<p_fail)
        ok=ok|~nb
    return float(ok.mean)
fb={}
for p in (0.01,0.02,0.04):
    for c in (0.0,0.1,0.5):
        fb[f'p{p} corr{c}']=dict(one=delivery(p,1,corr=c), two_copper=delivery(p,2,corr=c), three_domains=delivery(p,3,corr=c), three_plus_cross=delivery(p,3,True,c))
OUT['fault']=fb
# security fallback: N independent planes, with common-cause share
sec={}
for N in (1,2,3,4,6):
    for cc in (0.0,0.01,0.05):
        pf=0.08
        surv=1-(cc*pf + (pf*(1-cc))**N)
        sec[f'N{N} cc{cc}']=dict(survival=surv, area_overhead=0.038*N**1.1, idle=0.011*N)
OUT['security_fallback']=sec
# path-cut switch cost on optical link
pc={}
for dB in (0.3,0.7,1.5):
    for laser_share in (0.2,0.4):
        pc[f'{dB} dB laser share {laser_share}']=laser_share*(10**(dB/10)-1)
OUT['pathcut_energy_penalty']=pc
# copper switch: series resistance adds RC delay
OUT['pathcut_copper_delay_ps']={str(R):0.69*R*0.2e-12*5*1e12 for R in (20,50,100)}
# wireless containment: wrap shielding
OUT['wrap_leak_dB']={str(s):s for s in (40,60,80)}

# ---------- crystal unit ----------
# crystal unit: 3D stack. Compare 2D board layout to stacked layout for same node count
def layout(n_side=16, layers=1, pitch=1.0, zpitch=0.1):
    N=n_side**2
    s=int(round(math.sqrt(N/layers)))
    pts=np.array([(i*pitch,j*pitch,k*zpitch) for k in range(layers) for i in range(s) for j in range(s)])
    r=np.random.default_rng(0); a=r.integers(0,len(pts),20000); b=r.integers(0,len(pts),20000)
    d=np.abs(pts[a]-pts[b])
    return d[:,:2].sum(1), d[:,2]
cr={}
for layers in (1,4,16):
    h,v=layout(layers=layers)
    for nm,args in (('base',('base',)),('the CPO',('the',I['cpo_fJ'],2000)),('the 400fJ',('the',400,2000))):
        E=np.mean([link(max(x,0.01),*args)[0] + cu(max(y,0.001))[0] for x,y in zip(h[:3000],v[:3000])])
        cr[f'{layers} layers {nm}']=dict(mean_xy_mm=float(h.mean), fJ_per_bit=float(E))
OUT['crystal_layout']=cr
# crystal laser through crystal: propagation loss in a clear crystal vs waveguide
OUT['crystal_optical_loss']={f'{dbcm} dB/cm {L} mm':10**(-dbcm*L/10/10) for dbcm in (0.01,0.1,1.0) for L in (10,50)}

# ---------- super cable / superunit ----------
def rack_paths(n=72, layout='rack', L_rack=2000.0):
    if layout=='rack':
        z=np.linspace(0,L_rack,n); pts=np.stack([np.zeros(n),np.zeros(n),z],1)
    else:
        # superunit: boards wrapped radially around a central cable
        # same volume as a 600 x 1200 x 2000 mm rack, arranged as a cylinder around the cable
        vol=600*1200*L_rack; R=(vol/(math.pi*2))**(1/3); Hc=vol/(math.pi*R*R)
        per=12; rings=math.ceil(n/per)
        pts=np.array([(0.6*R*math.cos(2*math.pi*(i%per)/per),0.6*R*math.sin(2*math.pi*(i%per)/per),(i//per+0.5)*Hc/rings) for i in range(n)])
    d=np.linalg.norm(pts[:,None]-pts[None],axis=2); iu=np.triu_indices(n,1)
    return d[iu]
sc={}
for lay in ('rack','superunit'):
    d=rack_paths(layout=lay)
    # rack-scale links: SerDes copper rises with length; optics flat
    def serdes(L): return I['serdes_fJ']+I['serdes_per_m']*L/1000
    base=np.mean([min(serdes(L),I['cpo_fJ']) for L in d])
    the=np.mean([min(serdes(L),400+5*L) for L in d])
    sc[lay]=dict(mean_mm=float(d.mean), base_fJ=float(base), his400_fJ=float)
# superunit allowed to pack denser because freed rack space is used
for dens in (1.5,2.0):
    vol=600*1200*2000/dens; R=(vol/(math.pi*2))**(1/3); Hc=vol/(math.pi*R*R); per=12; rings=6
    pts=np.array([(0.6*R*math.cos(2*math.pi*(i%per)/per),0.6*R*math.sin(2*math.pi*(i%per)/per),(i//per+0.5)*Hc/rings) for i in range(72)])
    d=np.linalg.norm(pts[:,None]-pts[None],axis=2)[np.triu_indices(72,1)]
    sc[f'superunit {dens}x denser']=dict(mean_mm=float(d.mean), base_fJ=float(np.mean([min(I['serdes_fJ']+I['serdes_per_m']*L/1000,I['cpo_fJ']) for L in d])))
OUT['supercable']=sc
# super cable power delivery: one DC bus instead of AC distribution
OUT['supercable_power_loss']={f'{V} V {A_} mm2':(132e3/V)**2*1.72e-8*4/(A_*1e-6) for V in (48,400,800) for A_ in (100,500)}
# shared jacket: thermal coupling of power chamber into optics
OUT['supercable_heat']={f'{P} W/m loss, {G} W/mK jacket':P/G for P in (5,20,50) for G in (1,3,10)}

# ---------- rack-edge storage ----------
def bus_loss(P, V, L, nseg, A=1e-3, rho=1.72e-8):
    # store spread in nseg segments along bus of length L feeding uniform load
    I_=P/V; seg=L/nseg
    # each segment feeds both ways half a segment with uniform draw: I^2 R /3 over half segment
    half=seg/2; Ih=I_/(2*nseg)
    return 2*nseg*Ih**2*rho*half/A/3*2
re_={}
for n in (1,2,4,8,18):
    re_[n]=bus_loss(132e3,48,2.0,n)
OUT['rack_edge_bus_W']=re_
OUT['rack_edge_net_W']={f'{n} segs conv penalty {p}':re_[1]-re_[n]-132e3*p*math.log2(n) for n in (2,4,8,18) for p in (0.00005,0.0001,0.0002)}
# as data store: distance from compute to store
OUT['rack_edge_data_fJ']={f'{L} mm':min(I['serdes_fJ']+I['serdes_per_m']*L/1000,I['cpo_fJ']) for L in (50,200,500,1000)}

# ---------- materials ----------
mats={}
for eps in (1.5,2.0,2.5,3.0,3.9):
    mats[f'permittivity {eps}']=cu(5,eps/2.7)[0]/cu(5)[0]
OUT['materials_cladding']=mats
# conductor replacing copper: delay only; energy unchanged unless repeaters change
OUT['materials_conductor_delay']={f'resistivity x{s}':0.38*100*s*1*0.2e-12*1e12 for s in (0.5,0.8,1.0,1.6)}

# ---------- reuse ----------
def teg(Th,Tc,ZT=1.0):
    s=math.sqrt(1+ZT); return (1-Tc/Th)*(s-1)/(s+Tc/Th)
OUT['reuse']=dict(teg_60_25=teg(333,298), teg_80_25=teg(353,298), teg_60_25_ZT2=teg(333,298,2.0))

# ---------- combined system ----------
def system(cfg, wide=512, comp=64, ov=400, wov=2000, mux=0.5, scale=1.0):
    L=(euc if cfg.get('roots') else man)*scale
    mode='the' if cfg.get('the') else 'base'
    cs=cfg.get('cs',1.0)
    vals=[]
    for l in L[::4]:
        if cfg.get('payload'):
            vals.append(value_energy(l,wide,comp,1.0 if cfg.get('roots') else 0.875,mode,ov,wov,mux,cs))
        else:
            vals.append(value_energy(l,wide,None,1.0,mode,ov,wov,mux,cs))
    e=float(np.mean(vals))
    if cfg.get('sec'): e*=1.033
    if cfg.get('wrap'):
        share=np.mean([link(l,mode,ov,wov,cs)[2]=='optical' for l in L[::4]])
        e*=1+share*0.3*(10**(0.7/10)-1)
    if cfg.get('reuse'): e*=1-teg(333,298)
    return e/1000
comb={}
for ov in (I['cpo_fJ'],400):
    for wov in (2000,5000):
        steps=[('baseline copper+CPO wide',{}),('+ three tier',{'the':1}),('+ payload',{'the':1,'payload':1}),
               ('+ roots and exit Flashpoints',{'the':1,'payload':1,'roots':1}),
               ('+ security and wrap',{'the':1,'payload':1,'roots':1,'sec':1,'wrap':1}),
               ('+ reuse',{'the':1,'payload':1,'roots':1,'sec':1,'wrap':1,'reuse':1})]
        comb[f'opt {ov} wl {wov}']={n:system(c,ov=ov,wov=wov) for n,c in steps}
        comb[f'opt {ov} wl {wov}']['baseline with fp64 instead']=system({},wide=64)
OUT['combined_pJ_per_value']=comb
# larger package (100 mm side) where optics matter
big={}
for ov in (I['cpo_fJ'],400):
    big[str(ov)]={n:system(c,ov=ov,scale=10.0) for n,c in steps}
    big[str(ov)]['baseline with fp64 instead']=system({},wide=64,scale=10.0)
    big[str(ov)]['baseline with fp64 and 45deg routes']=system({'roots':1},wide=64,scale=10.0*4.02/3.82)
OUT['combined_100mm']=big
OUT['combined_100mm_nowl']={str(ov):system({'the':1,'payload':1,'roots':1},ov=ov,wov=1e9,scale=10.0) for ov in (400,6250)}
OUT['combined_100mm_wl5']={str(ov):system({'the':1,'payload':1,'roots':1},ov=ov,wov=5000,scale=10.0) for ov in (400,6250)}
OUT['copper_payload_roots_100mm']=system({'payload':1,'roots':1},scale=10.0)
OUT['fair_10mm']={'fp64 45deg':system({'roots':1},wide=64,scale=4.02/3.82),'the payload roots':system({'payload':1,'roots':1})}
# beyond fp64 range: standard alternative is extended-exponent software (two 64-bit words) or block floating point
OUT['beyond_fp64']={f'{nm}':system({},wide=w) for nm,w in (('two-word extended',128),('block float 32 values shared exp',54))}
OUT['beyond_fp64']['the payload roots']=system({'payload':1,'roots':1})
# each partner alone on the baseline
alone={}
b0=system({})
for n,c in (('three tier CPO',{'the':1}),('payload',{'payload':1}),('roots only',{'roots':1}),('security',{'sec':1}),('reuse',{'reuse':1})):
    alone[n]=system(c,ov=I['cpo_fJ'])/b0
alone['three tier 400fJ']=system({'the':1},ov=400)/b0
alone['payload with exit Flashpoint']=system({'payload':1,'roots':1})/b0
OUT['alone_ratio']=alone
# sensitivity of combined to optical overhead
OUT['overhead_sweep']={str(o):system({'the':1,'payload':1,'roots':1},ov=o) for o in (100,200,400,800,1600,3200,6250)}
OUT['overhead_sweep_100mm']={str(o):system({'the':1,'payload':1,'roots':1},ov=o,scale=10.0) for o in (100,200,400,800,1600,3200,6250)}
# rack-level: share of rack power spent on interconnect
OUT['rack_power_W']={f'{s} share':dict(base=132e3*s, combined=132e3*s*comb['opt 6250 wl 2000']['+ reuse']/b0) for s in (0.05,0.1,0.2)}
# battery ride-through for the interconnect load
OUT['ride_through_Wh_1min']={str(s):132e3*s/60 for s in (0.05,0.1,0.2)}
# power supply for the interconnect share
OUT['supply_kg_per_kW_h']=dict(LFP=1000/130, SOFC_fuel=1000/0.55/(44e6/3600), diesel_fuel=1000/0.35/(42.6e6/3600))
json.dump(OUT,open(os.path.join(HERE,'raw','interconnect.json'),'w'),indent=1,default=float)
print('done')

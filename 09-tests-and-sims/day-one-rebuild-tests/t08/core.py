import math, json, os
HERE=os.path.dirname(os.path.abspath(__file__))
I={k:v['v'] for k,v in json.load(open(os.path.join(HERE,'inputs.json'))).items()}
RHO,CP,MU,KA,PR=1.18,1007.0,1.85e-5,0.0262,0.71
S3=math.sqrt(3)
INSTALL_DBA=6.0
BYPASS=0.2  # share of chassis air that misses the fins, assumed, same both sides  # assumed installed-in-chassis noise above free-air fan rating, swept
def hexA(f2f): return S3/2*f2f*f2f

def fan(D):
    r=I['fan_ref_120']; s=D/120.0
    # equal tip speed scaling: flow ~ D^2, pressure constant, noise +10log(D^2)
    return dict(D=D,q=r['q_m3s']*s*s,p=r['p_Pa'],dBA=r['dBA']+20*math.log10(s),W=r['W']*s*s,g=r['g']*s**2.5,A=math.pi*(D/2000)**2*0.85)

def fan_p(f,s,q):
    if s<=0: return -0.5*RHO*(q/f['A'])*abs(q/f['A'])*2
    x=q/(f['q']*s)
    return f['p']*s*s*(1-x*abs(x))

def noise(fans):
    e=sum(10**((f['dBA']+I['noise_speed_law']*math.log10(max(s,1e-3)))/10) for f,s in fans if s>0)
    return 10*math.log10(e)+INSTALL_DBA if e>0 else -99

def bisect(fn,lo,hi,n=50):
    flo=fn(lo)
    for _ in range(n):
        m=(lo+hi)/2; fm=fn(m)
        if (fm>0)==(flo>0): lo,flo=m,fm
        else: hi=m
    return (lo+hi)/2

class Sink:
    def __init__(s,face_w,H,L,gap=None,t=None,k=None,heatpipe=False,extra_face=0.0):
        s.g=(gap or I['fin_gap_mm'])/1000; s.t=(t or I['fin_t_mm'])/1000; s.k=k or I['k_Al']
        s.H=H/1000; s.L=L/1000; s.W=face_w/1000+extra_face/1000
        s.n=s.W/(s.g+s.t); s.Afree=s.n*s.g*s.H; s.A=2*s.n*s.H*s.L; s.hp=heatpipe
        s.Dh=2*s.g
    def h(s,Q):
        v=Q/s.Afree; Re=RHO*v*s.Dh/MU
        Gz=s.Dh/s.L*Re*PR
        Nu=7.54+0.03*Gz/(1+0.016*Gz**(2/3))   # Stephan developing parallel plate
        return Nu*KA/s.Dh, Re, v
    def dp(s,Q):
        h,Re,v=s.h(Q)
        xp=s.L/(s.Dh*max(Re,1e-6))
        fapp=(3.44/math.sqrt(xp)+(24+0.674/(4*xp)-3.44/math.sqrt(xp))/(1+2.9e-5/xp**2))/max(Re,1e-6)
        sig=s.g/(s.g+s.t)
        return 0.5*RHO*v*v*(4*fapp*s.L/s.Dh + 0.42*(1-sig**2)+(1-sig)**2)
    def eta(s,h):
        m=math.sqrt(2*h/(s.k*s.t)); x=m*(min(s.H,0.012) if s.hp else s.H)  # heat pipes: 12 mm half-pitch between pipes
        return math.tanh(x)/x
    def UA(s,Q):
        h,_,_=s.h(Q); return h*s.A*s.eta(h)
    def mass(s):
        rho=8960 if s.k>300 else 2700
        return s.n*s.t*s.H*s.L*rho

class Net:
    """intake branches in parallel -> core -> exhaust branches in parallel"""
    def __init__(s,intake,exhaust,sink,K=None,filt=None,duct=0.0):
        s.intake=intake; s.exhaust=exhaust; s.sink=sink
        s.K=I['K_grille'] if K is None else K
        s.filt=I['filter_Pa_at_2ms'] if filt is None else filt
        s.duct=duct
    def branch(s,f,sp,A,dp_drive,filtered):
        # q through branch given pressure difference driving it
        kk=0.5*RHO*s.K/A**2
        if filtered: kk+=s.filt/(2.0**2)/A**2
        fn=lambda q: fan_p(f,sp,q)+dp_drive-kk*q*abs(q)
        return bisect(fn,-0.1,0.2,40)
    def solve(s,si,se):
        def qs(pp):
            qi=[s.branch(f,si*m,A,-pp,True) for f,m,A in s.intake]
            qe=[s.branch(f,se*m,A,pp,False) for f,m,A in s.exhaust]
            return qi,qe
        # core sits between intake and plenum: intake sees pp+core
        def bal(pp):
            qe=sum(s.branch(f,se*m,A,pp,False) for f,m,A in s.exhaust)
            core=s.sink.dp(max(qe,1e-5))+s.duct*qe*abs(qe)
            qi=sum(s.branch(f,si*m,A,-(pp+core),True) for f,m,A in s.intake)
            return qi-qe
        pp=bisect(bal,-80,80,40)
        qe=[s.branch(f,se*m,A,pp,False) for f,m,A in s.exhaust]
        Q=sum(qe)
        fans=[(f,si*m) for f,m,A in s.intake]+[(f,se*m) for f,m,A in s.exhaust]
        return dict(Q=Q,qe=qe,dBA=noise(fans),W=sum(f['W']*sp**3 for f,sp in fans),pp=pp)
    def at_noise(s,target,ratio=1.0):
        # choose speed so noise matches
        def nz(x): return noise([(f,x*m) for f,m,A in s.intake]+[(f,x*ratio*m) for f,m,A in s.exhaust])-target
        x=min(bisect(nz,0.05,3.0,40),1.0/max(1.0,ratio))
        r=s.solve(x,x*ratio); r['speed']=x; return r

def capacity(sink,Q,Rdie=None,dT=None,side=0.0):
    Rdie=I['R_die_base_KW'] if Rdie is None else Rdie
    dT=(I['Tj_max_C']-I['ambient_C']) if dT is None else dT
    Q=Q*(1-BYPASS); C=RHO*CP*Q; eps=1-math.exp(-sink.UA(Q)/C)
    R=Rdie+1/(C*eps)
    return dT/R+side, R, eps

def gpu_pick(P,law=3.0):
    best=None
    for n,b,tf,ra,rt,price in I['GPUs']:
        if P<0.6*b: continue
        c=min(1.0,(P/b)**(1/law))
        row=dict(gpu=n,W=min(P,b),clock=c,raster=ra*c,rt=rt*c,TFLOPS=tf*c,price=price)
        if best is None or row['raster']>best['raster']: best=row
    return best

def system(Pcap,fanW,psu_inside=False,extra_inside=0.0,vrm=None,psu=None,nonGPU=None):
    vrm=vrm or I['VRM_eff']; psu=psu or I['PSU_eff']; ng=nonGPU or I['nonGPU_W']
    avail=Pcap-extra_inside-fanW
    if psu_inside: avail*=psu
    load=avail*vrm
    g=gpu_pick(load-ng)
    used=(ng+(g['W'] if g else 0))/vrm+fanW+extra_inside
    wall=used/psu
    return dict(Pcap=Pcap,gpu=g,inside_W=used/psu if psu_inside else used,wall_W=wall)

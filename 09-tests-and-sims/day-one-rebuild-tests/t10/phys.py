import json, math, os
import numpy as np
H=os.path.dirname(os.path.abspath(__file__))
IN=json.load(open(H+'/inputs.json')); K=IN['constants']
hb,c,h,kB,qe,me,hc=K['hbar'],K['c'],K['h'],K['kB'],K['e'],K['me_eV'],K['hbarc_eVm']
T8=json.load(open(os.path.dirname(H)+'/t08a-review/raw/partners.json'))
rng=np.random.default_rng(43)
LAM=1064e-9
def save(name,d):
    json.dump(d,open(H+'/raw/'+name+'.json','w'),indent=1,default=float)

# ---------- shared physics ----------
def pc_of(E):  # electron kinetic energy eV -> momentum eV
    return math.sqrt(E*(E+2*me))
def wavelength(E): return 2*math.pi*hc/pc_of(E)
def scale(E,theta=math.pi):
    q=2*pc_of(E)*math.sin(theta/2); return hc/q
def energy_for(L,theta=math.pi):
    p=hc/(2*L*math.sin(theta/2)); return math.sqrt(p*p+me*me)-me

def shot(P,lam=LAM,eta=0.95,sq_db=0.0):
    # Michelson shot-noise displacement ASD, m/rtHz, P = power on the mirror
    return math.sqrt(hb*c*lam/(8*math.pi*eta*P))*10**(-sq_db/20)
def rpress(P,m,f,lam=LAM,sq_db=0.0):
    # radiation pressure back-action; phase squeezing raises it
    w=2*math.pi*f
    return math.sqrt(8*math.pi*hb*P/(lam*c))/(m*w*w)*10**(sq_db/20)
def sql(m,f): return math.sqrt(2*hb/(m*(2*math.pi*f)**2))
def coating(T=300,w=1e-3,f=1e3,loss=4e-4,d=1.0):
    # anchored aLIGO coating Brownian ~1e-20 m/rtHz at 100 Hz, 6 cm beam, 4e-4 loss
    return 1e-20*math.sqrt(T/300*loss/4e-4*d*100/f)*(0.06/w)
def suspension(T=300,m=0.1,f=1e3,f0=1.0,Q=1e6):
    w=2*math.pi*f; w0=2*math.pi*f0
    return math.sqrt(4*kB*T*w0*w0/(m*Q*w**5))
def disp(P=100,m=0.1,f=1e3,T=300,w=1e-3,loss=4e-4,sq=0.0,eta=0.95,pole=1e9,f0=1.0,Q=1e6,trap=False):
    s=shot(P,eta=eta,sq_db=sq)*math.sqrt(1+(f/pole)**2)
    r=rpress(P,m,f,sq_db=sq)
    th=coating(T,w,f,loss)
    su=0.0 if trap else suspension(T,m,f,f0,Q)
    tot=math.sqrt(s*s+r*r+th*th+su*su)
    return dict(total=tot,shot=s,rp=r,coat=th,susp=su)
def best_power(cap=2000,**kw):
    Ps=np.logspace(-4,math.log10(cap),120)
    v=[disp(P=P,**kw)['total'] for P in Ps]
    i=int(np.argmin(v)); return float(Ps[i]),float(v[i])
def cavity(L,loss_ppm=1.6,T_in=None):
    a=loss_ppm*1e-6
    Ti=T_in if T_in else a*2
    F=2*math.pi/(Ti+2*a)
    pole=c/(4*F*L)
    build=4*Ti/(Ti+2*a)**2
    return F,pole,build


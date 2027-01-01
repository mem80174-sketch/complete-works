"""First-order tsunami physics for row #316 (the, /). Linear long-wave unless noted. No over-unity."""
import numpy as np
g=9.81; rho=1025.0; sig_sea=5.0; mu0=4e-7*np.pi
def c(h): return np.sqrt(g*h)
def green(a0,h0,h1): return a0*(h0/h1)**0.25           # Green's law amplitude
def flux(a,h): return 0.5*rho*g*a*a*c(h)               # W per m crest, period-mean, sinusoid
def lam(h,T): return c(h)*T
def uamp(a,h): return a*np.sqrt(g/h)                   # depth-mean velocity amplitude
def tm(regions,T):
    """regions: list of (h, r_fric, length); first and last length ignored (semi-infinite).
    Returns R (amp), T (amp), TE (energy transmitted), D (dissipated)."""
    w=2*np.pi/T
    def kY(h,r):
        k=(w/c(h))*np.sqrt(1+1j*r/w); Y=h*g*1j*k/(1j*w-r); return k,Y
    def M(k,Y,x): e=np.exp(1j*k*x); ei=np.exp(-1j*k*x); return np.array([[e,ei],[Y*e,-Y*ei]])
    Mt=np.eye(2,dtype=complex)
    for j in range(len(regions)-1):
        hj,rj,Lj=regions[j]; kj,Yj=kY(hj,rj); L=0 if j==0 else Lj
        hn,rn,_=regions[j+1]; kn,Yn=kY(hn,rn)
        Mt=np.linalg.solve(M(kn,Yn,0),M(kj,Yj,L))@Mt
    B0=-Mt[1,0]/Mt[1,1]; AN=Mt[0,0]+Mt[0,1]*B0
    _,Y0=kY(regions[0][0],0); _,YN=kY(regions[-1][0],0)
    R=abs(B0); Ta=abs(AN); TE=Ta**2*(YN.real/Y0.real); D=1-R**2-TE
    return float(R),float(Ta),float(TE),float(D)
def lamb_step(h1,h2): s=np.sqrt(h2/h1); return (1-s)/(1+s)
def pillar_r(Cd,D,s,hp_frac,U): return (4/(3*np.pi))*Cd*D*U/(s*s)*hp_frac   # linearized drag coef, 1/s

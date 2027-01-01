"""Q68 first-order physics core (pointers, not proof). No invented numbers: inputs come from
the words, the cited public sources in q68_sources.SRC, or are computed here."""
import math, numpy as np
c=2.998e8; h=6.626e-34; kB=1.381e-23; eV=1.602e-19
def omega(lam): return 2*math.pi*c/lam
def alpha_from_dB(dB_per_m): return dB_per_m*math.log(10)/10      # power loss 1/m
def Q_from_loss(dB_per_m, lam, ng): return 2*math.pi*ng/(lam*alpha_from_dB(dB_per_m))
def tau_from_Q(Q, lam): return Q/omega(lam)                        # 1/e energy lifetime
def tau_from_loss(dB_per_m, ng): return ng/(c*alpha_from_dB(dB_per_m))  # shape-independent
def fmt_t(s):
    if s is None: return 'needs_measurement'
    a=abs(s)
    for u,f in (('h',3600),('min',60),('s',1),('ms',1e-3),('us',1e-6),('ns',1e-9),('ps',1e-12),('fs',1e-15)):
        if a>=f: return '%.3g %s'%(s/f,u)
    return '%.3g s'%s
def cmt_peak(gi, ge, T_pulse, n=20000):
    """Coupled-mode theory, one loop with one port; energy rates gi (intrinsic) and ge (port).
    da/dt = -(gi+ge)/2 a + sqrt(ge) s(t); unit-energy Gaussian input. Returns peak stored fraction and its time.
    After the peak: open port -> energy decays at gi+ge; closed gate (ge_off) -> gi+ge_off (exact, linear)."""
    t0=4*T_pulse; tmax=t0+4*T_pulse+3.0/(gi+ge)
    t=np.linspace(0,tmax,n); dt=t[1]-t[0]
    s=np.exp(-((t-t0)/T_pulse)**2/2); s=s/np.sqrt((s**2).sum*dt)
    lam=-(gi+ge)/2; ed=math.exp(lam*dt); a=0.0; best=(0.0,0.0)
    for k in range(n):
        a=a*ed+math.sqrt(ge)*s[k]*(ed-1)/lam
        if a*a>best[0]: best=(a*a,t[k])
    return best
def best_pulse_capture(gi, ge):
    """walk pulse length to find the best passive capture (sim-chosen, not assumed)"""
    best=(0,None)
    for m in (0.2,0.35,0.5,0.7,1.0,1.4,2.0,3.0):
        f,_=cmt_peak(gi,ge,m/(gi+ge))
        if f>best[0]: best=(f,m)
    return best
def bragg_R(n_lo, n_hi, N, n_in=1.0, n_out=1.0):
    """Quarter-wave stack reflectance at the design wavelength, normal incidence (lossless)."""
    Y=(n_out/n_in)*(n_hi/n_lo)**(2*N)
    return ((1-Y)/(1+Y))**2
def bragg_bw(n_lo,n_hi): return (4/math.pi)*math.asin((n_hi-n_lo)/(n_hi+n_lo))   # fractional stopband
def N_for_leak(n_lo,n_hi,leak,n_in=1.0,n_out=1.0):
    for N in range(1,400):
        if 1-bragg_R(n_lo,n_hi,N,n_in,n_out)<=leak: return N
    return None
def bend_Rc(n1,n2,lam): return 3*n1*lam/(4*math.pi*(n1**2-n2**2)**1.5)
def evanescent_gamma(neff,nclad,lam): return 2*math.pi/lam*math.sqrt(max(neff**2-nclad**2,1e-12))
def occupancy(lam,T,dilution=1.0):
    x=h*c/(lam*kB*T); return dilution/(math.expm1(x))
def carnot(Th,Tc): return max(0.0,1-Tc/Th)

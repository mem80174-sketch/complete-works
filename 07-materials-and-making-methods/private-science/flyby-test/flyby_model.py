"""
Earth flyby anomaly: per-effect energy-change rebuild along JPL Horizons trajectories.
PRIVATE. Written Dec 11, 2026 for the project flyby idea test.

Method: first-order perturbation along the reconstructed (Horizons) geocentric trajectory,
window = perigee +-6 h.  For each effect we compute
  dV_asym  = Delta(E)/V_inf, the asymptotic-speed change it would cause (mm/s), where
             for gravitational potentials Delta(E) = -int dU/dt|_r dt (only time-dependent
             parts of a potential can change the asymptotic energy; static parts give 0),
             and for non-conservative forces Delta(E) = int a.v dt over the window;
  dV_trans = max_t |int_{t0}^{t} a.v dt| / V_inf, the largest transient along-track
             energy swing inside the window (context only).
Units SI internally; results in mm/s.
"""
import numpy as np, json, re
from scipy.interpolate import CubicSpline

GM = 3.986004415e14; AE = 6378136.3; OMEGA = 7.292115e-5; C = 299792458.0
FE = 1/298.257223563
AU = 1.495978707e11; P_SUN = 4.56e-6   # N/m^2 at 1 AU (standard value, ~1361 W/m^2 / c)
GM_MOON = 4.9028e12; GM_SUN = 1.32712440018e20
J_EARTH_PER_MASS = 9.8e8  # m^2/s, Earth spin angular momentum / mass (IERS 2010 Conventions ch.10 value; standard)

FLYBYS = ['GLL1','GLL2','NEAR','CAS','ROS1','MES','ROS2','ROS3','JUNO']
LABEL = {'GLL1':'Galileo 1990','GLL2':'Galileo 1992','NEAR':'NEAR 1998','CAS':'Cassini 1999',
         'ROS1':'Rosetta 2005','MES':'MESSENGER 2005','ROS2':'Rosetta 2007','ROS3':'Rosetta 2009','JUNO':'Juno 2013'}
# spacecraft mass (kg), area for radiation (m^2), drag area*Cd (m^2), source note
SC = {
 'GLL1':(2560., 15., 15*2.2, 'mass: estimate (literature launch mass ~2,560 kg, not fetched); area: estimate'),
 'GLL2':(2560., 15., 15*2.2, 'same as GLL1 (estimate)'),
 'NEAR':(730., 10., 2*1.5*2.75, 'mass 730 kg and A*Cd = 2*1.5*2.75 m^2 from Acedo arXiv:1711.02875; radiation area 10 m^2 estimate'),
 'CAS':(4800., 20., 20*2.2, 'mass: estimate (launch 5,712 kg minus propellant, not fetched); area: estimate (4 m HGA + body)'),
 'ROS1':(2895.21, 64.62+5.0, (64.62+5.0)*2.2, 'mass 2895.21 kg and solar array 64.62 m^2 from Hoffmann & Budnik arXiv:2609.23482 (+5 m^2 body, estimate)'),
 'MES':(1090., 10., 10*2.2, 'mass/area: estimate (launch ~1,107 kg; sunshade+arrays ~10 m^2), not fetched'),
 'ROS2':(2895.21, 69.62, 69.62*2.2, 'Rosetta 2005 values reused (estimate)'),
 'ROS3':(2895.21, 69.62, 69.62*2.2, 'Rosetta 2005 values reused (estimate)'),
 'JUNO':(2870., 63., 63*2.2, 'mass: estimate (3,625 kg launch reduced by 2012 DSMs via rocket eq.); area ~60 m^2 arrays + body, estimate'),
}
CR = 1.3   # radiation pressure coefficient, estimate
WIN = 6*3600.0

def load_vec(fn):
    t = open(fn).read(); body = t.split('$$SOE')[1].split('$$EOE')[0]
    rows = []
    for ln in body.strip().splitlines():
        p = [x.strip() for x in ln.split(',')]
        rows.append([float(p[0])] + [float(x) for x in p[2:8]])
    d = np.array(rows); d[:,1:] *= 1000.0
    return d

def era(jd_tdb):
    jd_ut1 = jd_tdb - 64.0/86400.0   # Delta T ~ 57-67 s over 1990-2013; 64 s used (error < 0.04 deg)
    return 2*np.pi*((0.7790572732640 + 1.00273781191135448*(jd_ut1-2451545.0)) % 1.0)

# ---------------- gravity field -----------------
def load_gfc(fn, nmax):
    Cnm = np.zeros((nmax+1,nmax+1)); Snm = np.zeros((nmax+1,nmax+1))
    for ln in open(fn):
        p = ln.split()
        if p and p[0]=='gfc':
            n,m = int(p[1]),int(p[2])
            if n<=nmax:
                Cnm[n,m] = float(p[3].replace('d','e').replace('D','e')); Snm[n,m] = float(p[4].replace('d','e').replace('D','e'))
    return Cnm, Snm

def legendre_norm(nmax, x):
    """fully normalized associated Legendre Pbar_nm(x), x=sin(lat), arrays [n,m,len]"""
    x = np.atleast_1d(x); u = np.sqrt(1-x**2)
    P = np.zeros((nmax+1,nmax+1,len(x)))
    P[0,0] = 1.0
    if nmax>=1:
        P[1,0] = np.sqrt(3)*x; P[1,1] = np.sqrt(3)*u
    for n in range(2,nmax+1):
        P[n,n] = np.sqrt((2*n+1)/(2*n))*u*P[n-1,n-1]
        for m in range(0,n):
            a = np.sqrt((2*n-1)*(2*n+1)/((n-m)*(n+m)))
            b = np.sqrt((2*n+1)*(n+m-1)*(n-m-1)/((n-m)*(n+m)*(2*n-3))) if n-2>=m else 0.0
            P[n,m] = a*x*P[n-1,m] - (b*P[n-2,m] if n-2>=m else 0.0)
    return P

def gmst(jd_tdb):
    """GMST (IAU 1982) in radians; UT1 ~ TDB - 64 s"""
    jd_ut1 = jd_tdb - 64.0/86400.0; T = (jd_ut1-2451545.0)/36525.0
    sec = 67310.54841 + (876600*3600 + 8640184.812866)*T + 0.093104*T**2 - 6.2e-6*T**3
    return np.radians((sec % 86400)/240.0)

def precess(r_in, jd_tdb):
    """ICRF/J2000 -> mean equator and equinox of date (IAU 1976 precession; nutation, frame bias and polar motion ignored)"""
    T = (np.atleast_1d(jd_tdb)-2451545.0)/36525.0; as2r = np.pi/180/3600
    zeta = (2306.2181*T + 0.30188*T**2 + 0.017998*T**3)*as2r
    z = (2306.2181*T + 1.09468*T**2 + 0.018203*T**3)*as2r
    th = (2004.3109*T - 0.42665*T**2 - 0.041833*T**3)*as2r
    cz, sz, cZ, sZ, ct, st = np.cos(zeta), np.sin(zeta), np.cos(z), np.sin(z), np.cos(th), np.sin(th)
    P = np.array([[cZ*ct*cz - sZ*sz, -cZ*ct*sz - sZ*cz, -cZ*st],
                  [sZ*ct*cz + cZ*sz, -sZ*ct*sz + cZ*cz, -sZ*st],
                  [st*cz, -st*sz, ct]])          # shape (3,3,N)
    return np.einsum('ijn,nj->ni', P, r_in), P

def to_body(r_in, jd):
    """inertial (ICRF) -> Earth-fixed: precession + GMST rotation"""
    rm, P = precess(r_in, jd); g = gmst(jd); c, s = np.cos(g), np.sin(g)
    return np.stack([c*rm[:,0]+s*rm[:,1], -s*rm[:,0]+c*rm[:,1], rm[:,2]],1)

def body_to_inertial_vec(vb, jd):
    g = gmst(jd); c, s = np.cos(g), np.sin(g)
    vm = np.stack([c*vb[:,0]-s*vb[:,1], s*vb[:,0]+c*vb[:,1], vb[:,2]],1)
    _, P = precess(vb, jd)
    return np.einsum('jin,nj->ni', P, vm)       # transpose of P

def geopot(r_in, jd, Cnm, Snm, nmin=2, nmax=50, mmin=0, mmax=None, want='U'):
    """perturbing potential U (a = +grad U) and dU/dlambda_body, inertial positions r_in (N,3)"""
    rb = to_body(r_in, jd)
    x,y,z = rb.T; r = np.linalg.norm(rb,axis=1)
    lat = np.arcsin(z/r); lon = np.arctan2(y,x)
    P = legendre_norm(nmax, np.sin(lat))
    U = np.zeros_like(r); dUdl = np.zeros_like(r)
    mmax = nmax if mmax is None else mmax
    for n in range(nmin,nmax+1):
        f = (AE/r)**n
        for m in range(mmin, min(n,mmax)+1):
            c,s = Cnm[n,m], Snm[n,m]
            if c==0 and s==0: continue
            U += f*P[n,m]*(c*np.cos(m*lon)+s*np.sin(m*lon))
            dUdl += f*P[n,m]*m*(-c*np.sin(m*lon)+s*np.cos(m*lon))
    return GM/r*U, GM/r*dUdl

# --------------- helpers -----------------
def cumint(t, f):
    out = np.zeros_like(f); out[1:] = np.cumsum(0.5*(f[1:]+f[:-1])*np.diff(t)); return out

def asym_dirs(r, v):
    """incoming and outgoing asymptotic velocity unit vectors and V_inf from osculating state"""
    rn = np.linalg.norm(r); vn2 = v@v
    eps = vn2/2 - GM/rn; vinf = np.sqrt(2*eps)
    h = np.cross(r,v); evec = np.cross(v,h)/GM - r/rn; e = np.linalg.norm(evec)
    p_hat = evec/e; q_hat = np.cross(h/np.linalg.norm(h), p_hat)
    sn = np.sqrt(1-1/e**2); k = e-1/e
    vin = sn*p_hat + k*q_hat; vout = -sn*p_hat + k*q_hat
    return vin/np.linalg.norm(vin), vout/np.linalg.norm(vout), vinf, e

def dec(u): return np.degrees(np.arcsin(u[2]))

# IGRF dipole
def igrf_dipole(year):
    lines = [l.split() for l in open('gravity/igrf13coeffs.txt') if l[:1] in 'gh' and len(l.split())>5]
    hdr = [l.split() for l in open('gravity/igrf13coeffs.txt') if l.startswith('g/h')][0]
    years = [float(y) for y in hdr[3:-1]]
    def coef(gh,n,m):
        for L in lines:
            if L[0]==gh and int(L[1])==n and int(L[2])==m:
                vals = [float(v) for v in L[3:3+len(years)]]
                return np.interp(year, years, vals)
    return np.array([coef('g',1,1), coef('h',1,1), coef('g',1,0)])*1e-9  # Tesla, body frame (x,y,z)

# exponential atmosphere (Vallado, Fundamentals of Astrodynamics, Table 8-4; mean conditions) - estimate
ATM = np.array([[0,1.225,7.249],[25,3.899e-2,6.349],[30,1.774e-2,6.682],[40,3.972e-3,7.554],[50,1.057e-3,8.382],
 [60,3.206e-4,7.714],[70,8.770e-5,6.549],[80,1.905e-5,5.799],[90,3.396e-6,5.382],[100,5.297e-7,5.877],
 [110,9.661e-8,7.263],[120,2.438e-8,9.473],[130,8.484e-9,12.636],[140,3.845e-9,16.149],[150,2.070e-9,22.523],
 [180,5.464e-10,29.740],[200,2.789e-10,37.105],[250,7.248e-11,45.546],[300,2.418e-11,53.628],[350,9.518e-12,53.298],
 [400,3.725e-12,58.515],[450,1.585e-12,60.828],[500,6.967e-13,63.822],[600,1.454e-13,71.835],[700,3.614e-14,88.667],
 [800,1.170e-14,124.64],[900,5.245e-15,181.05],[1000,3.019e-15,268.00]])
def rho(hkm):
    hkm = np.atleast_1d(hkm); out = np.zeros_like(hkm)
    for i,h in enumerate(hkm):
        if h>1000: h0,r0,H = ATM[-1]
        else:
            j = np.searchsorted(ATM[:,0], h, side='right')-1; h0,r0,H = ATM[max(j,0)]
        out[i] = r0*np.exp(-(h-h0)/H)
    return out

def interp_body(fn, jd):
    d = load_vec(fn); cs = CubicSpline(d[:,0], d[:,1:4]); return cs, cs(jd)

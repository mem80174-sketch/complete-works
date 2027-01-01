"""Independent propagation from Horizons state at perigee-6h with conventional forces
(point mass + EGM2008 deg/order NMAX in precessing/rotating frame + Moon + Sun + SRP w/ shadow + drag),
then compare with Horizons at perigee+6h. Also backward from +6h to -6h.
Output: residual in osculating V_inf (Horizons minus model) - i.e. how much energy the JPL
reconstruction has that our conventional model does not."""
import numpy as np, json, sys
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicSpline
from flyby_model import *
NMAX = int(sys.argv[1]) if len(sys.argv)>1 else 20
Cnm, Snm = load_gfc('gravity/EGM2008_deg60.gfc', 60)
eff = json.load(open('effects.json'))
out = {}
for n in FLYBYS:
    d = load_vec(f'horizons/{n}_fine.txt'); jd = d[:,0]
    jdp = eff[n]['jd_perigee_tdb']; t = (jd-jdp)*86400; m = np.abs(t)<=WIN
    jd, R, V, t = jd[m], d[m,1:4], d[m,4:7], t[m]
    csM,_ = interp_body(f'horizons/{n}_MOON_fine.txt', jd); csS,_ = interp_body(f'horizons/{n}_SUN_fine.txt', jd)
    mass, area, acd, _ = SC[n]
    def rhs(tt_, y, use_srp=True, use_drag=True):
        r = y[:3]; v = y[3:]; rn = np.linalg.norm(r); a = -GM*r/rn**3; jdx = jdp+tt_/86400
        for csb, GMb in ((csM,GM_MOON),(csS,GM_SUN)):
            Rb = csb(jdx); dd = Rb-r; a = a + GMb*(dd/np.linalg.norm(dd)**3 - Rb/np.linalg.norm(Rb)**3)
        eps = 2.0; P6 = np.array([r+eps*e for e in np.eye(3)] + [r-eps*e for e in np.eye(3)])
        U6,_ = geopot(P6, np.full(6,jdx), Cnm, Snm, nmin=2, nmax=NMAX)
        a = a + (U6[:3]-U6[3:])/(2*eps)
        if use_srp:
            rs = csS(jdx); dsv = r-rs; ds = np.linalg.norm(dsv); sd = rs/np.linalg.norm(rs); pr = r@sd
            if not (pr<0 and np.linalg.norm(r-pr*sd)<AE): a = a + P_SUN*(AU/ds)**2*CR*area/mass*dsv/ds
        if use_drag:
            lat = np.arcsin(r[2]/rn); hkm = (rn-AE*(1-FE*np.sin(lat)**2))/1000
            if hkm < 1500:
                vr = v - np.cross([0,0,OMEGA], r); a = a - 0.5*rho(hkm)[0]*acd/mass*np.linalg.norm(vr)*vr
        return np.concatenate([v,a])
    def vinf(r,v): return np.sqrt(v@v - 2*GM/np.linalg.norm(r))
    res = {}
    for direction in ('forward','backward'):
        i0, i1 = (0,-1) if direction=='forward' else (-1,0)
        sol = solve_ivp(rhs, (t[i0],t[i1]), np.concatenate([R[i0],V[i0]]), method='DOP853', rtol=1e-11, atol=1e-6)
        yf = sol.y[:,-1]; dv = V[i1]-yf[3:]; vh = V[i1]/np.linalg.norm(V[i1])
        res[direction] = dict(dr_km=float(np.linalg.norm(R[i1]-yf[:3])/1e3), dv_mm_s=float(np.linalg.norm(dv)*1e3),
                              dv_along_mm_s=float(dv@vh*1e3), dvinf_mm_s=float((vinf(R[i1],V[i1])-vinf(yf[:3],yf[3:]))*1e3))
    out[n] = res
    print(n, json.dumps(res))
json.dump(out, open(f'propagate_check_deg{NMAX}.json','w'), indent=1)

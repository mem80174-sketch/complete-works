"""Compute every effect per flyby; writes effects.json and effects_table.csv"""
import numpy as np, json, csv
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicSpline
from flyby_model import *

Cnm, Snm = load_gfc('gravity/EGM2008_deg60.gfc', 60)
EPOCH_YEAR = {'GLL1':1990.94,'GLL2':1992.94,'NEAR':1998.06,'CAS':1999.63,'ROS1':2005.17,'MES':2005.59,'ROS2':2007.87,'ROS3':2009.87,'JUNO':2013.77}

# neutrino/hidden-channel inputs
F_SOLAR_NU = (6.1e14*0.265 + 4.99e13*0.862 + 5.0e10*6.7)*1.602176634e-13  # W/m^2 at 1 AU
E_SOLAR_NU_GEV = 0.265e-3*0.9+0.862e-3*0.1   # flux-weighted mean energy, estimate
SIG_DIS = 0.677e-38*1e-4   # m^2/GeV per nucleon (Formaggio & Zeller arXiv:1305.7513 world average sigma/E)
NUC_PER_KG = 6.02214076e26
PHI_ATM = 1.0e4; E_ATM_GEV = 1.0          # m^-2 s^-1, GeV: estimate (order of magnitude)
PHI_GEO = 5.3e10; E_GEO_GEV = 2.0e-3      # m^-2 s^-1 at surface (Borexino 1909.02257 ref. U+Th ~2.8e6+2.5e6 cm^-2 s^-1), E estimate
SN_LOSS_PER_M = 0.5/1.586e21              # estimate: <=50% loss over 51.4 kpc (SN1987A signal consistent with expected ~3e53 erg)
SUN_COLUMN = 1.0e13; BOREXINO_FRAC = 0.1  # kg/m^2 core-to-surface column (estimate), pp flux agrees with SSM to ~10% (arXiv:1707.09279)
SC_THICK = 3.0                            # m, estimate

res = {}
for n in FLYBYS:
    d = load_vec(f'horizons/{n}_fine.txt'); jd = d[:,0]; R = d[:,1:4]; V = d[:,4:7]
    rr = np.linalg.norm(R,axis=1); i0 = np.argmin(rr)
    cs = CubicSpline(jd, R); tt = np.linspace(jd[max(i0-3,0)], jd[min(i0+3,len(jd)-1)], 4001)
    jdp = tt[np.argmin(np.linalg.norm(cs(tt),axis=1))]
    t = (jd-jdp)*86400; m = np.abs(t) <= WIN; t, jd, R, V, rr = t[m], jd[m], R[m], V[m], rr[m]
    rp = np.linalg.norm(cs(jdp)); vp = np.linalg.norm(cs(jdp,1))/86400
    latp = np.degrees(np.arcsin(cs(jdp)[2]/rp))
    altp = (rp - AE*(1-FE*np.sin(np.radians(latp))**2))/1000
    ip = np.argmin(rr)
    din, dout, vinf, ecc = asym_dirs(R[ip], V[ip])
    mass, area, acd, note = SC[n]
    vhat = V/np.linalg.norm(V,axis=1)[:,None]
    out = dict(label=LABEL[n], jd_perigee_tdb=jdp, alt_km=altp, lat_deg=latp, v_perigee=vp, vinf=vinf, ecc=ecc,
               dec_in=dec(din), dec_out=dec(dout), mass=mass, area=area, note=note)
    E = {}
    def record(name, adot, asym=None, trans=None):
        # adot = a.v (W/kg) for nonconservative or energy-rate; asym in J/kg
        cum = cumint(t, adot)
        E[name] = dict(asym=(cum[-1] if asym is None else asym)/vinf*1e3,
                       trans=(np.max(np.abs(cum))/vinf*1e3 if trans is None else trans))
    h = 1.0  # s
    # --- gravity field: J2 (static), degree-2 tesseral (triaxial bulge + spin), degree 2-20/2-50/2-60 ---
    for name, kw in [('J2 (zonal bulge, static)', dict(nmin=2,nmax=2,mmin=0,mmax=0)),
                     ('Zonals 2-50 (static)', dict(nmin=2,nmax=50,mmin=0,mmax=0)),
                     ('Deg-2 tesseral (triaxial bulge x spin)', dict(nmin=2,nmax=2,mmin=1)),
                     ('Geopotential 2-20 x spin', dict(nmin=2,nmax=20)),
                     ('Geopotential 2-50 x spin', dict(nmin=2,nmax=50)),
                     ('Geopotential 2-60 x spin', dict(nmin=2,nmax=60))]:
        U, dUdl = geopot(R, jd, Cnm, Snm, **kw)
        dEdt = OMEGA*dUdl            # dE/dt = -dU/dt|_r = +omega dU/dlambda_body
        # transient: a.v along track via numerical gradient of U along trajectory minus explicit time part
        dUdt_total = np.gradient(U, t)        # dU/dt along path = grad U . v + dU/dt|_r
        adotv = dUdt_total + dEdt * 1.0      # grad U . v = dU/dt_path - dU/dt|_r = dU/dt_path + omega dU/dl
        cum = cumint(t, adotv)
        E[name] = dict(asym=cumint(t, dEdt)[-1]/vinf*1e3, trans=np.max(np.abs(cum-cum[0]))/vinf*1e3)
    # --- Lense-Thirring (gravitomagnetic frame dragging): force perpendicular to v -> no work ---
    Jv = np.array([0,0,J_EARTH_PER_MASS])
    rn = rr[:,None]
    aLT = 2*GM/(C**2*rn**3)*(3/rn**2*np.cross(R,V)*(R@Jv)[:,None] + np.cross(V, Jv))
    # LT: write the numerical a.v (should be ~0) as asym, and integral of |a| as transient (deflection size)
    E['Lense-Thirring frame dragging'] = dict(asym=cumint(t, np.sum(aLT*V,1))[-1]/vinf*1e3,
                                              trans=cumint(t, np.linalg.norm(aLT,axis=1))[-1]*1e3)
    # Schwarzschild 1PN (static, conservative)
    vv = np.sum(V*V,1); rv = np.sum(R*V,1)
    aS = GM/(C**2*rn**3)*((4*GM/rn - vv[:,None])*R + 4*rv[:,None]*V)
    E['GR Schwarzschild (static)'] = dict(asym=0.0, trans=np.max(np.abs(cumint(t,np.sum(aS*V,1))))/vinf*1e3)
    # --- Sun and Moon ---
    _, RM = interp_body(f'horizons/{n}_MOON_fine.txt', jd); csM,_ = interp_body(f'horizons/{n}_MOON_fine.txt', jd)
    csS, RS = interp_body(f'horizons/{n}_SUN_fine.txt', jd)
    def U3(Rb, GMb, Rx):
        dd = Rb-Rx; rb_ = np.linalg.norm(Rb,axis=1)
        # tidal potential; the spatially constant GMb/|rb| term is removed (it exerts no force but varies in time)
        return GMb*(1/np.linalg.norm(dd,axis=1) - 1/rb_ - np.sum(Rx*Rb,1)/rb_**3)
    def a3(Rb, GMb, Rx):
        dd = Rb-Rx; return GMb*(dd/np.linalg.norm(dd,axis=1)[:,None]**3 - Rb/np.linalg.norm(Rb,axis=1)[:,None]**3)
    for name, csb, GMb in [('Moon third-body', csM, GM_MOON), ('Sun third-body', csS, GM_SUN)]:
        dUdt = (U3(csb(jd+h/86400), GMb, R) - U3(csb(jd-h/86400), GMb, R))/(2*h)
        av = np.sum(a3(csb(jd), GMb, R)*V,1)
        E[name] = dict(asym=-cumint(t,dUdt)[-1]/vinf*1e3, trans=np.max(np.abs(cumint(t,av)))/vinf*1e3,
                       window_gross=cumint(t,av)[-1]/vinf*1e3)
    # --- solid Earth tides (k2 = 0.30, elastic, aligned with Moon/Sun) ---
    k2 = 0.30
    def Utide(jdx):
        tot = 0
        for csb, GMb in ((csM,GM_MOON),(csS,GM_SUN)):
            Rb = csb(jdx); rb = np.linalg.norm(Rb,axis=1)
            cpsi = np.sum(R*Rb,1)/(rr*rb)
            tot = tot + k2*GMb*AE**5/(rb**3*rr**3)*(1.5*cpsi**2-0.5)
        return tot
    dUdt = (Utide(jd+h/86400)-Utide(jd-h/86400))/(2*h)
    E['Solid Earth tides (k2)'] = dict(asym=-cumint(t,dUdt)[-1]/vinf*1e3, trans=np.nan)
    # --- ocean tides: Acedo (arXiv:1611.08142) model, h_tide = 10 m upper bound, aligned with Moon ---
    Rgeo, htide = 6371e3, 10.0
    def Uoc(jdx, corot=False):
        if corot:
            b0 = csM(np.array([jdp]))[0]; b0 = b0/np.linalg.norm(b0)
            ang = era(jdx)-era(jdp); ca, sa = np.cos(ang), np.sin(ang)
            b = np.stack([ca*b0[0]-sa*b0[1], sa*b0[0]+ca*b0[1], np.full_like(ca,b0[2])],1)
        else:
            b = csM(jdx); b = b/np.linalg.norm(b,axis=1)[:,None]
        ct = np.sum(R*b,1)/rr
        return GM*Rgeo*htide/(5*rr**3)*(3*ct**2-1)   # U = G(C-A)/(2r^3)(3cos^2-1), C-A = (2/5) M Rgeo h
    E['Ocean tides (10 m bound, Moon-aligned)'] = dict(asym=-cumint(t,(Uoc(jd+h/86400)-Uoc(jd-h/86400))/(2*h))[-1]/vinf*1e3, trans=np.nan)
    E['Ocean tides (10 m, co-rotating extreme)'] = dict(asym=-cumint(t,(Uoc(jd+h/86400,True)-Uoc(jd-h/86400,True))/(2*h))[-1]/vinf*1e3, trans=np.nan)
    # --- atmospheric drag (estimate) ---
    wv = np.cross(np.array([0,0,OMEGA]), R); vrel = V - wv
    lat = np.arcsin(R[:,2]/rr); hkm = (rr - AE*(1-FE*np.sin(lat)**2))/1000
    adrag = -0.5*rho(hkm)[:,None]*(acd/mass)*np.linalg.norm(vrel,axis=1)[:,None]*vrel
    record('Atmospheric drag (estimate)', np.sum(adrag*V,1))
    # --- solar radiation pressure, with cylindrical shadow ---
    sdir = RS/np.linalg.norm(RS,axis=1)[:,None]; dsun = np.linalg.norm(RS-R,axis=1)
    away = (R-RS)/dsun[:,None]
    proj = np.sum(R*sdir,1); perp = np.linalg.norm(R - proj[:,None]*sdir,axis=1)
    lit = ~((proj<0)&(perp<AE))
    asrp = P_SUN*(AU/dsun)[:,None]**2*CR*area/mass*away
    av_lit = np.sum(asrp*V,1)*lit; av_all = np.sum(asrp*V,1)
    E['SRP (shadow part only)'] = dict(asym=(cumint(t,av_lit)[-1]-cumint(t,av_all)[-1])/vinf*1e3, trans=np.nan,
                                        window_gross=cumint(t,av_lit)[-1]/vinf*1e3, eclipse_min=float((~lit).sum()*0.5))
    # --- Earth albedo (0.29) and IR (240 W/m^2), radial from Earth (CERES EBAF global means) ---
    S0 = 1361.0*(AU/dsun)**2; rhat = R/rr[:,None]
    beta = np.arccos(np.clip(np.sum(rhat*sdir,1),-1,1))
    Falb = (2/3)*0.29*S0*(AE/rr)**2*(np.sin(beta)+(np.pi-beta)*np.cos(beta))/np.pi
    Fir = 240.0*(AE/rr)**2
    aalb = (CR*area/mass*Falb/C)[:,None]*rhat; air = (CR*area/mass*Fir/C)[:,None]*rhat
    record('Earth albedo pressure', np.sum(aalb*V,1)); record('Earth IR pressure', np.sum(air*V,1))
    amag = np.linalg.norm(aalb+air,axis=1)
    # upper bound: re-radiation of absorbed Earth light/IR (Lambertian 2/3 factor), pointed along-track at all times
    E['Spacecraft thermal re-emission (hot/cold) bound'] = dict(asym=(2/3)*cumint(t,amag*np.linalg.norm(V,axis=1))[-1]/vinf*1e3, trans=np.nan, signed=False)
    # --- geomagnetic Lorentz force on charged spacecraft (dipole IGRF-13, corotating plasma) ---
    g = igrf_dipole(EPOCH_YEAR[n]); gI = body_to_inertial_vec(np.tile(g,(len(jd),1)), jd)
    B = (AE/rr)[:,None]**3*(3*np.sum(gI*rhat,1)[:,None]*rhat - gI)
    Reff = np.sqrt(area/np.pi)
    for Vsc, nm in ((1000.0,'Lorentz force (1 kV charging bound)'),(10.0,'Lorentz force (10 V typical)')):
        q = 4*np.pi*8.8541878128e-12*Reff*Vsc
        aL = q/mass*np.cross(vrel, B)
        record(nm, np.sum(aL*V,1))
    # --- neutrinos (deliberate overestimates: DIS sigma/E extrapolated to MeV, full momentum absorption) ---
    a_sol = (F_SOLAR_NU*(AU/dsun)**2/C)*SIG_DIS*E_SOLAR_NU_GEV*NUC_PER_KG
    record('Solar neutrino push (overestimate)', a_sol*np.sum(away*V,1))
    a_atm = PHI_ATM*SIG_DIS*E_ATM_GEV*(E_ATM_GEV*5.344286e-19)*NUC_PER_KG
    record('Atmospheric neutrino push (bound)', a_atm*np.abs(np.sum(rhat*V,1)))
    a_geo = PHI_GEO*(AE/rr)**2*SIG_DIS*E_GEO_GEV*(E_GEO_GEV*5.344286e-19)*NUC_PER_KG
    record('Geoneutrino push (bound)', a_geo*np.sum(rhat*V,1))
    # --- graviton/gravitino handoff: two bounds; all lost neutrino energy assumed to push the craft ---
    a_sn = (F_SOLAR_NU*(AU/dsun)**2/C)*SN_LOSS_PER_M*SC_THICK*area/mass
    a_col = (F_SOLAR_NU*(AU/dsun)**2/C)*BOREXINO_FRAC/SUN_COLUMN
    record('Graviton/gravitino handoff (SN1987A bound)', a_sn*np.abs(np.sum(away*V,1)))
    record('Graviton/gravitino handoff (solar-column bound)', a_col*np.abs(np.sum(away*V,1)))
    # --- propagator check: point mass and full model from Horizons state at -6 h ---
    def rhs(tt_, y, full):
        r = y[:3]; v = y[3:]; rn_ = np.linalg.norm(r); a = -GM*r/rn_**3
        if full:
            jdx = jdp + tt_/86400
            for csb, GMb in ((csM,GM_MOON),(csS,GM_SUN)):
                Rb = csb(jdx); dd = Rb-r; a = a + GMb*(dd/np.linalg.norm(dd)**3 - Rb/np.linalg.norm(Rb)**3)
            eps = 2.0
            for k in range(3):
                dr = np.zeros(3); dr[k] = eps
                Up,_ = geopot((r+dr)[None], np.array([jdx]), Cnm, Snm, nmin=2, nmax=8)
                Um,_ = geopot((r-dr)[None], np.array([jdx]), Cnm, Snm, nmin=2, nmax=8)
                a[k] += (Up[0]-Um[0])/(2*eps)
            rs = csS(jdx); dsv = r-rs; ds = np.linalg.norm(dsv)
            sd = rs/np.linalg.norm(rs); pr = r@sd
            if not (pr<0 and np.linalg.norm(r-pr*sd)<AE):
                a = a + P_SUN*(AU/ds)**2*CR*area/mass*dsv/ds
        return np.concatenate([v,a])
    y0 = np.concatenate([R[0],V[0]])
    for full, nm in ((False,'pointmass'),(True,'pm+deg8+Sun+Moon+SRP')):
        sol = solve_ivp(rhs, (t[0],t[-1]), y0, args=(full,), method='DOP853', rtol=1e-11, atol=1e-6)
        yf = sol.y[:,-1]
        out[f'prop_{nm}_dr_km'] = float(np.linalg.norm(yf[:3]-R[-1])/1e3)
        out[f'prop_{nm}_dv_mm_s'] = float(np.linalg.norm(yf[3:]-V[-1])*1e3)
    # osculating V_inf in Horizons trajectory at -6h and +6h (contains all modeled forces + any fitted anomaly)
    vi0 = np.sqrt(V[0]@V[0]-2*GM/rr[0]); vi1 = np.sqrt(V[-1]@V[-1]-2*GM/rr[-1])
    out['horizons_vinf_change_mm_s'] = float((vi1-vi0)*1e3)
    out['effects'] = E
    res[n] = out
    print(n, f"alt {altp:.1f} km, Vinf {vinf/1e3:.4f} km/s, dec_in {out['dec_in']:.2f}, dec_out {out['dec_out']:.2f}")
json.dump(res, open('effects.json','w'), indent=1, default=float)

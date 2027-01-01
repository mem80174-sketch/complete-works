#!/usr/bin/env python3
"""DARK-GEARS core (). the project: 'the new force family balances dark matter and dark energy; the two feed each other like gears and keep spinning on their own power,
giving the uneven spread in space'. LABEL: HYPOTHESIS. Shared helpers for dark_gears.py and hybrids_blind.py.
Models: energy transfer Q = xi H rho_DE with vacuum DE (Q parallel to u_c, delta Q = 0 approximation); momentum transfer / dark scattering with a Simpson (2010, PRD 82, 083505)-form drag
Gamma = A (1+w) [rho_DE(a)/rho_DE0] H0/H(a) on the CDM velocity (Pourtsidou, Skordis & Copeland 2013 PRD 88, 083505 Type 3 = pure momentum transfer, same phenomenology class; the exact Type-3
coupling function is NOT reproduced). Growth: linear CDM+baryon equations integrated in ln a (RK4) from a = 0.02; sigma8 normalised to CAMB LCDM with fixed primordial amplitude.
Data: DESI DR2 BAO + Pantheon+ (STAT+SYS, M marginalised) + compressed Planck CMB (as light_driven_de.py) + S8 (DES Y6 3x2pt, KiDS-Legacy, HSC Y3) + eBOSS/BOSS fsigma8 (Alam et al. 2021 Table III)."""
import os, json, time, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
_src = open(os.path.join(HERE, "light_driven_de.py")).read().split("t0 = time.time()")[0]
G = {"__file__": os.path.join(HERE, "light_driven_de.py"), "__name__": "ldde_helpers"}; exec(compile(_src, "ldde_helpers", "exec"), G)
aa, la, de_shape, low_z, dist_all, rs_at, zstar, rd_fit, chi2_sn, DESI, CMB, TSC, ORAD_FAC, C, TF = (G[k] for k in "aa la de_shape low_z dist_all rs_at zstar rd_fit chi2_sn DESI CMB TSC ORAD_FAC C TF".split())
ZF, zsn, zhel, Csn, NB, NS = G["ZF"], G["zsn"], G["zhel"], G["Csn"], G["NB"], G["NS"]
# ---- verified external growth data ----
S8DATA = [("DES Y6 3x2pt (Abbott et al. 2026, arXiv:2601.14559, PRD accepted)", 0.789, 0.012),
          ("KiDS-Legacy cosmic shear (Wright et al. 2025, A&A; marginal mean 0.813 +- 0.018)", 0.813, 0.018),
          ("HSC Y3 cosmic shear 2PCF (Li et al. 2023, PRD 108, 123518; 0.769 +0.031 -0.034, symmetrised)", 0.769, 0.0325)]
S8ALT_HSC = ("HSC Y3 with DESI clustering-z recalibration (arXiv:2511.18134)", 0.805, 0.018)
FS8 = [(0.15, 0.53, 0.16), (0.38, 0.497, 0.045), (0.51, 0.459, 0.038), (0.70, 0.473, 0.041), (0.85, 0.315, 0.095), (1.48, 0.462, 0.045)]   # Alam et al. 2021 PRD 103, 083533 Table III (BAO+RSD)
# ---- sigma8 normalisation: CAMB LCDM grid at fixed ln(1e10 As) = 3.044, ns = 0.9649 (Planck 2018 base values, FROM MEMORY), mnu = 0.06 ----
GRIDF = os.path.join(HERE, "twin-results", "dg_sigma8_grid.json")
OCB = [0.134, 0.138, 0.142, 0.146, 0.150]; HH = [0.62, 0.655, 0.69, 0.725]; OBG = [0.0218, 0.0224, 0.0230]
def build_grid():
    import camb
    out = np.zeros((len(OCB), len(HH), len(OBG)))
    for i, ocb in enumerate(OCB):
        for j, h in enumerate(HH):
            for k, ob in enumerate(OBG):
                p = camb.set_params(H0=100 * h, ombh2=ob, omch2=ocb - ob, mnu=0.06, As=np.exp(3.044) * 1e-10, ns=0.9649, WantCls=False)
                p.set_matter_power(redshifts=[0.0], kmax=2.0); r = camb.get_results(p); out[i, j, k] = float(r.get_sigma8_0())
    json.dump(dict(OCB=OCB, HH=HH, OBG=OBG, s8=out.tolist()), open(GRIDF, "w"))
if not os.path.exists(GRIDF): build_grid()
_g = json.load(open(GRIDF)); from scipy.interpolate import RegularGridInterpolator
S8INT = RegularGridInterpolator((_g["OCB"], _g["HH"], _g["OBG"]), np.array(_g["s8"]), bounds_error=False, fill_value=None)
# ---- models ----
STD = dict(lcdm=0, w0wa=2, reaction=2, ent_rate=2, osc_rho=3)
NPAR = dict(clack_anti=4, clack_in=4, lcdm=0, w0wa=2, reaction=2, ent_rate=2, osc_rho=3, qvac=1, ds=2, bigrav=1, bigrav_ds=2, reaction_ds=3, osc_rho_ds=4, ent_rate_ds=3, qvac_ds=3)

def bigrav_f(Om, h, b):
    """SHADOW-GRAVITON self-acceleration (HYPOTHESIS): infinite-branch beta1-beta4 bigravity background (Koennig, Akrami, Amendola, Motta & Solomon 2014 PRD 90 124014, eqs 15-16, 28 with beta0=beta2=beta3=0).
    Units beta1 = 1, b = beta4/beta1 in (0, 2) (their stability range). 3 H^2 = 1/r + b r^2 ;  rho_tot = 1/r + b r^2 - 3 r ;  r -> infinity in the past (GR limit), de Sitter at b r^3 - 3 r^2 + 1 = 0.
    Perturbations are approximated by GR growth on this background (NOT the bigravity G_eff). Returns rho_DE_eff(a)/rho_DE_eff(1) on the grid."""
    Or = ORAD_FAC / h**2; Ode = 1 - Om - Or
    rs = np.roots([b, -3.0, 0.0, 1.0]); rs = rs[np.isreal(rs)].real; rds = rs.max()
    g = lambda r: 3 * r * r / (1 + b * r**3)
    lo, hi = rds * (1 + 1e-9), 1e6
    for _ in range(200):
        mid = np.sqrt(lo * hi)
        if g(mid) > Ode: lo = mid
        else: hi = mid
    r0 = np.sqrt(lo * hi); F = lambda r: 1 / r + b * r * r - 3 * r
    rho0 = F(r0); tgt = rho0 * (Om * aa**-3 + Or * aa**-4) / (Om + Or)
    lo = np.full_like(aa, r0 * (1 - 1e-12)); hi = np.maximum(10 * np.sqrt(np.maximum(tgt, 1.0) / b) + 10, 2 * r0)
    for _ in range(120):
        mid = np.sqrt(lo * hi); big = F(mid) < tgt; lo = np.where(big, mid, lo); hi = np.where(big, hi, mid)
    r = np.sqrt(lo * hi); E2 = (1 / r + b * r * r) / (1 / r0 + b * r0**2)
    return (E2 - Om * aa**-3 - Or * aa**-4) / Ode
def background(model, x):
    """returns dict: Om (today, cb), h, ob, f_eff(aa), ocb_early, rho_c(a) & rho_b(a) & rho_de(a) in units of rho_crit0, Gamma-prefactor function"""
    Om, h, ob = x[:3]; th = list(x[3:]); Or = ORAD_FAC / h**2; Ob = ob / h**2; Oc = Om - Ob; Ode = 1 - Om - Or
    A = 0.0; w_eff = None
    if model in STD or model in ("reaction_ds", "osc_rho_ds", "ent_rate_ds"):
        base = model.replace("_ds", ""); nb = STD[base]; f = de_shape(base, th[:nb], Om, h)
        if model.endswith("_ds"): A = th[nb]
        rc = Oc * aa**-3; rde = Ode * f; ocbE = Om * h**2
    elif model in ("qvac", "qvac_ds"):
        xi = th[0]; rde = Ode * aa**(-xi); ce = Oc - xi / (3 - xi) * Ode; rc = ce * aa**-3 + xi / (3 - xi) * Ode * aa**(-xi); ocbE = (Ob + ce) * h**2
        if model == "qvac_ds": w_c = th[1]; A = th[2]
        f = (Ob * aa**-3 + rc + rde - Om * aa**-3) / Ode
    elif model in ("clack_anti", "clack_in"):
        # CLACKER (project, HYPOTHESIS): rho_DE(t) = Ode [1 + A sin(2 pi t/P + phi)] / [1 + A sin(2 pi t0/P + phi)]; the matter sector takes the OPPOSITE (anti, energy-conserving exchange)
        # or the SAME (in-phase) excursion, delayed by a constant lag L (Gyr): rho_c = Oc a^-3 -/+ delta(t - L), delta = rho_DE - Ode
        A, P, phi, L = th; sfn = lambda t: 1 + A * np.sin(2 * np.pi * t / P + phi); s0 = sfn(TF[-1])
        dl = Ode * (sfn(TF) / s0 - 1); rde = Ode + dl; dlag = Ode * (sfn(np.maximum(TF - L, 0.0)) / s0 - 1) - Ode * (sfn(np.maximum(TF[-1] - L, 0.0)) / s0 - 1)
        sg = -1.0 if model == "clack_anti" else 1.0; rc = Oc * aa**-3 + sg * dlag; ocbE = Om * h**2
        f = (Ob * aa**-3 + rc + rde - Om * aa**-3) / Ode
    elif model == "ds":
        w, A = th; f = aa ** (-3 * (1 + w)); rc = Oc * aa**-3; rde = Ode * f; ocbE = Om * h**2
    elif model in ("bigrav", "bigrav_ds"):
        f = bigrav_f(Om, h, th[0]); rc = Oc * aa**-3; rde = Ode * f; ocbE = Om * h**2
        if model == "bigrav_ds": A = th[1]
    else: raise ValueError(model)
    # effective (1+w) of the DE background for the drag: -(1/3) dln rho_de / dln a
    lr = np.log(np.maximum(rde, 1e-300)); onepw = -np.gradient(lr, la) / 3.0
    if model == "qvac_ds": onepw = np.full_like(aa, 1 + w_c)
    return dict(Om=Om, h=h, ob=ob, Ob=Ob, Or=Or, f=f, rc=rc, rde=rde, ocbE=ocbE, A=A, onepw=onepw, Ode=Ode, xi=(th[0] if model.startswith("qvac") else 0.0), clack=model.startswith("clack"))
def valid(model, x):
    Om, h, ob = x[:3]; th = x[3:]
    if not (0.1 < Om < 0.6 and 0.5 < h < 0.9 and 0.018 < ob < 0.027): return False
    if model == "w0wa" and not (-3 < th[0] < 1 and -5 < th[1] < 3): return False
    if model.startswith("ent_rate") and not (-3 < th[0] < 3): return False
    if model.startswith("osc_rho") and not (0 <= th[0] < 0.95 and 0.5 < th[1] < 40): return False
    if model.startswith("reaction") and not (0.05 < th[0] < 200 and -3 < th[1] < 1.5): return False
    if model.startswith("qvac") and not (-1.5 < th[0] < 1.5): return False
    if model == "qvac_ds" and not (-1.5 < th[1] < -0.5): return False
    if model == "ds" and not (-1.5 < th[0] < -0.5): return False
    if model.startswith("bigrav") and not (0.02 < th[0] < 1.98): return False
    if model.endswith("ds") and not (0 <= x[-1] < 300): return False
    if model.startswith("clack") and not (0 <= th[0] < 0.5 and 1.0 < th[1] < 40 and 0 <= th[3] < 6): return False
    return True
NSTEP = 240; LA0 = np.log(0.02); LGRID = np.linspace(LA0, 0.0, NSTEP + 1)
def growth(bg):
    """RK4 in ln a; returns sigma8-normalisation ratio pieces: delta_m(a) and f(a) on LGRID"""
    E2 = bg["Ob"] * aa**-3 + bg["rc"] + bg["rde"] + bg["Or"] * aa**-4; lnH = 0.5 * np.log(E2); dlnH = np.gradient(lnH, la)
    q = np.zeros_like(aa)
    if bg["xi"] != 0.0: q = bg["xi"] * bg["rde"] / np.maximum(bg["rc"], 1e-30)
    if bg.get("clack"): q = (np.gradient(bg["rc"], la) + 3 * bg["rc"]) / np.maximum(bg["rc"], 1e-30)
    Gam = bg["A"] * bg["onepw"] * (bg["rde"] / bg["Ode"]) / np.sqrt(E2)
    Oc_a = bg["rc"] / E2; Ob_a = bg["Ob"] * aa**-3 / E2
    half = np.linspace(LA0, 0.0, 2 * NSTEP + 1)
    I = lambda arr: np.interp(half, la, arr)
    dH, qq, GG, Oca, Oba = I(dlnH), I(q), I(Gam), I(Oc_a), I(Ob_a)
    def rhs(i, y):
        dc, Tc, db, Tb = y; src = 1.5 * (Oca[i] * dc + Oba[i] * db); fr = 2.0 + dH[i]
        return np.array([-Tc - qq[i] * dc, -Tc * fr - src - GG[i] * Tc, -Tb, -Tb * fr - src])
    a0 = 0.02; y = np.array([a0, -a0, a0, -a0]); hstep = (0.0 - LA0) / NSTEP; out = [y.copy()]
    for n in range(NSTEP):
        i = 2 * n; k1 = rhs(i, y); k2 = rhs(i + 1, y + 0.5 * hstep * k1); k3 = rhs(i + 1, y + 0.5 * hstep * k2); k4 = rhs(i + 2, y + hstep * k3)
        y = y + hstep / 6 * (k1 + 2 * k2 + 2 * k3 + k4); out.append(y.copy())
    out = np.array(out); ag = np.exp(LGRID); rcg = np.interp(LGRID, la, bg["rc"]); rbg = bg["Ob"] * ag**-3
    dm = (rcg * out[:, 0] + rbg * out[:, 2]) / (rcg + rbg); ddm = (rcg * (-out[:, 1] - np.interp(LGRID, la, q) * out[:, 0]) + rbg * (-out[:, 3])) / (rcg + rbg)
    return dm, ddm / dm
def sigma8_of(model, x, bg):
    dm, fg = growth(bg)
    bl = background("lcdm", [bg["ocbE"] / bg["h"]**2, bg["h"], bg["ob"]]); dl, _ = growth(bl)
    s80 = float(S8INT([[bg["ocbE"] + 0.000644, bg["h"], bg["ob"]]])[0]) * dm[-1] / dl[-1]
    return s80, dm, fg
def predictions(model, x):
    bg = background(model, x); f = bg["f"]
    if np.any(~np.isfinite(f)) or np.any(bg["rc"] <= 0): return None
    chi, E = dist_all(bg["Om"], bg["h"], f); lz = low_z(bg["Om"], bg["h"], f)
    rd = rd_fit(bg["ob"], bg["ocbE"]); bao = np.empty(len(DESI["z"]))
    for i, (z, qq) in enumerate(zip(DESI["z"], DESI["q"])):
        DM = np.interp(z, ZF, lz[0]); DH = C / (100 * bg["h"] * np.interp(z, ZF, lz[1]))
        bao[i] = DM / rd if qq == "DM_over_rs" else DH / rd if qq == "DH_over_rs" else (z * DM**2 * DH) ** (1 / 3) / rd
    om = bg["ocbE"]; zs = zstar(bg["ob"], om); DMs = np.interp(np.log(1 / (1 + zs)), la, chi); ts = TSC * 100 * rs_at(bg["Om"], bg["h"], bg["ob"], E, zs) / DMs
    s80, dm, fg = sigma8_of(model, x, bg); S8 = s80 * np.sqrt(bg["Om"] / 0.3)
    fs8 = np.array([np.interp(np.log(1 / (1 + z)), LGRID, fg * dm) / dm[-1] * s80 for z, _, _ in FS8])
    return dict(lz=lz, bao=bao, ts=ts, ob=bg["ob"], ocb=om, S8=S8, s80=s80, fs8=fs8)
def chi2(model, x, data=None, s8set=None):
    if not valid(model, x): return 1e9
    try: P = predictions(model, x)
    except Exception: return 1e9
    if P is None or not np.isfinite(P["S8"]): return 1e9
    D = data or {}
    r = D.get("bao", DESI["v"]) - P["bao"]; c2 = float(r @ DESI["icov"] @ r)
    c2 += chi2_sn(x[0], x[1], P["lz"], D.get("sn"))
    cm = D.get("cmb", dict(ts=CMB["ts"], ob=CMB["ob"], ocb=CMB["ocb"]))
    c2 += ((P["ts"] - cm["ts"][0]) / CMB["ts"][1]) ** 2 + ((P["ob"] - cm["ob"][0]) / CMB["ob"][1]) ** 2 + ((P["ocb"] - cm["ocb"][0]) / CMB["ocb"][1]) ** 2
    for i, (_, v, s) in enumerate(s8set or S8DATA): c2 += ((D.get("s8", [d[1] for d in (s8set or S8DATA)])[i] - P["S8"]) / s) ** 2
    fo = D.get("fs8", np.array([d[1] for d in FS8])); c2 += float(np.sum(((fo - P["fs8"]) / np.array([d[2] for d in FS8])) ** 2))
    return c2
NDAT = NB + NS + 3 + len(S8DATA) + len(FS8)
def bic(c2, k): return c2 + k * np.log(NDAT)
from scipy.optimize import minimize
def fit(model, starts, data=None, fixed=None, maxiter=2500):
    best = (1e18, None)
    for s in starts:
        if fixed:   # dict index->value
            free = [i for i in range(len(s)) if i not in fixed]
            def fn(y): z = np.array(s, float); z[free] = y; [z.__setitem__(i, v) for i, v in fixed.items()]; return chi2(model, z, data)
            r = minimize(fn, np.array(s, float)[free], method="Nelder-Mead", options=dict(xatol=1e-5, fatol=1e-3, maxiter=maxiter))
            z = np.array(s, float); z[free] = r.x; [z.__setitem__(i, v) for i, v in fixed.items()]
        else:
            r = minimize(lambda y: chi2(model, y, data), s, method="Nelder-Mead", options=dict(xatol=1e-5, fatol=1e-3, maxiter=maxiter)); z = r.x
        if r.fun < best[0]: best = (float(r.fun), np.asarray(z).tolist())
    return best
def mock(model, x, rng):
    P = predictions(model, x)
    bao = P["bao"] + rng.multivariate_normal(np.zeros(NB), DESI["cov"])
    DM = np.interp(zsn, ZF, P["lz"][0]); sn = 5 * np.log10((1 + zhel) * DM) + 25 - 19.25 + rng.multivariate_normal(np.zeros(NS), Csn)
    cmb = dict(ts=(P["ts"] + rng.normal() * CMB["ts"][1], 0), ob=(P["ob"] + rng.normal() * CMB["ob"][1], 0), ocb=(P["ocb"] + rng.normal() * CMB["ocb"][1], 0))
    s8 = [P["S8"] + rng.normal() * d[2] for d in S8DATA]; fs8 = P["fs8"] + rng.normal(size=len(FS8)) * np.array([d[2] for d in FS8])
    return dict(bao=bao, sn=sn, cmb=cmb, s8=s8, fs8=np.asarray(fs8))

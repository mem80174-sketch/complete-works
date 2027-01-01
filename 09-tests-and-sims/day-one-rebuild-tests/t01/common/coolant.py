"""Shared single-phase liquid cold-plate physics for the t01 pilot tests.
Plain first-order engineering relations only. Every coefficient is a published correlation or a stated assumption.
Sources:
  Shah and London (1978) rectangular-duct fRe and Nu_T polynomials.
  Hagenbach / developing-flow excess pressure loss K_inf (Shah and London), entry/exit losses Kc+Ke assumed 1.0 (swept).
  Thermal entry: Hausen-type Nu = Nu_fd + 0.03 Gz /(1+0.016 Gz^(2/3)) (Gz = Dh Re Pr / L), a public approximation.
  Turbulent: Gnielinski with Petukhov friction.
  Fin efficiency: straight fin, adiabatic tip, tanh(mH)/(mH).
  Tube-bank (pin) flow: Zukauskas (1972) Nu and Euler-number relations for staggered banks (round pins).
Fluid properties: see FLUIDS below (sources in each entry).
"""
import math

FLUIDS = {
 # name: rho kg/m3, mu Pa s, k W/mK, cp J/kgK, beta 1/K, source
 'water_35C': dict(rho=994.0, mu=7.19e-4, k=0.623, cp=4178.0, beta=3.4e-4, src='IAPWS water at 35 C (public tables)'),
 'PG25_35C':  dict(rho=1012.5, mu=1.5417e-3, k=0.4814, cp=3956.7, beta=4.0e-4, src='fluidprops.com 25% propylene glycol table, 35 C row; beta assumed'),
 'mineral_oil_40C': dict(rho=850.0, mu=8.5e-3, k=0.13, cp=1900.0, beta=7.0e-4, src='typical light mineral (transformer-class) oil, 10 cSt at 40 C; assumed typical values'),
 'fluoro_dielectric_25C': dict(rho=1700.0, mu=1.19e-3, k=0.065, cp=1100.0, beta=1.3e-3, src='typical single-phase fluorinated dielectric class; assumed typical values'),
 'diesel_ULSD_20C': dict(rho=830.0, mu=830*3.614e-6, k=0.14, cp=2050.0, beta=8.3e-4, src='the fuel table ( run, sourced to public diesel tables)'),
 'HVO_40C': dict(rho=780.0, mu=780*3.0e-6, k=0.14, cp=2050.0, beta=8.3e-4, src='the fuel table; k, cp assumed diesel'),
 'methanol_20C': dict(rho=791.0, mu=791*0.746e-6, k=0.20, cp=2530.0, beta=1.2e-3, src='the fuel table (public methanol tables)'),
}
METALS = {'Cu': 390.0, 'Al': 200.0, 'Si': 148.0}
# Rule for how much of a tall channel's flow picks up heat (same on both sides of every comparison):
#  'all'   : all flow mixes (classic lumped model; flatters very tall fins)
#  'eta'   : active fraction = fin efficiency (harsh)
#  'three' : active fraction = min(1, 3/(m H)), the height where fin excess temperature falls to about 5% (default)
ACTIVE = {'rule': 'three'}
def active_frac(eta, mH):
    r = ACTIVE['rule']
    if r == 'all': return 1.0
    if r == 'eta': return min(1.0, eta)
    return min(1.0, 3.0/mH) if mH > 0 else 1.0

def Pr(f): return f['mu']*f['cp']/f['k']

def rect_fRe_Nu(alpha):
    a = min(alpha, 1/alpha) if alpha > 0 else 0.0
    fre = 96*(1-1.3553*a+1.9467*a**2-1.7012*a**3+0.9564*a**4-0.2537*a**5)
    nuT = 7.541*(1-2.610*a+4.970*a**2-5.119*a**3+2.702*a**4-0.548*a**5)
    kinf = 0.6796+1.2197*a+3.3089*a**2-9.5921*a**3+8.9089*a**4-2.9959*a**5
    return fre, nuT, kinf

def channel(f, g, H, L, u, KcKe=1.0, hmul=1.0, fmul=1.0):
    """One rectangular channel gap g, height H, length L, mean velocity u. Returns h, dp, Re, Dh."""
    Dh = 2*g*H/(g+H); Re = f['rho']*u*Dh/f['mu']; pr = Pr(f)
    fre, nuT, kinf = rect_fRe_Nu(g/H)
    if Re <= 2300:
        Gz = Dh*Re*pr/L
        Nu = nuT + 0.03*Gz/(1+0.016*Gz**(2/3))
        dp = fmul*fre*f['mu']*L*u/(2*Dh**2) + (kinf+KcKe)*0.5*f['rho']*u*u
    else:
        fr = (0.790*math.log(Re)-1.64)**-2
        Nu = (fr/8)*(Re-1000)*pr/(1+12.7*math.sqrt(fr/8)*(pr**(2/3)-1))
        dp = fmul*fr*L/Dh*0.5*f['rho']*u*u + KcKe*0.5*f['rho']*u*u
    return hmul*Nu*f['k']/Dh, dp, Re, Dh

def fin_eta(h, kf, t, H):
    m = math.sqrt(2*h/(kf*t)); x = m*H
    return math.tanh(x)/x if x > 1e-12 else 1.0

def plate_fin_block(f, g, t, H, L, W, Q, kf=390.0, KcKe=1.0, n_par=1, bypass_c=0.0, hmul=1.0, fmul=1.0):
    """Plate-fin field, footprint W (across flow) x L*n_par (n_par=2: centre inlet split flow, each half length L).
    Q total volumetric flow m3/s. bypass_c: clearance gap over the fin tips (m) carrying bypass flow (no fin contact).
    Returns dict with R_fluid (K/W, max-point: 1/(mdot cp) + 1/(h A_eff)), dp (Pa), P_hyd (W)."""
    N = max(1, int(W/(g+t)))
    Qs = Q/n_par  # flow per section
    if bypass_c <= 0:
        uf = Qs/(N*g*H); h, dp, Re, Dh = channel(f, g, H, L, uf, KcKe, hmul, fmul)
        eta = fin_eta(h, kf, t, H); A_eff = N*L*(g + 2*H*eta)*n_par
        # only the part of the channel height next to the thermally active fin length picks up heat; flow above it
        # leaves nearly cold (same rule on both sides). Active fraction = eta (1 for short fins).
        mcp = f['rho']*f['cp']*Q*active_frac(eta, math.sqrt(2*h/(kf*t))*H)
        return dict(R_fluid=1/mcp + 1/(h*A_eff), dp=dp, P_hyd=dp*Q, h=h, eta=eta, Re=Re, N=N, u=uf, bypass_frac=0.0, R_cal=1/mcp, R_conv=1/(h*A_eff), A_eff=A_eff)
    # split Qs between fin channels and tip bypass at equal dp (solve by bisection on dp)
    def flows(dp):
        lo, hi = 0.0, 50.0
        for _ in range(80):
            u = 0.5*(lo+hi); _, d, _, _ = channel(f, g, H, L, u, KcKe, hmul, fmul)
            lo, hi = (u, hi) if d < dp else (lo, u)
        uf = 0.5*(lo+hi); qf = uf*g*H*N
        qb = 0.0
        if bypass_c > 0:
            lo, hi = 0.0, 50.0
            for _ in range(80):
                u = 0.5*(lo+hi); _, d, _, _ = channel(f, bypass_c, W, L, u, KcKe)
                lo, hi = (u, hi) if d < dp else (lo, u)
            qb = 0.5*(lo+hi)*bypass_c*W
        return uf, qf, qb
    lo, hi = 1e-3, 5e6
    for _ in range(100):
        dp = math.sqrt(lo*hi); uf, qf, qb = flows(dp)
        lo, hi = (dp, hi) if qf+qb < Qs else (lo, dp)
    dp = math.sqrt(lo*hi); uf, qf, qb = flows(dp)
    h, _, Re, Dh = channel(f, g, H, L, uf, KcKe, hmul, fmul)
    eta = fin_eta(h, kf, t, H)
    A_eff = N*L*(g + 2*H*eta)*n_par
    mcp_fin = f['rho']*f['cp']*qf*n_par*active_frac(eta, math.sqrt(2*h/(kf*t))*H)
    mcp_all = f['rho']*f['cp']*Q
    # bypass fluid mixes only at the outlet; the heat goes into the fin-channel flow. Max-point resistance:
    R = 1/mcp_fin + 1/(h*A_eff)
    return dict(R_fluid=R, dp=dp, P_hyd=dp*Q, h=h, eta=eta, Re=Re, N=N, u=uf, bypass_frac=qb/(qf+qb) if qf+qb>0 else 0, R_cal=1/mcp_fin, R_conv=1/(h*A_eff), A_eff=A_eff)

def pin_bank(f, d, ST, SL, H, L, W, Q, kf=390.0, ellip_h=1.0, ellip_dp=1.0):
    """Staggered round pin-fin bank (Zukauskas), pins diameter d, transverse pitch ST, longitudinal pitch SL,
    height H, flow length L, width W. ellip_h / ellip_dp: multipliers for an elliptical pin relative to round (ASSUMED, swept)."""
    A_front = W*H; V = Q/A_front
    SD = math.sqrt(SL**2+(ST/2)**2)
    Vmax = V*ST/(ST-d) if SD >= (ST+d)/2 else V*ST/(2*(SD-d))
    Re = f['rho']*Vmax*d/f['mu']; pr = Pr(f)
    if Re < 1e3: C, m = 0.90, 0.40   # Zukauskas staggered, Re 10..1e3 (Incropera table 7.5 uses 0.90 / 0.40 for 10-100; 0.51/0.5 for 100-1e3 approx by single-cylinder)
    if 100 <= Re < 1e3: C, m = 0.51, 0.50
    if 1e3 <= Re < 2e5: C, m = 0.35*(ST/SL)**0.2, 0.60
    Nu = C*Re**m*pr**0.36
    h = Nu*f['k']/d*ellip_h
    NL = max(1, int(L/SL))
    # Euler number per row, staggered, simple public fit (Zukauskas chart, a = ST/d about 1.25..2.5): Eu ~ 0.25 + 118/Re for 1e1<Re<1e3 (approx), 0.3 for higher
    Eu = 0.3 + 30.0/Re**0.75
    dp = NL*Eu*0.5*f['rho']*Vmax**2*ellip_dp
    # fin efficiency of a pin, adiabatic tip
    mpin = math.sqrt(4*h/(kf*d)); eta = math.tanh(mpin*H)/(mpin*H)
    npins = (W/ST)*(L/SL)
    A_eff = npins*(math.pi*d*H*eta) + (W*L - npins*math.pi*d*d/4)
    mcp = f['rho']*f['cp']*Q
    return dict(R_fluid=1/mcp + 1/(h*A_eff), dp=dp, P_hyd=dp*Q, h=h, eta=eta, Re=Re, R_cal=1/mcp, R_conv=1/(h*A_eff))

def base_R(tb, kb, A_src, A_base, R_tim_area=5e-6):
    """Base conduction plus spreading (Lee, Song, Au, Moran 1995 closed form) plus TIM. R_tim_area in m2K/W (5 mm2K/W assumed)."""
    a = math.sqrt(A_src/math.pi); b = math.sqrt(A_base/math.pi)
    eps = a/b; tau = tb/b
    R_1d = tb/(kb*A_base)
    # spreading: needs a film coefficient on the far side; use Bi from the fluid side later; here return conduction+TIM pieces
    return dict(R_tim=R_tim_area/A_src, R_1d=R_1d, eps=eps, tau=tau, a=a, b=b)

def spreading_R(a, b, t, k, h_eff):
    """Lee et al. 1995 spreading resistance (circular source radius a on circular plate radius b, thickness t, far-side h_eff)."""
    eps = a/b; tau = t/b; Bi = h_eff*b/k
    lam = math.pi + 1/(math.sqrt(math.pi)*eps)
    phi = (math.tanh(lam*tau)+lam/Bi)/(1+lam/Bi*math.tanh(lam*tau))
    psi_max = (eps*tau)/math.sqrt(math.pi) + (1/math.sqrt(math.pi))*(1-eps)*phi
    return psi_max/(k*a*math.sqrt(math.pi)) , t/(k*math.pi*b*b)  # (R_spread_max, R_1d)

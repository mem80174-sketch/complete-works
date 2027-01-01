"""Corrected cold-plate physics for the review of the pilot tests.
One shared solver for every fin shape, so all shapes are compared on the same basis."""
import math, numpy as np

FLUIDS = {
 'water_35C': dict(rho=994.0, mu=7.19e-4, k=0.623, cp=4178.0, beta=3.4e-4),
 'water_20C': dict(rho=998.2, mu=1.002e-3, k=0.598, cp=4182.0, beta=2.1e-4),
 'water_27C': dict(rho=996.5, mu=8.5e-4, k=0.610, cp=4180.0, beta=2.8e-4),
 'PG25_35C':  dict(rho=1012.5, mu=1.5417e-3, k=0.4814, cp=3956.7, beta=4.0e-4),
 'mineral_oil_40C': dict(rho=850.0, mu=8.5e-3, k=0.13, cp=1900.0, beta=7.0e-4),
 'fluoro_dielectric_25C': dict(rho=1700.0, mu=1.19e-3, k=0.065, cp=1100.0, beta=1.3e-3),
 'diesel_ULSD_20C': dict(rho=830.0, mu=830*3.614e-6, k=0.14, cp=2050.0, beta=8.3e-4),
 'HVO_40C': dict(rho=780.0, mu=780*3.0e-6, k=0.14, cp=2050.0, beta=8.3e-4),
 'methanol_20C': dict(rho=791.0, mu=791*0.746e-6, k=0.20, cp=2530.0, beta=1.2e-3),
 'air_25C': dict(rho=1.184, mu=1.849e-5, k=0.0255, cp=1007.0, beta=3.4e-3),
}
def Pr(f): return f['mu']*f['cp']/f['k']

def rect(alpha):
    a = min(alpha, 1/alpha)
    fre = 96*(1-1.3553*a+1.9467*a**2-1.7012*a**3+0.9564*a**4-0.2537*a**5)
    nuT = 7.541*(1-2.610*a+4.970*a**2-5.119*a**3+2.702*a**4-0.548*a**5)
    kinf = 0.6796+1.2197*a+3.3089*a**2-9.5921*a**3+8.9089*a**4-2.9959*a**5
    return fre, nuT, kinf

def duct_friction(Re, fre_lam):
    """Darcy friction factor, laminar or Petukhov turbulent."""
    if Re <= 2300: return fre_lam/Re
    return (0.790*math.log(Re)-1.64)**-2

def gnielinski(Re, pr):
    fr = (0.790*math.log(Re)-1.64)**-2
    return (fr/8)*(Re-1000)*pr/(1+12.7*math.sqrt(fr/8)*(pr**(2/3)-1))

# ---------------------------------------------------------------- fin fields
# A field is a dict describing one fin shape over width W and flow length L.
# field(...) returns: h (W/m2K on projected area), dp (Pa), Re, valid (bool),
#   kA (W/K per m length: conduction cross-section * k), perim (m of fin surface per m length),
#   floor (m of floor per m length), H, u.

def plain(f, g, t, H, L, W, Q, kf=390.0, N=None, hm=1.0, fm=1.0, entry=True):
    N = max(1, int(W/(g+t))) if N is None else N
    u = Q/(N*g*H); Dh = 2*g*H/(g+H); Re = f['rho']*u*Dh/f['mu']; pr = Pr(f)
    fre, nuT, kinf = rect(g/H)
    if Re <= 2300:
        Gz = Dh*Re*pr/L
        Nu = nuT + (0.0668*Gz/(1+0.04*Gz**(2/3)) if entry else 0.0)
        xp = L/(Re*Dh)
        # developing excess loss: approaches K_inf for long ducts (Shah 1978 form)
        K = (3.44/math.sqrt(xp) - fre + (fre + kinf/xp - 3.44/math.sqrt(xp))/(1+0.00021/xp**2))*xp if entry else 0.0
        dp = fm*fre*f['mu']*L*u/(2*Dh**2) + max(K, 0.0)*0.5*f['rho']*u*u
    else:
        Nu = gnielinski(Re, pr); dp = fm*duct_friction(Re, fre)*L/Dh*0.5*f['rho']*u*u
    return dict(h=hm*Nu*f['k']/Dh, dp=dp, Re=Re, valid=True, kA=kf*t*N, perim=2*H*N, floor=g*N, H=H, u=u, N=N)

def wavy_shi(f, g, t, H, L, W, Q, gam, zeta, kf=390.0, N=None):
    """Shi, Lin, Jog, Manglik 2021 sinusoidal wavy plate-fin. Air data, Pr 0.71."""
    N = max(1, int(W/(g+t))) if N is None else N
    u = Q/(N*g*H); Dh = 2*g*H/(g+H); Re = f['rho']*u*Dh/f['mu']; pr = Pr(f)
    a = g/H
    valid = (50 <= Re <= 4000) and 0.11 <= a <= 0.28 and 0.13 <= gam <= 0.27 and 0.13 <= zeta <= 0.37
    fre, nuT, _ = rect(a)
    Sw = math.pi*Re*math.sqrt(2*gam*zeta/(a+1))
    kap = 1+0.11*gam+2.04*gam**2-0.85*gam**3
    fl = fre/4/Re*kap*(1+0.6*Sw**0.58*gam**1.27*zeta**0.45)
    jl = nuT/(Re*pr**(1/3))*kap*(1+0.2*Sw**0.23*gam**0.90*zeta**0.15)
    ft = 0.1268*Re**-0.3*kap*(1+884*Sw**0.11*gam**2.8*zeta**1.2)
    jt = 0.023*Re**-0.2*kap*(1+274*Sw**-0.34*gam**1.11*zeta**0.74)
    fr_ = 33.1*Sw**-0.14*a**-0.07*gam**2.2*zeta**0.98
    jr = 0.32*Sw**-0.17*a**-0.13*gam**0.89*zeta**0.38
    ff = (fl**5 + (fr_**-10+ft**-10)**-0.5)**0.2
    jj = (jl**10 + (jr**-20+jt**-20)**-0.5)**0.1
    Nu = jj*Re*pr**(1/3)
    dp = 4*ff*L/Dh*0.5*f['rho']*u*u
    return dict(h=Nu*f['k']/Dh, dp=dp, Re=Re, valid=valid, kA=kf*t*N*kap, perim=2*H*N, floor=g*N, H=H, u=u, N=N)

def wavy_tang(f, L, W, Q, alpha, kf=390.0):
    """Tang et al. 2025 wavy microchannel in water. One geometry only: S 500 um, Hz 256.6 um, W 280 um, wavelength 2 mm."""
    g, H, t = 500e-6, 256.6e-6, 280e-6
    N = max(1, int(W/(g+t))); u = Q/(N*g*H); Dh = 2*g*H/(g+H); Re = f['rho']*u*Dh/f['mu']; pr = Pr(f)
    valid = 60 <= Re <= 1000 and 0.125 <= alpha <= 0.25 and 5.2 <= pr <= 6.8
    kap = 1+0.11*alpha+2.04*alpha**2-0.85*alpha**3
    Nu = 2.841*alpha**0.534*Re**0.473; fd = 17.213*alpha**0.492*Re**-0.517
    dp = fd*L*kap/Dh*0.5*f['rho']*u*u
    return dict(h=Nu*f['k']/Dh, dp=dp, Re=Re, valid=valid, kA=kf*t*N*kap, perim=2*H*N*kap, floor=g*N*kap, H=H, u=u, N=N)

_T5 = [(-345.50,1.00033743,345.5969,0.0651851,-0.00681313,-0.9987),(4421.93,1.00032627,-4423.93,-0.367102,0.020911319,3.76899),
       (-4091.5,0.00026439,0.820411,-0.282540,0.017530123,4095.36),(1356.77,1.00001750,-1356.95,-0.049099,-0.00012869,-3.1953)]
_T6 = [(50.1014,-46.8119,1.06548,-0.0633,0.07918,1.06718,-8.5546),(18.2244,-24.6789,0.76276,0.07360,-0.3988,-0.8820,10.3469),
       (-11.656,0.000139,-6.7022,0.01874,0.29932,18.3093),(1.4508e-18,-21.3283,45.7714,0.03263,-3.6445,-47.141)]
GRESPAN_LAM = {'k4': 'l'}   # sensitivity switch for the one coefficient term read from trends

def grespan(x, l, Re):
    """Grespan et al. 2024 response surfaces. x = pitch/height, l = offset length/height, Re based on height."""
    lg = math.log10
    b = [k[0]*x**k[1]+k[2]*x+k[3]*lg(l)+k[4]*l+k[5] for k in _T5]
    sx = 0.5*(1+math.tanh((x-0.166)/1.1)); Rt = sx*350+(1-sx)*750
    s = 0.5*(1+math.tanh((lg(Re)-lg(Rt))/0.08))
    fd = 10**(s*(b[2]*lg(Re)**-0.48+b[3]) + (1-s)*(b[0]*lg(Re)+b[1]))
    v4 = l if GRESPAN_LAM['k4'] == 'l' else x
    d1, d2 = [k[0]*x+k[1]*x**k[2]+k[3]*v4+k[4]*lg(l)+k[5]*lg(x)*lg(l)+k[6] for k in _T6[:2]]
    d3, d4 = [k[0]*x**k[1]+k[2]*l**k[3]+k[4]*lg(l)+k[5] for k in _T6[2:]]
    j = 10**(s*(d3*lg(Re)**2+d4) + (1-s)*(d1*lg(Re)**0.2+d2))
    n = (0.259*l**(-1/3)+0.072)*lg(x)+0.044*lg(l)+0.569
    return fd, j, n

def offset_grespan(f, xs, ls, H, L, W, Q, kf=390.0, tmin=0.0, N=None):
    t = 0.017*H; p = xs*H; g = p-t
    N = max(1, int(W/p)) if N is None else N
    Hc = H-t
    u = Q/(N*g*Hc); Re = f['rho']*u*H/f['mu']; pr = Pr(f)
    # Grespan's data pairs: oil (Pr 190) at Re 50-500, water (Pr 7) at Re 1000-3000, air at Re 2000-12000
    pair = (pr >= 50 and Re <= 500) or (4 <= pr <= 20 and 1000 <= Re <= 3000) or (pr < 1 and Re >= 2000)
    valid = pair and 50 <= Re <= 12000 and 0.166 <= xs <= 1.966 and 0.3 <= ls <= 18.75 and 0.71 <= pr <= 190 and t >= tmin-1e-12
    fd, j, n = grespan(xs, ls, min(max(Re, 20.0), 30000.0))
    Nu = j*Re*pr**n
    dp = fd*L/H*0.5*f['rho']*u*u
    # reference area includes the leading and trailing edges
    perim = 2*Hc*N*(1+t/(ls*H))
    return dict(h=Nu*f['k']/H, dp=dp, Re=Re, valid=valid, kA=kf*t*N, perim=perim, floor=g*N, H=H, u=u, N=N, g=g, t=t)

def offset_mb(f, g, t, H, l, L, W, Q, kf=390.0):
    """Manglik and Bergles 1995 (air)."""
    N = max(1, int(W/(g+t))); u = Q/(N*g*H)
    Dh = 4*g*H*l/(2*(g*l+H*l+t*H)+t*g); Re = f['rho']*u*Dh/f['mu']
    a, d, gm = g/H, t/l, t/g
    valid = 120 <= Re <= 1e4 and 0.134 <= a <= 0.997 and 0.012 <= d <= 0.048 and 0.041 <= gm <= 0.121
    j = 0.6522*Re**-0.5403*a**-0.1541*d**0.1499*gm**-0.0678*(1+5.269e-5*Re**1.340*a**0.504*d**0.456*gm**-1.055)**0.1
    ff = 9.6243*Re**-0.7422*a**-0.1856*d**0.3053*gm**-0.2659*(1+7.669e-8*Re**4.429*a**0.920*d**3.767*gm**0.236)**0.1
    h = j*f['rho']*u*f['cp']/Pr(f)**(2/3); dp = 4*ff*L/Dh*0.5*f['rho']*u*u
    return dict(h=h, dp=dp, Re=Re, valid=valid, kA=kf*t*N, perim=2*H*N*(1+t/l), floor=g*N, H=H, u=u, N=N)

def offset_vang(f, g, t, H, l, L, W, Q, kf=390.0):
    """Vangeffelen et al. 2021/2022 offset strips, water Pr 7."""
    s_, t_, h_ = g/l, t/l, H/l
    N = max(1, int(W/(g+t)))
    Hc = H+t
    ub = Q/(N*(g+t)*Hc); Re = f['rho']*ub*l/f['mu']; pr = Pr(f)
    valid = 1 <= Re <= 600 and 0.12 <= h_ <= 1.0 and 0.12 <= s_ <= 0.48 and 0.01 <= t_ <= 0.06 and 6.0 <= pr <= 8.0
    e = s_-t_
    c0 = (23.5*e**-0.83+14.9)*t_**0.84*h_**-2 + 13.0*e**-1.69 + 6.0*h_**-2
    c1 = 56.5*e**-1.34*t_**2.94*h_**-1.08 + 0.0355*e**-0.83
    dp = (c0/Re+c1)*2*f['rho']*ub**2*L/l
    d0 = 3.84*h_**-2+19.2*h_**-1.39+22.3*s_**-1.87
    d1 = 1.26*e**-1.07*t_**0.54*h_**-0.56
    eps = h_*s_/((h_+t_)*(s_+t_))
    hv = eps*(d0+d1*Re)*f['k']/l**2          # W/m3K over the unit cell
    G = hv*N*(g+t)*Hc                         # W/K per m of flow length
    perim = 2*H*N; floor = g*N
    h = G/(perim+floor)
    return dict(h=h, dp=dp, Re=Re, valid=valid, kA=kf*t*N, perim=perim, floor=floor, H=H, u=Q/(N*g*H), N=N)

def louver_pj(f, Fp, Fl, Ft, Lp, th, L, W, Q, kf=390.0, NLB=2, Llr=0.85, ppr=1.2):
    """Park and Jacobi 2009a louvered fins (air data)."""
    g = Fp-Ft; N = max(1, int(W/Fp)); u = Q/(N*g*Fl)
    Re = f['rho']*u*Lp/f['mu']; pr = Pr(f)
    Ll = Llr*Fl; Tp = ppr*Fl; Fd = L; th_r = math.radians(th)
    mm = 1e-3
    valid = (27 <= Re <= 4132 and 0.5*mm <= Lp <= 3*mm and 0.51*mm <= Fp <= 5.08*mm and 2.84*mm <= Fl <= 20*mm
             and 2.13*mm <= Ll <= 18.5*mm and 8.4 <= th <= 35.9 and 15.6*mm <= Fd <= 57.4*mm and 3.76*mm <= Tp <= 25*mm
             and 0.0254*mm <= Ft <= 0.16*mm and 0.45 <= Fp/Lp <= 4.44 and 2.6 <= Fl/Lp <= 16 and 0.63 <= Llr <= 0.96
             and 5 <= Fd/Fp <= 40 and 1.12 <= ppr <= 1.37 and 0.025 <= Ft/Lp <= 0.155)
    jRe = Re**(-0.458-0.00874*math.cosh(Fp/Lp-1))
    arg = 0.0490*Re - 0.142*Fd/(NLB*Fp)
    jlow = 1 - math.sin(Lp/Fp*th_r)/(math.cosh(arg) if abs(arg) < 700 else 1e300)
    jlou = 1 + 0.0065*math.tan(th_r)*(Fd/(NLB*Fp))*math.cos(2*math.pi*(Fp/(Lp*math.tan(th_r))-1.8))
    j = 0.872*jRe*jlow*jlou*th_r**0.219*NLB**-0.0881*(Fl/Lp)**0.149*(Fd/Fp)**-0.259*Llr**0.540*(1/ppr)**-0.902*(1-Ft/Lp)**2.62*(Lp/Fp)**0.301
    fRe = (Re*Fp/Lp)**-0.845 + 0.0013*Re**(1.26*Ft/Fp)
    ff = 3.69*fRe*NLB**-0.256*(Fp/Lp)**0.904*math.sin(th_r+0.2)*(1-1/ppr)**0.733*Llr**0.648*(Ft/Lp)**-0.647*(Fl/Fp)**0.799
    h = j*f['rho']*u*f['cp']/pr**(2/3)
    Atot_over_Ac = (2*Fl+2*g)*L/(g*Fl)
    dp = ff*Atot_over_Ac*0.5*f['rho']*u*u
    return dict(h=h, dp=dp, Re=Re, valid=valid, kA=kf*Ft*N, perim=2*Fl*N, floor=g*N, H=Fl, u=u, N=N)

def louver_cw_j(Re, th, Fp, Fl, Fd, Ll, pp, Ft, Lp):
    return Re**-0.49*(th/90)**0.27*(Fp/Lp)**-0.14*(Fl/Lp)**-0.29*(Fd/Lp)**-0.23*(Ll/Lp)**0.68*(pp/Lp)**-0.28*(Ft/Lp)**-0.05

def ellipse_perim_ratio(e):
    """Ramanujan perimeter of ellipse with minor/major e, relative to major axis."""
    a, b = 1.0, e
    return math.pi*(3*(a+b)-math.sqrt((3*a+b)*(a+3*b)))/2

ELLIPSE = {'mode': 'khan'}
def pins(f, D, STr, SLr, H, L, W, Q, e=1.0, kf=390.0, inline=False):
    """Khan 2004 pin-fin arrays. D is the perimeter-equivalent diameter. e = minor/major axis ratio.
    Elliptical pins scale the round-pin array result by Khan's single-pin elliptical to round ratios."""
    ST, SL = STr*D, SLr*D
    V = Q/(W*H)
    per = math.pi*D
    major = per/ellipse_perim_ratio(e); minor = e*major
    SD = math.sqrt(SL**2+(ST/2)**2)
    mb = minor if ELLIPSE['mode'] == 'khan' else D
    if inline: Vm = V*ST/(ST-mb)
    else: Vm = max(V*ST/(ST-mb), V*ST/(SD-D)) if SD > D else V*ST/(ST-mb)
    Re = f['rho']*Vm*D/f['mu']; pr = Pr(f)
    valid = 40 <= Re <= 1e4 and 1.25 <= STr <= 3 and 1.25 <= SLr <= 3 and pr >= 0.71 and major < SL*0.98 and minor < ST*0.95
    if inline:
        C1 = (0.25+math.exp(-0.55*SLr))*STr**0.785*SLr**0.212/(STr-1)**0.5
        K1 = 1.009*((STr-1)/(SLr-1))**(1.09/Re**0.0553)
        fr = K1*(0.233+45.78/(STr-1)**1.1/Re)
    else:
        C1 = 0.61*STr**0.591*SLr**0.053/((STr-1)**0.5*(1-2*math.exp(-1.09*SLr)))
        K1 = 1.175*(SLr/STr/Re**0.3124)+0.5*Re**0.0807
        fr = K1*(378.6/STr**(13.1/STr))/Re**(0.68/STr**1.29)
    Nu = C1*Re**0.5*pr**(1/3)
    if e < 1:
        nu_r = (0.75-0.16*math.exp(-0.018*e**-3.1))/(0.75-0.16*math.exp(-0.018))
        cd = lambda x: (1.353+4.43*x**1.35)/math.sqrt(Re)+(1.1526+1.26/Re)*x**0.95
        if ELLIPSE['mode'] == 'khan':
            Nu *= nu_r; fr *= cd(e)/cd(1.0)*major/D
        else:
            # conservative reading: elliptical pins cut heat transfer by up to 30% and pressure drop by up to 10%
            Nu *= 1-0.3*(1-e)/0.8; fr *= 1-0.1*(1-e)/0.8
    NL = max(1, int(L/SL)); NT = W/ST
    h = Nu*f['k']/D; dp = fr*NL*0.5*f['rho']*Vm**2
    npins = NT*NL; Ac = math.pi*major*minor/4
    hb = 0.75*f['k']/D/math.sqrt(NL*SLr)*Re**0.5*pr**(1/3)
    return dict(h=h, dp=dp, Re=Re, valid=valid, kA=kf*npins*Ac/L, perim=npins*per*H/L, floor=max(W-npins*Ac/L, 0)*hb/h, H=H, u=Vm, N=NT)

# ---------------------------------------------------------------- solver
def _stack(layers, nz):
    """layers: list of (field, sep_t). Returns per-cell arrays per unit flow length."""
    kA, dz, hA, C, li = [], [], [], [], []
    for i, (fd, sep, Cf) in enumerate(layers):
        d = fd['H']/nz
        for k in range(nz):
            kA.append(fd['kA']); dz.append(d); hA.append(fd['h']*fd['perim']/nz); C.append(Cf/nz); li.append(i)
        if sep[1] > 0:
            kA.append(sep[0]); dz.append(sep[1]); hA.append(0.0); C.append(0.0); li.append(i)
    return np.array(kA), np.array(dz), np.array(hA), np.array(C), np.array(li)

def solve(layers, L, Q_total_share=1.0, nz=10, nx=10, counter=False, sep_conv=True, top_first=False, mix=0):
    """layers: list of (field dict, separator (kA, thickness) or (0,0), heat capacity rate C).
    Heat input is Q_total_share watts spread evenly along L. Returns max base temperature rise."""
    kA, dz, hA, C, li = _stack(layers, nz)
    n = len(kA); dx = L/nx
    hA = hA*dx
    # floor convection of each layer goes to its bottom cell
    idx = 0
    for i, (fd, sep, Cf) in enumerate(layers):
        if i == 0 or layers[i-1][1][1] > 0: hA[idx] += fd['h']*fd['floor']*dx
        idx += nz + (1 if sep[1] > 0 else 0)
    # ceiling convection under a separator
    idx = 0
    for i, (fd, sep, Cf) in enumerate(layers):
        if sep[1] > 0 and sep_conv:
            hA[idx+nz-1] += fd['h']*fd['floor']*dx
        idx += nz + (1 if sep[1] > 0 else 0)
    E = np.where(C > 0, C*(1-np.exp(-hA/np.maximum(C, 1e-30))), 0.0)
    K = kA*dx
    G = np.zeros((n+1, n+1))
    for i in range(n-1):
        gi = 1/(dz[i]/(2*K[i])+dz[i+1]/(2*K[i+1]))
        G[i, i] += gi; G[i+1, i+1] += gi; G[i, i+1] -= gi; G[i+1, i] -= gi
    gb = 2*K[0]/dz[0]
    G[0, 0] += gb; G[n, n] = gb; G[0, n] = -gb; G[n, 0] = -gb
    M = G.copy(); M[np.arange(n), np.arange(n)] += E
    inv = np.linalg.inv(M)
    A = inv[:n, :n]*E[None, :]; B = inv[n, :n]*E
    qs = Q_total_share/nx
    a0 = inv[:n, n]*qs; b0 = inv[n, n]*qs
    Cs = np.maximum(C, 1e-30)
    if not counter:
        T = np.zeros(n); Tm = 0.0
        for j in range(nx):
            x = A@T + a0; Tm = max(Tm, B@T + b0)
            T = T + E*(x-T)/Cs
            if mix and (j+1) % mix == 0:
                for i in range(len(layers)):
                    m = li == i; T[m] = (T[m]*C[m]).sum()/C[m].sum()
        return float(Tm), float((T*C).sum())
    nl = len(layers)
    # direct solve for the fluid inlet temperatures of every slice
    N_ = nx*n
    Mm = np.eye(N_); rr = np.zeros(N_)
    w = E/Cs
    step = np.eye(n) - np.diag(w) + w[:, None]*A
    off = w*a0
    blk = lambda j: slice(j*n, (j+1)*n)
    seq = list(range(nl))[::-1] if top_first else list(range(nl))
    for s_, i in enumerate(seq):
        m = np.where(li == i)[0]
        order = list(range(nx)) if s_ % 2 == 0 else list(range(nx-1, -1, -1))
        for q, j in enumerate(order):
            rows = j*n+m
            if q > 0:
                p = order[q-1]
                Mm[rows, blk(p)] -= step[m]; rr[rows] += off[m]
            elif s_ > 0:
                pm = np.where((li == seq[s_-1]) & (C > 0))[0]
                pj = nx-1 if (s_-1) % 2 == 0 else 0
                wt = C[pm]/C[pm].sum()
                rowv = wt@step[pm]; o = float(wt@off[pm])
                for k in m:
                    Mm[j*n+k, blk(pj)] -= rowv; rr[j*n+k] += o
    prof = np.linalg.solve(Mm, rr).reshape(nx, n)
    Tb = prof@B + b0
    last = np.where(li == seq[-1])[0]; lj = nx-1 if (nl-1) % 2 == 0 else 0
    fin = step@prof[lj] + off
    return float(Tb.max()), float((fin[last]*C[last]).sum())

def solve_series(fields, lengths, Ctot, share=1.0, nz=10, nx=6):
    """Series of fin zones along the flow. Fluid mixes at each zone junction only partially; here streams stay layered."""
    Ltot = sum(lengths); T = np.zeros(nz); Tm = 0.0
    for fd, L in zip(fields, lengths):
        dx = L/nx; d = fd['H']/nz
        hA = np.full(nz, fd['h']*fd['perim']/nz*dx); hA[0] += fd['h']*fd['floor']*dx
        C = np.full(nz, Ctot/nz); E = C*(1-np.exp(-hA/C))
        K = fd['kA']*dx; gi = K/d
        M = np.zeros((nz+1, nz+1))
        for i in range(nz-1):
            M[i, i] += gi; M[i+1, i+1] += gi; M[i, i+1] -= gi; M[i+1, i] -= gi
        gb = 2*gi; M[0, 0] += gb; M[nz, nz] = gb; M[0, nz] = -gb; M[nz, 0] = -gb
        M[np.arange(nz), np.arange(nz)] += E
        inv = np.linalg.inv(M); A = inv[:nz, :nz]*E[None, :]; B = inv[nz, :nz]*E
        qs = share*L/Ltot/nx; a0 = inv[:nz, nz]*qs; b0 = inv[nz, nz]*qs
        for _ in range(nx):
            x = A@T + a0; Tm = max(Tm, B@T + b0); T = T + E*(x-T)/C
    return float(Tm), float((T*Ctot/nz).sum())

def solve_axial(layers, L, W, base_t, kb=390.0, share=1.0, nz=10, nx=12, counter=False, top_first=False):
    """Same as solve but the base plate conducts along the flow. Full linear system."""
    kA, dz, hA, C, li = _stack(layers, nz)
    n = len(kA); dx = L/nx
    hA = hA*dx; idx = 0
    for i, (fd, sep, Cf) in enumerate(layers):
        hA[idx] += fd['h']*fd['floor']*dx
        if sep[1] > 0: hA[idx+nz-1] += fd['h']*fd['floor']*dx
        idx += nz + (1 if sep[1] > 0 else 0)
    E = np.where(C > 0, C*(1-np.exp(-hA/np.maximum(C, 1e-30))), 0.0)
    K = kA*dx
    from scipy.sparse import lil_matrix
    from scipy.sparse.linalg import spsolve
    # unknowns: solid temps S[j,i], base B[j], fluid inlet temps F[j,i]
    ns = nx*(2*n+1)
    S = lambda j, i: j*(2*n+1)+i
    Bq = lambda j: j*(2*n+1)+n
    Fq = lambda j, i: j*(2*n+1)+n+1+i
    M = lil_matrix((ns, ns)); rhs = np.zeros(ns)
    gax = kb*base_t*W/dx
    for j in range(nx):
        for i in range(n):
            M[S(j, i), S(j, i)] += E[i]; M[S(j, i), Fq(j, i)] -= E[i]
        for i in range(n-1):
            gi = 1/(dz[i]/(2*K[i])+dz[i+1]/(2*K[i+1]))
            M[S(j, i), S(j, i)] += gi; M[S(j, i+1), S(j, i+1)] += gi; M[S(j, i), S(j, i+1)] -= gi; M[S(j, i+1), S(j, i)] -= gi
        gb = 2*K[0]/dz[0]
        M[S(j, 0), S(j, 0)] += gb; M[Bq(j), Bq(j)] += gb; M[S(j, 0), Bq(j)] -= gb; M[Bq(j), S(j, 0)] -= gb
        rhs[Bq(j)] = share/nx
        if j < nx-1:
            M[Bq(j), Bq(j)] += gax; M[Bq(j+1), Bq(j+1)] += gax; M[Bq(j), Bq(j+1)] -= gax; M[Bq(j+1), Bq(j)] -= gax
    nl = len(layers)
    seq = list(range(nl))[::-1] if top_first else list(range(nl))
    for i in range(n):
        lay = seq.index(li[i])
        order = list(range(nx)) if (not counter or lay % 2 == 0) else list(range(nx-1, -1, -1))
        for q, j in enumerate(order):
            r = Fq(j, i); M[r, r] = 1.0
            if C[i] == 0: continue
            if q > 0:
                p = order[q-1]; w = E[i]/C[i]
                M[r, Fq(p, i)] -= (1-w); M[r, S(p, i)] -= w
            elif counter and lay > 0:
                prev = [k for k in range(n) if li[k] == seq[lay-1] and C[k] > 0]
                pj = nx-1 if (lay-1) % 2 == 0 else 0
                Ct = sum(C[k] for k in prev)
                for k in prev:
                    w = E[k]/C[k]
                    M[r, Fq(pj, k)] -= C[k]/Ct*(1-w); M[r, S(pj, k)] -= C[k]/Ct*w
    x = spsolve(M.tocsr(), rhs)
    return float(max(x[Bq(j)] for j in range(nx)))

def spreading(a, b, t, k, h_eff):
    """Exact area-average spreading resistance of a circular source on a circular plate (Bessel series), plus the 1D base term."""
    from scipy.special import j0, j1, jn_zeros
    eps = a/b; tau = t/b; Bi = h_eff*b/k
    d = jn_zeros(1, 4000)
    th = np.tanh(d*tau)
    phi = (th+d/Bi)/(1+d/Bi*th)
    Rs = 4/(math.pi*k*a*eps)*np.sum(j1(d*eps)**2/(d**3*j0(d)**2)*phi)
    return float(Rs)+t/(k*math.pi*b*b)

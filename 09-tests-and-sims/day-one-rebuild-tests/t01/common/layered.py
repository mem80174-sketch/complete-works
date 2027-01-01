"""Discretized fin-and-fluid solver. The fin is split into vertical cells; each cell's fluid stream warms along the flow.
This removes the lumped assumption about how much of a tall channel's flow takes up heat."""
import math, numpy as np
from coolant import channel, rect_fRe_Nu

def layered(f, layers, L, W, Q, kf=390.0, n_par=1, nz=12, nx=8, counter=False, KcKe=1.0, hmul=1.0, fmul=1.0):
    """layers: list of (g, t, H, sep_t) from the base up. sep_t is a solid separator plate on top of that layer.
    Flow splits between layers at equal pressure drop (parallel) unless counter=True (series through layers in opposite directions).
    Returns max-point fluid resistance (base excess over inlet per watt)."""
    Qs = Q/n_par
    info = []
    for (g, t, H, sep) in layers:
        N = max(1, int(W/(g+t))); info.append(N)
    if counter:
        us = [Qs/(N*g*H) for N, (g, t, H, sep) in zip(info, layers)]
        ch = [channel(f, g, H, L, u, KcKe, hmul, fmul) for u, (g, t, H, sep) in zip(us, layers)]
        dp = sum(c[1] for c in ch) + (len(layers)-1)*1.5*0.5*f['rho']*max(us)**2
    else:
        # equal dp: laminar resistance per layer ~ 1/(N g H) * dp/u
        R1 = [channel(f, g, H, L, 0.1, KcKe, hmul, fmul)[1]/0.1/(N*g*H) for N, (g, t, H, sep) in zip(info, layers)]
        cond = [1/r for r in R1]; tot = sum(cond)
        us = [Qs*c/tot/(N*g*H) for c, N, (g, t, H, sep) in zip(cond, info, layers)]
        ch = [channel(f, g, H, L, u, KcKe, hmul, fmul) for u, (g, t, H, sep) in zip(us, layers)]
        dp = max(c[1] for c in ch)
    # cells
    cells = []  # (kA conduction per length, hA per length, mcp per cell, layer)
    for li, ((g, t, H, sep), N, u, c) in enumerate(zip(layers, info, us, ch)):
        dz = H/nz; h = c[0]
        for k in range(nz):
            cells.append(dict(kA=kf*t*N, dz=dz, hA=2*h*N*dz, C=f['rho']*f['cp']*u*g*dz*N, li=li))
        if sep > 0:
            cells.append(dict(kA=kf*W, dz=sep, hA=0.0, C=0.0, li=li, sep=True))
    n = len(cells)
    # conductance matrix for one slice of length dx
    dx = L/nx
    G = np.zeros((n, n)); kA = np.array([c['kA'] for c in cells])*dx; dzs = np.array([c['dz'] for c in cells])
    hA = np.array([c['hA'] for c in cells])*dx; C = np.array([c['C'] for c in cells])
    # floor convection on the base
    g0, t0, H0, _ = layers[0]; hA0 = ch[0][0]*info[0]*g0*dx
    gb = 2*kA[0]/dzs[0]
    for i in range(n-1):
        gi = 1/(dzs[i]/(2*kA[i]) + dzs[i+1]/(2*kA[i+1]))
        G[i, i] += gi; G[i+1, i+1] += gi; G[i, i+1] -= gi; G[i+1, i] -= gi
    # effective exchange: heat = C*(1-exp(-hA/C))*(Ts - Tin)
    E = np.where(C > 0, C*(1-np.exp(-hA/np.maximum(C, 1e-30))), 0.0)
    M = G + np.diag(E); M[0, 0] += gb
    Minv = np.linalg.inv(M)
    lay = np.array([c['li'] for c in cells])
    # Uniform heat flux along the flow (the usual max-point definition). Floor convection joins the bottom cell.
    E = E.copy(); E[0] = C[0]*(1-math.exp(-(hA[0]+hA0)/C[0]))
    M = G + np.diag(E)
    # base node b connected to cell 0 by gb; solve augmented system with unit heat into b
    A2 = np.zeros((n+1, n+1)); A2[:n, :n] = M; A2[0, 0] += gb; A2[n, n] = gb; A2[0, n] = -gb; A2[n, 0] = -gb
    inv = np.linalg.inv(A2)
    qs = 1.0/nx/n_par
    def step(Tin):
        rhs = np.zeros(n+1); rhs[:n] = E*Tin; rhs[n] = qs
        x = inv @ rhs
        q = E*(x[:n]-Tin)
        return x[n], q/np.maximum(C, 1e-30)
    if not counter:
        Tin = np.zeros(n); Tmax = 0.0
        for j in range(nx):
            Tb, dT = step(Tin); Tmax = max(Tmax, Tb); Tin = Tin+dT
        out_heat = float((Tin*C).sum())*n_par
    else:
        prof = np.zeros((nx, n)); nl = len(layers)
        for it in range(60):
            dTs = np.zeros((nx, n)); Tmax = 0.0
            for j in range(nx):
                Tb, dT = step(prof[j]); dTs[j] = dT; Tmax = max(Tmax, Tb)
            new = np.zeros_like(prof); carry = 0.0
            for li in range(nl):
                m = lay == li
                order = range(nx) if li % 2 == 0 else range(nx-1, -1, -1)
                cur = np.full(m.sum(), carry)
                for j in order:
                    new[j, m] = cur; cur = cur + dTs[j, m]
                Cm = C[m]; carry = float((cur*Cm).sum()/Cm.sum())
            if np.abs(new-prof).max() < 1e-9: prof = new; break
            prof = new
        out_heat = carry*float(C[lay == nl-1].sum())*n_par
    return dict(R_fluid=float(Tmax), dp=dp, Re=max(c[2] for c in ch), P_hyd=dp*Q, heat_check=out_heat)


def pin_layered(f, d, ST, SL, H, L, W, Q, kf=390.0, n_par=1, ellip_h=1.0, ellip_dp=1.0, nz=12, nx=8):
    """Pin bank with the same vertical discretization as layered(), so tall pins get no free mixing credit."""
    from coolant import pin_bank
    Qs = Q/n_par
    r = pin_bank(f, d, ST, SL, H, L, W, Qs, kf=kf, ellip_h=ellip_h, ellip_dp=ellip_dp)
    h = r['h']; npins = (W/ST)*(L/SL)
    kA = kf*npins*math.pi*d*d/4/L; hA = npins*math.pi*d*h/L
    Ctot = f['rho']*f['cp']*Qs
    dz = H/nz; dx = L/nx
    k = np.full(nz, kA*dx); e = np.full(nz, hA*dz*dx); C = np.full(nz, Ctot/nz)
    e[0] += h*(W*L - npins*math.pi*d*d/4)/nx
    E = C*(1-np.exp(-e/C))
    M = np.diag(E); gi = kA*dx/dz
    for i in range(nz-1):
        M[i, i] += gi; M[i+1, i+1] += gi; M[i, i+1] -= gi; M[i+1, i] -= gi
    A2 = np.zeros((nz+1, nz+1)); A2[:nz, :nz] = M; gb = 2*gi
    A2[0, 0] += gb; A2[nz, nz] = gb; A2[0, nz] = -gb; A2[nz, 0] = -gb
    inv = np.linalg.inv(A2); Tin = np.zeros(nz); Tm = 0
    for j in range(nx):
        rhs = np.zeros(nz+1); rhs[:nz] = E*Tin; rhs[nz] = 1/nx/n_par
        x = inv @ rhs; Tm = max(Tm, x[nz]); Tin = Tin + E*(x[:nz]-Tin)/C
    return dict(R_fluid=float(Tm), dp=r['dp'], Re=r['Re'], heat_check=float((Tin*C).sum()*n_par))

"""Shared 2D finite-volume conduction cell for GEM gel layers with edge-on graphite sheets.
Cell: x from 0 (sheet centre) to p/2 (gap centre), y from 0 (mid-plane, both faces cooled) to H/2 (cooled face).
Sheets stand edge-on, run along y, and touch the cooled faces. Heat is made uniformly in the non-sheet area.
Anisotropic sheet: k_par along y (in plane), k_perp along x (through plane)."""
import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as spl

def cell(p, ts, H, kg, kpar, kperp, q=1.0, nx=60, ny=80, sides=2, kmod=None, phi=0.0):
    W = p/2.0
    L = H/2.0 if sides == 2 else H
    # grid lines: put a line on the sheet face
    xf = ts/2.0
    if ts <= 0 or ts >= p:
        xs = np.linspace(0, W, nx+1)
    else:
        n1 = max(4, int(nx*xf/W)); n2 = max(6, nx-n1)
        xs = np.concatenate([np.linspace(0, xf, n1+1), np.linspace(xf, W, n2+1)[1:]])
    ys = np.linspace(0, L, ny+1)
    xc = 0.5*(xs[1:]+xs[:-1]); yc = 0.5*(ys[1:]+ys[:-1])
    dx = np.diff(xs); dy = np.diff(ys)
    nxc, nyc = len(xc), len(yc)
    sheet = xc < xf if ts > 0 else np.zeros(nxc, bool)
    kx = np.where(sheet, kperp, kg).astype(float)
    ky = np.where(sheet, kpar, kg).astype(float)
    if kmod is not None and phi > 0:
        # Maxwell-Eucken for dispersed modules in the gel part
        km = kg*(2*kg + kmod + 2*phi*(kmod-kg))/(2*kg + kmod - phi*(kmod-kg))
        kx = np.where(sheet, kx, km); ky = np.where(sheet, ky, km)
    N = nxc*nyc
    idx = lambda i, j: j*nxc + i
    rows, cols, vals = [], [], []
    b = np.zeros(N)
    def add(r, c, v): rows.append(r); cols.append(c); vals.append(v)
    diag = np.zeros(N)
    for j in range(nyc):
        for i in range(nxc):
            r = idx(i, j)
            vol = dx[i]*dy[j]
            src = 0.0 if sheet[i] else q
            b[r] += src*vol
            # x neighbours
            if i+1 < nxc:
                g = dy[j]/((xs[i+1]-xc[i])/kx[i] + (xc[i+1]-xs[i+1])/kx[i+1])
                add(r, idx(i+1, j), -g); diag[r] += g
            if i-1 >= 0:
                g = dy[j]/((xc[i]-xs[i])/kx[i] + (xs[i]-xc[i-1])/kx[i-1])
                add(r, idx(i-1, j), -g); diag[r] += g
            # y neighbours
            if j+1 < nyc:
                g = dx[i]/((ys[j+1]-yc[j])/ky[i] + (yc[j+1]-ys[j+1])/ky[i])
                add(r, idx(i, j+1), -g); diag[r] += g
            else:
                # cold face at y=L, T=0
                g = dx[i]*ky[i]/(ys[j+1]-yc[j])
                diag[r] += g
            if j-1 >= 0:
                g = dx[i]/((yc[j]-ys[j])/ky[i] + (ys[j]-yc[j-1])/ky[i])
                add(r, idx(i, j-1), -g); diag[r] += g
            # j==0 mid-plane (sides==2) or insulated far face (sides==1): adiabatic
    for r in range(N): add(r, r, diag[r])
    A = sp.csr_matrix((vals, (rows, cols)), shape=(N, N))
    T = spl.spsolve(A, b).reshape(nyc, xc.size)
    # heat out of cold face
    qout = 0.0
    for i in range(nxc):
        g = dx[i]*ky[i]/(ys[-1]-yc[-1])
        qout += g*T[-1, i]
    qin = q*np.sum(dx[~sheet])*L
    share = ts/p if p > 0 else 0.0
    return dict(Tmax=float(T.max()), Tmean=float(np.sum(T*np.outer(dy, dx))/np.sum(np.outer(dy, dx))),
                balance=float(qout/qin) if qin > 0 else 1.0, graphite_share=share)

def keff_from(res, H, q=1.0, sides=2):
    L = H/2.0 if sides == 2 else H
    return q*(1-res['graphite_share'])*L*L/(2*res['Tmax'])

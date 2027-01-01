"""EVOLVE-SEARCH library: 40/41 kHz phased-array field (point sources with piston directivity), Gor'kov stiffness, simple (mu,lambda)-ES with logged seeds."""
import math
import numpy as np
from scipy import special
C_A, RHO_A = 343.2, 1.204
RHO_P, C_P = 950.0, 1000.0
A_ELEM = 6.0  # Pa*m per element: ~120 dB SPL at 30 cm (MA40S4S-class datasheet, 10 Vrms) ASSUMED
A_PISTON = 4.5e-3
def tresp(f, f0=40.0e3, Q=20.0):
    x = f/f0 - f0/f; return 1/math.sqrt(1+(Q*x)**2)
def tinylev_layout(n_ring=(6, 12, 18), H=0.06, Rb=0.07):
    """Two opposed spherical-cap arrays facing the centre (TinyLev-like, 36+36 = 72 elements)."""
    P, N = [], []
    for side in (+1, -1):
        P.append([0, 0, side*H]); N.append([0, 0, -side])
        for ri, nr in enumerate(n_ring[1:], start=1):
            th = math.radians(14*ri)
            for k in range(nr):
                az = 2*math.pi*k/nr + (0.2 if side < 0 else 0)
                p = np.array([Rb*math.sin(th)*math.cos(az), Rb*math.sin(th)*math.sin(az), side*Rb*math.cos(th)])
                p = p/np.linalg.norm(p)*H if False else p
                P.append(p); N.append(-p/np.linalg.norm(p))
        # pad side to 36
    P = np.array(P, float); N = np.array(N, float)
    return P, N
def field(pos, N, amp, phase, pts, f):
    """complex pressure and gradient at pts (M,3) from sources pos (S,3) with normals N."""
    k = 2*math.pi*f/C_A
    d = pts[:, None, :] - pos[None, :, :]; r = np.linalg.norm(d, axis=2)
    cos = np.clip((d*N[None]).sum(2)/r, -1, 1); s = np.sqrt(1-cos**2); x = k*A_PISTON*s
    D = np.where(x < 1e-6, 1.0, 2*special.j1(np.maximum(x, 1e-12))/np.maximum(x, 1e-12))
    g = amp[None]*D*np.exp(1j*(k*r + phase[None]))/r
    p = g.sum(1)
    grad = ((g*(1j*k - 1/r))[:, :, None]*d/r[:, :, None]).sum(1)
    return p, grad
def gorkov_U(p, grad, f, R=0.25e-3):
    w = 2*math.pi*f; V = 4/3*math.pi*R**3
    f1 = 1 - (RHO_A*C_A**2)/(RHO_P*C_P**2); f2 = 2*(RHO_P-RHO_A)/(2*RHO_P+RHO_A)
    v2 = (np.abs(grad)**2).sum(1)/(w*RHO_A)**2
    return V*(f1*np.abs(p)**2/(4*RHO_A*C_A**2) - f2*3*RHO_A*v2/8)
H_FD = 2e-4
STENCIL = np.array([[0, 0, 0], [1, 0, 0], [-1, 0, 0], [0, 1, 0], [0, -1, 0], [0, 0, 1], [0, 0, -1]], float)*H_FD
def stiffness(pos, N, amp, phase, f, target=np.zeros(3)):
    p, g = field(pos, N, amp, phase, target[None]+STENCIL, f); U = gorkov_U(p, g, f)
    K = np.array([(U[1]-2*U[0]+U[2]), (U[3]-2*U[0]+U[4]), (U[5]-2*U[0]+U[6])])/H_FD**2
    F = -np.array([U[1]-U[2], U[3]-U[4], U[5]-U[6]])/(2*H_FD)
    return K, F
def es(obj, x0, sigma, gens, lam, seed, mu=None, bounds=None):
    """(mu,lambda)-ES with recombination and per-generation step-size adaptation (1/5th-like on success). Logged seed."""
    rng = np.random.default_rng(seed); mu = mu or lam//4
    x = np.array(x0, float); fx = obj(x); best = (fx, x.copy()); hist = [fx]
    for g in range(gens):
        Z = rng.standard_normal((lam, len(x))); X = x + sigma*Z
        if bounds is not None: X = np.clip(X, *bounds)
        Fv = np.array([obj(xx) for xx in X]); idx = np.argsort(-Fv)[:mu]
        xn = X[idx].mean(0); fn = obj(xn)
        succ = (Fv > fx).mean(); sigma *= math.exp(0.6*(succ-0.2))
        x, fx = xn, fn
        if Fv[idx[0]] > best[0]: best = (Fv[idx[0]], X[idx[0]].copy())
        if fx > best[0]: best = (fx, x.copy())
        hist.append(best[0])
    return best, hist

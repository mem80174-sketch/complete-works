"""Detector physics part A: shared constants and calculators (oil, smoke, node trap). Known physics only."""
import math
import numpy as np
RHO_A, C_A, P_ATM, GAM = 1.204, 343.2, 101325.0, 1.4
KB, E_CH, G = 1.380649e-23, 1.602176634e-19, 9.81
T = 293.15
OIL = dict(rho=950.0, sigma=0.0206, nu=20e-6, n=1.40, c=1000.0)   # 20 cSt PDMS (typical datasheet class)
def k_capgrav(f, h=0.004, rho=OIL["rho"], sigma=OIL["sigma"]):
    w = 2*math.pi*f; k = w**2/G
    for _ in range(200):
        F = (G*k + sigma*k**3/rho)*math.tanh(k*h) - w**2
        dF = (G + 3*sigma*k**2/rho)*math.tanh(k*h) + (G*k + sigma*k**3/rho)*h/math.cosh(k*h)**2
        k -= F/dF
    return k
def gorkov_K(d, P0, f, rho_p=OIL["rho"], c_p=OIL["c"]):
    """Axial stiffness at a pressure node of a plane standing wave p=P0 cos(kz), small-sphere Gor'kov."""
    k = 2*math.pi*f/C_A; V = math.pi*d**3/6
    f1 = 1 - (RHO_A*C_A**2)/(rho_p*c_p**2); f2 = 2*(rho_p-RHO_A)/(2*rho_p+RHO_A)
    K = V*P0**2*k**2*(f1+1.5*f2)/(2*RHO_A*C_A**2)
    Fmax = V*P0**2*k*(f1+1.5*f2)/(4*RHO_A*C_A**2)
    dU = V*P0**2*(f1+1.5*f2)/(4*RHO_A*C_A**2)
    return dict(K=K, Fmax=Fmax, depth=dU, weight=rho_p*V*G, ka=k*d/2, kT_ratio=dU/(KB*T))
def iso_alpha(f):
    import ch_song_render_v2_t4460u as V
    return float(V.iso9613_alpha([f])[0])
def transducer_resp(f, f0=40.0e3, Q=20.0):
    """ASSUMED-from-datasheet: 40 kHz air transducer, resonance 40.0 kHz, Q~20 (about 2 kHz -3 dB bandwidth)."""
    x = Q*(f/f0 - f0/f); return 1/math.sqrt(1+x*x)

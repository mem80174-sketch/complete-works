"""Chamber dump model: rising vapor from a flash stage meets (a) nothing, (b) its own condensed reflux,
(c) cool naphtha sprayed in (the 'naphtha hits each chamber dump'). Countercurrent equilibrium contacts.
Also a standard column benchmark: Fenske minimum stages and Gilliland correlation for the same split."""
import math
import numpy as np
from scipy.optimize import brentq
from model import *

def contact(vap, liq, P):
    """Adiabatic-ish equilibrium contact at the dew point of the vapor minus a small approach: solve energy.
    Simpler: isothermal contact at temperature where the combined mixture is at its dew point minus margin.
    Returns vapor out, liquid out."""
    mix = vap + liq
    Td = dew_T(mix, P)
    # contact temperature: midway between liquid temperature and vapor dew; approximate by dew - 20 K
    T = Td - 20.0
    v, l = flash(mix, T, P)
    return v, l, T

def dump(vap, P, mode, amount, n_contacts):
    """mode: none, reflux, naphtha. Countercurrent: liquid enters at top contact, vapor at bottom."""
    if mode == "none" or n_contacts == 0:
        return vap.copy, np.zeros(len(CUTS)), 0.0
    if mode == "reflux":
        L = amount/(1+amount)*vap
        Ql = 0.0
    else:
        L = np.zeros(len(CUTS)); L[1] = amount
    V = vap.copy
    liquids = [None]*n_contacts
    Lin = L.copy
    # iterate countercurrent contacts
    louts = [np.zeros(len(CUTS)) for _ in range(n_contacts)]
    for it in range(60):
        v = V.copy
        new_l = []
        # contacts numbered from bottom (0) to top (n-1); liquid flows top to bottom
        vs = [None]*(n_contacts+1); vs[0] = V.copy
        ls = [None]*n_contacts
        for j in range(n_contacts):
            lin = Lin if j == n_contacts-1 else louts[j+1]
            vo, lo, T = contact(vs[j], lin, P)
            vs[j+1] = vo; ls[j] = lo
        diff = max(np.abs(ls[j]-louts[j]).max for j in range(n_contacts))
        louts = ls
        if diff < 1e-10: break
    return vs[n_contacts], louts[0], T

def fenske_gilliland(alpha, xdlk, xdhk, xblk, xbhk, R_factor=1.3):
    Nmin = math.log((xdlk/xdhk)*(xbhk/xblk))/math.log(alpha)
    Rmin = 1.0  # placeholder replaced by caller
    return Nmin

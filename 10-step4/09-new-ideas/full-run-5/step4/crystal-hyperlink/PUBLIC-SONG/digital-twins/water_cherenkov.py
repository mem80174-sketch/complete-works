#!/usr/bin/env python3
"""WATER-CHERENKOV twin (): small water tank + SiPM/PMT as a cosmic-muon channel next to CosmicWatch; coincidence with REVEAL.
Frank-Tamm: d2N/dx/dlambda = 2 pi alpha z^2 / lambda^2 * (1 - 1/(beta^2 n^2)); cos(theta_c) = 1/(beta n). Twin only; numbers are model assumptions (light collection, DCR)."""
import json, math
from pathlib import Path
import numpy as np
OUT = Path("twin-results"); OUT.mkdir(exist_ok=True); rng = np.random.default_rng(4460)
alpha = 1/137.036; n = 1.333; m_mu = 105.658; m_e = 0.511
def yield_per_m(beta=1.0, l1=300e-9, l2=600e-9): return 2*math.pi*alpha*(1 - 1/(beta*beta*n*n))*(1/l1 - 1/l2)
theta = math.degrees(math.acos(1/n)); beta_thr = 1/n; g = 1/math.sqrt(1-beta_thr**2)
thr = dict(beta=beta_thr, muon_KE_MeV=(g-1)*m_mu, muon_p_MeV_c=m_mu*g*beta_thr, electron_KE_MeV=(g-1)*m_e)
# MC of chord length in a cube tank, cos^2 zenith distribution (sea-level muons), rays enter the top face
L = 0.30
def chords(N=200000):
    c = np.cbrt(rng.random(N)); c = np.sqrt(np.sqrt(rng.random(N)))   # inverse CDF of cos^2(theta) pdf on cos: p(c) ~ c^2 -> c = u^(1/3)
    c = rng.random(N)**(1/3); s = np.sqrt(1 - c*c); ph = rng.uniform(0, 2*np.pi, N)
    x0, y0 = rng.uniform(0, L, N), rng.uniform(0, L, N); dx, dy = s*np.cos(ph), s*np.sin(ph)
    def tt(p0, d): return np.where(d > 1e-12, (L - p0)/np.maximum(d, 1e-12), np.where(d < -1e-12, -p0/np.minimum(d, -1e-12), np.inf))
    t_s = np.minimum(tt(x0, dx/c), tt(y0, dy/c)) if False else np.minimum(tt(x0, dx), tt(y0, dy))  # path param in horizontal units
    t_bot = L/c                                   # path length if exits via the bottom (path = t/ ... use 3D length)
    horiz = np.minimum(tt(x0, dx), tt(y0, dy))     # distance in the (x,y) plane to side wall, per unit horizontal travel
    len_side = horiz/s*1.0 if False else horiz     # horizontal distance
    path_side = horiz/np.maximum(s, 1e-12); path = np.minimum(L/c, path_side)
    return c, path, x0, y0, dx/np.maximum(s, 1e-12), dy/np.maximum(s, 1e-12), s
c, path, x0, y0, ux, uy, s = chords()
mean_path = float(path.mean()); N_ph = yield_per_m()*path
A_wall = 5*L*L*1e6 + 0.0; rho = 0.85                       # mm^2 of liner (5 faces + open top lid also liner: 6 faces)
A_wall = 6*L*L*1e6
dets = {"1 x SiPM 6x6 mm (PDE 0.4, DCR 30 kHz/mm2)": dict(A=36.0, eff=0.4, dcr=30e3*36, k=4),
        "4 x SiPM 6x6 mm (sum, PDE 0.4)": dict(A=144.0, eff=0.4, dcr=30e3*144, k=5),
        "2 inch PMT (QE 0.25 x CE 0.7, dark 1 kHz)": dict(A=2000.0, eff=0.25*0.7, dcr=1e3, k=3)}
top_rate = 1.67e-2*L*L*1e4                                  # ~1 muon/cm2/min through the top, per second
tau = 20e-9; out = {}
from scipy import stats
for name, d in dets.items():
    col = d["A"]/(d["A"] + A_wall*(1 - rho)); mu_pe = N_ph*col*d["eff"]
    eff_mu = float(np.mean(1 - stats.poisson.cdf(d["k"] - 1, mu_pe)))
    lam = d["dcr"]*tau; p_acc = 1 - stats.poisson.cdf(d["k"] - 1, lam); r_acc = d["dcr"]*p_acc    # k dark pulses within 20 ns (crosstalk ignored)
    out[name] = dict(collection_fraction=col, mean_pe_per_muon=float(mu_pe.mean()), threshold_pe=d["k"], muon_efficiency=eff_mu, muon_rate_per_s=top_rate*eff_mu, accidental_rate_per_s=float(r_acc), dark_rate_Hz=d["dcr"])
# coincidence with a CosmicWatch-class paddle 5x5 cm, 8 cm under the tank bottom (same muon crosses both)
H = 0.08; px = lambda x0_, ux_, c_, s_: x0_ + ux_*s_/c_*(L + H)
xe = x0 + ux*s/c*(L + H); ye = y0 + uy*s/c*(L + H); cx = cy = L/2; half = 0.025
f_geom = float(np.mean((abs(xe - cx) < half) & (abs(ye - cy) < half)))
cw = dict(eff=0.9, area_cm2=25, singles_rate=0.38, W=100e-9); W = cw["W"]
co = {}
for name, d in out.items():
    r_t = d["muon_rate_per_s"] + d["accidental_rate_per_s"]; r_true = top_rate*f_geom*d["muon_efficiency"]*cw["eff"]; r_acc = 2*r_t*cw["singles_rate"]*W*0 + r_t*cw["singles_rate"]*2*W
    co[name] = dict(true_coincidence_per_hour=r_true*3600, accidental_per_hour=r_acc*3600, single_channel_noise_per_hour=d["accidental_rate_per_s"]*3600)
R = dict(label="Twin only (model assumptions: light collection, DCR, geometry).", frank_tamm_formula="d2N/dx dlambda = 2 pi alpha z^2 / lambda^2 (1 - 1/(beta^2 n^2))", n_water=n, cone_angle_deg=theta, photons_per_cm_300_600nm_beta1=yield_per_m()/100, photons_per_cm_350_550nm=yield_per_m(1, 350e-9, 550e-9)/100,
         thresholds=thr, tank_cm=L*100, mean_chord_cm=mean_path*100, mean_photons_per_muon=float(N_ph.mean()), muon_rate_through_top_per_s=top_rate, detectors=out, paddle_geometry_fraction=f_geom, coincidence=co,
         notes=["Cherenkov threshold for muons is ~54 MeV kinetic energy, so almost all sea-level muons (mean ~4 GeV) radiate at beta~1: cone 41.4 deg (n=1.333). Tyvek/diffuse liner randomizes direction, so the cone is not imaged; use a clear tank + single PMT window for a ring only with a big lab setup.",
                "Background: gamma/beta from radioactivity in glass/SiPM package and K-40 Compton electrons above the 0.26 MeV electron threshold. Use pure water, threshold >= k pe, and coincidence with a paddle.",
                "SiPM crosstalk (~10%) raises accidentals; the table ignores it, so use k >= 4. 6 mm SiPM alone is marginal (~1-2 pe/muon); an array or small PMT is better. PMT needs ~1 kV: tier 2, enclosed and interlocked; SiPM (~30 V) is tier 1.",
                "Use as: (1) muon clock/veto for rig triggers; (2) REVEAL coincidence partner with CosmicWatch (accidental pairs 2 rA rB W); (3) Poisson calibration."])
(OUT/"water_cherenkov.json").write_text(json.dumps(R, indent=1, default=float)); print(json.dumps(R, indent=1, default=float)[:2600])

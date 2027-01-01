#!/usr/bin/env python3
"""PRIVATE-LAYER twins for Tier 4 (partner licensed lab) tests. TWIN ONLY; no source/flux/dose/shielding/handling content, no acquisition guidance.
Counts below are DETECTED COUNTS (an abstract Poisson budget), not source strengths. The licensed facility owns its own safety case.
 (1) Cf-252 decay-constancy under song/heat/light lock-in: Poisson MDE vs counting time for generic detector rates.
 (2) NEUTRON-TRANSMISSION through a sealed oil tray: acoustic density modulation vs known surface-motion term; MDE vs counts.
 (3) NEUTRON-INTERFEROMETRY (COW 1975 precedent): gravity phase vs tilt, Sagnac and magnetic terms, tilt-and-subtract, test-mass swap A/B with song lock-in.
Refs (precedent only): Colella, Overhauser & Werner, PRL 34, 1472 (1975); Werner et al., PRL 42, 1103 (1979) Earth rotation; Lemmel et al., Phys. Lett. B 743, 310 (2015) and Li et al., PRD 93, 062001 (2016) chameleon limits;
 Hamilton et al., Science 349, 849 (2015) atom-interferometer chameleon limit (alternative partner lab); Jenke et al., PRL 112, 151105 (2014) short-range; Emery 1972, Pomme 2016 decay-constancy bounds."""
import json, math
import numpy as np
from pathlib import Path
rng = np.random.default_rng(4460)
hbar = 1.054571817e-34; h = 6.62607015e-34; m_n = 1.67492749804e-27; g = 9.80665; G = 6.6743e-11; mu_n = 9.6623651e-27; Om_E = 7.2921159e-5
out = {}
# (1) decay constancy, generic detected rate R (cps): lock-in on/off, fractional difference (R_on-R_off)/R, sd = 2/sqrt(R T)
rows = []
for R in (1e1, 1e2, 1e3, 1e4, 1e5, 1e6):
    for T in (600, 3600, 6*3600, 86400, 7*86400):
        N = R*T; rows.append(dict(rate_cps=R, T_s=T, counts=N, MDE_5sigma_fraction=5*2/math.sqrt(N)))
out["cf_decay_constancy"] = dict(definition="delta=(R_on-R_off)/R, ON/OFF halves, sd=2/sqrt(N), 5-sigma MDE", rows=rows,
  comparison="Existing decay-constancy bounds on other nuclides are ~1e-3 to 1e-4 (Emery 1972; Pomme et al. 2016 refute seasonal claims). Any run must also carry a dummy detector, dead-time and gain-drift controls (see decay_constancy.py). Detected rate above ~1e4 cps is dead-time limited. Half-life decay detrending: fit it (a smooth known exponential) simultaneously.",
  channels="SF counts (coincidence) and alpha counts as two channels; a real effect should not be channel-specific without a mechanism; a null at the 1e-4..1e-3 level is a publishable bound if it beats existing limits for this nuclide.")
# (2) neutron transmission through a sealed oil tray with song on/off
nH = 0.96/74.15*6*6.022e23; sig_H = 50e-24; L = 0.5; Sig = nH*sig_H*1e0; tau = Sig*L; K = 9.2e8
out["neutron_transmission"] = dict(model="T = exp(-Sigma L), Sigma = n_H sigma_H; n_H=%.2e /cm3 (PDMS), sigma_H(bound, thermal, assumed)=50 b (energy dependent 20-80 b), L=0.5 cm -> tau=%.2f, T=%.2f" % (nH, tau, math.exp(-tau)),
  rows=[dict(SPL_dB=spl, p_Pa=20e-6*10**(spl/20)*math.sqrt(2) , drho_over_rho=20e-6*10**(spl/20)*math.sqrt(2)/K, dT_over_T=tau*20e-6*10**(spl/20)*math.sqrt(2)/K, counts_per_state_5sigma=2*(5/(tau*20e-6*10**(spl/20)*math.sqrt(2)/K))**2) for spl in (100, 120, 140, 160)],
  surface_motion=dict(amp_um=10, dL_over_L=10e-6/5e-3, dT_over_T_local=tau*10e-6/5e-3, note="Known term: a Faraday-wave surface or tray motion changes the path by microns, ~1e5 times the compressibility effect; it averages out over many wavelengths and a flat sealed tray, so build the model, then look only for excess above it."),
  reading="The acoustic-density modulation of transmission is ~1e-8 at 120 dB: it needs ~1e17 detected counts per state, not feasible. The test is only meaningful as an excess over mechanical (path-length) and temperature terms, with the detected-count budget stated up front. Honest expectation: null, bound set by counts and mechanics.")
# (3) neutron interferometer
lam = 1.4e-10; A = 1e-3; v = h/(m_n*lam); q = 2*math.pi*m_n**2*g*lam*A/h**2
phiS_full = 2*m_n*A*Om_E/hbar; B = 50e-6; l = 0.01; phiB = mu_n*B*(l/v)/hbar
def fit_residual(alphas, N_per, V=0.5, eps_sin=0.0, eps_const=0.0, seed=0):
    r = np.random.default_rng(seed); sig = 1/(V*math.sqrt(N_per))
    ph = q*np.sin(alphas) + eps_const + eps_sin*np.cos(alphas) + sig*r.standard_normal(len(alphas))
    X = np.stack([np.ones_like(alphas), np.sin(alphas), np.cos(alphas)], 1); b, *_ = np.linalg.lstsq(X, ph, rcond=None); C = np.linalg.inv(X.T@X)*sig**2
    return b, np.sqrt(np.diag(C)), sig
al = np.deg2rad(np.linspace(-90, 90, 13)); mde = []
for N in (1e3, 1e4, 1e5, 1e6, 1e7, 1e8, 1e10):
    _, sd, sig = fit_residual(al, N); mde.append(dict(counts_per_angle=N, sigma_phase_per_angle_rad=sig, sd_gravity_coeff_rad=float(sd[1]), MDE_5sigma_residual_const_rad=float(5*sd[0]), MDE_5sigma_gravity_fraction=float(5*sd[1]/q)))
inj = []
for tr in range(200):
    b, sd, _ = fit_residual(al, 1e6, eps_const=0.02, seed=tr); inj.append(b[0])
# test-mass swap near one path
M = 1.0; rr = 0.05; d_arm = 0.03; Lint = 0.05; phiN = m_n*(G*M/rr**2*d_arm)*(Lint/v)/hbar
def swap_ab(N_total, alpha_true=0.0, song_eps=0.0, V=0.5, seed=0):
    r = np.random.default_rng(seed); sig = 1/(V*math.sqrt(N_total/4)); cells = {}
    for mass in (+1, -1):                                  # +1 dense, -1 light (equal geometry)
        for song in (+1, -1):
            cells[(mass, song)] = (0.5*(1 + mass*0.9)*phiN)*(1 + alpha_true*(mass == 1)) + song_eps*mass*song*phiN + sig*r.standard_normal()
    inter = (cells[(1, 1)] - cells[(1, -1)] - cells[(-1, 1)] + cells[(-1, -1)])/4; main = (cells[(1, 1)] + cells[(1, -1)] - cells[(-1, 1)] - cells[(-1, -1)])/4
    return inter, main, sig
sw = [dict(N_total=N, sigma_cell_rad=1/(0.5*math.sqrt(N/4)), MDE_5sigma_alpha_rel_to_newton=5*(1/(0.5*math.sqrt(N/4)))/math.sqrt(1)/(0.95*phiN)) for N in (1e6, 1e8, 1e10, 1e12)]
out["neutron_interferometry"] = dict(precedent="COW 1975: Delta phi = q sin(alpha), q = 2 pi m_n^2 g lambda A / h^2", lambda_nm=lam*1e9, loop_area_cm2=A*1e4, q_rad=q, neutron_speed_m_s=v,
  sagnac_full_Earth_rate_phase_rad=phiS_full, sagnac_note="Werner 1979: phase = 2 m_n A (Omega . n)/hbar; varies with loop orientation as a*sin(alpha)+b*cos(alpha) at the site latitude, so it is degenerate with gravity for tilt about ONE axis; tilt about a second axis (or reversing the loop sense/beam direction) and the known latitude break it.",
  magnetic_Earth_field_phase_rad_per_cm=phiB, magnetic_note="phi_B = mu_n B t / hbar (polarized); a 1% arm-to-arm field difference gives ~1.6e-4 rad: needs mu-metal + compensation coils; tilting in the Earth field adds a cos/sin term like Sagnac.",
  tilt_and_subtract=dict(angles_deg=list(np.linspace(-90, 90, 13)), model="phi(alpha)= c + q_fit sin(alpha) + s cos(alpha)", rows=mde, injected_const_0p02_recovered_mean=float(np.mean(inj)), injected_sd=float(np.std(inj)),
    reading="Fit and remove sin(alpha) (gravity, known q); the residual constant, cos(alpha) and tilt-independent terms are other forces/offsets (Sagnac, magnetic, thermal). Orientation flip alpha -> -alpha with the sign test: gravity is odd, constant is even."),
  test_mass_swap=dict(geometry="1 kg dense mass 5 cm from one arm; arm separation 3 cm; interaction length 5 cm", newtonian_phase_rad=phiN, rows=sw,
    design="2x2: dense/light test mass (same geometry) x song lock-in ON/OFF; main effect = mass term (composition-dependent coupling alpha), interaction = song x mass.",
    bounds="Chameleon: Lemmel et al. 2015, Li et al. 2016 (neutron); Hamilton et al. 2015 (atom interferometer, alternative partner lab); short-range: Jenke et al. 2014. Our twin MDE in alpha is orders weaker than those bounds. Value is the method and pipeline, not the limit."))
Path("tier4_licensed_lab_results.json").write_text(json.dumps(out, indent=1, default=float))
print(round(q, 1), round(phiS_full, 2), round(phiB, 4), phiN); print([ (r["counts_per_angle"], r["MDE_5sigma_residual_const_rad"]) for r in mde]); print(out["neutron_interferometry"]["tilt_and_subtract"]["injected_const_0p02_recovered_mean"], sw[0])
print(out["neutron_transmission"]["rows"][1], out["neutron_transmission"]["model"])

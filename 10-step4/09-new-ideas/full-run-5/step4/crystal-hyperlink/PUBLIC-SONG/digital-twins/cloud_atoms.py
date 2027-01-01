#!/usr/bin/env python3
"""CLOUD-LINK + LIGHT-ATOM-QUBIT + WGM CAROUSEL twin (). ANALOGS, not quantum systems.
(1) photonic atom/molecule: coupled WGM splitting 2g, thermo-optic detuning; classical polarization-OAM 'entanglement' (Spreeuw, Found. Phys. 28, 361 (1998)) CHSH stand-in.
(2) lab tier: silica microsphere/microtoroid cavity QED (Aoki et al., Nature 443, 671 (2006); Kimble/Vahala), NV-diamond spin qubit T2 (named only).
(3) WGM carousel (Arnold et al., Opt. Express 17, 2009): orbiting nanoparticle lap time and resonance shift.
Cloud chamber + walking-droplet hydrodynamic analogs: Couder & Fort PRL 97, 154101 (2006), Fort et al. PNAS 107, 17515 (2010), Harris & Bush 2013-14, Perrin 2017. Twin only; ASSUMED numbers."""
import json, math
from pathlib import Path
import numpy as np
from scipy import special
OUT = Path("twin-results"); lam = 532e-9; c = 2.998e8; R = {"label": "ANALOG, not quantum. Twin only."}
# (1) photonic molecule
n_w = 1.333; a = 25e-6; Qs = (1e5, 1e6, 1e7); om = 2*math.pi*c/lam
pm = {}
for gap_nm in (50, 150, 300, 600):
    kap = lam/ (2*math.pi*math.sqrt(n_w**2 - 1)); g_rel = 0.5*math.exp(-gap_nm*1e-9/kap)*1e-4        # g/omega ~ 5e-5 e^{-gap/decay} (ASSUMED prefactor)
    pm[f"gap={gap_nm} nm"] = dict(split_2g_over_omega=2*g_rel, split_GHz=2*g_rel*om/2/math.pi/1e9, linewidth_GHz={f"Q={q:.0e}": om/q/2/math.pi/1e9 for q in Qs}, resolved_at_Q1e6=bool(2*g_rel*om > om/1e6))
dnT = -1e-4/n_w; th = {f"{dT*1e3:g} mK": dict(relative_shift=dnT*dT, shift_over_linewidth_Q1e6=abs(dnT*dT)*1e6) for dT in (1e-4, 1e-3, 1e-2)}
# polarization-OAM classical CHSH stand-in with vector beam: E(a,b)=cos(2(a-b)) -> S=2 sqrt2; sensitivity to a phase shift phi (song/spin/heat) through S(phi)=2 sqrt2 cos(phi) and the quadrature channel sin(phi)
def chsh(phi, N):
    r = np.random.default_rng(1); A = (0, math.pi/4); B = (math.pi/8, 3*math.pi/8); S = 0.0
    for i, aa in enumerate(A):
        for j, bb in enumerate(B):
            p = (1 + math.cos(2*(aa - bb) + phi))/2; k = r.binomial(N, p); E = 2*k/N - 1; S += (-1 if (i == 0 and j == 1) else 1)*E
    return S
S0 = [chsh(0.0, int(N)) for N in (1e4, 1e6, 1e8)]
R["photonic_molecule"] = dict(coupling=pm, thermo_optic_detuning=th, CHSH_stand_in=dict(S_at_phi0_vs_counts={"1e4": S0[0], "1e6": S0[1], "1e8": S0[2]}, max_classical_nonseparable=2*math.sqrt(2), note="Same-beam polarization-OAM nonseparability can reach S = 2 sqrt2 without any quantum nonlocality (Spreeuw 1998): ANALOG; a song/spin/heat dependence of S or of the splitting beyond the coupled-mode/thermo-optic prediction is the candidate; phase sensitivity ~ 1/(V sqrt(N)) per quadrature",
  mie_prediction="resonance x positions from rainbow.json cloud_link_mdr (x ~ 30.10, 30.50, 30.90, 31.30 at n = 1.333, spacing 0.40, Q_sca peaks ~2.1)"))
R["lab_tier_named_only"] = dict(items=["silica microsphere / microtoroid cavity QED with atoms (Aoki et al. 2006; Kimble and Vahala groups)", "coupled NV-diamond spin qubit: T2/coherence under song, spin and heat on/off"], note="partner-lab only; no numbers in public files beyond citations; checks: cavity shift and T2 vs the lock-in conditions against thermal/vibration drift")
# (3) carousel
res = {}
for F_pN in (0.3, 1.0, 3.0):
    rp = 100e-9; mu = 1e-3; v = F_pN*1e-12/(6*math.pi*mu*rp); Rs = 50e-6; lap = 2*math.pi*Rs/v; res[f"F={F_pN} pN"] = dict(speed_um_s=v*1e6, lap_s=lap, lap_shift_per_mK_water_viscosity=0.024*1e-3*lap)
R["wgm_carousel"] = dict(system="100 nm particle in water orbiting a 50 um silica microsphere in the evanescent field (Arnold 2009), radiation-pressure force F balanced by Stokes drag", rows=res, known_terms="viscosity vs temperature (water -2.4%/K: lap time shifts 2.4e-5 per mK), resonance thermo-optic shift (above), acoustic streaming, Brownian jitter of the lap time, centrifugal/Coriolis from stage spin (tiny); residual lap-time or resonance shift at song/spin/heat lock-in beyond these is the candidate")
# cloud chamber + walking droplets (analog hydrodynamics)
from scipy.optimize import brentq
def faraday_lambda(f_d, rho=960.0, sig=0.0206, g=9.81):
    w0 = math.pi*f_d; k = brentq(lambda k: g*k + sig*k**3/rho - w0**2, 1, 1e5); return 2*math.pi/k
lamF = {f"{f} Hz drive": faraday_lambda(f)*1e3 for f in (50, 80, 100)}
j1 = special.jn_zeros(1, 3)
R["cloud_chamber"] = dict(home="diffusion cloud chamber: isopropanol vapor + dry ice (-30 C slab): FLAMMABLE and COLD: ventilate, no ignition sources, gloves/eye protection, small volumes; tracks from a KCl salt-substitute source and from cosmic muons (coincidence with CosmicWatch/WATER-CHERENKOV); fresh condensation droplets (~um) are a rainbow/glory/OAM target while they fall (Mie x ~ 10, bows blurred) ", tier4="Cf-252 tracks in a sealed chamber at a licensed lab: named only, numbers sealed", analog_note="tracks are classical condensation along ionization paths")
R["walking_droplets"] = dict(label="ANALOG (hydrodynamic pilot-wave), not quantum", faraday_wavelength_mm=lamF, silicone_oil_20cSt_note="lambda_F = 2 pi / k from g k + sigma k^3/rho = (pi f)^2", orbit_quantization="Fort et al. 2010: in a rotating bath, orbit radii are quantized by the wave-field structure: first force-free radii near the zeros of J1(k_F r): k_F r = %.2f, %.2f, %.2f (r/lambda_F = %.2f, %.2f, %.2f); compare the bench orbits to the published pilot-wave model; Harris & Bush 2013-14 (tunneling, circular orbits), Perrin et al. 2017 (as supplied)" % (j1[0], j1[1], j1[2], j1[0]/2/math.pi, j1[1]/2/math.pi, j1[2]/2/math.pi),
  coriolis="rotating bath at Omega gives Landau-like orbits with radius set by 2 Omega v / g_eff balance (SPIN module hardware); magnetic droplet (ferrofluid walker) in a coil gradient gives a harmonic potential F = -kappa r", lockin="song drive, spin (rotating bath), heat; compare orbit-radius histograms to the published model with the DROPLET-DETECTOR pipeline; deviation = candidate (analog, not evidence of quantum)")
(OUT/"cloud_atoms.json").write_text(json.dumps(R, indent=1, default=float)); print(S0, lamF, list(res.items())[0], pm["gap=150 nm"])

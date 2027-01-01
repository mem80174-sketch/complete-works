#!/usr/bin/env python3
"""TWISTED-LIGHT twin (): optical vortex (spiral phase plate, q-plate, printed fork hologram) vs plain Gaussian beam as an A/B on the oil heat spot.
Refs: Allen et al., PRA 45, 8185 (1992) OAM of LG modes; He et al., PRL 75, 826 (1995) OAM torque on absorbing particles; Marrucci et al., PRL 96, 163905 (2006) q-plate;
electron vortex beams (the particle analog): Uchida & Tonomura, Nature 464, 737 (2010); Verbeeck, Tian & Schattschneider, Nature 467, 301 (2010). Twin only."""
import json, math
from pathlib import Path
import numpy as np
from scipy import special
OUT = Path("twin-results"); OUT.mkdir(exist_ok=True)
lam = 532e-9; P = 1e-3; c = 2.998e8; kB = 1.380649e-23; T = 295.0; omega = 2*math.pi*c/lam
w0 = 1.0e-3                                                     # beam waist (m) at the oil surface
def lg_intensity(r, l, w=w0):
    x = 2*r*r/w**2; I = x**abs(l)*np.exp(-x); return I
def stats_for(l):
    r = np.linspace(0, 6*w0, 6000); I = lg_intensity(r, l); dr = r[1]-r[0]; norm = (2*np.pi*r*I).sum()*dr; I = I/norm*P
    Ipk = I.max(); rpk = r[I.argmax()]; core = r[np.argmax(I > 0.01*Ipk)]            # radius where I first exceeds 1% of peak
    return dict(l=l, peak_irradiance_W_m2=float(Ipk), ring_radius_mm=float(rpk*1e3), dark_core_radius_mm_1pct=float(core*1e3), centre_irradiance_W_m2=float(I[0]))
rows = [stats_for(l) for l in (0, 1, 2, 5)]
# plain beam with the same power and the same ring-peak irradiance sets A/B (peak heating matched by reducing power)
tau_per_W = lambda l: l/omega                                     # N m per W absorbed (l hbar per photon, photon rate P/(hbar omega))
a = 50e-6; mu = 1e-3                                              # absorbing 50 um particle, water-like viscosity (tray surface layer would be higher: use Stokes-like estimate)
res = []
for l in (1, 2, 5, 10):
    tau = tau_per_W(l)*P; Om = tau/(8*math.pi*mu*a**3); Dr = kB*T/(8*math.pi*mu*a**3)
    res.append(dict(l=l, torque_Nm_1mW_fully_absorbed=tau, spin_rate_rad_s=Om, rot_diffusion_rad2_s=Dr, drift_over_diffusion_rms_in_100s=Om*100/math.sqrt(2*Dr*100), time_for_5sigma_s=(5*math.sqrt(2*Dr)/Om)**2))
fork = dict(spiral_phase_plate_step_um_per_l=lam*1e6/(1.5 - 1), q_plate_orders="q=1/2 gives l = +-2 for circular polarization (sign flips with handedness)", fork_hologram_efficiency_first_order=dict(binary_amplitude=0.10, binary_phase=0.34, blazed_ideal=1.0))
R = dict(label="Twin only. OAM vs plain A/B for the oil heat spot; electron vortex beams are the particle analog.", refs=["Allen et al. 1992", "He et al. 1995", "Marrucci et al. 2006", "Uchida & Tonomura 2010", "Verbeeck et al. 2010"], waist_mm=w0*1e3, power_W=P, beam_rows=rows, torque_on_absorbing_particle=res, optics=fork,
  A_B_design="A = plain Gaussian, B = vortex l=+1, C = vortex l=-1 (same optics, same power, same ring irradiance). B-C isolates the OAM sign at identical intensity profile and identical heating: a sign-odd residual is the candidate; B-A also contains the intensity-profile difference (known thermal/Marangoni difference). Randomize order.",
  honest="Known effects: the ring heats and drives Marangoni flow with no net swirl (sign-even); OAM torque on a fully absorbing 50 um particle at 1 mW is ~3e-19 N m (spin ~1e-4 rad/s), comparable to Brownian rotation, so one tracked particle needs ~2.2 h per 5 sigma at l=1, ~5 min at l=5 and ~80 s at l=10 (water-like viscosity, all light absorbed by the particle; real spots in oil with partial absorption are slower). Conventional expectation is a null on B-C; a hit would be a polarization/handedness or optics-asymmetry leak first (check by swapping the plate, flipping it, and q-plate handedness).")
(OUT/"twisted_light.json").write_text(json.dumps(R, indent=1, default=float)); print(json.dumps(rows, indent=0)[:900]); print(json.dumps(res, indent=0)[:1200])

#!/usr/bin/env python3
"""EdH-HELIX twin (): ferromagnetic helix on a torsion fiber in oil, coil flipping magnetization at the lock-in beat.
Einstein-de Haas (Einstein & de Haas, Verh. DPG 17, 152 (1915)); torque = (dM/dt) V (2 m_e/(g' e)), g' ~ 1.92 for iron (Scott, RMP 34, 102 (1962)).
CHIRAL PAIR (+/- helix), position swap ABBA. Parity precedent: Wu et al., Phys. Rev. 105, 1413 (1957). Links: DOUBLE-HELIX (counter-twisted vortex beams) and SPIN-MAG ZONE (Barnett, eddy, shield). Twin only; ASSUMED parameters."""
import json, math
from pathlib import Path
import numpy as np
OUT = Path("twin-results"); rng = np.random.default_rng(4460)
me = 9.1093837e-31; e = 1.602176634e-19; gp = 1.92; k_edh = 2*me/(gp*e); Ms = 1.7e6
d = 0.5e-3; Lw = 0.02; Vh = math.pi*(d/2)**2*Lw; rho = 7870.0; mass = rho*Vh; Rh = 3e-3; I = mass*Rh**2*1.0
G_W = 1.6e11; d_f = 25e-6; L_f = 0.10; kappa = math.pi*G_W*d_f**4/(32*L_f); w0 = math.sqrt(kappa/I)
mu_oil = {"20 cSt": 0.0194, "100 cSt": 0.0971, "1000 cSt": 0.971}; fbeat = 1.58208
def resp(f, mu, kap=kappa):
    b = 8*math.pi*mu*Rh**3*2.0*0 + 8*math.pi*mu*Rh**3                      # rotational drag of a compact body of radius ~Rh (helix is looser: factor ~1)
    w = 2*math.pi*f; tau = Vh*Ms*w*k_edh; H = 1/abs(kap - I*w*w + 1j*b*w); return tau, tau*H, b, abs(H)
rows = []
for name, mu in mu_oil.items():
    for f in (0.1, fbeat, 5.0, 20.0):
        tau, th, b, H = resp(f, mu); delta = math.sqrt(2*(mu/960.0)/(2*math.pi*f)); U0 = th*Rh*2*math.pi*f
        rows.append(dict(oil=name, f_Hz=f, EdH_torque_amp_Nm=tau, angle_amp_rad=th, lever_1m_um=2*th*1e6, stokes_layer_mm=delta*1e3, oil_streaming_m_s_upper=U0**2/(2*math.pi*f*delta)))
flip = dict(dL_per_flip=2*Ms*Vh*k_edh, note="full +M to -M flip transfers dL = 2 Ms V (2 m_e/(g' e)); the reaction angular impulse on the helix")
# magnetic torque leak (in phase with M) vs EdH (quadrature): lock-in phase separation
m_mom = Ms*Vh; leak = {}
for shield, Bres in (("none (Earth)", 5e-5), ("mu-metal 1e-2", 5e-7), ("mu-metal + comp 1e-4", 5e-9)):
    for mis in (1e-2, 1e-3):
        tl = m_mom*Bres*mis; leak[f"{shield}, misalign {mis}"] = dict(magnetic_torque_Nm=tl, over_EdH_at_beat=tl/resp(fbeat, 0.0194)[0])
# chiral pair ABBA with position (fabrication) bias
def abba(eps_chi, bias=0.5, sig=0.2, N=40, rs=None):
    r = rs; est = []
    for _ in range(N):
        # positions P1,P2; helices H+ and H-; run A: (H+ at P1, H- at P2), B: swapped; signal = bias_pos + chi*eps*(+-1) + noise
        yA = (bias*1 + eps_chi) - (bias*(-1) - eps_chi) if False else (bias + eps_chi*(+1)) - (-bias + eps_chi*(-1))
        a = (bias + eps_chi) + sig*r.standard_normal() ; a2 = (-bias - eps_chi) + sig*r.standard_normal()      # (P1:H+, P2:H-) differential
        b = (bias - eps_chi) + sig*r.standard_normal() ; b2 = (-bias + eps_chi) + sig*r.standard_normal()      # swapped
        est.append(((a - a2) - (b - b2))/4)
    return float(np.mean(est)), float(np.std(est)/math.sqrt(N))
r = np.random.default_rng(3); sweep = {}
for eps in (0.0, 0.05, 0.1, 0.2, 0.4):
    m, s = abba(eps, bias=5.0, rs=r); sweep[str(eps)] = dict(estimate=m, sd=s, bias_removed=True)
no_swap = [(5.0 + 0.0 + 0.2*r.standard_normal() - (-5.0) - 0.2*r.standard_normal())/2 for _ in range(5)]
prop = dict(known="a rotating helix in viscous oil is a screw propeller (Purcell 1977): net axial thrust ~ chirality x rotation; order-of-magnitude: negligible at 1e-6 rad amplitude (to be computed from slender-body theory on the bench geometry)", chiral_known_mechanisms=["chiral-induced spin selectivity (CISS) in chiral conductors: real but debated, magnitude unknown for this geometry", "propeller thrust (handedness-odd, known)", "fabrication bias (position-locked; removed by the swap)"],
  bounds="Parity violation in weak interactions: Wu 1957; atomic parity violation (Wood et al., Science 275, 1759 (1997)); molecular-chirality parity-violating energy differences are calculated ~1e-14 J/mol and unobserved. A macroscopic handedness-locked residual would be extraordinary; expect a systematic.")
R = dict(label="Twin only.", constants=dict(helix_volume_m3=Vh, mass_kg=mass, I_kg_m2=I, fiber_kappa_Nm_rad=kappa, torsion_f0_Hz=w0/2/math.pi, k_EdH=k_edh), flip=flip, response_rows=rows,
  oil_swirl="Oil swirl from a ~1e-6 rad oscillation is a Stokes layer of ~2 mm (20 cSt) with steady streaming <1e-12 m/s: effectively zero. The oil is read only through the helix angle. Oil damping makes the system overdamped (b w >> kappa): angle ~ tau/(b w).",
  magnetic_leak_vs_EdH=leak, quadrature_note="EdH torque is proportional to dM/dt (90 deg from M); the Earth-field magnetic torque is proportional to M (in phase): demodulate the quadrature channel; a 1 deg phase error leaks 1.7% of the in-phase torque (ratios above) so the shield and compensation are required: the in-phase magnetic torque is 850 to 8500 x the EdH torque in the Earth field, 8 to 85 x behind mu-metal (residual 1e-2), and 0.1 to 1 x with compensation coils (residual 5 nT); quadrature demodulation then rejects the rest to ~1.7% per degree of phase error.",
  chiral_pair=dict(design="A/B/B/A with the two mirror helices swapped between positions; estimate = ((a - a2) - (b - b2))/4 removes the position-locked bias; handedness-locked residual is the candidate.", eps_sweep=sweep, position_bias_no_swap_example=float(np.mean(no_swap)), known_and_bounds=prop),
  links="DOUBLE-HELIX: the counter-twisted vortex beam (+l/-l) is the acoustic analog and shares the A/B handedness swap; SPIN-MAG ZONE: Barnett magnetization and eddy terms are subtracted the same way; ferro helix = the 'ferro' row.")
(OUT/"edh_helix.json").write_text(json.dumps(R, indent=1, default=float))
print(Vh, mass, I, kappa, w0/2/math.pi); [print(x["oil"], x["f_Hz"], x["EdH_torque_amp_Nm"], x["angle_amp_rad"], x["lever_1m_um"]) for x in rows if x["f_Hz"] == fbeat]; print(flip); print(sweep); print({k: round(v["over_EdH_at_beat"]) for k, v in leak.items()})

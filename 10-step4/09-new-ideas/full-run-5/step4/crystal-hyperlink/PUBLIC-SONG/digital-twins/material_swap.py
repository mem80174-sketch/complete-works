#!/usr/bin/env python3
"""MATERIAL-SWAP twin (composition test). Same protocols, 3 fluids x 3 bead materials. Conventional predictions first, then a fit for a
composition-dependent eps term (equivalence-principle style eta = differential acceleration / g between materials).
Usage: python material_swap.py -> twin-results/material_swap.json/.png. Twin only; our bound will be far weaker than lab EP tests."""
import json, math
from pathlib import Path
import numpy as np
from scipy.optimize import brentq
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
OUT = Path("twin-results"); rng = np.random.default_rng(4460); g = 9.81
FLUIDS = {  # rho kg/m3, nu m2/s, sigma N/m  (typical catalog values; ASSUMED where brands vary)
    "silicone oil 20 cSt": (950, 20e-6, 0.0206), "light mineral oil (~25 cSt, ASSUMED)": (850, 25e-6, 0.030), "water": (998, 1.0e-6, 0.072)}
def faraday(rho, nu, sig, f_drive=80.0):
    w0 = 2*math.pi*f_drive/2; k = brentq(lambda k: g*k + sig*k**3/rho - w0**2, 1, 1e5)
    gam = 2*nu*k**2; a_c = 4*gam*w0/k                                    # Mathieu tongue, weak damping, deep layer
    return dict(k_per_m=k, wavelength_mm=2e3*math.pi/k, damping_gamma_s=gam, Gamma_F=a_c/g, capillary_fraction=sig*k**3/rho/w0**2)
fl = {n: faraday(*p) for n, p in FLUIDS.items()}
rho0, c0, k40 = 1.2, 343.0, 2*math.pi*40e3/343.0
BEADS = {"EPS foam": (20.0, 0.995, 0.49), "soda-lime glass": (2500.0, 1.0, 1.0), "aluminum": (2700.0, 1.0, 1.0)}   # rho, f1, f2 (f2 from formula below)
def gorkov(rho_p):
    f1 = 1.0 - 0.0   # solids are ~1e4-1e5x stiffer than air: f1 = 1 - kappa_p/kappa_0 ~ 1 (EPS ~0.995)
    f2 = 2*(rho_p - rho0)/(2*rho_p + rho0)
    P_req = math.sqrt(4*rho0*c0**2*rho_p*g/((f1 + 1.5*f2)*k40))          # small-sphere standing-wave Gor'kov limit
    return dict(f1=f1, f2=f2, contrast=f1 + 1.5*f2, P_required_Pa=P_req, P_required_dB=20*math.log10(P_req/2e-5/math.sqrt(2)))
bd = {n: gorkov(p[0]) for n, p in BEADS.items()}
for n in bd: bd[n]["f1"] = BEADS[n][1]; bd[n]["contrast"] = bd[n]["f1"] + 1.5*bd[n]["f2"]
# eta fit: inferred g per material from sag at fixed pressure: g_i = K_i z_i / m_i, with K_i/m_i = contrast_i k^2 P^2 /(rho_i rho0 c0^2) * const
def eta_trial(eta_true, sd_rho=0.01, sd_R=0.005, sd_P=0.003, sd_z=0.002, kR_model=0.0):
    out = {}
    for n, (rho, f1, _) in BEADS.items():
        if n == "EPS foam": continue                                        # EPS density varies ~5-10% bead to bead: model check only, not EP
        coef = 1 + (eta_true if n == "aluminum" else 0.0)
        z_true = coef*rho/bd[n]["contrast"]*(1 + kR_model*(n == "aluminum"))
        meas = z_true*(1 + sd_z*rng.standard_normal())*(1 + 2*sd_P*rng.standard_normal())   # P enters squared
        rho_est = rho*(1 + sd_rho*rng.standard_normal()); out[n] = meas*bd[n]["contrast"]/rho_est
    return out["aluminum"]/out["soda-lime glass"] - 1
null = np.array([eta_trial(0) for _ in range(4000)]); sd1 = float(null.std())
rows = []
for nb in (1, 4, 16, 64):
    sd = sd1/math.sqrt(nb); rows.append(dict(bead_pairs=nb, sigma_eta=sd, eta_MDE_5sigma=5*sd))
inj = np.array([eta_trial(0.05) for _ in range(2000)])
R = dict(faraday_80Hz_drive=fl, gorkov_40kHz_beads=bd,
  model_note="Faraday: Mathieu-tongue threshold a_c = 4 gamma omega0 / k with gamma = 2 nu k^2 (deep layer, weak damping). This UNDERESTIMATES thresholds for thin, viscous layers (measured 20 cSt values are higher); use Kumar & Tuckerman 1994 for the real prediction. Gor'kov: small-sphere limit (kR = %.2f for 1 mm beads); finite-size corrections of several %% are part of what the swap tests." % (k40*0.5e-3),
  composition_fit=dict(method="Same session, same P: sag z_i ~ rho_i/contrast_i/P^2. Ratio aluminum/glass removes P and k; inferred eta = (g_Al/g_glass) - 1. Bead density 1%%, radius 0.5%%, pressure drift between swaps 0.3%%, sag 0.2%% per bead (ASSUMED)".replace("%%", "%"),
    sigma_eta_single_pair=sd1, rows=rows, injection_eta_0p05=dict(mean=float(inj.mean()), sd=float(inj.std())),
    dominant_systematic="Bead density and size (weigh each bead on a 1 mg scale and measure under a microscope); finite-kR correction differs between materials only through f2, which is ~1 for both dense beads.",
    charge_to_mass="Charged beads: add a DC field across the node (Millikan-in-the-node). Measured q/m differences are ordinary triboelectric charging; the 0-volt vs +/-V ABBA separates them."),
  existing_bounds=dict(Eotvos_1922="eta ~ 1e-8 (Eotvos, Pekar, Fekete, Ann. Phys. 1922)", Eot_Wash_2008="eta(Be-Ti) = (0.3 +/- 1.8) x 1e-13 (Schlamminger et al., PRL 100, 041101)",
    MICROSCOPE_2022="eta(Ti-Pt) = [-1.5 +/- 2.3(stat) +/- 1.5(syst)] x 1e-15 (Touboul et al., PRL 129, 121102; first result PRL 119, 231101, 2017)"),
  honest="Our single-pair sigma_eta ~ %.1e is about 10^10 to 10^12 times weaker than Eot-Wash and MICROSCOPE. Composition terms coupling to baryon number per mass differ between Al and SiO2 by only ~1e-3, which costs another factor of 1000. The value is a home-scale demonstration of the method and a check of the Gor'kov and Faraday models across materials, not a competitive EP test." % sd1,
  fluids_walkers="Water is too low-viscosity for stable walkers at these frequencies; use it for the Faraday and lever channels only.",
  bom="Mineral oil (light, 500 mL) ~$8; distilled water ~$2; glass beads 1 mm ~$8; aluminum balls 1-2 mm ~$12; EPS beads ~$5; 1 mg pocket scale ~$25. Total ~$60.", label="Twin only; cannot prove new physics.")
(OUT/"material_swap.json").write_text(json.dumps(R, indent=1, default=float))
for n, v in fl.items(): print(n, {k: round(x, 4) for k, x in v.items()})
for n, v in bd.items(): print(n, {k: round(x, 3) for k, x in v.items()})
print("sigma_eta", sd1, rows, R["composition_fit"]["injection_eta_0p05"])
fig, ax = plt.subplots(1, 2, figsize=(11, 4))
ax[0].bar(list(fl), [v["Gamma_F"] for v in fl.values()]); ax[0].set_ylabel("Gamma_F (deep-layer estimate)"); ax[0].tick_params(axis="x", labelsize=7); ax[0].set_title("Faraday threshold at 80 Hz by fluid (twin)", fontsize=9)
ax[1].hist(null, 60, alpha=0.6, label="null"); ax[1].hist(inj, 60, alpha=0.6, label="injected eta = 0.05"); ax[1].set_xlabel("inferred eta (Al vs glass)"); ax[1].legend(fontsize=8); ax[1].set_title("MATERIAL-SWAP composition fit, one bead pair", fontsize=9)
fig.savefig(OUT/"material_swap.png", dpi=110, bbox_inches="tight")

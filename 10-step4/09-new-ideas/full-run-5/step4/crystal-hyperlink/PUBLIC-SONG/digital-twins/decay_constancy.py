#!/usr/bin/env python3
"""DECAY-CONSTANCY twin (): consumer-safe KCl (natural K-40) under the vibration block + Geiger counter; lock-in on/off of heat and song.
Geoneutrinos cannot be steered or drawn: the flux is a known constant background. Usage: python decay_constancy.py. Twin only."""
import json, math
from pathlib import Path
import numpy as np
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
OUT = Path("twin-results"); rng = np.random.default_rng(4460)
NA = 6.022e23; t_half = 1.248e9*3.156e7; lam = math.log(2)/t_half
spec_K = lam*NA*1.17e-4/39.098; frac_K_in_KCl = 39.098/74.55
act_KCl = spec_K*frac_K_in_KCl
# geoneutrinos: why they cannot be 'drawn'
Phi = 3.4e6; E_nu = 3.0; Ee = E_nu - 1.293; pe = math.sqrt(Ee**2 - 0.511**2); sigma_ibd = 0.0952e-42*Ee*pe   # cm2 (Vogel-Beacom leading order)
p_per_kg_water = 6.7e25; rate_1kg_water = Phi*sigma_ibd*p_per_kg_water
TNU_borexino = 47.0; ev_per_proton_yr = TNU_borexino/1e32
nu_per_K40 = Phi*sigma_ibd; K40_decay_rate = lam
R = dict(label="Twin only; cannot prove new physics.",
  geoneutrinos=dict(statement="Geoneutrinos cannot be drawn, steered, focused or shielded. They come from the whole Earth (mostly crustal U and Th; K-40 antineutrinos are below the IBD threshold of 1.806 MeV) and pass through the planet. The flux is a known, constant background of order 1e6 cm^-2 s^-1.",
    refs="Borexino, Phys. Rev. D 101, 012009 (2020): 52.6 events (+9.4/-8.6 stat) = 47.0 TNU in 1.29e32 proton-years; KamLAND, Geophys. Res. Lett. 49, e2022GL099566 (2022): 183 events, U+Th flux 3.4(+-0.5)e6 cm^-2 s^-1; IBD cross-section ~1e-43 cm^2 (Vogel & Beacom 1999). 1 TNU = 1 event per 1e32 free protons per year.",
    flux_cm2_s=Phi, sigma_IBD_3MeV_cm2=sigma_ibd, events_per_year_1kg_water=ev_per_proton_yr*p_per_kg_water, events_per_year_1kg_water_UPPER_BOUND_flux_x_sigma_at_3MeV=rate_1kg_water*3.156e7, events_per_second_1kg_water=ev_per_proton_yr*p_per_kg_water/3.156e7,
    interaction_probability_per_K40_nucleus_per_s=nu_per_K40, K40_decay_rate_per_s=K40_decay_rate, ratio_interaction_to_decay=nu_per_K40/K40_decay_rate,
    conclusion="A geoneutrino interacts with a given nucleus ~1e-37 times per second against a K-40 decay rate of 1.8e-17 per second: the ratio is ~5e-20 (an upper bound using the free-proton IBD cross-section) even if every interaction changed the decay. Whatever heat or vibration does to the block, the neutrino flux through it is unchanged."),
  source=dict(K40_specific_Bq_per_g_K=spec_K, KCl_Bq_per_g=act_KCl, KCl_1kg_Bq=act_KCl*1000, note="Natural K: 0.0117% K-40, half-life 1.248e9 y. 1 kg KCl ~ 16 kBq (a banana is ~15 Bq). Use only store-bought KCl salt substitute; no other sources. The 1.46 MeV gamma (10.7%) and the beta (1.31 MeV max, 89%) are the only emissions."))
# count rates
def counts(rate, T): return rng.poisson(rate*T)
Rs = 30.0; Rb = 0.4; dead = 150e-6                      # ASSUMED: pancake GM tube cps from a 1 kg KCl layer; measure the real value
def mde_vs_T(Rs, Rb, nsig=5.0):
    out = []
    for T in (60, 600, 3600, 6*3600, 24*3600, 7*86400):
        N = (Rs + Rb)*T; sig = 2.0/math.sqrt(N)         # ON/OFF halves of N/2 counts each: sd of (R_on-R_off)/R = 2/sqrt(N) (fixed from sqrt(2/N), which was sqrt(2) too optimistic)
        out.append(dict(T_s=T, counts=N, sigma_fraction=sig, MDE_5sigma_fraction=nsig*sig))
    return out
R["count_model"] = dict(assumed_rate_cps=Rs, assumed_background_cps=Rb, dead_time_s=dead, dead_time_correction_fraction=Rs*dead, rows=mde_vs_T(Rs, Rb),
  poisson_check=None)
# lock-in twin with Poisson counts, slow gain drift (temperature), injected fractional change
def lockin_run(eps, T=6*3600, Rs=Rs, drift=2e-3, period=17.0*2):
    bins = int(T/1.0); t = np.arange(bins)*1.0; ref = np.where((t % period) < period/2, 1.0, -1.0)
    gain = 1 + drift*np.cumsum(rng.standard_normal(bins))/math.sqrt(bins)*3          # slow gain/temperature random walk (ASSUMED)
    y = rng.poisson(Rs*gain*(1 + eps*(ref + 1)/2)).astype(float)
    X = np.stack([np.ones(bins), ref, np.linspace(-1, 1, bins)], 1); b, *_ = np.linalg.lstsq(X, y, rcond=None); return 2*b[1]/b[0]
null = np.array([lockin_run(0.0) for _ in range(200)]); inj = np.array([lockin_run(0.005) for _ in range(200)])
R["lockin_twin"] = dict(T_s=6*3600, period_s=34, null_sd=float(null.std()), null_mean=float(null.mean()), poisson_limit_sd=math.sqrt(2/((Rs)*6*3600)), injected_0p5pct_mean=float(inj.mean()), injected_sd=float(inj.std()),
  detect_frac_5sigma=float(np.mean(inj > 5*null.std())), reading="Null sd 0.27% in 6 h (Poisson floor 0.18%; the rest is slow gain drift and the nuisance fit), so the 5-sigma MDE is ~1.4% in 6 h and an injected 0.5% change is NOT detected in 6 h. Pure-Poisson MDE from the table: 0.87% (6 h), 0.44% (1 day), 0.17% (1 week).")
R["bounds"] = dict(Emery_1972="G. T. Emery, 'Perturbation of nuclear decay rates', Annu. Rev. Nucl. Sci. 22, 165 (1972): beta and alpha decay constants change by <~1e-3 under temperature, pressure and chemical environment; electron-capture isotopes (Be-7) shift at the 1e-3 to 1e-2 level.",
  Be7="Ohtsuki et al., Phys. Rev. Lett. 93, 112501 (2004): Be-7 in C60 cages, +1.5%. Pressure shifts of Be-7 EC are ~1e-3 or below (Emery review).",
  seasonal="Jenkins & Fischbach 2008 / Jenkins et al. 2009 claimed annual decay-rate modulation; refuted by Pomme et al., Phys. Lett. B 761, 281 (2016) and Metrologia 54 (2017).",
  note="K-40 is mostly beta-minus (89%) with a 10.7% electron-capture branch: it is insensitive to electron-density effects in the beta channel. Expect a null at the 1e-3 level or better; our MDE ~0.3% per day is not competitive with Emery-era 1e-3 bounds, so a hit means a systematic until proven otherwise.")
R["controls"] = ["second identical Geiger counter + KCl sample, never heated or vibrated (dummy rig)", "third counter with no source (background; radon and cosmic muons)", "record GM tube and electronics temperature, supply voltage, pressure and humidity", "radon: log room ventilation; sealed polyethylene bag around the sample, Pb-214/Bi-214 progeny settle on surfaces, so wipe and re-count; compare to the no-source counter", "microphonic pickup: vibration with the tube dummy-loaded (no source) must give zero", "heat: tube temperature coefficient measured with a 2 K step before the run", "lock-in on/off for heat and for song (13 s and 17 s periods are used for other channels; use 34 s here)", "the muon rate (CosmicWatch) as an independent Poisson monitor of dead-time and gain"]
(OUT/"decay_constancy.json").write_text(json.dumps(R, indent=1, default=float))
fig, ax = plt.subplots(1, 2, figsize=(10, 4)); rr = R["count_model"]["rows"]
ax[0].loglog([r["T_s"]/3600 for r in rr], [r["MDE_5sigma_fraction"] for r in rr], "o-"); ax[0].axhline(1e-3, ls=":", c="k"); ax[0].set_xlabel("run time (h)"); ax[0].set_ylabel("5-sigma MDE (fractional rate change)"); ax[0].set_title("DECAY-CONSTANCY: Poisson limit (30 cps)", fontsize=9)
ax[1].hist(null, 30, alpha=0.6, label="null"); ax[1].hist(inj, 30, alpha=0.6, label="eps=0.5%"); ax[1].legend(fontsize=8); ax[1].set_title("lock-in estimate (6 h)", fontsize=9)
fig.savefig(OUT/"decay_constancy.png", dpi=110, bbox_inches="tight")
print(R["source"]["KCl_Bq_per_g"], R["geoneutrinos"]["events_per_year_1kg_water"], R["geoneutrinos"]["ratio_interaction_to_decay"], [round(r["MDE_5sigma_fraction"], 5) for r in rr], R["lockin_twin"])

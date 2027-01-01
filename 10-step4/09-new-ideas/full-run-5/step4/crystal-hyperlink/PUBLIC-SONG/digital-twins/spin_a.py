#!/usr/bin/env python3
"""SPIN twin part A (): (1) rotating-platform modulation (Eot-Wash style), (2) centrifugal g-dial tied to the inverted-oil sweep, (3) gyroscope-weight clean retest, (4) spin-polarized samples (Moody-Wilczek).
Home speeds only (record player to a small shielded enclosed centrifuge, <= 600 rpm for trays). Twin only; parameters ASSUMED. Fringe/refuted claims are labeled as such."""
import json, math
from pathlib import Path
import numpy as np
OUT = Path("twin-results"); OUT.mkdir(exist_ok=True); rng = np.random.default_rng(4460)
R = {"label": "Twin only."}
# (1) rotating modulation: 1/f drift + white noise; signal rides on the rotation frequency (lock-in) vs static with slow flips
FS = 20.0; T = 3600.0; n = int(T*FS); t = np.arange(n)/FS
def pink(nn, fk=0.5):
    f = np.fft.rfftfreq(nn, 1/FS); s = np.ones_like(f); s[1:] = np.sqrt(1 + fk/f[1:]); s[0] = 0
    x = np.fft.irfft(np.fft.rfft(rng.standard_normal(nn))*s, nn); return x/np.std(np.fft.irfft(np.fft.rfft(rng.standard_normal(nn)), nn))
def run(kind, eps=0.2, trials=60):
    est = []
    for _ in range(trials):
        y = 2.0*pink(n) + rng.standard_normal(n)
        if kind == "static-flip-1200s":                      # signal flips sign every 600 s by hand/turntable step
            r = np.sign(np.sin(2*np.pi*t/1200.0 + 0.1))
        else: r = np.cos(2*np.pi*t*float(kind)); 
        y = y + eps*r; X = np.stack([np.ones(n), r, np.linspace(-1, 1, n)], 1); b, *_ = np.linalg.lstsq(X, y, rcond=None); est.append(b[1])
    return float(np.mean(est)), float(np.std(est))
rows = {k: run(k) for k in ("static-flip-1200s", "0.05", "0.5", "2.0")}
sd0 = rows["static-flip-1200s"][1]
R["rotation_modulation"] = dict(model="noise = 2 x (1/f, corner 0.5 Hz) + white; eps=0.2; 3600 s", rows={k: dict(mean=v[0], sd=v[1], snr_gain_vs_static=sd0/v[1]) for k, v in rows.items()}, precedent="Eot-Wash: signals at the turntable frequency and harmonics, detector at rest (Su et al., PRD 50, 3614 (1994); Adelberger, Heckel & Nelson 2003 review).",
  caution="Rotation also modulates every systematic at f_rot and 2 f_rot (imbalance ~ f_rot, centrifugal/tilt ~ f_rot, thermal gradient, magnetic fields in the lab frame): the gain is real only if a material/orientation-locked candidate survives subtraction. Sidereal/solar templates are lost for a fast turntable but kept for a slow one.")
# (2) centrifugal g-dial
G0 = 9.80665; Gam_ref = 22.0; slope = 0.51
tab = []
for rpm in (33.33, 45, 78, 150, 300, 600):
    w = rpm*2*math.pi/60
    for r in (0.02, 0.05, 0.10):
        a = w*w*r; geff = math.hypot(G0, a); tab.append(dict(rpm=rpm, r_m=r, centrifugal_m_s2=a, g_eff_over_g=geff/G0, layer_tilt_deg=math.degrees(math.atan2(a, G0)), Gamma_low_pred=Gam_ref*(geff/G0)**slope, gradient_across_2cm_tray_pct=100*w*w*0.02/geff))
R["g_dial"] = dict(formula="g_eff = sqrt(g^2 + (w^2 r)^2); layer normal tilts by atan(w^2 r / g), so a flat tray must bank (or the platform be gimballed); Gamma_low ~ g_eff^0.51 from the inverted-oil g-sweep (INVERTED-GSWEEP, 500 cSt, 80 Hz, Gamma_ref 22 at 1 g)", rows=tab,
  reading="Record-player speeds change g_eff by < 1% (0.1% at 33 rpm, r = 5 cm): useless as a dial. At r = 5 cm: 150 rpm gives 1.6x g (layer tilt 52 deg), 300 rpm 5.1x (79 deg), 600 rpm 20x (87 deg) with a ~40% g gradient across a 2 cm tray at 600 rpm: keep trays small, radius large, and speeds low (kinetic energy and tray-spill safety); an enclosed, shielded unit only. Viscosity barely moves Gamma_low (<= 1 grid step) so g_eff, not viscosity, is the dial; viscosity sets stability only. Drive axis must follow g_eff.")
# (3) gyro weight retest (clean design). Claim and nulls are cited, not re-derived.
sig_mg = 0.3; per_state_s = 60; cycles = 30; sd_diff_mg = sig_mg/math.sqrt(per_state_s)*math.sqrt(2)/math.sqrt(cycles)
gy = dict(status="FRINGE / REFUTED: Hayasaka & Takeuchi, PRL 63, 2701 (1989) reported mg-scale weight loss for one spin sense (up to ~13,000 rpm; 140-176 g rotors). Faller et al., PRL 64, 825 (1990) and Nitschke & Wilmarth, PRL 64, 2115 (1990; limit -0.025 +- 0.07 mg, more than 2 orders below the claim) found nulls; Quinn & Picard 1990, Imanishi 1991; Lorincz & Tajmar (arXiv 1506.02689) identified precession and vibration artifacts and set |dm/m| < 2.6e-6.",
  design="Sealed rotor+motor+battery unit weighed as ONE closed system on a balance (air drag cancels inside a sealed housing); spin ON/OFF lock-in 120 s period (60 s each), both spin senses, spin axis vertical and horizontal; per material rotor (brass, steel, aluminum, plastic, with oil- or powder-filled hollow rotors); DUMMY identical unit unspun on a second balance; veto channels: 3-axis accelerometer, magnetometer, barometer, thermistor on the pan; precession torque logged.",
  twin_MDE=dict(balance_rms_per_reading_mg=sig_mg, state_s=per_state_s, cycles=cycles, sd_diff_mg=sd_diff_mg, MDE_5sigma_mg=5*sd_diff_mg, MDE_5sigma_rel_140g=5*sd_diff_mg*1e-3/140.0, claimed_effect_rel=6.3e-5, null_bounds_rel=dict(Nitschke_1990=5e-7, Lorincz_Tajmar_2015=2.6e-6)),
  reading="With ordinary 0.3 mg-class balance noise the twin reaches ~4e-7 relative in 1 h: below the claim by 100x and comparable to the best nulls. A hit means precession/vibration/thermal artifact until it survives the dummy, vetoes and both spin senses.")
R["gyro_weight"] = gy
# (4) spin-polarized samples (Moody-Wilczek monopole-dipole)
hbarc = 3.1615e-26; lamC = 3.8616e-13; Nsp = 1.1/9.274e-24; Nnuc = 0.1/1.6605e-27; r = 0.05
V_pair = hbarc*lamC/(8*math.pi*r*r)           # J per pair per unit (g_s g_p / hbar c), lambda >> r limit
F_per_c = 2*V_pair*Nsp*Nnuc/r; dF = 1e-9
R["spin_polarized"] = dict(model="V = hbar g_s g_p /(8 pi m_e c) (sigma.r)(1/(lambda r)+1/r^2) e^{-r/lambda} (Moody & Wilczek, PRD 30, 130 (1984)); 1 cm3 NdFeB magnet (~1.2e23 polarized electron spins) vs a 100 g unpolarized mass at 5 cm; lambda >> r; geometry factor ~1 (order of magnitude)",
  N_spins=Nsp, N_nucleons=Nnuc, force_per_unit_coupling_N=F_per_c, home_force_sensitivity_N=dF, MDE_coupling=dF/F_per_c, existing_bound="|g_s^N g_p^e|/hbar c ~ 1e-28 at ~1 cm (Terrano et al., PRL 115, 201801 (2015) torsion pendulum, up to 1000x better than before); other bounds: Youdin 1996, Hoedl 2011, Heckel 2008, NV-center (Rong 2018) at micron range",
  design="Magnetized vs demagnetized (or reversed) sample of the SAME material and shape; a magnet's stray field dominates, so use a mu-metal shield and compare against a spin-compensated source idea (Hoedl: SmCo5 / alnico) in lab tier.",
  reading="Home sensitivity is ~2e5 times weaker than Terrano; the value is the A/B method (magnetized vs not) and the shield test, not a new limit.")
(OUT/"spin_a.json").write_text(json.dumps(R, indent=1, default=float))
print({k: (round(v[0], 3), round(v[1], 3)) for k, v in rows.items()}, round(sd0/rows["0.5"][1], 2)); print(gy["twin_MDE"]); print(R["spin_polarized"]["MDE_coupling"], F_per_c)

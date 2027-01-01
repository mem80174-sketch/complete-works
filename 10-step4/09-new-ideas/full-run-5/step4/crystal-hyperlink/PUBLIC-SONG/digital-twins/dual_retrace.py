#!/usr/bin/env python3
"""DUAL-RETRACE + TRUE x CANCEL + PRISM twin ().
DUAL-RETRACE: acoustic time reversal (Fink) + optical phase conjugation co-focused at the still point. Precedent: TRUE focusing, Xu, Liu & Wang, Nature Photonics 5, 154 (2011).
TRUE needs an ultrasound tag AT the focus in a scattering medium; tag efficiency ~ p^2, so optical refocus gain = 1 + G0 a^2 with a = residual tag amplitude fraction (dose-response).
PRISM: Sellmeier BK7 dispersion; Newton 1666 split-then-recombine. Pair sweep logs the numbers only as 'the numbers' (no origin). Blind-salted (1-2 fake pair effects at 3 or 6 sigma). Twin only; G0, noise, geometry ASSUMED."""
import json, math, hashlib, os
from pathlib import Path
import numpy as np
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
OUT = Path("twin-results"); rng = np.random.default_rng(4460); c_air = 343.0
G0 = 100.0; sig_rel = 0.05; delta_amp = 0.02; phi = 0.02; floor = math.sqrt(delta_amp**2 + phi**2)/2     # residual amplitude fraction floor of a 2%/0.02 rad null (-37 dB)
# (0) acoustic focus (TR) and optical refocus predictions
NA = 0.7; res = {}
for name, f in (("72 Hz still point", 72.0), ("40 kHz TinyLev-class", 40e3), ("1.5 MHz in water (TRUE tag)", 1.5e6)):
    cs = c_air if f < 1e5 else 1480.0; lam = cs/f; res[name] = dict(wavelength_m=lam, TR_focal_FWHM_m=0.51*lam/(2*NA), TR_peak_gain_vs_one_transducer_N16=16)
# (1) cancel-depth sweep -> optical gain (dose-response)
X = np.linspace(0, 60, 61); a = np.sqrt(10**(-X/10) + floor**2); gain = 1 + G0*a**2
a_min = math.sqrt(3*sig_rel*1.0/G0)    # residual tag fraction where PBR-1 equals 3 sigma_PBR (sigma_PBR = 5% of PBR~1 baseline)
dose = dict(cancel_depth_dB=list(X), residual_amp=list(a), optical_gain=list(gain), floor_dB=-20*math.log10(floor), PBR_full_tag=1+G0, min_tag_fraction_3sigma=a_min, min_tag_dB=-20*math.log10(a_min),
  note="Cancelling the TAG itself removes the TRUE focus (gain falls as a^2: -20 dB tag -> gain 1.01). Cancelling the AUDIBLE song while a separate ultrasonic tag persists leaves the tag, so the optical focus is predicted unchanged.")
# (3) split-band: audible 72 Hz acoustic displacement phase-modulates the ultrasonic tag
split = []
for spl in (80, 100, 120):
    p = 20e-6*10**(spl/20); v = p/(1.2*c_air); xi = v/(2*math.pi*72.0); k_us = 2*math.pi*40e3/c_air; beta = k_us*xi
    split.append(dict(SPL_dB=spl, displacement_m=xi, phase_mod_beta_rad=beta, tag_coherence_loss=beta**2/2, with_30dB_cancel=(beta*10**(-30/20))**2/2))
split_note = dict(rows=split, prediction="no dependence of the optical focus on the audible cancel above ~1e-4 relative (known phase-modulation loss ~3e-5 at 100 dB); measurement of 100 repeats at 5% gives ~0.5% precision (5 sigma 2.5%), so the test only bounds dependence at the few-% level; any larger dependence is a candidate (check intermodulation, microphonics, heating first).")
# (2) frequency-pair sweep, blind-salted
f0 = 4.0
def foldf(n):
    f = n*f0
    while f >= 72.0: f /= 2
    while f < 36.0: f *= 2
    return f
def null_amp(n1, n2, T=60.0):
    d = abs(foldf(n1) - foldf(n2))
    if d < 1e-9: return floor
    tt = np.linspace(0, T, 2000); r = np.abs(1 - np.exp(2j*np.pi*d*tt))/2; return float(math.sqrt((r**2).mean + floor**2))   # rms residual amp (1 = no cancel)
the = [41, 18, 7, 9, 13]; HP = [(x, y) for i, x in enumerate for y in the[i+1:]]
rp = []; r2 = np.random.default_rng(5)
while len(rp) < 10:
    x, y = sorted(r2.integers(1, 61, 2)); 
    if x != y and (x, y) not in HP and (x, y) not in rp: rp.append((int(x), int(y)))
FP = [(5, 8), (8, 13), (13, 21), (21, 34), (1, 2), (2, 3)]
groups = {"the numbers": HP, "random": rp, "Fibonacci": FP}; allp = [(g, p) for g, ps in groups.items for p in ps]
key = dict(salted={str(i): float(r2.choice([3.0, 6.0])) for i in r2.choice(len(allp), int(r2.integers(1, 3)), replace=False)}, n_pairs=len(allp))
kfile = Path(__file__).resolve.parents[2]/"PRIVATE-LAYER"/"twin-salt-keys"/"dual_retrace_salt.key"; kfile.write_text(json.dumps(key)); os.chmod(kfile, 0o600); keyhash = hashlib.sha256(kfile.read_bytes).hexdigest
meas = []
for i, (g, p) in enumerate(allp):
    a_pred = null_amp(*p); G_pred = 1 + G0*a_pred**2; sal = key["salted"].get(str(i), 0.0)
    meas.append(dict(group=g, pair=("the-pair" if g == "the numbers" else str(p)), f_pair_Hz=[foldf(p[0]), foldf(p[1])], residual_amp_pred=a_pred, G_pred=G_pred, G_meas=G_pred*(1 + sig_rel*rng.standard_normal) + sal*0.0 + sal*sig_rel*G_pred))
def analyze:                                                                                    # runs without the key
    z = [(m["G_meas"] - m["G_pred"])/(sig_rel*m["G_pred"]) for m in allp_meas]; return z
allp_meas = meas; z = analyze; thr = 3.0 + 0.0
flagged = [i for i, v in enumerate(z) if abs(v) > 3.0]; truth = set(int(k) for k in key["salted"])
group_z = {g: float(np.mean([zz for zz, m in zip(z, meas) if m["group"] == g])) for g in groups}
octave_pairs = [m["pair"] for m in meas if m["residual_amp_pred"] <= floor*1.0001]
salt_report = dict(key_sha256_committed=keyhash, key_file_mode="600", salted_count=len(truth), flagged_blind=flagged, recovered=sorted(truth & set(flagged)), false_positives=sorted(set(flagged) - truth), group_mean_z_after_model=group_z,
   reading="Predicted nulls occur only where the folded frequencies coincide (octave-related numbers such as 18/9 and 1/2); other pairs beat instead of cancelling, so a pair's the membership is a candidate only if its optical gain departs from the model that already uses the pair's null depth.")
# (PRISM) BK7 Sellmeier
def n_bk7(lam_nm):
    l2 = (lam_nm*1e-3)**2; B = (1.03961212, 0.231792344, 1.01046945); C = (6.00069867e-3, 2.00179144e-2, 1.03560653e2)
    return math.sqrt(1 + sum(b*l2/(l2 - c) for b, c in zip(B, C)))
Aap = math.radians(60.0)
def dev(lam, A=Aap):
    n = n_bk7(lam); return 2*math.asin(n*math.sin(A/2)) - A
lams = [405, 450, 532, 589.3, 650, 780, 850]; gold = {405: 0.35, 450: 0.38, 532: 0.80, 589.3: 0.92, 650: 0.95, 780: 0.97, 850: 0.97}
pr = [dict(lambda_nm=l, n_BK7=n_bk7(l), min_deviation_deg=math.degrees(dev(l)), gold_reflectance=gold[l], tag_gain_scale=(532/l)**2, G_full_tag=1 + G0*(532/l)**2) for l in lams]
dd = dict(angular_dispersion_urad_per_nm_at_532=(dev(542) - dev(522))/20*1e6)
w = 1e-3; rec = {}
for D in (0.01, 0.03, 0.10):
    rec[f"D={D*100:.0f} cm"] = {str(l): math.exp(-((D*(dev(l) - dev(589.3)))**2)/w**2) for l in lams}
# acousto-optic phase from a 100 dB sound field over 5 cm in air
dn = 0.000293*(2.8/1.4e5); ao = dict(delta_n_100dB=dn, phase_rad_5cm_532nm=2*math.pi/532e-9*dn*0.05, with_30dB_cancel=2*math.pi/532e-9*dn*0.05*10**(-30/20), note="the sound field itself phase-modulates the light (laser vibrometer / optical microphone principle): a ready optical readout of the still point's null, and a known term in every optical A/B")
bom = dict(DIY_spectrometer="Pi camera + 1000 l/mm grating + slit + CFL calibration lamp (~$60-120)", C12880MA_micro_spectrometer="340-850 nm, ~15 nm resolution (~$250-350, verify)", prism_kit="BK7 equilateral prisms 25 mm (~$20-40 each; two for the Newton pair), gold-coated mirror or grating for the return beam (~$30-80)", tier3="Ocean/Thorlabs CCS-class spectrometer ($2-3k), InGaAs mini-spectrometer for the NIR, SLM/DMD for OPC")
R = dict(label="Twin only.", acoustic_focus=res, G0_assumed=G0, dose_response=dose, split_band=split_note, pair_sweep=dict(rows=meas, blind_salt=salt_report, controls="the numbers (10 pairs from the logged list), random pairs (10), Fibonacci pairs (6)"),
  prism=dict(sellmeier="BK7 (Schott): B1=1.03961212 B2=0.231792344 B3=1.01046945 C1=6.00069867e-3 C2=2.00179144e-2 C3=103.560653 (um^2)", apex_deg=60, rows=pr, dispersion=dd,
     per_wavelength_note="Known color dependence: tag modulation depth ~ 1/lambda, so refocus gain-1 scales as (532/lambda)^2 (before the medium's own wavelength-dependent scattering); gold-coated return optics change throughput, not the focus: the reflectance column is the correction. A color-specific refocus residual after dividing by this is a candidate.",
     reverse_prism=dict(design="Newton 1666: two inverted prisms separated by D; exit beams are parallel but laterally offset s(lambda)=D*(deviation(lambda)-deviation(589.3 nm)); recombination fidelity F = exp(-s^2/w^2), w = 1 mm", fidelity=rec, note="Geometry (D, w) predicts the deficit; a recombination deficit beyond this model (check alignment, apex-angle error, beam waist, absorption in BK7 below 400 nm) is the candidate. Placing the pair either side of the canceled still point predicts no change except the acousto-optic phase below."), acousto_optic=ao, bom=bom))
(OUT/"dual_retrace.json").write_text(json.dumps(R, indent=1, default=float))
fig, ax = plt.subplots(1, 3, figsize=(15, 4))
for lam_ in (450, 532, 650): ax[0].semilogy(X, 1 + G0*(532/lam_)**2*(10**(-X/10) + floor**2), label=f"{lam_} nm")
ax[0].set_xlabel("cancel depth at the tag (dB)"); ax[0].set_ylabel("optical refocus gain (PBR)"); ax[0].legend(fontsize=8); ax[0].set_title("TRUE x CANCEL dose-response", fontsize=9)
cols = {"the numbers": "r", "random": "gray", "Fibonacci": "g"}
for m in meas: ax[1].plot(m["G_pred"], m["G_meas"], "o", c=cols[m["group"]])
mx = max(m["G_pred"] for m in meas); ax[1].plot([0, mx], [0, mx], "k--"); ax[1].set_xlabel("predicted gain (uses each pair's null depth)"); ax[1].set_ylabel("measured gain (blind-salted twin)"); ax[1].set_title("frequency-pair sweep", fontsize=9)
for k, v in rec.items: ax[2].plot(lams, [v[str(l)] for l in lams], "o-", label=k)
ax[2].set_xlabel("wavelength (nm)"); ax[2].set_ylabel("recombination fidelity"); ax[2].legend(fontsize=8); ax[2].set_title("reverse prism (BK7 60 deg, w = 1 mm)", fontsize=9)
fig.savefig(OUT/"dual_retrace.png", dpi=110, bbox_inches="tight")
print(dose["floor_dB"], a_min, dose["min_tag_dB"]); print(split[1]); print(salt_report); print([ (m["pair"], round(m["residual_amp_pred"], 3)) for m in meas][:12]); print(dd, pr[1]["n_BK7"], pr[4]["n_BK7"]); print({k: round(v["450"], 2) for k, v in rec.items}, ao)

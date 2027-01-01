#!/usr/bin/env python3
"""Interactive midair holo (PRIVATE, UNFILED) - Dec 18, 2026 optimization pass.
Three analyses:
 1. Laser eye safety (ANSI Z136.1-2014 MPE, IEC 60825-1:2014 Class 1 AEL)
 2. Max-voxel scaling (frequency, attenuation, zones, afterglow, change-only, hybrid AIRR)
 3. 3-layer alignment / sync tolerance budget
Tags: [PUBLISHED] value printed in cited source (URL in report), [DERIVED] arithmetic on published values,
[MODELED] output of a stated model, [ASSUMED] my choice, [STANDARD-REC] recommendation text in a standard.
Local only. Does not modify any patent packet.
Run: python3 HOLO-EYE-SAFETY-AND-MAX-VOXEL-DEC18.py
"""
import math, json

OUT = {}
LINES = []
def P(s=""):
    LINES.append(s)

def g(x, n=4):
    if isinstance(x, str):
        return x
    if x == 0:
        return "0"
    return f"{x:.{n}g}"

# =====================================================================
# 1. EYE SAFETY
# =====================================================================
P("HOLO EYE-SAFETY, MAX-VOXEL AND ALIGNMENT PASS - Dec 18, 2026 (PRIVATE, UNFILED)")
P("")
P("==== 1. LASER EYE SAFETY ====")

AP_D_CM = 0.7                      # cm, 7 mm limiting aperture, 400-1200 nm [PUBLISHED ANSI Z136.1-2014 Table 8a]
AP_AREA = math.pi * (AP_D_CM/2)**2 # cm2 [DERIVED]
P(f"7 mm limiting aperture area = {AP_AREA:.5f} cm2 [DERIVED; 7 mm PUBLISHED ANSI Z136.1-2014 Table 8a]")

# --- Limits ---
# ANSI Z136.1-2014 Table 5b (400-700) and 5c (700-1050): single pulse 1e-13..1e-11 s: 1.0e-7 J/cm2.
# 8.2.2: for pulses < 100 fs in 400-1400 nm, limit peak irradiance to the MPE for 100 fs pulses.
ANSI_H_SHORT = 1.0e-7   # J/cm2 [PUBLISHED]
# ANSI average (Rule 2) point-source, 500-700 nm, 10-30000 s: 1.0e-3 W/cm2 (Table 5b)
ANSI_E_VIS_AVG = 1.0e-3  # W/cm2 [PUBLISHED]

def CA(lam_nm):
    # ANSI Table 6a / IEC Table 9 C4: 10^(0.002(lam-700)) for 700-1050 nm
    if lam_nm <= 700: return 1.0
    if lam_nm <= 1050: return 10**(0.002*(lam_nm-700))
    return 5.0

# IEC 60825-1:2014 Table 3 Class 1 (C6 = 1), 400-700 and 700-1050 nm:
IEC_Q_LT_1E11 = 3.8e-8   # J, 1e-13..1e-11 s (no C4 factor in 700-1050 row) [PUBLISHED]
IEC_Q_1E11_5E6 = 7.7e-8  # J, 1e-11..5e-6 s (x C4 in 700-1050) [PUBLISHED]
IEC_P_VIS_AVG = 3.9e-4   # W, 500-700 nm, >=10 s [PUBLISHED]

def ansi_single_pulse_H(tp):
    """ANSI radiant exposure MPE J/cm2 for a single short pulse."""
    if tp < 100e-15:
        # peak-irradiance rule: H(tp) = H(100 fs) * tp / 100 fs
        return ANSI_H_SHORT * tp / 100e-15, "peak-irradiance rule for <100 fs"
    if tp <= 10e-12:
        return ANSI_H_SHORT, "Table 5b/5c 1e-13..1e-11 s"
    return 2.0e-7, "Table 5b/5c 1e-11..5e-6 s"

def iec_single_pulse_Q(tp, lam_nm):
    """IEC Class 1 AEL energy (J) through the measurement aperture for a single short pulse."""
    if tp < 1e-13:
        # Note b: equivalent power of the AEL at 1e-13 s
        return IEC_Q_LT_1E11 * tp / 1e-13, "Note b: power-equivalent to AEL at 1e-13 s"
    if tp <= 1e-11:
        return IEC_Q_LT_1E11, "Table 3, 1e-13..1e-11 s"
    q = IEC_Q_1E11_5E6 * (CA(lam_nm) if lam_nm > 700 else 1.0)
    return q, "Table 3, 1e-11..5e-6 s"

def iec_avg_power_AEL(lam_nm):
    """IEC Class 1 average-power AEL (W) for emission >= 100 s (time base 100 s)."""
    if lam_nm <= 700:
        return IEC_P_VIS_AVG
    return IEC_P_VIS_AVG * CA(lam_nm)   # C7 = 1 for 700-1150

def ansi_avg_irradiance_MPE(lam_nm):
    """ANSI point-source average irradiance MPE (W/cm2), 10 s to 30000 s (NIR: Tmax 10 s incidental)."""
    if lam_nm <= 700:
        return ANSI_E_VIS_AVG
    return 1.0e-3 * CA(lam_nm)

lasers = {
  # name: (wavelength nm, pulse duration s, pulse energy J, rep rates Hz)
  "A_800nm_40fs":  dict(lam=800.0,  tp=40e-15,  Q=0.2e-3, note="System A: 800 nm, 30-100 fs, plasma threshold about 0.2 mJ at 30 fs, 1 kHz [PUBLISHED Ochiai 2016]"),
  "B_1045nm_269fs_50uJ": dict(lam=1045.0, tp=269e-15, Q=50e-6, note="System B: 1045 nm, 269 fs, up to 50 uJ, 200 kHz [PUBLISHED Ochiai 2016]"),
  "B_as_asked_40fs_50uJ": dict(lam=1045.0, tp=40e-15, Q=50e-6, note="Task wording '40 fs, 50 uJ': 50 uJ is System B energy, 40 fs is in System A range; modeled as a sensitivity case [ASSUMED mixing]"),
  "VIS_532nm_40fs_50uJ": dict(lam=532.0, tp=40e-15, Q=50e-6, note="Visible femtosecond sensitivity case at 532 nm, 40 fs, 50 uJ [ASSUMED]"),
}

# Focal spot: System A focal cross-section 2e-7 cm2 [PUBLISHED Ochiai 2016]
A_FOC_CM2 = 2e-7
wf = 2*math.sqrt(A_FOC_CM2/math.pi)  # cm, focal spot diameter if circular [DERIVED]
P(f"System A focal cross-section 2e-7 cm2 [PUBLISHED] -> equivalent circular focal diameter wf = {wf*1e4:.4g} um [DERIVED]")

# Objective focal lengths [PUBLISHED Ochiai 2016]: System A objective F = 40 mm; System B F20 objective.
FOBJ = {"A": 0.040, "B": 0.020}   # m

eye = {}
P("")
P("-- Single-pulse limits and ratios (whole pulse energy into a 7 mm pupil = worst case, beam narrower than 7 mm) --")
P(f"{'laser':<24} {'tp':>9} {'Q(J)':>9} | {'ANSI H':>9} {'ANSI Q_ap':>10} {'Q/ANSI':>9} | {'IEC Q_AEL':>10} {'Q/IEC':>9}")
for k, L in lasers.items():
    H, hnote = ansi_single_pulse_H(L["tp"])
    Q_ansi = H * AP_AREA
    Q_iec, qnote = iec_single_pulse_Q(L["tp"], L["lam"])
    r_ansi = L["Q"] / Q_ansi
    r_iec = L["Q"] / Q_iec
    eye[k] = dict(lam_nm=L["lam"], tp_s=L["tp"], Q_J=L["Q"], ansi_H_J_cm2=H, ansi_rule=hnote,
                  ansi_Q_in_aperture_J=Q_ansi, ratio_to_ansi=r_ansi,
                  iec_Q_AEL_J=Q_iec, iec_rule=qnote, ratio_to_iec=r_iec, note=L["note"])
    P(f"{k:<24} {L['tp']:>9.3g} {L['Q']:>9.3g} | {H:>9.3g} {Q_ansi:>10.4g} {r_ansi:>9.4g} | {Q_iec:>10.4g} {r_iec:>9.4g}")
P("ANSI Q_ap = ANSI radiant-exposure MPE x 7 mm aperture area [DERIVED]. IEC Q_AEL is already energy through the aperture [PUBLISHED].")

# --- Average power limits, pulse trains ---
P("")
P("-- Average-power limits and pulse-train rules --")
avg_powers = [0.015, 0.15, 0.75]   # W filler average powers [DERIVED earlier from 300/3000/15000 pulses/s x 50 uJ]
train = {}
for k, L in lasers.items():
    Pavg_iec = iec_avg_power_AEL(L["lam"])
    Eavg_ansi = ansi_avg_irradiance_MPE(L["lam"])
    Pavg_ansi = Eavg_ansi * AP_AREA
    # IEC C5 for pulse duration <= Ti (5 us for 400-1050 nm), time base > 0.25 s:
    #   N <= 600: C5 = 1.0 ; N > 600: C5 = 5 N^-0.25, min 0.4  [PUBLISHED IEC 60825-1:2014 4.3 f) 3)]
    # ANSI 2014 Table 6c: Cp = 1.0 if pulse duration <= tmin (5 us); Rule 3 only for alpha > 5 mrad.
    c5_floor = 0.4
    single_train_iec = eye[k]["iec_Q_AEL_J"] * c5_floor
    train[k] = dict(iec_avg_AEL_W=Pavg_iec, ansi_avg_MPE_W_in_aperture=Pavg_ansi,
                    iec_C5_floor=c5_floor, iec_single_pulse_train_AEL_floor_J=single_train_iec,
                    ratio_single_to_train_floor=L["Q"]/single_train_iec,
                    ansi_Cp_ultrashort=1.0)
    P(f"{k:<24} IEC Class 1 avg AEL = {Pavg_iec:.4g} W ; ANSI avg MPE in 7 mm = {Pavg_ansi:.4g} W ; "
      f"IEC single-pulse-in-train floor (C5=0.4) = {single_train_iec:.4g} J ; Q/that = {L['Q']/single_train_iec:.4g}")
    for Pa in avg_powers:
        train[k][f"avg_ratio_{Pa}W_vs_IEC"] = Pa / Pavg_iec
    P("    average-power ratio vs IEC Class 1 avg AEL: " + ", ".join(f"{Pa} W -> {Pa/Pavg_iec:.4g}x" for Pa in avg_powers))
P("Pulse-train note: the task's N^(-0.25) factor applies in ANSI 2014 only to extended sources (alpha > 5 mrad) with pulse")
P("durations > 5 us; for ultrashort pulses ANSI Cp = 1.0. IEC 2014 uses C5 = 5 N^-0.25 (floor 0.4) only when N > 600 for")
P("pulses <= Ti. Either way the single-pulse rule dominates here because each 50 uJ pulse is far above the single-pulse limit.")

# --- NOHD direct beam ---
P("")
P("-- Direct-beam NOHD (ANSI range equation, focused beam, measured from the focal point) --")
P("NOHD = (1/phi) x (sqrt(1.27 x Q / H_MPE) - a) with a = 0 at the focus [PUBLISHED form ANSI Z136.1-2014 Eq. B.51]")
nohd = {}
for k, L in lasers.items():
    wf_k = wf  # use System A focal diameter for all [ASSUMED same focusing for B]
    fobj = FOBJ["A"] if k.startswith("A") else FOBJ["B"]
    # Ochiai Eq. 1: wf = 2 lambda r / a  ->  full-angle divergence of the focusing cone a/r = 2 lambda / wf [DERIVED]
    phi = 2 * (L["lam"]*1e-9) / (wf_k*1e-2)
    H_ansi, _ = ansi_single_pulse_H(L["tp"])
    # IEC AEL converted to radiant exposure over 7 mm aperture for like-for-like distance
    H_iec = eye[k]["iec_Q_AEL_J"] / AP_AREA
    res = dict(focal_diameter_um=wf_k*1e4, objective_f_m=fobj, divergence_full_rad=phi)
    for label, H in (("ansi", H_ansi), ("iec_equiv", H_iec)):
        d_nohd_cm = math.sqrt(1.27 * L["Q"] / H)       # beam diameter at NOHD, cm
        r_nohd_m = d_nohd_cm / phi / 100.0
        res[f"beam_diam_at_NOHD_{label}_cm"] = d_nohd_cm
        res[f"single_pulse_NOHD_{label}_m"] = r_nohd_m
        # average power NOHD
        res[f"avg_{label}"] = {}
        for Pa in avg_powers:
            if label == "ansi":
                Eavg = ansi_avg_irradiance_MPE(L["lam"])
            else:
                Eavg = iec_avg_power_AEL(L["lam"]) / AP_AREA
            d_cm = math.sqrt(1.27 * Pa / Eavg)
            res[f"avg_{label}"][f"{Pa}W_m"] = d_cm / phi / 100.0
    nohd[k] = res
    P(f"{k:<24} full-angle divergence phi = {phi:.4g} rad = {math.degrees(phi):.4g} deg (wf {wf_k*1e4:.4g} um [DERIVED from PUBLISHED focal area, ASSUMED same for B])")
    P(f"    single-pulse NOHD: ANSI {res['single_pulse_NOHD_ansi_m']:.4g} m ; IEC-equivalent {res['single_pulse_NOHD_iec_equiv_m']:.4g} m")
    P("    average-power NOHD ANSI: " + ", ".join(f"{Pa} W -> {res['avg_ansi'][f'{Pa}W_m']:.4g} m" for Pa in avg_powers))
    P("    average-power NOHD IEC : " + ", ".join(f"{Pa} W -> {res['avg_iec_equiv'][f'{Pa}W_m']:.4g} m" for Pa in avg_powers))

# --- Plasma emission (diffuse) ---
P("")
P("-- Plasma emission / scattered laser light (diffuse) --")
P("Irradiance at distance r from an isotropic emitter = E_emit / (4 pi r^2); NOHD_diffuse = sqrt(E_emit / (4 pi H_MPE)) [MODELED]")
# Plasma glow and scattered laser light: no published radiated fraction or forward-transmission fraction was found
# in the sources read, so fractions are swept and tagged [ASSUMED].
plasma_fracs = {"low": 1e-6, "mid": 1e-4, "high": 1e-2}     # visible plasma glow energy / pulse energy [ASSUMED sweep]
fwd_fracs = {"worst": 0.5, "normal": 0.1, "best": 0.01}      # laser energy leaving the plasma as scattered/forward laser light [ASSUMED]
VIEW_D = (0.10, 0.25, 0.50)   # m distances from plasma point [ASSUMED]
diff = {}
for k, L in lasers.items():
    H_ansi, _ = ansi_single_pulse_H(L["tp"])
    Q_iec = eye[k]["iec_Q_AEL_J"]
    d = {"plasma_glow": {}, "scattered_laser": {}}
    P(f"{k}:")
    for c, fr in plasma_fracs.items():
        E_em = fr * L["Q"]
        # glow is broadband visible: compare with visible limits (532 nm row values) [ASSUMED comparison basis]
        H_vis, _ = ansi_single_pulse_H(L["tp"])
        Q_vis = eye["VIS_532nm_40fs_50uJ"]["iec_Q_AEL_J"] if L["tp"] < 1e-13 else eye["VIS_532nm_40fs_50uJ"]["iec_Q_AEL_J"]
        nohd_d = math.sqrt(E_em / (4*math.pi*H_vis)) / 100.0   # cm -> m
        # nearest distance at which the glow is collected over the full 7 mm pupil without the source being resolved: use 0.10 m
        row = dict(fraction=fr, emitted_J=E_em, diffuse_NOHD_m=nohd_d)
        for rr in VIEW_D:
            coll = E_em * AP_AREA*1e-4 / (4*math.pi*rr**2)
            row[f"pupil_J_{rr}m"] = coll
            row[f"pupil_ratio_IEC_visible_{rr}m"] = coll / Q_vis
        d["plasma_glow"][c] = row
        P(f"    plasma glow fraction {fr:.0e} [ASSUMED]: emitted {E_em:.3g} J, diffuse NOHD {nohd_d:.4g} m; pupil ratio vs visible IEC Class 1: "
          + ", ".join(f"{rr} m -> {row[f'pupil_ratio_IEC_visible_{rr}m']:.3g}" for rr in VIEW_D))
    for c, fr in fwd_fracs.items():
        E_s = fr * L["Q"]
        # (i) isotropic scatter estimate [ASSUMED distribution]
        nohd_iso = math.sqrt(E_s / (4*math.pi*H_ansi)) / 100.0   # cm -> m
        # (ii) beam-like forward leakage: continues with the same divergence as the focused cone [ASSUMED worst geometry]
        phi = 2 * (L["lam"]*1e-9) / (wf*1e-2)
        nohd_beam = math.sqrt(1.27 * E_s / H_ansi) / phi / 100.0
        row = dict(fraction=fr, scattered_J=E_s, isotropic_diffuse_NOHD_m=nohd_iso, beamlike_forward_NOHD_m=nohd_beam)
        for rr in VIEW_D:
            coll = E_s * AP_AREA*1e-4 / (4*math.pi*rr**2)
            row[f"isotropic_pupil_ratio_IEC_{rr}m"] = coll / Q_iec
        d["scattered_laser"][c] = row
        P(f"    scattered/forward laser fraction {fr} [ASSUMED]: isotropic diffuse NOHD {nohd_iso:.4g} m; beam-like forward NOHD {nohd_beam:.4g} m; "
          "isotropic pupil ratio vs IEC: " + ", ".join(f"{rr} m -> {row[f'isotropic_pupil_ratio_IEC_{rr}m']:.3g}" for rr in VIEW_D))
    diff[k] = d
P("Plasma glow is broadband and incoherent, so laser limits are only a conservative cross-check; IEC 62471 lamp limits govern glow.")
P("Isotropic scattering is an estimate [ASSUMED]. Specular reflections from capsules, beads, glass or beam splitters keep beam-like")
P("radiance, so the beam-like forward NOHD is the relevant scattered-light figure for mirror-like surfaces.")

# --- Enclosure attenuation needed ---
P("")
P("-- Enclosure: attenuation needed so accessible emission is <= IEC Class 1 --")
encl = {}
for k, L in lasers.items():
    need_single = L["Q"] / eye[k]["iec_Q_AEL_J"]
    row = dict(single_pulse_factor=need_single, single_pulse_dB=10*math.log10(need_single))
    for Pa in avg_powers:
        f = Pa / train[k]["iec_avg_AEL_W"]
        row[f"avg_{Pa}W_factor"] = f
        row[f"avg_{Pa}W_dB"] = 10*math.log10(f)
    encl[k] = row
    P(f"{k:<24} single pulse needs >= {need_single:.4g}x ({row['single_pulse_dB']:.4g} dB); " +
      "; ".join(f"avg {Pa} W needs >= {row[f'avg_{Pa}W_factor']:.4g}x ({row[f'avg_{Pa}W_dB']:.4g} dB)" for Pa in avg_powers))

# --- Service access: single fault energy ---
P("")
P("-- Access-panel / interlock latency: pulses and energy delivered before the beam stops --")
lat = {}
for R in (1000.0, 200000.0):
    for t_lat in (25e-6, 1e-3, 17e-3):
        n = R * t_lat
        lat[f"{int(R)}Hz_{t_lat}s"] = dict(pulses=n, energy_J_50uJ=n*50e-6, energy_J_0p2mJ=n*0.2e-3)
        P(f"rep {R:>8.0f} Hz, latency {t_lat*1e3:>6.3g} ms -> {n:>8.4g} pulses, {n*50e-6:.4g} J (50 uJ), {n*0.2e-3:.4g} J (0.2 mJ) [DERIVED]")
P("Ochiai 2016 shut off plasma within one 60 Hz frame (17 ms) on touch [PUBLISHED]; that is 17x slower than 1 ms.")

# --- Architecture B: visible RGB LED / phosphor illumination ---
P("")
P("-- Architecture B: visible RGB LED / micro-projector illumination of capsules, AIRR floats the copy --")
LED_LM_W = {"worst": 100.0, "normal": 150.0, "best": 200.0}  # white LED luminous efficacy lm/W [ASSUMED]
led_lm = {"worst": 15.707963267948967, "normal": 23.561944901923447, "best": 47.12388980384689}  # lm [MODELED earlier, results.json]
R_VIEW = {"worst": 0.5, "normal": 0.5, "best": 0.25}  # m viewer distance to floating image [ASSUMED]
ETA_AIRR = {"worst": 0.167, "normal": 0.326, "best": 0.419}  # [PUBLISHED]
archB = {}
for c in ("worst", "normal", "best"):
    P_opt = led_lm[c] / LED_LM_W[c]                 # W optical emitted by LEDs [MODELED]
    # isotropic upper bound: all LED light escapes toward viewer spread over 4 pi r^2
    irr_W_m2 = P_opt / (4*math.pi*R_VIEW[c]**2)
    pup_W = irr_W_m2 * AP_AREA*1e-4
    # luminance-based radiance: floating image luminance L; pupil irradiance E = L * Omega_pupil, Omega = A_pupil / r^2
    L_img = {"worst": 80.0, "normal": 156.1676646706587, "best": 200.71856287425152}[c]
    irr_lum = L_img * AP_AREA*1e-4 / R_VIEW[c]**2
    # irr_lum is illuminance (lux = lm/m2) at the pupil; pupil luminous flux = lux x pupil area; W = lm / efficacy
    pup_W_lum = irr_lum * AP_AREA*1e-4 / LED_LM_W[c]
    archB[c] = dict(led_lm=led_lm[c], efficacy_lm_W=LED_LM_W[c], led_optical_W=P_opt,
                    isotropic_pupil_W=pup_W, isotropic_ratio_vs_IEC_Class1=pup_W/IEC_P_VIS_AVG,
                    image_luminance_cd_m2=L_img, luminance_pupil_W=pup_W_lum,
                    luminance_ratio_vs_IEC_Class1=pup_W_lum/IEC_P_VIS_AVG,
                    led_power_ratio_vs_class1_if_all_entered_pupil=P_opt/IEC_P_VIS_AVG)
    P(f"{c:<7} LED flux {led_lm[c]:.4g} lm / {LED_LM_W[c]:.0f} lm/W = {P_opt:.4g} W optical; pupil power isotropic upper bound at {R_VIEW[c]} m = {pup_W:.4g} W "
      f"({pup_W/IEC_P_VIS_AVG:.4g} x IEC Class 1 0.39 mW); from image luminance {L_img:.4g} cd/m2 -> pupil {pup_W_lum:.4g} W ({pup_W_lum/IEC_P_VIS_AVG:.4g} x)")
P("LEDs are incoherent, so the laser standard does not strictly govern them; lamp standard IEC 62471 is the usual route [PUBLISHED scope].")
P("Comparing LED pupil power to the laser Class 1 AEL is a conservative cross-check only [MODELED].")
P("Caveat: a laser-based micro-projector inside the cavity is still a laser source and needs the same enclosure logic.")

OUT["eye_safety"] = dict(aperture_area_cm2=AP_AREA, single_pulse=eye, trains=train, nohd=nohd,
                        diffuse=diff, enclosure=encl,
                        interlock_latency=lat, architecture_B=archB)

# =====================================================================
# 2. MAX VOXEL
# =====================================================================
P("")
P("==== 2. MAX-VOXEL SCALING ====")
C_AIR = 343.0

def iso9613(f, T_C=20.0, RH=50.0, p_kPa=101.325):
    """ISO 9613-1:1993 pure-tone atmospheric absorption coefficient, dB/m."""
    T = T_C + 273.15
    T0 = 293.15
    T01 = 273.16
    pr = 101.325
    psat_ratio = 10**(-6.8346*(T01/T)**1.261 + 4.6151)
    h = RH * psat_ratio / (p_kPa/pr)
    frO = (p_kPa/pr) * (24 + 4.04e4 * h * (0.02 + h) / (0.391 + h))
    frN = (p_kPa/pr) * (T/T0)**(-0.5) * (9 + 280*h*math.exp(-4.170*((T/T0)**(-1/3) - 1)))
    a = 8.686 * f**2 * (1.84e-11*(pr/p_kPa)*math.sqrt(T/T0)
        + (T/T0)**(-2.5) * (0.01275*math.exp(-2239.1/T) * frO/(frO**2 + f**2)
                           + 0.1068*math.exp(-3352.0/T) * frN/(frN**2 + f**2)))
    return a, h, frO, frN

chk, h50, frO, frN = iso9613(100000.0)
P(f"ISO 9613-1 check at 100 kHz, 20 C, 50% RH: {chk:.4g} dB/m (reference value 3.28 dB/m); h = {h50:.4g} %, frO = {frO:.5g} Hz, frN = {frN:.5g} Hz")
attn = {}
P(f"{'f (kHz)':>8} {'lambda mm':>10} {'lam/2 mm':>9} {'voxel pitch mm':>15} {'alpha dB/m':>11} {'loss 0.15 m dB':>15} {'loss 0.30 m dB':>15} {'loss 0.60 m dB':>15} {'range to 6 dB m':>16}")
D_PART = 1.5e-3   # m EPS particle diameter about 1.5 mm [PUBLISHED Fushimi 2019]
for f in (40000.0, 80000.0, 120000.0):
    a, _, _, _ = iso9613(f)
    lam = C_AIR / f
    half = lam/2
    vp = max(half, D_PART)   # two capsules closer than one diameter overlap [MODELED]
    attn[int(f)] = dict(alpha_dB_m=a, lambda_mm=lam*1e3, half_mm=half*1e3, voxel_pitch_mm=vp*1e3,
                        loss_0p15m_dB=a*0.15, loss_0p30m_dB=a*0.30, loss_0p60m_dB=a*0.60,
                        range_6dB_m=6.0/a)
    P(f"{f/1000:>8.0f} {lam*1e3:>10.4f} {half*1e3:>9.4f} {vp*1e3:>15.4f} {a:>11.4g} {a*0.15:>15.4g} {a*0.30:>15.4g} {a*0.60:>15.4g} {6.0/a:>16.4g}")
P("voxel pitch = max(lambda/2, capsule diameter 1.5 mm [PUBLISHED]); attenuation = ISO 9613-1 at 20 C, 50% RH [DERIVED].")
# humidity sensitivity
for RH in (20.0, 80.0):
    P(f"humidity sensitivity RH {RH:.0f}%: " + ", ".join(f"{int(f/1000)} kHz {iso9613(f, RH=RH)[0]:.4g} dB/m" for f in (40000.0, 80000.0, 120000.0)))
    attn[f"RH{int(RH)}"] = {int(f): iso9613(f, RH=RH)[0] for f in (40000.0, 80000.0, 120000.0)}

# Transducer pitch needed for Nyquist
P("Nyquist element pitch = lambda/2: " + ", ".join(f"{f//1000} kHz {attn[f]['half_mm']:.4g} mm" for f in (40000, 80000, 120000))
  + "; baseline uses 10 mm transducers [PUBLISHED MA40S4S 1 cm dia], so higher frequency needs smaller elements.")

K_RATIO = 512/25
base_static = {"worst": 10, "normal": 25, "best": 276}
R_dome = {"worst": 0.10, "normal": 0.15, "best": 0.30}
v_scan = {"worst": 0.72, "normal": (0.72+3.75)/2, "best": 3.75}
fr_refr = {"worst": 90.0, "normal": 30.0, "best": 10.0}
PITCH40 = C_AIR/40000/2
base_vox = {c: base_static[c]*v_scan[c]*(1/fr_refr[c])/PITCH40 for c in base_static}
P("")
P("Baseline voxels/frame (results.txt GAP 2): " + " | ".join(f"{c} {base_vox[c]:.4g}" for c in base_vox))

# ---------------- zones ----------------
P("")
P("-- Parallel zones: 3-6 outer prism spheres + centre hub, each sphere = one two-sided trap cell --")
N_CAPSULES = {"worst": 1000, "normal": 2000, "best": 6000}   # capsules loaded in the whole display [ASSUMED]
ETA_SIM = {"worst": 0.25, "normal": 0.5, "best": 1.0}       # share of capsules simultaneously lit as distinct voxels [ASSUMED]
zone_cfg = {
  "worst":  dict(freq=40000, outer=0, r_zone=0.10),
  "normal": dict(freq=40000, outer=4, r_zone=0.075),
  "best":   dict(freq=80000, outer=6, r_zone=0.15),
}
sep_factor = 3.0            # centre-to-centre spacing / zone radius [ASSUMED]
iso_thresh_dB = 20.0        # neighbour attenuation counted as independent zones [ASSUMED]
zones = {}
for c, z in zone_cfg.items():
    zc = z["outer"] + 1
    n_tr_zone = 2*math.pi*z["r_zone"]**2/0.010**2
    scaled = n_tr_zone / K_RATIO
    per_zone = min(base_static[c], scaled) if c != "best" else scaled
    traps_total = per_zone * zc
    d_sep = sep_factor*z["r_zone"]
    a = attn[z["freq"]]["alpha_dB_m"]
    # neighbour field reaching this zone: 1/r spreading from the neighbour array face plus air absorption [ASSUMED spreading law]
    iso_dB = 20*math.log10((d_sep + z["r_zone"]) / z["r_zone"]) + a*d_sep
    zones[c] = dict(freq=z["freq"], outer_spheres=z["outer"], zone_cells=zc, r_zone_m=z["r_zone"],
                    transducers_per_zone=n_tr_zone, traps_per_zone=per_zone, traps_total=traps_total,
                    separation_m=d_sep, neighbour_isolation_dB=iso_dB, isolation_threshold_dB=iso_thresh_dB,
                    zones_independent_by_distance=iso_dB >= iso_thresh_dB)
    P(f"{c:<7} {z['freq']//1000} kHz, {z['outer']} outer + centre = {zc} zone cells, cell radius {z['r_zone']} m, "
      f"transducers/cell {n_tr_zone:.4g}, traps/cell {per_zone:.4g}, traps total {traps_total:.4g}; neighbour isolation {iso_dB:.4g} dB "
      f"vs {iso_thresh_dB} dB threshold [ASSUMED] -> independent by distance alone: {'yes' if iso_dB >= iso_thresh_dB else 'no'}")
P("Isolation by distance alone is weak; independence needs acoustic baffles/absorbers between cells, different drive frequencies")
P("per cell, or time-interleaving (which removes the parallel gain). Not demonstrated [OPEN].")

# ---------------- lever model ----------------
# POV acoustic voxels per frame = (moving traps) x v x T_window / voxel pitch
# Static mode: illuminated capsules are voxels; limited by capsules loaded and by independently held traps (parked lattice).
tau = {"worst": 0.010, "normal": 0.033, "best": 0.100}   # s afterglow 10/33/100 ms [ASSUMED per task]
chg = {"worst": 0.50, "normal": 0.20, "best": 0.05}      # fraction of voxels that change per frame [ASSUMED]
ELEM = {"worst": 0.40e-3, "normal": 0.20e-3, "best": 0.05e-3}  # m: 0.40/0.20 mm micro-prisms [PUBLISHED prism sizes, Optical Review 2026]; 0.05 mm mean bead [PUBLISHED, WO2007028961A2 citing prior art]
FLOAT_D = 0.20   # m floating distance in published line-spread study [PUBLISHED Optical Review 2026]
LAM_G = 532e-9
bg_area = {c: math.pi*R_dome[c]**2 for c in R_dome}   # m2 AIRR background area = dome cross-section [ASSUMED]

def airr_bg(c):
    d = ELEM[c]
    blur = math.sqrt(d**2 + (2.44*FLOAT_D*LAM_G/d)**2)   # geometric ~ element size + Airy diffraction diameter 2.44 L lambda/d [MODELED]
    return bg_area[c] / blur**2, blur

def pov(c, freq, traps, window, change_only):
    vp = attn[freq]["voxel_pitch_mm"]/1e3
    n = traps * v_scan[c] * window / vp
    return n / chg[c] if change_only else n

def static_mode(c, traps_total):
    loaded = N_CAPSULES[c] * ETA_SIM[c]
    return min(loaded, traps_total), loaded

P("")
P("-- Step table, POV scanning mode (acoustic true-3D voxels/frame) --")
steps = [
  ("S0 baseline: 40 kHz, one array, frame 1/refresh",        dict(freq="base", zones=False, ag=False, ch=False)),
  ("S1 + afterglow window max(1/refresh, tau)",              dict(freq="base", zones=False, ag=True,  ch=False)),
  ("S2 + frequency lever",                                   dict(freq="case", zones=False, ag=True,  ch=False)),
  ("S3 + parallel zone cells",                               dict(freq="case", zones=True,  ag=True,  ch=False)),
  ("S4 + change-only updates",                               dict(freq="case", zones=True,  ag=True,  ch=True)),
]
cases = ("worst", "normal", "best")
table = []
P(f"{'step':<50} | " + " | ".join(f"{c:>10}" for c in cases))
for name, fl in steps:
    row = {"step": name}
    cells = []
    for c in cases:
        freq = 40000 if fl["freq"] == "base" else zone_cfg[c]["freq"]
        traps = zones[c]["traps_total"] if fl["zones"] else base_static[c]
        window = max(1/fr_refr[c], tau[c]) if fl["ag"] else 1/fr_refr[c]
        val = pov(c, freq, traps, window, fl["ch"])
        row[c] = dict(freq=freq, traps=traps, window_s=window, acoustic_voxels=val)
        cells.append(f"{val:>10.4g}")
    table.append(row)
    P(f"{name:<50} | " + " | ".join(cells))

P("")
P("-- Static-lattice mode (capsules parked and lit; voxel = capsule) --")
stat = {}
P(f"{'case':<7} {'capsules loaded':>15} {'simul lit':>10} {'traps total':>12} {'static voxels':>14} {'lattice sites':>14}")
for c in cases:
    sv, loaded = static_mode(c, zones[c]["traps_total"])
    freq = zone_cfg[c]["freq"]
    vp = attn[freq]["voxel_pitch_mm"]/1e3
    vol = (2/3)*math.pi*R_dome[c]**3
    sites = vol / vp**3
    stat[c] = dict(capsules_loaded=N_CAPSULES[c], simultaneously_lit=loaded, traps_total=zones[c]["traps_total"],
                   static_voxels=sv, lattice_sites=sites, volume_cm3=vol*1e6,
                   static_crosses_10000=sv >= 10000, trap_limited=zones[c]["traps_total"] < loaded)
    P(f"{c:<7} {N_CAPSULES[c]:>15} {loaded:>10.4g} {zones[c]['traps_total']:>12.4g} {sv:>14.4g} {sites:>14.4g}")
P("Static mode is limited by independently controllable traps, not by lattice sites: published independent control is")
P("25 particles with 512 emitters [PUBLISHED Marzo 2019]. Capsule counts loaded are [ASSUMED].")

P("")
P("-- Hybrid: acoustic foreground + AIRR background resolvable elements --")
hyb = {}
for c in cases:
    bg, blur = airr_bg(c)
    pov_final = table[-1][c]["acoustic_voxels"]
    pov_nochange = table[-2][c]["acoustic_voxels"]
    hyb[c] = dict(airr_blur_mm=blur*1e3, airr_background_elements=bg,
                  pov_acoustic_final=pov_final, pov_acoustic_without_change_only=pov_nochange,
                  static_acoustic=stat[c]["static_voxels"],
                  effective_pov_hybrid=pov_final + bg,
                  effective_static_hybrid=stat[c]["static_voxels"] + bg,
                  refresh_hz=fr_refr[c], afterglow_ms=tau[c]*1e3,
                  brightness_cd_m2={"worst": 80.0, "normal": 156.1676646706587, "best": 200.71856287425152}[c])
    h = hyb[c]
    P(f"{c:<7} AIRR blur {blur*1e3:.4g} mm -> background {bg:.4g} resolvable elements; POV acoustic {pov_final:.4g} "
      f"(without change-only {pov_nochange:.4g}); static acoustic {h['static_acoustic']:.4g}; "
      f"effective POV+AIRR {h['effective_pov_hybrid']:.4g}; effective static+AIRR {h['effective_static_hybrid']:.4g}; "
      f"refresh {h['refresh_hz']:.0f} Hz; brightness {h['brightness_cd_m2']:.4g} cd/m2")
P("AIRR background elements are 2.5D floating pixels with limited parallax (AIRR image is a mirror copy of a source),")
P("not true 360-degree volumetric voxels; counting them as 'effective voxels' mixes two different kinds of detail.")

# normal-case path to 10,000 acoustic
P("")
P("-- Normal-case acoustic POV: what reaches 10,000 --")
norm = {}
c = "normal"
for freq in (40000, 80000, 120000):
    for zc_on in (False, True):
        traps = zones[c]["traps_total"] if zc_on else base_static[c]
        if zc_on and c == "normal":
            pass
        window = max(1/fr_refr[c], tau[c])
        v0 = pov(c, freq, traps, window, False)
        v1 = pov(c, freq, traps, window, True)
        key = f"{freq//1000}kHz_{'zones' if zc_on else 'single'}"
        norm[key] = dict(without_change_only=v0, with_change_only=v1)
        P(f"normal {freq//1000:>3} kHz {'zone cells' if zc_on else 'single array'}: {v0:.4g} without change-only, {v1:.4g} with change-only ({chg[c]} change fraction [ASSUMED])")
# required change fraction for normal 40 kHz zones
need = pov(c, 40000, zones[c]["traps_total"], max(1/fr_refr[c], tau[c]), False) / 10000
norm["normal_40kHz_zones_change_fraction_needed"] = need
P(f"normal 40 kHz with zone cells needs change fraction <= {need:.4g} to reach 10,000 [DERIVED]")
need2 = pov(c, 80000, zones[c]["traps_total"], max(1/fr_refr[c], tau[c]), False) / 10000
norm["normal_80kHz_zones_change_fraction_needed"] = need2
P(f"normal 80 kHz with zone cells needs change fraction <= {need2:.4g} to reach 10,000 [DERIVED]")

# trap acceleration check: moving a trap by one voxel pitch in the dwell time
P("")
P("-- Scan dynamics check: acceleration on a tight turn of radius = one voxel pitch --")
dyn = {}
for c in cases:
    freq = zone_cfg[c]["freq"]
    vp = attn[freq]["voxel_pitch_mm"]/1e3
    dwell = vp / v_scan[c]
    acc = v_scan[c]**2 / vp   # centripetal acceleration for a curved stroke of radius = one voxel pitch [MODELED]
    dyn[c] = dict(voxel_pitch_mm=vp*1e3, dwell_s=dwell, accel_m_s2=acc, accel_g=acc/9.81)
    P(f"{c:<7} pitch {vp*1e3:.4g} mm, speed {v_scan[c]:.4g} m/s, dwell {dwell*1e3:.4g} ms, turn acceleration at radius = pitch {acc:.4g} m/s2 = {acc/9.81:.4g} g [MODELED]")
P("Published: particle dynamics are nonlinear and distort the image, more at higher speed [PUBLISHED Fushimi 2019].")

OUT["max_voxel"] = dict(attenuation=attn, iso_check_100k_dB_m=chk, zones=zones, afterglow_s=tau,
                       change_fraction=chg, retro_element_m=ELEM, capsules_loaded=N_CAPSULES,
                       simul_lit_fraction=ETA_SIM, pov_steps=table, static_mode=stat, hybrid=hyb,
                       normal_paths=norm, scan_dynamics=dyn, baseline_voxels=base_vox)

# =====================================================================
# 3. ALIGNMENT
# =====================================================================
P("")
P("==== 3. THREE-LAYER ALIGNMENT AND SYNC BUDGET ====")
ACU = math.radians(1/60)
LIM = {0.5: ACU*0.5*1e3, 1.0: ACU*1.0*1e3}
P(f"Doubling limits (1 arcmin): 0.5 m -> {LIM[0.5]:.4f} mm ; 1.0 m -> {LIM[1.0]:.4f} mm [NOMINAL/DERIVED]")

# AIRR blur (sharpness) and registration residual
airr = {}
for c in ("worst", "normal", "best"):
    d = ELEM[c]
    geo = d
    dif = 2.44*FLOAT_D*LAM_G/d
    blur = math.sqrt(geo**2 + dif**2)
    airr[c] = dict(element_mm=d*1e3, geometric_blur_mm=geo*1e3, diffraction_blur_mm=dif*1e3, total_blur_mm=blur*1e3)
    P(f"AIRR {c:<7} element {d*1e3:.3g} mm: geometric blur ~{geo*1e3:.3g} mm, diffraction blur 2.44 L lambda/d = {dif*1e3:.4g} mm at L=0.20 m, combined {blur*1e3:.4g} mm [MODELED]")

# beam splitter tilt: lateral image shift ~ 2 * L_obj * theta for a reflective plane rotation [MODELED]
L_OBJ = {"worst": 0.30, "normal": 0.20, "best": 0.20}  # m object distance to beam splitter [ASSUMED]
bs_tilt_urad = {"worst": 1000.0, "normal": 250.0, "best": 50.0}  # urad [ASSUMED]
bs = {}
for c in bs_tilt_urad:
    shift = 2*L_OBJ[c]*bs_tilt_urad[c]*1e-6*1e3
    bs[c] = dict(tilt_urad=bs_tilt_urad[c], L_obj_m=L_OBJ[c], shift_mm=shift)
    P(f"Beam splitter {c:<7} tilt {bs_tilt_urad[c]:.0f} urad, object distance {L_OBJ[c]} m -> lateral shift {shift:.4g} mm [MODELED, shift = 2 L theta]")

acoustic_jit = {"worst": 0.5, "normal": 0.5, "best": 0.05}  # mm: 0.5 mm Pixie Dust position resolution [PUBLISHED]; best closed-loop camera residual [ASSUMED]
airr_reg = {"worst": 0.5, "normal": 0.15, "best": 0.03}     # mm AIRR layer registration residual vs dome frame after calibration [ASSUMED]
skew = {"worst": 33.3e-3, "normal": 5e-3, "best": 25e-6}    # s from results.txt GAP 5
hand = 0.5  # m/s [ASSUMED]

align = {}
P("")
P(f"{'case':<7} {'acoustic':>9} {'AIRR reg':>9} {'BS shift':>9} {'static RSS':>11} {'skew ms':>8} {'dyn 0.5m/s':>11} {'total RSS':>10} {'total lin':>10} {'<0.2909@1m':>11} {'<0.1454@0.5m':>13}")
for c in ("worst", "normal", "best"):
    a1 = acoustic_jit[c]; a2 = airr_reg[c]; a3 = bs[c]["shift_mm"]
    static = math.sqrt(a1**2 + a2**2 + a3**2)
    dyn = skew[c]*hand*1e3
    tot = math.sqrt(static**2 + dyn**2)
    lin = a1 + a2 + a3 + dyn
    align[c] = dict(acoustic_mm=a1, airr_reg_mm=a2, bs_shift_mm=a3, static_rss_mm=static, skew_ms=skew[c]*1e3,
                    dynamic_mm=dyn, total_rss_mm=tot, total_linear_mm=lin,
                    pass_1m_rss=tot < LIM[1.0], pass_1m_linear=lin < LIM[1.0],
                    pass_0p5m_rss=tot < LIM[0.5], pass_0p5m_linear=lin < LIM[0.5])
    P(f"{c:<7} {a1:>9.4g} {a2:>9.4g} {a3:>9.4g} {static:>11.4g} {skew[c]*1e3:>8.4g} {dyn:>11.4g} {tot:>10.4g} {lin:>10.4g} "
      f"{('yes' if tot < LIM[1.0] else 'no')+'/'+('yes' if lin < LIM[1.0] else 'no'):>11} {('yes' if tot < LIM[0.5] else 'no')+'/'+('yes' if lin < LIM[0.5] else 'no'):>13}")
P("Columns 'yes/no' show RSS / linear (worst-case sum).")

# Required specs to meet both limits with linear sum, 4 equal shares
P("")
P("-- Required hardware spec (linear-sum budget, 4 equal shares) --")
req = {}
for d, lim in LIM.items():
    share = lim/4
    skew_max = share/1e3/hand
    tilt_max = share/1e3/(2*L_OBJ["normal"])
    req[str(d)] = dict(limit_mm=lim, per_term_share_mm=share, max_skew_s=skew_max,
                       max_skew_acoustic_ticks_40k=skew_max/25e-6, max_bs_tilt_urad=tilt_max*1e6)
    P(f"at {d} m: limit {lim:.4f} mm, per-term share {share:.4f} mm -> skew <= {skew_max*1e6:.4g} us ({skew_max/25e-6:.4g} ticks of 25 us at 40 kHz), "
      f"beam-splitter tilt <= {tilt_max*1e6:.4g} urad, acoustic jitter <= {share:.4f} mm, AIRR registration <= {share:.4f} mm")

# centroid uncertainty of a blurred AIRR spot: sigma_centroid ~ blur / sqrt(N_photons) -> needed SNR
P("")
P("Blur limits sharpness, but registration uses the centroid, whose uncertainty falls as blur / sqrt(signal).")
cent = {}
for c in ("worst", "normal", "best"):
    b = airr[c]["total_blur_mm"]
    target = LIM[0.5]/4
    n_needed = (b/target)**2
    cent[c] = dict(blur_mm=b, target_centroid_mm=target, signal_units_needed=n_needed)
    P(f"{c:<7} AIRR blur {b:.4g} mm -> centroid to {target:.4f} mm needs about {n_needed:.4g} independent signal units (photons/frames) [MODELED]")

OUT["alignment"] = dict(limits_mm={str(k): v for k, v in LIM.items()}, airr_blur=airr, beam_splitter=bs,
                       cases=align, required=req, centroid=cent)

import os
HERE = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(HERE, "holo_eye_safety_max_voxel_dec18.json"), "w") as fh:
    json.dump(OUT, fh, indent=1)
with open(os.path.join(HERE, "holo_eye_safety_max_voxel_dec18_results.txt"), "w") as fh:
    fh.write("\n".join(LINES) + "\n")
print("\n".join(LINES))

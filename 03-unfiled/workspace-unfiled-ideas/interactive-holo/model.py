#!/usr/bin/env python3
"""Interactive holo (private, unfiled): worst / normal / best gap model.
Tags: [PUBLISHED] from a cited paper, [DERIVED] arithmetic on published numbers,
[MODELED] output of a stated model, [ASSUMED] my choice (project to change), [NOMINAL] standard textbook value.
No rounding of published values; derived values printed to 4 significant figures.
Run: python3 model.py > results.txt
"""
import math, json

C_AIR = 343.0          # m/s [ASSUMED] air at about 20 C (340 m/s also shown below)
F_US = 40000.0         # Hz [PUBLISHED] MATD / Marzo / Pixie Dust-class arrays are 40 kHz
LAMBDA = C_AIR / F_US  # m [DERIVED]
PITCH = LAMBDA / 2     # m [DERIVED] half wavelength, standing-wave node spacing

cases = ["worst", "normal", "best"]
out = {}

def sec(t): print("\n==== " + t + " ====")
def row(label, vals, tags, unit=""):
    print(f"{label:<46} " + " | ".join(f"{v:>12}" for v in vals) + f"   {unit}  {tags}")

print("Interactive holo gap model (all lines: worst | normal | best)")
print(f"lambda at 40 kHz, c=343 m/s = {LAMBDA*1000:.4f} mm [DERIVED]; half wavelength = {PITCH*1000:.4f} mm [DERIVED]")
print(f"half wavelength at c=340 m/s = {340/F_US/2*1000:.4f} mm [DERIVED]  vs Pixie Dust published spacing 4.25 mm [PUBLISHED] (exact match at 340 m/s)")

# ---------------- GAP 1: viewing angle ----------------
sec("GAP 1 viewing angle")
# Yamamoto 2014: FWHM of AIRR image directivity "more than 90 degrees"; no significant luminance change 0..80 deg retroreflector tilt.
FWHM = 90.0   # deg [PUBLISHED lower bound, ">90"]
sectors = {"worst":1, "normal":2, "best":4}   # number of beam-splitter/retro sectors [ASSUMED]
cover = {c: min(360.0, sectors[c]*FWHM) for c in cases}
row("AIRR sectors around dome", [sectors[c] for c in cases], "[ASSUMED]")
row("Retro-image azimuth coverage (deg)", [f"{cover[c]:.0f}" for c in cases], "[DERIVED = sectors x 90 (lower bound), cap 360]")
row("Capsule + laser layers coverage (deg)", [360,360,360], "[PUBLISHED: volumetric, no clipping, Smalley 2018]")
print("NOTE: each AIRR sector needs its own source copy (image forms mirror-symmetric to the source about the beam splitter).")
out["viewing"] = cover

# ---------------- GAP 2: points held / drawn ----------------
sec("GAP 2 points held and drawn (true-3D acoustic layer)")
R = {"worst":0.10, "normal":0.15, "best":0.30}   # dome radius m [ASSUMED]
TPITCH = 0.010                                    # m transducer pitch (Murata MA40S4S is 1 cm dia, PUBLISHED) -> pitch >= 10 mm [DERIVED]
area = {c: 2*math.pi*R[c]**2 for c in cases}      # half-dome surface m2 [DERIVED]
ntrans = {c: int(area[c]/TPITCH**2) for c in cases}
K_RATIO = 512/25                                  # emitters per independently held particle, Marzo and Drinkwater 2019: 2 x 256 emitters, up to 25 particles [DERIVED]
n_static = {"worst":10, "normal":25, "best":int(ntrans["best"]/K_RATIO)}
row("Dome radius (m)", [R[c] for c in cases], "[ASSUMED]")
row("Half-dome area (m2)", [f"{area[c]:.4f}" for c in cases], "[DERIVED]")
row("Transducers at 10 mm pitch", [ntrans[c] for c in cases], "[DERIVED, 1 cm transducers PUBLISHED]")
row("Emitters per held particle (Marzo 512/25)", [f"{K_RATIO:.2f}"]*3, "[DERIVED]")
row("Independently held capsules (static)", [n_static[c] for c in cases], "worst=10 Hirayama 2022 photo [PUBLISHED], normal=25 Marzo 2019 [PUBLISHED], best=scaled [MODELED]")
print("Pitch 10 mm vs Nyquist half wavelength", f"{PITCH*1000:.4f} mm", "-> array is", f"{TPITCH/PITCH:.3f}x", "coarser than Nyquist [DERIVED]; Marzo 2019 says max force needs Nyquist sampling [PUBLISHED]")
# scanning budget: traps scan, speed v, frame time T=1/f
v = {"worst":0.72, "normal":(0.72+3.75)/2, "best":3.75}   # m/s worst Pixie Dust 72 cm/s [PUBLISHED]; best MATD horizontal 3.75 m/s [PUBLISHED]; normal midpoint [DERIVED]
fr = {"worst":90.0, "normal":30.0, "best":10.0}           # Hz worst Emoto 2012 >90 Hz wide bright [PUBLISHED]; normal [ASSUMED]; best OTD ">10 per second" [PUBLISHED]
vox_scan = {c: n_static[c]*v[c]*(1/fr[c])/PITCH for c in cases}
row("Trap scan speed (m/s)", [f"{v[c]:.4g}" for c in cases], "worst/best [PUBLISHED], normal [DERIVED midpoint]")
row("Required refresh (Hz)", [f"{fr[c]:.0f}" for c in cases], "worst [PUBLISHED] normal [ASSUMED] best [PUBLISHED]")
row("Voxels per frame, scanning all traps", [f"{vox_scan[c]:.4g}" for c in cases], "[MODELED] = N x v x T / half-wavelength")
row("Voxels per frame, SAME scan, 30 Hz", [f"{n_static[c]*v[c]/30/PITCH:.4g}" for c in cases], "[MODELED]")
TARGET = 10000
row("Movie-class target voxels", [TARGET]*3, "[ASSUMED]")
row("Shortfall factor vs target (scan)", [f"{TARGET/vox_scan[c]:.4g}" for c in cases], "[MODELED]")
row("Shortfall factor vs target (static)", [f"{TARGET/n_static[c]:.4g}" for c in cases], "[DERIVED]")
# image size
vol_half = {c: (2/3)*math.pi*R[c]**3*1e6 for c in cases}  # cm3
row("Half-dome volume (cm3)", [f"{vol_half[c]:.4g}" for c in cases], "[DERIVED]")
print("Published volumes: OTD typically 1 cm3 and target >100 cm3 (Rogers and Smalley 2021); MATD arrays 16 x 16, 24 cm apart (Hirayama 2019).")
out["points"] = {"static":n_static, "scan":vox_scan, "transducers":ntrans}

# ---------------- GAP 3: laser filler ----------------
sec("GAP 3 laser plasma filler only (duty, power, noise)")
NTOT, F = 1000, 30.0     # reference image [ASSUMED]
phi = {"worst":0.5, "normal":0.10, "best":0.01}   # fraction of voxels by laser [ASSUMED]
E_A, RA = 0.2e-3, 1000.0     # J, Hz  System A threshold pulse energy 0.2 mJ for plasma at 30 fs; 1 kHz [PUBLISHED]
E_B, RB = 50e-6, 200000.0    # J, Hz  System B 269 fs 50 uJ, 200 kHz [PUBLISHED]
rate = {c: phi[c]*NTOT*F for c in cases}
rate_full = NTOT*F
row("Filler fraction phi", [phi[c] for c in cases], "[ASSUMED]")
row("Laser-only pulses/s (1000 voxels, 30 Hz)", [f"{rate_full:.0f}"]*3, "[DERIVED], System A max 1000/s, B max 200000/s [PUBLISHED]")
row("Filler pulses/s", [f"{rate[c]:.0f}" for c in cases], "[MODELED]")
row("System A (1 kHz) can do it?", [("yes" if rate[c]<=RA else "no") for c in cases], "[DERIVED]")
row("System B (200 kHz) can do it?", [("yes" if rate[c]<=RB else "no") for c in cases], "[DERIVED]")
row("Avg power laser-only, B pulses (W)", [f"{rate_full*E_B:.4g}"]*3, "[DERIVED]")
row("Avg power filler-only, B pulses (W)", [f"{rate[c]*E_B:.4g}" for c in cases], "[MODELED]")
row("Avg power filler-only, A pulses (W)", [f"{rate[c]*E_A:.4g}" for c in cases], "[MODELED] (A cannot reach worst/normal rates)")
row("Laser duty reduction factor 1/phi", [f"{1/phi[c]:.4g}" for c in cases], "[MODELED]")
row("Noise change vs laser-only (dB), power ~ rate", [f"{10*math.log10(phi[c]):.3g}" for c in cases], "[ASSUMED scaling]")
print("Published noise: max 77.2 dB SPL at 20 mm, 40 fs pulses, background 55.7 dB SPL (Ochiai 2016). Published: 5 or more simultaneous voxels not visible; max 4.")
print("Published skin test: up to 2000 shots at 1 W no heat damage to leather; longer shows heat effects around holes; ns laser burned leather within 100 ms.")
out["laser"] = {"rate":rate, "phi":phi}

# ---------------- GAP 4: brightness ----------------
sec("GAP 4 brightness / color in a lit room")
L_AIRR = 80.0          # cd/m2 measured, LED + half mirror + micro-bead sheeting [PUBLISHED, Yamamoto 2014]
EFF_AIRR, EFF_MID, EFF_BEST = 16.7, 32.6, 41.9   # percent of source brightness [PUBLISHED, Tokuda 2014 / poster]
lum = {"worst":L_AIRR, "normal":L_AIRR*EFF_MID/EFF_AIRR, "best":L_AIRR*EFF_BEST/EFF_AIRR}
row("AIRR efficiency (% of source)", [EFF_AIRR, EFF_MID, EFF_BEST], "[PUBLISHED]")
row("Floating image luminance (cd/m2)", [f"{lum[c]:.4g}" for c in cases], "worst [PUBLISHED], others [DERIVED] by scaling efficiency")
# capsule: Lambertian sphere luminance L = rho * E / pi
RHO = 0.9; E_AMB = 300.0; WALL_RHO = 0.5
wall_L = WALL_RHO*E_AMB/math.pi
need_E = {"worst":3.0, "normal":2.0, "best":1.0}   # contrast factor over wall [ASSUMED]
E_need = {c: need_E[c]*wall_L*math.pi/RHO for c in cases}
area_cross = {c: math.pi*R[c]**2 for c in cases}
lumens = {c: E_need[c]*area_cross[c] for c in cases}
row("Wall luminance at 300 lux (cd/m2)", [f"{wall_L:.4g}"]*3, "[DERIVED], 300 lux and rho 0.5 [ASSUMED]")
row("Contrast factor wanted over wall", [need_E[c] for c in cases], "[ASSUMED]")
row("Illuminance on capsule needed (lux)", [f"{E_need[c]:.4g}" for c in cases], "[MODELED] L=rho*E/pi, rho 0.9 [ASSUMED]")
row("LED flux to light dome cross-section (lm)", [f"{lumens[c]:.4g}" for c in cases], "[MODELED]")
row("Retro image vs wall luminance ratio", [f"{lum[c]/wall_L:.3g}" for c in cases], "[DERIVED]")
out["bright"] = {"retro_cd_m2":lum, "led_lm":lumens}

# ---------------- GAP 5: alignment / sync ----------------
sec("GAP 5 alignment and sync across the three layers")
ACU = math.radians(1/60)   # 1 arcmin eye acuity [NOMINAL]
for d in (0.5, 1.0, 2.0):
    print(f"eye resolves ~{ACU*d*1000:.4f} mm at {d} m (1 arcmin) [NOMINAL/DERIVED]")
hand_speed = 0.5   # m/s [ASSUMED]
skew = {"worst":33.3e-3, "normal":5e-3, "best":25e-6}   # s: worst one 30 Hz frame, normal 5 ms [ASSUMED], best one 40 kHz tick = 25 us [DERIVED]
row("Layer time skew (ms)", [f"{skew[c]*1e3:.4g}" for c in cases], "worst/normal [ASSUMED], best = 1/40 kHz [DERIVED]")
row("Image offset for hand moving 0.5 m/s (mm)", [f"{skew[c]*hand_speed*1000:.4g}" for c in cases], "[DERIVED]")
pos_err = {"worst":6.0, "normal":0.5, "best":0.1}  # mm: worst AIRR LED pitch 6 mm [PUBLISHED], normal Pixie Dust 0.5 mm resolution [PUBLISHED], best 0.1 mm [ASSUMED camera-loop target]
row("Static registration error (mm)", [pos_err[c] for c in cases], "worst 6 mm LED pitch / normal 0.5 mm [PUBLISHED]; best [ASSUMED]")
row("Looks doubled at 1 m if > (mm)", [f"{ACU*1.0*1000:.4g}"]*3, "[DERIVED]")
row("Doubled at 1 m?", [("yes" if pos_err[c] > ACU*1000 else "no") for c in cases], "[DERIVED]")

# ---------------- GAP 6: touch latency ----------------
sec("GAP 6 touch latency (finger -> response)")
sense = {"worst":1000/60, "normal":1000/120, "best":1.0}   # ms camera/sensor [ASSUMED]
compute = {"worst":15.0, "normal":15.0, "best":0.1}        # ms: LeviCursor round trip 15 ms [PUBLISHED]; best >10,000 updates/s -> 0.1 ms [DERIVED]
display = {"worst":100.0, "normal":1000/30, "best":1000/90}
total = {c: sense[c]+compute[c]+display[c] for c in cases}
row("Sense (ms)", [f"{sense[c]:.4g}" for c in cases], "[ASSUMED] 60 fps / 120 fps / 1 kHz sensor")
row("Compute + trap update (ms)", [f"{compute[c]:.4g}" for c in cases], "worst/normal [PUBLISHED 15 ms LeviCursor], best [DERIVED]")
row("Display refresh wait (ms)", [f"{display[c]:.4g}" for c in cases], "[DERIVED] 0.1 s POV / 30 Hz / 90 Hz")
row("Total finger-to-light (ms)", [f"{total[c]:.4g}" for c in cases], "[MODELED]")
print("Acoustic trap update period at 40 kHz = 25 us [DERIVED, MATD hardware rate 40 kHz PUBLISHED]. Haptic: 250 Hz modulation, 25% duty, >150 dB SPL focus, 10 kHz update [PUBLISHED].")
print("Hand in field: earlier work kept hands >= 20 mm from content [PUBLISHED, TipTrap text]; TipTrap makes traps 2.1 mm below fingertips [PUBLISHED].")
out["touch_ms"] = total

json.dump(out, open("results.json","w"), indent=1)

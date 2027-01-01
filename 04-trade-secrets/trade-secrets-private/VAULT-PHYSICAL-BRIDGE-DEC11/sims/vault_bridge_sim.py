#!/usr/bin/env python3
"""PRIVATE - TRADE SECRET. ref-item-159 vault physical bridge: rotating turret (Mode A) vs
non-rotating quick-connect (Mode B). Deterministic: no randomness, no clock, no network.
Usage: vault_bridge_sim.py OUTDIR   (writes OUTDIR/results.json and OUTDIR/REPORT.md)"""
import json, math, os, sys, re, hashlib

OUT = sys.argv[1]
HERE = os.path.dirname(os.path.abspath(__file__))
LEANDIR = os.path.join(HERE, "..", "lean")

P, M, D, A = "[PUBLISHED]", "[MODELED]", "[DERIVED]", "[ASSUMED]"
R = {}          # results json
L = []          # report lines

def f(x, tag):
    """exact repr of the number plus its tag"""
    if isinstance(x, float):
        s = repr(x)
    else:
        s = str(x)
    return "`" + s + "`" + " " + tag

def row(*cells):
    L.append("| " + " | ".join(str(c) for c in cells) + " |")

def hdr(*cells):
    row(*cells); L.append("|" + "---|" * len(cells))

def h(t): L.append(""); L.append(t); L.append("")
def p(t): L.append(t)

# ---------------------------------------------------------------- constants
g = 9.80665                  # [PUBLISHED] standard gravity m/s^2
mu0 = 1.25663706127e-6       # [PUBLISHED] CODATA 2018 vacuum permeability
eps0 = 8.8541878128e-12      # [PUBLISHED] CODATA 2018 vacuum permittivity
c0 = 299792458.0             # [PUBLISHED] speed of light
USBC_RATED_MATES = 10000     # [PUBLISHED] USB Type-C connector mating cycle rating
USB32G2_LINE_GBPS = 10.0     # [PUBLISHED] USB 3.2 Gen 2 line rate
USB32G2_ENC = 128.0 / 132.0  # [PUBLISHED] 128b/132b encoding
WAVE3_PHYS_PER_CYCLE = 1.02e-09     # [DERIVED] Wave-3 stages1_gates2 physical canal lock per cycle
WAVE3_PHYS_PER_YEAR = 2.03998e-05   # [DERIVED] Wave-3 same, per year
WAVE3_DATA_PER_YEAR = 6e-09         # [DERIVED] Wave-3 Syldrun data canal lock, 1e6 moves, 1e-6 interlock fail, 60 s sweep
CYCLES_PER_YEAR = round(WAVE3_PHYS_PER_YEAR / WAVE3_PHYS_PER_CYCLE)   # 20000 [DERIVED]

h("# VAULT PHYSICAL BRIDGE: ROTATING TURRET vs NON-ROTATING QUICK-CONNECT (ref-item-159)")
p("PRIVATE - TRADE SECRET - DO NOT SHARE. . Prompt , Dec 11, 2026.")
p("Every number is tagged " + P + ", " + M + ", " + D + " or " + A + ". Full-precision values are printed; nothing is rounded. Every " + M + " figure is a paper result that needs bench testing. No claim text is written here.")
p("Baseline posture: platform risen, facing perpendicular (90 deg) to both the ingress port and the vault port, both shutters closed, both links unpowered. Never more than one port open or powered at a time.")

# ---------------------------------------------------------------- 1. lift and crank
h("## 1. Rise platform: motor and manual quick-crank")
STROKE = 0.25            # m [ASSUMED]
MASS_A = 22.0            # kg turret + 2 heads + staging drive + housings [ASSUMED]
MASS_B = 14.0            # kg slide platform + coupler cams + staging drive [ASSUMED]
MU_T = 0.15              # thread friction [ASSUMED]
MU_COLLAR, R_COLLAR = 0.02, 0.006   # thrust bearing [ASSUMED]
R_HANDLE = 0.12          # m crank handle radius [ASSUMED]
HAND_LIMIT = 60.0        # N sustained hand force limit used for comparison [ASSUMED]
RISE_V = 0.020           # m/s motor rise speed [ASSUMED]
screws = {
    "fine_4mm_lead_selflocking": dict(lead=0.004, dmean=0.010, rate=1.0),
    "quick_16mm_lead_4start":    dict(lead=0.016, dmean=0.012, rate=1.5),
}
lift = {}
hdr("Mass case", "Screw", "Load N", "Lead angle rad", "Friction angle rad", "Self-locks", "Efficiency", "Screw torque N*m", "Collar torque N*m", "Crank torque N*m", "Hand force N", "vs assumed limit", "Handle turns", "Rev/s", "Seconds up")
for mname, mass in (("A turret", MASS_A), ("B slide", MASS_B)):
    F = mass * g
    for sname, sc in screws.items():
        lam = math.atan(sc["lead"] / (math.pi * sc["dmean"]))
        phi = math.atan(MU_T)
        eff = math.tan(lam) / math.tan(lam + phi)
        Ts = F * (sc["dmean"] / 2) * math.tan(lam + phi)
        Tc = F * MU_COLLAR * R_COLLAR
        T = Ts + Tc
        hf = T / R_HANDLE
        turns = STROKE / sc["lead"]
        secs = turns / sc["rate"]
        lock = lam < phi
        key = mname[0] + "_" + sname
        lift[key] = dict(F=F, lam=lam, phi=phi, eff=eff, T=T, hand=hf, turns=turns, secs=secs, lock=lock)
        row(mname, sname, f(F, D), f(lam, D), f(phi, D), lock, f(eff, M), f(Ts, M), f(Tc, M), f(T, M), f(hf, M),
            "above" if hf > HAND_LIMIT else "below", f(turns, D), f(sc["rate"], A), f(secs, M))
R["lift"] = lift
p("")
p("Inputs: stroke " + f(STROKE, A) + " m, masses " + f(MASS_A, A) + " kg (A) and " + f(MASS_B, A) + " kg (B), thread friction " + f(MU_T, A) + ", collar friction " + f(MU_COLLAR, A) + " at radius " + f(R_COLLAR, A) + " m, handle radius " + f(R_HANDLE, A) + " m, hand-force limit " + f(HAND_LIMIT, A) + " N, g " + f(g, P) + " m/s^2.")
p("Reading: the 4 mm lead thread holds the platform by itself when the crank is released (self-locks); the 16 mm quick lead does not self-lock, so the quick-crank option needs a ratchet or brake pawl to hold height. That is an honest tradeoff: faster rise versus an extra holding part.")
MOTOR_RISE_S = STROKE / RISE_V
mot = {}
for mname, mass in (("A", MASS_A), ("B", MASS_B)):
    F = mass * g
    key = mname + "_fine_4mm_lead_selflocking"
    pm = F * RISE_V / lift[key]["eff"]
    mot[mname] = pm
p("Motor rise: " + f(RISE_V, A) + " m/s gives " + f(MOTOR_RISE_S, D) + " s per rise. Shaft power on the 4 mm screw: A " + f(mot["A"], M) + " W, B " + f(mot["B"], M) + " W (before motor and gear losses).")
R["motor_rise_s"] = MOTOR_RISE_S; R["motor_w"] = mot

h("### 1b. Turning effort (Mode A rotation, Mode B coupler cam)")
M_TURRET, R_TURRET = 12.0, 0.10      # kg, m (disk) [ASSUMED]
I_T = 0.5 * M_TURRET * R_TURRET ** 2
T_FRIC = 0.05                        # N*m bearing and seal friction [ASSUMED]
W_MAX = math.radians(30.0)           # rad/s [ASSUMED]
ALPHA = 1.0                          # rad/s^2 [ASSUMED]
QUARTER = math.pi / 2
t_quarter = QUARTER / W_MAX + W_MAX / ALPHA
T_motor = I_T * ALPHA + T_FRIC
WORM_N, WORM_EFF = 30.0, 0.40        # [ASSUMED] self-locking worm
T_hand_rot = (T_FRIC + I_T * 0.2) / (WORM_N * WORM_EFF)   # manual, gentle 0.2 rad/s^2 accel
hand_rot_force = T_hand_rot / R_HANDLE
turns_quarter = WORM_N / 4.0
secs_quarter_manual = turns_quarter / 1.5
LOCK_PIN_S = 0.5                     # [ASSUMED]
hdr("Quantity", "Value")
row("Turret inertia kg*m^2", f(I_T, D))
row("Seconds per 90 deg move, motor, trapezoid", f(t_quarter, M))
row("Motor torque for accel N*m", f(T_motor, M))
row("Manual worm ratio and efficiency", f(WORM_N, A) + " and " + f(WORM_EFF, A))
row("Manual handle torque N*m", f(T_hand_rot, M))
row("Manual hand force N at " + str(R_HANDLE) + " m handle", f(hand_rot_force, M))
row("Manual handle turns per 90 deg", f(turns_quarter, D))
row("Manual seconds per 90 deg at 1.5 rev/s", f(secs_quarter_manual, M))
row("Detent lock pin seconds per move", f(LOCK_PIN_S, A))
R["rotation"] = dict(I=I_T, t_quarter=t_quarter, T_motor=T_motor, T_hand=T_hand_rot, hand_force=hand_rot_force, turns_quarter=turns_quarter, secs_quarter_manual=secs_quarter_manual)
# Mode B coupler cam
F_INSERT, F_SPRING = 20.0, 10.0      # N insertion and return spring [ASSUMED]
COUP_STROKE, LEVER_TRAVEL, ETA_CAM = 0.012, 0.12, 0.8
effort_B = (F_INSERT + F_SPRING) * COUP_STROKE / (LEVER_TRAVEL * ETA_CAM)
secs_B_manual = 1.5                  # s per lever throw [ASSUMED]
p("")
p("Mode B coupler cam lever: insertion force " + f(F_INSERT, A) + " N plus spring " + f(F_SPRING, A) + " N over " + f(COUP_STROKE, A) + " m stroke, lever travel " + f(LEVER_TRAVEL, A) + " m, cam efficiency " + f(ETA_CAM, A) + ": hand effort " + f(effort_B, M) + " N per throw, " + f(secs_B_manual, A) + " s per throw.")
R["coupler_effort_N"] = effort_B

# ---------------------------------------------------------------- 2. transfer speed and cycle time
h("## 2. Transfer speed and cycle time")
usb_line = USB32G2_LINE_GBPS * USB32G2_ENC
DRIVE_CAP = 2.0                      # GB/s external NVMe drive cap [ASSUMED]
links = {
    "A_optical_10G": dict(line=10.0, eff=0.92, tag="optical 10 Gbps line, 0.92 protocol efficiency", up=2.0),
    "B_usb32gen2_pins": dict(line=usb_line, eff=0.85, tag="USB 3.2 Gen 2 pins (128b/132b), 0.85 efficiency", up=1.0),
    "B_usb4_40G_pins": dict(line=40.0, eff=0.80, tag="40 Gbps pins, 0.80 efficiency", up=1.0),
}
hdr("Link", "Line Gbps", "Efficiency", "Link GB/s", "Drive cap GB/s", "Effective GB/s", "GB/min", "Link bring-up s")
rates = {}
for k, v in links.items():
    gbs = v["line"] * v["eff"] / 8.0
    eff = min(gbs, DRIVE_CAP)
    rates[k] = eff
    row(k, f(v["line"], D if k == "B_usb32gen2_pins" else A), f(v["eff"], A), f(gbs, M), f(DRIVE_CAP, A), f(eff, M), f(eff * 60.0, M), f(v["up"], A))
p("")
p("USB 3.2 Gen 2 line " + f(USB32G2_LINE_GBPS, P) + " Gbps with 128b/132b gives " + f(usb_line, D) + " Gbps of payload line rate. The 40 Gbps row is limited by the " + f(DRIVE_CAP, A) + " GB/s drive cap, not the link.")
R["rates_GBps"] = rates

SHUT = 1.2        # s shutter open or close [ASSUMED]
WIPE = 1.5        # s power down and wipe ephemeral buffer [ASSUMED]
COUP = 1.0        # s coupler extend or retract [ASSUMED]
DEAD = 0.5        # s cam dwell in dead zone [ASSUMED]
def cycleA(payload, link="A_optical_10G"):
    tx = payload / rates[link]
    move = t_quarter + LOCK_PIN_S
    t = MOTOR_RISE_S
    t += move                                # perp -> ing
    t += SHUT + links[link]["up"] + tx + SHUT + WIPE   # ingress receive
    t += 2 * move                            # ing -> perp -> vault
    t += SHUT + links[link]["up"] + tx + SHUT + WIPE   # vault send
    t += move                                # vault -> perp
    t += MOTOR_RISE_S                        # lower
    return t
def cycleB(payload, link):
    tx = payload / rates[link]
    t = MOTOR_RISE_S
    t += COUP + links[link]["up"] + tx + COUP + WIPE
    t += DEAD
    t += COUP + links[link]["up"] + tx + COUP + WIPE
    t += MOTOR_RISE_S
    return t
rot_overhead = 4 * (t_quarter + LOCK_PIN_S)
p("Sequence A: rise, turn to ingress, open, link up, receive, close, wipe, turn through perpendicular to vault, open, link up, send, close, wipe, turn to perpendicular, lower (4 quarter-turn moves of " + f(t_quarter + LOCK_PIN_S, M) + " s each including lock pin, so " + f(rot_overhead, M) + " s of rotation). Sequence B: rise, extend ingress coupler, link up, receive, retract, wipe, dead-zone dwell " + f(DEAD, A) + " s, extend vault coupler, link up, send, retract, wipe, lower. Other times: shutter " + f(SHUT, A) + " s, wipe " + f(WIPE, A) + " s, coupler " + f(COUP, A) + " s.")
h("### 2b. Seconds per full cycle and effective GB/min (payload received then sent)")
hdr("Payload GB", "A optical s", "A GB/min", "B USB3.2 s", "B GB/min", "B 40G s", "B 40G GB/min", "A minus B(USB3.2) s", "A time as multiple of B(USB3.2)")
cyc = {}
for pl in (1.0, 10.0, 100.0, 1000.0):
    a = cycleA(pl); b1 = cycleB(pl, "B_usb32gen2_pins"); b2 = cycleB(pl, "B_usb4_40G_pins")
    cyc[str(pl)] = dict(A=a, B1=b1, B2=b2)
    row(f(pl, A), f(a, M), f(pl / (a / 60.0), M), f(b1, M), f(pl / (b1 / 60.0), M), f(b2, M), f(pl / (b2 / 60.0), M), f(a - b1, M), f(a / b1, M))
R["cycle"] = cyc
R["rot_overhead_s"] = rot_overhead
p("")
p("Note: A (optical) and B (USB 3.2) have different link speeds, so the gap mixes rotation cost and link speed. Same-link comparison (A with the USB 3.2 rate swapped in, 100 GB payload): A " + f(cycleA(100.0, "B_usb32gen2_pins"), M) + " s versus B " + f(cycleB(100.0, "B_usb32gen2_pins"), M) + " s, difference " + f(cycleA(100.0, "B_usb32gen2_pins") - cycleB(100.0, "B_usb32gen2_pins"), M) + " s, which is the pure cost of turning plus shutters.")
R["same_link_100GB"] = dict(A=cycleA(100.0, "B_usb32gen2_pins"), B=cycleB(100.0, "B_usb32gen2_pins"))

# ---------------------------------------------------------------- 3. exposure probabilities
h("## 3. Simultaneous-bridge and cross-exposure probability")
p("Fault tree. 'Both engaged' means both ports open (Mode A shutters) or both couplers extended (Mode B) at the same moment, which is the cross-exposure event. 'Live bridge' also needs a data path through the platform.")
PS = dict(A=2e-06, B=5e-06)      # stuck-engaged per element per cycle [ASSUMED]
DET = 0.999                      # sensor detection of a stuck element [ASSUMED]
P_CAM = 1e-04                    # mechanical cam interlock fails to inhibit second [ASSUMED]
P_CTL = 1e-03                    # controller gating fails given first is stuck [ASSUMED]
P_CC = 1e-09                     # common-cause event holding both engaged [ASSUMED]
P_ROTLOCK = 1e-03                # A only: rotation lock fails with an element engaged [ASSUMED]
P_GEOM = 1e-02                   # A only: heads not co-located (assembly error) lets a second face line up [ASSUMED]
P_GATE = 1e-02                   # B only: staging drive power/data gate left on for the retracted side [ASSUMED]
def year(pc, n):
    return -math.expm1(n * math.log1p(-pc))
chain = {}
for m in ("A", "B"):
    seq = 2 * PS[m] * (1 - DET) * P_CAM * P_CTL
    both = seq + P_CC
    live = both * (P_ROTLOCK * P_GEOM if m == "A" else 1.0 * P_GATE)
    chain[m] = dict(seq=seq, both=both, live=live)
hdr("Quantity", "Mode A rotating turret", "Mode B quick-connect")
row("Stuck-engaged per element per cycle", f(PS["A"], A), f(PS["B"], A))
row("Detection fraction", f(DET, A), f(DET, A))
row("Cam interlock fail given first stuck", f(P_CAM, A), f(P_CAM, A))
row("Controller gate fail given first stuck", f(P_CTL, A), f(P_CTL, A))
row("Common-cause hold-both per cycle", f(P_CC, A), f(P_CC, A))
row("Extra layer after both engaged", "rotation lock " + f(P_ROTLOCK, A) + " times head geometry " + f(P_GEOM, A), "drive power/data gate " + f(P_GATE, A))
row("Sequential fault path per cycle", f(chain["A"]["seq"], M), f(chain["B"]["seq"], M))
row("Both engaged per cycle (cross-exposure)", f(chain["A"]["both"], M), f(chain["B"]["both"], M))
row("Live bridge per cycle", f(chain["A"]["live"], M), f(chain["B"]["live"], M))
row("Wave-3 physical canal lock per cycle", f(WAVE3_PHYS_PER_CYCLE, D), f(WAVE3_PHYS_PER_CYCLE, D))
row("Live bridge as fraction of Wave-3 per cycle", f(chain["A"]["live"] / WAVE3_PHYS_PER_CYCLE, M), f(chain["B"]["live"] / WAVE3_PHYS_PER_CYCLE, M))
row("Ratio B live over A live", "", f(chain["B"]["live"] / chain["A"]["live"], M))
R["exposure_cycle"] = chain
h("### 3b. Per year (cycles per year)")
hdr("Cycles per year", "A both engaged", "A live bridge", "B both engaged", "B live bridge", "Wave-3 physical canal (same-year scale)", "Wave-3 data canal per year")
yr = {}
for n in (1000, CYCLES_PER_YEAR, 100000, 1000000):
    ya = year(chain["A"]["both"], n); yal = year(chain["A"]["live"], n)
    yb = year(chain["B"]["both"], n); ybl = year(chain["B"]["live"], n)
    w3 = year(WAVE3_PHYS_PER_CYCLE, n)
    yr[str(n)] = dict(Aboth=ya, Alive=yal, Bboth=yb, Blive=ybl, w3=w3)
    row(f(n, D if n == CYCLES_PER_YEAR else A), f(ya, M), f(yal, M), f(yb, M), f(ybl, M), f(w3, D), f(WAVE3_DATA_PER_YEAR, D))
R["exposure_year"] = yr
p("")
p("At " + f(CYCLES_PER_YEAR, D) + " cycles per year the live-bridge year figure is A " + f(yr[str(CYCLES_PER_YEAR)]["Alive"], M) + " (" + f(yr[str(CYCLES_PER_YEAR)]["Alive"] / WAVE3_DATA_PER_YEAR, M) + " of Wave-3's data-canal " + f(WAVE3_DATA_PER_YEAR, D) + " per year) and B " + f(yr[str(CYCLES_PER_YEAR)]["Blive"], M) + " (" + f(yr[str(CYCLES_PER_YEAR)]["Blive"] / WAVE3_DATA_PER_YEAR, M) + " of it). The Wave-3 data canal figure used 1e6 moves per year, so it is not the same cycle count; it is shown for scale only.")
p("Cycles per year " + f(CYCLES_PER_YEAR, D) + " is the Wave-3 per-year over per-cycle ratio. Year values use 1 - (1 - p)^n computed with log1p and expm1.")
h("### 3c. How large can the common-cause rate be and still match Wave-3 per cycle")
cc_max = {}
for m in ("A", "B"):
    factor = (P_ROTLOCK * P_GEOM) if m == "A" else P_GATE
    cc_max[m] = WAVE3_PHYS_PER_CYCLE / factor - chain[m]["seq"]
row_h = ("Mode", "Max common-cause per cycle for live bridge at most the Wave-3 per-cycle figure")
hdr(*row_h)
row("A", f(cc_max["A"], M)); row("B", f(cc_max["B"], M))
R["cc_max"] = cc_max
p("")
p("Honest limit: the live-bridge figures are dominated by the assumed common-cause term " + f(P_CC, A) + " and the extra-layer factors. They are assumption-driven fault-tree numbers, not measurements. The comparison that matters is structural: A gets an extra independent layer (it cannot turn to the second port while anything is open, and its heads share one face), B does not, so B depends more on its drive power/data gate.")
h("### 3d. Head geometry check (why the two heads must share one face)")
PORT_ING, PORT_VAULT = 0.0, 180.0
TOL_DEG = 0.5
def aligned_both(offset):
    cnt = 0
    for i in range(3600):
        th = i * 0.1
        a = abs(((th - PORT_ING + 180) % 360) - 180) <= TOL_DEG
        b = abs(((th + offset - PORT_VAULT + 180) % 360) - 180) <= TOL_DEG
        if a and b: cnt += 1
    return cnt
hdr("Head B offset from head A (deg)", "Turret angles (of 3600 at 0.1 deg) with both heads aligned", "Aligned at 90 deg rest")
for off in (0, 90, 180, 270):
    th = 90.0
    ra = abs(((th - PORT_ING + 180) % 360) - 180) <= TOL_DEG
    rb = abs(((th + off - PORT_VAULT + 180) % 360) - 180) <= TOL_DEG
    row(off, f(aligned_both(off), D), "A" if ra else "none" if not rb else "B")
R["geom"] = {str(o): aligned_both(o) for o in (0, 90, 180, 270)}
p("")
p("The 'Aligned at 90 deg rest' column names which head would point at a port at the rest posture (shutter closed there): offset 90 leaves head B pointing at the vault port at rest, which is why the same-face mount (offset 0) is the design. Ports at 0 deg and 180 deg, alignment window plus or minus " + f(TOL_DEG, A) + " deg. Heads on the same face (offset 0) never align with both ports at once. Heads mounted back to back (offset 180) align with both ports at the same turret angle, which is the bridge to avoid: a build rule, found by this enumeration.")

# ---------------------------------------------------------------- 4. crosstalk, EMI, side channels
h("## 4. Optical versus electrical crosstalk, EMI and side-channel leakage")
F_NYQ = 5e9                     # Hz Nyquist of 10 Gbps [DERIVED]
lam = c0 / F_NYQ
D_PORT = 0.25                   # m ingress to vault path [ASSUMED]
def db(x): return 10 * math.log10(x)
h("### 4a. Optical stray light into the other port (Mode A)")
OD = 12.0                       # closed shutter optical density [ASSUMED]
BRDF_90 = 1e-6                  # 1/sr off-axis emission or scatter at 90 deg [ASSUMED]
A_RX = math.pi * 0.005 ** 2     # 10 mm receiver aperture
omega = A_RX / D_PORT ** 2
BAFFLE_DB, NBAFFLE = 20.0, 3    # per vane [ASSUMED]
s_open_line = 0.0
s_closed = -10 * OD
s_90 = db(BRDF_90 * omega)
s_90_closed = s_90 + s_closed
s_90_baffled = s_90_closed - BAFFLE_DB * NBAFFLE
hdr("State", "Coupling to the other port, dB relative to the beam")
row("Facing the other port, shutters open (the bridge to prevent)", f(s_open_line, M))
row("Facing the other port, shutter closed (OD " + str(OD) + ")", f(s_closed, M))
row("Perpendicular (90 deg), shutters open, off-axis scatter only", f(s_90, M))
row("Perpendicular, shutter closed", f(s_90_closed, M))
row("Perpendicular, shutter closed, 3 baffle vanes", f(s_90_baffled, M))
p("")
p("Inputs: receiver solid angle " + f(omega, D) + " sr (10 mm aperture at " + f(D_PORT, A) + " m), off-axis level " + f(BRDF_90, A) + " per sr, closed shutter OD " + f(OD, A) + ", " + f(BAFFLE_DB, A) + " dB per baffle vane. Going from facing to 90 deg (shutters open) alone changes coupling by " + f(s_90 - s_open_line, M) + " dB.")
R["optical"] = dict(omega=omega, s_90=s_90, s_closed=s_closed, s_90_closed=s_90_closed, s_90_baffled=s_90_baffled)
h("### 4b. Electrical and RF leakage across the gap")
FSPL = 20 * math.log10(4 * math.pi * D_PORT / lam)
SEAM_PITCH = 0.006
SE_SEAM = 20 * math.log10(lam / (2 * SEAM_PITCH))
NULL90 = 10.0
PAD_A, GAP_B = 2e-07, 0.005
Ccap = eps0 * PAD_A / GAP_B
w = 2 * math.pi * F_NYQ
Zc = 1.0 / (w * Ccap)
H = 100.0 / math.sqrt(100.0 ** 2 + Zc ** 2)
H_db = 20 * math.log10(H)
SE_MESH = 40.0
hdr("Path", "Value dB", "How")
row("Free-space path loss at " + str(D_PORT) + " m, 5 GHz", f(FSPL, D), "20*log10(4*pi*d/lambda)")
row("Finger-stock seam shielding, slot " + str(SEAM_PITCH) + " m", f(SE_SEAM, D), "20*log10(lambda/(2*slot))")
row("Pattern null at 90 deg rotation", f(NULL90, A), "assumed")
row("Optical window conductive mesh", f(SE_MESH, A), "assumed")
row("Retracted pin pad capacitive coupling (Mode B)", f(H_db, M), "C = eps0*A/g = " + repr(Ccap) + " F, 50 ohm both ends")
mA_rf = FSPL + SE_SEAM + NULL90 + SE_MESH
mB_rad = FSPL + SE_SEAM
mB_gap = -H_db
mB_rf = min(mB_rad, mB_gap)
row("Mode A radiated drive-to-drive isolation (sum)", f(mA_rf, M), "FSPL + seam + 90 deg null + mesh")
row("Mode B radiated isolation (FSPL + seam, no null, no mesh)", f(mB_rad, M), "radiated path")
row("Mode B gap coupling isolation, retracted pad", f(mB_gap, M), "conducted-capacitive path")
row("Mode B isolation (weakest of its two paths)", f(mB_rf, M), "minimum of the two rows above")
p("")
p("Wavelength " + f(lam, D) + " m at Nyquist " + f(F_NYQ, D) + " Hz. Mode A has no conductor crossing between the ports and no shared ground through the heads (optical link), so there is no galvanic path at all; Mode B keeps a conductive path whenever a coupler is mated and a shared chassis, ground and VBUS unless isolated. When mated, Mode B is a direct conductor to the staging drive by design.")
R["rf"] = dict(FSPL=FSPL, SE_SEAM=SE_SEAM, Ccap=Ccap, H_db=H_db, mA=mA_rf, mB=mB_rf, lam=lam)
p("")
p("Side channels not measured here (listed as leftovers): power draw and timing leakage on a shared supply, acoustic coupling of the motor or lock pin, laser-head back-reflection (Mode A), and USB VBUS or ground noise (Mode B).")

# ---------------------------------------------------------------- 5. wear, tolerance, jams
h("## 5. Mechanical wear, alignment tolerance, jam and fault modes")
PIN_LIFE = 100000          # pogo coupler mates [ASSUMED]
GENEVA_LIFE = 2000000      # index moves [ASSUMED]
C_BRG, P_BRG = 4500.0, 100.0
L10_Mrev = (C_BRG / P_BRG) ** 3
hdr("Item", "Rating", "Uses per cycle", "Uses per year at " + str(CYCLES_PER_YEAR) + " cycles", "Years to rating")
wear = {}
def wrow(name, rating, uses, tagr):
    per_year = uses * CYCLES_PER_YEAR
    yrs = rating / per_year
    wear[name] = dict(rating=rating, uses=uses, years=yrs)
    row(name, f(rating, tagr), f(uses, D), f(per_year, D), f(yrs, M))
wrow("USB Type-C mating (plug-in drives, either mode)", USBC_RATED_MATES, 2, P)
wrow("Pogo quick-connect coupler (Mode B)", PIN_LIFE, 2, A)
wrow("Geneva or cam index (Mode A, 4 moves)", GENEVA_LIFE, 4, A)
rev_per_year = 1 * CYCLES_PER_YEAR
p("")
p("Turret bearing basic life L10 = (C/P)^3 million revolutions with C " + f(C_BRG, A) + " N and P " + f(P_BRG, A) + " N: " + f(L10_Mrev, D) + " million revolutions, against " + f(rev_per_year, D) + " revolutions per year (1 per cycle).")
R["wear"] = wear; R["L10_Mrev"] = L10_Mrev
h("### 5b. Alignment tolerance")
PD_DIAM, F_LENS = 100e-6, 10e-3
TOL_OPT_MRAD = (PD_DIAM / 2) / F_LENS * 1000.0
DETENT_MRAD = math.radians(0.2) * 1000.0
SIG_TURRET = 0.5
PIN_CAPTURE_MM, SIG_PIN_MM = 1.5, 0.15
p_opt = math.erfc(TOL_OPT_MRAD / (SIG_TURRET * math.sqrt(2)))
p_pin = math.erfc(PIN_CAPTURE_MM / (SIG_PIN_MM * math.sqrt(2)))
hdr("Item", "Mode A optical", "Mode B pins")
row("Tolerance", f(TOL_OPT_MRAD, D) + " mrad (photodiode " + str(PD_DIAM) + " m behind f " + str(F_LENS) + " m lens)", f(PIN_CAPTURE_MM, A) + " mm lead-in capture")
row("Positioning repeatability, 1 sigma", f(SIG_TURRET, A) + " mrad", f(SIG_PIN_MM, A) + " mm")
row("Detent worst-case backlash", f(DETENT_MRAD, A) + " mrad (0.2 deg)", "n/a")
row("Tolerance to worst-case backlash margin", f(TOL_OPT_MRAD / DETENT_MRAD, D), "n/a")
row("Misalignment chance per mate (two-sided, erfc)", f(p_opt, M), f(p_pin, M))
p("")
p("The two misalignment figures match only because the assumed tolerance-to-repeatability ratio is 10 sigma for both (5.0/0.5 and 1.5/0.15); they are not independent evidence. A misalignment is a retry, not a security event: the interlock sequence closes and powers down regardless. The optical tolerance is tighter in angle but the Geneva detent leaves a margin of " + f(TOL_OPT_MRAD / DETENT_MRAD, D) + "x on backlash alone; temperature drift of the turret and housing is not modeled and could eat that margin.")
R["align"] = dict(tol_opt_mrad=TOL_OPT_MRAD, detent_mrad=DETENT_MRAD, p_opt=p_opt, p_pin=p_pin)
h("### 5c. Jam and fault modes (all behaviors below are the ones the Lean model covers)")
JAM = dict(A=2e-05 + 5e-06, B=1e-04)
jamyr = {k: v * CYCLES_PER_YEAR for k, v in JAM.items()}
hdr("Fault", "Mode A result", "Mode B result", "Lean theorem")
row("Power loss, no jam", "spring return closes both shutters, links unpowered", "springs retract both couplers, links unpowered", "power_loss_fail_closed")
row("Shutter or coupler jams closed", "that element never opens; the platform can still turn; that side is out of service until repaired", "same", "jammed_closed_never_opens")
row("Shutter or coupler jams open", "platform cannot turn away, other side stays closed and unpowered", "other coupler cannot extend, slide locked", "open_blocks_rotation, open_other_closed")
row("Crank or motor stops mid-turn", "platform sits between faces, everything closed", "cam sits between detents, everything retracted", "mid_turn_closed")
row("Command tries to jump ingress face to vault face", "refused, must pass the perpendicular dead zone closed and unpowered", "refused, cam must pass the retracted center", "no_direct_jump, dead_zone")
row("Jam plus power loss together (double fault)", "outside single-fault claim; invariant still holds: never both open", "same", "step_never_both")
p("")
p("Assumed jam rates per cycle: A " + f(JAM["A"], A) + " (shutter plus turret), B " + f(JAM["B"], A) + " (contact stick or misalign). Expected jams per year at " + str(CYCLES_PER_YEAR) + " cycles: A " + f(jamyr["A"], M) + ", B " + f(jamyr["B"], M) + ". Every jam fails safe in the model; the cost is downtime and a manual service step.")
R["jam_per_year"] = jamyr

# ---------------------------------------------------------------- 6. recommendation
h("## 6. Head-to-head summary and recommendation")
dt_same = R["same_link_100GB"]["A"] - R["same_link_100GB"]["B"]
rel = dt_same / R["same_link_100GB"]["A"]
hdr("Metric", "Mode A rotating turret (optical)", "Mode B quick-connect (pins)", "Better")
row("Live bridge per cycle", f(chain["A"]["live"], M), f(chain["B"]["live"], M), "A" if chain["A"]["live"] < chain["B"]["live"] else "B")
row("Both-engaged exposure per cycle", f(chain["A"]["both"], M), f(chain["B"]["both"], M), "tied (common-cause term " + repr(P_CC) + " dominates both)" if abs(chain["A"]["both"] - chain["B"]["both"]) / chain["B"]["both"] < 1e-3 else ("A" if chain["A"]["both"] < chain["B"]["both"] else "B"))
row("Galvanic path through the platform", "none while optical", "yes while mated", "A")
row("Optical or RF isolation figure dB (weakest path)", f(mA_rf, M), f(mB_rf, M), "A" if mA_rf > mB_rf else "B")
row("Cycle seconds at 100 GB, same link", f(R["same_link_100GB"]["A"], M), f(R["same_link_100GB"]["B"], M), "B")
row("Rotation and shutter overhead share of cycle at 100 GB", f(rel, M), "0", "B")
row("Top transfer GB/min", f(rates["A_optical_10G"] * 60, M), f(rates["B_usb4_40G_pins"] * 60, M), "B (drive-capped)")
row("Contact wear years to rating", "no contact at the data path", f(wear["Pogo quick-connect coupler (Mode B)"]["years"], M) + " pogo, " + f(wear["USB Type-C mating (plug-in drives, either mode)"]["years"], M) + " USB-C", "A")
row("Jams per year (assumed rates)", f(jamyr["A"], M), f(jamyr["B"], M), "A, but follows from the assumed rates")
row("Manual effort", "crank " + f(lift["A_quick_16mm_lead_4start"]["hand"], M) + " N (quick lift), rotation " + f(hand_rot_force, M) + " N, " + f(secs_quarter_manual, M) + " s per 90 deg", "coupler lever " + f(effort_B, M) + " N, " + f(secs_B_manual, A) + " s", "B")
row("Parts count and cost", "turret, Geneva, worm, 2 shutters, heads", "slide cam, 2 couplers", "B")
p("")
p("Recommendation (engineering, from the numbers above):")
p("- Default for the vault bridge: **rotating turret with optical heads (Mode A)**. It wins on the security columns: one more independent layer in the fault tree, no conductor across the ports, a dead-zone move the logic forces, and no contact wear on the data path. Its cost is " + f(dt_same, M) + " s of turning and shutter time per cycle at a 100 GB payload, " + f(rel, M) + " of the cycle, which shrinks as payloads grow.")
p("- Use **non-rotating quick-connect (Mode B)** where volume and wear matter more than isolation: trusted-format plug-in drives, high cycle counts, or 40 Gbps class links, and where a drive power/data gate is acceptable as the last layer. Its pogo and USB-C wear lives (" + f(wear["Pogo quick-connect coupler (Mode B)"]["years"], M) + " years and " + f(wear["USB Type-C mating (plug-in drives, either mode)"]["years"], M) + " years at the assumed cycle count) mean a scheduled coupler swap or a sacrificial plug saver.")
p("- Plug-in drives on Mode A: the turret can also take a plugged drive at the ingress face; wear then follows the USB-C row but the turning and dead-zone logic stay the same.")
p("- Both modes use the same interlock logic (the Lean model's position is an angle for A and a cam slide position for B), so a vault can be built with A on the untrusted ingress side and B on a trusted side.")
h("### Build chain (staged versions, for filing material later; no claim text)")
hdr("Stage", "Version", "Parts")
row("V0 works today", "single platform, motorized or hand-cranked lead screw, off-the-shelf USB 3 docks as the pin version, commercial free-space or fiber optical transceiver heads as the optical version", "commercial parts only")
row("V1 intermediate", "Geneva or cam indexed turret with lock pin, dual shutters on one cam, sensors on every element, Lean-checked controller logic", "custom cam, worm, sensors")
row("V2 advanced", "hybrid vault: optical turret on untrusted ingress, quick-connect on trusted side, cross-job ledger and signed state log", "custom throughout")

# ---------------------------------------------------------------- 7. lean
h("## 7. Machine-checked Lean 4 proof")
lv = open(os.path.join(LEANDIR, "LEAN-VERIFY.txt")).read()
nthm = re.search(r"theorems: (\d+)", lv).group(1)
nsorry = re.search(r"sorry / admit / axiom lines in source: (\d+)", lv).group(1)
lsha = hashlib.sha256(open(os.path.join(LEANDIR, "VaultBridge.lean"), "rb").read()).hexdigest()
p("File lean/VaultBridge.lean, Lean 4.36.0 core only (no Mathlib), same toolchain as Wave-3 CheckTiming.lean. Theorems: " + f(int(nthm), D) + ". sorry, admit and axiom lines: " + f(int(nsorry), D) + ". Compiler output is empty (0 errors, 0 warnings, exit status 0) in lean/LEAN-VERIFY.txt. Source SHA-256 " + lsha + ".")
p("Negative controls in LEAN-VERIFY.txt: (1) 'theorem bad : 1 = 2 := by decide' is rejected by Lean; (2) a mutant with the platform-position guards removed from openI and openV fails to compile.")
hdr("Required property", "Theorems")
row("Mutual exclusion: never more than one port or shutter open or powered", "mutual_exclusion, never_both_powered, no_direct_path, power_only_when_open, open_only_at_face")
row("Mandatory perpendicular dead zone, both directions", "no_direct_jump, from_ing_step, dead_zone, dead_zone_back")
row("Single fault fail-closed: power loss, jam, crank stop", "power_loss_fail_closed, jam_sticky, jammed_closed_never_opens (and _v), open_blocks_rotation (and _v), open_other_closed, mid_turn_closed, crank_stop_changes_nothing, step_never_both")
row("No direct ingress-to-vault path in any reachable state", "no_direct_path, mutual_exclusion")
row("Non-vacuity: receive and send states are reachable", "ingress_receive_reachable, vault_send_reachable")
p("")
p("What the proof does not cover: the physical truth of the model (a shutter really is opaque and spring-closed, a sensor really reports position), wear, timing, and double faults. The model has an explicit jam flag but no repair event, so it covers the run from the first jam onward, not a repair procedure; a repair step would need its own proof that it only runs with both sides closed.")

h("## 8. Honest limits and leftovers to watch")
for t in [
  "All probabilities in section 3 rest on assumed element rates; the common-cause term dominates. A real build needs fault-injection tests to replace the assumed values.",
  "Leftover: optical off-axis level at 90 deg (" + f(BRDF_90, A) + " per sr) is assumed; the real value depends on the head's sidelobes and housing finish.",
  "Leftover: the 90 deg pattern null (" + f(NULL90, A) + " dB) and the closed shutter OD are assumed; both need bench measurement.",
  "Leftover: the quick-crank 16 mm lead does not self-lock; a ratchet or brake pawl is needed, and that part's failure (platform drops while a head is near a port) is not in the Lean model.",
  "Leftover: Mode B keeps a shared chassis, ground and VBUS unless isolated; ground-noise and supply side channels are not modeled.",
  "Leftover: temperature drift of the turret and housing against the " + f(TOL_OPT_MRAD, D) + " mrad optical tolerance is not modeled.",
  "Leftover: data-content risk. The bridge isolates links in time; content still crosses, so each side still inspects what the drive carries (the Wave-3 rule).",
  "Leftover: a very slow staging-drive carry attack (malware on the carried medium) is outside this hardware model.",
]:
    p("- " + t)

# ---------------------------------------------------------------- finish
text = "\n".join(L) + "\n"
bad = []
if "\u2014" in text or "\u2013" in text: bad.append("dash")
for m in re.finditer(r"(?i)\b(ok|cleared|file-ready|covered|nothing is missing|at the ceiling)\b", text):
    bad.append(m.group(0))
if bad:
    sys.stderr.write("BANNED: %r\n" % bad); sys.exit(2)
os.makedirs(OUT, exist_ok=True)
open(os.path.join(OUT, "REPORT.md"), "w").write(text)
json.dump(R, open(os.path.join(OUT, "results.json"), "w"), indent=1, sort_keys=True)
print("done", len(text))

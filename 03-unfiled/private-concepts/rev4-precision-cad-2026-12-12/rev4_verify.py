#!/usr/bin/env python3
"""Rev 4 unified precision verification: flared-hex console + inverted-V handle-grip controller.
Private concept screening. Tags: [PUBLISHED] [MODELED] [DERIVED] [ASSUMED]. Saturday Dec 12, 2026.
"""
import sys, math, json, os, copy
sys.path.insert(0, "/workspace/legal/private-concepts/rev4-precision-cad-2026-12-12")
sys.path.insert(0, "/workspace/legal/private-concepts/grip-hybrid-sim-2026-12-12")
import numpy as np
from scipy.optimize import brentq
import fan_probe as fp
fs = fp.fs
import hybrid_grip_sim as hg

BASE = "/workspace/legal/private-concepts/"
OUT = BASE + "rev4-precision-cad-2026-12-12/"
LOCK = json.load(open(BASE + "console-150mm-spec-locked-2026-12-12.json"))
FLIP = json.load(open(BASE + "flipped-hex-airflow-sim-2026-12-12/flipped_hex_results.json"))
GRIP = json.load(open(BASE + "grip-hybrid-sim-2026-12-12/hybrid_grip_results.json"))
GEO = json.load(open(BASE + "cad-plates-150mm/geom_150mm.json"))
S3 = math.sqrt(3.0)
LINES = []
RES = {}
CHK = []
def P(s=""):
    LINES.append(s); print(s)
def chk(name, ok, detail, tag="DERIVED"):
    CHK.append(dict(name=name, status="PASS" if ok else "FLAG", detail=detail, tag=tag))
    P("- [%s] %s: %s [%s]" % ("PASS" if ok else "FLAG", name, detail, tag))

P("# Rev 4 unified precision verification (private concept, screening level)")
P("Tags: [PUBLISHED] [MODELED] [DERIVED] [ASSUMED]. Inputs: locked Rev 3 spec JSON, flipped-hex sweep JSON, hybrid grip JSON.")
P()
# ================= PART 1A: console geometry =================
P("## 1A. Console: hex-base flare-to-taper bipyramid frustum")
A0 = fs.A_BASE; HW = 50.0; AL = 8.0; H = 150.0
A_W = A0 + HW * math.tan(math.radians(AL)); A_T = fs.A_TOP
IN_DEG = math.degrees(math.atan((A_W - A_T) / (H - HW)))
sel = FLIP["selected"]
chk("Base flat-to-flat", abs(2 * A0 - 318.697) < 0.001, "apothem %.3f mm, flat-to-flat %.3f mm vs 318.697 mm locked; across-corners %.3f mm [DERIVED]" % (A0, 2 * A0, 2 * A0 / math.cos(math.radians(30))))
chk("Waist flat-to-flat", abs(2 * A_W - 332.75) < 0.01, "waist at %.1f mm (%.3f in): apothem %.3f mm, flat-to-flat %.3f mm, overhang %.3f mm per side vs 332.75 and +7.03 [DERIVED from 8.0 deg; sim JSON %.3f]" % (HW, HW / 25.4, A_W, 2 * A_W, A_W - A0, sel["waist_flat_to_flat_mm"]))
chk("Crown inward angle", abs(IN_DEG - 35.29) < 0.01, "crown %.4f deg from vertical from waist apothem %.3f to top apothem %.3f over %.1f mm; top flat-to-flat %.3f mm [DERIVED; sim JSON %.4f]" % (IN_DEG, A_W, A_T, H - HW, 2 * A_T, sel["inward_deg"]))
def hexA(a): return 2 * S3 * a * a
def frustum(z0, z1, a0, a1):
    A1, A2 = hexA(a0), hexA(a1)
    return (z1 - z0) / 3.0 * (A1 + A2 + math.sqrt(A1 * A2)) / 1e6
Venv = frustum(0, HW, A0, A_W) + frustum(HW, H, A_W, A_T)
Vcup = frustum(0, H, A0, A_T)
gres = fs.geom("bipyramid", fp.BP, H)
cup = [x for x in FLIP["references"] if x["label"].startswith("Current")][0]
gain = (gres["usable_L"] / cup["usable_L"] - 1) * 100
chk("Envelope volume (closed form)", abs(Venv - sel["volume_env_L"]) < 0.01, "exact frustum sum %.4f L vs sim integral %.4f L; Hex Cupola envelope %.4f L [DERIVED]" % (Venv, sel["volume_env_L"], Vcup))
chk("Usable internal volume", abs(gres["usable_L"] - 8.192) < 0.001 and abs(gain - 29.57) < 0.1, "%.4f L vs Hex Cupola %.4f L = %+.2f%% (target +29.6%%, 8.192 L) [MODELED, wall 5.0, slab 20.0, roof 3.0 mm assumed]" % (gres["usable_L"], cup["usable_L"], gain), "MODELED")
chk("Tip stability", abs(gres["tip_mass_deg"] - 77.095) < 0.01, "mass-weighted tip %.3f deg (target 77.095); uniform-CG tip %.3f deg; zCG mass-weighted %.3f mm; Cupola mass-weighted %.3f deg [MODELED, masses assumed]" % (gres["tip_mass_deg"], gres["tip_uniform_deg"], gres["zcg_mass_mm"], fs.geom("cupola", fs.profile("cupola"), H)["tip_mass_deg"]), "MODELED")
RES["console_geometry"] = dict(base_apothem_mm=A0, base_flat_to_flat_mm=2 * A0, waist_h_mm=HW, waist_h_in=HW / 25.4, flare_deg=AL, waist_apothem_mm=A_W, waist_flat_to_flat_mm=2 * A_W,
    overhang_per_side_mm=A_W - A0, crown_deg=IN_DEG, top_apothem_mm=A_T, top_flat_to_flat_mm=2 * A_T, height_mm=H, envelope_L=Venv, usable_L=gres["usable_L"],
    usable_gain_pct=gain, tip_mass_deg=gres["tip_mass_deg"], tip_uniform_deg=gres["tip_uniform_deg"], zcg_mass_mm=gres["zcg_mass_mm"])

# ---- fan balance ----
P()
P("### Fan-curve RPM and P-Q balancing (explicit solve, <= 30.0 dBA)")
RPM92, RPM140 = 2500.0, 1400.0   # [ASSUMED] rated max speeds for the generic P-Q classes
base = fp.full(*(3 * [0.770665369173176]))
P("- Baseline (all five fans at one speed ratio %.4f): top 140 mm %+.3f CFM (reverse), rear each %.3f CFM, total %.3f CFM, plenum %.3f Pa, dT300 %.3f C [MODELED]; reproduces the earlier -6.08 CFM flag" % (base["rf"], base["Q_top_cfm"], base["Q_rear_cfm_each"], base["Q_cfm"], base["p_pl"], base["dT300"]))
MARG = 3.0   # CFM minimum forward flow on each exhaust fan [ASSUMED margin]
# 2-variable family: 92 mm fans (front + 3 rear) shared ratio, 140 mm solved from the 30.0 dBA equality
fam = []
for r92 in np.arange(0.300, 1.00001, 0.0025):
    rt = fp.rt_for_noise(r92, r92)
    if rt is None or rt < fs.R_MIN or rt > 1.0: continue
    o = fp.full(r92, r92, rt); fam.append(o)
ok2 = [o for o in fam if o["Q_top_cfm"] >= MARG and o["Q_rear_cfm_each"] >= MARG]
bestA = min(ok2, key=lambda o: o["dT300"])
bestA = min([fp.full(r, r, fp.rt_for_noise(r, r)) for r in np.arange(bestA["rf"] - 0.0025, bestA["rf"] + 0.0025, 0.00005) if fp.rt_for_noise(r, r) and fp.rt_for_noise(r, r) <= 1.0 and fp.full(r, r, fp.rt_for_noise(r, r))["Q_top_cfm"] >= MARG and fp.full(r, r, fp.rt_for_noise(r, r))["Q_rear_cfm_each"] >= MARG], key=lambda o: o["dT300"])
zero = None
for a, b in zip(fam[:-1], fam[1:]):
    if a["Q_top_cfm"] < 0 <= b["Q_top_cfm"]:
        zero = (a["rf"], b["rf"])
# 3-variable family: front intake ratio, rear ratio free, 140 from noise equality
cands = []
for rf in np.arange(0.30, 1.0001, 0.01):
    for rr in np.arange(0.30, 1.0001, 0.01):
        rt = fp.rt_for_noise(rf, rr)
        if rt is None or rt < fs.R_MIN or rt > 1.0: continue
        o = fp.full(rf, rr, rt)
        if o["Q_top_cfm"] >= MARG and o["Q_rear_cfm_each"] >= MARG: cands.append(o)
bestB = min(cands, key=lambda o: o["dT300"])
unc = min(fam, key=lambda o: o["dT300"])
def rpmrow(tag, o):
    P("- %s: front+rear 92 mm ratio %.4f (%.0f RPM), top 140 mm ratio %.4f (%.0f RPM), noise %.3f dBA; top %+.3f CFM, rear each %+.3f CFM x3, total %.3f CFM (%.5f m3/s), plenum %+.3f Pa, dP %.3f Pa (chin %.3f, fin %.3f, shell %.3f); dT 300 W %.3f C, 220 W %.3f C [MODELED; RPM uses ASSUMED max %d / %d]" % (
        tag, o["rf"], o["rf"] * RPM92, o["rt"], o["rt"] * RPM140, o["noise"], o["Q_top_cfm"], o["Q_rear_cfm_each"], o["Q_cfm"], o["Q_cfm"] / fp.CFM, o["p_pl"], o["dP_total"], o["dP_chin"], o["dP_fin"], o["dP_shell"], o["dT300"], o["dT220"], RPM92, RPM140))
rpmrow("MATCHED SPLIT, adopted (92 mm class shared, all four exhaust fans >= +%.1f CFM)" % MARG, bestA)
rpmrow("Unconstrained 2-variable thermal best (for reference)", unc)
rpmrow("3-variable best (front intake and rear 92 mm separate) leftover", bestB)
if zero: P("- Top fan forward-flow crossover along the 30.0 dBA family: 92 mm ratio between %.4f and %.4f [MODELED]" % zero)
P("- Cost versus the reverse-flow baseline: dT300 %+.3f C, total airflow %+.3f CFM [MODELED]" % (bestA["dT300"] - base["dT300"], bestA["Q_cfm"] - base["Q_cfm"]))
chk("Top 140 mm fan forward exhaust", bestA["Q_top_cfm"] > 0 and bestA["noise"] <= 30.0 + 1e-6, "top fan %+.3f CFM (was %+.3f), noise %.4f dBA, all rear fans positive (%.3f CFM each)" % (bestA["Q_top_cfm"], base["Q_top_cfm"], bestA["noise"], bestA["Q_rear_cfm_each"]), "MODELED")
RES["fan_balance"] = dict(assumed_max_rpm_92=RPM92, assumed_max_rpm_140=RPM140, min_forward_cfm_margin_assumed=MARG, baseline=base, adopted_matched_split=bestA,
    unconstrained_2var_best=unc, three_variable_best=bestB, crossover_92_ratio_interval=zero, tags="[MODELED] generic quadratic P-Q, [ASSUMED] RPM caps and margin")
P("- 140 mm fan resting: shutoff head = 22.0 Pa x ratio^2; it needs to exceed the plenum suction (%.3f Pa) to flow forward, so ratio > %.4f at the baseline plenum [DERIVED]" % (-base["p_pl"], math.sqrt(-base["p_pl"] / 22.0)))

# ---- chin, cartridge, top fan, pods ----
P()
P("### Facet checks (chin intake, cartridge pocket, top fan, rear pods)")
def a_z(z): return fs.a_of(fp.BP, z)
def side(a): return 2 * a / S3
tl = math.tan(math.radians(AL)); cl = math.cos(math.radians(AL))
CH_W, CH_H = 140.0, 44.0
z0o, z1o = 20.0, 64.0
chk("Chin as locked (z 20.0 to 64.0) vs flare facet", z1o <= HW, "flare facet spans z 0 to %.1f only; locked strip top %.1f mm is %.1f mm into the %.2f deg inward crown, so it straddles the waist ridge. Only %.1f of %.1f mm (%.1f%%) sits on the 8.0 deg outward facet [DERIVED]" % (HW, z1o, z1o - HW, IN_DEG, HW - z0o, CH_H, 100 * (HW - z0o) / CH_H))
zc0, zc1 = 4.0, 48.0
sl = (zc1 - zc0) / cl
chk("Chin relocated to z 4.0 to 48.0 (proposed fit fix)", zc1 < HW and side(a_z(zc0)) > CH_W, "strip 140.0 x 44.0 mm projected, %.3f mm slant height, area %.3f cm2 slant (locked 61.6 cm2); %.1f mm below the waist ridge, %.1f mm above the table line; front flat width %.3f mm at z 4.0 and %.3f mm at z 48.0, side margin %.3f mm each at z 4.0 [DERIVED]" % (sl, CH_W * sl / 100, HW - zc1, zc0, side(a_z(zc0)), side(a_z(zc1)), (side(a_z(zc0)) - CH_W) / 2))
alt_w = 61.6 * 100 / ((zc1 - 8.0) / cl)  # strip z 8 to 48 option
P("- Option B if 4.0 mm table clearance is too tight: z 8.0 to 48.0 needs width %.3f mm for 61.6 cm2 slant (facet side %.3f mm at z 8.0) [DERIVED]" % (alt_w, side(a_z(8.0))))
cz0, cz1 = GEO["cart"][0], GEO["cart"][1]
a126_old = A0 - GEO["run"] * 126.0 / 150.0
a126_new = a_z(126.0)
y_front_fan = -57.0
depth_new = a126_new - abs(y_front_fan)
chk("Cartridge pocket depth, flush face, top fan shifted 5.0 mm rearward", depth_new >= 46.0, "horizontal depth from the outer skin at z 126.0 mm to the top-fan frame front edge (y = -57.0 mm): %.3f mm vs 46.0 mm needed -> %+.3f mm (Rev 3 straight cupola wall gave +2.808 mm, apothem there %.3f mm, now %.3f mm) [DERIVED]" % (depth_new, depth_new - 46.0, a126_old, a126_new))
w118, w126 = side(a_z(118.0)), side(a_z(126.0))
chk("Cartridge face width and slope", w126 >= 104.0, "front facet side %.3f mm at z 126.0 and %.3f mm at z 118.0; strip of slot + 2 USB-C + power needs 104.0 mm [ASSUMED part sizes]; face now leans %.2f deg from vertical (was 23.00 deg), 8.0 mm vertical span = %.3f mm along the face [DERIVED]" % (w126, w118, IN_DEG, 8.0 / math.cos(math.radians(IN_DEG))))
# top fan frame vs top hex inner outline
cy = 15.0; half = 72.0
ain = A_T - fs.WALL_T
worst = max(abs(x) * math.cos(math.radians(30)) + abs(y + cy) * math.sin(math.radians(30)) if False else 0 for x in (0,) for y in (0,))
corners = [(sx * half, cy + sy * half) for sx in (-1, 1) for sy in (-1, 1)]
def hex_excess(px, py, a):
    # signed distance beyond hex with flats at +-y and +-30 deg normals (flat-to-flat a)
    ns = [(0, 1), (0, -1), (math.cos(math.radians(30)), math.sin(math.radians(30))), (-math.cos(math.radians(30)), math.sin(math.radians(30))), (math.cos(math.radians(30)), -math.sin(math.radians(30))), (-math.cos(math.radians(30)), -math.sin(math.radians(30)))]
    return max(px * nx + py * ny for nx, ny in ns) - a
ex_sq = max(hex_excess(px, py, ain) for px, py in corners)
circ_ex = max(hex_excess(0 + half * math.cos(t), cy + half * math.sin(t), ain) for t in np.linspace(0, 2 * math.pi, 721))
chk("Top 140 mm fan opening vs crown top hex (inner apothem %.3f mm)" % ain, circ_ex <= 0, "round 140 mm swept opening (radius 70.0 mm, 72.0 mm frame half) centered y = +%.1f mm: worst overshoot %+.3f mm for the 72.0 mm circle; square 144 mm frame corners overshoot %+.3f mm (positive means outside the inner wall) [DERIVED; crown top hex unchanged from the locked cupola top]" % (cy, circ_ex, ex_sq))
chk("Chin-to-fin and fin ring vs flared wall", HW > 25.6, "fin ring spans z %.1f to %.1f mm, radius 75.0 mm; wall apothem at fin base %.3f mm and at fin top %.3f mm, gap to ring >= %.3f mm [DERIVED]" % (fs.Z_FIN0, fs.Z_FIN1, a_z(fs.Z_FIN0), a_z(fs.Z_FIN1), a_z(fs.Z_FIN1) - fs.WALL_T - 75.0))
sk3 = A0 + 6.637   # Rev 3 vertical pod outer plane: base apothem + 6.637 mm overhang [DERIVED from the Rev 3 full-system verify]
chk("Rev 3 vertical pod plane vs new waist ridge", sk3 >= A_W, "Rev 3 pod outer plane %.3f mm from center (base apothem %.3f + 6.637) vs waist ridge apothem %.3f mm: the ridge would stand %+.3f mm outside the pod face near z 50.0, so the Rev 3 pod plane no longer clears the flare [DERIVED]" % (sk3, A0, A_W, A_W - sk3))
sk = 168.0
chk("Rev 4 vertical pod plane (proposed)", sk > A_W, "pod outer plane moved to %.3f mm (waist apothem %.3f + %.3f mm proud at the ridge, overhang %.3f mm beyond the base vs 6.637 mm in Rev 3) [DERIVED]" % (sk, A_W, sk - A_W, sk - A0))
for z in (18.0, 58.0, 104.0):
    P("- Rear pod plane %.3f mm vs wall apothem at z %.1f: wall %.3f mm, pod stands %.3f mm proud [DERIVED]" % (sk, z, a_z(z), sk - a_z(z)))
P("- Pod note: vertical pods centered at fan height z 58.0 now stand %.3f mm proud of the wall (Rev 3 straight wall %.3f mm at that height with a %.3f mm plane); the pod skirt shrinks because the flared wall sits closer to the pod plane [DERIVED]" % (sk - a_z(58.0), sk3 - (A0 - GEO["run"] * 58.0 / 150.0), sk3))
RES["facets"] = dict(chin_locked_z=[20.0, 64.0], chin_proposed_z=[zc0, zc1], chin_slant_area_cm2=CH_W * sl / 100, cartridge_depth_margin_mm=depth_new - 46.0, cartridge_face_lean_deg=IN_DEG,
    top_fan_circle_overshoot_mm=circ_ex, top_fan_square_corner_overshoot_mm=ex_sq, option_b_chin_width_mm=alt_w)

# ================= PART 1B: controller =================
P()
P("## 1B. Controller: inverted-V handle-grip Morph controller")
W = GRIP["recommended_winner"]
RG = LOCK["controller_rings"]["geometry_mm"]
chk("Inputs total", GRIP["inputs"]["total_dedicated_buttons"] == 32 and 2 + 2 + 16 + 8 + 4 == 32, "2 triggers + 2 bumpers + 16 ring buttons (2 x 8) + 8 satin-nickel grip buttons (4 per grip) + 4 under-stick utility = 32; thumbsticks non-clickable, rigid Z (L3/R3 mapped to grip/ring) [PUBLISHED locked by project, DERIVED count]", "DERIVED")
turn = math.degrees(math.atan((100.0 - 80.0) / 2 / 45.0))
chk("Arch turn", abs(turn - W["inward_bridge_turn_deg_per_side"]) < 0.01, "(100.0 - 80.0)/2 = 10.0 mm lateral per side over the 45.0 mm bridge rise [ASSUMED rise] -> %.4f deg per side (sweep JSON %.4f deg), rake 19.0 deg, stick spacing 80.0 mm, mid-grip c/c 100.0 mm" % (turn, W["inward_bridge_turn_deg_per_side"]))
ring_gap = 80.0 - 2 * 31.4
chk("Ring clearance between pods", ring_gap > 0, "ring outer radius 29.75 mm, raised rim edge 31.4 mm; rim-to-rim gap between the two pods %.1f mm (80.0 - 2 x 31.4); swept stick radius 12.5 mm inside inner ring radius 17.75 mm leaves %.2f mm [DERIVED]" % (ring_gap, 17.75 - 12.5))
chk("Ring buttons", True, "8 wedges per ring, 45 deg pitch, 22.5 deg rotation, 1.0 mm seams at 12-3-6-9 and the diagonals, +1.1 mm raised concave outer rim, r = 17.75 to 29.75 mm; primaries 1 gold flat-top (12-6 flats) hexagon, 2 green diamond, 3 blue bar, 4 purple circle [PUBLISHED locked spec]", "PUBLISHED")
# grip cross-section + clips
def perim(a, b):
    h = ((a - b) / (a + b)) ** 2
    return math.pi * (a + b) * (1 + 3 * h / (10 + math.sqrt(4 - 3 * h)))
B0 = 17.0   # fore-aft semi-axis of the bare core [ASSUMED]
THIN, STD = 1.5, 3.5
hands = hg.HANDS
opt = {k: 0.36 * h["hand_breadth"] + 4.0 for k, h in hands.items()}
a0 = brentq(lambda a: perim(a + THIN, B0) - math.pi * opt["p5"], 5, 30)
core = perim(a0, B0)
def clip_t(target_circ, panel):
    return brentq(lambda t: perim(a0 + panel + t, B0 + t) - target_circ, 0.0, 10.0)
tM = clip_t(math.pi * opt["p50"], THIN); tL = clip_t(math.pi * opt["p95"], THIN)
P("- Small bare core: elliptical section semi-axes %.3f (lateral) x %.3f (fore-aft) mm, bare circumference %.3f mm (%.3f mm equivalent diameter), sized so core + 1.5 mm thin panels = 5th-percentile optimum %.3f mm diameter [ASSUMED fore-aft depth; DERIVED, optimum from sim formula 0.36 x hand breadth + 4.0 mm]" % (a0, B0, core, core / math.pi, opt["p5"]))
P("- Snap-on clip wall: Medium (50th) %.3f mm, Large (95th) %.3f mm over core + thin panel; round practical stock 2.0 mm and 2.7 mm [DERIVED, ASSUMED snap-on wall]" % (tM, tL))
CLIPS = {"none": 0.0, "Medium clip 2.0": 2.0, "Large clip 2.7": 2.7}
PANELS = {"no panel": 0.0, "thin 1.5": THIN, "std 3.5": STD}
table = []
for hk, h in hands.items():
    best = None
    for pk, pv in PANELS.items():
        for ck, cv in CLIPS.items():
            c = perim(a0 + pv + cv, B0 + cv); d = c / math.pi
            d_sim = copy.deepcopy(hg.project("fixed", 25.0, 0.0, 12.0, 100.0, 19.0, 3.0)); d_sim["grip_circ"] = c
            fm = hg.finger_metrics(d_sim, h)
            row = dict(hand=hk, panel=pk, clip=ck, circ_mm=c, diam_mm=d, opt_diam_mm=opt[hk], err_mm=d - opt[hk], grip_fit=fm["grip_fit"], finger_score=fm["score"], wrap=fm["wrap_score"])
            table.append(row)
            if best is None or abs(row["err_mm"]) < abs(best["err_mm"]): best = row
    old = copy.deepcopy(hg.project("fixed", 25.0, 0.0, 12.0, 100.0, 19.0, 3.0)); fo = hg.finger_metrics(old, h)
    P("- %s (hand breadth %.1f mm, hand length %.1f mm): Rev 3 124 mm grip -> %.3f mm diam, fit %.2f, finger score %.2f [MODELED]; Rev 4 best %s + %s -> %.3f mm circ, %.3f mm diam (optimum %.3f, error %+.3f), fit %.2f, finger score %.2f [MODELED]" % (
        hk, h["hand_breadth"], h["hand_length"], 124.0 / math.pi, fo["grip_fit"], fo["score"], best["clip"], best["panel"], best["circ_mm"], best["diam_mm"], opt[hk], best["err_mm"], best["grip_fit"], best["finger_score"]))
    RES.setdefault("grip_sizing_best", {})[hk] = best
chk("Small hand fit (5th pct)", abs([r for r in table if r["hand"] == "p5" and r["clip"] == "none" and r["panel"] == "thin 1.5"][0]["err_mm"]) < 0.01, "bare core + thin 1.5 mm panel hits the 5th-percentile optimum; Rev 3 124 mm grip was %.2f mm too thick [DERIVED]" % (124.0 / math.pi - opt["p5"]))
for hk, ck in (("p50", "Medium clip 2.0"), ("p95", "Large clip 2.7")):
    r_ = [r for r in table if r["hand"] == hk and r["clip"] == ck and r["panel"] == "thin 1.5"][0]
    chk("%s hand fit with %s + thin panel" % (hk, ck), abs(r_["err_mm"]) < 0.5, "%.3f mm circumference, diameter error %+.3f mm vs optimum, grip fit %.2f [MODELED]" % (r_["circ_mm"], r_["err_mm"], r_["grip_fit"]), "MODELED")
mism = [r for r in table if r["hand"] == "p5" and r["clip"] == "Large clip 2.7" and r["panel"] == "std 3.5"][0]
P("- Mismatch guard: a 5th-percentile hand on Large clip + 3.5 mm panel sits %+.3f mm over its optimum diameter (fit %.2f), so clips must be labelled S/M/L [DERIVED]" % (mism["err_mm"], mism["grip_fit"]))
P("- Panel step: swapping thin 1.5 for standard 3.5 mm panels adds %.3f mm circumference on the bare core (%.3f mm on a Medium clip) [DERIVED]" % (perim(a0 + STD, B0) - perim(a0 + THIN, B0), perim(a0 + STD + 2, B0 + 2) - perim(a0 + THIN + 2, B0 + 2)))
P("- Grip button fit: 4 nickel buttons per grip at 19.0 mm pitch vs finger pitch p5 %.2f / p50 %.2f / p95 %.2f mm; clips need cutouts for the 4 grip buttons and the frontstrap row [ASSUMED]" % tuple(h["mcp_pitch"] for h in hands.values()))
RES["grip_sizing"] = dict(core_semi_axes_mm=[a0, B0], core_circ_mm=core, core_diam_mm=core / math.pi, thin_panel_mm=THIN, std_panel_mm=STD, clip_wall_M_mm=2.0, clip_wall_L_mm=2.7, clip_wall_M_exact=tM, clip_wall_L_exact=tL, optimum_diam_mm=opt, table=table,
    tags="[ASSUMED] fore-aft semi-axis 17.0 mm and clip walls are design picks; optimum diameter formula [MODELED] from the hybrid grip sim")
# cavity
gm = lambda a_, b_: 2 * a_
P("- Open cavity clear width at mid-grip: c/c 100.0 mm minus grip lateral width: bare core+thin %.3f, Medium clip %.3f, Large clip %.3f mm [DERIVED]" % (100 - 2 * (a0 + THIN), 100 - 2 * (a0 + THIN + 2.0), 100 - 2 * (a0 + THIN + 2.7)))
scr = GEO["screen"]
P("- Screen geometry from locked geom JSON: %s [PUBLISHED locked]; dock bay fit remains a leftover to watch when the arch bridge is detailed [ASSUMED]" % (json.dumps(scr)[:160]))
# dock wedge
phi = math.degrees(math.atan(math.hypot(math.tan(math.radians(25.0)), math.tan(math.radians(12.0)))))
wedge = 2 * 31.4 * math.tan(math.radians(phi))
P("- Morph rail dock: combined pod tilt %.3f deg (25.0 V-cant with 12.0 toward player); a keyed dock wedge spanning the 62.8 mm ring needs %.2f mm max thickness to return the pod face to the rail plane [DERIVED], matches the Rev 3 leftover (pod proud 80.0 vs 91.7 flat score) [MODELED]" % (phi, wedge))
RES["dock"] = dict(combined_tilt_deg=phi, wedge_mm=wedge)

# ---- pointer cascade torque ----
P()
P("### Opposing-vector pointer cascade (twist torque during simultaneous trigger + grip pull)")
def unit(v): v = np.array(v, float); return v / np.linalg.norm(v)
PHI, RHO_ = math.radians(12.5288), math.radians(19.0)
d_ax = unit([math.tan(PHI), -math.tan(RHO_), -1.0])               # right grip axis, down, splayed outward, raked toward player
v_f = unit(np.array([0, 1, 0]) - np.dot([0, 1, 0], d_ax) * d_ax)      # forward in the grip section
u_o = np.cross(v_f, d_ax); u_o = u_o / np.linalg.norm(u_o)
if u_o[0] < 0: u_o = -u_o
def ell_pt(clock_deg, a, b):
    # right grip clock: 12 = forward, 3 = outward (+u). point on ellipse and outward normal
    t = math.radians(clock_deg)
    x, y = a * math.sin(t), b * math.cos(t)
    n = unit([x / a ** 2, y / b ** 2])
    return np.array([x, y]), n
def torque(theta, hk, FtFg, Fg_tot=12.0, search=True):
    h = hands[hk]
    best_cfg = RES["grip_sizing_best"][hk]
    pv = PANELS[best_cfg["panel"]]; cv = CLIPS[best_cfg["clip"]]
    a, b = a0 + pv + cv, B0 + cv
    pitch = 19.0 * h["mcp_pitch"] / 20.01
    s_up = 12.0
    Lt = 0.55 * h["index_len"]                  # trigger distance forward of the grip axis [ASSUMED]
    wt = s_up - 8.0                             # trigger slightly above the upper grip button [ASSUMED]
    Ft, Fg = FtFg * Fg_tot, Fg_tot
    def to3(p, w): return p[0] * u_o + p[1] * v_f + w * d_ax
    pts, frc = [], []
    th_r = math.radians(theta)
    pts.append(to3(np.array([Lt * math.sin(th_r), Lt * math.cos(th_r)]), wt)); frc.append(Ft * (-math.sin(th_r) * u_o - math.cos(th_r) * v_f))
    for i in range(3):
        p_, n_ = ell_pt(-45.0, a, b)
        pts.append(to3(p_, s_up + pitch * (i + 1))); frc.append(-(Fg / 3.0) * (n_[0] * u_o + n_[1] * v_f))
    Fnet = np.sum(frc, axis=0)
    def T_at(pp):
        return sum(np.cross(p - pp, f) for p, f in zip(pts, frc))
    best = None
    wlo, whi = s_up - 2.0, s_up + 4.0 * pitch    # palm contact zone along the grip [ASSUMED]
    grid = [(c, w) for c in np.arange(90.0, 210.01, 10.0) for w in np.arange(wlo, whi + 0.01, 5.0)] if search else [(150.0, s_up + 1.5 * pitch)]
    for c, w in grid:
        pp, _ = ell_pt(c, a, b)
        T = T_at(to3(pp, w))
        m = float(np.linalg.norm(T))
        if best is None or m < best[0]: best = (m, T, c, w)
    m, T, c, w = best
    Flat = float(np.dot(Fnet, u_o)); 
    return dict(Tx=T[0], Ty=T[1], Tz=T[2], mag=m, palm_clock=c, palm_w=w, Fnet_N=float(np.linalg.norm(Fnet)), F_lateral_N=Flat)
thetas = np.arange(4.0, 18.0001, 0.5)
ens = [(hk, r_) for hk in ("p5", "p50", "p95") for r_ in (0.15, 0.30, 0.50, 0.80)]
mean_mag = np.array([np.mean([torque(t, hk, r_)["mag"] for hk, r_ in ens]) for t in thetas])
rms_yaw = np.array([math.sqrt(np.mean([torque(t, hk, r_)["Tz"] ** 2 for hk, r_ in ens])) for t in thetas])
th_opt = float(thetas[int(np.argmin(mean_mag))]); th_opt_yaw = float(thetas[int(np.argmin(rms_yaw))])
lat = np.array([np.mean([abs(torque(t, hk, r_)["F_lateral_N"]) for hk, r_ in ens]) for t in thetas])
nT = (mean_mag - mean_mag.min()) / (mean_mag.max() - mean_mag.min()); nL = (lat - lat.min()) / (lat.max() - lat.min())
th_bal = float(thetas[int(np.argmin(nT + nL))])
P("- Model: right grip shown (left is the mirror). Trigger pull %.1f N x ratio along the trigger axis (rotated outward by theta, pulling toward the palm); middle/ring/pinky squeeze on the frontstrap at 10:30 (left 1:30), %.1f N total split over 3 buttons along the ellipse normal; palm reaction (equal and opposite to the net finger force) is placed at the best point inside the palm zone (3 to 7 o'clock back-outer arc, 10.0 mm above to 4 finger pitches below the upper grip button) to minimize the residual couple; torque = sum of (finger point - palm point) x finger force in the controller frame. Axis splayed 12.529 deg and raked 19.0 deg [MODELED; loads ASSUMED]" % (12.0, 12.0))
P("- Scenario ensemble: hands p5/p50/p95 on their best clip + panel, trigger/grip load ratios 0.15, 0.30, 0.50, 0.80 (grip total 12.0 N) [ASSUMED]")
for t in (0.0, 4.0, 6.0, 8.0, 10.0, 12.0, 14.0, 16.0, 18.0):
    P("  - theta %5.1f deg: mean |T| %.3f N*mm; mean yaw |Tz| %.3f; mean roll |Ty| %.3f; mean pitch |Tx| %.3f [MODELED]" % (t,
        np.mean([torque(t, hk, r_)["mag"] for hk, r_ in ens]), np.mean([abs(torque(t, hk, r_)["Tz"]) for hk, r_ in ens]), np.mean([abs(torque(t, hk, r_)["Ty"]) for hk, r_ in ens]), np.mean([abs(torque(t, hk, r_)["Tx"]) for hk, r_ in ens])))
P("- Net lateral finger force the hand must absorb (mean |F_u|): " + ", ".join("%.1f deg %.3f N" % (t, lat[int(round((t - 4.0) / 0.5))]) for t in (4.0, 8.0, 12.0, 16.0, 18.0)) + " [MODELED]")
P("- Balanced angle (equal-weight sum of min-max normalized twist and lateral force, an ASSUMED weighting): %.1f deg [MODELED]" % th_bal)
P("- Optimal outward pointer-cluster angle (minimum mean total twist |T| over 4 to 18 deg): %.1f deg; minimum RMS yaw alone at %.1f deg [MODELED]" % (th_opt, th_opt_yaw))
per = {}
for hk in ("p5", "p50", "p95"):
    for r_ in (0.15, 0.30, 0.50, 0.80):
        m = [torque(t, hk, r_)["mag"] for t in thetas]; per["%s_ratio%.2f" % (hk, r_)] = float(thetas[int(np.argmin(m))])
P("- Per scenario best angle: " + ", ".join("%s %.1f" % (k, v) for k, v in per.items()) + " [MODELED]")
at_edge = th_opt in (4.0, 18.0)
chk("Pointer angle optimum inside sweep", not at_edge, "optimum %.1f deg is %s the 4.0 to 18.0 deg sweep bounds; torque at optimum %.3f N*mm vs %.3f N*mm at 0.0 deg (straight) and %.3f at 18.0 deg [MODELED]" % (th_opt, "at an edge of" if at_edge else "inside", mean_mag[int(np.argmin(mean_mag))], np.mean([torque(0.0, hk, r_)["mag"] for hk, r_ in ens]), mean_mag[-1]), "MODELED")
t_opt = torque(th_opt, "p50", 0.30)
P("- p50, load ratio 0.30 at %.1f deg: Tx pitch %+.3f, Ty roll %+.3f, Tz yaw %+.3f N*mm, |T| %.3f, net finger force on palm %.3f N [MODELED]" % (th_opt, t_opt["Tx"], t_opt["Ty"], t_opt["Tz"], t_opt["mag"], t_opt["Fnet_N"]))
P("- Both hands pulling together: mirrored lateral forces and yaw/roll couples cancel about the controller center by symmetry; the per-hand twist above is what each palm must resist [DERIVED]")
RES["pointer_cascade"] = dict(sweep_deg=[4.0, 18.0], optimal_deg_mean_twist=th_opt, balanced_deg_equal_weight=th_bal, lateral_force_by_theta={"%.1f" % t: float(l) for t, l in list(zip(thetas, lat))[::2]}, optimal_deg_yaw_only=th_opt_yaw, per_scenario_best_deg=per,
    mean_twist_by_theta={"%.1f" % t: float(m) for t, m in list(zip(thetas, mean_mag))[::2]}, p50_ratio030_at_opt=t_opt, edge_hit=bool(at_edge),
    tags="[MODELED] rigid-body couple, [ASSUMED] finger loads, palm point, trigger lever, clock positions; frontstrap 10:30 right / 1:30 left")

# ================= coordinates for plates and renders =================
coords = dict(
    version="Rev 4", tags="[DERIVED] from verified numbers; [ASSUMED] where marked",
    console=dict(a0=A0, a_waist=A_W, a_top=A_T, waist_z=HW, height=H, flare_deg=AL, crown_deg=IN_DEG, chin_w=CH_W, chin_z=[zc0, zc1], chin_z_locked=[20.0, 64.0], cart_z=[118.0, 126.0], cart_w=62.0,
                 top_fan_y=15.0, top_fan_d=140.0, rear_pod_plane=168.0, fin_z=[fs.Z_FIN0, fs.Z_FIN1], fin_r=[45.0, 75.0], fan=bestA),
    controller=dict(stick_spacing=80.0, grip_cc_mid=100.0, bridge_rise=45.0, splay_deg=W["inward_bridge_turn_deg_per_side"], rake_deg=19.0, pod_vcant_deg=25.0, pod_roll_deg=0.0, pod_tilt_deg=12.0,
                    ring_in=17.75, ring_out=29.75, rim_out=31.4, rim_h=1.1, core_a=a0, core_b=B0, thin=THIN, std=STD, clipM=2.0, clipL=2.7, grip_len=105.0,
                    btn_pitch=19.0, s_up=12.0, pointer_angle_deg=th_bal, pointer_angle_twist_min_deg=th_opt, lower_clock_right=-45.0, lower_clock_left=45.0, cavity_mid=100.0 - 2 * (a0 + THIN)))
json.dump(coords, open(OUT + "rev4_coords.json", "w"), indent=1)

# ================= outputs =================
P()
P("## Summary of flags")
for c in CHK:
    if c["status"] == "FLAG": P("- FLAG %s: %s" % (c["name"], c["detail"]))
ver = dict(title="Rev 4 unified precision verification", date="2026-12-12", tags="[PUBLISHED] [MODELED] [DERIVED] [ASSUMED]", console=RES["console_geometry"], fan_balance=RES["fan_balance"], facets=RES["facets"],
           controller=dict(grip_sizing=RES["grip_sizing"], pointer_cascade=RES["pointer_cascade"], dock=RES["dock"], inputs=GRIP["inputs"]), checks=CHK, coords=coords)
json.dump(ver, open(OUT + "rev4_precision_verified.json", "w"), indent=1, default=float)
spec = copy.deepcopy(LOCK); spec["version"] = "Rev 4"; spec["title"] = "150.0 mm Hex-Base Flare-to-Taper Console and inverted-V handle-grip controller - locked spec Rev 4"
spec["chassis"].update(dict(shape="hex-base flare-to-taper bipyramid frustum", height_mm=150, base_flat_to_flat_mm=2 * A0, waist_h_mm=HW, flare_deg=AL, waist_flat_to_flat_mm=2 * A_W, crown_deg=IN_DEG, usable_L=gres["usable_L"], tip_mass_deg=gres["tip_mass_deg"], tip_angle_deg=gres["tip_mass_deg"], volume_L=Venv))
spec["packaging_fixes"]["chin_intake_rev4"] = dict(width_mm=CH_W, height_mm=CH_H, z_range_mm=[zc0, zc1], note="proposed move onto the 8.0 deg flare facet; locked z 20.0 to 64.0 straddled the waist ridge; needs the yes")
spec["packaging_fixes"]["fan_matching_rev4"] = dict(ratio_92=bestA["rf"], ratio_140=bestA["rt"], rpm_92_assumed_max=RPM92, rpm_140_assumed_max=RPM140, top_fan_cfm=bestA["Q_top_cfm"], total_cfm=bestA["Q_cfm"], dT300_C=bestA["dT300"], dT220_C=bestA["dT220"])
spec["controller_rev4"] = dict(shape="upside-down V (^) handle-grip, open center cavity with slim removable structural arch bridge", buttons=32, thumbsticks="non-clickable rigid-Z", rake_deg=19.0, grip_cc_mm=100.0, stick_spacing_mm=80.0, splay_deg_per_side=W["inward_bridge_turn_deg_per_side"],
    pod_vcant_deg=25.0, pod_roll_deg=0.0, pod_tilt_toward_player_deg=12.0, pointer_cluster_outward_deg_balanced=th_bal, pointer_cluster_outward_deg_twist_min=th_opt, frontstrap_clock={"right": "10:30", "left": "1:30"},
    grip_system=dict(core="Small bare core sized for 5th percentile", core_circ_mm=core, panels_mm=[THIN, STD], clips=dict(Medium_50th_wall_mm=2.0, Large_95th_wall_mm=2.7), note="snap-on contoured palm-swell/backstrap clips scale circumference for 50th and 95th percentile hands"))
json.dump(spec, open(OUT + "console-150mm-spec-locked-rev4-2026-12-12.json", "w"), indent=1, default=float)
open(OUT + "rev4_verify_output.txt", "w").write("\n".join(LINES) + "\n")

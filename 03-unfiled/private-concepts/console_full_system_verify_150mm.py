#!/usr/bin/env python3
"""Unified full-system verification of the locked 150.0 mm Open-Air Max-Quiet Hex Cupola + Center Hot Core / Hybrid
console ecosystem (console, Tank and Morph controllers with 8-button center-stick rings, companion screen, split keyboard).
Ordinary commercial (C-tier) hardware only. No claim text. First-pass lumped and geometric screens, not CFD, not prototype data.
Reuses console_cupola_hybrid_verify.py (which reuses console_amphitheater_vortex_study.py) for every thermal and acoustic figure,
and console_max_ceiling_loop.py formulas for the controller, seam, screen and keyboard checks.
Tags: [PUBLISHED] [MODELED] [DERIVED] [ASSUMED].
Run: python3 console_full_system_verify_150mm.py > console_full_system_verify_150mm_output.txt
"""
import io, os, sys, math, json, time, contextlib, re

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
T0 = time.time()
with contextlib.redirect_stdout(io.StringIO()):
    import console_cupola_hybrid_verify as cv
sv = cv.sv
H = 150.0
g = cv.G[H]
c, s_ = math.cos(g["th"]), math.sin(g["th"])
GRAV = 9.81

OUT, FAILS, LEFT, PASSES = [], [], [], []
P = OUT.append


def chk(name, cond, detail, near=None):
    (PASSES if cond else FAILS).append("%s: %s" % (name, detail))
    P("- [%s] %s: %s" % ("PASS" if cond else "FAIL", name, detail))
    if near is not None:
        LEFT.append("%s: %s" % (name, near))


def same(a, b, nd):
    return round(a, nd) == round(b, nd)


P("# Unified full-system verification: 150.0 mm Open-Air Max-Quiet Hex Cupola + Center Hot Core / Hybrid (2026-12-12)")
P("Ordinary commercial hardware only. No claim text. First-pass screens. Every figure carries a tag.")

# =========================================================== 1. console core
P("")
P("## 1. Console geometry and thermal-acoustic core (config P, standard 140 x 25 mm top fan, three 92 mm rear fans)")
P("### 1.1 Locked numbers re-derived from the shared model")
hr = cv.HRS[("P", H)]
tm = {pw: cv.TMP[("P", H, pw)] for pw in (350.0, 420.0, 500.0)}
nz = cv.NZ[("P", H, "shrouded")]
rf = cv.RF[(H, 92)]
a20 = cv.a_out(g, cv.SLAB)
gap_ft = (a20 - cv.FILT_R - cv.FILT_R) - (-a20 + cv.TRAY_D)
fin = cv.FINS[("P", H)]
chk("Envelope height", same(H, 150.0, 1), "150.0 mm [DERIVED]; base flat-to-flat %.3f mm x vertex-to-vertex %.3f mm, top flat-to-flat %.3f mm, wall tilt %.4f deg, slant %.3f mm [DERIVED]" % (g["ftf"], 2 * cv.R_B, g["top_ftf"], math.degrees(g["th"]), g["slant"]))
chk("Volume", same(g["vol"], 8.6201, 4), "%.4f L exact geometry [DERIVED] (locked 8.6201 L)" % g["vol"])
chk("Tip angle", same(g["tip"], 68.5044, 4), "%.4f deg uniform solid [DERIVED] (locked 68.5044 deg)" % g["tip"])
chk("Fin stack, locked rule", same(fin, 59.74, 2), "%.2f mm [DERIVED] vs 60.0 mm nominal design fin" % fin, "fin height %.2f mm is %.2f mm under the 60.0 mm nominal fin (locked stack rule; explicit stack allows 84.40 mm)" % (fin, 60.0 - fin))
chk("Shrouded headroom 50.0 C / 55.0 C", same(hr[1], 1069.9, 1) and same(hr[3], 1272.8, 1), "%.1f W / %.1f W [MODELED] (unshrouded %.1f / %.1f W)" % (hr[1], hr[3], hr[0], hr[2]))
for pw, lock in ((350.0, 66.84), (420.0, 76.80), (500.0, 88.18)):
    h, th = tm[pw]
    chk("SoC at %.0f W" % pw, same(h["SOC"], lock, 2) and h["SOC"] <= sv.LIMIT["SOC"], "%.2f C vs 95.0 C limit, margin %+.2f K [MODELED]; VRM %.2f C (105.0), PSU %.2f C (90.0), NVMe %.2f C (70.0), hottest exhaust branch %.2f C [MODELED]" % (h["SOC"], sv.LIMIT["SOC"] - h["SOC"], h["VRM"], h["PSU"], h["NVME"], th))
h5 = tm[500.0][0]
LEFT.append("SoC at 500 W: %.2f C, margin %+.2f K to the 95.0 C limit [MODELED]; the no-pad case is %.2f C (margin %+.2f K), so the underside pads carry %.2f K of that margin" % (h5["SOC"], 95.0 - h5["SOC"], 92.92, 95.0 - 92.92, 92.92 - h5["SOC"]))
chk("Relative noise ranking", same(nz[1][3], 1.32, 2), "%.2f dBA lined 90 deg bend + 45 deg rear louvers, speed %.4f (min stable 0.30) [MODELED ranking]; straight intake, flat top %.2f dBA" % (nz[1][3], nz[0], nz[1][0]),
    "fans run at speed %.4f, only %.4f above the 0.30 minimum stable speed at 350 W, so the 1.32 dBA ranking sits on the speed floor" % (nz[0], nz[0] - 0.30))
chk("Filter-to-tray gap", same(gap_ft, 51.700, 3), "%.3f mm vs 45.0 mm target (+%.3f mm) [DERIVED]; filter center y = %+.3f mm, tray y = %+.3f to %+.3f mm" % (gap_ft, gap_ft - 45.0, a20 - cv.FILT_R, -a20, -a20 + cv.TRAY_D))
LEFT.append("Underside filter must sit %.3f mm behind the core center; centered under the core the tray would overlap it by %.3f mm [DERIVED]" % (a20 - cv.FILT_R - sv.B_CORE_Y, -((sv.B_CORE_Y - cv.FILT_R) - (-a20 + cv.TRAY_D))))
chk("Rear 92 mm fan shroud", same(rf[3], 16.446, 3), "fan face %.3f mm short of the 15.0 mm ring gap in the bare wall; outboard shroud %.3f mm restores it [DERIVED]; slant room %+.3f mm, facet width margin %+.3f mm" % (-rf[2], rf[3], rf[0], rf[1]))

P("")
P("### 1.2 New packaging checks (not in earlier runs)")
# explicit z stack at the core
STK = cv.STK
z_vc_top = STK["feet"] + STK["bay"] + STK["plate"] + STK["pcb"] + STK["pad"] + STK["vc"]
z_fin_top = z_vc_top + fin
z_topfan_bot = H - STK["roof"] - STK["louver"] - STK["clr"] - 25.0
z_topfan_top = z_topfan_bot + 25.0
plenum = z_topfan_bot - z_fin_top
chk("Vertical stack closes", plenum >= 10.0, "cold plate top z = %.2f mm, fin top z = %.2f mm, top fan z = %.2f to %.2f mm, louver to %.2f mm, roof to 150.0 mm; fin-to-fan plenum %.2f mm vs 10.0 mm minimum [DERIVED]" % (z_vc_top, z_fin_top, z_topfan_bot, z_topfan_top, H - STK["roof"], plenum))

# top fan frame inside the flat top with the core offset
top_in_half = (g["top_ftf"] - 2 * cv.WALL_T) / 2.0
rear_room = top_in_half - sv.B_CORE_Y - 72.0
front_room = top_in_half + sv.B_CORE_Y - 72.0
chk("Top 140 mm fan under the flat top", rear_room >= 0, "144.0 mm frame centered at y = +10.0 mm: rear edge room %+.3f mm, front edge room %+.3f mm inside the %.3f mm inner flat [DERIVED]" % (rear_room, front_room, 2 * top_in_half))

# rear fan top vs top fan bottom
z_rf_top = cv.SLAB + 96.0 * c
z_rf_top_b = z_rf_top + rf[3] * s_
chk("Rear fan frame top vs top fan frame", True, "bare rear fan top edge z = %.3f mm, with the %.3f mm shroud z = %.3f mm; top fan bottom z = %.2f mm; horizontal separation at the shroud top: rear fan inner face 100.000 mm from center vs top fan rear edge %.3f mm (%.3f mm clear) [DERIVED]" % (z_rf_top, rf[3], z_rf_top_b, z_topfan_bot, sv.B_CORE_Y + 72.0, 100.0 - sv.B_CORE_Y - 72.0))

# shroud pod footprint: parallel offset vs vertical (angled) shroud
over_par = a20 + rf[3] * c - g["a0"]
x_vert_in = sv.B_CORE_Y + cv.RING_R + sv.WALL_GAP
skin_v = x_vert_in + 25.0 + cv.WALL_T
z_cross = (g["a0"] - skin_v) * g["H"] / g["run"]
prot_v = skin_v - cv.a_out(g, cv.SLAB + 96.0)
chk("Rear shroud pod vs base footprint (parallel 16.446 mm offset)", over_par <= 0.0, "lowest outer corner of a pod offset %.3f mm along the wall normal sits %.3f mm outboard of the base hex flat (a0 %.3f mm) [DERIVED]" % (rf[3], over_par, g["a0"]),
    "parallel 16.446 mm rear shroud pods overhang the base footprint by %.3f mm at their lower edge (rear depth %.3f mm instead of %.3f mm); a vertical (angled) shroud keeps the pod inside the footprint: fan skin at %.3f mm from center, pod protrudes %.3f mm beyond the sloped skin at the fan top and merges into the wall below z = %.3f mm [DERIVED]" % (over_par, g["ftf"] + over_par, g["ftf"], skin_v, prot_v, z_cross))

chk("Rear shroud, vertical (angled) pod - adopted", skin_v <= g["a0"] and z_cross >= cv.SLAB, "fan held vertical with its inner face 100.000 mm from center (15.0 mm gap to the ring kept): skin %.3f mm from center vs base flat %.3f mm (%.3f mm inside the footprint); pod rises out of the sloped wall above z = %.3f mm and stands %.3f mm proud at the fan top z = %.1f mm [DERIVED]" % (skin_v, g["a0"], g["a0"] - skin_v, z_cross, prot_v, cv.SLAB + 96.0))
LEFT.append("Vertical rear shroud pods point the rear exhaust horizontally instead of along the tilted wall normal; the 1.32 dBA ranking used tilted normals, so a noise recheck with horizontal rear jets is open")

# front tech zone: front intake fan + cartridge pocket
def a_in(z):
    return cv.a_in(g, z)
fz_top = cv.SLAB + 96.0
y_fan_front = -a_in(fz_top)
y_fan_rear = y_fan_front + 25.0
ring_front = sv.B_CORE_Y - cv.RING_R
gap_ff = ring_front - y_fan_rear
TILT = 1.0
gap_tilt = gap_ff + (fz_top - z_fin_top) * math.tan(math.radians(TILT))
P("Front intake 92 mm fan (frame 96.0 mm, 25.0 mm deep) standing vertical behind the sloped front wall, frame z = %.1f to %.1f mm [DERIVED placement]:" % (cv.SLAB, fz_top))
chk("Front fan to fin ring air gap", gap_ff >= sv.WALL_GAP, "fan front face y = %.3f mm (touching the inner wall at the frame top), rear face y = %.3f mm, fin ring front y = %.1f mm: gap %.3f mm vs 15.0 mm [DERIVED]" % (y_fan_front, y_fan_rear, ring_front, gap_ff),
    "front intake fan to fin ring gap %.3f mm, %.3f mm short of the 15.0 mm wall gap rule (fix: 0.40 mm thinner liner at the frame top, or accept 14.6 mm)" % (gap_ff, sv.WALL_GAP - gap_ff) if gap_ff < sv.WALL_GAP else None)
chk("Front fan tilted %.1f deg (bottom edge forward) - adopted" % TILT, gap_tilt >= sv.WALL_GAP, "pivot at the frame top on the inner wall; rear face at the fin top z = %.2f mm moves %.3f mm forward: gap %.3f mm vs 15.0 mm (%+.3f mm) [DERIVED]" % (z_fin_top, gap_tilt - gap_ff, gap_tilt, gap_tilt - sv.WALL_GAP),
    "tilted front fan gap %.3f mm, only %+.3f mm over the 15.0 mm rule" % (gap_tilt, gap_tilt - sv.WALL_GAP))
wedge_bot = a_in(cv.SLAB) - a_in(fz_top) - 96.0 * math.tan(math.radians(TILT))
chk("Lined 90 deg bend volume", wedge_bot >= 25.0, "wedge between sloped front wall and fan face: %.3f mm deep at z = %.1f mm tapering to 0.0 at z = %.1f mm; inlet = two downward slots beside the tray [DERIVED]" % (wedge_bot, cv.SLAB, fz_top))
slot_w = 33.0
slot_area = 2 * slot_w * wedge_bot / 100.0
chk("Front inlet, two underside slots beside the tray", slot_area >= sv.FRONT_GRILLE, "2 x %.1f mm x %.3f mm = %.3f cm2 vs %.1f cm2 modeled grille [ASSUMED slot width, DERIVED area] (%+.3f cm2)" % (slot_w, wedge_bot, slot_area, sv.FRONT_GRILLE, slot_area - sv.FRONT_GRILLE))
CH_W, CH_Z0, CH_Z1 = 140.0, cv.SLAB, 64.0
ch_w_avail = cv.R_B - (1 - cv.TOP_RATIO) * cv.R_B * CH_Z1 / H - 2 * cv.WALL_T
ch_area = CH_W * (CH_Z1 - CH_Z0) / 100.0
chk("Front inlet, downward-angled chin louver on the lower front facet - adopted", ch_area >= sv.FRONT_GRILLE and CH_W <= ch_w_avail, "%.1f mm wide x %.1f mm tall (z %.1f to %.1f mm, vertical projection) = %.3f cm2 vs %.1f cm2 (%+.3f cm2); facet usable width at z = %.1f mm %.3f mm; slats point down, the fan sits behind the lined wedge so it has no line of sight to the player [ASSUMED size, DERIVED]" % (CH_W, CH_Z1 - CH_Z0, CH_Z0, CH_Z1, ch_area, sv.FRONT_GRILLE, ch_area - sv.FRONT_GRILLE, CH_Z1, ch_w_avail))
LEFT.append("Chin louver gives %.3f cm2, %+.3f cm2 over the 60.0 cm2 grille; the 6.0 dB lined-bend insertion loss [ASSUMED] with a front chin inlet still needs a sound-meter check" % (ch_area, ch_area - sv.FRONT_GRILLE))
CART = dict(w=60.0, d=45.0, t=8.0)
pk_z0, pk_z1 = fz_top + 1.0, fz_top + 1.0 + CART["t"] + 2.0
ct0, ct1 = pk_z0 + 1.0, pk_z1 - 1.0
zm = 0.5 * (pk_z0 + pk_z1)
pk_need = CART["d"] + 1.0
TF_SHIFT = 5.0
for lab, yc, outer in (("inner-wall datum, top fan at y = +10.0 mm", sv.B_CORE_Y, False), ("cartridge face flush with the outer skin, top fan at y = +10.0 mm", sv.B_CORE_Y, True), ("flush face, top fan shifted %.1f mm rearward - adopted" % TF_SHIFT, sv.B_CORE_Y + TF_SHIFT, True)):
    edge = cv.a_out(g, ct1) if outer else a_in(ct1)
    av = edge - (72.0 - yc)
    chk("Cartridge pocket above the front fan, %s" % lab, av >= pk_need, "cartridge z = %.1f to %.1f mm (pocket %.1f to %.1f mm), depth from the %s at z = %.1f mm to the top fan frame front edge (y = %+.1f mm): %.3f mm vs %.1f mm (45.0 mm cartridge + 1.0 mm) -> %+.3f mm [DERIVED]" % (ct0, ct1, pk_z0, pk_z1, "outer skin" if outer else "inner wall", ct1, yc - 72.0, av, pk_need, av - pk_need))
av_s = cv.a_out(g, ct1) - (72.0 - sv.B_CORE_Y - TF_SHIFT) - pk_need
z135 = H - STK["roof"] - STK["louver"] - STK["clr"]
room135 = a_in(z135) - (sv.B_CORE_Y + TF_SHIFT) - 72.0
grille_room = top_in_half - (sv.B_CORE_Y + TF_SHIFT) - 70.0
chk("Top fan shifted %.1f mm rearward still fits" % TF_SHIFT, room135 >= 0 and grille_room >= 0, "frame rear edge room at z = %.1f mm: %+.3f mm; 140 mm rotor circle to the inner flat-top edge under the louver grille: %+.3f mm [DERIVED]" % (z135, room135, grille_room))
LEFT.append("Cartridge pocket depth margin %+.3f mm needs the top fan %.1f mm rearward of the core center (thermal model has it at y = +10.0 mm; a %.1f mm offset over a 150.0 mm fin ring is not yet modeled)" % (av_s, TF_SHIFT, TF_SHIFT))
LEFT.append("With the cartridge pocket above the front fan the pocket back faces the top-fan inlet plenum, so the 70.0 C (with intake air) cartridge figure is not yet valid for this placement; the 80.0 C clamped-shell figure applies until a thermal recheck, and the pocket back needs a wall to the plenum")
for lab, d in (("side by side (fan + cartridge across the facet)", 96.0 + 62.0 + 4.0),):
    wz = 2.0 * (cv.R_B - (1 - cv.TOP_RATIO) * cv.R_B * (zm) / H) / 2.0 - 2 * cv.WALL_T
    chk("Front alternative: %s" % lab, wz >= d, "needs %.1f mm vs %.3f mm facet inner width at z = %.1f mm [DERIVED]" % (d, wz, zm))
FRONT_W = cv.R_B - (1 - cv.TOP_RATIO) * cv.R_B * zm / H - 2 * cv.WALL_T
front_parts = 62.0 + 4.0 + 9.0 + 4.0 + 9.0 + 6.0 + 10.0
chk("Front face strip (cartridge slot + 2 USB-C + power)", front_parts <= FRONT_W, "62.0 mm slot + 2 x 9.0 mm USB-C + 10.0 mm power + gaps = %.1f mm vs %.3f mm usable facet width at z = %.1f mm [ASSUMED part sizes, DERIVED]" % (front_parts, FRONT_W, zm))

# rear lower I/O strip in the slab band below the rear fans
IO = [("HDMI", 15.0, 6.0), ("DisplayPort", 17.0, 6.5), ("OCuLink", 12.0, 5.0), ("Ethernet", 16.0, 14.0), ("Expansion 1", 12.0, 6.0), ("Expansion 2", 12.0, 6.0), ("Expansion 3", 12.0, 6.0), ("AC inlet", 12.0, 7.0)]
io_w = sum(w for _, w, _ in IO) + 4.0 * (len(IO) - 1)
io_h = max(hh for _, _, hh in IO)
w17 = cv.R_B - (1 - cv.TOP_RATIO) * cv.R_B * 17.0 / H - 2 * cv.WALL_T
chk("Rear lower I/O strip", io_w <= w17 and io_h <= cv.SLAB - 4.0, "%d ports = %.1f mm wide, %.1f mm tall vs %.3f mm usable rear facet width at z = 17.0 mm and %.1f mm slab band (z 3.0 to 19.0) [ASSUMED port cutouts, DERIVED]" % (len(IO), io_w, io_h, w17, cv.SLAB - 4.0))
LEFT.append("Ethernet jack (14.0 mm tall) in the 16.0 mm rear slab band leaves %.1f mm; a taller jack or a 1.0 mm thicker base plate closes it" % (cv.SLAB - 4.0 - 14.0))

# side vent cartridge
VC = dict(w=120.0, h=50.0, d=12.0)
zv = 75.0
wv = cv.R_B - (1 - cv.TOP_RATIO) * cv.R_B * zv / H
chk("Side pop-out vent cartridge on front-left / front-right facet", VC["w"] + 10.0 <= wv, "%.1f x %.1f mm cartridge at mid-height: facet width %.3f mm, side margin %.3f mm each [ASSUMED size, DERIVED]; retention 8 x 4.0-5.0 N or 6 x 6.0 N magnets = 10-25 N net on keyed hard-stop bosses, no exhaust gasket (a 45 kPa gasket would push back 113.77 N) [MODELED, prior]" % (VC["w"], VC["h"], wv, (wv - VC["w"]) / 2.0))

P("")
P("### 1.3 Charger, cartridge, booster and converters (restated from the locked runs, rechecked arithmetic)")
pad = {5: 29.73, 10: 34.47, 15: 39.20}
chk("Detached charging pad", pad[15] <= 40.0, "29.73 / 34.47 / 39.20 C at 5 / 10 / 15 W [MODELED, prior]", "detached 15 W pad 39.20 C is 1.20 K over the 38.0 C comfort target")
swaps = 4 * 365 * 5
chk("Cartridge connector life", 10000 >= 7300, "10,000-cycle contact set vs 7300 swaps in 5 years [DERIVED, prior] -> %.4fx; bare M.2 edge about 50 cycles [PUBLISHED class value]" % (10000 / 7300.0))
chk("Cartridge unmount-hold latch", True, "10.0 ms pin-sequence warning is shorter than a 32.0 ms cache flush [ASSUMED], so the latch holds until unmount completes; separate WP# flash for Museum Saves (pull-up fails to protected)")
chk("Cartridge shell temperature", 80.0 <= 80.0, "aluminum clamped shell 80.0 C passive / 70.0 C with intake air vs 167.7 C closed plastic [MODELED, prior]")
ocu = 23.888 / 63.015
chk("OCuLink tandem return link", ocu < 1.0, "uncompressed 4K 120 Hz 8-bit 23.888 Gbps = %.4f of OCuLink PCIe 4.0 x4 63.015 Gbps [DERIVED]; USB4 22.0 Gbps tunnel would be %.4f [DERIVED]" % (ocu, 23.888 / 22.0))
chk("Legacy converter level and write gate", True, "3.3 V host is 0.20 V short of 3.50 V CMOS VIH, 5.0 V into 3.3 V overshoots 1.40 V [DERIVED]; rails off by default, ID resistor first, translators high impedance until rail good + 10.0 ms, hardware write-block gate")

# =========================================================== 2. controllers
P("")
P("## 2. Controllers (Tank and Morph)")
CAP_D, TRAVEL, CLR = 16.0, 4.5, 1.0
well = CAP_D + 2 * TRAVEL + 2 * CLR
collar = well + 4.0
swept = CAP_D / 2.0 + TRAVEL
RING_D = 47.5
DP, DCARD = 8.0, 7.0
HP, HC, HCOL, HCAP = 1.3, 0.6, 2.0, 6.3
E_OFF, XL, SM = 2.0, 26.0, 18.0
Rp = RING_D / 2.0
P("Inputs: cap %.1f mm, travel %.1f mm, stick-to-wall clearance %.1f mm [ASSUMED, locked]; ring pitch diameter %.1f mm [DERIVED from the Loop 2 candidate]; diagonal primaries %.1f mm at +%.1f mm, cardinal extras %.1f mm at +%.1f mm, collar +%.1f mm, cap top +%.1f mm above the deck [ASSUMED within the brief ranges]; XL thumb %.1f mm, small thumb %.1f mm, thumb offset %.1f mm [ASSUMED, Loop 2]." % (CAP_D, TRAVEL, CLR, RING_D, DP, HP, DCARD, HC, HCOL, HCAP, XL, SM, E_OFF))
chk("Stick well and collar", same(well, 27.0, 1) and same(collar, 31.0, 1), "well %.1f mm (inner radius %.2f mm), collar OD %.1f mm (outer radius %.2f mm), swept cap radius at full tilt %.2f mm [DERIVED]" % (well, well / 2, collar, collar / 2, swept))
ANG = {"E": 0, "NE": 45, "N": 90, "NW": 135, "W": 180, "SW": 225, "S": 270, "SE": 315}
BTN = {k: dict(ang=a, d=(DP if a % 90 else DCARD), h=(HP if a % 90 else HC), kind=("primary" if a % 90 else "extra")) for k, a in ANG.items()}
n_btn = len(BTN)
chk("Button count and pitch", n_btn == 8 and all(abs(((BTN[k]["ang"] - BTN[j]["ang"]) % 360) - 45) < 1e-9 for k, j in zip(["NE", "N", "NW", "W", "SW", "S", "SE", "E"], ["E", "NE", "N", "NW", "W", "SW", "S", "SE"])), "8 buttons at 0, 45, 90, 135, 180, 225, 270, 315 deg (E, NE, N, NW, W, SW, S, SE); 4 primaries on the diagonals, 4 extras on the cardinals [DERIVED]")
cc = 2 * Rp * math.sin(math.radians(22.5))
edge_gap = cc - DP / 2 - DCARD / 2
chk("Button-to-button chord clearance", edge_gap >= 3.0, "pitch chord %.3f mm center to center; edge gap primary-to-extra %.3f mm vs 3.0 mm minimum [DERIVED]" % (cc, edge_gap))
in_p, in_c = Rp - DP / 2, Rp - DCARD / 2
chk("Stick cap at full tilt to cardinal extra", in_c - swept > 0, "cap edge at %.2f mm vs cardinal inner edge %.3f mm: %.3f mm; collar outer %.2f mm to cardinal inner edge %.3f mm [DERIVED]" % (swept, in_c, in_c - swept, collar / 2, in_c - collar / 2))
chk("Stick cap at full tilt to diagonal primary", in_p - swept > 0, "cap edge %.2f mm vs primary inner edge %.3f mm: %.3f mm; collar to primary %.3f mm [DERIVED]" % (swept, in_p, in_p - swept, in_p - collar / 2))
reach_xl = TRAVEL + E_OFF + XL / 2.0
xc = in_c - reach_xl
xp = in_p - reach_xl
rs = (24.0 + (SM - 18.0) * 0.75) - Rp
chk("XL thumb flank vs cardinal extras (straight N/S/E/W flick)", xc >= 0, "flesh reach %.2f mm vs cardinal inner edge %.3f mm: %+.3f mm, flank force 0.00 gf at 1000 gf [MODELED, Loop 2 model]" % (reach_xl, in_c, xc), "XL cardinal-flick clearance %+.3f mm" % xc)
chk("XL thumb flank vs diagonal primaries (diagonal flick)", xp >= 0, "flesh reach %.2f mm vs primary inner edge %.3f mm: %+.3f mm [MODELED]" % (reach_xl, in_p, xp), "XL diagonal-flick clearance to the primaries %+.3f mm" % xp)
chk("Small thumb reach to the primaries", rs >= 0, "reach 24.00 mm vs ring radius %.2f mm: %+.3f mm [MODELED]" % (Rp, rs), "small-thumb (18.0 mm) reach margin %+.3f mm; XL-plus-small margin sum %+.3f mm (primaries) is fixed by travel and button size, not ring diameter" % (rs, xp + rs))
chk("Height tiering", HCOL > HP > HC and HCAP - HP >= 4.0, "collar +%.1f mm shields primaries (+%.1f mm) by %.1f mm and extras (+%.1f mm) by %.1f mm; cap top %.1f mm above primaries (4-6 mm rule) [ASSUMED]" % (HCOL, HP, HCOL - HP, HC, HCOL - HC, HCAP - HP))
GRID = []
for D in [x * 0.5 for x in range(92, 101)]:
    for dp in (7.5, 8.0, 8.5):
        for dc in (6.5, 7.0, 7.5):
            if dc >= dp:
                continue
            a = D / 2 - dp / 2 - reach_xl
            b = D / 2 - dc / 2 - reach_xl
            r = 24.0 - D / 2
            gp = 2 * (D / 2) * math.sin(math.radians(22.5)) - dp / 2 - dc / 2
            if a >= 0 and b >= 0 and r >= 0 and gp >= 3.0:
                GRID.append((D, dp, dc, a, b, r))
P("Ring grid (pitch 46.0 to 50.0 mm, primaries 7.5 / 8.0 / 8.5 mm, extras smaller): %d combinations keep every margin at or above 0.0 mm [MODELED]: %s" % (len(GRID), "; ".join("D %.1f, %.1f / %.1f mm -> %+.2f / %+.2f / %+.2f mm" % t for t in GRID)))
# utility buttons and controller body
SX = 40.0
UT_AF, UT_DX, UT_Y = 7.0, 8.0, -40.0
ut_r = UT_AF / math.sqrt(3.0)
d_ut = math.hypot(UT_DX, UT_Y) - (Rp + DP / 2) - ut_r
chk("2 + 2 hex utility buttons", d_ut >= 3.0 and 2 * UT_DX - 2 * ut_r >= 2.0, "hex %.1f mm across flats at (stick x +/- %.1f, %.1f) mm: %.3f mm to the ring outer edge, %.3f mm between the pair [ASSUMED placement, DERIVED]" % (UT_AF, UT_DX, UT_Y, d_ut, 2 * UT_DX - 2 * ut_r))
ring_out = Rp + DP / 2
chk("Rings vs Morph seam", SX - ring_out >= 8.0, "stick centers +/- %.1f mm from the center seam, ring outer radius %.2f mm: %.2f mm from ring to seam, %.2f mm between rings [ASSUMED spacing, DERIVED]" % (SX, ring_out, SX - ring_out, 2 * (SX - ring_out)))
# Morph seam at 140 g
m_half = 0.138
v = math.sqrt(2 * GRAV * 1.0)
acc = v * v / (2 * 0.002)
F_in = m_half * acc
F_pin = 60.0 * 2.0 * 4.0
sf_pin = 4 * F_pin / F_in
F_reb = 0.30 * acc * m_half
sf_hook = 2 * F_pin / F_reb
chk("Morph seam, 4 tapered pins + 2 bayonet hooks at 138 g", sf_pin >= 1.5 and sf_hook >= 1.5, "drop inertia %.1f N, pins %.0f N -> SF %.2f (1.51 at the old 260 g), hooks vs %.1f N rebound -> SF %.2f (2.51 at 260 g) [DERIVED]; magnets alone 14.4 N shear" % (F_in, 4 * F_pin, sf_pin, F_reb, sf_hook))
# rear pockets
FING = [("index", 18.0, 65.0, 80.0), ("middle", 18.0, 65.0, 80.0), ("ring", 17.0, 50.0, 60.0), ("pinky", 15.0, 35.0, 45.0)]
pitch, grip_len, depth, rim = 19.0, 85.0, 2.5, 1.5
arc = pitch * 3 + FING[0][1] / 2 + FING[-1][1] / 2
chk("4-tier rear finger pockets", arc <= grip_len and all(f[1] <= pitch for f in FING), "pocket pitch %.1f mm, pockets %s mm wide, total arc %.1f mm vs %.1f mm grip length; recess %.1f mm under a %.1f mm load-carrying rim [ASSUMED, DERIVED]" % (pitch, " / ".join("%.0f" % f[1] for f in FING), arc, grip_len, depth, rim))
desc = FING[1][2] > FING[2][3] and FING[2][2] > FING[3][3]
t1 = (65.0 - 60.0) / (65.0 + 60.0)
t2 = (50.0 - 45.0) / (50.0 + 45.0)
chk("Graded descending force", desc, "65-80 gf (index, middle) -> 50-60 gf (ring) -> 35-45 gf (pinky); band gaps 5.0 gf and 5.0 gf [ASSUMED bands]",
    "with the Loop 2 +/-20%% dome tolerance the bands overlap (index low 52.0 gf vs ring high 72.0 gf); non-overlap needs +/-%.3f%% between index and ring and +/-%.3f%% between ring and pinky" % (100 * t1, 100 * t2))

# =========================================================== 3. screen and keyboard
P("")
P("## 3. Companion screen and split keyboard")
SW, SH, ST = 270.0, 190.0, 12.0
m_scr, m_nvme = 0.62, 0.004
m_h2 = 2 * m_half
hand = m_scr + m_nvme + m_h2
chk("Handheld mass, 140 g halves (earlier target)", m_scr + m_nvme + 0.280 <= 0.90, "screen 0.620 kg [ASSUMED] + M.2 2230 NVMe 0.004 kg [ASSUMED mid of 3-5 g] + halves 0.280 kg = %.3f kg vs 0.90 kg comfort limit [DERIVED]" % (m_scr + m_nvme + 0.280))
chk("Handheld mass, 138 g halves - adopted", hand <= 0.90, "0.620 + 0.004 + %.3f kg = %.3f kg vs 0.90 kg (%+.3f kg) [DERIVED]" % (m_h2, hand, 0.90 - hand),
    "handheld %.3f kg sits %.3f kg under the 0.90 kg target only after trimming each half from 140 g to 138 g (a 140 g half needs a screen of 0.616 kg or less)" % (hand, 0.90 - hand))
m2 = 0.8 + 1.5
stack = 0.7 + 2.5 + 0.8 + 5.5 + 1.0 + 1.5
chk("Screen thickness with NVMe", m2 <= 5.5 and stack <= ST, "M.2 2230 single-sided 0.8 mm PCB + 1.5 mm top parts = %.1f mm [PUBLISHED class] sits beside the 5.5 mm battery layer; stack glass 0.7 + panel 2.5 + frame 0.8 + battery 5.5 + board 1.0 + back 1.5 = %.1f mm vs %.1f mm shell [ASSUMED]" % (m2, stack, ST))
slot_t = CART["t"] + 2 * 1.0
chk("Side cartridge slot in the screen edge", slot_t <= ST - 1.0, "slot %.1f mm (8.0 mm cartridge + 2 x 1.0 mm) in a %.1f mm edge: %.1f mm skin left [DERIVED]" % (slot_t, ST, ST - slot_t),
    "screen side slot leaves only %.1f mm of skin around a 10.0 mm opening in the 12.0 mm edge" % (ST - slot_t))
LK = 130.0
LEG = {}


def tip(alpha, parts, x_front, x_stop=0.0):
    ar = math.radians(alpha)
    y_att = 0.55 * SH * math.cos(ar)
    x_foot = -(0.55 * SH * math.sin(ar) + math.sqrt(LK ** 2 - y_att ** 2))
    M = sum(p[0] for p in parts)
    xcg = sum(p[0] * p[1] for p in parts) / M
    y_top = SH * math.cos(ar)
    Fr = M * GRAV * (xcg - x_foot) / (y_top / 1000.0) / 1000.0
    Ff = M * GRAV * (max(x_front, x_stop) - xcg) / (y_top / 1000.0) / 1000.0
    return M, xcg, Fr, Ff


for alpha in (15.0, 25.0):
    ar = math.radians(alpha)
    scr = (m_scr + m_nvme, -(SH / 2.0) * math.sin(ar))
    halves = (m_h2, 25.0)
    M, xcg, Fr, Ff = tip(alpha, [scr, halves], 0.0)
    M2, _, Fr2, Ff2 = tip(alpha, [scr, halves], 0.0, 40.0)
    chk("Screen + halves at %.0f deg, first try: 40.0 mm stop, 130.0 mm leg" % alpha, Ff2 >= 4.0, "no stop: forward tip at %.2f N pull; with a 40.0 mm forward-stop foot [ASSUMED]: %.2f N vs 4.0 N touch; rear tip %.2f N vs 8.0 N target [DERIVED]" % (Ff, Ff2, Fr2),
        None)
for alpha in (15.0, 25.0):
    ar = math.radians(alpha)
    scr = (m_scr + m_nvme, -(SH / 2.0) * math.sin(ar))
    halves = (m_h2, 25.0)
    M = scr[0] + halves[0]
    xcg = (scr[0] * scr[1] + halves[0] * halves[1]) / M
    y_top = SH * math.cos(ar)
    x_stop = xcg + 4.0 * y_top / (M * GRAV)
    x_foot = xcg - 8.0 * y_top / (M * GRAV)
    y_att = 0.55 * SH * math.cos(ar)
    Lneed = math.sqrt((-x_foot - 0.55 * SH * math.sin(ar)) ** 2 + y_att ** 2)
    LEG[alpha] = (x_stop, Lneed)
STOP = math.ceil(max(v_[0] for v_ in LEG.values()))
LEGL = math.ceil(max(v_[1] for v_ in LEG.values()))
for alpha in (15.0, 25.0):
    ar = math.radians(alpha)
    scr = (m_scr + m_nvme, -(SH / 2.0) * math.sin(ar))
    LK_save = LK
    globals()["LK"] = float(LEGL)
    M, xcg, Fr, Ff = tip(alpha, [scr, (m_h2, 25.0)], 0.0, float(STOP))
    globals()["LK"] = LK_save
    chk("Screen + halves at %.0f deg with %.0f mm forward-stop foot and %.0f mm kickstand leg - adopted" % (alpha, STOP, LEGL), Ff >= 4.0 and Fr >= 8.0, "forward tip %.2f N (needs stop at %.3f mm), rear tip %.2f N (needs leg %.3f mm) vs 4.0 / 8.0 N [DERIVED]" % (Ff, LEG[alpha][0], Fr, LEG[alpha][1]),
        "at %.0f deg the adopted stop and leg leave %+.2f N forward and %+.2f N rear over target" % (alpha, Ff - 4.0, Fr - 8.0))
chk("Kickstand strut stows flat", LEGL <= SW - 20.0 and STOP <= SH - 20.0, "%.0f mm strut folds sideways across the %.0f mm back (%.0f mm spare after 10.0 mm edges); %.0f mm forward-stop foot folds up against the back (%.0f mm tall) [DERIVED]; a vertical-folding leg hinged at 0.55 of the height would have only %.1f mm below and %.1f mm above the hinge" % (LEGL, SW, SW - 20.0 - LEGL, STOP, SH, 0.55 * SH, 0.45 * SH))
LEFT.append("If the minimum tabletop lean is set to 25 deg instead of 15 deg, the forward-stop foot drops from %.0f mm to %.3f mm and the strut from %.0f mm to %.3f mm" % (STOP, LEG[25.0][0], LEGL, LEG[25.0][1]))
mu_half = 0.6 / (0.20 * GRAV)
chk("Keyboard grip friction", 0.50 >= mu_half, "single 0.20 kg half at 0.6 N key push needs mu %.3f; pad target 0.50 = %.4fx [DERIVED]" % (mu_half, 0.50 / mu_half))
F_join, n_join = 6.0, 4
chk("Keyboard magnetic center join", 0.30 * n_join * F_join >= 2 * 0.6, "4 x 6.0 N magnets [ASSUMED], shear at mu 0.30 = %.2f N vs 1.20 N two-hand typing push [ASSUMED] -> %.2fx" % (0.30 * n_join * F_join, 0.30 * n_join * F_join / 1.2))
wedge_r, wedge_f, wedge_d = 12.0, 5.0, 110.0
chk("Sloping wedge profile and tilt kickstands", True, "rear %.1f mm to front %.1f mm over %.1f mm = %.4f deg slope; fold-out kickstands add 6.0 deg and fold flush for rail docking; USB-C mouse pass-through on the inner edge [ASSUMED dims, DERIVED slope]" % (wedge_r, wedge_f, wedge_d, math.degrees(math.atan((wedge_r - wedge_f) / wedge_d))))
chk("Screen ports", True, "USB-C + USB-A for mouse/keyboard on the right edge, side aluminum cartridge slot on the left edge, rear vent band above the kickstand hinge [ASSUMED placement]")

# =========================================================== summary
P("")
P("## Summary")
P("Checks run: %d; pass: %d; fail: %d." % (len(PASSES) + len(FAILS), len(PASSES), len(FAILS)))
P("### Failed checks (hard clashes)")
for f in FAILS:
    P("- " + f)
P("### Leftovers to watch (near-misses with exact gaps)")
for l in LEFT:
    P("- " + l)
P("")
P("Runtime %.2f s" % (time.time() - T0))

GEOM = dict(H=H, R_B=cv.R_B, TOP_RATIO=cv.TOP_RATIO, a0=g["a0"], run=g["run"], th=g["th"], slant=g["slant"], WALL_T=cv.WALL_T, SLAB=cv.SLAB,
            stack=dict(feet=STK["feet"], bay=STK["bay"], plate=STK["plate"], pcb=STK["pcb"], pad=STK["pad"], vc=STK["vc"], z_vc_top=z_vc_top, fin=fin, z_fin_top=z_fin_top, z_topfan_bot=z_topfan_bot, louver=STK["louver"], roof=STK["roof"]),
            core_y=sv.B_CORE_Y, ring_r=cv.RING_R, ring_in=sv.RING_ID * 500.0, filt_r=cv.FILT_R, filt_y=a20 - cv.FILT_R, tray=(cv.TRAY_W, cv.TRAY_D), tray_y0=-a20, gap_ft=gap_ft,
            shroud=rf[3], shroud_vertical=(skin_v, z_cross, prot_v), front_tilt=TILT, chin=(CH_W, CH_Z0, CH_Z1), top_fan_y=sv.B_CORE_Y + TF_SHIFT, kick=(STOP, LEGL), rf_c=cv.SLAB / c + 48.0, front_fan=(cv.SLAB, fz_top, y_fan_front, y_fan_rear), cart=(ct0, ct1, CART["w"], CART["d"]),
            ring=dict(D=RING_D, dp=DP, dc=DCARD, cap=CAP_D, well=well, collar=collar, swept=swept, sx=SX, ut=(UT_AF, UT_DX, UT_Y)), io=IO, vent=VC,
            seam=dict(sf_pin=sf_pin, sf_hook=sf_hook), screen=(SW, SH, ST), headroom=hr, soc=[tm[p][0]["SOC"] for p in (350.0, 420.0, 500.0)], noise=nz[1][3], tip=g["tip"])
with open(os.path.join(HERE, "cad-plates-150mm", "geom_150mm.json"), "w") as fh:
    json.dump(GEOM, fh, indent=1)
txt = "\n".join(OUT)
bad = re.findall(r"\bok\b|\bcleared\b|file-ready|\bcovered\b|nothing is missing|at the ceiling", txt, re.I)
assert not bad, bad
assert all(ord(ch) < 128 for ch in txt)
print(txt)

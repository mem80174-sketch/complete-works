#!/usr/bin/env python3
"""High-resolution dark-mode engineering cutaway diagram for #453 v2."""
import os, math, json
os.umask(0o077)
from PIL import Image, ImageDraw, ImageFont

W, H = 1600, 2650
img = Image.new("RGB", (W, H), "#0b1017")
d = ImageDraw.Draw(img)
FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
def f(sz, b=False): return ImageFont.truetype(FB if b else FR, sz)
def txt(xy, s, sz=24, col="#e6edf3", b=False, anchor="la"): d.text(xy, s, font=f(sz, b), fill=col, anchor=anchor)
def rbox(x0, y0, x1, y1, fill, edge, w=3, r=16): d.rounded_rectangle([x0, y0, x1, y1], radius=r, fill=fill, outline=edge, width=w)
def arrow(p0, p1, col, w=5, hd=16):
    d.line([p0, p1], fill=col, width=w)
    a = math.atan2(p1[1]-p0[1], p1[0]-p0[0])
    d.polygon([p1, (p1[0]-hd*math.cos(a-0.45), p1[1]-hd*math.sin(a-0.45)), (p1[0]-hd*math.cos(a+0.45), p1[1]-hd*math.sin(a+0.45))], fill=col)

# Header
txt((W//2, 34), "#453 v2  TIERED GRAPHITE-FREE STEEL FURNACE (FULL STEP 4)", 38, "#ffffff", True, "ma")
txt((W//2, 86), "Ship-Shell (#392) Nested Spherical Crucible + Double-Tilted Lock-and-Pour + Flipped Rocket Loop + Full Portfolio", 22, "#9fb3c8", False, "ma")
txt((W//2, 118), "Private Engineering Concept (Unfiled) | Zero Syldrun Commercial Savings | Strict Energy Conservation", 19, "#6e7f91", False, "ma")

# ---------------- SECTION 1: TOP PRE-SORT & ORIENTATION COMPARISON ----------------
rbox(36, 155, W-36, 420, "#141b24", "#30363d", 3)
txt((60, 172), "1. ORIENTATION & PRE-MELT PREP ( /  / -)", 25, "#58a6ff", True)
# Left box: Pre-melt prep
rbox(60, 215, 510, 395, "#1b2430", "#58a6ff", 2)
txt((285, 230), "Pre-Melt Solid Prep", 22, "#79c0ff", True, "ma")
for k, ln in enumerate(["1. Shred/grind scrap (incl. stripped", "   data-center racks as side stream)", "2. Shake + air + magnets (#246) + spin", "3. Briquette for tight EM coupling"]):
    txt((78, 266 + k*30), ln, 19, "#e6edf3")

# Middle box: Normal vs Flipped
rbox(535, 215, 1055, 395, "#1b2430", "#ffa657", 2)
txt((795, 230), "Flipped + Rocket Loop (-90u)", 20, "#ffa657", True, "ma")
for k, ln in enumerate(["• Al (750 C) & Cu (1,180 C) at BOTTOM -> drip", "  DOWNWARD AWAY from steel (ZERO Cu drop contam!)", "• Wider gaps -> 42% lower gas pressure drop", "• Top 1,600 C exhaust driven down via rocket duct", "• Hot steel hoist (15 m) = only 0.09 kWh/t!"]):
    txt((552, 264 + k*25), ln, 18, "#e6edf3")

# Right box: Stepped-Lateral Hybrid
rbox(1080, 215, W-60, 395, "#1b2430", "#7ee787", 2)
txt((1310, 230), "Stepped-Lateral Hybrid (Tier C/M)", 21, "#7ee787", True, "ma")
for k, ln in enumerate(["• Cu/Al terrace offset below steel", "• ZERO vertical Cu drip into steel", "• Natural rising exhaust sweep", "• No overhead hot-steel crane", "• Mid net: 479 kWh/t (vs 472 Flipped)"]):
    txt((1098, 264 + k*25), ln, 18, "#e6edf3")

# ---------------- SECTION 2: CORE CUTAWAY (#392 SHIP-SHELL + DOUBLE-TILTED LOCK-AND-POUR) ----------------
rbox(36, 445, W-36, 1345, "#111720", "#3b4758", 3)
txt((60, 462), "2. NESTED SHIP-SHELL (#392) SPHERICAL CRUCIBLE + DOUBLE-TILTED LOCK-AND-POUR (-)", 25, "#d2a8ff", True)

# Outer stationary gas-tight shell (rounded square/tank)
SX0, SY0, SX1, SY1 = 440, 520, 1160, 1210
rbox(SX0, SY0, SX1, SY1, "#18202c", "#79c0ff", 5, 40)
txt(((SX0+SX1)//2, SY0+18), "STATIONARY GAS-TIGHT OUTER SHELL (#392 / #145)", 22, "#79c0ff", True, "ma")
txt(((SX0+SX1)//2, SY0+46), "Holds fixed induction coils, Mobius busbars & seals (no flexing heavy leads)", 18, "#9fb3c8", False, "ma")

# Stationary induction coils on inner walls of outer shell (Fibonacci/phi spacing)
coil_ys = [640, 710, 795, 895, 1005]
for cy in coil_ys:
    d.ellipse([SX0+14, cy-18, SX0+52, cy+18], fill="#bc8cff", outline="#ffffff", width=2)
    d.ellipse([SX1-52, cy-18, SX1-14, cy+18], fill="#bc8cff", outline="#ffffff", width=2)

# Nested spherical inner crucible (constant air gap!)
CX, CY, CR = (SX0+SX1)//2, 882, 238
d.ellipse([CX-CR, CY-CR, CX+CR, CY+CR], fill="#5c1717", outline="#ff7b72", width=6)
# Inner self-healing / hex-tile lining ring
d.ellipse([CX-CR+14, CY-CR+14, CX+CR-14, CY+CR-14], fill="#6b1a1a", outline="#f2a33a", width=3)

# Molten steel + floating slag inside spherical crucible
# Clip-like draw using chord for bottom steel and band for slag
d.chord([CX-CR+18, CY-CR+18, CX+CR-18, CY+CR-18], 10, 170, fill="#d94826")
d.rectangle([CX-218, CY+10, CX+218, CY+54], fill="#b89872")
txt((CX, CY+20), "FLOATING SLAG (~3.0 g/cm3, 1,550 C)", 19, "#111111", True, "ma")
txt((CX, CY+98), "CLEAN LIQUID STEEL (~7.0 g/cm3)", 19, "#fff5eb", True, "ma")
txt((CX, CY+128), "1,600 C slow-cook + chaotic stir (#410)", 17, "#ffd8c2", False, "ma")
txt((CX, CY-170), "SPHERICAL INNER CRUCIBLE", 21, "#ffffff", True, "ma")
txt((CX, CY-142), "Min SA/V (-14.5% heat loss vs cyl)", 18, "#ffd8c2", False, "ma")
txt((CX, CY-115), "Constant EM air gap at +-45 deg tilt", 18, "#ffd8c2", False, "ma")

# Top non-graphite slag heater nozzle
d.polygon([(CX-22, SY0+74), (CX+22, SY0+74), (CX, SY0+106)], fill="#58a6ff")
txt((CX, SY0+109), "Top Slag Heater (oxy-fuel / plasma)", 17, "#79c0ff", True, "ma")

# Cooled external bearings & fail-safe lock underneath outer shell
d.arc([CX-250, CY+CR-45, CX+250, CY+CR+85], 18, 162, fill="#d2a8ff", width=8)
# Two-sided double-tilted bearing pads outside thermal shield
rbox(CX-278, CY+CR+18, CX-128, CY+CR+70, "#2b2140", "#d2a8ff", 3, 10)
txt((CX-203, CY+CR+31), "Hydrostatic /", 16, "#ffffff", True, "ma")
txt((CX-203, CY+CR+50), "Active Maglev", 16, "#d2a8ff", True, "ma")
rbox(CX+128, CY+CR+18, CX+278, CY+CR+70, "#2b2140", "#d2a8ff", 3, 10)
txt((CX+203, CY+CR+31), "Hydrostatic /", 16, "#ffffff", True, "ma")
txt((CX+203, CY+CR+50), "Active Maglev", 16, "#d2a8ff", True, "ma")
rbox(CX-114, CY+CR+22, CX+114, CY+CR+68, "#3b2314", "#ffa657", 3, 10)
txt((CX, CY+CR+37), "Fail-Safe Catcher Lock", 16, "#ffa657", True, "ma")

# Left callouts
rbox(56, 560, 405, 725, "#161f2b", "#bc8cff", 2)
txt((230, 574), "Chaos/Fib Coils & Mobius", 20, "#d2a8ff", True, "ma")
for k, ln in enumerate(["• Golden-ratio / Fibonacci coil", "  spacing breaks standing waves", "• Mobius-twisted busbar equalizes", "  AC skin-effect & cooling load", "• Aperiodic EM stir (#410-#437)"]):
    txt((72, 606 + k*22), ln, 17, "#e6edf3")

rbox(56, 750, 405, 955, "#161f2b", "#f2a33a", 2)
txt((230, 764), "Self-Healing & Anti-Stick", 20, "#f2a33a", True, "ma")
for k, ln in enumerate(["• Hex castable lining tiles (#72)", "• Thermal-breathing layers (#123)", "• Aqueduct self-heal glaze (#151)", "• Thin non-wetting coat (#239)", "• Multi-layer foil (#240): -30-60%", "  soak loss; saves $1-4.5/t (needs_sim)"]):
    txt((72, 796 + k*24), ln, 17, "#e6edf3")

rbox(56, 980, 405, 1185, "#161f2b", "#ff7b72", 2)
txt((230, 994), "Bearing Physics Check", 20, "#ff7b72", True, "ma")
for k, ln in enumerate(["• 150 t loaded vessel = 1.47 MN", "• Passive diamag: FAILS (>82 m2", "  of 10 T magnets; 1,600 C limit)", "• Hydrostatic (15 MPa): 0.098 m2!", "• Active EM (<80 C): 2.57 m2", "• Specialty g-kg EM lev = Tier P"]):
    txt((72, 1026 + k*24), ln, 17, "#e6edf3")

# Right callouts: Double-tilted lock-and-pour + Copper drip + Tap
rbox(1195, 560, W-56, 790, "#161f2b", "#b89872", 2)
txt((1370, 574), "Double-Tilted Lock & Pour", 20, "#e3c099", True, "ma")
for k, ln in enumerate(["• Two-sided tilted bearings naturally", "  tilt-spin as cradle rocks ()", "• Locks in place -> pours floating", "  slag out OPPOSITE downward side", "• Inside heated #392 shell: 127-734 s", "  window before freeze (PASS >60 s)", "• Golden-ratio oblate skim basin"]):
    txt((1210, 606 + k*24), ln, 17, "#e6edf3")
arrow((SX1-10, 740), (1192, 680), "#e3c099", 5)

rbox(1195, 815, W-56, 1020, "#161f2b", "#ff7b4a", 2)
txt((1370, 829), "Tier 2/3 Al & Cu Catch Pans", 20, "#ff7b4a", True, "ma")
for k, ln in enumerate(["• Conical/teardrop drip pans (+5.9%", "  SA/V, steep self-drainage)", "• Same lock-and-pour for Cu: 422-", "  3,254 s window to 1,085 C (PASS)", "• Pulsed-EM (#244) + ultrasonic", "  (#293) + gas blow-off knock-off"]):
    txt((1210, 861 + k*24), ln, 17, "#e6edf3")
arrow((SX1-10, 920), (1192, 920), "#ff7b4a", 5)

rbox(1195, 1045, W-56, 1210, "#161f2b", "#7ee787", 2)
txt((1370, 1059), "Rocket Down-Draft Loop", 20, "#7ee787", True, "ma")
for k, ln in enumerate(["• Catches 1,600 C top exhaust", "• Annular jacket drives gas down", "  to Cu/Al tiers (blower 2-5 kWh/t)", "• Beats Normal by ~4 kWh/t mid", "  with ZERO Cu drip contamination"]):
    txt((1210, 1091 + k*22), ln, 17, "#e6edf3")

txt((CX, 1295), "BOTTOM STEEL TAP -> Clean Low-Copper Liquid Steel to Ladle / Caster", 22, "#ff7b72", True, "ma")
arrow((CX, CY+CR+84), (CX, 1286), "#ff7b72", 6)

# ---------------- SECTION 3: INTEGRATED PORTFOLIO LOOPS ----------------
rbox(36, 1370, W-36, 1755, "#141b24", "#30363d", 3)
txt((60, 1388), "3. FULL PORTFOLIO CROSS-COMBINED LOOPS ( - ALL 453 ROWS MAPPED)", 25, "#7ee787", True)

boxes = [
 ("#451 Stack / Slag / Dust", "#7ee787", ["• Baghouse Zn (15-35%) + Fe", "• Stack CO2 slag mineralization", "  -> cement/blocks (#406/#407)", "• ZLD closed-loop water (#321)", "• Fail-open bypass damper"]),
 ("Engines & WHR (#319/#398)", "#ffa657", ["• ORC + TEG (#106/#379/#288)", "• Harvests leftover exhaust +", "  slag sensible heat (~44 kWh/t)", "• Strict Carnot-bounded 10-20%", "• Recovers 3.4 / 7.7 / 13.3 kWh/t"]),
 ("Battery & Fuel (#383/#3)", "#58a6ff", ["• #383 Battery+Cap hybrid store", "• Cuts EAF peaks 59-69%!", "• Wellspring (#3) + Dataplex", "  absorption cooling (16-36 kWh)", "• Off-peak H2/O2 (#32) & syngas"]),
 ("Shapes & Patterns (#21/#410)", "#d2a8ff", ["• Sphere: main steel crucible", "• Phi Oblate: slag pour basin", "• Phi Prolate: tower shells", "• Filleted Diamond-Cube: 45/55 deg pour", "• Mobius: busbars/HX ONLY"]),
]
bw = (W - 72 - 3*20) // 4
for i, (title, col, lns) in enumerate(boxes):
    x0 = 56 + i*(bw+20)
    rbox(x0, 1435, x0+bw, 1730, "#1b2430", col, 2)
    txt((x0+bw//2, 1452), title, 20, col, True, "ma")
    for k, ln in enumerate(lns):
        txt((x0+14, 1492 + k*42), ln, 18, "#e6edf3")

# ---------------- SECTION 4: SIDE-BY-SIDE BENCHMARK TABLE ----------------
rbox(36, 1780, W-36, 2280, "#141b24", "#58a6ff", 3)
txt((60, 1798), "4. HONEST FIRST-ORDER SIM: BASELINE AC EAF vs #453 v1 vs #453 v2 (worst / mid / best)", 25, "#58a6ff", True)

sim = json.load(open("/workspace/legal/09-new-ideas/tiered-graphite-free-steel-furnace-453/step4/SIM-RESULTS-453-V2.json"))
ct = sim["comparison_table"]
def tr(k, fmt="{:.1f}"): return " / ".join(fmt.format(ct[c][k]) for c in ("worst", "mid", "best"))

cols = [60, 560, 860, 1180]
hdrs = ["Metric (per tonne liquid steel)", "Baseline AC EAF", "#453 v1 (Original)", "#453 v2 (Full Step 4)"]
hy = 1850
d.rectangle([52, hy-6, W-52, hy+34], fill="#1f2d3d")
for x, h in zip(cols, hdrs): txt((x, hy), h, 21, "#ffffff", True)

trows = [
 ("Grid Electricity (kWh/t, net WHR)", tr("baseline_eaf_elec_kwh_t", "{:.0f}"), tr("v1_net_elec_kwh_t"), tr("v2_net_elec_kwh_t")),
 ("Supplemental Fuel (kWh/t)", "30-60 (chemical)", tr("v1_fuel_kwh_t"), tr("v2_fuel_kwh_t")),
 ("Net Primary Energy (kWh/t, floor 381)", "520 / 450 / 400+", "579 / 499 / 464", tr("v2_net_primary_kwh_t")),
 ("WHR Engine Elec Recovery (kWh/t)", "0", "2.1 / 4.4 / 7.2", tr("v2_whr_engine_elec_kwh_t")),
 ("Grid Peak Reduction vs EAF (%)", "0% (baseline)", tr("v1_peak_red_pct"), tr("v2_peak_red_pct")),
 ("Graphite Avoided (t/yr @ 1M t/yr)", "0 (burns 1.4-2.9 kg/t)", "1,400 / 1,700 / 2,900", "1,400 / 1,700 / 2,900"),
 ("Gross Benefit Before CapEx ($/t)", "$0 (baseline)", "$" + tr("v1_total_gross_usd_t", "{:.2f}"), "$" + tr("v2_total_gross_usd_t", "{:.2f}")),
 ("Conservative (Zn tolled) ($/t)", "$0", "$21.67 / 51.79 / 102.83", "$" + tr("v2_conservative_usd_t", "{:.2f}")),
 ("Gross Benefit @ 1M t/yr ($M/yr)", "$0", "$25.1 / 61.0 / 122.5M", "$" + tr("v2_total_gross_musd_yr_1Mt", "{:.1f}") + "M"),
]
for idx, (m, a, b, c) in enumerate(trows):
    ry = 1898 + idx*38
    if idx % 2 == 1: d.rectangle([52, ry-4, W-52, ry+30], fill="#18212c")
    txt((cols[0], ry), m, 19, "#e6edf3", idx >= 6)
    txt((cols[1], ry), a, 19, "#9fb3c8")
    txt((cols[2], ry), b, 19, "#ffd8c2")
    txt((cols[3], ry), c, 19, "#7ee787", True)

# ---------------- SECTION 5: BUILD TIERS ----------------
rbox(36, 2305, W-36, 2585, "#141b24", "#30363d", 3)
txt((60, 2322), "5. THREE BUILD TIERS (MULTIPLE OPTIONS PER TIER; ZERO SYLDRUN COMMERCIAL SAVINGS)", 24, "#ffa657", True)
tiers_txt = [
 ("Tier C (Commercial)", "#58a6ff", ["C1: EAF retrofit (#451 + #383 buffer)", "C2: 25-50 t/h modular induction mini-mill", "C3: Stepped-lateral hybrid + Dataplex park"]),
 ("Tier M (Middle / Heavy)", "#ffa657", ["M1: Multi-module #392 spherical crucible", "M2: Hydrostatic double-tilt lock-and-pour", "M3: Full #451 refinery + ORC/TEG + #123 lining"]),
 ("Tier P (Private / Top-End)", "#d2a8ff", ["P1: Flipped tower + rocket down-draft loop", "P2: Active EM bearings + pulsed-EM/US de-wet", "P3: Phi/chaos coils + Mobius HX + g-kg EM lev"]),
]
tw = (W - 72 - 2*20) // 3
for i, (tname, col, lns) in enumerate(tiers_txt):
    x0 = 56 + i*(tw+20)
    rbox(x0, 2368, x0+tw, 2562, "#1b2430", col, 2)
    txt((x0+tw//2, 2382), tname, 21, col, True, "ma")
    for k, ln in enumerate(lns):
        txt((x0+16, 2422 + k*40), ln, 18, "#e6edf3")

txt((W//2, 2608), "Pointer simulation only, not proof. Hot trials required for Cu de-wetting, slag wear, hot hoist, and MHD chaos stirring.", 19, "#6e7f91", False, "ma")

out = "/workspace/legal/09-new-ideas/tiered-graphite-free-steel-furnace-453/tiered_steel_furnace_v2_diagram.png"
img.save(out)
os.chmod(out, 0o600)
print("Saved diagram:", img.size)

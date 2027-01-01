#!/usr/bin/env python3
# Dark-mode, phone-friendly cutaway of #453 tiered graphite-free steel recovery furnace
import os
os.umask(0o077)
from PIL import Image, ImageDraw, ImageFont
W, H = 1440, 3400
img = Image.new("RGB", (W, H), "#0d1117")
d = ImageDraw.Draw(img)
FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
def f(sz, b=False): return ImageFont.truetype(FB if b else FR, sz)
def text(xy, s, sz=30, col="#e6edf3", b=False, anchor="la"): d.text(xy, s, font=f(sz, b), fill=col, anchor=anchor)
def box(x0, y0, x1, y1, fill, outline, w=4, r=18): d.rounded_rectangle([x0, y0, x1, y1], radius=r, fill=fill, outline=outline, width=w)
def arrow(p0, p1, col, w=7, head=22):
    d.line([p0, p1], fill=col, width=w)
    import math
    a = math.atan2(p1[1]-p0[1], p1[0]-p0[0])
    l = head
    pts = [p1, (p1[0]-l*math.cos(a-0.45), p1[1]-l*math.sin(a-0.45)), (p1[0]-l*math.cos(a+0.45), p1[1]-l*math.sin(a+0.45))]
    d.polygon(pts, fill=col)

# Title
text((W//2, 50), "#453  Tiered Graphite-Free Steel Recovery Furnace", 44, "#ffffff", True, "ma")
text((W//2, 118), "Cutaway: hotter going down, rising exhaust preheats upper tiers", 32, "#9fb3c8", False, "ma")
text((W//2, 162), "Private concept drawing - not filed", 26, "#6e7f91", False, "ma")

# ---------- Pre-melt prep ----------
py0, py1 = 215, 520
box(40, py0, W-40, py1, "#161b22", "#30363d", 3)
text((70, py0+18), "PRE-MELT PREP (solid scrap)", 34, "#58a6ff", True)
steps = [("Shred / grind /", "smash scrap"), ("Shake + air +", "magnets + spin"), ("Compress into", "dense briquettes")]
sx = 80
for i, (a, b) in enumerate(steps):
    x0 = 70 + i*440
    box(x0, py0+80, x0+380, py0+200, "#1f2937", "#58a6ff", 3)
    text((x0+190, py0+105), a, 30, "#e6edf3", True, "ma")
    text((x0+190, py0+148), b, 30, "#e6edf3", True, "ma")
    if i < 2: arrow((x0+385, py0+140), (x0+435, py0+140), "#58a6ff", 6)
text((70, py0+222), "Saves loose copper + aluminum before melting. Retired data-center racks = clean side stream.", 27, "#9fb3c8")

# ---------- Tower geometry ----------
TX0, TX1 = 380, 1060   # tower walls
top = 640
tiers = [
 dict(name="TIER 1", temp="~450-500 C", col="#2d4a22", edge="#7ee787",
      lines=["Coatings / organics vaporize", "-> captured from off-gas", "Lead / tin melt (327 C / 232 C)", "Zinc mostly leaves as vapor", "-> caught later in baghouse"]),
 dict(name="TIER 2", temp="~750 C", col="#5a3a12", edge="#f2a33a",
      lines=["Aluminum melts (660 C)", "drains out trough #1", "Slow tumble rolls scrap so", "aluminum runs off"]),
 dict(name="TIER 3", temp="~1,180 C", col="#6b2a12", edge="#ff7b4a",
      lines=["Copper melts (1,085 C); steel", "stays solid (melts ~1,450 C)", "Sloped perforated grate", "Rock / slow spin + gas blow-off", "+ ultrasonic or pulsed-EM", "knock off clinging droplets"]),
 dict(name="BOTTOM", temp="~1,550-1,600 C", col="#6e1414", edge="#ff4d4d",
      lines=["Graphite-free induction bath", "No electrodes, smooth power", "Slag melts (~1,300-1,450 C)", "and floats on steel", "Rocking cradle / near-180 glide", "or low spin skims slag off", "Slow-cook soak: inclusions", "float up -> cleaner steel"]),
]
heights = [330, 300, 440, 520]
# feed arrow from prep
arrow((W//2, py1+5), (W//2, top-8), "#58a6ff", 8)
text((W//2+20, py1+30), "briquettes in", 26, "#58a6ff")

y = top
outs_right = []
for i, t in enumerate(tiers):
    h = heights[i]
    box(TX0, y, TX1, y+h, t["col"], t["edge"], 5, 10)
    text(((TX0+TX1)//2, y+16), f"{t['name']}   {t['temp']}", 36, "#ffffff", True, "ma")
    yy = y + 72
    for ln in t["lines"]:
        text((TX0+28, yy), ln, 27, "#f0f3f6"); yy += 38
    t["y0"], t["y1"] = y, y+h
    y += h + 14

# rising exhaust arrows inside? put on left side of tower
ex_x = TX0 - 40
arrow((ex_x, tiers[3]["y1"]-40), (ex_x, tiers[0]["y0"]-30), "#ffa657", 8)
text((ex_x-10, tiers[3]["y1"]+10), "", 20)
# left label vertical
lab = Image.new("RGBA", (900, 50), (0, 0, 0, 0))
ld = ImageDraw.Draw(lab)
ld.text((0, 0), "rising hot inert exhaust preheats upper tiers", font=f(28, True), fill="#ffa657")
lab = lab.rotate(90, expand=True)
img.paste(lab, (200, tiers[1]["y0"]+40), lab)

# off-gas capture at top-left
box(40, top-0, 300, top+190, "#161b22", "#ffa657", 3)
text((170, top+14), "OFF-GAS +", 28, "#ffa657", True, "ma")
text((170, top+50), "COATINGS", 28, "#ffa657", True, "ma")
text((170, top+86), "CAPTURE", 28, "#ffa657", True, "ma")
text((170, top+128), "Zn vapor ->", 24, "#e6edf3", False, "ma")
text((170, top+156), "baghouse dust", 24, "#e6edf3", False, "ma")
arrow((TX0-4, top+90), (305, top+90), "#ffa657", 6)

# right outputs
def outbox(yc, title, sub, col):
    x0, x1 = 1100, 1400
    box(x0, yc-70, x1, yc+70, "#161b22", col, 3)
    text(((x0+x1)//2, yc-52), title, 28, col, True, "ma")
    for k, s in enumerate(sub):
        text(((x0+x1)//2, yc-12+k*32), s, 24, "#e6edf3", False, "ma")
    arrow((TX1+4, yc), (x0-4, yc), col, 6)

t2 = tiers[1]; outbox((t2["y0"]+t2["y1"])//2, "ALUMINUM OUT", ["trough #1", "recovered metal"], "#f2a33a")
t3 = tiers[2]
# grate in tier 3
gy = t3["y0"] + 330
d.line([(TX0+20, gy-20), (TX1-20, gy+20)], fill="#ffd7c2", width=8)
for gx in range(TX0+60, TX1-40, 60):
    yy = gy-20 + (gx-(TX0+20)) * 40 / (TX1-TX0-40)
    d.line([(gx, yy+6), (gx-6, yy+34)], fill="#ff7b4a", width=5)
text((TX0+30, gy+40), "sloped grate: Cu drips down", 24, "#ffd7c2")
outbox(t3["y1"]-60, "COPPER DRIP OUT", ["bottom trough #2", "-> outdoor copper feed"], "#ff7b4a")

b = tiers[3]
# induction coils on sides of bottom tier
for cy in range(b["y0"]+90, b["y1"]-120, 50):
    d.arc([TX0-26, cy, TX0+10, cy+36], 90, 270, fill="#d2a8ff", width=7)
    d.arc([TX1-10, cy, TX1+26, cy+36], 270, 90, fill="#d2a8ff", width=7)
text((TX0+28, b["y1"]-92), "induction coils outside wall", 25, "#d2a8ff", True)
# bath layers
bl_top = b["y1"]-250; 
# slag layer
d.rectangle([TX0+14, b["y1"]-150, TX1-14, b["y1"]-118], fill="#a3876a")
d.rectangle([TX0+14, b["y1"]-118, TX1-14, b["y1"]-14], fill="#c9482b")
text(((TX0+TX1)//2, b["y1"]-146), "slag (floats)", 24, "#1a1a1a", True, "ma")
text(((TX0+TX1)//2, b["y1"]-80), "clean liquid steel", 26, "#fff0e6", True, "ma")
# top slag heater symbol
d.polygon([(TX1-40, b["y0"]+14), (TX1-12, b["y0"]+14), (TX1-26, b["y0"]+44)], fill="#79c0ff")  # top slag heater nozzle, right of title
# cradle arc under bottom
cy0 = b["y1"] + 8
d.arc([TX0+60, cy0-60, TX1-60, cy0+90], 20, 160, fill="#d2a8ff", width=8)
text(((TX0+TX1)//2, cy0+96), "rocking cradle / near-180 glide / low spin", 26, "#d2a8ff", True, "ma")

outbox(b["y0"]+150, "TOP SLAG HEATER", ["plasma / oxy-fuel /", "heated ceramic crown", "(no graphite)"], "#79c0ff")
outbox(b["y1"]-40, "SLAG OUT (top)", ["#451-style refinery:", "CO2 mineralization", "cement / blocks"], "#a3876a")

# steel tap
ty = cy0 + 100
arrow(((TX0+TX1)//2, cy0+135), ((TX0+TX1)//2, ty+80), "#ff4d4d", 8)
text(((TX0+TX1)//2, ty+90), "clean steel tapped to ladle / caster", 28, "#ff7b4a", True, "ma")

# ---------- refinery + data center strip ----------
ry0 = ty + 150
box(40, ry0, W-40, ry0+330, "#161b22", "#30363d", 3)
text((70, ry0+16), "STACK / SLAG / DUST REFINERY  (#451 idea applied to steel)", 32, "#7ee787", True)
items = [("Baghouse dust", "zinc 15-35% + iron", "recovered; avoids", "hazard fee"),
         ("Slag + stack CO2", "mineralized slag", "-> cement,", "aggregate, blocks"),
         ("Leftover exhaust", "ORC power or", "absorption chiller", "for data center")]
for i, it in enumerate(items):
    x0 = 70 + i*440
    box(x0, ry0+75, x0+410, ry0+250, "#1f2937", "#7ee787", 3)
    for k, s in enumerate(it):
        text((x0+205, ry0+90+k*38), s, 27, "#e6edf3", k == 0, "ma")
text((70, ry0+270), "Optional: data center city + steel plant, isolated feeds / battery buffer (#383), mill heat cools compute.", 26, "#9fb3c8")

# legend / numbers
ly = ry0 + 360
box(40, ly, W-40, ly+250, "#161b22", "#30363d", 3)
text((70, ly+16), "FIRST-ORDER SIM (mid case, per tonne liquid steel)", 32, "#58a6ff", True)
m = None
import json
sim = json.load(open("/workspace/legal/09-new-ideas/tiered-graphite-free-steel-furnace-453/step4/SIM-RESULTS-453.json"))
def trip(fn): return " / ".join((f"{fn(sim[c]):,.0f}" if isinstance(fn(sim[c]), float) else str(fn(sim[c]))) for c in ("worst", "mid", "best"))
lines = [
 "Theoretical floor to melt cold steel: ~%.0f kWh/t" % sim["mid"]["energy"]["theoretical_floor_kwh_t_cold_to_1600C"],
 "Electricity used (worst/mid/best): " + trip(lambda s: round(s["energy"]["net_electric_after_whr_kwh_t"])) + " kWh/t  vs EAF 520/450/400",
 "Fuel for upper tiers + slag heater: " + trip(lambda s: round(s["energy"]["fuel_total_kwh_t"])) + " kWh/t (rising heat alone is not enough)",
 "Graphite avoided: " + trip(lambda s: s["economics_usd_per_t"]["graphite_avoided_t_per_yr"]) + " t/yr",
 "Total benefit: $" + trip(lambda s: round(s["economics_usd_per_t"]["total_benefit_per_t"])) + " per t (gross, before capital cost)",
]
for k, s in enumerate(lines):
    text((70, ly+66+k*36), s, 26, "#e6edf3")
text((W//2, ly+270), "Pointer sim only, not proof. Copper cling and zinc path need hot trials.", 24, "#6e7f91", False, "ma")

img = img.crop((0, 0, W, min(H, ly+330)))
out = "/workspace/legal/09-new-ideas/tiered-graphite-free-steel-furnace-453/tiered_steel_furnace_diagram.png"
img.save(out)
os.chmod(out, 0o600)
print(img.size)

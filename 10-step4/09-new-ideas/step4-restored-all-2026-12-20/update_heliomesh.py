import os, re, json, math, hashlib
from pathlib import Path
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph
from pypdf import PdfReader, PdfWriter

OUT = Path("/workspace/legal/heliomesh-us-provisional-2026-12-20")
SPEC_MD = OUT / "01-MYSTERIUM-HELIOMESH-001-SPECIFICATION.md"
orig_md = SPEC_MD.read_text(encoding="utf-8")

if "PART VIII:" not in orig_md:
    restored_md = """
---

## PART VIII: SOLAR-ELECTRIC ORBITAL DELIVERY SPACE TUGS AND COOPERATIVE DISTRESS-BEACON TRICKLE-CHARGING (FIG. 17)

### 8.1 Technical Problem and Propellant-Mass Advantage
Delivering heavy orbital power-relay hubs, reflector segments, and lunar-transfer cargo from low Earth orbit (LEO) to geostationary orbit (GEO) or cislunar staging orbits using conventional chemical upper stages requires roughly 2.2 to 3.6 kilograms of chemical propellant per kilogram of delivered payload. A reusable solar-electric propulsion (SEP) orbital delivery space tug (1700) uses high-specific-impulse electric thrusters (Hall-effect or gridded ion engines operating at 1,800 to 3,000 seconds specific impulse) to reduce propellant mass to approximately 0.22 to 0.49 kilograms of propellant per kilogram of payload, enabling up to nine times fewer heavy-lift launches for constellation deployment and resupply.

### 8.2 Structural Architecture, Beamed-Power Charging, and Cooperative Distress Rescue
Referring to FIG. 17, the orbital delivery space tug (1700) comprises a rigid hexagonal central bus chassis (1710) housing pressurized xenon or krypton propellant tanks (1720), a power processing and conditioning unit (1730) incorporating radiation-hardened vacuum-channel control circuitry (1900), twin deployable high-efficiency photovoltaic solar wings (1740) mounted on dual-axis tracking gimbals, a cluster of gimbaled Hall-effect or ion thrusters (1750) at the aft bulkhead, and a forward universal docking and payload-berthing adapter (1760) compatible with HelioMesh hub interfaces. In a cooperative emergency-rescue mode, an orbital hub or tug (1700) provides strictly low-flux, eye-safe and hardware-safe optical trickle-charging illumination to a disabled friendly spacecraft only upon receipt of an owner-authorized cryptographic opt-in or international orbital distress beacon, reviving depleted batteries so the disabled spacecraft can regain attitude control and safe docking.

### 8.3 Step-by-Step Assembly Sequence (Part VIII)
1. Fabricate hexagonal aluminum-lithium central bus chassis (1710) with internal shear webs and thermal radiator faces.
2. Install composite-overwrapped propellant tanks (1720) with dual-redundant isolation valves and mass-flow controllers.
3. Mount power processing unit (1730) on the thermal bus plate and wire high-voltage DC buses to aft thruster gimbal mounts.
4. Bolt and align Hall-effect/ion thruster cluster (1750) with cathode neutralizers and verify plume clearance angles.
5. Attach folded deployable solar wings (1740) to lateral rotary drive assemblies and install forward universal docking adapter (1760) with optical rendezvous sensors.
6. Perform vacuum chamber thruster hot-fire, gimbal sweep, distress-beacon verification, and docking-latch proof testing prior to fairing integration.

---

## PART IX: LUNAR POLAR ICE-TO-WATER/OXYGEN ISRU AND ENCLOSED SOLAR-THERMAL REGOLITH SINTERING (FIG. 18)

### 9.1 Technical Problem and Closed-Loop Life-Support and Construction Supply
Transporting potable water, breathable oxygen, and structural shielding bricks from Earth to a lunar polar power hub, crew haven, or mobile aid unit imposes severe launch-mass penalties. Permanently shadowed craters at the lunar poles harbor water-ice-bearing regolith that can be converted in situ into purified water, breathable oxygen, hydrogen fuel, and sintered regolith radiation-shielding blocks using continuous power delivered from the elevated Lunar Father Hub.

### 9.2 Structural Architecture and Enclosed Sintering Furnace
Referring to FIG. 18, the lunar polar ice-to-water, oxygen, and regolith-sintering in-situ resource utilization (ISRU) station (1800) comprises a deployable thermal/microwave extraction hood (1810) positioned over ice-bearing polar regolith inside or along the rim of a shadowed crater, an insulated vapor-transfer conduit (1820) leading to a cold-trap vapor condenser and melt tank (1830), a multi-stage filtration and deionization purification manifold (1840), a proton-exchange-membrane (PEM) or solid-oxide water electrolyzer stack (1850) powered by a dedicated beamed-power receiver interface from the Lunar Father Hub, and separate insulated storage vessels (1860) for potable water, compressed breathable oxygen, and hydrogen fuel. The extraction hood (1810) further incorporates an enclosed, mechanically shuttered solar-thermal regolith sintering chamber that concentrates benign optical heat strictly onto dry surface regolith inside the grounded enclosure to fuse interlocking construction bricks and landing-pad tiles, with mechanical interlocks preventing any unenclosed or off-surface projection. At 50 kilowatts continuous electrical input, the station processes approximately 150 kilograms of water per day, yielding roughly 135 kilograms of breathable oxygen per day.

### 9.3 Step-by-Step Assembly Sequence (Part IX)
1. Deploy thermal/microwave extraction and enclosed sintering hood (1810) onto surveyed polar regolith and anchor perimeter skirt seals.
2. Connect heated insulated vapor conduit (1820) between the extraction hood outlet and cold-trap condenser tank (1830).
3. Plumb melt-water output from condenser (1830) through multi-stage particulate, charcoal, and ion-exchange purification manifold (1840).
4. Mate purified water feed to electrolyzer stack (1850) and connect DC power bus from the local hub beamed-power receiver.
5. Connect oxygen, hydrogen, and potable-water outlets to pressure-regulated insulated storage vessels (1860) with quick-disconnect umbilicals for crew havens and aid units.
6. Pressure-test all cryogenic/fluid joints, verify enclosed sintering shutter interlocks, and run an initial thermal-extraction and electrolysis commissioning cycle.

---

## PART X: RADIATION-HARDENED NANOSCALE VACUUM-CHANNEL CONTROL ELECTRONICS (FIG. 19)

### 10.1 Technical Problem and Space-Radiation Immunity
Conventional solid-state silicon CMOS transistors used in orbital beam-steering controllers, power inverters, and space-tug avionics suffer from total ionizing dose (TID) threshold shifts, single-event upsets (SEU), and electromagnetic pulse (EMP) latch-up due to charge trapping in semiconductor crystal lattices and gate oxides. Modern nanoscale vacuum-channel transistors replace the solid semiconductor channel with a sub-100-nanometer vacuum gap in which ballistic electrons traverse from emitter to collector in tens of femtoseconds without lattice scattering or charge-trapping degradation.

### 10.2 Structural Architecture and Integration into Orbital Control Lanes
Referring to FIG. 19, a radiation-hardened vacuum-channel control module (1900) comprises an insulating silicon-carbide or high-purity oxide substrate (1910), a micro-fabricated field-emission cathode emitter tip (1920), an electrically isolated planar or surround-gate control electrode (1930) separated by a nanoscale vacuum channel (1940) of approximately 20 to 80 nanometers, a refractory-metal anode collector (1950), and a hermetic wafer-level encapsulation lid (1960) maintaining internal vacuum across launch and orbital thermal cycles. Arrays of these devices form radiation-hardened beam-pointing interlocks, safety-shutter watchdogs, and high-frequency power-switching drivers inside HelioMesh orbital hubs, lunar relays, and solar-electric tugs, maintaining deterministic fail-safe shutdown even during severe solar particle events.

### 10.3 Step-by-Step Assembly Sequence (Part X)
1. Prepare and clean silicon-carbide or thermally grown silicon-dioxide substrate wafer (1910).
2. Pattern and etch sharp refractory-metal or doped-SiC cathode emitter tip (1920) and opposing anode collector (1950) separated by a 20 to 80 nanometer sacrificial gap.
3. Deposit and pattern insulated gate control electrode (1930) adjacent to the emitter-collector gap.
4. Selectively etch the sacrificial dielectric to release the open nanoscale vacuum channel (1940).
5. Bond hermetic wafer-level encapsulation lid (1960) under high vacuum with integrated getter film.
6. Dice, wire-bond into ceramic space-grade packages, and burn-in test under ionizing radiation and thermal-vacuum cycling before mounting onto hub and tug controller boards.

---

## PART XI: EARLIER VERSIONS AND REVISION RECORD (PRESERVED WITHOUT DELETION)
Earlier working versions of this provisional specification (pre-expansion 16-sheet draft of December 20, 2026 covering Parts I through VII, numerals 100 through 1660, and earlier orbital power-relay notes) are preserved in full in the owner private backup archive without deletion. Parts VIII, IX, and X above expand the disclosure with standalone modular sections for solar-electric orbital delivery tugs and cooperative distress-beacon trickle-charging (1700-1760), lunar polar ice-to-water/oxygen ISRU and enclosed solar-thermal regolith sintering (1800-1860), and radiation-hardened nanoscale vacuum-channel control electronics (1900-1960), together with upgraded mechanical and structural drawing views across all nineteen drawing sheets (FIG. 1 through FIG. 19).

### Complete Reference Numeral Additions (Parts VIII through X)
- 1700: Solar-electric orbital delivery space tug
- 1710: Hexagonal central bus chassis
- 1720: Pressurized xenon/krypton propellant tanks
- 1730: Power processing and conditioning unit
- 1740: Deployable photovoltaic solar wings
- 1750: Gimbaled Hall-effect / ion thruster cluster
- 1760: Forward universal docking and payload-berthing adapter
- 1800: Lunar polar ice-to-water, oxygen, and enclosed regolith-sintering ISRU station
- 1810: Thermal/microwave extraction and enclosed solar-thermal sintering hood
- 1820: Insulated vapor-transfer conduit
- 1830: Cold-trap vapor condenser and melt tank
- 1840: Multi-stage water filtration and purification manifold
- 1850: Water electrolyzer stack (PEM/SOEC)
- 1860: Insulated potable-water, oxygen, and hydrogen storage vessels
- 1900: Radiation-hardened nanoscale vacuum-channel control module
- 1910: Silicon-carbide / oxide insulating substrate
- 1920: Field-emission cathode emitter tip
- 1930: Isolated gate control electrode
- 1940: Nanoscale vacuum channel (20-80 nm gap)
- 1950: Refractory-metal anode collector
- 1960: Hermetic wafer-level encapsulation lid
"""
    new_md = (orig_md.rstrip() + "\n" + restored_md).replace("\u2014", " - ").replace("\u2013", "-")
    SPEC_MD.write_text(new_md, encoding="utf-8")
else:
    new_md = orig_md

spec_pdf = OUT / "01-MYSTERIUM-HELIOMESH-001-SPECIFICATION.pdf"
styles = getSampleStyleSheet()
st_title = ParagraphStyle("T", parent=styles["Heading1"], fontName="Times-Bold", fontSize=13, leading=16, alignment=1, spaceAfter=10)
st_h1 = ParagraphStyle("H1", parent=styles["Heading2"], fontName="Times-Bold", fontSize=11, leading=14, spaceBefore=10, spaceAfter=4)
st_h2 = ParagraphStyle("H2", parent=styles["Heading3"], fontName="Times-Bold", fontSize=10, leading=13, spaceBefore=7, spaceAfter=3)
st_body = ParagraphStyle("B", parent=styles["Normal"], fontName="Times-Roman", fontSize=10, leading=13.5, spaceAfter=4)
story = []
def esc(s): return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
pnum = 1
for line in new_md.splitlines():
    s = line.strip()
    if not s or s == "---": continue
    if s.startswith("# "): story.append(Paragraph(esc(s[2:]), st_title))
    elif s.startswith("## "): story.append(Paragraph(esc(s[3:]), st_h1))
    elif s.startswith("### "): story.append(Paragraph(esc(s[4:]), st_h2))
    elif s.startswith("- ") or re.match(r"^\d+\.\s", s): story.append(Paragraph(esc(s), st_body))
    else:
        story.append(Paragraph(f"[{pnum:04d}] " + esc(s), st_body))
        pnum += 1
def on_page(c, doc):
    c.saveState(); c.setFont("Times-Roman", 9); c.drawCentredString(letter[0]/2, 36, f"{doc.page}"); c.restoreState()
SimpleDocTemplate(str(spec_pdf), pagesize=letter, leftMargin=72, rightMargin=72, topMargin=72, bottomMargin=72).build(story, onFirstPage=on_page, onLaterPages=on_page)

spec_nums = set(re.findall(r"^\|\s*(\d{3,4})\s*\|", new_md, re.M)) | set(re.findall(r"^-\s+(\d{3,4}):", new_md, re.M))
draw_pdf = OUT / "02-MYSTERIUM-HELIOMESH-001-DRAWINGS.pdf"
c = canvas.Canvas(str(draw_pdf), pagesize=letter)
W, H = letter
drawn_nums = set()

def hdr(sheet, total, fig_label):
    c.setStrokeColor(colors.black); c.setFillColor(colors.black); c.setLineWidth(1.0)
    c.setFont("Helvetica-Bold", 11); c.drawCentredString(W/2, H - 46, f"{sheet}/{total}")
    c.setFont("Helvetica-Bold", 12); c.drawCentredString(W/2, 54, fig_label)

def leader(x1, y1, x2, y2, num):
    drawn_nums.add(str(num))
    c.saveState(); c.setLineWidth(0.75); c.line(x1, y1, x2, y2); c.circle(x1, y1, 2.0, fill=1, stroke=0)
    c.setFont("Helvetica-Bold", 9.5); tx = x2 + (4 if x2 >= x1 else -24); c.drawString(tx, y2 - 3, str(num)); c.restoreState()

def draw_truss(x1, y1, x2, y2, bays=6, depth=14):
    c.saveState(); c.setLineWidth(0.9)
    dx, dy = (x2 - x1) / bays, (y2 - y1) / bays
    L = math.hypot(x2 - x1, y2 - y1) or 1
    nx, ny = -(y2 - y1) / L * depth / 2, (x2 - x1) / L * depth / 2
    c.line(x1+nx, y1+ny, x2+nx, y2+ny); c.line(x1-nx, y1-ny, x2-nx, y2-ny)
    for i in range(bays):
        ax, ay = x1+i*dx, y1+i*dy; bx, by = x1+(i+1)*dx, y1+(i+1)*dy
        c.line(ax+nx, ay+ny, bx-nx, by-ny) if i%2==0 else c.line(ax-nx, ay-ny, bx+nx, by+ny)
        c.line(ax+nx, ay+ny, ax-nx, ay-ny)
    c.line(x2+nx, y2+ny, x2-nx, y2-ny); c.restoreState()

def draw_solar_wing(x, y, w, h, cols=6, rows=3):
    c.saveState(); c.setLineWidth(1.1); c.rect(x, y, w, h); c.setLineWidth(0.45)
    for i in range(1, cols): c.line(x+i*w/cols, y, x+i*w/cols, y+h)
    for j in range(1, rows): c.line(x, y+j*h/rows, x+w, y+j*h/rows)
    c.restoreState()

def draw_parabolic_dish(cx, cy, r, angle_deg=0):
    c.saveState(); c.translate(cx, cy); c.rotate(angle_deg); c.setLineWidth(1.5)
    p = c.beginPath()
    for i in range(21):
        t = -1 + 2*i/20; px, py = (t*t)*(r*0.35), t*r
        p.moveTo(px, py) if i == 0 else p.lineTo(px, py)
    c.drawPath(p); c.setLineWidth(0.7)
    for t in (-0.7, -0.35, 0, 0.35, 0.7):
        px, py = (t*t)*(r*0.35), t*r; c.line(px, py, px-12, py*0.85)
    c.line(r*0.35, r, r*0.75, 0); c.line(r*0.35, -r, r*0.75, 0); c.circle(r*0.75, 0, 5); c.restoreState()

def draw_hex(cx, cy, r, lw=1.3):
    c.saveState(); c.setLineWidth(lw); p = c.beginPath()
    for i in range(6):
        a = math.radians(60*i + 30); px, py = cx+r*math.cos(a), cy+r*math.sin(a)
        p.moveTo(px, py) if i == 0 else p.lineTo(px, py)
    p.close(); c.drawPath(p); c.restoreState()

def draw_cylinder(x, y, w, h, lw=1.2):
    c.saveState(); c.setLineWidth(lw); c.line(x, y+10, x, y+h-10); c.line(x+w, y+10, x+w, y+h-10)
    c.ellipse(x, y+h-18, x+w, y+h, stroke=1, fill=0); c.arc(x, y, x+w, y+18, 180, 180)
    c.setDash(3, 2); c.arc(x, y, x+w, y+18, 0, 180); c.restoreState()

def draw_fins(x, y, w, h, count=10):
    c.saveState(); c.setLineWidth(0.75); c.rect(x, y, w, h)
    for i in range(1, count): c.line(x+i*w/count, y, x+i*w/count, y+h)
    c.restoreState()

TOTAL = 19
by_hundred = {}
for n in sorted(spec_nums, key=lambda x: int(x)):
    by_hundred.setdefault(int(n) // 100, []).append(n)

hdr(1, TOTAL, "FIG. 1")
c.setLineWidth(1.6); c.circle(130, 420, 38)
for a in range(0, 360, 20):
    rad = math.radians(a); c.line(130+42*math.cos(rad), 420+42*math.sin(rad), 130+52*math.cos(rad), 420+52*math.sin(rad))
c.setDash(4, 3); c.setLineWidth(0.8); c.arc(-80, 170, 420, 670, -45, 90); c.arc(-40, 130, 500, 710, -40, 80); c.setDash()
c.setLineWidth(1.4); c.circle(420, 420, 34); c.setDash(2, 2); c.circle(420, 420, 68); c.setDash(); c.circle(510, 520, 15)
for nx, ny in [(270,480),(270,360),(355,420),(420,488),(420,352),(488,420),(510,550)]:
    draw_hex(nx, ny, 8, 1.0); c.line(nx-16, ny, nx-8, ny); c.line(nx+8, ny, nx+16, ny)
c.setLineWidth(0.9); c.setDash(5, 2)
c.line(180,420,262,480); c.line(180,420,262,360); c.line(278,480,412,488); c.line(278,360,412,352); c.line(428,488,502,546); c.line(420,480,420,454)
c.setDash()
pts1 = [(130,458,110,530),(270,488,235,560),(355,428,330,515),(420,454,385,585),(488,420,540,440),(510,535,545,570),(270,352,235,285),(420,352,455,275),(330,455,310,610),(420,420,535,360)]
for idx, n in enumerate(by_hundred.get(1, [])):
    x1, y1, x2, y2 = pts1[idx % len(pts1)]
    leader(x1, y1, x2 + (idx // len(pts1))*18, y2 - (idx // len(pts1))*18, n)
c.showPage()

sheet_geoms = {2:("FIG. 2","solar_hub"),3:("FIG. 3","parabolic_beam"),4:("FIG. 4","interlock_turret"),5:("FIG. 5","rectenna_mast"),6:("FIG. 6","suspended_mesh"),7:("FIG. 7","shelter_cutaway"),8:("FIG. 8","lunar_hub"),9:("FIG. 9","aid_rover"),10:("FIG. 10","thermal_loop"),11:("FIG. 11","phase_array"),12:("FIG. 12","storage_bank"),13:("FIG. 13","beacon_mesh"),14:("FIG. 14","cryo_radiator"),15:("FIG. 15","orbital_dock"),16:("FIG. 16","grid_substation")}
for s_idx in range(2, 17):
    fig_lbl, gtype = sheet_geoms[s_idx]
    hdr(s_idx, TOTAL, fig_lbl)
    nums = by_hundred.get(s_idx, [])
    anchors = []
    if gtype == "solar_hub":
        draw_hex(306,430,62,1.5); draw_hex(306,430,44,0.8); draw_solar_wing(90,390,150,80,6,3); draw_solar_wing(372,390,150,80,6,3)
        draw_truss(240,430,262,430,3,12); draw_truss(350,430,372,430,3,12); draw_parabolic_dish(306,315,48,-90); draw_fins(266,510,80,42,12)
        anchors = [(306,430),(165,430),(447,430),(306,315),(306,530),(250,430),(360,430),(306,474),(306,386)]
    elif gtype == "parabolic_beam":
        draw_parabolic_dish(165,430,85,0); draw_parabolic_dish(455,430,75,180); c.setDash(4,3); c.line(230,470,395,465); c.line(230,390,395,395); c.setDash()
        draw_truss(145,320,185,320,4,14); draw_truss(435,330,475,330,4,14); c.circle(310,430,22); c.line(292,430,328,430); c.line(310,412,310,448)
        anchors = [(165,430),(228,430),(310,430),(395,430),(455,430),(165,320),(455,330),(310,468),(310,392)]
    elif gtype == "interlock_turret":
        c.setLineWidth(1.5); c.circle(306,440,82); c.circle(306,440,62)
        for a in range(0,360,45): rad=math.radians(a); c.line(306+62*math.cos(rad),440+62*math.sin(rad),306+82*math.cos(rad),440+82*math.sin(rad))
        for a in range(0,360,60): rad=math.radians(a); rad2=math.radians(a+35); c.line(306+22*math.cos(rad),440+22*math.sin(rad),306+60*math.cos(rad2),440+60*math.sin(rad2))
        c.setLineWidth(1.2); c.rect(240,260,132,65); draw_truss(270,325,270,360,3,12); draw_truss(342,325,342,360,3,12)
        anchors = [(306,440),(306,522),(370,440),(242,440),(306,292),(270,342),(342,342),(345,485),(265,395)]
    elif gtype == "rectenna_mast":
        c.setLineWidth(1.5); c.line(90,220,520,220)
        for hx in range(100,520,16): c.line(hx,220,hx-8,210)
        draw_truss(306,220,306,490,12,22); c.setLineWidth(0.8); c.line(306,460,135,220); c.line(306,460,477,220); c.line(306,360,195,220); c.line(306,360,417,220)
        draw_solar_wing(186,490,240,56,12,3); c.setLineWidth(1.2); c.rect(345,220,82,46)
        anchors = [(306,518),(306,360),(180,300),(430,300),(386,243),(220,518),(390,518),(306,220)]
    elif gtype == "suspended_mesh":
        c.setLineWidth(1.4); c.line(80,230,530,230); draw_truss(120,230,120,480,10,16); draw_truss(490,230,490,480,10,16)
        p = c.beginPath(); p.moveTo(128,472)
        for i in range(1,21): t=i/20.0; p.lineTo(128+t*354, 472-38*math.sin(math.pi*t))
        c.setLineWidth(1.3); c.drawPath(p); c.setLineWidth(0.6)
        for i in range(1,16): t=i/16.0; mx=128+t*354; my=472-38*math.sin(math.pi*t); c.line(mx,my,mx,my-22)
        c.line(128,450,482,450)
        for cx in (220,306,392): c.circle(cx,270,18); c.line(cx,230,cx,252)
        anchors = [(120,380),(490,380),(306,434),(306,450),(220,270),(392,270),(306,230),(180,460)]
    elif gtype == "shelter_cutaway":
        c.setLineWidth(1.6); c.roundRect(145,290,322,230,28); c.setLineWidth(0.9); c.roundRect(160,305,292,200,20)
        for tx,ty in [(166,445),(402,445),(166,312),(402,312)]: draw_cylinder(tx,ty,44,52,1.0)
        for cx,cy in [(240,425),(326,425),(240,345),(326,345)]: c.rect(cx,cy,46,26); c.line(cx+10,cy,cx+10,cy+26)
        c.setLineWidth(1.4); c.rect(467,365,58,80); c.line(496,365,496,445)
        anchors = [(306,520),(188,470),(424,470),(263,438),(349,358),(496,405),(306,305),(188,338)]
    elif gtype == "lunar_hub":
        c.setLineWidth(1.5); p=c.beginPath(); p.moveTo(85,235); p.lineTo(185,275); p.lineTo(306,305); p.lineTo(425,270); p.lineTo(525,230); c.drawPath(p)
        draw_truss(306,305,306,515,9,20); draw_hex(306,540,28,1.4); draw_solar_wing(180,522,96,36,4,2); draw_solar_wing(336,522,96,36,4,2); draw_parabolic_dish(425,315,38,135)
        anchors = [(306,540),(228,540),(384,540),(306,410),(425,315),(185,275),(306,305),(480,250)]
    elif gtype == "aid_rover":
        c.setLineWidth(1.5); c.roundRect(175,330,260,78,10)
        for wx in (205,305,405): c.circle(wx,302,24); c.circle(wx,302,9); c.line(wx,326,wx,330)
        draw_truss(245,408,245,515,5,12); draw_parabolic_dish(245,535,34,45); draw_solar_wing(310,418,115,42,5,2); c.line(100,278,510,278)
        anchors = [(305,369),(205,302),(405,302),(245,460),(245,535),(367,439),(305,302),(175,369)]
    elif gtype == "thermal_loop":
        draw_fins(130,470,350,78,20); c.setLineWidth(1.4); c.rect(225,290,160,62); c.circle(165,321,24); c.circle(445,321,24)
        c.line(165,345,165,470); c.line(445,345,445,470); c.line(189,321,225,321); c.line(385,321,421,321)
        anchors = [(305,509),(305,321),(165,321),(445,321),(165,408),(445,408),(250,470),(360,470)]
    elif gtype == "phase_array":
        for row in range(3):
            for col in range(4): cx=196+col*72+(36 if row%2 else 0); cy=340+row*68; draw_hex(cx,cy,32,1.1); c.circle(cx,cy,8)
        c.setLineWidth(1.2); c.rect(160,245,290,42)
        anchors = [(196,476),(268,476),(340,476),(232,408),(304,408),(376,408),(305,266),(196,340)]
    elif gtype == "storage_bank":
        for i in range(4): draw_cylinder(130+i*92,340,64,160,1.2); c.line(130+i*92,420,194+i*92,420)
        c.setLineWidth(1.5); c.rect(120,260,370,52)
        anchors = [(162,420),(254,420),(346,420),(438,420),(305,286),(162,500),(438,500),(254,340)]
    elif gtype == "beacon_mesh":
        c.setLineWidth(1.3); c.line(100,250,510,250); c.line(260,250,306,390); c.line(352,250,306,390); c.line(306,250,306,390)
        draw_hex(306,412,26,1.4); c.circle(306,412,10); c.setDash(4,2); c.line(306,438,220,560); c.line(306,438,392,560); c.setDash()
        draw_hex(220,575,16,1.1); draw_hex(392,575,16,1.1)
        anchors = [(306,412),(220,575),(392,575),(283,320),(329,320),(306,250),(263,499),(349,499)]
    elif gtype == "cryo_radiator":
        draw_cylinder(246,320,120,180,1.4)
        for i in range(3): c.setLineWidth(0.9); c.arc(170-i*14,280-i*12,442+i*14,540+i*12,15,150)
        draw_fins(105,360,110,52,8); draw_fins(397,360,110,52,8)
        anchors = [(306,410),(306,555),(160,386),(452,386),(246,350),(366,350),(306,320),(200,520)]
    elif gtype == "orbital_dock":
        draw_hex(306,430,105,1.6); draw_hex(306,430,74,1.1)
        for i in range(6): a=math.radians(60*i+30); c.circle(306+89*math.cos(a),430+89*math.sin(a),9)
        c.circle(306,430,34)
        anchors = [(306,430),(306,535),(395,480),(395,380),(306,325),(217,380),(217,480),(306,464)]
    elif gtype == "grid_substation":
        c.setLineWidth(1.4); c.line(90,240,520,240); c.rect(130,240,110,88); draw_fins(140,328,90,22,10); c.rect(280,240,90,72)
        draw_truss(445,240,445,490,9,26); c.line(405,450,485,450); c.line(412,410,478,410); c.line(240,284,280,284); c.line(370,284,432,410)
        anchors = [(185,284),(185,339),(325,276),(445,380),(445,450),(260,284),(400,348),(305,240)]
    for idx, n in enumerate(nums):
        ax, ay = anchors[idx % len(anchors)]
        ang = math.radians((idx * 47 + 25) % 360)
        lx = max(78, min(525, ax + 78 * math.cos(ang)))
        ly = max(125, min(685, ay + 78 * math.sin(ang)))
        leader(ax, ay, lx, ly, n)
    c.showPage()

hdr(17, TOTAL, "FIG. 17")
draw_hex(306,430,58,1.6); draw_cylinder(274,398,26,64,1.0); draw_cylinder(312,398,26,64,1.0); c.setLineWidth(1.1); c.rect(284,464,44,18)
draw_solar_wing(78,395,162,70,8,3); draw_solar_wing(372,395,162,70,8,3); draw_truss(240,430,256,430,2,10); draw_truss(356,430,372,430,2,10)
for tx in (282,306,330):
    c.rect(tx-9,344,18,24); c.setDash(3,2); c.line(tx-7,344,tx-14,285); c.line(tx+7,344,tx+14,285); c.setDash()
draw_hex(306,514,26,1.3); c.line(288,488,288,498); c.line(324,488,324,498)
leader(355,455,435,535,"1700"); leader(260,455,185,535,"1710"); leader(287,425,205,345,"1720"); leader(306,473,395,570,"1730")
leader(155,430,125,520,"1740"); leader(306,348,385,285,"1750"); leader(306,528,306,595,"1760")
c.showPage()

hdr(18, TOTAL, "FIG. 18")
c.setLineWidth(1.5); p=c.beginPath(); p.moveTo(80,270); p.lineTo(155,225); p.lineTo(295,225); p.lineTo(360,270); p.lineTo(530,270); c.drawPath(p)
c.arc(165,190,285,305,0,180); c.line(165,247,285,247); c.setLineWidth(0.6)
for rx in range(175,280,14): c.line(rx,225,rx-8,205)
c.setLineWidth(1.4); c.line(225,305,225,370); c.line(225,370,330,370)
draw_cylinder(330,320,56,100,1.3); c.setLineWidth(1.2); c.rect(405,338,56,64); c.line(386,370,405,370)
draw_fins(330,455,100,56,10); c.line(433,402,433,483); draw_cylinder(465,430,34,96,1.1); draw_cylinder(506,430,34,96,1.1); c.line(430,483,465,483)
leader(225,290,130,360,"1800"); leader(210,265,115,295,"1810"); leader(275,370,245,445,"1820"); leader(358,370,320,285,"1830")
leader(433,370,485,315,"1840"); leader(380,483,315,565,"1850"); leader(495,520,465,585,"1860")
c.showPage()

hdr(19, TOTAL, "FIG. 19")
c.setLineWidth(1.6); c.rect(120,260,372,68); c.setLineWidth(0.5)
for hx in range(132,492,16): c.line(hx,260,hx-12,328)
c.setLineWidth(1.5); p=c.beginPath(); p.moveTo(150,328); p.lineTo(250,328); p.lineTo(286,368); p.lineTo(250,408); p.lineTo(150,408); p.close(); c.drawPath(p)
p=c.beginPath(); p.moveTo(328,328); p.lineTo(462,328); p.lineTo(462,408); p.lineTo(328,408); p.close(); c.drawPath(p)
c.setDash(3,2); c.setLineWidth(1.0)
for ey in (354,368,382): c.line(288,ey,326,ey)
c.setDash(); c.setLineWidth(1.4); c.rect(276,434,62,24); c.rect(276,296,62,22)
c.setLineWidth(1.6); c.line(120,328,120,500); c.line(492,328,492,500); c.line(120,500,492,500); c.setLineWidth(0.8); c.rect(132,476,348,14)
leader(155,500,115,565,"1900"); leader(210,290,155,205,"1910"); leader(215,368,130,435,"1920"); leader(307,446,307,565,"1930")
leader(307,368,307,205,"1940"); leader(400,368,475,435,"1950"); leader(460,500,485,565,"1960")
c.showPage()
c.save()

spec_pages = len(PdfReader(str(spec_pdf)).pages)
draw_pages = len(PdfReader(str(draw_pdf)).pages)
total_sheets = spec_pages + draw_pages
sb16_path = OUT / "04-MYSTERIUM-HELIOMESH-001-PTO-SB-16-UNSIGNED.pdf"
r16 = PdfReader(str(sb16_path)); w16 = PdfWriter(); w16.append(r16)
w16.update_page_form_field_values(w16.pages[0], {"Number of Pages": str(spec_pages), "Number of Sheets": str(draw_pages)})
with open(sb16_path, "wb") as f: w16.write(f)

missing_in_draw = sorted(spec_nums - drawn_nums, key=lambda x: int(x))
extra_in_draw = sorted(drawn_nums - spec_nums, key=lambda x: int(x))
spec_text = "\n".join(p.extract_text() or "" for p in PdfReader(str(spec_pdf)).pages)
forb_re = re.compile(r"\b(ok|cleared|file-ready|covered|nothing is missing|at the ceiling)\b|[\u2014\u2013]|SEPARATE PRIVATE TRACK|Earlier sealed|PN-8H|PN-9C|t\d{4}[us]", re.I)
hits = forb_re.findall(spec_text)
print(f"HELIOMESH UPDATED: Spec={spec_pages}p, Drawings={draw_pages}s, Total={total_sheets} sheets (<100 -> $65 micro)")
print(f"Numerals: Spec={len(spec_nums)}, Drawn={len(drawn_nums)}, MissingInDraw={len(missing_in_draw)}, ExtraInDraw={len(extra_in_draw)}")
if missing_in_draw: print("  Missing:", missing_in_draw[:20])
print(f"Compliance hits in Spec PDF: {len(hits)}", hits[:10])
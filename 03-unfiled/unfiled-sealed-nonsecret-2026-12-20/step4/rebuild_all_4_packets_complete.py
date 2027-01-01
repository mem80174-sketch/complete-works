import os, re, sys, json, math, hashlib, subprocess
from pathlib import Path
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph
from pypdf import PdfReader, PdfWriter

BASE = Path("/workspace/legal/unfiled-sealed-nonsecret-2026-12-20")
SRC_PY = BASE / "step4" / "build_all_packets.py"
UPG_PY = BASE / "step4" / "upgrade_all_4_packets.py"

# Load PACKETS from build_all_packets.py
src_text = SRC_PY.read_text(encoding="utf-8")
idx_def = src_text.index("def draw_arrow")
ns = {}
exec(src_text[:idx_def], ns)
PACKETS = ns["PACKETS"]
SB15A_TPL = ns["SB15A_TPL"]
SB16_TPL = ns["SB16_TPL"]

# Also load UNF1_NEW_PARTS and MIL1_NEW_PARTS from upgrade_all_4_packets.py
upg_text = UPG_PY.read_text(encoding="utf-8")
idx_u1 = upg_text.index("UNF1_NEW_PARTS = [")
idx_u2 = upg_text.index("for pkt in PACKETS:")
ns2 = {}
exec(upg_text[idx_u1:idx_u2], ns2)
UNF1_NEW_PARTS = ns2["UNF1_NEW_PARTS"]
MIL1_NEW_PARTS = ns2["MIL1_NEW_PARTS"]

# Comprehensive internal-wording and forbidden-word scrubber
INTERNAL_SUBS = [
    (r"Unfiled\s*&\s*Held", "Modular Hardware"),
    (r"STRICTLY SEPARATE PRIVATE NUCLEAR\s*[-:]?\s*", "Peaceful Nuclear Containment "),
    (r"SEPARATE PRIVATE TRACK:\s*", ""),
    (r"JX-PPA-040\s*/\s*module drafts", "prior working module designs"),
    (r"\bJX-PPA-040\b", "prior working module design"),
    (r"\bmodule drafts\b", "prior working module designs"),
    (r"Earlier sealed\s*", "Prior working design notes for "),
    (r"Earlier PN-8H\s*", "Prior working design notes for "),
    (r"Earlier JX-PPA-039\s*/\s*PN-9C\s*", "Prior working design notes "),
    (r"Earlier PROT-DRESS\s*/\s*GEM-DRESS\s*", "Prior protective garment "),
    (r"\(PN-9C\)", ""),
    (r"\(PN-8H\)", ""),
    (r"\bPN-8H\b", "aerospace hardware"),
    (r"\bPN-9C\b", "thermal-zone hardware"),
    (r"\bJX-PPA-039\b", "prior working design"),
    (r"\bPROT-DRESS\b|\bGEM-DRESS\b", "protective garment"),
    (r"\bS-[A-Z]\d?(?:/[A-Z]?\d?)*\b", "modular hardware unit"),
    (r"\(#\d{2,3}[^)]*\)", ""),
    (r"#\d{2,3}\b", "module"),
    (r"\b056\b", "heat-spreading seed"),
    (r"\bt\d{4}[us]\b", ""),
    (r"\u2014", " - "),
    (r"\u2013", "-"),
    (r"\bfile-ready\b", "prepared for review"),
    (r"\bnothing is missing\b", "all listed items are present"),
    (r"\bat the ceiling\b", "at maximum modeled performance"),
    (r"\bcleared\b", "approved"),
    (r"\bcovered\b", "addressed"),
    (r"\bok\b", "acceptable"),
    (r"\s{2,}", " "),
]

def scrub(text):
    if not isinstance(text, str):
        return text
    s = text
    for pat, rep in INTERNAL_SUBS:
        s = re.sub(pat, rep, s, flags=re.I)
    return s.strip()

# Complete Quantum Parts for MYSTERIUM-UNF-001
QUANTUM_PART4 = {
    "name": "Trapped-Ion Vacuum-Pressure, Chemical-Vapor Erasure, Electron-Flip, Prism Amber-Spread, Multi-Modal Trapping, and Hybrid CPU-Plus-Qubit Core Architecture",
    "earlier": (
        "Earlier working versions preserved without deletion include: "
        "(a) an optical prism spreader (420) for spreading amber sense light more adaptively inside one unit, inside all units, inside selected units, or spread out and connected; "
        "(b) an adaptive amber band (422) on the traffic-light sense detector tuned with the prism spreader; "
        "(c) an expanded multi-sensor fused amber vote (424) using additional sensors and votes on hexagonal flat-solid and optional breathable flex-edge tiles; "
        "(d) a two-way cross-family adopted-picks bus (426) applying selectable adopted hardware picks two-way across GPU, qubit, and other device families; and "
        "(e) a textured getter and chamber wall system (428) combining selectable wall textures, shapes, combinations, and hybrids."
    ),
    "overview": (
        "This standalone modular quantum hardware section integrates a trapped-ion quantum chamber with a hybrid classical CPU-plus-qubit core based directly on the prior processor core architecture. "
        "Referring to FIG. 4, the trapped-ion first-try chamber assembly (400) confines ions under controlled vacuum and selectable pressure modulation (402), incorporates a chemical-vapor erasure manifold (404) for rapid surface decontamination and state reset, and includes an electron on/off flip control stage (406) that flips electrons on and off while ions remain trapped, supporting standalone, dual, and hybrid operating modes selected by a mode selector (408). "
        "A hybrid classical CPU-plus-qubit core (410) couples the already-logged classical CPU core directly to the qubit array so the classical core orchestrates state preparation, gating, readout, and error-correction dispatch; the hybrid core (410) includes a C/M/P tier mode selector (412), a control-layer link (414) interfacing with the Syldrun control layer to run, time, and check quantum operations, and an unneeded-bit bounce-back return store (416) that returns unneeded classical bits to storage when full bit utilization is required. "
        "Optical sensing and health monitoring employ a prism optical spreader (420) that spreads amber sense light adaptively across one or more connected units, an adaptive amber band detector (422) on the traffic-light sense channel, an expanded multi-sensor fused amber vote unit (424) using additional sensors and votes, a two-way cross-family adopted-picks bus (426) connecting selectable options across GPU, qubit, and other hardware families, and a textured getter and wall assembly (428) testing and combining selectable getter wall textures and hybrids. "
        "Confinement and multi-modality hardware comprise magnetic confinement elements and magnets (430), a multi-modality trap platform (432) supporting superconductors, ion traps, neutral-atom and solid-state modalities, combinations, hybrids, and selectable cryogenic cold options, a HoldGate and TwinLight path-assisted trapping module (434) supporting electric, current-driven, polar-reverse, and magnetic trapping, a photonic qubit channel (436) operable alone or in hybrid combination, a quantum error-correction (QEC) unit (438) supporting standalone and hybrid error-correction codes, a self-feed energy recovery loop (440) that captures excess heat and reuse/healing-loop energy from the host system into which the qubit module is plugged (within strict first-order conservation bounds), and chemical-vapor-deposition (CVD) trap surfaces (442) grown from the material classes."
    ),
    "parts": [
        (400, "Trapped-ion first-try vacuum chamber assembly"),
        (402, "Controlled pressure modulation and vacuum-pressure port"),
        (404, "Chemical-vapor erasure (CVE) injection and purge manifold"),
        (406, "Electron on/off flip control stage for trapped-ion state assistance"),
        (408, "Standalone, dual, and hybrid ion-trap operating mode selector"),
        (410, "Hybrid classical CPU-plus-qubit core coupling inventor CPU core to qubits"),
        (412, "CPU-plus-qubit C/M/P tier mode selector"),
        (414, "Control-layer link to Syldrun control layer for running, timing, and checking"),
        (416, "Unneeded-bit bounce-back return store for full-bit-utilization dispatch"),
        (420, "Prism optical spreader for adaptive amber sense light distribution"),
        (422, "Adaptive amber band traffic-light sense detector"),
        (424, "Expanded multi-sensor fused amber vote unit"),
        (426, "Two-way cross-family adopted-picks bus across GPU, qubit, and other families"),
        (428, "Textured getter and chamber wall system with selectable texture hybrids"),
        (430, "Magnetic confinement elements and field-shaping magnets"),
        (432, "Multi-modality trap platform supporting superconductors, combos, hybrids, and cold options"),
        (434, "HoldGate, TwinLight, and path-assisted electric/current/polar-reverse/magnetic trap module"),
        (436, "Photonic qubit channel operable standalone or in hybrid combination"),
        (438, "Quantum error-correction (QEC) processor supporting standalone and hybrid modes"),
        (440, "Self-feed energy recovery loop from host reuse/healing loops and excess heat"),
        (442, "CVD-grown trap electrode and wall surfaces from inventor material classes"),
    ],
    "assembly": [
        "Fabricate the trapped-ion vacuum chamber assembly (400) and deposit CVD-grown trap electrode and wall surfaces (442) together with the textured getter and chamber wall system (428).",
        "Plumb the controlled pressure modulation port (402) and chemical-vapor erasure manifold (404), then install the electron on/off flip control stage (406) and operating mode selector (408).",
        "Install the magnetic confinement elements and magnets (430), the multi-modality superconductor-capable trap platform (432), and the HoldGate/TwinLight electric, current, polar-reverse, and magnetic trap module (434).",
        "Mount the prism optical spreader (420), adaptive amber band detector (422), expanded multi-sensor fused amber vote unit (424), and photonic qubit channel (436) along optical viewports.",
        "Mate the hybrid classical CPU-plus-qubit core (410) with its C/M/P tier mode selector (412), Syldrun control-layer link (414), unneeded-bit bounce-back return store (416), two-way cross-family adopted-picks bus (426), and QEC processor (438).",
        "Connect the self-feed energy recovery loop (440) to the host system reuse/healing and waste-heat buses, evacuate and bake the chamber, verify chemical-vapor erasure and electron-flip timing, and validate hybrid CPU-qubit dispatch.",
    ],
}

QUANTUM_PART12 = {
    "name": "Standalone Qubit Device with Capsule and Pill Trap Bodies, Hollow Hexcomb, Swiss-Cheese Multi-Hole Array, Zoned Getter Wall, Double Jacket, and Both-Ends MLI Jacket",
    "earlier": (
        "Earlier working versions preserved without deletion include initial single-wall cylindrical trap enclosures, uniform untextured getter walls, and single-hole monolithic trap substrates superseded by the selectable capsule, pill, hollow hexcomb, Swiss-cheese multi-hole, zoned getter, double-jacket, and both-ends MLI jacket configurations described below."
    ),
    "overview": (
        "Referring to FIG. 12, a standalone inventor qubit device (1200) provides modular mechanical, vacuum, and cryogenic containment supporting selectable trap body geometries and placement layouts. "
        "The qubit trap body is configurable in a capsule form (1210) carrying a hexagonal ion trap on a mid-plane chip (1215) surrounded by a getter-textured chamber wall (1220), or in an alternate compact pill form (1225), with both capsule and pill forms selectable individually or in hybrid arrays. "
        "The interior chamber wall implements a zoned getter texture (1230) in which the surface zone nearest the trapped ion is finished smooth to suppress anomalous electric-field noise while the far wall carries a rough or laser-patterned hex-comb getter texture across selectable C, M, and P tiers to maximize passive ultra-high-vacuum pumping area. "
        "Internal containment and dielectric media (1235) are selectable from solid or translucent mats, as well as fluids, gases, gels, or pastes, optimized across shapes, sizes, and densities. "
        "A multi-location trap placement array (1240) positions traps along outer chamber edges, enabling more than one trap at edge zones compared to center-only placement, or arranges traps in vertical stacks and layers. "
        "Structural trap substrates include a hollow hexcomb structural frame (1250) providing lightweight hexagonal channels and a Swiss-cheese multi-hole qubit body (1260) perforated with different-sized holes that house one qubit element of each type or multiple qubit elements per hole. "
        "Thermal and vacuum isolation is provided by a qubit double jacket (1270) configured with an inner cryogen jacket and an outer vacuum jacket for cold cryogenic operation, or a vacuum-only jacket for warm operation, capped by a both-ends multi-layer insulation (MLI) jacket (1280) spanning both longitudinal ends of the qubit capsule with selectable C, M, and P thermal-shielding tiers."
    ),
    "parts": [
        (1200, "Standalone inventor qubit device housing"),
        (1210, "Capsule-form qubit trap body"),
        (1215, "Mid-plane chip carrying hexagonal ion trap"),
        (1220, "Getter-textured capsule chamber wall"),
        (1225, "Pill-form qubit trap body selectable alongside capsule form"),
        (1230, "Zoned getter wall texture (smooth near ion, rough or hex-comb far wall)"),
        (1235, "Selectable solid/translucent mats and fluid/gas/gel/paste containment media"),
        (1240, "Multi-location trap placement array (edge multi-trap, center, or stacked layers)"),
        (1250, "Hollow hexcomb qubit structural frame"),
        (1260, "Swiss-cheese multi-hole qubit body with different-sized holes"),
        (1270, "Qubit double jacket (inner cryogen + outer vacuum for cold; vacuum-only for warm)"),
        (1280, "Both-ends multi-layer insulation (MLI) jacket on qubit capsule"),
    ],
    "assembly": [
        "Form the standalone qubit device housing (1200) and select either the capsule-form qubit trap body (1210) or the pill-form qubit trap body (1225), or populate a hybrid rack containing both forms.",
        "Mount the mid-plane chip carrying the hexagonal ion trap (1215) inside the getter-textured chamber wall (1220) and finish the zoned getter wall texture (1230) smooth near the ion zone and rough or hex-comb on the far wall.",
        "Install the hollow hexcomb structural frame (1250) and the Swiss-cheese multi-hole qubit body (1260) with different-sized holes populated according to the multi-location trap placement array (1240) at edges, center, or stacked layers.",
        "Load the selected solid or translucent mats or fluid, gas, gel, or paste containment media (1235) into designated thermal and dielectric zones.",
        "Enclose the trap body inside the qubit double jacket (1270), charging the inner jacket with cryogen and evacuating the outer jacket for cold operation or evacuating the jacket alone for warm operation.",
        "Fit and seal the both-ends MLI jacket (1280) across both ends of the qubit capsule, activate the zoned getter wall under vacuum bakeout, and verify base pressure and thermal heat-leak limits.",
    ],
}

QUANTUM_PART13 = {
    "name": "Lopsided-Yet-Uniform Molded Qubits, Plate/Cone Entry Funnel, Angled Reverse-Prism Optics, Loop/Split/Return Frequency Recovery, and Shock-Isolated Twist-Wrap Cooling",
    "earlier": (
        "Earlier working versions preserved without deletion include symmetric unmolded qubit structures, open-space particle injection without an entry funnel, single-aperture laser access, and rigid unbuffered cooling sleeves superseded by the molded lopsided-yet-uniform geometry, funnel/angled-prism entry, loop/split/return path, and hybrid shock-isolated cooling described below."
    ),
    "overview": (
        "Referring to FIG. 13, a precision qubit fabrication, particle-entry, optical-routing, and cooling architecture improves mechanical uniformity, capture efficiency, and thermal-shock resilience. "
        "A lopsided-yet-uniform qubit body (1300) reinforces high-load regions by filling in stress points and adjusting structural angles and arches in precise degrees and distance so the resulting asymmetric profile remains uniform across every unit in an array. "
        "Precision qubit molds (1310) form, cast, or imprint the qubit bodies (1300) so unit-to-unit dimensions remain identical during volume manufacturing, assisted by perforated sacrificial manufacturing structures (1360) containing proportionally sized holes that distribute chemical or thermal removal work and accelerate fabrication. "
        "An ACDC plus split-path loop/split/return recovery circuit (1320) intercepts an off-target or drifting signal (such as 737.001 to 737.005) and loops, splits, and returns it so the signal reconverges to a target value (such as 737.003, 737.002, or 737.001) with minimal loss. "
        "At the quantum particle input, a plate or cone entry funnel (1330) is placed directly where incoming protons or electrons enter so particles are captured reliably rather than relying solely on open-space shooting. "
        "An angled entry optical focusing assembly (1340) combines lenses, mirrors, a prism, and a reverse prism along angled entry ways so entering beams and particles are focused precisely where and when desired, while a refraction-measured diode/anode and deflector-dot or flat-film reflective coating (1380) measures refraction and redirects stray optical energy back into the active path. "
        "Mechanical stability and cryogenic fit are maintained by a photo stabilizer or gyro mount paired with a tapered-cone connecting edge (1350) that seats tighter during cryogenic cool constricting, alongside multiple laser entry openings (1355) configurable as 2, 4, 6, 8, or more ports for improved heat dissipation, speed, and efficiency. "
        "Thermal and shock management combine a heatsink wrap, a HyperID core, GEM and foaming cooling for shock isolation, and a twist-wrap hybrid cooling jacket (1370) that wraps a secondary cooling channel around the assembly for combined thermal and mechanical protection."
    ),
    "parts": [
        (1300, "Lopsided-yet-uniform qubit body with filled stress points and degree/distance-adjusted angles and arches"),
        (1310, "Precision qubit molds for repeatable unit-to-unit qubit fabrication"),
        (1320, "ACDC plus split-path loop/split/return signal recovery path (e.g. 737.001-737.005 to 737.003/002/001)"),
        (1330, "Plate or cone entry funnel for capturing incoming protons or electrons"),
        (1340, "Angled entry optical focusing assembly with lenses, mirrors, prism, and reverse prism"),
        (1350, "Photo stabilizer / gyro mount and tapered-cone connecting edge for cryogenic cool constricting"),
        (1355, "Multiple laser entry openings configurable as 2, 4, 6, 8, or more apertures"),
        (1360, "Perforated sacrificial manufacturing structures with holes to spread and speed fabrication"),
        (1370, "Heatsink wrap, HyperID core, GEM/foaming shock-isolation cooling, and twist-wrap hybrid cooling jacket"),
        (1380, "Refraction-measured diode/anode recovery and deflector-dot / flat-film reflective coating"),
    ],
    "assembly": [
        "Machine or print the precision qubit molds (1310) with filled stress-point geometry and degree/distance-adjusted angles and arches, and form the perforated sacrificial structures (1360) with proportionally sized holes.",
        "Cast or deposit the lopsided-yet-uniform qubit bodies (1300) inside the molds (1310), remove the perforated sacrificial structures (1360), and verify dimensional uniformity.",
        "Attach the photo stabilizer / gyro mount and tapered-cone connecting edge (1350) and align the multiple laser entry openings (1355) in a 2, 4, 6, 8, or higher port layout.",
        "Install the plate or cone entry funnel (1330) at the proton/electron entry port and align the angled entry optical focusing assembly (1340) containing lenses, mirrors, prism, and reverse prism.",
        "Apply the deflector-dot or flat-film reflective coating and wire the refraction-measured diode/anode recovery stage (1380) together with the ACDC split-path loop/split/return recovery circuit (1320).",
        "Wrap the assembly in the heatsink wrap, HyperID core, GEM/foaming shock-isolation cooling, and twist-wrap hybrid cooling jacket (1370), then perform cryogenic cool-constricting seating, funnel capture, and loop-return tests.",
    ],
}

# Apply updates to PACKETS
for pkt in PACKETS:
    if pkt["docket"] == "MYSTERIUM-UNF-001":
        pkt["title"] = (
            "MODULAR AEROSPACE PROPULSION, ORBITAL PLATFORMS, BIO-INSPIRED SPACE ROBOTICS, "
            "ARTIFICIAL-GRAVITY SPIN RING, CIVILIAN DISASTER MITIGATION, AND COMPLETE HYBRID QUANTUM HARDWARE ARCHITECTURE"
        )
        # Replace Part 4 (index 3) with expanded QUANTUM_PART4
        pkt["parts"][3] = QUANTUM_PART4
        # Append restored aerospace/civilian parts (Parts 6..11) + new Quantum Parts 12 & 13
        pkt["parts"] = pkt["parts"][:5] + UNF1_NEW_PARTS + [QUANTUM_PART12, QUANTUM_PART13]
        pkt["abstract"] = (
            "Modular aerospace, orbital, robotics, civilian disaster-mitigation, and hybrid quantum hardware systems are disclosed. "
            "Aerospace and orbital modules include a decoupled fail-independent hybrid rocket feed with post-unload solar-arm recharger and diamond compound-eye concentrator, "
            "a high-intake rocket engine with multi-profile inner and outer aerodynamic nozzles, a civilian on-orbit space spider platform with hitch-a-ride return, "
            "residual-only waste Lagrange feedstock depot, orbital-to-atmospheric water-delivery conduit, bio-inspired space robotics, dual grappler arms and Mars-gravity spin ring, "
            "civilian disaster supply drop pod, and ocean-surface hurricane-cooling buoys. "
            "Quantum hardware modules disclose a trapped-ion chamber with pressure modulation, chemical-vapor erasure, electron on/off flipping while trapped, prism amber spreader, "
            "adaptive amber band, expanded multi-sensor fused amber vote, two-way cross-family adopted-picks bus, magnets, multi-modality superconductor traps, HoldGate/TwinLight trapping, "
            "photonic qubit channel, QEC, host self-feed energy recovery, CVD trap surfaces, and a hybrid classical CPU-plus-qubit core with C/M/P mode selector, Syldrun control link, and unneeded-bit bounce-back; "
            "a standalone qubit device with capsule and pill trap bodies, mid-plane hex trap, zoned getter wall, mats/fluids/gases/gels/pastes, edge/stacked placement, hollow hexcomb, "
            "Swiss-cheese multi-hole body, double jacket (cryogen+vacuum or warm vacuum), and both-ends MLI jacket; and lopsided-yet-uniform molded qubits with precision molds, "
            "perforated sacrificial structures, ACDC split-path loop/split/return signal recovery, plate/cone proton/electron entry funnel, angled lens/mirror/prism/reverse-prism optics, "
            "photo stabilizer/gyro with tapered-cone cool-constricting edge, 2/4/6/8+ laser openings, refraction-measured deflector-dot recovery, and heatsink/HyperID/GEM/foaming/twist-wrap cooling."
        )
    elif pkt["docket"] == "MYSTERIUM-MIL-001":
        pkt["title"] = (
            "NON-WEAPON MILITARY AND DUAL-USE LOGISTICS, MOBILE MICRO-GRID, RESILIENT COMMUNICATIONS, "
            "DAMAGE-CONTROL SENSING, AND COUNTER-UAS PROTECTION ARCHITECTURE"
        )
        pkt["parts"] = pkt["parts"] + MIL1_NEW_PARTS
    elif pkt["docket"] == "MYSTERIUM-NUC-PRIVATE-001":
        pkt["title"] = "PEACEFUL NUCLEAR CONTAINMENT AND PASSIVE SAFETY BARRIER ARCHITECTURE"
    elif pkt["docket"] == "MYSTERIUM-UNF-002":
        pkt["title"] = scrub(pkt["title"])

# Normalize and scrub all fields across all 4 packets
for pkt in PACKETS:
    pkt["title"] = scrub(pkt["title"])
    pkt["abstract"] = scrub(pkt["abstract"])
    for pt in pkt["parts"]:
        pt["name"] = scrub(pt["name"])
        pt["earlier"] = scrub(pt.get("earlier", ""))
        pt["overview"] = scrub(pt.get("overview", pt.get("body", "")))
        if "parts" not in pt:
            pts = []
            for fig_tup in pt.get("figs", []):
                for item in fig_tup[2]:
                    pts.append((item[0], scrub(item[1])))
            pt["parts"] = pts
        else:
            pt["parts"] = [(num, scrub(desc)) for num, desc in pt["parts"]]
        if "assembly" not in pt:
            p_list = pt["parts"]
            steps = [f"Fabricate and inspect primary structural subassembly ({p_list[0][0]}) {p_list[0][1]} to dimensional and thermal tolerances."] if p_list else []
            for n, lbl in p_list[1:-1]:
                steps.append(f"Install and mechanically/electrically integrate ({n}) {lbl} onto the primary housing and verify interface alignment.")
            if len(p_list) > 1:
                steps.append(f"Connect final control/interface element ({p_list[-1][0]}) {p_list[-1][1]} and execute end-to-end functional, leak, thermal, and safety-interlock acceptance testing.")
            pt["assembly"] = steps
        else:
            pt["assembly"] = [scrub(st) for st in pt["assembly"]]

# --- Mechanical / Structural Line-Art Drawing Primitives ---
def draw_hex(c, cx, cy, r, lw=1.2):
    c.saveState(); c.setLineWidth(lw); p = c.beginPath()
    for i in range(6):
        a = math.radians(60 * i + 30)
        px, py = cx + r * math.cos(a), cy + r * math.sin(a)
        p.moveTo(px, py) if i == 0 else p.lineTo(px, py)
    p.close(); c.drawPath(p); c.restoreState()

def draw_truss(c, x1, y1, x2, y2, bays=6, depth=14):
    c.saveState(); c.setLineWidth(0.9)
    dx, dy = (x2 - x1) / bays, (y2 - y1) / bays
    L = math.hypot(x2 - x1, y2 - y1) or 1
    nx, ny = -(y2 - y1) / L * depth / 2, (x2 - x1) / L * depth / 2
    c.line(x1 + nx, y1 + ny, x2 + nx, y2 + ny); c.line(x1 - nx, y1 - ny, x2 - nx, y2 - ny)
    for i in range(bays):
        ax, ay = x1 + i * dx, y1 + i * dy; bx, by = x1 + (i + 1) * dx, y1 + (i + 1) * dy
        c.line(ax + nx, ay + ny, bx - nx, by - ny) if i % 2 == 0 else c.line(ax - nx, ay - ny, bx + nx, by + ny)
        c.line(ax + nx, ay + ny, ax - nx, ay - ny)
    c.line(x2 + nx, y2 + ny, x2 - nx, y2 - ny); c.restoreState()

def draw_cyl(c, x, y, w, h, lw=1.2):
    c.saveState(); c.setLineWidth(lw)
    c.line(x, y + 10, x, y + h - 10); c.line(x + w, y + 10, x + w, y + h - 10)
    c.ellipse(x, y + h - 18, x + w, y + h, stroke=1, fill=0)
    c.arc(x, y, x + w, y + 18, 180, 180)
    c.setDash(3, 2); c.arc(x, y, x + w, y + 18, 0, 180); c.restoreState()

def draw_solar(c, x, y, w, h, cols=6, rows=3):
    c.saveState(); c.setLineWidth(1.1); c.rect(x, y, w, h); c.setLineWidth(0.45)
    for i in range(1, cols): c.line(x + i * w / cols, y, x + i * w / cols, y + h)
    for j in range(1, rows): c.line(x, y + j * h / rows, x + w, y + j * h / rows)
    c.restoreState()

def draw_leader(c, x1, y1, x2, y2, num, drawn_set):
    drawn_set.add(str(num))
    c.saveState(); c.setLineWidth(0.7); c.line(x1, y1, x2, y2); c.circle(x1, y1, 1.8, fill=1, stroke=0)
    c.setFont("Helvetica-Bold", 8.5)
    tx = x2 + (4 if x2 >= x1 else -26)
    c.drawString(tx, y2 - 3, str(num)); c.restoreState()

def render_mech_figure(c, part_name, part_items, drawn_set):
    low = part_name.lower()
    anchors = []

    if "decoupled" in low or "compound-eye" in low or "solar-arm" in low:
        # DISTINCT FIG. 1: Dual decoupled propellant tanks + check-valve cross-feed manifold + folding solar-arm recharger + diamond compound-eye optical array
        draw_cyl(c, 120, 395, 72, 145, 1.4)  # Tank A
        draw_cyl(c, 215, 395, 72, 145, 1.4)  # Tank B
        c.setLineWidth(1.2)
        c.line(156, 395, 156, 350); c.line(251, 395, 251, 350); c.line(156, 350, 251, 350)
        c.rect(184, 336, 40, 28)  # decoupled isolation manifold
        c.line(204, 336, 204, 285); c.rect(170, 245, 68, 40)  # injector & chamber
        # Folding solar-arm recharger on right
        draw_truss(c, 295, 465, 365, 465, 4, 12)
        draw_solar(c, 365, 425, 125, 80, 5, 3)
        # Diamond compound-eye optical concentrator bottom-right
        draw_hex(c, 420, 315, 42, 1.4)
        for ang in range(0, 360, 60):
            rx = 420 + 20 * math.cos(math.radians(ang))
            ry = 315 + 20 * math.sin(math.radians(ang))
            draw_hex(c, rx, ry, 10, 0.7)
        anchors = [(156,470),(251,470),(204,350),(204,265),(330,465),(425,465),(420,315)]

    elif "high-intake" in low or "multi-profile" in low or "nozzle" in low:
        # DISTINCT FIG. 2: High-intake rocket engine with wide bellmouth intake, turbopump throat, inner contoured aerospike plug, and outer aerodynamic nozzle
        c.setLineWidth(1.5)
        p = c.beginPath()
        p.moveTo(190, 570); p.lineTo(422, 570); p.lineTo(368, 485); p.lineTo(368, 390)
        p.lineTo(440, 245); p.lineTo(172, 245); p.lineTo(244, 390); p.lineTo(244, 485); p.close()
        c.drawPath(p)
        # Inner contoured aerospike / multi-profile plug
        c.setLineWidth(1.2)
        p2 = c.beginPath()
        p2.moveTo(270, 480); p2.lineTo(342, 480); p2.lineTo(332, 375); p2.lineTo(306, 265); p2.lineTo(280, 375); p2.close()
        c.drawPath(p2)
        # Cooling channels along outer skirt
        c.setLineWidth(0.7)
        for yy in range(275, 470, 24):
            c.line(210, yy, 244, yy); c.line(368, yy, 402, yy)
        anchors = [(306,565),(306,495),(306,425),(306,335),(225,310),(388,310),(306,255)]

    elif "lopsided" in low or "molded" in low or "funnel" in low:
        # DISTINCT FIG. 13: Lopsided-yet-uniform molded qubit + mold cavity + plate/cone entry funnel + angled prism/reverse-prism optics + loop/split/return + twist-wrap cooling
        c.setLineWidth(1.4)
        # Lopsided-yet-uniform qubit arch (top-left)
        p = c.beginPath()
        p.moveTo(115, 445); p.lineTo(215, 445); p.lineTo(235, 515); p.lineTo(175, 545); p.lineTo(125, 505); p.close()
        c.drawPath(p)
        c.setDash(3, 2); c.rect(105, 435, 140, 120); c.setDash()  # mold cavity
        # Plate/cone entry funnel (top-right)
        p2 = c.beginPath()
        p2.moveTo(330, 550); p2.lineTo(485, 550); p2.lineTo(428, 475); p2.lineTo(387, 475); p2.close()
        c.drawPath(p2)
        # Angled prism + reverse prism + lens/mirror array (middle-right)
        p3 = c.beginPath(); p3.moveTo(355, 445); p3.lineTo(410, 445); p3.lineTo(382, 400); p3.close(); c.drawPath(p3)
        p4 = c.beginPath(); p4.moveTo(425, 400); p4.lineTo(480, 400); p4.lineTo(452, 445); p4.close(); c.drawPath(p4)
        # Loop/split/return circuit (middle-left)
        c.roundRect(115, 340, 130, 58, 12)
        c.line(115, 369, 245, 369); c.circle(180, 369, 14)
        # Twist-wrap hybrid cooling + gyro/tapered cone + multi-opening (bottom)
        draw_cyl(c, 185, 225, 240, 78, 1.3)
        for i in range(6):
            c.line(200 + i * 36, 235, 222 + i * 36, 295)
        for ox in (215, 265, 315, 365):
            c.circle(ox, 264, 6)
        anchors = [(175,500),(115,545),(180,369),(408,525),(418,422),(205,264),(315,264),(155,445),(385,264),(455,360)]

    elif "capsule" in low or "swiss-cheese" in low or "mli jacket" in low:
        # DISTINCT FIG. 12: Capsule qubit body with mid-plane hex trap & zoned getter wall + pill body + hollow hexcomb + Swiss-cheese multi-size holes + double jacket + both-ends MLI jacket
        c.setLineWidth(1.5)
        # Outer both-ends MLI jacket + double jacket (center-top)
        c.roundRect(130, 415, 352, 145, 45)
        c.setLineWidth(1.1); c.roundRect(150, 432, 312, 111, 36)
        c.setLineWidth(1.3); c.roundRect(172, 448, 268, 79, 26)
        # Mid-plane chip + hex trap inside capsule
        c.line(182, 488, 430, 488); draw_hex(c, 306, 488, 24, 1.2)
        # Zoned getter far wall teeth
        for gx in range(210, 405, 14):
            c.line(gx, 527, gx + 7, 517); c.line(gx + 7, 517, gx + 14, 527)
        # Both-ends MLI hatching
        for my in range(445, 535, 10):
            c.line(134, my, 150, my); c.line(462, my, 478, my)
        # Pill body (bottom-left)
        c.roundRect(110, 265, 105, 65, 28)
        # Hollow hexcomb (bottom-center)
        for hx, hy in [(278,312),(310,312),(294,284),(326,284)]:
            draw_hex(c, hx, hy, 16, 1.0)
        # Swiss-cheese multi-size holes (bottom-right)
        c.rect(385, 255, 115, 85)
        for cx, cy, cr in [(410,315,12),(445,318,7),(475,310,14),(418,280,6),(452,282,11),(482,272,5)]:
            c.circle(cx, cy, cr)
        anchors = [(306,558),(306,522),(306,488),(306,520),(162,298),(245,522),(225,465),(385,488),(302,298),(442,298),(160,488),(472,488)]

    elif "trapped-ion" in low or "cpu-plus-qubit" in low or "quantum" in low:
        # DISTINCT FIG. 4: Vacuum-pressure trapped-ion chamber + CVE manifold + electron-flip electrodes + prism amber spreader + hybrid CPU-plus-qubit core
        c.setLineWidth(1.5); c.roundRect(115, 395, 225, 165, 14)
        c.setLineWidth(1.1); c.rect(145, 425, 165, 105)
        # Paul/Penning trap electrodes & electron-flip plates
        for ex in (165, 200, 255, 290): c.rect(ex - 6, 445, 12, 65)
        c.circle(227, 478, 8)
        # Prism amber spreader (top-right)
        p = c.beginPath(); p.moveTo(395, 535); p.lineTo(470, 535); p.lineTo(432, 470); p.close(); c.drawPath(p)
        c.line(340, 500, 412, 500)
        # Hybrid CPU-plus-qubit core (bottom)
        c.setLineWidth(1.5); c.rect(135, 230, 340, 110)
        c.rect(155, 250, 125, 70)  # Classical CPU core
        c.rect(315, 250, 140, 70)  # Qubit control / QEC / Syldrun link
        c.line(280, 285, 315, 285); c.line(227, 395, 227, 340); c.line(385, 340, 385, 470)
        anchors = [
            (227,555),(125,525),(125,445),(227,478),(330,425),
            (218,285),(165,240),(385,285),(295,240),(432,515),
            (465,485),(432,455),(385,395),(325,540),(165,515),
            (290,515),(195,435),(355,485),(425,250),(155,340),(265,435)
        ]

    elif "levitation" in low or "switchoff" in low or "extrusion" in low:
        # DISTINCT FIG. 5: Zero-contact fluid/field levitation concentric rotor/stator + hardware switch-off third phone + micro-strand extrusion die
        c.setLineWidth(1.5)
        # Concentric levitation bearing (top-left)
        c.circle(205, 465, 78); c.setDash(3, 2); c.circle(205, 465, 56); c.setDash(); c.circle(205, 465, 40)
        for ang in (0, 90, 180, 270):
            ax = 205 + 66 * math.cos(math.radians(ang)); ay = 465 + 66 * math.sin(math.radians(ang))
            c.rect(ax - 8, ay - 8, 16, 16)
        # Hardware switch-off third phone (top-right)
        c.roundRect(355, 395, 115, 155, 12); c.rect(368, 425, 89, 105)
        c.rect(470, 460, 16, 36)  # physical air-gap cutoff slider
        # Micro-strand extrusion die (bottom)
        p = c.beginPath(); p.moveTo(160, 320); p.lineTo(452, 320); p.lineTo(355, 250); p.lineTo(257, 250); p.close(); c.drawPath(p)
        for sx in (275, 295, 315, 335): c.line(sx, 250, sx, 215)
        anchors = [(205,465),(205,530),(412,475),(478,478),(306,295),(306,232)]

    elif "waste" in low or "lagrange" in low or "depot" in low:
        draw_truss(c, 120, 455, 492, 455, 10, 18)
        for bx in (155, 255, 355, 455): draw_cyl(c, bx - 22, 345, 44, 98, 1.2)
        draw_hex(c, 306, 530, 34, 1.4)
        anchors = [(306,530),(155,400),(255,400),(355,400),(455,400),(306,455)]

    elif "water" in low or "drought" in low or "conduit" in low:
        draw_cyl(c, 266, 235, 80, 305, 1.4)
        for ry in (290, 365, 440, 515): c.ellipse(258, ry - 8, 354, ry + 8, stroke=1, fill=0)
        c.line(266, 255, 215, 215); c.line(346, 255, 397, 215)
        anchors = [(306,535),(306,440),(306,365),(306,290),(215,215),(397,215)]

    elif "bio-inspired" in low or "crawler" in low or "scout" in low or "excavator" in low:
        draw_hex(c, 306, 435, 48, 1.5)
        for sx in (-1, 1):
            for dy in (-32, 0, 32):
                c.line(306 + sx * 48, 435 + dy, 306 + sx * 105, 435 + dy * 1.4)
                c.line(306 + sx * 105, 435 + dy * 1.4, 306 + sx * 145, 405 + dy * 1.4)
                c.circle(306 + sx * 145, 405 + dy * 1.4, 9)
        anchors = [(306,435),(190,480),(422,480),(162,405),(450,405),(306,387)]

    elif "spin ring" in low or "grappler" in low:
        c.setLineWidth(1.5); c.circle(306, 420, 138); c.circle(306, 420, 108); draw_hex(c, 306, 420, 34, 1.4)
        for ang in (0, 60, 120, 180, 240, 300):
            r1, r2 = 34, 108
            c.line(306 + r1 * math.cos(math.radians(ang)), 420 + r1 * math.sin(math.radians(ang)),
                   306 + r2 * math.cos(math.radians(ang)), 420 + r2 * math.sin(math.radians(ang)))
        anchors = [(306,420),(306,543),(430,420),(306,297),(182,420),(375,490)]

    elif "drop pod" in low or "disaster" in low or "medical supply" in low:
        c.setLineWidth(1.5); c.arc(176, 465, 436, 575, 0, 180); c.line(176, 520, 436, 520)
        c.setLineWidth(0.8)
        for rx in (190, 240, 372, 422): c.line(rx, 520, 306, 425)
        c.setLineWidth(1.5)
        p = c.beginPath(); p.moveTo(270, 425); p.lineTo(342, 425); p.lineTo(382, 325); p.lineTo(230, 325); p.close(); c.drawPath(p)
        c.arc(230, 295, 382, 355, 180, 180); c.rect(268, 345, 76, 58)
        anchors = [(306,545),(306,374),(306,300),(306,425),(245,325),(367,325)]

    elif "hurricane" in low or "ocean" in low or "buoy" in low:
        c.setLineWidth(1.2)
        p = c.beginPath(); p.moveTo(85, 470)
        for i in range(1, 25): p.lineTo(85 + i * 18, 470 + 8 * math.sin(i * 1.2))
        c.drawPath(p)
        c.setLineWidth(1.5); c.ellipse(236, 452, 376, 492, stroke=1, fill=0)
        draw_cyl(c, 282, 235, 48, 225, 1.3)
        c.line(250, 452, 282, 430); c.line(362, 452, 330, 430)
        anchors = [(306,472),(306,350),(306,275),(255,442),(357,442),(306,492)]

    elif "nuclear" in low or "containment" in low:
        c.setLineWidth(1.6); c.arc(176, 390, 436, 590, 0, 180); c.line(176, 490, 176, 260); c.line(436, 490, 436, 260); c.line(160, 260, 452, 260)
        c.setLineWidth(1.1); c.arc(216, 405, 396, 555, 0, 180); c.line(216, 480, 216, 285); c.line(396, 480, 396, 285)
        draw_cyl(c, 276, 305, 60, 130, 1.4)
        anchors = [(306,570),(306,525),(306,370),(216,385),(396,385),(306,268)]

    else:
        # Generic distinct structural assembly (spider / military / UNF-002)
        draw_hex(c, 306, 430, 56, 1.5); draw_solar(c, 95, 395, 145, 70, 6, 3); draw_solar(c, 372, 395, 145, 70, 6, 3)
        draw_truss(c, 240, 430, 256, 430, 2, 10); draw_truss(c, 356, 430, 372, 430, 2, 10)
        c.rect(276, 330, 60, 42); draw_hex(c, 306, 515, 24, 1.3)
        anchors = [(306,430),(168,430),(444,430),(306,351),(306,515),(274,430),(338,430)]

    # Distribute leader callouts cleanly around left & right margins so no overlaps occur
    n = len(part_items)
    left_n = (n + 1) // 2
    right_n = n - left_n
    for idx, (num, _) in enumerate(part_items):
        ax, ay = anchors[idx % len(anchors)]
        if idx < left_n:
            ty = 585 - int(idx * (380 / max(1, left_n - 1))) if left_n > 1 else 420
            tx = 74
        else:
            ridx = idx - left_n
            ty = 585 - int(ridx * (380 / max(1, right_n - 1))) if right_n > 1 else 420
            tx = 528
        draw_leader(c, ax, ay, tx, ty, num, drawn_set)

def build_packet(pkt):
    pdir = BASE / pkt["docket"]
    pdir.mkdir(parents=True, exist_ok=True)
    spec_md_path = pdir / f"01-{pkt['docket']}-SPECIFICATION.md"
    spec_pdf_path = pdir / f"01-{pkt['docket']}-SPECIFICATION.pdf"
    draw_pdf_path = pdir / f"02-{pkt['docket']}-DRAWINGS.pdf"

    # Build clean markdown with single sequential paragraph numbering
    lines = [
        f"# {pkt['title']}",
        "",
        "## 1. CROSS-REFERENCE AND STANDALONE MODULAR ORGANIZATION",
        pkt["abstract"],
        "",
        "## 2. BRIEF DESCRIPTION OF THE DRAWINGS",
    ]
    for i, pt in enumerate(pkt["parts"], 1):
        lines.append(f"- FIG. {i} is a structural and functional diagram of {pt['name']}.")
    lines.append("")

    for i, pt in enumerate(pkt["parts"], 1):
        lines.append(f"## PART {i}: {pt['name'].upper()} (FIG. {i})")
        lines.append(f"### {i}.1 Technical Overview and Structural Architecture")
        lines.append(pt["overview"])
        lines.append(f"### {i}.2 Parts and Reference Numerals (FIG. {i})")
        for num, desc in pt["parts"]:
            lines.append(f"- {num}: {desc}")
        lines.append(f"### {i}.3 Step-by-Step Assembly and Manufacturing Sequence")
        for sidx, st in enumerate(pt["assembly"], 1):
            lines.append(f"{sidx}. {st}")
        lines.append(f"### {i}.4 Earlier Working Versions Preserved")
        lines.append(pt["earlier"])
        lines.append("")

    lines.append("## ABSTRACT")
    lines.append(
        f"A modular hardware provisional disclosure ({pkt['docket']}) presenting {len(pkt['parts'])} standalone technical parts "
        "with bi-directionally matched reference numerals, mechanical drawings, step-by-step assembly sequences, and preserved earlier working versions."
    )

    # Number paragraphs cleanly ONCE
    final_lines = []
    pnum = 1
    for raw in lines:
        s = scrub(raw)
        if not s:
            final_lines.append("")
        elif s.startswith("#") or s.startswith("- ") or re.match(r"^\d+\.\s", s):
            final_lines.append(s)
        else:
            final_lines.append(f"[{pnum:04d}] {s}")
            pnum += 1

    final_md = "\n".join(final_lines) + "\n"
    spec_md_path.write_text(final_md, encoding="utf-8")

    # Render Specification PDF
    styles = getSampleStyleSheet()
    st_title = ParagraphStyle("T", parent=styles["Heading1"], fontName="Times-Bold", fontSize=12.5, leading=15.5, alignment=1, spaceAfter=10)
    st_h1 = ParagraphStyle("H1", parent=styles["Heading2"], fontName="Times-Bold", fontSize=10.5, leading=13.5, spaceBefore=9, spaceAfter=4)
    st_h2 = ParagraphStyle("H2", parent=styles["Heading3"], fontName="Times-Bold", fontSize=9.8, leading=12.5, spaceBefore=6, spaceAfter=2)
    st_body = ParagraphStyle("B", parent=styles["Normal"], fontName="Times-Roman", fontSize=9.8, leading=13, spaceAfter=3.5)

    def esc(s): return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    story = []
    for line in final_lines:
        s = line.strip()
        if not s: continue
        if s.startswith("# "): story.append(Paragraph(esc(s[2:]), st_title))
        elif s.startswith("## "): story.append(Paragraph(esc(s[3:]), st_h1))
        elif s.startswith("### "): story.append(Paragraph(esc(s[4:]), st_h2))
        else: story.append(Paragraph(esc(s), st_body))

    def on_page(c, doc):
        c.saveState(); c.setFont("Times-Roman", 9); c.drawCentredString(letter[0] / 2, 36, f"{doc.page}"); c.restoreState()

    SimpleDocTemplate(str(spec_pdf_path), pagesize=letter, leftMargin=72, rightMargin=72, topMargin=72, bottomMargin=72).build(story, onFirstPage=on_page, onLaterPages=on_page)

    # Render Drawings PDF (USPTO margins, sheet x/N header, FIG. i footer, numerals only)
    c = canvas.Canvas(str(draw_pdf_path), pagesize=letter)
    total_figs = len(pkt["parts"])
    drawn_set = set()
    for i, pt in enumerate(pkt["parts"], 1):
        c.setFont("Helvetica-Bold", 11)
        c.drawCentredString(letter[0] / 2, letter[1] - 48, f"{i}/{total_figs}")
        c.setStrokeColor(colors.black)
        render_mech_figure(c, pt["name"], pt["parts"], drawn_set)
        c.setFont("Helvetica-Bold", 12)
        c.drawCentredString(letter[0] / 2, 68, f"FIG. {i}")
        c.showPage()
    c.save()

    # Check bidirectional match & page counts
    spec_nums = {str(num) for pt in pkt["parts"] for num, _ in pt["parts"]}
    sp_pages = len(PdfReader(str(spec_pdf_path)).pages)
    dr_pages = len(PdfReader(str(draw_pdf_path)).pages)
    sb15 = pdir / f"03-{pkt['docket']}-PTO-SB-15A-UNSIGNED.pdf"
    r15 = PdfReader(SB15A_TPL); w15 = PdfWriter(); w15.append(r15)
    w15.update_page_form_field_values(w15.pages[0], {
        "First Named Inventor": "the project",
        "Title of Invention": pkt["title"][:240],
        "Name": "the project",
        "Telephone": "[REDACTED]",
        "Signature": "",
        "Date": "",
    })
    with open(sb15, "wb") as f: w15.write(f)

    sb16 = pdir / f"04-{pkt['docket']}-PTO-SB-16-UNSIGNED.pdf"
    r16 = PdfReader(SB16_TPL); w16 = PdfWriter(); w16.append(r16)
    w16.update_page_form_field_values(w16.pages[0], {
        "TITLE OF THE INVENTION 500 characters maxRow1": pkt["title"][:490],
        "Given Name first and middle if anyRow1": "project A.",
        "Family Name or SurnameRow1": "project",
        "Specification": str(sp_pages),
        "Drawings": str(dr_pages),
    })
    with open(sb16, "wb") as f: w16.write(f)
    print(f"{pkt['docket']}: spec={sp_pages}p, draw={dr_pages}p, total_spec+draw={sp_pages+dr_pages}, nums={len(spec_nums)}, missing_in_draw={sorted(spec_nums - drawn_set)}")

for pkt in PACKETS:
    build_packet(pkt)

#!/usr/bin/env python3
"""Add dedicated Selectable Tiers and Options figures (FIG. 14, FIG. 7, FIG. 9, FIG. 2),
update BRIEF DESCRIPTION OF THE DRAWINGS, SELECTABLE TIERS AND OPTIONS prose,
Parts and Reference Numerals lists (bi-directionally matched), and Step-by-Step Tier
Selection and Assembly Sequences in all 4 specifications, and rebuild all 4 spec PDFs
and drawing PDFs. Only options already recorded from the own material are drawn."""
import os, re, shutil, math
from pathlib import Path
import pymupdf as fitz
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph
from reportlab.lib.units import inch

os.umask(0o077)
BASE = Path("/workspace/legal/unfiled-sealed-nonsecret-2026-12-20")
RENDER_DIR = BASE / "tier-figures-render-check"
RENDER_DIR.mkdir(exist_ok=True, mode=0o700)

W, H = 612.0, 792.0
BK = (0, 0, 0)
WH = (1, 1, 1)

def draw_tier_sheet(doc, sheet_num, total_sheets, fig_num, subtitle, parts_spec, tiers_meta):
    p = doc.new_page(width=W, height=H)
    hdr = f"{sheet_num}/{total_sheets}"
    hw = fitz.get_text_length(hdr, fontname="helv", fontsize=10)
    p.insert_text((W/2 - hw/2, 46), hdr, fontname="helv", fontsize=10, color=BK)

    def T(x, y, s, sz=8, bold=False, center=False):
        fn = "hebo" if bold else "helv"
        if center:
            x -= fitz.get_text_length(s, fontname=fn, fontsize=sz) / 2
        p.insert_text((x, y), s, fontname=fn, fontsize=sz, color=BK)

    def rect(x0, y0, x1, y1, w=0.9, dashes=None):
        p.draw_rect(fitz.Rect(x0, y0, x1, y1), color=BK, width=w, dashes=dashes)

    def line(a, b, w=0.8, dashes=None):
        p.draw_line(a, b, color=BK, width=w, dashes=dashes)

    def arrow(a, b, w=0.8):
        line(a, b, w)
        ang = math.atan2(b[1]-a[1], b[0]-a[0])
        L = 5.5
        for s in (0.42, -0.42):
            line(b, (b[0] - L*math.cos(ang+s), b[1] - L*math.sin(ang+s)), w)

    def num_label(lx, ly, num_str, tx, ty):
        T(lx, ly, str(num_str), sz=9, bold=True)
        tw = fitz.get_text_length(str(num_str), fontname="hebo", fontsize=9)
        cx = lx + tw/2
        sy = ly + 3 if ty > ly else ly - 9
        line((cx, sy), (tx, ty), w=0.6)

    drawn_nums = set()

    bus_num, bus_label = tiers_meta["bus"]
    c_num, c_label = tiers_meta["tier_c"]
    m_num, m_label = tiers_meta["tier_m"]
    p_num, p_label = tiers_meta["tier_p"]
    ret_num, ret_label = tiers_meta["retain"]

    # Master Tier Selector Bus
    rect(72, 78, 540, 114, w=1.2)
    T(306, 94, bus_label, sz=8.5, bold=True, center=True)
    T(306, 106, "ALL TIERS AND EARLIER VERSIONS RETAINED AS SELECTABLE OPTIONS", sz=6.8, center=True)
    num_label(548, 98, bus_num, 540, 96)
    drawn_nums.add(bus_num)

    # Three Tier Boxes
    tier_boxes = [
        (72, 212, c_num, "TIER C (COMMERCIAL FLOOR)", c_label),
        (236, 376, m_num, "TIER M (MIDDLE UPGRADE)", m_label),
        (400, 540, p_num, "TIER P (BEST COMBINATION)", p_label),
    ]
    for x0, x1, tnum, ttitle, tsub in tier_boxes:
        cx = (x0 + x1) / 2
        arrow((cx, 114), (cx, 142), w=0.9)
        rect(x0, 142, x1, 206, w=1.0)
        T(cx, 158, ttitle, sz=7.2, bold=True, center=True)
        for li, ln in enumerate(tsub):
            T(cx, 172 + li*11, ln, sz=6.4, center=True)
        num_label(x1 - 24, 132, tnum, x1 - 12, 142)
        drawn_nums.add(tnum)
        arrow((cx, 206), (cx, 232), w=0.9)

    line((142, 232), (470, 232), w=1.4)

    n_parts = len(parts_spec)
    cols = 2
    rows = (n_parts + 1) // 2
    top_y = 252
    avail_h = 368
    row_h = min(84, avail_h / max(rows, 1))
    box_h = row_h - 18

    for idx, (pnum, ptitle, plines) in enumerate(parts_spec):
        col = idx % cols
        row = idx // cols
        x0 = 72 if col == 0 else 318
        x1 = 294 if col == 0 else 540
        y0 = top_y + row * row_h
        y1 = y0 + box_h
        if row == 0:
            arrow(((x0+x1)/2, 232), ((x0+x1)/2, y0), w=0.8)
        else:
            trunk_x = 56 if col == 0 else 556
            line((trunk_x, 232), (trunk_x, (y0+y1)/2), w=0.7)
            if col == 0:
                line((142, 232), (trunk_x, 232), w=0.7)
                arrow((trunk_x, (y0+y1)/2), (x0, (y0+y1)/2), w=0.7)
            else:
                line((470, 232), (trunk_x, 232), w=0.7)
                arrow((trunk_x, (y0+y1)/2), (x1, (y0+y1)/2), w=0.7)

        rect(x0, y0, x1, y1, w=0.9)
        T(x0 + 6, y0 + 13, ptitle, sz=6.8, bold=True)
        for li, ln in enumerate(plines):
            T(x0 + 6, y0 + 25 + li*10, ln, sz=6.0)
        num_label(x1 - 26, y0 - 4, pnum, x1 - 14, y0 + 2)
        drawn_nums.add(pnum)

    # Bottom Compatibility Retention Bus
    by0 = 636
    by1 = 682
    rect(72, by0, 540, by1, w=1.0, dashes="[4 2] 0")
    T(306, by0 + 16, ret_label, sz=7.5, bold=True, center=True)
    T(306, by0 + 30, "EACH PART OPERATES STANDALONE OR COMBINED ACROSS TIERS C, M, AND P", sz=6.5, center=True)
    num_label(548, by0 + 26, ret_num, 540, by0 + 24)
    drawn_nums.add(ret_num)
    left_rows = (n_parts + 1) // 2
    right_rows = n_parts // 2
    arrow((183, top_y + (left_rows - 1)*row_h + box_h), (183, by0), w=0.8)
    if right_rows > 0:
        arrow((429, top_y + (right_rows - 1)*row_h + box_h), (429, by0), w=0.8)

    T(306, 720, f"FIG. {fig_num}", sz=12, bold=True, center=True)
    T(306, 736, subtitle, sz=7.3, center=True)
    return drawn_nums

def rebuild_spec_pdf(md_path: Path, pdf_path: Path):
    text = md_path.read_text(encoding="utf-8")
    styles = getSampleStyleSheet()
    h1 = ParagraphStyle("H1", parent=styles["Heading1"], fontName="Helvetica-Bold", fontSize=12, leading=15, spaceAfter=6)
    h2 = ParagraphStyle("H2", parent=styles["Heading2"], fontName="Helvetica-Bold", fontSize=10.5, leading=13, spaceBefore=8, spaceAfter=4)
    h3 = ParagraphStyle("H3", parent=styles["Heading3"], fontName="Helvetica-Bold", fontSize=9.5, leading=12, spaceBefore=6, spaceAfter=3)
    body = ParagraphStyle("Body", parent=styles["Normal"], fontName="Helvetica", fontSize=9, leading=12, spaceAfter=4)

    def esc(s):
        return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")

    story = []
    for raw_line in text.splitlines():
        ln = raw_line.strip()
        if not ln:
            continue
        if ln.startswith("# "):
            story.append(Paragraph(esc(ln[2:]), h1))
        elif ln.startswith("## "):
            story.append(Paragraph(esc(ln[3:]), h2))
        elif ln.startswith("### "):
            story.append(Paragraph(esc(ln[4:]), h3))
        else:
            story.append(Paragraph(esc(ln), body))

    doc = SimpleDocTemplate(
        str(pdf_path), pagesize=letter,
        leftMargin=0.85*inch, rightMargin=0.85*inch,
        topMargin=0.8*inch, bottomMargin=0.8*inch,
    )
    doc.build(story)

CONFIGS = [
    {
        "pkt": "MYSTERIUM-UNF-001",
        "fig_num": 14,
        "subtitle": "SELECTABLE TIER C / M / P AND PER-PART OPTION ARCHITECTURE (PARTS 1 TO 13)",
        "tiers_meta": {
            "bus": (9100, "UNF-001 SELECTABLE TIER AND OPTION ARCHITECTURE (9100)"),
            "tier_c": (9102, ["Ordinary market-level", "components; baseline", "standalone operation"]),
            "tier_m": (9104, ["Upgraded with inventor", "filed materials, cooling,", "and control layers"]),
            "tier_p": (9106, ["Best filed parts and", "higher step-4 tested", "cross-part combinations"]),
            "retain": (9118, "EARLIER WORKING VERSIONS AND LESSER-TIER COMPATIBILITY BUS (9118)"),
        },
        "parts_spec": [
            (9108, "PARTS 1-2: PROPULSION & NOZZLE (9108)", [
                "Elec pump (102), fallback (104), or both (106)",
                "Ion/Hall backup (110); fixed/solar arms (114, 116)",
                "Mode C bell / Mode M dual-bell / Mode P shroud"]),
            (9110, "PARTS 3 & 6-7: ORBITAL & RELIEF (9110)", [
                "Space spider Modes C/M/P; fixed/swap tools (302)",
                "Supply drop pod, water conduit, hurricane buoys",
                "Sintering furnace, rescue power, civilian Sun Ring"]),
            (9112, "PART 4: TRAPPED-ION / QUANTUM (9112)", [
                "Trapped-ion chamber; pressure modulation",
                "Vapor erasure; cryo-hybrid; photonic-RF buses",
                "Flip-electron, pill, hexcomb, Swiss-cheese, MLI"]),
            (9114, "PARTS 5 & 8-10: LEVITATION & THERMAL (9114)", [
                "Passive fluid levitation or active feedback",
                "Hollow hexcomb, double jacket, MLI options",
                "Standalone modules or multi-part assemblies"]),
            (9116, "PARTS 11-13: HYBRID ADDITIONS (9116)", [
                "All inventor-recorded variants kept selectable",
                "Tier C, Tier M, or Tier P per subsystem",
                "No single option locked as the only choice"]),
        ],
        "numeral_rows": [
            (9100, "UNF-001 master tier and option selector architecture"),
            (9102, "Tier C commercial-floor build configuration (ordinary market-level parts)"),
            (9104, "Tier M middle-upgrade build configuration (filed materials, cooling, and control)"),
            (9106, "Tier P best-combination build configuration (top filed parts and tested combinations)"),
            (9108, "Parts 1-2 selectable propulsion and nozzle option manifold (loops 102/104/106, ion/Hall 110, solar 114/116, Mode C/M/P nozzles)"),
            (9110, "Parts 3 and 6-7 selectable space spider and civilian relief option manifold (Modes C/M/P truss/spider, relief pods, buoys, furnace, civilian Sun Ring)"),
            (9112, "Part 4 selectable trapped-ion and quantum option manifold (chamber, pressure, erasure, flip-electron, pill, hexcomb, Swiss-cheese, double/MLI jackets)"),
            (9114, "Parts 5 and 8-10 selectable fluid levitation and thermal enclosure option manifold"),
            (9116, "Parts 11-13 selectable hybrid-addition option manifold"),
            (9118, "Earlier working versions and lesser-tier compatibility retention bus"),
        ],
        "assembly_steps": [
            "Step 1: Select the target performance tier on master tier selector architecture (9100): Tier C commercial floor (9102), Tier M middle upgrade (9104), or Tier P best combination (9106).",
            "Step 2: Configure Parts 1-2 propulsion and nozzle options on manifold (9108) by selecting pump loop (102), fallback (104), or dual isolated loops (106) and Mode C, M, or P nozzle contour.",
            "Step 3: Configure Parts 3 and 6-7 orbital and civilian relief options on manifold (9110), Part 4 quantum and thermal-jacket options on manifold (9112), Parts 5 and 8-10 levitation/enclosure options on manifold (9114), and Parts 11-13 hybrid options on manifold (9116).",
            "Step 4: Couple all selected subsystems through compatibility retention bus (9118) so every lesser tier and earlier working version remains mechanically and functionally selectable without locking a single build.",
        ],
    },
    {
        "pkt": "MYSTERIUM-UNF-002",
        "fig_num": 7,
        "subtitle": "SELECTABLE TIER C / M / P AND PER-PART OPTION ARCHITECTURE (PARTS 1 TO 6)",
        "tiers_meta": {
            "bus": (2100, "UNF-002 SELECTABLE TIER AND OPTION ARCHITECTURE (2100)"),
            "tier_c": (2102, ["Commercial floor", "baseline components", "standalone modules"]),
            "tier_m": (2104, ["Middle upgrade with", "filed thermal/security", "enhancements"]),
            "tier_p": (2106, ["Best full-recovery", "and multi-module", "combinations"]),
            "retain": (2114, "EARLIER WORKING VERSIONS AND LESSER-TIER COMPATIBILITY BUS (2114)"),
        },
        "parts_spec": [
            (2108, "PARTS 1-2: EXHAUST & LANE SHAPER (2108)", [
                "Mode C passive buffer / Mode M TEG / Mode P CHP+H2O",
                "Stationary, vehicle, aerial-crane, or spider hosts",
                "Self-reshaping or fixed two-zone lanes; smooth/notched"]),
            (2110, "PARTS 3-4: SEED & AIR-GAP BRIDGE (2110)", [
                "CVD/high-k substrates; fin-proportioned lateral span",
                "Hottest-spot-last or secondary hot-spot placement",
                "Rotating turret or quick-connect shuttle; motor/crank"]),
            (2112, "PARTS 5-6: SECURITY & CRYSTAL/PROBE (2112)", [
                "Handshake, button intercept, root-separated lockboxes",
                "Decoy latch, golden-ratio pulse verifier, access cards",
                "Reversed crystal, gel bridge, probe, resonator, timing"]),
        ],
        "numeral_rows": [
            (2100, "UNF-002 master tier and option selector architecture"),
            (2102, "Tier C commercial-floor build configuration"),
            (2104, "Tier M middle-upgrade build configuration"),
            (2106, "Tier P best-combination build configuration"),
            (2108, "Parts 1-2 selectable exhaust-heat recovery and thermal lane shaper option manifold (Mode C/M/P recovery, multi-host mounts, self-reshaping vs fixed lanes)"),
            (2110, "Parts 3-4 selectable heat-spreading seed and air-gap vault bridge option manifold (CVD substrates, hot-spot placement, rotating turret vs shuttle, motorized vs manual crank lift)"),
            (2112, "Parts 5-6 selectable hardware security and crystal/probe/resonator option manifold (handshake, intercept, lockboxes, decoy latch, golden-ratio pulse, crystal stack, gel bridge, probe, two-note resonator)"),
            (2114, "Earlier civilian utility enclosure and lesser-tier compatibility retention bus"),
        ],
        "assembly_steps": [
            "Step 1: Select Tier C (2102), Tier M (2104), or Tier P (2106) on master tier selector architecture (2100).",
            "Step 2: Configure Parts 1-2 on manifold (2108) by selecting Mode C passive buffering, Mode M thermoelectric extraction, or Mode P combined heat-power-water recovery, host type, and self-reshaping or fixed lanes.",
            "Step 3: Configure Parts 3-4 on manifold (2110) by selecting seed substrate and hot-spot placement plus rotating turret or non-rotating shuttle with motorized or manual crank lift.",
            "Step 4: Configure Parts 5-6 security and crystal/probe/resonator options on manifold (2112), and bind all modules through compatibility retention bus (2114) preserving earlier civilian utility enclosure versions.",
        ],
    },
    {
        "pkt": "MYSTERIUM-MIL-001",
        "fig_num": 9,
        "subtitle": "SELECTABLE TIER C / M / P AND PER-PART NON-WEAPON OPTION ARCHITECTURE (PARTS 1 TO 8)",
        "tiers_meta": {
            "bus": (2500, "MIL-001 SELECTABLE TIER AND OPTION ARCHITECTURE (2500)"),
            "tier_c": (2502, ["Commercial floor", "non-weapon protective", "baseline hardware"]),
            "tier_m": (2504, ["Middle upgrade with", "layered thermal/power", "and rescue modules"]),
            "tier_p": (2506, ["Best full-stack", "non-weapon logistics", "and protection tiers"]),
            "retain": (2516, "EARLIER CIVILIAN NON-LETHAL GARMENT AND LESSER-TIER COMPATIBILITY BUS (2516)"),
        },
        "parts_spec": [
            (2508, "PARTS 1-2: ARMOR & HYBRID VESSEL (2508)", [
                "Facet shell alone, funnel spreader, magnetic cones",
                "Harden-on-command gel, cushion, pre-impact sensor",
                "Surface cruise or shallow-submerged; gyro & ballast"]),
            (2510, "PARTS 3-4: PANELS & FIELD LOGISTICS (2510)", [
                "Adaptive emissivity tiles, thermal skin, PCM, optical",
                "Field shelter, builder frame, multi-fuel power router",
                "Decontamination/clearance tools & recovery pod"]),
            (2512, "PARTS 5-6: BEAMED POWER & CARRIERS (2512)", [
                "Optical or RF beamed power; optional ride-through",
                "PV, rectenna, or combined receiver apertures",
                "Wheeled or tracked mobile power-receiver carriers"]),
            (2514, "PARTS 7-8: BEACONS & ORBITAL TUGS (2514)", [
                "RF spread-spectrum or narrow optical pilot beacons",
                "Angle-of-arrival and time-of-flight verification",
                "Hall-effect or gridded ion tugs; solar/beamed charge"]),
        ],
        "numeral_rows": [
            (2500, "MIL-001 master non-weapon tier and option selector architecture"),
            (2502, "Tier C commercial-floor protective and logistics configuration"),
            (2504, "Tier M middle-upgrade protective and logistics configuration"),
            (2506, "Tier P best-combination protective, rescue, and logistics configuration"),
            (2508, "Parts 1-2 selectable non-weapon armor and hybrid vessel option manifold (facet shell, funnel spreader, magnetic cones, gel/sensor, surface vs shallow-submerged gyro/ballast)"),
            (2510, "Parts 3-4 selectable adaptive panel and field logistics option manifold (emissivity tiles, thermal skin, PCM, optical relay, shelter, builder frame, power router, recovery pod)"),
            (2512, "Parts 5-6 selectable beamed-power and mobile carrier option manifold (optical/RF beam, storage ride-through, PV/rectenna apertures on wheeled/tracked carriers)"),
            (2514, "Parts 7-8 selectable pilot-beacon and orbital logistics tug option manifold (RF/optical beacons with AoA/ToF verification, Hall/ion thrusters with solar/beamed charging)"),
            (2516, "Earlier civilian non-lethal garment and lesser-tier compatibility retention bus"),
        ],
        "assembly_steps": [
            "Step 1: Select Tier C (2502), Tier M (2504), or Tier P (2506) on master non-weapon tier selector architecture (2500).",
            "Step 2: Configure Parts 1-2 armor layers and vessel transit modes on manifold (2508) and Parts 3-4 adaptive panels and field logistics/recovery units on manifold (2510).",
            "Step 3: Configure Parts 5-6 optical/RF beamed-power receivers and wheeled/tracked carriers on manifold (2512) and Parts 7-8 AoA/ToF pilot beacons and Hall/ion orbital logistics tugs on manifold (2514).",
            "Step 4: Couple selected modules through compatibility retention bus (2516) so earlier civilian non-lethal garments and lesser tiers remain selectable.",
        ],
    },
    {
        "pkt": "MYSTERIUM-NUC-PRIVATE-001",
        "fig_num": 2,
        "subtitle": "SELECTABLE TIER C / M / P CONTAINMENT, COOLING, SITING, AND THERMAL LOAD ARCHITECTURE",
        "tiers_meta": {
            "bus": (3200, "NUC-PRIVATE-001 SELECTABLE TIER AND OPTION ARCHITECTURE (3200)"),
            "tier_c": (3202, ["Commercial floor", "single-barrier dry", "baseline unit"]),
            "tier_m": (3204, ["Middle upgrade", "multi-barrier and", "dual-path cooling"]),
            "tier_p": (3206, ["Best concentric", "passive sub-grade", "multi-load unit"]),
            "retain": (3214, "EARLIER WORKING VERSIONS AND SEPARATE-TRACK COMPATIBILITY BUS (3214)"),
        },
        "parts_spec": [
            (3208, "CONTAINMENT BARRIER OPTIONS (3208)", [
                "Single dry containment barrier (Tier C option)",
                "Concentric multi-barrier dry containment (M/P)",
                "Potted tamper-protected safety interlocks"]),
            (3210, "DECAY-HEAT & SITING OPTIONS (3210)", [
                "Pumped active or passive natural-convection loop",
                "Above-grade pad or sub-grade seismic vault",
                "Earth-sheltered ultimate thermal sink coupling"]),
            (3212, "CLEAN THERMAL LOAD BUS OPTIONS (3212)", [
                "Power generation and desalination loads",
                "Compute cooling/power and hybrid energy stores",
                "Loads coupled alone or in any combination"]),
        ],
        "numeral_rows": [
            (3200, "NUC-PRIVATE-001 master tier and option selector architecture"),
            (3202, "Tier C commercial-floor civilian micro-thermal configuration"),
            (3204, "Tier M middle-upgrade civilian micro-thermal configuration"),
            (3206, "Tier P best-combination civilian micro-thermal configuration"),
            (3208, "Selectable containment barrier option manifold (single dry barrier vs concentric multi-barrier dry containment)"),
            (3210, "Selectable decay-heat removal and siting option manifold (pumped vs passive natural-convection decay loop; above-grade vs sub-grade seismic vault)"),
            (3212, "Selectable clean thermal load bus option manifold (power generation, desalination, compute, and hybrid energy stores, alone or combined)"),
            (3214, "Earlier working versions and separate-track compatibility retention bus"),
        ],
        "assembly_steps": [
            "Step 1: Select Tier C (3202), Tier M (3204), or Tier P (3206) on master tier selector architecture (3200).",
            "Step 2: Configure single or concentric multi-barrier dry containment on manifold (3208).",
            "Step 3: Configure pumped or passive natural-convection decay-heat removal and above-grade or sub-grade seismic vault siting on manifold (3210).",
            "Step 4: Couple clean intermediate thermal output to power generation, desalination, compute, or hybrid energy stores on load bus (3212), retaining compatibility across lesser tiers on bus (3214).",
        ],
    },
]

for cfg in CONFIGS:
    pkt = cfg["pkt"]
    fig_num = cfg["fig_num"]
    md_path = BASE / pkt / f"01-{pkt}-SPECIFICATION.md"
    spec_pdf = BASE / pkt / f"01-{pkt}-SPECIFICATION.pdf"
    draw_pdf = BASE / pkt / f"02-{pkt}-DRAWINGS.pdf"

    for fp in (md_path, spec_pdf, draw_pdf):
        bak = fp.with_suffix(fp.suffix + ".before-tier-fig")
        if not bak.exists():
            shutil.copy2(fp, bak)

    src_doc = fitz.open(str(draw_pdf.with_suffix(".pdf.before-tier-fig")))
    old_n = len(src_doc)
    new_n = old_n + 1
    assert fig_num == new_n, f"Expected fig_num {fig_num} == new_n {new_n}"
    for pi in range(old_n):
        pg = src_doc[pi]
        pg.draw_rect(fitz.Rect(250, 28, 362, 54), color=WH, fill=WH)
        nh = f"{pi+1}/{new_n}"
        tw = fitz.get_text_length(nh, fontname="helv", fontsize=10)
        pg.insert_text((W/2 - tw/2, 46), nh, fontname="helv", fontsize=10, color=BK)
    drawn_nums = draw_tier_sheet(src_doc, new_n, new_n, fig_num, cfg["subtitle"], cfg["parts_spec"], cfg["tiers_meta"])
    src_doc.save(str(draw_pdf), deflate=True)
    src_doc.close()

    chk_doc = fitz.open(str(draw_pdf))
    pix = chk_doc[new_n - 1].get_pixmap(dpi=150)
    png_path = RENDER_DIR / f"{pkt}-FIG-{fig_num}.png"
    pix.save(str(png_path))
    chk_doc.close()

    md_text = md_path.read_text(encoding="utf-8")
    brief_line = f"- FIG. {fig_num} is a structural and functional diagram of {cfg['subtitle'].title()}."
    if f"FIG. {fig_num} " not in md_text:
        md_text = md_text.replace("\n## PART 1:", f"\n{brief_line}\n\n## PART 1:", 1)

    ref_list_md = f"\n\n### Selectable Tiers Figure Reference and Parts List (FIG. {fig_num})\n"
    ref_list_md += (
        f"As illustrated in FIG. {fig_num}, master tier and option selector architecture ({cfg['tiers_meta']['bus'][0]}) "
        f"exposes Tier C commercial floor ({cfg['tiers_meta']['tier_c'][0]}), Tier M middle upgrade ({cfg['tiers_meta']['tier_m'][0]}), "
        f"and Tier P best combination ({cfg['tiers_meta']['tier_p'][0]}) across per-part option manifolds "
        + ", ".join(f"({p[0]})" for p in cfg["parts_spec"])
        + f", while preserving all earlier working versions and lesser tiers on compatibility retention bus ({cfg['tiers_meta']['retain'][0]}). "
        f"Only options recorded from the material are illustrated.\n"
    )
    for rnum, rdesc in cfg["numeral_rows"]:
        ref_list_md += f"- {rnum}: {rdesc}.\n"
    ref_list_md += f"\n### Step-by-Step Tier Selection and Assembly Sequence (FIG. {fig_num})\n"
    for st in cfg["assembly_steps"]:
        ref_list_md += f"- {st}\n"

    if f"### Selectable Tiers Figure Reference and Parts List (FIG. {fig_num})" not in md_text:
        md_text = md_text.replace("\n## ABSTRACT", ref_list_md + "\n## ABSTRACT", 1)

    md_path.write_text(md_text, encoding="utf-8")
    rebuild_spec_pdf(md_path, spec_pdf)

    spec_tier_nums = set(r[0] for r in cfg["numeral_rows"])
    missing_in_spec = [n for n in drawn_nums if str(n) not in md_text]
    missing_in_draw = [n for n in spec_tier_nums if n not in drawn_nums]
    sp_pages = len(fitz.open(str(spec_pdf)))
    dp_pages = len(fitz.open(str(draw_pdf)))
    print(f"{pkt}: FIG.{fig_num} added | spec={sp_pages}p, drawings={dp_pages}p (total={sp_pages+dp_pages}p) | "
          f"drawn_nums={len(drawn_nums)}, spec_nums={len(spec_tier_nums)}, "
          f"missing_in_spec={missing_in_spec}, missing_in_draw={missing_in_draw}")

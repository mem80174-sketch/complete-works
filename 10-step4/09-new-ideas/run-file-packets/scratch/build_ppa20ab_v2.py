#!/usr/bin/env python3
"""PPA-20A and PPA-20B v2 drawings + specification (brief description of drawings).

Same approach as PPA-20C v2: order charts plus labelled-box assembled,
sub-assembly and interconnection views. One figure per sheet. v1 files are
kept and not overwritten. Nothing is filed, sent, or paid.
"""
from __future__ import annotations

import html as htmlmod
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

from bs4 import BeautifulSoup
from pypdf import PdfReader
from reportlab.lib.colors import HexColor, black
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.pdfbase.pdfmetrics import stringWidth
from reportlab.pdfgen import canvas as pdfcanvas
from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle

ROOT = Path("/workspace/legal/09-new-ideas/run-file-packets-")
SCR = ROOT / "scratch"
FEE_URL = "https://www.uspto.gov/learning-and-resources/fees-and-payment/uspto-fee-schedule"
FEE_NOTE = "USPTO fee schedule, Effective January 19, 2025 (Last revised November 1, 2026)"
FEE_PROV = "65.00"
FEE_SIZE = "90.00"

# Official titles and dockets — unchanged from the v1 filing cards.
PACKETS = {
    "20A": {
        "family": "PPA-20A",
        "docket": "JX-PPA-020A",
        "title": (
            "BUILD DETAIL, PARTS LISTS AND ASSEMBLY ORDER FOR SERVICE AND CARE VEHICLES, "
            "FLOATING MODULES AND HULLS, POWER AND COMPUTE CAMPUSES, ORBITAL COMPUTE BLOCKS "
            "AND MULTI-FAB PARKS, AND OPTICAL MEMORY COMPUTING PACKAGES"
        ),
        "outdir": ROOT / "packets" / "JX-PPA-020A-PPA-20A",
        "html": SCR / "PPA-20A-spec.html",
        "v1_spec": "PPA-20A-specification.pdf",
    },
    "20B": {
        "family": "PPA-20B",
        "docket": "JX-PPA-020B",
        "title": (
            "BUILD DETAIL, PARTS LISTS AND ASSEMBLY ORDER FOR INTAKE AND RELEASE, PATH FAMILIES, "
            "EDGE STORES AND RECYCLE, FUNCTION-PLACED REGIONS AND FUNCTIONAL RACK FRAMES, "
            "CONTROL LAYERS, AND CONTAINER AND RACK ENCLOSURES"
        ),
        "outdir": ROOT / "packets" / "JX-PPA-020B-PPA-20B",
        "html": SCR / "PPA-20B-spec.html",
        "v1_spec": "PPA-20B-specification.pdf",
    },
}

# Proposed assembly-order steps, taken from the specification text (optional design choice
# brackets and message codes stripped; no energy kW/MW/kWh figures added).
ORDERS = {
    "64/204,907": [
        (1, "Build each shell of body 10 as a frame of steel or aluminium extrusions with composite or aluminium skin panels."),
        (2, "Fit the guides on which the shells slide apart in parallel."),
        (3, "Fit each wheel with its independent suspension travelling vertically into the frame and with its steering for lateral movement, and fit traction battery 14 low in the body."),
        (4, "Fit the hydraulic ramp in the clear middle."),
        (5, "Hang the opening sections and fit one stowage latch 52 and one actuator 58 to each."),
        (6, "Fit bins 22, rail 55, arms 54 and the robot positions along the sides and stock the bins."),
        (7, "Run each interlock channel 42, 44, 46, 48 and 52 as its own separately routed harness to its own input of controller 40, and wire emergency stop 50 in the actuator power feed."),
        (8, "Test each channel by opening it alone and confirming that it blocks its step."),
    ],
    "64/204,951": [
        (1, "Lay out the grid of cells 104 and a frame holding thermosyphons 110 on a floating base or an ice base."),
        (2, "Spray or pour fibre slurry in a layer of about 50 mm to 150 mm."),
        (3, "Freeze the layer; repeat the spray and freeze so the cells 104 and thermosyphons 110 are embedded as the layers rise."),
        (4, "Apply envelope 120 and wear skin 126."),
        (5, "Connect chiller 122."),
        (6, "Cold-cure, holding body 102 at or below about -15 degrees C, for example -15 to -20 degrees C as read by sensors 130, before any working load."),
        (7, "Launch."),
    ],
    "64/204,976": [
        (1, "Material yard 402 receives plate, alloy stock and blocks 214."),
        (2, "Panel factory 404 laser-welds panels 200; parallel line 406 robot-welds skins 302, 304 to connectors 306 and then pumps core 308 between the skins, which serve as permanent formwork."),
        (3, "Composite shop 408 makes superstructure 140."),
        (4, "In covered block halls 410 the panels are assembled into blocks of about 500 t to 2,000 t, blocks 214 and grids 218 are installed in voids 210, and pipe, cable and ducts are installed so each block leaves pre-outfitted."),
        (5, "Gantry cranes 412 lift the blocks into graving dock 414 where the hull is erected and closed; superstructure 140 is lifted on as one or more units; dock gate 416 is opened, the dock flooded, and the structure floated to outfitting pier 418."),
    ],
    "64/204,991": [
        (1, "Pour pads."),
        (2, "Set a factory-built compute block 32 with its power skid 36 and cooling skid 38 on each pad."),
        (3, "Connect power skid 36 to tie 20, transformers 22 and DC bus 24."),
        (4, "Connect cooling skid 38 to loop 60, dry coolers 62 and heat pumps 64."),
        (5, "Fill, pressure-test and flush loop 60 before racks 34 are energised."),
        (6, "Commission controller 50 with simulated grid-stress signals, measuring the time to stop grid import, before live export."),
    ],
    "64/205,008": [
        (1, "Integrate racks 120, cold plates 122 and loop 124 on the ground in launch-sized segments together with folded arrays 110 and radiators 130."),
        (2, "Launch the segments."),
        (3, "Dock the segments in orbit through standard docking ports."),
        (4, "Connect loop 124 across segments with quick-disconnects."),
        (5, "Deploy arrays 110 and radiators 130."),
        (6, "Align links 140 and 145."),
    ],
    "64/205,021": [
        (1, "Pre-grade pads 12 and corridors 14."),
        (2, "Cast elements 24 in reusable molds at yard 30."),
        (3, "Erect bays 22 from elements 24."),
        (4, "Install cleanroom modules 26."),
        (5, "Crane in tested skids 28."),
        (6, "Connect the building to gas island 40 and power island 50. Repeat for further buildings with the same molds and kit 20."),
    ],
    "64/205,038": [
        (1, "Make memory dies 34 with power and ground through-vias only and a light-receive area 120 on each die."),
        (2, "Make the optical layers: waveguide and prism layers (102, 104, 106) on silicon or glass; where electro-optic use is wanted, bond thin-film lithium niobate on the base or interposer die only, at room temperature."),
        (3, "Make the base die with emitter and coupler array 142."),
        (4, "Make top latch die 122 with detector 124."),
        (5, "Make cooling dies 200 with power through-vias through the fins, sealed optical pillars 36 and anti-reflection coatings."),
        (6, "Test every die before stacking, including an optical test at the photodetector, and run latch self-test 310 so bad tiles are sorted out (312) before attach."),
        (7, "Stack dies by die-to-wafer copper-to-copper hybrid bonding, 8 to 16 high."),
        (8, "Place towers 32 on or beside processor 30 on substrate 26 or base 136 by 2.5D or 3D assembly; preferably seat towers on a light-coupled seat so a failed tower can be replaced (318)."),
        (9, "Fit pluggable laser modules at the package edge with fibre 44 to the couplers; glass waveguides with glass fibre attach allow passive alignment."),
        (10, "Final test: link margin, spare-channel remap, burn-in and thermal cycling, with signal 300 fed forward to the test handler (316) and lasers gated by 304 during test."),
        (11, "Mount packages 20 on trays 18, fit case 210, vents 212 and dry-gas fill 240, connect trays to rack 14 and coolant unit 244, and connect tray lasers 40 and backup laser 42."),
    ],
    "64/205,050": [
        (1, "Mount cone 842 behind opening 840."),
        (2, "Fit door 844 and gate 848 at the throat."),
        (3, "Join takeoff 846 from door 844 to the package path."),
        (4, "Place member 860 with load station 862 aligned to door 844."),
        (5, "Fit stations 864 and 866 and catch 868."),
        (6, "Add the optional ratio mechanism, pin or granular array, levitation support, hub and meter."),
        (7, "Sequence of use: load at door 844, index, release, catch."),
    ],
    "64/205,061": [
        (1, "Lay path pairs 850 and stacks 852 (or 854) with lanes 856 and 858 in the package."),
        (2, "Map nodes 890 and place element 894 at node 892."),
        (3, "Size lanes 896 to their spots and place unit 898 at the condense point."),
        (4, "Fit split 872 with lanes 874, 876 and boost 878."),
        (5, "Build trunk 900 to midpoint 902 with depot 904."),
        (6, "Connect interface 906 to the control layer of section 6."),
    ],
    "64/205,065": [
        (1, "Mount store 880 beside the tray site and extend it to the rack edge (882)."),
        (2, "Add focus 884."),
        (3, "Fit buffer 886 between the door or path and the store."),
        (4, "Place depot 888 mid-rack."),
        (5, "At each loss node 908 fit unit 910 with grabber 914 or tap 916 and return path 912."),
        (6, "Repeat at further nodes, each unit capped at its own remainder; add the jam detector."),
    ],
    "64/205,075": [
        (1, "Form regions 922, 920 and 918 in that order from intake to compute."),
        (2, "Mark placement 924."),
        (3, "Build unit 936 from sections 938 joined at parting lines 940 (or a monolith 934)."),
        (4, "Build frame 926 with power rail 928, heat channel 930 and short path 932, then fit the trays."),
    ],
    "64/205,084": [
        (1, "Connect the control layer to the state outputs and command inputs of each part listed."),
        (2, "Commission one command at a time."),
        (3, "Then enable coordinated operation."),
        (4, "Utilization is raised toward, and not above, a physical limit of the hardware."),
    ],
    "64/205,090": [
        (1, "Choose the enclosure and rack shapes from the open menu."),
        (2, "Build enclosure 942 as rack 954 (or walls 956 and floor 958 as racks)."),
        (3, "Pack interior 962."),
        (4, "Encase each component (968) in its housing 964."),
        (5, "Fit flood ports 970 and tiles 972 with channels 974."),
        (6, "Fill with medium 966, check the seals, and connect ports for combined fill, empty and seal."),
        (7, "Connect outside feeds straight through the wall to the rack structure."),
    ],
}


def txt(el) -> str:
    return re.sub(r"\s+", " ", el.get_text(" ", strip=True)).strip


def walk_until(start, stop_names):
    nodes = []
    sib = start.find_next_sibling
    while sib and sib.name not in stop_names:
        nodes.append(sib)
        sib = sib.find_next_sibling
    return nodes


def parse_numeral_tokens(s: str):
    s = s.replace("–", "-").replace("—", "-")
    s = re.sub(r"\([^)]*\)", " ", s)
    raw = re.split(r",|;|\band\b", s)
    out = []
    for t in raw:
        t = t.strip
        if not t:
            continue
        # "500-series" / "600-series"
        m = re.fullmatch(r"(\d+)\s*-?\s*series", t, re.I)
        if m:
            base = int(m.group(1))
            out.append(("series", base, base + 99))
            continue
        m = re.fullmatch(r"(\d+)\s*-\s*(\d+)", t)
        if m:
            out.append(("range", int(m.group(1)), int(m.group(2))))
            continue
        m = re.fullmatch(r"(\d{3}):(\d+)", t)
        if m:
            out.append(("xref", m.group(1), m.group(2)))
            continue
        # slashes inside a leftover token: "500 / 502 / 504" or "500-series / 600-series"
        if "/" in t:
            for piece in t.split("/"):
                piece = piece.strip
                if not piece:
                    continue
                m2 = re.fullmatch(r"(\d+)\s*-?\s*series", piece, re.I)
                if m2:
                    base = int(m2.group(1))
                    out.append(("series", base, base + 99))
                    continue
                m2 = re.fullmatch(r"(\d+)\s*-\s*(\d+)", piece.replace("–", "-"))
                if m2:
                    out.append(("range", int(m2.group(1)), int(m2.group(2))))
                elif re.fullmatch(r"\d+", piece):
                    out.append(("num", piece))
                else:
                    out.append(("text", piece))
            continue
        if re.fullmatch(r"\d+", t):
            out.append(("num", t))
            continue
        out.append(("text", t))
    return out


def ref_int(ref: str):
    m = re.fullmatch(r"\d+", ref.strip)
    return int(m.group(0)) if m else None


def spans_from_ref(ref: str):
    """Integer values and ranges written in a parts-table Ref cell (including grouped refs)."""
    s = ref.replace("–", "-").replace("—", "-")
    spans = []
    for m in re.finditer(r"(\d+)\s*-\s*(\d+)", s):
        spans.append((int(m.group(1)), int(m.group(2))))
    tmp = re.sub(r"\d+\s*-\s*\d+", " ", s)
    for m in re.finditer(r"\d+", tmp):
        n = int(m.group(0))
        spans.append((n, n))
    return spans


def spans_overlap(spans, lo, hi) -> bool:
    return any(not (b < lo or a > hi) for a, b in spans)


def part_matches_token(ref: str, tok, app_suffix=None) -> bool:
    kind = tok[0]
    if kind == "num":
        if ref.strip == tok[1] or ref.strip.endswith(":" + tok[1]):
            return True
        n = int(tok[1])
        return spans_overlap(spans_from_ref(ref), n, n)
    if kind in {"range", "series"}:
        return spans_overlap(spans_from_ref(ref), tok[1], tok[2])
    if kind == "xref":
        # 038:306 matches "038:306" or "306" when looking up a foreign numeral
        if ref.strip in {f"{tok[1]}:{tok[2]}", tok[2]} or ref.strip.endswith(":" + tok[2]):
            return True
        n = int(tok[2])
        return spans_overlap(spans_from_ref(ref), n, n)
    if kind == "text":
        return ref.strip == tok[1]
    return False


def extract_families(html_path: Path, extra_parts=None):
    soup = BeautifulSoup(html_path.read_text(encoding="utf-8"), "lxml")
    families = []
    all_parts_global = []
    for h in soup.find_all(["h2", "h3"]):
        title = txt(h)
        nodes = walk_until(h, {"h2", "h3"})
        m = re.search(r"application\s+(64/\d{3},\d{3})", title, re.I)
        is_fam = h.name == "h3" and m
        fam = None
        if is_fam:
            fam = {
                "heading": title,
                "appno": m.group(1),
                "short": re.sub(
                    r"^\d+[A-Z]?\.\s*",
                    "",
                    re.sub(r"\s*\(application 64/\d{3},\d{3}\)\s*$", "", title),
                ).strip,
                "label": None,
                "sa": [],
                "parts": [],
            }
        section_parts = []
        for n in nodes:
            if n.name == "p" and fam is not None:
                t = txt(n)
                mm = re.search(r"(PPA-\d+|FS-[A-G])\s*/\s*application", t)
                if mm:
                    fam["label"] = mm.group(1)
            if n.name != "table":
                continue
            rows = n.find_all("tr")
            if not rows:
                continue
            heads = [txt(c) for c in rows[0].find_all(["th", "td"])]
            if not heads:
                continue
            if heads[0] in {"ID"} and any("Sub-assembly" in x for x in heads):
                if fam is not None:
                    for r in rows[1:]:
                        cells = [txt(c) for c in r.find_all(["td", "th"])]
                        if len(cells) >= 3:
                            fam["sa"].append(
                                {
                                    "id": cells[0],
                                    "name": cells[1],
                                    "numerals": cells[2],
                                    "nparts_claimed": cells[3] if len(cells) > 3 else "",
                                    "figs": cells[4] if len(cells) > 4 else "",
                                }
                            )
                continue
            if heads[0].lower.startswith("ref"):
                name_idx = 1
                for i, hd in enumerate(heads):
                    if hd.lower.startswith("part"):
                        name_idx = i
                        break
                for r in rows[1:]:
                    cells = [txt(c) for c in r.find_all(["td", "th"])]
                    if not cells:
                        continue
                    rec = {
                        "ref": cells[0],
                        "name": cells[name_idx] if len(cells) > name_idx else cells[-1],
                        "section": title,
                    }
                    section_parts.append(rec)
                    all_parts_global.append(rec)
        if fam is not None:
            fam["parts"] = section_parts
            if not fam["label"]:
                fam["label"] = fam["appno"]
            families.append(fam)

    # 20B section 6A repeats a complete FS-F list — attach those parts to 64/205,084
    extra_by_app = extra_parts or {}
    for fam in families:
        add = [p for p in all_parts_global if p["section"].startswith("6A.") and fam["appno"] == "64/205,084"]
        if add:
            have = {(p["ref"], p["name"]) for p in fam["parts"]}
            for p in add:
                if (p["ref"], p["name"]) not in have:
                    fam["parts"].append(p)
                    have.add((p["ref"], p["name"]))
        # also 8A template-fix numerals are optional design choice and not in SA tables; leave them out of exploded views
    return families, all_parts_global


def assign_parts_to_sas(fam, xref_lookup):
    """Match parts-table rows to each SA from the SA numeral field. Exclusive: earlier SAs win."""
    claimed = set
    for sa in fam["sa"]:
        toks = parse_numeral_tokens(sa["numerals"])
        matched = []
        for p in fam["parts"]:
            key = (p["ref"], p["name"])
            if key in claimed:
                continue
            if any(part_matches_token(p["ref"], tok) for tok in toks):
                display = p["ref"]
                for tok in toks:
                    if tok[0] == "xref" and part_matches_token(p["ref"], tok):
                        display = f"{tok[1]}:{tok[2]}"
                        break
                matched.append({"ref": display, "name": p["name"]})
                claimed.add(key)
        # xref tokens (038:306) may need a name from the other packet
        for tok in toks:
            if tok[0] == "xref":
                display_ref = f"{tok[1]}:{tok[2]}"
                if any(x["ref"] in {display_ref, tok[2], f"038:{tok[2]}"} for x in matched):
                    continue
                name = xref_lookup.get(tok[2]) or xref_lookup.get(display_ref) or "part of the related application"
                matched.append({"ref": display_ref, "name": name})
            elif tok[0] == "num":
                if any(x["ref"] == tok[1] for x in matched):
                    continue
                # listed in the SA table but no parts-row in this section
                name = xref_lookup.get(tok[1])
                if name:
                    matched.append({"ref": tok[1], "name": name})
                else:
                    matched.append({"ref": tok[1], "name": "as named in the parts list"})
        # stable unique by ref
        seen = set
        uniq = []
        for p in matched:
            if p["ref"] in seen:
                continue
            seen.add(p["ref"])
            uniq.append(p)
        sa["parts"] = uniq
    leftovers = []
    for p in fam["parts"]:
        if (p["ref"], p["name"]) not in claimed:
            # skip SA table rows accidentally scraped
            if str(p["ref"]).startswith("SA-"):
                continue
            leftovers.append(p)
    fam["leftovers"] = leftovers


def named_only(sa) -> bool:
    blob = (sa.get("name") or "") + " " + (sa.get("id") or "")
    return bool(re.search(r"named only|sealed matching|owner-only stop", blob, re.I))


def build_catalog(families):
    catalog = []
    nfam = len(families)
    # FIG. 1..N order charts
    for i, fam in enumerate(families, 1):
        catalog.append(
            {
                "fig": i,
                "kind": "order",
                "fam": fam,
                "list_id": "A-3",
                "title": f"Proposed assembly sequence for {fam['short']} (application {fam['appno']}).",
            }
        )
    fig = nfam + 1
    for fam in families:
        catalog.append(
            {
                "fig": fig,
                "kind": "assembled",
                "fam": fam,
                "list_id": "A-1",
                "title": f"Proposed assembled view of every sub-assembly for {fam['short']} (application {fam['appno']}).",
            }
        )
        fig += 1
        for j, sa in enumerate(fam["sa"], 1):
            catalog.append(
                {
                    "fig": fig,
                    "kind": "exploded",
                    "fam": fam,
                    "list_id": f"A-2.{j}",
                    "sa": sa,
                    "title": f"Proposed sub-assembly view of {sa['id']}, {sa['name']} (application {fam['appno']}).",
                }
            )
            fig += 1
        catalog.append(
            {
                "fig": fig,
                "kind": "interconnect",
                "fam": fam,
                "list_id": "A-4",
                "title": f"Proposed interconnection map of the sub-assemblies for {fam['short']} (application {fam['appno']}).",
            }
        )
        fig += 1
    return catalog


def wrap(text, font, size, max_w):
    words = str(text).split
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip
        if stringWidth(trial, font, size) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines or [""]


def page_frame(c, fig, total, caption, docket, proposed=True, named_only_flag=False):
    W, H = letter
    c.setStrokeColorRGB(0, 0, 0)
    c.setFillColorRGB(0, 0, 0)
    c.setLineWidth(0.8)
    c.rect(0.45 * inch, 0.45 * inch, W - 0.9 * inch, H - 0.9 * inch)
    c.setFont("Times-Bold", 11)
    c.drawCentredString(W / 2, 0.82 * inch, f"FIG. {fig}")
    c.setFont("Times-Roman", 7)
    notes = caption
    if proposed:
        notes += " Proposed: sub-assembly grouping and this view are not stated in the earlier filing."
    if named_only_flag:
        notes += " Named only: no keys, codes, timings or parameters are shown."
    lines = wrap(notes, "Times-Roman", 7, W - 1.15 * inch)
    y = 0.70 * inch
    for line in lines[:3]:
        c.drawCentredString(W / 2, y, line)
        y -= 8.5
    c.setFont("Times-Roman", 8)
    c.drawString(0.55 * inch, 0.50 * inch, docket)
    c.drawRightString(W - 0.55 * inch, 0.50 * inch, f"Sheet {fig} of {total}")
    return (0.6 * inch, 1.05 * inch, W - 0.6 * inch, H - 0.65 * inch)


def box(c, x, y, w, h, lines, font="Helvetica", size=7, lw=0.7):
    c.setLineWidth(lw)
    c.setStrokeColorRGB(0, 0, 0)
    c.setFillColorRGB(1, 1, 1)
    c.rect(x, y, w, h, stroke=1, fill=1)
    c.setFillColorRGB(0, 0, 0)
    total_h = len(lines) * (size + 1.5)
    ty = y + h / 2 + total_h / 2 - size
    for line in lines:
        c.setFont(font, size)
        c.drawCentredString(x + w / 2, ty, line)
        ty -= size + 1.5


def draw_order(c, item, total, docket):
    fam = item["fam"]
    steps = ORDERS[fam["appno"]]
    inner = page_frame(c, item["fig"], total, item["title"], docket, proposed=True)
    x0, y0, x1, y1 = inner
    c.setFont("Helvetica-Bold", 9)
    c.drawCentredString((x0 + x1) / 2, y1 - 14, f"A-3  Proposed assembly sequence  —  {fam['label']}  {fam['appno']}")
    n = len(steps)
    gap_y = 8 if n >= 10 else 10
    bw = min(500, x1 - x0 - 28)
    bh = min(44, ((y1 - y0 - 46) - (n - 1) * gap_y) / max(n, 1))
    size = 7 if n >= 10 or bh < 32 else 8
    cx = (x0 + x1) / 2
    x = cx - bw / 2
    top = y1 - 30
    for i, (num, title) in enumerate(steps):
        y = top - (i + 1) * bh - i * gap_y
        label = f"({num})  {title}"
        lines = wrap(label, "Helvetica", size, bw - 12)
        # keep to what fits in the box
        max_lines = max(1, int(bh // (size + 1.5)))
        if len(lines) > max_lines:
            lines = lines[:max_lines]
            if not lines[-1].endswith("."):
                lines[-1] = lines[-1].rstrip(" ,;") + "…"
        box(c, x, y, bw, bh, lines, size=size, lw=0.9)
        if i < n - 1:
            c.setLineWidth(0.8)
            c.line(cx, y, cx, y - gap_y + 2)
            c.line(cx, y - gap_y + 2, cx - 4, y - gap_y + 8)
            c.line(cx, y - gap_y + 2, cx + 4, y - gap_y + 8)
    c.setFont("Helvetica-Oblique", 7)
    c.drawCentredString(cx, y0 + 6, "Steps run from top to bottom in the numbered order. This order is proposed.")


def draw_assembled(c, item, total, docket):
    fam = item["fam"]
    sas = fam["sa"]
    named = any(named_only(sa) for sa in sas)
    inner = page_frame(c, item["fig"], total, item["title"], docket, proposed=True, named_only_flag=named)
    x0, y0, x1, y1 = inner
    c.setFont("Helvetica-Bold", 9)
    c.drawCentredString((x0 + x1) / 2, y1 - 14, f"A-1  Proposed assembled view  —  {fam['label']}  {fam['appno']}")
    n = len(sas)
    cols = 2 if n > 1 else 1
    rows = (n + cols - 1) // cols
    gap_x, gap_y = 16, 12
    bw = ((x1 - x0) - 20 - (cols - 1) * gap_x) / cols
    bh = min(70, ((y1 - y0 - 54) - (rows - 1) * gap_y) / max(rows, 1))
    start_y = y1 - 36 - bh
    for i, sa in enumerate(sas):
        col = i % cols
        row = i // cols
        x = x0 + 10 + col * (bw + gap_x)
        y = start_y - row * (bh + gap_y)
        extra = "  (named only)" if named_only(sa) else ""
        lines = wrap(f"{sa['id']}  {sa['name']}{extra}", "Helvetica-Bold", 7, bw - 10)
        lines += wrap(f"Numerals {sa['numerals']}", "Helvetica", 7, bw - 10)
        box(c, x, y, bw, bh, lines, size=7)
    c.setFont("Helvetica-Oblique", 7)
    note = "Each block is a proposed sub-assembly of the apparatus. Part numerals come from the related application as listed in this specification."
    if fam.get("leftovers"):
        note += " Further named numerals that are not in these sub-assemblies stay in the parts list and do not have a separate exploded view."
    lines = wrap(note, "Helvetica-Oblique", 7, x1 - x0 - 8)
    y = y0 + 6 + 8.5 * (len(lines) - 1)
    for line in lines[:2]:
        c.drawCentredString((x0 + x1) / 2, y, line)
        y -= 8.5


def draw_exploded(c, item, total, docket):
    fam = item["fam"]
    sa = item["sa"]
    parts = sa.get("parts") or []
    named = named_only(sa)
    inner = page_frame(c, item["fig"], total, item["title"], docket, proposed=True, named_only_flag=named)
    x0, y0, x1, y1 = inner
    c.setFont("Helvetica-Bold", 9)
    sa_name = sa["name"]
    head = f"{item['list_id']}  {sa['id']}  {sa_name}"
    if named and "named only" not in sa_name.lower:
        head += "  —  named only"
    # shrink heading if needed
    if stringWidth(head, "Helvetica-Bold", 9) > (x1 - x0 - 8):
        c.setFont("Helvetica-Bold", 7)
    c.drawCentredString((x0 + x1) / 2, y1 - 12, head)
    c.setFont("Helvetica", 7)
    c.drawCentredString((x0 + x1) / 2, y1 - 24, f"{fam['label']}  {fam['appno']}    {len(parts)} parts from the parts table")
    if not parts:
        c.setFont("Helvetica-Oblique", 9)
        c.drawCentredString((x0 + x1) / 2, (y0 + y1) / 2, "No separately tagged parts for this sub-assembly in the parts table.")
        return
    n = len(parts)
    if n <= 8:
        cols, size = 2, 8
    elif n <= 18:
        cols, size = 2, 7
    elif n <= 28:
        cols, size = 3, 6.5
    elif n <= 44:
        cols, size = 4, 6
    else:
        cols, size = 5, 5.5
    rows = (n + cols - 1) // cols
    gap_x, gap_y = 8, 6
    top = y1 - 36
    bot = y0 + 14
    bw = ((x1 - x0) - 16 - (cols - 1) * gap_x) / cols
    bh = min(40, ((top - bot) - (rows - 1) * gap_y) / max(rows, 1))
    for i, p in enumerate(parts):
        col = i % cols
        row = i // cols
        shift = row * 2
        x = x0 + 8 + col * (bw + gap_x) + shift
        y = top - (row + 1) * bh - row * gap_y
        name = p["name"]
        # never put energy figures on the drawing; names already have none
        lines = wrap(f"{p['ref']}    {name}", "Helvetica", size, bw - 8)
        max_lines = max(1, int(bh // (size + 1.2)))
        if len(lines) > max_lines:
            lines = lines[:max_lines]
        box(c, x, y, bw - 4, bh, lines, size=size, lw=0.6)
    c.setFont("Helvetica-Oblique", 7)
    foot = "Sub-assembly view. Each box is one part from the parts table, identified by its numeral and name."
    if named:
        foot += " Named only."
    c.drawCentredString((x0 + x1) / 2, y0 + 4, foot)


def draw_interconnect(c, item, total, docket):
    fam = item["fam"]
    sas = fam["sa"]
    named = any(named_only(sa) for sa in sas)
    inner = page_frame(c, item["fig"], total, item["title"], docket, proposed=True, named_only_flag=named)
    x0, y0, x1, y1 = inner
    c.setFont("Helvetica-Bold", 9)
    c.drawCentredString((x0 + x1) / 2, y1 - 14, f"A-4  Proposed interconnection map  —  {fam['label']}  {fam['appno']}")
    n = len(sas)
    bw = min(380, x1 - x0 - 40)
    gap = 14 if n <= 6 else 10
    bh = min(40, ((y1 - y0 - 50) - (n - 1) * gap) / max(n, 1))
    cx = (x0 + x1) / 2
    top = y1 - 40
    for i, sa in enumerate(sas):
        y = top - (i + 1) * bh - i * gap
        x = cx - bw / 2
        extra = " (named only)" if named_only(sa) else ""
        lines = wrap(f"{sa['id']}  {sa['name']}{extra}", "Helvetica", 7.5, bw - 10)
        box(c, x, y, bw, bh, lines, size=7.5, lw=0.9)
        if i < n - 1:
            c.setLineWidth(0.9)
            c.line(cx, y, cx, y - gap + 2)
            c.line(cx, y - gap + 2, cx - 4, y - gap + 9)
            c.line(cx, y - gap + 2, cx + 4, y - gap + 9)
    c.setFont("Helvetica-Oblique", 7)
    note = "Arrows show the proposed assembly order of the sub-assemblies."
    if fam.get("leftovers"):
        note += " Further named numerals not placed in a sub-assembly stay in the parts list and are not a separate exploded view."
    lines = wrap(note, "Helvetica-Oblique", 7, x1 - x0 - 8)
    y = y0 + 6 + 8.5 * (len(lines) - 1)
    for line in lines[:2]:
        c.drawCentredString(cx, y, line)
        y -= 8.5


def write_drawings(catalog, out_pdf: Path, docket: str, pack_id: str):
    total = len(catalog)
    out_pdf.parent.mkdir(parents=True, exist_ok=True)
    c = pdfcanvas.Canvas(str(out_pdf), pagesize=letter)
    c.setTitle(f"PPA-{pack_id} drawings v2")
    c.setAuthor("the project")
    for item in catalog:
        kind = item["kind"]
        if kind == "order":
            draw_order(c, item, total, docket)
        elif kind == "assembled":
            draw_assembled(c, item, total, docket)
        elif kind == "exploded":
            draw_exploded(c, item, total, docket)
        elif kind == "interconnect":
            draw_interconnect(c, item, total, docket)
        else:
            raise SystemExit(kind)
        c.showPage
    c.save
    out_pdf.chmod(0o600)
    return total


def brief_html(catalog, pack_id: str, families) -> str:
    nfam = sum(1 for it in catalog if it["kind"] == "order")
    n = len(catalog)
    labels = ", ".join(f"{f['label']}" for f in families)
    intro = (
        f"<h2>Brief description of the drawings</h2>\n"
        f"<p>The drawings of this application are black-and-white line drawings. "
        f"They are labelled-box schematic views (order charts, assembled views, "
        f"sub-assembly views and interconnection maps), not pictorial views of the apparatus. "
        f"FIG. 1 through FIG. {nfam} are the proposed assembly-order charts, one for each of "
        f"{labels}, in that order. The step content of those charts is the proposed assembly "
        f"order already stated in the corresponding section of this specification. "
        f"FIG. {nfam + 1} through FIG. {n} are the proposed assembled views, sub-assembly views "
        f"and interconnection maps, in the same family order. Every listed sub-assembly has a view. "
        f"The figure numbers of this application are not the figure numbers of the earlier filings. "
        f"A reference in a parts table to a figure is a reference to a figure of the earlier filing "
        f"named in that section, unless this application is expressly named. "
        f"Sub-assembly grouping and assembly order are proposed. "
        f"No new technical content is added by these drawings beyond the parts, numerals, "
        f"sub-assemblies and proposed assembly order already stated in this specification.</p>\n"
        f"<table>\n"
        f"<tr><th>FIG.</th><th>Drawing</th><th>What it shows</th></tr>\n"
    )
    rows = []
    for it in catalog:
        what = it["title"].rstrip(".")
        lab = it["fam"]["label"]
        rows.append(
            f"<tr><td>FIG. {it['fig']}</td><td>{htmlmod.escape(it['list_id'])} ({htmlmod.escape(lab)})</td>"
            f"<td>{htmlmod.escape(what)}</td></tr>"
        )
    return intro + "\n".join(rows) + "\n</table>\n"


def brief_md(catalog, families) -> str:
    nfam = sum(1 for it in catalog if it["kind"] == "order")
    n = len(catalog)
    labels = ", ".join(f["label"] for f in families)
    rows = [
        "## Brief description of the drawings",
        "",
        "The drawings of this application are black-and-white line drawings. "
        "They are labelled-box schematic views (order charts, assembled views, "
        "sub-assembly views and interconnection maps), not pictorial views of the apparatus. "
        f"FIG. 1 through FIG. {nfam} are the proposed assembly-order charts, one for each of "
        f"{labels}, in that order. The step content of those charts is the proposed assembly "
        "order already stated in the corresponding section of this specification. "
        f"FIG. {nfam + 1} through FIG. {n} are the proposed assembled views, sub-assembly views "
        "and interconnection maps, in the same family order. Every listed sub-assembly has a view. "
        "The figure numbers of this application are not the figure numbers of the earlier filings. "
        "A reference in a parts table to a figure is a reference to a figure of the earlier filing "
        "named in that section, unless this application is expressly named. "
        "Sub-assembly grouping and assembly order are proposed. "
        "No new technical content is added by these drawings beyond the parts, numerals, "
        "sub-assemblies and proposed assembly order already stated in this specification.",
        "",
        "| FIG. | Drawing | What it shows |",
        "|---|---|---|",
    ]
    for it in catalog:
        what = it["title"].rstrip(".")
        rows.append(f"| FIG. {it['fig']} | {it['list_id']} ({it['fam']['label']}) | {what} |")
    rows.append("")
    return "\n".join(rows)


def chrome_pdf(html_path: Path, pdf_path: Path) -> None:
    tmp = SCR / (pdf_path.stem + "-chrome.pdf")
    cmd = [
        "google-chrome", "--headless=new", "--disable-gpu", "--no-sandbox",
        "--no-pdf-header-footer", f"--print-to-pdf={tmp}", "--print-to-pdf-no-header",
        f"file://{html_path}",
    ]
    subprocess.run(cmd, check=True, capture_output=True, text=True, timeout=240)
    shutil.move(str(tmp), str(pdf_path))
    pdf_path.chmod(0o600)


def write_spec_v2(pack, catalog, families) -> Path:
    src_html = pack["html"].read_text(encoding="utf-8")
    marker = "<h2>DETAILED DESCRIPTION</h2>"
    if marker not in src_html:
        raise SystemExit(f"DETAILED DESCRIPTION not found in {pack['html']}")
    insert = brief_html(catalog, pack["family"], families)
    html_doc = src_html.replace(marker, insert + "\n" + marker, 1)
    html_path = SCR / f"{pack['family']}-spec-v2.html"
    html_path.write_text(html_doc, encoding="utf-8")
    html_path.chmod(0o600)
    md_path = SCR / f"{pack['family']}-spec-v2-brief.md"
    md_path.write_text(brief_md(catalog, families), encoding="utf-8")
    md_path.chmod(0o600)
    out_pdf = pack["outdir"] / f"{pack['family']}-specification-v2.pdf"
    # do not touch v1
    v1 = pack["outdir"] / pack["v1_spec"]
    if not v1.exists:
        raise SystemExit(f"v1 missing {v1}")
    chrome_pdf(html_path, out_pdf)
    return out_pdf


def size_fee(spec_pages: int, drawing_sheets: int):
    total = spec_pages + drawing_sheets
    if total <= 100:
        return total, False, 0, (
            f"{total} sheets (specification {spec_pages} + drawings {drawing_sheets}), "
            "not more than 100, so no size fee."
        )
    extra = total - 100
    blocks = (extra + 49) // 50
    return total, True, blocks, (
        f"{total} sheets (specification {spec_pages} + drawings {drawing_sheets}), "
        f"which is more than 100, so a provisional size fee applies for {blocks} additional 50-sheet block(s)."
    )


def write_card(pack, catalog, families, spec_pages, drawing_sheets, total, applies, blocks, explain):
    family = pack["family"]
    docket = pack["docket"]
    title = pack["title"]
    out = pack["outdir"]
    nfam = sum(1 for it in catalog if it["kind"] == "order")
    figures = drawing_sheets
    size_line = (
        f"Yes. Add fee code 3085, ${FEE_SIZE} micro × {blocks} = ${blocks * 90:.2f} micro, in addition to the basic filing fee."
        if applies else
        f"No. {explain} Do not select fee 3085 unless the live count at filing is over 100."
    )
    size_yes = f"YES — {blocks} block(s) at ${FEE_SIZE} micro each" if applies else "NO"
    notes = [
        f"This is the v2 packet. The v1 specification and filing card in this same folder are kept and should not be uploaded if this version is filed.",
        "Dated  specification body, plus the optional claims from the earlier unfiled draft. The v1 files were not edited.",
        "The drawings are black-and-white labelled-box schematic views (order charts, assembled views, sub-assembly views and interconnection maps), in the same style as PPA-20C v2. They are not pictorial views of the apparatus.",
        "Assembly order, sub-assembly grouping and some names are proposed / optional design choices, labelled in the text and on the drawings.",
        "This application takes its own filing date. A provisional cannot claim the benefit of another provisional. counsel's question about filing 20A / 20B / 20C as one combined provisional or as three is still open.",
        "Counsel should still review the incorporation-by-reference question for unpublished provisionals; the parts text is set out in this specification.",
        f"FIG. 1–{nfam} are the proposed assembly-order charts. FIG. {nfam + 1}–{figures} are the proposed assembled, sub-assembly and interconnection views.",
    ]
    uploads = [
        f"1. **{family}-specification-v2.pdf** — choose **Specification** (specification, and claims and abstract if they are in this file).",
        f"2. **{family}-drawings-v2.pdf** — choose **Drawings-only black and white line drawings**.",
        "3. **PTO/SB/15A** (micro-entity certification) — attach if you certify micro. You must sign it yourself.",
        "4. Fill the web ADS with the same title, docket, inventor, residence and correspondence. Do not upload private notes.",
        f"Do not upload the v1 files ({family}-specification.pdf) if you are filing this v2 set.",
    ]
    md = f"""# Patent Center filing card — {docket} ({family}) — v2

Monday, November 30, 2026, America/Los_Angeles. **Draft packet only. Nothing has been filed, sent, or paid.** You decide whether to file. This application takes its **own filing date**. This is the **v2** packet. The v1 specification and filing card in this same folder are kept and should not be uploaded if this version is filed.

## Totals to say in the chat box
- Drawings PDF: **{drawing_sheets} sheets**, **{figures} figures** (FIG. 1 to FIG. {figures})
- FIG. 1–{nfam} are the proposed assembly-order charts (same step content as the proposed assembly order already in the specification, drawn as black-and-white labelled-box line drawings). FIG. {nfam + 1}–{figures} are the proposed assembled views, sub-assembly views and interconnection maps.
- Specification PDF: **{spec_pages} pages**
- Together for the size-fee count (specification + drawings): **{total} sheets**
- Size fee: **{size_yes}**
- Basic filing fee (if you certify micro): **${FEE_PROV} micro (fee code 3005, 37 CFR 1.16(d))**

{explain}

## What to type in each box (Patent Center, new provisional)

| Box | Type this |
|---|---|
| Application type | Provisional application for patent (35 U.S.C. 111(b)) |
| Title of invention | {title} |
| Attorney docket number | {docket} |
| Inventor name | the project |
| Inventor residence | California |
| Applicant | the project (inventor-applicant) |
| Entity status | Micro — only if you certify on form PTO/SB/15A. Micro is not automatic. |
| Correspondence address | Use counsel's office when you are matched with counsel. Until then, use your PO box. Do not type your home address. |
| Benefit / priority | None. A provisional cannot claim the benefit of another provisional. This case takes its own filing date. |
| First fee | Fee code 3005, ${FEE_PROV} micro (37 CFR 1.16(d)). Confirm the live amount on the USPTO fee schedule at the moment of filing. |
| Size fee | {size_line} |

## Document descriptions to pick for each upload
{chr(10).join(uploads)}

## Fees (live, confirmed this morning)
Source: {FEE_URL}
{FEE_NOTE}

| Code | Rule | Description | Micro amount |
|---|---|---|---|
| 3005 | 37 CFR 1.16(d) | Provisional application filing fee | ${FEE_PROV} |
| 3085 | 37 CFR 1.16(s) | Provisional application size fee, for each additional 50 sheets that exceeds 100 sheets | ${FEE_SIZE} |

Confirm both amounts on that page at the moment of filing. Do not invent a fee figure.

## Notes that must stay in view before anyone files this
{chr(10).join(f"- {n}" for n in notes)}
"""
    md_path = out / f"{family}-filing-card-v2.md"
    md_path.write_text(md, encoding="utf-8")
    md_path.chmod(0o600)

    styles = getSampleStyleSheet
    styles.add(ParagraphStyle(name="H", fontName="Times-Bold", fontSize=11, leading=13, spaceAfter=4, alignment=TA_CENTER))
    styles.add(ParagraphStyle(name="H2", fontName="Times-Bold", fontSize=9, leading=11, spaceBefore=5, spaceAfter=2))
    styles.add(ParagraphStyle(name="B", fontName="Times-Roman", fontSize=8, leading=10, spaceAfter=2))
    styles.add(ParagraphStyle(name="Tiny", fontName="Times-Roman", fontSize=7.5, leading=9.5, spaceAfter=1))
    styles.add(ParagraphStyle(name="Warn", fontName="Times-Bold", fontSize=8, leading=10, spaceAfter=3))

    def P(text, st="B"):
        return Paragraph(htmlmod.escape(text).replace("\n", "<br/>"), styles[st])

    def cell(text, st="Tiny"):
        return Paragraph(htmlmod.escape(text), styles[st])

    story = [
        P(f"Patent Center filing card — {docket} ({family}) — v2", "H"),
        P("Monday, November 30, 2026, Pacific Time. Draft packet only. Nothing has been filed, sent, or paid. You decide whether to file. This is the v2 packet.", "Warn"),
        P("Totals", "H2"),
        P(
            f"Drawings: {drawing_sheets} sheets, {figures} figures (FIG. 1 to FIG. {figures}).  "
            f"Specification: {spec_pages} pages.  Size-fee count: {total} sheets.  "
            f"Size fee: {'YES, ' + str(blocks) + ' block(s)' if applies else 'NO'}.  "
            f"Basic micro filing fee: ${FEE_PROV} (code 3005), confirm live.",
            "B",
        ),
        P(explain, "Tiny"),
        P(
            f"FIG. 1–{nfam} are the proposed assembly-order charts. "
            f"FIG. {nfam + 1}–{figures} are the proposed assembled, sub-assembly and interconnection views. "
            "The drawings are black-and-white labelled-box schematic views, in the same style as PPA-20C v2, not pictorial views.",
            "Tiny",
        ),
        P("What to type in each box", "H2"),
    ]
    box_rows = [
        [cell("Box"), cell("Type this")],
        [cell("Application type"), cell("Provisional application for patent (35 U.S.C. 111(b))")],
        [cell("Title of invention"), cell(title)],
        [cell("Attorney docket number"), cell(docket)],
        [cell("Inventor name"), cell("the project")],
        [cell("Inventor residence"), cell("California")],
        [cell("Applicant"), cell("the project (inventor-applicant)")],
        [cell("Entity status"), cell("Micro — only if you certify on form PTO/SB/15A. Micro is not automatic.")],
        [cell("Correspondence address"), cell("Use counsel's office when you are matched with counsel. Until then, use your PO box. Do not type your home address.")],
        [cell("Benefit / priority"), cell("None. A provisional cannot claim the benefit of another provisional. This case takes its own filing date.")],
        [cell("First fee"), cell(f"Fee code 3005, ${FEE_PROV} micro (37 CFR 1.16(d)). Confirm the live amount at filing.")],
        [cell("Size fee"), cell(size_line)],
    ]
    t = Table(box_rows, colWidths=[1.4 * inch, 5.7 * inch])
    t.setStyle(
        TableStyle(
            [
                ("FONTNAME", (0, 0), (-1, 0), "Times-Bold"),
                ("FONTSIZE", (0, 0), (-1, -1), 7.5),
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
                ("GRID", (0, 0), (-1, -1), 0.3, black),
                ("LEFTPADDING", (0, 0), (-1, -1), 3),
                ("RIGHTPADDING", (0, 0), (-1, -1), 3),
                ("TOPPADDING", (0, 0), (-1, -1), 2),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 2),
                ("BACKGROUND", (0, 0), (-1, 0), HexColor("#eeeeee")),
            ]
        )
    )
    story += [
        t,
        P("Uploads and document descriptions", "H2"),
        P(" ".join(u.replace("**", "") for u in uploads), "B"),
        P("Live fees (confirm at filing)", "H2"),
        P(
            f"Source: {FEE_URL}  —  {FEE_NOTE}.  3005 provisional filing fee micro ${FEE_PROV}.  "
            f"3085 provisional size fee micro ${FEE_SIZE} for each additional 50 sheets over 100.",
            "Tiny",
        ),
        P("Notes that must stay in view", "H2"),
        P(" ".join(notes), "Tiny"),
    ]

    def footer(canv, doc):
        canv.saveState
        canv.setFont("Times-Roman", 7)
        canv.drawString(0.55 * inch, 0.38 * inch, f"Draft filing card  ·  not filed  ·  not a legal opinion  ·  {docket}  ·  v2")
        canv.drawRightString(letter[0] - 0.55 * inch, 0.38 * inch, f"Page {doc.page}")
        canv.restoreState

    pdf = out / f"{family}-filing-card-v2.pdf"
    doc = SimpleDocTemplate(
        str(pdf),
        pagesize=letter,
        leftMargin=0.5 * inch,
        rightMargin=0.5 * inch,
        topMargin=0.45 * inch,
        bottomMargin=0.5 * inch,
        title=f"Filing card {docket} v2",
        author="the project work product (draft)",
    )
    doc.build(story, onFirstPage=footer, onLaterPages=footer)
    pdf.chmod(0o600)


def write_readme(pack, spec_pages, drawing_sheets, total, explain, nfam):
    family = pack["family"]
    docket = pack["docket"]
    text = (
        f"# {family} packet v2 ({docket})\n\n"
        f"Monday, November 30, 2026, America/Los_Angeles. Draft packet for the review. "
        f"**Nothing filed, sent, or paid.** The v1 files in this folder are kept and were not overwritten.\n\n"
        f"- Specification: {family}-specification-v2.pdf ({spec_pages} pages). "
        f"This is the v1 specification plus a Brief description of the drawings. No new technical content was added beyond the figures and numerals already in the specification.\n"
        f"- Drawings: {family}-drawings-v2.pdf ({drawing_sheets} sheets, {drawing_sheets} figures). "
        f"FIG. 1–{nfam} are the order charts; FIG. {nfam + 1}–{drawing_sheets} are assembled, sub-assembly and interconnection views. "
        f"These are black-and-white labelled-box schematic drawings, in the same style as PPA-20C v2, not pictorial views.\n"
        f"- Filing card: {family}-filing-card-v2.pdf and .md\n"
        f"- Size-fee count: {total} sheets. {explain}\n"
        f"- Source draft: . Assembly order is PROPOSED. Own filing date. "
        f"counsel's separate-vs-fold question is still open.\n"
    )
    path = pack["outdir"] / "README-v2.md"
    path.write_text(text, encoding="utf-8")
    path.chmod(0o600)


def serial_catalog(catalog):
    out = []
    for it in catalog:
        d = {
            "fig": it["fig"],
            "kind": it["kind"],
            "list_id": it["list_id"],
            "title": it["title"],
            "label": it["fam"]["label"],
            "appno": it["fam"]["appno"],
            "short": it["fam"]["short"],
        }
        if "sa" in it:
            d["sa_id"] = it["sa"]["id"]
            d["sa_name"] = it["sa"]["name"]
            d["n_parts"] = len(it["sa"].get("parts") or [])
        out.append(d)
    return out


def build_one(pack_id: str, xref_lookup: dict):
    pack = PACKETS[pack_id]
    families, all_parts = extract_families(pack["html"])
    if pack_id == "20A" and len(families) != 7:
        raise SystemExit(f"20A expected 7 families, got {len(families)}")
    if pack_id == "20B" and len(families) != 6:
        raise SystemExit(f"20B expected 6 families, got {len(families)}")
    for fam in families:
        if fam["appno"] not in ORDERS:
            raise SystemExit(f"missing order steps for {fam['appno']}")
        if not fam["sa"]:
            raise SystemExit(f"no SA table for {fam['appno']}")
        assign_parts_to_sas(fam, xref_lookup)
    catalog = build_catalog(families)
    # expected counts
    nfam = len(families)
    nsa = sum(len(f["sa"]) for f in families)
    expected = nfam + nfam + nsa + nfam  # orders + assembled + exploded + interconnect
    if len(catalog) != expected:
        raise SystemExit(f"catalog {len(catalog)} != expected {expected}")

    out = pack["outdir"]
    out.chmod(0o700)
    # refuse to overwrite v1
    for keep in [
        out / f"{pack['family']}-specification.pdf",
        out / f"{pack['family']}-filing-card.pdf",
        out / f"{pack['family']}-filing-card.md",
        out / "README.md",
    ]:
        if not keep.exists:
            raise SystemExit(f"v1 missing: {keep}")

    drawings = out / f"{pack['family']}-drawings-v2.pdf"
    total_figs = write_drawings(catalog, drawings, pack["docket"], pack_id)
    cat_path = SCR / f"ppa{pack_id.lower}-v2-figure-catalog.json"
    cat_path.write_text(json.dumps(serial_catalog(catalog), indent=2), encoding="utf-8")
    cat_path.chmod(0o600)
    # family data for inspection
    data_path = SCR / f"ppa{pack_id.lower}-v2-data.json"
    data_path.write_text(
        json.dumps(
            [
                {
                    "label": f["label"],
                    "appno": f["appno"],
                    "short": f["short"],
                    "sa": [
                        {
                            "id": sa["id"],
                            "name": sa["name"],
                            "numerals": sa["numerals"],
                            "n_parts": len(sa.get("parts") or []),
                            "parts": sa.get("parts") or [],
                        }
                        for sa in f["sa"]
                    ],
                    "n_leftovers": len(f.get("leftovers") or []),
                }
                for f in families
            ],
            indent=2,
        ),
        encoding="utf-8",
    )
    data_path.chmod(0o600)

    spec_pdf = write_spec_v2(pack, catalog, families)
    sp = len(PdfReader(str(spec_pdf)).pages)
    ds = len(PdfReader(str(drawings)).pages)
    if ds != total_figs:
        raise SystemExit(f"drawings pages {ds} != catalog {total_figs}")
    total, applies, blocks, explain = size_fee(sp, ds)
    write_card(pack, catalog, families, sp, ds, total, applies, blocks, explain)
    write_readme(pack, sp, ds, total, explain, nfam)
    print(f"PACK={pack_id}")
    print(f"DOCKET={pack['docket']}")
    print(f"TITLE={pack['title']}")
    print(f"SPEC={spec_pdf}")
    print(f"DRAWINGS={drawings}")
    print(f"SPEC_PAGES={sp}")
    print(f"DRAWING_SHEETS={ds}")
    print(f"FIGURES={total_figs}")
    print(f"FAMILIES={nfam}")
    print(f"SUBASSEMBLIES={nsa}")
    print(f"TOTAL_SHEETS={total}")
    print(f"SIZE_FEE_APPLIES={applies}")
    print(f"SIZE_FEE_BLOCKS={blocks}")
    print(f"EXPLAIN={explain}")
    for f in families:
        print(
            f"  {f['label']} {f['appno']} SAs={len(f['sa'])} parts="
            f"{sum(len(sa.get('parts') or []) for sa in f['sa'])} leftovers={len(f.get('leftovers') or [])}"
        )
    return {
        "pack_id": pack_id,
        "docket": pack["docket"],
        "title": pack["title"],
        "spec": str(spec_pdf),
        "drawings": str(drawings),
        "spec_pages": sp,
        "drawing_sheets": ds,
        "figures": total_figs,
        "total_sheets": total,
        "size_fee": applies,
        "size_blocks": blocks,
        "explain": explain,
        "nfam": nfam,
        "nsa": nsa,
    }


def build_xref_from_20a:
    families, all_parts = extract_families(PACKETS["20A"]["html"])
    lookup = {}
    for p in all_parts:
        lookup.setdefault(p["ref"], p["name"])
    return lookup


def main:
    targets = sys.argv[1:] or ["20A", "20B"]
    xref = build_xref_from_20a
    results = []
    for t in targets:
        results.append(build_one(t, xref))
    print("DONE", json.dumps(results, indent=2))


if __name__ == "__main__":
    main

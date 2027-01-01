#!/usr/bin/env python3
"""Build dated  PN-2 draft revisions. Does not touch protected originals."""
from __future__ import annotations
import csv, json, re, shutil
from pathlib import Path
from collections import defaultdict, Counter

ROOT = Path("/workspace/legal")
OUT = ROOT / "09-new-ideas/run-pn2-fix-"
DRAFTS = OUT / "drafts"
DATA = OUT / "data"
P20A = ROOT / "ppa-20-build-detail-draft/src/spec-body.md"
P20B = ROOT / "ppa-20b-build-detail-draft/src/spec-body.md"
P20C = ROOT / "09-new-ideas/run-pick4-/ppa-20c/PPA-20C-DRAFT.md"
TFIX = ROOT / "09-new-ideas/run-pick4-/ppa-20c/PPA-20-TEMPLATE-FIX-ADDENDUM-.md"
NAMES = ROOT / "09-new-ideas/run-pick5-/numerals/NUMERAL-NAMES-.csv"
CORR = ROOT / "09-new-ideas/run-pick5-/eyecheck/numerals-corrected.json"
FSFIGS = ROOT / "09-new-ideas/run-pick5-/ppa-20c/data/fs-figs-numerals.json"
C20C = ROOT / "09-new-ideas/run-pick4-/ppa-20c/data/ppa20c-rows.json"
STRENGTH = ROOT / "09-new-ideas/run-pick5-/strength/PN-2-STRENGTH-APPENDIX-.md"
NARROW = ROOT / "09-new-ideas/run-pick5-/strength/PN-2-NARROWING-APPENDIX-.md"

TAG = "*[optional design choice — not the words; accept or reject.]*"
TAG_PROP = "*[PROPOSED / optional design choice — assembly or grouping not stated in the filed text; accept or reject. Not rewritten as the words.]*"
TAG_NAME = "*[optional NAMING CHOICE, delegated  (“.”). Not a claim limitation. Accept or reject.]*"
TAG_P = "*[optional design choice — name written from the drawn shape; accepted on ; changeable. Not the original wording.]*"
TAG_IMPL = "*[optional design choice — implementation detail not found in the 18 filed texts or the words master; accept or reject. Not rewritten as the words.]*"
TAG_FIG = "Source: filed figure description, not filed specification text."
TAG_NUM = "*[optional design choice — numeral assigned in the  template-fix addendum; not on the filed drawings. The part concept is restated from 20B / the filed text. Accept or reject.]*"

BANNER_20A = """# PPA-20A SPECIFICATION BODY — dated revision  (UNFILED DRAFT)

**PRIVATE. DRAFT. Sunday, November 29, 2026, America/Los_Angeles.** This is a new dated copy. The protected original at `/workspace/legal/ppa-20-build-detail-draft/` was **not edited**. Nothing is filed, sent, paid, or contacted. **Claims are held and are not in this file and were not changed.** Drawings stay HELD. Sealed, nuclear and military items stay named only. Options stay options (modes), not requirements.

Built because noted (, ): "?"

Items marked **optional design choice** are not the words. The owner may accept or reject each one. Pressing yes on an option is not what makes a solution the.

"""

BANNER_20B = """# PPA-20B SPECIFICATION BODY — dated revision  (UNFILED DRAFT)

**PRIVATE. DRAFT. Sunday, November 29, 2026, America/Los_Angeles.** This is a new dated copy. The protected original at `/workspace/legal/ppa-20b-build-detail-draft/` was **not edited**. Nothing is filed, sent, paid, or contacted. **Claims are held and are not in this file and were not changed.** Drawings stay HELD. Sealed, nuclear and military items stay named only. Options stay options (modes), not requirements.

Built under the same  OK as the 20A revision. Items marked **optional design choice** are not the words. The owner may accept or reject each one.

"""

BANNER_20C = """# PPA-20C DRAFT — dated revision  (UNFILED)

**PRIVATE. DRAFT. Sunday, November 29, 2026, America/Los_Angeles.** This is a new dated copy. The  draft was **not overwritten**. Nothing is filed, sent, paid, or contacted. **Claims are held and were not changed.** Drawings stay HELD. Sealed, nuclear and military items, and the PPA-15 owner-only stop, stay named only: no keys, codes, timings or parameters are added.

Built under the same  OK as the 20A/20B revisions. Sub-assembly groupings, assembly orders and tier labels remain **PROPOSED / optional design choice**. Items so marked are not the words.

"""

def md_table(headers, rows):
    lines = ["| " + " | ".join(headers) + " |", "|" + "|".join(["---"]*len(headers)) + "|"]
    for r in rows:
        lines.append("| " + " | ".join(str(c).replace("|","/") for c in r) + " |")
    return "\n".join(lines) + "\n"

def insert_before_table(text, heading, insertion):
    """Insert insertion immediately before the first markdown table after heading."""
    i = text.find(heading)
    if i < 0:
        raise SystemExit(f"heading not found: {heading[:80]}")
    j = text.find("\n| ", i)
    if j < 0:
        raise SystemExit(f"no table after: {heading[:80]}")
    return text[:j] + "\n" + insertion + text[j:]

def load_names:
    rows = list(csv.DictReader(open(NAMES)))
    return {r["numeral"]: r for r in rows}

def load_1100s:
    text = TFIX.read_text
    rows = []
    for ln in text.splitlines:
        m = re.match(r"^\| (1\d{3}) \| ([^|]+) \| ([^|]+) \| ([^|]+) \| ([^|]+) \| ([^|]+) \| ([^|]+) \|", ln)
        if m:
            rows.append({
                "ref": m.group(1).strip,
                "filing": m.group(2).strip,
                "part": m.group(3).strip,
                "where": m.group(4).strip,
                "does": m.group(5).strip,
                "made": m.group(6).strip,
                "source": m.group(7).strip,
            })
    return rows

def sa_block(title, rows, proposed=True):
    note = f"\n{TAG_PROP}\n" if proposed else "\n"
    return "\n**Sub-assemblies (formal table).** " + title + note + md_table(
        ["ID", "Sub-assembly", "Numerals", "Parts", "FIGs (filed)"],
        rows,
    )

# ----- SA definitions (optional groupings of already-listed parts) -----
SA_20A = {
    "### 2. Self-propelled service and care vehicle (application 64/204,907)": (
        "PPA-1 / application 64/204,907. Grouping is an optional design choice.",
        [
            ["SA-1", "Body and drive", "10, 12, 14, 16, 80, 82, 84", "6", "907 FIG. 1–6"],
            ["SA-2", "Work bay, lift, rail and arms", "20, 22, 24, 26, 28, 54, 55, 58", "8", "907 FIG. 1–6"],
            ["SA-3", "Care space and evacuation path", "60, 62, 64, 66, 68, 70", "6", "907 FIG. 1–6"],
            ["SA-4", "Stabilisers and level", "30, 44, 45", "3", "907 FIG. 1–6"],
            ["SA-5", "Interlock and safety channels", "40, 42, 46, 47, 48, 50, 52", "7", "907 FIG. 1–6"],
            ["SA-6", "Communications and advisory computing", "32, 56", "2", "907 FIG. 1–6"],
        ],
    ),
    "### 3. Floating fibre-ice module, warm-water pontoon and combined platform (application 64/204,951)": (
        "PPA-2 / application 64/204,951. Grouping is an optional design choice.",
        [
            ["SA-1", "Fibre-ice body and buoyancy cells", "100, 102, 104", "3", "951 FIG. 1–6"],
            ["SA-2", "Thermosyphons and radiators", "110, 112, 114, 116", "4", "951 FIG. 1–6"],
            ["SA-3", "Envelope, wear skin, backup chiller and sensors", "120, 122, 124, 126, 130, 132, 134", "7", "951 FIG. 1–6"],
            ["SA-4", "Warm-water pontoon", "200, 202, 204, 206, 208", "5", "951 FIG. 1–6"],
            ["SA-5", "Combined platform and joints", "300, 302", "2", "951 FIG. 1–6"],
        ],
    ),
    "### 4. Lightweight hull structure (application 64/204,976)": (
        "PPA-3 / application 64/204,976. Grouping is an optional design choice.",
        [
            ["SA-1", "Hull shell, decks, bulkheads and superstructure", "100, 102, 120, 130, 140", "5", "976 FIG. 1–7"],
            ["SA-2", "Laser-welded sandwich panels", "200, 202, 204, 206, 208, 209", "6", "976 FIG. 1–7"],
            ["SA-3", "Outboard voids, foam-glass blocks and retaining grid", "210, 214, 216, 218, 220", "5", "976 FIG. 1–7"],
            ["SA-4", "Steel-cement-steel side-shell panels", "300, 302, 304, 306, 308", "5", "976 FIG. 1–7"],
        ],
    ),
    "### 5. Co-located power island and modular compute campus (application 64/204,991)": (
        "PPA-4 / application 64/204,991. Grouping is an optional design choice.",
        [
            ["SA-1", "Power island and generation", "10, 12, 14, 16", "4", "991 FIG. 1–5"],
            ["SA-2", "Tie, transformers and DC bus", "20, 22, 24, 26", "4", "991 FIG. 1–5"],
            ["SA-3", "Computing campus, blocks, racks and skids", "30, 32, 34, 36, 37, 38, 80", "7", "991 FIG. 1–5"],
            ["SA-4", "Closed cooling loop and heat network", "60, 62, 63, 64, 66, 68, 70", "7", "991 FIG. 1–5"],
            ["SA-5", "Grid interface and controller", "40, 50", "2", "991 FIG. 1–5"],
        ],
    ),
    "### 6. Orbital solar compute blocks and energy return packs (application 64/205,008)": (
        "PPA-5 / application 64/205,008. Grouping is an optional design choice.",
        [
            ["SA-1", "Compute block, arrays, racks and cooling", "100, 110, 120, 122, 124, 130", "6", "008 FIG. 1–5"],
            ["SA-2", "Links, ground stations and ground facility", "140, 145, 150, 160, 170, 180", "6", "008 FIG. 1–5"],
            ["SA-3", "Return pack, heat shield, landing and charging", "200, 210, 220, 230, 240", "5", "008 FIG. 1–5"],
        ],
    ),
    "### 7. Multi-fab industrial park with fab-shell kit (application 64/205,021)": (
        "PPA-6 / application 64/205,021. Grouping is an optional design choice.",
        [
            ["SA-1", "Park pads, roads and corridors", "10, 12, 14", "3", "021 FIG. 1–5"],
            ["SA-2", "Fab-shell kit, bays, precast, modules and skids", "20, 22, 24, 26, 28, 30", "6", "021 FIG. 1–5"],
            ["SA-3", "Shared gas island and recovery", "40, 41, 42, 44, 46, 48", "6", "021 FIG. 1–5"],
            ["SA-4", "Power island, transformers, staging and stores", "50, 52, 60, 70, 90", "5", "021 FIG. 1–5"],
        ],
    ),
    "### 8. Optical memory package, rack and cooling system (application 64/205,038)": (
        "FS-A / application 64/205,038. Grouping follows the existing 8.1–8.5 heads and is an optional design choice. Individual names for previously grouped numerals are in §8.8.",
        [
            ["SA-1", "System, rack, tray, package and light supply", "10–48 (8.1)", "8.1 rows", "038 drawings, incl. FIG. 1–26"],
            ["SA-2", "Optical paths, turning element and latch", "100–142, 850–858, 872–878 (8.2)", "8.2 rows", "038 drawings"],
            ["SA-3", "Cooling, heat drive and coolant", "200–244, 560–598, 688, 690 (8.3)", "8.3 rows", "038 drawings"],
            ["SA-4", "Control, test and timing", "300–318, 540–546, 760–828 (8.4)", "8.4 rows", "038 drawings"],
            ["SA-5", "Tower shapes, placements, lines and sizes", "400–412 and 500-series / 600-series (8.5)", "8.5 rows", "038 drawings, incl. FIG. 27–56"],
        ],
    ),
}

SA_20B = {
    "### 2. Intake cone, inner door and indexing release (application 64/205,050)": (
        "FS-B / application 64/205,050. Grouping is an optional design choice. New numerals 1101–1110 (template-fix) are optional-assigned and listed in the options addendum.",
        [
            ["SA-1", "Intake opening, cone, door, gate and takeoff", "840, 842, 844, 846, 848, 870", "6", "050 FIG. 57, 59, 73"],
            ["SA-2", "Index member, stations and catch", "860, 862, 864, 866, 868", "5", "050 FIG. 57, 59, 73"],
        ],
    ),
    "### 3. Path family, loss-map placement and branching (application 64/205,061)": (
        "FS-C / application 64/205,061. Grouping is an optional design choice. This section is the 20B-2A path system (claims held).",
        [
            ["SA-1", "Path pairs, stacks and lanes", "850, 852, 854, 856, 858, 872, 874, 876, 878", "9", "061 FIG. 58, 60, 62, 63, 74, 75, 80, 81"],
            ["SA-2", "Loss map and tightest-node placement", "890, 892, 894, 896, 898", "5", "061 drawings"],
            ["SA-3", "Trunk, midpoint, depot and control interface", "900, 902, 904, 906", "4", "061 drawings"],
        ],
    ),
    "### 4. Edge-length store, front buffer and local recycle (application 64/205,065)": (
        "FS-D / application 64/205,065. Grouping is an optional design choice.",
        [
            ["SA-1", "Store, edge run, focus, buffer and depot", "880, 882, 884, 886, 888", "5", "065 FIG. 61, 64, 76"],
            ["SA-2", "Recycle at a loss node", "908, 910, 912, 914, 916", "5", "065 drawings"],
        ],
    ),
    "### 5. Function-placed regions, sectioned unit and functional rack frame (application 64/205,075)": (
        "FS-E / application 64/205,075. Grouping is an optional design choice.",
        [
            ["SA-1", "Function-placed regions", "918, 920, 922, 924", "4", "075 FIG. 65, 66, 67, 77"],
            ["SA-2", "Functional frame paths", "926, 928, 930, 932", "4", "075 drawings"],
            ["SA-3", "Sectioned unit or monolith", "934, 936, 938, 940", "4", "075 drawings"],
        ],
    ),
    "### 6. Control layer (application 64/205,084)": (
        "FS-F / application 64/205,084. Grouping is an optional design choice. The complete list for repeated base-set sheets and FIG. 78 is in the new §6A below.",
        [
            ["SA-1", "Commanded path, depot and recycle parts", "902, 904, 888, 910", "4", "084 FIG. 78 and repeated sheets"],
            ["SA-2", "Commanded cooling, door/index, light and assignment", "038:306, 844, 860, 038:126, 038:304", "5", "084 FIG. 78 / FS-A numerals"],
            ["SA-3", "Commanded rack frame and container/wall racks", "928, 930, 932, 954, 956", "5", "084 / FS-G drawings"],
        ],
    ),
    "### 7. Container and rack enclosures, wall-and-floor racks, housings and flood / empty / seal (application 64/205,090)": (
        "FS-G / application 64/205,090. Grouping is an optional design choice.",
        [
            ["SA-1", "Enclosure forms", "942, 944, 946, 948, 960", "5", "090 FIG. 68–70 / related"],
            ["SA-2", "Rack as container, wall or floor", "950, 952, 954, 956, 958", "5", "090 drawings"],
            ["SA-3", "Housings, packed interior and shared medium", "962, 964, 966, 968", "4", "090 drawings"],
            ["SA-4", "Flood ports and tile channels", "970, 972, 974", "3", "090 drawings"],
        ],
    ),
}

def patch_20a(text, names):
    # Banner: skip original title if present; prepend
    text = BANNER_20A + text
    # Conventions addendum
    conv = (
        "\n\n**Labels used in this dated revision.** "
        "optional design choice marks wording, a name, a numeral, a material example, a sub-assembly grouping, or an assembly sequence that is not the words. "
        "The owner may accept or reject each one. Military, sealed and nuclear items stay named only; no added detail. "
        "Claims in the protected 20A file are held and are not changed here.\n"
    )
    text = text.replace(
        "Where a step order is given, steps that are not safety-critical may be done in another order.",
        "Where a step order is given, steps that are not safety-critical may be done in another order." + conv,
        1,
    )
    # Busway rename
    old_bus = "DC bus 24 in copper or aluminium busway"
    new_bus = (
        "DC bus 24 as a copper or aluminium DC power bus (bus-bar assembly) "
        + TAG_NAME + " "
        "The glycol / stainless-or-coated-carbon-steel piping examples in this same sentence are also " + TAG_IMPL
    )
    if old_bus not in text:
        raise SystemExit("busway phrase not found")
    text = text.replace(old_bus, new_bus, 1)
    # Also tag the first half of that materials sentence if present
    text = text.replace(
        "loop 60 in stainless or coated carbon steel piping with treated water or glycol",
        "loop 60 in stainless or coated carbon steel piping with treated water or glycol " + TAG_IMPL,
        1,
    )
    # 0.5 to 3 degrees
    text = text.replace(
        "for example 0.5 to 3 degrees",
        "for example 0.5 to 3 degrees " + TAG_IMPL,
        1,
    )
    # extrusions
    text = text.replace(
        "frame of steel or aluminium extrusions with composite or aluminium skin panels",
        "frame of steel or aluminium extrusions with composite or aluminium skin panels " + TAG_IMPL,
        1,
    )
    # hybrid bonding / 8-16 / 2.5D / light-coupled
    text = text.replace(
        "Stack dies by die-to-wafer copper-to-copper hybrid bonding, 8 to 16 high.",
        "Stack dies by die-to-wafer copper-to-copper hybrid bonding, 8 to 16 high. " + TAG_IMPL,
        1,
    )
    text = text.replace(
        "by 2.5D or 3D assembly; preferably seat towers on a light-coupled seat so a failed tower can be replaced (318).",
        "by 2.5D or 3D assembly; preferably seat towers on a light-coupled seat so a failed tower can be replaced (318). " + TAG_IMPL,
        1,
    )
    text = text.replace(
        "bond thin-film lithium niobate on the base or interposer die only, at room temperature.",
        "bond thin-film lithium niobate on the base or interposer die only, at room temperature. " + TAG_IMPL,
        1,
    )
    # dry-gas / non-PFAS in tables — tag the made-of cells
    text = text.replace(
        "| Dry-gas fill | Inside case 210 | Keeps moisture out | Dry nitrogen |",
        "| Dry-gas fill | Inside case 210 | Keeps moisture out | Dry nitrogen " + TAG_IMPL + " |",
        1,
    )
    text = text.replace(
        "coolants of non-PFAS kinds such as water-glycol, synthetic esters or mineral oil",
        "coolants of non-PFAS kinds such as water-glycol, synthetic esters or mineral oil " + TAG_IMPL,
        1,
    )
    # Making-order labels
    replacements = [
        (
            "Making and assembly order (split body).",
            "Making and assembly order (split body). " + TAG_PROP + " The filed PPA-1 text states no making order. The split-body idea itself is the ( and earlier); the step list is an optional design choice.",
        ),
        (
            "Making and assembly of module 100.",
            "Making and assembly of module 100. The filed PPA-2 text includes a making-method figure (FIG. 3). The wording below is an optional design choice restatement of that order " + TAG_PROP,
        ),
        (
            "Yard and assembly order (shipyard 400).",
            "Yard and assembly order (shipyard 400). The filed PPA-3 text includes a making-method figure (FIG. 5). The wording below is an optional design choice restatement " + TAG_PROP,
        ),
        (
            "Site build and commissioning order.",
            "Site build and commissioning order. " + TAG_PROP + " The filed PPA-4 text states no site-build order.",
        ),
        (
            "Integration order.",
            "Integration order. " + TAG_PROP + " The filed PPA-5 text states no integration order.",
        ),
        (
            "Building order.",
            "Building order. " + TAG_PROP + " The filed PPA-6 text states no building order.",
        ),
        (
            "#### 8.7 Making and assembly order (one package)",
            "#### 8.7 Making and assembly order (one package)\n\n" + TAG_PROP + " The filed FS-A specification text states no making order for a package. Several process details in the steps below are also optional design choice implementation details (see tags in the steps).",
        ),
    ]
    for a,b in replacements:
        if a not in text:
            raise SystemExit(f"missing anchor: {a}")
        text = text.replace(a, b, 1)
    # SA tables
    for heading, (title, rows) in SA_20A.items:
        if heading not in text:
            raise SystemExit(f"missing heading for SA: {heading}")
        text = insert_before_table(text, heading, sa_block(title, rows))
    # §8.8 individual FS-A names
    # 20A single refs already present
    singles = set
    # only from original-style tables in sections 8.1-8.5, not 8.8
    sec8 = text
    for ln in sec8.splitlines:
        if not ln.startswith("|"): continue
        cols = [c.strip for c in ln.strip("|").split("|")]
        if cols and re.match(r"^\d{1,4}$", cols[0]):
            singles.add(cols[0])
        elif cols and re.match(r"^\d", cols[0]):
            for n in re.findall(r"\d{1,4}", cols[0]):
                # don't count range interiors as individual named rows; only explicit tokens in the cell
                singles.add(n)
    # The 99 names that are not already a single-ref row in original 20A (we computed 93).
    # Recompute against pre-8.8 content: we added SA tables which don't have those refs as first col in same way.
    # Use names file vs known original singles from data file.
    orig = json.loads((DATA/"parts-20a-20b.json").read_text)["20A"]
    orig_singles = set
    for r in orig:
        if not r["section"].startswith("8"): continue
        for n in re.findall(r"\d{1,4}", r["ref"]):
            # If ref is a range N-M, do not add interiors — only if the ref equals N or is a list
            if re.match(r"^\d{2,4}-\d{2,4}$", r["ref"]):
                # skip interiors; the group row remains; we still want individual 8.8 rows
                continue
            orig_singles.add(n)
    new_rows = []
    for num, rec in sorted(names.items, key=lambda kv: int(kv[0])):
        if num in orig_singles:
            continue
        basis = rec.get("basis","").strip
        fig = rec.get("FIG","").strip
        part = rec.get("name","").strip
        labels = rec.get("nearest sheet labels (OCR)","").strip
        if basis == "P":
            src = f"Name from drawn shape (basis P). {TAG_P} Filed FS-A FIG. {fig}. Filed spec text does not use this numeral."
        elif basis == "C":
            src = f"Name from the filed sheet caption or footnote (basis C). Filed FS-A FIG. {fig}. Filed spec text does not use this numeral."
        else:
            src = f"Name from a label printed on the filed sheet (basis S). Filed FS-A FIG. {fig}. Filed spec text does not use this numeral."
        does = f"Shown on filed FS-A FIG. {fig}. No function is added here beyond the sheet. Nearest sheet labels (OCR, noisy): {labels}."
        new_rows.append([num, part, f"Filed FS-A FIG. {fig}", does, "not stated in filed spec text", src])
    sec88 = (
        "\n#### 8.8 Individual part names for FS-A drawing numerals that were only grouped in §8.4–8.5\n\n"
        "The group rows in §8.4–8.5 are kept. This table gives one row per numeral for the names already recorded in "
        "`NUMERAL-NAMES-` (). **No new function is invented.** "
        "Basis S or C is a filed-sheet label or caption. Basis P is an optional name from the drawn shape (option; accepted ; changeable). "
        f"These individual rows are added so the FS-A parts list names each drawing numeral. {TAG}\n\n"
        + md_table(["Ref.", "Part", "Where it goes", "What it does", "Made of / kind", "Source of the name"], new_rows)
    )
    # Insert after 8.7 section — append before ### 9. Combinations
    anchor = "### 9. Combinations"
    if anchor not in text:
        raise SystemExit("no §9 anchor")
    text = text.replace(anchor, sec88 + "\n" + anchor, 1)
    return text, new_rows

def patch_20b(text, names, rows1100, fsfigs, corr, name_lookup):
    text = BANNER_20B + text
    # conventions if present
    if "order of assembly" in text.lower or "Conventions" in text:
        text = text.replace(
            "### 1. Conventions",
            "### 1. Conventions\n\n"
            "Labels used in this dated revision: optional design choice marks wording, a numeral, a grouping or an assembly sequence that is not the words. "
            "The owner may accept or reject each one. Claims in the protected 20B file are held and are not changed here. "
            "Military, sealed and nuclear items stay named only.\n",
            1,
        )
    # Assembly order labels (all 20B filings had no filed making order)
    text = text.replace(
        "Assembly order.",
        "Assembly order. " + TAG_PROP + " The filed specification text of this section states no assembly order.",
    )
    for heading, (title, rows) in SA_20B.items:
        if heading not in text:
            raise SystemExit(f"missing 20B heading: {heading}")
        text = insert_before_table(text, heading, sa_block(title, rows))
    # §6A FS-F complete list
    fsf = fsfigs["PPA-FS-F"]
    others = {k: v for k, v in fsfigs.items if k != "PPA-FS-F"}
    fig_rows = []
    numeral_index = []  # ref, part, listed_in, source_fig, source_filing
    seen_nums = set
    for fig, data in fsf.items:
        srcs = []
        for fl, figs in others.items:
            if fig in figs:
                srcs.append(fl)
        if fig == "78":
            source = "unique FS-F figure (control layer)"
        elif srcs:
            source = "repeated from " + ", ".join(s.replace("PPA-","") for s in srcs)
        else:
            source = "see note"
        nums = data.get("nums") or []
        labels = ", ".join(data.get("labels") or [])
        fig_rows.append([f"FIG. {fig}", source, ", ".join(nums) if nums else "(none read on the sheet)", labels[:80]])
        for n in nums:
            if n in seen_nums:
                continue
            seen_nums.add(n)
            nm, where = name_lookup(n)
            numeral_index.append([n, nm, where, f"FIG. {fig}", source])
    # FIG. 78 unique parts from 1100s (FS-F) and 20B §6 further parts
    fsf_1100 = [r for r in rows1100 if "FS-F" in r["filing"]]
    fig78_rows = []
    for r in fsf_1100:
        fig78_rows.append([
            r["ref"], r["part"], r["where"], r["does"], r["made"],
            f"{r['source']} {TAG_NUM}",
        ])
    sec6a = (
        "\n### 6A. Complete FS-F parts list for repeated base-set sheets and FIG. 78 ()\n\n"
        "The filed FS-F drawing file (64/205,084) repeats the sheets of the other FS filings: FIG. 1–56 match FS-A, "
        "and FIG. 57–67 match the corresponding FS-B to FS-G figures (compared from the  figure-numeral index; "
        "the  named-sentences note also records that 58 of 68 FS-F sheets are byte-identical to FS-A sheets). "
        "FIG. 78 is the unique FS-F figure (control layer). **No new part is invented here.** "
        "Numerals on the repeated sheets take the names already used in 20A §8 or 20B §§2–5 and 7, or in the  sheet-label names. "
        "FIG. 78 had no OCR numerals; its parts are the unnumbered control-layer items already restated as numerals 11xx in the  template-fix addendum, kept here as optional design choice numerals.\n\n"
        f"{TAG}\n\n"
        "**Sheet index (every FS-F figure).**\n\n"
        + md_table(["FS-F figure", "Same as", "Numerals on the sheet", "Sheet labels (OCR, noisy)"], fig_rows)
        + "\n**Numeral index (unique numerals appearing on the repeated FS-F sheets).** Names are copied from the existing 20A/20B tables or from the  sheet-label list; nothing new is named here except as already labelled there.\n\n"
        + md_table(["Ref.", "Part name (already listed)", "Already listed in", "Appears on FS-F", "Sheet source"], numeral_index)
        + "\n**FIG. 78 (unique FS-F control-layer figure) — optional design choice numerals 11xx for previously unnumbered parts.** "
        "These rows are copied from the  template-fix addendum. The numerals are not on the filed drawings.\n\n"
        + md_table(["Ref.", "Part", "Where it goes", "What it does", "Made of / kind", "Source"], fig78_rows)
    )
    # Insert before section 7
    anchor = "### 7. Container and rack enclosures"
    if anchor not in text:
        raise SystemExit("no 20B §7 anchor")
    text = text.replace(anchor, sec6a + "\n" + anchor, 1)
    # Append 1101-1157 for other filings as an options appendix at end (not just FS-F)
    other_1100 = [r for r in rows1100 if "FS-F" not in r["filing"]]
    app_rows = [[r["ref"], r["filing"], r["part"], r["where"], r["does"], r["made"], f"{r['source']} {TAG_NUM}"] for r in other_1100]
    appendix = (
        "\n### 8A. Template-fix numerals 1101–1157 for FS-B to FS-G (optional design choice numerals)\n\n"
        "Copied from the  template-fix addendum into this dated 20B revision so they sit with the parts lists. "
        "The FS-F subset is also in §6A. These numerals are **not** on the filed drawings. "
        "The part concepts are restated from 20B paragraphs and filed claim elements. "
        f"{TAG_NUM}\n\n"
        + md_table(["Ref.", "Filing", "Part", "Where it goes", "What it does", "Made of / kind", "Source"], app_rows)
    )
    text = text.rstrip + "\n" + appendix + "\n"
    return text, fig_rows, numeral_index, fig78_rows

def name_lookup_builder(names, parts):
    # map numeral -> (name, listed_in)
    lut = {}
    for r in parts["20A"]:
        if not r["section"].startswith("8") and "Optical" not in r["section"] and "8." not in r["section"]:
            # still useful for 10-48 collisions? FS-F base set is FS-A so prefer 20A §8
            pass
        sec = r["section"]
        if re.match(r"^\d{1,4}$", r["ref"]):
            lut[r["ref"]] = (r["part"], f"20A §{sec[:24]}")
        elif re.match(r"^\d{2,4}-\d{2,4}$", r["ref"]):
            a,b = map(int, r["ref"].split("-"))
            for n in range(a, b+1):
                lut.setdefault(str(n), (r["part"] + f" (group row {r['ref']})", f"20A §{sec[:24]}"))
        else:
            for n in re.findall(r"\d{1,4}", r["ref"]):
                lut.setdefault(n, (r["part"], f"20A §{sec[:24]}"))
    # overlay 20A §8 preference already set
    for r in parts["20B"]:
        sec = r["section"]
        if re.match(r"^\d{1,4}$", str(r["ref"]).strip):
            lut.setdefault(r["ref"].strip, (r["part"], f"20B §{sec[:24]}"))
        else:
            for n in re.findall(r"\d{2,4}", r["ref"]):
                lut.setdefault(n, (r["part"], f"20B §{sec[:24]}"))
    for num, rec in names.items:
        if num not in lut:
            lut[num] = (rec["name"] + f" (sheet name, basis {rec['basis']})", " NUMERAL-NAMES")
        # if only a group name, prefer the specific sheet name
        elif "group row" in lut[num][0]:
            lut[num] = (rec["name"] + f" (sheet name, basis {rec['basis']})", " NUMERAL-NAMES + 20A group row")
    def lookup(n):
        if n in lut:
            return lut[n]
        return (f"[no name in 20A/20B or the  list; numeral appears on a repeated sheet]", "FS-F sheet only")
    return lookup

def patch_20c(text, c20c):
    # Replace opening banner / date lines with new banner but keep the how-to-read after? 
    # Prepend banner; also fix PPA-15 intro and parts table.
    if text.startswith("# PPA-20C"):
        # keep original title as a subtitle after banner? We'll prepend and slightly edit section 15.
        text = BANNER_20C + "\n---\n\n" + text
    # Strengthen the global proposed label already in intro
    text = text.replace(
        "The assembly order, sub-assembly grouping and tier labels are PROPOSED by this draft because none of the five filings states them.",
        "The assembly order, sub-assembly grouping and tier labels are PROPOSED / optional design choice "
        "because none of the five filings states them. They are not the words; accept or reject. "
        "This  revision does not rewrite them as the.",
        1,
    )
    # Fix section 15 intro
    old_intro = (
        "Source of the rows: the filed specification text and the filed drawings of PPA-15 "
        "(numerals read from the drawings PDF text layer; spec sentence quoted in \"What it does\"). "
        "198 numerals: 5 in the drawings and the spec, 193 only in the drawings, 0 only in the spec text. "
        "Assembly order below is PROPOSED from the filed text; the filing itself states no order."
    )
    new_intro = (
        "Source of the rows: the filed drawings of PPA-15 (application 64/205,101), with names and "
        "“What it does” taken from the drawing labels and the figure descriptions. "
        "The filed specification text has no reference numerals. Of 198 numerals, 5 also appear in the spec text "
        "and 193 appear only in the drawings. **No new fact is invented.** "
        "Where a part is unlabelled on the sheet, the part cell says so and “What it does” repeats only the figure description. "
        "Owner-only stop parts stay named only: no keys, codes, timings or parameters are added. "
        "Assembly order, sub-assembly grouping and tier labels remain PROPOSED / optional design choice; the filing itself states no order."
    )
    if old_intro not in text:
        raise SystemExit("PPA-15 intro not found exactly")
    text = text.replace(old_intro, new_intro, 1)

    # Rebuild the parts table from json + existing rows
    p15 = {str(r["ref"]): r for r in c20c["PPA-15"]["rows"]}
    m = re.search(r"(## 15\..*?\n### Parts table\n)(.*?)(\n### Assembly order)", text, re.S)
    if not m:
        raise SystemExit("PPA-15 parts table block not found")
    head, table, tail_prefix = m.group(1), m.group(2), m.group(3)
    lines = [ln for ln in table.splitlines if ln.startswith("|")]
    header = lines[0]
    sep = lines[1] if len(lines)>1 and "---" in lines[1] else "|---|---|---|---|---|"
    # New header with Source column
    new_header = "| Ref. | Part | Where it goes | What it does | Made of / kind | Source |"
    new_sep = "|---|---|---|---|---|---|"
    out_rows = [new_header, new_sep]
    fixed_n = 0
    unlabelled = 0
    for ln in lines[2:] if "---" in lines[1] else lines[1:]:
        cols = [c.strip for c in ln.strip("|").split("|")]
        if len(cols) < 5:
            out_rows.append(ln)
            continue
        ref, part, where, does, made = cols[0], cols[1], cols[2], cols[3], cols[4]
        rec = p15.get(ref, {})
        figdesc = (rec.get("figdesc") or "").strip
        figs = rec.get("figs") or []
        fig = figs[0] if figs else ""
        in_spec = rec.get("in_spec")
        weak = (not does) or re.fullmatch(r"\d+\.?", does) or does in (ref, ref+".", f"{ref}.")
        if weak:
            if part.startswith("(unlabelled") or "unlabelled" in part.lower:
                does = (
                    f"Unlabelled on the filed drawing. "
                    + (f"Figure description (FIG. {fig}): {figdesc}." if figdesc else f"See FIG. {fig}.")
                    + " No separate function is invented."
                )
                unlabelled += 1
            else:
                does = (
                    f"Shown on filed FIG. {fig} as “{part}”."
                    + (f" Figure description: {figdesc}." if figdesc else "")
                    + " No function is added beyond the label and the figure description."
                )
            fixed_n += 1
        else:
            # keep existing (usually already a figure description) and do not invent
            if "unlabelled" in part.lower:
                unlabelled += 1
        src = TAG_FIG
        if in_spec and figdesc:
            src = "Filed figure description; this numeral also appears in the filed spec text. No new fact is added."
        elif in_spec:
            src = "Numeral also appears in the filed spec text; what it does is still taken from the figure description. No new fact is added."
        out_rows.append("| " + " | ".join([ref, part, where, does, made, src]) + " |")
    new_table = "\n".join(out_rows) + "\n"
    text = text[:m.start(2)] + new_table + text[m.end(2):]
    # Label assembly orders in 20C
    text = text.replace(
        "### Assembly order (proposed)",
        "### Assembly order (proposed)\n\n" + TAG_PROP,
    )
    text = text.replace(
        "### Tier labels",
        "### Tier labels\n\n" + TAG_PROP + " Tier labels are optional design choices, not the words.",
    )
    text = text.replace(
        "### Sub-assemblies",
        "### Sub-assemblies\n\n" + TAG_PROP + " The grouping is an optional design choice.",
    )
    return text, {"p15_fixed_what_it_does": fixed_n, "p15_unlabelled_kept": unlabelled, "p15_rows": 198}

def write_options_catalog(n88, n1100, coverage):
    p = DRAFTS / "PPA-20-optional design choices-.md"
    body = f"""# PN-2 optional-engineering options — accept or reject ()

**Sunday, November 29, 2026, America/Los_Angeles.** These items are **not the words**. The owner may accept or reject each one, or give the wording. Nothing here is rewritten as the. Claims stay held. Drawings stay HELD.

 words (verbatim): "?"

## A. Naming choice the owner delegated (already applied in the dated 20A copy)

| ID | Item | Where | Status |
|---|---|---|---|
| N1 | “DC power bus (bus-bar assembly)” in place of “busway” for DC bus 24 | 20A §5 site-build sentence, dated copy only | Applied as an optional naming choice under . Still an option; the owner can pick a different name. Not a claim limitation. |

## B. Implementation details still in the 20A text (tagged in the dated copy; wording not rewritten as the)

| ID | Item | Where |
|---|---|---|
| I1 | “stainless or coated carbon steel piping with treated water or glycol” for loop 60 | 20A §5 site-build sentence |
| I2 | Level-sensor example band “0.5 to 3 degrees” | 20A §2, part 45 |
| I3 | Split-body shells as “steel or aluminium extrusions with composite or aluminium skin panels” | 20A §2 making order, step (1). (The split body itself is the.) |
| I4 | “die-to-wafer copper-to-copper hybrid bonding, 8 to 16 high” | 20A §8.7 step (7) |
| I5 | “2.5D or 3D assembly” and “light-coupled seat” | 20A §8.7 step (8) |
| I6 | “thin-film lithium niobate on the base or interposer die only, at room temperature” | 20A §8.7 step (2) |
| I7 | Dry-gas fill / dry nitrogen (part 240) | 20A §8.3 and §8.7 |
| I8 | Coolants of “non-PFAS kinds such as water-glycol, synthetic esters or mineral oil” (part 244) | 20A §8.3 |
| I9 | Related §8 process words already in the tables: through-vias, pin-fin, glass-core, co-fired, anti-reflection, pluggable lasers | 20A §8 tables |

## C. Optional-assigned names and numerals

| ID | Item | Where | Notes |
|---|---|---|---|
| P1–P7 | FS-A names 732, 734, 792, 800, 802, 824, 828 | 20A §8.8 (dated copy) and the  names list | Named from drawn shapes; accepted the names on ; still changeable. |
| S/C rows | Other individual FS-A names in §8.8 ({n88} rows added) | 20A §8.8 | Basis S or C is a filed-sheet label or caption, not a new invention. Listed here because they were added as individual part rows in this revision. |
| U1101–U1157 | Numerals 1101–1157 (57 rows) | Dated 20B §6A (FS-F subset) and §8A (the rest) | Numerals not on filed drawings; concepts restated from 20B / filed text. |
| SUF | Suffixes 48A/B/C and 60A/B/C | Still only in the  numeral key / drawing-item list (drawings HELD; not re-applied to claims) | Formalization to fix collisions. |

## D. Proposed procedures and groupings (labelled PROPOSED / optional design choice)

| ID | Item | Where |
|---|---|---|
| SA-20A | Formal sub-assembly tables for PPA-1–6 and FS-A | Dated 20A, one table per section |
| SA-20B | Formal sub-assembly tables for FS-B–G | Dated 20B, one table per section |
| AO-20A | Assembly / site / integration / building / package orders where the filed text had none, or restatements of a filed making figure | Dated 20A |
| AO-20B | Assembly orders for FS-B–G | Dated 20B |
| AO-20C | 20C assembly orders (47 steps), 42 sub-assembly groupings, and tier labels | Dated 20C (already proposed; labels strengthened) |
| DRW | Proposed assembly drawings A-1 to A-4 and DI-N1–N6, N8 | Lists only; **HELD** — not built |

## E. Optional claim wording (not touched this run)

The  /  strength and narrowing appendices stay as they were. They remain OPTIONS. Their added claim wording is optional and is **not** in the protected 80+14 claims. Claims work stays held until get all ready to file.

## How to answer

A reply such as “accept N1, I1–I3; reject I4–I9; accept all SA and AO; leave P1–P7 as accepted on ” is enough. the wording on any item replaces the option.
"""
    p.write_text(body)
    p.chmod(0o600)
    return p

def coverage_recheck(text20a, text20b, text20c, names, corr, fsfigs, c20c, rows1100, n88):
    """Return a coverage dict for all 18."""
    # Parse SA / assembly presence
    def has_sa(text, heading_bit):
        i = text.find(heading_bit)
        if i < 0:
            return False
        chunk = text[i:i+4000]
        return "Sub-assemblies (formal table)" in chunk or "### Sub-assemblies" in chunk
    def has_order(text, heading_bit, keys):
        i = text.find(heading_bit)
        if i < 0:
            return False
        chunk = text[i:i+8000]
        return any(k in chunk for k in keys)
    def n_part_rows(text, heading_bit, stop_bit):
        i = text.find(heading_bit)
        if i < 0:
            return 0
        j = text.find(stop_bit, i+len(heading_bit)) if stop_bit else len(text)
        if j < 0:
            j = len(text)
        chunk = text[i:j]
        n = 0
        for ln in chunk.splitlines:
            if not ln.startswith("|"): continue
            cols=[c.strip for c in ln.strip("|").split("|")]
            if cols and re.match(r"^\d", cols[0]) and cols[0].lower not in ("ref.","ref"):
                n += 1
        return n

    rows = []
    # PPA-1 to 6 and FS-A in 20A
    checks = [
        ("PPA-1", "64/204,907", "### 2. Self-propelled", "### 3. Floating", text20a, ["Making and assembly order", "Order of use"]),
        ("PPA-2", "64/204,951", "### 3. Floating", "### 4. Lightweight", text20a, ["Making and assembly of module"]),
        ("PPA-3", "64/204,976", "### 4. Lightweight", "### 5. Co-located", text20a, ["Yard and assembly order"]),
        ("PPA-4", "64/204,991", "### 5. Co-located", "### 6. Orbital", text20a, ["Site build and commissioning order"]),
        ("PPA-5", "64/205,008", "### 6. Orbital", "### 7. Multi-fab", text20a, ["Integration order"]),
        ("PPA-6", "64/205,021", "### 7. Multi-fab", "### 8. Optical", text20a, ["Building order"]),
        ("FS-A", "64/205,038", "### 8. Optical", "### 9. Combinations", text20a, ["8.7 Making and assembly order"]),
        ("FS-B", "64/205,050", "### 2. Intake cone", "### 3. Path family", text20b, ["Assembly order"]),
        ("FS-C", "64/205,061", "### 3. Path family", "### 4. Edge-length", text20b, ["Assembly order"]),
        ("FS-D", "64/205,065", "### 4. Edge-length", "### 5. Function-placed", text20b, ["Assembly order"]),
        ("FS-E", "64/205,075", "### 5. Function-placed", "### 6. Control layer", text20b, ["Assembly order"]),
        ("FS-F", "64/205,084", "### 6. Control layer", "### 7. Container", text20b, ["Assembly order"]),
        ("FS-G", "64/205,090", "### 7. Container", "### 8A.", text20b, ["Assembly order"]),
        ("PPA-14", "64/205,094", "## 14. Hybrid", "## 15. Contained", text20c, ["Assembly order"]),
        ("PPA-15", "64/205,101", "## 15. Contained", "## 16. Chambered", text20c, ["Assembly order"]),
        ("PPA-16", "64/205,358", "## 16. Chambered", "## 17. Converter", text20c, ["Assembly order"]),
        ("PPA-17", "64/206,028", "## 17. Converter", "## 18. Equal-length", text20c, ["Assembly order"]),
        ("PPA-18", "64/206,175", "## 18. Equal-length", None, text20c, ["Assembly order"]),
    ]
    for name, app, head, stop, doc, keys in checks:
        sa = has_sa(doc, head)
        # 20C uses "### Sub-assemblies"
        if not sa and "### Sub-assemblies" in (doc[doc.find(head):doc.find(head)+2500] if head in doc else ""):
            sa = True
        if name.startswith("PPA-1") and name in ("PPA-14","PPA-15","PPA-16","PPA-17","PPA-18"):
            sa = "### Sub-assemblies" in doc[doc.find(head):(doc.find(stop) if stop and stop in doc else len(doc))]
        order = has_order(doc, head, keys)
        nparts = n_part_rows(doc, head, stop)
        rows.append({
            "filing": name,
            "app": app,
            "parts_list": nparts > 0,
            "n_part_rows": nparts,
            "sub_assemblies": sa,
            "assembly_order": order,
            "all_three": (nparts>0 and sa and order),
        })
    # FS-A drawing coverage
    fsa_nums = set(str(n) for n in corr["PPA-FS-A"]["nums"])
    # singles in 20A including 8.8
    i8 = text20a.find("### 8. Optical")
    chunk = text20a[i8:]
    named = set
    for ln in chunk.splitlines:
        if not ln.startswith("|"): continue
        cols=[c.strip for c in ln.strip("|").split("|")]
        if not cols: continue
        if re.match(r"^\d{1,4}$", cols[0]):
            named.add(cols[0])
        elif re.match(r"^\d", cols[0]) and not re.match(r"^\d{2,4}-\d{2,4}$", cols[0]):
            for n in re.findall(r"\d{1,4}", cols[0]):
                named.add(n)
    # also 99 names and 8.8
    named |= set(names.keys)
    fsa_missing = sorted(fsa_nums - named, key=int)
    # FS-F: every fig 1-67 repeated + 78 listed?
    fsf_figs = list(fsfigs["PPA-FS-F"].keys)
    fsf_listed = all(f"FIG. {fig}" in text20b for fig in fsf_figs)

    report = {
        "by_filing": rows,
        "all18_have_all_three": all(r["all_three"] for r in rows),
        "fail": [r["filing"] for r in rows if not r["all_three"]],
        "fsa_drawing_nums": len(fsa_nums),
        "fsa_named": len(fsa_nums & named),
        "fsa_missing": fsa_missing,
        "fsa_8_8_rows": n88,
        "fsf_figs": len(fsf_figs),
        "fsf_every_fig_listed": fsf_listed,
        "n1100": len(rows1100),
    }
    return report

def write_coverage_md(rep):
    p = DRAFTS / "PN-2-COVERAGE-RECHECK-.md"
    lines = [
        "# PN-2 parts / sub-assemblies / assembly-order coverage recheck — ",
        "",
        "Sunday, November 29, 2026, America/Los_Angeles. Recheck of the **dated  copies**, not the protected originals. Drawings stay HELD. Claims held.",
        "",
        f"All 18 have a parts list, a formal sub-assembly table, and an assembly order: **{'YES' if rep['all18_have_all_three'] else 'NO'}**.",
        ("" if not rep["fail"] else "Missing one or more of the three: " + ", ".join(rep["fail"])),
        "",
        md_table(
            ["Filing", "Application", "Parts list", "Part rows in dated copy", "Formal sub-assemblies", "Assembly order", "All three"],
            [[r["filing"], r["app"], "yes" if r["parts_list"] else "NO", r["n_part_rows"], "yes" if r["sub_assemblies"] else "NO", "yes" if r["assembly_order"] else "NO", "yes" if r["all_three"] else "NO"] for r in rep["by_filing"]],
        ),
        "",
        f"FS-A drawing numerals named in 20A (including §8.8) or the  names list: {rep['fsa_named']} of {rep['fsa_drawing_nums']}. Missing: {', '.join(rep['fsa_missing']) if rep['fsa_missing'] else 'none'}. Individual §8.8 rows added: {rep['fsa_8_8_rows']}.",
        "",
        f"FS-F: every repeated and unique figure listed in dated 20B §6A: **{'yes' if rep['fsf_every_fig_listed'] else 'NO'}** ({rep['fsf_figs']} figures). Template-fix numerals included: {rep['n1100']}.",
        "",
        "Remaining holes are listed in RESULTS-.md.",
        "",
    ]
    p.write_text("\n".join(lines))
    p.chmod(0o600)
    return p

def main:
    names = load_names
    rows1100 = load_1100s
    if len(rows1100) != 57:
        print("WARN 1100 count", len(rows1100))
    corr = json.loads(CORR.read_text)
    fsfigs = json.loads(FSFIGS.read_text)
    c20c = json.loads(C20C.read_text)
    parts = json.loads((DATA/"parts-20a-20b.json").read_text)
    lookup = name_lookup_builder(names, parts)

    text20a, rows88 = patch_20a(P20A.read_text, names)
    n88 = len(rows88)
    text20b, fig_rows, num_index, fig78 = patch_20b(P20B.read_text, names, rows1100, fsfigs, corr, lookup)
    text20c, p15stats = patch_20c(P20C.read_text, c20c)

    f20a = DRAFTS / "PPA-20A-SPEC-BODY-.md"
    f20b = DRAFTS / "PPA-20B-SPEC-BODY-.md"
    f20c = DRAFTS / "PPA-20C-DRAFT-.md"
    f20a.write_text(text20a); f20a.chmod(0o600)
    f20b.write_text(text20b); f20b.chmod(0o600)
    f20c.write_text(text20c); f20c.chmod(0o600)

    # data
    (DATA/"fsa-8-8-rows.json").write_text(json.dumps(rows88, indent=2))
    (DATA/"p15-stats.json").write_text(json.dumps(p15stats, indent=2))
    (DATA/"fsf-6a-stats.json").write_text(json.dumps({"figs": len(fig_rows), "numeral_index": len(num_index), "fig78_rows": len(fig78)}, indent=2))
    for p in [DATA/"fsa-8-8-rows.json", DATA/"p15-stats.json", DATA/"fsf-6a-stats.json"]:
        p.chmod(0o600)

    write_options_catalog(n88, rows1100, None)
    # also copy strength/narrowing notice into options already done

    # labelled copies of strength/narrowing? Do not rewrite as the; add a sticker file pointing to originals.
    sticker = DRAFTS / "PN-2-STRENGTH-AND-NARROWING-STILL-OPTIONS-.md"
    sticker.write_text(
        "# PN-2 strength and narrowing appendices — still OPTIONS ()\n\n"
        "Sunday, November 29, 2026, America/Los_Angeles. **Claims were not edited.** These addenda stay where they are:\n\n"
        "- `/workspace/legal/09-new-ideas/run-pick5-/strength/PN-2-STRENGTH-APPENDIX-.md`\n"
        "- `/workspace/legal/09-new-ideas/run-pick5-/strength/PN-2-NARROWING-APPENDIX-.md`\n\n"
        "Every item in them remains an optional design choice (accept or reject) and is not the words. "
        "This run did not reword them as the and did not fold them into the protected claims.\n"
    )
    sticker.chmod(0o600)

    rep = coverage_recheck(text20a, text20b, text20c, names, corr, fsfigs, c20c, rows1100, n88)
    (DATA/"coverage-recheck.json").write_text(json.dumps(rep, indent=2))
    (DATA/"coverage-recheck.json").chmod(0o600)
    write_coverage_md(rep)

    stats = {
        "n88": n88,
        "p15": p15stats,
        "fsf_figs": len(fig_rows),
        "fsf_numeral_index": len(num_index),
        "fig78": len(fig78),
        "n1100": len(rows1100),
        "coverage": {"all18": rep["all18_have_all_three"], "fail": rep["fail"],
                     "fsa_named": rep["fsa_named"], "fsa_total": rep["fsa_drawing_nums"],
                     "fsa_missing": rep["fsa_missing"], "fsf_listed": rep["fsf_every_fig_listed"]},
        "sizes": {p.name: p.stat.st_size for p in [f20a,f20b,f20c]},
    }
    (DATA/"build-stats.json").write_text(json.dumps(stats, indent=2))
    (DATA/"build-stats.json").chmod(0o600)
    print(json.dumps(stats, indent=2))

if __name__ == "__main__":
    main

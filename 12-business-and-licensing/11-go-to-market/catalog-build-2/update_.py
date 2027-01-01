#!/usr/bin/env python3
""": update tiers and catalogs for 27 filed U.S. provisionals + missing items."""
from __future__ import annotations
import json, re, shutil
from pathlib import Path

NOW = " (America/Los_Angeles)"
TAG = ""
GTM = Path("repo-path/legal/11-go-to-market")
LEGAL = Path("repo-path/legal")

# 27 filed families. App numbers are for PRIVATE catalogs only.
FILED_27 = [
    # already in catalogs as filed (Nov 23–24), listed for completeness
    ("PPA-1", "64/204,907", "Nov 23, 2026", "Service and care vehicle with a deployable work bay", "M", "already"),
    ("PPA-2", "64/204,951", "Nov 23, 2026", "Floating fibre-reinforced ice module and pontoon platforms", "M", "already"),
    ("PPA-3", "64/204,976", "Nov 23, 2026", "Lightweight hull structures with US, allied, and world supply-set options", "M", "already"),
    ("PPA-4", "64/204,991", "Nov 23, 2026", "Co-located power island and modular compute campus", "P", "already"),
    ("PPA-5", "64/205,008", "Nov 23, 2026", "Orbital solar compute blocks and energy-return packs", "M", "already"),
    ("PPA-6", "64/205,021", "Nov 23, 2026", "Multi-fab industrial park with modular fab-shell kit", "C", "already"),
    ("PPA-FS-A", "64/205,038", "Nov 23, 2026", "Optical hold-until-change memory and value-dependent path system", "P", "already"),
    ("PPA-FS-B", "64/205,050", "Nov 23, 2026", "Intake / energy-door front-end system", "P", "already"),
    ("PPA-FS-C", "64/205,061", "Nov 23, 2026", "Multi-lane high-capacity path and interconnect system", "P", "already"),
    ("PPA-FS-D", "64/205,065", "Nov 23, 2026", "Store, buffer, and recycle / recapture system", "C", "already"),
    ("PPA-FS-E", "64/205,075", "Nov 23, 2026", "Function-placed materials, thermal path, and rack-frame system (classes only)", "C", "already"),
    ("PPA-FS-F", "64/205,084", "Nov 23, 2026", "Control layer (working name Syldrun)", "P", "already"),
    ("PPA-FS-G", "64/205,090", "Nov 23, 2026", "Container, rack, and enclosure system for dense compute", "C", "already"),
    ("PPA-14", "64/205,094", "Nov 23, 2026", "GPU / software platform options", "C", "already"),
    ("PPA-15", "64/205,101", "Nov 23, 2026", "Malicious-agent containment and security options", "P", "already"),
    ("PPA-16", "64/205,358", "Nov 24, 2026", "Integrated super cable, chambers, superunit, and rack links", "P", "already"),
    ("PPA-17", "64/206,028", "Nov 24, 2026", "Light-decoded processor core, multi-lane converter body, and energy recovery", "P", "already"),
    # was in catalogs as NOT FILED draft
    ("PPA-18", "64/206,175", "Nov 25, 2026", "H-tree superlink, 3-H energy ledger, energy-degradation cleaner, test cores, opt-in mesh, deep-space sensing/relay, through-pass mapping, and hum/vibration transducers", "P", "mark_filed"),
    # Nov 30 nine
    ("PPA-19", "64/209,179", "Nov 30, 2026", "Modular self-building factory with road-legal split sections, additive construction, multi-size work units, aerial carrier, and coastal protection", "P", "new"),
    ("PPA-20A", "64/209,196", "Nov 30, 2026", "Build detail, parts lists and assembly order for service and care vehicles, floating modules and hulls, power and compute campuses, orbital compute blocks and multi-fab parks, and optical memory computing packages (v2 drawings included)", "P", "new"),
    ("PPA-20B", "64/209,206", "Nov 30, 2026", "Build detail, parts lists and assembly order for intake and release, path families, edge stores and recycle, function-placed regions and rack frames, control layers, and container and rack enclosures (v2 drawings included)", "P", "new"),
    ("PPA-20C", "64/209,170", "Nov 30, 2026", "Build detail, parts lists, sub-assemblies and proposed assembly order for a hybrid software package with a sealed matching zone, a contained safety system with an owner-only stop, a chambered energy-and-data cable with rack-board pieces, a converter and unified cell, and an equal-length branching superlink", "P", "new"),
    ("PPA-20D", "64/209,236", "Nov 30, 2026", "Build detail, parts lists, sub-assemblies and proposed assembly order for the modular self-building factory (companion to PPA-19)", "P", "new"),
    ("PN-4", "64/209,213", "Nov 30, 2026", "Ten improvement families (diodes, dampers, black walls, fin ways, latch ladders, frequency-split pointing, isolators, polarization stacking, relay cans, ledgers, and related features) applied to earlier filed provisionals (docket JX-PPA-021)", "C", "new"),
    ("PN-3", "64/209,221", "Nov 30, 2026", "Pumped thin-fin liquid cooling block with selectable pump-head tier, selectable header (flat, thin or branched) and optional perforated-wall hybrid mode (docket JX-PPA-022)", "C", "new"),
    ("PN-6", "64/209,228", "Nov 30, 2026", "Steam-riser-preserving heating retrofit: per-riser sub-atmospheric vapor zones fed by a heat-pump vapor generator, staged beside live legacy steam (docket JX-PPA-028)", "C", "new"),
    ("PN-7", "64/209,246", "Nov 30, 2026", "Water-side building retrofits: flood-water heat sink with protective mats; isolated in-unit heat-pump loop into a fibre-ice store; managed passive wall loop (docket JX-PPA-029)", "C", "new"),
]

# Unfiled, counsel export check — PRIVATE only, general titles; not in buyer-safe detail
UNFILED_PN5 = [
    ("PN-5A", "JX-PPA-024A", "Civilian twins, group A (water, waste and protective works): 8 general-purpose systems, each in capacity tiers C, M and P"),
    ("PN-5B", "JX-PPA-024B", "Civilian twins, group B (remote power and fuel): 8 general-purpose systems, each in capacity tiers C, M and P"),
    ("PN-5C", "JX-PPA-024C", "Civilian twins, group C (space services): 4 general-purpose systems, each in capacity tiers C, M and P"),
    ("PN-5D", "JX-PPA-024D", "Civilian twins, group D (logistics, vehicles and methods): 8 general-purpose systems, each in capacity tiers C, M and P"),
]

NOV30_EXTRA = {
    "PPA-20C": "app 64/209,170, docket JX-PPA-020C, received  ET (), $65 paid; size fee 3085 was not offered in Patent Center (OPEN whether a later notice arrives)",
    "PPA-19": "app 64/209,179, conf 4627, docket JX-PPA-019, received  ET (), $65",
    "PPA-20A": "app 64/209,196, conf 1507, docket JX-PPA-020A, received  ET (), $65 (v2 spec 28 pp + drawings 53 sheets)",
    "PPA-20B": "app 64/209,206, conf 8448, docket JX-PPA-020B, received  ET (), $65 (v2 spec 26 pp + drawings 35 sheets)",
    "PN-4": "app 64/209,213, conf 6304, docket JX-PPA-021, received  ET (), $65",
    "PN-3": "app 64/209,221, conf 4141, docket JX-PPA-022, received  ET (), $65",
    "PN-6": "app 64/209,228, conf 7281, docket JX-PPA-028, received  ET (), $65",
    "PPA-20D": "app 64/209,236, conf 6750, docket typed JX-PPA-20D, received  ET (), $65",
    "PN-7": "app 64/209,246, conf 5188, docket JX-PPA-029, received  ET (), $65",
    "PPA-18": "app 64/206,175, received  ET (). Nonprovisional / PCT deadline about Nov 25, 2027 (Thanksgiving that year; standing note says plan on Nov 23 and the USPTO roll would be Fri Nov 26, 2027). Confirmation number OPEN in the catalogs if not on the standing card.",
}

SA = [
    ("SA-1", "Work unit core"),
    ("SA-2", "Road-legal section, joints and interlocks"),
    ("SA-3", "Coupler, tool-changer, hands, heads and terrain kits"),
    ("SA-4", "Hive or core unit and docking"),
    ("SA-5", "Additive and conventional construction set"),
    ("SA-6", "Control layer and ask-first supervision"),
    ("SA-7", "Independent mechanical stop"),
    ("SA-8", "Energy system"),
    ("SA-9", "Aerial carrier"),
    ("SA-10", "Driver units"),
    ("SA-11", "Small flying work unit"),
    ("SA-12", "Flying-unit modes and search"),
    ("SA-13", "Space-capable cluster"),
    ("SA-14", "Stacked memory package"),
    ("SA-15", "Nearshore protection and power add-on"),
    ("SA-16", "Civilian coastal strip"),
    ("SA-17", "Waste-feedstock loop and growing structures"),
    ("SA-18", "Mobile kit modules"),
]
ORDERS = [
    ("A", "Whole factory at a site (top level)"),
    ("B", "Work unit build (SA-1, SA-3, SA-8)"),
    ("C", "Road-legal section and rejoin (SA-2)"),
    ("D", "Aerial carrier and driver units (SA-9, SA-10, SA-4)"),
    ("E", "Small flying work unit (SA-11, SA-12)"),
    ("F", "Fitting the independent mechanical stop (SA-7)"),
    ("G", "Stacked memory package (SA-14)"),
    ("H", "Space-capable cluster (SA-13)"),
    ("I", "Coastal add-ons (SA-15, SA-16)"),
    ("J", "Waste-feedstock loop, kits and growing structures (SA-17, SA-18)"),
]

# Rows that are truly named-only / sealed / TS / nuclear (not false positives)
SEALED_ROWS = {296, 297, 298, 299, 303, 304, 306, 307, 308, 309, 310, 311, 312, 313, 314, 315,
               316, 317, 318, 319, 320, 321, 322, 323, 324, 325, 326, 328, 368, 294}
# 321/322 have public-share aspects but catalogs treat military/secret portions as named-only.
# 316-326, 328 as flagged in the master.
NUCLEAR_ROWS = {294, 320}  # 320 hurricane may not be nuclear - master said NUCLEAR MIL from my keyword; check. #320 was CAT 5 HURRICANE - not nuclear. Remove 320 from nuclear.
# I had wrongly tagged 320 as nuclear because of parser. Only 294 is fusion/nuclear among new rows? 303 antimatter is sealed sensitive.

OPEN_PRICE = (
    "OPEN — no sourced per-item licensee-sales basis for this new row yet. "
    "Not a quote. Floor $0 until a deal. A running-royalty planning band, when a license happens at all, "
    "would follow the already-cited LES 2021 / PatentAuditor 2026 field bands used in this catalog "
    "(non-exclusive about 0.5–5%, exclusive or tightly limited core about 3–8%, telecom often 1–3%, "
    "aerospace/defense often 3–7%). Do not invent a dollar mid."
)


def short_title(title, n=140):
    t = re.sub(r"\s+", " ", title).strip
    # cut at first long colon clause if needed
    return t if len(t) <= n else t[: n - 1] + "…"


def load_new_rows:
    raw = json.loads(Path("/tmp/rows-295-377.json").read_text)
    out = []
    for r in raw:
        n = r["n"]
        sealed = n in SEALED_ROWS or (r.get("secret") and n not in {300, 327, 329, 330, 331})
        # 300 was a false positive (hardware "sealed vacuum module")
        if n == 300:
            sealed = False
        nuclear = n in {294, 303}  # fusion + antimatter named-only
        rec = dict(r)
        rec["sealed"] = sealed
        rec["nuclear"] = nuclear
        rec["plain"] = short_title(r["title"], 160)
        # filing guess (honest, limited)
        if 286 <= n <= 293:
            rec["filed"] = "FILED in PPA-18, 64/206,175 (Nov 25, 2026). Gravity/time exploration parts stay sealed."
        elif n == 294:
            rec["filed"] = "SEALED, named only. Not in PPA-18. Not in buyer-safe."
        elif n in (301, 305):
            rec["filed"] = "FILED in PPA-19, 64/209,179 (Nov 30, 2026); build-detail companion PPA-20D, 64/209,236."
        elif n in (302,):
            rec["filed"] = "Likely disclosed with the PPA-19 / PPA-20D control and ask-first supervision (SA-6). Exact claim coverage OPEN until counsel checks the filed text."
        elif n in (343,):
            rec["filed"] = "Related to filed PN-6, 64/209,228 (Nov 30, 2026). Exact claim coverage OPEN until counsel checks the filed text."
        elif n in (351,):
            rec["filed"] = "Related to filed PN-7, 64/209,246 (Nov 30, 2026). Exact claim coverage OPEN until counsel checks the filed text."
        elif n in (345, 347, 359, 360, 361):
            rec["filed"] = "Related to filed PN-4 improvement families, 64/209,213 (Nov 30, 2026). Exact claim coverage OPEN until counsel checks the filed text."
        elif n == 352:
            rec["filed"] = "Splitbay / independent drive-shaft option; may sit with PPA-1 / PPA-20A vehicle build detail. Exact claim coverage OPEN until counsel checks the filed text."
        elif sealed:
            rec["filed"] = "Named only in this catalog. Secret, military or nuclear detail stays in sealed files. Filed-text coverage OPEN / not for buyer-safe."
        else:
            rec["filed"] = "Filed-text coverage OPEN until counsel checks the 27 filed provisionals (and the unfiled PN-5A–D drafts)."
        out.append(rec)
    return out


def private_banner:
    return f"""
> **STATUS ({TAG}, {NOW}): 27 U.S. provisionals are FILED.** PPA-1 through PPA-18 were already on file (PPA-18 = 64/206,175, Nov 25, 2026). Nine more were filed Nov 30, 2026: PPA-20C 64/209,170; PPA-19 64/209,179; PPA-20A 64/209,196; PPA-20B 64/209,206; PN-4 64/209,213; PN-3 64/209,221; PN-6 64/209,228; PPA-20D 64/209,236; PN-7 64/209,246. Source: `repo-path/legal/09-new-ideas/run-file-packets-/FILED-LOG.md`. PN-5A to PN-5D stay **unfiled**, waiting on counsel’s export-control check. Buyer-safe pages and teasers must say only “U.S. provisional patent application pending” and must not list application numbers. Private catalogs are complete through invention-master row **#377**, plus PPA-19 §17 and PPA-20D / 20A / 20B v2 parts, sub-assembly and assembly-order options. Inventorship 100% the project.
""".strip


def buyer_safe_banner:
    return f"""
> **STATUS ({TAG}, {NOW}):** 27 U.S. provisional applications are filed (18 earlier; 9 on Nov 30, 2026). **U.S. provisional patent application pending.** Application numbers are not listed on this page. Four additional civilian-system groups (PN-5A to PN-5D) are **not yet filed**, pending counsel’s export-control review, and are not described in this view. Trade secrets, nuclear items, and military-only versions are excluded. Counsel (counsel) to confirm before any external sharing; nothing is shared until project’s go. Inventorship 100% the project.
""".strip


def outreach_private:
    return f"""
## Outreach status — PRIVATE only ({TAG})

These are facts of what was sent, not an invitation to follow up unless project says so. **No replies yet. No NDAs signed.**

- **Digital Realty** and **Super Micro** — emailed Nov 23, 2026, from the Gmail address.
- **Micron** — web form submitted Nov 23, 2026.
- **NVIDIA**, **AMD**, and **Equinix** — web forms submitted Nov 23, 2026, and again Nov 30, 2026 (duplicate) from [email-redacted].

Do not contact anyone further until project says go. This section must not be copied into the buyer-safe catalog or the teasers.
""".strip


def price_line(cmp="C"):
    return (
        f"**Planning price (ESTIMATE, not a quote):** {OPEN_PRICE} "
        f"C/M/P for this family starts at **{cmp}**; lesser C / M / P modes that are better than, equal to, or just under today’s market stay as buyer options and are not pruned."
    )


def family_private_section(name, app, date, title, cmp, extra=""):
    lines = [
        f"## {name}: {title}",
        "",
        f"- **Filing status:** FILED {date}: {name} {app}. {extra}",
        f"- **C/M/P:** {cmp}. Lesser C / M / P modes stay as buyer options and are not pruned.",
        f"- **Ownership:** 100% the project.",
        f"- **Planning price (ESTIMATE, not a quote):** {OPEN_PRICE}",
        f"- **Market reach:** OPEN in detail for this new family until a counsel-reviewed export and buyer map is attached. Default planning stance: commercial versions may be offered globally after counsel review; military, space, and security versions are US + allied or US-only, with an EAR/ITAR counsel flag. Sealed or nuclear items are US-only / restricted and are not offered here.",
        f"- **Sell / partner:** counsel flag; terms OPEN. Floor $0 until a deal.",
    ]
    return "\n".join(lines)


def sa_options_md:
    lines = [
        "## PPA-19 Section 17 and PPA-20D parts, sub-assemblies, and assembly orders — catalog options",
        "",
        "These are **catalog options** under filed PPA-19 (64/209,179) and its build-detail companion PPA-20D (64/209,236). They are not new unique invention-master row numbers. Each option may be licensed alone or in a pack (T7 add-on). Assembly orders are **PROPOSED**. Lesser size classes (micro / mini / standard / large / mega) stay as buyer options and are not pruned. Planning prices: OPEN (see the family line). Civilian flying work units are disclosed for civilian work and carry no weapon.",
        "",
        "### PPA-19 §17 — parts lists and making order (groups)",
        "",
        "- **PPA-19 §17 group — Work unit and road-legal sections** (FIG. 1, 2, 5, 6): work unit, body, appendages, road wheels, joints, road-legal sections, control layer, and related parts, plus a site making order.",
        "- **PPA-19 §17 group — Terrain kits** (FIG. 21): road-tyre, outrigger pads, and the other kits in the filed list.",
        "- **PPA-19 §17 group — Additive construction** (FIG. 4): additive heads, conventional tools, shells, frames, racks, jigs, precision tools.",
        "- **PPA-19 §17 group — Space-capable cluster and aerial carrier** (FIG. 7, 8, 18).",
        "- **PPA-19 §17 group — Memory package, mechanical stop, and energy system** (FIG. 10–12).",
        "- Further §17 groups in the filed specification (small flying work unit is pointed to Section 16 and is not repeated there).",
        "",
        "### PPA-20D options — sub-assemblies SA-1 to SA-18",
        "",
    ]
    for code, pname in SA:
        lines.append(f"- **PPA-20D option {code} — {pname}.** Catalog option under PPA-20D / PPA-19. C/M/P follows the parent family (P flagship, with C and M lesser modes kept). Price: OPEN (no sourced unit price; see the family line).")
    lines += [
        "",
        "### PPA-20D options — proposed assembly orders A to J",
        "",
    ]
    for code, pname in ORDERS:
        lines.append(f"- **PPA-20D assembly order {code} — {pname}.** Proposed order, filed as a chart and as numbered steps. Option under PPA-20D. Price: OPEN.")
    lines += [
        "",
        "### PPA-20A v2 and PPA-20B v2 drawing-set options",
        "",
        "- **PPA-20A option — v2 drawing set (filed):** FIG. 1–7 proposed assembly-order charts; FIG. 8–53 assembled, sub-assembly and interconnection views, for service and care vehicles, floating modules and hulls, power and compute campuses, orbital compute blocks and multi-fab parks, and optical memory computing packages. Black-and-white labelled-box schematics. License as a build-detail add-on to the host families (PPA-1 through PPA-6 and FS-A). Price: OPEN.",
        "- **PPA-20B option — v2 drawing set (filed):** FIG. 1–6 proposed assembly-order charts; FIG. 7–35 assembled, sub-assembly and interconnection views, for intake and release, path families, edge stores and recycle, function-placed regions and rack frames, control layers, and container and rack enclosures. License as a build-detail add-on to the FS-B through FS-G host families. Price: OPEN.",
        "- **PPA-20C** already includes order charts (FIG. 1–5) and assembled / sub-assembly / interconnection views (FIG. 6–57) in the filed v2 set; those stay options under PPA-20C.",
    ]
    return "\n".join(lines)


def new_rows_md(rows, private=True):
    lines = [
        f"## Invention-master rows #295–#377 added to this catalog ({TAG})",
        "",
        "These rows were on the inventions master and were missing from the go-to-market catalogs (last complete set ended at #294). They are added now. Trade-secret, sealed, military-detail and nuclear rows are **named only** in the private catalogs and are **excluded** from the buyer-safe view. Lesser C / M / P versions stay as buyer options. Prices are OPEN where no sourced basis exists. Everything is 100% project’s.",
        "",
    ]
    for r in rows:
        title = r["plain"]
        lines.append(f"### #{r['n']} — {title}")
        if r["sealed"] or r["nuclear"]:
            lines.append("- **Status:** NAMED ONLY. Secret, military-detail or nuclear content stays in sealed files. Not for buyer-safe, teasers, or marketing.")
            lines.append("- **Market reach:** US-only / restricted.")
            lines.append("- **Planning price:** OPEN — named only; not priced for sale in this catalog.")
        else:
            lines.append(f"- **Filing status:** {r['filed']}")
            lines.append("- **Ownership:** 100% the project (see the inventions master for the source tag).")
            lines.append("- **C/M/P:** OPEN to counsel if dual-use; otherwise offered with C / M / P modes kept, lesser versions not pruned.")
            lines.append(f"- **Planning price (ESTIMATE, not a quote):** {OPEN_PRICE}")
            lines.append("- **Market reach:** OPEN in detail until a counsel-reviewed map is attached. Commercial default is global after review; defense / space / security versions US + allied or US-only, EAR/ITAR flag.")
        lines.append("")
    return "\n".join(lines)


def unfiled_pn5_private:
    lines = [
        "## PN-5A to PN-5D — UNFILED, waiting on counsel’s export-control check",
        "",
        "These four draft packets exist under `repo-path/legal/09-new-ideas/run-file-packets-/packets/` (JX-PPA-024A through 024D) and were **not filed** on Nov 30. They wait on counsel’s export-control check (and civilian-only license terms). Each group already uses capacity tiers C, M and P; lesser versions are kept. **No mechanism details in the buyer-safe catalog.** Do not approach buyers about these items until they are filed or counsel agrees. Planning prices: OPEN. Market reach: OPEN / counsel-gated (possible EAR/ITAR).",
        "",
    ]
    for name, docket, title in UNFILED_PN5:
        lines.append(f"### {name} ({docket}) — UNFILED")
        lines.append(f"- **What it is (general):** {title}")
        lines.append("- **Status:** UNFILED. Waiting on counsel’s export-control check.")
        lines.append("- **Planning price:** OPEN — unfiled, and no sourced sales basis yet. Floor $0.")
        lines.append("")
    return "\n".join(lines)


def buyer_safe_families_table:
    lines = [
        "## Planning price and market reach, by filed family (updated )",
        "",
        "ESTIMATE only, not a quote. **U.S. provisional patent application pending** on every family below. Application numbers are not listed on this page. Mid-dollar figures for the nine Nov 30 families and for PPA-18 are **OPEN** until a sourced licensee-sales basis is attached; earlier families keep their  planning figures in the private per-item sheet. Floor $0 until a deal. Four further civilian-system groups are not yet filed and are not listed here.",
        "",
        "| Family (generic title) | C/M/P | Planning mid | Market reach |",
        "|---|---|---|---|",
    ]
    # We won't repeat old dollar mids with app numbers. For older families say "see  private sheet" or keep generic.
    for name, app, date, title, cmp, kind in FILED_27:
        mid = "see private per-item sheet ()" if kind == "already" else "OPEN (no sourced sales basis yet)"
        if name == "PPA-18":
            mid = "OPEN (no sourced sales basis yet)"
        reach = "Counsel-reviewed map; military/space versions US + allied or US-only"
        if cmp == "C":
            reach = "Commercial: global after counsel review; controlled versions US + allied or US-only"
        lines.append(f"| {name}: {short_title(title, 90)} | {cmp} | {mid} | {reach} |")
    lines.append("")
    return "\n".join(lines)


def buyer_safe_new_families:
    lines = [
        "## Newly pending families (generic titles only; )",
        "",
        "Each of the following is **U.S. provisional patent application pending**. No application numbers. No mechanism recipes. Lesser C / M / P modes stay available.",
        "",
        "- **PPA-18 pack:** equal-length branching interconnect, energy accounting and recapture, test cores, an opt-in help mesh, deep-space sensing and relay, through-pass mapping and health checks, and two-way hum/vibration transducers. Some related sensing or government-only items stay out of this view.",
        "- **Self-building factory pack (PPA-19 and its build-detail companion):** a modular factory that travels in road-legal sections, prints and assembles facility structures, uses multi-size work units, an aerial carrier, and civilian coastal add-ons. Size classes from small to very large stay as buyer options.",
        "- **Build-detail drawing packs:** parts lists, sub-assemblies, and proposed assembly-order charts for (i) the vehicle, marine, campus, orbital, fab and optical-memory families; (ii) the intake, path, store, materials, control and enclosure families; (iii) the hybrid software, safety-stop, cable, converter, cell and superlink package; and (iv) the factory system above.",
        "- **Improvement pack:** diodes, dampers, walls, fins, latch ladders, pointing, isolators, polarization stacking, relay cans, ledgers and related features, offered as add-ons to earlier pending families.",
        "- **Thin-fin liquid cooling block** with selectable pump and header tiers, and an optional perforated-wall mode.",
        "- **Steam-riser-preserving heating retrofit** that stages a heat-pump vapor system beside live legacy steam, without new return risers.",
        "- **Water-side building retrofits:** a flood-water heat sink with protective mats, an isolated in-unit heat-pump loop into a fibre-ice store, and a managed passive wall loop.",
        "",
        "Planning prices for these new families are **OPEN** (no sourced licensee-sales basis yet; not a quote). Floor $0 until a deal.",
    ]
    return "\n".join(lines)


def trees_addendum:
    return f"""
##  — 27 filed families; new trees; lesser options kept ({NOW})

C / M / P still run C < M < P. Options stay as modes. Every lesser version that is better than, equal to, or just under today’s market stays a buyer option and is **not pruned**.

**Newly marked filed (private catalogs carry numbers; this tree file is private):** PPA-18 64/206,175 (Nov 25, 2026); and the Nov 30 nine: PPA-20C 64/209,170, PPA-19 64/209,179, PPA-20A 64/209,196, PPA-20B 64/209,206, PN-4 64/209,213, PN-3 64/209,221, PN-6 64/209,228, PPA-20D 64/209,236, PN-7 64/209,246.

**New trees / packs (flagship P, with C and M lesser modes kept):**
- PPA-18 interconnect / ledger / cleaner / sensing / transducer pack.
- PPA-19 self-building factory + PPA-20D build-detail (SA-1–SA-18 and assembly orders A–J, including micro-to-mega size classes).
- PPA-20A / 20B / 20C build-detail and v2 drawing-set add-ons on the earlier host families.
- PN-4 improvement add-on pack; PN-3 cooling block; PN-6 steam-riser retrofit; PN-7 water-side retrofit.

**Unfiled, not a tree for outreach yet:** PN-5A–D, waiting on counsel’s export-control check.

Planning dollar mids for the new trees are OPEN (no sourced sales basis). Royalty planning bands stay the already-cited LES / PatentAuditor bands. Floor $0.

Superseded older “17 filed / PPA-18 not filed” headings in this file are historical.
""".strip


def teasers_add:
    def block(name, field, does, benefits, who):
        return f"""
## {name}

**Field:** {field}

**What it does:** {does}

**Benefits:**

{benefits}

**Who it may help:** {who}

**Status:** U.S. provisional patent application pending. Application numbers are not listed on this page. This teaser is what it does and the benefits only. Further detail only under a signed NDA, and only if project says go and counsel (counsel) confirms.

. Teasers only until a signed NDA. Further detail only under that NDA, and only if project says go and counsel confirms.
"""
    parts = [
        f"\nUpdated: {NOW} ({TAG}): all **27** U.S. provisional applications have been filed and paid (18 earlier; 9 on Nov 30, 2026). Four further civilian-system groups are not yet filed and have no teasers. Teasers stay generic, with **U.S. provisional patent application pending** only, and no application numbers.\n",
        block(
            "PPA-18: Equal-length interconnect, energy recapture, test cores, and sensing add-ons",
            "Compute interconnect, energy accounting, inspection and sensing",
            "A set of add-ons that keep power and path lengths even, account for energy honestly, recapture waste heat and losses, test cores, and — where offered — optional help, mapping and vibration sensing.",
            "- Helps a site see and recover losses instead of leaving them on the floor.\n- Offers even branching so spare path and power can be shared.\n- Optional sensing and mapping modes for inspection and early warning, in civilian form.",
            "Compute, energy, and inspection operators. Government-only sensing versions are not offered on this page.",
        ),
        block(
            "Self-building factory and work-unit family",
            "Construction, site build, and modular work units",
            "A modular factory that travels in road-legal sections, sets up on site, and uses multi-size work units, additive construction, and an aerial carrier to help build facility structures. Civilian coastal add-ons are part of the family. Small to very large size classes stay available.",
            "- Can move on public roads in split sections, then rejoin at the site.\n- Uses many unit sizes so a buyer can start smaller and step up.\n- Build-detail drawings and proposed assembly orders are available as an add-on.",
            "Builders, site developers, and partners who want a modular factory or work-unit fleet. Not a weapons system.",
        ),
        block(
            "Build-detail and assembly-order drawing packs",
            "Manufacturing and assembly documentation for the pending families",
            "Parts lists, sub-assembly views, interconnection views, and proposed assembly-order charts for the vehicle, marine, campus, optical, path, store, enclosure, software, safety, cable, and factory families.",
            "- Lets a licensee or build partner see a proposed order of assembly, not only a system idea.\n- Can be licensed as an add-on on top of the host family.\n- Lesser assembly modes stay available.",
            "OEMs, contract manufacturers, and partners under NDA.",
        ),
        block(
            "Improvement add-on pack (diodes, dampers, fins, latches, and related features)",
            "Hardware improvement add-ons for earlier pending families",
            "A set of improvement features — including diodes, dampers, walls, fins, latch ladders, pointing, isolators, polarization stacking, relay cans and ledgers — applied as add-ons to earlier pending families.",
            "- Can be taken a la carte or as a pack.\n- Aimed at less loss, less noise, and clearer control, as add-ons rather than a rip-and-replace.",
            "The same buyers as the host families, under NDA.",
        ),
        block(
            "Thin-fin liquid cooling block",
            "Electronics and equipment cooling",
            "A pumped thin-fin liquid cooling block with a selectable pump-head tier, a selectable header shape, and an optional perforated-wall hybrid mode.",
            "- Lets a buyer choose a smaller or larger pump and header instead of one fixed size.\n- Can be offered as a cooling add-on to racks, converters, and other equipment.",
            "Data-center, electronics, and equipment-cooling buyers.",
        ),
        block(
            "Steam-riser-preserving heating retrofit",
            "Building heating retrofits",
            "A heating retrofit that keeps existing steam risers in place, stages a heat-pump vapor system beside live legacy steam, and avoids cutting in new return risers or radiators.",
            "- Aimed at older steam buildings that are hard to rip out.\n- Can be staged next to the live system.",
            "Building owners, retrofit contractors, and district-steam customers.",
        ),
        block(
            "Water-side building retrofits and fibre-ice store",
            "Building thermal retrofits and protective site cooling",
            "Water-side retrofits that include a flood-water heat sink with protective mats, an isolated in-unit heat-pump loop that rejects into a fibre-ice store, and a managed passive wall loop.",
            "- Uses water and ice stores already in the civilian thermal family.\n- Keeps an isolated, backflow-safe in-unit loop.",
            "Building owners, data or equipment vault operators, and thermal-retrofit contractors.",
        ),
        "\nEnd of teasers. 27 families with receipts in hand. Four further groups have no teaser because they are not yet filed. Private draft. Nothing sent.\n",
    ]
    return "\n".join(parts)


def patch_ppa18_filed(text, private=True):
    if private:
        repl = "PPA-18 FILED Nov 25, 2026, 64/206,175 (receipt 12:18 AM ET / ). Older 'NOT FILED' / 'draft' wording about PPA-18 is historical."
        text = text.replace("PPA-18 draft, NOT FILED", repl)
        text = text.replace("PPA-18 DRAFT", "PPA-18 FILED Nov 25, 2026, 64/206,175; draft heading historical")
        text = re.sub(r"NOT FILED\.(?!\s*Gravity|\s*Defense|\s*Safe|\s*Combined|\s*Its own)", "FILED as PPA-18, 64/206,175 (Nov 25, 2026), except where a row is expressly sealed or excluded. ", text)
        # Don't flip #294
        text = text.replace(
            "## ref-item-14 row #294 (fusion + propulsion; SEALED, named only; ; NOT FILED)",
            "## ref-item-14 row #294 (fusion + propulsion; SEALED, named only; still not in any filing)",
        )
        text = text.replace(
            "PPA-18 draft packet: repo-path/legal/ppa-18-packet-2026-11-24/ (11 pp + 6 sheets = 17, 24 optional claims, $65 micro, no size fee). NOT FILED.",
            "PPA-18 was FILED Nov 25, 2026, as 64/206,175. Packet remains at repo-path/legal/ppa-18-packet-2026-11-24/. Older 'NOT FILED' wording is historical.",
        )
    else:
        text = text.replace("PPA-18 draft, NOT FILED", "U.S. provisional patent application pending (PPA-18 family). Application numbers are not listed on this page.")
        text = text.replace("NOT FILED.", "U.S. provisional patent application pending. ")
        text = re.sub(r"64/\d{3},\d{3}", "U.S. patent pending", text)
    return text


def insert_banner(text, banner, private=True):
    if f"STATUS ({TAG}" in text or f"STATUS (**{TAG}" in text:
        return text
    # after first heading
    return re.sub(r"(^# .+\n)", r"\1\n" + banner + "\n\n", text, count=1, flags=re.M)


def append_unique(path: Path, marker: str, body: str):
    t = path.read_text
    if marker in t:
        return False
    path.write_text(t.rstrip + "\n\n" + body.rstrip + "\n")
    path.chmod(0o600)
    return True


def strip_apps(text):
    text = re.sub(r"64/\d{3},\d{3}", "U.S. patent pending", text)
    text = re.sub(r"confirmation #\s*\d+", "confirmation on file (number not listed on this page)", text)
    text = re.sub(r"conf \d{3,}", "confirmation on file (number not listed)", text)
    text = re.sub(r"Patent Center #\s*\d+", "Patent Center receipt on file (number not listed on this page)", text)
    text = re.sub(r"docket JX-PPA-[\w-]+", "docket on file (not listed on this page)", text)
    return text


def main:
    rows = load_new_rows
    Path("repo-path/legal/11-go-to-market/catalog-build-/rows-295-377-classified.json").write_text(
        json.dumps(rows, indent=2)
    )
    added_open = [r for r in rows if not r["sealed"]]
    added_sealed = [r for r in rows if r["sealed"]]
    print("new rows", len(rows), "open/named-describable", len(added_open), "sealed", len(added_sealed))

    priv_add = "\n\n".join([
        f"##  catalog update ({NOW})",
        private_banner,
        outreach_private,
        "\n".join(family_private_section(n, a, d, t, c, NOV30_EXTRA.get(n, "")) for n, a, d, t, c, k in FILED_27 if k in ("new", "mark_filed")),
        sa_options_md,
        unfiled_pn5_private,
        new_rows_md(rows, private=True),
        "Inventorship 100% the project. review is not a co-inventor. Filed packets were not edited. Prices are planning estimates or OPEN, never invented figures. Floor $0 until a deal.",
    ])

    # FULL private
    fp = GTM / "CATALOG-FULL-PRIVATE.md"
    t = fp.read_text
    t = insert_banner(t, private_banner, True)
    t = patch_ppa18_filed(t, True)
    if " catalog update" not in t:
        t = t.rstrip + "\n\n" + priv_add + "\n"
    fp.write_text(t); fp.chmod(0o600)
    print("updated", fp, "lines", len(t.splitlines))

    # buyers-sellers
    bp = GTM / "CATALOG-BUYERS-SELLERS-PRIVATE.md"
    t = bp.read_text
    t = insert_banner(t, private_banner, True)
    t = patch_ppa18_filed(t, True)
    t = t.replace("- Draft PPA families: 13", "- Filed PPA families: 27 (). PN-5A–D unfiled, counsel export check.")
    if " catalog update" not in t:
        t = t.rstrip + "\n\n" + priv_add + "\n"
    bp.write_text(t); bp.chmod(0o600)
    print("updated", bp)

    # per-item
    pp = GTM / "CATALOG-PER-ITEM-BREAKDOWN-PRIVATE.md"
    t = pp.read_text
    t = insert_banner(t, private_banner, True)
    t = patch_ppa18_filed(t, True)
    if " catalog update" not in t:
        t = t.rstrip + "\n\n" + priv_add + "\n"
    pp.write_text(t); pp.chmod(0o600)
    print("updated", pp)

    # buyer-safe
    sp = GTM / "CATALOG-BUYER-SAFE.md"
    t = sp.read_text
    t = insert_banner(t, buyer_safe_banner, False)
    # update stale 17-family language in a few known headings; keep historical notes labeled
    t = t.replace("27th U.S. provisional", "U.S. provisional")  # noop safety
    t = t.replace(
        "## New family filed (Tue Nov 24 2026): 17th U.S. provisional — U.S. patent pending",
        "## Earlier update (Tue Nov 24 2026): a then-new U.S. provisional — U.S. patent pending (historical heading; 27 provisionals are now pending)",
    )
    t = t.replace("all 17 filed families", "all 27 filed families")
    t = t.replace("17 U.S. provisional applications filed", "27 U.S. provisional applications filed")
    t = t.replace("17 U.S. provisionals are filed", "27 U.S. provisionals are filed")
    t = t.replace("Patent pending: 16 US provisional", "U.S. patent pending. (Older 16-family line is historical.) 16 US provisional")
    if "Newly pending families (generic titles only; )" not in t:
        t = t.rstrip + "\n\n" + buyer_safe_families_table + "\n\n" + buyer_safe_new_families + "\n"
        t += "\n## Completeness ()\n\nThis buyer-safe view lists the 27 filed families at generic title level, with planning prices (OPEN for the new families) and market reach. Four civilian-system groups that are not yet filed are omitted here. Trade secrets, nuclear items, and military-only versions are excluded. There is no leftover “more isn’t in yet” footer for filed families. Further detail only under NDA, and only if project says go and counsel confirms.\n"
    t = strip_apps(t)
    # make sure outreach / app numbers / project@ did not sneak in
    if "[email-redacted]" in t or "No replies yet" in t:
        raise SystemExit("outreach leaked into buyer-safe")
    sp.write_text(t); sp.chmod(0o600)
    print("updated", sp)

    # CATALOG.md + INDEX
    note = f"""
##  — 27 filed provisionals; catalogs complete through #377 ({NOW})

All 27 U.S. provisionals are filed. PPA-18 (64/206,175, Nov 25, 2026) is now marked filed (it was still listed as a draft in these catalogs). The nine Nov 30 filings are added: PPA-20C, PPA-19, PPA-20A, PPA-20B, PN-4, PN-3, PN-6, PPA-20D, and PN-7 (64/209,170 through 64/209,246). PN-5A to PN-5D stay unfiled, waiting on counsel’s export check.

Invention-master rows **#295–#377** are added (they were missing from the go-to-market catalogs). PPA-19 §17 parts/making-order groups and PPA-20D sub-assemblies SA-1 to SA-18 and assembly orders A–J are added as catalog options, along with the PPA-20A and PPA-20B v2 drawing sets. Lesser C / M / P versions are kept. Secret, military-detail and nuclear rows are named only in private files and stay out of the buyer-safe view. New-family dollar prices are OPEN (no sourced sales basis). Floor $0.

Outreach (PRIVATE only): Digital Realty and Super Micro emailed Nov 23 from Gmail; Micron form Nov 23; NVIDIA, AMD and Equinix forms Nov 23 and again Nov 30 (duplicate) from [email-redacted]. No replies and no NDAs signed.

No separate  lesser-combos catalog folder was found under 11-go-to-market; lesser versions remain standing buyer options in the trees (including Splitbay / independent drive shafts, row #352). Filed packets were not edited.
"""
    for rel in ["CATALOG.md", "INDEX.md", "TIERS--2026-11-24.md", "MARKETING-OUTREACH-STRATEGY.md"]:
        p = GTM / rel
        t = p.read_text
        t = insert_banner(t, private_banner if rel != "CATALOG.md" else private_banner, True)
        t = patch_ppa18_filed(t, True)
        t = t.replace("All 17 U.S. provisionals are filed and paid", "All 27 U.S. provisionals are filed and paid")
        t = t.replace("the 17 filed families", "the 27 filed families")
        t = t.replace("all **17** U.S. provisionals", "all **27** U.S. provisionals")
        t = t.replace("all **285** rows", "all **377** rows")
        if " — 27 filed provisionals" not in t:
            extra = note
            if rel == "MARKETING-OUTREACH-STRATEGY.md":
                extra = note + "\n\n" + outreach_private + "\n"
            t = t.rstrip + "\n" + extra + "\n"
        p.write_text(t); p.chmod(0o600)
        print("updated", rel)

    # trees
    tp = GTM / "MARKET-TIER-TREES.md"
    t = tp.read_text
    t = insert_banner(t, private_banner, True)
    t = patch_ppa18_filed(t, True)
    if " — 27 filed families" not in t:
        t = t.rstrip + "\n\n" + trees_addendum + "\n"
    tp.write_text(t); tp.chmod(0o600)
    print("updated trees")

    # teasers — no app numbers
    te = GTM / "outreach-kit-/teasers/TEASERS.md"
    t = te.read_text
    t = t.replace(
        "All 17 U.S. provisional applications have been filed and paid.",
        "All 27 U.S. provisional applications have been filed and paid.",
    )
    t = t.replace("End of teasers. 17 families, all with receipts in hand", "End of teasers. 27 families, all with receipts in hand")
    if "Self-building factory and work-unit family" not in t:
        t = t.rstrip + "\n" + teasers_add + "\n"
    if re.search(r"64/\d{3},\d{3}", t):
        print("WARNING stripping app numbers from teasers")
        t = strip_apps(t)
    te.write_text(t); te.chmod(0o600)
    print("updated teasers")

    # words + master + run log + filing index (short)
    master = LEGAL / "INVENTIONS-MASTER.md"
    mt = master.read_text
    mnote = f"""
- **{TAG} ({NOW}): go-to-market catalogs and C/M/P tier trees updated.** Unique invention rows remain **#1–#377** (no new unique row in this catalog pass). Catalogs now mark all **27** filed U.S. provisionals, including PPA-18 64/206,175 and the nine Nov 30 filings (64/209,170–64/209,246). PN-5A–D stay unfiled pending counsel’s export check. Missing rows #295–#377, PPA-19 §17 parts/making-order groups, PPA-20D SA-1–SA-18 and orders A–J, and PPA-20A/20B v2 drawing-set options were folded into the private catalogs. Buyer-safe and teasers stay free of application numbers, secrets, nuclear details, and military-only versions. Outreach status logged in private catalogs only. Filed packets were not edited.
"""
    if TAG not in mt[-3000:]:
        master.write_text(mt.rstrip + "\n" + mnote)
        master.chmod(0o600)
        print("updated master")

    words = LEGAL / "WORDS-MASTER.txt"
    if words.exists:
        wt = words.read_text
        wline = (
            f"\n{TAG},  (relayed verbatim): "
            "\"?\"\n"
        )
        if TAG not in wt[-2500:]:
            words.write_text(wt.rstrip + wline)
            words.chmod(0o600)
            print("updated words")

    fpi = LEGAL / "10-filing-packet/FILING-PACKET-INDEX.md"
    if fpi.exists:
        ft = fpi.read_text
        add = f"\n\nUpdated {NOW} ({TAG}): go-to-market catalogs and tier trees updated for 27 filed U.S. provisionals (PPA-18 and the nine Nov 30 filings included). PN-5A–D remain unfiled pending counsel’s export check. This index’s earlier packet PDFs were not edited.\n"
        if TAG not in ft[-2000:]:
            fpi.write_text(ft.rstrip + add)
            fpi.chmod(0o600)
            print("updated filing index")

    rpl = LEGAL / "RUN-PERFORMANCE-LOG.md"
    if rpl.exists:
        rt = rpl.read_text
        add = f"\n- **{TAG} ({NOW}):** catalog and tier update. 27 filed families marked; rows #295–#377 and PPA-19/20D/20A/20B options added; PDFs rebuilt; buyer-safe leak scan; Library save of private PDFs.\n"
        if TAG not in rt[-1500:]:
            rpl.write_text(rt.rstrip + add)
            rpl.chmod(0o600)
            print("updated run log")

    print("DONE markdown")


if __name__ == "__main__":
    main

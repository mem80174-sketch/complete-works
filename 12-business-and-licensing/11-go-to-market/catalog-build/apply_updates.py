#!/usr/bin/env python3
"""Apply  per-item planning prices and market reach to all catalogs and logs."""
from __future__ import annotations

import json, re, shutil, sys
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve.parent))
from pricing import (
    price_row, planning_text, reach_text, mid_label, money, CATEGORIES,
)

NOW = " (America/Los_Angeles)"
TAG = ""
GTM = Path("/workspace/legal/11-go-to-market")
LEGAL = Path("/workspace/legal")
BUILD = Path(__file__).resolve.parent

FILED_FAMILIES = [
    ("PPA-1", "64/204,907", "Nov 23, 2026", "Service and care vehicle with a deployable work bay", 1),
    ("PPA-2", "64/204,951", "Nov 23, 2026", "Floating fibre-reinforced ice module and pontoon platforms", 2),
    ("PPA-3", "64/204,976", "Nov 23, 2026", "Lightweight hull structures with US, allied, and world supply-set options", 2),
    ("PPA-4", "64/204,991", "Nov 23, 2026", "Co-located power island and modular compute campus", 3),
    ("PPA-5", "64/205,008", "Nov 23, 2026", "Orbital solar compute blocks and energy-return packs", 4),
    ("PPA-6", "64/205,021", "Nov 23, 2026", "Multi-fab industrial park with modular fab-shell kit", 5),
    ("PPA-FS-A", "64/205,038", "Nov 23, 2026", "Optical hold-until-change memory and value-dependent path system", 7),
    ("PPA-FS-B", "64/205,050", "Nov 23, 2026", "Intake / energy-door front-end system", 8),
    ("PPA-FS-C", "64/205,061", "Nov 23, 2026", "Multi-lane high-capacity path and interconnect system", 11),
    ("PPA-FS-D", "64/205,065", "Nov 23, 2026", "Store, buffer, and recycle / recapture system", 86),
    ("PPA-FS-E", "64/205,075", "Nov 23, 2026", "Function-placed materials, thermal path, and rack-frame system (classes only)", 13),
    ("PPA-FS-F", "64/205,084", "Nov 23, 2026", "Control layer (working name Syldrun)", 40),
    ("PPA-FS-G", "64/205,090", "Nov 23, 2026", "Container, rack, and enclosure system for dense compute", 152),
    ("PPA-14", "64/205,094", "Nov 23, 2026", "GPU / software platform options", 40),
    ("PPA-15", "64/205,101", "Nov 23, 2026", "Malicious-agent containment and security options", 275),
    ("PPA-16", "64/205,358", "Nov 24, 2026", "Integrated super cable, chambers, superunit, and rack links", 265),
    ("PPA-17", "64/206,028", "Nov 24, 2026", "Light-decoded processor core, multi-lane converter body, and energy recovery, plus later Nov 24 additions", 252),
]

CAUSE = (
    "Why earlier figures looked the same: the catalog generator used a single function, "
    "`estimate_for(C/M/P)`, that copied one of three template strings onto almost every row. "
    "Commercial rows all got a non-exclusive 0.5–5% band with the same “2% / 5% of $10 million = "
    "$200,000 / $500,000” illustration; Private rows all got a 3–8% exclusive-core band with "
    "“5% / 8% of $10 million = $500,000 / $800,000”; Military rows all got a 3–7% aerospace/defense "
    "band with “4% / 7% of $10 million = $400,000 / $700,000.” The $10 million sales base was a "
    "copied default, not each item’s own market. That is now replaced."
)


def load_priced:
    items = json.loads(Path("/tmp/catalog-items-extracted.json").read_text)
    per = {p["n"]: p for p in json.loads(Path("/tmp/per-item-rows.json").read_text)}
    rows = []
    for it in items:
        n = it["n"]
        p = per[n]
        cmp = p["cmp"] if p["cmp"] in ("C", "M", "P") else ""
        r = price_row(n, it["title"], cmp, p["ownership"], p["filed"], p["score"], p["partner"])
        r["title_full"] = it["title"]
        rows.append(r)
    return rows


def short_title(t, n=72):
    t = re.sub(r"\s+\*\*.*$", "", t)
    t = re.sub(r"\s+", " ", t).strip
    return t if len(t) <= n else t[: n - 1] + "…"


def write_json(rows):
    out = BUILD / "PRICED-ROWS-.json"
    slim = []
    for r in rows:
        slim.append({
            "n": r["n"], "title": r["title_full"], "cmp": r["cmp"],
            "category": r["category"], "role": r["role"],
            "reach": r["reach"], "export": r["export"],
            "buyers_out": r["buyers_out"], "suppliers_out": r["suppliers_out"],
            "pct_w": r["pct_w"], "pct_m": r["pct_m"], "pct_b": r["pct_b"],
            "sales_w": r["sales_w"], "sales_m": r["sales_m"], "sales_b": r["sales_b"],
            "roy_w": r["roy_w"], "roy_m": r["roy_m"], "roy_b": r["roy_b"],
            "mid": mid_label(r), "open_reason": r["open_reason"],
            "unit": r["unit"], "filed": r["filed"], "ownership": r["ownership"],
        })
    out.write_text(json.dumps(slim, indent=2, default=str))
    out.chmod(0o600)
    return out


def intro_block(private: bool) -> str:
    who = "PRIVATE / CONFIDENTIAL — project and counsel (counsel) only." if private else "Buyer-safe view. No application numbers. No secrets or nuclear details."
    return f"""
> ** catalog pricing and completeness update ({NOW}):** {who}
> All 17 U.S. provisionals are filed (PPA-1 through PPA-17). Private catalogs are complete through invention-master row **#285**. These dollar figures are **planning estimates, not quotes**. Floor is **$0** until a real deal. A cited total addressable market is **OPEN** unless a source is named. Inventorship 100% the project.

{CAUSE}

**How the new figures are built.** Each item is assigned its own market category (vehicle, marine, campus, space, fab, optical core, interconnect, cooling, racks, storage, power conversion, control software, security, sensors, materials, manufacturing methods, or wireless). The royalty band comes from that field and from the item’s C / M / P tier, using already-cited sources ({'LES 2021; PatentAuditor 5 Mar 2026'}). Worst / mid / best dollar illustrations use a category-scaled licensee-sales assumption (and a smaller base when the row is only a T7 add-on or an option in a pack), not a copied $10 million default. A public comparable unit-price range is given when one exists; otherwise the unit price is OPEN with a reason. **Market reach** is one of: US-only / restricted; US + allied export; or global — plus where buyers and suppliers sit outside the US, and EAR / ITAR flags for military versions. Sealed and nuclear items are named only, US-only / restricted, and are not priced for sale.
""".strip


def compact_table(rows, include_filed=True, buyer_safe=False):
    lines = []
    if buyer_safe:
        hdr = "| Item | C/M/P | Planning price mid (ESTIMATE) | Worst / best | Market reach |"
        split = "|---|---|---|---|---|"
    else:
        hdr = "| Row | Item | C/M/P | Planning mid (ESTIMATE) | Worst / best | Market reach | Buyers / suppliers outside the US |"
        split = "|---|---|---|---|---|---|---|"
    lines += [hdr, split]
    for r in rows:
        mid = mid_label(r)
        if r["open_reason"]:
            wb = "OPEN"
        else:
            wb = f"{money(r['roy_w'])} / {money(r['roy_b'])}"
        title = short_title(r["title_full"], 60)
        if buyer_safe:
            lines.append(f"| {title} | {r['cmp']} | {mid} | {wb} | {r['reach']} |")
        else:
            geo = "n/a" if r["reach"] in ("n/a", "US-only / restricted") else "See the row card"
            if r["reach"] == "US-only / restricted":
                geo = "None — US-only / restricted"
            elif r["reach"] == "n/a":
                geo = "n/a"
            else:
                geo = short_title(r["buyers_out"], 80)
            lines.append(
                f"| #{r['n']} | {title} | {r['cmp']} | {mid} | {wb} | {r['reach']} | {geo} |"
            )
    return "\n".join(lines)


def detail_card(r, private=True):
    title = short_title(r["title_full"], 160)
    lines = [
        f"### #{r['n']} — {title}",
        f"- **C/M/P:** {r['cmp']}    **Category:** {r['category']}    **Role:** {r['role']}",
        f"- **Ownership:** {r['ownership']}",
    ]
    if private:
        lines.append(f"- **Filing status:** {r['filed']}")
        if r["score"] not in (None, "", "OPEN", "—"):
            lines.append(f"- **Profit score (existing):** {r['score']}    **Partner (existing):** {r['partner']}")
    lines.append(f"- **Planning price (ESTIMATE, not a quote):** {planning_text(r)}")
    lines.append(f"- **Market reach:** {reach_text(r)}")
    return "\n".join(lines) + "\n"


def build_per_item(rows):
    open_n = sum(1 for r in rows if r["open_reason"])
    priced = 285 - open_n
    body = []
    body.append("# Per-item breakdown — every row #1–#285 — PRIVATE")
    body.append("")
    body.append(f"> **STATUS (): PPA-17 FILED** — 64/206,028, receipt 11/24/2026 7:51:45 PM ET (), docket JX-PPA-017, confirmation #3662, Patent Center #85187471. Watch for a size-fee notice ($90, code 3085).")
    body.append("")
    body.append(intro_block(private=True))
    body.append("")
    body.append(f"**Counts ():** 285 rows (complete, no placeholder footer). Planning prices assigned on a per-item category basis: **{priced}**. OPEN with a reason (not a copied default): **{open_n}** (sealed / nuclear named-only, or not-a-product name and governance rows). C / M / P tiers are kept.")
    body.append("")
    body.append("## Compact planning sheet")
    body.append("")
    body.append("Mid is the planning mid royalty in dollars per year **if** the mid sales assumption happens. It is not cash today and not a quote. Peers in the same category, role, and tier can share a band; they no longer share a copied $10 million default.")
    body.append("")
    body.append(compact_table(rows, include_filed=True, buyer_safe=False))
    body.append("")
    body.append("## Per-item cards")
    body.append("")
    for r in rows:
        body.append(detail_card(r, private=True))
        body.append("")
    body.append("Inventorship 100% the project. review is not a co-inventor. Nothing in this file is a quote, an offer, or a forecast.")
    body.append("")
    return "\n".join(body)


def patch_full_private(rows, text: str) -> str:
    by = {r["n"]: r for r in rows}
    # banners / stale headings
    text = text.replace(
        "## The 13 draft provisional families (historical heading: all 16 are now filed; PPA-17 is ready to file)",
        "## The 17 filed provisional families (PPA-1 through PPA-17; all filed)",
    )
    text = text.replace(
        "## All invention-master rows (246 here originally; rows #247–#267 and the Nov 24 items added below, )",
        "## All invention-master rows (#1–#285, complete as of )",
    )
    text = re.sub(
        r"## PPA-17 packet \(/, \) — READY TO FILE / FILING TODAY \(application number OPEN until the receipt\)",
        "## PPA-17 packet — FILED Nov 24, 2026, 64/206,028 (historical 'ready to file' heading replaced )",
        text,
    )
    text = text.replace("all 13 draft families", "all 17 filed families")
    # NOT-YET section
    old_h = "### Rows not yet in a provisional draft (NOT-YET-FILED) — private listing only"
    new_h = (
        "### Rows whose exact filed-family coverage is OPEN (counsel to confirm)\n\n"
        "These rows were not assigned to a November 22 draft family. All 17 provisionals are now filed "
        "(PPA-1 through PPA-17). Some of these may be disclosed in later packets (especially PPA-16 and PPA-17). "
        "Exact claim coverage is **OPEN** until counsel checks the filed text. They are listed so this private "
        "catalog is **complete through #285**. There is no leftover “more isn’t in yet” footer. "
        "Sealed and nuclear items stay named-only and US-only / restricted."
    )
    text = text.replace(old_h, new_h)
    text = text.replace(
        "These stay in this private book so project and counsel can see the whole estate. They are **not** copied into the buyer-safe view except as a generic 'additional capabilities available after filing' line, with no mechanism details.",
        "They stay in this private book so project and counsel can see the whole estate. Mechanism details of OPEN-coverage rows are **not** copied into the buyer-safe view. Trade secrets and nuclear remain excluded there.",
    )
    # stale term language
    text = text.replace(
        "Nothing in this estate has been filed yet, so no 20-year clock has started.",
        "Seventeen U.S. provisionals are filed. A provisional does not start the 20-year term; that clock starts from a later U.S. nonprovisional filing date (35 U.S.C. § 154(a)(3)).",
    )

    def repl_item(m):
        n = int(m.group(1))
        block = m.group(0)
        r = by.get(n)
        if not r:
            return block
        price = planning_text(r)
        reach = reach_text(r)
        if re.search(r"^- \*\*Estimate range:\*\* ", block, re.M):
            block = re.sub(
                r"^- \*\*Estimate range:\*\* .*$",
                f"- **Estimate range:** {price}\n- **Planning price (ESTIMATE, not a quote):** {price}\n- **Market reach:** {reach}",
                block,
                count=1,
                flags=re.M,
            )
        elif re.search(r"^- \*\*Price / profit:\*\* ", block, re.M):
            block = re.sub(
                r"^- \*\*Price / profit:\*\* .*$",
                f"- **Price / profit:** {price}\n- **Planning price (ESTIMATE, not a quote):** {price}\n- **Market reach:** {reach}",
                block,
                count=1,
                flags=re.M,
            )
        elif re.search(r"^- \*\*Deal:\*\* ", block, re.M):
            block = re.sub(
                r"^- \*\*Deal:\*\* .*$",
                lambda mm: mm.group(0) + f"\n- **Planning price (ESTIMATE, not a quote):** {price}\n- **Market reach:** {reach}",
                block,
                count=1,
                flags=re.M,
            )
        else:
            # append before next heading — we are inside the block already
            block = block.rstrip + f"\n- **Planning price (ESTIMATE, not a quote):** {price}\n- **Market reach:** {reach}\n"
        # soften leftover "still unfiled" in these item bodies
        block = block.replace("Lower near-term profit because it is still unfiled.", "Exact filed-family coverage is OPEN until counsel checks the filed text.")
        block = block.replace("Do not show mechanism detail to buyers until filed or counsel agrees.", "Do not show mechanism detail to buyers until counsel agrees that filed coverage is clear, or a later filing is made.")
        return block

    # Replace each numbered item block up to the next ###
    text = re.sub(
        r"^### #(\d+) — [\s\S]*?(?=^### |\Z)",
        repl_item,
        text,
        flags=re.M,
    )
    # prepend intro after the first title line / status
    stamp = "\n\n" + intro_block(private=True) + "\n"
    if " catalog pricing" not in text:
        # insert after first status blockquote if present, else after title
        if re.search(r"^> \*\*STATUS", text, re.M):
            # after the first blockquote group
            text = re.sub(
                r"(> \*\*STATUS[\s\S]*?\n)(\n+)",
                r"\1\n" + intro_block(private=True) + "\n\n",
                text,
                count=1,
            )
        else:
            text = text.replace("\n", stamp, 1)
    return text


def family_price_md(rows, fam_row_n, generic=False):
    by = {r["n"]: r for r in rows}
    r = by[fam_row_n]
    text = planning_text(r, short=generic)
    reach = reach_text(r)
    if generic:
        # strip anything that might look too mechanism-heavy already in planning_text - it's category level, OK
        pass
    return text, reach, r


def patch_buyers(rows, text: str) -> str:
    text = text.replace(
        "- Draft PPA families: 13 (all unfiled)\n- Key unfiled families (generic pointers only): 5",
        "- Filed PPA families: 17 (PPA-1 through PPA-17, all filed)\n- Later-filed add-on groups (generic pointers; exact coverage OPEN until counsel checks PPA-16 / PPA-17): 5",
    )
    text = text.replace(
        "for each of the 13 draft provisional families and for key unfiled families",
        "for each of the 17 filed provisional families and for five later add-on groups (generic pointers)",
    )
    # per-family status + price
    fmap = {name: (app, date, title, n) for name, app, date, title, n in FILED_FAMILIES}
    for name, app, date, title, n in FILED_FAMILIES:
        # only patch families that already have a section
        text = re.sub(
            rf"(## {re.escape(name)}:[^\n]*\n\n- \*\*Filing status:\*\* )DRAFT-PPA \(unfiled\)([^\n]*)",
            rf"\1FILED {date}: {name} {app} (private catalog may show numbers; buyer-safe and teasers must not)\2",
            text,
        )
    # inject planning price + reach after royalty lines of each known family section
    by = {r["n"]: r for r in rows}

    def inject_after_royalty(name, n):
        nonlocal text
        r = by[n]
        price = planning_text(r)
        reach = reach_text(r)
        block_pat = rf"(## {re.escape(name)}:[\s\S]*?- \*\*Royalty basis and range \(ESTIMATE, not a quote\):\*\* )(.*)"

        def sub(m):
            return (
                m.group(1)
                + price
                + f"\n- **Planning price (ESTIMATE, not a quote):** {price}"
                + f"\n- **Market reach:** {reach}"
            )

        text, c = re.subn(block_pat, sub, text, count=1)
        return c

    for name, app, date, title, n in FILED_FAMILIES:
        inject_after_royalty(name, n)

    # UNF section
    text = text.replace(
        "## Key unfiled families (generic pointers only)",
        "## Later add-on groups (generic pointers) — not a “more isn’t in yet” remainder",
    )
    text = text.replace(
        "These are private, generic labels for additional capability groups that are not yet in a provisional draft. They are listed so project can see later customer overlap. **No mechanism details. Not for any buyer-facing use. Do not contact the companies named here about these items.** Trade secrets and nuclear remain excluded.",
        "These five groups were first listed when they were not in a November 22 draft family. All 17 provisionals are now filed. Several of these capabilities may be covered in PPA-16 or PPA-17 (interconnect and joints, optical-medium options, wireless / space-reach, magnetics, converter / front-end). **Exact claim coverage is OPEN until counsel checks the filed text.** Generic labels only. No mechanism details. Not for buyer-facing use until counsel agrees. Do not contact the companies named here about OPEN-coverage items. Trade secrets and nuclear remain excluded. This catalog is complete through row #285; there is no leftover “more isn’t in yet” footer.",
    )
    text = text.replace("NOT-YET-FILED — private pointer only; no mechanism in this catalog", "OPEN coverage — counsel to confirm against filed PPA-16 and PPA-17 text; generic pointer only; no mechanism in this catalog")
    text = text.replace("No rate until filed and a deal exists. Floor $0. After filing, ", "Floor $0 until a deal. If counsel confirms filed coverage, ")
    text = text.replace("after a provisional is on file and counsel agrees", "after counsel agrees")
    text = text.replace("Approach only after filing and counsel.", "Approach only after counsel agrees.")
    text = text.replace("Do not approach now.", "Do not approach until counsel agrees coverage is clear.")
    text = re.sub(
        r"## PPA-17 packet \(/, \) — READY TO FILE / FILING TODAY \(application number OPEN until the receipt\)",
        "## PPA-17 packet — FILED Nov 24, 2026, 64/206,028 (historical 'ready to file' heading replaced )",
        text,
    )
    if " catalog pricing" not in text:
        text = re.sub(
            r"(> \*\*STATUS[\s\S]*?\n)(\n+)",
            r"\1\n" + intro_block(private=True) + "\n\n",
            text,
            count=1,
        )
    return text


def patch_buyer_safe(rows, text: str) -> str:
    # Do NOT add application numbers. Strip any we might accidentally leave in new text.
    by = {r["n"]: r for r in rows}
    # unique estimate replacements for top picks and bundles: replace repeated $10M templates
    # We'll rebuild the top-picks and a new family price/reach table, and fix footers.

    # Fix heading "all still unfiled"
    text = text.replace(
        "## Draft provisional families (generic titles; all still unfiled)",
        "## Filed provisional families (generic titles; U.S. patent pending — no application numbers on this page)",
    )
    text = text.replace("all 13 draft families", "all 17 filed families")

    # Footer placeholders
    text = text.replace(
        "## Additional capabilities available after filing\n\nFurther combinations and supporting capabilities exist in the private estate and may be offered **after** they are filed, or earlier only if counsel agrees. **No mechanism details are listed in this buyer-safe view.**",
        "## Completeness ()\n\nThis buyer-safe view lists the filed families and bundles only, with planning prices and market reach. The private catalogs are **complete through invention-master row #285**. There is no leftover “more isn’t in yet” footer. Items whose exact filed-family coverage is still OPEN, and all trade-secret or nuclear items, stay out of this view (named in private files only, and never described here). Further detail only under NDA, and only if project says go and counsel (counsel) confirms.",
    )
    text = text.replace(
        "- Mechanism details of items that are not yet in a provisional draft.",
        "- Mechanism details of items whose exact filed-family coverage is still OPEN, and of anything not in a filed family.",
    )
    text = text.replace(
        "Patent pending: 16 US provisional applications filed (15 on Nov 23 2026; one on an integrated cable, chamber and rack-board computing unit on Nov 24 2026). Deal modes: non-exclusive license, paid evaluation, joint development. US companies only. Manufacturing know-how package available under NDA. Mechanism details only under NDA after counsel review.",
        "U.S. patent pending: 17 U.S. provisional applications filed (15 on Nov 23 2026; two on Nov 24 2026). Deal modes: non-exclusive license, paid evaluation, joint development. First outreach is US companies; many commercial items can later have buyers and suppliers outside the US (see market reach on each family). Military versions are US + allied or US-only, with an EAR/ITAR counsel flag. Manufacturing know-how package available under NDA. Mechanism details only under NDA after counsel review. Application numbers are not listed on this page.",
    )

    # Replace remaining identical estimate sentences by walking family list at the end
    table_lines = [
        "",
        "## Planning price and market reach, by filed family ()",
        "",
        "ESTIMATE only, not a quote. Mid is a planning mid royalty if the mid sales assumption for that family’s category happens. Floor $0 until a deal. Application numbers are not listed on this page. Status of every family: **U.S. patent pending.**",
        "",
        "| Family (generic title) | C/M/P | Planning mid | Worst / best | Market reach | Buyers / suppliers outside the US |",
        "|---|---|---|---|---|---|",
    ]
    seen_n = set
    for name, app, date, title, n in FILED_FAMILIES:
        r = by[n]
        mid = mid_label(r)
        wb = "OPEN" if r["open_reason"] else f"{money(r['roy_w'])} / {money(r['roy_b'])}"
        geo = "None — restricted" if r["reach"] in ("US-only / restricted", "n/a") else short_title(r["buyers_out"], 90)
        # buyer-safe must not include app numbers
        table_lines.append(
            f"| {name}: {title} | {r['cmp']} | {mid} | {wb} | {r['reach']} | {geo} |"
        )
        seen_n.add(n)
    table_lines.append("")
    table_lines.append("First outreach can still start with US companies. “Global” means commercial buyers and suppliers exist outside the US; it is not a permission to export controlled versions. Military, space, security, and know-how items are US + allied or US-only, with an EAR/ITAR counsel flag.")
    table_lines.append("")

    if "## Planning price and market reach, by filed family ()" not in text:
        # insert before Additional/Completeness or at end before exclusions
        if "## Completeness ()" in text:
            text = text.replace("## Completeness ()", "\n".join(table_lines) + "\n## Completeness ()")
        elif "## What this view excludes" in text:
            text = text.replace("## What this view excludes", "\n".join(table_lines) + "\n## What this view excludes")
        else:
            text = text.rstrip + "\n" + "\n".join(table_lines) + "\n"

    # Replace leftover identical ESTIMATE templates in this file with a pointer,
    # but only the exact old templates — family-specific text is better.
    # Map leading numbered top-pick lines if they still use $10M.
    def uniq_est(n):
        return planning_text(by[n], short=True)

    # Common bundles in buyer-safe top picks - replace lines that still have $10M illustration
    # We'll do a general: if a line mentions a known family and the old template, rewrite.
    replacements = [
        ("Vehicle fleet bundle", 1),
        ("Marine platform bundle", 2),
        ("Control add-on for existing government hardware", 40),
        ("Control add-on (any hardware)", 40),
        ("Core Path Suite", 7),
        ("Campus Architecture", 3),
        ("Dense Pack and Rack", 152),
        ("HoldGate / Path Core", 9),
        ("Supply-chain trio", 20),
        ("Rack and site starter", 152),
        ("Space offload", 4),
        ("Full Portfolio Look", 40),
        ("A la carte add-on menu", 13),
    ]
    for label, n in replacements:
        est = uniq_est(n)
        # replace estimate sentences on bullet lines containing the label and the old $10M illustration
        text = re.sub(
            rf"({re.escape(label)}[^\n]*— )ESTIMATE:[^\n]*\$10M[^\n]*",
            rf"\1{est} Market reach: {by[n]['reach']}.",
            text,
        )
        text = re.sub(
            rf"(- \*\*Estimate:\*\* )ESTIMATE:[^\n]*\$10M[^\n]*",
            rf"\1{est}",
            text,
        )

    # Generic leftover $10M templates still in the file
    text = re.sub(
        r"Illustration only: 2% of \$10M = \$200,000/yr before costs; 5% = \$500,000\.",
        "See the per-family planning mid in the  table (no copied $10M default).",
        text,
    )
    text = re.sub(
        r"Illustration only: 5% of \$10M = \$500,000/yr before costs; 8% = \$800,000\.",
        "See the per-family planning mid in the  table (no copied $10M default).",
        text,
    )
    text = re.sub(
        r"Illustration only: 4% of \$10M = \$400,000/yr before costs; 7% = \$700,000\.",
        "See the per-family planning mid in the  table (no copied $10M default).",
        text,
    )

    if " catalog pricing" not in text:
        text = re.sub(
            r"(# Buyer-safe catalog[^\n]*\n)",
            r"\1\n" + intro_block(private=False) + "\n",
            text,
            count=1,
        )
    # belt-and-suspenders: strip app numbers if any slipped in from intro_block? intro_block buyer-safe has no numbers.
    # But FILED banners already in the file have numbers from earlier private status stamps.
    # Buyer-safe currently may have a STATUS banner with 64/206,028 from the PPA-17 filed update.
    # The task says: "The buyer-safe catalog and teasers get no secrets or nuclear content and no application numbers"
    # I must REMOVE application numbers from buyer-safe even if a prior agent added a status banner.
    text = re.sub(r"64/\d{3},\d{3}", "U.S. patent pending", text)
    text = re.sub(r"confirmation #\d+", "confirmation on file (number not listed on this page)", text)
    text = re.sub(r"Patent Center #\d+", "Patent Center receipt on file (number not listed on this page)", text)
    text = re.sub(r"docket JX-PPA-\d+", "docket on file (not listed on this page)", text)
    # receipt timestamps with application context - the long STATUS line
    # Keep filed-date language without numbers
    return text


def patch_catalog_md(rows, text: str) -> str:
    text = re.sub(
        r"## PPA-17 packet \(/, \) — READY TO FILE / FILING TODAY \(application number OPEN until the receipt\)",
        "## PPA-17 packet — FILED Nov 24, 2026, 64/206,028 (historical 'ready to file' heading replaced )",
        text,
    )
    text = text.replace(
        "Offer only after the receipt is in hand, and under NDA.",
        "Offer under NDA after counsel review; receipt is in hand.",
    )
    text = text.replace(
        "- **Fee when filed:** $65 micro (code 3005). Deadline if filed today: about Nov 24, 2027.",
        "- **Fee paid:** $65 micro (code 3005). Watch for a size-fee notice ($90, code 3085). Nonprovisional / PCT deadline about Nov 24, 2027.",
    )
    add = f"""

##  — per-item planning prices and market reach ({NOW})

{CAUSE}

Private catalogs (`CATALOG-FULL-PRIVATE.md`, `CATALOG-PER-ITEM-BREAKDOWN-PRIVATE.md`, `CATALOG-BUYERS-SELLERS-PRIVATE.md`) now have a planning price and a market-reach field for every row **#1–#285**. The buyer-safe catalog has the same for each of the 17 filed families, with **U.S. patent pending** only (no application numbers). Figures are planning estimates, not quotes. Floor $0. Where there is no basis (sealed / nuclear named-only, or not-a-product rows), the price is **OPEN** with a reason — never a copied default.

Market reach is US-only / restricted, US + allied export, or global, plus where buyers and suppliers sit outside the US, with EAR/ITAR flags on military versions. There is no leftover “more isn’t in yet” footer; the catalogs are complete through #285. Some older rows still have **OPEN filed-text coverage** pending a counsel check of PPA-16 / PPA-17.

See `CATALOG-PER-ITEM-BREAKDOWN-PRIVATE.md` for the full 285-row sheet.
"""
    if " — per-item planning prices" not in text:
        text = text.rstrip + add + "\n"
    return text


def patch_index(text: str) -> str:
    text = text.replace(
        "`CATALOG-FULL-PRIVATE.md` | **PRIVATE / CONFIDENTIAL / NOT FOR DISTRIBUTION.** The single full catalog for project and counsel (counsel) only: all 246 rows, profit scores, C/M/P and build-source trees, deal tiers, bundles, filing-status tags. Unfiled items are listed here. Mode 600. Also `CATALOG-FULL-PRIVATE.pdf` and `catalog-full-private-mobile/`.",
        "`CATALOG-FULL-PRIVATE.md` | **PRIVATE / CONFIDENTIAL / NOT FOR DISTRIBUTION.** The single full catalog for project and counsel (counsel) only: all **285** rows, each with its own planning price (worst/mid/best) and market reach (US-only / US + allied / global, plus overseas buyers and suppliers), profit scores, C/M/P, deal tiers, bundles, filing-status tags. Complete through #285; no “more isn’t in yet” footer. Mode 600. Also `CATALOG-FULL-PRIVATE.pdf` and `catalog-full-private-mobile/`. Updated .",
    )
    text = text.replace(
        "`CATALOG-BUYER-SAFE.md` | Separate buyer-safe view: draft-PPA families and PUBLIC context only. Unfiled items are a generic \"additional capabilities available after filing\" line with no mechanism details. Trade secrets and nuclear excluded. Still not for distribution until counsel confirms and project says go. Also `CATALOG-BUYER-SAFE.pdf` and `catalog-buyer-safe-mobile/`.",
        "`CATALOG-BUYER-SAFE.md` | Separate buyer-safe view: the 17 filed families (generic titles), bundles, planning prices, and market reach. Says **U.S. patent pending** only — no application numbers. No secrets or nuclear content. No “more isn’t in yet” footer. Still not for distribution until counsel confirms and project says go. Also `CATALOG-BUYER-SAFE.pdf` and `catalog-buyer-safe-mobile/`. Updated .",
    )
    text = text.replace(
        "`CATALOG-BUYERS-SELLERS-PRIVATE.md` | **PRIVATE / CONFIDENTIAL / NOT FOR DISTRIBUTION.** project and counsel (counsel) only. Buyers-sellers catalog for the 13 draft PPA families plus 5 key unfiled families (generic pointers only): potential public customers and licensees, end products, US / allied / overseas suppliers, C/M/P, sourced royalty estimates, and reach / longevity, plus a sourced plain section on how royalties work. Nothing is patented or filed. Do not contact anyone. Mode 600. Also `CATALOG-BUYERS-SELLERS-PRIVATE.pdf` (38 pages) and `catalog-buyers-sellers-private-mobile/` (38 PNGs, 2160×3840). Added .",
        "`CATALOG-BUYERS-SELLERS-PRIVATE.md` | **PRIVATE / CONFIDENTIAL / NOT FOR DISTRIBUTION.** project and counsel (counsel) only. Buyers-sellers catalog for all 17 filed PPA families plus 5 later add-on groups (generic pointers; exact PPA-16/17 coverage OPEN until counsel checks): potential public customers and licensees, end products, US / allied / overseas suppliers, C/M/P, per-family planning prices, and market reach. Do not contact anyone. Mode 600. Also `CATALOG-BUYERS-SELLERS-PRIVATE.pdf` and `catalog-buyers-sellers-private-mobile/`. Added ; updated .",
    )
    text = text.replace(
        "- Filing packet (all 15 U.S. provisionals filed and paid, receipts in hand as of Monday, Nov 23, 2026): `/workspace/legal/10-filing-packet/` (PPA-1 through PPA-6, PPA-FS-A through G, PPA-14, and PPA-15). Do not put application numbers on teasers or outreach drafts.",
        "- Filing packet (all **17** U.S. provisionals filed and paid; receipts in hand, including PPA-16 and PPA-17 on Nov 24, 2026): `/workspace/legal/10-filing-packet/` and `/workspace/legal/ppa-16-packet-2026-11-24/`, `/workspace/legal/ppa-17-packet-2026-11-24/`. Do not put application numbers on teasers, outreach drafts, or the buyer-safe catalog.",
    )
    # next-steps stale "when required to file" is historical; leave mostly, but fix the PPA-17 OPEN line if present
    text = re.sub(
        r"\| PPA-17 PACKET[^\n]+",
        "| PPA-17 PACKET | FILED Nov 24, 2026, 64/206,028 (receipt 7:51:45 PM ET / ; confirmation #3662; Patent Center #85187471; docket JX-PPA-017). 56 pp + 61 sheets = 117; 175 claims; $65 micro paid; watch for a $90 size-fee notice. Deadline about Nov 24, 2027. Catalogs updated  with per-item prices and market reach. |",
        text,
    )
    text = text.replace(
        "3. **The 15 U.S. provisionals are filed and paid; receipts are in hand as of Monday, Nov 23, 2026.** Teasers and outreach drafts may say “U.S. provisional patent application pending.” Do not list application numbers on those pages. Still nothing is sent until project says go and counsel confirms. Teasers only until a signed NDA.",
        "3. **All 17 U.S. provisionals are filed and paid** (15 on Nov 23, 2026; PPA-16 and PPA-17 on Nov 24, 2026). Teasers, outreach drafts, and the buyer-safe catalog may say “U.S. patent pending” or “U.S. provisional patent application pending.” Do not list application numbers on those pages. Still nothing is sent until project says go and counsel confirms. Teasers only until a signed NDA.",
    )
    add = f"""

##  update ({NOW})

Catalogs and logs were updated so every item has its own planning price (worst / mid / best) and a market-reach field (US-only, US + allied export, or global, plus overseas buyers and suppliers, with EAR/ITAR flags). The copied $10 million default is gone. Private catalogs are complete through row #285; placeholder “more isn’t in yet” footers are removed. Buyer-safe and teasers still carry no application numbers, secrets, or nuclear details. See `CATALOG-PER-ITEM-BREAKDOWN-PRIVATE.md` and `catalog-build-/PRICED-ROWS-.json`.
"""
    if "##  update" not in text:
        text = text.rstrip + add + "\n"
    return text


def append_if_missing(path: Path, heading: str, body: str):
    t = path.read_text
    if heading in t:
        return False
    path.write_text(t.rstrip + "\n\n" + body.rstrip + "\n")
    path.chmod(0o600)
    return True


def main:
    rows = load_priced
    jpath = write_json(rows)
    print("priced", len(rows), "json", jpath)

    # Per-item full rebuild
    per = GTM / "CATALOG-PER-ITEM-BREAKDOWN-PRIVATE.md"
    per.write_text(build_per_item(rows))
    per.chmod(0o600)
    print("wrote", per, "lines", len(per.read_text.splitlines))

    # Full private
    fp = GTM / "CATALOG-FULL-PRIVATE.md"
    fp.write_text(patch_full_private(rows, fp.read_text))
    fp.chmod(0o600)
    print("wrote", fp)

    # Buyers
    bp = GTM / "CATALOG-BUYERS-SELLERS-PRIVATE.md"
    bp.write_text(patch_buyers(rows, bp.read_text))
    bp.chmod(0o600)
    print("wrote", bp)

    # Buyer-safe
    sp = GTM / "CATALOG-BUYER-SAFE.md"
    sp.write_text(patch_buyer_safe(rows, sp.read_text))
    sp.chmod(0o600)
    print("wrote", sp)

    # CATALOG.md
    cp = GTM / "CATALOG.md"
    cp.write_text(patch_catalog_md(rows, cp.read_text))
    cp.chmod(0o600)
    print("wrote", cp)

    # INDEX
    ip = GTM / "INDEX.md"
    ip.write_text(patch_index(ip.read_text))
    ip.chmod(0o600)
    print("wrote", ip)

    # Tiers / trees / marketing / ranking — append a short update, don't rewrite trees
    note = f"""##  — per-item prices and market reach ({NOW})

{CAUSE}

C / M / P tiers are unchanged. Each of the 285 invention-master rows now has its own planning price (worst / mid / best) and a market-reach field in the catalogs, especially `CATALOG-PER-ITEM-BREAKDOWN-PRIVATE.md`. Placeholder “more isn’t in yet” footers are removed; the catalogs are complete through #285. These figures are planning estimates, not quotes. Floor $0. Sealed and nuclear items stay named-only and US-only / restricted.
"""
    for rel in [
        "TIERS--2026-11-24.md",
        "MARKET-TIER-TREES.md",
        "MARKETING-OUTREACH-STRATEGY.md",
        "ranking-/RANKING-NOV23-24-VS-ALL-.md",
        "ranking-/WHAT-CHANGED-.md",
    ]:
        p = GTM / rel
        if p.exists:
            ok = append_if_missing(p, "##  — per-item prices", note)
            print("append", rel, ok)

    # Teasers: lift leftover HOLD wording; do not add app numbers
    teaser = GTM / "outreach-kit-/teasers/TEASERS.md"
    if teaser.exists:
        t = teaser.read_text
        t = t.replace(
            "Updated:  (): PPA-16 teaser added (filed Nov 24, 2026; receipt in hand). PPA-17 teaser added on **HOLD** — being filed today; use it only after the receipt is in hand.",
            "Updated:  (): PPA-16 teaser added (filed Nov 24, 2026; receipt in hand). PPA-17 teaser was then on HOLD pending the receipt.\nUpdated: : PPA-17 receipt in hand; HOLD lifted. Updated : all 17 families are filed; teasers stay generic, with **U.S. patent pending** / **U.S. provisional patent application pending** only, and no application numbers.",
        )
        t = t.replace(
            "All 15 U.S. provisional applications have been filed and paid. Receipts are in hand as of Monday, Nov 23, 2026. The teasers may say **U.S. provisional patent application pending**. Do not list application numbers on these pages.",
            "All 17 U.S. provisional applications have been filed and paid. Receipts are in hand (15 on Nov 23, 2026; PPA-16 and PPA-17 on Nov 24, 2026). The teasers may say **U.S. patent pending** or **U.S. provisional patent application pending**. Do not list application numbers on these pages.",
        )
        # strip any app numbers if present
        if re.search(r"64/\d{3},\d{3}", t):
            print("WARNING: teaser contained app numbers; stripping")
            t = re.sub(r"64/\d{3},\d{3}", "U.S. patent pending", t)
        teaser.write_text(t)
        teaser.chmod(0o600)
        print("updated teasers")

    # Inventions master changelog
    master = LEGAL / "INVENTIONS-MASTER.md"
    mnote = f"""
- ** ({NOW}): catalogs and logs updated — per-item planning prices and market reach.** Unique rows remain **#1–#285**, no new invention row. Cause of the earlier identical figures: the catalog generator copied one of three C/M/P template strings, each using the same $10 million sales illustration, onto almost every row. That default is removed. Every row now has a planning price (worst/mid/best) derived from its own market category and a Market reach field (US-only / restricted, US + allied export, or global, plus overseas buyers and suppliers, with EAR/ITAR flags). Where there is no basis, the price is OPEN with a reason (sealed / nuclear named-only, or not-a-product rows). Placeholder “more isn’t in yet” footers are removed; private catalogs are complete through #285. Some older rows still have OPEN filed-text coverage pending a counsel check. Buyer-safe catalogs and teasers stay free of secrets, nuclear details, and application numbers. Files: 11-go-to-market/CATALOG-*.md and PDFs; catalog-build-/PRICED-ROWS-.json.
"""
    mt = master.read_text
    if "" not in mt[-4000:]:
        # append near the end
        master.write_text(mt.rstrip + "\n" + mnote)
        master.chmod(0o600)
        print("updated inventions master")
    else:
        print("master already has ")

    # Words master — verbatim user request
    words = LEGAL / "WORDS-MASTER.txt"
    wline = (
        f"\n{TAG},  (relayed verbatim): "
        "\".\"\n"
    )
    wt = words.read_text
    if "" not in wt[-2000:]:
        words.write_text(wt.rstrip + wline)
        words.chmod(0o600)
        print("updated words master")

    # Filing packet index
    fpi = LEGAL / "10-filing-packet/FILING-PACKET-INDEX.md"
    if fpi.exists:
        ft = fpi.read_text
        add = f"""

Updated {NOW} (): catalogs and logs updated with per-item planning prices and market reach; placeholder “more isn’t in yet” footers removed; private catalogs complete through row #285. No change to the already-filed PPA-17 PDF packet (64/206,028). Buyer-safe catalogs and teasers still must not list application numbers.
"""
        if "" not in ft[-2000:]:
            fpi.write_text(ft.rstrip + add)
            fpi.chmod(0o600)
            print("updated filing packet index")

    # RUN performance log if present
    rpl = LEGAL / "RUN-PERFORMANCE-LOG.md"
    if rpl.exists:
        rt = rpl.read_text
        add = f"\n- ** ({NOW}):** catalog pricing and completeness pass. Per-item planning prices and market reach for rows #1–#285; identical $10M C/M/P templates removed; placeholder footers removed; PDFs rebuilt; leak scan on buyer-safe and teasers.\n"
        if "" not in rt[-1500:]:
            rpl.write_text(rt.rstrip + add)
            rpl.chmod(0o600)
            print("updated run log")

    print("DONE apply")


if __name__ == "__main__":
    main

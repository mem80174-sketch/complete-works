#!/usr/bin/env python3
"""Neutral D-series decision cards (): device/AI family, largest honest margin.

No recommended answer. Adds no invention. Public levers are labeled public.
Optional is not an inventor. AI cannot be a named inventor under current US law.
No trade-secret names. No optional design-option details.
Model numbers are from BANDWIDTH-LEVERS-MAX-STEP4 and ALL-the-THINGS (model only, not proof).
"""
from __future__ import annotations

import importlib.util
import os
from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

HERE = Path(__file__).resolve.parent
spec = importlib.util.spec_from_file_location("cardgen", HERE / "make_open_card_sheets_.py")
g = importlib.util.module_from_spec(spec)
spec.loader.exec_module(g)

OUT = HERE
W, H, DPI = g.W, g.H, g.DPI
GREY, YEL, BLU, INK, EDGE, MUTED, HEADER, WHITE, SOFT, CREAM = (
    g.GREY, g.YEL, g.BLU, g.INK, g.EDGE, g.MUTED, g.HEADER, g.WHITE, g.SOFT, g.CREAM,
)

def chrome(ax, code, title):
    ax.add_patch(Rectangle((0, 1840), W, 80, facecolor=HEADER, edgecolor="none", zorder=2))
    g.txt(ax, 540, 1888, f"YOUR DECISION  ·  CARD {code}", 18, weight="bold", color=WHITE)
    g.txt(ax, 540, 1858, "Not applied  —  waiting on you", 13, color="#d0d7de")
    g.txt(ax, 540, 1798, title, 26, weight="bold")
    g.rbox(ax, 48, 1668, 984, 100, CREAM, ec="#c9a227", lw=1.4, radius=12)
    g.wrapped_text(
        ax, 540, 1758,
        "This sheet is a neutral choice card only. It does not recommend an answer. "
        "the analysis is not an inventor. Under current US law an AI cannot be a named inventor. "
        "Any inventive contribution stays 100% yours. Inventorship and claim scope are questions for your patent attorney.",
        13, 940, ha="center", va="top", color="#3d3d3d", leading=1.25,
    )
    return 1660

def footer(ax, catalog):
    ax.add_patch(Rectangle((0, 0), W, 70, facecolor=HEADER, edgecolor="none", zorder=2))
    g.txt(ax, 540, 48,
          "How to answer: reply with the card code and 1, 2, 3, or 4, in your own words why.",
          12, color=WHITE)
    g.txt(ax, 540, 24,
          "Catalog: open · family margin ()  ·  Adds no invention.  20 Nov 2026, Pacific Time.",
          10, color="#d0d7de")

def sit_label(ax, y):
    g.txt(ax, 72, y,
          "WHERE THIS SITS  (outline only — no optional design option on this card)",
          12, ha="left", weight="bold", color=MUTED)
    return y - 18

def boxes(ax, items, y_mid, caption):
    n = len(items)
    gap = 16
    bw = min(220, (900 - gap * (n - 1)) / n)
    total = n * bw + (n - 1) * gap
    x0 = 540 - total / 2
    for i, (label, color) in enumerate(items):
        x = x0 + i * (bw + gap)
        g.rbox(ax, x, y_mid - 36, bw, 80, color, radius=10)
        g.txt(ax, x + bw / 2, y_mid + 4, label, 13, weight="bold")
        if i < n - 1:
            g.arrow(ax, x + bw + 2, y_mid, x + bw + gap - 2, y_mid, lw=1.8, scale=12)
    g.txt(ax, 540, y_mid - 70, caption, 13, color=MUTED)

def diag_d1(ax, y):
    boxes(ax, [("Your stack", GREY), ("Public\noptical levers", YEL), ("Mid 2.8?", BLU)],
          y, "Public-direction levers are not yours. Mid 2.8 in the model needed several of them together.")

def diag_d2(ax, y):
    boxes(ax, [("Link power", GREY), ("Extra heat", YEL), ("Cooling\nmust hold", BLU)],
          y, "A higher budget helps mid only if the extra heat can be removed.")

def diag_d3(ax, y):
    boxes(ax, [("Fewer lanes", GREY), ("More lanes", YEL), ("Alignment\n(lab-gated)", BLU)],
          y, "The mid winning set used tens of thousands of lanes. Alignment is lab-gated.")

def diag_d4(ax, y):
    boxes(ax, [("Store\ncapacity", GREY), ("Store energy\nper bit", YEL), ("Mid ceiling\n~5.0 TB/s", BLU)],
          y, "The optical store is the main mid-case gate. 5.6 mid was not reached. Lab-gated.")

def diag_d5(ax, y):
    boxes(ax, [("Cooling\nheadroom", GREY), ("More link\npower / rings", YEL), ("Or keep as\nreliability", BLU)],
          y, "Your cooling family is already yours. This is how to use the modeled headroom.")

def diag_d6(ax, y):
    boxes(ax, [("Boost /\nslow-down", GREY), ("Burst / energy\nmargin", YEL), ("Not a peak\nTB/s claim", BLU)],
          y, "Scheduling did not raise peak TB/s in the model. Burst only, then recharge.")

def diag_d7(ax, y):
    boxes(ax, [("1 normal", GREY), ("4 kill", YEL), ("7 duress", BLU)],
          y, "Your codes are already yours. This card is only about coverage across all your AI.")

def diag_d8(ax, y):
    boxes(ax, [("Pocket\nstore-up", GREY), ("Phone / edge\nburst", YEL), ("Recharge", BLU)],
          y, "The pocket idea is already yours. Cycle average does not beat sustained.")

def diag_d9(ax, y):
    boxes(ax, [("Worst\n1.274", GREY), ("Mid 5.0\n(~1.8x 2.8)", YEL), ("Best\n19.988", BLU)],
          y, "The+public, model only. Worst still misses 2.8. Best holds only if best assumptions do.")

def diag_d10(ax, y):
    boxes(ax, [("Memory", GREY), ("CPU / GPU", YEL), ("Package\n/ racks", BLU)],
          y, "Same flagship optical-and-thermal stack as a family standard, or case by case.")

OPTS_TEST = [
    ("3", "Test later (free sim)", "No keep-or-drop yet. A later free sim can be run. That does not change claims or inventorship."),
    ("4", "Ask counsel first", "Pause until your lawyer reviews it. Safest if inventorship, secrecy, or claim scope is unclear."),
]

def opts(one_title, one_mean, two_title, two_mean):
    return [
        ("1", one_title, one_mean),
        ("2", two_title, two_mean),
        OPTS_TEST[0], OPTS_TEST[1],
    ]

def trade(one, two):
    return [
        "• " + one,
        "• " + two,
        "• Test / simulate later: you wait for more information. A sim does not file, publish, or assign inventorship.",
        "• Ask counsel: nothing is applied or dropped. This is the cautious path when legal or secrecy questions are open.",
    ]

CARDS = [
    dict(
        code="D1", title="Public optical levers to clear 2.8 mid",
        catalog="open · device/AI family margin ()",
        fname="CARD-D1-public-optical-levers",
        about=(
            "Whether to include the public-direction optical levers the model needs to clear 2.8 TB/s in the mid case "
            "(wide-and-slow lanes with no SerDes, plus lower store energy and more store capacity, plus a power lever). "
            "Those public directions are not yours. Your stack alone did not clear 2.8 in mid. "
            "Combinations of your parts with public directions are for counsel to judge. This card adds no invention."
        ),
        model=(
            "The-only mid 1.973 TB/s (does not clear 2.8). The+public mid 5.0 TB/s (about 1.8x public HBM4 2.8). "
            "Worst the+public still 1.274 (under 2.8). Best 19.988. Mid ceiling about 5.0; 5.6 mid was not reached. "
            "Model only — not proof. The optical store's real feed rate and energy are lab-gated."
        ),
        diag=diag_d1,
        opts=opts(
            "Include public levers",
            "Include the public-direction set in the flagship model. They are public, not yours. Ask counsel about combinations.",
            "Your-parts only",
            "Stay with your already-stated parts. In this model, mid then does not clear 2.8.",
        ),
        trade=trade(
            "Include: this is the largest honest mid-case bandwidth step in the model (~1.8x 2.8). The levers are public. Worst case still misses 2.8. Lab-gated.",
            "Your-parts only: keeps the model closer to only your parts. Mid stays under 2.8 in this model. Not a reason to drop your own work.",
        ),
    ),
    dict(
        code="D2", title="Higher link power budget",
        catalog="open · device/AI family margin ()",
        fname="CARD-D2-link-power-budget",
        about=(
            "Whether to allow a higher link power budget so mid-case bandwidth can rise. "
            "In the model, raising the mid budget (about 35 W to 50 W as an example) helps only if the extra heat can be removed. "
            "This is an engineering choice, not a new invention."
        ),
        model=(
            "Alone, a higher budget moved mid from 1.712 to 2.007 TB/s (still under 2.8). "
            "Combined with wide-and-slow lanes, more store capacity, and lower store energy, mid reached 3.737 TB/s in one set. "
            "The+public mid uses about 55.6 W and adds about 17.9 W/cm² on a 14 mm die (mid). Model only — not proof. Real heat removal is lab-gated."
        ),
        diag=diag_d2,
        opts=opts(
            "Allow a higher budget",
            "Allow a higher link budget if cooling can take the heat. Not a new invention.",
            "Stay at current budget",
            "Keep the current link budget. Mid gains from this lever stay off the table.",
        ),
        trade=trade(
            "Higher budget: can raise mid, but only with cooling that actually removes the extra heat. Lab-gated. Not a peak-best-case claim.",
            "Current budget: less heat to remove, smaller mid-case headroom. No new number is claimed either way until a real run with your choice.",
        ),
    ),
    dict(
        code="D3", title="Lane count and alignment",
        catalog="open · device/AI family margin ()",
        fname="CARD-D3-lane-count-alignment",
        about=(
            "Whether to allow the high lane counts the mid winning set uses. More lanes are a public or engineering direction, not a new invention of yours. "
            "In the mid the+public model, lane count was about 45,000, which raises edge space and alignment difficulty."
        ),
        model=(
            "No single “more lanes” lever cleared 2.8 mid alone. The mid the+public set used about 45,048 lanes. "
            "Free maths: a larger vertical / pillar spot tolerates about 3x more offset than a small silicon edge coupler, "
            "but tens of thousands of lanes are still lab-gated. Model only — not proof."
        ),
        diag=diag_d3,
        opts=opts(
            "Allow high lane count",
            "Allow the high lane-count mid design. Alignment and edge space are lab-gated.",
            "Cap at a smaller count",
            "Cap lanes at a smaller, easier-to-build count. Mid bandwidth may be lower.",
        ),
        trade=trade(
            "High count: needed in the mid winning model, but alignment, packaging, and yield are lab-gated and may not be practical.",
            "Smaller cap: easier to imagine building, but you may not keep the mid 5.0 figure. Model only either way.",
        ),
    ),
    dict(
        code="D4", title="Optical-store capacity and energy",
        catalog="open · device/AI family margin ()",
        fname="CARD-D4-store-capacity-energy",
        about=(
            "The model says the optical store's feed rate and energy per bit are the main gate on further mid-case gains. "
            "This card is whether to pursue both more store capacity and lower energy per bit on your already-stated optical store. "
            "These are generic levers on your store, not a new store invention."
        ),
        model=(
            "Mid ceiling was about 5.0 TB/s, set by store power budget times energy per bit. 5.6 TB/s mid was not reached by any combination. "
            "In best case, more capacity alone doubled baseline 4.997 to 8.412. "
            "The optical store's real feed rate, energy per bit, and retention are lab-gated and were not measured. Model only — not proof."
        ),
        diag=diag_d4,
        opts=opts(
            "Pursue both levers",
            "Pursue both more capacity and lower energy per bit on your store. Mid sets needed both. Lab-gated.",
            "Hold current store settings",
            "Leave store capacity and energy where they are for now. Mid ceiling stays limited by the store.",
        ),
        trade=trade(
            "Pursue both: this is the main honest path to a higher mid in the model, and also why mid cannot honestly be claimed at 5.6. Lab-gated.",
            "Hold: no new store-side mid gain is assumed. You can still change this later. Nothing is measured yet.",
        ),
    ),
    dict(
        code="D5", title="Cooling headroom vs more link power",
        catalog="open · device/AI family margin ()",
        fname="CARD-D5-cooling-headroom",
        about=(
            "Whether to use modeled cooling headroom to support more link power and more rings, or to keep that headroom as reliability margin. "
            "Your cooling family is already yours. This is a use-of-margin choice, not a new cooling invention. "
            "This is not the same as open card C6 (facility coolant temperature)."
        ),
        model=(
            "Mid winning link adds about 17.9 W/cm² on a 14 mm die on top of the chip's own heat. "
            "Ring heat-tuning in mid averaged 5.59 mW per ring (200,000-ring sim); times tens of thousands of rings, tuning power and cooling matter. "
            "The maxed-stack model also showed die-temperature headroom to typical limits. Model only — not proof. Real thermal crosstalk is lab-gated."
        ),
        diag=diag_d5,
        opts=opts(
            "Use headroom for more power",
            "Use cooling headroom to support more link power and rings, if cooling holds. Lab-gated.",
            "Keep as reliability margin",
            "Keep the headroom as reliability margin instead of pushing more link power.",
        ),
        trade=trade(
            "Use headroom: can support D2-style budget and many rings, but reliability and thermal crosstalk are lab-gated.",
            "Keep margin: safer thermally, less mid-case link headroom. Not a reason to drop your cooling work.",
        ),
    ),
    dict(
        code="D6", title="Energy scheduling as burst margin only",
        catalog="open · device/AI family margin ()",
        fname="CARD-D6-scheduling-burst-margin",
        about=(
            "Whether to count your already-stated boost / slow-down and idle-energy routing as a burst and energy margin across the device/AI family, "
            "not as a peak-bandwidth claim. Scheduling did not raise peak TB/s in the model. This card adds no new scheduling invention."
        ),
        model=(
            "The speed-boost / slow-down lever alone left mid at 1.712 TB/s (no peak change). It is for bursty traffic, not peak. "
            "Phone / edge burst models need a recharge after the burst; cycle average did not beat sustained. There is no free speed. Model only — not proof."
        ),
        diag=diag_d6,
        opts=opts(
            "Burst / energy margin only",
            "Use scheduling as a burst and energy margin only. Do not claim it as peak TB/s.",
            "Do not count it in margin",
            "Do not count scheduling in the family margin figures.",
        ),
        trade=trade(
            "Count as burst/energy only: honest. It can help energy and short bursts, but it is not a mid-peak 2.8 crusher in this model.",
            "Do not count: simpler headlines, and you still have the scheduling idea itself. No peak number is lost because it did not move peak TB/s.",
        ),
    ),
    dict(
        code="D7", title="Kill / duress coverage across all your AI",
        catalog="open · device/AI family margin ()",
        fname="CARD-D7-kill-duress-coverage",
        about=(
            "Whether to apply your already-stated codes (1 normal, 4 kill, 7 duress) across all your AI and device family, not only the Syldrun sample. "
            "The codes themselves are already yours. This card is only about coverage scope. "
            "It is not card C3 (that is a separate energy option still waiting on you)."
        ),
        model=(
            "Design-level only. The 1 / 4 / 7 sandbox was simulated as printouts only; nothing was wiped. "
            "A real-phone version is not built. This is a safety-coverage choice, not a bandwidth margin."
        ),
        diag=diag_d7,
        opts=opts(
            "Cover all your AI",
            "Apply 1 / 4 / 7 coverage across all your AI and device family. The codes are already yours.",
            "Syldrun / sample only for now",
            "Keep 1 / 4 / 7 only on the Syldrun or sample path for now.",
        ),
        trade=trade(
            "All AI: broader safety coverage, consistent family story. A real-phone or product build is still not done.",
            "Sample only: narrower first release. You can extend coverage later. This does not change 1 / 4 / 7 themselves.",
        ),
    ),
    dict(
        code="D8", title="Phone / edge burst in the family lineup",
        catalog="open · device/AI family margin ()",
        fname="CARD-D8-phone-edge-burst",
        about=(
            "Whether to include a phone or edge burst mode, using your already-stated pocket store-up / speed-burst idea, as part of the device/AI family lineup. "
            "The pocket idea is already yours. This is not card C4 or C5 (those still-open cards are about a timing option and a rack arrangement)."
        ),
        model=(
            "For a 4 W phone / edge case, mid was about 1.6x speed for ~562 s per 10 g pocket, then recharge (worst 1.3x, best 2.0x). "
            "Cycle average does not beat sustained; there is no free speed. Model only — not proof. A real device is lab-gated."
        ),
        diag=diag_d8,
        opts=opts(
            "Include phone / edge burst",
            "Include a phone or edge burst offering in the family lineup, using your pockets. Model only.",
            "Compute / racks only for now",
            "Keep pockets on compute and racks for now, not a phone / edge offering.",
        ),
        trade=trade(
            "Include: adds a family offering, but the mid 1.6x is model-only, needs recharge, and is not a peak datacenter claim.",
            "Hold: keeps the first lineup narrower. Your pocket idea itself stays yours either way.",
        ),
    ),
    dict(
        code="D9", title="Honest headline number",
        catalog="open · device/AI family margin ()",
        fname="CARD-D9-honest-headline-number",
        about=(
            "Which figure to treat as the headline for “largest margin” on the optical / compute family. "
            "The mid case is the more typical model. The best case is much higher and only holds if the best assumptions do. "
            "The worst case still misses 2.8. This is a presentation and claim-discipline choice, not a new invention."
        ),
        model=(
            "The+public, model only: worst 1.274 / mid 5.0 / best 19.988 TB/s. Mid is about 1.8x public HBM4 2.8. "
            "Mid 5.6 was not reached (ceiling about 5.0). The-only mid 1.973 does not clear 2.8. "
            "Nothing is measured; the optical store is lab-gated. Using the best-case number as the lead would overstate mid and worst."
        ),
        diag=diag_d9,
        opts=opts(
            "Lead with mid, show all three",
            "Lead with mid, and always show worst / mid / best together. Most honest default in this model.",
            "Lead with best",
            "Lead with the best-case number. Higher figure, more risk of overclaim. Mid and worst still exist.",
        ),
        trade=trade(
            "Lead with mid and show all three: matches how the model was built (worst / mid / best). Does not hide that worst still misses 2.8.",
            "Lead with best: largest-looking margin, but it is not the mid case and is not measured. Counsel should review any public claim.",
        ),
    ),
    dict(
        code="D10", title="Same flagship stack across the family",
        catalog="open · device/AI family margin ()",
        fname="CARD-D10-family-flagship-stack",
        about=(
            "Whether the same flagship optical-and-thermal stack used for the memory line should also be the standard on your CPU, GPU, package boards, and racks, "
            "so the device/AI family shares one margin story. You already asked that those parts be done with your methods. "
            "This card is about making that the family standard, not a new stack invention."
        ),
        model=(
            "The 5.0 TB/s mid figure is from the optical-memory / link model. CPU / GPU / package / rack lines were modeled in thermal and AI-stack runs as part of your family, "
            "but they do not automatically inherit that memory bandwidth number. Treating them as one flagship stack is a scope choice. Model only — not proof."
        ),
        diag=diag_d10,
        opts=opts(
            "One family standard",
            "Make the same flagship stack the standard across memory, CPU, GPU, package, and racks.",
            "Memory lead, others case by case",
            "Keep memory as the lead, and treat compute parts case by case.",
        ),
        trade=trade(
            "One standard: clearer family story. Compute parts still do not automatically get the memory mid 5.0 TB/s figure.",
            "Case by case: more flexible, but the “largest margin” story may stay memory-first. Your methods stay yours either way.",
        ),
    ),
]

def render_card(c):
    fig, ax = g.new_fig
    y = chrome(ax, c["code"], c["title"])
    about_h = 200
    y2 = y - 8 - about_h
    g.rbox(ax, 48, y2, 984, about_h, SOFT, ec="#b0b6be", lw=1.2, radius=12)
    g.txt(ax, 72, y - 28, "WHAT THIS DECISION IS", 12, ha="left", weight="bold", color=MUTED)
    g.wrapped_text(ax, 540, y - 48, c["about"], 14, 940, ha="center", va="top", leading=1.25)
    y3 = g.model_box(ax, y2 - 12, c["model"], height=210)
    sit_label(ax, y3 - 16)
    mid = (y3 - 36 + 820) / 2
    c["diag"](ax, mid)
    y4 = g.options_block(ax, 800, c["opts"])
    g.tradeoffs_block(ax, y4 - 16, c["trade"], height=210)
    footer(ax, c["catalog"])
    path = OUT / (c["fname"] + ".png")
    fig.savefig(path, dpi=DPI, facecolor=WHITE)
    plt.close(fig)
    os.chmod(path, 0o600)
    return path

MD_HEAD = """# Card {code} — {title}

**Status:** not applied. Waiting on your decision. 20 Nov 2026, Pacific Time.

**Read first.** This is a neutral choice card. It does not recommend an answer. the analysis is not an inventor. Under current US law an AI cannot be a named inventor. Any inventive contribution stays 100% yours. Inventorship and claim scope are questions for your patent attorney. If you pick an option, say it in your own words and why.

**Visual:** `{fname}.png` (same content, phone-friendly).

## What this decision is
{about}

## Catalog
{catalog}

This card is a scope or engineering choice about your device / AI family. It adds no invention. No additional optional choice on this card. Public levers, where used, are labeled public. Model numbers are pointers, not proof, and several gates are lab-gated.

## What the model already showed (not a recommendation)
{model}

## Your options
{opts_md}

## Plain trade-offs (process only — not a pick)
{trade_md}

## How to answer
Reply with **{code}** and **1, 2, 3, or 4**, in your own words why. Nothing is applied until you do.

---
*This sheet adds no invention. Mode 600.  D-series.*
"""

def write_md(c):
    opts_md = "\n".join(f"{n}. **{t}** — {m}" for n, t, m in c["opts"])
    text = MD_HEAD.format(
        code=c["code"], title=c["title"], fname=c["fname"],
        about=c["about"], catalog=c["catalog"], model=c["model"],
        opts_md=opts_md, trade_md="\n".join(c["trade"]),
    )
    path = OUT / (c["fname"] + ".md")
    path.write_text(text)
    os.chmod(path, 0o600)
    return path

def render_index:
    fig, ax = g.new_fig
    ax.add_patch(Rectangle((0, 1840), W, 80, facecolor=HEADER, edgecolor="none", zorder=2))
    g.txt(ax, 540, 1888, "YOUR DECISION MENU  ·  D-SERIES  ()", 16, weight="bold", color=WHITE)
    g.txt(ax, 540, 1858, "None of these were auto-applied  —  all waiting on you", 13, color="#d0d7de")
    g.txt(ax, 540, 1792, "Device / AI family, largest honest margin", 24, weight="bold")
    g.rbox(ax, 48, 1668, 984, 96, CREAM, ec="#c9a227", lw=1.4, radius=12)
    g.wrapped_text(
        ax, 540, 1756,
        "These cards are about honest margin, not a bigger claim than the model supports. "
        "No card was applied for you. the analysis is not an inventor. An AI cannot be a named inventor under current US law. "
        "Inventive contribution stays 100% yours. Public levers are labeled public. Model only — not proof.",
        13, 940, ha="center", va="top", color="#3d3d3d", leading=1.25,
    )
    rows = [(c["code"], c["title"], "device/AI family margin") for c in CARDS]
    y = 1656
    row_h = 148
    list_bottom = 90
    g.rbox(ax, 48, list_bottom, 984, y - list_bottom, SOFT, ec="#b0b6be", lw=1.2, radius=12)
    for i, (code, title, cat) in enumerate(rows):
        yy = y - 12 - i * row_h - 132
        g.rbox(ax, 70, yy, 940, 128, WHITE, ec="#c5cad1", lw=1.0, radius=10)
        g.rbox(ax, 86, yy + 38, 100, 52, GREY, radius=8)
        g.txt(ax, 136, yy + 64, code, 16, weight="bold")
        g.txt(ax, 210, yy + 78, title, 16, ha="left", weight="bold")
        g.txt(ax, 210, yy + 44, cat, 12, ha="left", color=MUTED)
    footer(ax, "open D-cards only")
    path = OUT / "INDEX-D-CARDS.png"
    fig.savefig(path, dpi=DPI, facecolor=WHITE)
    plt.close(fig)
    os.chmod(path, 0o600)
    return path

def main:
    for c in CARDS:
        png = render_card(c)
        md = write_md(c)
        print(f"OK {c['code']} {png.name} {md.name} png={png.stat.st_size} md={md.stat.st_size}")
    idx = render_index
    print(f"OK INDEX {idx.name} {idx.stat.st_size}")

if __name__ == "__main__":
    main

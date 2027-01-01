#!/usr/bin/env python3
""": slightly more detailed, plain-English, general free/public-safe examples
so the open cards are easier to understand.

Only rebuilds still-open cards: C1, C6, D2–D6, D8–D10, PL1–PL10.
Does not overwrite answered C2–C5, D1, D7, S-series, C7, HAB, or  index PNGs.

For each card:
  (1) everyday-terms 'THE POINT' — what it is asking and why it matters to mid 2.8 TB/s
  (2) a general public-safe analogy / public fact, clearly labeled as an example only
      (C1 stays hint-free: no example beyond generic framing)
  (3) the four standard options plus space for the answer

Adds no invention. Optional is not an inventor. AI cannot be a named inventor.
Does not run step 4. Public facts only. No sealed or trade-secret detail.
"""
from __future__ import annotations

import importlib.util
import os
from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

HERE = Path(__file__).resolve.parent


def _load(name, fname):
    spec = importlib.util.spec_from_file_location(name, HERE / fname)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


g = _load("cardgen", "make_open_card_sheets_.py")
t1750 = _load("", "make_example_treatment_.py")

OUT = HERE
W, H, DPI = g.W, g.H, g.DPI
GREY, YEL, BLU, INK, EDGE, MUTED, HEADER, WHITE, SOFT, CREAM = (
    g.GREY, g.YEL, g.BLU, g.INK, g.EDGE, g.MUTED, g.HEADER, g.WHITE, g.SOFT, g.CREAM,
)
TEAL = "#e6f3ee"
TEAL_EC = "#2f6f5e"
GREYNOTE = "#eceef1"
POINT_FC = "#eef4fb"
POINT_EC = "#5a7a9a"
POINT_TC = "#1a3658"

OPEN_CODES = [
    "C1", "C6",
    "D2", "D3", "D4", "D5", "D6", "D8", "D9", "D10",
    "PL1", "PL2", "PL3", "PL4", "PL5", "PL6", "PL7", "PL8", "PL9", "PL10",
]

NO_EXAMPLE = (
    "No example is given on this card, on purpose. This choice is about a sealed "
    "optional-engineering setting and/or your own work. A public analogy is omitted so nothing "
    "here hints at the sealed prompt or at non-public or trade-secret detail. The everyday "
    "wording above is only generic framing. You can still pick 1, 2, 3, or 4, or write your "
    "own approach in your own words."
)
OWN = (
    "You may also write your own answer, in your own words, instead of picking 1, 2, 3, or 4. "
    "That stays 100% yours. the analysis is not an inventor."
)

# Everyday point + why it matters to mid 2.8. Public-safe. No sealed detail.
POINT = {
    "C1": (
        "In plain words: this card asks whether to use a specific optional-engineering setting "
        "in your prism home test — a setting that did not come from your words. Why it matters "
        "to the 2.8 TB/s goal: mostly it does not, as a raw-rate switch. The home test is a "
        "qualitative light demo; it does not prove a data rate or memory speed. This is mainly "
        "an inventorship and test-setup choice. A public example is omitted on purpose."
    ),
    "C6": (
        "In plain words: this card asks whether to use a warmer facility coolant-temperature "
        "class in your setup. You have not chosen a temperature. Why it matters to 2.8 TB/s: "
        "cooling can limit how much power — and therefore how much bandwidth — you can run. "
        "A warmer class is a public facilities practice; it is not a guarantee of 2.8. The exact "
        "sealed setting is not named here."
    ),
    "D2": (
        "In plain words: this card asks whether to spend more electrical power on the optical "
        "link (the pipes that move data) so those pipes can carry more. Why it matters to 2.8 TB/s: "
        "in the earlier model, link power was often a mid-case gate. More power can raise rate only "
        "if the package can still get rid of the extra heat. This is an engineering choice, not a "
        "new invention of yours."
    ),
    "D3": (
        "In plain words: this card asks how many parallel data lanes to aim for, and whether they "
        "can actually be lined up and packaged. Why it matters to 2.8 TB/s: more lanes can raise "
        "total bandwidth the way more checkout lines can serve more customers — but only if you "
        "have the space, power, and alignment to run them. That alignment is lab-gated."
    ),
    "D4": (
        "In plain words: this card asks whether to pursue more capacity and/or lower energy per bit "
        "on your already-stated optical store. Why it matters to 2.8 TB/s: in the earlier model the "
        "store’s size and energy often limited mid rate. A faster link does not reach 2.8 if the store "
        "cannot feed enough, or cannot afford the energy. Your store stays yours; this is not a new "
        "store mechanism."
    ),
    "D5": (
        "In plain words: this card asks whether extra cooling margin should be spent on more "
        "performance (for example more link power), or held back as a reliability reserve. Why it "
        "matters to 2.8 TB/s: spending the headroom can unlock more power, which in the earlier model "
        "could help mid bandwidth; keeping it unused is safer but may leave 2.8 harder to reach. "
        "Your cooling methods are already yours. This is not card C6."
    ),
    "D6": (
        "In plain words: this card asks whether a short burst or scheduling boost should be counted "
        "as extra “margin” in a family claim, or only as a short burst — not as the sustained peak. "
        "Why it matters to 2.8 TB/s: a burst can help short jobs, but it is not the same as a steady "
        "mid-case 2.8 TB/s rating. Your boost / slow-down idea is already yours; this card is only "
        "how to count it."
    ),
    "D8": (
        "In plain words: this card asks whether a phone or small “edge” device should also get a "
        "burst version of your family feature, or whether burst stays on bigger compute and racks "
        "for now. Why it matters to 2.8 TB/s: this is a lineup / product-scope choice. It does not "
        "by itself change the rack mid-2.8 peak number, but it does change what you would claim for "
        "the family. Your pocket / burst idea is already yours."
    ),
    "D9": (
        "In plain words: this card asks which number you would lead with when talking about "
        "performance — a typical or mid figure (with the full worst / mid / best range shown), or "
        "the best-case peak. Why it matters to 2.8 TB/s: this is claim-discipline, not a physics lever. "
        "It does not change whether mid 2.8 is physically reached; it changes how honestly that goal "
        "is reported."
    ),
    "D10": (
        "In plain words: this card asks whether one flagship stack should be the standard across "
        "your device / AI family, or whether memory leads and other products are decided case by case. "
        "Why it matters to 2.8 TB/s: a shared stack is a product-family choice. Compute does not "
        "automatically inherit a memory 2.8 TB/s number. This card adds no new physics lever."
    ),
    "PL1": (
        "In plain words: this card asks whether to use a public link style — many slower lanes with "
        "a simple forwarded clock, and no heavy SerDes (a power-hungry speed translator) — instead of "
        "a few ultra-fast lanes. Why it matters to 2.8 TB/s: in the earlier model, mid 2.8 needed this "
        "public direction together with other public levers. This direction is public, not yours."
    ),
    "PL2": (
        "In plain words: this card asks whether to allow a public “more lanes, packed tighter” step "
        "to raise total bandwidth. Why it matters to 2.8 TB/s: more lanes can help mid rate the way "
        "more checkout lines help a store, but very high lane counts must still be aligned, packaged, "
        "and powered. That is lab-gated. This direction is public, not yours."
    ),
    "PL3": (
        "In plain words: this card asks whether to put more colours (wavelengths) on the same optical "
        "path, a public networking idea. Why it matters to 2.8 TB/s: more colours can multiply capacity "
        "on one path and can help toward 2.8, but in the earlier model this was not, by itself, enough "
        "to clear mid 2.8. This direction is public, not yours."
    ),
    "PL4": (
        "In plain words: this card asks whether to use a public signaling style that packs two bits "
        "into each step (four height levels, often called PAM-4) instead of one bit (on/off). Why it "
        "matters to 2.8 TB/s: that can raise bits per tick, but the levels are harder to tell apart and "
        "can cost more power. In the earlier model it did not help mid 2.8 in this power-limited regime. "
        "This technique is public, not yours."
    ),
    "PL5": (
        "In plain words: this card asks whether to send two streams on two light-polarization "
        "orientations — two “orientations” of the same wave — so one path can carry more. Why it "
        "matters to 2.8 TB/s: it can add capacity if both polarizations stay clean, but it is not, by "
        "itself, a guaranteed mid-2.8 clear. This technique is public, not yours."
    ),
    "PL6": (
        "In plain words: this card asks whether to include a more efficient comb-style laser — one "
        "source that can make many colours at once — as a public power-saving direction. Why it matters "
        "to 2.8 TB/s: if the light source wastes less power, more of the budget can go to moving data, "
        "which can help mid rate. This direction is public, not yours."
    ),
    "PL7": (
        "In plain words: this card asks whether to include public low-power, temperature-stable "
        "(athermal) tuning so channels stay on-target without burning a lot of heater power. Why it "
        "matters to 2.8 TB/s: less power spent on tuning can leave more for data, which can help mid "
        "rate. This direction is public, not yours."
    ),
    "PL8": (
        "In plain words: this card asks whether to include lower-loss public coupler and connection "
        "hardware so less light is wasted at the joins. Why it matters to 2.8 TB/s: less lost light can "
        "mean more useful signal for the same power, which can help rate toward 2.8. This direction is "
        "public, not yours."
    ),
    "PL9": (
        "In plain words: this card asks whether to add more banks (parallel sections) on your "
        "already-stated optical store so it can feed more at once. Why it matters to 2.8 TB/s: in the "
        "earlier model, store feed was often a mid-case limit. A faster link does not help if the store "
        "cannot supply enough. Your store stays yours; more banks is a generic public capacity direction."
    ),
    "PL10": (
        "In plain words: this card asks whether to pursue lower energy per bit on your already-stated "
        "optical store. Why it matters to 2.8 TB/s: in the earlier model, lower store energy was one of "
        "the mid-case gates. If each bit costs less energy, more bits can move in the same power budget. "
        "Your store stays yours. Related family-margin card: D4."
    ),
}

# Public analogies. Clearly labeled in the box as example-only, not a recommendation, not the.
# C1 has no analogy.
EXAMPLE = {
    "C1": NO_EXAMPLE,
    "C6": (
        "Just an example, to understand it — not a recommendation, and not yours. "
        "Think of a building’s cooling pipes: you can run them cooler, like a strongly air-conditioned "
        "office, or a bit warmer, like published data-center facility classes that already allow warmer "
        "facility water than office air-conditioning. Warmer can be easier on the building, but you have "
        "less “cool in reserve” if the machines work harder. Those published facility classes are public. "
        "This sheet does not name a specific sealed setting, and it does not ask you to copy a number "
        "from this example."
    ),
    "D2": (
        "Just an example, to understand it — not a recommendation, and not yours. "
        "Think of a garden hose: opening the tap more can push more water, but only if the hose and the "
        "pump can take it, and only if you can deal with a harder-working, warmer pump. Public fact: "
        "optical transceivers and co-packaged optics are commonly sold in more than one power or reach "
        "grade. A higher-power grade can carry more, but only if the package can remove the extra heat. "
        "That trade-off is public. This is an engineering choice, not a new invention."
    ),
    "D3": (
        "Just an example, to understand it — not a recommendation, and not yours. "
        "More lanes is like more checkout lines at a store: more lines can move more people if you have "
        "enough cashiers and the aisles still fit. Public fact: HBM memory and high-speed Ethernet or "
        "optical modules come in different lane counts. More lanes can raise total bandwidth if they can "
        "be aligned, packaged, and powered. That direction is public."
    ),
    "D4": (
        "Just an example, to understand it — not a recommendation, and not yours. "
        "Think of a pantry and a grocery budget: a bigger pantry holds more, and cheaper items (lower "
        "energy per bit) let you bring home more food on the same budget. Public fact: memory and storage "
        "products routinely trade capacity against energy per bit (more banks or denser cells versus lower "
        "energy per bit). That generic trade-off is public. This card is not a new store mechanism."
    ),
    "D5": (
        "Just an example, to understand it — not a recommendation, and not yours. "
        "Think of a spare battery: you can leave it in reserve in case you need it later, or use it now "
        "so a tool can run harder. Public fact: chip and system designers sometimes spend cooling headroom "
        "on more performance (a higher-power bin), or they hold that headroom as reliability margin. That "
        "use-of-margin choice is a public engineering practice. Your cooling methods are already yours."
    ),
    "D6": (
        "Just an example, to understand it — not a recommendation, and not yours. "
        "Think of a car’s passing gear, or a computer’s turbo-boost: you can go faster for a short time, "
        "then you must fall back. That burst is not the same as a steady highway cruising speed. Public "
        "fact: CPU turbo-boost and similar burst modes work that way. Your boost / slow-down idea is "
        "already yours; this card is only how to count it in a margin claim."
    ),
    "D8": (
        "Just an example, to understand it — not a recommendation, and not yours. "
        "Think of a feature that first ships on a big desktop computer and later appears, in a smaller "
        "form, on a laptop or a phone. Public fact: some product lines later offer a smaller or edge "
        "version of a feature that first shipped on a larger machine. That kind of lineup choice is public. "
        "Your pocket / burst idea is already yours; this card is only whether to include a phone or edge offering."
    ),
    "D9": (
        "Just an example, to understand it — not a recommendation, and not yours. "
        "Think of a car window sticker that shows typical miles-per-gallon and also a range, rather than "
        "advertising only the best highway number. Public fact: honest product specifications often lead "
        "with a typical or mid figure and also show a range (minimum / typical / maximum). That reporting "
        "practice is public. This card is claim-discipline, not a physics lever."
    ),
    "D10": (
        "Just an example, to understand it — not a recommendation, and not yours. "
        "Think of a car company that uses one engine design across the whole line, versus a special engine "
        "only in the flagship and different engines in the other models. Public fact: some product families "
        "use one flagship design across the line; others use a lead product and vary the rest by model. "
        "That family-standard versus case-by-case choice is a public kind of product decision. Compute does "
        "not automatically inherit a memory bandwidth number."
    ),
    "PL1": (
        "Just an example, to understand it — not a recommendation, and not yours. "
        "Wide-and-slow, no-SerDes is like a wide, slow conveyor belt with many trays, instead of one "
        "super-fast chute that needs a complicated speed booster at each end. The wide belt can move a lot "
        "with less frenzy at the ends. Public fact: many chip-to-chip and memory interfaces (for example "
        "some GDDR and on-package links) use a large number of slower parallel lanes instead of a few very "
        "fast lanes that need heavy SerDes. That design direction is public."
    ),
    "PL2": (
        "Just an example, to understand it — not a recommendation, and not yours. "
        "More lanes / tighter pitch is like adding more checkout lines and placing them closer together: "
        "you can serve more people if the aisles still fit and you have enough staff. Public fact: each new "
        "HBM generation has increased the number of data lanes and tightened bump or pitch spacing to raise "
        "bandwidth. That “more lanes / tighter pitch” direction is public."
    ),
    "PL3": (
        "Just an example, to understand it — not a recommendation, and not yours. "
        "More colours on one path is like several radio stations on different frequencies at once, or several "
        "colored lights sent down the same hallway at the same time, instead of only one color. Public fact: "
        "commercial optical networking (DWDM) puts many wavelengths, or colours, on one fiber to multiply "
        "capacity. Using more wavelengths on one path is a public technique."
    ),
    "PL4": (
        "Just an example, to understand it — not a recommendation, and not yours. "
        "PAM-4 is like a signal lamp with four brightness levels instead of just on and off: each flash can "
        "mean more, but the levels are easier to mix up from far away, and you may need a cleaner, more "
        "power-hungry setup to tell them apart. Public fact: PAM-4 is widely used in high-speed Ethernet and "
        "memory interfaces. That technique is public."
    ),
    "PL5": (
        "Just an example, to understand it — not a recommendation, and not yours. "
        "Polarization multiplexing is like two conversations on the same radio channel with antennas pointed "
        "different ways, so they interfere less and you can carry two streams at once. Public fact: "
        "polarization multiplexing is used in optical communications to put two data streams on one "
        "wavelength. That technique is public."
    ),
    "PL6": (
        "Just an example, to understand it — not a recommendation, and not yours. "
        "A comb laser is like one efficient lamp whose light is split into many colours, instead of a separate "
        "lamp for each colour. If that one lamp is efficient, you spend less power to get the set of colours "
        "you need. Public fact: integrated optical frequency combs are a published research and product "
        "direction for multi-wavelength sources. That direction is public."
    ),
    "PL7": (
        "Just an example, to understand it — not a recommendation, and not yours. "
        "Athermal, low-power tuning is like a radio that stays on station when the room warms up, so you do "
        "not have to keep burning power to retune it. Public fact: athermal and low-power photonic tuning "
        "methods are a published engineering direction. That direction is public."
    ),
    "PL8": (
        "Just an example, to understand it — not a recommendation, and not yours. "
        "Lower-loss couplers are like better garden-hose connectors: less water leaks at the joints, so more "
        "of what you pump actually arrives. Public fact: lower-loss optical couplers and packaging are a "
        "published hardware direction. That direction is public."
    ),
    "PL9": (
        "Just an example, to understand it — not a recommendation, and not yours. "
        "More store banks is like adding more loading docks at a warehouse so more trucks can be filled at "
        "the same time. Public fact: memory chips routinely add banks to raise aggregate throughput. That "
        "generic “more banks” direction is public. This card does not add a new store mechanism. Your store "
        "itself stays yours."
    ),
    "PL10": (
        "Just an example, to understand it — not a recommendation, and not yours. "
        "Lower energy per bit is like grocery items that cost less each, so the same budget buys more bags. "
        "Public fact: memory and storage roadmaps routinely try to cut energy per bit so more data can move "
        "in the same power budget. That generic direction is public. This card does not add a new store "
        "mechanism. Your store itself stays yours."
    ),
}


def text_height(text, fontsize=13, width=940, leading=1.2, pad_top=36, pad_bot=16):
    lines = 0
    for para in text.split("\n"):
        wrapped = g.wrap_lines(para, fontsize, width) if para else [""]
        lines += max(1, len(wrapped))
    px_per_pt = DPI / 72.0
    return int(pad_top + lines * fontsize * px_per_pt * leading + pad_bot)


def chrome(ax, code, title, waiting="Not applied  —  waiting on you"):
    ax.add_patch(Rectangle((0, 1840), W, 80, facecolor=HEADER, edgecolor="none", zorder=2))
    g.txt(ax, 540, 1888, f"YOUR DECISION  ·  CARD {code}", 18, weight="bold", color=WHITE)
    g.txt(ax, 540, 1858, waiting, 13, color="#d0d7de")
    g.txt(ax, 540, 1798, title, 24, weight="bold")
    g.rbox(ax, 48, 1684, 984, 86, CREAM, ec="#c9a227", lw=1.4, radius=12)
    g.wrapped_text(
        ax, 540, 1762,
        "Neutral choice card only. It does not recommend an answer. the analysis is not an inventor. "
        "Under current US law an AI cannot be a named inventor. Any inventive contribution stays 100% yours. "
        "Inventorship and claim scope are questions for your patent attorney.",
        12, 940, ha="center", va="top", color="#3d3d3d", leading=1.2,
    )
    return 1676


def footer(ax, catalog):
    ax.add_patch(Rectangle((0, 0), W, 70, facecolor=HEADER, edgecolor="none", zorder=2))
    g.txt(ax, 540, 48,
          "How to answer: card code + 1, 2, 3, or 4, in your own words why — or write your own approach.",
          11, color=WHITE)
    g.txt(ax, 540, 24,
          f"{catalog}  ·  Adds no invention.  20 Nov 2026, Pacific Time.",
          10, color="#d0d7de")


def point_box(ax, y_top, body, height):
    y = y_top - height
    g.rbox(ax, 48, y, 984, height, POINT_FC, ec=POINT_EC, lw=1.5, radius=12)
    g.txt(ax, 72, y_top - 18, "THE POINT, IN EVERYDAY TERMS  (not a recommendation)", 11,
          ha="left", weight="bold", color=POINT_TC)
    g.wrapped_text(ax, 540, y_top - 36, body, 13, 940, ha="center", va="top", leading=1.2)
    return y


def model_box(ax, y_top, body, height):
    y = y_top - height
    g.rbox(ax, 48, y, 984, height, BLU, radius=12)
    g.txt(ax, 72, y_top - 18, "WHAT THE MODEL ALREADY SHOWED  (prior-run context — not a recommendation, not new results)", 10,
          ha="left", weight="bold", color="#1a3658")
    g.wrapped_text(ax, 540, y_top - 36, body, 12, 940, ha="center", va="top", leading=1.18)
    return y


def example_box(ax, y_top, kind, text, height):
    y = y_top - height
    if kind == "public":
        fc, ec, label, tc = TEAL, TEAL_EC, "PUBLIC, FREE, SAFE EXAMPLE  (just to understand it — not a recommendation, not yours)", "#1e4d40"
    else:
        fc, ec, label, tc = GREYNOTE, "#9aa1aa", "NO EXAMPLE ON THIS CARD  (kept hint-free on purpose)", MUTED
    g.rbox(ax, 48, y, 984, height, fc, ec=ec, lw=1.5, radius=12)
    g.txt(ax, 72, y_top - 18, label, 10, ha="left", weight="bold", color=tc)
    g.wrapped_text(ax, 540, y_top - 36, text, 13, 940, ha="center", va="top", leading=1.2)
    return y


def own_box(ax, y_top, height=88):
    y = y_top - height
    g.rbox(ax, 48, y, 984, height, YEL, ec="#c9a227", lw=1.4, radius=12)
    g.txt(ax, 72, y_top - 18, "SPACE FOR YOUR OWN ANSWER", 11, ha="left", weight="bold", color="#5a4a10")
    g.wrapped_text(ax, 540, y_top - 36, OWN, 13, 940, ha="center", va="top", leading=1.2)
    line_y = y_top - 92
    while line_y > y + 18:
        ax.plot([72, 1008], [line_y, line_y], color="#e0d2a0", lw=1.0, zorder=4)
        line_y -= 28
    return y


def options_block(ax, y_top, labels, bh=108):
    g.txt(ax, 72, y_top, "YOUR OPTIONS  (pick one — none is recommended here)", 12,
          ha="left", weight="bold", color=MUTED)
    y = y_top - 14
    gap_x, gap_y = 16, 10
    bw = (984 - gap_x) / 2
    coords = [
        (48, y - bh),
        (48 + bw + gap_x, y - bh),
        (48, y - 2 * bh - gap_y),
        (48 + bw + gap_x, y - 2 * bh - gap_y),
    ]
    for (x, yy), (num, title, meaning) in zip(coords, labels):
        g.rbox(ax, x, yy, bw, bh, GREY, radius=12)
        g.txt(ax, x + 24, yy + bh - 22, str(num), 20, ha="center", weight="bold")
        g.txt(ax, x + 44, yy + bh - 22, title, 13, ha="left", weight="bold")
        g.wrapped_text(ax, x + bw / 2, yy + bh - 42, meaning, 11, bw - 20,
                       ha="center", va="top", color=MUTED, leading=1.16)
    return coords[2][1]


def tradeoffs_block(ax, y_top, lines, height):
    y = y_top - height
    g.rbox(ax, 48, y, 984, height, SOFT, ec="#b0b6be", lw=1.2, radius=12)
    g.txt(ax, 72, y_top - 16, "PLAIN TRADE-OFFS  (process only — not a pick)", 11,
          ha="left", weight="bold", color=MUTED)
    cursor = y_top - 34
    px_per_pt = DPI / 72.0
    lh = 11 * px_per_pt * 1.16
    for line in lines:
        for wline in g.wrap_lines(line, 11, 940):
            ax.text(72, cursor, wline, fontsize=11, ha="left", va="top",
                    color=INK, fontfamily=g.FONT, zorder=5, clip_on=False)
            cursor -= lh
        cursor -= lh * 0.06
    return y


def collect_open:
    cards = []
    for c in t1750.collect_cards:
        if c["code"] not in OPEN_CODES:
            continue
        c = dict(c)
        code = c["code"]
        if code not in POINT or code not in EXAMPLE:
            raise SystemExit(f"missing POINT/EXAMPLE for {code}")
        c["point"] = POINT[code]
        c["example"] = EXAMPLE[code]
        c["example_kind"] = "none" if code == "C1" else "public"
        c["catalog"] = "open ·  plainer examples · sealed or secret detail not repeated"
        cards.append(c)
    got = [c["code"] for c in cards]
    if got != OPEN_CODES:
        raise SystemExit(f"card order/set mismatch: {got}")
    return cards


def render(card):
    fig, ax = g.new_fig
    y = chrome(ax, card["code"], card["title"])
    ph = max(150, text_height(card["point"], 13, 940, 1.2, 36, 16))
    y = point_box(ax, y - 10, card["point"], ph)
    mh = max(100, text_height(card["model"], 12, 940, 1.18, 36, 14))
    y = model_box(ax, y - 10, card["model"], mh)
    eh = max(150, text_height(card["example"], 13, 940, 1.2, 36, 16))
    y = example_box(ax, y - 10, card["example_kind"], card["example"], eh)
    # options then tradeoffs then stretched write-in
    y = options_block(ax, y - 16, card["opts"], bh=108)
    # tradeoff height from text, but leave room for write-in (>= 120) above footer
    footer_clear = 70 + 14
    min_own = 120
    th = max(120, text_height("\n".join(card["trade"]), 11, 940, 1.16, 34, 14))
    # if too tall, shrink slightly by leaving less pad — still must fit
    own_top_if = y - 10 - th
    if own_top_if - footer_clear < min_own:
        th = max(110, (y - 10) - footer_clear - min_own)
    y = tradeoffs_block(ax, y - 10, card["trade"], height=th)
    own_top = y - 10
    own_h = max(min_own, own_top - footer_clear)
    if own_top - own_h < footer_clear:
        own_h = own_top - footer_clear
    own_box(ax, own_top, height=own_h)
    footer(ax, card["catalog"])
    path = g.save(fig, card["fname"] + ".png")
    return path


def write_md(card):
    ex_head = (
        "Public, free, safe example (just to understand it — not a recommendation, not yours)"
        if card["example_kind"] == "public"
        else "No example on this card (kept hint-free on purpose)"
    )
    opts_txt = "\n".join(f"{n}. **{t}** — {m}" for n, t, m in card["opts"])
    trade_txt = "\n".join(card["trade"])
    sealed = card.get("sealed")
    sealed_line = (
        f"\nThe specific prompt stays in `{sealed}`. This sheet does not repeat that prompt.\n"
        if sealed else "\nThere is no optional design option on this card.\n"
    )
    coverage = card.get("coverage", "")
    cov_block = f"\n{coverage}\n" if coverage else ""
    body = f"""# Card {card["code"]} — {card["title"]}

**Status:** not applied. Waiting on your decision. Plainer public-safe examples added , 20 Nov 2026,  (Pacific Time), because you said you were missing the exact point. Nothing was auto-applied. Step 4 was not run.

**Read first.** This is a neutral choice card. It does not recommend an answer. the analysis is not an inventor. Under current US law an AI cannot be a named inventor. Any inventive contribution stays 100% yours. Inventorship and claim scope are questions for your patent attorney. If you pick an option, say it in your own words and why. You may also write your own approach, in your own words.

**Visual:** `{card["fname"]}.png` (same content, phone-friendly, 1080×1920).

## The point, in everyday terms (not a recommendation)
{card["point"]}

## What this decision is
{card["about"]}

## Catalog
{card.get("catalog_long") or card["catalog"]}
{sealed_line}
## What the model already showed (prior-run context — not a recommendation, not new results)
{card["model"]}

## {ex_head}
{card["example"]}

## Your options
{opts_txt}

## Plain trade-offs (process only — not a pick)
{trade_txt}

## Space for your own answer
{OWN}

## How to answer
Reply with **{card["code"]}** and **1, 2, 3, or 4**, in your own words why — or write your own approach in your own words. Nothing is applied until you do.
{cov_block}
---
*This sheet adds no invention. Mode 600.  plainer public-safe examples. Examples are public analogies only.*
"""
    path = OUT / (card["fname"] + ".md")
    path.write_text(body if body.endswith("\n") else body + "\n")
    os.chmod(path, 0o600)
    return path


def render_index_named(cards, fname, heading, blurb):
    fig, ax = g.new_fig
    ax.add_patch(Rectangle((0, 1840), W, 80, facecolor=HEADER, edgecolor="none", zorder=2))
    g.txt(ax, 540, 1888, "YOUR DECISION MENU  ·   plainer examples", 16, weight="bold", color=WHITE)
    g.txt(ax, 540, 1858, "None of these were auto-applied  —  waiting on you  ·  Step 4 was not run", 12, color="#d0d7de")
    g.txt(ax, 540, 1808, heading, 22, weight="bold")
    g.rbox(ax, 48, 1668, 984, 112, CREAM, ec="#c9a227", lw=1.4, radius=12)
    g.wrapped_text(
        ax, 540, 1772,
        blurb + " Neutral cards only. the analysis is not an inventor. Inventive contribution stays 100% yours. "
        "Answered cards (C2–C5, D1, D7) were not rewritten.",
        13, 940, ha="center", va="top", color="#3d3d3d", leading=1.2,
    )
    y = 1648
    g.rbox(ax, 48, 90, 984, y - 90, "#f4f6f8", ec="#d0d5db", lw=1.0, radius=14)
    row_h = 148 if len(cards) <= 10 else 59
    yy = y - 20
    for c in cards:
        tag = "public example" if c["example_kind"] == "public" else "no example (hint-free)"
        color = "#1e4d40" if c["example_kind"] == "public" else MUTED
        g.rbox(ax, 64, yy - row_h + 10, 952, row_h - 16, WHITE, ec="#d0d5db", lw=1.0, radius=10)
        g.rbox(ax, 76, yy - 52, 80, 40, GREY, radius=8)
        g.txt(ax, 116, yy - 32, c["code"], 14, weight="bold")
        g.txt(ax, 172, yy - 22, c["title"], 16, ha="left", weight="bold")
        g.txt(ax, 172, yy - 46, f"open  ·  {tag}", 12, ha="left", color=color)
        yy -= row_h
    ax.add_patch(Rectangle((0, 0), W, 70, facecolor=HEADER, edgecolor="none", zorder=2))
    g.txt(ax, 540, 48, "How to answer: card code + 1, 2, 3, or 4, in your own words why — or write your own approach.", 11, color=WHITE)
    g.txt(ax, 540, 24, "Catalog: open  ·   plainer examples  ·  Adds no invention.  20 Nov 2026, Pacific Time.", 10, color="#d0d7de")
    path = g.save(fig, fname)
    return path


def main:
    os.umask(0o077)
    cards = collect_open
    print(f"CARDS {len(cards)}")
    for c in cards:
        png = render(c)
        md = write_md(c)
        print(f"OK {c['code']} {png.name} {md.name} png={png.stat.st_size} md={md.stat.st_size}")
    cd_cards = [c for c in cards if not c["code"].startswith("PL")]
    pl_cards = [c for c in cards if c["code"].startswith("PL")]
    idx1 = render_index_named(
        cd_cards, "INDEX--OPEN-PLAIN-EXAMPLES.png",
        "Open cards C1, C6, and D2–D6, D8–D10",
        "Each sheet now states the point in everyday terms and, where the topic is public, a general free/safe example. "
        "C1 stays hint-free, with no public example.",
    )
    idx2 = render_index_named(
        pl_cards, "INDEX--PUBLIC-LEVERS.png",
        "Public-lever cards (PL1–PL10)",
        "These directions are public, not yours. Each has a slightly more detailed, general public-safe example, just to understand the point.",
    )
    print(f"OK INDEX {idx1.name} {idx1.stat.st_size}")
    print(f"OK INDEX {idx2.name} {idx2.stat.st_size}")


if __name__ == "__main__":
    main

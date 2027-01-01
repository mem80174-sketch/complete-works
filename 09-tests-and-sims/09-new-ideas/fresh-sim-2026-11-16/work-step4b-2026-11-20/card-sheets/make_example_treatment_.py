#!/usr/bin/env python3
""" example-card treatment for remaining open cards.

For PUBLIC topics: a plain real-world example (public fact only).
For the own / non-public / trade-secret / sealed options: NO example, hint-free.
Neutral framing, 4 options, space for the answer. Adds no invention.
Optional is not an inventor. AI cannot be a named inventor under current US law.
Does not run step 4. Does not overwrite D1, S-series, C7, or existing index PNGs.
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
d = _load("dcardgen", "make_d_cards_.py")

OUT = HERE
W, H, DPI = g.W, g.H, g.DPI
GREY, YEL, BLU, INK, EDGE, MUTED, HEADER, WHITE, SOFT, CREAM = (
    g.GREY, g.YEL, g.BLU, g.INK, g.EDGE, g.MUTED, g.HEADER, g.WHITE, g.SOFT, g.CREAM,
)
TEAL = "#e6f3ee"
TEAL_EC = "#2f6f5e"
GREYNOTE = "#eceef1"

NO_EXAMPLE = (
    "No example is given on this card. This choice is about your own work and/or a sealed "
    "optional-engineering option. A public example is omitted on purpose so nothing here hints "
    "at a sealed prompt or at non-public or trade-secret detail. You can still pick 1, 2, 3, or 4, "
    "or write your own approach in your own words."
)
OWN = (
    "You may also write your own answer, in your own words, instead of picking 1, 2, 3, or 4. "
    "That stays 100% yours. the analysis is not an inventor."
)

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

def about_box(ax, y_top, body, height=118):
    y = y_top - height
    g.rbox(ax, 48, y, 984, height, "#f4f6f8", ec="#c5cad1", lw=1.2, radius=12)
    g.txt(ax, 72, y_top - 18, "WHAT THIS DECISION IS", 11, ha="left", weight="bold", color=MUTED)
    g.wrapped_text(ax, 540, y_top - 36, body, 13, 940, ha="center", va="top", leading=1.2)
    return y

def model_box(ax, y_top, body, height=112):
    y = y_top - height
    g.rbox(ax, 48, y, 984, height, BLU, radius=12)
    g.txt(ax, 72, y_top - 18, "WHAT THE MODEL ALREADY SHOWED  (not a recommendation)", 11,
          ha="left", weight="bold", color="#1a3658")
    g.wrapped_text(ax, 540, y_top - 36, body, 13, 940, ha="center", va="top", leading=1.2)
    return y

def example_box(ax, y_top, kind, text, height=150):
    y = y_top - height
    if kind == "public":
        fc, ec, label, tc = TEAL, TEAL_EC, "PUBLIC EXAMPLE  (public fact only — not a recommendation, not yours)", "#1e4d40"
    else:
        fc, ec, label, tc = GREYNOTE, "#9aa1aa", "NO EXAMPLE ON THIS CARD  (kept hint-free)", MUTED
    g.rbox(ax, 48, y, 984, height, fc, ec=ec, lw=1.5, radius=12)
    g.txt(ax, 72, y_top - 18, label, 11, ha="left", weight="bold", color=tc)
    g.wrapped_text(ax, 540, y_top - 36, text, 13, 940, ha="center", va="top", leading=1.2)
    return y

def own_box(ax, y_top, height=88):
    y = y_top - height
    g.rbox(ax, 48, y, 984, height, YEL, ec="#c9a227", lw=1.4, radius=12)
    g.txt(ax, 72, y_top - 18, "SPACE FOR YOUR OWN ANSWER", 11, ha="left", weight="bold", color="#5a4a10")
    g.wrapped_text(ax, 540, y_top - 36, OWN, 13, 940, ha="center", va="top", leading=1.2)
    # faint write-in lines in leftover space (visual room, not a form)
    line_y = y_top - 92
    while line_y > y + 18:
        ax.plot([72, 1008], [line_y, line_y], color="#e0d2a0", lw=1.0, zorder=4)
        line_y -= 28
    return y

def options_block(ax, y_top, labels, bh=112):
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
        g.txt(ax, x + 44, yy + bh - 22, title, 14, ha="left", weight="bold")
        g.wrapped_text(ax, x + bw / 2, yy + bh - 42, meaning, 12, bw - 20,
                       ha="center", va="top", color=MUTED, leading=1.18)
    return coords[2][1]

def tradeoffs_block(ax, y_top, lines, height=132):
    y = y_top - height
    g.rbox(ax, 48, y, 984, height, SOFT, ec="#b0b6be", lw=1.2, radius=12)
    g.txt(ax, 72, y_top - 16, "PLAIN TRADE-OFFS  (process only — not a pick)", 11,
          ha="left", weight="bold", color=MUTED)
    cursor = y_top - 34
    px_per_pt = DPI / 72.0
    lh = 11 * px_per_pt * 1.18
    for line in lines:
        for wline in g.wrap_lines(line, 11, 940):
            ax.text(72, cursor, wline, fontsize=11, ha="left", va="top",
                    color=INK, fontfamily=g.FONT, zorder=5, clip_on=False)
            cursor -= lh
        cursor -= lh * 0.08
    return y

# ---------- card data ----------
OPTS_STD = g.OPTS_STD
OPTS_HOME = g.OPTS_HOME
OPTS_SIMNEXT = g.OPTS_SIMNEXT
TRADE_STD = g.TRADE_STD

C_META = {
    "C1": dict(example_kind="none", example=NO_EXAMPLE, diag=g.diag_c1, opts=OPTS_HOME,
               sealed="SEALED-STEP4B-ALLTHINGS-2026-11-20.md",
               coverage=": still open — a specific setting for the prism home test that did not come from the words."),
    "C2": dict(example_kind="none", example=NO_EXAMPLE, diag=g.diag_c2, opts=OPTS_STD,
               sealed="SEALED-STEP4B-ALLTHINGS-2026-11-20.md",
               coverage=": still open — a specific trigger option for the pockets (the pocket idea is already the). Private card X2 depends on this."),
    "C3": dict(example_kind="none", example=NO_EXAMPLE, diag=g.diag_c3, opts=OPTS_SIMNEXT,
               sealed="SEALED-STEP4B-ALLTHINGS-2026-11-20.md",
               coverage=": still open — a kill-switch energy add-on. The codes 1 / 4 / 7 stay the either way."),
    "C4": dict(example_kind="none", example=NO_EXAMPLE, diag=g.diag_c4, opts=OPTS_SIMNEXT,
               sealed="SEALED-STEP4B-ALLTHINGS-2026-11-20.md",
               coverage=": still open — a specific burst-timing option. The pocket idea is already the."),
    "C5": dict(example_kind="none", example=NO_EXAMPLE, diag=g.diag_c5, opts=OPTS_SIMNEXT,
               sealed="SEALED-STEP4B-ALLTHINGS-2026-11-20.md",
               coverage=": still open — a rack-level pocket arrangement. The pocket idea is already the."),
    "C6": dict(
        example_kind="public",
        example=(
            "Public fact: data-center operators and published industry guidelines already describe facility "
            "coolant-temperature classes, including sites that run warmer facility water than office air-conditioning. "
            "Those published classes are public. This sheet does not name a specific sealed setting, and it does not "
            "ask you to copy a number from this example."
        ),
        diag=g.diag_c6, opts=OPTS_STD,
        sealed="SEALED-STEP4B-IMPROVE--2026-11-20.md",
        coverage=": still open — whether to use a warmer facility coolant setting. The owner has not chosen a temperature. Public warmer-coolant practice already exists. The exact sealed setting is not repeated here.",
    ),
}

D_EXAMPLES = {
    "D2": ("public",
           "Public fact: optical transceivers and co-packaged optics are commonly sold in more than one power or reach grade. "
           "A higher-power grade can carry more, but only if the package can remove the extra heat. That trade-off is public. "
           "This card is an engineering choice, not a new invention."),
    "D3": ("public",
           "Public fact: HBM memory and high-speed Ethernet or optical modules come in different lane counts. "
           "More lanes can raise total bandwidth if they can be aligned, packaged, and powered. That direction is public."),
    "D4": ("public",
           "Public fact: memory and storage products routinely trade capacity against energy per bit (more banks or denser cells versus lower energy per bit). "
           "That generic trade-off is public. This card is only about whether to pursue that direction on your already-stated optical store, not a new store mechanism."),
    "D5": ("public",
           "Public fact: chip and system designers sometimes spend cooling headroom on more performance (a higher-power bin), "
           "or they hold that headroom as reliability margin. That use-of-margin choice is a public engineering practice. "
           "Your cooling methods are already yours. This is not card C6."),
    "D6": ("public",
           "Public fact: CPU turbo-boost and similar burst modes raise speed for a short time, then must fall back; "
           "the burst is not the same as a sustained peak rating. That distinction is public. "
           "Your boost / slow-down idea is already yours; this card is only how to count it in a margin claim."),
    "D7": ("none", NO_EXAMPLE),
    "D8": ("public",
           "Public fact: some computer and phone product lines later offer a smaller or edge version of a feature that first shipped on a larger machine. "
           "That lineup choice is a public kind of product decision. Your pocket / burst idea is already yours; this card is only whether to include a phone or edge offering."),
    "D9": ("public",
           "Public fact: honest product specifications often lead with a typical or mid figure and also show a range (minimum / typical / maximum), "
           "rather than leading only with a best-case peak. That reporting practice is public. This card is claim-discipline, not a physics lever."),
    "D10": ("public",
            "Public fact: some product families use one flagship design across the line; others use a lead product and vary the rest by model. "
            "That family-standard versus case-by-case choice is a public kind of product decision. Compute does not automatically inherit a memory bandwidth number."),
}

def pl_opts(include_mean, leave_mean):
    return [
        ("1", "Include this public direction", include_mean),
        ("2", "Leave it off for now", leave_mean),
        ("3", "Test later (free sim)", "No keep-or-drop yet. A later free sim can be run. That does not change claims or inventorship."),
        ("4", "Ask counsel first", "Pause until your lawyer reviews it. Safest if inventorship, secrecy, or claim scope is unclear."),
    ]

def pl_trade(inc, leave):
    return [
        "• " + inc,
        "• " + leave,
        "• Test / simulate later: you wait for more information. A sim does not file, publish, or assign inventorship.",
        "• Ask counsel: nothing is applied or dropped. This is the cautious path when legal or secrecy questions are open.",
    ]

PL_CARDS = [
    dict(
        code="PL1", title="Wide-and-slow lanes, no SerDes",
        fname="CARD-PL1-wide-and-slow-no-serdes",
        about=(
            "Whether to include a public-direction link style: many slower lanes with a forwarded clock and no heavy SerDes, "
            "instead of fewer ultra-fast lanes. This direction is public, not yours. Mid 2.8 in the earlier model needed this "
            "together with other public-direction levers. Combinations are for counsel to judge. This card adds no invention."
        ),
        model=(
            "Wide-and-slow no-SerDes was one of the public-direction levers in mid sets that cleared 2.8. "
            "The-only mid was 1.973 (does not clear 2.8). The+public mid was 5.0. Those are prior-run numbers, not new results. "
            "Model only — not proof. Lab-gated."
        ),
        example=(
            "Public fact: many chip-to-chip and memory interfaces (for example some GDDR and on-package links) use a large number "
            "of slower parallel lanes instead of a few very fast lanes that need heavy SerDes. That design direction is public."
        ),
        opts=pl_opts(
            "Include this public wide-and-slow / no-SerDes direction in the flagship model. It is public, not yours.",
            "Leave this public direction off for now. In the earlier model, mid then is less likely to clear 2.8.",
        ),
        trade=pl_trade(
            "Include: this was a needed mid-case public lever in the earlier model. It is not yours. Worst case can still miss 2.8. Lab-gated.",
            "Leave off: the model stays closer to your parts. Mid may stay under 2.8. Not a reason to drop your own work.",
        ),
        boxes=[("Many slower\nlanes", GREY), ("No heavy\nSerDes", YEL), ("Public\ndirection", BLU)],
        caption="A public link style. Not a new invention of yours.",
    ),
    dict(
        code="PL2", title="More lanes / tighter pitch",
        fname="CARD-PL2-more-lanes-tighter-pitch",
        about=(
            "Whether to include the public-direction step of more lanes at a tighter pitch to raise total bandwidth. "
            "More lanes are a public or engineering direction, not a new invention of yours. Alignment is lab-gated. "
            "This card adds no invention."
        ),
        model=(
            "No single “more lanes” lever cleared 2.8 mid alone in the earlier model. The mid the+public set used about 45,048 lanes. "
            "Prior-run numbers, not new results. Alignment, packaging, and yield are lab-gated. Model only — not proof."
        ),
        example=(
            "Public fact: each new HBM generation has increased the number of data lanes and tightened bump or pitch spacing "
            "to raise bandwidth. That “more lanes / tighter pitch” direction is public."
        ),
        opts=pl_opts(
            "Allow the high lane-count / tighter-pitch public direction in the model. Alignment is lab-gated.",
            "Cap at a smaller, easier-to-build lane count for now. Mid bandwidth may be lower.",
        ),
        trade=pl_trade(
            "Include: can raise total bandwidth, but tens of thousands of lanes are lab-gated and may not be practical.",
            "Cap smaller: easier to imagine building, but you may not keep the earlier mid 5.0 figure. Model only either way.",
        ),
        boxes=[("Fewer lanes", GREY), ("More lanes /\ntighter pitch", YEL), ("Alignment\n(lab-gated)", BLU)],
        caption="Public direction. Alignment and packaging are lab-gated.",
    ),
    dict(
        code="PL3", title="More colours / wavelengths",
        fname="CARD-PL3-more-colours-wavelengths",
        about=(
            "Whether to include more colours (wavelengths) on the same path, a public optical-networking direction "
            "(larger free-spectral-range filters or cascaded filters). This is public, not yours. This card adds no invention."
        ),
        model=(
            "More colours was a public-direction lever in the earlier bandwidth model (larger-FSR rings / cascaded filters). "
            "It was not, by itself, a mid-2.8 clear. Prior-run context only. Model only — not proof. Lab-gated."
        ),
        example=(
            "Public fact: commercial optical networking (DWDM) puts many wavelengths, or colours, on one fiber to multiply capacity. "
            "Using more wavelengths on one path is a public technique."
        ),
        opts=pl_opts(
            "Include this public more-colours / WDM direction in the flagship model. It is public, not yours.",
            "Leave more colours off for now. Stay with the colour count already in your baseline model.",
        ),
        trade=pl_trade(
            "Include: a standard public way to multiply capacity, but filters, tuning power, and crosstalk are lab-gated.",
            "Leave off: simpler colour plan, less public-lever mid headroom.",
        ),
        boxes=[("One / few\ncolours", GREY), ("More\nwavelengths", YEL), ("Public\nWDM idea", BLU)],
        caption="DWDM-style more colours is public. Not yours.",
    ),
    dict(
        code="PL4", title="PAM-4 modulation",
        fname="CARD-PL4-pam4-modulation",
        about=(
            "Whether to include PAM-4 (two bits per symbol) as a public modulation choice. PAM-4 is public. "
            "It usually costs some sensitivity, FEC energy, and overhead. This card adds no invention."
        ),
        model=(
            "PAM-4 was a public lever in the earlier model (2 bits per symbol, with a sensitivity penalty, FEC energy, and about 3% overhead). "
            "Prior-run context only, not a new result. Model only — not proof."
        ),
        example=(
            "Public fact: PAM-4 is widely used in 400G and 800G Ethernet and optical modules — two bits are encoded on each symbol. "
            "That modulation is public."
        ),
        opts=pl_opts(
            "Include public PAM-4 in the flagship model. It is public, not yours. There is a sensitivity and energy cost.",
            "Leave PAM-4 off for now. Stay with the simpler modulation already in the baseline.",
        ),
        trade=pl_trade(
            "Include: more bits per symbol, but worse sensitivity, extra FEC energy, and overhead. Public, not yours.",
            "Leave off: simpler link, less bits per symbol. Not a reason to drop your own work.",
        ),
        boxes=[("Simpler\nmodulation", GREY), ("PAM-4\n(2 bits/symbol)", YEL), ("FEC / penalty\n(public)", BLU)],
        caption="PAM-4 is a public Ethernet and optics standard technique.",
    ),
    dict(
        code="PL5", title="Polarization multiplexing",
        fname="CARD-PL5-polarization-multiplexing",
        about=(
            "Whether to include polarization multiplexing (two polarizations per colour) as a public optical-comms direction. "
            "This is public, not yours, and it usually adds some loss. This card adds no invention."
        ),
        model=(
            "Polarization multiplexing was a public lever in the earlier model (about 2x lanes per colour, with some extra loss). "
            "Prior-run context only. Model only — not proof. Lab-gated."
        ),
        example=(
            "Public fact: long-haul optical systems often send two polarizations on the same wavelength to roughly double capacity. "
            "Polarization multiplexing is a public technique."
        ),
        opts=pl_opts(
            "Include this public polarization-multiplexing direction. It is public, not yours.",
            "Leave polarization multiplexing off for now.",
        ),
        trade=pl_trade(
            "Include: a standard public way to add lanes per colour, with extra loss and alignment work. Lab-gated.",
            "Leave off: fewer lanes per colour, simpler polarization plan.",
        ),
        boxes=[("One\npolarization", GREY), ("Two\npolarizations", YEL), ("Public\noptical comms", BLU)],
        caption="Dual-polarization is public in long-haul optics.",
    ),
    dict(
        code="PL6", title="Comb laser / wall-plug efficiency",
        fname="CARD-PL6-comb-laser-efficiency",
        about=(
            "Whether to include a public-direction light source: a comb laser and/or a higher wall-plug-efficiency laser, "
            "so more of the electrical power becomes useful light. This is public, not yours. This card adds no invention."
        ),
        model=(
            "A comb / better wall-plug laser was a public-direction lever in the earlier model (about 1.8x wall-plug in that model). "
            "Prior-run context only, not a new result. Model only — not proof. Lab-gated."
        ),
        example=(
            "Public fact: multi-wavelength comb lasers and higher wall-plug-efficiency lasers are a public research and product direction "
            "for optical I/O and data-center optics. That source-efficiency idea is public."
        ),
        opts=pl_opts(
            "Include this public comb / higher-efficiency laser direction in the flagship model. It is public, not yours.",
            "Leave comb / efficiency upgrades off for now. Stay with the source plan already in the baseline.",
        ),
        trade=pl_trade(
            "Include: can free power for the link, but real devices and integration are lab-gated. Public, not yours.",
            "Leave off: no public-source mid gain is assumed.",
        ),
        boxes=[("Today’s\nsource", GREY), ("Comb / higher\nefficiency", YEL), ("Public\ndirection", BLU)],
        caption="Comb lasers and wall-plug efficiency are public directions.",
    ),
    dict(
        code="PL7", title="Athermal / low-power tuning",
        fname="CARD-PL7-athermal-low-power-tuning",
        about=(
            "Whether to include athermal or low-power-tuned rings and filters, a public photonics direction to cut the energy "
            "spent keeping colours aligned. This is public, not yours. This card adds no invention."
        ),
        model=(
            "Athermal / low-power-tuned rings were a public-direction lever in the earlier model (tuning power reduced in that model). "
            "Ring heat-tuning still matters at large ring counts. Prior-run context only. Model only — not proof. Lab-gated."
        ),
        example=(
            "Public fact: athermal, or temperature-insensitive, photonic filters and low-power ring-tuning methods are a public "
            "way to spend less energy keeping wavelengths on target. That direction is public."
        ),
        opts=pl_opts(
            "Include this public athermal / low-power-tuning direction. It is public, not yours.",
            "Leave athermal / low-power tuning off for now.",
        ),
        trade=pl_trade(
            "Include: can cut tuning energy at large ring counts. Public, and lab-gated.",
            "Leave off: more of the power budget may stay in tuning.",
        ),
        boxes=[("Tuned\nrings", GREY), ("Athermal /\nlow-power tune", YEL), ("Public\nphotonics", BLU)],
        caption="Athermal and low-power tuning are public photonics directions.",
    ),
    dict(
        code="PL8", title="Lower-loss couplers and waveguides",
        fname="CARD-PL8-lower-loss-couplers",
        about=(
            "Whether to include lower-loss couplers and waveguides, a public optics goal: less light lost in the path means "
            "more budget for the link. This is public, not yours. This card adds no invention."
        ),
        model=(
            "Lower-loss couplers and waveguides were a public-direction lever in the earlier model (about 2 dB less loss in that model). "
            "Prior-run context only, not a new result. Model only — not proof. Lab-gated."
        ),
        example=(
            "Public fact: lower-loss fiber couplers and on-chip waveguides are a standard public goal in silicon photonics and optical packaging. "
            "Less loss leaves more power budget for the link. That direction is public."
        ),
        opts=pl_opts(
            "Include this public lower-loss coupler and waveguide direction. It is public, not yours.",
            "Leave extra loss-reduction off for now. Stay with the loss already in the baseline.",
        ),
        trade=pl_trade(
            "Include: a standard public improvement, but real loss depends on process and packaging. Lab-gated.",
            "Leave off: no extra public-loss mid gain is assumed.",
        ),
        boxes=[("Today’s\nloss", GREY), ("Lower-loss\npath", YEL), ("Public\noptics goal", BLU)],
        caption="Lower-loss coupling and waveguides are a public optics goal.",
    ),
    dict(
        code="PL9", title="More optical-store banks (generic)",
        fname="CARD-PL9-more-store-banks",
        about=(
            "Whether to pursue more optical-store banks (more capacity) as a generic lever on your already-stated optical store. "
            "“More banks / more capacity” is a public, generic direction. It is not a new store invention. Your store itself stays yours. "
            "This card adds no invention. Related family-margin card: D4."
        ),
        model=(
            "More optical-store banks (x2) was a generic lever in the earlier model. Mid winning sets needed more capacity together with lower energy per bit and other levers. "
            "Mid ceiling was about 5.0; 5.6 mid was not reached. Lab-gated. Prior-run numbers, not new results. Model only — not proof."
        ),
        example=(
            "Public fact: memory products often add more banks or ranks to raise capacity and available feed. "
            "“More banks” as a generic capacity step is public. This card does not change how your store works; it only asks whether to pursue more banks on it."
        ),
        opts=pl_opts(
            "Pursue more banks / more capacity on your already-stated store. Generic lever, lab-gated.",
            "Hold current bank / capacity settings for now.",
        ),
        trade=pl_trade(
            "Pursue: needed in mid winning sets in the earlier model, together with other levers. Lab-gated. Not a new store invention.",
            "Hold: no extra capacity mid gain is assumed. You can still change this later.",
        ),
        boxes=[("Current\nbanks", GREY), ("More banks\n(generic)", YEL), ("Your store\nstays yours", BLU)],
        caption="Generic capacity lever, public as a direction. Not a new store.",
    ),
    dict(
        code="PL10", title="Lower optical-store energy per bit (generic)",
        fname="CARD-PL10-lower-store-energy",
        about=(
            "Whether to pursue lower energy per bit on your already-stated optical store, as a generic lever. "
            "Lower energy per bit is a public, generic direction in memory and links. It is not a new store invention. "
            "Your store itself stays yours. This card adds no invention. Related family-margin card: D4."
        ),
        model=(
            "Lower optical-store energy per bit (x0.5 in that model) was a generic lever in the earlier mid winning sets, together with more capacity and other levers. "
            "Mid ceiling was about 5.0; the store’s real energy and feed are lab-gated and were not measured. Prior-run context only. Model only — not proof."
        ),
        example=(
            "Public fact: memory and storage roadmaps routinely try to cut energy per bit so more data can move in the same power budget. "
            "That generic “lower energy per bit” direction is public. This card does not add a new store mechanism."
        ),
        opts=pl_opts(
            "Pursue lower energy per bit on your already-stated store. Generic lever, lab-gated.",
            "Hold current store energy-per-bit settings for now.",
        ),
        trade=pl_trade(
            "Pursue: this was a main mid-case gate in the earlier model. Real energy per bit is unmeasured and lab-gated.",
            "Hold: no extra energy-per-bit mid gain is assumed. You can still change this later.",
        ),
        boxes=[("Current\nenergy/bit", GREY), ("Lower\nenergy/bit", YEL), ("Your store\nstays yours", BLU)],
        caption="Generic energy lever, public as a direction. Not a new store.",
    ),
]

def boxes_row(ax, items, y_mid, caption):
    n = len(items)
    gap = 16
    bw = min(220, (900 - gap * (n - 1)) / n)
    total = n * bw + (n - 1) * gap
    x0 = 540 - total / 2
    for i, (label, color) in enumerate(items):
        x = x0 + i * (bw + gap)
        g.rbox(ax, x, y_mid - 28, bw, 64, color, radius=10)
        g.txt(ax, x + bw / 2, y_mid + 4, label, 12, weight="bold")
        if i < n - 1:
            g.arrow(ax, x + bw + 2, y_mid, x + bw + gap - 2, y_mid, lw=1.6, scale=11)
    g.txt(ax, 540, y_mid - 52, caption, 12, color=MUTED)

def render(card):
    fig, ax = g.new_fig
    y = chrome(ax, card["code"], card["title"])
    y = about_box(ax, y - 6, card["about"], height=card.get("about_h", 150))
    y = model_box(ax, y - 8, card["model"], height=card.get("model_h", 132))
    # Compact public-lever outline only. Do not reuse old C/D diagrams — they overflow this tighter layout.
    if card.get("boxes"):
        g.txt(ax, 72, y - 14, "WHERE THIS SITS  (outline only)", 11, ha="left", weight="bold", color=MUTED)
        boxes_row(ax, card["boxes"], y - 58, card.get("caption", ""))
        y = y - 118
    y = example_box(ax, y - 8, card["example_kind"], card["example"], height=card.get("ex_h", 168))
    y = options_block(ax, y - 16, card["opts"], bh=112)
    y = tradeoffs_block(ax, y - 10, card["trade"], height=200)
    # Stretch the write-in box into leftover space, staying 14px above the 70px footer.
    own_top = y - 10
    footer_clear = 70 + 14
    own_h = max(96, own_top - footer_clear)
    own_box(ax, own_top, height=own_h)
    footer(ax, card["catalog"])
    path = g.save(fig, card["fname"] + ".png")
    return path

def write_md(card):
    ex_head = "Public example (public fact only — not a recommendation, not yours)" if card["example_kind"] == "public" else "No example on this card (kept hint-free)"
    opts_txt = "\n".join(f"{n}. **{t}** — {m}" for n, t, m in card["opts"])
    trade_txt = "\n".join(card["trade"])
    sealed = card.get("sealed")
    sealed_line = f"\nThe specific prompt stays in `{sealed}`. This sheet does not repeat that prompt.\n" if sealed else "\nThere is no optional design option on this card.\n"
    coverage = card.get("coverage", "")
    cov_block = f"\n{coverage}\n" if coverage else ""
    body = f"""# Card {card["code"]} — {card["title"]}

**Status:** not applied. Waiting on your decision. Example-card treatment added , 20 Nov 2026,  (Pacific Time). Nothing was auto-applied. Step 4 was not run.

**Read first.** This is a neutral choice card. It does not recommend an answer. the analysis is not an inventor. Under current US law an AI cannot be a named inventor. Any inventive contribution stays 100% yours. Inventorship and claim scope are questions for your patent attorney. If you pick an option, say it in your own words and why. You may also write your own approach, in your own words.

**Visual:** `{card["fname"]}.png` (same content, phone-friendly).

## What this decision is
{card["about"]}

## Catalog
{card.get("catalog_long") or card["catalog"]}
{sealed_line}
## What the model already showed (not a recommendation)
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
*This sheet adds no invention. Mode 600.  example-card treatment.*
"""
    path = OUT / (card["fname"] + ".md")
    path.write_text(body if body.endswith("\n") else body + "\n")
    os.chmod(path, 0o600)
    return path

def collect_cards:
    cards = []
    # C1-C6 from original open generator
    by_code = {c["code"]: c for c in g.CARDS}
    for code in ["C1", "C2", "C3", "C4", "C5", "C6"]:
        src = by_code[code]
        meta = C_META[code]
        cards.append(dict(
            code=code, title=src["title"], fname=src["fname"],
            about=src["about"], model=src["model"],
            opts=meta["opts"], trade=TRADE_STD,
            example_kind=meta["example_kind"], example=meta["example"],
            diag=meta["diag"],
            sit_label="WHERE THIS SITS  (outline only — the specific option is in the sealed file)",
            catalog="open ·  treatment · sealed prompt not repeated",
            catalog_long=src["catalog"],
            sealed=meta["sealed"],
            coverage=meta["coverage"],
        ))
    # D2-D10 from D generator (skip D1 — already answered)
    d_by = {c["code"]: c for c in d.CARDS}
    for code in ["D2", "D3", "D4", "D5", "D6", "D7", "D8", "D9", "D10"]:
        src = d_by[code]
        kind, ex = D_EXAMPLES[code]
        cards.append(dict(
            code=code, title=src["title"], fname=src["fname"],
            about=src["about"], model=src["model"],
            opts=src["opts"], trade=src["trade"],
            example_kind=kind, example=ex,
            diag=src["diag"],
            sit_label="WHERE THIS SITS  (outline only — no optional design option on this card)",
            catalog="open · family margin ·  treatment",
            catalog_long=src["catalog"],
        ))
    for pl in PL_CARDS:
        pl = dict(pl)
        pl["example_kind"] = "public"
        pl["catalog"] = "open · public levers ()"
        pl["catalog_long"] = "open · public optical / generic store levers (). These directions are public, not yours."
        pl["diag"] = None
        cards.append(pl)
    return cards

def render_index(cards):
    fig, ax = g.new_fig
    ax.add_patch(Rectangle((0, 1840), W, 80, facecolor=HEADER, edgecolor="none", zorder=2))
    g.txt(ax, 540, 1888, "YOUR DECISION MENU  ·  OPEN CARDS WITH EXAMPLES ()", 16, weight="bold", color=WHITE)
    g.txt(ax, 540, 1858, "None of these were auto-applied  —  waiting on you  ·  Step 4 was not run", 12, color="#d0d7de")
    g.txt(ax, 540, 1808, "C1–C6, D2–D10, and public-lever cards (PL1–PL10)", 20, weight="bold")
    g.rbox(ax, 48, 1688, 984, 92, CREAM, ec="#c9a227", lw=1.4, radius=12)
    g.wrapped_text(
        ax, 540, 1772,
        "Public topics include a plain real-world example (public fact only). Your own, sealed, or trade-secret topics have no example, on purpose. "
        "Neutral cards only. the analysis is not an inventor. An AI cannot be a named inventor. Inventive contribution stays 100% yours. "
        "D1 and the S-series were already answered or addressed and were not rewritten.",
        12, 940, ha="center", va="top", color="#3d3d3d", leading=1.18,
    )
    # list
    y = 1668
    g.rbox(ax, 48, 90, 984, y - 90, "#f4f6f8", ec="#d0d5db", lw=1.0, radius=14)
    row_h = 59
    yy = y - 16
    for c in cards:
        tag = "public example" if c["example_kind"] == "public" else "no example (hint-free)"
        color = "#1e4d40" if c["example_kind"] == "public" else MUTED
        g.rbox(ax, 64, yy - 50, 952, 50, WHITE, ec="#d0d5db", lw=1.0, radius=10)
        g.rbox(ax, 76, yy - 42, 70, 34, GREY, radius=8)
        g.txt(ax, 111, yy - 25, c["code"], 12, weight="bold")
        g.txt(ax, 160, yy - 18, c["title"], 13, ha="left", weight="bold")
        g.txt(ax, 160, yy - 36, f"open  ·  {tag}", 11, ha="left", color=color)
        yy -= row_h
        if yy < 160:
            break
    ax.add_patch(Rectangle((0, 0), W, 70, facecolor=HEADER, edgecolor="none", zorder=2))
    g.txt(ax, 540, 48, "How to answer: card code + 1, 2, 3, or 4, in your own words why — or write your own approach.", 11, color=WHITE)
    g.txt(ax, 540, 24, "Catalog: open  ·   treatment  ·  Adds no invention.  20 Nov 2026, Pacific Time.", 10, color="#d0d7de")
    return g.save(fig, "INDEX--OPEN-WITH-EXAMPLES.png")

def main:
    os.umask(0o077)
    cards = collect_cards
    # 16 C+D + 10 PL = 26; index list row_h 59 may overflow. Split index or shrink.
    # 26 * 59 = 1534, plus header — too many for one phone page. Make two index pages or tighter rows.
    # I'll shrink row height if needed by splitting into two index images.
    print(f"CARDS {len(cards)}")
    for c in cards:
        png = render(c)
        md = write_md(c)
        print(f"OK {c['code']} {png.name} {md.name} png={png.stat.st_size} md={md.stat.st_size}")
    # two-part index if needed
    cd_cards = [c for c in cards if c["code"].startswith(("C", "D"))]
    pl_cards = [c for c in cards if c["code"].startswith("PL")]
    idx1 = render_index_named(
        cd_cards, "INDEX--OPEN-WITH-EXAMPLES.png",
        "Open cards C1–C6 and D2–D10",
        "Public topics include a plain real-world example. Your own, sealed, or trade-secret topics have no example, on purpose. D1 and the S-series were already answered or addressed and were not rewritten.",
    )
    idx2 = render_index_named(
        pl_cards, "INDEX--PUBLIC-LEVERS.png",
        "Public-lever cards (PL1–PL10)",
        "These directions are public, not yours. Each has a plain public-fact example.",
    )
    print(f"OK INDEX {idx1.name} {idx1.stat.st_size}")
    print(f"OK INDEX {idx2.name} {idx2.stat.st_size}")

def render_index_named(cards, fname, heading, blurb):
    fig, ax = g.new_fig
    ax.add_patch(Rectangle((0, 1840), W, 80, facecolor=HEADER, edgecolor="none", zorder=2))
    g.txt(ax, 540, 1888, "YOUR DECISION MENU  ·  ", 16, weight="bold", color=WHITE)
    g.txt(ax, 540, 1858, "None of these were auto-applied  —  waiting on you  ·  Step 4 was not run", 12, color="#d0d7de")
    g.txt(ax, 540, 1808, heading, 22, weight="bold")
    g.rbox(ax, 48, 1688, 984, 92, CREAM, ec="#c9a227", lw=1.4, radius=12)
    g.wrapped_text(ax, 540, 1772, blurb + " Neutral cards only. the analysis is not an inventor. Inventive contribution stays 100% yours.",
                   13, 940, ha="center", va="top", color="#3d3d3d", leading=1.2)
    y = 1668
    g.rbox(ax, 48, 90, 984, y - 90, "#f4f6f8", ec="#d0d5db", lw=1.0, radius=14)
    row_h = 140 if len(cards) <= 10 else 59
    if len(cards) <= 10:
        row_h = 148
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
    g.txt(ax, 540, 24, "Catalog: open  ·   treatment  ·  Adds no invention.  20 Nov 2026, Pacific Time.", 10, color="#d0d7de")
    # save under fname (g.save uses name only)
    path = g.save(fig, fname)
    return path

if __name__ == "__main__":
    main

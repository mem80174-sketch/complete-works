#!/usr/bin/env python3
"""Hint-free individual card sheets (open catalog only) for project, .

No optional mechanism is drawn or recommended. Inventive contribution stays
the. AI cannot be a named inventor under current US law.
Does not contain trade-secret names or sealed option details.
"""
from __future__ import annotations

from pathlib import Path
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Rectangle, Polygon

OUT = Path(__file__).resolve.parent
W, H, DPI = 1080, 1920, 120

GREY = "#d9dde3"
YEL = "#fff3b0"
BLU = "#cfe3ff"
INK = "#222222"
EDGE = "#444444"
MUTED = "#4a5568"
HEADER = "#1f2a37"
WHITE = "#ffffff"
SOFT = "#f4f6f8"
CREAM = "#fff8e7"
FONT = "DejaVu Sans"


def new_fig:
    fig, ax = plt.subplots(figsize=(W / DPI, H / DPI), dpi=DPI)
    ax.set_xlim(0, W)
    ax.set_ylim(0, H)
    ax.set_aspect("equal")
    ax.axis("off")
    fig.patch.set_facecolor(WHITE)
    ax.set_facecolor(WHITE)
    fig.subplots_adjust(left=0, right=1, top=1, bottom=0)
    return fig, ax


def rbox(ax, x, y, w, h, fc, ec=EDGE, lw=1.8, radius=14):
    patch = FancyBboxPatch(
        (x, y), w, h,
        boxstyle=f"round,pad=0,rounding_size={radius}",
        facecolor=fc, edgecolor=ec, linewidth=lw,
        clip_on=False, mutation_aspect=1, zorder=2,
    )
    ax.add_patch(patch)
    return patch


def txt(ax, x, y, s, fs, ha="center", va="center", weight="normal", color=INK):
    ax.text(
        x, y, s, fontsize=fs, ha=ha, va=va, weight=weight,
        color=color, fontfamily=FONT, linespacing=1.28, clip_on=False, zorder=5,
    )


def arrow(ax, x1, y1, x2, y2, lw=2.2, scale=16):
    ax.add_patch(
        FancyArrowPatch(
            (x1, y1), (x2, y2),
            arrowstyle="-|>", mutation_scale=scale, lw=lw,
            color="#333333", clip_on=False, zorder=4,
            connectionstyle="arc3,rad=0",
        )
    )


def wrap_lines(text, fs, width_px):
    """Wrap by pixel-accurate average character width (dpi-aware)."""
    px_per_pt = DPI / 72.0
    char_w = fs * px_per_pt * 0.52  # conservative DejaVu Sans average
    max_chars = max(10, int(width_px / char_w))
    words = text.split
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip
        if len(trial) <= max_chars:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines or [""]


def wrapped_text(ax, x, y, text, fs, width_px, ha="center", va="top",
                 weight="normal", color=INK, leading=1.25):
    lines = wrap_lines(text, fs, width_px)
    px_per_pt = DPI / 72.0
    lh = fs * px_per_pt * leading
    if va == "top":
        y0 = y
        vas = "top"
    else:
        y0 = y + (len(lines) - 1) * lh / 2
        vas = "center"
    for i, line in enumerate(lines):
        ax.text(
            x, y0 - i * lh, line, fontsize=fs, ha=ha, va=vas,
            weight=weight, color=color, fontfamily=FONT, zorder=5, clip_on=False,
        )
    return len(lines) * lh


def save(fig, name):
    path = OUT / name
    fig.savefig(path, dpi=DPI, facecolor=WHITE)
    plt.close(fig)
    os.chmod(path, 0o600)
    return path


def chrome(ax, code, title):
    ax.add_patch(Rectangle((0, 1840), W, 80, facecolor=HEADER, edgecolor="none", zorder=2))
    txt(ax, 540, 1888, f"YOUR DECISION  ·  CARD {code}", 18, weight="bold", color=WHITE)
    txt(ax, 540, 1858, "Not applied  —  waiting on you", 13, color="#d0d7de")
    txt(ax, 540, 1798, title, 28, weight="bold")
    rbox(ax, 48, 1668, 984, 100, CREAM, ec="#c9a227", lw=1.4, radius=12)
    wrapped_text(
        ax, 540, 1758,
        "This sheet is a neutral choice card only. It does not recommend an answer. "
        "the analysis is not an inventor. Under current US law an AI cannot be a named inventor. "
        "Any inventive contribution stays 100% yours. Inventorship and claim scope are questions for your patent attorney.",
        13, 940, ha="center", va="top", color="#3d3d3d", leading=1.25,
    )
    return 1660


def model_box(ax, y_top, body, height=145):
    y = y_top - height
    rbox(ax, 48, y, 984, height, BLU, radius=12)
    txt(ax, 72, y_top - 22, "WHAT THE MODEL ALREADY SHOWED  (not a recommendation)", 12,
        ha="left", weight="bold", color="#1a3658")
    wrapped_text(ax, 540, y_top - 44, body, 15, 940, ha="center", va="top", leading=1.25)
    return y


def situation_label(ax, y):
    txt(
        ax, 72, y,
        "WHERE THIS SITS  (outline only — the specific option is in the sealed file)",
        12, ha="left", weight="bold", color=MUTED,
    )
    return y - 18


def options_block(ax, y_top, labels):
    txt(ax, 72, y_top, "YOUR OPTIONS  (pick one — none is recommended here)", 13,
        ha="left", weight="bold", color=MUTED)
    y = y_top - 16
    gap_x, gap_y = 16, 14
    bw, bh = (984 - gap_x) / 2, 128
    coords = [
        (48, y - bh),
        (48 + bw + gap_x, y - bh),
        (48, y - 2 * bh - gap_y),
        (48 + bw + gap_x, y - 2 * bh - gap_y),
    ]
    for (x, yy), (num, title, meaning) in zip(coords, labels):
        rbox(ax, x, yy, bw, bh, GREY, radius=12)
        txt(ax, x + 28, yy + bh - 28, str(num), 22, ha="center", weight="bold")
        txt(ax, x + 52, yy + bh - 28, title, 16, ha="left", weight="bold")
        wrapped_text(
            ax, x + bw / 2, yy + bh - 52, meaning, 13, bw - 24,
            ha="center", va="top", color=MUTED, leading=1.22,
        )
    return coords[2][1]


def tradeoffs_block(ax, y_top, lines, height=200):
    y = y_top - height
    rbox(ax, 48, y, 984, height, SOFT, ec="#b0b6be", lw=1.2, radius=12)
    txt(ax, 72, y_top - 22, "PLAIN TRADE-OFFS  (process only — not a pick)", 12,
        ha="left", weight="bold", color=MUTED)
    body_y = y_top - 44
    px_per_pt = DPI / 72.0
    lh = 12 * px_per_pt * 1.22
    cursor = body_y
    for line in lines:
        wrapped = wrap_lines(line, 12, 940)
        for wline in wrapped:
            ax.text(
                72, cursor, wline, fontsize=12, ha="left", va="top",
                color=INK, fontfamily=FONT, zorder=5, clip_on=False,
            )
            cursor -= lh
        cursor -= lh * 0.15
    return y


def footer(ax, catalog, sealed):
    ax.add_patch(Rectangle((0, 0), W, 70, facecolor=HEADER, edgecolor="none", zorder=2))
    txt(
        ax, 540, 48,
        "How to answer: reply with the card code and 1, 2, 3, or 4, in your own words why.",
        12, color=WHITE,
    )
    txt(
        ax, 540, 24,
        f"Catalog: {catalog}  ·  Prompt stays in the sealed file. Adds no invention. 20 Nov 2026, Pacific Time.",
        10, color="#d0d7de",
    )


OPTS_STD = [
    ("1", "Keep", "You include this option in your work. Ask counsel first: it started as an optional prompt, not your words."),
    ("2", "Drop", "You set it aside. It is not used in models or filings. The sealed prompt stays only as a record."),
    ("3", "Test later (free sim)", "No keep-or-drop yet. A later free sim can be run. That does not change claims or inventorship."),
    ("4", "Ask counsel first", "Pause until your lawyer reviews it. Safest if inventorship, secrecy, or claim scope is unclear."),
]
OPTS_HOME = [
    OPTS_STD[0], OPTS_STD[1],
    ("3", "Test at home", "No keep-or-drop yet. You can try a home check. That is not lab proof and does not change claims."),
    OPTS_STD[3],
]
OPTS_SIMNEXT = [
    OPTS_STD[0], OPTS_STD[1],
    ("3", "Simulate next", "No keep-or-drop yet. Queue a free model run. Modeling it does not make it yours or change claims."),
    OPTS_STD[3],
]
OPTS_S6 = [
    ("1", "Keep all", "Keep every set, including ones that also use sealed options. Ask counsel first."),
    ("2", "Keep only your parts", "Keep only sets that use your already-stated parts. Still worth a counsel check."),
    ("3", "Drop", "Set all 13 sets aside. They are not used in models or filings. The list stays only as a record."),
    ("4", "Ask counsel first", "Pause the whole set until your lawyer reviews it. Nothing is applied or dropped."),
]

TRADE_STD = [
    "• Keep: you adopt the option into your work. It did not come from your words, so a counsel check protects inventorship and claim scope.",
    "• Drop: the option is unused. You can still invent your own approach in the same area. The sealed record is not erased.",
    "• Test / simulate later: you wait for more information. A sim does not file, publish, or assign inventorship.",
    "• Ask counsel: nothing is applied or dropped. This is the cautious path when legal or secrecy questions are open.",
]
TRADE_S6 = [
    "• Keep all: includes sets that mix your parts with sealed optional-engineering options. That mix is why a counsel check matters.",
    "• Keep only your parts: narrower. The list was still assembled in analysis, so inventorship is still a counsel question.",
    "• Drop: none of the 13 sets are used. You can still build your own combinations later, in your own words.",
    "• Ask counsel: nothing is applied or dropped until your lawyer reviews the set.",
]


def diag_s1(ax, y_mid):
    boxes = [("Light", 80), ("Optical store", 400), ("Read-out  ?", 760)]
    for label, x in boxes:
        fc = YEL if "?" in label else GREY
        rbox(ax, x, y_mid - 50, 240, 100, fc, radius=14)
        txt(ax, x + 120, y_mid, label, 16, weight="bold")
    arrow(ax, 320, y_mid, 400, y_mid)
    arrow(ax, 640, y_mid, 760, y_mid)
    txt(ax, 540, y_mid - 80, "This card is about a read option inside the optical store.", 14, color=MUTED)


def diag_s2(ax, y_mid):
    rbox(ax, 80, y_mid + 20, 280, 90, GREY, radius=14)
    txt(ax, 220, y_mid + 65, "Write lane", 16, weight="bold")
    rbox(ax, 80, y_mid - 110, 280, 90, GREY, radius=14)
    txt(ax, 220, y_mid - 65, "Read lane", 16, weight="bold")
    rbox(ax, 520, y_mid - 70, 480, 140, YEL, radius=14)
    txt(ax, 760, y_mid + 10, "Link power  ?", 18, weight="bold")
    txt(ax, 760, y_mid - 28, "how power is shared\nbetween the lanes", 13, color=MUTED)
    arrow(ax, 360, y_mid + 65, 520, y_mid + 20)
    arrow(ax, 360, y_mid - 65, 520, y_mid - 20)
    txt(ax, 540, y_mid - 140, "This card is about a power-sharing option on the link.", 14, color=MUTED)


def diag_s3(ax, y_mid):
    rbox(ax, 300, y_mid - 120, 480, 240, SOFT, ec="#888888", radius=16)
    txt(ax, 540, y_mid + 100, "stack / pillar (outline)", 12, color=MUTED)
    rbox(ax, 500, y_mid - 90, 80, 180, YEL, radius=8)
    txt(ax, 540, y_mid, "hollow\npath\n?", 14, weight="bold")
    txt(ax, 540, y_mid - 150, "This card is about a hollow-core path option in the stack.", 14, color=MUTED)


def diag_s4(ax, y_mid):
    for i, x in enumerate((180, 420, 660)):
        rbox(ax, x, y_mid - 30, 200, 90, GREY, radius=14)
        txt(ax, x + 100, y_mid + 15, f"Ring bank {i+1}", 14, weight="bold")
    rbox(ax, 300, y_mid - 160, 480, 80, YEL, radius=14)
    txt(ax, 540, y_mid - 120, "Cooling aimed at the rings  ?", 16, weight="bold")
    arrow(ax, 400, y_mid - 80, 280, y_mid - 30)
    arrow(ax, 540, y_mid - 80, 520, y_mid - 30)
    arrow(ax, 680, y_mid - 80, 760, y_mid - 30)
    txt(ax, 540, y_mid + 80, "This card is about a ring-cooling option.", 14, color=MUTED)


def diag_s5(ax, y_mid):
    rbox(ax, 340, y_mid + 50, 400, 80, YEL, radius=14)
    txt(ax, 540, y_mid + 90, "Light source  ?", 18, weight="bold")
    for i, x in enumerate((140, 380, 620, 860)):
        rbox(ax, x - 70, y_mid - 110, 140, 80, GREY, radius=12)
        txt(ax, x, y_mid - 70, f"Pillar {i+1}", 13, weight="bold")
        arrow(ax, 540, y_mid + 50, x, y_mid - 30)
    txt(ax, 540, y_mid - 150, "This card is about a light-source option for the pillars.", 14, color=MUTED)


def diag_s6(ax, y_mid):
    rbox(ax, 80, y_mid - 90, 430, 180, BLU, radius=14)
    txt(ax, 295, y_mid + 55, "Sets using only\nyour already-stated parts", 15, weight="bold")
    txt(ax, 295, y_mid - 15, "count and details\nare in the sealed file", 13, color=MUTED)
    rbox(ax, 570, y_mid - 90, 430, 180, YEL, radius=14)
    txt(ax, 785, y_mid + 55, "Sets that also use\nsealed options (S1–S5)", 15, weight="bold")
    txt(ax, 785, y_mid - 15, "count and details\nare in the sealed file", 13, color=MUTED)
    txt(ax, 540, y_mid - 130, "13 combination sets in the mid-case sim cleared 2.8 TB/s. Two kinds of set.", 13, color=MUTED)


def diag_c1(ax, y_mid):
    tri = Polygon(
        [[200, y_mid - 80], [380, y_mid - 80], [290, y_mid + 90]],
        closed=True, facecolor=GREY, edgecolor=EDGE, lw=1.8, zorder=2,
    )
    ax.add_patch(tri)
    txt(ax, 290, y_mid - 105, "Prism", 14, weight="bold")
    rbox(ax, 560, y_mid - 70, 360, 140, YEL, radius=14)
    txt(ax, 740, y_mid + 10, "Home-test\nsetting  ?", 16, weight="bold")
    arrow(ax, 400, y_mid, 560, y_mid)
    txt(ax, 540, y_mid - 140, "This card is about a setting for the prism home test (phone as the instrument).", 13, color=MUTED)


def diag_c2(ax, y_mid):
    rbox(ax, 80, y_mid - 70, 280, 140, GREY, radius=14)
    txt(ax, 220, y_mid, "Chip /\nmemory", 16, weight="bold")
    rbox(ax, 420, y_mid - 50, 240, 100, YEL, radius=14)
    txt(ax, 540, y_mid, "Trigger  ?", 16, weight="bold")
    rbox(ax, 720, y_mid - 70, 280, 140, GREY, radius=14)
    txt(ax, 860, y_mid, "Pocket\n(your store-up)", 15, weight="bold")
    arrow(ax, 360, y_mid, 420, y_mid)
    arrow(ax, 660, y_mid, 720, y_mid)
    txt(ax, 540, y_mid - 125, "This card is about a trigger option for your pockets.", 13, color=MUTED)
    txt(ax, 540, y_mid - 150, "A related catalog question (X2) is in the private folder only.", 12, color=MUTED)


def diag_c3(ax, y_mid):
    rbox(ax, 80, y_mid - 80, 500, 160, BLU, radius=14)
    txt(ax, 330, y_mid + 40, "Your kill switch  (already yours)", 14, weight="bold")
    txt(ax, 330, y_mid - 10, "1 normal   ·   4 kill   ·   7 duress", 15)
    rbox(ax, 640, y_mid - 80, 360, 160, YEL, radius=14)
    txt(ax, 820, y_mid, "Energy\noption  ?", 16, weight="bold")
    txt(ax, 540, y_mid - 120, "This card is about an energy option tied to the kill switch. Not simulated yet.", 13, color=MUTED)


def diag_c4(ax, y_mid):
    rbox(ax, 80, y_mid - 60, 300, 120, GREY, radius=14)
    txt(ax, 230, y_mid, "Store up\n(your idea)", 15, weight="bold")
    rbox(ax, 430, y_mid - 60, 220, 120, YEL, radius=14)
    txt(ax, 540, y_mid, "When  ?", 18, weight="bold")
    rbox(ax, 700, y_mid - 60, 300, 120, GREY, radius=14)
    txt(ax, 850, y_mid, "Speed burst\n(your idea)", 15, weight="bold")
    arrow(ax, 380, y_mid, 430, y_mid)
    arrow(ax, 650, y_mid, 700, y_mid)
    txt(ax, 540, y_mid - 110, "This card is about a timing option for bursts. Not simulated yet.", 14, color=MUTED)


def diag_c5(ax, y_mid):
    rbox(ax, 64, y_mid - 90, 952, 220, SOFT, ec="#888888", lw=1.2, radius=16)
    txt(ax, 540, y_mid + 112, "one rack (outline)", 12, color=MUTED)
    for i, x in enumerate((100, 330, 560)):
        rbox(ax, x, y_mid - 40, 200, 120, GREY, radius=12)
        txt(ax, x + 100, y_mid + 20, f"Unit {i+1}", 14, weight="bold")
    rbox(ax, 800, y_mid - 50, 190, 140, YEL, radius=14)
    txt(ax, 895, y_mid + 20, "Rack-level\npocket  ?", 14, weight="bold")
    txt(ax, 540, y_mid - 125, "This card is about a rack-level pocket option. Not simulated yet.", 14, color=MUTED)


def diag_c6(ax, y_mid):
    rbox(ax, 80, y_mid - 40, 280, 120, GREY, radius=14)
    txt(ax, 220, y_mid + 20, "Your stack\n(already modeled)", 14, weight="bold")
    rbox(ax, 460, y_mid - 40, 240, 120, YEL, radius=14)
    txt(ax, 580, y_mid + 20, "Coolant\ntemp  ?", 16, weight="bold")
    rbox(ax, 800, y_mid - 40, 200, 120, GREY, radius=14)
    txt(ax, 900, y_mid + 20, "Facility\nloop", 14, weight="bold")
    arrow(ax, 360, y_mid + 20, 460, y_mid + 20)
    arrow(ax, 700, y_mid + 20, 800, y_mid + 20)
    txt(ax, 540, y_mid - 90, "This card is about a facility coolant-temperature option, given modeled heat headroom.", 13, color=MUTED)


def diag_c7(ax, y_mid):
    rbox(ax, 220, y_mid - 80, 400, 160, GREY, radius=14)
    txt(ax, 420, y_mid - 10, "Cold store\n(your PPA-2 module)", 15, weight="bold")
    rbox(ax, 200, y_mid + 70, 440, 50, YEL, radius=10)
    txt(ax, 420, y_mid + 95, "Cover option  ?", 16, weight="bold")
    txt(ax, 540, y_mid - 120, "This card is about a cover option on the cold store. The model compared hold time.", 13, color=MUTED)


CARDS = [
    dict(
        code="S1", title="Optical-memory read option",
        catalog="open · bandwidth", sealed="SEALED-STEP4B-BANDWIDTH-2026-11-20.md",
        about="This is a keep / drop / test / counsel choice about a read option for your optical memory. The specific option did not come from your words. It is an optional-engineering prompt, still undecided.",
        model="Tried alone in the free sim, worst / mid / best were 0.403 / 1.712 / 8.412 TB/s. Baseline (without this option) was 0.403 / 1.712 / 4.997 TB/s. Mid did not move; best did. Model only — not proof, and not a reason to pick it.",
        diag=diag_s1, opts=OPTS_STD, trade=TRADE_STD,
        fname="CARD-S1-optical-memory-read",
    ),
    dict(
        code="S2", title="Link power-sharing option",
        catalog="open · bandwidth", sealed="SEALED-STEP4B-BANDWIDTH-2026-11-20.md",
        about="This is a keep / drop / test / counsel choice about a power-sharing option on the read and write link. The specific option did not come from your words. It is an optional-engineering prompt, still undecided.",
        model="Tried alone in the free sim, worst / mid / best were 0.519 / 2.007 / 4.997 TB/s. Baseline was 0.403 / 1.712 / 4.997 TB/s. Worst and mid moved; best stayed at baseline. Model only — not proof, and not a reason to pick it.",
        diag=diag_s2, opts=OPTS_STD, trade=TRADE_STD,
        fname="CARD-S2-link-power-sharing",
    ),
    dict(
        code="S3", title="Hollow-core path option",
        catalog="open · bandwidth", sealed="SEALED-STEP4B-BANDWIDTH-2026-11-20.md",
        about="This is a keep / drop / test / counsel choice about a hollow-core path option in the stack. The specific option did not come from your words. It is an optional-engineering prompt, still undecided.",
        model="Tried alone in the free sim, worst / mid / best were 0.403 / 1.712 / 4.997 TB/s — the same as baseline. Alone, this option did not change the modeled data rate. Model only — not proof, and not a reason to pick or drop it.",
        diag=diag_s3, opts=OPTS_STD, trade=TRADE_STD,
        fname="CARD-S3-hollow-core-path",
    ),
    dict(
        code="S4", title="Ring-cooling option",
        catalog="open · bandwidth", sealed="SEALED-STEP4B-BANDWIDTH-2026-11-20.md",
        about="This is a keep / drop / test / counsel choice about a cooling option aimed at the ring banks. The specific option did not come from your words. It is an optional-engineering prompt, still undecided.",
        model="Tried alone in the free sim, worst / mid / best were 0.407 / 1.724 / 4.997 TB/s. Baseline was 0.403 / 1.712 / 4.997 TB/s. Mid moved slightly; best stayed at baseline. Model only — not proof, and not a reason to pick it.",
        diag=diag_s4, opts=OPTS_STD, trade=TRADE_STD,
        fname="CARD-S4-ring-cooling",
    ),
    dict(
        code="S5", title="Light-source option",
        catalog="open · bandwidth", sealed="SEALED-STEP4B-BANDWIDTH-2026-11-20.md",
        about="This is a keep / drop / test / counsel choice about a light-source option for the pillars. The specific option did not come from your words. It is an optional-engineering prompt, still undecided.",
        model="Tried alone in the free sim, worst / mid / best were 0.428 / 1.768 / 4.997 TB/s. Baseline was 0.403 / 1.712 / 4.997 TB/s. Worst and mid moved; best stayed at baseline. Model only — not proof, and not a reason to pick it.",
        diag=diag_s5, opts=OPTS_STD, trade=TRADE_STD,
        fname="CARD-S5-light-source",
    ),
    dict(
        code="S6", title="Lever-combination set (13 sets)",
        catalog="open · bandwidth", sealed="SEALED-STEP4B-BANDWIDTH-2026-11-20.md",
        about="This is a choice about 13 combination sets from the bandwidth sim that cleared 2.8 TB/s in the mid case. Some sets use only your already-stated parts; some also use sealed options S1-S5. The list itself was assembled in analysis, not from your words. Still undecided.",
        model="All 13 sets clear 2.8 TB/s in the mid case (modeled range about 2.886 to 3.737 TB/s). The exact membership of each set is only in the sealed file, so this sheet does not list them. Model only — not proof, and not a reason to pick a set.",
        diag=diag_s6, opts=OPTS_S6, trade=TRADE_S6,
        fname="CARD-S6-lever-combination-set",
    ),
    dict(
        code="C1", title="Prism home-test setting option",
        catalog="open · all-things", sealed="SEALED-STEP4B-ALLTHINGS-2026-11-20.md",
        about="This is a keep / drop / test-at-home / counsel choice about a setting for the prism home test. The specific setting did not come from your words. It is an optional-engineering prompt, still undecided.",
        model="The model used a home-test setting in the worst / mid / best setups. The prism home test remains a qualitative demo (light behavior). It does not prove data rate or memory. Not a reason to pick this setting.",
        diag=diag_c1, opts=OPTS_HOME, trade=TRADE_STD,
        fname="CARD-C1-prism-home-test-setting",
    ),
    dict(
        code="C2", title="Pocket trigger option",
        catalog="open · all-things  ·  see also private X2",
        sealed="SEALED-STEP4B-ALLTHINGS-2026-11-20.md",
        about="This is a keep / drop / test / counsel choice about a trigger option for your store-up / speed-burst pockets. The specific option did not come from your words. Still undecided. A related catalog question is private card X2 (not decided here).",
        model="The mid and best burst picks in the model used a trigger option. Burst is extra speed for a short time; the cycle average never beat sustained (energy balance, no free speed). Model only — not proof, and not a reason to pick it.",
        diag=diag_c2, opts=OPTS_STD, trade=TRADE_STD,
        fname="CARD-C2-pocket-trigger",
    ),
    dict(
        code="C3", title="Kill-switch energy option",
        catalog="open · all-things", sealed="SEALED-STEP4B-ALLTHINGS-2026-11-20.md",
        about="This is a keep / drop / simulate-next / counsel choice about an energy option tied to your kill switch (your codes 1 / 4 / 7 stay yours either way). The specific option did not come from your words. Still undecided.",
        model="Not simulated yet. Choosing simulate next would only queue a free model run. That does not change claims and does not make the option yours.",
        diag=diag_c3, opts=OPTS_SIMNEXT, trade=TRADE_STD,
        fname="CARD-C3-kill-switch-energy",
    ),
    dict(
        code="C4", title="Burst timing option",
        catalog="open · all-things", sealed="SEALED-STEP4B-ALLTHINGS-2026-11-20.md",
        about="This is a keep / drop / simulate-next / counsel choice about a timing option for your store-up / speed-burst idea (the pocket idea itself is already yours). The specific timing option did not come from your words. Still undecided.",
        model="Not simulated yet. Choosing simulate next would only queue a free model run. That does not change claims and does not make the option yours.",
        diag=diag_c4, opts=OPTS_SIMNEXT, trade=TRADE_STD,
        fname="CARD-C4-burst-timing",
    ),
    dict(
        code="C5", title="Rack pocket option",
        catalog="open · all-things", sealed="SEALED-STEP4B-ALLTHINGS-2026-11-20.md",
        about="This is a keep / drop / simulate-next / counsel choice about a rack-level pocket option. Your pocket idea is already yours; this card is only about a rack-level arrangement that did not come from your words. Still undecided.",
        model="Not simulated yet. Choosing simulate next would only queue a free model run. That does not change claims and does not make the option yours.",
        diag=diag_c5, opts=OPTS_SIMNEXT, trade=TRADE_STD,
        fname="CARD-C5-rack-pocket",
    ),
    dict(
        code="C6", title="Coolant temperature option",
        catalog="open · improve pass", sealed="SEALED-STEP4B-IMPROVE--2026-11-20.md",
        about="This is a keep / drop / test / counsel choice about a facility coolant-temperature option, given the heat headroom in the maxed-stack model. Public industry classes for warmer coolant already exist. The specific setting did not come from your words. Still undecided.",
        model="The maxed-stack model shows large temperature headroom to typical device limits. Facility-energy savings were not modeled (that would need climate data). This is not a reason to pick a temperature. The exact setting is only in the sealed file.",
        diag=diag_c6, opts=OPTS_STD, trade=TRADE_STD,
        fname="CARD-C6-coolant-temperature",
    ),
    dict(
        code="C7", title="Cold-store cover option",
        catalog="open · improve pass", sealed="SEALED-STEP4B-IMPROVE--2026-11-20.md",
        about="This is a keep / drop / test / counsel choice about a cover option on your cold-store module. The specific cover did not come from your words. It is an optional-engineering prompt, still undecided.",
        model="The improve-pass model compared hold time for a public foam, your existing cover, and this sealed cover option. The sealed option lasted longer in the model; seams limit the gain in the worst case. Model only — not proof, and not a reason to pick it. The exact cover is only in the sealed file.",
        diag=diag_c7, opts=OPTS_STD, trade=TRADE_STD,
        fname="CARD-C7-cold-store-cover",
    ),
]


def render_card(c):
    fig, ax = new_fig
    y = chrome(ax, c["code"], c["title"])
    about_h = 180
    y2 = y - 8 - about_h
    rbox(ax, 48, y2, 984, about_h, SOFT, ec="#b0b6be", lw=1.2, radius=12)
    txt(ax, 72, y - 28, "WHAT THIS DECISION IS", 12, ha="left", weight="bold", color=MUTED)
    wrapped_text(ax, 540, y - 48, c["about"], 15, 940, ha="center", va="top", leading=1.25)
    y3 = model_box(ax, y2 - 12, c["model"], height=200)
    situation_label(ax, y3 - 18)
    diag_top = y3 - 36
    diag_bottom = 820
    mid = (diag_top + diag_bottom) / 2
    c["diag"](ax, mid)
    y4 = options_block(ax, 800, c["opts"])
    tradeoffs_block(ax, y4 - 16, c["trade"], height=200)
    footer(ax, c["catalog"], c["sealed"])
    return save(fig, c["fname"] + ".png")


MD_HEAD = (
    "# Card {code} — {title}\n\n"
    "**Status:** not applied. Waiting on your decision. 20 Nov 2026, Pacific Time.\n\n"
    "**Read first.** This is a neutral choice card. It does not recommend an answer. "
    "the analysis is not an inventor. Under current US law an AI cannot be a named inventor. "
    "Any inventive contribution stays 100% yours. Inventorship and claim scope are questions "
    "for your patent attorney. If you pick an option, say it in your own words and why.\n\n"
    "**Visual:** `{fname}.png` (same content, phone-friendly).\n\n"
    "## What this decision is\n"
    "{about}\n\n"
    "## Catalog\n"
    "{catalog}\n\n"
    "The specific prompt stays in `{sealed}`. This sheet does not repeat that prompt.\n\n"
    "## What the model already showed (not a recommendation)\n"
    "{model}\n\n"
    "## Your options\n"
    "{opts_md}\n\n"
    "## Plain trade-offs (process only — not a pick)\n"
    "{trade_md}\n\n"
    "## How to answer\n"
    "Reply with **{code}** and **1, 2, 3, or 4**, in your own words why. Nothing is applied until you do.\n\n"
    "---\n"
    "*This sheet adds no invention. Mode 600.*\n"
)


def opts_to_md(opts):
    return "\n".join(f"{num}. **{title}** — {meaning}" for num, title, meaning in opts)


def write_md(c):
    text = MD_HEAD.format(
        code=c["code"], title=c["title"], fname=c["fname"],
        about=c["about"], catalog=c["catalog"], sealed=c["sealed"],
        model=c["model"],
        opts_md=opts_to_md(c["opts"]),
        trade_md="\n".join(c["trade"]),
    )
    path = OUT / (c["fname"] + ".md")
    path.write_text(text)
    os.chmod(path, 0o600)
    return path


def render_index:
    fig, ax = new_fig
    ax.add_patch(Rectangle((0, 1840), W, 80, facecolor=HEADER, edgecolor="none", zorder=2))
    txt(ax, 540, 1888, "YOUR DECISION MENU  ·  OPEN CARDS", 18, weight="bold", color=WHITE)
    txt(ax, 540, 1858, "None of these were auto-applied  —  all waiting on you", 13, color="#d0d7de")
    txt(ax, 540, 1798, "What you still get to decide", 28, weight="bold")
    rbox(ax, 48, 1678, 984, 86, CREAM, ec="#c9a227", lw=1.4, radius=12)
    wrapped_text(
        ax, 540, 1756,
        "No card was applied for you. Each one is a real design or legal choice, so applying it could affect inventorship or claim scope. "
        "the analysis is not an inventor. An AI cannot be a named inventor under current US law. Inventive contribution stays 100% yours. "
        "Private cards (TC1, TC2, X2) live only in the private folder.",
        13, 940, ha="center", va="top", color="#3d3d3d", leading=1.25,
    )
    rows = [
        ("S1", "Optical-memory read option", "bandwidth"),
        ("S2", "Link power-sharing option", "bandwidth"),
        ("S3", "Hollow-core path option", "bandwidth"),
        ("S4", "Ring-cooling option", "bandwidth"),
        ("S5", "Light-source option", "bandwidth"),
        ("S6", "Lever-combination set (13 sets)", "bandwidth"),
        ("C1", "Prism home-test setting option", "all-things"),
        ("C2", "Pocket trigger option  (+ private X2)", "all-things"),
        ("C3", "Kill-switch energy option", "all-things · not simulated yet"),
        ("C4", "Burst timing option", "all-things · not simulated yet"),
        ("C5", "Rack pocket option", "all-things · not simulated yet"),
        ("C6", "Coolant temperature option", "improve pass"),
        ("C7", "Cold-store cover option", "improve pass"),
    ]
    # Disclaimer bottom is 1678. List must start fully below that.
    y = 1668
    row_h = 118
    list_bottom = 90
    rbox(ax, 48, list_bottom, 984, y - list_bottom, SOFT, ec="#b0b6be", lw=1.2, radius=12)
    for i, (code, title, cat) in enumerate(rows):
        yy = y - 14 - i * row_h - 100
        rbox(ax, 70, yy, 940, 100, WHITE, ec="#c5cad1", lw=1.0, radius=10)
        rbox(ax, 86, yy + 24, 90, 52, GREY, radius=8)
        txt(ax, 131, yy + 50, code, 16, weight="bold")
        txt(ax, 200, yy + 64, title, 17, ha="left", weight="bold")
        txt(ax, 200, yy + 34, cat, 12, ha="left", color=MUTED)
    footer(ax, "open cards only", "the matching SEALED-STEP4B file")
    return save(fig, "INDEX-OPEN-CARDS.png")


def main:
    for c in CARDS:
        png = render_card(c)
        md = write_md(c)
        print(f"OK {c['code']} {png.name} {md.name}")
    idx = render_index
    print(f"OK INDEX {idx.name}")


if __name__ == "__main__":
    main

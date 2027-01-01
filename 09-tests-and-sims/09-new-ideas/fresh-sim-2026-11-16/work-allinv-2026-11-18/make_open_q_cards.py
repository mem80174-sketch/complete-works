#!/usr/bin/env python3
"""Hint-free open-question cards for project. Problem only; the parts are '?'."""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Rectangle
from PIL import Image

OUT = Path("/workspace/legal/09-new-ideas/fresh-sim-2026-11-16/visuals-open-2026-11-18")
W, H, DPI = 1080, 1920, 100

GREY = "#d9dde3"
YEL = "#fff3b0"
BLU = "#cfe3ff"
INK = "#222222"
EDGE = "#444444"
MUTED = "#4a5568"
HEADER = "#1f2a37"
WHITE = "#ffffff"
SOFT = "#f4f6f8"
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


def rbox(ax, x, y, w, h, fc, ec=EDGE, lw=2.0, radius=16):
    patch = FancyBboxPatch(
        (x, y), w, h,
        boxstyle=f"round,pad=0,rounding_size={radius}",
        facecolor=fc, edgecolor=ec, linewidth=lw,
        clip_on=False, mutation_aspect=1, zorder=2,
    )
    ax.add_patch(patch)
    return patch


def txt(ax, x, y, s, fs, ha="center", va="center", weight="normal",
        style="normal", color=INK):
    ax.text(
        x, y, s, fontsize=fs, ha=ha, va=va, weight=weight, style=style,
        color=color, fontfamily=FONT, linespacing=1.28, clip_on=False, zorder=5,
    )


def arrow(ax, x1, y1, x2, y2, lw=2.6, scale=22):
    ax.add_patch(
        FancyArrowPatch(
            (x1, y1), (x2, y2),
            arrowstyle="-|>", mutation_scale=scale, lw=lw,
            color="#333333", clip_on=False, zorder=4,
            connectionstyle="arc3,rad=0",
        )
    )


def header(ax, num, title):
    ax.add_patch(Rectangle((0, 1848), W, 72, facecolor=HEADER, edgecolor="none", zorder=2))
    txt(ax, 540, 1884, f"OPEN QUESTION {num}", 18, weight="bold", color=WHITE)
    txt(ax, 540, 1780, title, 36, weight="bold")


def given(ax, y_top, body, height):
    y = y_top - height
    rbox(ax, 64, y, 952, height, BLU, radius=18)
    txt(ax, 88, y_top - 34, "ALREADY SETTLED", 13, ha="left", weight="bold", color="#1a3658")
    txt(ax, 540, y + height / 2 - 10, body, 20)
    return y


def section_label(ax, y, label):
    txt(ax, 64, y, label, 14, ha="left", va="center", weight="bold", color=MUTED)


def footer(ax, question, y=100):
    txt(ax, 540, y, question, 20, style="italic")


def answer_box(ax, y, label, height=200):
    """Yellow answer box sitting on y (bottom). Returns top."""
    rbox(ax, 170, y, 740, height, YEL, radius=22, lw=2.4)
    txt(ax, 540, y + height - 48, label, 18, color=MUTED)
    txt(ax, 540, y + height / 2 - 18, "?", 72, weight="bold")
    return y + height


def save(fig, name):
    path = OUT / name
    fig.savefig(path, dpi=DPI, facecolor=WHITE, edgecolor="none", pad_inches=0)
    plt.close(fig)
    return path



def card_q1:
    fig, ax = new_fig
    header(ax, 1, "Split limit")
    y = given(
        ax, 1710,
        "Your chip splits a number that's too big\n"
        "into equal parts so it fits.",
        200,
    )

    section_label(ax, y - 50, "EXAMPLE OF THE SITUATION")
    by = y - 230
    rbox(ax, 64, by, 280, 130, GREY, radius=16)
    txt(ax, 204, by + 65, "64-bit\nvalue", 22, weight="bold")
    arrow(ax, 360, by + 65, 430, by + 65)
    parts_x = [448, 588, 728, 868]
    for x in parts_x:
        rbox(ax, x, by, 124, 130, GREY, radius=12)
        txt(ax, x + 62, by + 65, "16-bit\npart", 15, weight="bold")
    txt(
        ax, 540, by - 44,
        "A 64-bit value going into a 16-bit slot makes 4 equal parts.",
        17, color=MUTED,
    )

    section_label(ax, by - 120, "THE OPEN CASE")
    oy = by - 310
    rbox(ax, 64, oy, 400, 150, GREY, radius=16)
    txt(ax, 264, oy + 75, "1,000,000-bit\nvalue", 24, weight="bold")
    arrow(ax, 484, oy + 75, 560, oy + 75)
    rbox(ax, 580, oy, 436, 150, YEL, radius=16)
    txt(ax, 798, oy + 75, "?\nequal parts", 28, weight="bold")

    txt(ax, 540, 680, "What is the most equal parts\na too-big value can split into?", 24, weight="bold")
    answer_box(ax, 390, "The cap is", 200)
    footer(ax, "What is the most equal parts it can split into?")
    return save(fig, "open-q1.png")


def card_q2:
    fig, ax = new_fig
    header(ax, 2, "Optimal size")
    y = given(
        ax, 1710,
        "When a number is too small for the format,\n"
        'your chip grows it to "optimal size."',
        200,
    )

    section_label(ax, y - 50, "EXAMPLE OF THE SITUATION")

    # Situation only: a small value sitting in a larger format. Not a growth path.
    slot_y = y - 380
    rbox(ax, 120, slot_y, 840, 260, SOFT, ec="#888888", lw=2.0, radius=18)
    txt(ax, 540, slot_y + 220, "the format (example)", 16, color=MUTED)
    txt(ax, 540, slot_y + 178, "This example format can hold 8 bits, or 16 bits, or 32 bits.", 17, color=MUTED)
    # small value tucked at the left of the slot, showing it is too small
    rbox(ax, 170, slot_y + 40, 220, 110, GREY, radius=14)
    txt(ax, 280, slot_y + 95, "3-bit\nvalue", 20, weight="bold")
    txt(ax, 680, slot_y + 95, "The 3-bit value is\ntoo small for this format.", 17, color=MUTED)

    txt(ax, 540, slot_y - 80, "It grows to optimal size.", 20, color=MUTED)
    arrow(ax, 540, slot_y - 110, 540, slot_y - 160)

    qy = slot_y - 330
    rbox(ax, 290, qy, 500, 160, YEL, radius=18)
    txt(ax, 540, qy + 80, "?", 64, weight="bold")

    txt(ax, 540, 520, "What size does a too-small\nvalue grow to?", 24, weight="bold")
    answer_box(ax, 240, "Optimal size is", 180)
    footer(ax, "When a value is too small for the format, what size does it grow to?")
    return save(fig, "open-q2.png")


def card_q3:
    fig, ax = new_fig
    header(ax, 3, "Divide by zero")
    y = given(
        ax, 1710,
        "Your chip does exact add, subtract,\n"
        "multiply, and divide by 0 and by 1.",
        200,
    )

    section_label(ax, y - 55, "THE CASE")
    cy = y - 250
    rbox(ax, 200, cy, 680, 160, GREY, radius=18)
    txt(ax, 540, cy + 80, "7  ÷  0", 48, weight="bold")

    section_label(ax, cy - 70, "FACT ABOUT TODAY'S CHIPS   ·   not a suggestion")
    fy = cy - 250
    rbox(ax, 64, fy, 952, 150, SOFT, ec="#888888", radius=16)
    txt(ax, 540, fy + 75, "Today's chips give  “infinity”  or  “not a number.”", 20)

    txt(ax, 540, 800, "What does your chip give for 7 ÷ 0?", 24, weight="bold")
    answer_box(ax, 460, "YOUR chip gives", 240)
    footer(ax, "What does your chip give for 7 ÷ 0?")
    return save(fig, "open-q3.png")


def card_q4:
    fig, ax = new_fig
    header(ax, 4, "Compare, jump, and wait")
    y = given(
        ax, 1710,
        "Math, load, and store are already covered.",
        170,
    )

    section_label(ax, y - 50, "WHAT EACH ONE DOES TODAY   ·   examples of the situation, not answers")

    top = y - 90
    col_x = [64, 250, 700]
    col_w = [186, 450, 316]
    hdr_h = 88
    rbox(ax, col_x[0], top - hdr_h, col_w[0], hdr_h, HEADER, ec=HEADER, radius=10)
    rbox(ax, col_x[1], top - hdr_h, col_w[1], hdr_h, HEADER, ec=HEADER, radius=10)
    rbox(ax, col_x[2], top - hdr_h, col_w[2], hdr_h, HEADER, ec=HEADER, radius=10)
    txt(ax, col_x[0] + col_w[0] / 2, top - hdr_h / 2, "Command", 16, weight="bold", color=WHITE)
    txt(ax, col_x[1] + col_w[1] / 2, top - hdr_h / 2, "What it does today", 16, weight="bold", color=WHITE)
    txt(ax, col_x[2] + col_w[2] / 2, top - hdr_h / 2, "YOUR chip\nturns it into", 15, weight="bold", color=WHITE)

    rows = [
        ("compare", "checks if a > b"),
        ("jump", "goes to another\nline of code"),
        ("wait", "pauses until other\nunits finish"),
    ]
    row_h = 230
    y_row = top - hdr_h - 20
    last_bottom = y_row
    for name, today in rows:
        y_row -= row_h
        box_h = row_h - 18
        rbox(ax, col_x[0], y_row, col_w[0], box_h, GREY, radius=12)
        rbox(ax, col_x[1], y_row, col_w[1], box_h, GREY, radius=12)
        rbox(ax, col_x[2], y_row, col_w[2], box_h, YEL, radius=12)
        mid = y_row + box_h / 2
        txt(ax, col_x[0] + col_w[0] / 2, mid, name, 22, weight="bold")
        txt(ax, col_x[1] + col_w[1] / 2, mid, today, 20)
        txt(ax, col_x[2] + col_w[2] / 2, mid, "?", 54, weight="bold")
        last_bottom = y_row

    footer(ax, "What do compare, jump, and wait turn into on your chip?", y=last_bottom - 90)
    return save(fig, "open-q4.png")


def card_q5:
    fig, ax = new_fig
    header(ax, 5, "Whose cloud server?")
    y = given(
        ax, 1710,
        "Your chip stores to memory plus a cloud server,\n"
        "and can load from there.",
        200,
    )

    section_label(ax, y - 48, "THE PATH")

    chip_h = 130
    chip_y = y - 48 - 30 - chip_h  # bottom of chip
    rbox(ax, 310, chip_y, 460, chip_h, GREY, radius=16)
    txt(ax, 540, chip_y + chip_h / 2, "YOUR chip", 26, weight="bold")

    # Junction well below the chip; box tops well below the junction
    jx, jy = 540, chip_y - 55
    arrow(ax, 540, chip_y, jx, jy, scale=18)
    txt(ax, 710, (chip_y + jy) / 2, "store  /  load", 15, color=MUTED)
    ax.add_patch(plt.Circle((jx, jy), 7, facecolor="#333333", edgecolor="none", zorder=5, clip_on=False))

    mem_w = cloud_w = 400
    box_h = 150
    mem_x, cloud_x = 80, 600
    # 100 px of vertical travel from junction to box tops
    dest_top = jy - 100
    dest_y = dest_top - box_h
    arrow(ax, jx, jy, mem_x + mem_w / 2, dest_top, scale=20)
    arrow(ax, jx, jy, cloud_x + cloud_w / 2, dest_top, scale=20)

    rbox(ax, mem_x, dest_y, mem_w, box_h, GREY, radius=16)
    txt(ax, mem_x + mem_w / 2, dest_y + box_h / 2, "memory", 24, weight="bold")
    rbox(ax, cloud_x, dest_y, cloud_w, box_h, GREY, radius=16)
    txt(ax, cloud_x + cloud_w / 2, dest_y + box_h / 2, "cloud server", 24, weight="bold")

    own_h = 150
    own_y = dest_y - 70 - own_h
    arrow(ax, cloud_x + cloud_w / 2, dest_y, cloud_x + cloud_w / 2, own_y + own_h, scale=20)
    rbox(ax, cloud_x, own_y, cloud_w, own_h, YEL, radius=16)
    txt(ax, cloud_x + cloud_w / 2, own_y + 112, "owner", 16, color=MUTED)
    txt(ax, cloud_x + cloud_w / 2, own_y + 58, "?", 52, weight="bold")

    section_label(ax, own_y - 50, "KINDS OF OWNERS THAT EXIST")
    txt(ax, 540, own_y - 86, "examples of the situation, not picks", 15, color=MUTED, style="italic")
    kind_y = own_y - 200
    rbox(ax, 64, kind_y, 952, 90, SOFT, ec="#888888", radius=14)
    txt(ax, 540, kind_y + 45, "A cloud can be run by the user, the buyer, or a third party.", 18)

    txt(ax, 540, 400, "Who runs this cloud server?", 24, weight="bold")
    answer_box(ax, 210, "The owner is", 140)
    footer(ax, "Whose cloud server is it?", y=120)
    return save(fig, "open-q5.png")


def card_q6:
    fig, ax = new_fig
    header(ax, 6, "What does each layer filter?")
    y = given(
        ax, 1710,
        "Layers go from the top down in this order:\n"
        "5, 6, 4, 1, 2, 3  (top is most important),\n"
        "plus a quick-dump layer. The layers act as filters.",
        200,
    )

    section_label(ax, y - 40, "EXAMPLE OF THE SITUATION")

    incoming_cx = 374
    inc_y = y - 130
    rbox(ax, incoming_cx - 150, inc_y, 300, 68, GREY, radius=12)
    txt(ax, incoming_cx, inc_y + 34, "a bad value", 18, weight="bold")
    txt(ax, 820, inc_y + 34, "comes in from the top.\n? marks where it gets caught.", 16, color=MUTED)

    layers = [
        ("5", "runtime / driver"),
        ("6", "hardware"),
        ("4", "compiler"),
        ("1", "apps"),
        ("2", "libraries"),
        ("3", "language"),
    ]
    row_h = 118
    y_row = inc_y - 28
    arrow(ax, incoming_cx, inc_y, incoming_cx, y_row - row_h + (row_h - 12) + 2, scale=16)

    for num, name in layers:
        y_row -= row_h
        box_h = row_h - 12
        rbox(ax, 64, y_row, 620, box_h, GREY, radius=12)
        rbox(ax, 82, y_row + 20, 70, box_h - 40, BLU, radius=10, lw=1.4)
        txt(ax, 117, y_row + box_h / 2, num, 22, weight="bold")
        txt(ax, 400, y_row + box_h / 2, name, 22, weight="bold")
        rbox(ax, 704, y_row, 312, box_h, YEL, radius=12)
        txt(ax, 860, y_row + box_h / 2 + 16, "?", 28, weight="bold")
        txt(ax, 860, y_row + box_h / 2 - 22, "filters out", 15, color=MUTED)

    gap_mid = y_row - 36
    txt(ax, 64, gap_mid, "ALSO", 13, ha="left", weight="bold", color=MUTED)
    box_h = row_h - 12
    y_row = gap_mid - 22 - box_h
    rbox(ax, 64, y_row, 620, box_h, GREY, radius=12)
    txt(ax, 374, y_row + box_h / 2, "quick-dump", 22, weight="bold")
    rbox(ax, 704, y_row, 312, box_h, YEL, radius=12)
    txt(ax, 860, y_row + box_h / 2 + 16, "?", 28, weight="bold")
    txt(ax, 860, y_row + box_h / 2 - 22, "filters out", 15, color=MUTED)

    footer(ax, "What does each layer filter out?", y=max(90, y_row - 80))
    return save(fig, "open-q6.png")


def main:
    paths = [card_q1, card_q2, card_q3, card_q4, card_q5, card_q6]
    for p in paths:
        im = Image.open(p)
        print(f"{p.name}: {im.size[0]}x{im.size[1]} {im.mode} {p.stat.st_size} bytes")


if __name__ == "__main__":
    main

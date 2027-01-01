#!/usr/bin/env python3
"""Patent-style black-and-white figures for the project prism optical stack concept.
Private. Not for filing or publication as-is."""

import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Rectangle, Polygon, Circle, FancyArrowPatch, Arc
from matplotlib.lines import Line2D
import matplotlib.patheffects as pe

OUT = os.path.dirname(os.path.abspath(__file__))

# Style
INK = "black"
BG = "white"
LW = 1.15
LW_THIN = 0.8
LW_DASH = 0.9
FS = 8.5
FS_SMALL = 7.2
FS_FIG = 11


def _setup(fig, ax, xlim, ylim):
    ax.set_xlim(*xlim)
    ax.set_ylim(*ylim)
    ax.set_aspect("equal")
    ax.axis("off")
    fig.patch.set_facecolor(BG)
    ax.set_facecolor(BG)


def _lead(ax, x, y, tx, ty, text, ha="left", va="center", fs=FS):
    ax.plot([x, tx], [y, ty], color=INK, lw=0.7)
    ax.plot(x, y, "o", color=INK, ms=2.0, zorder=6)
    ax.text(tx, ty, text, fontsize=fs, ha=ha, va=va, color=INK,
            fontweight="medium",
            bbox=dict(boxstyle="round,pad=0.12", facecolor="white", edgecolor="none", alpha=0.92))


def _figlabel(ax, text, x, y):
    ax.text(x, y, text, fontsize=FS_FIG, fontweight="bold", ha="right", va="bottom", color=INK)


def fig1:
    fig, ax = plt.subplots(figsize=(7.2, 9.4))
    _setup(fig, ax, (0.0, 10.2), (-0.15, 13.15))

    # Dimensions
    xL, xR = 2.15, 7.55
    die_h = 0.78
    gap = 0.07
    n_dies = 8
    y0 = 2.35  # bottom of lowest memory die
    # base / interface
    base_y0, base_y1 = 0.85, 2.15
    ax.add_patch(Rectangle((xL, base_y0), xR - xL, base_y1 - base_y0,
                           fill=False, lw=LW, edgecolor=INK, zorder=2))
    ax.text(3.15, 1.12, "100", fontsize=FS, ha="center", va="center", color=INK)

    # source 110 in the base, under the optical column
    col_x = 5.55
    src_w, src_h = 0.85, 0.55
    ax.add_patch(Rectangle((col_x - src_w / 2, 1.20), src_w, src_h,
                           fill=False, lw=LW, edgecolor=INK, zorder=3))
    # simple emitter chevron
    ax.plot([col_x - 0.22, col_x, col_x + 0.22], [1.32, 1.58, 1.32], color=INK, lw=1.0)
    ax.plot([col_x, col_x], [1.58, 1.68], color=INK, lw=1.0)
    ax.annotate("", xy=(col_x, 2.28), xytext=(col_x, 1.78),
                arrowprops=dict(arrowstyle="-|>", color=INK, lw=1.15, mutation_scale=9))

    # memory dies 201..208
    prisms = []
    die_ys = []
    for i in range(n_dies):
        yb = y0 + i * (die_h + gap)
        yt = yb + die_h
        die_ys.append((yb, yt))
        ax.add_patch(Rectangle((xL, yb), xR - xL, die_h,
                               fill=False, lw=LW, edgecolor=INK, zorder=2))
        # layer number on the left inside the die
        layer_no = 201 + i
        if i in (0, n_dies - 1, 3):
            ax.text(xL + 0.18, (yb + yt) / 2, str(layer_no), fontsize=FS_SMALL,
                    ha="left", va="center", color=INK)
        # prism 210 in the optical column: a small right-triangle / wedge
        py = yb + 0.16
        ph = die_h - 0.32
        pw = 0.55
        # wedge pointing up-right, sitting in the column
        tri = Polygon([
            (col_x - 0.22, py),
            (col_x + pw, py),
            (col_x - 0.22, py + ph),
        ], closed=True, fill=False, lw=LW_THIN, edgecolor=INK, zorder=4)
        ax.add_patch(tri)
        prisms.append((col_x - 0.22, py, pw, ph))
        # small detector box on the right of the prism (tapped light)
        dx = col_x + pw + 0.12
        dy = py + ph * 0.15
        ax.add_patch(Rectangle((dx, dy), 0.32, 0.28,
                               fill=False, lw=LW_THIN, edgecolor=INK, zorder=4))
        # short tick from prism to detector
        ax.plot([col_x + pw - 0.02, dx], [py + 0.08, dy + 0.08], color=INK, lw=0.7)

    # vertical free-space / optical column 120: light dashed channel around the axis
    col_top = die_ys[-1][1] + 0.15
    ax.plot([col_x, col_x], [2.28, col_top], color=INK, lw=0.7, ls=(0, (1.6, 1.2)), zorder=1)
    # column window edges
    ax.plot([col_x - 0.42, col_x - 0.42], [2.15, col_top], color=INK, lw=0.6, ls=(0, (3, 1.8)), zorder=1)
    ax.plot([col_x + 0.85, col_x + 0.85], [2.15, col_top], color=INK, lw=0.6, ls=(0, (3, 1.8)), zorder=1)
    # upward light arrows at a few heights
    for ymid in (3.4, 5.9, 8.4):
        ax.annotate("", xy=(col_x, ymid + 0.28), xytext=(col_x, ymid),
                    arrowprops=dict(arrowstyle="-|>", color=INK, lw=1.0, mutation_scale=8))

    # metal power / ground 130 (dashed verticals on the left)
    for px in (2.55, 2.85):
        ax.plot([px, px], [base_y0 + 0.08, die_ys[-1][1] - 0.08],
                color=INK, lw=1.05, ls=(0, (2.0, 1.3)), zorder=1)

    # top latching storage 300 — a bar of cells above the top die, slightly to the right
    top_y = die_ys[-1][1]
    cell_y = top_y + 0.55
    cell_h = 0.55
    n_cells = 5
    cell_w = 0.48
    gapc = 0.12
    total_w = n_cells * cell_w + (n_cells - 1) * gapc
    cell_x0 = col_x - 0.15
    # housing
    ax.add_patch(Rectangle((cell_x0 - 0.18, cell_y - 0.18),
                           total_w + 0.36, cell_h + 0.36,
                           fill=False, lw=LW, edgecolor=INK, zorder=3))
    for j in range(n_cells):
        cx = cell_x0 + j * (cell_w + gapc)
        ax.add_patch(Rectangle((cx, cell_y), cell_w, cell_h,
                               fill=False, lw=LW_THIN, edgecolor=INK, zorder=4))
        # small latch mark (cross-coupled loops suggestion: two dots)
        ax.plot(cx + cell_w / 2, cell_y + cell_h / 2, "o", color=INK, ms=2.2, fillstyle="none", mew=0.8)
    # optical feed from top of column into the housing
    ax.annotate("", xy=(cell_x0 - 0.02, cell_y + cell_h / 2),
                xytext=(col_x, col_top),
                arrowprops=dict(arrowstyle="-|>", color=INK, lw=1.0, mutation_scale=8))

    # Lead lines (placed in open space)
    # 100 base
    _lead(ax, 3.15, 0.98, 0.35, 0.55, "100  base / interface die", ha="left", va="center")
    # 110 source
    _lead(ax, col_x - src_w / 2, 1.35, 0.35, 1.55, "110  single source\n(base, fires upward)", ha="left", va="center")
    # 120 optical path
    _lead(ax, col_x + 0.85, 6.55, 8.05, 6.55, "120  free-space\noptical path", ha="left", va="center")
    # 130 power
    _lead(ax, 2.55, 4.15, 0.35, 4.15, "130  power / ground\n(metal, remains)", ha="left", va="center")
    # 201 bottom memory
    _lead(ax, xL, y0 + die_h / 2, 0.35, 2.85, "201  memory die\n(lowest layer)", ha="left", va="center")
    # 208 top memory
    _lead(ax, xL, die_ys[-1][0] + die_h / 2, 0.35, 9.55, "208  memory die\n(top layer, example)", ha="left", va="center")
    # 210 prism (use a mid layer)
    mid_i = 3
    mid_y = die_ys[mid_i][0] + 0.40
    _lead(ax, col_x + 0.18, mid_y, 8.05, 5.15, "210  per-layer\nangled prism", ha="left", va="center")
    # 220 detector on the die just below, to avoid overlapping 210
    det_i = 2
    _lead(ax, col_x + 0.55 + 0.32 + 0.12, die_ys[det_i][0] + 0.30, 8.05, 4.15,
          "220  layer detector\n(implementation option)", ha="left", va="center")
    # 300 top storage
    _lead(ax, cell_x0 + total_w + 0.18, cell_y + cell_h + 0.18, 8.05, 11.85,
          "300  latching storage\n(top layers; holds\nuntil changed)", ha="left", va="center")
    # 306 a cell
    last_cx = cell_x0 + (n_cells - 1) * (cell_w + gapc) + cell_w
    _lead(ax, last_cx, cell_y + cell_h / 2, 8.05, 10.85,
          "306  latch cell", ha="left", va="center")

    # Caption block at bottom right
    _figlabel(ax, "FIG. 1", 9.95, 0.05)
    ax.text(5.0, 12.85, "Stacked memory device  —  side view  (example, 8 layers shown)",
            fontsize=8.2, ha="center", va="center", color=INK)

    fig.tight_layout(pad=0.15)
    for ext in ("png", "svg"):
        fig.savefig(os.path.join(OUT, f"fig1-stack-side-view.{ext}"),
                    dpi=220, facecolor=BG, edgecolor="none", bbox_inches="tight", pad_inches=0.15)
    plt.close(fig)


def fig2:
    fig, ax = plt.subplots(figsize=(8.4, 6.6))
    _setup(fig, ax, (-0.2, 12.4), (-0.2, 9.2))

    # Prism body 400 — irregular optical element with a bounce gallery on the right
    body = [
        (3.55, 1.35),   # bottom-left of entry
        (6.55, 1.35),   # bottom-right of entry
        (7.35, 2.85),   # into gallery throat
        (7.35, 3.15),
        (9.85, 3.15),   # gallery bottom-right
        (9.85, 7.15),   # gallery top-right
        (7.35, 7.15),   # gallery top-left
        (7.35, 6.85),
        (6.15, 7.85),   # top of long-path exit shoulder
        (4.85, 7.85),   # top between exits
        (3.55, 7.85),   # left exit top
        (2.65, 7.85),
        (2.65, 6.55),   # left wall
        (3.05, 3.15),
    ]
    ax.add_patch(Polygon(body, closed=True, fill=False, lw=LW + 0.15, edgecolor=INK, zorder=2))
    # Internal left wall of the bounce gallery so TIR bounces land on a surface
    ax.plot([7.35, 7.35], [3.70, 6.95], color=INK, lw=LW, zorder=3)

    # Entry aperture mark
    ax.plot([3.85, 6.25], [1.35, 1.35], color=INK, lw=2.0, solid_capstyle="butt", zorder=3)

    # Internal split facet 420 (a peaked / angled interface just after entry)
    # Drawn as a short internal wall that branches the beam
    ax.plot([4.85, 5.35, 5.85], [2.55, 1.85, 2.55], color=INK, lw=LW, zorder=3)
    # small ridge down to entry (optional guide)
    ax.plot([5.35, 5.35], [1.85, 1.50], color=INK, lw=LW_THIN, ls=(0, (1.5, 1.0)), zorder=3)

    # Option A electrodes 480 (dashed plates beside the split) — implementation option
    ax.add_patch(Rectangle((3.75, 1.70), 0.18, 1.05,
                           fill=False, lw=LW_DASH, edgecolor=INK, linestyle=(0, (2.0, 1.2)), zorder=3))
    ax.add_patch(Rectangle((6.55, 1.70), 0.18, 1.05,
                           fill=False, lw=LW_DASH, edgecolor=INK, linestyle=(0, (2.0, 1.2)), zorder=3))

    # Incoming beam 410
    ax.annotate("", xy=(5.35, 1.35), xytext=(5.35, 0.35),
                arrowprops=dict(arrowstyle="-|>", color=INK, lw=1.35, mutation_scale=11))
    ax.plot([5.35, 5.35], [0.35, 1.35], color=INK, lw=1.35, zorder=4)

    # Short 0-path 430: from split, left and up, relatively direct
    p0 = [
        (5.20, 2.15),
        (4.35, 3.35),
        (3.55, 5.15),
        (3.25, 6.55),
        (3.25, 7.85),
        (3.25, 8.55),
    ]
    ax.plot(*zip(*p0), color=INK, lw=1.35, solid_capstyle="round", zorder=4)
    ax.annotate("", xy=(3.25, 8.55), xytext=(3.25, 8.15),
                arrowprops=dict(arrowstyle="-|>", color=INK, lw=1.35, mutation_scale=10))

    # Long 1-path 440 with bounce gallery 450
    # from split right, into gallery, zigzag, then up to exit
    p1_in = [
        (5.50, 2.15),
        (6.35, 3.05),
        (7.55, 3.55),
    ]
    ax.plot(*zip(*p1_in), color=INK, lw=1.35, solid_capstyle="round", zorder=4)

    # Zigzag bounces between y=3.35 and y=6.95, x from 7.55 to 9.65
    y_lo, y_hi = 3.40, 6.90
    xs = [7.35, 9.85, 7.35, 9.85, 7.35, 9.85, 8.55]
    ys = [3.55, 4.15, 4.75, 5.35, 5.95, 6.55, 6.90]
    bounce = list(zip(xs, ys))
    ax.plot(*zip(*bounce), color=INK, lw=1.35, solid_capstyle="round", zorder=4)
    # TIR tick marks at bounce points (small surface-normal ticks)
    # bounce points are the interior vertices
    for (x, y) in bounce[1:-1]:
        if x > 8.5:  # right wall
            ax.plot([x, x + 0.18], [y, y], color=INK, lw=0.7)
        else:        # left gallery wall
            ax.plot([x, x - 0.16], [y, y], color=INK, lw=0.7)

    # exit of long path
    p1_out = [(8.55, 6.90), (8.55, 7.15), (8.55, 8.55)]
    ax.plot(*zip(*p1_out), color=INK, lw=1.35, solid_capstyle="round", zorder=4)
    ax.annotate("", xy=(8.55, 8.55), xytext=(8.55, 8.15),
                arrowprops=dict(arrowstyle="-|>", color=INK, lw=1.35, mutation_scale=10))

    # Exit face ticks
    ax.plot([2.85, 3.65], [7.85, 7.85], color=INK, lw=2.0, solid_capstyle="butt", zorder=3)
    ax.plot([8.15, 8.95], [7.15, 7.15], color=INK, lw=2.0, solid_capstyle="butt", zorder=3)

    # Labels / leads
    _lead(ax, 5.35, 0.55, 0.25, 0.45, "410  single entering beam", ha="left", va="center")
    _lead(ax, 5.35, 1.85, 0.25, 1.85, "420  split at entry\n(0-path and 1-path)", ha="left", va="center")
    _lead(ax, 3.55, 5.15, 0.25, 5.15, "430  shorter 0-path\n(more-common bit, example)", ha="left", va="center")
    _lead(ax, 3.25, 8.55, 0.25, 8.55, "460  0-path output", ha="left", va="center")
    _lead(ax, 8.55, 8.55, 10.15, 8.55, "470  1-path output", ha="left", va="center")
    _lead(ax, 9.85, 5.35, 10.15, 5.00, "440  longer 1-path", ha="left", va="center")
    _lead(ax, 9.85, 4.15, 10.15, 3.45, "450  bounce / folded\nTIR path (timing)", ha="left", va="center")
    _lead(ax, 9.85, 6.55, 10.15, 6.55, "452  TIR reflection", ha="left", va="center")
    _lead(ax, 3.75, 2.20, 0.25, 3.25, "480  electrodes\n(option A only)", ha="left", va="center")
    _lead(ax, 2.65, 7.20, 0.25, 6.55, "400  prism body", ha="left", va="center")

    ax.text(6.2, 9.00, "Single prism  —  0/1 split and bounce path  (example geometry)",
            fontsize=8.2, ha="center", va="center", color=INK)
    _figlabel(ax, "FIG. 2", 12.15, 0.05)

    fig.tight_layout(pad=0.15)
    for ext in ("png", "svg"):
        fig.savefig(os.path.join(OUT, f"fig2-prism-split-bounce.{ext}"),
                    dpi=220, facecolor=BG, edgecolor="none", bbox_inches="tight", pad_inches=0.15)
    plt.close(fig)


def _pulse(ax, t0, y, width=0.35, height=0.55, lw=1.2):
    """Unit pulse starting at t0, baseline y."""
    xs = [t0 - 0.02, t0, t0, t0 + width, t0 + width, t0 + width + 0.02]
    ys = [y, y, y + height, y + height, y, y]
    ax.plot(xs, ys, color=INK, lw=lw, solid_capstyle="butt", solid_joinstyle="miter")


def fig3:
    fig, ax = plt.subplots(figsize=(8.4, 7.6))
    ax.set_xlim(0.2, 10.0)
    ax.set_ylim(0.15, 8.55)
    ax.axis("off")
    fig.patch.set_facecolor(BG)
    ax.set_facecolor(BG)
    # not equal aspect — timing diagram is wide

    def panel_label(x, y, text):
        ax.text(x, y, text, fontsize=8.5, fontweight="bold", ha="left", va="center", color=INK)

    def baseline(x0, x1, y):
        ax.plot([x0, x1], [y, y], color=INK, lw=0.8)

    def time_axis(x0, x1, y, label="time"):
        ax.annotate("", xy=(x1, y), xytext=(x0, y),
                    arrowprops=dict(arrowstyle="-|>", color=INK, lw=0.8, mutation_scale=8))
        ax.text(x1 + 0.08, y, label, fontsize=7.2, ha="left", va="center", color=INK)

    # ---- Panel (a) uncompensated ----
    panel_label(0.35, 8.25, "(a)  Uncompensated path delay  (example)")
    y_src = 7.55
    y0p = 6.85
    y1p = 6.15
    xA0, xA1 = 1.70, 9.15
    baseline(xA0, xA1, y_src)
    baseline(xA0, xA1, y0p)
    baseline(xA0, xA1, y1p)
    ax.text(0.40, y_src, "source", fontsize=7.5, ha="left", va="center")
    ax.text(0.40, y0p, "0-path\n(short)", fontsize=7.2, ha="left", va="center")
    ax.text(0.40, y1p, "1-path\n(long)", fontsize=7.2, ha="left", va="center")
    t_launch = 2.35
    _pulse(ax, t_launch, y_src, width=0.40, height=0.42)
    # short arrives earlier
    t0 = 3.55
    t1 = 5.05
    _pulse(ax, t0, y0p, width=0.40, height=0.42)
    _pulse(ax, t1, y1p, width=0.40, height=0.42)
    # skew bracket
    yb = 5.78
    ax.annotate("", xy=(t1, yb), xytext=(t0, yb),
                arrowprops=dict(arrowstyle="<->", color=INK, lw=0.8, mutation_scale=7))
    ax.text((t0 + t1) / 2, yb - 0.18, "Δt  (skew)", fontsize=7.2, ha="center", va="top")
    time_axis(xA0, xA1, 5.42)

    # ---- Panel (b) compensated ----
    panel_label(0.35, 5.05, "(b)  After bounce / folded-path compensation  (example, arrivals aligned)")
    y_src_b = 4.40
    y0b = 3.70
    y1b = 3.00
    baseline(xA0, xA1, y_src_b)
    baseline(xA0, xA1, y0b)
    baseline(xA0, xA1, y1b)
    ax.text(0.40, y_src_b, "source", fontsize=7.5, ha="left", va="center")
    ax.text(0.40, y0b, "0-path\n(+ match folds)", fontsize=7.2, ha="left", va="center")
    ax.text(0.40, y1b, "1-path\n(long)", fontsize=7.2, ha="left", va="center")
    _pulse(ax, t_launch, y_src_b, width=0.40, height=0.42)
    t_align = 5.05  # both arrive at the later time in this example
    _pulse(ax, t_align, y0b, width=0.40, height=0.42)
    _pulse(ax, t_align, y1b, width=0.40, height=0.42)
    ax.plot([t_align, t_align], [y1b, y_src_b + 0.42], color=INK, lw=0.6, ls=(0, (1.4, 1.2)))
    ax.text(t_align + 0.12, y_src_b + 0.48, "aligned arrival", fontsize=7.2, ha="left", va="bottom")
    time_axis(xA0, xA1, 2.28)

    # ---- Panel (c) fire on change ----
    panel_label(0.35, 1.95, "(c)  Source fires only when a held top-layer value changes  (example)")
    y_val = 1.38
    y_fire = 0.72
    baseline(xA0, xA1, y_val)
    baseline(xA0, xA1, y_fire)
    ax.text(0.40, y_val, "held bit\n(top latch)", fontsize=7.2, ha="left", va="center")
    ax.text(0.40, y_fire, "source", fontsize=7.2, ha="left", va="center")
    # held value: 0, then 1, then 0  (step waveform)
    # 0 until t=3.1, 1 until t=6.3, 0 after
    t_c1, t_c2 = 3.20, 6.40
    h = 0.42
    ax.plot([xA0, t_c1, t_c1, t_c2, t_c2, xA1],
            [y_val, y_val, y_val + h, y_val + h, y_val, y_val],
            color=INK, lw=1.2, solid_joinstyle="miter")
    ax.text((xA0 + t_c1) / 2, y_val + 0.10, "0", fontsize=7.2, ha="center", va="bottom")
    ax.text((t_c1 + t_c2) / 2, y_val + h/2, "1", fontsize=8.0, ha="center", va="center")
    ax.text((t_c2 + xA1) / 2, y_val + 0.10, "0", fontsize=7.2, ha="center", va="bottom")
    # source fires a pulse only at the two transitions
    _pulse(ax, t_c1 - 0.15, y_fire, width=0.32, height=0.38)
    _pulse(ax, t_c2 - 0.15, y_fire, width=0.32, height=0.38)
    ax.text(t_c1 + 0.28, y_fire + 0.42, "fire", fontsize=6.8, ha="left", va="bottom")
    ax.text(t_c2 + 0.28, y_fire + 0.42, "fire", fontsize=6.8, ha="left", va="bottom")
    time_axis(xA0, xA1, 0.32)

    ax.text(5.1, 8.45, "Timing  (example traces, not to a measured scale)",
            fontsize=8.2, ha="center", va="center", color=INK)
    ax.text(9.85, 0.08, "FIG. 3", fontsize=FS_FIG, fontweight="bold", ha="right", va="bottom", color=INK)

    fig.tight_layout(pad=0.2)
    for ext in ("png", "svg"):
        fig.savefig(os.path.join(OUT, f"fig3-timing.{ext}"),
                    dpi=220, facecolor=BG, edgecolor="none", bbox_inches="tight", pad_inches=0.15)
    plt.close(fig)



def fig4:
    """FIG. 4 — throughput options and two ways of addressing the 0/1 gap."""
    fig, axes = plt.subplots(2, 2, figsize=(9.2, 8.4))
    fig.patch.set_facecolor(BG)

    # ---------- (a) parallel channels ----------
    ax = axes[0, 0]
    ax.set_xlim(0, 10.2)
    ax.set_ylim(0, 8.2)
    ax.set_aspect("equal")
    ax.axis("off")
    ax.set_facecolor(BG)
    ax.text(0.25, 7.85, "(a)  Many parallel channels", fontsize=8.5, fontweight="bold", ha="left", va="center", color=INK)

    # base bar
    ax.add_patch(Rectangle((1.15, 1.15), 7.7, 1.15, fill=False, lw=LW, edgecolor=INK))
    ax.text(1.28, 1.72, "100", fontsize=FS_SMALL, ha="left", va="center", color=INK)

    n_ch = 8
    x0, span = 1.55, 7.15
    xs = [x0 + (i + 0.5) * (span / n_ch) for i in range(n_ch)]
    top = 6.55
    for i, x in enumerate(xs):
        # source
        ax.add_patch(Rectangle((x - 0.22, 1.38), 0.44, 0.55, fill=False, lw=LW_THIN, edgecolor=INK))
        ax.plot([x - 0.10, x, x + 0.10], [1.48, 1.68, 1.48], color=INK, lw=0.8)
        # column
        ax.plot([x, x], [1.95, top], color=INK, lw=0.7, ls=(0, (1.5, 1.1)))
        ax.plot([x - 0.28, x - 0.28], [2.35, top], color=INK, lw=0.55, ls=(0, (2.2, 1.4)))
        ax.plot([x + 0.28, x + 0.28], [2.35, top], color=INK, lw=0.55, ls=(0, (2.2, 1.4)))
        # three small prism wedges
        for py in (3.05, 4.25, 5.45):
            ax.add_patch(Polygon([(x - 0.16, py), (x + 0.20, py), (x - 0.16, py + 0.42)],
                                 closed=True, fill=False, lw=0.7, edgecolor=INK))
        if i in (0, n_ch - 1):
            ax.annotate("", xy=(x, 2.55), xytext=(x, 2.15),
                        arrowprops=dict(arrowstyle="-|>", color=INK, lw=0.8, mutation_scale=7))

    # memory stack outline behind columns
    ax.add_patch(Rectangle((1.15, 2.35), 7.7, 4.35, fill=False, lw=LW_THIN, edgecolor=INK, linestyle=(0, (3, 2))))
    ax.text(1.30, 6.40, "201–208", fontsize=6.8, ha="left", va="top", color=INK)

    _lead(ax, xs[0], 1.65, 0.20, 0.55, "510  parallel\nchannels", ha="left", va="center", fs=FS_SMALL)
    _lead(ax, xs[-1], 4.25, 9.05, 4.55, "512  one prism\ncolumn", ha="left", va="center", fs=FS_SMALL)
    ax.text(5.1, 7.40, "Example: eight channels shown; a real build would use many more.",
            fontsize=6.6, ha="center", va="center", color=INK)

    # ---------- (b) serialized single beam ----------
    ax = axes[0, 1]
    ax.set_xlim(0, 10.2)
    ax.set_ylim(0, 8.2)
    ax.set_aspect("equal")
    ax.axis("off")
    ax.set_facecolor(BG)
    ax.text(0.25, 7.85, "(b)  One fast serialized beam", fontsize=8.5, fontweight="bold", ha="left", va="center", color=INK)

    cx = 4.55
    ax.add_patch(Rectangle((2.55, 1.15), 4.0, 1.15, fill=False, lw=LW, edgecolor=INK))
    ax.add_patch(Rectangle((cx - 0.40, 1.35), 0.80, 0.62, fill=False, lw=LW, edgecolor=INK))
    ax.plot([cx - 0.18, cx, cx + 0.18], [1.48, 1.72, 1.48], color=INK, lw=1.0)
    ax.annotate("", xy=(cx, 2.55), xytext=(cx, 2.00),
                arrowprops=dict(arrowstyle="-|>", color=INK, lw=1.15, mutation_scale=8))
    ax.plot([cx, cx], [2.55, 6.70], color=INK, lw=0.7, ls=(0, (1.5, 1.1)))
    ax.plot([cx - 0.55, cx - 0.55], [2.40, 6.70], color=INK, lw=0.6, ls=(0, (2.2, 1.4)))
    ax.plot([cx + 0.55, cx + 0.55], [2.40, 6.70], color=INK, lw=0.6, ls=(0, (2.2, 1.4)))
    ax.add_patch(Rectangle((2.55, 2.40), 4.0, 4.30, fill=False, lw=LW_THIN, edgecolor=INK, linestyle=(0, (3, 2))))
    for py in (3.15, 4.45, 5.75):
        ax.add_patch(Polygon([(cx - 0.22, py), (cx + 0.38, py), (cx - 0.22, py + 0.55)],
                             closed=True, fill=False, lw=LW_THIN, edgecolor=INK))

    # time axis with serialized bits to the right of the stack
    yb = 0.55
    ax.annotate("", xy=(9.55, 2.85), xytext=(6.85, 2.85),
                arrowprops=dict(arrowstyle="-|>", color=INK, lw=0.8, mutation_scale=7))
    ax.text(9.65, 2.85, "time", fontsize=6.6, ha="left", va="center", color=INK)
    bits = [("0", 7.05), ("1", 7.55), ("1", 8.05), ("0", 8.55), ("1", 9.05)]
    for lab, t in bits:
        ax.add_patch(Rectangle((t, 3.05), 0.38, 0.55, fill=False, lw=LW_THIN, edgecolor=INK))
        ax.text(t + 0.19, 3.32, lab, fontsize=7.2, ha="center", va="center", color=INK)
    ax.plot([cx + 0.55, 7.05], [3.40, 3.32], color=INK, lw=0.6, ls=(0, (1.2, 0.9)))

    _lead(ax, cx - 0.40, 1.55, 0.20, 0.70, "520  single\nsource / beam", ha="left", va="center", fs=FS_SMALL)
    _lead(ax, 8.05 + 0.38, 3.32, 8.55, 4.55, "522  bits sent\nin a row", ha="left", va="center", fs=FS_SMALL)

    # ---------- (c) the flip ----------
    ax = axes[1, 0]
    ax.set_xlim(0, 10.2)
    ax.set_ylim(0, 8.2)
    ax.axis("off")
    ax.set_facecolor(BG)
    ax.text(0.25, 7.85, "(c)  Path-assignment flip  (example)", fontsize=8.5, fontweight="bold", ha="left", va="center", color=INK)

    def assignment_box(ax, x, y, w, h, title, short_lab, long_lab):
        ax.add_patch(Rectangle((x, y), w, h, fill=False, lw=LW, edgecolor=INK))
        ax.text(x + w / 2, y + h - 0.28, title, fontsize=7.2, ha="center", va="center", color=INK, fontweight="bold")
        # short and long rails
        ax.plot([x + 0.35, x + w - 0.35], [y + 1.15, y + 1.15], color=INK, lw=1.2)
        ax.plot([x + 0.35, x + w - 0.35], [y + 0.45, y + 0.45], color=INK, lw=1.2)
        ax.text(x + 0.20, y + 1.15, "short", fontsize=6.4, ha="right", va="center", color=INK)
        ax.text(x + 0.20, y + 0.45, "long", fontsize=6.4, ha="right", va="center", color=INK)
        ax.text(x + w / 2, y + 1.15, short_lab, fontsize=8.0, ha="center", va="bottom", color=INK)
        ax.text(x + w / 2, y + 0.45, long_lab, fontsize=8.0, ha="center", va="bottom", color=INK)

    assignment_box(ax, 0.55, 4.35, 4.35, 2.15, "F = 0  (default)", "logic 0", "logic 1")
    assignment_box(ax, 5.30, 4.35, 4.35, 2.15, "F = 1  (flipped)", "logic 1", "logic 0")

    # example word and flag
    ax.text(0.45, 3.85, "Example word  1 1 1 1 1 1 0 0   (six 1s, two 0s)  →  set F = 1, majority takes the short path.",
            fontsize=6.6, ha="left", va="center", color=INK)

    # flag bit box
    ax.add_patch(Rectangle((0.55, 1.15), 8.95, 2.35, fill=False, lw=LW_THIN, edgecolor=INK))
    ax.text(0.75, 3.15, "530  flip flag F  (sent with the word or cycle)", fontsize=7.2, ha="left", va="center", color=INK)
    ax.add_patch(Rectangle((0.75, 1.45), 1.15, 1.20, fill=False, lw=LW, edgecolor=INK))
    ax.text(1.325, 2.05, "F", fontsize=11, ha="center", va="center", color=INK, fontweight="bold")
    ax.text(1.325, 1.62, "flag", fontsize=6.4, ha="center", va="center", color=INK)

    # skew note: two arrivals still offset
    ax.plot([3.35, 8.85], [2.35, 2.35], color=INK, lw=0.7)
    ax.plot([3.35, 8.85], [1.70, 1.70], color=INK, lw=0.7)
    ax.text(3.20, 2.35, "short", fontsize=6.2, ha="right", va="center")
    ax.text(3.20, 1.70, "long", fontsize=6.2, ha="right", va="center")
    ax.plot([4.15, 4.15, 4.55, 4.55], [2.35, 2.70, 2.70, 2.35], color=INK, lw=1.0)  # early pulse
    ax.plot([6.05, 6.05, 6.45, 6.45], [1.70, 2.05, 2.05, 1.70], color=INK, lw=1.0)  # late pulse
    ax.annotate("", xy=(6.05, 1.35), xytext=(4.15, 1.35),
                arrowprops=dict(arrowstyle="<->", color=INK, lw=0.7, mutation_scale=6))
    ax.text(5.10, 1.18, "Δt still present  (flip does not cancel skew)", fontsize=6.4, ha="center", va="top", color=INK)

    # ---------- (d) short-path bounces ----------
    ax = axes[1, 1]
    ax.set_xlim(0, 10.2)
    ax.set_ylim(0, 8.2)
    ax.set_aspect("equal")
    ax.axis("off")
    ax.set_facecolor(BG)
    ax.text(0.25, 7.85, "(d)  Bounces on the shorter path  (timing)", fontsize=8.5, fontweight="bold", ha="left", va="center", color=INK)

    # simple prism body
    body = [
        (2.25, 1.55),
        (7.85, 1.55),
        (7.85, 6.55),
        (2.25, 6.55),
    ]
    ax.add_patch(Polygon(body, closed=True, fill=False, lw=LW + 0.1, edgecolor=INK))
    # split facet
    ax.plot([4.70, 5.15, 5.60], [2.55, 1.95, 2.55], color=INK, lw=LW)
    # entry
    ax.annotate("", xy=(5.15, 1.55), xytext=(5.15, 0.85),
                arrowprops=dict(arrowstyle="-|>", color=INK, lw=1.2, mutation_scale=9))

    # Short path with folds on the LEFT (gallery)
    ax.plot([4.55, 3.15], [2.25, 2.85], color=INK, lw=1.25)
    # zigzag gallery left
    bounce = [(3.15, 2.85), (2.45, 3.35), (3.15, 3.85), (2.45, 4.35), (3.15, 4.85), (2.80, 5.20)]
    ax.plot(*zip(*bounce), color=INK, lw=1.25, solid_capstyle="round")
    ax.plot([2.45, 2.45], [3.15, 4.55], color=INK, lw=LW_THIN)  # left TIR wall hint
    ax.plot([2.80, 2.80, 2.80], [5.20, 6.55, 7.15], color=INK, lw=1.25)
    ax.annotate("", xy=(2.80, 7.15), xytext=(2.80, 6.85),
                arrowprops=dict(arrowstyle="-|>", color=INK, lw=1.25, mutation_scale=8))

    # Long path, more direct to the right (already long), up to same height
    ax.plot([5.75, 7.15, 7.15, 7.15], [2.25, 3.55, 6.55, 7.15], color=INK, lw=1.25)
    ax.annotate("", xy=(7.15, 7.15), xytext=(7.15, 6.85),
                arrowprops=dict(arrowstyle="-|>", color=INK, lw=1.25, mutation_scale=8))

    # alignment line
    ax.plot([2.80, 7.15], [7.15, 7.15], color=INK, lw=0.6, ls=(0, (1.4, 1.1)))
    ax.text(5.00, 7.42, "matched arrival", fontsize=6.6, ha="center", va="bottom", color=INK)

    _lead(ax, 5.15, 1.15, 0.15, 0.70, "410  entering beam", ha="left", va="center", fs=FS_SMALL)
    _lead(ax, 2.45, 3.85, 0.15, 3.55, "540  folds on the\nshorter path", ha="left", va="center", fs=FS_SMALL)
    _lead(ax, 2.80, 7.15, 0.15, 6.55, "544  0-path out", ha="left", va="center", fs=FS_SMALL)
    _lead(ax, 7.15, 7.15, 8.15, 7.15, "546  1-path out", ha="left", va="center", fs=FS_SMALL)
    _lead(ax, 7.15, 4.55, 8.15, 4.35, "542  longer path\n(no extra folds)", ha="left", va="center", fs=FS_SMALL)

    # footer labels
    axes[0, 0].text(9.95, 0.12, "", fontsize=1)  # keep layout
    fig.text(0.98, 0.015, "FIG. 4", fontsize=FS_FIG, fontweight="bold", ha="right", va="bottom", color=INK)
    fig.text(0.50, 0.985, "Throughput options, the flip, and short-path bounces  (examples)",
             fontsize=8.2, ha="center", va="top", color=INK)

    fig.tight_layout(pad=0.35, rect=(0.0, 0.03, 1.0, 0.97))
    for ext in ("png", "svg"):
        fig.savefig(os.path.join(OUT, f"fig4-throughput-flip-bounce.{ext}"),
                    dpi=220, facecolor=BG, edgecolor="none", bbox_inches="tight", pad_inches=0.15)
    plt.close(fig)


def fig5:
    """FIG. 5 — preferred-embodiment (best mode) block diagram."""
    fig, ax = plt.subplots(figsize=(8.6, 10.6))
    _setup(fig, ax, (0.0, 12.4), (0.0, 15.05))

    def box(x, y, w, h, lines, fs=FS_SMALL, lw=LW):
        ax.add_patch(Rectangle((x, y), w, h, fill=False, lw=lw, edgecolor=INK, zorder=3))
        if isinstance(lines, str):
            lines = [lines]
        n = len(lines)
        y0 = y + h / 2 + (n - 1) * 0.16
        for i, line in enumerate(lines):
            weight = "bold" if i == 0 and line[:3].isdigit else "normal"
            ax.text(x + w / 2, y0 - i * 0.32, line, fontsize=fs,
                    ha="center", va="center", color=INK, fontweight=weight, zorder=4)

    def dbox(x, y, w, h, lines, fs=FS_SMALL):
        ax.add_patch(Rectangle((x, y), w, h, fill=False, lw=LW_DASH, edgecolor=INK,
                               linestyle=(0, (2.2, 1.3)), zorder=3))
        if isinstance(lines, str):
            lines = [lines]
        n = len(lines)
        y0 = y + h / 2 + (n - 1) * 0.15
        for i, line in enumerate(lines):
            ax.text(x + w / 2, y0 - i * 0.30, line, fontsize=fs,
                    ha="center", va="center", color=INK, zorder=4)

    def arrow(x1, y1, x2, y2, lw=1.15):
        ax.annotate("", xy=(x2, y2), xytext=(x1, y1),
                    arrowprops=dict(arrowstyle="-|>", color=INK, lw=lw, mutation_scale=9,
                                    shrinkA=0, shrinkB=0), zorder=5)

    # Title
    ax.text(6.2, 14.70, "Preferred embodiment (best mode)  —  block diagram  (example)",
            fontsize=8.2, ha="center", va="center", color=INK)

    # Main-chain geometry
    y_main = 8.15
    h_main = 2.35

    box(0.40, y_main, 2.55, h_main, [
        "110",
        "base source and",
        "path-select",
        "(fires upward;",
        "one per channel)",
    ], fs=7.1)

    box(3.45, y_main, 2.55, h_main, [
        "620",
        "hybrid channel array",
        "N ≈ 128–256",
        "each lightly serialized",
        "(example)",
    ], fs=7.1)

    box(6.50, y_main, 2.55, h_main, [
        "210 / 420",
        "per-layer angled",
        "prisms; 0/1 split",
        "on a free-space path",
        "(replaces data TSVs)",
    ], fs=7.1)

    box(9.55, y_main - 0.15, 2.45, h_main + 0.30, [
        "300",
        "top latching storage",
        "• hold until changed",
        "• latch on arrival",
        "• readout on clock",
        "  (deskew)",
    ], fs=7.0)

    # arrows along the main chain
    arrow(2.95, y_main + h_main / 2, 3.45, y_main + h_main / 2)
    arrow(6.00, y_main + h_main / 2, 6.50, y_main + h_main / 2)
    arrow(9.05, y_main + h_main / 2, 9.55, y_main + h_main / 2)
    ax.text(3.20, y_main + h_main / 2 + 0.28, "light", fontsize=6.4, ha="center", va="bottom", color=INK)
    ax.text(6.25, y_main + h_main / 2 + 0.28, "light", fontsize=6.4, ha="center", va="bottom", color=INK)

    # ---- Split paths under the prism block (numbers on lead lines, not under the arrows) ----
    box(6.35, 6.20, 1.25, 1.00, ["short", "0-path", "(common bit)"], fs=6.4)
    box(7.95, 6.20, 1.25, 1.00, ["long", "1-path"], fs=6.4)
    # branch from underside of prism 210
    ax.plot([7.775, 7.775], [y_main, 7.45], color=INK, lw=0.8, zorder=4)
    ax.plot([6.975, 8.575], [7.45, 7.45], color=INK, lw=0.8, zorder=4)
    arrow(6.975, 7.45, 6.975, 7.20)
    arrow(8.575, 7.45, 8.575, 7.20)
    # numbers to the sides
    ax.text(6.22, 6.70, "430", fontsize=7.2, ha="right", va="center", color=INK, fontweight="bold")
    ax.text(9.32, 6.70, "440", fontsize=7.2, ha="left", va="center", color=INK, fontweight="bold")
    # from both path boxes toward the latch (join, then up into 300)
    ax.plot([6.975, 6.975], [6.20, 5.95], color=INK, lw=0.8)
    ax.plot([8.575, 8.575], [6.20, 5.95], color=INK, lw=0.8)
    ax.plot([6.975, 10.775], [5.95, 5.95], color=INK, lw=0.8)
    arrow(10.775, 5.95, 10.775, y_main - 0.15)
    ax.text(9.05, 5.78, "both paths into 300  (unequal lengths; common bit stays short)",
            fontsize=6.3, ha="center", va="top", color=INK)

    # ---- Clock 610, above the latch ----
    box(9.55, 11.15, 2.45, 1.15, ["610", "readout clock", "(common edge)"], fs=7.1)
    arrow(10.775, 11.15, 10.775, y_main + h_main + 0.15)
    ax.text(11.05, 10.70, "clock", fontsize=6.4, ha="left", va="center", color=INK)

    # ---- Fire-on-change feedback, routed ABOVE the clock so it does not cross 610 ----
    y_fb = 12.85
    x_up = 9.35  # just left of 300 / 610
    y_300_top = y_main + h_main + 0.15  # 10.65
    ax.plot([9.55, x_up], [y_300_top - 0.12, y_300_top - 0.12], color=INK, lw=0.9, zorder=4)
    ax.plot([x_up, x_up], [y_300_top - 0.12, y_fb], color=INK, lw=0.9, zorder=4)
    ax.plot([x_up, 1.675], [y_fb, y_fb], color=INK, lw=0.9, zorder=4)
    arrow(1.675, y_fb, 1.675, y_main + h_main)
    ax.text(5.50, y_fb + 0.16, "fire only when a held value changes",
            fontsize=7.0, ha="center", va="bottom", color=INK)

    # ---- Base / stack context ----
    box(0.40, 5.55, 2.55, 1.70, [
        "100",
        "base / interface die",
        "on the interposer",
        "(holds 110 and",
        "optional flag logic)",
    ], fs=6.8)
    ax.plot([1.675, 1.675], [7.25, y_main], color=INK, lw=0.7, ls=(0, (1.4, 1.1)))

    box(3.45, 5.55, 2.55, 1.70, [
        "201–20N",
        "stacked memory dies",
        "(example: 12 layers)",
        "free-space column 120",
        "through or beside them",
    ], fs=6.8)

    box(0.40, 4.15, 2.55, 1.05, [
        "130  power / ground",
        "(metal; remains)",
    ], fs=7.0)

    # ---- Optional / alternative row ----
    ax.text(0.40, 3.75, "Options and alternatives  (dashed; not required in the preferred build)",
            fontsize=7.4, fontweight="bold", ha="left", va="center", color=INK)

    dbox(0.40, 1.85, 3.70, 1.55, [
        "530  flip flag  (energy option)",
        "swap 0/1 path assignment",
        "so a changing majority",
        "still takes the short path",
    ], fs=6.6)

    dbox(4.30, 1.85, 3.70, 1.55, [
        "540  short-path folds",
        "(alternative timing)",
        "equalize nL if deskew",
        "is not done at 300",
    ], fs=6.6)

    dbox(8.20, 1.85, 3.80, 1.55, [
        "480  TFLN electro-optic",
        "prism  (alternative)",
        "voltage selects the path;",
        "no moving parts",
    ], fs=6.6)

    ax.text(0.40, 1.45, "Baseline material: passive low-loss silicon nitride (SiN) paths, with path-select at 110.",
            fontsize=7.0, ha="left", va="center", color=INK)
    ax.text(0.40, 1.10, "Alternative material: thin-film lithium niobate (TFLN) electro-optic prism (480).",
            fontsize=7.0, ha="left", va="center", color=INK)
    ax.text(0.40, 0.75, "Constraint (engineering note): arrival skew between 430 and 440 must stay within one period of clock 610.",
            fontsize=6.8, ha="left", va="center", color=INK)

    _figlabel(ax, "FIG. 5", 12.15, 0.08)

    fig.tight_layout(pad=0.15)
    for ext in ("png", "svg"):
        fig.savefig(os.path.join(OUT, f"fig5-best-mode-block.{ext}"),
                    dpi=220, facecolor=BG, edgecolor="none", bbox_inches="tight", pad_inches=0.15)
    plt.close(fig)


def fig6:
    """FIG. 6 — hybrid shaft-to-edge route: elevator in the lower third, edges above, fan-out."""
    fig = plt.figure(figsize=(8.5, 11.2))
    ax = fig.add_axes([0.01, 0.26, 0.98, 0.73])
    axb = fig.add_axes([0.04, 0.02, 0.92, 0.22])
    _setup(fig, ax, (0.0, 12.8), (0.15, 16.35))
    axb.set_xlim(0.0, 12.8)
    axb.set_ylim(0.0, 3.55)
    axb.set_aspect("equal")
    axb.axis("off")
    axb.set_facecolor(BG)

    ax.text(6.4, 16.05, "(a)  Hybrid shaft-to-edge route  —  side view  (example, 12 layers)",
            fontsize=8.2, ha="center", va="center", color=INK)

    # Stack geometry
    xL, xR = 3.20, 9.15
    die_h = 0.72
    gap = 0.055
    n_dies = 12
    n_lower = 4  # lower ~1/3
    y0 = 2.20
    base_y0, base_y1 = 0.58, 2.00
    col_x = 6.18
    edgeL = 3.62
    edgeR = 8.73

    # Base / interface 100
    ax.add_patch(Rectangle((xL, base_y0), xR - xL, base_y1 - base_y0,
                           fill=False, lw=LW, edgecolor=INK, zorder=2))
    ax.text(xL + 0.18, base_y0 + 0.22, "100", fontsize=FS, ha="left", va="center", color=INK)

    # High-rate shaft sources 740 — a tight cluster of a few emitters
    src_ys = 0.88
    src_h = 0.68
    src_w = 0.36
    n_src = 4
    sg = 0.08
    cluster_w = n_src * src_w + (n_src - 1) * sg
    src_x0 = col_x - cluster_w / 2
    ax.add_patch(Rectangle((src_x0 - 0.12, src_ys - 0.10),
                           cluster_w + 0.24, src_h + 0.16,
                           fill=False, lw=LW, edgecolor=INK, zorder=3))
    for j in range(n_src):
        sx = src_x0 + j * (src_w + sg)
        ax.add_patch(Rectangle((sx, src_ys), src_w, src_h,
                               fill=False, lw=LW_THIN, edgecolor=INK, zorder=4))
        cx = sx + src_w / 2
        tri_e = Polygon([
            (cx - 0.11, src_ys + 0.14),
            (cx + 0.11, src_ys + 0.14),
            (cx, src_ys + 0.50),
        ], closed=True, fill=False, lw=0.9, edgecolor=INK, zorder=5)
        ax.add_patch(tri_e)
    ax.annotate("", xy=(col_x, 2.16), xytext=(col_x, src_ys + src_h + 0.08),
                arrowprops=dict(arrowstyle="-|>", color=INK, lw=1.15, mutation_scale=9))

    die_ys = []
    for i in range(n_dies):
        yb = y0 + i * (die_h + gap)
        yt = yb + die_h
        die_ys.append((yb, yt))
        ax.add_patch(Rectangle((xL, yb), xR - xL, die_h,
                               fill=False, lw=LW, edgecolor=INK, zorder=2))
        if i in (0, n_lower - 1, n_lower, n_dies - 1):
            ax.text(xL + 0.10, (yb + yt) / 2, str(201 + i), fontsize=6.5,
                    ha="left", va="center", color=INK)

        py = yb + 0.14
        ph = die_h - 0.28
        pw = 0.42

        if i < n_lower:
            tri = Polygon([
                (col_x - 0.18, py),
                (col_x + pw, py),
                (col_x - 0.18, py + ph),
            ], closed=True, fill=False, lw=LW_THIN, edgecolor=INK, zorder=4)
            ax.add_patch(tri)
            dx = col_x + pw + 0.08
            dy = py + ph * 0.12
            ax.add_patch(Rectangle((dx, dy), 0.22, 0.20,
                                   fill=False, lw=0.7, edgecolor=INK, zorder=4))
            if i in (0, 2):
                ax.text(col_x - 0.42, (yb + yt) / 2, f"λ{i+1}", fontsize=6.1,
                        ha="right", va="center", color=INK)
        else:
            triL = Polygon([
                (edgeL - 0.08, py),
                (edgeL + pw, py),
                (edgeL - 0.08, py + ph),
            ], closed=True, fill=False, lw=LW_THIN, edgecolor=INK, zorder=4)
            ax.add_patch(triL)
            triR = Polygon([
                (edgeR + 0.08, py),
                (edgeR - pw, py),
                (edgeR + 0.08, py + ph),
            ], closed=True, fill=False, lw=LW_THIN, edgecolor=INK, zorder=4)
            ax.add_patch(triR)
            ax.add_patch(Rectangle((edgeL + pw + 0.06, py + 0.08), 0.20, 0.18,
                                   fill=False, lw=0.7, edgecolor=INK, zorder=4))
            ax.add_patch(Rectangle((edgeR - pw - 0.26, py + 0.08), 0.20, 0.18,
                                   fill=False, lw=0.7, edgecolor=INK, zorder=4))
            if i in (n_lower + 1, n_lower + 4, n_dies - 1):
                ax.text((xL + xR) / 2, (yb + yt) / 2, f"λ{i+1}", fontsize=6.1,
                        ha="center", va="center", color=INK)

    trans_y = die_ys[n_lower - 1][1]

    # Shaft window (lower third only)
    ax.plot([col_x, col_x], [2.16, trans_y + 0.02], color=INK, lw=0.7,
            ls=(0, (1.6, 1.2)), zorder=1)
    ax.plot([col_x - 0.50, col_x - 0.50], [2.00, trans_y + 0.06],
            color=INK, lw=0.6, ls=(0, (3, 1.8)), zorder=1)
    ax.plot([col_x + 0.72, col_x + 0.72], [2.00, trans_y + 0.06],
            color=INK, lw=0.6, ls=(0, (3, 1.8)), zorder=1)
    for ymid in (2.90, 4.00):
        ax.annotate("", xy=(col_x, ymid + 0.22), xytext=(col_x, ymid),
                    arrowprops=dict(arrowstyle="-|>", color=INK, lw=1.0, mutation_scale=8))

    # Transition prism 710
    tw, th = 1.55, 0.62
    ty0 = trans_y - 0.10
    trans_poly = Polygon([
        (col_x, ty0 - 0.10),
        (col_x + tw / 2 + 0.18, ty0 + th * 0.45),
        (col_x + tw / 2 + 0.18, ty0 + th + 0.06),
        (col_x, ty0 + th * 0.70),
        (col_x - tw / 2 - 0.18, ty0 + th + 0.06),
        (col_x - tw / 2 - 0.18, ty0 + th * 0.45),
    ], closed=True, fill=False, lw=LW + 0.05, edgecolor=INK, zorder=5)
    ax.add_patch(trans_poly)
    ax.text(col_x, ty0 + th * 0.22, "710", fontsize=6.4, ha="center", va="center",
            color=INK, fontweight="bold", zorder=6)

    ax.annotate("", xy=(col_x, ty0 - 0.04), xytext=(col_x, trans_y - 0.38),
                arrowprops=dict(arrowstyle="-|>", color=INK, lw=1.1, mutation_scale=8))
    ax.annotate("", xy=(edgeL + 0.15, ty0 + th * 0.50),
                xytext=(col_x - 0.22, ty0 + th * 0.42),
                arrowprops=dict(arrowstyle="-|>", color=INK, lw=1.05, mutation_scale=8))
    ax.annotate("", xy=(edgeR - 0.15, ty0 + th * 0.50),
                xytext=(col_x + 0.22, ty0 + th * 0.42),
                arrowprops=dict(arrowstyle="-|>", color=INK, lw=1.05, mutation_scale=8))

    # Edge columns 720
    col_top = die_ys[-1][1] + 0.12
    for ex in (edgeL, edgeR):
        ax.plot([ex, ex], [ty0 + th * 0.55, col_top], color=INK, lw=0.7,
                ls=(0, (1.6, 1.2)), zorder=1)
        ax.plot([ex - 0.36, ex - 0.36], [ty0 + th * 0.22, col_top],
                color=INK, lw=0.55, ls=(0, (3, 1.8)), zorder=1)
        ax.plot([ex + 0.36, ex + 0.36], [ty0 + th * 0.22, col_top],
                color=INK, lw=0.55, ls=(0, (3, 1.8)), zorder=1)
    for ymid in (7.20, 9.55):
        for ex in (edgeL, edgeR):
            ax.annotate("", xy=(ex, ymid + 0.20), xytext=(ex, ymid),
                        arrowprops=dict(arrowstyle="-|>", color=INK, lw=0.95, mutation_scale=7))

    # metal power / ground 130
    for px in (3.44, 3.66):
        ax.plot([px, px], [base_y0 + 0.08, die_ys[-1][1] - 0.06],
                color=INK, lw=1.0, ls=(0, (2.0, 1.3)), zorder=1)

    # top latching storage 300
    top_y = die_ys[-1][1]
    cell_y = top_y + 0.40
    cell_h = 0.46
    n_cells = 6
    cell_w = 0.42
    gapc = 0.10
    total_w = n_cells * cell_w + (n_cells - 1) * gapc
    cell_x0 = (xL + xR) / 2 - total_w / 2
    ax.add_patch(Rectangle((cell_x0 - 0.16, cell_y - 0.14),
                           total_w + 0.32, cell_h + 0.28,
                           fill=False, lw=LW, edgecolor=INK, zorder=3))
    for j in range(n_cells):
        cx = cell_x0 + j * (cell_w + gapc)
        ax.add_patch(Rectangle((cx, cell_y), cell_w, cell_h,
                               fill=False, lw=LW_THIN, edgecolor=INK, zorder=4))
        ax.plot(cx + cell_w / 2, cell_y + cell_h / 2, "o", color=INK, ms=2.0,
                fillstyle="none", mew=0.8)
    ax.annotate("", xy=(cell_x0 - 0.02, cell_y + cell_h / 2),
                xytext=(edgeL, col_top),
                arrowprops=dict(arrowstyle="-|>", color=INK, lw=1.0, mutation_scale=8))
    ax.annotate("", xy=(cell_x0 + total_w + 0.02, cell_y + cell_h / 2),
                xytext=(edgeR, col_top),
                arrowprops=dict(arrowstyle="-|>", color=INK, lw=1.0, mutation_scale=8))

    _lead(ax, xL + 0.40, 0.72, 0.18, 0.42,
          "100  base / interface die", ha="left", va="center", fs=FS_SMALL)
    _lead(ax, src_x0, src_ys + 0.18, 0.18, 1.38,
          "740 / 110  high-rate shaft\nlasers (few physical lanes;\nshort-path, fires upward)",
          ha="left", va="center", fs=FS_SMALL)
    _lead(ax, col_x + 0.72, 3.55, 9.50, 3.45,
          "120  central shaft\n(elevator, lower ~1/3)", ha="left", va="center", fs=FS_SMALL)
    _lead(ax, 3.44, 4.40, 0.18, 4.40,
          "130  power / ground\n(metal, remains)", ha="left", va="center", fs=FS_SMALL)
    _lead(ax, col_x + 0.55, die_ys[1][0] + 0.35, 9.50, 2.50,
          "210  per-layer angled\nprism (shaft)", ha="left", va="center", fs=FS_SMALL)
    _lead(ax, col_x + tw / 2 + 0.18, ty0 + th * 0.72, 9.50, 5.55,
          "710  transition prism\n(redirect; optional\ndemux / fan-out)",
          ha="left", va="center", fs=FS_SMALL)
    _lead(ax, edgeR + 0.36, 9.20, 9.50, 9.20,
          "720  edge columns\n(upper ~2/3)", ha="left", va="center", fs=FS_SMALL)
    _lead(ax, edgeL - 0.08, die_ys[n_lower + 3][0] + 0.30, 0.18, 8.20,
          "210  per-layer angled\nprism (edge)", ha="left", va="center", fs=FS_SMALL)
    _lead(ax, (xL + xR) / 2 + 0.55, die_ys[n_lower + 3][0] + die_h / 2, 9.50, 7.85,
          "730  one wavelength\nper layer (example)", ha="left", va="center", fs=FS_SMALL)
    _lead(ax, cell_x0 + total_w + 0.16, cell_y + cell_h / 2, 9.50, 13.00,
          "300  latching storage\n(top; holds until changed;\nlatch-on-arrival deskew)",
          ha="left", va="center", fs=FS_SMALL)

    # ---------------- panel (b) left-to-right fan-out ----------------
    axb.add_patch(Rectangle((0.10, 0.12), 12.60, 3.30, fill=False, lw=LW_THIN, edgecolor=INK))
    axb.text(0.25, 3.12, "(b)  Shaft-to-edge fan-out  (example, not to scale)",
             fontsize=8.0, fontweight="bold", ha="left", va="center", color=INK)

    # 740 few shaft lanes
    n_shaft = 4
    sw, sh, sgap = 0.42, 1.15, 0.12
    shaft_span = n_shaft * sw + (n_shaft - 1) * sgap
    shaft_x0 = 0.35
    shaft_y = 0.55
    axb.text(shaft_x0 + shaft_span / 2, 2.55, "740", fontsize=7.0, fontweight="bold",
             ha="center", va="center", color=INK)
    axb.text(shaft_x0 + shaft_span / 2, 2.28, "few high-rate", fontsize=6.2,
             ha="center", va="center", color=INK)
    axb.text(shaft_x0 + shaft_span / 2, 2.05, "shaft lanes", fontsize=6.2,
             ha="center", va="center", color=INK)
    for j in range(n_shaft):
        sx = shaft_x0 + j * (sw + sgap)
        axb.add_patch(Rectangle((sx, shaft_y), sw, sh, fill=False, lw=LW, edgecolor=INK))

    # 710 transition
    t_x, t_w, t_y, t_h = 2.85, 2.55, 0.70, 1.55
    axb.add_patch(Rectangle((t_x, t_y), t_w, t_h, fill=False, lw=LW, edgecolor=INK))
    axb.text(t_x + t_w / 2, t_y + t_h / 2 + 0.28, "710", fontsize=7.0, fontweight="bold",
             ha="center", va="center", color=INK)
    axb.text(t_x + t_w / 2, t_y + t_h / 2 - 0.02, "transition prism", fontsize=6.2,
             ha="center", va="center", color=INK)
    axb.text(t_x + t_w / 2, t_y + t_h / 2 - 0.28, "redirect + demux", fontsize=6.2,
             ha="center", va="center", color=INK)
    axb.text(t_x + t_w / 2, t_y + t_h / 2 - 0.52, "or deserialize", fontsize=6.2,
             ha="center", va="center", color=INK)

    axb.annotate("", xy=(t_x, t_y + t_h / 2),
                 xytext=(shaft_x0 + shaft_span + 0.06, shaft_y + sh / 2),
                 arrowprops=dict(arrowstyle="-|>", color=INK, lw=1.0, mutation_scale=8))

    # 750 many edge channels
    n_edge = 12
    ew, eh, eg = 0.28, 1.15, 0.07
    edge_span = n_edge * ew + (n_edge - 1) * eg
    edge_x0 = 6.05
    edge_y = 0.55
    axb.text(edge_x0 + edge_span / 2, 2.55, "750", fontsize=7.0, fontweight="bold",
             ha="center", va="center", color=INK)
    axb.text(edge_x0 + edge_span / 2, 2.28, "more side-by-side", fontsize=6.2,
             ha="center", va="center", color=INK)
    axb.text(edge_x0 + edge_span / 2, 2.05, "edge channels", fontsize=6.2,
             ha="center", va="center", color=INK)
    for j in range(n_edge):
        ex = edge_x0 + j * (ew + eg)
        axb.add_patch(Rectangle((ex, edge_y), ew, eh, fill=False, lw=LW_THIN, edgecolor=INK))

    axb.annotate("", xy=(edge_x0 - 0.04, edge_y + eh / 2),
                 xytext=(t_x + t_w + 0.04, t_y + t_h / 2),
                 arrowprops=dict(arrowstyle="-|>", color=INK, lw=1.0, mutation_scale=8))

    # 300 top storage
    c_x, c_w, c_y, c_h = 10.85, 1.70, 0.70, 1.55
    axb.add_patch(Rectangle((c_x, c_y), c_w, c_h, fill=False, lw=LW, edgecolor=INK))
    axb.text(c_x + c_w / 2, c_y + c_h / 2 + 0.22, "300", fontsize=7.0, fontweight="bold",
             ha="center", va="center", color=INK)
    axb.text(c_x + c_w / 2, c_y + c_h / 2 - 0.08, "top latching", fontsize=6.2,
             ha="center", va="center", color=INK)
    axb.text(c_x + c_w / 2, c_y + c_h / 2 - 0.34, "storage", fontsize=6.2,
             ha="center", va="center", color=INK)

    axb.annotate("", xy=(c_x, c_y + c_h / 2),
                 xytext=(edge_x0 + edge_span + 0.06, edge_y + eh / 2),
                 arrowprops=dict(arrowstyle="-|>", color=INK, lw=1.0, mutation_scale=8))

    fig.text(0.98, 0.005, "FIG. 6", fontsize=FS_FIG, fontweight="bold",
             ha="right", va="bottom", color=INK)

    for ext in ("png", "svg"):
        fig.savefig(os.path.join(OUT, f"fig6-hybrid-shaft-edge.{ext}"),
                    dpi=220, facecolor=BG, edgecolor="none")
    plt.close(fig)


def fig7:
    """Patent-style grouped bar chart: example bandwidth vs interface width, three families."""
    import numpy as np

    widths = [2000, 2250, 2500, 2750, 3000]
    # TB/s per tower, from stated per-bit rates (examples, not measured)
    comm = [2.000, 2.250, 2.500, 2.750, 3.000]   # 8 Gb/s
    priv = [2.750, 3.094, 3.438, 3.781, 4.125]   # 11 Gb/s
    mil  = [2.500, 2.813, 3.125, 3.438, 3.750]   # 10 Gb/s

    fig = plt.figure(figsize=(7.3, 5.35))
    fig.patch.set_facecolor(BG)
    ax = fig.add_axes([0.11, 0.22, 0.86, 0.66])
    ax.set_facecolor(BG)

    x = np.arange(len(widths), dtype=float)
    w = 0.25
    bars_c = ax.bar(x - w, comm, w, label="Commercial (8 Gb/s per bit)",
                    facecolor="white", edgecolor=INK, linewidth=1.05, zorder=3)
    bars_p = ax.bar(x,     priv, w, label="Private, advanced (11 Gb/s per bit)",
                    facecolor="0.35", edgecolor=INK, linewidth=1.05, zorder=3)
    bars_m = ax.bar(x + w, mil,  w, label="Military, hardened (10 Gb/s per bit)",
                    facecolor="white", edgecolor=INK, linewidth=1.05,
                    hatch="///", zorder=3)

    ax.axhline(2.0, color=INK, lw=0.7, ls="--", zorder=2)

    ax.set_xticks(x)
    ax.set_xticklabels(["2,000", "2,250", "2,500", "2,750", "3,000"], fontsize=8.2)
    ax.set_xlabel("Interface width per tower (bits)", fontsize=9, labelpad=4)
    ax.set_ylabel("Example bandwidth per tower (TB/s)", fontsize=9, labelpad=6)
    ax.set_ylim(0, 4.85)
    ax.set_xlim(-0.55, 4.55)
    ax.tick_params(axis="y", labelsize=8.0)
    for spine in ("top", "right"):
        ax.spines[spine].set_visible(False)
    for spine in ("left", "bottom"):
        ax.spines[spine].set_color(INK)
        ax.spines[spine].set_linewidth(0.8)
    ax.yaxis.grid(True, ls=":", lw=0.5, color="0.55", zorder=1)
    ax.set_axisbelow(True)

    def _lab(bars, vals):
        for b, v in zip(bars, vals):
            ax.text(b.get_x + b.get_width / 2, v + 0.06, f"{v:.3f}",
                    ha="center", va="bottom", fontsize=5.8, color=INK)

    _lab(bars_c, comm)
    _lab(bars_p, priv)
    _lab(bars_m, mil)

    fig.legend(handles=[bars_c, bars_p, bars_m],
               loc="upper center", ncol=3, fontsize=7.2,
               frameon=True, fancybox=False, edgecolor=INK, framealpha=1.0,
               bbox_to_anchor=(0.54, 0.99), borderpad=0.5, handlelength=1.6)

    fig.text(0.11, 0.09,
             "All values are examples under the stated per-bit rates (Section 18), not measurements on a device.",
             fontsize=6.8, ha="left", va="center", color=INK)
    fig.text(0.11, 0.055,
             "Dashed line: JEDEC HBM4 example of 2.0 TB/s (2,048 bits at 8 Gb/s).",
             fontsize=6.8, ha="left", va="center", color=INK)
    fig.text(0.97, 0.015, "FIG. 7", fontsize=FS_FIG, fontweight="bold",
             ha="right", va="bottom", color=INK)

    for ext in ("png", "svg"):
        fig.savefig(os.path.join(OUT, f"fig7-product-family-tiers.{ext}"),
                    dpi=220, facecolor=BG, edgecolor="none")
    plt.close(fig)




def fig8a:
    """FIG. 8(a) — improved best-feasible architecture, side view."""
    fig = plt.figure(figsize=(7.4, 6.55))
    fig.patch.set_facecolor(BG)
    ax = fig.add_axes([0.02, 0.04, 0.96, 0.90])
    ax.set_xlim(0.0, 13.2)
    ax.set_ylim(0.0, 15.4)
    ax.set_aspect("equal")
    ax.axis("off")
    ax.set_facecolor(BG)

    ax.text(6.6, 15.05, "Improved best-feasible version  —  side view  (example, 12 layers)",
            fontsize=8.0, ha="center", va="center", color=INK)

    ax.add_patch(Rectangle((0.25, 0.55), 2.35, 2.15,
                           fill=False, lw=LW, edgecolor=INK, zorder=3))
    ax.add_patch(Rectangle((0.45, 1.15), 1.95, 1.25,
                           fill=False, lw=LW_THIN, edgecolor=INK, zorder=4))
    for k, x in enumerate((0.70, 1.05, 1.40, 1.75, 2.10)):
        ax.plot([x, x], [1.25, 1.25 + 0.35 + 0.12 * (k % 3)], color=INK, lw=0.9)
    ax.plot([0.60, 2.20], [1.25, 1.25], color=INK, lw=0.9)
    ax.text(1.42, 0.78, "800", fontsize=FS, ha="center", va="center", color=INK)
    ax.text(1.42, 0.28, "External comb\nlaser (off-stack)", fontsize=6.2,
            ha="center", va="top", color=INK)

    xL, xR = 4.15, 11.15
    die_h = 0.70
    gap = 0.05
    n_dies = 12
    n_lower = 4
    y0 = 3.15
    base_y0, base_y1 = 1.35, 2.95
    col_x = 7.65
    edgeL = 4.62
    edgeR = 10.68

    ax.add_patch(Rectangle((xL, base_y0), xR - xL, base_y1 - base_y0,
                           fill=False, lw=LW, edgecolor=INK, zorder=2))
    ax.text(xL + 0.18, base_y0 + 0.22, "100", fontsize=FS, ha="left", va="center", color=INK)

    ax.plot([2.60, xL], [1.85, 1.85], color=INK, lw=1.2, zorder=5)
    ax.annotate("", xy=(xL, 1.85), xytext=(xL - 0.02, 1.85),
                arrowprops=dict(arrowstyle="-|>", color=INK, lw=1.2, mutation_scale=9))
    ax.text(3.35, 2.12, "810", fontsize=FS_SMALL, ha="center", va="bottom", color=INK)

    ax.add_patch(Rectangle((col_x - 0.55, 1.55), 1.10, 0.70,
                           fill=False, lw=LW, edgecolor=INK, zorder=4))
    ax.text(col_x, 1.90, "820", fontsize=FS_SMALL, ha="center", va="center", color=INK)

    ax.add_patch(Rectangle((col_x - 0.70, 2.30), 1.40, 0.55,
                           fill=False, lw=LW, edgecolor=INK, zorder=4, linestyle=(0, (2, 1.4))))
    ax.text(col_x, 2.57, "830", fontsize=FS_SMALL, ha="center", va="center", color=INK)
    ax.annotate("", xy=(col_x, 3.12), xytext=(col_x, 2.85),
                arrowprops=dict(arrowstyle="-|>", color=INK, lw=1.1, mutation_scale=8))

    die_ys = []
    for i in range(n_dies):
        yb = y0 + i * (die_h + gap)
        yt = yb + die_h
        die_ys.append((yb, yt))
        ax.add_patch(Rectangle((xL, yb), xR - xL, die_h,
                               fill=False, lw=LW, edgecolor=INK, zorder=2))
        py = yb + 0.14
        ph = die_h - 0.28
        pw = 0.42
        if i < n_lower:
            tri = Polygon([
                (col_x - 0.18, py),
                (col_x + pw, py),
                (col_x - 0.18, py + ph),
            ], closed=True, fill=False, lw=LW_THIN, edgecolor=INK, zorder=4)
            ax.add_patch(tri)
        else:
            for ex, sign in ((edgeL, 1), (edgeR, -1)):
                tri = Polygon([
                    (ex - sign * 0.05, py),
                    (ex + sign * pw, py),
                    (ex - sign * 0.05, py + ph),
                ], closed=True, fill=False, lw=LW_THIN, edgecolor=INK, zorder=4)
                ax.add_patch(tri)
        if i % 3 == 0:
            ax.text(xR + 0.08, (yb + yt) / 2, f"λ{i+1}", fontsize=5.6,
                    ha="left", va="center", color=INK)

    y_top = die_ys[-1][1]
    y_hand = die_ys[n_lower - 1][1] + gap * 0.5

    ax.add_patch(Rectangle((col_x - 0.38, y0), 0.76, y_hand - y0,
                           fill=False, lw=LW_DASH, edgecolor=INK, linestyle=(0, (2.5, 1.6)), zorder=1))
    ax.plot([col_x, col_x], [3.12, y_hand], color=INK, lw=0.9, zorder=3)

    ty0 = y_hand - 0.08
    trans = Polygon([
        (col_x - 0.55, ty0),
        (col_x + 0.55, ty0),
        (edgeR + 0.15, ty0 + 0.62),
        (edgeL - 0.15, ty0 + 0.62),
    ], closed=True, fill=False, lw=LW, edgecolor=INK, zorder=5)
    ax.add_patch(trans)
    ax.text(col_x, ty0 + 0.28, "710", fontsize=FS_SMALL, ha="center", va="center", color=INK)

    ax.add_patch(Rectangle((edgeL - 0.22, y_hand + 0.55), 0.44, y_top - (y_hand + 0.55),
                           fill=False, lw=LW_DASH, edgecolor=INK, linestyle=(0, (2.5, 1.6)), zorder=1))
    ax.add_patch(Rectangle((edgeR - 0.22, y_hand + 0.55), 0.44, y_top - (y_hand + 0.55),
                           fill=False, lw=LW_DASH, edgecolor=INK, linestyle=(0, (2.5, 1.6)), zorder=1))
    ax.plot([edgeL, edgeL], [y_hand + 0.62, y_top + 0.05], color=INK, lw=0.9, zorder=3)
    ax.plot([edgeR, edgeR], [y_hand + 0.62, y_top + 0.05], color=INK, lw=0.9, zorder=3)

    ax.add_patch(Rectangle((xL, y_top + 0.08), xR - xL, 0.95,
                           fill=False, lw=LW, edgecolor=INK, zorder=3))
    ax.text((xL + xR) / 2, y_top + 0.55, "300   top latching storage", fontsize=FS_SMALL,
            ha="center", va="center", color=INK)

    ax.plot([xR + 0.72, xR + 0.72], [base_y0, y_top + 1.03], color=INK, lw=1.15, zorder=3)
    ax.plot([xR + 0.84, xR + 0.84], [base_y0, y_top + 1.03], color=INK, lw=1.15, zorder=3)
    ax.text(xR + 0.98, (base_y0 + y_top) / 2, "130", fontsize=FS, ha="left", va="center", color=INK,
            rotation=90)

    ax.text(0.22, 12.55, "Implementation options\n(not the conception):", fontsize=6.1,
            ha="left", va="top", color=INK)
    ax.text(0.22, 11.55, "800  off-stack comb laser\n810  fiber feed to the base\n     only (no fiber in the tower)\n820  base coupler\n830  few TFLN switches\n     at shaft entry\nSiN  passive paths in the stack",
            fontsize=5.9, ha="left", va="top", color=INK, linespacing=1.38)
    ax.text(0.22, 8.55, "The elements kept:\n0/1 short/long split,\ncommon bit on short path,\ntop latch (deskew and\nfire-on-change),\nper-layer color,\nhybrid shaft-to-edge,\nfast shaft / edge fan-out.",
            fontsize=5.9, ha="left", va="top", color=INK, linespacing=1.38)
    ax.text(xR + 0.58, y0 + 0.15, "SiN passive\nprism paths", fontsize=6.0,
            ha="left", va="bottom", color=INK)

    fig.text(0.97, 0.012, "FIG. 8(a)", fontsize=FS_FIG, fontweight="bold",
             ha="right", va="bottom", color=INK)
    for ext in ("png", "svg"):
        fig.savefig(os.path.join(OUT, f"fig8a-improved-architecture.{ext}"),
                    dpi=220, facecolor=BG, edgecolor="none")
    plt.close(fig)


def fig8b:
    """FIG. 8(b) — reworked 15-version family table (engineering estimates)."""
    fig = plt.figure(figsize=(7.4, 6.15))
    fig.patch.set_facecolor(BG)
    axb = fig.add_axes([0.03, 0.06, 0.94, 0.90])
    axb.set_xlim(0, 1)
    axb.set_ylim(0, 1)
    axb.axis("off")
    axb.set_facecolor(BG)
    axb.text(0.0, 0.985, "Reworked fifteen-version family. Speeds unchanged. In-stack power and relative build cost/complexity",
             fontsize=7.0, ha="left", va="top", color=INK)
    axb.text(0.0, 0.945, "are engineering estimates, not measurements. Planning model: Section 19 (P0 = 10 W at C-2000).",
             fontsize=7.0, ha="left", va="top", color=INK)
    axb.text(0.0, 0.908, "Rel. cost is indexed to the previous C-2000 build = 1.00. Section 18 family is the alternative option.",
             fontsize=6.6, ha="left", va="top", color=INK)

    rows = [
        ["ID", "Tier", "Bits", "TB/s", "Est. in-stack W  before → after", "Rel. cost  before → after"],
        ["C-2000", "Commercial", "2,000", "2.000", "10.5 → 1.9", "1.00 → 0.80"],
        ["C-2250", "Commercial", "2,250", "2.250", "14.3 → 2.1", "1.10 → 0.85"],
        ["C-2500", "Commercial", "2,500", "2.500", "19.2 → 2.4", "1.20 → 0.90"],
        ["C-2750", "Commercial", "2,750", "2.750", "21.0 → 2.5", "1.25 → 0.92"],
        ["C-3000", "Commercial", "3,000", "3.000", "22.9 → 2.6", "1.30 → 0.95"],
        ["P-2000", "Private", "2,000", "2.750", "43.9 → 3.7", "1.85 → 1.15"],
        ["P-2250", "Private", "2,250", "3.094", "49.1 → 4.0", "1.90 → 1.18"],
        ["P-2500", "Private", "2,500", "3.438", "71.1 → 4.2", "2.15 → 1.22"],
        ["P-2750", "Private", "2,750", "3.781", "101.8 → 4.5", "2.40 → 1.25"],
        ["P-3000", "Private", "3,000", "4.125", "110.7 → 4.8", "2.50 → 1.28"],
        ["M-2000", "Military", "2,000", "2.500", "22.8 → 2.6", "1.55 → 1.15"],
        ["M-2250", "Military", "2,250", "2.813", "25.4 → 2.7", "1.60 → 1.18"],
        ["M-2500", "Military", "2,500", "3.125", "28.0 → 2.9", "1.65 → 1.22"],
        ["M-2750", "Military", "2,750", "3.438", "39.9 → 3.0", "1.85 → 1.25"],
        ["M-3000", "Military", "3,000", "3.750", "43.3 → 3.1", "1.95 → 1.28"],
    ]
    col_x = [0.00, 0.11, 0.28, 0.40, 0.52, 0.78]
    n = len(rows)
    y1, y0t = 0.88, 0.07
    row_h = (y1 - y0t) / n
    for r, row in enumerate(rows):
        y = y1 - (r + 1) * row_h
        if r == 0:
            axb.add_patch(Rectangle((0.0, y), 1.0, row_h, facecolor="0.90",
                                    edgecolor=INK, lw=0.5, zorder=1))
        elif row[0].startswith("P"):
            axb.add_patch(Rectangle((0.0, y), 1.0, row_h, facecolor="0.96",
                                    edgecolor="none", lw=0, zorder=1))
        axb.add_patch(Rectangle((0.0, y), 1.0, row_h, fill=False,
                                edgecolor=INK, lw=0.4, zorder=2))
        for x, cell in zip(col_x, row):
            axb.text(x + 0.008, y + row_h * 0.5, cell,
                     fontsize=7.0 if r else 6.8,
                     ha="left", va="center", color=INK,
                     fontweight="bold" if r == 0 else "normal", zorder=3)
    axb.text(0.0, 0.015, "Private default is 16 layers (20/24-layer capacity remains an option). Military keeps 20% spare lanes and hardening.",
             fontsize=6.2, ha="left", va="bottom", color=INK)
    fig.text(0.97, 0.012, "FIG. 8(b)", fontsize=FS_FIG, fontweight="bold",
             ha="right", va="bottom", color=INK)
    for ext in ("png", "svg"):
        fig.savefig(os.path.join(OUT, f"fig8b-family-table.{ext}"),
                    dpi=220, facecolor=BG, edgecolor="none")
    plt.close(fig)


def fig8:
    """Write both FIG. 8 panels, and a combined reference copy."""
    fig8a
    fig8b
    # Keep a combined copy under the original filename for the file list / archive.
    # (The PDF uses the two separate, readable panels.)
    import shutil
    # Rebuild a simple combined by stacking the two PNGs if needed later; call both already saved.
    # Also emit the combined name as a vertical stack for convenience.
    from PIL import Image
    a = Image.open(os.path.join(OUT, "fig8a-improved-architecture.png")).convert("RGB")
    b = Image.open(os.path.join(OUT, "fig8b-family-table.png")).convert("RGB")
    w = max(a.width, b.width)
    # scale both to same width
    def _fit(im, w):
        if im.width == w:
            return im
        h = int(round(im.height * (w / im.width)))
        return im.resize((w, h), Image.Resampling.LANCZOS)
    a, b = _fit(a, w), _fit(b, w)
    combo = Image.new("RGB", (w, a.height + b.height), (255, 255, 255))
    combo.paste(a, (0, 0))
    combo.paste(b, (0, a.height))
    combo.save(os.path.join(OUT, "fig8-improved-architecture-family.png"), dpi=(220, 220))




def fig9a:
    """FIG. 9(a) — new high-width family bandwidth vs HBM4E / illustrative HBM5."""
    import numpy as np

    widths = [4096, 5120, 6144, 7168, 8192]
    comm = [8.192, 10.240, 12.288, 14.336, 16.384]
    priv = [10.240, 12.800, 15.360, 17.920, 20.480]
    mil  = [9.216, 11.520, 13.824, 16.128, 18.432]

    fig = plt.figure(figsize=(7.4, 5.45))
    fig.patch.set_facecolor(BG)
    ax = fig.add_axes([0.11, 0.22, 0.86, 0.66])
    ax.set_facecolor(BG)

    x = np.arange(len(widths), dtype=float)
    w = 0.25
    bars_c = ax.bar(x - w, comm, w, label="Commercial (16 Gb/s per bit)",
                    facecolor="white", edgecolor=INK, linewidth=1.05, zorder=3)
    bars_p = ax.bar(x,     priv, w, label="Private, advanced (20 Gb/s per bit)",
                    facecolor="0.35", edgecolor=INK, linewidth=1.05, zorder=3)
    bars_m = ax.bar(x + w, mil,  w, label="Military, hardened (18 Gb/s per bit)",
                    facecolor="white", edgecolor=INK, linewidth=1.05,
                    hatch="///", zorder=3)

    ax.axhline(4.0, color=INK, lw=0.8, ls="--", zorder=2)
    ax.axhline(8.0, color=INK, lw=0.8, ls=":", zorder=2)

    ax.set_xticks(x)
    ax.set_xticklabels(["4,096", "5,120", "6,144", "7,168", "8,192"], fontsize=8.2)
    ax.set_xlabel("Logical interface width per tower (bits)", fontsize=9, labelpad=4)
    ax.set_ylabel("Example bandwidth per tower (TB/s)", fontsize=9, labelpad=6)
    ax.set_ylim(0, 23.5)
    ax.set_xlim(-0.55, 4.55)
    ax.tick_params(axis="y", labelsize=8.0)
    for spine in ("top", "right"):
        ax.spines[spine].set_visible(False)
    for spine in ("left", "bottom"):
        ax.spines[spine].set_color(INK)
        ax.spines[spine].set_linewidth(0.8)
    ax.yaxis.grid(True, ls=":", lw=0.5, color="0.55", zorder=1)
    ax.set_axisbelow(True)

    def _lab(bars, vals):
        for b, v in zip(bars, vals):
            ax.text(b.get_x + b.get_width / 2, v + 0.18, f"{v:.3f}",
                    ha="center", va="bottom", fontsize=5.6, color=INK)

    _lab(bars_c, comm)
    _lab(bars_p, priv)
    _lab(bars_m, mil)

    fig.legend(handles=[bars_c, bars_p, bars_m],
               loc="upper center", ncol=3, fontsize=6.8,
               frameon=True, fancybox=False, edgecolor=INK, framealpha=1.0,
               bbox_to_anchor=(0.54, 0.995), borderpad=0.45, handlelength=1.5)

    fig.text(0.11, 0.105,
             "All values are engineering-estimate examples under the stated per-bit rates (Section 20), not measurements.",
             fontsize=6.5, ha="left", va="center", color=INK)
    fig.text(0.11, 0.070,
             "Dashed line: Samsung published HBM4E of 4 TB/s per 16-high, 2,048-bit stack at up to 16 Gbps/pin.",
             fontsize=6.5, ha="left", va="center", color=INK)
    fig.text(0.11, 0.035,
             "Dotted line: 8 TB/s, an illustrative reading of “2× HBM4E” using Samsung’s 4 TB/s product figure, not a JEDEC HBM5 number.",
             fontsize=6.5, ha="left", va="center", color=INK)
    fig.text(0.97, 0.008, "FIG. 9(a)", fontsize=FS_FIG, fontweight="bold",
             ha="right", va="bottom", color=INK)

    for ext in ("png", "svg"):
        fig.savefig(os.path.join(OUT, f"fig9a-high-width-bandwidth.{ext}"),
                    dpi=220, facecolor=BG, edgecolor="none")
    plt.close(fig)


def fig9b:
    """FIG. 9(b) — high-width fifteen-version table with power and cost estimates."""
    fig = plt.figure(figsize=(7.4, 6.25))
    fig.patch.set_facecolor(BG)
    axb = fig.add_axes([0.03, 0.06, 0.94, 0.90])
    axb.set_xlim(0, 1)
    axb.set_ylim(0, 1)
    axb.axis("off")
    axb.set_facecolor(BG)
    axb.text(0.0, 0.985, "High-width fifteen-version family on the improved best-feasible architecture (Section 20).",
             fontsize=6.9, ha="left", va="top", color=INK)
    axb.text(0.0, 0.948, "Speeds and watts are engineering estimates, not measurements. Rel. cost is indexed to C-4096 = 1.00.",
             fontsize=6.5, ha="left", va="top", color=INK)
    axb.text(0.0, 0.912, "Earlier 2,000–3,000-bit families (Sections 18 and 19) are kept as alternatives.",
             fontsize=6.5, ha="left", va="top", color=INK)

    rows = [
        ["ID", "Tier", "Bits", "TB/s", "Est. in-stack W", "Est. ext. laser W", "Rel. cost"],
        ["C-4096", "Commercial", "4,096", "8.192", "8.2", "135.6", "1.00"],
        ["C-5120", "Commercial", "5,120", "10.240", "9.9", "169.5", "1.12"],
        ["C-6144", "Commercial", "6,144", "12.288", "11.6", "203.4", "1.25"],
        ["C-7168", "Commercial", "7,168", "14.336", "13.3", "237.3", "1.38"],
        ["C-8192", "Commercial", "8,192", "16.384", "15.0", "271.2", "1.50"],
        ["P-4096", "Private", "4,096", "10.240", "9.9", "169.5", "1.23"],
        ["P-5120", "Private", "5,120", "12.800", "12.0", "211.8", "1.38"],
        ["P-6144", "Private", "6,144", "15.360", "14.1", "254.2", "1.54"],
        ["P-7168", "Private", "7,168", "17.920", "16.2", "296.6", "1.69"],
        ["P-8192", "Private", "8,192", "20.480", "18.3", "338.9", "1.85"],
        ["M-4096", "Military", "4,096", "9.216", "10.0", "171.4", "1.31"],
        ["M-5120", "Military", "5,120", "11.520", "12.1", "214.3", "1.47"],
        ["M-6144", "Military", "6,144", "13.824", "14.3", "257.1", "1.63"],
        ["M-7168", "Military", "7,168", "16.128", "16.4", "300.0", "1.79"],
        ["M-8192", "Military", "8,192", "18.432", "18.5", "342.8", "1.94"],
    ]
    col_x = [0.00, 0.12, 0.28, 0.40, 0.52, 0.68, 0.86]
    n = len(rows)
    y1, y0t = 0.885, 0.08
    row_h = (y1 - y0t) / n
    for r, row in enumerate(rows):
        y = y1 - (r + 1) * row_h
        if r == 0:
            axb.add_patch(Rectangle((0.0, y), 1.0, row_h, facecolor="0.90",
                                    edgecolor=INK, lw=0.5, zorder=1))
        elif row[0].startswith("P"):
            axb.add_patch(Rectangle((0.0, y), 1.0, row_h, facecolor="0.96",
                                    edgecolor="none", lw=0, zorder=1))
        axb.add_patch(Rectangle((0.0, y), 1.0, row_h, fill=False,
                                edgecolor=INK, lw=0.4, zorder=2))
        for x, cell in zip(col_x, row):
            axb.text(x + 0.008, y + row_h * 0.5, cell,
                     fontsize=6.9 if r else 6.5,
                     ha="left", va="center", color=INK,
                     fontweight="bold" if r == 0 else "normal", zorder=3)
    axb.text(0.0, 0.015, "Military includes 20% spare lanes and hardening. Top tier is limited mainly by external laser power and by base-die / beachfront I/O, not by shaft packing at 16 λ × 200 Gb/s.",
             fontsize=5.9, ha="left", va="bottom", color=INK)
    fig.text(0.97, 0.012, "FIG. 9(b)", fontsize=FS_FIG, fontweight="bold",
             ha="right", va="bottom", color=INK)
    for ext in ("png", "svg"):
        fig.savefig(os.path.join(OUT, f"fig9b-high-width-family.{ext}"),
                    dpi=220, facecolor=BG, edgecolor="none")
    plt.close(fig)


def fig9:
    fig9a
    fig9b



def fig10a:
    """FIG. 10(a) — preferred nine-version family bandwidth vs HBM4E / illustrative 8 TB/s."""
    import numpy as np

    widths = [8192, 12288, 16384]
    comm = [16.384, 24.576, 32.768]
    priv = [18.432, 27.648, 36.864]
    mil  = [17.408, 26.112, 34.816]

    fig = plt.figure(figsize=(7.4, 5.45))
    fig.patch.set_facecolor(BG)
    ax = fig.add_axes([0.11, 0.22, 0.86, 0.66])
    ax.set_facecolor(BG)

    x = np.arange(len(widths), dtype=float)
    w = 0.25
    bars_c = ax.bar(x - w, comm, w, label="Commercial (16 Gb/s per bit)",
                    facecolor="white", edgecolor=INK, linewidth=1.05, zorder=3)
    bars_p = ax.bar(x,     priv, w, label="Private, advanced (18 Gb/s per bit)",
                    facecolor="0.35", edgecolor=INK, linewidth=1.05, zorder=3)
    bars_m = ax.bar(x + w, mil,  w, label="Military, hardened (17 Gb/s per bit)",
                    facecolor="white", edgecolor=INK, linewidth=1.05,
                    hatch="///", zorder=3)

    ax.axhline(4.0, color=INK, lw=0.8, ls="--", zorder=2)
    ax.axhline(8.0, color=INK, lw=0.8, ls=":", zorder=2)

    ax.set_xticks(x)
    ax.set_xticklabels(["8,192\nentry", "12,288\nmid", "16,384\ntop"], fontsize=8.2)
    ax.set_xlabel("Logical interface width per tower (bits)", fontsize=9, labelpad=4)
    ax.set_ylabel("Example bandwidth per tower (TB/s)", fontsize=9, labelpad=6)
    ax.set_ylim(0, 43.0)
    ax.set_xlim(-0.55, 2.55)
    ax.tick_params(axis="y", labelsize=8.0)
    for spine in ("top", "right"):
        ax.spines[spine].set_visible(False)
    for spine in ("left", "bottom"):
        ax.spines[spine].set_color(INK)
        ax.spines[spine].set_linewidth(0.8)
    ax.yaxis.grid(True, ls=":", lw=0.5, color="0.55", zorder=1)
    ax.set_axisbelow(True)

    def _lab(bars, vals):
        for b, v in zip(bars, vals):
            ax.text(b.get_x + b.get_width / 2, v + 0.35, f"{v:.3f}",
                    ha="center", va="bottom", fontsize=6.2, color=INK)

    _lab(bars_c, comm)
    _lab(bars_p, priv)
    _lab(bars_m, mil)

    fig.legend(handles=[bars_c, bars_p, bars_m],
               loc="upper center", ncol=3, fontsize=6.8,
               frameon=True, fancybox=False, edgecolor=INK, framealpha=1.0,
               bbox_to_anchor=(0.54, 0.995), borderpad=0.45, handlelength=1.5)

    fig.text(0.11, 0.105,
             "Nine headline versions (3 widths × 3 lines). All values are engineering-estimate examples under the stated rates (Section 21), not measurements.",
             fontsize=6.4, ha="left", va="center", color=INK)
    fig.text(0.11, 0.070,
             "Dashed line: Samsung published HBM4E of 4 TB/s per 16-high, 2,048-bit stack at up to 16 Gbps/pin.",
             fontsize=6.5, ha="left", va="center", color=INK)
    fig.text(0.11, 0.035,
             "Dotted line: 8 TB/s, an illustrative reading of “2× HBM4E” using Samsung’s 4 TB/s product figure, not a JEDEC HBM5 number.",
             fontsize=6.5, ha="left", va="center", color=INK)
    fig.text(0.97, 0.008, "FIG. 10(a)", fontsize=FS_FIG, fontweight="bold",
             ha="right", va="bottom", color=INK)

    for ext in ("png", "svg"):
        fig.savefig(os.path.join(OUT, f"fig10a-highest-width-bandwidth.{ext}"),
                    dpi=220, facecolor=BG, edgecolor="none")
    plt.close(fig)


def fig10b:
    """FIG. 10(b) — nine-version headline table with power and cost estimates."""
    fig = plt.figure(figsize=(7.4, 4.85))
    fig.patch.set_facecolor(BG)
    axb = fig.add_axes([0.03, 0.08, 0.94, 0.88])
    axb.set_xlim(0, 1)
    axb.set_ylim(0, 1)
    axb.axis("off")
    axb.set_facecolor(BG)
    axb.text(0.0, 0.985, "Preferred nine-version family (entry / mid / top × commercial, private, military). Section 21.",
             fontsize=6.9, ha="left", va="top", color=INK)
    axb.text(0.0, 0.942, "Speeds and watts are engineering estimates, not measurements, under the tightened (BF, 6.0 dB) path budget. Rel. cost: C-8192 = 1.00.",
             fontsize=6.3, ha="left", va="top", color=INK)
    axb.text(0.0, 0.900, "A five-width, fifteen-version breakdown of the same range is an appendix only. Earlier families (Sections 18–20) remain alternatives.",
             fontsize=6.3, ha="left", va="top", color=INK)

    rows = [
        ["ID", "Tier", "Bits", "TB/s", "Est. in-stack W", "Est. ext. laser W (BF)", "Rel. cost"],
        ["C-8192",  "Commercial, entry", "8,192",  "16.384", "8.5",  "142.4", "1.00"],
        ["C-12288", "Commercial, mid",   "12,288", "24.576", "12.1", "213.5", "1.25"],
        ["C-16384", "Commercial, top",   "16,384", "32.768", "15.6", "284.7", "1.50"],
        ["P-8192",  "Private, entry",    "8,192",  "18.432", "9.4",  "160.2", "1.23"],
        ["P-12288", "Private, mid",      "12,288", "27.648", "13.4", "240.2", "1.54"],
        ["P-16384", "Private, top",      "16,384", "36.864", "17.4", "320.3", "1.85"],
        ["M-8192",  "Military, entry",   "8,192",  "17.408", "9.9",  "169.7", "1.31"],
        ["M-12288", "Military, mid",     "12,288", "26.112", "14.1", "254.6", "1.63"],
        ["M-16384", "Military, top",     "16,384", "34.816", "18.4", "339.4", "1.94"],
    ]
    col_x = [0.00, 0.12, 0.34, 0.46, 0.57, 0.72, 0.90]
    n = len(rows)
    y1, y0t = 0.868, 0.10
    row_h = (y1 - y0t) / n
    for r, row in enumerate(rows):
        y = y1 - (r + 1) * row_h
        if r == 0:
            axb.add_patch(Rectangle((0.0, y), 1.0, row_h, facecolor="0.90",
                                    edgecolor=INK, lw=0.5, zorder=1))
        elif row[0].startswith("P"):
            axb.add_patch(Rectangle((0.0, y), 1.0, row_h, facecolor="0.96",
                                    edgecolor="none", lw=0, zorder=1))
        axb.add_patch(Rectangle((0.0, y), 1.0, row_h, fill=False,
                                edgecolor=INK, lw=0.4, zorder=2))
        for x, cell in zip(col_x, row):
            axb.text(x + 0.008, y + row_h * 0.5, cell,
                     fontsize=6.9 if r else 6.2,
                     ha="left", va="center", color=INK,
                     fontweight="bold" if r == 0 else "normal", zorder=3)
    axb.text(0.0, 0.015, "Military includes 20% spare lanes and hardening. Conservative 8.8 dB budget is about 1.90× the BF laser watts (P-16384 ≈ 610 W CB). See Section 21.3.",
             fontsize=5.9, ha="left", va="bottom", color=INK)
    fig.text(0.97, 0.012, "FIG. 10(b)", fontsize=FS_FIG, fontweight="bold",
             ha="right", va="bottom", color=INK)
    for ext in ("png", "svg"):
        fig.savefig(os.path.join(OUT, f"fig10b-highest-width-family.{ext}"),
                    dpi=220, facecolor=BG, edgecolor="none")
    plt.close(fig)


def fig10:
    fig10a
    fig10b


def fig11a:
    """FIG. 11(a) — preferred on-GPU placement, side view."""
    fig, ax = plt.subplots(figsize=(7.4, 6.15))
    _setup(fig, ax, (0, 14.2), (0, 13.2))

    # Off-assembly comb at left
    ax.add_patch(Rectangle((0.25, 6.4), 2.15, 2.15, fill=False, lw=LW, edgecolor=INK, zorder=3))
    ax.text(1.325, 7.85, "800", fontsize=FS, ha="center", va="center", color=INK)
    ax.text(1.325, 7.25, "off-assembly", fontsize=5.8, ha="center", va="center", color=INK)
    ax.text(1.325, 6.85, "comb laser", fontsize=5.8, ha="center", va="center", color=INK)

    # Heat away from assembly
    ax.annotate("", xy=(0.35, 9.15), xytext=(1.3, 8.55),
                arrowprops=dict(arrowstyle="->", color=INK, lw=0.9))
    ax.text(0.30, 9.55, "laser heat\nkept off the\n3D assembly", fontsize=5.6,
            ha="left", va="bottom", color=INK)

    # GPU logic die (bottom, wide)
    gpu_x0, gpu_x1 = 3.55, 11.55
    gpu_y0, gpu_y1 = 1.15, 2.85
    ax.add_patch(Rectangle((gpu_x0, gpu_y0), gpu_x1 - gpu_x0, gpu_y1 - gpu_y0,
                           fill=False, lw=LW, edgecolor=INK, zorder=3))
    ax.text((gpu_x0 + gpu_x1) / 2, (gpu_y0 + gpu_y1) / 2,
            "900   GPU / processor logic die", fontsize=FS_SMALL,
            ha="center", va="center", color=INK)

    # Residual GPU heat arrow (honest)
    ax.annotate("", xy=(10.85, 6.8), xytext=(10.85, 2.9),
                arrowprops=dict(arrowstyle="->", color=INK, lw=0.7,
                                linestyle="dashed"))
    ax.text(11.05, 5.1, "GPU heat still\nreaches the DRAM\n(not cancelled)", fontsize=5.5,
            ha="left", va="center", color=INK)

    # Interlayer optical die
    il_y0, il_y1 = 2.95, 4.15
    ax.add_patch(Rectangle((gpu_x0, il_y0), gpu_x1 - gpu_x0, il_y1 - il_y0,
                           fill=False, lw=LW, edgecolor=INK, zorder=3))
    ax.text((gpu_x0 + gpu_x1) / 2, 3.72, "910   interlayer optical die", fontsize=FS_SMALL,
            ha="center", va="center", color=INK)
    # coupler and TFLN in the interlayer
    ax.add_patch(Rectangle((4.05, 3.15), 1.15, 0.72, fill=False, lw=LW_THIN, edgecolor=INK, zorder=4))
    ax.text(4.625, 3.51, "820", fontsize=6.0, ha="center", va="center", color=INK)
    ax.add_patch(Rectangle((5.40, 3.15), 1.15, 0.72, fill=False, lw=LW_THIN, edgecolor=INK, zorder=4))
    ax.text(5.975, 3.51, "830", fontsize=6.0, ha="center", va="center", color=INK)

    # Fiber from comb to coupler
    ax.plot([2.40, 4.05], [7.15, 7.15], color=INK, lw=1.05, zorder=5)
    ax.plot([4.05, 4.05], [7.15, 3.51], color=INK, lw=1.05, zorder=5)
    ax.plot([4.05, 4.05], [3.51, 3.51], color=INK, lw=1.05)
    ax.plot(4.05, 3.51, "o", color=INK, ms=2.4, zorder=6)
    ax.text(2.48, 7.42, "810",
            fontsize=6.2, ha="left", va="bottom", color=INK)

    # Memory stack on the interlayer
    xL, xR = 4.55, 10.55
    y0 = 4.28
    n_dies = 8
    n_lower = 3
    die_h = 0.52
    gap = 0.07
    col_x = (xL + xR) / 2
    edgeL, edgeR = xL + 0.85, xR - 0.85
    die_ys = []
    for i in range(n_dies):
        yb = y0 + i * (die_h + gap)
        yt = yb + die_h
        die_ys.append((yb, yt))
        ax.add_patch(Rectangle((xL, yb), xR - xL, die_h,
                               fill=False, lw=LW, edgecolor=INK, zorder=2))
        py = yb + 0.10
        ph = die_h - 0.20
        pw = 0.36
        if i < n_lower:
            tri = Polygon([
                (col_x - 0.16, py),
                (col_x + pw, py),
                (col_x - 0.16, py + ph),
            ], closed=True, fill=False, lw=LW_THIN, edgecolor=INK, zorder=4)
            ax.add_patch(tri)
        else:
            for ex, sign in ((edgeL, 1), (edgeR, -1)):
                tri = Polygon([
                    (ex - sign * 0.04, py),
                    (ex + sign * pw, py),
                    (ex - sign * 0.04, py + ph),
                ], closed=True, fill=False, lw=LW_THIN, edgecolor=INK, zorder=4)
                ax.add_patch(tri)

    y_top = die_ys[-1][1]
    y_hand = die_ys[n_lower - 1][1] + gap * 0.5

    ax.add_patch(Rectangle((col_x - 0.32, y0), 0.64, y_hand - y0,
                           fill=False, lw=LW_DASH, edgecolor=INK, linestyle=(0, (2.5, 1.6)), zorder=1))
    # shaft from interlayer switches up
    ax.plot([col_x, col_x], [3.87, y_hand], color=INK, lw=0.9, zorder=3)

    ty0 = y_hand - 0.06
    trans = Polygon([
        (col_x - 0.48, ty0),
        (col_x + 0.48, ty0),
        (edgeR + 0.12, ty0 + 0.50),
        (edgeL - 0.12, ty0 + 0.50),
    ], closed=True, fill=False, lw=LW, edgecolor=INK, zorder=5)
    ax.add_patch(trans)
    ax.text(col_x, ty0 + 0.22, "710", fontsize=FS_SMALL, ha="center", va="center", color=INK)

    ax.add_patch(Rectangle((edgeL - 0.18, y_hand + 0.45), 0.36, y_top - (y_hand + 0.45),
                           fill=False, lw=LW_DASH, edgecolor=INK, linestyle=(0, (2.5, 1.6)), zorder=1))
    ax.add_patch(Rectangle((edgeR - 0.18, y_hand + 0.45), 0.36, y_top - (y_hand + 0.45),
                           fill=False, lw=LW_DASH, edgecolor=INK, linestyle=(0, (2.5, 1.6)), zorder=1))
    ax.plot([edgeL, edgeL], [y_hand + 0.50, y_top + 0.04], color=INK, lw=0.9, zorder=3)
    ax.plot([edgeR, edgeR], [y_hand + 0.50, y_top + 0.04], color=INK, lw=0.9, zorder=3)

    ax.add_patch(Rectangle((xL, y_top + 0.06), xR - xL, 0.72,
                           fill=False, lw=LW, edgecolor=INK, zorder=3))
    ax.text((xL + xR) / 2, y_top + 0.42, "300   top latching storage", fontsize=FS_SMALL,
            ha="center", va="center", color=INK)

    # Power rails
    ax.plot([xR + 0.55, xR + 0.55], [gpu_y0, y_top + 0.78], color=INK, lw=1.15, zorder=3)
    ax.plot([xR + 0.67, xR + 0.67], [gpu_y0, y_top + 0.78], color=INK, lw=1.15, zorder=3)
    ax.text(xR + 0.80, (gpu_y0 + y_top) / 2, "130", fontsize=FS, ha="left", va="center", color=INK,
            rotation=90)

    # Left notes
    ax.text(0.22, 12.85, "Placement (2), co-equal preferred embodiment (implementation option, not the conception):",
            fontsize=6.1, ha="left", va="top", color=INK)
    ax.text(0.22, 12.25, "optical memory stack mounted on the GPU;\nlight enters through the interlayer die;\ncomb laser remains off the 3D assembly.",
            fontsize=5.9, ha="left", va="top", color=INK, linespacing=1.35)
    ax.text(0.22, 5.95, "810  fiber to interlayer only\n     (no fiber in the tower)\n820  base / interlayer coupler\n830  few TFLN path-select\n     switches\n710  shaft-to-edge transition\n130  metal power / ground",
            fontsize=5.6, ha="left", va="top", color=INK, linespacing=1.32)
    ax.text(0.22, 3.55, "The elements in the tower\nare unchanged (0/1 split,\ntop latch, hybrid route).",
            fontsize=5.7, ha="left", va="top", color=INK, linespacing=1.35)

    fig.text(0.97, 0.012, "FIG. 11(a)", fontsize=FS_FIG, fontweight="bold",
             ha="right", va="bottom", color=INK)
    fig.subplots_adjust(left=0.02, right=0.98, top=0.98, bottom=0.04)
    for ext in ("png", "svg"):
        fig.savefig(os.path.join(OUT, f"fig11a-on-gpu-placement.{ext}"),
                    dpi=220, facecolor=BG, edgecolor="none")
    plt.close(fig)


def fig11b:
    """FIG. 11(b) — fallback beside-GPU placement, side / package view."""
    fig, ax = plt.subplots(figsize=(7.4, 5.35))
    _setup(fig, ax, (0, 14.2), (0, 10.4))

    # Interposer
    ax.add_patch(Rectangle((0.70, 1.15), 12.80, 0.95, fill=False, lw=LW, edgecolor=INK, zorder=2))
    ax.text(7.10, 1.55, "920   interposer / 2.5D package substrate", fontsize=FS_SMALL,
            ha="center", va="center", color=INK)

    # GPU on the left
    ax.add_patch(Rectangle((1.05, 2.25), 4.30, 4.55, fill=False, lw=LW, edgecolor=INK, zorder=3))
    ax.text(3.20, 4.55, "900", fontsize=FS, ha="center", va="center", color=INK)
    ax.text(3.20, 4.05, "GPU / processor", fontsize=6.2, ha="center", va="center", color=INK)
    ax.text(3.20, 3.65, "logic die", fontsize=6.2, ha="center", va="center", color=INK)
    # photonic port on GPU
    ax.add_patch(Rectangle((4.55, 2.50), 0.65, 0.85, fill=False, lw=LW_THIN, edgecolor=INK, zorder=4))
    ax.text(4.875, 2.92, "port", fontsize=5.4, ha="center", va="center", color=INK)

    # Stack on the right — compact tower
    sL, sR = 7.55, 12.55
    base_y0, base_y1 = 2.25, 3.25
    ax.add_patch(Rectangle((sL, base_y0), sR - sL, base_y1 - base_y0,
                           fill=False, lw=LW, edgecolor=INK, zorder=3))
    ax.text(sL + 0.12, 2.90, "100  stack base die", fontsize=FS_SMALL,
            ha="left", va="center", color=INK)
    ax.add_patch(Rectangle((10.70, 2.45), 1.10, 0.60, fill=False, lw=LW_THIN, edgecolor=INK, zorder=4))
    ax.text(11.25, 2.75, "820", fontsize=6.2, ha="center", va="center", color=INK)

    y0 = 3.35
    n_dies = 6
    n_lower = 2
    die_h = 0.42
    gap = 0.06
    col_x = (sL + sR) / 2
    edgeL, edgeR = sL + 0.75, sR - 0.75
    die_ys = []
    for i in range(n_dies):
        yb = y0 + i * (die_h + gap)
        yt = yb + die_h
        die_ys.append((yb, yt))
        ax.add_patch(Rectangle((sL, yb), sR - sL, die_h,
                               fill=False, lw=LW, edgecolor=INK, zorder=2))
        py = yb + 0.08
        ph = die_h - 0.16
        pw = 0.30
        if i < n_lower:
            ax.add_patch(Polygon([
                (col_x - 0.14, py), (col_x + pw, py), (col_x - 0.14, py + ph),
            ], closed=True, fill=False, lw=LW_THIN, edgecolor=INK, zorder=4))
        else:
            for ex, sign in ((edgeL, 1), (edgeR, -1)):
                ax.add_patch(Polygon([
                    (ex - sign * 0.04, py), (ex + sign * pw, py), (ex - sign * 0.04, py + ph),
                ], closed=True, fill=False, lw=LW_THIN, edgecolor=INK, zorder=4))
    y_top = die_ys[-1][1]
    y_hand = die_ys[n_lower - 1][1] + gap * 0.5
    ax.plot([col_x, col_x], [base_y1 - 0.15, y_hand], color=INK, lw=0.85, zorder=3)
    trans = Polygon([
        (col_x - 0.40, y_hand - 0.05),
        (col_x + 0.40, y_hand - 0.05),
        (edgeR + 0.10, y_hand + 0.40),
        (edgeL - 0.10, y_hand + 0.40),
    ], closed=True, fill=False, lw=LW, edgecolor=INK, zorder=5)
    ax.add_patch(trans)
    ax.plot([edgeL, edgeL], [y_hand + 0.40, y_top + 0.03], color=INK, lw=0.85, zorder=3)
    ax.plot([edgeR, edgeR], [y_hand + 0.40, y_top + 0.03], color=INK, lw=0.85, zorder=3)
    ax.add_patch(Rectangle((sL, y_top + 0.05), sR - sL, 0.58,
                           fill=False, lw=LW, edgecolor=INK, zorder=3))
    ax.text((sL + sR) / 2, y_top + 0.34, "300   top latching storage", fontsize=5.8,
            ha="center", va="center", color=INK)

    # Optical hop on the interposer, replacing PHY
    ax.plot([5.20, 7.75], [2.70, 2.70], color=INK, lw=1.35, zorder=5)
    ax.plot([5.20, 5.20], [2.70, 2.50], color=INK, lw=1.0, zorder=5)
    ax.annotate("", xy=(7.75, 2.70), xytext=(6.9, 2.70),
                arrowprops=dict(arrowstyle="<->", color=INK, lw=1.15))
    ax.text(6.45, 3.05, "930  optical hop", fontsize=6.0, ha="center", va="bottom", color=INK)
    ax.text(6.45, 2.28, "replaces PHY beachfront", fontsize=5.6, ha="center", va="top", color=INK)

    # Off-package comb, top-left of figure area but clearly off the interposer
    ax.add_patch(Rectangle((0.25, 7.55), 2.35, 1.70, fill=False, lw=LW, edgecolor=INK, zorder=3))
    ax.text(1.425, 8.70, "800", fontsize=FS, ha="center", va="center", color=INK)
    ax.text(1.425, 8.20, "off-package", fontsize=5.7, ha="center", va="center", color=INK)
    ax.text(1.425, 7.85, "comb laser", fontsize=5.7, ha="center", va="center", color=INK)
    # fiber to base coupler — run over the top and drop along the right edge, not through the dies
    drop_x = sR + 0.28
    ax.plot([2.60, drop_x], [8.20, 8.20], color=INK, lw=1.0, zorder=5)
    ax.plot([drop_x, drop_x], [8.20, 2.75], color=INK, lw=1.0, zorder=5)
    ax.plot([drop_x, 11.25], [2.75, 2.75], color=INK, lw=1.0, zorder=5)
    ax.plot(11.25, 2.75, "o", color=INK, ms=2.4, zorder=6)
    ax.text(3.0, 8.42, "810  source-delivery fiber (to stack base only)", fontsize=5.8,
            ha="left", va="bottom", color=INK)

    ax.annotate("", xy=(0.40, 9.45), xytext=(1.2, 9.25),
                arrowprops=dict(arrowstyle="->", color=INK, lw=0.8))
    ax.text(0.25, 9.85, "laser heat off the package", fontsize=5.6, ha="left", va="bottom", color=INK)

    ax.text(3.55, 9.95, "Placement (3), co-equal preferred embodiment (implementation option, not the conception):",
            fontsize=6.0, ha="left", va="top", color=INK)
    ax.text(3.55, 9.50, "stack beside the GPU on an interposer; optical hop in place of a classic PHY;\neasier 2.5D build; more independent thermals.",
            fontsize=5.7, ha="left", va="top", color=INK, linespacing=1.35)

    fig.text(0.97, 0.012, "FIG. 11(b)", fontsize=FS_FIG, fontweight="bold",
             ha="right", va="bottom", color=INK)
    fig.subplots_adjust(left=0.02, right=0.98, top=0.98, bottom=0.04)
    for ext in ("png", "svg"):
        fig.savefig(os.path.join(OUT, f"fig11b-beside-gpu-fallback.{ext}"),
                    dpi=220, facecolor=BG, edgecolor="none")
    plt.close(fig)


def fig11:
    fig11a
    fig11b


if __name__ == "__main__":
    fig1
    fig2
    fig3
    fig4
    fig5
    fig6
    fig7
    fig8
    fig9
    fig10
    fig11
    print("wrote figures in", OUT)


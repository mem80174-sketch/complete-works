#!/usr/bin/env python3
"""Public-typical liquid rocket engine, outside and cutaway. NOT the design. No invented sizes."""
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Polygon, FancyArrowPatch, Circle, Arc, Rectangle, Wedge
from matplotlib.lines import Line2D
import numpy as np

fig, axes = plt.subplots(1, 2, figsize=(13.2, 8.4), dpi=150)
fig.patch.set_facecolor("#f7f4ef")

def engine_profile(x0=0.0):
    # x is vertical in engine coords later; here we use y as vertical, x as radius.
    # y: 0 bottom of bell, 1.0 injector face / top of chamber
    ys = np.linspace(0, 1.0, 400)
    r = np.zeros_like(ys)
    for i, y in enumerate(ys):
        if y < 0.52:  # bell, widest at exit
            t = y / 0.52
            r[i] = 0.20 + 0.42 * (1 - t) ** 1.15
        elif y < 0.62:  # throat
            r[i] = 0.20
        else:  # chamber, slightly wider, closed at top
            t = (y - 0.62) / 0.38
            r[i] = 0.20 + 0.12 * np.sin(t * np.pi * 0.72)
    r[-1] = 0.26
    return ys, r

def draw_outside(ax):
    ax.set_xlim(-1.7, 1.7)
    ax.set_ylim(-0.18, 1.42)
    ax.set_aspect("equal")
    ax.axis("off")
    ax.set_title("Outside  (public typical layout)", fontsize=14, pad=8, color="#1c3344")
    ys, r = engine_profile()
    # outer jacket
    ax.fill_betweenx(ys, -r, r, color="#8a97a3", zorder=2)
    ax.fill_betweenx(ys, -r, r, color="#c5ced6", zorder=3, alpha=0.35)
    ax.plot(r, ys, color="#2c3a44", lw=1.4, zorder=4)
    ax.plot(-r, ys, color="#2c3a44", lw=1.4, zorder=4)
    # gimbal / attach at very top
    ax.add_patch(FancyBboxPatch((-0.18, 1.00), 0.36, 0.12, boxstyle="round,pad=0.01,rounding_size=0.04",
                                fc="#5c6b76", ec="#2c3a44", lw=1.2, zorder=5))
    ax.plot([0, 0], [1.12, 1.28], color="#2c3a44", lw=4, solid_capstyle="round", zorder=5)
    ax.plot([-0.10, 0.10], [1.28, 1.28], color="#2c3a44", lw=4, solid_capstyle="round", zorder=5)
    # pumps beside, simple public blocks, not a cycle invention
    ax.add_patch(FancyBboxPatch((-1.22, 0.78), 0.48, 0.28, boxstyle="round,pad=0.01,rounding_size=0.06",
                                fc="#6d7c88", ec="#2c3a44", lw=1.1, zorder=5))
    ax.add_patch(FancyBboxPatch((0.74, 0.78), 0.48, 0.28, boxstyle="round,pad=0.01,rounding_size=0.06",
                                fc="#6d7c88", ec="#2c3a44", lw=1.1, zorder=5))
    ax.plot([-0.74, -0.42], [0.92, 0.92], color="#3d4c58", lw=3, zorder=4)
    ax.plot([0.74, 0.42], [0.92, 0.92], color="#3d4c58", lw=3, zorder=4)
    ax.annotate("Fuel and oxidizer\npumps (often beside)", xy=(-0.98, 0.92), xytext=(-1.55, 0.48),
                fontsize=8.5, ha="center", color="#1c3344",
                arrowprops=dict(arrowstyle="->", color="#1c3344", lw=0.9))
    ax.annotate("Mount / gimbal\n(hangs the engine\nunder the rocket)", xy=(0, 1.22), xytext=(0.85, 1.22),
                fontsize=8.5, ha="left", va="center", color="#1c3344",
                arrowprops=dict(arrowstyle="->", color="#1c3344", lw=0.9))
    ax.annotate("Combustion\nchamber", xy=(0.30, 0.84), xytext=(0.95, 0.62),
                fontsize=8.5, ha="left", color="#1c3344",
                arrowprops=dict(arrowstyle="->", color="#1c3344", lw=0.9))
    ax.annotate("Throat\n(narrowest)", xy=(0.20, 0.57), xytext=(0.85, 0.38),
                fontsize=8.5, ha="left", color="#1c3344",
                arrowprops=dict(arrowstyle="->", color="#1c3344", lw=0.9))
    ax.annotate("Nozzle bell", xy=(0.45, 0.22), xytext=(0.95, 0.14),
                fontsize=8.5, ha="left", color="#1c3344",
                arrowprops=dict(arrowstyle="->", color="#1c3344", lw=0.9))
    ax.annotate("Nozzle exit = tip of the\nengine base / rocket base.\nExhaust comes out here.", xy=(0, 0.02), xytext=(0, -0.16),
                fontsize=8.5, ha="center", color="#8a2b12", fontweight="bold",
                arrowprops=dict(arrowstyle="->", color="#8a2b12", lw=1.1))
    ax.text(0, 1.38, "TOP of the engine is this end", ha="center", fontsize=11, color="#8a2b12", fontweight="bold")

def draw_cutaway(ax):
    ax.set_xlim(-1.7, 1.85)
    ax.set_ylim(-0.18, 1.42)
    ax.set_aspect("equal")
    ax.axis("off")
    ax.set_title("Inside  (cutaway, public typical layout)", fontsize=14, pad=8, color="#1c3344")
    ys, r = engine_profile()
    # right half stays solid-looking jacket, left+center cut away
    ax.fill_betweenx(ys, 0, r, color="#8a97a3", zorder=2)
    ax.fill_betweenx(ys, 0, r, color="#c5ced6", zorder=3, alpha=0.25)
    # cooling channel hint in right wall (public regen), not BT-2 copied art
    rw = r * 0.86
    ax.fill_betweenx(ys, rw, r, color="#c4783a", zorder=4, alpha=0.85)
    ax.plot(r, ys, color="#2c3a44", lw=1.4, zorder=6)
    ax.plot([0, 0], [0, 1.0], color="#2c3a44", lw=0.4, ls=":", zorder=1)
    # left wall of cutaway
    ax.plot(-r, ys, color="#2c3a44", lw=1.4, zorder=6)
    ax.fill_betweenx(ys, -r, -r * 0.86, color="#c4783a", zorder=4, alpha=0.85)
    ax.fill_betweenx(ys, -r * 0.86, 0, color="#f7f4ef", zorder=3)

    # injector / dome = TOP INSIDE
    dome_y = 1.00
    ax.add_patch(FancyBboxPatch((-0.30, 0.97), 0.60, 0.10, boxstyle="round,pad=0.004,rounding_size=0.03",
                                fc="#4d5c68", ec="#2c3a44", lw=1.2, zorder=7))
    # injector face holes
    for x in np.linspace(-0.22, 0.22, 9):
        ax.add_patch(Circle((x, 0.97), 0.015, fc="#1c3344", zorder=8))
    ax.annotate("TOP INSIDE:\ninjector / dome.\nFuel and oxidizer\nspray in here and mix.",
                xy=(0.0, 1.00), xytext=(-1.62, 1.18),
                fontsize=9.2, ha="left", va="center", color="#8a2b12", fontweight="bold",
                arrowprops=dict(arrowstyle="->", color="#8a2b12", lw=1.2),
                bbox=dict(boxstyle="round,pad=0.35", fc="#fde8d8", ec="#8a2b12", lw=0.8))

    # combustion chamber glow
    ch_y = np.linspace(0.62, 0.96, 80)
    ch_r = np.interp(ch_y, ys, r) * 0.86
    ax.fill_betweenx(ch_y, -ch_r, ch_r, color="#f3a23a", alpha=0.55, zorder=3)
    ax.annotate("Combustion chamber\n(hot gas, under the injector)",
                xy=(0.0, 0.82), xytext=(-1.62, 0.78),
                fontsize=8.5, ha="left", va="center", color="#1c3344",
                arrowprops=dict(arrowstyle="->", color="#1c3344", lw=0.9))

    # throat
    ax.annotate("Throat\n(narrowest point)",
                xy=(0.0, 0.57), xytext=(-1.62, 0.52),
                fontsize=8.5, ha="left", va="center", color="#1c3344",
                arrowprops=dict(arrowstyle="->", color="#1c3344", lw=0.9))

    # plume
    py = np.linspace(0.0, 0.52, 60)
    pr = np.interp(py, ys, r) * 0.72
    ax.fill_betweenx(py, -pr, pr, color="#f6c56a", alpha=0.7, zorder=3)
    ax.annotate("Nozzle expands\nthe gas downward",
                xy=(0.15, 0.22), xytext=(-1.62, 0.22),
                fontsize=8.5, ha="left", va="center", color="#1c3344",
                arrowprops=dict(arrowstyle="->", color="#1c3344", lw=0.9))

    ax.annotate("Cooling channels\nin the wall\n(public regen idea:\ncoolant often runs\nup to the injector)",
                xy=(0.38, 0.72), xytext=(0.72, 0.70),
                fontsize=8.2, ha="left", va="center", color="#1c3344",
                arrowprops=dict(arrowstyle="->", color="#1c3344", lw=0.9))

    ax.annotate("Nozzle exit = tip of the\nengine base / rocket base", xy=(0, 0.02), xytext=(0.55, -0.14),
                fontsize=8.5, ha="left", color="#8a2b12", fontweight="bold",
                arrowprops=dict(arrowstyle="->", color="#8a2b12", lw=1.1))

    ax.text(0, 1.38, "This end is the top of the engine", ha="center", fontsize=11, color="#8a2b12", fontweight="bold")
    ax.annotate("", xy=(0, 1.12), xytext=(0, 1.34),
                arrowprops=dict(arrowstyle="->", color="#8a2b12", lw=1.4))

draw_outside(axes[0])
draw_cutaway(axes[1])
fig.suptitle("Typical liquid rocket engine  ·  public layout, not a design of yours",
             fontsize=15, color="#1c3344", y=0.98)
fig.text(0.5, 0.015,
         "Engine hangs at the bottom of the rocket, nozzle pointing down. The top inside the engine is the injector. No sizes. Not added to any run.",
         ha="center", fontsize=8.4, color="#3d4c58")
plt.tight_layout(rect=(0, 0.03, 1, 0.95))
out = "/workspace/legal/09-new-ideas/rocket-engine-/rocket-engine-inside-out.png"
fig.savefig(out, dpi=150, facecolor=fig.get_facecolor())
print(out)

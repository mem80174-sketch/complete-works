#!/usr/bin/env python3
"""Figures for the flipped-hex airflow sim. Reads flipped_hex_results.json."""
import json, math, os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, FancyArrowPatch, Circle, Arc
from matplotlib.lines import Line2D

HERE = os.path.dirname(os.path.abspath(__file__))
R = json.load(open(os.path.join(HERE, "flipped_hex_results.json")))
S3 = math.sqrt(3)
INK, MID, GRID = "#1b2230", "#5a6478", "#d5dae2"
COL = {"cupola": "#4c6a92", "cone": "#8a94a6", "inverted": "#b0471e", "bipyramid": "#c9a227"}
refs = R["references"]; win = R["selected"]; j76 = R["design_76mm_best"]
designs = refs + [win]
names = ["Current\nHex Cupola", "Pure converging\ncircular frustum", "Pure inverted\ntruncated hex", "project bipyramid\n(selected in sweep)"]
cols = [COL[d["kind"]] for d in designs]
x = np.arange(4); w = 0.36

def lab(ax, txt):
    ax.set_title(txt, fontsize=9.5, color=INK, loc="left", fontweight="bold")
    ax.grid(axis="y", color=GRID, lw=0.6); ax.set_axisbelow(True)
    for s in ("top", "right"): ax.spines[s].set_visible(False)
    ax.tick_params(labelsize=7.5, colors=INK)

fig = plt.figure(figsize=(16, 10.2), dpi=150, facecolor="white")
gs = fig.add_gridspec(2, 6, hspace=0.42, wspace=0.95, left=0.05, right=0.975, top=0.89, bottom=0.09)
fig.suptitle("Flipped-hex bipyramid frustum vs 150 mm Hex Cupola: airflow, thermal, volume and tip-over (modeled screening)",
             fontsize=13, color=INK, fontweight="bold", x=0.05, ha="left")
fig.text(0.05, 0.925, "Matched acoustics 30.0 dBA combined fan estimate; loads 220 W and 300 W. Flat hex base fixed at 318.697 mm flat-to-flat. Selected = lowest modeled junction rise inside the sweep (waist 50-100 mm, flare 4-22 deg).",
         fontsize=8.5, color=MID)

ax = fig.add_subplot(gs[0, 0:2])
ax.bar(x, [d["dP_total_Pa"] for d in designs], color=cols, width=0.62)
for i, d in enumerate(designs):
    ax.text(i, d["dP_total_Pa"] + 0.15, "%.2f" % d["dP_total_Pa"], ha="center", fontsize=8, color=INK)
    ax.text(i, d["dP_total_Pa"] * 0.5, "shell %.3f\nfin %.2f\nchin %.2f" % (d["dP_shell_Pa"], d["dP_fin_Pa"], d["dP_chin_Pa"]), ha="center", va="center", fontsize=6.8, color="white")
ax.set_xticks(x, names); ax.set_ylabel("system pressure drop (Pa) [MODELED]", fontsize=8); ax.set_ylim(0, 15)
lab(ax, "A. Pressure drop at 30 dBA")

ax = fig.add_subplot(gs[0, 2:4])
ax.bar(x, [d["CFM"] for d in designs], color=cols, width=0.62)
for i, d in enumerate(designs):
    ax.text(i, d["CFM"] + 0.4, "%.2f" % d["CFM"], ha="center", fontsize=8, color=INK)
    ax.text(i, 2.0, "fan speed %.3f\ntop branch %+.1f CFM" % (d["fan_speed"], d["Q_top_m3s"] * 2118.88), ha="center", fontsize=6.8, color="white")
ax.set_xticks(x, names); ax.set_ylabel("net operating airflow (CFM) [MODELED]", fontsize=8); ax.set_ylim(0, 50)
lab(ax, "B. Net airflow at 30 dBA")

ax = fig.add_subplot(gs[0, 4:6])
v2 = [d["thermal_220W"]["dT_junction"] for d in designs]; v3 = [d["thermal_300W"]["dT_junction"] for d in designs]
ax.bar(x - w / 2, v2, w, color=cols, alpha=0.55, label="220 W")
ax.bar(x + w / 2, v3, w, color=cols, label="300 W")
for i in range(4):
    ax.text(i - w / 2, v2[i] + 0.8, "%.2f" % v2[i], ha="center", fontsize=7.5, color=INK)
    ax.text(i + w / 2, v3[i] + 0.8, "%.2f" % v3[i], ha="center", fontsize=7.5, color=INK)
    ax.text(i + w / 2, 3, "E %.3f" % designs[i]["thermal_300W"]["E_total"], ha="center", fontsize=6.8, color="white", rotation=90)
ax.axhline(v3[0], color=COL["cupola"], ls=":", lw=1)
ax.set_xticks(x, names); ax.set_ylabel("junction-to-ambient rise (C) [MODELED]", fontsize=8); ax.set_ylim(0, 90)
ax.legend(fontsize=7.5, frameon=False, loc="upper left", ncol=2)
lab(ax, "C. Thermal rise at 30 dBA (lower is better); E = Nu gain")

ax = fig.add_subplot(gs[1, 0:2])
ax.bar(x - w / 2, [d["usable_L"] for d in designs], w, color=cols, label="usable internal")
ax.bar(x + w / 2, [d["volume_env_L"] for d in designs], w, color=cols, alpha=0.45, label="outer envelope")
for i, d in enumerate(designs):
    ax.text(i - w / 2, d["usable_L"] + 0.15, "%.3f" % d["usable_L"], ha="center", fontsize=7.5)
    ax.text(i + w / 2, d["volume_env_L"] + 0.15, "%.3f" % d["volume_env_L"], ha="center", fontsize=7.5)
ax.set_xticks(x, names); ax.set_ylabel("volume (L) [DERIVED]", fontsize=8); ax.set_ylim(0, 14)
ax.legend(fontsize=7.5, frameon=False, loc="upper left", ncol=2)
lab(ax, "D. Internal usable and envelope volume")

ax = fig.add_subplot(gs[1, 2:4])
ax.bar(x - w / 2, [d["tip_uniform_deg"] for d in designs], w, color=cols, alpha=0.55, label="uniform solid CG")
ax.bar(x + w / 2, [d["tip_mass_deg"] for d in designs], w, color=cols, label="mass-weighted CG")
for i, d in enumerate(designs):
    ax.text(i - w / 2, d["tip_uniform_deg"] + 0.8, "%.2f" % d["tip_uniform_deg"], ha="center", fontsize=7.5)
    ax.text(i + w / 2, d["tip_mass_deg"] + 0.8, "%.2f" % d["tip_mass_deg"], ha="center", fontsize=7.5)
ax.set_xticks(x, names); ax.set_ylabel("static tip-over angle (deg) [DERIVED]", fontsize=8); ax.set_ylim(0, 108)
ax.legend(fontsize=7.5, frameon=False, loc="upper center", ncol=2)
lab(ax, "E. Tip-over angle (higher is better)")

ax = fig.add_subplot(gs[1, 4:6])
hws = np.array(R["sweep_grid"]["waist_h_mm"]); als = np.array(R["sweep_grid"]["flare_deg"])
Z = np.full((len(hws), len(als)), np.nan)
for s in R["sweep"]:
    Z[np.argmin(abs(hws - s["waist_h_mm"])), np.argmin(abs(als - s["flare_deg"]))] = s["thermal_300W"]["dT_junction"]
pc = ax.pcolormesh(als, hws, Z, cmap="viridis_r", shading="nearest")
cs = ax.contour(als, hws, Z, levels=[58, 60, 62, 64, 66, 68, 70, 72], colors="white", linewidths=0.6, alpha=0.8)
ax.clabel(cs, fmt="%.0f", fontsize=6.5)
cb = fig.colorbar(pc, ax=ax, pad=0.02); cb.set_label("junction rise at 300 W, 30 dBA (C)", fontsize=7.5); cb.ax.tick_params(labelsize=7)
ax.plot(win["flare_deg"], win["waist_h_mm"], marker="*", ms=16, color="#d62728", mec="white", label="selected in sweep: %.1f mm, %.1f deg" % (win["waist_h_mm"], win["flare_deg"]))
ax.plot(j76["flare_deg"], 76.2, marker="o", ms=8, mfc="none", mec="white", mew=1.6, label="project ~3 in (76.2 mm), %.2f C" % j76["thermal_300W"]["dT_junction"])
ax.axhline(85.34, color="white", ls=":", lw=0.9)
ax.text(21.8, 86.2, "fin ring top 85.34 mm", fontsize=6.6, color="white", ha="right")
ax.text(12.5, 52.5, "8-9 deg band: diffuser\nseparation onset near 8 deg", fontsize=6.6, color=INK)
ax.set_xlabel("outward flare angle from vertical (deg)", fontsize=8); ax.set_ylabel("waist height (mm)", fontsize=8)
ax.legend(fontsize=6.8, loc="center right", framealpha=0.9)
ax.set_title("F. project bipyramid sweep: waist height vs outward flare", fontsize=9.5, color=INK, loc="left", fontweight="bold")
ax.tick_params(labelsize=7.5)
fig.text(0.05, 0.03, "Shell-shape loss is small next to the chin intake, so net airflow at matched noise barely changes with shape. The thermal ranking follows the modeled swirl gain, which needs the inward crown to overlap the fin ring (fin top 85.34 mm).\nModeled top-branch flow is slightly negative (top 140 mm fan near stall, three rear 92 mm fans dominate exhaust) for every shape. Screening model only, not a prototype measurement.",
         fontsize=7.3, color=MID)
p1 = os.path.join(HERE, "flipped_hex_comparison_chart.png")
fig.savefig(p1, dpi=150, facecolor="white"); plt.close(fig)

# ---------------- profile ----------------
def draw_profile(bp_pts, hw, flare, inward, g, fname, subtitle):
    H = 150.0
    a_b, a_w, a_t = bp_pts[0][1], bp_pts[1][1], bp_pts[2][1]
    cup_b, cup_t = a_b, a_t
    fig = plt.figure(figsize=(16, 9.2), dpi=150, facecolor="white")
    gs = fig.add_gridspec(1, 2, width_ratios=[1.45, 1.0], left=0.03, right=0.98, top=0.88, bottom=0.05, wspace=0.05)
    fig.suptitle("project bipyramid frustum: flat hex base, outward flare to waist, inward faceted crown", fontsize=13, color=INK, fontweight="bold", x=0.03, ha="left")
    fig.text(0.03, 0.915, subtitle, fontsize=9, color=MID)
    ax = fig.add_subplot(gs[0, 0]); ax.set_aspect("equal"); ax.axis("off")
    GOLD = "#c9a227"
    outer = [(-a_b, 0), (a_b, 0), (a_w, hw), (a_t, H), (-a_t, H), (-a_w, hw)]
    ax.add_patch(Polygon(outer, closed=True, fc="#fbf6e3", ec=GOLD, lw=2.2, zorder=1))
    def ai(z):
        if z <= hw: return a_b + (a_w - a_b) * z / hw - 5
        return a_w + (a_t - a_w) * (z - hw) / (H - hw) - 5
    inner = [(-ai(20), 20), (ai(20), 20), (a_w - 5, hw), (ai(H - 3), H - 3), (-ai(H - 3), H - 3), (-(a_w - 5), hw)]
    ax.add_patch(Polygon(inner, closed=True, fc="white", ec="#b9a45a", lw=0.9, ls="--", zorder=2))
    for sgn in (-1, 1):
        ax.plot([sgn * cup_b, sgn * cup_t], [0, H], color=COL["cupola"], lw=1.3, ls=":", zorder=2)
    ax.plot([-cup_t, cup_t], [H, H], color=COL["cupola"], lw=1.0, ls=":", zorder=2)
    ax.text(-a_w - 30, 4, "dotted blue: current\nHex Cupola outline", color=COL["cupola"], fontsize=7.2, ha="center", va="top")
    # slab and feet
    ax.add_patch(Polygon([(-a_b, 0), (a_b, 0), (a_b, 20), (-a_b, 20)], closed=True, fc="#d9dde5", ec=MID, lw=0.8, zorder=3))
    ax.text(0, 10, "base slab 20 mm + mainboard + PSU (fixed foundation)", ha="center", va="center", fontsize=7.3, color=INK, zorder=4)
    for xx in (-a_b + 18, a_b - 18):
        ax.add_patch(Polygon([(xx - 8, -6), (xx + 8, -6), (xx + 8, 0), (xx - 8, 0)], closed=True, fc=MID, zorder=3))
    # fin ring
    ax.add_patch(Polygon([(-75, 25.6), (75, 25.6), (75, 85.34), (-75, 85.34)], closed=True, fc="#f1d3c4", ec="#b0471e", lw=1.0, zorder=3))
    for xx in np.linspace(-72, 72, 25):
        if abs(xx) > 45: ax.plot([xx, xx], [27, 84], color="#b0471e", lw=0.5, alpha=0.7, zorder=3)
    ax.text(0, 70, "fin ring z 25.6-85.34", ha="center", va="center", fontsize=7.3, color="#7a2f12", zorder=4)
    ax.add_patch(Polygon([(-75, 21.6), (75, 21.6), (75, 25.6), (-75, 25.6)], closed=True, fc="#c77d3a", ec="#7a4a1a", lw=0.6, zorder=3))
    # top fan shifted 5 mm rear (+x)
    fy = 5.0
    ax.add_patch(Polygon([(fy - 72, 110), (fy + 72, 110), (fy + 72, 135), (fy - 72, 135)], closed=True, fc="#d6e2f2", ec="#1f5fbf", lw=1.0, zorder=3))
    ax.text(fy, 122.5, "top 140 mm fan\n(shifted 5 mm rear)", ha="center", va="center", fontsize=7.0, color="#1f5fbf", zorder=4)
    ax.plot([fy - 72, fy + 72], [147, 147], color="#1f5fbf", lw=2.0, zorder=3)
    ax.text(a_t + 6, 150, "top louver", ha="left", va="center", fontsize=7, color="#1f5fbf")
    # chin intake on left (front) wall
    zc_lo, zc_hi = 20, 64
    def ao(z):
        if z <= hw: return a_b + (a_w - a_b) * z / hw
        return a_w + (a_t - a_w) * (z - hw) / (H - hw)
    ax.plot([-ao(zc_lo), -ao(zc_hi)], [zc_lo, zc_hi], color="#2e7d32", lw=4.5, zorder=4, solid_capstyle="butt")
    # front fan
    ax.add_patch(Polygon([(-118, 20), (-93, 20), (-93, 116), (-118, 116)], closed=True, fc="#e3f0e4", ec="#2e7d32", lw=0.9, zorder=3))
    ax.text(-105.5, 100, "front 92 mm\nintake fan", ha="center", va="center", fontsize=6.4, color="#2e7d32", zorder=4)
    # cartridge pocket
    wl = ai(126)
    ax.add_patch(Polygon([(-wl, 118), (-wl + 45, 118), (-wl + 45, 126), (-wl, 126)], closed=True, fc="#e8e0f4", ec="#6a3fb5", lw=0.9, zorder=3))
    ax.text(-wl + 22.5, 130.5, "cartridge\npocket", ha="center", va="bottom", fontsize=6.4, color="#6a3fb5", zorder=4)
    # rear fan pod
    ax.add_patch(Polygon([(100, 24), (125, 24), (125, 116), (100, 116)], closed=True, fc="#fbe6e0", ec="#b0471e", lw=0.9, zorder=3))
    ax.text(112.5, 100, "rear 92 mm\nfan pod\n(1 of 3)", ha="center", va="center", fontsize=6.3, color="#b0471e", zorder=4)
    def arrow(p, q, c="#1f77b4", lw=1.4):
        ax.add_patch(FancyArrowPatch(p, q, arrowstyle="-|>", mutation_scale=11, color=c, lw=lw, zorder=5))
    arrow((-ao(42) - 22, 42), (-ao(42) - 2, 42), "#2e7d32")
    arrow((-92, 48), (-77, 52), "#2e7d32")
    for yy in (-60, 60):
        arrow((yy, 86), (yy * 0.85 + fy * 0.4, 108), "#1f77b4")
    arrow((78, 60), (99, 66), "#b0471e")
    arrow((126, 70), (146, 70), "#b0471e")
    arrow((fy, 136), (fy, 146), "#1f77b4")
    for sgn in (-1, 1):
        arrow((sgn * (ai(24) - 8), 24), (sgn * (a_w - 5 - 8), hw - 2), "#1f77b4", 1.2)
        arrow((sgn * (a_w - 5 - 8), hw + 3), (sgn * (ai(H - 22) - 6), H - 22), "#1f77b4", 1.2)
    # vortex spirals near facet edges
    def spiral(cx, cz, sc=1.0):
        t = np.linspace(0, 3.2 * math.pi, 80); rr = np.linspace(5.5 * sc, 1.0, 80)
        ax.plot(cx + rr * np.cos(t), cz + rr * np.sin(t), color="#7b2cbf", lw=0.9, zorder=5)
    for sgn in (-1, 1):
        spiral(sgn * (ai(hw * 0.62) - 11), hw * 0.62)
        spiral(sgn * (a_w - 5 - 12), hw)
        spiral(sgn * (ai(hw + 0.55 * (H - hw)) - 12), hw + 0.55 * (H - hw))
    # waist line
    ax.plot([-a_w, a_w], [hw, hw], color=GOLD, lw=0.8, ls="-.", zorder=2)
    # CG triangle
    zcg = g["zcg_mass_mm"]; zcu = g["zcg_uniform_mm"]
    ax.plot([-a_b, 0, a_b, -a_b], [0, zcg, 0, 0], color="#d62728", lw=1.0, ls="--", zorder=6)
    ax.plot(0, zcg, marker="o", ms=7, color="#d62728", zorder=7)
    ax.plot(0, zcu, marker="o", ms=6, mfc="white", mec="#d62728", mew=1.4, zorder=7)
    ax.text(-a_w - 30, -36, "CG filled: mass-weighted z %.1f mm, tip %.2f deg\nCG open: uniform solid z %.1f mm, tip %.2f deg" % (zcg, g["tip_mass_deg"], zcu, g["tip_uniform_deg"]),
            fontsize=6.8, color="#d62728", ha="center", va="top", zorder=7)
    ax.plot([0, 0], [-6, H + 8], color=MID, lw=0.5, ls=":", zorder=2)
    # dimensions
    xr = a_w + 58
    ax.annotate("", (xr, 0), (xr, H), arrowprops=dict(arrowstyle="<->", color=INK, lw=0.8))
    ax.text(xr + 3, H / 2 - 20, "height 150.0 mm", fontsize=7.5, rotation=90, va="center")
    xw = xr - 20
    ax.annotate("", (xw, 0), (xw, hw), arrowprops=dict(arrowstyle="<->", color=INK, lw=0.8))
    ax.text(xw, -12, "waist height\n%.1f mm\n(%.3f in)" % (hw, hw / 25.4), fontsize=7.2, va="top", ha="center")
    for zz, aa in ((0, a_b), (hw, a_w), (H, a_t)):
        ax.plot([aa, xr + 3], [zz, zz], color=INK, lw=0.45)
    ax.annotate("", (-a_b, -17), (a_b, -17), arrowprops=dict(arrowstyle="<->", color=INK, lw=0.8))
    ax.text(0, -26, "base flat-to-flat 318.697 mm (fixed)", fontsize=7.5, ha="center")
    ax.annotate("", (-a_w, hw), (a_w, hw), arrowprops=dict(arrowstyle="<->", color="#8a6d10", lw=0.8))
    ax.text(0, hw + 2.5, "waist flat-to-flat %.2f mm" % (2 * a_w), fontsize=7.3, ha="center", color="#8a6d10",
            bbox=dict(fc="white", ec="none", pad=0.5), zorder=6)
    ax.annotate("", (-a_t, H + 11), (a_t, H + 11), arrowprops=dict(arrowstyle="<->", color=INK, lw=0.8))
    ax.text(0, H + 13.5, "top flat-to-flat 191.218 mm", fontsize=7.5, ha="center")
    # angles
    ax.plot([a_b, a_b], [0, min(hw + 25, 90)], color=MID, lw=0.6, ls=":")
    ax.add_patch(Arc((a_b, 0), 90, 90, angle=0, theta1=90 - flare, theta2=90, color="#b0471e", lw=1.1))
    ax.annotate("outward flare %.1f deg\nfrom vertical" % flare, (a_b + 45 * math.sin(math.radians(flare / 2)) + 2, 45 * math.cos(math.radians(flare / 2))),
                (xr + 22, 14), fontsize=7.4, color="#b0471e", arrowprops=dict(arrowstyle="-", color="#b0471e", lw=0.6))
    ax.plot([a_w, a_w], [hw, H], color=MID, lw=0.6, ls=":")
    ax.add_patch(Arc((a_w, hw), 60, 60, angle=0, theta1=90, theta2=90 + inward, color="#1f5fbf", lw=1.1))
    ax.text(-a_w - 30, (hw + H) / 2 + 4, "inward crown\n%.2f deg from vertical" % inward, fontsize=7.4, color="#1f5fbf", ha="center")
    ax.text(-a_w - 30, hw * 0.5 - 4, "lower flare zone\n(diffuser, up and out)", fontsize=7.4, color="#b0471e", ha="center")
    ax.annotate("chin intake\n140 x 44 mm", (-ao(42) - 1, 42), (-a_w - 30, 90), fontsize=7.0, color="#2e7d32", ha="center",
                arrowprops=dict(arrowstyle="-", color="#2e7d32", lw=0.6))
    ax.annotate("facet-edge corner vortices\n(schematic, purple spirals)", (a_w - 5 - 12, hw), (a_w + 14, H + 20), fontsize=7.0, color="#7b2cbf",
                arrowprops=dict(arrowstyle="-", color="#7b2cbf", lw=0.6))
    ax.set_xlim(-a_w - 84, xr + 30); ax.set_ylim(-58, H + 26)
    ax.set_title("A. Dimensioned cross-section: airflow, vortex zones, CG stability triangle", fontsize=10, color=INK, loc="left", fontweight="bold")

    # top view
    ax = fig.add_subplot(gs[0, 1]); ax.set_aspect("equal"); ax.axis("off")
    def hexpts(a):
        Rr = a / (S3 / 2)
        return [(Rr * math.cos(math.radians(60 * k + 30)), Rr * math.sin(math.radians(60 * k + 30))) for k in range(6)]
    for a, c, lw in ((a_w, GOLD, 2.2), (a_b, "#1b2230", 1.6), (a_t, "#1f5fbf", 1.4)):
        p = hexpts(a); p.append(p[0])
        ax.plot([q[0] for q in p], [q[1] for q in p], color=c, lw=lw)
    pb, pw, pt = hexpts(a_b), hexpts(a_w), hexpts(a_t)
    for k in range(6):
        ax.plot([pb[k][0], pw[k][0]], [pb[k][1], pw[k][1]], color="#b0471e", lw=0.8, alpha=0.8)
        ax.plot([pw[k][0], pt[k][0]], [pw[k][1], pt[k][1]], color="#1f5fbf", lw=0.8, alpha=0.8)
        cx, cy = pw[k]; t = np.linspace(0, 3 * math.pi, 60); rr = np.linspace(7, 1.2, 60)
        ax.plot(cx * 0.92 + rr * np.cos(t), cy * 0.92 + rr * np.sin(t), color="#7b2cbf", lw=0.8)
    ax.add_patch(Circle((fy, 0), 70, fc="#d6e2f2", ec="#1f5fbf", lw=1.0))
    ax.add_patch(Circle((fy, 0), 20, fc="white", ec="#1f5fbf", lw=0.8))
    ax.text(fy, 0, "140 mm\ntop fan", ha="center", va="center", fontsize=7.5, color="#1f5fbf")
    ax.add_patch(Circle((0, 0), 75, fc="none", ec="#b0471e", lw=0.9, ls="--"))
    ax.text(0, -50, "fin ring OD 150", ha="center", fontsize=7, color="#b0471e")
    Rv = a_w / (S3 / 2)
    yb = -Rv - 24
    ax.annotate("", (-a_b, yb), (a_b, yb), arrowprops=dict(arrowstyle="<->", color=INK, lw=0.8))
    for xx in (-a_b, a_b): ax.plot([xx, xx], [yb - 4, -a_b], color=INK, lw=0.4)
    ax.text(0, yb - 11, "base flat-to-flat 318.697 mm", ha="center", va="top", fontsize=7.5)
    yw = Rv + 16
    ax.annotate("", (-a_w, yw), (a_w, yw), arrowprops=dict(arrowstyle="<->", color=GOLD, lw=0.9))
    ax.text(0, yw + 4, "waist flat-to-flat %.2f mm (%.2f mm out each side)" % (2 * a_w, a_w - a_b), ha="center", fontsize=7.5, color="#8a6d10")
    handles = [Line2D([], [], color="#1b2230", lw=1.6, label="flat hex base, 318.697 mm"),
               Line2D([], [], color=GOLD, lw=2.2, label="waist, %.2f mm at z %.1f mm" % (2 * a_w, hw)),
               Line2D([], [], color="#1f5fbf", lw=1.4, label="top, 191.218 mm"),
               Line2D([], [], color="#b0471e", lw=0.8, label="facet edges, lower flare"),
               Line2D([], [], color="#7b2cbf", lw=0.8, label="corner vortex at waist vertex (schematic)")]
    ax.legend(handles=handles, fontsize=7.5, frameon=False, loc="upper center", bbox_to_anchor=(0.5, 0.10))
    ax.set_xlim(-Rv - 30, Rv + 30); ax.set_ylim(yb - 95, yw + 18)
    ax.set_title("B. Top view: flat-top hex base, flared waist, inward crown", fontsize=10, color=INK, loc="left", fontweight="bold")
    fig.savefig(fname, dpi=150, facecolor="white"); plt.close(fig)

win_bp = win["profile"]
sub = "Selected inside the requested sweep: waist %.1f mm (%.3f in), outward flare %.1f deg, inward crown %.2f deg from vertical. Modeled 300 W rise %.2f C vs current Hex Cupola %.2f C at 30 dBA." % (
    win["waist_h_mm"], win["waist_h_mm"] / 25.4, win["flare_deg"], win["inward_deg"], win["thermal_300W"]["dT_junction"], refs[0]["thermal_300W"]["dT_junction"])
draw_profile(win_bp, win["waist_h_mm"], win["flare_deg"], win["inward_deg"], win, os.path.join(HERE, "flipped_hex_winner_profile.png"), sub)
sub2 = "the ~3 inch option, shown for comparison: waist 76.2 mm (3.000 in), outward flare %.1f deg, inward crown %.2f deg from vertical. Modeled 300 W rise %.2f C vs current Hex Cupola %.2f C at 30 dBA." % (
    j76["flare_deg"], j76["inward_deg"], j76["thermal_300W"]["dT_junction"], refs[0]["thermal_300W"]["dT_junction"])
draw_profile(j76["profile"], 76.2, j76["flare_deg"], j76["inward_deg"], j76, os.path.join(HERE, "flipped_hex_design_3in_profile.png"), sub2)
print("ok")

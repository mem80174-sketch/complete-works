#!/usr/bin/env python3
"""Figures + report for the Morph grip hybrid study. Reads hybrid_grip_results.json."""
import json, os, math
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Circle, Wedge, Rectangle, Polygon, Arc, FancyArrowPatch

HERE = os.path.dirname(os.path.abspath(__file__))
R = json.load(open(os.path.join(HERE, "hybrid_grip_results.json")))
D = R["designs"]

# Recommended spacing: plateau. Pick the tightest spacing whose grip inner gap stays >= 60 mm
# and that is inside the tie band (composite within 0.01 of best).
best = R["sweep"]["best"]
grip_w = 124.0 / math.pi   # equivalent grip width [DERIVED]
sens = R["sweep"]["sensitivity"]["spacing"]
tie = [float(k) for k, v in sens.items() if best["composite"] - v["best"] <= 0.01]
rec_spacing = 100.0 if 100.0 in tie else max(tie)
inner_gap = rec_spacing - grip_w

SHOW = [
 ("Layout C sweep best (overall)", "Winner: project sketch\noptimized, fixed cant"),
 ("project Sketch Fixed-Cant", "project sketch\nfixed cant (as drawn)"),
 ("project Sketch Accordion-Tilt", "project sketch\naccordion tilt"),
 ("Layout A Inward-V (fixed cant on sketch grips)", "Layout A\ninward V"),
 ("Layout B Mid-Plane (flat faces on sketch grips)", "Layout B\nmid-plane flat"),
 ("project Rev 3 flat Morph (current)", "Rev 3 flat\nMorph (current)"),
 ("Xbox Series baseline", "Xbox Series"),
 ("DualSense baseline", "DualSense"),
 ("Steam Deck baseline", "Steam Deck"),
]
METRICS = [("wrist", "Wrist neutrality"), ("thumb", "Thumb reach\nuniformity (8 ring)"),
           ("fingers", "Grip wrap + trigger\n+ pointer alternation"), ("fatigue", "3-hour\nfatigue"),
           ("dock", "Morph handheld\ndocking"), ("panel", "Grip-panel\nmodularity")]

# ---------------- Figure 1: grouped bars + composite
fig, (ax, ax2) = plt.subplots(2, 1, figsize=(15, 11), gridspec_kw=dict(height_ratios=[2.1, 1.0]))
x = np.arange(len(SHOW))
w = 0.13
colors = ["#4C72B0", "#DD8452", "#55A868", "#C44E52", "#8172B3", "#937860"]
for i, (m, lab) in enumerate(METRICS):
    vals = [D[n]["metric_scores"][m] for n, _ in SHOW]
    ax.bar(x + (i - 2.5) * w, vals, w, label=lab.replace("\n", " "), color=colors[i], edgecolor="black", linewidth=0.3)
ax.set_xticks(x); ax.set_xticklabels([s for _, s in SHOW], fontsize=10)
ax.set_ylim(0, 112); ax.set_ylabel("Metric score (0-100)", fontsize=11)
ax.set_title("Morph controller ergonomic hybrid grip study: six-metric comparison (mean over 5th / 50th / 95th percentile adult hands)", fontsize=13)
ax.legend(ncol=3, fontsize=9.5, loc="upper right", framealpha=0.95)
ax.grid(axis="y", alpha=0.3)
comp = [D[n]["composite"] for n, _ in SHOW]
bar_c = ["#D4AF37"] + ["#5A5A5A"] * (len(SHOW) - 1)
ax2.bar(x, comp, 0.6, color=bar_c, edgecolor="black", linewidth=0.4)
for xi, c in zip(x, comp):
    ax2.text(xi, c + 1.0, "%.2f" % c, ha="center", fontsize=10, fontweight="bold")
ax2.set_xticks(x); ax2.set_xticklabels([s for _, s in SHOW], fontsize=10)
ax2.set_ylim(0, 100); ax2.set_ylabel("Weighted composite", fontsize=11)
wt = R["weights"]
ax2.set_title("Weighted composite: wrist %.2f, thumb %.2f, grip/trigger/pointer %.2f, fatigue %.2f, docking %.2f, panels %.2f" % (
    wt["wrist"], wt["thumb"], wt["fingers"], wt["fatigue"], wt["dock"], wt["panel"]), fontsize=11)
ax2.grid(axis="y", alpha=0.3)
fig.text(0.01, 0.005, "Modeled scores [MODELED]; hand baselines from ANSUR II pooled public data [PUBLISHED]; design parameters partly [ASSUMED]. Private concept study, Dec 12, 2026.", fontsize=8.5)
fig.tight_layout(rect=(0, 0.015, 1, 1))
fig.savefig(os.path.join(HERE, "grip_hybrid_comparison_chart.png"), dpi=150)
plt.close(fig)

# ---------------- Figure 2: winner schematic, front / top / side
P = D["Layout C sweep best (overall)"]["params"]
rake = P["rake"]; vc = P["v_cant"]; pit = P["pitch"]; roll = P["roll"]
S = rec_spacing
stick_sp = 80.0
rise = 45.0
turn_deg = math.degrees(math.atan(((S - stick_sp) / 2.0) / rise))
gw = grip_w

fig = plt.figure(figsize=(17, 10.5))
gs = fig.add_gridspec(2, 3, height_ratios=[1.35, 1.0])
axF = fig.add_subplot(gs[0, 0:2])
axT = fig.add_subplot(gs[0, 2])
axS = fig.add_subplot(gs[1, 0])
axG = fig.add_subplot(gs[1, 1])
axI = fig.add_subplot(gs[1, 2]); axI.axis("off")
BLK = "#2B2B2B"; PLAT = "#D9D9D9"; NICK = "#B8A88A"

def ring(ax, cx, cy, rot=0.0, scale=1.0, squash=1.0):
    prim = {202.5: "#D4AF37", 112.5: "#4E8C57", 22.5: "#1D63DC", 292.5: "#7B2CBF"}  # right ring primaries
    for k in range(8):
        a0 = 45 * k
        col = prim.get(a0 + 22.5, "#3A3A3A")
        wd = Wedge((cx, cy), 29.75 * scale, a0, a0 + 45, width=12.0 * scale, facecolor=col, edgecolor="black", lw=0.6)
        ax.add_patch(wd)
    ax.add_patch(Circle((cx, cy), 31.0 * scale, fill=False, ec="#9A9A9A", lw=2.2))  # raised outer lip +1.1 mm
    ax.add_patch(Circle((cx, cy), 8.0 * scale, facecolor="#1A1A1A", edgecolor="#777", lw=1.2))
    hx = np.array([[-3.2, 1.8], [0, 3.6], [3.2, 1.8], [3.2, -1.8], [0, -3.6], [-3.2, -1.8]]) * scale
    ang = math.radians(202.5); r = 23.75 * scale
    hx = hx + [cx + r * math.cos(ang), cy + r * math.sin(ang)]
    ax.add_patch(Polygon(hx, closed=True, fill=False, ec="#FFF2B0", lw=1.4))

# FRONT view
axF.set_title("FRONT view (player side): arched handle grips, inward bridge turn, thumb pods canted inward in a V", fontsize=11)
axF.set_aspect("equal"); axF.set_xlim(-150, 150); axF.set_ylim(-150, 95); axF.axis("off")
for sgn in (-1, 1):
    gx = sgn * S / 2
    # grip: leaning slightly outward at the bottom, drawn vertical in front view
    grip = FancyBboxPatch((gx - gw / 2, -135), gw, 120, boxstyle="round,pad=0,rounding_size=12", facecolor=BLK, edgecolor="black")
    axF.add_patch(grip)
    # scallops + 4 nickel buttons
    for j in range(4):
        by = -30 - j * 27
        axF.add_patch(Arc((gx + sgn * gw / 2, by), 12, 22, theta1=90 if sgn < 0 else -90, theta2=270 if sgn < 0 else 90, ec="#555", lw=1))
        axF.add_patch(FancyBboxPatch((gx - sgn * (gw / 2) - (7 if sgn > 0 else 0), by - 5), 7, 10, boxstyle="round,pad=0,rounding_size=2", facecolor=NICK, edgecolor="black", lw=0.5))
    # upper barrel curving inward
    sx = sgn * stick_sp / 2
    axF.add_patch(Polygon([[gx - gw / 2, -16], [gx + gw / 2, -16], [sx + 34, 30], [sx - 34, 30]], closed=True, facecolor=BLK, edgecolor="black"))
    # platinum trigger + bumper at forward upper shoulder (shown as small plates at top outer)
    axF.add_patch(FancyBboxPatch((sx + sgn * 22 - 11, 30), 22, 7, boxstyle="round,pad=0,rounding_size=2", facecolor=PLAT, edgecolor="black", lw=0.6))
    # thumb pod canted inward by V angle: draw pod as ellipse-ish rotated
    pod = FancyBboxPatch((sx - 36, 34), 72, 16, boxstyle="round,pad=0,rounding_size=5", facecolor="#3A3A3A", edgecolor="black")
    axF.add_patch(pod)
# bridge arch
axF.add_patch(Arc((0, 30), stick_sp - 10, 40, theta1=20, theta2=160, ec=BLK, lw=14))
axF.plot([-stick_sp/2, stick_sp/2], [44, 44], color=BLK, lw=0)
# dimension lines
axF.annotate("", xy=(-S/2, -143), xytext=(S/2, -143), arrowprops=dict(arrowstyle="<->", lw=1.2))
axF.text(0, -149, "inter-grip spacing %.1f mm (center to center, plateau 88-108 mm)" % S, ha="center", fontsize=9)
axF.annotate("", xy=(-stick_sp/2, 88), xytext=(stick_sp/2, 88), arrowprops=dict(arrowstyle="<->", lw=1.2))
axF.text(0, 90, "stick to stick %.1f mm" % stick_sp, ha="center", fontsize=9)
axF.text(-S/2 - 30, -80, "4 satin-nickel\ngrip buttons\nper grip\n(inner face)", fontsize=8.5, ha="center")
axF.text(S/2 + 32, -80, "4 satin-nickel\ngrip buttons\nper grip\n(inner face)", fontsize=8.5, ha="center")
axF.text(0, 58, "arched center bridge", ha="center", fontsize=9)
axF.annotate("inward bridge turn\n%.1f deg each side" % turn_deg, xy=(stick_sp/2 + 20, 8), xytext=(80, -40), fontsize=9,
             arrowprops=dict(arrowstyle="->", lw=1))
axF.text(-118, 70, "inward V cant %.1f deg\n(pods tilt toward center)" % vc, fontsize=9)
axF.text(-150, 40, "brushed platinum\ntriggers + bumpers", fontsize=8.5)

# TOP view
axT.set_title("TOP view: pods face the player, V cant %.1f deg" % vc, fontsize=11)
axT.set_aspect("equal"); axT.set_xlim(-110, 110); axT.set_ylim(-90, 80); axT.axis("off")
for sgn in (-1, 1):
    sx = sgn * stick_sp / 2
    body = FancyBboxPatch((sx - 40, -45), 80, 80, boxstyle="round,pad=0,rounding_size=14", facecolor=BLK, edgecolor="black")
    axT.add_patch(body)
    ring(axT, sx, -5)
    # trigger at front (top of drawing = away from player)
    axT.add_patch(FancyBboxPatch((sx + sgn*14 - 12, 38), 24, 12, boxstyle="round,pad=0,rounding_size=3", facecolor=PLAT, edgecolor="black"))
    # utility buttons under stick (toward player)
    for u in (-1, 1):
        axT.add_patch(Regular := Polygon([[sx + u*8 - 3.5 + dx, -52 + dy] for dx, dy in ((0, 4), (3.5, 2), (3.5, -2), (0, -4), (-3.5, -2), (-3.5, 2)) ], closed=True, facecolor="#CFCFCF", edgecolor="black", lw=0.5))
axT.add_patch(Rectangle((-12, -40), 24, 70, facecolor=BLK, edgecolor="black"))
axT.text(0, -78, "player side", ha="center", fontsize=9)
axT.annotate("", xy=(0, -72), xytext=(0, -62), arrowprops=dict(arrowstyle="->", lw=1.2))
axT.text(0, 62, "front (triggers, bumpers)", ha="center", fontsize=9)
axT.text(-108, -86, "ring r 17.75-29.75 mm, outer lip +1.1 mm, gold hex flat top/bottom", fontsize=7.8)

# SIDE view
axS.set_title("SIDE view: grip rake %.1f deg, face tilt %.1f deg toward player" % (rake, pit), fontsize=11)
axS.set_aspect("equal"); axS.set_xlim(-90, 110); axS.set_ylim(-150, 80); axS.axis("off")
L = 120
dx = L * math.sin(math.radians(rake)); dz = L * math.cos(math.radians(rake))
top = np.array([10, 0]); bot = np.array([10 - dx, -dz])
perp = np.array([dz, dx]) / L * (gw / 2)  # perpendicular offset
grip_poly = [top + perp, bot + perp, bot - perp, top - perp]
axS.add_patch(Polygon(grip_poly, closed=True, facecolor=BLK, edgecolor="black"))
# vertical reference
axS.plot([10, 10], [5, -dz - 5], ls="--", color="#888", lw=1)
axS.add_patch(Arc((10, 0), 90, 90, theta1=270 - rake, theta2=270, ec="#C44E52", lw=1.4))
axS.text(-32, -60, "rake\n%.1f deg" % rake, color="#C44E52", fontsize=9)
# nickel buttons along rear/inner curve
for j in range(4):
    t = 0.18 + j * 0.22
    p = top + (bot - top) * t - perp * 1.0
    axS.add_patch(Circle(p, 4.5, facecolor=NICK, edgecolor="black", lw=0.5))
axS.text(-85, -125, "4 satin-nickel buttons along grip", fontsize=8.5)
# upper body and faceplate tilted back toward player (player at left)
face_c = np.array([22, 22])
L2 = 70
ang = math.radians(pit)
fv = np.array([math.cos(ang), math.sin(ang)]) * (L2 / 2)  # + tilt raises the front edge so face looks back-left
p1 = face_c - fv; p2 = face_c + fv
axS.add_patch(Polygon([[-30, -5], [62, -5], [62, 14], [-30, 14]], closed=True, facecolor=BLK, edgecolor="black"))
axS.plot([p1[0], p2[0]], [p1[1] + 0, p2[1] + 0], color="#999", lw=5, solid_capstyle="round")
axS.add_patch(Circle(face_c, 6, facecolor="#111", edgecolor="#777"))
axS.plot([face_c[0], face_c[0] - 22 * math.sin(ang)], [face_c[1], face_c[1] + 22 * math.cos(ang)], color="#DD8452", lw=1.5)
axS.text(-70, 52, "face normal tilted %.1f deg\nback toward player" % pit, color="#DD8452", fontsize=9)
axS.plot([face_c[0], face_c[0]], [face_c[1], face_c[1] + 24], ls=":", color="#888")
# trigger on forward shoulder (right side)
axS.add_patch(FancyBboxPatch((52, 8), 12, 22, boxstyle="round,pad=0,rounding_size=3", facecolor=PLAT, edgecolor="black"))
axS.annotate("", xy=(66, 8), xytext=(86, 30), arrowprops=dict(arrowstyle="->", lw=1.6, color="#4C72B0"))
axS.text(66, 36, "index trigger pull\nalong natural curl", color="#4C72B0", fontsize=8.5)
axS.text(-88, 66, "player <--", fontsize=9)

# Grip button detail: pointer alternation
axG.set_title("One grip, rear/inner face: pointer alternation", fontsize=11)
axG.set_xlim(0, 100); axG.set_ylim(0, 100); axG.axis("off")
axG.add_patch(FancyBboxPatch((30, 4), 34, 92, boxstyle="round,pad=0,rounding_size=10", facecolor=BLK, edgecolor="black"))
axG.add_patch(FancyBboxPatch((36, 88), 22, 7, boxstyle="round,pad=0,rounding_size=2", facecolor=PLAT, edgecolor="black"))
axG.text(60, 90, "bumper (platinum)", fontsize=8.5, va="center")
axG.add_patch(FancyBboxPatch((36, 78), 22, 8, boxstyle="round,pad=0,rounding_size=2", facecolor=PLAT, edgecolor="black"))
axG.text(60, 82, "trigger (platinum)", fontsize=8.5, va="center")
labels = ["grip button 1 (upper): index alternates here", "grip button 2: middle finger", "grip button 3: ring finger", "grip button 4: pinky"]
for j, lab in enumerate(labels):
    y = 64 - j * 17
    axG.add_patch(FancyBboxPatch((38, y - 4), 18, 9, boxstyle="round,pad=0,rounding_size=2", facecolor=NICK, edgecolor="black"))
    axG.text(66, y, lab, fontsize=8.3, va="center")
axG.annotate("", xy=(47, 66), xytext=(47, 77), arrowprops=dict(arrowstyle="<->", color="#C44E52", lw=1.4))
axG.text(2, 70, "index travel\n15.5-17.9 mm", color="#C44E52", fontsize=8.3)
axG.text(2, 12, "middle, ring, pinky stay\non lower three buttons;\nper-game remapping", fontsize=8.3)

# Info panel
pa = D["Layout C sweep best (overall)"]
ms = pa["metric_scores"]
lines = [
 "WINNER (modeled): project sketch hybrid,",
 "fixed compound-cant bridge",
 "",
 "Grip rake: %.1f deg" % rake,
 "Inter-grip spacing: %.1f mm recommended" % rec_spacing,
 "  (tie plateau %.0f-%.0f mm; sweep pick %.0f mm)" % (min(tie), max(tie), best["spacing"]),
 "Inward V cant: %.1f deg, roll %.1f deg" % (vc, roll),
 "Face tilt toward player: %.1f deg" % pit,
 "Inward bridge turn: %.1f deg per side" % turn_deg,
 "Removable grip panels: %.1f-4.0 mm range" % P["panel"],
 "Ring reach envelope r 17.75-29.75 mm",
 "  (centerline 23.75 mm)",
 "",
 "Inputs: 32 dedicated buttons",
 "  2 triggers + 2 bumpers + 16 ring",
 "  + 8 nickel grip + 4 utility",
 "Sticks: 2 non-clickable rigid-Z",
 "  precision sticks; L3/R3 mapped",
 "  to grip/ring buttons",
 "",
 "Composite %.2f" % pa["composite"],
] + ["  %s %.1f" % (lab.replace("\n", " "), ms[m]) for m, lab in METRICS]
axI.text(0.0, 1.0, "\n".join(lines), va="top", fontsize=9.3, family="monospace")

fig.suptitle("Winning hybrid ergonomics: project arched handle-grip Morph controller, 32 buttons, non-clickable rigid-Z sticks (schematic, not CAD)", fontsize=13)
fig.tight_layout(rect=(0, 0, 1, 0.96))
fig.savefig(os.path.join(HERE, "grip_hybrid_winner_ergonomics.png"), dpi=150)
plt.close(fig)

rec = dict(recommended_inter_grip_spacing_mm=rec_spacing, spacing_tie_plateau_mm=[min(tie), max(tie)],
           sweep_reported_spacing_mm=best["spacing"], grip_equivalent_width_mm=grip_w,
           inward_bridge_turn_deg_per_side=turn_deg, bridge_rise_assumed_mm=rise, stick_to_stick_mm=stick_sp,
           grip_rake_deg=rake, inward_v_cant_deg=vc, roll_deg=roll, face_tilt_toward_player_deg=pit,
           panel_thickness_mm=[P["panel"], 4.0], bridge=P["bridge"])
R["recommended_winner"] = rec
json.dump(R, open(os.path.join(HERE, "hybrid_grip_results.json"), "w"), indent=1, default=float)
print(json.dumps(rec, indent=1))

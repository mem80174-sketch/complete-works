#!/usr/bin/env python3
"""Winner schematic (clean redraw), front / top / side + pointer alternation + spec panel."""
import json, os, math
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Circle, Wedge, Rectangle, Polygon, Arc

HERE = os.path.dirname(os.path.abspath(__file__))
R = json.load(open(os.path.join(HERE, "hybrid_grip_results.json")))
W = R["designs"]["Layout C sweep best (overall)"]
P = W["params"]; rec = R["recommended_winner"]
rake, vc, pit = P["rake"], P["v_cant"], P["pitch"]
S = rec["recommended_inter_grip_spacing_mm"]
turn = rec["inward_bridge_turn_deg_per_side"]
gw = rec["grip_equivalent_width_mm"]
BLK = "#2B2B2B"; PLAT = "#D6D6D6"; NICK = "#B8A88A"

fig = plt.figure(figsize=(18, 11))
gs = fig.add_gridspec(2, 4, width_ratios=[1.0, 1.0, 0.95, 0.8], height_ratios=[1.2, 1.0])
axF = fig.add_subplot(gs[0, 0:3])
axT = fig.add_subplot(gs[1, 0])
axS = fig.add_subplot(gs[1, 1])
axG = fig.add_subplot(gs[1, 2:4])
axI = fig.add_subplot(gs[0, 3]); axI.axis("off")

# ---------------- FRONT
axF.set_title("FRONT view (facing the player)", fontsize=12, pad=8)
axF.set_aspect("equal"); axF.set_xlim(-175, 175); axF.set_ylim(-175, 130); axF.axis("off")
for sgn in (-1, 1):
    gx = sgn * S / 2.0          # grip center at palm
    sx = sgn * 40.0             # stick / pod center
    # grip body, vertical in front view, rounded bottom
    axF.add_patch(FancyBboxPatch((gx - gw/2, -150), gw, 125, boxstyle="round,pad=0,rounding_size=14", facecolor=BLK, edgecolor="black"))
    # upper barrel curving inward to pod
    axF.add_patch(Polygon([[gx - gw/2, -30], [gx + gw/2, -30], [sx + 36, 22], [sx - 36, 22]], closed=True, facecolor=BLK, edgecolor="black"))
    # pod, canted inward by V angle (inner edge lower)
    pw, ph = 74, 20
    drop = (pw / 2) * math.tan(math.radians(vc)) * 0.6
    outer_x = sx + sgn * pw/2; inner_x = sx - sgn * pw/2
    pod = [[outer_x, 22], [outer_x, 22 + ph], [inner_x, 22 + ph - drop], [inner_x, 22 - drop]]
    axF.add_patch(Polygon(pod, closed=True, facecolor="#3C3C3C", edgecolor="black"))
    # ring seen edge-on: thin colored band on pod top
    axF.plot([outer_x - sgn*6, inner_x + sgn*6], [22 + ph - 3, 22 + ph - drop - 3 + (0)], color="#8A8A8A", lw=2)
    # stick stub
    axF.add_patch(Rectangle((sx - 7, 22 + ph - drop/2 - 2), 14, 12, facecolor="#111", edgecolor="#777"))
    # platinum bumper on top outer shoulder, trigger below on front shoulder
    axF.add_patch(FancyBboxPatch((outer_x - (24 if sgn > 0 else 0), 22 + ph + 3), 24, 8, boxstyle="round,pad=0,rounding_size=2", facecolor=PLAT, edgecolor="black", lw=0.6))
    # 4 nickel grip buttons on inner face
    for j in range(4):
        by = -42 - j * 26
        bx = gx - sgn * gw/2 - (6 if sgn > 0 else 0)
        axF.add_patch(FancyBboxPatch((bx, by - 5), 6, 11, boxstyle="round,pad=0,rounding_size=1.5", facecolor=NICK, edgecolor="black", lw=0.5))
        # scallop marks on outer side
        axF.add_patch(Arc((gx + sgn * gw/2, by), 10, 20, theta1=(90 if sgn < 0 else -90), theta2=(270 if sgn < 0 else 90), ec="#666", lw=1))
# arched bridge between pods
axF.add_patch(Arc((0, 6), 80 - 8, 56, theta1=15, theta2=165, ec=BLK, lw=16))
# dims
axF.annotate("", xy=(-S/2, -163), xytext=(S/2, -163), arrowprops=dict(arrowstyle="<->", lw=1.3))
axF.text(0, -173, "inter-grip spacing %.0f mm center to center (tie plateau %.0f-%.0f mm)" % (S, rec["spacing_tie_plateau_mm"][0], rec["spacing_tie_plateau_mm"][1]), ha="center", fontsize=9.5)
axF.annotate("", xy=(-40, 80), xytext=(40, 80), arrowprops=dict(arrowstyle="<->", lw=1.3))
axF.text(0, 84, "stick to stick 80.0 mm", ha="center", fontsize=9.5)
axF.text(0, 36, "arched\nbridge", ha="center", va="center", fontsize=8.5, color="white")
# callouts
axF.annotate("inward V cant %.0f deg\n(each pod faces inward\nand toward player)" % vc, xy=(-40 + 30, 38), xytext=(-170, 95), fontsize=9.5,
             arrowprops=dict(arrowstyle="->", lw=1))
axF.annotate("inward bridge turn\n%.1f deg per side" % turn, xy=(S/2 - 12, -5), xytext=(95, -30), fontsize=9.5,
             arrowprops=dict(arrowstyle="->", lw=1))
axF.text(-172, -70, "4 satin-nickel grip\nbuttons on inner face\nof each grip (8 total)", fontsize=9.5, va="center")
axF.annotate("", xy=(-S/2 + gw/2 - 4, -68), xytext=(-118, -70), arrowprops=dict(arrowstyle="->", lw=1))
axF.text(100, 62, "brushed platinum\nbumpers + triggers on\nforward upper shoulder", fontsize=9.5)
axF.annotate("", xy=(40 + 37 + 12, 48), xytext=(104, 62), arrowprops=dict(arrowstyle="->", lw=1))
axF.text(100, -110, "forward-angled\ncontoured handle grips\nwith finger scallops", fontsize=9.5)

# ---------------- TOP
axT.set_title("TOP view (player at bottom)", fontsize=12)
axT.set_aspect("equal"); axT.set_xlim(-100, 100); axT.set_ylim(-100, 85); axT.axis("off")
primR = {202.5: "#D4AF37", 112.5: "#4E8C57", 22.5: "#1D63DC", 292.5: "#7B2CBF"}
primL = {337.5: "#D4AF37", 67.5: "#4E8C57", 157.5: "#1D63DC", 247.5: "#7B2CBF"}
for sgn in (-1, 1):
    sx = sgn * 40
    axT.add_patch(FancyBboxPatch((sx - 38, -50), 76, 95, boxstyle="round,pad=0,rounding_size=12", facecolor=BLK, edgecolor="black"))
    prim = primR if sgn > 0 else primL
    for k in range(8):
        a0 = 45 * k
        axT.add_patch(Wedge((sx, -2), 29.75, a0, a0 + 45, width=12.0, facecolor=prim.get(a0 + 22.5, "#3A3A3A"), edgecolor="black", lw=0.6))
    axT.add_patch(Circle((sx, -2), 31.2, fill=False, ec="#A0A0A0", lw=2.4))
    axT.add_patch(Circle((sx, -2), 8, facecolor="#111", edgecolor="#777", lw=1.2))
    # flat-top hex on button 1
    c = 202.5 if sgn > 0 else 337.5
    r = 23.75
    hx = np.array([[-3.4, 1.9], [0, 3.8], [3.4, 1.9], [3.4, -1.9], [0, -3.8], [-3.4, -1.9]])
    hx = hx + [sx + r * math.cos(math.radians(c)), -2 + r * math.sin(math.radians(c))]
    axT.add_patch(Polygon(hx, closed=True, fill=False, ec="#FFF2B0", lw=1.5))
    # platinum trigger at front
    axT.add_patch(FancyBboxPatch((sx - 13, 48), 26, 11, boxstyle="round,pad=0,rounding_size=3", facecolor=PLAT, edgecolor="black"))
    # 2 utility hex buttons under stick (player side)
    for u in (-1, 1):
        cx, cy = sx + u * 8.5, -62
        axT.add_patch(Polygon([(cx + 4*math.cos(math.radians(60*q)), cy + 4*math.sin(math.radians(60*q))) for q in range(6)], closed=True, facecolor="#D0D0D0", edgecolor="black", lw=0.5))
axT.add_patch(Rectangle((-6, -45), 12, 90, facecolor=BLK, edgecolor="black"))


axT.text(0, 72, "front: platinum triggers + bumpers", ha="center", fontsize=9)
axT.text(0, -97, "ring r 17.75-29.75 mm, lip +1.1 mm" + chr(10) + "gold hex flat at 12 and 6, 2 + 2 utility", fontsize=8.5, ha="center")

# ---------------- SIDE
axS.set_title("SIDE view (player on the left)", fontsize=12)
axS.set_aspect("equal"); axS.set_xlim(-120, 130); axS.set_ylim(-165, 95); axS.axis("off")
L = 125
dx = L * math.sin(math.radians(rake)); dz = L * math.cos(math.radians(rake))
top = np.array([20.0, -10.0]); bot = top + np.array([-dx, -dz])
axis = (bot - top) / L
perp = np.array([-axis[1], axis[0]]) * (gw / 2)
axS.add_patch(Polygon([top + perp, bot + perp, bot - perp, top - perp], closed=True, facecolor=BLK, edgecolor="black"))
axS.plot([top[0], top[0]], [top[1] + 8, bot[1] - 5], ls="--", color="#888", lw=1)
axS.add_patch(Arc(tuple(top), 110, 110, theta1=270 - rake, theta2=270, ec="#C44E52", lw=1.5))
axS.text(top[0] - 34, top[1] - 78, "grip rake\n%.0f deg" % rake, color="#C44E52", fontsize=9.5)
# nickel buttons on the rear face (player side = left = -perp side if perp points right)
side_sign = -1 if perp[0] > 0 else 1
for j in range(4):
    t = 0.22 + j * 0.2
    p = top + (bot - top) * t + side_sign * perp * 1.02
    axS.add_patch(Circle(tuple(p), 4.8, facecolor=NICK, edgecolor="black", lw=0.5))
axS.text(-118, -150, "satin-nickel buttons on grip", fontsize=9)
# upper body
axS.add_patch(Polygon([[-48, -12], [72, -12], [72, 8], [-48, 8]], closed=True, facecolor=BLK, edgecolor="black"))
axS.add_patch(Polygon([[top[0] - 22, -10], [top[0] + 22, -10], [52, -12], [-20, -12]], closed=True, facecolor=BLK, edgecolor="black"))
# faceplate tilted back toward player: left edge lower? Face looking toward player (left) means normal tilts left: left edge down, right edge up
ang = math.radians(pit)
fc = np.array([8.0, 14.0]); half = 48
fv = np.array([math.cos(ang), -math.sin(ang)]) * half   # left end lower
p_left = fc - fv; p_right = fc + fv
axS.plot([p_left[0], p_right[0]], [p_left[1], p_right[1]], color="#A0A0A0", lw=6, solid_capstyle="round")
axS.add_patch(Circle(tuple(fc + [0, 5]), 6.5, facecolor="#111", edgecolor="#777"))
nrm = np.array([-math.sin(ang), math.cos(ang)])
axS.plot([fc[0], fc[0] + 30 * nrm[0]], [fc[1] + 4, fc[1] + 4 + 30 * nrm[1]], color="#DD8452", lw=1.8)
axS.plot([fc[0], fc[0]], [fc[1] + 4, fc[1] + 36], ls=":", color="#888")
axS.text(-118, 78, "thumb face tilted %.0f deg\nback toward player" % pit, color="#DD8452", fontsize=9.5)
# trigger on forward (right) shoulder
axS.add_patch(FancyBboxPatch((66, -4), 12, 26, boxstyle="round,pad=0,rounding_size=3", facecolor=PLAT, edgecolor="black"))
axS.annotate("", xy=(84, 0), xytext=(108, 24), arrowprops=dict(arrowstyle="->", lw=1.8, color="#4C72B0"))
axS.text(62, 40, "index trigger pull along\nnatural finger curl", color="#4C72B0", fontsize=9.5)
axS.annotate("", xy=(84, 2), xytext=(80, 38), arrowprops=dict(arrowstyle="-", lw=0.8, color="#4C72B0"))

# ---------------- pointer alternation
axG.set_title("One grip, inner face: pointer alternation", fontsize=12)
axG.set_xlim(0, 120); axG.set_ylim(-8, 100); axG.axis("off")
axG.add_patch(FancyBboxPatch((10, 3), 30, 94, boxstyle="round,pad=0,rounding_size=9", facecolor=BLK, edgecolor="black"))
axG.add_patch(FancyBboxPatch((15, 88), 20, 6, boxstyle="round,pad=0,rounding_size=2", facecolor=PLAT, edgecolor="black"))
axG.text(44, 91, "bumper (brushed platinum)", fontsize=9, va="center")
axG.add_patch(FancyBboxPatch((15, 79), 20, 7, boxstyle="round,pad=0,rounding_size=2", facecolor=PLAT, edgecolor="black"))
axG.text(44, 82.5, "trigger (brushed platinum)", fontsize=9, va="center")
labs = ["grip button 1 (upper): INDEX alternates here", "grip button 2: MIDDLE finger stays", "grip button 3: RING finger stays", "grip button 4: PINKY stays"]
for j, lab in enumerate(labs):
    y = 66 - j * 16
    axG.add_patch(FancyBboxPatch((16, y - 4), 18, 8, boxstyle="round,pad=0,rounding_size=2", facecolor=NICK, edgecolor="black"))
    axG.text(44, y, lab, fontsize=9, va="center")
axG.annotate("", xy=(13, 66), xytext=(13, 80), arrowprops=dict(arrowstyle="<->", color="#C44E52", lw=1.5))
axG.text(10, 12, "", fontsize=8)
axG.text(2, 0, "Index travel trigger to upper grip button: 15.5 mm (5th), 16.7 mm (50th), 17.9 mm (95th hand).\nL3/R3 from the non-clickable sticks can map to grip or ring buttons per game.", fontsize=8.3, va="center")
axG.text(0, 60, "index\nshifts", color="#C44E52", fontsize=8)

# ---------------- spec panel
ms = W["metric_scores"]
lines = [
 "WINNER (modeled)",
 "project sketch hybrid,",
 "fixed compound-cant bridge",
 "",
 "Grip rake              %.1f deg" % rake,
 "Inter-grip spacing     %.1f mm" % S,
 "Inward V cant          %.1f deg" % vc,
 "Pod roll               %.1f deg" % P["roll"],
 "Face tilt to player    %.1f deg" % pit,
 "Inward bridge turn     %.1f deg/side" % turn,
 "Grip panels            3.0-4.0 mm",
 "Ring envelope          r 17.75-29.75 mm",
 "",
 "INPUTS: 32 dedicated buttons",
 " 2 platinum triggers",
 " 2 platinum bumpers",
 " 16 mirrored ring buttons",
 " 8 satin-nickel grip buttons",
 " 4 under-stick utility buttons",
 "2 non-clickable rigid-Z sticks",
 " L3/R3 mapped to grip/ring",
 "",
 "Composite %.2f" % W["composite"],
 " Wrist neutrality        %.1f" % ms["wrist"],
 " Thumb reach uniformity  %.1f" % ms["thumb"],
 " Grip + trigger + pointer %.1f" % ms["fingers"],
 " 3-hour fatigue          %.1f" % ms["fatigue"],
 " Morph docking           %.1f" % ms["dock"],
 " Panel modularity        %.1f" % ms["panel"],
]
axI.text(0.0, 1.0, "\n".join(lines), va="top", fontsize=9.6, family="monospace")
fig.suptitle("Winning hybrid ergonomics: project arched handle-grip Morph controller, 32 buttons, non-clickable rigid-Z sticks (schematic, not CAD)", fontsize=13.5)
fig.tight_layout(rect=(0, 0, 1, 0.96))
fig.savefig(os.path.join(HERE, "grip_hybrid_winner_ergonomics.png"), dpi=150)
print("ok")

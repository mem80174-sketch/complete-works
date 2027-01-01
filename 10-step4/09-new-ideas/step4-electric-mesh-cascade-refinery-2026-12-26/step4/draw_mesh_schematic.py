#!/usr/bin/env python3
"""CAD-style schematic for the project All-Electric Charged-Mesh Vacuum Cascade Pipe Refinery."""
import os, json
os.umask(0o077)
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.rcParams["text.parse_math"] = False
from matplotlib.patches import Rectangle, Polygon, FancyArrowPatch, Circle

RUN = "/workspace/legal/09-new-ideas/step4-electric-mesh-cascade-refinery-2026-12-26"
SIM = json.load(open(os.path.join(RUN, "step4", "SIM-RESULTS.json")))["sims"]
m = SIM["sim_E1"]["cases"]["middle"]
a = SIM["sim_E3"]["cases"]["middle"]

fig, ax = plt.subplots(figsize=(20, 11.5), dpi=170)
fig.patch.set_facecolor("#0b1220"); ax.set_facecolor("#0b1220")
ax.set_xlim(0, 120); ax.set_ylim(0, 72); ax.axis("off")
for gx in range(0, 121, 5): ax.axvline(gx, color="#162238", lw=0.5, zorder=0)
for gy in range(0, 73, 5): ax.axhline(gy, color="#162238", lw=0.5, zorder=0)

def box(x, y, w, h, fc, ec, lw=1.4, z=2):
    ax.add_patch(Rectangle((x, y), w, h, facecolor=fc, edgecolor=ec, lw=lw, zorder=z))

def txt(x, y, s, c="#e2e8f0", fs=8.5, ha="center", va="center", b=False, z=5):
    ax.text(x, y, s, color=c, fontsize=fs, ha=ha, va=va, fontweight="bold" if b else "normal", zorder=z)

def arrow(x1, y1, x2, y2, c="#f8fafc", lw=1.8):
    ax.add_patch(FancyArrowPatch((x1, y1), (x2, y2), arrowstyle="-|>", mutation_scale=14, color=c, lw=lw, zorder=4))

# header
box(1.5, 66.0, 117, 5.0, "#10203a", "#38bdf8", 1.6)
txt(60, 69.2, "ALL-ELECTRIC CHARGED-MESH VACUUM CASCADE PIPE REFINERY", "#f8fafc", 16, b=True)
txt(60, 67.2, "  |  Dec 26, 2026 (-)  |  Standalone system in the same provisional file ($65 micro entity)  |  Private, not filed", "#bae6fd", 9)

# ground
ax.add_patch(Polygon([(1.5, 41.0), (118.5, 41.0), (118.5, 31.0), (1.5, 31.0)], closed=True, facecolor="#1c1917", edgecolor="#78716c", lw=1.0, zorder=1))
txt(3.0, 32.3, "GROUND LEVEL", "#d6d3d1", 8, ha="left", b=True)
txt(117, 32.3, "BURIED / EARTH-BERMED OPTION: thermal regulation + containment", "#d6d3d1", 8, ha="right")

# front end
box(2.5, 52.0, 13, 6.5, "#1e3a5f", "#60a5fa")
txt(9.0, 56.3, "CRUDE LINE", "#f8fafc", 10, b=True)
txt(9.0, 54.0, "150,000 bbl/day", "#dbeafe", 8.5)
box(19.0, 50.5, 17, 9.5, "#134e4a", "#2dd4bf")
txt(27.5, 57.8, "BRINE / ELECTRIC", "#f0fdfa", 9.5, b=True)
txt(27.5, 56.0, "PRE-STRIPPER", "#f0fdfa", 9.5, b=True)
txt(27.5, 53.8, "salt, sediment, brine out", "#ccfbf1", 8)
txt(27.5, 52.2, "plant feed mats gained", "#ccfbf1", 8)
arrow(15.5, 55.2, 19.0, 55.2, "#60a5fa")

# trunk pipe: starts high left, goes down right (buried)
top_left_y = 50.0
# pipe polygon
pipe = Polygon([(40.0, 53.5), (101.0, 40.5), (101.0, 35.0), (40.0, 48.0)], closed=True, facecolor="#1f2937", edgecolor="#f59e0b", lw=2.0, zorder=2)
ax.add_patch(pipe)
ax.add_patch(Polygon([(38.6, 55.6), (102.4, 42.2), (102.4, 33.4), (38.6, 46.6)], closed=True, facecolor="none", edgecolor="#a8a29e", lw=1.2, ls="--", zorder=2))
arrow(36.0, 55.2, 40.6, 52.6, "#2dd4bf")
txt(72, 63.6, "ANGLED DOWNHILL VACUUM TRUNK PIPE (elevated start or buried)", "#fde68a", 10, b=True)
txt(72, 62.0, "Vacuum lowers flash temperatures, so less heat and less charge for separation", "#fde68a", 8.5)

# meshes along pipe
mesh_x = [45.0, 57.0, 69.0, 81.0, 93.0]
labels = [("MESH 1", "Naphtha", "coolest"), ("MESH 2", "Kerosene / jet", ""), ("MESH 3", "Diesel", ""), ("MESH 4", "Heavy VGO", ""), ("MESH 5", "Cake collector", "bottom")]
grades = ["coarsest", "coarse", "medium", "fine", "finest"]
def pipe_top(x):
    return 53.5 + (40.5 - 53.5) * (x - 40.0) / (101.0 - 40.0)
def pipe_bot(x):
    return 48.0 + (35.0 - 48.0) * (x - 40.0) / (101.0 - 40.0)

for i, x in enumerate(mesh_x):
    yt, yb = pipe_top(x), pipe_bot(x)
    ax.plot([x - 0.8, x + 0.8], [yt + 0.3, yb - 0.3], color="#e879f9", lw=4.0, zorder=3)
    for k in range(4):
        yy = yt - (yt - yb) * (k + 0.5) / 4.0
        ax.plot([x - 1.6, x + 1.6], [yy - 0.5, yy + 0.1], color="#f0abfc", lw=0.8, zorder=3)
    # label above pipe
    ly = yb - 1.5 - (3.2 if i % 2 else 0.0)
    if i % 2:
        ax.plot([x, x], [yb - 0.3, ly + 0.7], color="#a21caf", lw=0.7, zorder=3)
    nm = labels[i][1] if i < 4 else "Cake"
    txt(x, ly, labels[i][0] + ": " + nm, "#f5d0fe", 7.8, b=True)
    txt(x, ly - 1.3, grades[i], "#f5d0fe", 7.0)
    # side sawtooth dump chamber above, for vapor cuts (not last)
    if i < 4:
        cx = x + 5.6
        cy = pipe_top(cx) + 0.2
        tooth = Polygon([(cx - 2.2, cy), (cx + 2.2, cy), (cx + 2.2, cy + 3.0), (cx, cy + 4.4), (cx - 2.2, cy + 3.0)], closed=True,
                        facecolor="#312e81", edgecolor="#a5b4fc", lw=1.2, zorder=3)
        ax.add_patch(tooth)
        txt(cx, cy + 2.0, "DUMP", "#e0e7ff", 6.8, b=True)
        arrow(cx + 2.2, cy + 2.2, cx + 4.0, cy + 2.2, "#a5b4fc", 1.3)

txt(60, 30.0, "Each mesh: low-voltage resistive / inductive film heating to its tier temperature  +  separate HVDC charge (<30% breakdown, spark-free)", "#fbcfe8", 8.3)
txt(60, 28.6, "Crude pours through nonstop; heavy bottoms roll downhill; naphtha hits each side sawtooth chamber dump, piped out like normal", "#fbcfe8", 8.3)

# bottom cake finisher
box(104.0, 33.0, 14.5, 9.5, "#3f1d1d", "#f87171")
txt(111.25, 40.6, "BOTTOM CAKE", "#fee2e2", 9, b=True)
txt(111.25, 39.0, "FINISHER", "#fee2e2", 9, b=True)
txt(111.25, 37.0, "electric Joule /", "#fecaca", 7.8)
txt(111.25, 35.8, "inductive bake", "#fecaca", 7.8)
txt(111.25, 34.4, "NO arc flash", "#fecaca", 7.8)
arrow(101.0, 37.8, 104.0, 37.8, "#f87171")
txt(111.25, 44.0, "anode / needle coke", "#fecaca", 8.5, b=True)

# power loops
box(2.5, 18.6, 40.0, 8.6, "#172554", "#818cf8")
txt(22.5, 26.0, "TWO SEPARATE ELECTRIC LOOPS", "#e0e7ff", 9.5, b=True)
txt(22.5, 24.5, "1) Low-voltage heating loop: mesh film heat", "#c7d2fe", 8, ha="center")
txt(22.5, 23.1, "2) Current-limited HVDC stripping loop", "#c7d2fe", 8)
txt(22.5, 21.7, "dielectric insulated, Class I Div 1", "#c7d2fe", 8)
txt(22.5, 20.2, "Zero open-flame furnace, zero flue CO2", "#a7f3d0", 8, b=True)
txt(22.5, 17.5, "Middle case buried load: %.1f MWe total" % m["total_electric_buried_mwe"], "#c7d2fe", 8)

box(46.0, 18.6, 34.0, 8.6, "#1e293b", "#94a3b8")
txt(63.0, 25.2, "ANTI-FOULING", "#f1f5f9", 9, b=True)
txt(63.0, 23.0, "coarse-to-fine mesh grading", "#cbd5e1", 8)
txt(63.0, 21.2, "dual swing cartridges + polarity-reversal flush", "#cbd5e1", 8)

box(83.5, 18.6, 35.0, 8.6, "#1e293b", "#f59e0b")
txt(101.0, 25.2, "NO FURNACE", "#fde68a", 9, b=True)
txt(101.0, 23.0, "bottom cake finished by electric charge", "#fde68a", 8)
txt(101.0, 21.2, "just FCC charge to finish ()", "#fde68a", 8)

# bottom band: closed loops
box(1.5, 1.2, 117, 15.0, "#0f172a", "#334155", 1.2, z=1)
txt(60, 15.0, "CLOSED-LOOP WATER, ACID-GAS AND SELF-POWER ()", "#f8fafc", 10.5, b=True)

box(3.0, 3.0, 26.0, 10.0, "#0c4a6e", "#38bdf8")
txt(16.0, 11.4, "SOUR WATER FROM MESH 1", "#e0f2fe", 9, b=True)
txt(16.0, 9.6, "trace water flash: H2O + H2S + NH3", "#bae6fd", 8)
txt(16.0, 8.0, "DC electro-stripper or", "#bae6fd", 8)
txt(16.0, 6.6, "reinforced heat-and-expand chamber", "#bae6fd", 8)
txt(16.0, 4.6, "recycle %.0f%% to wash + cooling" % a["water_recycle_pct"], "#7dd3fc", 8.5, b=True)

box(32.5, 3.0, 26.0, 10.0, "#422006", "#fbbf24")
txt(45.5, 11.4, "CAPTURED H2S", "#fef3c7", 9, b=True)
txt(45.5, 9.6, "to elemental sulfur, or", "#fde68a", 8)
txt(45.5, 8.2, "to sulfuric acid H2SO4", "#fde68a", 8)
txt(45.5, 6.6, "sell, or leach V / Ni on site", "#fde68a", 8)
txt(45.5, 4.6, "middle: {:,.0f} t/yr acid".format(a["sulfuric_acid_t_yr"]), "#fcd34d", 8.5, b=True)

box(62.0, 3.0, 25.0, 10.0, "#14532d", "#4ade80")
txt(74.5, 11.4, "STRIPPED NH3", "#dcfce7", 9, b=True)
txt(74.5, 9.4, "+ part of the sulfuric acid", "#bbf7d0", 8)
txt(74.5, 7.8, "ammonium sulfate fertilizer", "#bbf7d0", 8)
txt(74.5, 4.6, "middle: {:,.0f} t/yr".format(a["ammonium_sulfate_t_yr"]), "#86efac", 8.5, b=True)

box(90.5, 3.0, 26.5, 10.0, "#3b0764", "#c084fc")
txt(103.7, 11.4, "CLEAN C1-C4 LIGHT GAS", "#f3e8ff", 9, b=True)
txt(103.7, 9.4, "SOFC / microturbine self-power", "#e9d5ff", 8)
txt(103.7, 7.8, "offsets mesh electricity", "#e9d5ff", 8)
txt(103.7, 6.3, "when power beats selling the gas", "#e9d5ff", 8)
txt(103.7, 4.6, "middle: %.1f MWe" % a["sofc_self_power_mwe"], "#d8b4fe", 8.5, b=True)

for x1, x2, c in [(29.0, 32.5, "#fbbf24"), (58.5, 62.0, "#4ade80"), (87.0, 90.5, "#c084fc")]:
    arrow(x1, 8.0, x2, 8.0, c, 1.5)

out = os.path.join(RUN, "ELECTRIC-MESH-CASCADE-REFINERY-SCHEMATIC-2026-12-26.png")
fig.savefig(out, facecolor=fig.get_facecolor())
os.chmod(out, 0o600)
print(out)

#!/usr/bin/env python3
"""Generate high-contrast CAD-style schematic PNG for the project
Horizontal Vacuum Sawtooth-Chamber Oil Refinery + Domestic 600 C Nanofilter."""
import os
os.umask(0o077)
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Polygon, Rectangle, FancyArrowPatch

fig, ax = plt.subplots(figsize=(18, 10.5), dpi=180)
fig.patch.set_facecolor("#0b1220")
ax.set_facecolor("#0b1220")
ax.set_xlim(0, 100)
ax.set_ylim(0, 60)
ax.axis("off")

# Subtle CAD blueprint grid
for gx in range(0, 101, 5):
    ax.axvline(gx, color="#162238", linewidth=0.5, zorder=0)
for gy in range(0, 61, 5):
    ax.axhline(gy, color="#162238", linewidth=0.5, zorder=0)

# Header banner
ax.add_patch(Rectangle((1.5, 54.0), 97.0, 4.8, facecolor="#10203a", edgecolor="#38bdf8", linewidth=1.6, zorder=2))
ax.text(50, 57.1, "HORIZONTAL VACUUM SAWTOOTH-CHAMBER OIL REFINERY (R / O / Y / B)  +  600 C U.S. NANOFILTER",
        color="#f8fafc", fontsize=14.5, fontweight="bold", ha="center", va="center", zorder=3)
ax.text(50, 55.1, "  |  Dec 26, 2026 (-)  |  Two-Pressure Staged Vacuum  |  Spark-Free Electrostatic & Induction Trim  |  Zero Syldrun Commercial Credit",
        color="#93c5fd", fontsize=9.0, ha="center", va="center", zorder=3)

# --- 4 SAWTOOTH CHAMBERS (R / O / Y / B) ---
chambers = [
    ("R", "Heavy VGO\n~281 C | 30 mmHg\n(Stage B Deep Vac)", "#dc2626", "#7f1d1d", 14.0),
    ("O", "Diesel Cut\n~183 C | 30 mmHg\n(Stage B Deep Vac)", "#ea580c", "#7c2d12", 25.0),
    ("Y", "Kerosene / Jet\n~185 C | 350 mmHg\n(Stage A Mild Vac)", "#eab308", "#713f12", 36.0),
    ("B", "Naphtha / Gas\n~100 C | 350 mmHg\n(Stage A Mild Vac)", "#2563eb", "#1e3a8a", 47.0),
]

for lbl, sub, col, fill, x0 in chambers:
    # Vertical chamber body
    ax.add_patch(Rectangle((x0, 29.0), 10.6, 10.5, facecolor=fill, edgecolor=col, linewidth=2.0, alpha=0.88, zorder=3))
    # Sawtooth roof triangle
    tri = Polygon([[x0, 39.5], [x0 + 5.3, 45.2], [x0 + 10.6, 39.5]], closed=True,
                  facecolor=fill, edgecolor=col, linewidth=2.0, alpha=0.95, zorder=3)
    ax.add_patch(tri)
    ax.text(x0 + 5.3, 41.6, lbl, color="#ffffff", fontsize=14, fontweight="bold", ha="center", va="center", zorder=5)
    ax.text(x0 + 5.3, 35.6, sub, color="#f8fafc", fontsize=7.6, ha="center", va="center", zorder=5)
    # Dielectric-insulated electrostatic purification rod (vertical dashed cyan bar inside chamber)
    ax.plot([x0 + 1.4, x0 + 1.4], [30.2, 38.6], color="#22d3ee", linewidth=2.2, linestyle="--", zorder=5)
    # External AC induction trim coil ticks on chamber wall
    for cy in [31.2, 33.2, 35.2, 37.2]:
        ax.plot([x0 + 9.4, x0 + 10.3], [cy, cy], color="#fbbf24", linewidth=1.8, zorder=5)
    # Rising vapor arrow from Bottom base
    ax.annotate("", xy=(x0 + 5.3, 31.8), xytext=(x0 + 5.3, 28.4),
                arrowprops=dict(arrowstyle="->", color="#fde047", lw=1.8), zorder=6)

# Stage A / Stage B pressure divider callout
ax.plot([35.8, 35.8], [29.0, 45.5], color="#f8fafc", linewidth=2.0, linestyle=":", zorder=6)
ax.text(24.8, 46.9, "STAGE B: DEEP VACUUM (30 mmHg) - Fast VGO Flash", color="#fca5a5", fontsize=7.9, fontweight="bold", ha="center", va="center", bbox=dict(boxstyle="round,pad=0.22", facecolor="#0b1220", edgecolor="#dc2626", lw=0.9), zorder=8)
ax.text(47.2, 46.9, "STAGE A: MILD VACUUM (350 mmHg) - Ambient Condenser", color="#93c5fd", fontsize=7.9, fontweight="bold", ha="center", va="center", bbox=dict(boxstyle="round,pad=0.22", facecolor="#0b1220", edgecolor="#2563eb", lw=0.9), zorder=8)

# --- REVERSED NAPHTHA REFLUX LINE (B -> Y -> O -> R) ---
# Exits right of B, loops over top, feeds reverse-angled pipes into each valley/chamber
ax.plot([57.6, 61.5, 61.5, 16.5], [41.5, 41.5, 50.2, 50.2], color="#38bdf8", linewidth=2.4, zorder=6)
ax.text(39.0, 51.4, "REVERSED NAPHTHA REFLUX LINE (B -> Y -> O -> R)  |  Cooled Naphtha Splits Rising Vapor Upward (-31% Reflux Energy)",
        color="#38bdf8", fontsize=8.5, fontweight="bold", ha="center", zorder=6)
for x_in in [16.5, 27.5, 38.5, 49.5]:
    ax.annotate("", xy=(x_in + 1.4, 42.3), xytext=(x_in, 50.2),
                arrowprops=dict(arrowstyle="->", color="#38bdf8", lw=1.8), zorder=6)
ax.text(8.5, 49.5, "Reverse-Angled\nFeed / Reflux Pipes", color="#7dd3fc", fontsize=7.8, fontweight="bold", ha="center", va="center", zorder=6)
ax.annotate("", xy=(16.8, 47.0), xytext=(12.2, 48.8), arrowprops=dict(arrowstyle="->", color="#7dd3fc", lw=1.2), zorder=6)

# Electrostatic & Induction Trim legend box (top-left)
ax.add_patch(FancyBboxPatch((1.5, 36.5), 11.2, 9.2, boxstyle="round,pad=0.3", facecolor="#0f1f38", edgecolor="#22d3ee", linewidth=1.3, zorder=4))
ax.text(7.1, 44.3, " TIER PURIFY", color="#22d3ee", fontsize=8.0, fontweight="bold", ha="center", zorder=5)
ax.text(7.1, 41.4, "Cyan dashed: Spark-Free\nDielectric Electrostatic\nRods (<30% V_bd, Div 1)\n44% polar S/N knockdown", color="#e2e8f0", fontsize=6.9, ha="center", va="center", zorder=5)
ax.text(7.1, 38.0, "Gold ticks: External AC\nInduction Trim Coils\n(Hexformer 64/234,306)", color="#fde68a", fontsize=6.9, ha="center", va="center", zorder=5)

# --- TWO-LAYER HORIZONTAL BOTTOM BASE + TAPERED CUP BOTTOM ---
# Upper layer: Crude pool
ax.add_patch(Rectangle((14.0, 23.2), 43.6, 5.6, facecolor="#1e293b", edgecolor="#94a3b8", linewidth=1.8, zorder=3))
ax.text(35.8, 26.8, "TWO-LAYER HORIZONTAL BOTTOM BASE  -  Top Layer: Incoming Crude Oil Pool (~299 C Peak, 81 C Below Coking)",
        color="#f8fafc", fontsize=8.2, fontweight="bold", ha="center", va="center", zorder=5)
# Divider line between crude layer and heavy bottoms/cake layer
ax.plot([14.0, 57.6], [24.8, 24.8], color="#64748b", linewidth=1.4, linestyle="--", zorder=4)
ax.text(35.8, 23.95, "Bottom Layer: Heavy Bottoms / Cake Separation Zone  --->  Differential Pressure Push to FCC",
        color="#cbd5e1", fontsize=7.6, ha="center", va="center", zorder=5)

# Tapered Cup-Shaped Bottom (frustum) under Bottom base
cup = Polygon([[14.0, 23.2], [57.6, 23.2], [52.0, 18.8], [19.6, 18.8]], closed=True,
              facecolor="#334155", edgecolor="#f59e0b", linewidth=1.8, zorder=3)
ax.add_patch(cup)
ax.text(35.8, 20.9, "TAPERED CUP BOTTOM (3.2x Frustum) | Dry Steam Boost -> Pushes Bottoms to FCC",
        color="#fde68a", fontsize=7.6, fontweight="bold", ha="center", va="center", zorder=5)

# Incoming Crude Line (left)
ax.annotate("", xy=(14.0, 26.5), xytext=(2.5, 26.5),
            arrowprops=dict(arrowstyle="->", color="#f97316", lw=3.0), zorder=6)
ax.text(7.5, 28.1, "CRUDE LINE IN", color="#fb923c", fontsize=8.5, fontweight="bold", ha="center", zorder=6)
ax.text(7.5, 25.0, "150,000 bbl/day\nPreheated ~220 C", color="#cbd5e1", fontsize=7.4, ha="center", va="center", zorder=6)

# Dry Steam Boost into tapered cup
ax.annotate("", xy=(19.6, 20.5), xytext=(7.0, 20.5),
            arrowprops=dict(arrowstyle="->", color="#e2e8f0", lw=1.8, linestyle="--"), zorder=6)
ax.text(10.5, 18.7, "Dry Stripping Steam", color="#e2e8f0", fontsize=7.5, ha="center", zorder=6)

# --- LOWER BLOCK: ELECTRIC HEATING-ROD OVEN + ADJACENT SEALED FCC ---
# Furnace / Electric Heating-Rod Oven
ax.add_patch(Rectangle((19.6, 11.2), 23.4, 7.4, facecolor="#451a03", edgecolor="#f97316", linewidth=2.0, zorder=3))
ax.text(31.3, 16.9, "ELECTRIC HEATING-ROD OVEN", color="#fed7aa", fontsize=8.8, fontweight="bold", ha="center", va="center", zorder=5)
ax.text(31.3, 15.1, "Zoned Rods (Film <330 C, -82% Coking)\nHexformer 64/234,306 Modular Power", color="#fdba74", fontsize=7.3, ha="center", va="center", zorder=5)
# Draw heating rods inside oven
for rx in [22.0, 26.5, 31.0, 35.5, 40.0]:
    ax.add_patch(Rectangle((rx, 11.9), 1.2, 2.0, facecolor="#ef4444", edgecolor="#fde047", linewidth=1.0, zorder=5))

# Adjacent FCC / Coker Block (*SEALED)
ax.add_patch(Rectangle((43.4, 11.2), 14.2, 7.4, facecolor="#3b0764", edgecolor="#c084fc", linewidth=2.0, zorder=3))
ax.text(50.5, 17.0, "FCC / COKER BLOCK", color="#f3e8ff", fontsize=8.6, fontweight="bold", ha="center", va="center", zorder=5)
ax.text(50.5, 15.2, "650-730 C | 20-35 psig\n*SEALED Interface", color="#d8b4fe", fontsize=7.3, ha="center", va="center", zorder=5)
# Sealed Slide-Out FCC Tray (Twin Alternating Lock-Chamber)
ax.add_patch(Rectangle((44.6, 11.8), 11.8, 2.1, facecolor="#581c87", edgecolor="#38bdf8", linewidth=1.6, zorder=5))
ax.text(50.5, 12.85, "SEALED SLIDE-OUT TRAY (Twin Lock)", color="#e0f2fe", fontsize=6.9, fontweight="bold", ha="center", va="center", zorder=6)
# Pull-out arrow + note
ax.annotate("", xy=(50.5, 8.2), xytext=(50.5, 11.6),
            arrowprops=dict(arrowstyle="<->", color="#38bdf8", lw=1.8), zorder=6)
ax.text(50.5, 6.7, "Door Seals When Engaged + N2 Purge\n99.2% Uptime | Petcoke & Catalyst Out", color="#bae6fd", fontsize=7.3, ha="center", va="center", zorder=6)

# Bottoms push arrow from tapered cup into FCC
ax.annotate("", xy=(47.5, 18.6), xytext=(47.5, 20.0),
            arrowprops=dict(arrowstyle="->", color="#f59e0b", lw=2.2), zorder=6)

# --- RIGHT SIDE: FCC HEAT LOOP + POWER CONVERTER + DOMESTIC 600 C NANOFILTER ---
# Box 1: FCC Excess Heat -> Oven + Power Converter
ax.add_patch(FancyBboxPatch((65.5, 31.5), 32.5, 16.5, boxstyle="round,pad=0.4", facecolor="#172554", edgecolor="#f59e0b", linewidth=1.8, zorder=3))
ax.text(81.75, 46.2, "FCC EXCESS HEAT LOOP + POWER CONVERTER", color="#fde68a", fontsize=9.2, fontweight="bold", ha="center", zorder=5)
ax.text(81.75, 43.2, "1. Direct Thermal Loop -> Drives 72% of Vacuum Oven Duty\n    (44.6 MW thermal from 650-730 C FCC regenerator gas)", color="#f8fafc", fontsize=7.6, ha="center", va="center", zorder=5)
ax.text(81.75, 38.6, "2. Surplus Heat + 20-35 psig Pressure -> Expander + ORC\n    Generates 15.5 MW Net Electric (9.5-22.4 MW W/M/B)", color="#93c5fd", fontsize=7.6, ha="center", va="center", zorder=5)
ax.text(81.75, 34.2, "Power Output: Battery Storage  |  On-Site Heating Rods  |  Grid Sale\n(Strictly obeys 1st & 2nd Law; ORC 22% << Carnot 67%)", color="#86efac", fontsize=7.5, fontweight="bold", ha="center", va="center", zorder=5)

# Orthogonal arrow from FCC to Heat Loop Box
ax.plot([57.6, 61.0, 61.0], [16.5, 16.5, 39.5], color="#f59e0b", linewidth=2.4, zorder=6)
ax.annotate("", xy=(65.4, 39.5), xytext=(61.0, 39.5),
            arrowprops=dict(arrowstyle="->", color="#f59e0b", lw=2.4), zorder=6)
ax.text(61.0, 28.0, "650-730 C\nFCC Gas", color="#fde68a", fontsize=7.2, fontweight="bold", ha="center", va="center",
        bbox=dict(boxstyle="round,pad=0.22", facecolor="#0b1220", edgecolor="#f59e0b", lw=0.9), zorder=8)

# Clean orthogonal return heat pipe underneath FCC & Oven (zero crossing)
ax.plot([65.5, 62.8, 62.8, 31.3], [33.5, 33.5, 9.5, 9.5], color="#fb923c", linewidth=1.8, linestyle="--", zorder=6)
ax.annotate("", xy=(31.3, 11.2), xytext=(31.3, 9.5),
            arrowprops=dict(arrowstyle="->", color="#fb923c", lw=1.8), zorder=6)
ax.text(31.3, 8.2, "FCC Indirect Thermal Return (72% of Oven Duty)", color="#fdba74", fontsize=7.5, fontweight="bold", ha="center", zorder=6)

# Box 2: Domestic U.S. 600 C Nanofilter + Indirect Flue-Gas Loop
ax.add_patch(FancyBboxPatch((65.5, 11.2), 32.5, 17.8, boxstyle="round,pad=0.4", facecolor="#064e3b", edgecolor="#34d399", linewidth=1.8, zorder=3))
ax.text(81.75, 27.2, "DOMESTIC U.S. 600 C 20 nm NANOFILTER + FLUE LOOP", color="#a7f3d0", fontsize=8.8, fontweight="bold", ha="center", zorder=5)
ax.text(81.75, 24.1, "Sintered SiC / Al2O3-ZrO2 Ceramic Nanofiber (100% U.S.)\nAlkali Loss: 2.4% vs Russian PNBI 44% (18.3x Better) | Acid: 1.2%", color="#f8fafc", fontsize=7.5, ha="center", va="center", zorder=5)
ax.text(81.75, 19.6, "Indirect 150-300 C Flue-Gas Heat-Exchange Jackets\nSTRICT SAFETY: 0% O2 Flue-Gas Mixing With Oil Vapor", color="#fde68a", fontsize=7.5, fontweight="bold", ha="center", va="center", zorder=5)
ax.text(81.75, 14.5, "Density-Sorted Gas Exits: 93% SOx -> H2SO4 (Sell or Leach V, Ni, La, Ce)\n86% CO2 Capture (45Q)  |  Petcoke -> Needle Coke / Synthetic Graphite", color="#bae6fd", fontsize=7.3, ha="center", va="center", zorder=5)

# Arrow from Heat Loop to Nanofilter
ax.annotate("", xy=(81.75, 29.2), xytext=(81.75, 31.3),
            arrowprops=dict(arrowstyle="->", color="#34d399", lw=2.2), zorder=6)

# --- BOTTOM SUMMARY BAR (Parallel Brownfield Skid + Geometry + Tiers C/M/P) ---
ax.add_patch(Rectangle((1.5, 1.2), 97.0, 3.8, facecolor="#10203a", edgecolor="#64748b", linewidth=1.3, zorder=3))
ax.text(50.0, 3.65, "PARALLEL BROWNFIELD SKID PRE-BUILD + LIVE TIE-IN (#451 Fail-Open Bypass Damper):  Height 28 ft vs 180 ft (-84%)  |  Footprint -42%  |  Tie-In 3 Days vs 48 Days (-$63M Avoided Outage)",
        color="#e2e8f0", fontsize=8.0, fontweight="bold", ha="center", va="center", zorder=5)
ax.text(50.0, 2.05, "TIERS (Middle Case):  Tier C (10k bpd Pod) $27M CapEx / 2.2 yr Payback  |  Tier M2 (150k bpd Retrofit) $218M CapEx / $128M EBITDA / 1.7 yr  |  Tier P2 (Zero-Waste Hub) $348M / $236M EBITDA / 1.5 yr",
        color="#86efac", fontsize=7.9, ha="center", va="center", zorder=5)

plt.tight_layout(pad=0.3)
plt.savefig("/workspace/legal/09-new-ideas/step4-oil-vacuum-refinery-2026-12-26/OIL-VACUUM-REFINERY-SCHEMATIC-2026-12-26.png", dpi=180, facecolor=fig.get_facecolor())
os.chmod("/workspace/legal/09-new-ideas/step4-oil-vacuum-refinery-2026-12-26/OIL-VACUUM-REFINERY-SCHEMATIC-2026-12-26.png", 0o600)
print("SCHEMATIC_SAVED", "/workspace/legal/09-new-ideas/step4-oil-vacuum-refinery-2026-12-26/OIL-VACUUM-REFINERY-SCHEMATIC-2026-12-26.png")

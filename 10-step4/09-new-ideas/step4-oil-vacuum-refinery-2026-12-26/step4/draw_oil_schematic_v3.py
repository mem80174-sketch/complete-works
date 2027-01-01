#!/usr/bin/env python3
"""Generate V3 Final CAD-style schematic PNG for the project
Horizontal Vacuum Sawtooth-Chamber Oil Refinery + Front-End Brine Pre-Stripper +
Layout C Hybrid Diagonal Piping + 600 C U.S. Nanofilter + Tier P1a/P1b/P2 Modular Stop-Point."""
import os
os.umask(0o077)
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.rcParams["text.parse_math"] = False
from matplotlib.patches import FancyBboxPatch, Polygon, Rectangle

fig, ax = plt.subplots(figsize=(19, 11), dpi=180)
fig.patch.set_facecolor("#0b1220")
ax.set_facecolor("#0b1220")
ax.set_xlim(0, 104)
ax.set_ylim(0, 62)
ax.axis("off")

# CAD blueprint grid
for gx in range(0, 105, 5):
    ax.axvline(gx, color="#162238", linewidth=0.5, zorder=0)
for gy in range(0, 63, 5):
    ax.axhline(gy, color="#162238", linewidth=0.5, zorder=0)

# Header Banner
ax.add_patch(Rectangle((1.2, 56.0), 101.6, 4.8, facecolor="#10203a", edgecolor="#38bdf8", linewidth=1.6, zorder=2))
ax.text(52.0, 59.1, "HORIZONTAL VACUUM SAWTOOTH-CHAMBER OIL REFINERY V3 FINAL (R / O / Y / B)",
        color="#f8fafc", fontsize=14.5, fontweight="bold", ha="center", va="center", zorder=3)
ax.text(52.0, 57.1, "  |  Dec 26, 2026 (-)  |  Front-End Brine Pre-Stripper  |  Layout C Half-V Hybrid Piping  |  Tier P1a/P1b/P2  |  $0 Syldrun Credit",
        color="#93c5fd", fontsize=8.8, ha="center", va="center", zorder=3)

# --- 4 SAWTOOTH CHAMBERS (R / O / Y / B) ---
chambers = [
    ("R", "Heavy VGO\n~281 C | 30 mmHg\n8-12% R-First Slip", "#dc2626", "#7f1d1d", 18.0),
    ("O", "Diesel Cut\n~183 C | 30 mmHg\nStage B Deep Vac", "#ea580c", "#7c2d12", 29.0),
    ("Y", "Kerosene / Jet\n~185 C | 350 mmHg\nStage A Mild Vac", "#eab308", "#713f12", 40.2),
    ("B", "Naphtha / Gas\n~100 C | 350 mmHg\nMain Reflux In", "#2563eb", "#1e3a8a", 51.2),
]

for lbl, sub, col, fill, x0 in chambers:
    ax.add_patch(Rectangle((x0, 29.5), 10.4, 10.8, facecolor=fill, edgecolor=col, linewidth=2.0, alpha=0.88, zorder=3))
    tri = Polygon([[x0, 40.3], [x0 + 5.2, 46.0], [x0 + 10.4, 40.3]], closed=True,
                  facecolor=fill, edgecolor=col, linewidth=2.0, alpha=0.95, zorder=3)
    ax.add_patch(tri)
    ax.text(x0 + 5.2, 42.3, lbl, color="#ffffff", fontsize=14, fontweight="bold", ha="center", va="center", zorder=5)
    ax.text(x0 + 5.2, 35.8, sub, color="#f8fafc", fontsize=7.4, ha="center", va="center", zorder=5)
    # Dielectric-insulated electrostatic purification rod ()
    ax.plot([x0 + 1.3, x0 + 1.3], [30.6, 39.2], color="#22d3ee", linewidth=2.0, linestyle="--", zorder=5)
    # External AC induction trim coil ticks ()
    for cy in [31.6, 33.6, 35.6, 37.6]:
        ax.plot([x0 + 9.2, x0 + 10.1], [cy, cy], color="#fbbf24", linewidth=1.7, zorder=5)
    # Rising vapor arrow from Bottom base
    ax.annotate("", xy=(x0 + 5.2, 32.0), xytext=(x0 + 5.2, 28.8),
                arrowprops=dict(arrowstyle="->", color="#fde047", lw=1.8), zorder=6)


# --- V3 sloped tooth floors: left low, right high, same internal volume (, ) ---
for lbl, sub, col, fill, x0 in chambers:
    ax.plot([x0 + 0.45, x0 + 9.9], [30.05, 32.05], color="#fef08a", linewidth=3.0, zorder=7)
    ax.annotate("", xy=(x0 + 0.55, 29.62), xytext=(x0 + 0.55, 30.20),
                arrowprops=dict(arrowstyle="->", color="#fef08a", lw=1.6), zorder=8)
    ax.scatter([x0 + 0.70], [30.20], s=22, color="#fef08a", zorder=8)

# --- SEALED PRESSURE BULKHEAD (Y | O) ---
ax.plot([39.8, 39.8], [29.2, 46.4], color="#ffffff", linewidth=2.8, linestyle=":", zorder=7)
ax.text(39.8, 47.6, "SEALED BULKHEAD (Y | O)", color="#ffffff", fontsize=7.4, fontweight="bold", ha="center", va="center",
        bbox=dict(boxstyle="round,pad=0.2", facecolor="#0f172a", edgecolor="#ffffff", lw=1.0), zorder=9)

# Stage B / Stage A pill badges
ax.text(28.7, 49.5, "STAGE B: DEEP VACUUM (30 mmHg) - R \\ O Pair", color="#fca5a5", fontsize=7.7, fontweight="bold", ha="center", va="center",
        bbox=dict(boxstyle="round,pad=0.2", facecolor="#0b1220", edgecolor="#dc2626", lw=0.9), zorder=8)
ax.text(50.9, 49.5, "STAGE A: MILD VACUUM (350 mmHg) - Y \\ B Pair", color="#93c5fd", fontsize=7.7, fontweight="bold", ha="center", va="center",
        bbox=dict(boxstyle="round,pad=0.2", facecolor="#0b1220", edgecolor="#2563eb", lw=0.9), zorder=8)

# --- LAYOUT C HYBRID PIPING (-) ---
# Top reversed naphtha header line from B condenser
ax.plot([61.6, 64.5, 64.5, 20.5], [42.5, 42.5, 52.8, 52.8], color="#38bdf8", linewidth=2.4, zorder=6)
ax.text(42.5, 54.0, "LAYOUT C HYBRID NAPHTHA PIPING (-): 8-12% Metered R-First Slip + Single Diagonal \\ Half-V (R\\O, Y\\B) + Main Reflux B->Y",
        color="#38bdf8", fontsize=8.1, fontweight="bold", ha="center", zorder=6)
# Metered drops into R (8-12% flash-strip), Y, and B (main cool liquid reflux)
ax.annotate("", xy=(21.5, 43.2), xytext=(20.5, 52.8), arrowprops=dict(arrowstyle="->", color="#22d3ee", lw=2.2), zorder=6)
ax.annotate("", xy=(43.8, 43.2), xytext=(43.0, 52.8), arrowprops=dict(arrowstyle="->", color="#38bdf8", lw=2.0), zorder=6)
ax.annotate("", xy=(54.8, 43.2), xytext=(54.0, 52.8), arrowprops=dict(arrowstyle="->", color="#38bdf8", lw=2.4), zorder=6)

# Single Diagonal  Half-V Inter-Tooth Pipes between same-pressure pairs: RO and YB
ax.annotate("", xy=(31.2, 39.6), xytext=(26.2, 43.2),
            arrowprops=dict(arrowstyle="->", color="#f0f9ff", lw=2.6), zorder=8)
ax.text(28.7, 44.3, "R \\ O", color="#f0f9ff", fontsize=7.6, fontweight="bold", ha="center",
        bbox=dict(boxstyle="round,pad=0.15", facecolor="#1e293b", edgecolor="#38bdf8", lw=0.8), zorder=9)

ax.annotate("", xy=(53.4, 39.6), xytext=(48.4, 43.2),
            arrowprops=dict(arrowstyle="->", color="#f0f9ff", lw=2.6), zorder=8)
ax.text(50.9, 44.3, "Y \\ B", color="#f0f9ff", fontsize=7.6, fontweight="bold", ha="center",
        bbox=dict(boxstyle="round,pad=0.15", facecolor="#1e293b", edgecolor="#38bdf8", lw=0.8), zorder=9)

# Electrostatic & Induction Trim legend box (top-left)
ax.add_patch(FancyBboxPatch((1.2, 39.0), 14.8, 10.2, boxstyle="round,pad=0.3", facecolor="#0f1f38", edgecolor="#22d3ee", linewidth=1.3, zorder=4))
ax.text(8.6, 47.7, " TIER PURIFY + TRIM", color="#22d3ee", fontsize=7.8, fontweight="bold", ha="center", zorder=5)
ax.text(8.6, 44.4, "Cyan dashed: Spark-Free\nDielectric Electrostatic Rods\n(<30% V_bd, Div 1, 0.34 MW)\n44% polar S/N knockdown", color="#e2e8f0", fontsize=6.9, ha="center", va="center", zorder=5)
ax.text(8.6, 40.7, "Gold ticks: External AC\nInduction Trim Coils (+/- 2 C)\n(Hexformer 64/234,306)", color="#fde68a", fontsize=6.9, ha="center", va="center", zorder=5)

# --- FRONT-END CRUDE-LINE BRINE & ELECTRIC/CHEMICAL PRE-STRIPPER () ---
ax.add_patch(FancyBboxPatch((1.2, 22.8), 14.8, 14.2, boxstyle="round,pad=0.3", facecolor="#082f49", edgecolor="#06b6d4", linewidth=1.8, zorder=4))
ax.text(8.6, 35.6, "FRONT-END CRUDE-LINE", color="#67e8f9", fontsize=8.0, fontweight="bold", ha="center", zorder=5)
ax.text(8.6, 34.1, "BRINE PRE-STRIPPER ()", color="#67e8f9", fontsize=7.8, fontweight="bold", ha="center", zorder=5)
ax.text(8.6, 30.8, "Filed Seawater/Brine Tech +\nElectric/Chemical Desalter\n97.2% Wash-Water Recycle\n99.5% Salt/Cl Strip (0 HCl)", color="#f8fafc", fontsize=6.9, ha="center", va="center", zorder=5)
ax.text(8.6, 25.5, "Harvest: NaCl, Mg, Br (+Li)\nFront-Door V/Ni: 15-35%\n(Extends FCC Catalyst Life)\n+$14.9M/yr Base EBITDA", color="#86efac", fontsize=6.9, fontweight="bold", ha="center", va="center", zorder=5)

# Clean crude arrow from Brine Pre-Stripper into Two-Layer Bottom Base
ax.annotate("", xy=(18.0, 27.35), xytext=(16.1, 26.55),
            arrowprops=dict(arrowstyle="->", color="#facc15", lw=3.0), zorder=6)

# --- TWO-LAYER HORIZONTAL BOTTOM BASE + TAPERED CUP BOTTOM ---
ax.add_patch(Rectangle((18.0, 23.6), 43.6, 5.7, facecolor="#1e293b", edgecolor="#94a3b8", linewidth=1.8, zorder=3))
ax.text(39.8, 27.3, "TWO-LAYER HORIZONTAL BOTTOM BASE - Top: Clean Desalted Crude (~299 C Peak, +81 C Below Coking)",
        color="#f8fafc", fontsize=7.9, fontweight="bold", ha="center", va="center", zorder=5)
ax.plot([18.0, 61.6], [25.2, 25.2], color="#64748b", linewidth=1.4, linestyle="--", zorder=4)

ax.text(39.8, 24.35, "Bottom Layer: Heavy Bottoms / Cake Separation Zone  --->  Differential Pressure Push to FCC",
        color="#cbd5e1", fontsize=7.5, ha="center", va="center", zorder=5)

# Tapered Cup-Shaped Bottom (frustum)
cup = Polygon([[18.0, 23.6], [61.6, 23.6], [56.0, 19.2], [23.6, 19.2]], closed=True,
              facecolor="#334155", edgecolor="#f59e0b", linewidth=1.8, zorder=3)
ax.add_patch(cup)
ax.text(39.8, 21.3, "TAPERED CUP BOTTOM (3.2x Frustum) | Dry Steam Boost -> Pushes Bottoms to FCC (-55% Sour Water)",
        color="#fde68a", fontsize=7.5, fontweight="bold", ha="center", va="center", zorder=5)

# Dry Steam Boost into tapered cup
ax.annotate("", xy=(23.6, 20.9), xytext=(10.5, 20.9),
            arrowprops=dict(arrowstyle="->", color="#e2e8f0", lw=1.8, linestyle="--"), zorder=6)
ax.text(10.5, 19.3, "Reduced Dry Stripping Steam", color="#e2e8f0", fontsize=7.2, ha="center", zorder=6)

# --- LOWER BLOCK: ELECTRIC HEATING-ROD OVEN + ADJACENT SEALED FCC ---
ax.add_patch(Rectangle((23.6, 11.4), 23.4, 7.6, facecolor="#451a03", edgecolor="#f97316", linewidth=2.0, zorder=3))
ax.text(35.3, 17.3, "ELECTRIC HEATING-ROD OVEN", color="#fed7aa", fontsize=8.6, fontweight="bold", ha="center", va="center", zorder=5)
ax.text(35.3, 15.4, "Zoned Rods (Film <330 C, -82% Coking)\nHexformer 64/234,306 Modular Power", color="#fdba74", fontsize=7.2, ha="center", va="center", zorder=5)
for rx in [26.0, 30.5, 35.0, 39.5, 44.0]:
    ax.add_patch(Rectangle((rx, 12.1), 1.2, 2.0, facecolor="#ef4444", edgecolor="#fde047", linewidth=1.0, zorder=5))

# Adjacent FCC / Coker Block (*SEALED)
ax.add_patch(Rectangle((47.4, 11.4), 14.2, 7.6, facecolor="#3b0764", edgecolor="#c084fc", linewidth=2.0, zorder=3))
ax.text(54.5, 17.3, "FCC / COKER BLOCK", color="#f3e8ff", fontsize=8.5, fontweight="bold", ha="center", va="center", zorder=5)
ax.text(54.5, 15.5, "650-730 C | 20-35 psig\nBack-Door V/Ni: 65-85%", color="#d8b4fe", fontsize=7.2, ha="center", va="center", zorder=5)
ax.add_patch(Rectangle((48.6, 12.0), 11.8, 2.1, facecolor="#581c87", edgecolor="#38bdf8", linewidth=1.6, zorder=5))
ax.text(54.5, 13.05, "SEALED SLIDE-OUT TRAY (Twin Lock)", color="#e0f2fe", fontsize=6.8, fontweight="bold", ha="center", va="center", zorder=6)
ax.annotate("", xy=(54.5, 8.2), xytext=(54.5, 11.8),
            arrowprops=dict(arrowstyle="<->", color="#38bdf8", lw=1.8), zorder=6)
ax.text(54.5, 6.8, "Seals When Engaged + N2 Purge\n99.2% Uptime | Petcoke & Catalyst", color="#bae6fd", fontsize=7.1, ha="center", va="center", zorder=6)

# Bottoms push arrow from tapered cup into FCC
ax.annotate("", xy=(51.5, 19.0), xytext=(51.5, 20.4),
            arrowprops=dict(arrowstyle="->", color="#f59e0b", lw=2.2), zorder=6)

# --- RIGHT SIDE PANELS (x = 69.5 to 102.8) ---
# Panel 1: FCC Excess Heat Loop + Power Converter
ax.add_patch(FancyBboxPatch((69.5, 41.0), 33.3, 13.2, boxstyle="round,pad=0.35", facecolor="#172554", edgecolor="#f59e0b", linewidth=1.8, zorder=3))
ax.text(86.15, 52.6, "FCC EXCESS HEAT LOOP + POWER CONVERTER", color="#fde68a", fontsize=8.8, fontweight="bold", ha="center", zorder=5)
ax.text(86.15, 49.4, "Direct Thermal -> 72% of Oven Duty (44.6 MWth)\nSurplus Heat (ORC 22% << Carnot 67%) + Expander\n= 15.5 MW Net Electric (9.5-22.4 MW W/M/B)", color="#f8fafc", fontsize=7.4, ha="center", va="center", zorder=5)
ax.text(86.15, 43.3, "Battery Storage  |  Heating Rods / Graphitizer  |  Grid Sale", color="#86efac", fontsize=7.4, fontweight="bold", ha="center", va="center", zorder=5)

# Clean orthogonal FCC exhaust pipe -> Panel 1
ax.plot([61.6, 65.2, 65.2], [16.8, 16.8, 47.0], color="#f59e0b", linewidth=2.4, zorder=6)
ax.annotate("", xy=(69.3, 47.0), xytext=(65.2, 47.0),
            arrowprops=dict(arrowstyle="->", color="#f59e0b", lw=2.4), zorder=6)
ax.text(65.2, 31.8, "650-730 C\nFCC Gas", color="#fde68a", fontsize=7.1, fontweight="bold", ha="center", va="center",
        bbox=dict(boxstyle="round,pad=0.2", facecolor="#0b1220", edgecolor="#f59e0b", lw=0.9), zorder=8)

# Clean orthogonal FCC indirect thermal return underneath FCC & Oven
ax.plot([69.5, 67.0, 67.0, 35.3], [42.5, 42.5, 9.6, 9.6], color="#fb923c", linewidth=1.8, linestyle="--", zorder=6)
ax.annotate("", xy=(35.3, 11.4), xytext=(35.3, 9.6),
            arrowprops=dict(arrowstyle="->", color="#fb923c", lw=1.8), zorder=6)
ax.text(35.3, 8.3, "FCC Indirect Thermal Return (72% of Oven Duty)", color="#fdba74", fontsize=7.3, fontweight="bold", ha="center", zorder=6)

# Panel 2: Domestic U.S. 600 C Nanofilter + Indirect Flue-Gas Loop
ax.add_patch(FancyBboxPatch((69.5, 25.0), 33.3, 14.0, boxstyle="round,pad=0.35", facecolor="#064e3b", edgecolor="#34d399", linewidth=1.8, zorder=3))
ax.text(86.15, 37.5, "DOMESTIC U.S. 600 C 20 nm NANOFILTER + FLUE LOOP", color="#a7f3d0", fontsize=8.4, fontweight="bold", ha="center", zorder=5)
ax.text(86.15, 33.8, "Sintered SiC / Al2O3-ZrO2 Ceramic Nanofiber (100% U.S.)\nAlkali Loss: 2.4% vs Russian PNBI 44% (18.3x) | Acid: 1.2%", color="#f8fafc", fontsize=7.3, ha="center", va="center", zorder=5)
ax.text(86.15, 29.8, "Indirect 150-300 C Flue Jackets (0% O2-Oil Mixing)", color="#fde68a", fontsize=7.3, fontweight="bold", ha="center", va="center", zorder=5)
ax.text(86.15, 26.9, "93% SOx -> H2SO4 (Sell or Leach V/Ni/La/Ce) | 86% CO2 (45Q)", color="#bae6fd", fontsize=7.2, ha="center", va="center", zorder=5)

ax.annotate("", xy=(86.15, 39.2), xytext=(86.15, 40.9),
            arrowprops=dict(arrowstyle="->", color="#34d399", lw=2.2), zorder=6)

# Panel 3: Modular Tier P1a Needle-Coke Stop-Point vs Tier P1b/P2 Graphitization Skid ()
ax.add_patch(FancyBboxPatch((69.5, 10.6), 33.3, 12.6, boxstyle="round,pad=0.35", facecolor="#1e1b4b", edgecolor="#a78bfa", linewidth=1.8, zorder=3))
ax.text(86.15, 21.7, "MODULAR TIER P BYPRODUCTS STOP-POINTS ()", color="#ddd6fe", fontsize=8.4, fontweight="bold", ha="center", zorder=5)
ax.text(86.15, 18.2, "STOP-POINT P1a: On-Site Calcined Needle Coke ($1.5k-$3k/t)\n   $274M CapEx | $186M/yr EBITDA | 1.47 yr Payback (Middle)", color="#f8fafc", fontsize=7.3, ha="center", va="center", zorder=5)
ax.text(86.15, 13.4, "FULL P1b/P2: + FCC/Hexformer Electric Graphitization Skid\n   EV Synthetic Graphite ($6k-$12k/t) + Carbon Fiber + V/Ni/La/Ce\n   P2: $362M CapEx | $264M/yr EBITDA | 1.37 yr Payback", color="#86efac", fontsize=7.2, fontweight="bold", ha="center", va="center", zorder=5)

ax.annotate("", xy=(86.15, 23.4), xytext=(86.15, 24.9),
            arrowprops=dict(arrowstyle="->", color="#a78bfa", lw=2.0), zorder=6)


ax.add_patch(FancyBboxPatch((1.2, 6.0), 16.6, 5.8, boxstyle="round,pad=0.25", facecolor="#1c1917", edgecolor="#facc15", linewidth=1.4, zorder=4))
ax.text(9.5, 10.85, "V3 SLOPED FLOORS (-)", color="#fef08a", fontsize=7.3, fontweight="bold", ha="center", zorder=5)
ax.text(9.5, 8.35, "Tooth floors + crude entry: 5.5 deg\nLeft LOW -> Right HIGH (Direction A)\nLow-left pipe drip corners\nSame internal volume\nFurnace duty saved 3.6% (middle)", color="#fde68a", fontsize=6.6, ha="center", va="center", zorder=5)

# --- BOTTOM SUMMARY BAR ---
ax.add_patch(Rectangle((1.2, 1.0), 101.6, 4.0, facecolor="#10203a", edgecolor="#64748b", linewidth=1.3, zorder=3))
ax.text(52.0, 3.65, "PARALLEL BROWNFIELD SKID PRE-BUILD (#451 Fail-Open Bypass): Height 28 ft vs 180 ft (-84%) | Footprint -42% | Tie-In 3 Days vs 48 Days (-$63M Outage) | Startup 21 min (-50%)",
        color="#e2e8f0", fontsize=7.9, fontweight="bold", ha="center", va="center", zorder=5)
ax.text(52.0, 1.95, "V3 TIERS (Middle): C2 $29.2M / $14.0M / 2.08 yr | M2 $232M / $149M / 1.56 yr | P1a $276M / $189M / 1.46 yr | P2 $364M / $267M / 1.37 yr",
        color="#86efac", fontsize=7.8, ha="center", va="center", zorder=5)

plt.tight_layout(pad=0.3)
plt.savefig("/workspace/legal/09-new-ideas/step4-oil-vacuum-refinery-2026-12-26/OIL-VACUUM-REFINERY-V3-FINAL-SCHEMATIC-2026-12-26.png", dpi=180, facecolor=fig.get_facecolor())
os.chmod("/workspace/legal/09-new-ideas/step4-oil-vacuum-refinery-2026-12-26/OIL-VACUUM-REFINERY-V3-FINAL-SCHEMATIC-2026-12-26.png", 0o600)
print("V3_SCHEMATIC_SAVED", "/workspace/legal/09-new-ideas/step4-oil-vacuum-refinery-2026-12-26/OIL-VACUUM-REFINERY-V3-FINAL-SCHEMATIC-2026-12-26.png")

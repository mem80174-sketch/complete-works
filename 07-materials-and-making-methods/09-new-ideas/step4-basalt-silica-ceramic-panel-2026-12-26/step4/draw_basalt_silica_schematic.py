#!/usr/bin/env python3
"""Render high-resolution engineering schematic & data chart PNG for the project
Strictly Civilian Tunable Slag-Basalt + Woven High-Silica (SiO2)/SiC Mesh + La/Ce Ion-Peened
Ceramic Panel Family (Dec 26, 2026)."""
import os, json
os.umask(0o077)
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as patches

RUN = "/workspace/legal/09-new-ideas/step4-basalt-silica-ceramic-panel-2026-12-26"
with open(os.path.join(RUN, "step4", "SIM-RESULTS.json"), encoding="utf-8") as f:
    sim = json.load(f)

fig = plt.figure(figsize=(16.5, 10.6), dpi=200, facecolor="#ffffff")
gs = fig.add_gridspec(2, 3, height_ratios=[1.18, 1.0], hspace=0.34, wspace=0.28,
                      left=0.05, right=0.97, top=0.89, bottom=0.065)

fig.text(0.51, 0.955,
         "TUNABLE SLAG-BASALT + WOVEN HIGH-SILICA (SiO2/SiC) MESH + La/Ce ION-PEENED CERAMIC PANEL FAMILY",
         ha="center", va="center", fontsize=14.3, fontweight="bold", color="#0f2942")
fig.text(0.51, 0.923,
         ' | Dec 26, 2026 | Strictly Civilian Commercial Architecture | Zero Syldrun Credit ($0) | 12" x 12" x 1/4" Benchmark vs Steel',
         ha="center", va="center", fontsize=9.6, color="#475569")

ax0 = fig.add_subplot(gs[0, :])
ax0.set_xlim(0, 100)
ax0.set_ylim(0, 38)
ax0.axis("off")

tiers = [
    {
        "x": 0.5, "w": 23.8, "fc": "#eff6ff", "ec": "#1d4ed8", "hdr": "#1e3a8a",
        "title": "TIER C — ZERO TUNGSTEN",
        "sub": "Slag-Basalt + La/Ce + Ion-Peened",
        "specs": [
            '12"x12"x1/4": 1.62 kg (-65% vs A36)',
            "Unit Cost (W/M/B): $13.80 / $9.85 / $6.40",
            "Cont. Air Temp: 750 - 880 C",
            "Hardness: 1,250 - 1,650 HV (8.5-14x wear)",
            "K_Ic: 9.2 - 14.5 MPa*m^0.5 (braid arrest)",
            "Corrosion: Zero rust (30-75+ yr marine)",
        ],
        "layers": [
            ("#2563eb", "Ion-Peened Al2O3/SiC + 1-3% La/Ce (99% TD)"),
            ("#3b82f6", "Braided Steel-Slag Basalt Core (BUNDLE-07)"),
            ("#93c5fd", "FCC Pozzolan + La/Ce Backing Matrix"),
        ],
    },
    {
        "x": 25.5, "w": 23.8, "fc": "#ecfdf5", "ec": "#059669", "hdr": "#065f46",
        "title": "TIER M — WOVEN SiO2 / SiC MESH",
        "sub": "Zero-W High-Heat Winner (Sand + Coke)",
        "specs": [
            '12"x12"x1/4": 1.68 kg (-64% vs A36)',
            "Unit Cost (W/M/B): $19.60 / $14.20 / $9.90",
            "Cont. Air Temp: 1,050 - 1,550 C (No W!)",
            "Oxidation @ 1200 C: 0.03 mg/cm2 (glaze)",
            "Cost / 100 C >500 C: $1.78 Mid (BEST)",
            "K_Ic: 12.0 - 18.5 MPa*m^0.5 (27x WOF)",
        ],
        "layers": [
            ("#059669", "Self-Healing SiC/Al2O3 + La/Ce Hot Face"),
            ("#10b981", "Woven 96-99% SiO2 + SiC Braid (Zero Ox.)"),
            ("#6ee7b7", "Slag-Basalt Crack-Arrest Structural Back"),
        ],
    },
    {
        "x": 50.5, "w": 23.8, "fc": "#fffbeb", "ec": "#d97706", "hdr": "#92400e",
        "title": "TIER M+ — ENCAP. LIGHT-W (10%)",
        "sub": "Optional Extreme Wear / Thermal Mass",
        "specs": [
            '12"x12"x1/4": 2.51 kg (-46% vs A36)',
            "Unit Cost (W/M/B): $34.80 / $26.90 / $20.40",
            "Cont. Air Temp: 1,100 - 1,500 C (sealed)",
            "Hermetic 99% TD Shell: -99% W oxidation",
            "Hardness: 1,850 - 2,350 HV (15-23x wear)",
            "Constraint: Breach exposes W >550 C air",
        ],
        "layers": [
            ("#b45309", "Hermetic Ion-Peened SiC/Al2O3 Barrier"),
            ("#d97706", "Encapsulated 8-12 vol% W/WC Core Phase"),
            ("#fcd34d", "Woven SiO2/SiC + Slag-Basalt Support"),
        ],
    },
    {
        "x": 75.5, "w": 24.0, "fc": "#f5f3ff", "ec": "#6d28d9", "hdr": "#4c1d95",
        "title": "TIER P — GRADED-Z RADIATION",
        "sub": "Full 20 g/cm2 Civilian Shield",
        "specs": [
            '12"x12"x1.2": 18.58 kg (20.0 g/cm2)',
            "Unit Cost (W/M/B): $265 / $210 / $162",
            "Mixed-Field Attenuation: 3.41 - 4.34x",
            "Cont. Refractory Temp: 1,200 - 1,600 C",
            "Piano-Key 2.0% Gd + B-10 + WB4 + La/Ce",
            "Ion-Peened 99% TD: 0.85% pinhole leak",
        ],
        "layers": [
            ("#6d28d9", "Outer L1: Low-Z H/B Moderator (-10.7x brem)"),
            ("#7c3aed", "Mid L2: B-10 + 2.0% Gd Piano-Key Capture"),
            ("#c4b5fd", "Inner L3: WB4/W + La/Ce Gamma Trap"),
        ],
    },
]

for t in tiers:
    ax0.add_patch(patches.FancyBboxPatch((t["x"], 0.8), t["w"], 36.2,
                  boxstyle="round,pad=0.35", fc=t["fc"], ec=t["ec"], lw=1.8))
    ax0.add_patch(patches.FancyBboxPatch((t["x"] + 0.4, 31.3), t["w"] - 0.8, 5.2,
                  boxstyle="round,pad=0.2", fc=t["hdr"], ec=t["hdr"]))
    ax0.text(t["x"] + t["w"]/2, 34.8, t["title"], color="#ffffff", fontsize=8.8, fontweight="bold", ha="center", va="center")
    ax0.text(t["x"] + t["w"]/2, 32.4, t["sub"], color="#e2e8f0", fontsize=7.3, ha="center", va="center")
    ly_top, lh = 29.8, 3.2
    for idx, (col, lbl) in enumerate(t["layers"]):
        y0 = ly_top - (idx + 1) * lh - idx * 0.45
        ax0.add_patch(patches.Rectangle((t["x"] + 0.9, y0), t["w"] - 1.8, lh, fc=col, ec="#1e293b", lw=0.7))
        ax0.text(t["x"] + t["w"]/2, y0 + lh/2, lbl, color="#0f172a" if idx == 2 else "#ffffff",
                 fontsize=6.4, fontweight="bold", ha="center", va="center")
    ax0.text(t["x"] + 0.9, 17.8, "\n".join(t["specs"]), color="#0f172a", fontsize=7.1,
             va="top", linespacing=1.45, family="monospace")

ax1 = fig.add_subplot(gs[1, 0])
b1_panels = [p for p in sim["sim_B1_panel_vs_steel"]["panels"] if p["id"] != "TIER_P_RADIATION_SHIELD"]
short_names = ["A36\nSteel", "AR500\nWear", "304\nStainless", "Tier C\nBasalt", "Tier M\nSiO2/SiC", "Tier M+\nLight-W"]
costs_m = [p["cost_usd_wmb"][1] for p in b1_panels]
costs_err_low = [p["cost_usd_wmb"][1] - p["cost_usd_wmb"][2] for p in b1_panels]
costs_err_hi = [p["cost_usd_wmb"][0] - p["cost_usd_wmb"][1] for p in b1_panels]
masses = [p["mass_kg"] for p in b1_panels]
x = np.arange(len(short_names))
w = 0.40
bar_cols = ["#64748b", "#475569", "#94a3b8", "#2563eb", "#059669", "#d97706"]
ax1.bar(x - w/2, costs_m, width=w, color=bar_cols, edgecolor="#0f172a", lw=0.7)
ax1.errorbar(x - w/2, costs_m, yerr=[costs_err_low, costs_err_hi], fmt="none", ecolor="#0f172a", capsize=3, lw=1.1)
ax1.set_ylabel('Unit Cost ($ / 12"x12"x1/4" tile)', fontsize=8.4, fontweight="bold", color="#0f2942")
ax1.set_ylim(0, 54)
ax1.set_xticks(x)
ax1.set_xticklabels(short_names, fontsize=7.5)
ax1.set_title('sim_B1: 12"x12"x1/4" Cost (Solid) & Mass (Hatched)', fontsize=9.2, fontweight="bold", color="#0f2942", pad=8)
ax1.grid(axis="y", ls="--", alpha=0.35)
ax1b = ax1.twinx()
ax1b.bar(x + w/2, masses, width=w, color="#cbd5e1", edgecolor="#334155", hatch="///", lw=0.7, alpha=0.85)
ax1b.set_ylabel("Panel Mass (kg)", fontsize=8.4, fontweight="bold", color="#334155")
ax1b.set_ylim(0, 6.2)
for xi, cm, ch in zip(x - w/2, costs_m, [p["cost_usd_wmb"][0] for p in b1_panels]):
    ax1.text(xi, ch + 1.0, f"${cm:.1f}", ha="center", va="bottom", fontsize=6.7, fontweight="bold", color="#0f172a")
for xi, mk in zip(x + w/2, masses):
    ax1b.text(xi, mk + 0.14, f"{mk:.2f}kg", ha="center", va="bottom", fontsize=6.4, color="#334155")

ax2 = fig.add_subplot(gs[1, 1])
b2_names = ["Bare W\n(Unencap.)", "Tier M+\n(Encap. W)", "Tier M\n(SiO2/SiC)"]
ox1200_m = [340.0, 1.10, 0.03]
x2 = np.arange(len(b2_names))
ax2.bar(x2, ox1200_m, width=0.52, color=["#dc2626", "#d97706", "#059669"], edgecolor="#0f172a", lw=0.8)
ax2.set_yscale("log")
ax2.set_ylim(0.005, 1600)
ax2.set_xticks(x2)
ax2.set_xticklabels(b2_names, fontsize=8.2, fontweight="bold")
ax2.set_ylabel("100h Air Oxidation Loss @ 1,200 C (mg/cm2, log)", fontsize=8.0, fontweight="bold", color="#0f2942")
ax2.set_title("sim_B2: 1,200 C Air Oxidation (Zero-W SiO2/SiC Wins)", fontsize=9.2, fontweight="bold", color="#0f2942", pad=8)
ax2.grid(axis="y", which="both", ls="--", alpha=0.35)
for xi, val, lb in zip(x2, ox1200_m, ["340 mg/cm2\n(WO3 burn-off)", "1.10 mg/cm2\n(-99.7% sealed)", "0.03 mg/cm2\n(SiO2 glaze!)"]):
    ax2.text(xi, val * 1.45, lb, ha="center", va="bottom", fontsize=7.3, fontweight="bold", color="#0f172a")
ax2.text(0.97, 0.95, "Cost / 100 C >500 C (Mid):\nTier M SiO2/SiC: $1.78 (BEST)\nTier M+ Light-W: $3.16\nTier C Basalt: $3.08 (820 C cap)",
         transform=ax2.transAxes, fontsize=7.0, va="top", ha="right",
         bbox=dict(boxstyle="round,pad=0.35", fc="#f8fafc", ec="#94a3b8"))

ax3 = fig.add_subplot(gs[1, 2])
b4_tiers = sim["sim_B4_civilian_tiers_economics"]["tiers"]
t_labels = [t["tier"] for t in b4_tiers]
eb_m = [t["ebitda_m_yr_wmb"][1] for t in b4_tiers]
eb_lo = [t["ebitda_m_yr_wmb"][1] - t["ebitda_m_yr_wmb"][0] for t in b4_tiers]
eb_hi = [t["ebitda_m_yr_wmb"][2] - t["ebitda_m_yr_wmb"][1] for t in b4_tiers]
pb_m = [t["payback_yr_wmb"][1] for t in b4_tiers]
x3 = np.arange(len(t_labels))
ax3.bar(x3, eb_m, width=0.55, color=["#60a5fa", "#2563eb", "#34d399", "#059669", "#8b5cf6", "#4c1d95"], edgecolor="#0f172a", lw=0.7)
ax3.errorbar(x3, eb_m, yerr=[eb_lo, eb_hi], fmt="none", ecolor="#0f172a", capsize=3, lw=1.1)
ax3.set_xticks(x3)
ax3.set_xticklabels(t_labels, fontsize=8.4, fontweight="bold")
ax3.set_ylabel("Annual EBITDA ($M/yr, Mid w/ W-B)", fontsize=8.2, fontweight="bold", color="#0f2942")
ax3.set_ylim(0, 215)
ax3.set_title("sim_B4: Civilian C1-P2 EBITDA & Mid Payback ($0 Syldrun)", fontsize=9.1, fontweight="bold", color="#0f2942", pad=8)
ax3.grid(axis="y", ls="--", alpha=0.35)
for xi, ebm, pbm, eb_top in zip(x3, eb_m, pb_m, [t["ebitda_m_yr_wmb"][2] for t in b4_tiers]):
    ax3.text(xi, eb_top + 4.5, f"${ebm:.1f}M\n({pbm:.2f}y)", ha="center", va="bottom", fontsize=6.9, fontweight="bold", color="#0f172a")

out_png = os.path.join(RUN, "BASALT-SILICA-CERAMIC-STACK-SCHEMATIC-2026-12-26.png")
plt.savefig(out_png, dpi=200)
os.chmod(out_png, 0o600)
print("SCHEMATIC_WRITTEN:", out_png)

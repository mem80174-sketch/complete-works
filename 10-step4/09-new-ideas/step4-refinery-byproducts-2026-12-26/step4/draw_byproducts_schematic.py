#!/usr/bin/env python3
"""Render clean CAD Process Schematic for the project Refinery Byproducts Recovery Line (Dec 26, 2026)."""
import os, json
os.umask(0o077)
import matplotlib
matplotlib.use("Agg")
matplotlib.rcParams["text.parse_math"] = False
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

RUN = "/workspace/legal/09-new-ideas/step4-refinery-byproducts-2026-12-26"
SIM = json.load(open(os.path.join(RUN, "step4", "SIM-RESULTS.json")))["sims"]
B1 = SIM["sim_B1"]["cases"]["middle"]
B2 = SIM["sim_B2"]["cases"]["middle"]
B3 = SIM["sim_B3"]["cases"]["middle"]
B4 = SIM["sim_B4"]["cases"]["middle"]
B5 = SIM["sim_B5"]
D = "$"

fig, ax = plt.subplots(figsize=(16.5, 9.6), dpi=180)
ax.set_xlim(0, 100)
ax.set_ylim(0, 62)
ax.axis("off")
fig.patch.set_facecolor("#ffffff")

ax.add_patch(FancyBboxPatch((1.0, 56.2), 98.0, 4.8, boxstyle="round,pad=0.3,rounding_size=0.6",
                            facecolor="#0f2942", edgecolor="#0f2942", lw=1.2))
ax.text(50.0, 59.3, "REFINERY BYPRODUCTS RECOVERY LINE  |  150k bpd V3 SAWTOOTH & ELECTRIC-MESH CASCADE",
        color="white", fontsize=13.5, fontweight="bold", ha="center", va="center")
ax.text(50.0, 57.2, "  |  Dec 26, 2026  |  Strict Mass/Energy/H2SO4 Conservation  |  Zero Double-Counting  |  Middle Case Shown (W/M/B in Report)",
        color="#cbd5e1", fontsize=8.8, ha="center", va="center")

def box(x, y, w, h, title, lines, fc="#f8fafc", ec="#1e3a5f", title_bg=None, title_color="#0f2942", fs=7.8, tfs=8.8):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.25,rounding_size=0.6",
                                facecolor=fc, edgecolor=ec, lw=1.4))
    if title_bg:
        th = 2.6
        ax.add_patch(FancyBboxPatch((x, y + h - th), w, th, boxstyle="round,pad=0.25,rounding_size=0.6",
                                    facecolor=title_bg, edgecolor=ec, lw=1.1))
        ax.text(x + w/2, y + h - th/2, title, color="white", fontsize=tfs, fontweight="bold", ha="center", va="center")
        top_y = y + h - th - 1.15
    else:
        ax.text(x + w/2, y + h - 1.25, title, color=title_color, fontsize=tfs, fontweight="bold", ha="center", va="center")
        top_y = y + h - 2.65
    step = (top_y - (y + 0.5)) / max(len(lines), 1)
    for i, ln in enumerate(lines):
        ax.text(x + 0.7, top_y - i * step, ln, color="#1e293b", fontsize=fs, ha="left", va="center")

def arrow(x1, y1, x2, y2, color="#334155", label="", lx=None, ly=None, rad=0.0, lw=1.6, ls="-"):
    p = FancyArrowPatch((x1, y1), (x2, y2),
                        connectionstyle=f"arc3,rad={rad}",
                        arrowstyle="-|>,head_length=6.5,head_width=3.8",
                        color=color, lw=lw, linestyle=ls)
    ax.add_patch(p)
    if label:
        mx = lx if lx is not None else (x1 + x2) / 2
        my = ly if ly is not None else (y1 + y2) / 2
        ax.text(mx, my, label, color=color, fontsize=7.2, fontweight="bold", ha="center", va="center",
                bbox=dict(boxstyle="round,pad=0.18", fc="white", ec=color, lw=0.7, alpha=0.95))

box(1.5, 16.5, 21.0, 37.5,
    "CORE REFINERY (150k bpd)",
    [
        "V3 Hybrid Sawtooth OR",
        "Electric-Mesh Cascade",
        f"(M2 Base: {D}148.9M/yr)",
        "",
        "4 Clean Output Feeds:",
        "1) 80% Aromatic Decant Oil",
        f"   ({B1['aromatic_feed_t_yr']:,.0f} t/yr -> Route A)",
        "2) 8% Disjoint Decant Oil",
        f"   ({B2['disjoint_decant_oil_feed_t_yr']:,.0f} t/yr -> Route B)",
        "3) Dual-Door V/Ni Metals:",
        "   25% Front Brine/Mesh",
        "   75% Back Resid/Ash",
        "4) Spent FCC E-Cat:",
        f"   {B4['spent_ecat_t_yr']:,.0f} t/yr (2.2% REO)",
        "",
        "12% Aromatic Pool Buffer",
        "(0% Carbon Overlap!)",
    ],
    fc="#eff6ff", ec="#1d4ed8", title_bg="#1d4ed8", fs=7.7, tfs=9.0)

box(28.5, 43.2, 27.5, 10.8,
    "STOP-POINT P1a: CALCINED NEEDLE COKE ()",
    [
        f"Delayed Coker + Calciner (38% yield): {B1['calcined_needle_coke_total_t_yr']:,.0f} t/yr",
        f"Modular Choice: Sell 100% raw ({D}2,100/t) -> {D}39.0M/yr EBITDA",
        f"OR Route 50% ({B1['nc_diverted_to_graphite_t_yr']:,.0f} t/yr) to EV Graphite + 50% Direct",
        f"Links to #451 coal-tar needle coke  |  CapEx {D}42.0M  |  1.08 yr",
    ],
    fc="#fefce8", ec="#b45309", title_bg="#b45309", fs=7.3, tfs=8.0)

box(61.5, 43.2, 37.0, 10.8,
    "MODULE 1 (HOILGRAPH26): EV SYNTHETIC GRAPHITE",
    [
        f"Inductive/Acheson (2,900 C, 6.8 kWh/kg = {B1['graphitization_avg_mwe']} MWe < FCC WHR)",
        f"Output: {B1['ev_anode_graphite_t_yr']:,.0f} t/yr (>99.97% C) + {B1['recarburizer_fines_t_yr']:,.0f} t/yr fines",
        f"Incremental EBITDA (excl. 45X): +{D}{B1['incremental_graphite_ebitda_excl_45x_musd_yr']}M/yr (forgone coke deducted)",
        f"IRA Sec. 45X Domestic Bonus: +{D}{B1['ira_45x_domestic_credit_musd_yr']}M/yr  |  Skid CapEx {D}35.0M",
    ],
    fc="#fff7ed", ec="#c2410c", title_bg="#c2410c", fs=7.3, tfs=8.2)

box(28.5, 30.8, 70.0, 10.2,
    "MODULE 2 (HOILPCF26): PITCH-BASED CARBON FIBER (HM / UHM) - DISJOINT 8% CARBON POOL",
    [
        f"Clean Decant Oil ({B2['disjoint_decant_oil_feed_t_yr']:,.0f} t/yr) -> Mesophase Pitch ({B2['mesophase_pitch_t_yr']:,.0f} t/yr) -> Melt-Spin -> Stabilize -> Carbonize (30 kWh/kg)",
        f"Output: {B2['finished_pitch_cf_t_yr']:,.0f} t/yr HM/UHM Fiber (580 GPa, 700 W/m-K)  |  Non-mesophase ({B2['returned_heavy_fraction_t_yr']:,.0f} t/yr) -> fuel pool",
        f"Standalone EBITDA: +{D}{B2['standalone_ebitda_musd_yr']}M/yr ({D}38/kg)  |  CapEx: {D}{B2['capex_musd']}M  |  Payback: {B2['payback_yr']} yr  |  0% overlap with Graphite",
    ],
    fc="#f0fdf4", ec="#15803d", title_bg="#15803d", fs=7.6, tfs=8.4)

box(28.5, 18.4, 70.0, 10.2,
    "MODULE 3 (HOILVNI26): DUAL-DOOR VANADIUM (V2O5) & NICKEL (NiSO4.6H2O) RECOVERY",
    [
        "Crude Feed (110 ppm V, 45 ppm Ni): 25% Front Brine/Mesh + 55.5% Back Resid/Ash -> 80.5% raw capture -> 85% leach recovery",
        f"Battery-Grade Output: {B3['v2o5_battery_grade_t_yr']:,.1f} t/yr V2O5 (99.5%, flow batteries/steel) + {B3['niso4_6h2o_battery_grade_t_yr']:,.1f} t/yr NiSO4.6H2O (cathodes)",
        f"Acid Used: {B3['vni_h2so4_demand_t_yr']:,.0f} t/yr H2SO4 (100% on-site, {D}0 external)  |  EBITDA: +{D}{B3['standalone_ebitda_musd_yr']}M/yr  |  CapEx: {D}{B3['capex_musd']}M ({B3['payback_yr']} yr)",
    ],
    fc="#faf5ff", ec="#7e22ce", title_bg="#7e22ce", fs=7.6, tfs=8.4)

box(28.5, 6.0, 70.0, 10.2,
    "MODULE 4 (HOILLACE26): SPENT FCC E-CAT LANTHANUM (La2O3) & CERIUM (CeO2) + ZERO-LANDFILL SCM",
    [
        f"Spent E-Cat ({B4['spent_ecat_t_yr']:,.0f} t/yr, 2.2% REO) -> Shared On-Site H2SO4 Leach ({B4['lace_h2so4_demand_t_yr']:,.0f} t/yr) -> 600 C Ceramic Nanofilter (HOILNANO26)",
        f"Output: {B4['la2o3_recovered_t_yr']:.1f} t/yr La2O3 + {B4['ceo2_recovered_t_yr']:.1f} t/yr CeO2 ({B4['total_reo_recovered_t_yr']:.1f} t/yr REO) + {B4['detoxified_scm_pozzolan_t_yr']:,.0f} t/yr Clean SCM Pozzolan",
        f"Honest Critical-Mineral + Landfill-Avoidance Bonus: +{D}{B4['standalone_ebitda_musd_yr']:.2f}M/yr  |  CapEx: {D}{B4['capex_musd']}M ({B4['payback_yr']} yr)  |  0 t/yr external acid",
    ],
    fc="#fdf2f8", ec="#be185d", title_bg="#be185d", fs=7.6, tfs=8.4)

box(1.5, 1.2, 21.0, 13.5,
    "SHARED CLOSED-LOOP UTILITIES",
    [
        "On-Site H2S -> H2SO4 Loop:",
        f"  Leach Pool: {B3['onsite_h2so4_leach_pool_t_yr']:,.0f} t/yr",
        f"  Used (B3+B4): {B4['combined_b3_b4_onsite_acid_t_yr']:,.0f} t/yr",
        "  External Acid: 0 t/yr!",
        "600 C SiC-Al2O3-ZrO2",
        "  Nanofilter (HOILNANO26)",
        "FCC WHR / Hexformer Bus:",
        f"  {B1['fcc_whr_available_mwe']} MWe (powers B1!)",
    ],
    fc="#ecfeff", ec="#0e7490", title_bg="#0e7490", fs=7.4, tfs=8.2)

ax.add_patch(FancyBboxPatch((28.5, 1.2), 70.0, 3.4, boxstyle="round,pad=0.2,rounding_size=0.5",
                            facecolor="#0f172a", edgecolor="#0f172a", lw=1.0))
s4m = B5["standalone_4_modules_summary"]["middle"]
p2m = B5["reconciled_v3_tiers"]["P2"]
ax.text(63.5, 3.45,
        f"ALL 4 BYPRODUCT MODULES COMBINED (Middle, excl. 45X):  CapEx {D}{s4m['total_4_byproduct_modules_capex_musd']}M  |  EBITDA +{D}{s4m['total_4_byproduct_modules_ebitda_excl_45x_musd_yr']}M/yr  |  Payback {s4m['total_4_byproduct_modules_payback_excl_45x_yr']} yr",
        color="#38bdf8", fontsize=8.4, fontweight="bold", ha="center", va="center")
ax.text(63.5, 1.95,
        f"Reconciled V3 Tier P2 (M2 + 4 Modules + 45Q/Power Park):  CapEx {D}{p2m['capex_wmb_musd']['middle']}M  |  EBITDA {D}{p2m['ebitda_wmb_musd_yr']['middle']}M/yr  |  Net vs V3 Placeholder: +{D}{p2m['delta_vs_v3_ebitda_musd_yr']['middle']}M/yr (0% Double-Count)",
        color="#e2e8f0", fontsize=7.9, ha="center", va="center")

arrow(22.7, 48.5, 28.3, 48.5, color="#b45309", label="80% Decant", lx=25.5, ly=50.3)
arrow(56.2, 48.5, 61.3, 48.5, color="#c2410c", label="50% Coke", lx=58.7, ly=50.3)
arrow(22.7, 36.0, 28.3, 36.0, color="#15803d", label="8% Disjoint", lx=25.5, ly=37.8)
arrow(22.7, 23.5, 28.3, 23.5, color="#7e22ce", label="25/75 V/Ni", lx=25.5, ly=25.3)
arrow(22.7, 18.0, 28.3, 12.2, color="#be185d", label="E-Cat", lx=25.5, ly=16.5)
arrow(22.7, 9.8, 28.3, 9.8, color="#0e7490", label="H2SO4+Filter", lx=25.5, ly=8.0, ls="--")
arrow(22.7, 12.8, 28.3, 20.5, color="#0e7490", ls="--")

out_png = os.path.join(RUN, "REFINERY-BYPRODUCTS-SCHEMATIC-2026-12-26.png")
plt.tight_layout(pad=0.2)
plt.savefig(out_png, dpi=180)
os.chmod(out_png, 0o600)
print("SCHEMATIC_SAVED:", out_png)
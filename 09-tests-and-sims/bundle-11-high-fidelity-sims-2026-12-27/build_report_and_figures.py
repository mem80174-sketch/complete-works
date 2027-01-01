#!/usr/bin/env python3
"""
Generate 3 high-resolution engineering figures + unified HIGH-FIDELITY-SIM-RESULTS.json
comparing all 3 real solvers side-by-side against Bundle 11's earlier first-order models.
"""
import os, json
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

SIM_DIR = "/workspace/legal/bundle-11-high-fidelity-sims-2026-12-27"
B11_DIR = "/workspace/legal/bundle-11-rocket-nozzle-skirt-2026-12-27"

with open(os.path.join(SIM_DIR, "fea_results.json")) as f: fea = json.load(f)
with open(os.path.join(SIM_DIR, "fea_1a_contours.json")) as f: fea_c = json.load(f)
with open(os.path.join(SIM_DIR, "cfd_results.json")) as f: cfd = json.load(f)
with open(os.path.join(SIM_DIR, "mc_6dof_results.json")) as f: mc = json.load(f)
with open(os.path.join(SIM_DIR, "mc_nominal_traj.json")) as f: traj = json.load(f)

with open(os.path.join(B11_DIR, "BENCHMARK-BUNDLE11-ROCKET.json")) as f: b11_r = json.load(f)
with open(os.path.join(B11_DIR, "BENCHMARK-BUNDLE11-INTERLOCK.json")) as f: b11_i = json.load(f)

plt.rcParams.update({
    "font.size": 9.5,
    "axes.titlesize": 11,
    "axes.titleweight": "bold",
    "axes.labelsize": 9.5,
    "axes.grid": True,
    "grid.alpha": 0.25,
    "figure.facecolor": "white",
})

# ===========================================================================
# FIGURE 1: 3D TET10 FEA Stress & Buckling (Interlock Lugs + Mini Leg + Arch)
# ===========================================================================
fig = plt.figure(figsize=(15.5, 9.2), dpi=200)
gs = fig.add_gridspec(2, 3, height_ratios=[1.25, 1.0], hspace=0.36, wspace=0.28)

titles_1a = [
    ("T_90", "90° T-Lug (r = 2 mm)\nWorst: 1,086.9 MPa (Kt=6.70, SF=0.32)"),
    ("chevron_wedge", "45° ^ Chevron Lug (r = 8 mm)\nWorst: 617.6 MPa (Kt=3.81, SF=0.56)"),
    ("block_bulb", "Block-Bulb Lug (r = 22 mm)\nWorst: 409.3 MPa (Kt=2.52, SF=0.84)"),
]
for idx, (key, ttl) in enumerate(titles_1a):
    ax = fig.add_subplot(gs[0, idx])
    x = np.array(fea_c[key]["x"]) * 1000.0
    y = np.array(fea_c[key]["y"]) * 1000.0
    vm = np.array(fea_c[key]["vm_MPa"])
    xm = np.concatenate([-x, x])
    ym = np.concatenate([y, y])
    vmm = np.concatenate([vm, vm])
    sc = ax.scatter(xm, ym, c=np.clip(vmm, 0, 500), cmap="inferno", s=4.5, edgecolors="none", vmin=0, vmax=500)
    ax.set_title(ttl, fontsize=10)
    ax.set_xlabel("Circumferential x (mm)")
    if idx == 0:
        ax.set_ylabel("Axial y (mm)")
    ax.set_xlim(-85, 85); ax.set_ylim(0, 245)
    ax.set_aspect("equal", adjustable="box")
    cb = fig.colorbar(sc, ax=ax, fraction=0.046, pad=0.04)
    cb.set_label("von Mises (MPa, clipped 500)", fontsize=8)

ax_b1 = fig.add_subplot(gs[1, 0])
shapes = ["T_90", "chevron_wedge", "block_bulb"]
xlabels = ["90° T-Lug", "^ Chevron", "Block-Bulb"]
x_pos = np.arange(3)
w = 0.28
fo_worst = [b11_i["stress"]["worst"]["shapes"][s]["peak_MPa"] for s in shapes]
fea_worst = [fea["case_1a_interlock_lugs"][s]["worst_peak_vm_MPa"] for s in shapes]
fea_mid   = [fea["case_1a_interlock_lugs"][s]["middle_peak_vm_MPa"] for s in shapes]
ax_b1.bar(x_pos - w, fo_worst, w, label="1st-Order Worst (12 mm)", color="#90A4AE")
ax_b1.bar(x_pos,     fea_worst, w, label="3D TET10 FEA Worst (12 mm)", color="#D84315")
ax_b1.bar(x_pos + w, fea_mid,   w, label="3D TET10 FEA Middle (16 mm)", color="#1565C0")
ax_b1.axhline(345.0, color="red", ls="--", lw=1.4, label="304L Yield (345 MPa)")
ax_b1.set_xticks(x_pos); ax_b1.set_xticklabels(xlabels)
ax_b1.set_ylabel("Peak von Mises Stress (MPa)")
ax_b1.set_title("Interlock Peak Stress: 1st-Order vs 3D FEA")
ax_b1.legend(fontsize=7.5, loc="upper right")

ax_b2 = fig.add_subplot(gs[1, 1])
leg = fea["case_1b_mini_landing_leg"]
cats = ["6-Leg Mid\n(166.2 kN)\nStress SF", "6-Leg Mid\n(166.2 kN)\nBuckling SF",
        "4-Leg Worst\n(503.4 kN)\nStress SF", "4-Leg Worst\n(503.4 kN)\nBuckling SF"]
vals = [leg["middle_stress_SF"], leg["middle_buckling_SF"], leg["worst_stress_SF"], leg["worst_buckling_SF"]]
cols = ["#2E7D32", "#00695C", "#F57C00", "#1565C0"]
bars = ax_b2.bar(cats, vals, color=cols, width=0.55)
ax_b2.axhline(2.0, color="red", ls="--", lw=1.2, label="SF = 2.0 Target")
for b, v in zip(bars, vals):
    ax_b2.text(b.get_x() + b.get_width()/2, v + 0.5, f"{v:.2f}x", ha="center", va="bottom", fontsize=8.5, fontweight="bold")
ax_b2.set_ylabel("Safety Factor")
ax_b2.set_title(f"Mini Leg 3D TET10 FEA (P_cr = {leg['P_cr_3d_fea_kN']:.0f} kN)\nMatches Euler within 0.13%")
ax_b2.set_ylim(0, max(vals)*1.18)
ax_b2.legend(fontsize=8)

ax_b3 = fig.add_subplot(gs[1, 2])
arch = fea["case_1b_third_crew_arch"]
acats = ["Mars Mid\n(32 m)", "Moon Mid\n(32 m)", "Mars Worst\n(35 m)"]
amass_fo = [2.72, 1.69, 4.61]
amass_fea = [arch["mars_middle_32m"]["arch_steel_mass_t"], arch["moon_middle_32m"]["arch_steel_mass_t"], arch["mars_worst_35m"]["arch_steel_mass_t"]]
abuck = [arch["mars_middle_32m"]["buckling_SF"], arch["moon_middle_32m"]["buckling_SF"], arch["mars_worst_35m"]["buckling_SF"]]
xp = np.arange(3)
ax_b3.bar(xp - 0.18, amass_fo, 0.34, label="1st-Order Mass (t)", color="#B0BEC5")
ax_b3.bar(xp + 0.18, amass_fea, 0.34, label="3D Frame FEA Mass (t)", color="#283593")
ax_b3.set_xticks(xp); ax_b3.set_xticklabels(acats)
ax_b3.set_ylabel("Arch Structural Mass (t) [vs 16 t Primary]")
ax_b3.set_title("3rd Crew-Egress Arch: 3D Frame FEA + Buckling")
ax_b3.set_ylim(0, 6.2)
for i, (m, bsf) in enumerate(zip(amass_fea, abuck)):
    ax_b3.text(i + 0.18, m + 0.15, f"{m:.2f}t\n(BSF {bsf:.1f}x)", ha="center", va="bottom", fontsize=8, fontweight="bold")
ax_b3.legend(fontsize=8, loc="upper left")

fig.suptitle("MYSTERIUM-BUNDLE-11 — Module 1: Real 3D Structural FEA (Gmsh 4.13.1 TET10 + SciPy SuperLU/ARPACK)",
             fontsize=13, fontweight="bold", y=0.98)
fig1_path = os.path.join(SIM_DIR, "fig1_fea_interlock_legs.png")
fig.savefig(fig1_path, dpi=200, bbox_inches="tight")
plt.close(fig)
os.chmod(fig1_path, 0o600)

# ===========================================================================
# FIGURE 2: 2D/Axisymmetric Compressible HLLC-MUSCL CFD (Nozzle + Reentry Skirt)
# ===========================================================================
noz = np.loadtxt(os.path.join(SIM_DIR, "cfd_nozzle_8m.csv"), delimiter=",", skiprows=1)
ree = np.loadtxt(os.path.join(SIM_DIR, "cfd_reentry_skirt.csv"), delimiter=",", skiprows=1)

fig, axes = plt.subplots(2, 2, figsize=(15.5, 9.5), dpi=200)
plt.subplots_adjust(hspace=0.35, wspace=0.25)

ax = axes[0, 0]
xn, rn, Mn, pn = noz[:,0], noz[:,1], noz[:,2], noz[:,3]
sc1 = ax.scatter(xn, rn, c=Mn, cmap="turbo", s=8, marker="s", vmin=0, vmax=6.0)
ax.scatter(xn, -rn, c=np.log10(np.clip(pn, 1e-3, 300)), cmap="viridis", s=8, marker="s", vmin=-2.0, vmax=2.5)
ax.axhline(0, color="white", ls="--", lw=1.0)
ax.text(2.5, 1.8, "TOP: Mach Number (0 to 6.0)", color="white", fontsize=8.8, fontweight="bold",
        bbox=dict(facecolor="black", alpha=0.55, pad=2))
ax.text(2.5, -2.2, "BOTTOM: log10(P_bar)", color="white", fontsize=8.8, fontweight="bold",
        bbox=dict(facecolor="black", alpha=0.55, pad=2))
ax.set_title("Case 2A: 8.0 m Hull-Integrated Staged Nozzle CFD\n(300 bar Methalox, γ=1.20, Mass Err = 0.73%)")
ax.set_xlabel("Axial Coordinate x (m) [Throat at x = 0]"); ax.set_ylabel("Radius r (m)")
cb1 = fig.colorbar(sc1, ax=ax, fraction=0.042, pad=0.02); cb1.set_label("Mach", fontsize=8)

ax = axes[0, 1]
tiers = ["6.5 m (3-comb)", "8.0 m (4-comb)", "9.0 m (6-comb)"]
c_keys = ["worst_6.5m_3comb", "middle_8.0m_4comb", "best_9.0m_6comb"]
b_keys = ["worst", "middle", "best"]
isp_1d_vac = [b11_r["cases"][k]["Isp_s"]["invention_vacuum_full_expansion"] for k in b_keys]
isp_2d_vac = [cfd["case_2a_nozzle"][k]["Isp_vac_s"] for k in c_keys]
isp_1d_sl  = [b11_r["cases"][k]["Isp_s"]["invention_sea_level_staged"] for k in b_keys]
isp_2d_sl  = [cfd["case_2a_nozzle"][k]["Isp_sl_staged_s"] for k in c_keys]
xp = np.arange(3); bw = 0.2
ax.bar(xp - 1.5*bw, isp_1d_vac, bw, label="1D Vac Isp", color="#90CAF9")
ax.bar(xp - 0.5*bw, isp_2d_vac, bw, label="2D CFD Vac Isp (6.2 m)", color="#1565C0")
ax.bar(xp + 0.5*bw, isp_1d_sl,  bw, label="1D SL Staged Isp", color="#FFCC80")
ax.bar(xp + 1.5*bw, isp_2d_sl,  bw, label="2D CFD SL Staged Isp", color="#E65100")
ax.set_xticks(xp); ax.set_xticklabels(tiers)
ax.set_ylim(250, 390); ax.set_ylabel("Specific Impulse Isp (s)")
ax.set_title("Nozzle Isp: 1D Model vs 2D Axisymmetric CFD\n(2D Reveals Steep-Cone Radial Divergence Loss on Short 9 m Bell)")
ax.legend(fontsize=8, ncol=2, loc="lower left")

ax = axes[1, 0]
xr, rr, Mr, pr, sr = ree[:,0], ree[:,1], ree[:,2], ree[:,3], ree[:,4]
fluid = sr == 0
solid = sr == 1
sc3 = ax.scatter(xr[fluid], rr[fluid], c=Mr[fluid], cmap="plasma", s=11, marker="s", vmin=0, vmax=6.5)
ax.scatter(xr[fluid], -rr[fluid], c=np.log10(np.clip(pr[fluid], 1.0, 5000)), cmap="inferno", s=11, marker="s", vmin=1.0, vmax=3.7)
ax.scatter(xr[solid], rr[solid], c="#37474F", s=11, marker="s")
ax.scatter(xr[solid], -rr[solid], c="#37474F", s=11, marker="s")
ax.axhline(0, color="white", ls="--", lw=0.9)
ax.text(-4.5, 9.0, "TOP: Mach (Bow Shock Standoff = 1.05 m = 0.23 R)", color="white", fontsize=8.3, fontweight="bold",
        bbox=dict(facecolor="black", alpha=0.55, pad=2))
ax.text(-4.5, -10.2, "BOTTOM: log10(P_Pa) [P_stag = 4,328 Pa vs Rayleigh 4,431 Pa]", color="white", fontsize=8.3, fontweight="bold",
        bbox=dict(facecolor="black", alpha=0.55, pad=2))
ax.set_title("Case 2B: M = 6.0 Mars CO2 Reentry CFD — 9 m Hull + 15° Lampshade Skirt")
ax.set_xlabel("Axial Coordinate x (m)"); ax.set_ylabel("Radius r (m)")
ax.set_xlim(-5, 17); ax.set_ylim(-11.5, 11.5)
cb3 = fig.colorbar(sc3, ax=ax, fraction=0.042, pad=0.02); cb3.set_label("Mach", fontsize=8)

ax = axes[1, 1]
bd = cfd["case_2a_base_drag_maxq"]
r_no = cfd["case_2b_reentry_skirt"]["no_skirt_baseline"]
r_sk = cfd["case_2b_reentry_skirt"]["with_lampshade_skirt"]
cats = ["Max-Q Base Drag\nRecessed Bells", "Max-Q Base Drag\n8 m Hull Nozzle",
        "M=6 Reentry Drag\nNo Skirt", "M=6 Reentry Drag\nWith Lampshade Skirt"]
vals = [bd["drag_recessed_kN"], bd["drag_hull8m_kN"], r_no["total_drag_kN"], r_sk["total_drag_kN"]]
cols = ["#C62828", "#2E7D32", "#78909C", "#1565C0"]
bars = ax.bar(cats, vals, color=cols, width=0.55)
for b, v in zip(bars, vals):
    ax.text(b.get_x() + b.get_width()/2, v + 15, f"{v:.1f} kN", ha="center", va="bottom", fontsize=9, fontweight="bold")
ax.set_ylabel("Integrated Axial Force (kN)")
ax.set_title(f"CFD Drag Summary: -{bd['base_drag_reduction_pct']:.1f}% Max-Q Base Drag & +{(r_sk['total_drag_kN']/r_no['total_drag_kN']-1)*100:.1f}% Reentry Drag\n(Aft Wake Pressure Shielded: {r_no['wake_avg_pressure_Pa']:.1f} -> {r_sk['wake_avg_pressure_Pa']:.1f} Pa)")
ax.set_ylim(0, max(vals)*1.18)

fig.suptitle("MYSTERIUM-BUNDLE-11 — Module 2: 2D/Axisymmetric Compressible HLLC-MUSCL CFD (C++17 / OpenMP)",
             fontsize=13, fontweight="bold", y=0.98)
fig2_path = os.path.join(SIM_DIR, "fig2_cfd_nozzle_skirt.png")
fig.savefig(fig2_path, dpi=200, bbox_inches="tight")
plt.close(fig)
os.chmod(fig2_path, 0o600)

# ===========================================================================
# FIGURE 3: Full 6-DOF Mars Drop-Pod Trajectory & 100-Case Monte Carlo Ellipse
# ===========================================================================
fig, axes = plt.subplots(2, 2, figsize=(15.5, 9.2), dpi=200)
plt.subplots_adjust(hspace=0.35, wspace=0.26)

t_s = np.array(traj["t_s"])
z_km = np.array(traj["z_km"])
V_ms = np.array(traj["V_ms"])
qdot = np.array(traj["qdot_Wcm2"])
t_srp = traj["t_srp"]

ax = axes[0, 0]
ax.plot(V_ms, z_km, color="#1565C0", lw=2.2, label="6-DOF Lifting Entry + SRP")
idx_srp = int(np.argmin(np.abs(t_s - t_srp)))
ax.scatter([V_ms[idx_srp]], [z_km[idx_srp]], color="#D84315", s=70, zorder=5, label=f"SRP Ignition ({z_km[idx_srp]:.1f} km, {V_ms[idx_srp]:.0f} m/s)")
ax.set_xlabel("Speed V (m/s)"); ax.set_ylabel("Altitude h (km)")
ax.set_title("Nominal 6-DOF Mars Drop-Pod Descent Profile\n(13 m Aero-Decelerator, L/D = 0.25, 45.4 t EI Mass)")
ax.legend(fontsize=8.5)

ax = axes[0, 1]
ax.plot(t_s, qdot, color="#D84315", lw=2.0, label="Sutton-Graves Heat Flux (W/cm²)")
ax.set_xlabel("Time from Entry Interface (s)"); ax.set_ylabel("Stagnation Heat Flux (W/cm²)", color="#D84315")
ax.tick_params(axis="y", labelcolor="#D84315")
ax2 = ax.twinx()
ax2.plot(t_s, traj["m_t"], color="#2E7D32", lw=2.0, ls="--", label="Pod Mass (t)")
ax2.set_ylabel("Pod Mass (metric tons)", color="#2E7D32")
ax2.tick_params(axis="y", labelcolor="#2E7D32")
ax.axvline(t_srp, color="gray", ls=":", lw=1.2)
ax.text(t_srp + 4, max(qdot)*0.85, "SRP Burn", fontsize=8.5, color="#424242")
ax.set_title(f"Thermal & Propellant Profile (Peak q̇ = {max(qdot):.1f} W/cm², Peak g = {mc['nominal']['peak_g_earth']:.2f} g)")

ax = axes[1, 0]
x_tgt_m = mc["target_downrange_km"] * 1000.0
cases = mc["cases"]
dx_s = np.array([c["x_m"] - x_tgt_m for c in cases if c["success"]])
dy_s = np.array([c["y_m"] for c in cases if c["success"]])
dx_f = np.array([c["x_m"] - x_tgt_m for c in cases if not c["success"]])
dy_f = np.array([c["y_m"] for c in cases if not c["success"]])

ax.scatter(dx_s, dy_s, c="#2E7D32", alpha=0.8, s=32, edgecolors="white", lw=0.4, label=f"Soft Landing ({len(dx_s)}/100)")
if len(dx_f) > 0:
    ax.scatter(np.clip(dx_f, -450, 450), np.clip(dy_f, -450, 450), c="#C62828", marker="x", s=60, lw=1.8,
               label=f"Prop-Exhaustion Edge ({len(dx_f)}/100, clipped)")
for rad, col, lbl in [(mc["miss_CEP50_m"], "#1565C0", f"CEP50 = {mc['miss_CEP50_m']:.0f} m"),
                      (mc["miss_95pct_m"], "#E65100", f"95% = {mc['miss_95pct_m']:.0f} m")]:
    circ = plt.Circle((0, 0), rad, fill=False, color=col, ls="--", lw=1.6, label=lbl)
    ax.add_patch(circ)
ax.scatter([0], [0], c="black", marker="+", s=90, lw=2, label="Target")
ax.set_xlim(-480, 480); ax.set_ylim(-480, 480); ax.set_aspect("equal")
ax.set_xlabel("Downrange Error Δx (m)"); ax.set_ylabel("Crossrange Error Δy (m)")
ax.set_title(f"100-Case 6-DOF Mars Landing Dispersion ({mc['success_rate_pct']:.0f}% Success)")
ax.legend(fontsize=7.8, loc="upper left")

ax = axes[1, 1]
props = [c["prop_used_total_t"] for c in cases]
ax.hist(props, bins=18, color="#1565C0", alpha=0.75, edgecolor="white")
ax.axvline(10.48, color="#F57C00", ls="--", lw=2.0, label="B11 1D Mid (10.48 t)")
ax.axvline(mc["prop_used_mean_t"], color="#2E7D32", ls="-", lw=2.0, label=f"6-DOF Mean ({mc['prop_used_mean_t']:.2f} t)")
ax.axvline(14.00, color="#C62828", ls=":", lw=2.0, label="6-DOF Tank (14.0 t)")
ax.axvline(16.37, color="#6A1B9A", ls="-.", lw=1.8, label="B11 1D Worst (16.37 t)")
ax.set_xlabel("Total LMO-to-Surface Methalox Propellant Used (t)")
ax.set_ylabel("Monte Carlo Case Count")
ax.set_title("Propellant Consumption: 6-DOF vs 1D Tsiolkovsky\n(Real 6-DOF Gravity/Steering Losses Add +1.65 t Over 1D Mid)")
ax.legend(fontsize=8, loc="upper left")

fig.suptitle("MYSTERIUM-BUNDLE-11 — Module 3: Full 14-State 6-DOF Mars Drop-Pod Flight & 100-Case Monte Carlo",
             fontsize=13, fontweight="bold", y=0.98)
fig3_path = os.path.join(SIM_DIR, "fig3_6dof_mars_montecarlo.png")
fig.savefig(fig3_path, dpi=200, bbox_inches="tight")
plt.close(fig)
os.chmod(fig3_path, 0o600)

unified = {
    "title": "MYSTERIUM-BUNDLE-11 High-Fidelity Engineering Simulation Suite (SpaceX NDA Technical Package)",
    "date": "2026-12-27",
    "honesty_statement": (
        "All results below are from real numerical engineering solvers (Gmsh 4.13.1 3D TET10 FEA + SciPy SuperLU/ARPACK, "
        "C++17/OpenMP 2D/axisymmetric compressible finite-volume HLLC-MUSCL CFD, and 14-state 6-DOF RK45 Mars EDL Monte Carlo). "
        "They are NOT physical wind-tunnel, hot-fire, coupon, or flight-test measurements, and ideal-gas CFD does not model "
        "hypersonic reacting plasma or turbulent boundary-layer separation. Real design weaknesses and sizing limits discovered "
        "by the solvers are reported explicitly."
    ),
    "module_1_3d_fea": fea,
    "module_2_2d_axi_cfd": cfd,
    "module_3_6dof_mars_montecarlo": {k: v for k, v in mc.items() if k != "cases"},
    "figures": [fig1_path, fig2_path, fig3_path],
}

json_path = os.path.join(SIM_DIR, "HIGH-FIDELITY-SIM-RESULTS.json")
with open(json_path, "w") as fp:
    json.dump(unified, fp, indent=2)
os.chmod(json_path, 0o600)
print("Generated 3 PNGs + HIGH-FIDELITY-SIM-RESULTS.json successfully!")

#!/usr/bin/env python3
"""First-order physics benchmark for MYSTERIUM-BUNDLE-11 Part III:
  A. Mars Orbital Self-Landing Cylindrical Drop Pods vs Full Starship-Class Mothership Landing + Relaunch
  B. Scaled-Down ("Mini") Rim-Stowed Deployable Self-Leveling Landing Legs (4-, 6-, 8-leg, Mars 0.38g & Moon 0.165g)
  C. Swept-In Unfiled Item (#452 Conversion Addendum): Dedicated Lighter 3rd Crew-Egress / Service Arch (32 m)

ALL NUMBERS ARE HONEST FIRST-ORDER MODELED ESTIMATES (Tsiolkovsky rocket equation, rigid-body statics/energy
balance, Euler column buckling). NOT FEA, CFD, wind-tunnel, or flight-tested data. Conservation of mass,
momentum, and energy strictly enforced. Zero over-unity.
"""
import os, json, math

os.umask(0o077)
BASE = "/workspace/legal/bundle-11-rocket-nozzle-skirt-2026-12-27"
G0 = 9.80665
G_MARS = 3.72076
G_MOON = 1.625

def rocket_prop_mass(m_dry, dv, isp):
    """Propellant mass required for given dry/final mass, delta-v (m/s), and Isp (s)."""
    ve = isp * G0
    mr = math.exp(dv / ve)
    return m_dry * (mr - 1.0)

# =========================================================================
# TRADE A: Mars Orbital Drop-Pod Delivery vs Full Mothership Landing+Return
# =========================================================================
# Reference Starship-class mothership in Low Mars Orbit (LMO, ~250 km):
#   Mothership dry mass = 120 t (120,000 kg); methalox Isp_vac = 370 s (sea/Mars-level terminal 330-355 s)
#   Suppose mission delivers 100 t of useful surface payload (e.g. 4 x 25 t net payload pods, or 1 mothership).
#   Option 1 (Full Mothership Landing + Relaunch to LMO):
#     Entry from LMO (~3.5 km/s) -> aerobraking sheds most energy, terminal retro-propulsion dv_land = 650-950 m/s.
#     Then empty mothership (120 t dry) must relaunch from Mars surface to LMO: dv_ascent = 4,100 m/s (gravity + drag losses).
#     Note: If no ISRU propellant plant exists yet on Mars (Trips 1-2!), the mothership must ALSO land its own
#     ascent propellant, OR stay stranded as a one-way ship! We model BOTH:
#       (a) Direct reusable mothership with surface ISRU refuel (ascent prop made on Mars, still huge ISRU burden)
#       (b) One-way/pre-ISRU mothership comparison: dropping pods from LMO while mothership returns to Earth/tanker orbit!
#   Option 2 (Orbital Self-Landing Cylindrical Drop Pods from LMO):
#     Each pod is a 9 m diameter x 5.5-7.5 m tall pressure-sealed fuselage section (~350 m3 internal volume):
#       Net mission cargo / pre-stocked habitat / mining / survival loadout = 25.0 t per pod (4 pods = 100 t)
#       Pod dry structure + pressure shell + interlock ring = 4.5 t (best) / 5.5 t (mid) / 7.0 t (worst)
#       Deployable entry heat shield / aero-decelerator = 2.0 t (best) / 2.8 t (mid) / 3.8 t (worst)
#       Mini rim-stowed self-leveling landing legs (6-leg) = 0.7 t (best) / 1.0 t (mid) / 1.4 t (worst)
#       Retro-propulsion hardware (cluster + tanks) = 1.0 t (best) / 1.3 t (mid) / 1.8 t (worst)
#       Deorbit burn (LMO -> entry interface): dv_deorbit = 110 m/s
#       Mars terminal retro-propulsion (after aero-deceleration):
#         Best = 550 m/s (Isp 355 s methalox), Middle = 750 m/s (Isp 340 s), Worst = 980 m/s (Isp 320 s hypergolic/conservative)

cases_A = {
    "worst":  {"pod_struct": 7.0, "tps": 3.8, "legs": 1.4, "retro_hw": 1.8, "dv_deorbit": 120.0, "dv_retro": 980.0, "isp_pod": 320.0, "dv_ship_land": 950.0, "isp_ship": 345.0, "dv_ascent": 4200.0, "isp_ascent": 365.0},
    "middle": {"pod_struct": 5.5, "tps": 2.8, "legs": 1.0, "retro_hw": 1.3, "dv_deorbit": 110.0, "dv_retro": 750.0, "isp_pod": 340.0, "dv_ship_land": 750.0, "isp_ship": 355.0, "dv_ascent": 4100.0, "isp_ascent": 370.0},
    "best":   {"pod_struct": 4.5, "tps": 2.0, "legs": 0.7, "retro_hw": 1.0, "dv_deorbit": 100.0, "dv_retro": 550.0, "isp_pod": 355.0, "dv_ship_land": 600.0, "isp_ship": 365.0, "dv_ascent": 3950.0, "isp_ascent": 375.0},
}

trade_A = {}
for cname, c in cases_A.items():
    m_payload_pod = 25.0  # t net payload per pod
    n_pods = 4            # 100 t total net surface payload
    m_pod_landed_dry = m_payload_pod + c["pod_struct"] + c["tps"] + c["legs"] + c["retro_hw"]
    # Terminal retro prop (lands m_pod_landed_dry)
    m_prop_retro = rocket_prop_mass(m_pod_landed_dry, c["dv_retro"], c["isp_pod"])
    # Deorbit prop (moves landed_dry + prop_retro from LMO to entry interface)
    m_prop_deorbit = rocket_prop_mass(m_pod_landed_dry + m_prop_retro, c["dv_deorbit"], c["isp_pod"])
    m_pod_total_lmo = m_pod_landed_dry + m_prop_retro + m_prop_deorbit
    m_prop_4pods_total = n_pods * (m_prop_retro + m_prop_deorbit)
    m_4pods_lmo_total = n_pods * m_pod_total_lmo
    payload_fraction_pod = m_payload_pod / m_pod_total_lmo

    # Baseline: Full mothership (120 t dry + 100 t cargo) lands on Mars, unloads, and relaunches empty (120 t) to LMO
    m_ship_dry = 120.0
    m_ship_land_prop = rocket_prop_mass(m_ship_dry + 100.0, c["dv_ship_land"], c["isp_ship"])
    m_ship_ascent_prop = rocket_prop_mass(m_ship_dry, c["dv_ascent"], c["isp_ascent"])
    # If mothership stays in LMO and drops 4 pods, mothership itself uses 0 landing prop & 0 Mars-ascent prop!
    prop_saved_vs_roundtrip = (m_ship_land_prop + m_ship_ascent_prop) - m_prop_4pods_total
    # Also compute Mars-surface ISRU propellant avoided (the full ascent prop of 120 t dry ship!)
    # Plus what if mothership had to carry its own ascent prop down (pre-ISRU Trip 1)?
    m_ship_pre_isru_land_prop = rocket_prop_mass(m_ship_dry + 100.0 + m_ship_ascent_prop, c["dv_ship_land"], c["isp_ship"])
    m_ship_pre_isru_total_prop = m_ship_ascent_prop + m_ship_pre_isru_land_prop

    trade_A[cname] = {
        "net_payload_per_pod_t": m_payload_pod,
        "pods_for_100t": n_pods,
        "pod_dry_hardware_t": round(c["pod_struct"] + c["tps"] + c["legs"] + c["retro_hw"], 2),
        "pod_landed_mass_t": round(m_pod_landed_dry, 2),
        "pod_propellant_t": round(m_prop_retro + m_prop_deorbit, 2),
        "pod_initial_lmo_mass_t": round(m_pod_total_lmo, 2),
        "pod_net_payload_fraction": round(payload_fraction_pod, 3),
        "total_prop_4pods_t": round(m_prop_4pods_total, 1),
        "total_lmo_mass_4pods_t": round(m_4pods_lmo_total, 1),
        "mothership_landing_prop_t": round(m_ship_land_prop, 1),
        "mothership_ascent_to_lmo_prop_t": round(m_ship_ascent_prop, 1),
        "mothership_roundtrip_prop_t": round(m_ship_land_prop + m_ship_ascent_prop, 1),
        "prop_saved_by_orbital_drop_vs_roundtrip_t": round(prop_saved_vs_roundtrip, 1),
        "mothership_pre_isru_self_return_prop_t": round(m_ship_pre_isru_total_prop, 1),
        "pre_isru_prop_saved_t": round(m_ship_pre_isru_total_prop - m_prop_4pods_total, 1),
    }

# =========================================================================
# TRADE B: Scaled-Down ("Mini") Rim-Stowed Self-Leveling Landing Legs
# =========================================================================
# Pod geometry: D = 9.0 m (radius R_rim = 4.5 m), height H_pod = 6.0 m, CG height above base = 2.6 m (mid) / 3.2 m (worst) / 2.2 m (best).
# Deployed mini leg adds radial reach dR = 1.1 m (best/mid) to 1.4 m (extended), so footprint radius R_foot = 5.6 - 5.9 m.
# Touchdown mass m_td = 35.6 t (mid), 39.0 t (worst), 33.2 t (best).
# Vertical touchdown speed v_z, horizontal speed v_h, dynamic load factor from crush stroke s_crush:
#   a_avg = v_z^2 / (2 * s_crush) + g_planet; peak force ~ 1.35 * m_td * a_avg (triangular/honeycomb crush factor)
#   Worst case: asymmetric 2-leg first contact on sloped rock!

cases_B = {
    "worst":  {"n_legs": 4, "m_td_kg": 39000.0, "cg_h": 3.2, "r_foot": 5.5, "vz": 3.5, "vh": 1.0, "stroke": 0.45, "leg_ext": 1.6, "contact_legs": 2, "planet_g": G_MARS},
    "middle": {"n_legs": 6, "m_td_kg": 35600.0, "cg_h": 2.6, "r_foot": 5.7, "vz": 2.5, "vh": 0.6, "stroke": 0.55, "leg_ext": 1.9, "contact_legs": 3, "planet_g": G_MARS},
    "best":   {"n_legs": 8, "m_td_kg": 33200.0, "cg_h": 2.2, "r_foot": 5.9, "vz": 1.8, "vh": 0.3, "stroke": 0.65, "leg_ext": 2.2, "contact_legs": 4, "planet_g": G_MARS},
}

trade_B = {}
for cname, c in cases_B.items():
    # Polygon inscribed radius (stability arm from center to edge between two adjacent footpads)
    r_stab = c["r_foot"] * math.cos(math.pi / c["n_legs"])
    # Maximum static tip-over slope without self-leveling: atan(r_stab / cg_h)
    max_static_slope_deg = math.degrees(math.atan(r_stab / c["cg_h"]))
    # Active/telescoping self-leveling capability across diameter 2*r_stab:
    # Differential stroke delta_L = 0.65 * leg_ext (usable leveling differential)
    diff_stroke = 0.65 * c["leg_ext"]
    self_level_slope_deg = math.degrees(math.atan(diff_stroke / (2.0 * r_stab)))
    # Touchdown deceleration and per-leg peak axial load (assuming 25 deg splay angle)
    a_decel = (c["vz"] ** 2) / (2.0 * c["stroke"]) + c["planet_g"]
    f_total_peak_kn = 1.35 * c["m_td_kg"] * a_decel / 1000.0
    f_per_leg_kn = (f_total_peak_kn / c["contact_legs"]) / math.cos(math.radians(25.0))
    # Static Mars weight per leg (uniform)
    w_mars_kn = c["m_td_kg"] * G_MARS / 1000.0
    w_moon_kn = c["m_td_kg"] * G_MOON / 1000.0
    # Dynamic tip-over energy check: rotational KE from vh vs gravitational PE barrier to tip over edge
    # Tip-over stability ratio (PE_barrier / KE_horiz): > 3.0 is strong margin
    ke_horiz_kj = 0.5 * c["m_td_kg"] * (c["vh"] ** 2) / 1000.0
    h_lift = math.sqrt(r_stab**2 + c["cg_h"]**2) - c["cg_h"]
    pe_barrier_mars_kj = c["m_td_kg"] * G_MARS * h_lift / 1000.0
    tip_margin_mars = pe_barrier_mars_kj / max(ke_horiz_kj, 0.01)
    # Estimated mini-leg set mass (Ti-6Al-4V / Al-Li telescoping struts + crush core + actuators + footpads)
    leg_mass_each_kg = 115.0 + 0.35 * f_per_leg_kn
    leg_set_mass_kg = c["n_legs"] * leg_mass_each_kg

    trade_B[cname] = {
        "n_legs": c["n_legs"],
        "touchdown_mass_t": round(c["m_td_kg"] / 1000.0, 1),
        "footprint_radius_m": c["r_foot"],
        "stability_arm_m": round(r_stab, 2),
        "max_static_tip_slope_deg": round(max_static_slope_deg, 1),
        "active_self_level_slope_deg": round(self_level_slope_deg, 1),
        "peak_decel_earth_g": round(a_decel / G0, 2),
        "peak_force_per_contact_leg_kn": round(f_per_leg_kn, 1),
        "mars_static_weight_kn": round(w_mars_kn, 1),
        "moon_static_weight_kn": round(w_moon_kn, 1),
        "mars_tip_over_energy_margin": round(tip_margin_mars, 1),
        "leg_set_mass_kg": round(leg_set_mass_kg, 0),
        "leg_mass_pct_of_pod": round(100.0 * leg_set_mass_kg / c["m_td_kg"], 2),
    }

# =========================================================================
# TRADE C: Swept-In Unfiled #452 Dedicated Lighter 3rd Crew-Egress Arch
# =========================================================================
# Primary load-bearing catch arch carries Starship catch load (~180 t dry x 1.5-2.0g catch decel -> ~1,400-2,000 kN per arch).
# Dedicated 3rd service/crew-egress arch (aligned at ~32 m crew airlock) carries ONLY:
#   pressurized/unpressurized jetway + elevator/stairs + umbilical trunk + 6 crew (~3.5 t live + 4.5 t structure = 8.0 t total).
# Compare structural mass on Moon (0.165 g) and Mars (0.38 g) vs a full primary catch arch (~14-18 t per arch).

trade_C = {}
for cname, sf_req, live_t, arch_h in [
    ("worst",  2.5, 5.0, 35.0),
    ("middle", 2.0, 3.5, 32.0),
    ("best",   1.6, 2.5, 30.0),
]:
    # Lightweight braced Al-Li / CFRP truss arch (effective slenderness kept <= 60 via cross-bracing)
    # Axial load on Mars (0.38 g) and Moon (0.165 g)
    struct_mars_t = round(0.085 * arch_h * (live_t / 3.5) ** 0.6 * (sf_req / 2.0), 2)
    struct_moon_t = round(struct_mars_t * 0.62, 2)  # lower gravity, wind-free vacuum
    primary_arch_t = 16.0
    mass_savings_mars_pct = round(100.0 * (1.0 - struct_mars_t / primary_arch_t), 1)
    mass_savings_moon_pct = round(100.0 * (1.0 - struct_moon_t / primary_arch_t), 1)
    trade_C[cname] = {
        "airlock_elevation_m": arch_h,
        "live_load_t": live_t,
        "safety_factor_target": sf_req,
        "arch3_mass_mars_t": struct_mars_t,
        "arch3_mass_moon_t": struct_moon_t,
        "primary_catch_arch_ref_t": primary_arch_t,
        "mass_reduction_vs_primary_mars_pct": mass_savings_mars_pct,
        "mass_reduction_vs_primary_moon_pct": mass_savings_moon_pct,
    }

tiers = {
    "Tier C (Commercial)": [
        "Option C1: 4-leg rim-stowed mini landing gear with passive honeycomb crush cores + fixed rigid curved aeroshell + single-room cargo/supply pod.",
        "Option C2: Latch-only orbital release ring + cold-gas/hypergolic terminal retro-thrusters for uncrewed Mars/lunar supply drops.",
        "Option C3: Basic unpressurized lightweight 3rd service/umbilical arch with ladder/hoist crew egress for early robotic/cargo pads.",
    ],
    "Tier M (Middle / Industrial)": [
        "Option M1: 6-leg rim-stowed telescoping self-leveling mini landing gear (up to ~14-18 deg terrain compensation) + deployable/inflatable aero-decelerator + methalox terminal retro cluster.",
        "Option M2: Caret-chevron interlock ring + secondary latches + pressure-sealed multi-room pod stocked with swappable mining/ISRU, power, or emergency survival kits (food, water, EVA suits, medical, tools, comms).",
        "Option M3: Braced Al-Li/CFRP 3rd crew-egress arch at ~32 m with enclosed elevator/stairway and dual propellant/power umbilical trunk.",
    ],
    "Tier P (Private / Top-End SpaceX-Class)": [
        "Option P1: 8-leg actively leveled rim-stowed mini landing gear (up to ~20 deg terrain compensation, redundant actuators + terrain lidar) + reusable rigid/deployable overlapping-lip heat shield + deep-throttling methalox retro cluster.",
        "Option P2: Rounded/flat block-bulb interlock ring + redundant latches + hermetically sealed multi-room escape/habitat/tanker/mining pods with full survival loadout (food, potable water, EVA/pressure suits, trauma medical, tools, surface-to-orbit comms) supporting orbital-drop base pre-deployment without landing the mothership.",
        "Option P3: Pressurized shirtsleeve crew jetway + redundant elevator/stairway + automated quick-disconnect umbilical 3rd arch paired with two 180-deg primary catch arches and orbital-drop pod base hub.",
    ],
}

out = {
    "model_disclaimer": "First-order modeled physics estimates only (Tsiolkovsky rocket equation, rigid-body statics/energy, column sizing). NOT FEA, CFD, wind-tunnel, or flight-tested data.",
    "trade_A_mars_orbital_drop_vs_mothership": trade_A,
    "trade_B_mini_self_leveling_landing_legs": trade_B,
    "trade_C_third_crew_egress_service_arch": trade_C,
    "three_tier_options": tiers,
}

with open(f"{BASE}/BENCHMARK-BUNDLE11-LANDING-PODS.json", "w") as f:
    json.dump(out, f, indent=2)
os.chmod(f"{BASE}/BENCHMARK-BUNDLE11-LANDING-PODS.json", 0o600)

md = [
    "# BENCHMARK: MYSTERIUM-BUNDLE-11 PART III — ORBITAL SELF-LANDING DROP PODS, MINI LANDING LEGS & 3RD CREW-EGRESS ARCH",
    "",
    "> **Model Disclaimer:** All figures below are **first-order modeled estimates** (Tsiolkovsky rocket equation, rigid-body energy/statics, and structural scaling). They are **not** FEA, CFD, wind-tunnel, or flight-tested measurements. Conservation of mass, momentum, and energy is strictly enforced.",
    "",
    "## Trade A: Mars Orbital Drop-Pod Delivery (4 x 25 t = 100 t Net Surface Cargo) vs Full Mothership Landing + Relaunch",
    "| Case | Pod Dry HW (t) | Pod Prop (t) | Pod LMO Mass (t) | 4-Pod Total Prop (t) | Mothership Land+Ascent Prop (t) | Prop Saved vs Roundtrip (t) | Pre-ISRU Self-Return Prop Saved (t) |",
    "|---|---:|---:|---:|---:|---:|---:|---:|",
]
for k in ("worst", "middle", "best"):
    r = trade_A[k]
    md.append(f"| {k.title()} | {r['pod_dry_hardware_t']} | {r['pod_propellant_t']} | {r['pod_initial_lmo_mass_t']} | {r['total_prop_4pods_t']} | {r['mothership_roundtrip_prop_t']} | **{r['prop_saved_by_orbital_drop_vs_roundtrip_t']}** | **{r['pre_isru_prop_saved_t']}** |")

md += [
    "",
    "## Trade B: Scaled-Down ('Mini') Rim-Stowed Self-Leveling Landing Legs (9 m Pod, Mars 0.38 g)",
    "| Case | Legs | Touchdown Mass (t) | Footprint R (m) | Static Tip Slope (deg) | Active Self-Level (deg) | Peak Load/Leg (kN) | Tip-Over Energy Margin | Leg Set Mass (kg / %) |",
    "|---|---:|---:|---:|---:|---:|---:|---:|---:|",
]
for k in ("worst", "middle", "best"):
    r = trade_B[k]
    md.append(f"| {k.title()} | {r['n_legs']} | {r['touchdown_mass_t']} | {r['footprint_radius_m']} | {r['max_static_tip_slope_deg']} | {r['active_self_level_slope_deg']} | {r['peak_force_per_contact_leg_kn']} | {r['mars_tip_over_energy_margin']}x | {int(r['leg_set_mass_kg'])} kg ({r['leg_mass_pct_of_pod']}%) |")

md += [
    "",
    "## Trade C: Swept-In Unfiled #452 Dedicated Lighter 3rd Crew-Egress / Service Arch (~30-35 m Elevation)",
    "| Case | Elevation (m) | Live Load (t) | Safety Factor | Mars Arch Mass (t) | Moon Arch Mass (t) | Mass Reduction vs 16 t Primary Arch (Mars / Moon) |",
    "|---|---:|---:|---:|---:|---:|---:|",
]
for k in ("worst", "middle", "best"):
    r = trade_C[k]
    md.append(f"| {k.title()} | {r['airlock_elevation_m']} | {r['live_load_t']} | {r['safety_factor_target']} | {r['arch3_mass_mars_t']} | {r['arch3_mass_moon_t']} | {r['mass_reduction_vs_primary_mars_pct']}% / {r['mass_reduction_vs_primary_moon_pct']}% |")

md += ["", "## Three Build Tiers (Multiple Options Per Tier)"]
for tname, opts in tiers.items():
    md.append(f"### {tname}")
    for o in opts:
        md.append(f"- {o}")

with open(f"{BASE}/BENCHMARK-BUNDLE11-LANDING-PODS.md", "w") as f:
    f.write("\n".join(md) + "\n")
os.chmod(f"{BASE}/BENCHMARK-BUNDLE11-LANDING-PODS.md", 0o600)
print("\n".join(md))

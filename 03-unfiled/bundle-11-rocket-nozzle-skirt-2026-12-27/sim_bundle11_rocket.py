#!/usr/bin/env python3
"""First-order modeled comparison: Starship-class 9 m clustered aft bay vs
the cluster-fed hull-integrated staged converging-diverging aft nozzle
with slide-down lampshade skirt, twist-layered flap shell, overlap seal and purge.

Honest first-order physics only. Not wind-tunnel or hot-fire tested.
No over-unity. Mass, momentum and energy conserved. Worst / middle / best.
"""
import json, math, os
os.umask(0o077)

G0 = 9.80665
PC = 300e5  # Pa, compact combustor chamber pressure, task basis
PA_SL = 101325.0
GAMMA = 1.20
# Effective gas constant chosen so ideal vacuum Isp at moderate expansion
# lands near published methalox values; labeled modeled, not measured.
# R_specific ~ 378 J/kg-K, Tc ~ 3500 K is typical order for methalox.
R_SPEC = 405.0
TC = 3620.0

def exit_mach_from_area_ratio(eps, gamma=GAMMA):
    # supersonic branch of area-Mach relation
    lo, hi = 1.0001, 20.0
    def ar(M):
        return (1.0 / M) * ((2.0 / (gamma + 1.0)) * (1.0 + 0.5 * (gamma - 1.0) * M * M)) ** ((gamma + 1.0) / (2.0 * (gamma - 1.0)))
    for _ in range(80):
        mid = 0.5 * (lo + hi)
        if ar(mid) < eps:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)

def pe_over_pc(M, gamma=GAMMA):
    return (1.0 + 0.5 * (gamma - 1.0) * M * M) ** (-gamma / (gamma - 1.0))

def isp(eps, pa, pc=PC, gamma=GAMMA, eta=0.96):
    """Ideal 1D Isp with ambient pressure term, times a contour/efficiency factor."""
    M = exit_mach_from_area_ratio(eps, gamma)
    pe = pe_over_pc(M, gamma) * pc
    # exit velocity from energy
    term = 1.0 - (pe / pc) ** ((gamma - 1.0) / gamma)
    ve = math.sqrt(max(0.0, 2.0 * gamma / (gamma - 1.0) * R_SPEC * TC * term))
    # mass flux per throat area
    # mdot/At = pc/sqrt(Tc) * sqrt(gamma/R) * (2/(gamma+1))^((gamma+1)/(2(gamma-1)))
    mdot_at = pc / math.sqrt(TC) * math.sqrt(gamma / R_SPEC) * (2.0 / (gamma + 1.0)) ** ((gamma + 1.0) / (2.0 * (gamma - 1.0)))
    ae_at = eps
    thrust_at = mdot_at * ve + (pe - pa) * ae_at
    isp_s = thrust_at / (mdot_at * G0)
    return isp_s * eta, pe, M

def area(d):
    return math.pi * (d / 2.0) ** 2

# Throat sizing from a Raptor-class sea-level nozzle: exit dia ~1.3 m, eps ~34
# throat dia = exit / sqrt(eps)
throat_d_one = 1.3 / math.sqrt(34.0)
throat_a_one = area(throat_d_one)

cases = {
    "worst": {"n_comb": 3, "exit_d": 6.5, "inner_eps": 28.0, "eta_sl": 0.93, "eta_vac": 0.94,
               "skirt_areal": 14.0, "shell_areal": 6.0, "gap_mm": 5.0, "purge_dp": 8000.0,
               "waist_ratio": 0.72, "base_pb_frac": 0.55, "dead_frac_base": 0.78},
    "middle": {"n_comb": 4, "exit_d": 8.0, "inner_eps": 34.0, "eta_sl": 0.95, "eta_vac": 0.96,
                "skirt_areal": 9.0, "shell_areal": 4.0, "gap_mm": 2.0, "purge_dp": 4000.0,
                "waist_ratio": 0.62, "base_pb_frac": 0.45, "dead_frac_base": 0.70},
    "best": {"n_comb": 6, "exit_d": 9.0, "inner_eps": 40.0, "eta_sl": 0.96, "eta_vac": 0.97,
              "skirt_areal": 6.0, "shell_areal": 2.5, "gap_mm": 1.0, "purge_dp": 2000.0,
              "waist_ratio": 0.55, "base_pb_frac": 0.35, "dead_frac_base": 0.62},
}

# Baseline Starship ship aft: 3 SL + 3 vacuum. Public order-of-magnitude geometry.
BASE_D = 9.0
SL_EXIT_D = 1.3
VAC_EXIT_D = 2.4
base_area = area(BASE_D)
sl_exit_area = 3 * area(SL_EXIT_D)
vac_exit_area = 3 * area(VAC_EXIT_D)
occupied = sl_exit_area + vac_exit_area
dead_base = max(0.0, base_area - occupied)

# Baseline expansion ratios, public order:
EPS_SL = 34.34
EPS_VAC = 80.0  # vacuum Raptor often cited near 80-120; use 80 as conservative public-order

out = {
    "label": "FIRST-ORDER MODELED, not wind-tunnel or hot-fire tested",
    "propellant": "methalox",
    "Pc_bar_compact_combustors": 300,
    "assumptions": {
        "gamma": GAMMA,
        "Tc_K": TC,
        "R_specific_J_kgK": R_SPEC,
        "baseline": "9 m Starship-class ship aft, 3 sea-level + 3 vacuum bells, flat base between bells",
        "invention": "compact cluster combustors with individual throats feeding a shared hull expansion; staged inflection for altitude compensation; moderate waist",
        "note": "If the wide hull itself were the 300 bar chamber, hoop-stress wall mass scales with radius squared. The modeled invention keeps high pressure inside compact combustors and individual throats.",
    },
    "baseline_geometry": {
        "base_area_m2": round(base_area, 3),
        "bell_exit_area_m2": round(occupied, 3),
        "dead_base_area_m2": round(dead_base, 3),
        "throat_diameter_one_sl_m": round(throat_d_one, 4),
    },
    "cases": {},
}

# hoop stress mass comparison
# t = p*r/sigma; wall mass ~ rho * 2*pi*r * t * L = rho * 2*pi*r^2 * p / sigma * L
RHO = 8900.0  # copper-alloy order
SIGMA = 150e6
L_CH = 0.45
r_compact = 0.22
r_naive = 4.5

def chamber_wall_mass(r, p=PC, sigma=SIGMA, rho=RHO, L=L_CH):
    t = p * r / sigma
    return rho * 2 * math.pi * r * t * L, t

m_one, t_one = chamber_wall_mass(r_compact)
m_naive, t_naive = chamber_wall_mass(r_naive)

out["hoop_stress"] = {
    "allowable_MPa": SIGMA / 1e6,
    "density_kg_m3": RHO,
    "compact_chamber_radius_m": r_compact,
    "naive_9m_chamber_radius_m": r_naive,
    "compact_wall_thickness_mm": round(t_one * 1000, 2),
    "naive_wall_thickness_mm": round(t_naive * 1000, 1),
    "one_compact_chamber_wall_kg": round(m_one, 1),
    "naive_9m_chamber_wall_kg": round(m_naive, 0),
    "mass_ratio_naive_over_one_compact": round(m_naive / m_one, 1),
    "note": "Thin-wall hoop estimate for the pressure shell only, not a full engine mass. Naive wide chamber is not the proposed design.",
}

for name, c in cases.items:
    n = c["n_comb"]
    throat_a = n * throat_a_one
    exit_a = area(c["exit_d"])
    eps_full = exit_a / throat_a
    # staged: sea-level effective expansion is inner bell
    eps_sl_eff = c["inner_eps"]
    isp_base_sl, _, _ = isp(EPS_SL, PA_SL, eta=0.975)
    isp_base_vac_sleng, _, _ = isp(EPS_SL, 0.0, eta=0.975)
    isp_base_vac, _, _ = isp(EPS_VAC, 0.0, eta=0.975)
    # ship mixed: thrust-weighted rough average, equal engines
    isp_base_vac_mixed = 0.5 * isp_base_vac_sleng + 0.5 * isp_base_vac

    isp_sl, pe_sl, _ = isp(eps_sl_eff, PA_SL, eta=c["eta_sl"])
    isp_vac, pe_vac, _ = isp(eps_full, 0.0, eta=c["eta_vac"])
    # dual-bell / staged inflection penalty already partly in eta

    # base drag at a representative max-Q ambient, modeled
    # Use ambient 25 kPa at max-Q order, base suction (pa-pb)
    pa_mq = 25000.0
    q_note = "max-Q ambient pressure taken as 25 kPa order, modeled"
    dp_base = pa_mq * (1.0 - c["base_pb_frac"])
    drag_base_baseline = dp_base * dead_base
    # hull nozzle: remaining base is base area minus exit area, if exit < 9 m
    dead_new = max(0.0, base_area - exit_a)
    drag_base_new = dp_base * dead_new
    base_drag_reduction = 1.0 - (drag_base_new / drag_base_baseline if drag_base_baseline else 0)

    # masses
    compact_walls = n * m_one
    # shared expansion skirt wall: low pressure. Use exit pressure scale.
    # expansion wall area ~ pi * mean_d * length. length ~ 6 m modeled
    exp_len = 6.0
    mean_d = 0.5 * (c["waist_ratio"] * BASE_D + c["exit_d"])
    exp_area = math.pi * mean_d * exp_len
    # wall thickness for expansion: use local pressure ~ 2 bar average order, radius ~ mean/2
    p_exp = 2.0e5
    t_exp = p_exp * (mean_d / 2.0) / SIGMA
    t_exp = max(t_exp, 0.002)  # minimum gauge 2 mm
    exp_mass = RHO * exp_area * t_exp

    # lampshade skirt
    skirt_len = 8.0  # m, from widest part down
    skirt_area = math.pi * BASE_D * skirt_len * 0.92
    skirt_mass = skirt_area * c["skirt_areal"]
    shell_mass = skirt_area * c["shell_areal"]  # outer twist shell on top of skirt
    seal_mass = math.pi * BASE_D * 8.0  # ~8 kg/m of seal hardware, modeled
    tracks_mass = 180.0 if name == "worst" else (120.0 if name == "middle" else 80.0)

    # purge: slot around circumference, 12 min = 720 s
    circ = math.pi * BASE_D
    gap = c["gap_mm"] / 1000.0
    A_gap = circ * gap
    # choked nitrogen-like purge, Cd 0.7, T 300 K, R 297
    Cd = 0.70
    Tpur = 300.0
    Rpur = 297.0
    gam_p = 1.4
    p_up = pa_mq + c["purge_dp"]  # purge supply at the gap, modeled against max-Q ambient order
    # choked mass flux
    flux = Cd * p_up / math.sqrt(Tpur) * math.sqrt(gam_p / Rpur) * (2.0 / (gam_p + 1.0)) ** ((gam_p + 1.0) / (2.0 * (gam_p - 1.0)))
    mdot = flux * A_gap
    t_re = 12 * 60
    purge_mass = mdot * t_re
    tank_mass = 0.35 * purge_mass  # tankage fraction modeled

    added = skirt_mass + shell_mass + seal_mass + tracks_mass + purge_mass + tank_mass + exp_mass
    # baseline engine bells mass: 6 nozzles. Use public Raptor dry mass order ~1600 kg each, but bells are only part.
    # Compare delta, not absolute vehicle dry mass.
    # Removed separate large bells vs shared expansion: modeled bell mass saved
    bell_mass_baseline = 6 * 220.0  # nozzle/bell portion only, modeled order
    # cluster combustors still needed
    combustor_mass = n * 900.0  # compact powerhead+chamber, modeled, less than full engine with bell
    baseline_engines = 3 * 1630.0 + 3 * 1800.0  # Raptor 2 SL order + heavier vacuum, modeled public order
    new_propulsion = combustor_mass + exp_mass
    propulsion_delta = new_propulsion - baseline_engines
    net_dry_delta = propulsion_delta + skirt_mass + shell_mass + seal_mass + tracks_mass + purge_mass + tank_mass

    # naive chamber penalty if someone pressurized the 9 m hull
    naive_penalty = m_naive - compact_walls

    out["cases"][name] = {
        "combustors": n,
        "exit_diameter_m": c["exit_d"],
        "throat_area_m2": round(throat_a, 4),
        "exit_area_m2": round(exit_a, 3),
        "full_expansion_ratio": round(eps_full, 1),
        "sea_level_effective_expansion_ratio_staged": eps_sl_eff,
        "Isp_s": {
            "baseline_sea_level_SL_nozzle": round(isp_base_sl, 1),
            "baseline_vacuum_mixed_3SL_3VAC": round(isp_base_vac_mixed, 1),
            "baseline_vacuum_Raptor_vac_nozzle": round(isp_base_vac, 1),
            "invention_sea_level_staged": round(isp_sl, 1),
            "invention_vacuum_full_expansion": round(isp_vac, 1),
            "exit_pressure_sea_level_bar": round(pe_sl / 1e5, 3),
            "exit_pressure_vacuum_Pa": round(pe_vac, 1),
        },
        "base_drag": {
            "dead_base_baseline_m2": round(dead_base, 2),
            "dead_base_invention_m2": round(dead_new, 2),
            "modeled_base_drag_baseline_kN": round(drag_base_baseline / 1000, 1),
            "modeled_base_drag_invention_kN": round(drag_base_new / 1000, 1),
            "base_drag_reduction_fraction": round(base_drag_reduction, 3),
            "note": q_note,
        },
        "mass_kg": {
            "compact_combustor_pressure_walls": round(compact_walls, 1),
            "shared_expansion_wall": round(exp_mass, 1),
            "lampshade_skirt": round(skirt_mass, 1),
            "twist_layered_outer_shell": round(shell_mass, 1),
            "overlap_seal": round(seal_mass, 1),
            "slide_tracks": round(tracks_mass, 1),
            "purge_gas_12min": round(purge_mass, 1),
            "purge_tankage": round(tank_mass, 1),
            "purge_mdot_kg_s": round(mdot, 3),
            "baseline_six_engines_modeled": round(baseline_engines, 0),
            "new_propulsion_combustors_plus_expansion": round(new_propulsion, 0),
            "net_dry_mass_delta_vs_baseline": round(net_dry_delta, 0),
            "naive_9m_chamber_extra_wall_vs_compact_cluster": round(naive_penalty, 0),
            "skirt_area_m2": round(skirt_area, 1),
        },
        "waist_diameter_over_body": c["waist_ratio"],
    }

# tiers
out["tiers"] = {
    "C_commercial": [
        "C1: 3 compact methalox combustors, fixed moderate waist, single slide-down sacrificial lampshade, passive overlap lip, nitrogen purge",
        "C2: 4 combustors, staged inflection contour, retractable rather than throw-away skirt for reuse, ceramic-rope overlap seal plus purge",
        "C3: 4 combustors with differential throttle landing, cheap flap-material skirt, twist-chevron outer shell, purge on whenever skirt is deployed",
    ],
    "M_middle": [
        "M1: 4-6 combustors, regeneratively cooled shared expansion wall using the cooling tech as a thermal path, not a new coolant claim",
        "M2: deployable rounded heat-spreader overhang, flush on ascent, lowered or flared for belly entry",
        "M3: twist-layered cone or rounded shell over the lampshade, overlapping lip, positive-pressure purge sized for gap growth",
    ],
    "P_private_top": [
        "P1: 6 compact combustors, free-form twist-layered outer shell, best rounded belly profile after skirt deployment",
        "P2: skirt jettison or retract before landing burn so the hull nozzle exit is clear; differential throttle for landing vector",
        "P3: the new materials as the cheap skirt/shell stock, with cooling channels only where waist heating needs them; recipes stay private",
    ],
}

out["honesty"] = [
    "All Isp, drag, and mass numbers are first-order modeled, not wind-tunnel or hot-fire tested.",
    "Vacuum Isp rises with expansion ratio only while the nozzle stays flowing and losses stay bounded; a very large ratio is not free performance if flow separates or the skirt is heavy.",
    "Sea-level operation needs the staged inflection so the effective expansion stays near a sea-level ratio; otherwise overexpansion cuts thrust.",
    "Net dry-mass delta can be positive (heavier) once skirt, shell, seal, purge gas and tankage are counted. Less material is not demonstrated.",
    "Purge mass is for a modeled 12-minute reentry and scales with gap area and upstream pressure.",
    "No over-unity: thrust comes from propellant momentum and pressure difference only.",
    "Best-case dead-base area can go to zero if the exit fills the 9 m base, but base drag is not claimed to be literally zero; plume and external flow still act.",
    "Purge worst case assumes a 5 mm open circumferential gap choked for 12 minutes. A sealed overlap with only a residual leak uses far less gas.",
]


sealed = {}
for name, gap_mm, dp in (("worst", 1.0, 4000.0), ("middle", 0.4, 2500.0), ("best", 0.15, 1500.0)):
    circ = math.pi * BASE_D
    A_gap = circ * gap_mm / 1000.0
    Cd = 0.70
    Tpur = 300.0
    Rpur = 297.0
    gam_p = 1.4
    p_up = 25000.0 + dp
    flux = Cd * p_up / math.sqrt(Tpur) * math.sqrt(gam_p / Rpur) * (2.0 / (gam_p + 1.0)) ** ((gam_p + 1.0) / (2.0 * (gam_p - 1.0)))
    mdot = flux * A_gap
    purge_mass = mdot * 12 * 60
    sealed[name] = {"residual_gap_mm": gap_mm, "purge_dp_Pa": dp, "mdot_kg_s": round(mdot, 3), "purge_gas_12min_kg": round(purge_mass, 1), "tankage_kg": round(0.35 * purge_mass, 1)}
out["purge_sealed_overlap_sensitivity"] = sealed
out["purge_sealed_overlap_sensitivity"]["note"] = "Same choked-slot model, smaller residual gap after an overlapping lip. Still first-order modeled."

path = "/workspace/legal/bundle-11-rocket-nozzle-skirt-2026-12-27/BENCHMARK-BUNDLE11-ROCKET.json"
json.dump(out, open(path, "w"), indent=2)
os.chmod(path, 0o600)
print(json.dumps(out["hoop_stress"], indent=2))
for name, c in out["cases"].items:
    print("\n==", name)
    print(json.dumps(c, indent=2))

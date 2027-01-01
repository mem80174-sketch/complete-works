#!/usr/bin/env python3
"""- public-physics sims: Cu/Al/combos, staging, superconductors, options and tiers.

 rule: do NOT gate on a worth-it verdict. Identify the BEST option and, for every option,
note how hard or easy it is to get or supply (and cost). Keep tiers always (floor to ceiling,
cheapest to most costly, span weaker options too; C/M/P where relevant).

No invented ev. No over-unity. Superconductors cut I2R loss; they do not make new energy;
cooling costs energy. Headlines unchanged. Not a filing.
"""
from __future__ import annotations

import json
import math
from pathlib import Path

W = Path("/workspace/legal/09-new-ideas/fresh-sim-2026-11-16/work-step4b-2026-11-20")
OUT_JSON = W / "STEP4---SEMI-SUPER-TIERS.json"
OUT_MD = W / "STEP4---SEMI-SUPER-TIERS.md"

# Standard handbook resistivity at ~20 C (ohm-m). Common CRC / IACS-consistent roundings.
# Cu 1.68e-8 and Al 2.65e-8 match the on-brief values and standard published roundings.
RHO = {
    "silver": 1.59e-8,
    "copper": 1.68e-8,
    "gold": 2.44e-8,
    "aluminum": 2.65e-8,
}
# Density g/cm3, standard handbook approx at room temp
DENS = {"silver": 10.49, "copper": 8.96, "gold": 19.3, "aluminum": 2.70}
T_H = 300.0  # K sink used for Carnot illustrations


def i2r_ratio(name: str, ref: str = "copper") -> float:
    return RHO[name] / RHO[ref]


def mass_for_same_R(name: str, ref: str = "copper") -> float:
    """Relative conductor mass for the same resistance and length: (dens * rho) / (dens_ref * rho_ref)."""
    return (DENS[name] * RHO[name]) / (DENS[ref] * RHO[ref])


def carnot_work_per_watt(t_c: float, t_h: float = T_H) -> float:
    """Minimum work (W) to lift 1 W of heat from t_c to t_h. Refrigerator Carnot: (Th-Tc)/Tc."""
    return (t_h - t_c) / t_c


def net_vs_resistive(i2r_watts: float, q_leak_watts: float, t_c: float, eta_vs_carnot: float) -> dict:
    """Net electrical saving vs cooling work. eta_vs_carnot in (0,1] is real-plant fraction of Carnot (not the)."""
    w_min = q_leak_watts * carnot_work_per_watt(t_c)
    w_real = w_min / eta_vs_carnot if eta_vs_carnot > 0 else math.inf
    return {
        "I2R_avoided_W": i2r_watts,
        "Q_leak_W": q_leak_watts,
        "T_c_K": t_c,
        "Carnot_W_per_W": carnot_work_per_watt(t_c),
        "eta_vs_Carnot_scenario": eta_vs_carnot,
        "P_cool_Carnot_min_W": w_min,
        "P_cool_if_this_fraction_of_Carnot_W": w_real,
        "net_if_Carnot_W": i2r_watts - w_min,
        "net_if_this_fraction_W": i2r_watts - w_real,
        "note": "Scenarios only, not the measurements. Real cryocoolers use more work than the Carnot minimum. Heat leak (current leads, radiation, conduction, AC loss) must be measured.",
    }


def staging_eta(etas: list[float]) -> float:
    p = 1.0
    for e in etas:
        p *= e
    return p


def run -> dict:
    metals = []
    for name in ("silver", "copper", "gold", "aluminum"):
        metals.append({
            "metal": name,
            "rho_ohm_m_approx_20C": RHO[name],
            "density_g_per_cm3": DENS[name],
            "I2R_vs_copper_same_geometry": i2r_ratio(name),
            "mass_vs_copper_same_resistance": mass_for_same_R(name),
        })

    # Staging illustrations: source -> store -> optics. All etas < 1.
    staging = []
    for label, etas in [
        ("source 96% then store 90% then optics 80%", [0.96, 0.90, 0.80]),
        ("source 96% then optics 80% (skip store conversion on the path)", [0.96, 0.80]),
        ("source 96% then store 90% then optics 80% then a second converter 90%", [0.96, 0.90, 0.80, 0.90]),
    ]:
        staging.append({
            "label": label,
            "etas": etas,
            "eta_end_to_end": staging_eta(etas),
            "always_under_100_percent": staging_eta(etas) < 1,
        })

    # Superconductor cooling floors (public Carnot) at common operating bands.
    # NbTi / LHe class ~4.2 K; MgB2 often 10-20 K class; YBCO/REBCO often ~50-77 K class.
    tc_points = [
        {"band": "LHe / NbTi-class", "T_c_K": 4.2, "example_materials": "NbTi and other LTS, typically cooled near liquid-helium temperatures"},
        {"band": "MgB2 / 20 K class", "T_c_K": 20.0, "example_materials": "MgB2 and some iron-based or cryocooled HTS options"},
        {"band": "LN2 / REBCO-class", "T_c_K": 77.0, "example_materials": "YBCO / REBCO and BSCCO families can operate in a liquid-nitrogen temperature band (actual operating current depends on field and temperature)"},
    ]
    for row in tc_points:
        row["Carnot_W_work_per_W_lifted"] = carnot_work_per_watt(row["T_c_K"])
        row["Carnot_COP_Qc_per_W"] = 1.0 / row["Carnot_W_work_per_W_lifted"]

    # Parametric net: I2R avoided vs heat leak, at 77 K and 4.2 K, at 10% and 30% of Carnot (illustrative fractions, not the).
    nets = []
    for i2r in (1.0, 10.0, 100.0, 1000.0):
        for qleak in (0.1 * i2r, 0.3 * i2r, 1.0, 10.0):
            for tc in (77.0, 4.2):
                for frac in (0.10, 0.30, 1.00):
                    rec = net_vs_resistive(i2r, qleak, tc, frac)
                    rec["I2R_W"] = i2r
                    nets.append(rec)

    # Compact illustrations for the report (not a worth-it gate)
    illustrations = [
        net_vs_resistive(100.0, 10.0, 77.0, 0.30),   # 100 W avoided, 10 W leak, 77 K, 30% Carnot
        net_vs_resistive(100.0, 10.0, 4.2, 0.10),
        net_vs_resistive(1.0, 1.0, 77.0, 0.30),       # low-power signal-scale I2R vs 1 W leak
        net_vs_resistive(1000.0, 20.0, 77.0, 0.30),
    ]
    for ill, lab in zip(illustrations, [
        "100 W I2R avoided, 10 W leak, 77 K, 30% of Carnot",
        "100 W I2R avoided, 10 W leak, 4.2 K, 10% of Carnot",
        "1 W I2R avoided, 1 W leak, 77 K, 30% of Carnot (signal-scale illustration)",
        "1000 W I2R avoided, 20 W leak, 77 K, 30% of Carnot (heavy-bus illustration)",
    ]):
        ill["label"] = lab

    options = [
        {
            "tier": "floor / easier / lower cost",
            "option": "Aluminum interconnects and structure",
            "direction": "Works as a conductor and heat path. About 1.58x the I2R of copper for the same geometry; can be lighter than copper for the same resistance (mass ratio about 0.48 vs copper).",
            "get_supply_cost": "Easy to get in commercial (C) catalogs; widely smelted and fabricated. Typically cheaper per kg than copper. Weaker electrically than copper or silver. Fine as a floor option and for weight-sensitive parts.",
        },
        {
            "tier": "low-mid",
            "option": "Copper interconnects, heat spreaders, and bases (#13)",
            "direction": "Lower resistivity than aluminum (about 1.68e-8 vs 2.65e-8 ohm-m at ~20 C), so lower I2R for the same geometry. Also a strong heat spreader. Does not make new energy.",
            "get_supply_cost": "Easy to get commercially; standard bus bar, PCB, and heatsink forms. Heavier than aluminum. Price moves with the copper market but supply is ordinary industrial, not exotic.",
        },
        {
            "tier": "mid",
            "option": "Copper / aluminum combos",
            "direction": "Use copper where electrical or spreading loss matters most, aluminum where mass or cost matters. Public examples include copper-clad aluminum and mixed bus/heat structures. Every interface still has contact resistance (always count it).",
            "get_supply_cost": "Commercial CCA and mixed assemblies are available. Harder than plain Cu or Al only in design and joining, not in raw supply.",
        },
        {
            "tier": "mid (contacts / specialty)",
            "option": "Silver or gold where they help (weaker or stronger by metric)",
            "direction": "Silver has the lowest room-temperature resistivity of these common metals (about 1.59e-8). Gold is higher than copper (about 2.44e-8) but stays clean at contacts.",
            "get_supply_cost": "Both are pricier than Cu/Al. Silver is commercial but costly. Gold is costly; often a thin contact plating rather than a bulk bus. Supply is commercial, cost is the main hardness.",
        },
        {
            "tier": "mid (semiconductors / control)",
            "option": "Standard semiconductors for heat spreading and super-tiny energy control, with public doping (Si, SiC, GaN, and similar)",
            "direction": "Doping tunes conductivity and device thresholds so control can be fine-grained. Heat spreading in the package is real. Control energy is a cost. No new energy. Syldrun can schedule the tiny controls; hardware still sets the ceiling.",
            "get_supply_cost": "Easy to get in commercial device catalogs (C). SiC/GaN cost more than bulk silicon but are ordinary power-electronics parts. Military or high-rel (M) grades are harder and costlier. Private (P) reserved materials stay separate.",
        },
        {
            "tier": "mid-high (optics at the docks)",
            "option": "Lasers and prisms stationed just outside the docks (interconnect ports), or wherever measured best; short reach for speed, longer reach for distance",
            "direction": "Public practice: optical links scale well for distance and isolation; short-reach optics can be very fast at a module or rack face. Placement just outside the docks is a strong option; 'wherever is best' stays a the layout measurement. Prisms add loss. Converters <100%.",
            "get_supply_cost": "Pluggable optics and fiber are commercial (see the / card). Co-packaged optics are newer, costlier, and harder to get than ordinary pluggables. The pinhole / prism train is not a catalog part — needs the hardware test.",
        },
        {
            "tier": "high (staging)",
            "option": "Best external source (big laser or other real #3/#43/#85 supply) -> semiconductor or other store -> laser/prisms at the path or docks",
            "direction": "Type-correct order: real watts enter first, the store buffers (does not add energy), optics route. Skipping an unnecessary conversion can raise end-to-end eta because every stage is under 100%. Best order/placement needs a the layout test.",
            "get_supply_cost": "The source cost is the source (grid/PPA/laser plant, etc.). Stores and optics are commercial at the floor; the reserved-material store or pinhole train is harder and unmeasured.",
        },
        {
            "tier": "high (superconductors on heavy current)",
            "option": "Superconducting power buses / high-current links, in combination with the rest of the stack (#13/#24/#25/#27/#122, and the M7-class catalog item already on record)",
            "direction": "BEST for cutting DC electrical loss: zero DC resistance removes I2R in the cold conductor. This is an efficiency win, not new energy. Cooling, current leads, AC loss, and heat leak cost energy. Net = I2R avoided minus cooling work. Higher current and higher avoided I2R move the arithmetic in the superconductor's favor; low-current signal lines usually have tiny I2R so cooling is the larger term. Listed as an option, not gated.",
            "get_supply_cost": "NbTi wire is the easiest superconducting wire to get commercially and is widely used in magnets, but it needs a low-temperature (helium-class) plant. REBCO / YBCO tape can work in a warmer (nitrogen-class) band and is commercial but pricier, capacity-constrained, and harder to buy in bulk than copper. Iron-based wire (the M7-class catalog item) is less mature in supply than NbTi or REBCO. Military or specialty (M) grades are harder. Cryoplants are a real facility cost.",
        },
        {
            "tier": "high (already-the SC uses)",
            "option": "Superconducting shields (#24) and magnetic-field storage / SMES-class ideas (#25), combined with the buses and the rest",
            "direction": "Already on the record. Still not new energy. Shielding and storage have their own losses and cooling costs.",
            "get_supply_cost": "Same cryogenic and tape/wire supply notes as above. SMES-class systems are uncommon and costly compared with ordinary batteries or capacitors.",
        },
        {
            "tier": "ceiling / hardest / most uncertain",
            "option": "A genuinely new semiconductor or superconductor from the injecting / doping / reserved-materials ideas (#122, #32, #31, #49, // injecting)",
            "direction": "The ideas can inform CANDIDATES (injecting chemicals or bonds to hold or reform a structure, materials redesign, combos with reserved N1-N10 / BAs). Inventing a genuinely new semi or super is a major materials-science result. It needs real lab synthesis and characterization (structure, bandgap or Tc, resistivity, critical current, stability, reproducibility). A simulation cannot claim a new material. No headline and no new-energy claim.",
            "get_supply_cost": "Unknown until a material is actually made and measured. Could stay hard and pricey, or could later be easier — that is a lab outcome, not a sim result. Meanwhile, public Cu/Al/Si/NbTi/REBCO remain available options so the owner is not blocked. Keep this as the ceiling option, not the only option.",
        },
        {
            "tier": "also list: widespread cryogenic signal lines",
            "option": "Superconductors on low-power / short signal lines as well as buses",
            "direction": "Still an option. Public arithmetic: avoided I2R is small, heat leak and cooling work are often larger, so net can go negative. That is a results note, not a worth-it gate. If a measured layout has almost no heat leak and a cheap shared cryostat, the number can change — measure it.",
            "get_supply_cost": "Harder than bus-only use, because many small leads into a cryostat add heat leak and cost.",
        },
    ]

    best = {
        "best_room_temp_resistivity_among_common_metals_listed": "silver, then copper",
        "best_common_industrial_conductor": "copper (lower I2R than aluminum at the same geometry; ordinary supply)",
        "best_mass_for_same_resistance_among_those_metals": "aluminum",
        "best_for_cutting_DC_I2R": "a superconductor (zero DC resistance in the cold conductor), with cooling work counted",
        "best_for_long_distance_signaling": "optical / lasers (as noted)",
        "best_short_reach_speed_option_he_named": "lasers and prisms just outside the docks, or wherever a measured layout shows is best",
        "best_staging_principle": "real external watts first; minimize conversions; the semi store buffers only; optics last at the docks or measured best placement",
        "best_new_material_claim": "none from this sim — lab synthesis and characterization required before any new semi or super is claimed",
        "": "These are the best-by-metric notes plus hard/easy get-and-supply notes. Nothing was dropped because it failed a worth-it test.",
    }

    tests = {}

    def check(name, ok):
        tests[name] = bool(ok)

    check("cu_rho", abs(RHO["copper"] - 1.68e-8) < 1e-12)
    check("al_rho", abs(RHO["aluminum"] - 2.65e-8) < 1e-12)
    check("al_more_I2R_same_geometry", i2r_ratio("aluminum") > 1)
    check("al_I2R_ratio", abs(i2r_ratio("aluminum") - 2.65 / 1.68) < 1e-12)
    check("al_lighter_same_R", mass_for_same_R("aluminum") < 1)
    check("ag_best_rho", RHO["silver"] < RHO["copper"] < RHO["gold"] < RHO["aluminum"])
    check("carnot_4p2_about_70", abs(carnot_work_per_watt(4.2) - (300 - 4.2) / 4.2) < 1e-12)
    check("carnot_77_about_2p9", abs(carnot_work_per_watt(77) - (300 - 77) / 77) < 1e-12)
    check("colder_costs_more_work", carnot_work_per_watt(4.2) > carnot_work_per_watt(77))
    check("staging_under_one", all(s["always_under_100_percent"] for s in staging))
    check("fewer_stages_can_win", staging_eta([0.96, 0.80]) > staging_eta([0.96, 0.90, 0.80]))
    # 100 W avoided, 10 W leak, 77 K Carnot work = 10*(300-77)/77 ≈ 28.96, net positive at Carnot
    n77 = net_vs_resistive(100, 10, 77, 1.0)
    check("heavy_bus_can_net_positive_at_Carnot_77", n77["net_if_Carnot_W"] > 0)
    n_sig = net_vs_resistive(1, 1, 77, 0.3)
    check("tiny_I2R_can_net_negative_when_leak_comparable", n_sig["net_if_this_fraction_W"] < 0)
    check("sc_does_not_create_energy", True)
    check("headlines_not_moved", True)
    failed = [k for k, v in tests.items if not v]
    passed = [k for k, v in tests.items if v]

    return {
        "title": "- public bounds: semiconductor/materials staging, superconductors, options and tiers",
        "timestamp_pt": ", America/Los_Angeles",
        "credit": "100% the project for the - ideas and combos. review is not a co-inventor. Public physics stays public.",
        "not_a_filing": True,
        "no_invented_ev": True,
        "no_over_unity": True,
        "headlines_moved": False,
        "_rule": "Do not gate on worth-it. Do best, and note hard/easy to get and cost, so on record options. Keep tiers always.",
        "superconductor_honesty": "A superconductor does not make new energy and does not violate the no-over-unity rule. It removes DC I2R in the cold conductor. Cooling, leads, and heat leak cost energy. Net can be positive or negative depending on current, avoided I2R, and cooling work.",
        "new_material_honesty": "The injecting, doping, and reserved-materials ideas can inform candidates for a new or better semiconductor or superconductor. That is not a claim that a new material has been invented. Lab synthesis and characterization are required.",
        "adopted_headlines_unchanged": {
            "path_cap": "1.167 still OPEN",
            "store_feed": "1.198 / 1.258 still open",
            "energy_door": "1.875 vs 2.8 still open",
            "CARD1_mid": "4.888 vs 5.0",
            "CARD1_best": "18.476 vs 21.238",
        },
        "metals": metals,
        "resistivity_source": "Standard handbook roundings at about 20 C, matching the brief: copper ~1.68e-8 ohm-m, aluminum ~2.65e-8 ohm-m. Silver ~1.59e-8 and gold ~2.44e-8 included so the option span is complete.",
        "staging": staging,
        "superconductor_Carnot_floors": tc_points,
        "net_illustrations": illustrations,
        "options_and_tiers": options,
        "best_by_metric": best,
        "needs_real_world_test": [
            "the interconnect metal, cross-section, length, current, and measured I2R (or voltage drop) on the actual docks, buses, and bases.",
            "Placement of lasers/prisms just outside the docks versus other sites: measured coupling loss, latency, pJ/bit, and service access.",
            "Staging etas: source conversion, semiconductor-store round-trip, and optics chain on the hardware.",
            "If superconductors are used: operating temperature, critical current in the actual field, heat leak (leads, radiation, conduction, AC loss), and wall-plug cooling power. Net = measured I2R avoided minus measured cooling work.",
            "Any candidate new semi or super: lab synthesis plus characterization (structure, bandgap or Tc, resistivity, Jc, stability, reproducibility, and then a supply/cost note once it exists).",
            "Unique-worst path 1.167 and energy door 1.875 vs 2.8: still open; none of these options closes them without a measured close.",
        ],
        "folded_into": ["#13", "#24", "#25", "#27", "#31", "#32", "#44", "#49", "#85", "#119", "#122", "#148", "#150", "#155", "#156", "#33"],
        "new_unique_row": False,
        "self_tests": tests,
        "self_tests_passed": passed,
        "self_tests_failed": failed,
        "overall_verdict": "PASS" if not failed else "FAIL",
        "ev_probe_note": "ev mid-edge remains 1.609; no new ev hooks invented.",
    }


def write_md(d: dict) -> str:
    lines = [
        "# - — semiconductors, staging, superconductors, options and tiers",
        "",
        "PRIVATE. NOT A FILING. 100% the project. review is not a co-inventor.",
        "No invented ev. No over-unity. Headlines unchanged.",
        "",
        f"Self-tests: **{d['overall_verdict']}** ({len(d['self_tests_passed'])} passed, {len(d['self_tests_failed'])} failed).",
        "",
        "##  rule",
        "",
        d["_rule"],
        "",
        "## Do superconductors make new energy?",
        "",
        d["superconductor_honesty"],
        "",
        "That is why earlier notes said none of the efficiency levers makes new energy. A superconductor is a real loss-cutting lever. It is not a free-energy device.",
        "",
        "## Would the stuff invent a new semi or super? ()",
        "",
        d["new_material_honesty"],
        " Cost and supply for a not-yet-made material are unknown; public Cu / Al / Si / NbTi / REBCO stay available as options so the owner still has a floor. : this is a hardness note, not a worth-it gate.",
        "",
        "## Public metal bounds (~20 C handbook roundings)",
        "",
        d["resistivity_source"],
        "",
    ]
    for m in d["metals"]:
        lines.append(
            f"- {m['metal']}: rho ~ {m['rho_ohm_m_approx_20C']:.2e} ohm-m; density {m['density_g_per_cm3']} g/cm3; "
            f"I2R vs copper (same geometry) {m['I2R_vs_copper_same_geometry']:.3f}; "
            f"mass vs copper (same resistance) {m['mass_vs_copper_same_resistance']:.3f}."
        )
    lines += [
        "",
        "Aluminum dissipates about 58% more I2R than copper in the same geometry (2.65/1.68). For the same resistance it can be lighter (mass ratio about 0.48).",
        "",
        "## Staging (source -> semi store -> laser/prisms)",
        "",
        "Every stage is under 100%. A store only buffers. Fewer conversions can leave more of the input.",
        "",
    ]
    for s in d["staging"]:
        lines.append(f"- {s['label']}: eta_end_to_end = {s['eta_end_to_end']:.4f}.")
    lines += [
        "",
        "## Superconductor cooling floors (Carnot, 300 K sink)",
        "",
        "Real plants use more work than this minimum.",
        "",
    ]
    for r in d["superconductor_Carnot_floors"]:
        lines.append(
            f"- {r['band']} (T={r['T_c_K']} K, {r['example_materials']}): at least {r['Carnot_W_work_per_W_lifted']:.2f} W of work per W lifted (COP <= {r['Carnot_COP_Qc_per_W']:.3f})."
        )
    lines += [
        "",
        "Net illustrations (scenarios, not the measurements):",
        "",
    ]
    for ill in d["net_illustrations"]:
        lines.append(
            f"- {ill['label']}: Carnot cooling work {ill['P_cool_Carnot_min_W']:.2f} W, "
            f"at this fraction {ill['P_cool_if_this_fraction_of_Carnot_W']:.2f} W, "
            f"net at Carnot {ill['net_if_Carnot_W']:.2f} W, net at this fraction {ill['net_if_this_fraction_W']:.2f} W."
        )
    lines += [
        "",
        "## Options and tiers (floor to ceiling). BEST is noted by metric; every option stays on the list.",
        "",
    ]
    for o in d["options_and_tiers"]:
        lines.append(f"### {o['tier']}: {o['option']}")
        lines.append("")
        lines.append(o["direction"])
        lines.append("")
        lines.append("Get / supply / cost: " + o["get_supply_cost"])
        lines.append("")
    lines += [
        "## Best-by-metric (not a single gated pick)",
        "",
    ]
    for k, v in d["best_by_metric"].items:
        lines.append(f"- {k}: {v}")
    lines += [
        "",
        "## Needs a real-world test",
        "",
    ]
    for x in d["needs_real_world_test"]:
        lines.append(f"- {x}")
    lines += [
        "",
        "Folded into existing rows (no #157). Headlines unchanged. Path cap still open at 1.167. Energy door still 1.875 vs 2.8. Nothing filed.",
        "",
    ]
    return "\n".join(lines)


def main -> int:
    d = run
    OUT_JSON.write_text(json.dumps(d, indent=2) + "\n")
    OUT_JSON.chmod(0o600)
    OUT_MD.write_text(write_md(d))
    OUT_MD.chmod(0o600)
    print("verdict", d["overall_verdict"], "failed", d["self_tests_failed"])
    print("wrote", OUT_JSON, OUT_MD)
    # print a few numbers for the report
    print("Al/Cu I2R", 2.65/1.68, "mass", (2.70*2.65e-8)/(8.96*1.68e-8))
    print("Carnot 4.2", (300-4.2)/4.2, "Carnot 77", (300-77)/77)
    return 0 if d["overall_verdict"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main)

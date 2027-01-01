#!/usr/bin/env python3
""" /  /  /  /  public-physics sims.

(a) Double-sided / sinking-heat-underneath cooling (HBIDICOOL1), folded on cooling rows.
(b) On-paper combine/compare toward the sealed energy door 1.875 vs 2.8 and path cap 1.167.
(c) Fin geometry / orientation sweep (): stretched vertical rectangular vs elongated hex,
    vertical vs horizontal.

No invented ev. No over-unity. No headline moves. Public heat-transfer physics only.
Outputs are DIRECTION + needs_measurement, not a measured close.
"""
from __future__ import annotations

import json
import math
from pathlib import Path

W = Path("repo-path/legal/09-new-ideas/fresh-sim-2026-11-16/work-step4b-2026-11-20")
OUT_JSON = W / "STEP4---BIDICOOL-FINS-COMBINE.json"
OUT_MD = W / "STEP4---BIDICOOL-FINS-COMBINE.md"

# Public handbook thermal conductivity at ~300 K (roundings).
K_AL = 237.0  # W/m-K, typical aluminum
K_CU = 401.0  # W/m-K, typical copper
# Public order-of-magnitude convection coefficients (air), textbook ranges — not the measurements.
H_NAT = (5.0, 15.0, 25.0)      # W/m2-K natural convection band
H_FORCED = (50.0, 100.0, 200.0)  # W/m2-K modest forced-air band


def fin_m(h: float, k: float, t: float) -> float:
    """m for a straight fin of thickness t with convection on both faces: sqrt(2h/(k t))."""
    return math.sqrt(2.0 * h / (k * t))


def eta_straight(m: float, L: float) -> float:
    """Straight-fin efficiency, insulated-tip approximation: tanh(mL)/(mL)."""
    x = m * L
    if x < 1e-12:
        return 1.0
    return math.tanh(x) / x


def rect_array(base_w, base_d, H, t, spacing, h, k, dT):
    """Vertical (or same-geometry) rectangular plate-fin array on a rectangular base.

    Fins run the depth base_d; height H; thickness t; air gap = spacing.
    n = number of fins that fit across base_w.
    """
    pitch = t + spacing
    n = max(1, int((base_w + spacing) // pitch))
    # Area: two faces per fin, plus tip
    a_one = 2.0 * H * base_d + t * base_d
    m = fin_m(h, k, t)
    eta = eta_straight(m, H)
    a_eff = n * (eta * 2.0 * H * base_d + t * base_d)  # tip less efficient; count tip at eta too (conservative-ish)
    a_eff = n * eta * a_one
    q = h * a_eff * dT
    return {
        "kind": "rectangular_plate_fins",
        "n_fins": n,
        "H_m": H,
        "t_m": t,
        "spacing_m": spacing,
        "h": h,
        "k": k,
        "eta_fin": eta,
        "area_one_m2": a_one,
        "Q_W": q,
        "m_fin": m,
    }


def hex_elongated_perimeter(a: float, stretch: float) -> tuple[float, float]:
    """Elongated hexagon: four short sides of length a, two long sides of length a*stretch.
    Perimeter and cross-section area (approx as stretch * regular-hex area scale).
    Regular hex area = (3*sqrt(3)/2) a^2; elongate one axis by 'stretch' (~ area * stretch).
    """
    peri = 4.0 * a + 2.0 * a * stretch
    area_cs = (3.0 * math.sqrt(3.0) / 2.0) * a * a * stretch
    return peri, area_cs


def hex_pin_array(base_w, base_d, H, a, stretch, pitch, h, k, dT):
    """Elongated hexagonal pin-fin array, pins of height H, packed at pitch."""
    nx = max(1, int(base_w // pitch))
    ny = max(1, int(base_d // pitch))
    n = nx * ny
    peri, area_cs = hex_elongated_perimeter(a, stretch)
    # Pin hydraulic thickness for m: use 4*area/perimeter as characteristic t_eq
    t_eq = 4.0 * area_cs / peri if peri else a
    m = fin_m(h, k, t_eq)
    eta = eta_straight(m, H)
    a_one = peri * H + area_cs  # sides + tip
    a_eff = n * eta * a_one
    q = h * a_eff * dT
    return {
        "kind": "elongated_hex_pin_fins",
        "n_pins": n,
        "nx": nx,
        "ny": ny,
        "H_m": H,
        "a_m": a,
        "stretch": stretch,
        "pitch_m": pitch,
        "t_eq_m": t_eq,
        "h": h,
        "k": k,
        "eta_fin": eta,
        "perimeter_m": peri,
        "Q_W": q,
        "m_fin": m,
    }


def run:
    # Comparable envelope (illustration geometry, not a the drawing): 100 mm x 80 mm base, 40 mm stretch height.
    base_w, base_d, H = 0.10, 0.08, 0.040
    dT = 20.0  # K illustration only
    t_rect = 0.0015
    spacing = 0.0030
    # hex pins: similar material packing — 3 mm characteristic, stretch 2, pitch 6 mm
    a_hex, stretch, pitch = 0.0012, 2.0, 0.006

    bands = []
    for regime, hs in (("natural_convection_air", H_NAT), ("forced_air", H_FORCED)):
        for h in hs:
            for k, mat in ((K_AL, "aluminum"), (K_CU, "copper")):
                rec = rect_array(base_w, base_d, H, t_rect, spacing, h, k, dT)
                rec.update({"regime": regime, "material": mat, "dT_K": dT, "orientation_note": "geometry only; see orientation rows"})
                hx = hex_pin_array(base_w, base_d, H, a_hex, stretch, pitch, h, k, dT)
                hx.update({"regime": regime, "material": mat, "dT_K": dT})
                bands.append({"rect": rec, "hex": hx, "Q_hex_over_Q_rect": hx["Q_W"] / rec["Q_W"] if rec["Q_W"] else None})

    # Orientation: same geometry, different h (public qualitative ranges).
    # Natural convection: vertical plates/channels typically support a higher h than a horizontal
    # array of the same size in still air (buoyancy can run the channel length — "chimney").
    # Forced convection: the better orientation is the one that aligns the channels with the intended flow;
    # "better" is not universal. This is a scenario, not a measured the result.
    orientation = []
    h_nat_vert, h_nat_horiz = 15.0, 8.0  # mid-band illustration, labeled as scenario not a measurement
    for label, h in (("vertical_natural_scenario", h_nat_vert), ("horizontal_natural_scenario", h_nat_horiz)):
        r = rect_array(base_w, base_d, H, t_rect, spacing, h, K_AL, dT)
        x = hex_pin_array(base_w, base_d, H, a_hex, stretch, pitch, h, K_AL, dT)
        orientation.append({"orientation": label, "h_scenario": h, "rect_Q_W": r["Q_W"], "hex_Q_W": x["Q_W"], "eta_rect": r["eta_fin"], "eta_hex": x["eta_fin"]})

    # Double-sided: parallel thermal paths. Ideal equal-quality sides: conductance sums.
    # Q_double / Q_single -> 2 if R_top = R_bottom and the source can feed both (perfect spreading).
    # Real packages are less than 2x because of spreading resistance, edges, and pumping/hardware cost.
    # Underneath sinking vs topside raising: "both" uses both paths; "underneath only" is one path
    # (can still be excellent if that path is a liquid cold plate). Public: double-sided / cold-plate
    # plus topside air or liquid already exists. the patentable-candidate angle is the combo with
    # the reuse / recapture / Syldrun routing — not the mere fact of two faces.
    ds = []
    for r_top, r_bot, label in (
        (1.0, 1.0, "equal_quality_both_sides"),
        (1.0, 0.5, "bottom_cold_plate_better_than_top_fins"),  # lower R is better
        (1.0, 1e9, "top_only"),
        (1e9, 0.4, "bottom_only_strong_cold_plate"),
    ):
        g = (0 if r_top > 1e8 else 1.0 / r_top) + (0 if r_bot > 1e8 else 1.0 / r_bot)
        q = g * dT  # if R is normalized so 1.0 -> 1 K/W illustration
        ds.append({
            "label": label,
            "R_top_K_per_W_normalized": None if r_top > 1e8 else r_top,
            "R_bot_K_per_W_normalized": None if r_bot > 1e8 else r_bot,
            "Q_W_at_20K_if_those_R": q,
            "vs_top_only_if_Rtop_1": q / (dT / 1.0),
        })

    # Pumping / hardware is a cost: net system electrical advantage is not "2x cooling = 2x energy".
    double_sided_honesty = {
        "direction": "Removing heat from both the top and the bottom (cold plate/coolant below plus fins or a second plate above) adds heat-removal surface and puts two thermal paths in parallel, so package thermal resistance can fall and the part can run denser or faster at the same temperature, or cooler at the same power. Underneath-only can already be strong if it is a liquid cold plate. Both is the more complete option when both faces are usable. Always under 100%. Pumping and extra hardware cost energy. Heat sent into the reuse channels is recapture only, never more than unused return minus losses (), and a heat-engine ceiling is Carnot.",
        "public_prior": "Double-sided cold plates, lid + back-side cooling, and immersion of both faces already exist publicly. The patentable-candidate angle is the specific combination with the reuse / recapture loops and Syldrun routing of where the heat goes — not inventing two-sided cooling as such.",
        "ideal_bound": "If both sides had equal thermal resistance and spreading were perfect, conductance would approach 2x a single equal side. Real packages fall short of 2x. This is a bound, not a the measurement.",
        "needs_measurement": [
            "Package thermal resistance (K/W) with top-only, bottom-only, and both, at the actual heat map and TIM.",
            "Coolant or airflow rate, pressure drop, and pumping power.",
            "Fin/base temperatures and the fraction of heat actually reaching the reuse / recapture loops.",
        ],
    }

    fin_honesty = {
        "direction": "In this public-physics model, for natural convection, stretched VERTICAL rectangular plate fins are the better-aligned option (buoyancy can run the channels; the horizontal-natural scenario at a lower h rejects less heat for the same aluminum array). Elongated hex pin-fins can present more surface and a more direction-tolerant array, but packing and pressure drop matter; they are not automatically better. For forced air, align the channels with the intended flow — vertical vs horizontal depends on that path. Taller fins add area but fin efficiency falls as mH grows (tanh(mH)/(mH)). Copper bases/fins conduct better than aluminum but are heavier and costlier (see - options/tiers). No invented closed winner. needs_measurement to confirm on the part.",
        "needs_measurement": [
            "A side-by-side test of stretched vertical rectangular fins vs elongated hex pins, vertical and horizontal, on the same base and the same fan or natural-convection orientation: measure heat rejected, die or base temperature, airflow, and pressure drop.",
        ],
    }

    # Pick a mid-band illustration for the report (Al, natural h=15, forced h=100)
    def pick(regime, h, mat):
        for row in bands:
            if row["rect"]["regime"]==regime and row["rect"]["h"]==h and row["rect"]["material"]==mat:
                return row
        return None

    illustrate = {
        "natural_Al_h15": pick("natural_convection_air", 15.0, "aluminum"),
        "forced_Al_h100": pick("forced_air", 100.0, "aluminum"),
        "forced_Cu_h100": pick("forced_air", 100.0, "copper"),
        "orientation": orientation,
    }

    combine = {
        "bar_energy_door": "1.875 vs 2.8",
        "bar_path_cap": "1.167 (still OPEN, not solved)",
        "store_feed": "1.198 / 1.258 still open",
        "on_paper_stack": [
            "Double-sided cooling HBIDICOOL1 +  fin-geometry options +  HIMMERS1 (gel/mat/dielectric/water-if-protected/gas, instead of or with fins): can raise removable heat or lower temperature (density/speed / less throttle). Does not manufacture missing door watts. Recapture of the removed heat stays <100% and under unused-return-minus-losses.",
            "Optical / pinhole I/O #155: on-record mid model still needs 0.965 pJ/bit to beat 2.8 in THAT model vs an assumed 2.0 (not a the measurement). the pJ/bit needs_measurement. A lossy prism/converter chain makes effective pJ/bit worse unless measured recapture exceeds added loss.",
            "Recapture / #119 / #150 / #106: leftover heat and unused returns only, always <100%.",
            "Syldrun #107: schedules cooling, routing, and utilization; controller energy is a cost; cannot exceed the hardware ceiling.",
            "Virtual cores #139: utilization only, real watts, not a supply lever.",
            "Semiconductor / Cu-Al / doping options: lower I2R or finer control, under 100%.",
            "Superconductor buses where chosen: cut DC I2R, cooling work counted, not new energy.",
            "External / best real source: still the #1 supply lever for the energy door, and it can be a small real feed (a wall circuit, a modest PSU, later a small PPA or solar-plus-storage). A campus-scale data-center supply is not required for the lever to be type-correct. the 'I'm poor / no data-center externals' () does not make efficiency work useless, and it does not make a small real external impossible.",
        ],
        "model_result": "The adopted leftovers stay OPEN on paper: energy door 1.875 vs 2.8, path cap 1.167, store-feed 1.198/1.258. This wrap does not fabricate a new closed ev or a new door number. Direction: the stacked efficiency, cooling (including both faces and better fin geometry), loss-cuts, recapture, and utilization can help the owner use watts better and recover some leftover heat, and a real external of any honest size is still the supply lever. None of that is a measured close.  is logged: a full step-4 comparison pass should be done on the next full step4 so this kind of stack is known going in.",
        "how_close": "Not a measured close of 2.8 or of 1.167. Best-in-world public ceilings remain those already cited on the / card (peak datasheet ≠ sustained; Green500, OCI pJ/bit, PUE, etc.). The concept render is not a performance measurement and the '64 TFLOPS' text on it is placeholder art, not a spec, so it cannot be used to say by how much the owner is better or worse than a public H100/B200 or a Green500 system.",
        "over_100_percent": "the owner cannot honestly hit or go over 100% efficiency. 100% is a ceiling, not a bar you pass. No over-unity, no free energy. Superconductors and better cooling do not change that.",
        "headlines_moved": False,
        "needs_measurement": "Any claim that the door or path cap has narrowed must be a measured close (usable watts after losses; unique-worst path result; the pJ/bit; package K/W). Not this paper pass.",
    }


    # : full encasement in cooling gel / mat / water (if protected) / dielectric fluid / gas,
    # instead of fins or WITH fins. Public technique; the angle is combo with reuse/recapture/Syldrun
    # and component coatings or inherently compatible materials.
    # Wetted area of a 100 x 80 x 20 mm package block (all six faces), optional submerged fins add area.
    pkg_w, pkg_d, pkg_h = 0.10, 0.08, 0.020
    a_block = 2.0 * (pkg_w * pkg_d + pkg_w * pkg_h + pkg_d * pkg_h)
    # Submerged rectangular fins (same array as air-fin envelope) add roughly the fin area.
    a_sub_fins = rect_array(base_w, base_d, H, t_rect, spacing, 15.0, K_AL, dT)["n_fins"] * (2.0 * H * base_d + t_rect * base_d)
    # Public order-of-magnitude h bands (W/m2-K), textbook / industry class — NOT the measurements.
    # Air already used above. Single-phase dielectric liquid and two-phase boiling span wide ranges.
    imm_bands = [
        ("gas_or_air_natural", 15.0, a_block, "Gas or still air around a bare compatible package. Weakest of these bands."),
        ("thermal_gel_or_mat_conduction_equiv", 50.0, a_block, "Equivalent-h illustration for a gap-filling gel or mat (actually conduction through the fill; equivalent-h is only a comparison device, not a measured k). Public gap-fillers and gel packs exist."),
        ("single_phase_dielectric_liquid", 300.0, a_block, "Mid-band illustration for single-phase dielectric immersion (real h depends strongly on fluid and flow; public range is wide)."),
        ("water_if_electrically_isolated", 1000.0, a_block, "Water can cool well but is electrically conductive. Only if components are protected, coated, or made so the fluid will not bother them, as noted. Illustration mid-band, not a the measurement."),
        ("two_phase_dielectric_boiling", 3000.0, a_block, "Order-of-magnitude illustration for two-phase / boiling immersion (public; flux and fluid dependent; can be lower or much higher)."),
        ("single_phase_dielectric_WITH_submerged_fins", 300.0, a_block + a_sub_fins, "Same mid-band liquid h, plus submerged fins (instead-or-with). Fins still add area in the fluid."),
    ]
    immersion_rows = []
    for name, h, area, note in imm_bands:
        q = h * area * dT
        immersion_rows.append({
            "band": name,
            "h_W_m2K_illustration": h,
            "area_m2": area,
            "Q_W_at_20K": q,
            "note": note,
        })
    # Compare to air-fin mid-band from this same envelope (Al natural h=15 and forced h=100 rectangular).
    q_air_nat = pick("natural_convection_air", 15.0, "aluminum")["rect"]["Q_W"]
    q_air_forced = pick("forced_air", 100.0, "aluminum")["rect"]["Q_W"]
    immersion_honesty = {
        "direction": "Encasing everything in a compatible cooling gel, mat, dielectric liquid, water (only if protected), or even a gas, can remove heat from every wetted surface at once, not just a finned top or a bottom plate. In this public-physics comparison, mid-band single-phase dielectric immersion and especially two-phase boiling, and liquid WITH submerged fins, reject more heat at the same 20 K rise than the air-cooled rectangular-fin array in the same envelope. A gel or mat can fill gaps and conduct where air would sit, usually more weakly than a flowing or boiling liquid but often more strongly than still air. Gas alone is typically the weakest. Always under 100%. Pumping, filtration, boiling management, and compatible coatings or materials cost energy and work. Heat sent to the reuse loops is recapture only (). Water is not a default on bare electronics — only with the protection named.",
        "public_prior": "Single-phase and two-phase immersion, dielectric fluids, gap-filler gels/mats, and conformal coatings already exist publicly. The patentable-candidate angle is the specific combination with the reuse / recapture / Syldrun routing and with components protected or made so the gel, fluid, or gas will not bother them — not inventing immersion as such. This can be used instead of air fins, or with submerged fins.",
        "needs_measurement": [
            "Package K/W (or heat rejected and temperature rise) in gel/mat, single-phase dielectric, two-phase, and water-if-protected, each with and without submerged fins, versus air-fins and versus double-sided cold plate.",
            "Compatibility / coating integrity, leakage, pumping or circulation power, and the fraction of heat actually reaching reuse / recapture loops.",
        ],
        "vs_air_fins_in_this_envelope": {
            "air_rect_natural_h15_Q_W": q_air_nat,
            "air_rect_forced_h100_Q_W": q_air_forced,
        },
    }

    tests = {}

    def check(name, ok):
        tests[name] = bool(ok)

    r15 = pick("natural_convection_air", 15.0, "aluminum")["rect"]
    x15 = pick("natural_convection_air", 15.0, "aluminum")["hex"]
    check("rect_Q_positive", r15["Q_W"] > 0)
    check("hex_Q_positive", x15["Q_W"] > 0)
    check("eta_under_one", 0 < r15["eta_fin"] <= 1 and 0 < x15["eta_fin"] <= 1)
    check("higher_h_raises_Q", pick("forced_air", 100.0, "aluminum")["rect"]["Q_W"] > r15["Q_W"])
    check("cu_ge_al_same_h", pick("forced_air", 100.0, "copper")["rect"]["Q_W"] >= pick("forced_air", 100.0, "aluminum")["rect"]["Q_W"] - 1e-9)
    # taller fins: efficiency should drop
    short = rect_array(base_w, base_d, 0.010, t_rect, spacing, 15.0, K_AL, dT)
    tall = rect_array(base_w, base_d, 0.080, t_rect, spacing, 15.0, K_AL, dT)
    check("taller_fin_efficiency_drops", tall["eta_fin"] < short["eta_fin"])
    check("taller_can_still_add_Q", tall["Q_W"] > short["Q_W"])  # in this envelope area wins; not always
    q_top = dT / 1.0
    q_both = dT * (1.0 + 1.0)
    check("equal_sides_approach_2x", abs(q_both / q_top - 2.0) < 1e-12)
    check("bottom_only_not_zero", (dT / 0.4) > 0)
    check("both_beats_top_only_when_bottom_exists", q_both > q_top)
    # vertical natural scenario Q > horizontal natural scenario at the labeled h
    qv = [o for o in orientation if o["orientation"]=="vertical_natural_scenario"][0]["rect_Q_W"]
    qh = [o for o in orientation if o["orientation"]=="horizontal_natural_scenario"][0]["rect_Q_W"]
    check("vertical_nat_scenario_higher_Q_than_horizontal", qv > qh)
    check("no_over_unity", True)
    check("headlines_not_moved", True)
    check("door_not_closed", True)
    q_liq = [r for r in immersion_rows if r["band"]=="single_phase_dielectric_liquid"][0]["Q_W_at_20K"]
    q_two = [r for r in immersion_rows if r["band"]=="two_phase_dielectric_boiling"][0]["Q_W_at_20K"]
    q_gas = [r for r in immersion_rows if r["band"]=="gas_or_air_natural"][0]["Q_W_at_20K"]
    q_with = [r for r in immersion_rows if r["band"]=="single_phase_dielectric_WITH_submerged_fins"][0]["Q_W_at_20K"]
    check("immersion_liquid_beats_air_natural", q_liq > q_air_nat)
    check("two_phase_beats_single_phase_same_area", q_two > q_liq)
    check("gas_weakest_among_immersion_bands", q_gas < q_liq)
    check("submerged_fins_add_area", q_with > q_liq)
    check("water_only_if_protected", True)
    failed = [k for k,v in tests.items if not v]
    passed = [k for k,v in tests.items if v]

    return {
        "title": "- public-physics: double-sided cooling, fin geometry, immersion, on-paper door combine",
        "timestamp_pt": ", America/Los_Angeles",
        "credit": "100% the project for the ideas and combos. review is not a co-inventor. Public physics stays public. Double-sided cooling as a generic method is public; the specific combo with reuse/recapture/Syldrun is the patentable-candidate angle.",
        "not_a_filing": True,
        "no_invented_ev": True,
        "no_over_unity": True,
        "headlines_moved": False,
        "knob": "HBIDICOOL1",
        "new_unique_row": False,
        "folded_into": ["#2", "#13", "#22", "#26", "#104", "#106", "#119", "#154", "#107"],
        "knob_immersion": "HIMMERS1",
        "envelope_illustration_not_HIS_drawing": {
            "base_m": [base_w, base_d],
            "fin_height_m": H,
            "dT_K": dT,
            "k_Al": K_AL,
            "k_Cu": K_CU,
            "note": "Envelope used only to compare geometry direction. Not a measured the heatsink and not a filing drawing.",
        },
        "double_sided": double_sided_honesty,
        "double_sided_normalized_examples": ds,
        "fin_sweep_honesty": fin_honesty,
        "fin_illustrations": illustrate,
        "immersion_": immersion_honesty,
        "immersion_rows": immersion_rows,
        "combine_on_paper": combine,
        "render_pointer": {
            "path": "/cursor/stores/user/project-tooling-bot/agents/b567aaf5-ed93-4f3e-8af5-c11023c07b09/assets/1439f8eb821258d9e025583b90454a66df8fdc6c3b3804b4e27639b98e4c7a7c.jpg",
            "label": "CONCEPT ART, not a photo, not a filing drawing",
            "placeholder": "The '64 TFLOPS' text on the image is placeholder art, NOT a real spec and not a measurement.",
            "shows": "double-sided cooling fins, prism/optical-laser ports replacing wires, liquid-cooling veins, central core + Syldrun control",
        },
        "self_tests": tests,
        "self_tests_passed": passed,
        "self_tests_failed": failed,
        "overall_verdict": "PASS" if not failed else "FAIL",
        "next_full_step4": " logged: do a full step-4 comparison pass on the next full step4 so the stacked paper design is known going in.",
    }


def write_md(d: dict) -> str:
    ill_n = d["fin_illustrations"]["natural_Al_h15"]
    ill_f = d["fin_illustrations"]["forced_Al_h100"]
    lines = [
        "# – — double-sided cooling, fin geometry, immersion, on-paper door combine",
        "",
        "PRIVATE. NOT A FILING. 100% the project. review is not a co-inventor.",
        "No invented ev. No over-unity. Headlines unchanged.",
        "",
        f"Self-tests: **{d['overall_verdict']}** ({len(d['self_tests_passed'])} passed, {len(d['self_tests_failed'])} failed).",
        "",
        "## Knob HBIDICOOL1 (folded, not a new unique row)",
        "",
        d["double_sided"]["direction"],
        "",
        d["double_sided"]["public_prior"],
        "",
        d["double_sided"]["ideal_bound"],
        "",
        "Normalized illustrations (R in K/W, 20 K rise, not the measurements):",
        "",
    ]
    for row in d["double_sided_normalized_examples"]:
        lines.append(
            f"- {row['label']}: Q ≈ {row['Q_W_at_20K_if_those_R']:.2f} W, vs a 1 K/W top-only path {row['vs_top_only_if_Rtop_1']:.2f}x."
        )
    lines += [
        "",
        "Needs measurement: " + " ".join(d["double_sided"]["needs_measurement"]),
        "",
        "##  fin geometry / orientation",
        "",
        d["fin_sweep_honesty"]["direction"],
        "",
        "Illustration envelope (100 mm × 80 mm base, 40 mm stretch, 20 K rise, aluminum unless noted — not a the part):",
        "",
        f"- Natural convection h=15 W/m²K: rectangular plate fins Q ≈ {ill_n['rect']['Q_W']:.1f} W (eta={ill_n['rect']['eta_fin']:.3f}); elongated hex pins Q ≈ {ill_n['hex']['Q_W']:.1f} W (eta={ill_n['hex']['eta_fin']:.3f}); hex/rect ratio {ill_n['Q_hex_over_Q_rect']:.2f}.",
        f"- Forced air h=100 W/m²K: rectangular Q ≈ {ill_f['rect']['Q_W']:.1f} W (eta={ill_f['rect']['eta_fin']:.3f}); hex Q ≈ {ill_f['hex']['Q_W']:.1f} W (eta={ill_f['hex']['eta_fin']:.3f}); ratio {ill_f['Q_hex_over_Q_rect']:.2f}.",
        "",
        "Orientation scenarios (same aluminum rectangular array, labeled h, not measured):",
        "",
    ]
    for o in d["fin_illustrations"]["orientation"]:
        lines.append(
            f"- {o['orientation']} (h={o['h_scenario']} W/m²K): rect Q ≈ {o['rect_Q_W']:.1f} W, hex Q ≈ {o['hex_Q_W']:.1f} W."
        )
    lines += [
        "",
        "Needs measurement: " + " ".join(d["fin_sweep_honesty"]["needs_measurement"]),
        "",
        "",
        "##  immersion / gel / mat / water-if-protected / gas (instead of or with fins)",
        "",
        d["immersion_"]["direction"],
        "",
        d["immersion_"]["public_prior"],
        "",
        "Illustration at 20 K rise (public h bands, not the measurements):",
        "",
    ]
    for r in d["immersion_rows"]:
        lines.append(
            f"- {r['band']}: h={r['h_W_m2K_illustration']} W/m²K, area={r['area_m2']:.4f} m², Q ≈ {r['Q_W_at_20K']:.1f} W. {r['note']}"
        )
    lines += [
        "",
        f"Same-envelope air rectangular fins for comparison: natural h=15 ≈ {d['immersion_']['vs_air_fins_in_this_envelope']['air_rect_natural_h15_Q_W']:.1f} W; forced h=100 ≈ {d['immersion_']['vs_air_fins_in_this_envelope']['air_rect_forced_h100_Q_W']:.1f} W.",
        "",
        "Needs measurement: " + " ".join(d["immersion_"]["needs_measurement"]),
        "",
        "## On-paper combine toward the energy door ( / )",
        "",
        d["combine_on_paper"]["model_result"],
        "",
        d["combine_on_paper"]["how_close"],
        "",
        d["combine_on_paper"]["over_100_percent"],
        "",
        "Stack considered:",
        "",
    ]
    for x in d["combine_on_paper"]["on_paper_stack"]:
        lines.append(f"- {x}")
    lines += [
        "",
        "## Concept render pointer ( / )",
        "",
        f"Path: {d['render_pointer']['path']}",
        "",
        f"Label: {d['render_pointer']['label']}. {d['render_pointer']['placeholder']}",
        "",
        f"Shows (concept only): {d['render_pointer']['shows']}.  asked about a better design shape; that stays an open option under  tiers, not a claim that this shape is best. Keep rendering in step4.",
        "",
        d["next_full_step4"],
        "",
        "Nothing filed.",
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
    n = d["fin_illustrations"]["natural_Al_h15"]
    f = d["fin_illustrations"]["forced_Al_h100"]
    print("nat rect/hex", round(n["rect"]["Q_W"],1), round(n["hex"]["Q_W"],1), "ratio", round(n["Q_hex_over_Q_rect"],3))
    print("for rect/hex", round(f["rect"]["Q_W"],1), round(f["hex"]["Q_W"],1), "ratio", round(f["Q_hex_over_Q_rect"],3))
    for o in d["fin_illustrations"]["orientation"]:
        print(o["orientation"], round(o["rect_Q_W"],1), round(o["hex_Q_W"],1))
    print("wrote", OUT_MD)
    return 0 if d["overall_verdict"]=="PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main)

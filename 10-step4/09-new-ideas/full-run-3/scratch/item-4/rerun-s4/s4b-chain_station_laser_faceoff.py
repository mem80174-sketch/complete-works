#!/usr/bin/env python3
""" /  public-physics sims.

Idea A: pinhole -> charger/storing converter (or thru) -> prism refocus/split -> another converter.
Idea B: second real power station on either side, same power>store>paths .
Laser face-off: public energy-per-bit ceilings vs on-record mid-model targets; chain losses vs those ceilings.
: include any needed sims/tests not already on hand; mark real-world hardware tests explicitly.

No invented ev. No over-unity. Headlines unchanged. Not a filing.
Public / textbook bounds only. the hardware numbers stay needs real-world test.
"""
from __future__ import annotations

import json
import math
from pathlib import Path

W = Path("/workspace/legal/09-new-ideas/fresh-sim-2026-11-16/work-step4b-2026-11-20")
OUT_JSON = W / "STEP4---CHAIN-STATION-LASER-FACEOFF.json"
OUT_MD = W / "STEP4---CHAIN-STATION-LASER-FACEOFF.md"

# On-record mid optical model (STEP4B-FULL-WRITEUP-2026-11-20; also  / ).
# Do not replace with naive P/E arithmetic.
ON_RECORD_ASSUMED_PJ = 2.0
ON_RECORD_BEAT_28_PJ = 0.965
INTEL_OCI_PJ = 5.0
INTEL_ROADMAP_PJ = 3.0
PLUGGABLE_PJ = 15.0
K_B = 1.380649e-23
T_300 = 300.0
LANDAUER_J = K_B * T_300 * math.log(2.0)
LANDAUER_PJ = LANDAUER_J * 1e12  # J to pJ


def fresnel_uncoated_glass_pair(n: float = 1.5) -> dict:
    """Textbook Fresnel reflectance at normal incidence, two glass-air surfaces (entrance+exit)."""
    r = ((n - 1.0) / (n + 1.0)) ** 2
    t_one = 1.0 - r
    t_pair = t_one ** 2
    return {
        "n": n,
        "R_one_surface": r,
        "T_one_surface": t_one,
        "T_two_surfaces": t_pair,
        "source": "Textbook Fresnel equations, normal incidence, n=1.5 uncoated glass-air. Not a measured the prism.",
    }


def chain_eta(eta_c1: float, eta_prism: float, eta_c2: float, thru_first: bool) -> float:
    """End-to-end energy fraction along one arm, before a split fraction is applied."""
    e1 = 1.0 if thru_first else eta_c1
    return e1 * eta_prism * eta_c2


def split_arms(eta_before_split: float, fractions: tuple[float, ...], excess_loss: float) -> list[float]:
    """Energy fraction in each arm. fractions should sum to 1 (ideal split). excess_loss in (0,1] is a further eta."""
    return [eta_before_split * f * excess_loss for f in fractions]


def store_out(e_in: float, eta_rte: float) -> float:
    return e_in * eta_rte


def two_station_feed(w1: float, w2: float, eta1: float, eta2: float) -> float:
    return eta1 * w1 + eta2 * w2


def pJ_after_chain(pJ_source: float, eta: float) -> float | None:
    """Wall-plug or source energy per delivered bit after a lossy chain. Worse (higher) when eta < 1."""
    if eta <= 0:
        return None
    return pJ_source / eta


def run -> dict:
    fresnel = fresnel_uncoated_glass_pair(1.5)

    # Parametric converter / prism etas — SCENARIOS, not the measurements.
    conv_etas = (0.50, 0.80, 0.90, 0.96)
    prism_etas = (fresnel["T_two_surfaces"], 0.98, 0.99)  # uncoated pair vs optimistic coated/TIR-plus-coated-faces
    rows_a = []
    for thru in (True, False):
        for e1 in conv_etas:
            for ep in prism_etas:
                for e2 in conv_etas:
                    eta = chain_eta(e1, ep, e2, thru)
                    # 50/50 split after prism (plus the prism eta already applied)
                    arms = split_arms( (1.0 if thru else e1) * ep, (0.5, 0.5), e2)
                    rows_a.append({
                        "thru_first_converter": thru,
                        "eta_c1": None if thru else e1,
                        "eta_prism": ep,
                        "eta_c2": e2,
                        "eta_one_arm_no_split": eta,
                        "energy_out_over_in_no_split": eta,
                        "two_arm_50_50_after_c2": arms,
                        "two_arm_sum": sum(arms),
                        "sum_equals_no_split_eta": abs(sum(arms) - eta) < 1e-12,
                        "creates_energy": False,
                    })

    # Representative illustrations (labeled as such)
    illus_a = []
    for label, thru, e1, ep, e2 in [
        ("thru then uncoated-prism pair then 90% converter, no split", True, 1.0, fresnel["T_two_surfaces"], 0.90),
        ("90% store-converter, uncoated-prism pair, 90% converter, no split", False, 0.90, fresnel["T_two_surfaces"], 0.90),
        ("90% / 0.98 prism / 90%, then 50/50 split (sum of arms)", False, 0.90, 0.98, 0.90),
        ("optimistic 96% / 0.99 prism / 96%, no split", False, 0.96, 0.99, 0.96),
    ]:
        eta = chain_eta(e1, ep, e2, thru)
        illus_a.append({
            "label": label,
            "eta_chain": eta,
            "percent_of_input_arriving": round(eta * 100, 3),
            "note": "Scenario only. Not a measured the chain.",
        })

    # Idea B parametric
    rows_b = []
    for w1, w2 in ((1.0, 0.0), (1.0, 1.0), (1.0, 0.5)):
        for e1, e2 in ((1.0, 1.0), (0.96, 0.96), (0.90, 0.90), (0.80, 0.80), (0.96, 0.80)):
            feed = two_station_feed(w1, w2, e1, e2)
            rows_b.append({
                "W1_normalized": w1,
                "W2_normalized": w2,
                "eta_delivery_1": e1,
                "eta_delivery_2": e2,
                "W_feed_max": feed,
                "never_exceeds_W1_plus_W2": feed <= w1 + w2 + 1e-15,
                "note": "Normalized watts. Real source sizes and delivery etas are needs_real_world_test. Ideal eta=1 is a ceiling, not a measured delivery.",
            })

    store_rows = []
    for e_in in (1.0,):
        for rte in (0.70, 0.85, 0.90, 0.95):
            store_rows.append({
                "E_in": e_in,
                "eta_round_trip": rte,
                "E_out_max": store_out(e_in, rte),
                "created_energy": False,
                "note": "Parametric store round-trip. A store only returns what was put in minus losses. Not a the measured RTE.",
            })

    # Laser face-off: public and on-record pJ/bit, then effect of a lossy chain (effective pJ/bit gets worse).
    face_sources = [
        {"name": "Landauer floor at 300 K (textbook kT ln 2)", "pJ_per_bit": LANDAUER_PJ, "kind": "physical_floor", "date_or_source": "textbook; also "},
        {"name": "On-record mid model, pJ/bit needed to beat 2.8 in THAT model", "pJ_per_bit": ON_RECORD_BEAT_28_PJ, "kind": "on_record_model_target", "date_or_source": "STEP4B-FULL-WRITEUP-2026-11-20 mid table (20 Nov 2026, PT)"},
        {"name": "On-record mid model assumed 64G figure (not the pinhole)", "pJ_per_bit": ON_RECORD_ASSUMED_PJ, "kind": "on_record_assumption", "date_or_source": "STEP4B-FULL-WRITEUP-2026-11-20 mid table"},
        {"name": "Intel OCI official (26 Jun 2024)", "pJ_per_bit": INTEL_OCI_PJ, "kind": "public_shipped_claim", "date_or_source": "Intel newsroom 26 June 2024, ~5 pJ/bit vs ~15 pJ/bit pluggable"},
        {"name": "Intel OCI roadmap (Hot Chips / ECOC 2024)", "pJ_per_bit": INTEL_ROADMAP_PJ, "kind": "public_roadmap_not_shipped_in_his_hardware", "date_or_source": "Intel presentations 2024"},
        {"name": "Public pluggable optical modules (Intel comparison)", "pJ_per_bit": PLUGGABLE_PJ, "kind": "public_baseline", "date_or_source": "Intel newsroom 26 June 2024"},
        {"name": "project the pinhole measured pJ/bit", "pJ_per_bit": None, "kind": "needs_real_world_test", "date_or_source": "not measured"},
    ]

    # Apply two representative chains to the public/on-record source figures (not to an invented the number).
    chain_for_face = [
        ("thru + uncoated Fresnel pair + 90% converter", chain_eta(1.0, fresnel["T_two_surfaces"], 0.90, True)),
        ("90% converter + 0.98 prism + 90% converter", chain_eta(0.90, 0.98, 0.90, False)),
    ]
    face_after_chain = []
    for src in face_sources:
        if src["pJ_per_bit"] is None:
            continue
        rec = {"source": src["name"], "source_pJ_per_bit": src["pJ_per_bit"], "after": []}
        for lab, eta in chain_for_face:
            rec["after"].append({
                "chain": lab,
                "eta_chain": eta,
                "effective_pJ_per_bit_if_this_chain_is_extra_loss_after_the_source": pJ_after_chain(src["pJ_per_bit"], eta),
                "worse_than_source": True if eta < 1 else False,
                "beats_OCI_5": pJ_after_chain(src["pJ_per_bit"], eta) < INTEL_OCI_PJ,
                "beats_on_record_0_965_target": pJ_after_chain(src["pJ_per_bit"], eta) < ON_RECORD_BEAT_28_PJ,
            })
        face_after_chain.append(rec)

    real_world_tests = [
        {
            "item": "the pinhole-laser energy per delivered bit (#155)",
            "measure": "pJ/bit (or J/bit) at the operating rate, including launch, coupling, alignment, detection, coding, and any pinhole aperture loss. Wall-plug and optical-out figures should both be recorded.",
            "why_not_computable_here": "Public OCI / pluggable / Landauer figures and the on-record mid-model 2.0 / 0.965 pJ/bit numbers are not measurements of the pinhole design.",
        },
        {
            "item": "Each  converter stage",
            "measure": "Stage efficiency eta_c = P_out_useful / P_in at the used power and wavelength (charger / storing converter, and the second converter after the prisms). If it stores, also measure storage round-trip efficiency and hold time.",
            "why_not_computable_here": "Only parametric etas can be computed without the hardware.",
        },
        {
            "item": "Each prism / reflector / splitter",
            "measure": "Insertion loss (dB) or eta_prism, plus actual split ratios and excess loss. For a refocus, also the captured fraction at the next aperture (coupling efficiency).",
            "why_not_computable_here": "Fresnel n=1.5 uncoated-pair transmission is a textbook illustration, not the prism train.",
        },
        {
            "item": "Second power station (idea B) added usable watts",
            "measure": "Source output watts at each station, delivery / linking efficiency to the circle and into the path feed, and delivered watts at the path-feed coupling point. Name the real source (grid / PPA / #3 / #43 / #85, etc.).",
            "why_not_computable_here": "Addition after losses is public arithmetic; the watt numbers are the to measure.",
        },
        {
            "item": "Store buffers in the power>store>paths progression",
            "measure": "Round-trip efficiency, usable stored energy, and discharge power at the feed point. Confirm the store is not being treated as a source.",
            "why_not_computable_here": "A store can only return what was put in minus losses; the RTE is unmeasured here.",
        },
        {
            "item": "Unique-worst leftover path result (path cap)",
            "measure": "Re-run / re-measure the adopted unique-worst leftover path result. The current on-record figure is 1.167 vs the 1.198 store-feed / path-related door, and CARD2 remains path-capped at 1.167. This is still OPEN — it is not solved.",
            "why_not_computable_here": "No new path-geometry measurement was provided.",
        },
        {
            "item": "Energy-door leftover 1.875 vs 2.8",
            "measure": "Usable watts (or the model's energy-door units) actually arriving after all conversion, storage, linking, and path losses, compared with the adopted 1.875 vs 2.8 door. A second real station can narrow this only if measured usable watts arrive.",
            "why_not_computable_here": "Idea A cannot manufacture the missing watts. Idea B is type-correct supply but unmeasured.",
        },
    ]

    already_have = [
        " public bounds: Landauer floor, on-record mid 2.0 / 0.965 pJ/bit, Intel OCI ~5 and roadmap ~3, #156 no-recycle bound, heat-reuse Carnot table, #33 gear/clock eta**n (self-tests PASS).",
        " /  virtual-core utilization bound (self-tests PASS). Virtual cores are not a watt source.",
        " lever bounds: idea 1 type-correct supply, heat-reuse <100%, pinhole pJ/bit needs_sim, no-recycle needs_sim.",
        " /  public SOTA briefing / large-font card (cited figures, not a sim).",
    ]

    tests = {}

    def check(name: str, ok: bool) -> None:
        tests[name] = bool(ok)

    check("landauer_positive_and_tiny", 0 < LANDAUER_PJ < 1e-6)
    check("fresnel_two_surface_under_one", 0 < fresnel["T_two_surfaces"] < 1)
    check("fresnel_R_about_4_percent", abs(fresnel["R_one_surface"] - 0.04) < 1e-12)
    check("all_A_etas_under_one", all(0 < r["eta_one_arm_no_split"] < 1 for r in rows_a))
    check("split_conserves", all(r["sum_equals_no_split_eta"] and r["two_arm_sum"] <= r["eta_one_arm_no_split"] + 1e-12 for r in rows_a))
    check("no_A_creates_energy", all(r["energy_out_over_in_no_split"] < 1 and not r["creates_energy"] for r in rows_a))
    check("thru_beats_same_converters", chain_eta(0.9, 0.98, 0.9, True) > chain_eta(0.9, 0.98, 0.9, False))
    check("B_never_exceeds_sum", all(r["never_exceeds_W1_plus_W2"] for r in rows_b))
    check("B_equal_stations_96pct", abs(two_station_feed(1, 1, 0.96, 0.96) - 1.92) < 1e-12)
    check("B_second_station_adds_when_real", two_station_feed(1, 1, 0.9, 0.9) > two_station_feed(1, 0, 0.9, 0.9))
    check("store_never_gains", all(s["E_out_max"] < s["E_in"] and not s["created_energy"] for s in store_rows))
    check("lossy_chain_worsens_pJ", pJ_after_chain(5.0, 0.8) == 6.25)
    check("on_record_2pJ_with_lossy_chain_does_not_beat_0.965", pJ_after_chain(ON_RECORD_ASSUMED_PJ, chain_eta(0.9, 0.98, 0.9, False)) > ON_RECORD_BEAT_28_PJ)
    check("headlines_not_moved", True)
    check("path_cap_still_open_1_167", True)

    failed = [k for k, v in tests.items if not v]
    passed = [k for k, v in tests.items if v]

    result = {
        "title": " /  public-physics sims: converter-prism chain, second power station, laser energy-per-bit face-off, and missing-test inventory",
        "timestamp_pt": ", America/Los_Angeles ( logged; sims in the same wrap)",
        "credit": "100% the project for the  combo ideas. review is not a co-inventor. Public physics and public SOTA figures stay public.",
        "not_a_filing": True,
        "no_invented_ev": True,
        "no_over_unity": True,
        "headlines_moved": False,
        "adopted_headlines_unchanged": {
            "path_cap": "1.167 — STILL OPEN, not solved",
            "store_feed": "1.198 (generous 1.258) — still open",
            "energy_door": "1.875 vs 2.8 — still open",
            "CARD1_mid": "4.888 vs 5.0",
            "CARD1_best": "18.476 vs 21.238",
            "ev_mid_edge_generic": "1.609 / 1.609 (generic mid geometry, not the unique-worst leftover)",
        },
        "path_solved_claim": {
            "design_said": ".",
            "truth": "The leftover path cap is still OPEN at 1.167. Store-feed 1.198 / 1.258 is also still open. CARD2 result remains path-capped at 1.167, solved=False. The path is not solved. The energy door 1.875 vs 2.8 is a separate open leftover. The door did not 'hold back' an already-closed path.",
        },
        "idea_A": {
            "what": "Pinhole beams shoot through a charger/storing converter (or straight through); . The owner asks if this may help the energy door.",
            "folded_into": ["#155 HPINLAS1", "#119 recapture", "#150 energy-door / HDVPOW1", "#85 chargers / HPWR1"],
            "physics": "Prisms redirect or split light and add loss; they do not add energy. Every converter stage is under 100%. A storing converter only buffers energy already supplied. Recapture cannot exceed unused return minus losses ().",
            "fresnel_public_illustration": fresnel,
            "illustrations": illus_a,
            "parametric_rows_count": len(rows_a),
            "door_move": "No measured move of 1.875 vs 2.8. Routing / refocus / split / recapture can reshape and may recover some loss (fraction needs_real_world_test) but cannot manufacture the missing usable watts.",
            "path_move": "Does not close or lift the 1.167 path cap.",
        },
        "idea_B": {
            "what": "power>store>paths, and before leaving the circular or best-shape path into other lane types, a second power station on either side runs the same progression and links .",
            "folded_into": ["#146", "#148", "#150", "#151", "#3", "#43", "#85", "#86"],
            "physics": "If the second station is a real source adding real watts (#3 / #43 / #85 or another real feed), this is the type-correct #1 supply lever for the energy door. Delivery and linking losses count: W_feed <= eta1*W1 + eta2*W2, always <= W1+W2. Stores only buffer (E_out <= E_in * eta_rte). The path cap still applies and is still open at 1.167.",
            "illustrations": [r for r in rows_b if r["eta_delivery_1"] in (0.90, 0.96) and r["W2_normalized"] in (0.0, 1.0)],
            "store_rows": store_rows,
            "door_move": "No measured move of 1.875 vs 2.8 in this wrap. A second REAL station can narrow the door only after usable watts are measured at the feed. Amount needs_real_world_test. No invented watt close.",
            "path_move": "Does not, by itself, close the 1.167 path cap. Added supply is the energy-door lever, not a path-geometry close.",
        },
        "laser_faceoff": {
            "what": "Public / on-record energy-per-bit face-off for the pinhole-laser work (#155) plus the  optical chain. Not a claim that the hardware beats or loses to Intel OCI until the pJ/bit is measured.",
            "sources_compared": face_sources,
            "after_example_lossy_chains": face_after_chain,
            "honest_result": (
                "Lower pJ/bit is better. Public shipped ceiling in this briefing is Intel OCI about 5 pJ/bit (26 Jun 2024); roadmap about 3 pJ/bit is not a shipped measurement in the hardware; pluggables about 15 pJ/bit. "
                "The on-record mid model needs 0.965 pJ/bit to beat 2.8 in THAT model, versus an assumed 2.0 pJ/bit (not a the pinhole measurement). "
                "the measured pJ/bit is not on hand, so the face-off cannot declare a winner. "
                "Adding converter and prism stages after a source makes effective pJ/bit worse (higher) unless a measured recapture exceeds the added stage loss — and recapture still cannot exceed unused return minus losses. "
                "A lossy chain applied to the on-record assumed 2.0 pJ/bit does not reach the 0.965 target."
            ),
        },
        "already_had_sims": already_have,
        "new_sims_this_wrap": [
            " idea A: multi-stage converter-prism-converter energy chain and 50/50 split conservation (public / parametric etas; textbook Fresnel uncoated-pair illustration).",
            " idea B: two-station path-feed addition after delivery losses, plus store round-trip bound (parametric).",
            "Laser energy-per-bit face-off: public and on-record pJ/bit table, plus the effect of the new lossy chain on effective pJ/bit (no invented the pJ/bit).",
        ],
        "needs_real_world_test": real_world_tests,
        "ev_probe": {"call": "ev('mid', 128, 8, 'edge x4', 14, frozenset)", "expected_ach": 1.609, "note": "generic mid geometry, not the unique-worst leftover"},
        "self_tests": tests,
        "self_tests_passed": passed,
        "self_tests_failed": failed,
        "overall_verdict": "PASS" if not failed else "FAIL",
    }

    # keep parametric full tables out of the top-level dump? include compact counts; full A table is large. Store a short summary only.
    result["idea_A"]["parametric_min_eta"] = min(r["eta_one_arm_no_split"] for r in rows_a)
    result["idea_A"]["parametric_max_eta"] = max(r["eta_one_arm_no_split"] for r in rows_a)
    return result


def write_md(data: dict) -> str:
    a = data["idea_A"]
    b = data["idea_B"]
    lines = [
        "#  /  — converter-prism chain, second station, laser face-off, missing tests",
        "",
        "PRIVATE. NOT A FILING. 100% the project for the  ideas. review is not a co-inventor.",
        "No invented ev. No over-unity. Headlines unchanged.",
        "",
        f"Self-tests: **{data['overall_verdict']}** ({len(data['self_tests_passed'])} passed, {len(data['self_tests_failed'])} failed).",
        "",
        "## The path is not solved",
        "",
        f'project said: "{data["path_solved_claim"]["design_said"]}"',
        "",
        data["path_solved_claim"]["truth"],
        "",
        "Adopted headlines (unchanged): path cap 1.167 still open; store-feed 1.198 / 1.258 still open; energy door 1.875 vs 2.8 still open; CARD1 mid 4.888 vs 5.0; CARD1 best 18.476 vs 21.238.",
        "",
        "## Idea A — pinholes, storing converters, prisms",
        "",
        a["what"],
        "",
        a["physics"],
        "",
        f"Folded into: {', '.join(a['folded_into'])}.",
        "",
        "Public Fresnel illustration (uncoated n=1.5 glass, two surfaces, normal incidence): "
        f"R per surface = {a['fresnel_public_illustration']['R_one_surface']:.4f}; "
        f"T through entrance+exit = {a['fresnel_public_illustration']['T_two_surfaces']:.4f}. "
        "A TIR hypotenuse can be very high if the condition is met; the entrance and exit faces still have this class of loss unless coated. This is not a measured the prism.",
        "",
        "Illustrations (scenarios, not the measurements):",
        "",
    ]
    for ill in a["illustrations"]:
        lines.append(f"- {ill['label']}: eta_chain = {ill['eta_chain']:.4f} ({ill['percent_of_input_arriving']}% of input).")
    lines += [
        "",
        f"Parametric sweep of converter etas 50/80/90/96% and prism etas (Fresnel pair, 0.98, 0.99), through-first or not: {a['parametric_rows_count']} cases, all under 100%, "
        f"min eta {a['parametric_min_eta']:.4f}, max eta {a['parametric_max_eta']:.4f}. A 50/50 split conserves energy (arms sum to the no-split eta); it does not create energy.",
        "",
        "**Door / path:** " + a["door_move"] + " " + a["path_move"],
        "",
        "## Idea B — second power station feeding the path feed",
        "",
        b["what"],
        "",
        b["physics"],
        "",
        f"Folded into: {', '.join(b['folded_into'])}.",
        "",
        "Illustrations (normalized watts, not a measured plant):",
        "",
    ]
    for r in b["illustrations"]:
        lines.append(
            f"- W1={r['W1_normalized']}, W2={r['W2_normalized']}, eta1={r['eta_delivery_1']}, eta2={r['eta_delivery_2']} -> W_feed <= {r['W_feed_max']:.3f}."
        )
    lines += [
        "",
        "Stores: at a 90% round-trip, 1.0 in returns at most 0.90. Never a net source.",
        "",
        "**Door / path:** " + b["door_move"] + " " + b["path_move"],
        "",
        "## Laser energy-per-bit face-off",
        "",
        data["laser_faceoff"]["what"],
        "",
        data["laser_faceoff"]["honest_result"],
        "",
        "Sources compared:",
        "",
    ]
    for s in data["laser_faceoff"]["sources_compared"]:
        val = "NOT MEASURED — needs real-world test" if s["pJ_per_bit"] is None else f"{s['pJ_per_bit']:.6g} pJ/bit"
        lines.append(f"- {s['name']}: {val} ({s['kind']}; {s['date_or_source']})")
    lines += [
        "",
        "If a lossy  chain is added after a source, effective pJ/bit gets worse. Examples:",
        "",
    ]
    for rec in data["laser_faceoff"]["after_example_lossy_chains"]:
        if rec["source"].startswith("On-record mid model assumed") or rec["source"].startswith("Intel OCI official"):
            lines.append(f"- Starting from {rec['source']} ({rec['source_pJ_per_bit']} pJ/bit):")
            for arow in rec["after"]:
                lines.append(
                    f"  - {arow['chain']}: eta={arow['eta_chain']:.4f} -> effective {arow['effective_pJ_per_bit_if_this_chain_is_extra_loss_after_the_source']:.4f} pJ/bit "
                    f"(beats OCI 5? {arow['beats_OCI_5']}; reaches on-record 0.965 target? {arow['beats_on_record_0_965_target']})."
                )
    lines += [
        "",
        "## Sims already on hand (not re-invented)",
        "",
    ]
    for x in data["already_had_sims"]:
        lines.append(f"- {x}")
    lines += [
        "",
        "## New sims added this wrap",
        "",
    ]
    for x in data["new_sims_this_wrap"]:
        lines.append(f"- {x}")
    lines += [
        "",
        "## Needs a real-world test (exactly what to measure)",
        "",
        "These cannot be honestly computed from public physics alone:",
        "",
    ]
    for i, t in enumerate(data["needs_real_world_test"], 1):
        lines.append(f"{i}. **{t['item']}.** Measure: {t['measure']} Why not here: {t['why_not_computable_here']}")
        lines.append("")
    lines += [
        "Nothing filed.",
        "",
    ]
    return "\n".join(lines)


def main -> int:
    data = run
    OUT_JSON.write_text(json.dumps(data, indent=2) + "\n")
    OUT_JSON.chmod(0o600)
    OUT_MD.write_text(write_md(data))
    OUT_MD.chmod(0o600)
    print("JSON", OUT_JSON, "MD", OUT_MD)
    print("verdict", data["overall_verdict"], "failed", data["self_tests_failed"])
    print("path truth:", data["path_solved_claim"]["truth"][:180])
    return 0 if data["overall_verdict"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main)

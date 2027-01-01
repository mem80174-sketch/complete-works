#!/usr/bin/env python3
"""Public-property illustrations for  fiber / cable F3 answers.

Combine only the already-logged rows and words. Cite sources.
Cable cap respected. No invented ev. No over-unity.
Syldrun is a control layer only.
Illustration only. Not official ev. No headline move.
"""
from __future__ import annotations

import json
from pathlib import Path

HERE = Path(__file__).resolve.parent
OUT_JSON = HERE / "STEP4-SIMS--2026-11-22.json"
OUT_MD = HERE / "STEP4-SIMS--2026-11-22.md"

HONESTY = {
    "illustration_only": True,
    "official_ev": False,
    "headline_moved": False,
    "cards_remain_open_official": True,
    "fiber_card_F3_answered": True,
    "fiber_card_solved": False,
    "fiber_card_status": "partial",
    "measured_medium_ceiling_moved": False,
    "syldrun_is_control_only": True,
    "u_at_most_1": True,
    "each_pass_under_100_percent": True,
    "recapture_at_most_unused_leftover": True,
    "no_free_capacity": True,
    "no_over_unity": True,
    "cable_cap_respected": True,
    "light_cannot_be_pulled_like_a_charge": True,
    "leftovers_unchanged": {
        "path_cap": 1.167,
        "store_feed": "1.198 / generous 1.258",
        "CARD1_mid": "4.888 vs 5.000",
        "CARD1_best": "18.476 vs 21.238",
        "energy_door": "1.875 vs 2.8",
    },
}

ELECTRONICS = 32.0
CABLE_CAP = 20.0  # illustration medium cap when the ends can keep up; respected throughout


def bounded(useful, cap):
    return min(useful, cap, ELECTRONICS)


def suite:
    # --- #198 spectrum analyzer: instrument, not a cap raise ---
    base_on_cable = bounded(CABLE_CAP, CABLE_CAP)  # 20
    sense_tax = 0.02
    in_line = bounded(base_on_cable * (1.0 - sense_tax), CABLE_CAP)
    monitor_no_tax = base_on_cable
    spect = {
        "row": 198,
        "knob": "HSPECTAN1",
        "sources": [" .", "#198 HSPECTAN1", "#176 / #96 related meters or spectral splits standing alone are not this instrument"],
        "electronics": ELECTRONICS,
        "cable_cap": CABLE_CAP,
        "useful_without_analyzer": base_on_cable,
        "useful_in_line_with_2pct_sensing_tax": in_line,
        "useful_out_of_band_monitor": monitor_no_tax,
        "raises_cable_ceiling": False,
        "verdict": "Helps see what is on the waves. It is an instrument. It does not raise the cable cap. An in-line sensing tax can slightly lower useful; an out-of-band monitor leaves useful at the same cap.",
    }

    # --- #199 hybrid fiber + wire ---
    fiber_cap, wire_cap, eta = 40.0, 20.0, 0.90
    assert eta < 1.0
    series_same_stream = bounded(min(fiber_cap, wire_cap) * eta, min(fiber_cap, wire_cap))
    # series is limited by the narrower medium after coupling tax
    split_tax = 0.08
    parallel = (fiber_cap + wire_cap) * (1.0 - split_tax)
    # parallel is real added resource minus tax, still each path under its own cap; this illustration is not the official leftover path cap
    # When the job is a single cable-limited stream whose medium cap is CABLE_CAP, a hybrid does not let that same stream exceed CABLE_CAP unless a real second path is actually added.
    single_stream_on_cable_cap = bounded(CABLE_CAP, CABLE_CAP)
    hybrid = {
        "row": 199,
        "knob": "HYBFWIRE1",
        "sources": [" F3: .", "#199 HYBFWIRE1", "#165 HHOLPIPE1 related, not a duplicate"],
        "eta_mix_point": eta,
        "series_same_stream_useful": series_same_stream,
        "parallel_two_real_paths_minus_split_tax": parallel,
        "single_stream_still_under_illustration_cable_cap": single_stream_on_cable_cap,
        "raises_cable_ceiling_for_an_unchanged_single_medium": False,
        "verdict": "A mix can help cost, heat, or bits by using each medium for what it can carry. A same-stream series path is limited by the narrower medium after a conversion pass under 100%. Parallel real paths help only up to real added resource minus tax. A hybrid does not let an unchanged single medium exceed its own cap, and it does not close official leftovers.",
    }

    # --- #200 larger ends / wider cable that narrows less ---
    narrow = 1.0
    wide = 2.0
    painted = 2.0
    useful_joints_still_narrow = min(wide, wide, narrow)  # mid, ends, joints
    useful_all_really_wide = min(wide, wide, wide)
    useful_painted = min(painted, narrow)
    wider = {
        "row": 200,
        "knob": "HWIDECAB1",
        "sources": [" F3: .", "#200 HWIDECAB1", " also: Perhaps this the narrow joints part."],
        "useful_if_joints_stay_narrow": useful_joints_still_narrow,
        "useful_if_ends_span_and_joints_are_really_wider": useful_all_really_wide,
        "useful_if_width_is_only_painted": useful_painted,
        "raises_ceiling_when_joints_stay_narrow": False,
        "verdict": "Larger ends and a wider span help only if those openings are real, and only up to the narrowest real section. If the joints stay narrow, the wide cable does not raise throughput beyond the joints. Painted width invents no capacity.",
    }

    # --- #201 rifling / prism / diamond / any shape along the cable ---
    launch = 1.0
    baseline_through = 0.70
    guiding_through = 0.85  # only if the geometry actually cuts loss
    mismatch_through = 0.60
    recap_eta = 0.25
    leftover_guide = launch - guiding_through
    recap = min(leftover_guide, leftover_guide * recap_eta)
    assert recap <= leftover_guide and guiding_through < 1.0
    # rate still cannot exceed the illustration cable cap when that cap is the medium
    useful_guide_on_cap = bounded(CABLE_CAP * (guiding_through / baseline_through), CABLE_CAP * (guiding_through / baseline_through))
    # wait: raising through from 0.70 to 0.85 on a cap of 20 would be 20 * 0.85/0.70 if the cap was itself a loss-limited useful number already at 0.70 of something.
    # Cleaner: treat CABLE_CAP 20 as the current medium useful ceiling. A real loss cut can raise useful only if the cap was loss-limited below a higher physical limit.
    # Honest framing: current useful 14 of a physical guide that could pass 20 after loss (20*0.70=14). Guiding 20*0.85=17. Mismatch 20*0.60=12. Still <= 20, and 17 is not a claim of "seriously fast" official close.
    useful_base = CABLE_CAP * baseline_through
    useful_guide = CABLE_CAP * guiding_through
    useful_mis = CABLE_CAP * mismatch_through
    # If someone treated 20 as already the post-loss cap, a loss cut cannot exceed 20 without a measured higher medium rating. Report both framings, prefer the conservative official: no headline move, and if 20 is the present cap it stays 20 unless measured.
    conservative_if_20_is_the_present_cap = CABLE_CAP
    rifling = {
        "row": 201,
        "knob": "HRIFLCAB1",
        "sources": [
            " F3: .",
            "#201 HRIFLCAB1",
            "#190 HREVPRISM1",
            "#78 diffraction",
            "#19 / HANGLE1",
            "related prism rows #81 / #82 / #96, used along the cable, not duplicated",
        ],
        "launch": launch,
        "through_baseline": baseline_through,
        "through_if_geometry_actually_guides": guiding_through,
        "through_if_mismatched": mismatch_through,
        "useful_if_current_useful_is_loss_limited_14_of_20": useful_base,
        "useful_if_guiding_on_that_same_launch": useful_guide,
        "useful_if_mismatched": useful_mis,
        "recapture_of_leftover_after_guiding": recap,
        "present_illustration_cable_cap": CABLE_CAP,
        "conservative_useful_if_20_is_already_the_present_cap": conservative_if_20_is_the_present_cap,
        "seriously_fast_throughput_measured": False,
        "raises_official_medium_ceiling": False,
        "verdict": "Using the prism, diffraction, and angle-bounce ideas as prism, diamond, or any-shape rifling along the cable is the combination. A geometry that actually guides can cut loss (illustration 0.70 -> 0.85 through, useful 14.0000 -> 17.0000 on a 20 launch-limited span). A mismatched geometry can hurt (12.0000). Recapture of leftover is at most leftover. 'Seriously fast throughput and less loss' is not a measured close. If 20 is already the present medium cap, official useful stays at that cap until a bench measurement moves it. The official leftovers are unchanged.",
    }

    # --- #202 attract / pull light ---
    couple_plain = 0.70
    couple_gather = 0.88
    couple_charge_pull_on_light = couple_plain  # no gain: light is not a charge
    medium_delay = 1.00
    delay_with_gatherer = 1.00  # does not make light travel faster in the medium
    useful_plain = bounded(CABLE_CAP * couple_plain, CABLE_CAP)
    useful_gather = bounded(CABLE_CAP * couple_gather, CABLE_CAP)
    light = {
        "row": 202,
        "knob": "HLITEPL1",
        "sources": [
            " F3: .",
            "#202 HLITEPL1",
            "#190 related refocus, not a duplicate",
        ],
        "plain_answer": "Light does not carry electric charge, so it cannot be pulled by an electric or magnetic field the way a charged particle can. Public facts that do steer or gather light include graded-index profiles, tapers and couplers, higher-index regions that guide light, and lenses. Those can help collect or guide light toward an end or a joint. They do not pull light like a charge, and they do not make light travel through the medium faster than that medium allows.",
        "coupling_without_gatherer": couple_plain,
        "coupling_if_a_charge_pull_is_applied_to_light": couple_charge_pull_on_light,
        "coupling_with_real_public_gatherer": couple_gather,
        "useful_without_gatherer": useful_plain,
        "useful_with_gatherer": useful_gather,
        "medium_delay_without": medium_delay,
        "medium_delay_with_gatherer": delay_with_gatherer,
        "makes_light_travel_faster_than_the_medium_allows": False,
        "raises_official_medium_ceiling": False,
        "verdict": "No: light cannot be pulled like a charge. A real gatherer or guide (graded index, taper or coupler, higher-index region, lens) placed around the ends or joints can improve coupling (illustration 0.70 -> 0.88, useful 14.0000 -> 17.6000 under a 20 cap) and does not shorten the medium delay (1.00 stays 1.00). That is gathering and guiding, not attraction of a charge, and not a faster-than-medium arrival. Official leftovers are unchanged.",
    }

    # --- #203 joints + optional frayed ends ---
    seated = 0.90
    loose_duty = 0.70  # seated only 70% of the time
    loose = seated * loose_duty
    spread_lost = 0.60
    fan_in_collects = 0.84
    unused_fray_tax = 0.03
    always_on_fray_when_not_needed = seated * (1.0 - unused_fray_tax)
    optional_when_needed = fan_in_collects
    optional_when_not = seated
    joints = {
        "row": 203,
        "knob": "HJOINTSIP1",
        "sources": [
            " F3: .",
            "#203 HJOINTSIP1",
            "#200 narrow-joint honesty",
            "#202 gatherers at joints",
        ],
        "useful_loose_joint_duty_limited": bounded(CABLE_CAP * loose, CABLE_CAP),
        "useful_steady_siphoning": bounded(CABLE_CAP * seated, CABLE_CAP),
        "useful_if_spread_is_lost": bounded(CABLE_CAP * spread_lost, CABLE_CAP),
        "useful_if_optional_fray_collects_spread": bounded(CABLE_CAP * fan_in_collects, CABLE_CAP),
        "useful_if_fray_is_always_on_when_not_needed": bounded(CABLE_CAP * always_on_fray_when_not_needed, CABLE_CAP),
        "raises_official_medium_ceiling": False,
        "verdict": "A joint that falls out drops useful (illustration 12.6000 on a 20 cap at 70% duty). A steady siphoning joint keeps more of the already-available coupling (18.0000). Optional frayed ends can help collect extra spread (16.8000 vs 12.0000 if the spread was lost). If the fray is left on when it is not needed, a small tax can hurt (17.4600 vs 18.0000). noted it does not have to always be used. Useful stays at or under the narrowest real section. Official leftovers are unchanged.",
    }

    # --- #204 silicon optics / pliable bulletproof-glass-type optics ---
    alt = {
        "row": 204,
        "knob": "HSIPLOPT1",
        "sources": [
            " F3: .",
            "#204 HSIPLOPT1",
            "#193 HFIBERND1 related direction / need, not a duplicate",
        ],
        "current_medium_useful": bounded(CABLE_CAP * 0.70, CABLE_CAP),
        "useful_if_a_different_medium_were_measured_better": bounded(CABLE_CAP * 0.85, CABLE_CAP),
        "official_useful_until_measured": CABLE_CAP if False else bounded(CABLE_CAP * 0.70, CABLE_CAP),
        "measured_new_medium": False,
        "raises_official_medium_ceiling": False,
        "verdict": "Using , including silicon optics or a pliable bulletproof-glass-type optic, is the alternative-medium direction. Public silicon photonics and polymer or polycarbonate optical materials already exist standing alone and are not the. Choosing or asking to reinvent a medium does not, by itself, move a measured ceiling. Until a new medium is measured, official useful stays on the present cap. Official leftovers are unchanged.",
    }

    return {
        "electronics": ELECTRONICS,
        "illustration_cable_cap": CABLE_CAP,
        "spectrum_analyzer": spect,
        "hybrid_fiber_wire": hybrid,
        "wider_cable": wider,
        "rifling_along_cable": rifling,
        "light_attract_or_pull": light,
        "joints_and_frayed_ends": joints,
        "silicon_or_pliable_optics": alt,
        "any_idea_closes_CARD1_or_store_feed_on_paper": False,
        "any_idea_moves_official_headlines": False,
        "all_still_need_bench_measurement": True,
    }


def rnd(obj):
    if isinstance(obj, float):
        return round(obj, 6)
    if isinstance(obj, dict):
        return {k: rnd(v) for k, v in obj.items}
    if isinstance(obj, list):
        return [rnd(v) for v in obj]
    return obj


def main:
    data = suite
    doc = {
        "title": ": fiber / cable card F3 answers, honest public-property illustrations",
        "inventorship": "100% the project. review is not a co-inventor.",
        "honesty": HONESTY,
        "sims": rnd(data),
        "new_gap_card_issued": False,
        "residual_stays_on_existing_fiber_card": True,
    }
    OUT_JSON.write_text(json.dumps(doc, indent=2) + "\n")
    OUT_JSON.chmod(0o600)
    md = []
    a = md.append
    a("#  — fiber / cable F3 answers, honest illustrations")
    a("")
    a("Illustration only. Not official ev. No headline moved. CARD1 and CARD2 stay open.")
    a("100% the project. review is not a co-inventor. Nothing filed.")
    a("Syldrun is a control layer only. The illustration cable cap of 20 is respected. Electronics in this picture are 32.")
    a("F3 is answered. The fiber card is partial, not solved. No new card is issued.")
    a("")
    for key in [
        "spectrum_analyzer",
        "hybrid_fiber_wire",
        "wider_cable",
        "rifling_along_cable",
        "light_attract_or_pull",
        "joints_and_frayed_ends",
        "silicon_or_pliable_optics",
    ]:
        s = data[key]
        a(f"## #{s['row']} {s['knob']}")
        a("Sources: " + ", ".join(s["sources"]) + ".")
        if "plain_answer" in s:
            a("")
            a("Plain answer to '?': " + s["plain_answer"])
            a("")
        a(s["verdict"])
        a("")
    a("Any idea closes CARD1 or store-feed on paper: no.")
    a("Official headlines moved: no.")
    a("All still need bench measurement.  was not invented.")
    OUT_MD.write_text("\n".join(md) + "\n")
    OUT_MD.chmod(0o600)
    print("WROTE", OUT_JSON)
    print("cable cap", data["illustration_cable_cap"])
    print("closes", data["any_idea_closes_CARD1_or_store_feed_on_paper"], "headlines", data["any_idea_moves_official_headlines"])


if __name__ == "__main__":
    main

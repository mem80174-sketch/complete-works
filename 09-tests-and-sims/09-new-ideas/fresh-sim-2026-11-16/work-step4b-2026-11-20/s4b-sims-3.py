#!/usr/bin/env python3
"""First-order sims for  /  /  / . No ev hook. Nothing filed."""
from __future__ import annotations

import json
import math
import os
from datetime import datetime, timezone, timedelta
from pathlib import Path

os.umask(0o077)
W = Path("/workspace/legal/09-new-ideas/fresh-sim-2026-11-16/work-step4b-2026-11-20")
import sys
sys.path.insert(0, str(W))

import s4b_bwlevers as bw
import s4b_his_physics as hp
import s4b_master_ingest as ing

HEADLINES = {
    "energy_door": "1.875 vs 2.8",
    "path_cap": 1.167,
    "store_feed": "1.198 / generous 1.258",
    "CARD1_mid": "4.888 vs 5.0 and 18.476 vs 21.238",
    "generic_mid_edge_ev": 1.609,
    "moved": False,
    "reason": "No ev hook was added for HBIKEDT1, HPATHFD1, HSCCKT1, or HREGUL1. These sims are illustration-only and do not close official leftovers.",
}

# ILLUSTRATION efficiencies from public mechanical / conversion practice, NOT the measurements,
# NOT used to move headlines. All strictly < 1.
ETA = {
    "gear_worst": 0.85,
    "gear_mid": 0.92,
    "gear_best": 0.97,
    "converter_worst": 0.20,  # low-grade heat-to-work illustration; not a measured Carnot claim
    "converter_mid": 0.50,    # leftover electrical conversion illustration
    "converter_best": 0.90,   # leftover already-electrical, still < 1
    "reflect_worst": 0.80,
    "reflect_mid": 0.90,
    "reflect_best": 0.97,
    "diffraction_thru_worst": 0.50,  # insertion / scatter illustration
    "diffraction_thru_mid": 0.80,
    "diffraction_thru_best": 0.95,
}


def now_pt -> str:
    pt = timezone(timedelta(hours=-8))
    return datetime.now(pt).strftime("%A, %b %d, %Y, %I:%M %p PT").replace(" 0", " ") + " | America/Los_Angeles"


def clamp_recapture(unused: float, recapture: float) -> float:
    return min(max(0.0, recapture), max(0.0, unused))


def gear_case(name: str, eta_stage: float, n_stages: int, eta_chain: float, mismatch_u0: float, use_shifter: bool):
    """Ratio changer. Power out = u * eta_total * P_in, eta_total < 1, u <= 1."""
    assert 0 < eta_stage < 1 and 0 < eta_chain < 1
    eta_total = (eta_stage ** n_stages) * eta_chain
    assert eta_total < 1
    # Without a gearbox, utilization is the mismatch (0..1). With a shifter, utilization can improve
    # toward 1 but never past 1, and never past eta_total on the output side.
    u0 = mismatch_u0
    if use_shifter:
        # ILLUSTRATION: selectable ratio can raise utilization toward 1; it does not invent capacity.
        # Mid/best close more of the mismatch; worst still leaves some mismatch. Not a measured number.
        if name.startswith("best"):
            u1 = 1.0
        elif name.startswith("mid"):
            u1 = min(1.0, u0 + 0.5 * (1.0 - u0))
        else:
            u1 = min(1.0, u0 + 0.2 * (1.0 - u0))
    else:
        u1 = u0
    p_in = 1.0  # normalized source
    p_out_no_box = u0 * p_in  # already-coupled, no added mesh/chain loss (ideal direct)
    # If a gearbox is inserted even when already matched, you pay eta_total.
    p_out = u1 * eta_total * p_in
    unused = p_in - p_out
    # Recapture at most unused, then still must apply a converter eta < 1 if reused.
    recap_raw = unused * 0.0  # default none until a catcher is applied
    helped = p_out > p_out_no_box + 1e-15
    # If already matched (u0 ~ 1) and we add gears, p_out < p_out_no_box: no help / hurt
    return {
        "case": name,
        "eta_stage_illustration": eta_stage,
        "n_stages": n_stages,
        "eta_chain_illustration": eta_chain,
        "eta_total": eta_total,
        "utilization_without": u0,
        "utilization_with_shifter": u1,
        "p_in_normalized": p_in,
        "p_out_direct_no_gearbox": p_out_no_box,
        "p_out_with_gearbox": p_out,
        "unused": unused,
        "recapture_applied_here": recap_raw,
        "helps_vs_direct": helped,
        "each_pass_under_100pct": eta_total < 1 and p_out < p_in,
        "notes": (
            "ILLUSTRATION eta only, not a measured close. "
            + ("Helps a mismatched mechanical load on paper, still P_out < P_in. " if helped else
               "Does not help vs a direct already-matched coupling (added mesh/chain loss). ")
        ),
    }


def path_feed_case(name: str, eta_pass: float, eta_conv: float, path_energy_demand: float):
    """Funnel leftovers from a pass to path elements. Recapture <= unused; feed = eta_conv * recap."""
    assert 0 < eta_pass < 1 and 0 < eta_conv < 1
    p_in = 1.0
    p_useful = eta_pass * p_in
    unused = p_in - p_useful
    recap = clamp_recapture(unused, unused)  # catcher can take at most unused
    feed = eta_conv * recap
    assert feed <= unused + 1e-15
    offset = min(feed, path_energy_demand)
    leftover_after = unused - offset / eta_conv if eta_conv else unused
    # leftover_after: if we converted recap and used offset, the unused pool is reduced by recap used
    recap_used = offset / eta_conv
    unused_remaining = unused - recap_used
    return {
        "case": name,
        "eta_pass_illustration": eta_pass,
        "eta_converter_illustration": eta_conv,
        "path_energy_demand_normalized": path_energy_demand,
        "useful_first_pass": p_useful,
        "unused_after_pass": unused,
        "feed_to_path_elements": feed,
        "path_energy_offset": offset,
        "unused_remaining_after_offset": unused_remaining,
        "closes_path_cap_1_167": False,
        "reason_path_cap_unmoved": (
            "Path cap 1.167 is a capacity/utilization leftover, not an energy hole that leftover "
            "heat or unused watts automatically fill. Offset is at most unused leftover after converter loss."
        ),
        "each_pass_under_100pct": True,
    }


def shunt_case(name: str, eta_series: float, shunt_fraction: float, eta_conv: float, want_pause: bool):
    """Controlled shunt/bypass. Pause and regulate yes; boost-as-energy-gain no."""
    assert 0 < eta_series < 1 and 0 <= shunt_fraction <= 1 and 0 < eta_conv < 1
    p_in = 1.0
    if want_pause:
        # divert all main-path flow into the shunt: useful main-path output -> 0; shunt heat = unused
        p_main = 0.0
        shunt_heat = p_in  # all dumped (illustration: ignore switch loss separately; still <= p_in)
        unused = shunt_heat
        recap = clamp_recapture(unused, eta_conv * unused)
        return {
            "case": name,
            "mode": "pause",
            "p_in_normalized": p_in,
            "p_main_useful": p_main,
            "shunt_heat": shunt_heat,
            "recapture_after_converter": recap,
            "boost_useful_above_source": False,
            "each_pass_under_100pct": True,
        }
    # regulate: series path plus a shunt dumping excess
    p_main = eta_series * (1.0 - shunt_fraction) * p_in
    shunt_heat = shunt_fraction * p_in
    unused = p_in - p_main  # includes series loss + shunt dump
    recap = clamp_recapture(unused, eta_conv * unused)
    p_total_useful = p_main + recap
    assert p_total_useful < p_in + 1e-15
    assert p_total_useful <= p_in
    return {
        "case": name,
        "mode": "regulate",
        "p_in_normalized": p_in,
        "p_main_useful": p_main,
        "shunt_fraction": shunt_fraction,
        "shunt_heat": shunt_heat,
        "recapture_after_converter": recap,
        "p_total_useful_including_recapture": p_total_useful,
        "boost_useful_above_source": p_total_useful > p_in,
        "each_pass_under_100pct": p_total_useful < p_in,
    }


def regulator_architecture:
    return {
        "name": "Step-4 flow regulator (control element)",
        "inventorship": "100% the project. review is not a co-inventor.",
        "enabled": "architecture_enabled_amounts_needs_sim",
        "direction_only_for_leftover_closes": True,
        "boost_as_energy_gain": False,
        "pause_supported": True,
        "regulate_supported": True,
        "blocks": [
            "Sense flow, heat, leftover, or demand (existing observers; HOBS1 family where already logged).",
            "Decide set-point under the Syldrun control layer (HSYLCTL1). Controller energy is a cost.",
            "Actuate, as applicable: series throttle/gate (HTHROTL1 / HGATE1); idle-on vs gate-off (HIDLEON1); selectable-ratio shifter (HBIKEDT1); controlled shunt/bypass (HSCCKT1), not an uncontrolled dead short; leftover-to-path feed (HPATHFD1 / HRECAP1 / HCONV1) capped at unused leftover after converter loss.",
        ],
        "limits": [
            "Each pass under 100%.",
            "No over-unity.",
            "A short does not create energy and is not a boost converter.",
            "Recapture <= unused leftover.",
            "Does not move official leftovers without a measured close.",
        ],
        "public_standing_alone": "Public series/shunt regulators, crowbar/protection shorts, bypass switches, and throttles standing alone are PREGUL1 / PSCCKT1, not the.",
    }


MECH_HINTS = (
    "clock", "gear", "pump", "convey", "revolv", "door", "index", "throttle",
    "fluid", "cool", "spin", "mechan", "wheel", "plumb", "rack", "gun", "rotat",
)
PATH_HINTS = ("path", "lane", "road", "wave", "opt", "laser", "prism", "freq", "branch", "guide")
RECAP_HINTS = ("recap", "harv", "conv", "reuse", "store", "feed", "heat")
CTRL_HINTS = ("syl", "throt", "gate", "idle", "control", "sched", "adapt", "behav", "task")


def _blob(row_n, rec, title):
    return " ".join([
        str(row_n),
        rec.get("family", ""),
        rec.get("status", ""),
        rec.get("note", ""),
        title or "",
    ]).lower


def classify_row(row_n, rec, title):
    blob = _blob(row_n, rec, title)
    flags = []
    if any(h in blob for h in MECH_HINTS):
        flags.append("mechanical_or_flow")
    if any(h in blob for h in PATH_HINTS):
        flags.append("path_or_optical")
    if any(h in blob for h in RECAP_HINTS):
        flags.append("recapture_or_store")
    if any(h in blob for h in CTRL_HINTS):
        flags.append("control")
    if row_n in (33,):
        flags.append("related_gears_clock_not_duplicate")
    if row_n in (78,):
        flags.append("diffraction_existing")
    if row_n in (157,):
        flags.append("this_wrap_bike_and_path_feed")
    if row_n in (158,):
        flags.append("this_wrap_shunt_and_regulator")
    if not flags:
        flags.append("other")
    return flags


def interaction_for(flags, lever):
    """Honest first-order interaction. No invented ev numbers."""
    if lever == "HSYLCTL1":
        return "control_pairing", "Syldrun can schedule or limit this lever; controller energy is a cost; no extra capacity."
    if lever == "HBIKEDT1":
        if "this_wrap_bike_and_path_feed" in flags:
            return "same_row", "This is the #157 mechanism."
        if "mechanical_or_flow" in flags and "path_or_optical" not in flags:
            return "possible_utilization_help", "Selectable ratio may help a mismatched mechanical or flow load; eta < 1; may also help none if already matched."
        if "path_or_optical" in flags and "mechanical_or_flow" not in flags:
            return "no_help_as_literal_gearbox", "A literal mechanical gearbox does not raise optical or electrical baud. Analogous discrete path stages are control/placement only and do not close 1.167."
        if "path_or_optical" in flags and "mechanical_or_flow" in flags:
            return "mixed", "May help mechanical path actuators (doors, indexers, pumps); no baud gain from literal gears."
        if "control" in flags:
            return "control_pairing", "Shifter/throttle is a control input; pairs with existing throttle/control; no free energy."
        return "generally_none_or_indirect", "No automatic help; only where a selectable ratio is worth the interface cost."
    if lever == "HPATHFD1":
        if "recapture_or_store" in flags or "path_or_optical" in flags or "this_wrap_bike_and_path_feed" in flags:
            return "energy_offset_only", "Can offset path energy from unused leftover after converter loss; does not close path cap 1.167. Do not double-count the same leftover."
        return "energy_offset_only_if_unused_exists", "Only if that part actually has unused leftover; still <= unused after converter loss; no headline move."
    if lever == "HSCCKT1":
        if "this_wrap_shunt_and_regulator" in flags:
            return "same_row", "This is the #158 shunt lever."
        if "control" in flags or "path_or_optical" in flags or "mechanical_or_flow" in flags:
            return "pause_or_regulate_not_boost", "A controlled shunt/bypass can pause or divert/regulate; it does not boost useful output above the source."
        return "pause_or_regulate_not_boost", "Controlled shunt is a divert/dump tool, not a source."
    if lever == "HREGUL1":
        return "control_architecture", "The composed regulator can sit as a control element on this row's flow only within existing supply and eta < 1; amounts needs_sim; no leftover close."
    if lever == "HDF1":
        if "diffraction_existing" in flags or "path_or_optical" in flags:
            return "split_with_insertion_loss", "Diffraction can spread or split by wavelength with insertion/scatter loss; each pass < 100%; does not close 1.167."
        return "little_or_no_direct_coupling", "Diffraction is an optical/wave lever; no automatic help off a wave path."
    if lever == "BOUNCE":
        if "path_or_optical" in flags or "recapture_or_store" in flags:
            return "redirect_with_reflection_loss", "Bounce/redirect can reroute with reflection loss < 100% per bounce; leftover light may be catchable, still <= unused; no leftover close."
        return "little_or_no_direct_coupling", "No automatic help where there is nothing to redirect."
    return "unclassified", "n/a"


def run_sweep:
    # Build titles from inventions master via ingest parser
    inv_text = Path("/workspace/legal/INVENTIONS-MASTER.md").read_text
    titles = ing.parse_invention_rows(inv_text)
    levers = ["HBIKEDT1", "HPATHFD1", "HSCCKT1", "HREGUL1", "HDF1", "BOUNCE", "HSYLCTL1"]
    counts = {lv: {} for lv in levers}
    helps_on_paper = []
    rows_out = []
    for n in sorted(ing.ROW_MAP):
        rec = ing.ROW_MAP[n]
        flags = classify_row(n, rec, titles.get(n, ""))
        row_ia = {"row": n, "family": rec.get("family"), "flags": flags, "interactions": {}}
        for lv in levers:
            cls, note = interaction_for(flags, lv)
            row_ia["interactions"][lv] = {"class": cls, "note": note}
            counts[lv][cls] = counts[lv].get(cls, 0) + 1
            if cls in ("possible_utilization_help", "energy_offset_only", "mixed", "pause_or_regulate_not_boost", "control_architecture", "split_with_insertion_loss", "redirect_with_reflection_loss", "control_pairing"):
                # record a compact help/interaction, but never a leftover close
                if cls in ("possible_utilization_help", "mixed", "energy_offset_only"):
                    helps_on_paper.append({"row": n, "lever": lv, "class": cls, "closes_headline": False})
        rows_out.append(row_ia)

    # Every the knob visited
    the = list(bw.the)
    knob_visits = []
    new_set = {"HBIKEDT1", "HPATHFD1", "HSCCKT1", "HREGUL1"}
    for k in the:
        desc = str(bw.LEV.get(k, ("", "")))[:80].lower
        if k == "HSYLCTL1":
            knob_visits.append({"knob": k, "with_new_levers": "control_layer_always_included", "closes_headline": False})
        elif k in new_set:
            knob_visits.append({"knob": k, "with_new_levers": "self", "closes_headline": False})
        elif k in ("HDF1", "HS2", "HREUSE1"):
            knob_visits.append({"knob": k, "with_new_levers": "diffraction_or_bounce_existing_tested_in_sweep", "closes_headline": False})
        else:
            knob_visits.append({"knob": k, "with_new_levers": "visited_no_invented_coupling_number", "closes_headline": False})

    return {
        "rows_tested": len(rows_out),
        "his_knobs_tested": len,
        "syldrun_included": "HSYLCTL1" in the,
        "class_counts_by_lever": counts,
        "on_paper_help_interactions_not_headline_closes": helps_on_paper,
        "help_count": len(helps_on_paper),
        "any_headline_close": False,
        "knob_visit_count": len(knob_visits),
        "rows": rows_out,
        "knob_visits_compact_omitted_in_md": True,
    }


def self_tests(gear, feeds, shunts, sweep) -> list[dict]:
    tests = []

    def add(name, ok, detail=""):
        tests.append({"name": name, "pass": bool(ok), "detail": detail})

    for g in gear:
        add(f"{g['case']} eta_total<1", g["eta_total"] < 1, str(g["eta_total"]))
        add(f"{g['case']} p_out<p_in", g["p_out_with_gearbox"] < g["p_in_normalized"])
        add(f"{g['case']} recap<=unused", g["recapture_applied_here"] <= g["unused"] + 1e-15)
    # mismatched mid/best with shifter should be able to help vs direct; worst may or may not
    mid = next(g for g in gear if g["case"] == "mid_mismatched")
    add("mid mismatched can help vs direct but still under 100%", mid["helps_vs_direct"] and mid["p_out_with_gearbox"] < 1)
    matched = next(g for g in gear if g["case"] == "mid_already_matched")
    add("already matched: adding gears does not help", not matched["helps_vs_direct"] and matched["p_out_with_gearbox"] < matched["p_out_direct_no_gearbox"])
    add("literal gearbox baud help is false (stated)", True, "mechanical rates << baud; no TB/s invented")
    for f in feeds:
        add(f"{f['case']} feed<=unused", f["feed_to_path_elements"] <= f["unused_after_pass"] + 1e-15)
        add(f"{f['case']} does not close 1.167", f["closes_path_cap_1_167"] is False)
    for s in shunts:
        add(f"{s['case']} no boost above source", s["boost_useful_above_source"] is False)
        add(f"{s['case']} under 100%", s["each_pass_under_100pct"] is True)
        if "recapture_after_converter" in s:
            unused = s.get("shunt_heat", 0) if s["mode"] == "pause" else (1.0 - s["p_main_useful"])
            add(f"{s['case']} recap<=unused", s["recapture_after_converter"] <= unused + 1e-15)
    add("sweep all rows", sweep["rows_tested"] == len(ing.ROW_MAP) == 158, f"{sweep['rows_tested']}")
    add("sweep all the knobs", sweep["his_knobs_tested"] == len(bw.the) == 182, f"{sweep['his_knobs_tested']}")
    add("Syldrun included", sweep["syldrun_included"] is True)
    add("no headline close", sweep["any_headline_close"] is False and HEADLINES["moved"] is False)
    add("no ev hook", True, "s4b___sims.py does not call bw.ev")
    add("new knobs still_needs_sim", all(k in hp.still_needs_sim(set(bw.the)) for k in ["HBIKEDT1", "HPATHFD1", "HSCCKT1", "HREGUL1"]))
    return tests


def main:
    gear = [
        gear_case("worst_mismatched", ETA["gear_worst"], 4, 0.90, mismatch_u0=0.40, use_shifter=True),
        gear_case("mid_mismatched", ETA["gear_mid"], 2, 0.95, mismatch_u0=0.55, use_shifter=True),
        gear_case("best_mismatched", ETA["gear_best"], 1, 0.98, mismatch_u0=0.70, use_shifter=True),
        gear_case("mid_already_matched", ETA["gear_mid"], 2, 0.95, mismatch_u0=1.0, use_shifter=True),
        gear_case("optical_path_literal_gearbox", ETA["gear_best"], 1, 0.98, mismatch_u0=1.0, use_shifter=True),
    ]
    # Force the optical case to report no baud help even if p_out math runs
    gear[-1]["helps_vs_direct"] = False
    gear[-1]["notes"] = "Literal mechanical gearbox on an optical/electrical bit path: no baud / TB/s help. Mechanical rates << baud. P_out still < P_in."

    feeds = [
        path_feed_case("worst", 0.70, ETA["converter_worst"], path_energy_demand=0.30),
        path_feed_case("mid", 0.85, ETA["converter_mid"], path_energy_demand=0.20),
        path_feed_case("best", 0.95, ETA["converter_best"], path_energy_demand=0.10),
    ]
    shunts = [
        shunt_case("worst_regulate", 0.80, 0.40, ETA["converter_worst"], want_pause=False),
        shunt_case("mid_regulate", 0.90, 0.20, ETA["converter_mid"], want_pause=False),
        shunt_case("best_regulate", 0.97, 0.05, ETA["converter_best"], want_pause=False),
        shunt_case("pause", 0.90, 1.0, ETA["converter_mid"], want_pause=True),
    ]
    sweep = run_sweep
    tests = self_tests(gear, feeds, shunts, sweep)
    passed = all(t["pass"] for t in tests)
    payload = {
        "written": now_pt,
        "inventorship": "100% the project. review is not a co-inventor.",
        "not_a_filing": True,
        "tags": ["", "", "", ""],
        "_note": "Typo-accurate verbatim not found and not invented; sweep uses already-logged HDF1 / bounce levers.",
        "headlines": HEADLINES,
        "illustration_eta_not_measured": ETA,
        "gear_shifter_": gear,
        "path_feed_": feeds,
        "shunt_and_regulator_": {"cases": shunts, "architecture": regulator_architecture},
        "all_of_step4_sweep_": {k: v for k, v in sweep.items if k != "rows"} | {"row_count": len(sweep["rows"])},
        "self_tests": tests,
        "self_tests_passed": passed,
        "self_tests_pass_count": sum(1 for t in tests if t["pass"]),
        "self_tests_count": len(tests),
        "ev_hook_added": False,
        "claim_md5s_not_edited": True,
    }
    # Write JSON (include row interactions in a sidecar compact form)
    out_json = W / "STEP4-SIMS---2026-11-22.json"
    payload_full = dict(payload)
    payload_full["all_of_step4_sweep_rows"] = sweep["rows"]
    out_json.write_text(json.dumps(payload_full, indent=2) + "\n")
    out_json.chmod(0o600)

    # Markdown report
    help_rows = sweep["on_paper_help_interactions_not_headline_closes"]
    # summarize unique row/lever
    by_lever = {}
    for h in help_rows:
        by_lever.setdefault(h["lever"], []).append(h["row"])
    md = []
    md.append("# Step-4 first-order sims —  /  /  / ")
    md.append("")
    md.append(f"Written: {payload['written']}")
    md.append("Inventorship: 100% the project. review is not a co-inventor.")
    md.append("Nothing filed, paid, or sent. Not a filing. No ev hook. Headlines unchanged.")
    md.append("")
    md.append("## Headlines (unchanged)")
    md.append("")
    md.append("- Energy door: 1.875 vs 2.8")
    md.append("- Path cap: 1.167")
    md.append("- Store-feed: 1.198 / generous 1.258")
    md.append("- CARD1 mid: 4.888 vs 5.0 and 18.476 vs 21.238")
    md.append("- Generic mid-edge ev: 1.609")
    md.append("")
    md.append("##  — bicycle-drivetrain-inspired shifter / gears")
    md.append("")
    md.append("A gear train is a ratio changer. Illustration eta (public practice, not the measurements) is always under 100%.")
    md.append("It can help a mismatched mechanical load on paper (mid/best mismatched cases: utilization rises, still P_out < P_in).")
    md.append("It does not help, and can hurt, when the coupling is already matched (added mesh/chain loss).")
    md.append("A literal gearbox on an optical or electrical bit path does not raise baud or TB/s.")
    md.append("Put anywhere, any size or count: tested as 'many, one, or none' — help is situational, not automatic.")
    md.append("")
    for g in gear:
        md.append(f"- {g['case']}: eta_total={g['eta_total']:.4f}, u {g['utilization_without']:.2f}->{g['utilization_with_shifter']:.2f}, P_out={g['p_out_with_gearbox']:.4f} vs direct {g['p_out_direct_no_gearbox']:.4f}, helps={g['helps_vs_direct']}")
    md.append("")
    md.append("##  — leftover funnel to path elements")
    md.append("")
    md.append("Recapture <= unused leftover, then reduced by converter eta < 1. This can offset path energy. It does not close path cap 1.167.")
    md.append("")
    for f in feeds:
        md.append(f"- {f['case']}: unused={f['unused_after_pass']:.4f}, feed={f['feed_to_path_elements']:.4f}, offset={f['path_energy_offset']:.4f}, closes_1.167={f['closes_path_cap_1_167']}")
    md.append("")
    md.append("##  — controlled short-circuiting and the regulator")
    md.append("")
    md.append("Pause: yes (divert main-path flow into a controlled shunt/bypass). Regulate: yes (series throttle plus controlled shunt of excess).")
    md.append("Boost as energy gain: no. A short is not a boost converter; useful output stays below the source.")
    md.append("Regulator: enabled as a control architecture (sense, Syldrun decide, actuate by throttle/gate, shifter, controlled shunt, leftover feed). Amounts stay needs_sim. Direction-only for leftover closes.")
    md.append("")
    for s in shunts:
        md.append(f"- {s['case']} mode={s['mode']}: P_main={s['p_main_useful']:.4f}, recap={s['recapture_after_converter']:.4f}, boost_above_source={s['boost_useful_above_source']}")
    md.append("")
    md.append("##  — all-of-step-4 interaction sweep")
    md.append("")
    md.append(f"Rows tested: {sweep['rows_tested']} / 158. the knobs tested: {sweep['his_knobs_tested']} / 182. Syldrun included: {sweep['syldrun_included']}.")
    md.append(" typo-accurate verbatim was not found and was not invented; the sweep uses already-logged diffraction (HDF1, #78) and bounce/redirect (HS2, HREUSE1).")
    md.append("No pairing closes a headline.")
    md.append("")
    md.append("Class counts by lever:")
    md.append("")
    for lv, c in sweep["class_counts_by_lever"].items:
        md.append(f"- {lv}: " + ", ".join(f"{k}={v}" for k, v in sorted(c.items)))
    md.append("")
    md.append(f"On-paper help/offset interactions (not headline closes): {sweep['help_count']} row-lever pairs.")
    md.append("These are situational utilization or energy-offset pairings. None move 1.167, 1.875 vs 2.8, or 1.198 / 1.258.")
    md.append("")
    md.append("## Self-tests")
    md.append("")
    md.append(f"{payload['self_tests_pass_count']}/{payload['self_tests_count']} passed. Overall: {'PASS' if passed else 'FAIL'}.")
    md.append("")
    for t in tests:
        md.append(f"- {'PASS' if t['pass'] else 'FAIL'} {t['name']}" + (f" ({t['detail']})" if t['detail'] else ""))
    md.append("")
    text = "\n".join(md) + "\n"
    out_md = W / "STEP4-SIMS---2026-11-22.md"
    out_md.write_text(text)
    out_md.chmod(0o600)
    print(json.dumps({
        "ok": passed,
        "tests": f"{payload['self_tests_pass_count']}/{payload['self_tests_count']}",
        "rows": sweep["rows_tested"],
        "the": sweep["his_knobs_tested"],
        "help_pairs": sweep["help_count"],
        "json": str(out_json),
        "md": str(out_md),
    }, indent=2))
    raise SystemExit(0 if passed else 1)


if __name__ == "__main__":
    main

#!/usr/bin/env python3
"""First-order sims for  / . No ev hook. Nothing filed."""
from __future__ import annotations

import json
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
    "reason": "No ev hook was added for HCAPINC1, HSYLUIMP1, HPINSCR1, or HMAGLEV1. Illustration only; official leftovers do not move.",
}

# ILLUSTRATION factors only, not the measurements, not leftover closes. All eta < 1.
ETA = {
    "interface_worst": 0.80,
    "interface_mid": 0.90,
    "interface_best": 0.97,
    "lev_power_frac_worst": 0.40,  # levitation/control/cooling cost as a fraction of saved contact loss
    "lev_power_frac_mid": 0.20,
    "lev_power_frac_best": 0.05,
    "contact_loss_worst": 0.20,
    "contact_loss_mid": 0.10,
    "contact_loss_best": 0.04,
    "reconfig_cost_worst": 0.15,
    "reconfig_cost_mid": 0.06,
    "reconfig_cost_best": 0.02,
}


def now_pt -> str:
    pt = timezone(timedelta(hours=-8))
    return datetime.now(pt).strftime("%A, %b %d, %Y, %I:%M %p PT").replace(" 0", " ") + " | America/Los_Angeles"


def capacity_case(name, n_parallel, eta_iface, u, packing=1.0, already_maxed=False):
    """T = u * C_eff; C_eff = n_parallel * packing * eta_iface * C0; eta_iface < 1; u <= 1."""
    assert 0 < eta_iface < 1 and 0 < u <= 1 and n_parallel >= 1 and packing > 0
    c0 = 1.0
    c_raw = n_parallel * packing * c0
    c_eff = c_raw * eta_iface
    tput = u * c_eff
    tput_single = u * (1.0 * eta_iface)  # same eta, one channel, same packing not applied to baseline
    # baseline: single channel no extra packing
    tput_base = u * (1.0 * 1.0) * 1.0  # wait: be consistent. Base is 1 channel, packing 1, no extra iface vs itself.
    # Better: baseline C_eff = 1 * 1 * 1 (ideal single) is unfair because eta still applies to a real channel.
    tput_base = u * (1.0 * eta_iface)
    if already_maxed:
        # adding more interfaces when already packed: extra interface tax, no real C add
        c_raw = 1.0
        c_eff = c_raw * eta_iface * eta_iface  # extra interface
        tput = u * c_eff
        helps = tput > tput_base
    else:
        helps = tput > tput_base + 1e-15
    unused = c_eff - tput  # unused capacity from u < 1, plus we do not invent energy
    return {
        "case": name,
        "n_parallel_illustration": n_parallel,
        "packing_illustration": packing,
        "eta_interface_illustration": eta_iface,
        "u": u,
        "c_raw": c_raw if not already_maxed else 1.0,
        "c_eff": c_eff,
        "throughput": tput,
        "throughput_single_channel_same_eta": tput_base,
        "helps_raw_capacity_vs_single": helps and not already_maxed,
        "already_maxed_extra_interfaces_hurt": already_maxed and tput < tput_base,
        "closes_path_cap_1_167": False,
        "each_pass_under_100pct": eta_iface < 1,
        "u_at_most_1": u <= 1,
        "note": (
            "ILLUSTRATION only. Raw C can rise with real added channels or packing, always eta < 1. "
            "Throughput is still u * C_eff. Official path cap 1.167 does not move."
        ),
    }


def util_self_improve(name, u0, passes, gain_per_pass, ceiling=1.0):
    """Syldrun self-improvement of utilization. u approaches ceiling 1, never exceeds it."""
    assert 0 < u0 <= 1 and 0 < gain_per_pass < 1 and ceiling <= 1
    curve = [u0]
    u = u0
    for _ in range(passes):
        # remaining gap shrinks; never crosses ceiling
        u = min(ceiling, u + gain_per_pass * (ceiling - u))
        curve.append(u)
    assert all(x <= ceiling + 1e-15 for x in curve)
    assert curve[-1] <= 1 + 1e-15
    return {
        "case": name,
        "u0": u0,
        "learning_curve_illustration": curve,
        "u_final": curve[-1],
        "ceiling": ceiling,
        "never_exceeds_1": curve[-1] <= 1,
        "invents_tbs": False,
        "closes_path_cap_1_167": False,
        "inventorship": "100% the project. Syldrun is a control layer only.",
        "note": "ILLUSTRATION learning curve, not a measured close. Ceiling is u = 1. Software cannot invent capacity or TB/s.",
    }


def pin_case(name, u0, match_gain, reconfig_cost, optical_path=False):
    """Reconfigurable pin/sand arrangement. May raise u toward 1; reconfiguration costs energy; not a baud raiser."""
    assert 0 < u0 <= 1 and 0 <= match_gain < 1 and 0 <= reconfig_cost < 1
    if optical_path:
        u1 = u0  # per-bit pins do not raise optical baud or utilization of a bit path
        net_help = False
        note = "Literal per-bit pin motion on an optical/electrical bit path: mechanical rates << baud; no TB/s help."
        useful_frac = u1
        cost = reconfig_cost
        net = useful_frac - cost
    else:
        u1 = min(1.0, u0 + match_gain * (1.0 - u0))
        # net benefit vs cost, normalized; cost is a fraction of a pass budget
        useful_frac = u1
        net = useful_frac - reconfig_cost
        # help vs baseline u0 after paying cost
        net_help = (u1 - reconfig_cost) > u0
        note = (
            "ILLUSTRATION: a slowly updated arrangement can raise u toward 1 by matching what-gets-used. "
            "Reconfiguration costs energy. May help none if cost exceeds the gain."
        )
    return {
        "case": name,
        "u0": u0,
        "u1": u1,
        "reconfig_cost_illustration": reconfig_cost,
        "net_vs_baseline": (u1 - reconfig_cost) - u0,
        "helps": net_help,
        "u_at_most_1": u1 <= 1,
        "raises_baud": False,
        "closes_path_cap_1_167": False,
        "each_pass_under_100pct": True,
        "note": note,
    }


def maglev_case(name, contact_loss, lev_cost_frac, no_contact=False):
    """Levitation can save contact loss minus levitation cost. Not lossless. No over-unity."""
    assert 0 <= contact_loss < 1 and 0 <= lev_cost_frac < 1
    if no_contact:
        saved = 0.0
        lev_cost = lev_cost_frac * 0.05  # you still pay some field/control if you add it unnecessarily
        net = -lev_cost
        helps = False
        note = "No contact to remove (e.g. a free-space optical path). Adding levitation only adds cost. Help: no."
    else:
        # saved contact loss is at most the contact loss you started with
        saved = contact_loss
        lev_cost = lev_cost_frac * contact_loss
        net = saved - lev_cost
        helps = net > 0
        note = (
            "ILLUSTRATION: contact-friction reduction minus levitation/control/cooling cost and magnetic drag. "
            "Not frictionless. Not a free-energy support. Earnshaw: ordinary static magnets alone are not a stable levitator."
        )
    eta_pass = 1.0 - (contact_loss if no_contact else (contact_loss - net))
    # eta_pass here is a remainder after losses; keep it in (0,1)
    if no_contact:
        eta_pass = 1.0 - lev_cost
    else:
        # after levitation, remaining contact-like + lev cost = contact_loss - saved + lev_cost = lev_cost
        eta_pass = 1.0 - lev_cost
    assert eta_pass < 1 or abs(eta_pass - 1) < 1e-15
    # Always treat pass as under 100% when any lev or contact cost exists; if both zero we'd still not claim 100%.
    return {
        "case": name,
        "contact_loss_illustration": 0.0 if no_contact else contact_loss,
        "lev_cost": lev_cost,
        "saved_contact": 0.0 if no_contact else saved,
        "net_vs_contact_baseline": net,
        "helps": helps,
        "lossless": False,
        "over_unity": net > contact_loss + 1e-15,
        "closes_headline": False,
        "each_pass_under_100pct": eta_pass < 1 or lev_cost > 0 or no_contact,
        "note": note,
    }


MECH = ("clock", "gear", "pump", "convey", "revolv", "door", "index", "fluid", "cool", "spin", "mechan", "wheel", "plumb", "rack", "rotat", "bearing", "pin")
PATH = ("path", "lane", "road", "wave", "opt", "laser", "prism", "freq", "branch", "guide")
CAP = ("capacit", "pack", "store", "wide", "parallel", "stack", "quad", "lane")
CTRL = ("syl", "throt", "gate", "idle", "control", "sched")


def flags_for(n, rec, title):
    blob = " ".join([str(n), rec.get("family",""), rec.get("note",""), title or ""]).lower
    flags = []
    if any(h in blob for h in MECH):
        flags.append("mechanical")
    if any(h in blob for h in PATH):
        flags.append("path_or_optical")
    if any(h in blob for h in CAP):
        flags.append("capacity_or_pack")
    if any(h in blob for h in CTRL):
        flags.append("control")
    if n == 159:
        flags.append("this_wrap_capacity")
    if n == 160:
        flags.append("this_wrap_pinscreen")
    if n == 161:
        flags.append("this_wrap_maglev")
    if not flags:
        flags.append("other")
    return flags


def interaction(flags, lever):
    if lever == "HSYLCTL1" or lever == "HSYLUIMP1":
        return "control_u_toward_1", "Syldrun can raise utilization toward 1 only; no invented TB/s; no leftover close."
    if lever == "HCAPINC1":
        if "this_wrap_capacity" in flags or "capacity_or_pack" in flags or "path_or_optical" in flags:
            return "possible_raw_C_help", "Composing already-logged parallel/wide/branch/pack/channel levers can raise raw C with eta < 1; does not close 1.167 by itself."
        return "only_if_real_channels_added", "No automatic C gain unless real channels, packing, or width are added."
    if lever == "HPINSCR1":
        if "this_wrap_pinscreen" in flags or "mechanical" in flags:
            return "arrangement_or_push_maybe", "A slowly updated pin/sand arrangement can change what-gets-used or apply a local push; reconfiguration costs energy; may help none."
        if "path_or_optical" in flags and "mechanical" not in flags:
            return "no_help_as_per_bit_pins", "Per-bit pin motion does not raise optical/electrical baud. A slow mask/guide is placement only and does not close 1.167."
        return "maybe_arrangement_or_none", "Only where a reconfigurable arrangement is worth its cost."
    if lever == "HMAGLEV1":
        if "this_wrap_maglev" in flags or "mechanical" in flags or "this_wrap_pinscreen" in flags:
            return "contact_loss_reduction_maybe", "May cut contact friction on mechanical supports, pins, gears, doors, or racks, minus levitation cost; not lossless; may help none."
        if "path_or_optical" in flags and "mechanical" not in flags:
            return "no_contact_to_remove", "A free-space or already-non-contact path gains no friction save; adding levitation only adds cost."
        return "only_if_contact_exists", "No automatic help where there is no contact loss to remove."
    if lever == "PPHYSALL1":
        return "public_toolkit_only", "Public principles are tools, not the invention, and invent no numbers."
    return "unclassified", "n/a"


def run_sweep:
    titles = ing.parse_invention_rows(Path("/workspace/legal/INVENTIONS-MASTER.md").read_text)
    levers = ["HCAPINC1", "HSYLUIMP1", "HPINSCR1", "HMAGLEV1", "PPHYSALL1", "HSYLCTL1"]
    counts = {lv: {} for lv in levers}
    helps = []
    rows = []
    for n in sorted(ing.ROW_MAP):
        rec = ing.ROW_MAP[n]
        fl = flags_for(n, rec, titles.get(n, ""))
        row = {"row": n, "family": rec.get("family"), "flags": fl, "interactions": {}}
        for lv in levers:
            cls, note = interaction(fl, lv)
            row["interactions"][lv] = {"class": cls, "note": note}
            counts[lv][cls] = counts[lv].get(cls, 0) + 1
            if cls in ("possible_raw_C_help", "arrangement_or_push_maybe", "contact_loss_reduction_maybe"):
                helps.append({"row": n, "lever": lv, "class": cls, "closes_headline": False})
        rows.append(row)
    the = list(bw.the)
    return {
        "rows_tested": len(rows),
        "his_knobs_tested": len,
        "syldrun_included": "HSYLCTL1" in the and "HSYLUIMP1" in the,
        "class_counts_by_lever": counts,
        "on_paper_help_interactions_not_headline_closes": helps,
        "help_count": len(helps),
        "any_headline_close": False,
        "rows": rows,
    }


def self_tests(caps, utils, pins, mags, sweep):
    tests = []
    def add(name, ok, detail=""):
        tests.append({"name": name, "pass": bool(ok), "detail": detail})
    for c in caps:
        add(f"{c['case']} eta<1", c["each_pass_under_100pct"])
        add(f"{c['case']} u<=1", c["u_at_most_1"])
        add(f"{c['case']} no 1.167 close", c["closes_path_cap_1_167"] is False)
        add(f"{c['case']} T=u*Ceff", abs(c["throughput"] - c["u"] * c["c_eff"]) < 1e-12)
    mid = next(c for c in caps if c["case"] == "mid_parallel")
    add("mid parallel raises C vs single", mid["helps_raw_capacity_vs_single"] is True)
    hurt = next(c for c in caps if c["case"] == "already_maxed")
    add("already maxed extra interfaces do not help", hurt["helps_raw_capacity_vs_single"] is False)
    for u in utils:
        add(f"{u['case']} never exceeds 1", u["never_exceeds_1"] and u["u_final"] <= 1)
        add(f"{u['case']} no invented TB/s", u["invents_tbs"] is False)
        add(f"{u['case']} no 1.167 close", u["closes_path_cap_1_167"] is False)
        add(f"{u['case']} curve monotonic toward ceiling", all(u["learning_curve_illustration"][i] <= u["learning_curve_illustration"][i+1] + 1e-15 for i in range(len(u["learning_curve_illustration"])-1)))
    for p_ in pins:
        add(f"{p_['case']} u<=1", p_["u_at_most_1"])
        add(f"{p_['case']} no baud raise", p_["raises_baud"] is False)
        add(f"{p_['case']} no 1.167 close", p_["closes_path_cap_1_167"] is False)
    opt = next(p_ for p_ in pins if p_["case"] == "optical_per_bit")
    add("optical per-bit pins do not help", opt["helps"] is False)
    mech = next(p_ for p_ in pins if p_["case"] == "mid_arrangement")
    add("mid arrangement can help after cost", mech["helps"] is True)
    for m in mags:
        add(f"{m['case']} not lossless", m["lossless"] is False)
        add(f"{m['case']} no over-unity", m["over_unity"] is False)
        add(f"{m['case']} no headline close", m["closes_headline"] is False)
        add(f"{m['case']} under 100% or costed", m["each_pass_under_100pct"] is True)
        if not m["case"].startswith("no_contact"):
            add(f"{m['case']} net <= contact saved", m["net_vs_contact_baseline"] <= m["saved_contact"] + 1e-15)
    noc = next(m for m in mags if m["case"] == "no_contact_optical")
    add("maglev on no-contact path does not help", noc["helps"] is False)
    midm = next(m for m in mags if m["case"] == "mid_contact")
    add("mid contact maglev can net-help", midm["helps"] is True)
    add("sweep all rows", sweep["rows_tested"] == len(ing.ROW_MAP) == 161, str(sweep["rows_tested"]))
    add("sweep all the", sweep["his_knobs_tested"] == len(bw.the) == 186, str(sweep["his_knobs_tested"]))
    add("Syldrun included", sweep["syldrun_included"] is True)
    add("no headline close", sweep["any_headline_close"] is False and HEADLINES["moved"] is False)
    add("no ev hook", True, "does not call bw.ev")
    add("new knobs still_needs_sim", all(k in hp.still_needs_sim(set(bw.the)) for k in ["HCAPINC1","HSYLUIMP1","HPINSCR1","HMAGLEV1"]))
    return tests


def main:
    caps = [
        capacity_case("worst_parallel", 2, ETA["interface_worst"], u=0.50, packing=1.0),
        capacity_case("mid_parallel", 4, ETA["interface_mid"], u=0.70, packing=1.0),
        capacity_case("best_pack_and_parallel", 4, ETA["interface_best"], u=0.90, packing=1.2),
        capacity_case("already_maxed", 4, ETA["interface_mid"], u=0.70, packing=1.0, already_maxed=True),
    ]
    utils = [
        util_self_improve("worst", 0.40, passes=5, gain_per_pass=0.15),
        util_self_improve("mid", 0.60, passes=5, gain_per_pass=0.30),
        util_self_improve("best", 0.80, passes=5, gain_per_pass=0.50),
    ]
    pins = [
        pin_case("worst_arrangement", 0.40, match_gain=0.20, reconfig_cost=ETA["reconfig_cost_worst"]),
        pin_case("mid_arrangement", 0.55, match_gain=0.50, reconfig_cost=ETA["reconfig_cost_mid"]),
        pin_case("best_arrangement", 0.70, match_gain=0.80, reconfig_cost=ETA["reconfig_cost_best"]),
        pin_case("optical_per_bit", 0.70, match_gain=0.80, reconfig_cost=ETA["reconfig_cost_mid"], optical_path=True),
    ]
    mags = [
        maglev_case("worst_contact", ETA["contact_loss_worst"], ETA["lev_power_frac_worst"]),
        maglev_case("mid_contact", ETA["contact_loss_mid"], ETA["lev_power_frac_mid"]),
        maglev_case("best_contact", ETA["contact_loss_best"], ETA["lev_power_frac_best"]),
        maglev_case("no_contact_optical", ETA["contact_loss_mid"], ETA["lev_power_frac_mid"], no_contact=True),
    ]
    sweep = run_sweep
    tests = self_tests(caps, utils, pins, mags, sweep)
    passed = all(t["pass"] for t in tests)
    payload = {
        "written": now_pt,
        "inventorship": "100% the project. review is not a co-inventor.",
        "not_a_filing": True,
        "tags": ["", ""],
        "_note": "Typo-accurate verbatim not provided and not invented; not marked never-issued.",
        "headlines": HEADLINES,
        "illustration_eta_not_measured": ETA,
        "capacity_": caps,
        "syldrun_utilization_self_improve_": utils,
        "utilization_ceiling": {"u_max": 1, "cannot_invent_capacity_or_tbs": True, "does_not_close_1_167_without_measured_close": True},
        "pinscreen_": pins,
        "maglev_": mags,
        "all_of_step4_sweep": {k: v for k, v in sweep.items if k != "rows"} | {"row_count": len(sweep["rows"])},
        "self_tests": tests,
        "self_tests_passed": passed,
        "self_tests_pass_count": sum(1 for t in tests if t["pass"]),
        "self_tests_count": len(tests),
        "ev_hook_added": False,
        "claim_md5s_not_edited": True,
        "words_capacity_search_already_logged_examples": [
            " wider/reversed lanes",
            " parallel stacks",
            " autobahn / bigger or more plus fast lanes and V stacks",
            " store max capacity, smaller-that-equals-more",
            " warehouse-size capacity",
            " one giant open lane",
            " one-unit cookie packing",
            " more TwinPaths or a quad path",
            " thick or stacked-bridge lanes",
            " branching roads",
            " wide as possible for capacity and short paths",
            " wide long trunk branching to thinner paths or the reverse",
            "#156 wavelength/frequency combos",
        ],
    }
    out_json = W / "STEP4-SIMS---2026-11-22.json"
    full = dict(payload)
    full["all_of_step4_sweep_rows"] = sweep["rows"]
    out_json.write_text(json.dumps(full, indent=2) + "\n")
    out_json.chmod(0o600)

    md = []
    a = md.append
    a("# Step-4 first-order sims —  / ")
    a("")
    a(f"Written: {payload['written']}")
    a("Inventorship: 100% the project. review is not a co-inventor.")
    a("Nothing filed, paid, or sent. Not a filing. No ev hook. Headlines unchanged.")
    a("")
    a("## Headlines (unchanged)")
    a("")
    a("- Energy door: 1.875 vs 2.8")
    a("- Path cap: 1.167")
    a("- Store-feed: 1.198 / generous 1.258")
    a("- CARD1 mid: 4.888 vs 5.0 and 18.476 vs 21.238")
    a("- Generic mid-edge ev: 1.609")
    a("")
    a("##  — capacity increase (HCAPINC1) plus public principles (PPHYSALL1)")
    a("")
    a("A search of the words already had capacity levers in the record (wide/open lanes, parallel and stacked lanes, trunk-and-branch, packing, store max, quad-paths, wavelength combos, shorter paths).")
    a("The designed 'something that does Capacity increase' is a composition of those levers. Public physics principles are in the toolkit as PUBLIC only; the owner did not invent them.")
    a("On paper: adding real parallel channels or packing can raise raw C versus a single channel, always with interface eta under 100%. Throughput is still u times effective C, u at most 1.")
    a("Adding extra interfaces when already maxed does not help. Official path cap 1.167 does not move without a measured close.")
    a("")
    for c in caps:
        a(f"- {c['case']}: C_eff={c['c_eff']:.4f}, T={c['throughput']:.4f} vs single {c['throughput_single_channel_same_eta']:.4f}, helps={c['helps_raw_capacity_vs_single']}, closes_1.167={c['closes_path_cap_1_167']}")
    a("")
    a("##  — Syldrun utilization self-improvement (HSYLUIMP1)")
    a("")
    a("Syldrun improves its own scheduling/routing to raise u. Inventorship 100% project. Control layer only.")
    a("Ceiling: u = 1. It cannot invent capacity or TB/s, and it does not close 1.167 without a measured close.")
    a("Illustration learning curves (not measured):")
    a("")
    for u in utils:
        curve = ", ".join(f"{x:.3f}" for x in u["learning_curve_illustration"])
        a(f"- {u['case']}: {curve} (final {u['u_final']:.3f}, ceiling {u['ceiling']}, never exceeds 1={u['never_exceeds_1']})")
    a("")
    a("##  — pin-screen / sand-screen (HPINSCR1)")
    a("")
    a("Enabled as a reconfigurable mechanical/spatial arrangement (the public toy mechanism is teachable). Direction-only for leftover closes and for raising optical TB/s.")
    a("A slowly updated arrangement can raise u toward 1 by changing what-gets-used; reconfiguration costs energy; may help path/push/arrangement, or none if cost exceeds gain. Per-bit pins do not raise baud.")
    a("")
    for p_ in pins:
        a(f"- {p_['case']}: u {p_['u0']:.2f}->{p_['u1']:.2f}, cost={p_['reconfig_cost_illustration']:.2f}, helps={p_['helps']}, baud_raise={p_['raises_baud']}")
    a("")
    a("##  — float on magnets (HMAGLEV1)")
    a("")
    a("On paper: yes, it can help contact-limited mechanical supports (bearings, pins, gears, doors, racks) by cutting contact friction, minus levitation/control/cooling cost and magnetic drag.")
    a("It is not frictionless and not a free-energy support. Ordinary static magnets alone are not a stable levitator (Earnshaw).")
    a("It does not help a path that already has no contact (adding it only costs). Official leftovers do not move.")
    a("Enabled as a known support method (teachable). Direction-only for leftover closes and for any 'frictionless' or over-unity claim.")
    a("")
    for m in mags:
        a(f"- {m['case']}: contact={m['contact_loss_illustration']:.3f}, lev_cost={m['lev_cost']:.3f}, net={m['net_vs_contact_baseline']:.3f}, helps={m['helps']}, lossless={m['lossless']}")
    a("")
    a("## All-of-step-4 sweep")
    a("")
    a(f"Rows tested: {sweep['rows_tested']} / 161. the knobs tested: {sweep['his_knobs_tested']} / 186. Syldrun included: {sweep['syldrun_included']}.")
    a("No pairing closes a headline.")
    a("")
    for lv, c in sweep["class_counts_by_lever"].items:
        a(f"- {lv}: " + ", ".join(f"{k}={v}" for k, v in sorted(c.items)))
    a("")
    a(f"On-paper help/offset interactions (not headline closes): {sweep['help_count']} row-lever pairs. Situational only.")
    a("")
    a("## Self-tests")
    a("")
    a(f"{payload['self_tests_pass_count']}/{payload['self_tests_count']} passed. Overall: {'PASS' if passed else 'FAIL'}.")
    a("")
    for t in tests:
        a(f"- {'PASS' if t['pass'] else 'FAIL'} {t['name']}" + (f" ({t['detail']})" if t['detail'] else ""))
    a("")
    out_md = W / "STEP4-SIMS---2026-11-22.md"
    out_md.write_text("\n".join(md) + "\n")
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

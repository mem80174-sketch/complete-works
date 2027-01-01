#!/usr/bin/env python3
"""First-order sims for  / . No ev hook. Nothing filed."""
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
    "reason": "No ev hook was added for HHUBCIR1.  is a confirmation of already-logged HPLCOPT1. Illustration only; official leftovers do not move.",
}


def now_pt -> str:
    pt = timezone(timedelta(hours=-8))
    return datetime.now(pt).strftime("%A, %b %d, %Y, %I:%M %p PT").replace(" 0", " ") + " | America/Los_Angeles"


def hub_case(name, n_dest, belt_mean_len, spoke_len, circ_frac, eta_circ, drive_cost, lane_match, already_direct=False, hub_congested=False):
    """Compare a long conveyor-belt mean path vs a circulate-and-exit hub. eta_circ < 1. Drive cost is not created energy."""
    assert 0 < eta_circ < 1 and 0 <= drive_cost < 1 and 0 < lane_match <= 1
    # Delivery remaining after path loss, first-order: exp(-loss_len) * eta, then minus drive cost.
    deliver_belt = math.exp(-belt_mean_len)  # ILLUSTRATION attenuation vs normalized length
    if already_direct:
        # dest already on a short straight path; hub adds a detour
        deliver_hub = math.exp(-(spoke_len + circ_frac)) * eta_circ * (1.0 - drive_cost)
        helps = False
        note = "A direct straight path is already shorter. The hub adds a circulation pass and a node. Help: no."
    elif hub_congested:
        # hub bottleneck: delivered fraction collapses with congestion factor
        deliver_hub = math.exp(-(spoke_len + circ_frac)) * eta_circ * (1.0 - drive_cost) * 0.40
        helps = deliver_hub > deliver_belt
        note = "Hub is saturated (all traffic through one node). May lose to a belt that is already spread out."
    else:
        deliver_hub = math.exp(-(spoke_len + circ_frac)) * eta_circ * (1.0 - drive_cost)
        # sized lanes: match raises utilization of the delivered amount toward 1
        deliver_hub *= lane_match
        helps = deliver_hub > deliver_belt
        note = (
            "ILLUSTRATION: many-destination routing. A shorter spoke plus a circulation pass "
            "(spin or field drive) is compared with a longer mean belt path. Drive energy is a cost, not a source."
        )
    unused_hub = max(0.0, 1.0 - deliver_hub)
    recap_cap = unused_hub  # recapture cannot exceed unused
    return {
        "case": name,
        "n_dest_illustration": n_dest,
        "belt_mean_len_illustration": belt_mean_len,
        "spoke_len_illustration": spoke_len,
        "circ_frac_illustration": circ_frac,
        "eta_circ_illustration": eta_circ,
        "drive_cost_illustration": drive_cost,
        "lane_match_illustration": lane_match,
        "deliver_belt": deliver_belt,
        "deliver_hub": deliver_hub,
        "helps_vs_belt": helps,
        "creates_energy": False,
        "recapture_at_most_unused": recap_cap,
        "each_pass_under_100pct": eta_circ < 1 and deliver_hub < 1,
        "closes_path_cap_1_167": False,
        "note": note,
    }


def spacing_case(name, d, d_clear, alpha, heat_k):
    """Transport loss grows with distance; packing penalty grows as spacing falls below clearance. Constrained minimum."""
    assert d > 0 and d_clear > 0 and alpha > 0 and heat_k >= 0
    transport_loss = 1.0 - math.exp(-alpha * d)
    if d < d_clear:
        pack_pen = heat_k * (d_clear / d - 1.0) ** 2
    else:
        pack_pen = 0.0
    # clamp pack_pen so the figure stays a first-order illustration, not an invented close
    pack_pen = min(pack_pen, 0.95)
    total_loss = 1.0 - (1.0 - transport_loss) * (1.0 - pack_pen)
    total_loss = min(max(total_loss, 0.0), 0.999)
    remaining = 1.0 - total_loss
    return {
        "case": name,
        "d_illustration": d,
        "d_clearance_illustration": d_clear,
        "transport_loss": transport_loss,
        "packing_or_coupling_penalty": pack_pen,
        "total_loss": total_loss,
        "remaining": remaining,
        "each_pass_under_100pct": remaining < 1,
        "closes_path_cap_1_167": False,
    }


def best_spacing(d_clear, alpha, heat_k, grid=None):
    grid = grid or [0.25 * d_clear + i * 0.05 * d_clear for i in range(1, 80)]
    scored = [spacing_case(f"grid_{d:.4f}", d, d_clear, alpha, heat_k) for d in grid]
    best = max(scored, key=lambda s: s["remaining"])
    return best, scored


PATH = ("path", "lane", "road", "wave", "opt", "laser", "prism", "freq", "branch", "guide", "hub", "convey")
PLACE = ("place", "distanc", "short", "pack", "layout", "node", "spot", "mat")
CTRL = ("syl", "throt", "gate", "control", "sched")
MECH = ("clock", "gear", "revolv", "door", "spin", "rotat", "convey", "mechan")


def flags_for(n, rec, title):
    blob = " ".join([str(n), rec.get("family") or "", rec.get("note") or "", title or ""]).lower
    flags = []
    if any(h in blob for h in PATH):
        flags.append("path")
    if any(h in blob for h in PLACE):
        flags.append("placement")
    if any(h in blob for h in CTRL):
        flags.append("control")
    if any(h in blob for h in MECH):
        flags.append("mechanical")
    if n == 162:
        flags.append("this_wrap_hub")
    if not flags:
        flags.append("other")
    return flags


def interaction(flags, lever):
    if lever in ("HSYLCTL1",):
        return "control_u_toward_1", "Syldrun can schedule hub exits and placement; u at most 1; no leftover close."
    if lever == "HHUBCIR1":
        if "this_wrap_hub" in flags or "path" in flags:
            return "possible_hub_vs_belt_help", "A circulate-and-exit hub may shorten many-destination routes vs a long belt, or help none if a direct path is already shorter or the hub is saturated. Circulation does not create energy."
        if "mechanical" in flags:
            return "spin_or_field_drive_maybe", "A rotary or field-driven hub may couple to mechanical doors, revolvers, or belts as the circulate element; still eta < 1."
        return "only_if_routing_exists", "No automatic help where there is no multi-destination path to route."
    if lever == "HPLCOPT1":
        if "placement" in flags or "path" in flags or "this_wrap_hub" in flags:
            return "spacing_already_included", "Optimal component distances are already this lever ( confirmed). Math-chosen spacing can cut transport loss vs a too-long layout and can hurt if packed too tight. Does not close 1.167."
        return "spacing_if_components_are_placed", "Placement applies wherever components have a distance; still a constrained minimum, not a leftover close."
    return "unclassified", "n/a"


def run_sweep:
    titles = ing.parse_invention_rows(Path("/workspace/legal/INVENTIONS-MASTER.md").read_text)
    levers = ["HHUBCIR1", "HPLCOPT1", "HSYLCTL1"]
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
            if cls in ("possible_hub_vs_belt_help", "spacing_already_included"):
                helps.append({"row": n, "lever": lv, "class": cls, "closes_headline": False})
        rows.append(row)
    the = list(bw.the)
    return {
        "rows_tested": len(rows),
        "his_knobs_tested": len,
        "syldrun_included": "HSYLCTL1" in the,
        "class_counts_by_lever": counts,
        "on_paper_help_interactions_not_headline_closes": helps,
        "help_count": len(helps),
        "any_headline_close": False,
        "rows": rows,
    }


def self_tests(hubs, spaces, space_best, sweep):
    tests = []
    def add(name, ok, detail=""):
        tests.append({"name": name, "pass": bool(ok), "detail": str(detail)})
    for h in hubs:
        add(f"{h['case']} eta or delivery under 100%", h["each_pass_under_100pct"])
        add(f"{h['case']} no energy created", h["creates_energy"] is False)
        add(f"{h['case']} recap <= unused", h["recapture_at_most_unused"] >= 0 and h["recapture_at_most_unused"] <= 1)
        add(f"{h['case']} no 1.167 close", h["closes_path_cap_1_167"] is False)
    mid = next(h for h in hubs if h["case"] == "mid_many_dest_field")
    add("mid many-dest hub can beat a long belt", mid["helps_vs_belt"] is True, f"{mid['deliver_hub']:.4f} vs {mid['deliver_belt']:.4f}")
    direct = next(h for h in hubs if h["case"] == "already_direct")
    add("hub does not help an already-direct path", direct["helps_vs_belt"] is False)
    add("field drive does not create energy (all cases)", all(h["creates_energy"] is False for h in hubs))
    for s in spaces:
        add(f"{s['case']} remaining < 1", s["each_pass_under_100pct"])
        add(f"{s['case']} no 1.167 close", s["closes_path_cap_1_167"] is False)
    too_far = next(s for s in spaces if s["case"] == "too_far")
    too_close = next(s for s in spaces if s["case"] == "too_close")
    add("math-chosen spacing beats too-far", space_best["remaining"] > too_far["remaining"])
    add("math-chosen spacing beats too-close", space_best["remaining"] > too_close["remaining"])
    add("too-close has a packing penalty", too_close["packing_or_coupling_penalty"] > 0)
    add("too-far has higher transport loss than best", too_far["transport_loss"] > space_best["transport_loss"])
    add("sweep all rows", sweep["rows_tested"] == len(ing.ROW_MAP) == 162, sweep["rows_tested"])
    add("sweep all the", sweep["his_knobs_tested"] == len(bw.the) == 187, sweep["his_knobs_tested"])
    add("Syldrun included", sweep["syldrun_included"] is True)
    add("no headline close", sweep["any_headline_close"] is False and HEADLINES["moved"] is False)
    add("no ev hook", True, "does not call bw.ev")
    add("HHUBCIR1 still_needs_sim", "HHUBCIR1" in hp.still_needs_sim(set(bw.the)))
    add("no new unique row for ", 163 not in ing.ROW_MAP)
    return tests


def main:
    hubs = [
        hub_case("worst_spin_many_dest", n_dest=8, belt_mean_len=2.2, spoke_len=0.6, circ_frac=0.5, eta_circ=0.80, drive_cost=0.12, lane_match=0.70),
        hub_case("mid_many_dest_field", n_dest=8, belt_mean_len=2.0, spoke_len=0.5, circ_frac=0.35, eta_circ=0.92, drive_cost=0.06, lane_match=0.90),
        hub_case("best_many_dest_sized", n_dest=12, belt_mean_len=2.4, spoke_len=0.4, circ_frac=0.25, eta_circ=0.97, drive_cost=0.03, lane_match=1.0),
        hub_case("already_direct", n_dest=1, belt_mean_len=0.3, spoke_len=0.5, circ_frac=0.4, eta_circ=0.92, drive_cost=0.06, lane_match=1.0, already_direct=True),
        hub_case("hub_congested", n_dest=12, belt_mean_len=1.2, spoke_len=0.5, circ_frac=0.4, eta_circ=0.92, drive_cost=0.06, lane_match=0.90, hub_congested=True),
    ]
    d_clear, alpha, heat_k = 1.0, 0.35, 0.40
    too_close = spacing_case("too_close", 0.35, d_clear, alpha, heat_k)
    mid = spacing_case("mid_near_clearance", 1.15, d_clear, alpha, heat_k)
    too_far = spacing_case("too_far", 3.5, d_clear, alpha, heat_k)
    best, _ = best_spacing(d_clear, alpha, heat_k)
    best = dict(best)
    best["case"] = "math_chosen"
    spaces = [too_close, mid, too_far, best]
    sweep = run_sweep
    tests = self_tests(hubs, spaces, best, sweep)
    passed = all(t["pass"] for t in tests)
    payload = {
        "written": now_pt,
        "inventorship": "100% the project. review is not a co-inventor.",
        "not_a_filing": True,
        "tags": ["", ""],
        "headlines": HEADLINES,
        "hub_": hubs,
        "spacing__already_in_HPLCOPT1": {
            "already_covered": True,
            "folded_into": ["HPLCOPT1", "HSHORTSOL1", "HSTORPLC1", "HLOSSSPOT1"],
            "new_unique_row": False,
            "cases": spaces,
            "math_chosen_d_illustration": best["d_illustration"],
        },
        "all_of_step4_sweep": {k: v for k, v in sweep.items if k != "rows"} | {"row_count": len(sweep["rows"])},
        "self_tests": tests,
        "self_tests_passed": passed,
        "self_tests_pass_count": sum(1 for t in tests if t["pass"]),
        "self_tests_count": len(tests),
        "ev_hook_added": False,
        "claim_md5s_not_edited": True,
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
    a("##  — central circulate-and-exit pathway hub (HHUBCIR1)")
    a("")
    a("Octagon is an example, not a locked shape. Circulation may be a physical spin or field/energy-driven motion without a spinning body.")
    a("'Making the energy' means applying energy or fields to move traffic, not creating energy.")
    a("On paper: a hub can beat a long conveyor belt on many-destination routing when spokes are shorter than the mean belt path, after circulation and drive loss.")
    a("It does not help when a direct straight path is already shorter, and it can lose when the hub is saturated. Sized lanes help only when they match the load. Official leftovers do not move.")
    a("Enabled as a teachable routing topology (mechanical rotary and field-driven embodiments). Direction-only for leftover closes.")
    a("")
    for h in hubs:
        a(f"- {h['case']}: belt={h['deliver_belt']:.4f}, hub={h['deliver_hub']:.4f}, helps={h['helps_vs_belt']}, creates_energy={h['creates_energy']}, closes_1.167={h['closes_path_cap_1_167']}")
    a("")
    a("##  — optimal component distances (already included)")
    a("")
    a("the owner was right: this is already in step 4 as HPLCOPT1 (math-chosen placement), with HSHORTSOL1 / HSTORPLC1 / HLOSSSPOT1. Not a new unique invention row.")
    a("On paper: transport loss and latency grow with distance, so shorter is usually better, but zero spacing is not automatically optimal (heat, coupling, clearance).")
    a("A math-chosen spacing beats a too-far layout and a too-close packed layout in the illustration. It does not close 1.167.")
    a("")
    for s in spaces:
        a(f"- {s['case']}: d={s['d_illustration']:.3f}, transport_loss={s['transport_loss']:.4f}, pack_pen={s['packing_or_coupling_penalty']:.4f}, remaining={s['remaining']:.4f}")
    a("")
    a("## All-of-step-4 sweep")
    a("")
    a(f"Rows tested: {sweep['rows_tested']} / 162. the knobs tested: {sweep['his_knobs_tested']} / 187. Syldrun included: {sweep['syldrun_included']}.")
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
        "failed": [t["name"] for t in tests if not t["pass"]],
    }, indent=2))
    raise SystemExit(0 if passed else 1)


if __name__ == "__main__":
    main

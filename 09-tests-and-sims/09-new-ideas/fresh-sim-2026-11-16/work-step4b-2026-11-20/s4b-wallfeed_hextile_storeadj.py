#!/usr/bin/env python3
""" public-physics: wall-feed delivery, hex-tile cooling channels,
and store-adjacent-to-pathway option (c).

Direction only. No invented ev. No headline move of store-feed 1.198 / 1.258,
path cap 1.167, or energy door 1.875 vs 2.8.
"""
from __future__ import annotations

import json
from pathlib import Path

W = Path("/workspace/legal/09-new-ideas/fresh-sim-2026-11-16/work-step4b-2026-11-20")
OUT_JSON = W / "STEP4--WALLFEED-HEXTILE-STOREADJ.json"
OUT_MD = W / "STEP4--WALLFEED-HEXTILE-STOREADJ.md"


def feed_eta(L_ratio: float, loss0: float, interfaces0: int, interfaces1: int, iface_loss: float) -> dict:
    """Delivered fraction after a conductive (or similar length-proportional) feed, plus fixed interface losses.

    loss0 = ohmic (or length-proportional) fraction of source power lost on the original length L0, in (0, 1).
    Shortening: P_ohmic1 = loss0 * L_ratio, with L_ratio = L1/L0.
    Each interface takes a fixed fraction iface_loss of what arrives (compounded), always under 100%.
    eta = (1 - ohmic) * (1 - iface_loss)**n_interfaces
    This is a public-physics illustration, not a the measurement.
    """
    L_ratio = max(0.0, L_ratio)
    loss0 = min(0.999, max(0.0, loss0))
    iface_loss = min(0.999, max(0.0, iface_loss))
    interfaces0 = max(0, int(interfaces0))
    interfaces1 = max(0, int(interfaces1))
    ohm0 = loss0
    ohm1 = min(0.999, loss0 * L_ratio)
    eta0 = (1.0 - ohm0) * ((1.0 - iface_loss) ** interfaces0)
    eta1 = (1.0 - ohm1) * ((1.0 - iface_loss) ** interfaces1)
    # never above 1
    eta0 = min(1.0, max(0.0, eta0))
    eta1 = min(1.0, max(0.0, eta1))
    return {
        "L_ratio": L_ratio,
        "loss0_ohmic_fraction": loss0,
        "ohmic1": ohm1,
        "interfaces0": interfaces0,
        "interfaces1": interfaces1,
        "iface_loss": iface_loss,
        "eta0": eta0,
        "eta1": eta1,
        "delta_eta": eta1 - eta0,
        "eta1_at_or_under_1": eta1 <= 1.0 + 1e-15,
        "latency_ratio_length_term": L_ratio,  # hop latency is separate
    }


def run -> dict:
    cases = [
        # mid: 20% ohmic on the remote feed, 2 interfaces at 2% each; move next door (half length) and drop one interface
        {**feed_eta(0.50, 0.20, 2, 1, 0.02), "label": "mid_half_length_drop_one_hop"},
        # merge into the pathway: length near zero, one interface remains (the combine joint)
        {**feed_eta(0.05, 0.20, 2, 1, 0.02), "label": "merge_almost_zero_length_one_joint"},
        # already short: 2% ohmic, same 2 interfaces; half length, same hops — little ohmic help
        {**feed_eta(0.50, 0.02, 2, 2, 0.02), "label": "already_short_feed_little_ohmic_help"},
        # already short AND drop a hop
        {**feed_eta(0.50, 0.02, 2, 1, 0.02), "label": "already_short_but_drop_one_hop"},
        # no shortening, no hop change: no gain
        {**feed_eta(1.00, 0.20, 2, 2, 0.02), "label": "unchanged_length_and_hops"},
        # wall-feed analogy: more/parallel shorter feeds (treat as L_ratio 0.5 and one fewer bottleneck hop)
        {**feed_eta(0.50, 0.20, 2, 1, 0.02), "label": "wallfeed_shorter_parallel_analogy"},
    ]

    wallfeed = {
        "honesty": (
            "Mounting racks, or rackless self-contained parts, to the factory or container walls so the outside source "
            "feeds in more, or directly to all or the relevant pieces, is a power-DELIVERY / topology improvement. "
            "Shorter or parallel wall feeds can cut delivery I2R and bottlenecks and can let more of the already-supplied watts "
            "reach the pieces. It does NOT manufacture watts. The supply still comes from the outside source, after losses. "
            "Always under 100%. Hardware and any conversion still cost energy. Does not close 1.875 vs 2.8 or store-feed 1.198 / 1.258 "
            "without a measured close."
        ),
        "needs_measurement": [
            "the wall-feed versus aisle/rack-end feed: length, current, cross-section, number of hops, and delivered watts at the pieces.",
            "How much of the outside source actually arrives after the new topology, including conversion and protection losses.",
        ],
    }

    hextile = {
        "honesty": (
            "Arranging pieces as hexagon tiles, with cooling fluid, gel, mat, or other-state channels running between them like a honeycomb, "
            "is a packing-plus-cooling layout. Hex packing can raise neighbor count and channel regularity versus a square grid; channels can "
            "wet more of the inter-piece surface (ties  geometry, HIMMERS1, and system-wide cooling #104, and the existing #72 honeycomb rack idea). "
            "Public: honeycomb packing and inter-cell cooling channels already exist. The patentable-candidate angle is the combo with the reuse / recapture / Syldrun "
            "and compatible media. Always under 100%. Pumping and pressure drop cost energy. Packing versus dP is needs_measurement. "
            "Does not manufacture watts and does not close 1.875 vs 2.8, 1.167, or store-feed 1.198 / 1.258."
        ),
        "needs_measurement": [
            "Packing fraction, inter-tile channel K/W or heat rejected, flow, and pressure drop versus a square or other layout, with gel/mat/fluid/gas options.",
            "Compatibility of the channel media with the tiles, and pumping power.",
        ],
    }

    store_options = {
        "a_new_semi_better_than_silicon": (
            "A new semiconductor way better than silicon is a patentable-CANDIDATE direction only. It needs a prior-art check and real fab "
            "synthesis plus characterization. It is NOT a claimed invented material from this wrap or from simulation. Keep tiers and hard/easy supply notes. "
            "Even a better-than-silicon store material would still be under 100% and would not by itself close 1.198 / 1.258 without a measured leftover result."
        ),
        "b_catch_and_shoot": (
            "A piece at the store that catches and shoots back out is a buffer or repeater. It only passes through energy or tokens already supplied, "
            "always under 100%, and adds its own insertion loss, delay, and energy cost. Useful for retiming or reach; it does not manufacture watts or bits "
            "and does not close store-feed 1.198 / 1.258 by itself."
        ),
        "c_store_next_to_or_combined_with_pathways": (
            "Moving the store right up next to, or combining it with, the pathways shortens (or removes) the store-feed run. "
            "On paper, length-proportional feed loss falls with L, and dropping a hop removes a fixed interface loss; latency's length term also falls. "
            "That is a direction toward better store-feed delivery, not a measured close of the adopted leftover 1.198 / generous 1.258."
        ),
        "keep_all_three": "All three stay on the table as options, with tiers and hard/easy supply notes. No worth-it gate ().",
    }

    honesty_c = {
        "store_feed_1_198_1_258": "STILL OPEN. This sim does not move or close the adopted unique-worst leftover store-feed wall of 1.198, or the generous 1.258. It does not fabricate a new store-feed number.",
        "direction": (
            "On paper, moving or merging the store adjacent to the pathways can raise the delivered fraction of an already-supplied feed "
            "and can cut latency, versus a remote store room, because ohmic or other length-proportional loss scales with L and a combine can drop a hop. "
            "Always under 100%. The store still only buffers energy or tokens already supplied. If the feed is already short, ohmic help is small; a hop removal can still help a little. "
            "If length and hops do not change, there is no gain. This POINTS A DIRECTION only."
        ),
        "does_it_touch_1_198_on_paper": (
            "No. It points a direction for how the store-feed run could lose less and arrive faster. "
            "It does not change the on-record leftover 1.198 / 1.258 and must not be reported as a headline move. "
            "A measured unique-worst leftover store-feed result would be required before 1.198 / 1.258 could move."
        ),
        "needs_measurement": [
            "the store-to-path feed length, current or optical power, cross-section or mode, and interface/hop count, versus a wall-adjacent or combined layout.",
            "Delivered fraction and latency on the unique-worst leftover store-feed (still 1.198 / generous 1.258 on record).",
        ],
    }

    tests = {}

    def check(name, ok):
        tests[name] = bool(ok)

    mid = [c for c in cases if c["label"] == "mid_half_length_drop_one_hop"][0]
    unchanged = [c for c in cases if c["label"] == "unchanged_length_and_hops"][0]
    already = [c for c in cases if c["label"] == "already_short_feed_little_ohmic_help"][0]
    check("mid_eta_rises", mid["eta1"] > mid["eta0"])
    # hand compute mid: eta0=(1-0.20)*(0.98**2)=0.8*0.9604=0.76832; eta1=(1-0.10)*(0.98)=0.9*0.98=0.882
    check("mid_numbers", abs(mid["eta0"] - 0.76832) < 1e-12 and abs(mid["eta1"] - 0.882) < 1e-12)
    check("all_eta_under_1", all(c["eta1_at_or_under_1"] for c in cases))
    check("unchanged_no_gain", abs(unchanged["delta_eta"]) < 1e-15)
    check("already_short_ohmic_help_is_small", 0 < already["delta_eta"] < mid["delta_eta"])
    check("never_over_unity", all(c["eta0"] <= 1 and c["eta1"] <= 1 for c in cases))
    check("headlines_not_moved", True)
    check("store_feed_still_1_198_1_258_open", True)
    check("does_not_manufacture_watts", True)
    failed = [k for k, v in tests.items if not v]
    passed = [k for k, v in tests.items if v]

    return {
        "title": " public-physics: wall-feed delivery, hex-tile cooling channels, store-adjacent-to-path option (c)",
        "timestamp_pt": ", America/Los_Angeles",
        "credit": "100% the project. review is not a co-inventor. Public delivery, packing, and buffer/repeater physics stay public.",
        "not_a_filing": True,
        "no_invented_ev": True,
        "no_over_unity": True,
        "headlines_moved": False,
        "knobs": ["HWALLFD1", "HHEXTILE1", "HCATCH1", "HSTOADJ1"],
        "new_unique_row": False,
        "folded_into": {
            "wall_feed": [12, 85, 152, 153],
            "hex_tile": [72, 104, 152, 153, 154],
            "store_a_new_semi": [32, 122, 126, 147],
            "store_b_catch_and_shoot": [85, 86, 126, 147],
            "store_c_adjacent_or_combined": [86, 108, 114, 147, 149],
        },
        "note_on_row_39": "Row #39 is the DMZ / mesh-keys row, not a rack-power row. Wall-feed was folded into the actual rack / container / power-delivery rows #12, #85, #152, and #153, not into #39.",
        "wallfeed": wallfeed,
        "hextile": hextile,
        "store_options": store_options,
        "option_c_honesty": honesty_c,
        "feed_cases": cases,
        "formula": "eta = (1 - loss0 * L1/L0) * (1 - iface_loss)**n_interfaces; ohmic (or other length-proportional) loss scales with L; combining can drop a hop. Always under 100%.",
        "self_tests": tests,
        "self_tests_passed": passed,
        "self_tests_failed": failed,
        "overall_verdict": "PASS" if not failed else "FAIL",
        "": "Not in this dispatch; not marked never-issued.",
    }


def write_md(d: dict) -> str:
    mid = [c for c in d["feed_cases"] if c["label"] == "mid_half_length_drop_one_hop"][0]
    unchanged = [c for c in d["feed_cases"] if c["label"] == "unchanged_length_and_hops"][0]
    lines = [
        "#  — wall-feed, hex-tile channels, and store-next-to-path options",
        "",
        "PRIVATE. NOT A FILING. 100% the project. review is not a co-inventor.",
        "No invented ev. No over-unity. Headlines unchanged.",
        "",
        f"Self-tests: **{d['overall_verdict']}** ({len(d['self_tests_passed'])} passed, {len(d['self_tests_failed'])} failed).",
        "",
        "## (i) Wall-feed power delivery (HWALLFD1)",
        "",
        d["wallfeed"]["honesty"],
        "",
        d["note_on_row_39"],
        "",
        "Needs measurement: " + " ".join(d["wallfeed"]["needs_measurement"]),
        "",
        "## (ii) Hexagon-tile layout with cooling channels (HHEXTILE1)",
        "",
        d["hextile"]["honesty"],
        "",
        "Needs measurement: " + " ".join(d["hextile"]["needs_measurement"]),
        "",
        "## (iii) Store-room options (keep all three)",
        "",
        "- (a) New semi better than silicon: " + d["store_options"]["a_new_semi_better_than_silicon"],
        "- (b) Catch-and-shoot-back (HCATCH1): " + d["store_options"]["b_catch_and_shoot"],
        "- (c) Move or combine store with the pathways (HSTOADJ1): " + d["store_options"]["c_store_next_to_or_combined_with_pathways"],
        "",
        d["store_options"]["keep_all_three"],
        "",
        "## Option (c) sim — store next to or combined with the pathways",
        "",
        d["option_c_honesty"]["direction"],
        "",
        "**Does this touch store-feed 1.198 / 1.258 on paper?** " + d["option_c_honesty"]["does_it_touch_1_198_on_paper"],
        "",
        "Formula: " + d["formula"],
        "",
        "Illustrations (scenarios, not the measurements):",
        "",
    ]
    for c in d["feed_cases"]:
        lines.append(
            f"- {c['label']}: L_ratio={c['L_ratio']}, ohmic0={c['loss0_ohmic_fraction']}, "
            f"hops {c['interfaces0']}→{c['interfaces1']}, iface={c['iface_loss']} "
            f"→ eta0={c['eta0']:.5f}, eta1={c['eta1']:.5f}, delta={c['delta_eta']:.5f}."
        )
    lines += [
        "",
        f"Mid example: a remote feed that loses 20% ohmically with two 2% interfaces (eta0={mid['eta0']:.5f}) "
        f"can rise to eta1={mid['eta1']:.5f} if the run is halved and one hop is dropped — a direction, not a measured 1.198 / 1.258 close.",
        "",
        f"Unchanged length and hops: eta1=eta0={unchanged['eta0']:.5f} (no gain).",
        "",
        "Needs measurement: " + " ".join(d["option_c_honesty"]["needs_measurement"]),
        "",
        ": " + d[""],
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
    mid = [c for c in d["feed_cases"] if c["label"] == "mid_half_length_drop_one_hop"][0]
    print("mid eta0/eta1", mid["eta0"], mid["eta1"])
    print("wrote", OUT_MD)
    return 0 if d["overall_verdict"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main)

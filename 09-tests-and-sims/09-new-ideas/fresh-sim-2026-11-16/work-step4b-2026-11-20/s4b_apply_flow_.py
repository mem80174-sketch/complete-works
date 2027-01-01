#!/usr/bin/env python3
""": apply the  regulated-flow / gating idea to the energy door
and to the other flow-limited doors.

Honesty: nozzles, gravity-spin, and gating do not create energy. They regulate,
sort, and utilize flow that already exists, minus losses. No invented ev,
no over-unity, no headline movement without a real measured close.

 typo-accurate verbatim was not present in WORDS-MASTER.txt
when this run started and is not invented here. The mechanism evaluated is
the structured description relayed with .
"""
from __future__ import annotations

import json
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

PT = ZoneInfo("America/Los_Angeles")
W = Path(__file__).resolve.parent

ENERGY = 1.875
ENERGY_BAR = 2.8
ENERGY_GAP = ENERGY_BAR - ENERGY  # 0.925
PATH = 1.167
STORE = 1.198
STORE_GENEROUS = 1.258
CARD1_MID = 4.888
CARD1_MID_BAR = 5.0
CARD1_BEST = 18.476
CARD1_BEST_BAR = 21.238


def now_pt -> str:
    return datetime.now(PT).strftime("%A, %b %-d, %Y, %-I:%M %p PT") + " | America/Los_Angeles"


def main -> None:
    mechanism = {
        "source": " as relayed with ; typo-accurate  verbatim was not in the words master and was not invented",
        "elements": [
            "nozzles on either side",
            "always-regulated / metered flow (Syldrun as the always-regulated control layer)",
            "vat / rocket-chamber with screw, drill, tread, or track edge-spin plus gravity feed",
            "multi-speed lanes",
            "timed and size-sorted trap-door gating",
        ],
        "what_it_is": "A flow / throughput / sorting / metering architecture. It can regulate, sort, and utilize a stream. It is not an energy source.",
        "conservation": "Gravity feed and edge-spin only convert potential or already-supplied energy, minus losses (mgh and shaft work, never more). Nozzles and trap-door gates dissipate or redirect; they do not add net energy. Recapture or turbine takeoff on a regulated stream is still efficiency < 100%. No over-unity.",
        "public_standing_alone": [
            "metering nozzles and flow regulators",
            "gravity chutes and screw / auger / drill conveyors",
            "multi-lane / multi-speed conveyors or traffic lanes",
            "timed or size-sorted trap-door or hopper gates",
            "rocket or vat chambers as vessels",
        ],
        "his_novel_combo_pending_verbatim_backfill": (
            "The integrated combo — per-side metered nozzles, always-regulated flow under Syldrun, "
            "a vat / chamber with edge-spin and gravity feed, multi-speed lanes, and timed / size-sorted "
            "trap-door gating — applied across the #146–#151 flow / path / store / energy family. "
            "Public standalone parts are not the. Formal inventorship wording should be locked to typo-accurate  words once those are backfilled."
        ),
    }

    energy_door = {
        "door": "energy",
        "current": ENERGY,
        "pass_bar": ENERGY_BAR,
        "gap": ENERGY_GAP,
        "card": "SEALED ENERGY-DOOR CARD ( / ).  applies this idea as the on-record answer to that card.",
        "verdict": "only_shape",
        "closes": False,
        "narrows_measured": False,
        "possible_unquantified_narrow": "needs_sim",
        "why": (
            f"The leftover is an energy-availability gap of {ENERGY_GAP:.3f} (1.875 vs the 2.8 pass bar). "
            "Nozzles, gravity-spin, multi-speed lanes, and trap-door gating regulate and sort flow; they do not create the missing energy. "
            "A gravity-fed spinning chamber only returns mgh minus losses, already in the spirit of #151, and is not a new source. "
            "A 'rocket-chamber' here is a vessel and flow machine, not free combustion energy. "
            "The only honest path to a narrow is if always-regulated flow cuts avoidable spill or off-design loss on an already-logged recapture / converter / hydro path (#150 / #151 / #119), with conversion still < 100%. "
            "No leftover-waste fraction or converter curve was specified, so that delta is not invented and stays needs_sim. "
            "Even a perfect regulator cannot manufacture 0.925 of energy door by itself. This does not close 1.875 vs 2.8 and is not a measured narrow. The adopted energy-door headline stays 1.875."
        ),
        "headline_effect": "no_move",
    }

    path_door = {
        "door": "path_cap_leftover",
        "current": PATH,
        "row": "#148 / HTHROTL1",
        "verdict": "only_shape",
        "closes": False,
        "narrows_measured": False,
        "possible_unquantified_narrow": "needs_sim",
        "why": (
            "The confirmed the-only tough-case result is 1.167, path-capped. Multi-speed lanes, timed / size-sorted trap-door gating, and metered nozzles are aimed at the right kind of problem: they can sort work onto the right lane, prevent flooding or starving a path, and raise utilization of an existing path width. "
            "That is in the same family as #148's split-rejoin throttle-check and front / back sync. "
            "Software or mechanical regulation can raise utilization toward a path cap; it cannot invent a new ev past that cap. "
            "The adopted 1.167 is already described as path-capped, which means the limiter is the path itself. This run does not demonstrate unused path slack, so it does not move 1.167. "
            "Whether any unused slack exists is needs_sim. This does not close the path leftover and does not lift the path cap."
        ),
        "headline_effect": "no_move",
    }

    store_feed = {
        "door": "store_feed",
        "current": STORE,
        "generous": STORE_GENEROUS,
        "rows": "#147 / HSTOMAX1 and #149 / HFEEDDR1",
        "verdict": "only_shape",
        "closes": False,
        "narrows_measured": False,
        "possible_unquantified_narrow": "needs_sim",
        "why": (
            "The store-feed / connection door is 1.198 (generous 1.258). #149's own answer is more or bigger doors and faster outside distribution — that is what would lift the door width. "
            "Size-sorted trap-door gating and metered nozzles can sort and pace what goes through the existing doors (right size through the right opening, less spill or blockage), which is utilization and packing of the current feed, not a wider door. "
            "Any fill-efficiency gain toward the door, or leftover-gap packing, is needs_sim and is not invented here. This does not raise the adopted 1.198 / 1.258 door numbers and does not close CARD1 mid 4.888 vs 5.000 or best 18.476 vs 21.238."
        ),
        "headline_effect": "no_move",
    }

    plumbing = {
        "door": "#146_plumbing_and_#151_gravity_flow",
        "rows": "#146 / HPLUMB1 and #151 / HGRAVFL1",
        "verdict": "applicable_flow_control",
        "closes": False,
        "narrows_measured": False,
        "why": (
            "Nozzles, always-regulated flow, a vat / chamber, gravity feed, and edge-spin are a natural control and routing layer for the #146 flood / empty / seal network and the #151 gravity / aqueduct / water-wheel loops (speed up, slow down, or lock). "
            "Syldrun is the always-regulated control layer. This can help how fluid is metered and sorted through those already-logged systems. "
            "It does not create net energy: gravity and spin still return only what was supplied, minus losses, consistent with the no-free-energy rule on #151. No plumbing or gravity ev is invented. No headline moves."
        ),
        "headline_effect": "no_move",
    }

    recapture = {
        "door": "#150_recapture_and_converters",
        "rows": "#150 / HDVPOW1, plus #119 recapture and #151 in-line recovery",
        "verdict": "only_shape",
        "closes": False,
        "narrows_measured": False,
        "possible_unquantified_narrow": "needs_sim",
        "why": (
            "A steadier, metered stream can keep a recapture converter or in-line hydro device closer to a better operating point than an unregulated surge, which can slightly improve recovery of energy that is already in the stream. That is a recognized public part-load / matching effect, applied here under the always-regulated (Syldrun) control. "
            "Conversion remains < 100%. This is not new energy and not over-unity. Without a converter curve and a measured spill fraction, no narrow of 1.875 vs 2.8 is claimed. needs_sim. The energy door stays 1.875."
        ),
        "headline_effect": "no_move",
    }

    summary = {
        "energy_door_1.875_vs_2.8": "only_shape — does not close; any recapture-efficiency narrow is needs_sim and not measured; headline unchanged",
        "path_cap_1.167": "only_shape — does not lift the path cap; utilization slack is needs_sim; headline unchanged",
        "store_feed_1.198_generous_1.258": "only_shape — does not widen the door; sort / meter only; headline unchanged",
        "plumbing_146_and_gravity_151": "applicable flow control on already-logged loops; no new energy; no headline movement",
        "recapture_150": "possible better matching on recapture, still <100%, needs_sim, does not close the energy door",
        "any_headline_moved": False,
        "cards_still_open": ["CARD1", "CARD2", "SYL-S1", "SYL-S2"],
        "energy_card_status": (
            "project has now directed this idea onto the sealed energy-door card (). "
            "It is recorded as an on-record answer and evaluated honestly as not a close of 1.875 vs 2.8. "
            "The card stays open. No further lever is suggested."
        ),
    }

    out = {
        "written": now_pt,
        "private": True,
        "filing": False,
        "source": " apply-the-flow-idea to the energy-door card and other flow-limited doors",
        "_verbatim_status": "not_in_words_master_not_invented_suspected_miss",
        "inventorship": "100% the project for the novel combo, once typo-accurate  words are backfilled. Public metering, gravity conveyors, multi-lane sorting, and trap-door gates standing alone are not the.",
        "mechanism": mechanism,
        "per_door": {
            "energy": energy_door,
            "path_cap": path_door,
            "store_feed": store_feed,
            "plumbing_and_gravity": plumbing,
            "recapture": recapture,
        },
        "summary": summary,
        "headlines": {
            "leftover": PATH,
            "store_feed": STORE,
            "generous": STORE_GENEROUS,
            "energy": ENERGY,
            "energy_bar": ENERGY_BAR,
            "card1_mid": CARD1_MID,
            "card1_best": CARD1_BEST,
            "unchanged": True,
        },
        "no_over_unity": True,
        "no_invented_ev": True,
    }

    json_path = W / "STEP4-APPLY-FLOW-DOORS-.json"
    md_path = W / "STEP4-APPLY-FLOW-DOORS-.md"
    json_path.write_text(json.dumps(out, indent=2) + "\n")
    json_path.chmod(0o600)

    md = f"""# Apply the  flow idea to the energy-door card and other doors — 

Written: {out['written']}. PRIVATE. For project only. NOT A FILING.

 (, America/Los_Angeles), verbatim: ""

This run applies the regulated-flow / gating idea to (1) the sealed energy-door card ( / , 1.875 vs 2.8) as the on-record answer, and (2) the other flow-limited doors it could genuinely help.

** typo-accurate verbatim was not present in WORDS-MASTER.txt and was not invented.**  is flagged as a suspected miss until the exact words are backfilled. The mechanism evaluated is the structured description relayed with : nozzles on either side; always-regulated / metered flow; a vat / rocket-chamber with screw, drill, tread, or track edge-spin plus gravity feed; multi-speed lanes; timed / size-sorted trap-door gating. Syldrun is the always-regulated control layer.

Public standing alone, and not the: metering nozzles and flow regulators, gravity chutes and screw / auger conveyors, multi-lane / multi-speed lanes, timed or size-sorted trap-door gates, and vat or rocket chambers as vessels. The novel combo is the integrated application of those parts across the flow / path / store / energy family, under Syldrun. Formal inventorship wording should be locked to typo-accurate  words once they are backfilled.

Honesty standing: nozzles, gravity-spin, and gating do not create energy. They only regulate, sort, and utilize a stream that already exists, minus losses. No over-unity. No invented ev. Headlines do not move without a real measured close.

## Per-door verdicts

### 1. Energy door — 1.875 vs 2.8 (the sealed card)

**Only shapes / regulates. Does not close. Not a measured narrow.**

The gap is {ENERGY_GAP:.3f} of energy availability. A regulator cannot manufacture that. Gravity feed and edge-spin only return potential or already-supplied energy, minus losses, in the same conservation family as #151. A chamber is a vessel and a flow machine, not free energy.

The only honest route to a *narrow* is if always-regulated flow cuts avoidable spill or off-design loss on already-logged recapture / converter / hydro paths (#150, #151, #119), with conversion still below 100%. No spill fraction or converter curve was given, so that delta stays needs_sim and is not invented. The adopted energy-door headline stays **1.875**. The sealed card now has this on-record answer and stays open. No further lever is suggested.

### 2. Path cap / leftover — 1.167 (#148 / HTHROTL1)

**Only shapes / regulates. Does not lift the path cap. Not a measured narrow.**

Multi-speed lanes, size-sorted trap-door gating, and metered nozzles are aimed at the right problem (the path is the limiter) and sit in the same family as #148's split-rejoin throttle-check. They can raise utilization of an existing path width. They cannot invent a new ev past the cap. The adopted 1.167 is already path-capped; unused slack is needs_sim and was not demonstrated here. Headline stays **1.167**.

### 3. Store-feed door — 1.198 (generous 1.258) (#147 / #149)

**Only shapes / regulates. Does not widen the door.**

#149 is what would lift door width (more or bigger doors, faster outside distribution). Gating and metering can sort and pace flow through the existing doors. Any fill-efficiency gain is needs_sim. Adopted 1.198 / 1.258 stay put. CARD1 mid 4.888 vs 5.000 and best 18.476 vs 21.238 are unchanged.

### 4. Plumbing and gravity flow — #146 / #151

**Applicable flow control. No new energy. No headline movement.**

This is a natural metering and routing layer for the flood / empty / seal network and the gravity / aqueduct / water-wheel loops, with Syldrun as the always-regulated control. Conservation still holds: no free energy.

### 5. Recapture / converters — #150 (and #119 / #151)

**Possible better matching, still needs_sim. Does not close the energy door.**

A steadier metered stream can keep a recapture device closer to a better operating point. That is a recognized public effect, still <100%, not new energy. No number is invented. Energy door stays 1.875.

## Headlines and cards

All adopted headlines are unchanged: leftover 1.167, store-feed 1.198 (generous 1.258), energy door 1.875 vs 2.8, CARD1 mid 4.888 / best 18.476. CARD1, CARD2, SYL-S1, and SYL-S2 stay open. Nothing filed. Inventorship 100% the project, pending typo-accurate  backfill for formal wording.
"""
    md_path.write_text(md)
    md_path.chmod(0o600)
    print("wrote", json_path)
    print("wrote", md_path)
    print("ENERGY GAP", ENERGY_GAP)
    print("VERDICTS energy=only_shape path=only_shape store=only_shape")


if __name__ == "__main__":
    main

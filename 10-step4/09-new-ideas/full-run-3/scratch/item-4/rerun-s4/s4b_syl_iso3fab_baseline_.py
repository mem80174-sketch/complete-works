#!/usr/bin/env python3
"""Syldrun isolated-space three-factory enclosure baseline tests (-).

Stand-in of the specified flow only. No invented catch, capacity, or ev() numbers.
'Teleport' means in-system data moves through temporary one-way shadow links.
No physics claim. No over-unity. 100% isolation is a design goal, not a claim.
100% the project. review is not a co-inventor. Nothing filed.
"""
from __future__ import annotations

import json
import re
from datetime import datetime, timezone, timedelta
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE / "ck" / "syl_iso3fab_baseline_.json"
PT = timezone(timedelta(hours=-8))


def enclose(entity, in_own_endless_core, with_camo=False):
    if not in_own_endless_core:
        return {"isolated": False, "result": "NOT_ENCLOSED", "ok": False,
                "residuals": ["the specified enclosure is missing"]}
    residuals = []
    if with_camo:
        residuals.append("camouflage is a hiding layer already on the record; it is not a 100% hide")
    return {"isolated": True, "camo": with_camo, "result": "ENCLOSED_IN_OWN_ENDLESS_CORE", "ok": True,
            "residuals": residuals}


def factory1(stock, empty_slots, action):
    residuals = []
    if action == "refill":
        if empty_slots < 0:
            return {"result": "BAD_STATE", "ok": False, "residuals": ["invalid stock state"]}
        # refill keeps stock filled; sitting bots stay inactive
        return {"result": "STOCK_REFILLED_INACTIVE", "activated": 0, "sitting_inactive": True, "ok": True,
                "residuals": ["inactive stock is not a close of first-act or catch leftovers"]}
    if action == "sit":
        return {"result": "BOTS_SIT_INACTIVE", "activated": 0, "sitting_inactive": True, "ok": True,
                "residuals": []}
    if action == "push_out_door":
        if stock <= 0:
            residuals.append("an empty stock cannot push a bot out until it is refilled")
            return {"result": "NO_BOT_TO_PUSH", "activated": 0, "ok": True, "residuals": residuals}
        return {"result": "PUSHED_OUT_AND_ACTIVATED", "activated": 1, "sitting_inactive": stock-1, "ok": True,
                "residuals": ["activation at the door is specified; what the bot then does is not a catch-rate close"]}
    if action == "activate_while_sitting":
        return {"result": "REJECTED_SITTING_BOTS_STAY_INACTIVE", "activated": 0, "ok": True,
                "residuals": ["sitting stock must stay inactive until pushed out the door"]}
    raise ValueError(action)


def factory2(returns_enter, disposition):
    if not returns_enter:
        return {"result": "NO_RETURN", "ok": True, "residuals": []}
    if disposition in ("wiped", "quarantined", "wiped_and_quarantined"):
        return {"result": "RETURN_WIPED_AND_OR_QUARANTINED", "released_unprocessed": False, "ok": True,
                "residuals": ["wipe or quarantine is specified; it is not a claimed 100% clean"]}
    if disposition == "released_unprocessed":
        return {"result": "LEAK_UNPROCESSED_RETURN", "released_unprocessed": True, "ok": False,
                "residuals": ["a return must be wiped and or quarantined before release"]}
    raise ValueError(disposition)


def factory3(shadow_three_brains, shadow_observer, copies_for_bot, bot_activated):
    if not (shadow_three_brains and shadow_observer):
        return {"result": "SHADOW_FACTORY_INCOMPLETE", "ok": False,
                "residuals": ["the specified shadow three brains and shadow observer are missing"]}
    if bot_activated and not copies_for_bot:
        return {"result": "ACTIVATED_WITHOUT_STOCKED_COPIES", "ok": True,
                "residuals": ["if copies were not stocked, better function at activation is not available; this is an honest residual, not an invented close"]}
    if copies_for_bot:
        return {"result": "SHADOW_COPIES_STOCKED_FOR_BOT", "ok": True,
                "residuals": ["stocked shadow copies are a support function; they do not invent a SYL catch close"]}
    return {"result": "SHADOW_FACTORY_READY_NO_COPIES_YET", "ok": True, "residuals": []}


def move(link_present, vanish_as_travel, one_way_if_need, reverse_after_vanish):
    if not link_present:
        return {"result": "NO_LINK_NO_MOVE", "ok": True, "residuals": ["no outside entry except by a specified link or door"]}
    if vanish_as_travel:
        if reverse_after_vanish:
            return {"result": "REVERSE_BLOCKED_LINK_VANISHED", "entered_from_outside": False, "ok": True,
                    "residuals": ["if a link failed to vanish, one-way would not be assured; that residual stays needs_sim"]}
        return {"result": "MOVED_IN_SYSTEM_LINK_VANISHED", "entered_from_outside": False, "ok": True,
                "residuals": ["in-system data move only; not a physics teleport; 100% 'nothing can get in' is a design goal, not a claim"]}
    return {"result": "LINK_DID_NOT_VANISH", "ok": True,
            "residuals": ["a remaining link is an honest residual against one-way isolation"]}


def stop(kind, actor, authorized):
    if kind == "internal" and actor == "syldrun" and authorized:
        return {"result": "INTERNAL_STOP_EXECUTED_BY_SYLDRUN", "ok": True,
                "residuals": ["internal stop is simulated only; 100% is a design goal, not a claim"]}
    if kind == "human" and actor == "human" and authorized:
        return {"result": "HUMAN_STOP_EXECUTED", "ok": True,
                "residuals": ["human-side redundancy is simulated only; a real-world path remains future work"]}
    if not authorized:
        return {"result": "STOP_REJECTED_NOT_AUTHORIZED", "ok": True, "residuals": []}
    return {"result": "STOP_REJECTED", "ok": True, "residuals": []}


def main():
    now = datetime.now(PT).strftime("%A, %b %-d, %Y, %-I:%M %p PT") + " | America/Los_Angeles"
    cases = []

    def add(name, got, expect):
        ok = got.get("ok") and got.get("result") == expect
        cases.append({"name": name, **got, "ok": ok, "expect": expect})

    add("Syldrun enclosed in its own endless core with camo",
        enclose("syldrun", True, True), "ENCLOSED_IN_OWN_ENDLESS_CORE")
    add("Syldrun core enclosed in its own endless core with camo",
        enclose("core", True, True), "ENCLOSED_IN_OWN_ENDLESS_CORE")
    add("upload place self-contained in its own endless core ()",
        enclose("upload_place", True, False), "ENCLOSED_IN_OWN_ENDLESS_CORE")
    add("download place self-contained in its own endless core ()",
        enclose("download_place", True, False), "ENCLOSED_IN_OWN_ENDLESS_CORE")
    add("factory 1: sitting stock stays inactive",
        factory1(5, 0, "sit"), "BOTS_SIT_INACTIVE")
    add("factory 1: empty places are refilled; new stock stays inactive",
        factory1(4, 1, "refill"), "STOCK_REFILLED_INACTIVE")
    add("factory 1: a sitting bot is not activated in place",
        factory1(5, 0, "activate_while_sitting"), "REJECTED_SITTING_BOTS_STAY_INACTIVE")
    add("factory 1: pushed out the door, then activated",
        factory1(5, 0, "push_out_door"), "PUSHED_OUT_AND_ACTIVATED")
    add("factory 2: a return is wiped and or quarantined, not released unprocessed",
        factory2(True, "wiped_and_quarantined"), "RETURN_WIPED_AND_OR_QUARANTINED")
    add("factory 3: shadow three brains and shadow observer stock copies for a bot",
        factory3(True, True, True, False), "SHADOW_COPIES_STOCKED_FOR_BOT")
    add("factory 3: copies are available when that bot is activated",
        factory3(True, True, True, True), "SHADOW_COPIES_STOCKED_FOR_BOT")
    add("in-system move through a temp shadow link that vanishes as you travel",
        move(True, True, True, False), "MOVED_IN_SYSTEM_LINK_VANISHED")
    add("after the link vanishes, a reverse entry cannot use it",
        move(True, True, True, True), "REVERSE_BLOCKED_LINK_VANISHED")
    add("no link: no outside entry",
        move(False, False, False, False), "NO_LINK_NO_MOVE")
    add("internal stop executed by Syldrun",
        stop("internal", "syldrun", True), "INTERNAL_STOP_EXECUTED_BY_SYLDRUN")
    add("separate human-side stop executed",
        stop("human", "human", True), "HUMAN_STOP_EXECUTED")
    add("an unauthorized actor cannot fire the human-side stop",
        stop("human", "human", False), "STOP_REJECTED_NOT_AUTHORIZED")

    all_ok = all(c["ok"] for c in cases)
    doc = {
        "as_of": now,
        "what": "Syldrun isolated-space three-factory enclosure baseline (-). Data for later. No invented numbers. No physics teleport. No over-unity.",
        "scheme_source": " and , pulling , , , , #1039 (18 Nov 2026, ), , , , , , , , , -.",
        "inventorship": "100% the project. review is not a co-inventor.",
        "honesty": "100% isolation or a guaranteed stop is a design goal, not a claim. Official SYL catch numbers are unchanged. The box-4 accepted ceiling is unchanged. In-system moves only. Nothing filed.",
        "_clarification": " typo-accurately 'alef contains' was clarified at  typo-accurately as self-contains: the upload and download places. That point is answered and was not treated as an open card.",
        "all_specified_cases_ok": all_ok,
        "cases": cases,
        "open_unspecified_not_simulated": [],
        "no_invented_numbers": True,
    }
    text = json.dumps(doc, indent=2) + "\n"
    if re.search(r"(?<!\d)0{3,4}\d(?!\d)", text):
        raise SystemExit("refusing to write owner-code values")
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(text, encoding="utf-8")
    OUT.chmod(0o600)
    print(json.dumps({"ok": all_ok, "n": len(cases), "out": str(OUT)}, indent=2))
    for c in cases:
        print(("PASS" if c["ok"] else "FAIL"), c["name"], "->", c["result"])
    raise SystemExit(0 if all_ok else 1)


if __name__ == "__main__":
    main()

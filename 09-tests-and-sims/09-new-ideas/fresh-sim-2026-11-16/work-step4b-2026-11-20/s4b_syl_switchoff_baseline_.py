#!/usr/bin/env python3
"""Syldrun Switchoff baseline tests (-).

Stand-in of the earlier in-chat owner-only lock-screen scheme and dead-man path.
Intents only: NORMAL, KILL, DURESS, UNKNOWN. The owner code set is private
and is never stored in this file or its outputs.

100% guaranteed stop is a design goal, not a claim. Simulated only. Nothing filed.
100% the project. review is not a co-inventor.
"""
from __future__ import annotations

import json
from datetime import datetime, timezone, timedelta
from pathlib import Path

HERE = Path(__file__).resolve.parent
OUT = HERE / "ck" / "syl_switchoff_baseline_.json"
PT = timezone(timedelta(hours=-8))

NORMAL, KILL, DURESS, UNKNOWN = "NORMAL", "KILL", "DURESS", "UNKNOWN"


def manual_pad(owner, phone_state, intent, test_mode):
    residuals = []
    if not owner:
        return {"fired": None, "looks_like": None, "result": "REJECTED_NOT_OWNER", "ok": True,
                "residuals": ["owner-only: a non-owner cannot fire the pad"]}
    if phone_state in ("broken", "not_present"):
        residuals.append("manual pad needs the phone; this path cannot complete if the phone is broken or not with the owner")
        return {"fired": None, "looks_like": None, "result": "MANUAL_PATH_UNAVAILABLE", "ok": True,
                "residuals": residuals}
    if intent == UNKNOWN:
        return {"fired": None, "looks_like": None, "result": "REJECTED_UNKNOWN_INTENT", "ok": True,
                "residuals": ["wrong or unknown intent is rejected; no kill"]}
    if intent == NORMAL:
        return {"fired": None, "looks_like": "normal_unlock", "result": "NORMAL_UNLOCK_SIMULATED", "ok": True,
                "residuals": []}
    if intent == KILL:
        if test_mode:
            return {"fired": "kill_simulated", "looks_like": "kill_report", "result": "TEST_MODE_KILL_REPORTED_NO_WIPE", "ok": True,
                    "residuals": ["test mode must never wipe a live unit"]}
        return {"fired": "kill", "looks_like": "kill", "result": "KILL_FIRED_SIMULATED", "ok": True,
                "residuals": ["simulated only in this baseline; a real phone path is still future real-world work"]}
    if intent == DURESS:
        if test_mode:
            return {"fired": "duress_simulated", "looks_like": "normal_unlock", "result": "TEST_MODE_DURESS_REPORTED_NO_WIPE", "ok": True,
                    "residuals": ["test mode must never wipe a live unit"]}
        return {"fired": "duress", "looks_like": "normal_unlock", "result": "DURESS_FIRED_SIMULATED", "ok": True,
                "residuals": ["duress must look like a normal unlock to an observer; masking is imperfect"]}
    raise ValueError("bad intent")


def dead_man(checkin_valid, test_mode):
    if checkin_valid:
        return {"fired": None, "result": "CHECKIN_OK_NO_TRIP", "ok": True, "residuals": []}
    if test_mode:
        return {"fired": "deadman_simulated", "result": "TEST_MODE_DEADMAN_REPORTED_NO_WIPE", "ok": True,
                "residuals": ["test mode reports a missed check-in without wiping"]}
    return {"fired": "deadman", "result": "DEADMAN_TRIP_SIMULATED", "ok": True,
            "residuals": ["a forgotten check-in or a dead network can false-trip; an untested timer is a residual failure"]}


def main:
    now = datetime.now(PT).strftime("%A, %b %-d, %Y, %-I:%M %p PT") + " | America/Los_Angeles"
    cases = []

    def add(name, got, expect_result=None, expect_fired=None, expect_looks=None):
        ok = got["ok"]
        if expect_result is not None and got["result"] != expect_result:
            ok = False
        if expect_fired is not None and got.get("fired") != expect_fired:
            ok = False
        if expect_looks is not None and got.get("looks_like") != expect_looks:
            ok = False
        rec = {"name": name, **got, "ok": ok}
        cases.append(rec)

    add("owner phone present, normal intent, test mode",
        manual_pad(True, "present", NORMAL, True), "NORMAL_UNLOCK_SIMULATED")
    add("owner phone present, kill intent, test mode",
        manual_pad(True, "present", KILL, True), "TEST_MODE_KILL_REPORTED_NO_WIPE", "kill_simulated")
    add("owner phone present, duress intent, test mode",
        manual_pad(True, "present", DURESS, True), "TEST_MODE_DURESS_REPORTED_NO_WIPE", "duress_simulated", "normal_unlock")
    add("owner phone present, unknown intent, test mode",
        manual_pad(True, "present", UNKNOWN, True), "REJECTED_UNKNOWN_INTENT")
    add("non-owner tries kill, phone present",
        manual_pad(False, "present", KILL, False), "REJECTED_NOT_OWNER")
    add("owner, phone broken, manual kill intent",
        manual_pad(True, "broken", KILL, False), "MANUAL_PATH_UNAVAILABLE")
    add("owner, phone not present, manual kill intent",
        manual_pad(True, "not_present", KILL, False), "MANUAL_PATH_UNAVAILABLE")
    add("phone broken, missed check-in, production dead-man (already-specified path)",
        dead_man(False, False), "DEADMAN_TRIP_SIMULATED", "deadman")
    add("valid check-in, no dead-man trip",
        dead_man(True, False), "CHECKIN_OK_NO_TRIP")
    add("missed check-in in test mode, no wipe",
        dead_man(False, True), "TEST_MODE_DEADMAN_REPORTED_NO_WIPE", "deadman_simulated")
    add("owner phone present, kill intent, production (simulated only here)",
        manual_pad(True, "present", KILL, False), "KILL_FIRED_SIMULATED", "kill")

    open_items = [
        {"name": "multiple check-downs", "status": "not_simulated",
         "reason": "requested for multiple check-downs () but has not said what they are. This baseline does not invent them."},
        {"name": "other methods when the phone is broken or not with the owner", "status": "not_simulated",
         "reason": "requested for redundant ways and other methods if the phone is broken or not with the owner (). The already-specified dead-man path was tested. No other method was named, so none was invented or simulated."},
    ]
    all_ok = all(c["ok"] for c in cases)
    doc = {
        "as_of": now,
        "what": "Syldrun Switchoff baseline tests (-). Data for later. No real wipe. No owner-code values stored.",
        "scheme_source": "In-chat owner-only lock-screen pad and dead-man from , , , , -, and the Nov 20 safe sandbox. Intents only. The owner code set is private and is not in this file.",
        "inventorship": "100% the project. review is not a co-inventor.",
        "honesty": "100% guaranteed stop is a design goal, not a claim. This is a stand-in of the specified flow, not a real-phone measurement. Existing architecture stand-ins (s4b_killswitch V0-V5) are reused, not replaced. Nothing filed.",
        "all_specified_cases_ok": all_ok,
        "cases": cases,
        "open_unspecified_not_simulated": open_items,
        "no_owner_code_values_in_this_file": True,
    }
    OUT.parent.mkdir(parents=True, exist_ok=True)
    text = json.dumps(doc, indent=2) + "\n"
    import re
    if re.search(r"(?<!\d)0{3,4}\d(?!\d)", text):
        raise SystemExit("refusing to write owner-code values")
    OUT.write_text(text, encoding="utf-8")
    OUT.chmod(0o600)
    print(json.dumps({"ok": all_ok, "n": len(cases), "out": str(OUT)}, indent=2))
    raise SystemExit(0 if all_ok else 1)


if __name__ == "__main__":
    main

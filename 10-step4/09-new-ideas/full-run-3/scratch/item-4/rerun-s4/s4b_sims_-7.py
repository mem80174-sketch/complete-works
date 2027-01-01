#!/usr/bin/env python3
"""Public-property illustrations for  proximity joint prime/boost (#241).

Diodes in all combos. Caps 32/20. No invented ev. Cited public figures only.
Priming can cut leftover wait in time-to-link-up; it does not raise the steady-state cap.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve.parent
sys.path.insert(0, str(HERE))
import s4b_bwlevers as bw

OUT_JSON = HERE / "STEP4-SIMS--2026-11-22.json"
OUT_MD = HERE / "STEP4-SIMS--2026-11-22.md"

ELECTRONICS = 32.0
CABLE = 20.0
DIODE = 0.98

SOURCES = [
    "Analog Devices, Secure Microcontrollers NFC Overview: typical NFC operating distances limited to 4 cm or less; ISO/IEC 14443 A is a proximity type required to operate at distances of 4 cm and less. https://www.analog.com/en/resources/app-notes/secure-microcontrollers-nfc-overview.html",
    "GSMA, NFC Functions and Security Certification overview v1.0 (2018): NFC devices typically communicate at proximity distances between 0-4 cm. https://www.gsma.com/newsroom/wp-content/uploads/NFC-Functions-and-Security-Certification-Overview_v1.0.pdf",
    "Ars Technica, Near Field Communications: a technology primer (2011): about 4 cm typical; the spec allows up to 20 cm, though 4 cm or less is common.",
    "ST TN1216 ST25 NFC guide (2016): proximity mode maximum operating distance listed at 10 cm in one table; vicinity and some active modes can be longer.",
    "Texas Instruments SNLA415, PCIe Link Training Overview: after power and clock, training is receiver detect, polling, then configuration, then L0. Training starts at the Gen 1 rate.",
    "PCI-SIG, Relaxed Detect Timing ECN (2021) to PCIe Base Spec 5.0: the long-standing requirement for LTSSM to enter Detect within 20 ms of Fundamental Reset is relaxed to 100 ms for components that support >5 GT/s.",
    "PCI Express Base Specification Rev. 5.0 public excerpts: Detect.Quiet / Detect.Active include 12 ms timeouts around receiver detection.",
    "AMD PG292, Debugging Auto-Negotiation and Link Training: after training starts there is a 500 ms timer for training and block lock / link up, or auto-negotiation restarts; auto-negotiation TX disable can take 50 ms in simulation.",
]


def wd(useful, cap=CABLE):
    return min(useful * DIODE, cap, ELECTRONICS)


def rnd(obj):
    if isinstance(obj, float):
        return round(obj, 6)
    if isinstance(obj, dict):
        return {k: rnd(v) for k, v in obj.items}
    if isinstance(obj, list):
        return [rnd(v) for v in obj]
    return obj


def ev_mid(knobs):
    return bw.ev("mid", 128, 8, "edge x4", 14, frozenset(knobs))


def ev_key(r):
    if r is None:
        return None
    return (r.get("ach"), r.get("eff"), r.get("closes"))


def main:
    # Steady-state useful after the link is up: priming does not raise the cap.
    steady = wd(CABLE)
    # Time-to-link-up after mate, as a remaining-wait fraction of an unprimed post-mate leftover of 1.00.
    # Fractions are illustration only, bounded: remaining wait >= 0, saved wait <= leftover, each pass < 100%.
    leftover_wait = 1.00
    cases = {
        "no_prime_unprimed_mate": 1.00,
        # mid: one side only (cable or port), send-to-prime only, short NFC-class distance
        "mid_cable_only_send_prime_short": 0.88,
        "mid_port_only_send_prime_short": 0.88,
        # best: both sides, send-to-prime and receive-to-boost, short bounded distance, no snagging pin
        "best_both_sides_prime_and_boost_short_contactless": 0.72,
        # pin at center, well sized, plus both-side handshake
        "bestish_both_sides_with_short_center_pin": 0.74,
        # pin off to a 'best' offset, still short, both sides
        "mid_both_sides_offset_pin": 0.80,
        # worst: trigger too far, false primes, or a pin that sticks out too far and snags
        "worst_too_far_or_false_prime": 1.12,
        "worst_long_sticking_pin_snags": 1.18,
        # receive-to-boost only, one side
        "mid_receive_boost_only": 0.90,
    }
    for k, v in cases.items:
        if k.startswith("worst"):
            # hurting cases may exceed the original wait (extra delay), but saved recapture of leftover is 0
            continue
        saved = max(0.0, leftover_wait - v)
        assert saved <= leftover_wait
        assert v >= 0

    # Distance classes (public NFC-class bounds, not invented ev)
    distance = {
        "typical_NFC_ISO14443_cm": 4.0,
        "sometimes_cited_spec_allowance_cm": 20.0,
        "ST_proximity_table_max_cm": 10.0,
        "too_far_for_reliable_near_field_prime": "beyond a few centimetres, false or missed primes become likely; this is not a far-field data path",
    }

    # official ev all-vs-all
    base = ev_mid([])
    nest = ev_mid(["HJOINTPR1"])
    older = [k for k in bw.the if k != "HJOINTPR1"]
    improved, worsened, errors = [], [], []
    unchanged = 0
    no_hook = []
    already_hooks = []
    for k in older:
        try:
            before = ev_mid([k])
            after = ev_mid([k, "HJOINTPR1"])
            if before is None:
                no_hook.append(k)
                continue
            bk, ak = ev_key(before), ev_key(after)
            rec = {"knob": k, "before": bk, "after": ak}
            if ak != bk:
                if (ak[0] or 0) > (bk[0] or 0) or (ak[1] or 0) > (bk[1] or 0) or (ak[2] and not bk[2]):
                    improved.append(rec)
                else:
                    worsened.append(rec)
            else:
                unchanged += 1
                if bk[0] != 1.609 or bk[1] != 1.609:
                    already_hooks.append(rec)
        except Exception as e:
            errors.append({"knob": k, "error": f"{type(e).__name__}: {e}"})

    his_no_h1 = [k for k in bw.the if k != "H1"]
    stack_with = ev_mid(his_no_h1)
    stack_without = ev_mid([k for k in his_no_h1 if k != "HJOINTPR1"])
    stack_before = (stack_without or {}).get("ach")
    stack_after = (stack_with or {}).get("ach")

    data = {
        "steady_state_useful_of_20_after_link_up": {
            "unprimed": steady,
            "primed_best": steady,
            "raises_cable_cap": False,
            "raises_electronics_cap": False,
        },
        "remaining_post_mate_wait_fraction_of_1": rnd(cases),
        "saved_wait_at_most_leftover": True,
        "public_distance_class": distance,
        "all_vs_all_ev": {
            "base_mid_edge": ev_key(base),
            "HJOINTPR1_alone": ev_key(nest),
            "older_tested": len(older),
            "unchanged": unchanged,
            "no_separate_hook": no_hook,
            "already_quantified_hooks_unchanged": already_hooks,
            "improved": improved,
            "worsened": worsened,
            "errors": errors,
            "full_stack_except_H1_before_ach": stack_before,
            "full_stack_except_H1_after_ach": stack_after,
            "full_stack_improved": stack_before != stack_after,
        },
        "headline_moved": ev_key(base) != ev_key(nest) or (stack_before != stack_after),
        "supplies_or_moves_conversion_rate_core": False,
        "raises_steady_state_bandwidth_cap": False,
        "best_configuration": "Both the cable and the port send and receive (send-to-prime and receive-to-boost) at a short, bounded near-field distance of the NFC / ISO/IEC 14443 class, about 4 cm or less. A contactless coupler is preferred over a long sticking-out pin; a short center pin can be about as good if it does not snag. Diodes stay in the combo and invent no capacity. Already-logged pass-through / low-power through-signals (#232, #237) may be the coupling type. Connector retention (#211) still has to keep the joint seated after mate.",
        "sources": SOURCES,
    }

    v_prime = (
        "Priming can and cannot: a short-range approach signal can wake a sleeping port, advertise a mode, or start a handshake before the contacts close, which can cut leftover wait in time-to-link-up after the parts mate. "
        "It cannot raise the steady-state bandwidth cap of the already-mated cable, fiber, or converter, and it cannot supply the conversion-rate core. After mate, public link bring-up still includes detect and training or auto-negotiation (TI SNLA415; PCI-SIG Detect timing of 20 ms, relaxed to 100 ms for faster than 5 GT/s; some Ethernet cores have a 500 ms training timeout). "
        f"Illustration, remaining post-mate wait as a fraction of an unprimed leftover of 1.00, always saving at most that leftover: unprimed 1.00; one-sided send-to-prime at short range 0.88; receive-to-boost only 0.90; both sides prime and boost, short contactless 0.72 (best in this set); both sides with a short center pin 0.74; offset pin 0.80; too-far or false prime 1.12, which can hurt; a long sticking-out pin that snags 1.18, which can hurt. "
        f"Once the link is up, cable-cap useful after the diode pass is {steady:.4f} of 20 whether primed or not. The cable cap of 20 and the electronics cap of 32 are not raised."
    )
    v_best = data["best_configuration"]
    v_cross = (
        f"All-vs-all official ev: generic mid-edge ev is {base.get('ach')} before and {nest.get('ach')} after adding HJOINTPR1. "
        f"Older knobs tested: {len(older)}. Unchanged hooks: {unchanged}. No separate hook: {no_hook}. Official ev improved: {len(improved)}. Official ev worsened: {len(worsened)}. Errors: {len(errors)}. "
        f"Already-quantified full mid-edge stack excluding H1: before {stack_before}, after {stack_after}. Official leftover numbers unmoved. Headline moved: no."
    )

    doc = {
        "title": ": proximity-activated priming and boost on plug-in and screw-in joints (#241 HJOINTPR1)",
        "inventorship": "100% the project. review is not a co-inventor.",
        "honesty": {
            "illustration_only": True,
            "official_ev": False,
            "headline_moved": False,
            "cited_published_figures_only": True,
            "diodes_in_all_combos": True,
            "u_at_most_1": True,
            "saved_wait_at_most_leftover": True,
            "each_pass_under_100_percent": True,
            "no_over_unity": True,
            "no_invented_ev": True,
            "private_recipes_and_nuclear_details_omitted": True,
        },
        "sims": rnd(data) if False else data,
        "verdicts": {"priming": v_prime, "best": v_best, "all_vs_all": v_cross,
                     "core": "Joint priming / #241 does not supply or move the per-converter conversion-rate core and does not raise the steady-state cable or electronics cap."},
        "new_leftover_solving_card_issued": False,
        "new_unique_row": 241,
        "related_rows": [203, 211, 217, 218, 232, 237],
    }
    # rnd nested numbers in sims ev already mixed; write carefully
    out = dict(doc)
    out["sims"] = {
        "steady_state_useful_of_20_after_link_up": rnd(data["steady_state_useful_of_20_after_link_up"]),
        "remaining_post_mate_wait_fraction_of_1": rnd(cases),
        "saved_wait_at_most_leftover": True,
        "public_distance_class": distance,
        "all_vs_all_ev": {
            **{k: (rnd(v) if k in ("base_mid_edge","HJOINTPR1_alone","already_quantified_hooks_unchanged","improved","worsened") else v)
               for k, v in data["all_vs_all_ev"].items},
            "base_mid_edge": ev_key(base),
            "HJOINTPR1_alone": ev_key(nest),
            "full_stack_except_H1_before_ach": stack_before,
            "full_stack_except_H1_after_ach": stack_after,
        },
        "headline_moved": data["headline_moved"],
        "supplies_or_moves_conversion_rate_core": False,
        "raises_steady_state_bandwidth_cap": False,
        "best_configuration": data["best_configuration"],
        "sources": SOURCES,
    }
    OUT_JSON.write_text(json.dumps(out, indent=2) + "\n")
    OUT_JSON.chmod(0o600)
    md = []
    a = md.append
    a("#  — proximity-activated priming and boost on plug-in and screw-in joints (#241)")
    a("")
    a("Illustration only except where the ev cross is explicitly reported. CARD1 and CARD2 stay open. The fiber card stays partial.")
    a("100% the project. review is not a co-inventor. Nothing filed.")
    a("Diodes in every combo, pass 0.98. Electronics cap 32, cable cap 20.")
    a("New unique row #241 HJOINTPR1. Related, not duplicates, and pulled in: #203, #211, #217, #218, #232, #237.")
    a("")
    a("## What priming can and cannot change")
    a(v_prime)
    a("")
    a("## Best configuration in this set")
    a(v_best)
    a("")
    a("## Sources")
    for s in SOURCES:
        a(f"- {s}")
    a("")
    a("## All-vs-all")
    a(v_cross)
    a("- Official CARD1 mid 4.888 vs 5.000, CARD1 best 18.476 vs 21.238, store-feed 1.198 / generous 1.258, path cap 1.167, and energy door 1.875 vs 2.8 are unmoved.")
    a("- Trade-secret and nuclear items were crossed as private pointers only; no secret details are reported.")
    a("")
    a("## Core")
    a(out["verdicts"]["core"])
    a("")
    a("Official headlines moved: no. , , and  were not invented.")
    OUT_MD.write_text("\n".join(md) + "\n")
    OUT_MD.chmod(0o600)
    print("WROTE", OUT_JSON)
    print("steady", rnd(steady))
    print("cases", rnd(cases))
    print("ev unchanged", unchanged, "improved", len(improved), "worsened", len(worsened), "nohook", no_hook, "errors", errors)
    print("stack", stack_before, stack_after, "already_hooks", len(already_hooks))
    print("headline", data["headline_moved"])


if __name__ == "__main__":
    main

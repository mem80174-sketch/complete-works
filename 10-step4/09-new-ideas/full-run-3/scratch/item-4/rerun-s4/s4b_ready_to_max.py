#!/usr/bin/env python3
"""Step-4 ready-to-max harness.

Default: --status (prints READY-TO-MAX; does not run the max).
--check: confirm all the knobs (through HKEYLNK1) are registered; public extras marked PUBLIC; remaining needs_sim knobs add no invented numbers; physics-quantified knobs are flagged and may change a metric only via s4b_his_physics.py hooks.
--run: reserved. Refuses unless project has given the go and both
       --i-confirm-go and env DESIGN_STEP4_MAX_GO=1 are set.

This staging does not invent results. Model only — not proof.
"""
from __future__ import annotations

import argparse
import importlib.util
import json
import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve.parent
KNOBS = HERE / "STEP4-READY-TO-MAX-KNOBS.json"
STATUS = HERE / "STEP4-READY-TO-MAX-2026-11-20.md"
BW = HERE / "s4b_bwlevers.py"


def load_bw:
    spec = importlib.util.spec_from_file_location("s4b_bwlevers", str(BW))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def cmd_status:
    kn = json.loads(KNOBS.read_text)
    print("STEP 4 STATUS: READY-TO-MAX (not yet maxed)")
    print(f"as_of: {kn.get('as_of')}")
    print(f"requested_by: {kn.get('requested_by')}")
    print("default_future_max_bandwidth_knobs:",
          " ".join(kn["default_future_max_bandwidth_knobs"]))
    print("All the knobs through HKEYLNK1 (and prior items through HINGEST1) are folded in. Standing recapture rule () and standing full-master ingest () apply. HSYLCTL1 remains standing. Standing ALL rule (/): every run is tested against all the stuff, including every inventions-master row, never a subset. Public combo extras PPCM1, PCASE1, PSYSCOOL1, PLMCOND1, PTEG1, PCAM1, PPXEL1, PPXSC1, PENTRY1, PSTAGE1, PWHSE1, PREUSE1, PVEND1, PMATRE1, PSTLMAT1, PIDLE1, POPTSTO1, and PBUBBLE1 are registered and marked PUBLIC; they are not the. Physics-quantified the (see QUANTIFIED_BY_PHYSICS) have first-order hooks in s4b_his_physics.py; remaining architecture/process/unmodelled knobs stay needs_sim with no invented numbers.")
    print("D1 answered with the approach (HD1A-M); public D1 levers not chosen. D7 answered (HD7). D2-D6 and D8-D10 still unapplied.")
    print(" hold later overridden by  GO;  HD1M folded in as a the knob (needs_sim, no numbers). Full max results are not claimed by --status.")
    print("Sealed S1-S5 excluded from the default future-max set.")
    print("No new results are claimed. The full max has not been run.")
    print(f"status_file: {STATUS}")
    print(f"knob_registry: {KNOBS}")
    print("To run the max later: only after project gives the go.")
    return 0


def cmd_check:
    import s4b_his_physics as hisphys
    bw = load_bw
    kn = json.loads(KNOBS.read_text)
    assert kn["status"] == "READY-TO-MAX" and kn["not_yet_maxed"] is True
    assert "HS1" in bw.LEV and "HS2" in bw.the
    for k in bw.the:
        assert k in bw.LEV and k in bw.the and k in bw.FUTURE_MAX_DEFAULT, k
    assert bw.FUTURE_MAX_DEFAULT == kn["default_future_max_bandwidth_knobs"]
    for k in getattr(bw, "PUBLIC_COMBO_EXTRA", []):
        assert k in bw.LEV and bw.LEV[k][1] == "PUBLIC" and k not in bw.the, k
        assert k in hisphys.still_needs_sim([k]), k

    assert "S1" in bw.FUTURE_MAX_EXCLUDE and "S2" in bw.FUTURE_MAX_EXCLUDE
    # new architecture knobs must be registered
    for k in ("HSTORE1", "HALSR1", "HIPRES1", "HCARDS1", "HOBS1", "HCONV1", "HFLUID1", "HSTRETCH1", "HPCONV1", "HPC1E", "HLANE1", "HGATE1", "HWAVE1", "HGCOOL1", "HLANE2", "HPCM1", "HSYSCOOL1", "HLMDUAL1", "HHARV1", "HSYLCTL1", "HROAD1", "HTUNNEL1", "HCAM1", "HPIXEL1", "HPXSC1", "HC2ANS1", "HSTAGE1", "HWHSE1", "HREUSE1", "SYLCUD1", "HRECAP1", "HINGEST1", "HVEND1", "HADAPT1", "HMATRE1", "HMATSTR1", "HMATALL1", "HIDLEON1", "HPIXST1", "HPERMB1", "HMLIST1", "HREBLD1", "HTASKC1", "HDEVSP1", "HBEHAV1", "HDREAM1", "HKSTAMP1", "HREGARC1", "HDRINB1", "HSHRID1", "HHYP1", "HVCORE1", "HHYBCORE1", "HREVTM1", "HKEYLNK1"):
        assert k in bw.LEV and k in bw.the and k in bw.FUTURE_MAX_DEFAULT, k

    base = bw.ev("mid", 128, 8, "edge x4", 14, frozenset)
    assert base and base.get("closes")

    # remaining needs_sim: registered, no invented ach/eff on this context
    remain = tuple(hisphys.still_needs_sim(bw.the))
    for k in remain:
        r = bw.ev("mid", 128, 8, "edge x4", 14, frozenset({k}))
        assert r["needs_sim"] is True, k
        assert r["unquantified"] == [k], (k, r["unquantified"])
        assert r["ach"] == base["ach"], f"{k} must not invent a numeric ach"
        assert r["eff"] == base["eff"], f"{k} must not invent a numeric eff"

    # physics-quantified: needs_sim False (a first-order hook exists; effect may be zero on this geom)
    qphys = tuple(hisphys.QUANTIFIED_BY_PHYSICS)
    for k in qphys:
        r = bw.ev("mid", 128, 8, "edge x4", 14, frozenset({k}))
        assert r["needs_sim"] is False, k
        assert r["unquantified"] == [], (k, r["unquantified"])
        assert k in bw.the and k in bw.LEV

    # store family: shared energy-balance; mid edge is link-power limited so sustained ach stays, burst may raise eff
    for k in ("HSTORE1", "HPWR1", "HD1F", "HD1G"):
        r = bw.ev("mid", 128, 8, "edge x4", 14, frozenset({k}))
        assert r["ach"] == base["ach"], f"{k} must not raise sustained ach on a heat/link-power-limited mid edge (not a new energy source)"
        assert r["eff"] >= base["eff"] - 1e-12, k

    # architecture/process Syldrun knobs stay inert on bandwidth
    for k in ("HALSR1", "HIPRES1", "HCARDS1", "HOBS1", "HCONV1", "HFLUID1", "HSTRETCH1", "HPCONV1", "HPC1E", "HLANE1", "HGATE1", "HWAVE1", "HGCOOL1", "HLANE2", "HPCM1", "HSYSCOOL1", "HLMDUAL1", "HHARV1", "HSYLCTL1", "HROAD1", "HTUNNEL1", "HCAM1", "HPIXEL1", "HPXSC1", "HC2ANS1", "HSTAGE1", "HWHSE1", "HREUSE1", "SYLCUD1", "HRECAP1", "HINGEST1", "HVEND1", "HADAPT1", "HMATRE1", "HMATSTR1", "HMATALL1", "HIDLEON1", "HPIXST1", "HPERMB1", "HMLIST1", "HREBLD1", "HTASKC1", "HDEVSP1", "HBEHAV1", "HDREAM1", "HKSTAMP1", "HREGARC1", "HDRINB1", "HSHRID1", "HHYP1", "HVCORE1", "HHYBCORE1", "HREVTM1", "HKEYLNK1"):
        r = bw.ev("mid", 128, 8, "edge x4", 14, frozenset({k}))
        assert r["ach"] == base["ach"] and r["eff"] == base["eff"], k
        assert r["needs_sim"] is True

    # sealed S1 must not apply when HS1 is also present
    mixed = bw.ev("mid", 128, 8, "edge x4", 14, frozenset({"S1", "HS1"}))
    sealed = bw.ev("mid", 128, 8, "edge x4", 14, frozenset({"S1"}))
    assert mixed["ach"] == base["ach"]
    assert sealed["ach"] != base["ach"] or sealed["feed"] != base["feed"] or sealed["E"] != base["E"]

    # knobs JSON includes the new ids
    ids = [e["id"] for e in kn["bandwidth_knobs"]]
    for k in bw.the:
        assert k in ids, f"missing {k} in knobs JSON"


    # : fail if any master item is unmapped
    from s4b_master_ingest import check_master_ingest
    ingest = check_master_ingest
    if not ingest.get("ok"):
        raise SystemExit("CHECK FAIL: master ingest unmapped items: " + str(ingest.get("unmapped") or ingest.get("errors")))
    print("MASTER INGEST CHECK OK:", ingest.get("summary"))

    from s4b_function_map import check_open_cards_functions
    fmap = check_open_cards_functions
    if not fmap.get("ok"):
        raise SystemExit("CHECK FAIL: function map unapplied: " + str(fmap.get("errors")))
    print("FUNCTION MAP CHECK OK:", fmap.get("summary"))

    print("CHECK OK: all the knobs through HKEYLNK1 registered; public combo extras including PLMCOND1, PTEG1, PCAM1, PPXEL1, PPXSC1, PENTRY1, PSTAGE1, PWHSE1, PREUSE1, and PVEND1 marked PUBLIC; remaining needs_sim knobs add no invented numbers; physics-quantified knobs use s4b_his_physics.py hooks (store family does not raise sustained ach on a heat/link-power-limited mid edge; Syldrun architecture/process knobs (and HSYLCTL1 as a needs_sim control layer that cannot exceed physical feed or path limits; HROAD1 as a needs_sim Card 1 path/road system, HTUNNEL1 as a needs_sim coolant-tunnel surround, HCAM1 as a needs_sim cameras idea-direction (public mechanisms in PCAM1), HPIXEL1 as a needs_sim pixels-anywhere / color-plus-prism idea (public mechanisms in PPXEL1), HPXSC1 as a needs_sim change/spread/combine-pixels idea (public mechanisms in PPXSC1), HC2ANS1 as a needs_sim Card 2 answer (public multi-face entry in PENTRY1), HSTAGE1 as a needs_sim staged entry-to-exit filter/break-down idea (public staging in PSTAGE1), HWHSE1 as a needs_sim warehouse/garage/tower/vehicle store-organization idea (public mechanisms in PWHSE1), HREUSE1 as a needs_sim bounce-back / divert / store-for-reuse idea for unneeded bits (public mechanisms in PREUSE1), SYLCUD1 as a needs_sim Syldrun-as-better-CUDA purpose record (wired at  ingest; was previously unmapped in LEV), HRECAP1 as a needs_sim standing recapture / never-drop-small-returns rule, HINGEST1 as a standing full-master ingest process (not an ev hook), and HVEND1 as a needs_sim vending / pay-per-need energy idea (public metering in PVEND1; Syldrun may manage tokens; controller overhead is a cost) that do not invent a hit rate or an e_st cut or a store-feed close past the unique-worst energy cap of 1.875, HADAPT1 as a needs_sim the adaptive on/off of that metering (on only when it pays; does not cut energy of already-needed bits), HMATRE1 as a needs_sim materials redesign (public graded/tunable practice in PMATRE1), HMATSTR1 as a needs_sim stretch/expand/breathe/tighten materials idea (public stretch practice in PSTLMAT1; not HSTRETCH1), and HMATALL1 as a standing apply-all direct+conceptual rule, and HIDLEON1 as a needs_sim idle-on backfill alternative to clock-gating off (public clock/power gating and idle-fill in PIDLE1; idle-on power is leakage plus clock-tree heat, not stored energy; a gain exists only if useful backfill would otherwise cost more elsewhere; heat, wake latency, and controller overhead count), and HPIXST1 as a needs_sim Card 2 optical/pixel/color store redesign with optional pinhole structures (public optical-store practice in POPTSTO1; light does not sit still; A alone is not a complete store without a hold; B is not automatically required), and HPERMB1 as a needs_sim permanent marked double-wall bubble / mini endless core (public sandbox/airlock/inspect-then-commit practice in PBUBBLE1; a policy-allowed ordinary-looking hand-off can still carry a first irreversible outside effect; does not invent an S1/S2 close), and HMLIST1 as a needs_sim per-use-type marked list and partner-code match in the sealed interspace, with unmatched leftovers held in an endless core and kill switches linked to bubble layers (public allowlist/expected-type/pairing-token practice in PALLOW1; a fully listed expected type with a valid partner code, including a stolen or legit-looking account doing an allowed action with harmful intent or content, still passes; does not invent an S1/S2 close), and HREBLD1 as a needs_sim decompose-to-smallest-units and rebuild-only-exact-legit-templates idea in the sealed interspace (public CDR practice in PCDR1; payload-type hidden or malformed extras can be stripped; a harmful action whose legit-template form IS the harm still survives reconstruction; payload vs intent fraction is needs_sim; does not invent an S1/S2 close), and HTASKC1 as a needs_sim rebuild-to-code-specific-to-the-correct-task idea in the sealed interspace (public capability-token / least-privilege / intent-binding practice in PINTBND1; a bad-target action can be dropped if the task spec comes from a trusted independent source; if the attacker controls a valid account authorized to define or request the task, the task-specific code is built from their request and the harm still fits; that fraction is needs_sim; does not invent an S1/S2 close), and HDEVSP1 as a needs_sim per-device/app correct-behavior spec required before use (public per-device policy catalogs in PDEVSP1; off-catalog acts can be dropped; a cataloged allowed action that is itself the harm still fits), and HBEHAV1 as a needs_sim learning-brain behavioral fingerprint and most-stringent step-up (public behavioral biometrics and step-up auth in PBEHAV1; can catch stolen-creds and bots on a mismatch, rate needs_sim; a genuine owner or insider matches their own fingerprint; most-stringent false rejects are needs_sim and may exceed the ~3-4% K9 floor), and HDREAM1 as a needs_sim dream-world false-placement replica with  teleport-back-to-entry and  real-chain replay so the host continues running (public honeypot / deception / sandbox practice in PHONEY1; 'nothing happens' is not by itself a harm detector; if the residual looked ordinary in the replica, the real-chain replay is the first irreversible outside effect; replay fidelity, replica-vs-real divergence, and added latency are needs_sim; replica-aware attackers may stay benign until real commit; a second entry pass still passes if the residual looks ordinary; does not invent an S1/S2 close), and HKSTAMP1 as a needs_sim permanent kill-switch stamp with  marked-code friend/foe assessment (public canary / remote-wipe / DRM / beaconing practice in PCANARY1; this is post-theft containment, not first-act prevention of an authorized-requester insider; friend/foe and stamp survival are needs_sim; operable path is contained in-bubble disable plus alarm, no remote destructive payload specified; does not invent an S1/S2 close), and HREGARC1 as a needs_sim stamp-and-archive plus prior-registration and public-client-info check (public KYC / transaction-monitoring practice in PKYC1; the wrong-destination / unregistered / wrong-name slice is closed if registration and archives are complete and required before use; a harmful action to a valid registered destination that looks legitimate is not caught by this check; completeness and false holds are needs_sim), and HDRINB1 as a needs_sim dream-world-inside-sealed-bubbles full loop to the harmful trigger before any real pass (public honeypot / sandbox detonation already in PHONEY1; first-act harm is prevented only if the replica run is recognized as harmful and is not replayed to the real chain; a valid-registered-destination action that looks legitimate in the dream can still be sent on; replica fidelity, replica-aware attackers, actions with no safe replica, and full-loop latency are needs_sim; does not invent an S1/S2 close) that do not invent a hit rate or an e_st cut or a store-feed close past the unique-worst energy cap of 1.875) and the – converter/coolant/stretch/prism-converter/everywhere-coating knobs are not invented bandwidth numbers); sealed S1/S2 excluded from default; historical sealed path still replayable when HS1/HS2 are absent.")
    return 0


def cmd_run(confirm: bool):
    if not confirm or os.environ.get("DESIGN_STEP4_MAX_GO") != "1":
        print(
            "REFUSED: the full max is not authorized in this staging. "
            "Status is READY-TO-MAX, not yet maxed. "
            ": Just don't run step4. "
            "After project gives a later go, re-run with --run --i-confirm-go "
            "and DESIGN_STEP4_MAX_GO=1. No results were produced.",
            file=sys.stderr,
        )
        return 2
    print(
        "GO flag present, but this build of the harness is the staging "
        "stub only. A future update should execute the procedure in "
        "STEP4-READY-TO-MAX-2026-11-20.md. No results were produced.",
        file=sys.stderr,
    )
    return 3


def main(argv=None):
    ap = argparse.ArgumentParser(description="Step-4 ready-to-max harness")
    ap.add_argument("--status", action="store_true", help="print status (default)")
    ap.add_argument("--check", action="store_true", help="validate knob wiring")
    ap.add_argument("--run", action="store_true", help="reserved; refuses until go")
    ap.add_argument("--i-confirm-go", action="store_true", dest="confirm",
                    help="required with --run after project gives the go")
    args = ap.parse_args(argv)
    if args.run:
        return cmd_run(args.confirm)
    if args.check:
        return cmd_check
    return cmd_status


if __name__ == "__main__":
    sys.exit(main)

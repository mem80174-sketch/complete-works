#!/usr/bin/env python3
""" standing rule: before any max card is issued, run a fresh soft check
against the updated step-4 master. Drop or adjust any card that is already
solved or partly answered. The card generator must fail if no soft check from
after the latest master update exists.
"""
from __future__ import annotations

import hashlib
import json
import sys
from datetime import datetime, timezone, timedelta
from pathlib import Path

HERE = Path(__file__).resolve.parent
LEGAL = Path("/workspace/legal")
WORDS = LEGAL / "WORDS-MASTER.txt"
INV = LEGAL / "INVENTIONS-MASTER.md"
RESULTS = HERE / "STEP4-NEW-ITEMS-RESULTS--.json"
APPLIED = HERE / "STEP4-FUNCTION-APPLIED.json"
KNOBS = HERE / "STEP4-READY-TO-MAX-KNOBS.json"
REGISTRY = HERE / "STEP4-MASTER-INGEST-REGISTRY.json"
LATEST = HERE / "STEP4-SOFTCHECK-LATEST.json"

PT = timezone(timedelta(hours=-8))

# Adopted leftovers. A card is "solved" only if the adopted result meets the pass bar.
# These are the honest current headlines, not invented closes.
LEFTOVERS = {
    "CARD2": {
        "pass_bar": 2.8,
        "result": 1.167,
        "doors": {"connection": 1.198, "generous_connection": 1.258, "energy": 1.875},
        "solved": False,
        "partly_answered": True,
        "note": "Path-capped result 1.167; energy door 1.875 vs 2.8.  / #148 HTHROTL1 is an on-record CARD2 throttle-check answer (needs_sim).  / #150 HDVPOW1 is an on-record energy-door answer (needs_sim; no over-unity). - / #151 HGRAVFL1 remains an on-record recovery answer (needs_sim; not over-unity; does not move 1.875 vs 2.8). : requested to answer the energy-door leftover the owner;  applies the regulated-flow / gating idea to that card as an on-record answer. Honest evaluation: it only shapes / regulates flow, does not create energy, and does not close 1.875 vs 2.8 (any recapture-matching narrow stays needs_sim). The card stays open; this answer is already on the record and is not re-asked; no further lever is suggested.  / #153 packing intensifies cooling and power demand but is not an energy-door close.  / #154 sphere-immersion housings add a cooling-path option and do not close the energy door (project still answers that leftover the owner).  drain-and-open servicing and the qualitative anti-throttle speed-up are folded into #154 and do not close the energy door. 's on-record energy-door answer (regulated nozzles / chamber / multi-speed lanes / trap-door gating) also does not close the energy door.  asked for a public-examples teaching card so the owner can see the process; that card is teaching only and is not a close.  (boiling water / liquids / metals or dirt-mud encased around things, plus steam-pressure expansion) is folded into #154 as the novel combo with public standalone equivalents named; it is heat movement plus waste-heat recovery, always <100%, no over-unity, and does not close 1.875 vs 2.8 (recovery quantity needs_sim). It is not treated as the best-possible leftover answer that would cancel the teaching card.  (encasing data strips on CPU/GPU/HBM fluid-hold housings, folded into #154) is a data / interconnect upgrade, not an energy-door lever, and does not move 1.875 vs 2.8, the 1.167 path cap, or the 1.198 / 1.258 store-feed door; bandwidth / latency stays needs_sim.  speed-up and cooling/power packing figures are not energy-door closes and do not move 1.875 vs 2.8. : outside power (lasers, plasma, batteries, nuclear, BA crystals, and more) is the right type of #1 supply lever but usable leftover-path watts stay needs_sim and this is not a measured close; sewer-channel heat reuse / pykrete melt is waste-heat recovery always <100% and does not close 1.875 vs 2.8 (recovery fraction needs_sim); new #155 pinhole-laser interconnect and #156 frequency-combo no-recycle are efficiency / path levers, not supply, and do not move 1.875 vs 2.8 without a measured close.  /  redesign of #33 (internal clock + open-centre throttle-energy brain under Syldrun) is an efficiency / utilization / timing / space lever, always <100%, and does not close 1.875 vs 2.8 without a measured close; public bounds may be computed, the mesh eta / pJ/tick / space stay needs_sim or need real-world tests.  is a process request to run those sims/tests, not a leftover close.  extends already-the Syldrun brains 1–3, observers, and other logged roles across all hardware functions (folded into #107); perfectly is the goal, not a measured 100%; controller/observer energy is a cost; this does not close 1.875 vs 2.8 without a measured close. CARD2 stays open. CARD1 stays open. Headlines unchanged. / virtual/digital cores are utilization only, not new energy, and do not close 1.875 vs 2.8 or 1.167. / is a public teaching/reference card, not a leftover close.  idea A (pinhole/converter/prism chain) cannot manufacture missing door watts; idea B is type-correct added supply only as measured usable watts after losses. The leftover path cap remains OPEN at 1.167 — it is not solved — and store-feed 1.198/1.258 stays open.  added public chain/station/face-off sims; the pJ/bit, stage etas, and added usable watts stay needs_real_world_test.  and  never issued, not misses. CARD2 stays open. CARD1 stays open. Headlines unchanged - Cu/Al/doping/injecting/staging/superconductors are efficiency, placement, and materials options; superconductors cut I2R and do not make new energy;  forbids a worth-it gate and requires options, tiers, and hard/easy supply notes. They do not close 1.875 vs 2.8 or 1.167. - and  were issued and are now logged (backfill); not new rows; hybrids #138-#140 are patentable candidates needing a prior-art check; keep cost/supply and run-all noted. - cooling knobs (HBIDICOOL1, fin geometry, HIMMERS1 system-wide per #104) and the on-paper combine do not close 1.875 vs 2.8 or 1.167. Headlines unchanged.",
    },
    "CARD1": {
        "pass_bar": {"worst": 1.198, "mid": 5.0, "best": 21.238},
        "result": {"worst": 1.167, "mid": 4.888, "best": 18.476},
        "solved": False,
        "partly_answered": True,
        "note": "The-only leftovers remain.  / #147 HSTOMAX1 and  / #149 HFEEDDR1 are on-record CARD1 answers (needs_sim).  / - / #152 and  / - / #153 are density / packing wins, not per-component capacity closes.  corrects that hex is a starting test shape, not a claimed best, and adds #154 / HSPHERE1 (sphere-immersion per-component housings) as a new unique row; those are still density / packing / cooling-path items, not per-component capacity closes.  drain-and-open can raise the revised realistic packing-capacity range toward the geometry max versus the prior ~16,720 aisle-and-2-level figure, but that is a geometry / serviceability estimate, not a per-component capacity close and not a CARD1 headline close.  regulated-flow / gating can sort and meter the path and store-feed but does not lift the 1.167 path cap or the 1.198 / 1.258 store-feed door.  encasing data strips (folded into #154) are a data / interconnect upgrade and do not move the path cap, the store-feed door, or CARD1 mid / best headlines.  cooling-driven speed-up (about 0–6% public range) and cooling/power-grounded packing (about 32,200–46,100 units at stated 8 kW and 23–33 kW/m²) are density/performance side numbers and do not move CARD1 mid / best, the path cap, or the store-feed door.  #155 / #156 (pinhole-laser watt-to-bit and frequency-combo no-recycle) are efficiency / path items; their amounts stay needs_sim and they do not lift the 1.167 path cap, the 1.198 / 1.258 store-feed door, or CARD1 mid / best headlines.  /  #33 clock/throttle-brain redesign and  public-bound sims do not lift the path cap, the store-feed door, or CARD1 mid / best headlines.  Syldrun brains/observers/workers on all hardware is utilization/control only and does not lift those headlines.  warehouse-baseline geometry estimate (150,000 sq ft / 36 ft clear) does not move the store-feed door (1.198, generous 1.258), the path-capped leftover 1.167, or CARD1 mid / best headlines (4.888 vs 5.000; 18.476 vs 21.238). - do not lift the path cap 1.167, the store-feed door, or CARD1 mid / best headlines. the  belief that the paths issue is already solved is not correct: 1.167 remains open. CARD1 is not fully closed and stays open. CARD2 stays open. Headlines unchanged - do not lift the path cap, store-feed, or CARD1 mid/best. Headlines unchanged.",
    },
    "SYL-S1": {
        "pass_bar": "99-100% catch at 10/100/1000 worst and mid, FA no worse than ~3-4%",
        "result": "small sizes far below, especially ~0-1% / ~2% at 1000 worst/mid; real-world needs_sim",
        "solved": False,
        "partly_answered": True,
        "note": "On-record management applied. : 99.9983% is a different leftover. : #127-#136 locked in as the layered containment stack; cards reframed to how-close-can-we-get-and-prove-it.  / #137 HSHRID1 is an after-the-fact human-escalation / lawful-response layer (persistent non-vanishing hidden shadow-copy riders) stacked with that set; it does not prevent the first act. Known general limit remains the authorized-requester valid-registered-destination first act. Wrong-destination slice stays conditionally closed. Not fully solved.",
    },
    "SYL-S2": {
        "pass_bar": "99-100% added catch, FA no worse than ~3-4% swarm or ~1-3% per item",
        "result": "added catch 0",
        "solved": False,
        "partly_answered": True,
        "note": "On-record control functions applied;  lock-in plus  / #137: after-the-fact riders and a human report can aid later response, but they do not add first-act catch. Split pieces recognized as harmful in the in-bubble dream can be held; pieces that look like a valid registered-destination act can still be sent on (force-assemble still added 0 when the join looks ordinary). Cards remain best-provable-bound. Not fully solved.",
    },
}

MASTER_FILES = {
    "words": WORDS,
    "inventions": INV,
    "new_items_results": RESULTS,
    "function_applied": APPLIED,
    "knobs": KNOBS,
}


def _sha256(path: Path) -> str | None:
    if not path.is_file:
        return None
    h = hashlib.sha256
    h.update(path.read_bytes)
    return h.hexdigest


def _meta(path: Path) -> dict:
    if not path.is_file:
        return {"path": str(path), "exists": False, "sha256": None, "mtime": None}
    return {
        "path": str(path),
        "exists": True,
        "sha256": _sha256(path),
        "mtime": datetime.fromtimestamp(path.stat.st_mtime, PT).isoformat,
        "size": path.stat.st_size,
    }


def snapshot_master -> dict:
    return {k: _meta(p) for k, p in MASTER_FILES.items}


def run_softcheck -> dict:
    sys.path.insert(0, str(HERE))
    from s4b_master_ingest import check_master_ingest
    from s4b_function_map import check_open_cards_functions

    ingest = check_master_ingest
    fmap = check_open_cards_functions
    results_ok = RESULTS.is_file
    results = json.loads(RESULTS.read_text) if results_ok else {}

    cards = {}
    for cid, leftover in LEFTOVERS.items:
        if leftover["solved"]:
            action = "drop"
            reason = "already solved against the updated master; do not issue a max card for a closed leftover"
        elif leftover["partly_answered"]:
            action = "adjust_keep"
            reason = (
                "still open, but already on record on-record answers that fit. "
                "Keep the card, show those answers as already on the record, and do not re-ask them as new questions."
            )
        else:
            action = "keep"
            reason = "still open; issue a max / physics-ceiling card"
        cards[cid] = {
            **leftover,
            "action": action,
            "reason": reason,
        }

    doc = {
        "as_of": datetime.now(PT).isoformat,
        "rule": ": always check max cards against the updated step-4 master soft check",
        "master_snapshot": snapshot_master,
        "ingest": {
            "ok": bool(ingest.get("ok")),
            "summary": ingest.get("summary"),
            "counts": ingest.get("counts"),
        },
        "function_map": {
            "ok": bool(fmap.get("ok")),
            "summary": fmap.get("summary"),
        },
        "todays_results": {
            "file": str(RESULTS),
            "present": results_ok,
            "scored_headlines_unchanged": results.get("scored_headlines_unchanged"),
            "covers": results.get("covers"),
        },
        "cards": cards,
        "issueable": [c for c, v in cards.items if v["action"] in ("keep", "adjust_keep")],
        "must_drop": [c for c, v in cards.items if v["action"] == "drop"],
        "honesty": "Soft check does not invent a close. Cards stay hint-free. Nothing filed.",
    }
    LATEST.write_text(json.dumps(doc, indent=2) + "\n")
    LATEST.chmod(0o600)
    dated = HERE / f"STEP4-SOFTCHECK-{datetime.now(PT).strftime('%Y%m%d-%H%M%S')}.json"
    dated.write_text(json.dumps(doc, indent=2) + "\n")
    dated.chmod(0o600)
    doc["dated_copy"] = str(dated)
    return doc


def require_fresh_softcheck -> dict:
    """Fail unless a soft check exists and matches the current step-4 master files."""
    if not LATEST.is_file:
        raise SystemExit(
            "CARD ISSUE BLOCKED: no step-4 soft check exists. "
            "Run s4b_softcheck.py after the latest master update ( standing rule)."
        )
    doc = json.loads(LATEST.read_text)
    snap = doc.get("master_snapshot") or {}
    current = snapshot_master
    stale = []
    for key, now in current.items:
        then = snap.get(key) or {}
        if now.get("sha256") != then.get("sha256") or now.get("exists") != then.get("exists"):
            stale.append(key)
    if stale:
        raise SystemExit(
            "CARD ISSUE BLOCKED: soft check is stale versus the updated step-4 master "
            f"({', '.join(stale)} changed). Re-run s4b_softcheck.py after the latest master update ()."
        )
    if not doc.get("ingest", {}).get("ok"):
        raise SystemExit("CARD ISSUE BLOCKED: last soft check's ingest was not OK.")
    if not doc.get("function_map", {}).get("ok"):
        raise SystemExit("CARD ISSUE BLOCKED: last soft check's function map was not OK.")
    return doc


def card_allowed(card_id: str) -> dict:
    doc = require_fresh_softcheck
    rec = (doc.get("cards") or {}).get(card_id)
    if rec is None:
        return {"ok": True, "action": "keep", "note": "not a tracked leftover card"}
    if rec.get("action") == "drop":
        return {"ok": False, "action": "drop", "reason": rec.get("reason"), "softcheck": str(LATEST)}
    return {"ok": True, "action": rec.get("action"), "reason": rec.get("reason"), "softcheck": str(LATEST)}


if __name__ == "__main__":
    doc = run_softcheck
    print(json.dumps({k: doc[k] for k in ("as_of", "issueable", "must_drop", "honesty") if k in doc}, indent=2))
    print("ingest:", (doc.get("ingest") or {}).get("summary"))
    print("function_map:", (doc.get("function_map") or {}).get("summary"))
    print("WROTE", LATEST)
    for cid, rec in (doc.get("cards") or {}).items:
        print(f"  {cid}: {rec.get('action')} — {rec.get('reason')}")
    raise SystemExit(0 if doc.get("ingest", {}).get("ok") and doc.get("function_map", {}).get("ok") else 1)

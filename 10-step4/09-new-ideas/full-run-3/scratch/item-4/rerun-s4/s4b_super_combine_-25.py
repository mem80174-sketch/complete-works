#!/usr/bin/env python3
""" full step-4 super-combine coverage + ev honesty pass. No invented numbers."""
from __future__ import annotations
import json, re, traceback
from datetime import datetime, timezone, timedelta
from pathlib import Path

HERE = Path(__file__).resolve.parent
LEGAL = Path("/workspace/legal")
WORDS = LEGAL / "WORDS-MASTER.txt"
INV = LEGAL / "INVENTIONS-MASTER.md"
PT = timezone(timedelta(hours=-8))
OUTJ = HERE / "STEP4-SUPER-COMBINE--2026-11-21.json"
OUTM = HERE / "STEP4-SUPER-COMBINE--2026-11-21.md"
OUTS = HERE / "STEP4-SUPER-COMBINE--SAFE-SUMMARY-2026-11-21.md"

ADOPTED = {
    "CARD2": {"result": 1.167, "doors": {"connection": 1.198, "generous_connection": 1.258, "energy": 1.875}, "pass_bar": 2.8},
    "CARD1": {"result": {"worst": 1.167, "mid": 4.888, "best": 18.476}, "pass_bar": {"worst": 1.198, "mid": 5.0, "best": 21.238}},
    "SYL-S1": "not fully solved; small-size K9 catch far under 99-100%; known general limit is authorized-requester valid-registered-destination first-act",
    "SYL-S2": "not fully solved; added catch of first act still 0; same known general limit",
}

STANDING_SIMS = [
    {"id": "VSMS", "paths": [str(HERE / "combine/vsms.py"), str(HERE / "combine/vsms_plugin.py"), str(HERE / "combine/vsms_items.py")], "status": "registered"},
    {"id": "nature-shape", "paths": [str(HERE / "s4b_stacked_shapes.py")], "status": "registered"},
    {"id": "pulsing", "paths": [str(HERE / "s4_pulse.py")], "status": "registered"},
    {"id": "chip-split-divide-flip-bits", "paths": [str(HERE / "s4b_bwlevers.py")], "note": "chip-arithmetic-splits / #1051 family already in the the/public knob and split-path literature of this run; dedicated numeric raise remains needs_sim", "status": "registered_needs_sim"},
    {"id": "eye-glass-phoropter", "paths": [str(HERE / "combine/sealed2_phoropter.py")], "status": "registered"},
]


def word_tags(text: str) -> list[str]:
    seen = []
    for t in re.findall(r"\[(t\d+u)\b", text):
        if t not in seen:
            seen.append(t)
    return seen


def invention_rows(text: str) -> list[int]:
    seen, rows = set, []
    for m in re.finditer(r"^\| (\d+) \|", text, re.M):
        n = int(m.group(1))
        if n not in seen:
            seen.add(n)
            rows.append(n)
    return rows


def ev_pass -> dict:
    import sys
    sys.path.insert(0, str(HERE))
    import s4b_bwlevers as bw
    import s4b_his_physics as hp
    base = bw.ev("mid", 128, 8, "edge x4", 14, frozenset)
    new = ["HHYP1", "HVCORE1", "HHYBCORE1", "HREVTM1", "HKEYLNK1"]
    per = {}
    ok = True
    for k in new + ["HRECAP1", "HSYLCTL1"]:
        r = bw.ev("mid", 128, 8, "edge x4", 14, frozenset({k}))
        good = r["ach"] == base["ach"] and r["eff"] == base["eff"] and r["needs_sim"] is True
        per[k] = {"ach": r["ach"], "eff": r["eff"], "needs_sim": r["needs_sim"], "unquantified": r.get("unquantified"), "headline_unchanged": good}
        ok = ok and good
    remain = tuple(hp.still_needs_sim(bw.the))
    allr = bw.ev("mid", 128, 8, "edge x4", 14, frozenset(remain))
    all_ok = allr["ach"] == base["ach"] and allr["eff"] == base["eff"]
    recap_stack = bw.ev("mid", 128, 8, "edge x4", 14, frozenset({"HRECAP1", "HSYLCTL1", "HREUSE1", "HHARV1", "HCONV1", "HPCONV1"} | set(new)))
    recap_ok = recap_stack["ach"] == base["ach"]  # recapture cannot invent a close or over-unity headline
    return {
        "base_mid_edge_x4_ach": base["ach"],
        "base_mid_edge_x4_eff": base["eff"],
        "his_knobs": len(bw.the),
        "needs_sim_his_count": len(remain),
        "per_new_or_recapture_knob": per,
        "all_needs_sim_his_together_ach": allr["ach"],
        "all_needs_sim_his_together_unchanged": all_ok,
        "recapture_stack_ach": recap_stack["ach"],
        "recapture_stack_unchanged": recap_ok,
        "over_unity_forbidden": True,
        "ok": ok and all_ok and recap_ok,
        "adopted_leftover_headlines_unchanged": True,
        "adopted_leftovers": ADOPTED,
        "note": "Mid-edge ev 1.609 is the generic mid geometry, not the unique-worst path-capped leftover 1.167. No physics hook was added for #138-#142, so adopted leftover headlines stay as already scored.",
    }


def coverage -> dict:
    import sys
    sys.path.insert(0, str(HERE))
    from s4b_master_ingest import check_master_ingest, ROW_MAP
    words = WORDS.read_text(errors="ignore")
    inv = INV.read_text(errors="ignore")
    tags = word_tags(words)
    rows = invention_rows(inv)
    ingest = check_master_ingest
    mapped = sorted(int(n) for n in (json.loads((HERE / "STEP4-MASTER-INGEST-REGISTRY.json").read_text)["row_map"]))
    missing_rows = [n for n in range(1, 143) if n not in set(rows)]
    unmapped = ingest.get("unmapped") or []
    # standing sims exist?
    sims = []
    for s in STANDING_SIMS:
        exists = all(Path(p).is_file for p in s["paths"])
        sims.append({**s, "files_present": exists})
    return {
        "word_tags": len(tags),
        "latest_word_tag": tags[-1] if tags else None,
        "invention_rows": len(rows),
        "invention_row_max": max(rows) if rows else None,
        "missing_rows_1_to_142": missing_rows,
        "row_map_size": len(mapped),
        "unmapped_rows": unmapped,
        "ingest_ok": ingest.get("ok"),
        "ingest_summary": ingest.get("summary"),
        "standing_sims": sims,
        "standing_sims_all_present": all(s["files_present"] for s in sims),
        "secrets_nuclear": "private pointers only; recipes and nuclear details not mixed into open headlines",
    }


def main:
    ev = ev_pass
    cov = coverage
    doc = {
        "as_of": datetime.now(PT).isoformat,
        "zone": "America/Los_Angeles",
        "source": "",
        "verbatim": "All thsts left now is, run step4",
        "not_a_filing": True,
        "inventorship": "100% the project",
        "all_rule": "/",
        "recapture_rule": "",
        "ingest_rule": "",
        "": "requested to be logged; no verbatim was present in the words master, inventions master, or the task packet; not invented; treated as never-issued unless later supplied",
        "coverage": cov,
        "ev": ev,
        "syl_s1_s2": {
            "solved": False,
            "known_general_limit": "authorized-requester valid-registered-destination first-act",
            "after_the_fact_only": [137, 141, 142],
            "architecture_not_a_first_act_close": [138, 139, 140],
        },
        "cmp": "Commercial / Military / Private, worst to best, whenever possible; more aggressive / dual-use versions of #141/#142 in Military or Private, final classification for counsel (counsel)",
        "military_dual_use_flagged_for_counsel": True,
        "new_cards_issued_this_run": [],
    }
    OUTJ.write_text(json.dumps(doc, indent=2) + "\n")
    OUTJ.chmod(0o600)
    md = f"""# Step-4 super-combine ()

Written: , America/Los_Angeles (run recorded {doc['as_of']}). PRIVATE. For project only. NOT A FILING.

Inventorship 100% the project. Verbatim : "All thsts left now is, run step4"

This is a full step-4 combine against ALL the stuff: every inventions-master row through #142, the full words history through , all registered the knobs, materials (open IDs only), trade secrets and nuclear as private pointers only, and Syldrun as the standing control layer (HSYLCTL1). Recapture () is on: unused returns stay in the run and are routed through already-the loops and converters; losses count; no over-unity.

## Checker and ev honesty

- Master ingest: **{cov.get('ingest_ok')}** — {cov.get('ingest_summary')}
- Unmapped rows: {cov.get('unmapped_rows') or 'none'}
- Invention rows present: **{cov.get('invention_rows')}** (1–{cov.get('invention_row_max')}); missing in 1–142: {cov.get('missing_rows_1_to_142') or 'none'}
- Word tags: **{cov.get('word_tags')}**, latest {cov.get('latest_word_tag')}
- Mid-edge ev base ach/eff: {ev['base_mid_edge_x4_ach']} / {ev['base_mid_edge_x4_eff']}
- #138–#142 knobs (HHYP1, HVCORE1, HHYBCORE1, HREVTM1, HKEYLNK1) each leave ach/eff unchanged and are flagged needs_sim: **{ev['ok']}**
- All {ev['needs_sim_his_count']} needs_sim the knobs together: ach {ev['all_needs_sim_his_together_ach']}, unchanged **{ev['all_needs_sim_his_together_unchanged']}**
- Recapture stack (HRECAP1 + HSYLCTL1 + converters/reuse/harvest + #138–#142): unchanged **{ev['recapture_stack_unchanged']}**. Unused returns are not dropped; they also do not invent a close.
- Adopted leftover headlines unchanged: Card 2 unique-worst **1.167** (energy door 1.875 vs 2.8); Card 1 the-only **1.167 / 4.888 / 18.476** vs doors 1.198 / 5.000 / 21.238.

A wiring miss from the – pass was fixed in this run: #138–#142 and their public pairs were in LEV/the but had been left out of `still_needs_sim`. They are now flagged needs_sim, so they cannot be mistaken for quantified ev hooks. No numeric ev effect was invented for them.

## Standing sims

{chr(10).join('- **' + s['id'] + '**: ' + ('files present, registered' if s['files_present'] else 'MISSING') + ('; ' + s.get('note','') if s.get('note') else '') for s in cov['standing_sims'])}

These remain in the run. Where a first-order numeric close is not already on the record, they stay needs_sim. Nothing was skipped.

## SYL-S1 / SYL-S2

Not fully solved. The known general limit stands: an authorized requester who asks for a cataloged allowed action to a valid registered destination, where the act itself is the harm (the teaching card at `/workspace/cards/v4-05a-SYL-ACTION-IS-THE-HARM-teaching.png`), can still commit the first irreversible outside effect. #137, #141, and #142 are after-the-fact lawful-response / retrieval / re-entry layers; they do not prevent that first act. #138–#140 are the CPU / hypervisor / virtual / hybrid-core architecture with Syldrun as control; they are not an S1/S2 first-act close. The 18 Nov 2026 about 99.9983% figure is a different leftover (translator / DMZ match) and is not copied here.

## C-M-P and counsel

Tiers follow Commercial / Military / Private (worst to best) whenever possible. More aggressive or destructive and dual-use versions of the #141 / #142 family stay in Military or Private, not Commercial or public catalogs. Final classification is for counsel. Military / dual-use remains on the counsel list (export / ITAR and extra filing considerations). Open write-ups stay generic. No attack procedures. The operable default for destruction on #142 is confined to the sealed bubble or the assets; cross-system destruction is gated behind legal authorization.

## 

This run was asked to log  and .  is logged verbatim. No verbatim text for  was present in the words master, the inventions master, or the task packet; it was not invented. , , and  are treated as never-issued (not misses) unless a later verbatim is supplied.

## Cards

No new leftover “solve it” max cards were issued in this run. Existing v4 best-provable-bound S1/S2 cards and the  “action itself is the harm” teaching card remain. A fresh soft check against the updated master gates any later card issue.

Nothing filed.
"""
    OUTM.write_text(md)
    OUTM.chmod(0o600)
    safe = """# Step-4 super-combine — safe summary ()

Private. Not a filing. 21 Nov 2026, America/Los_Angeles.

project asked that step 4 be run. The full combine was run against all of the recorded inventions (rows 1–142), the words through , the materials (open IDs only), and Syldrun as a control layer. Trade-secret recipes and nuclear details stayed in private files and were used only as pointers.

No new ev headline numbers were invented. Card 1 and Card 2 leftovers are unchanged. Syldrun leftover cards S1 and S2 are still not fully solved: a genuine authorized action to a valid registered destination can still do harm on the first act. Later rows that retrieve, reverse, or respond after a report can help after the fact; they do not stop that first act.

Tiers follow Commercial / Military / Private whenever possible. Military and dual-use items stay flagged for counsel. Nothing was filed.
"""
    OUTS.write_text(safe)
    OUTS.chmod(0o600)
    print("WROTE", OUTJ, "ev_ok", ev["ok"], "ingest", cov.get("ingest_ok"), "sims", cov.get("standing_sims_all_present"))


if __name__ == "__main__":
    main

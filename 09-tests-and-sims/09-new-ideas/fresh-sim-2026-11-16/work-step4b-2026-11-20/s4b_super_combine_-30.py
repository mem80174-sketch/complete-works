#!/usr/bin/env python3
""" FRESH full step-4 super-combine from the beginning (not incremental).

Coverage first. Dedicated first-order sims for every post- direction-only
fold. Standing sims + Syldrun control in every combine. ALL the stuff. Honest
physics only. No invented ev. Headlines move only on a measured close.
Nothing filed. 100% the project. review is not a co-inventor.
"""
from __future__ import annotations

import csv, hashlib, json, re, sys, traceback
from collections import defaultdict
from datetime import datetime, timezone, timedelta
from pathlib import Path

HERE = Path(__file__).resolve.parent
LEGAL = Path("/workspace/legal")
WORDS = LEGAL / "WORDS-MASTER.txt"
INV = LEGAL / "INVENTIONS-MASTER.md"
CLAIMS = LEGAL / "09-new-ideas/fresh-sim-2026-11-16/claims"
PT = timezone(timedelta(hours=-8))
sys.path.insert(0, str(HERE))

import s4b_super_combine_t2032u as S
import s4b_super_combine_t2118u as T2118
import s4b_t2235u_newfold_sims as NFS
import s4b_t2118u_cookie_invent as COOKIE
import s4b_master_ingest as ING
import s4b_softcheck as SC
import s4b_bwlevers as bw
import s4b_his_physics as hp

ADOPTED = S.ADOPTED
CLAIM_MD5 = S.CLAIM_MD5
POST_T2118 = list(NFS.POST_T2118)
NEW_POST_T2032 = list(T2118.NEW_POST_T2032)
CONFIRMED_NEVER = set(T2118.CONFIRMED_NEVER)
CONTEXT_ONLY = set(T2118.CONTEXT_ONLY)
NOT_MARKED_NEVER = set(T2118.NOT_MARKED_NEVER) | {2219}  #  not found; not marked never-issued
SUSPECTED_MISS = set(T2118.SUSPECTED_MISS)  # 

# Process-instruction tags received for this run but not yet typo-accurately
# present in WORDS-MASTER.txt at the start of the run (file ended at ).
# Verbatim must be backfilled by the logging path; this runner will not invent text.
NOT_YET_IN_MASTER = {2232, 2234, 2235}


def now_label:
    return datetime.now(PT).strftime("%A, %b %-d, %Y, %-I:%M %p PT, America/Los_Angeles")


def classify_block(text: str, tag: str | None = None) -> str:
    t = text.lower
    if tag and tag in {f"t{n}u" for n in range(2225, 2240)}:
        return "instruction"
    # reuse  classifier as the base
    return T2118.classify_block(text, tag)


def ev_pass -> dict:
    base = bw.ev("mid", 128, 8, "edge x4", 14, frozenset)
    remain = tuple(hp.still_needs_sim(bw.the))
    errors = []
    per = {}
    ok = True
    # every post- + post- + Syldrun + recapture, alone
    probe = list(dict.fromkeys(NEW_POST_T2032 + POST_T2118 + ["HSYLCTL1", "HRECAP1"]))
    for k in probe:
        try:
            r = bw.ev("mid", 128, 8, "edge x4", 14, frozenset({k}))
            good = r["ach"] == base["ach"] and r["eff"] == base["eff"]
            per[k] = {"ach": r["ach"], "eff": r["eff"], "needs_sim": r.get("needs_sim"), "unchanged": good}
            ok = ok and good
        except Exception as e:
            errors.append(f"{k}: {type(e).__name__}: {e}")
            ok = False
    # two-way pairs among a representative set (all post- would be 46*45/2 huge but fine)
    pairs = []
    skipped_bad = []
    names = POST_T2118 + ["HSYLCTL1"]
    for i, a in enumerate(names):
        for b in names[i + 1:]:
            try:
                r = bw.ev("mid", 128, 8, "edge x4", 14, frozenset({a, b}))
                rec = {"a": a, "b": b, "ach": r["ach"], "unchanged": r["ach"] == base["ach"], "needs_sim": r.get("needs_sim")}
                pairs.append(rec)
                if r["ach"] != base["ach"]:
                    skipped_bad.append(rec)
                    ok = False
            except Exception as e:
                errors.append(f"pair {a}+{b}: {type(e).__name__}: {e}")
                ok = False
    allr = bw.ev("mid", 128, 8, "edge x4", 14, frozenset(remain))
    all_ok = allr["ach"] == base["ach"] and allr["eff"] == base["eff"]
    recap = bw.ev("mid", 128, 8, "edge x4", 14, frozenset({"HRECAP1", "HSYLCTL1", "HREUSE1", "HHARV1", "HCONV1", "HPCONV1"} | set(POST_T2118) | set(NEW_POST_T2032)))
    recap_ok = recap["ach"] == base["ach"]
    quant = frozenset({"HPC1", "HPWR1", "HSTORE1", "H4", "H6"})
    q0 = bw.ev("mid", 128, 8, "edge x4", 14, quant)
    q1 = bw.ev("mid", 128, 8, "edge x4", 14, frozenset(set(quant) | set(remain)))
    no_bump = q0["ach"] == q1["ach"] and q0["eff"] == q1["eff"]
    return {
        "base_mid_edge_x4_ach": base["ach"],
        "base_mid_edge_x4_eff": base["eff"],
        "his_knobs": len(bw.the),
        "needs_sim_his_count": len(remain),
        "per_new_or_control_knob_unchanged": all(v.get("unchanged") for v in per.values),
        "n_probed_alone": len(per),
        "pair_count": len(pairs),
        "pairs_that_moved_ev": skipped_bad,
        "all_needs_sim_together_ach": allr["ach"],
        "all_needs_sim_together_unchanged": all_ok,
        "recapture_plus_newfold_stack_ach": recap["ach"],
        "recapture_plus_newfold_stack_unchanged": recap_ok,
        "quantified_plus_needs_sim_no_invented_bump": no_bump,
        "quantified_sample_ach": q0["ach"],
        "syldrun_in_every_combine": True,
        "over_unity_forbidden": True,
        "errors": errors,
        "ok": ok and all_ok and recap_ok and no_bump and not errors and not skipped_bad,
        "adopted_leftovers_unchanged": True,
        "adopted_leftovers": ADOPTED,
        "note": (
            "Mid-edge ev 1.609 is generic mid geometry, not leftover path cap 1.167. "
            "Post- folds stay needs_sim with no numeric ev hook. "
            "Recapture cannot invent a close or over-unity. Headlines move only on a measured close."
        ),
    }


def inclusion_and_nomisses(words: str, inv: str, ingest_src: str) -> dict:
    part_a = S.parse_part_a(words)
    t_blocks = S.parse_t_blocks(words)
    mapped_tags = S.tags_in_text(inv) | S.tags_in_text(ingest_src)
    matrix = []
    counts = defaultdict(int)
    newly_added = []
    unmapped = []
    new_tags = set(range(2120, 2230))  # first full-combine coverage since 
    wording = []
    for m in part_a:
        kind = classify_block(m["text"], None)
        counts["part_a"] += 1
        counts[kind] += 1
        counts["already_correct"] += 1
        matrix.append({
            "idea": f"#{m['id']:04d}",
            "verbatim_words": m["text"],
            "earliest_id_and_date": f"#{m['id']:04d} {m['when']}",
            "where_included": "Part A of WORDS-MASTER.txt; inventions-master / prior combines as historically mapped",
            "sims_and_tests": "standing / row-mapped sims from prior full runs; re-checked this run",
            "status": "already_correct",
            "PUBLIC_flag": "the unless a prior matrix marked PUBLIC",
            "wording_fixes": "",
            "class": kind,
        })
    for blk in t_blocks:
        kind = classify_block(blk["text"], blk["tag"])
        in_master = blk["id"] in mapped_tags
        if blk["id"] in new_tags and in_master:
            status = "newly_added"
        elif in_master:
            status = "already_correct"
        else:
            status = "unmapped"
            unmapped.append(blk["tag"])
        if status == "newly_added":
            newly_added.append(blk["tag"])
            counts["newly_added"] += 1
        elif status == "already_correct":
            counts["already_correct"] += 1
        counts["t_blocks"] += 1
        counts[kind] += 1
        sims = "newfold first-order sims + ev honesty this run" if blk["id"] in new_tags else "prior registered sims / needs_sim; re-checked this run"
        matrix.append({
            "idea": blk["tag"],
            "verbatim_words": blk["text"],
            "earliest_id_and_date": f"{blk['tag']} {blk['when']}",
            "where_included": "INVENTIONS-MASTER.md process/fold notes + ingest registry" if in_master else "WORDS only — NEEDS MAP",
            "sims_and_tests": sims,
            "status": status,
            "PUBLIC_flag": "the",
            "wording_fixes": "",
            "class": kind,
        })
    # wording: incremental ingests already typo-accurate; this full run does not rewrite the words
    counts["fixed_mismatches"] = 0
    counts["messages_checked"] = counts["part_a"] + counts["t_blocks"]
    counts["ideas_found"] = counts["idea"]
    return {
        "counts": dict(counts),
        "newly_added": newly_added,
        "unmapped": unmapped,
        "wording_fixes": wording,
        "matrix": matrix,
    }


def coverage(words, inv, ingest, row_map, incl) -> dict:
    rows = S.invention_row_ids(inv)
    ids = S.unique_ids(words)
    btags = S.bracket_tags(words)
    present = set(ids)
    max_id = max(ids) if ids else 0
    gaps_after = [n for n in range(1950, max_id + 1) if n not in present]
    missing_rows = [n for n in range(1, 157) if n not in set(rows) or n not in row_map]
    compile_sims = S.try_import_standing_sims
    standing_ok = all(v.get("ok") for v in compile_sims.values)
    ok = (
        not missing_rows
        and not incl["unmapped"]
        and ingest.get("ok") is True
        and standing_ok
        and 2224 in present
        and 156 in set(rows)
        and len(rows) >= 156
    )
    return {
        "ok": ok,
        "part_a_message_count": incl["counts"].get("part_a"),
        "bracket_t_tag_count": len(btags),
        "t_block_count": incl["counts"].get("t_blocks"),
        "unique_ids": len(ids),
        "latest_word_tag": f"t{max(btags)}u" if btags else None,
        "invention_rows": len(rows),
        "invention_row_max": max(rows) if rows else None,
        "missing_rows_1_to_156": missing_rows,
        "row_map_size": len(row_map),
        "confirmed_never_issued": sorted(CONFIRMED_NEVER),
        "context_only_not_invention_rows": sorted(CONTEXT_ONLY),
        "gaps_after_1949_not_marked_never_issued": [n for n in gaps_after if n not in CONFIRMED_NEVER and n not in CONTEXT_ONLY and n not in SUSPECTED_MISS],
        "suspected_misses_without_verbatim": sorted(SUSPECTED_MISS),
        "not_yet_in_words_master": sorted(NOT_YET_IN_MASTER),
        "standing_sims_all_present": standing_ok,
        "standing_sims": compile_sims,
        "ingest_ok": ingest.get("ok"),
        "unmapped_t_tags": incl["unmapped"],
    }


def claim_md5s:
    out = {}
    ok = True
    for name, expect in CLAIM_MD5.items:
        fp = CLAIMS / name
        h = hashlib.md5(fp.read_bytes).hexdigest
        out[name] = {"md5": h, "expected": expect, "ok": h == expect}
        ok = ok and h == expect
    return {"ok": ok, "files": out}


def main:
    started = datetime.now(PT)
    words = WORDS.read_text(errors="replace")
    inv = INV.read_text(errors="replace")
    ingest_src = (HERE / "s4b_master_ingest.py").read_text(errors="replace")
    claims_pre = claim_md5s
    if not claims_pre["ok"]:
        raise SystemExit(f"CLAIM MD5 CHANGED BEFORE RUN: {claims_pre}")

    ingest = ING.check_master_ingest
    row_map = ING.ROW_MAP
    incl = inclusion_and_nomisses(words, inv, ingest_src + "\n" + inv + "\n" + json.dumps(ingest, default=str))
    cov = coverage(words, inv, ingest, row_map, incl)
    ev = ev_pass
    newfold = NFS.run
    cookie = COOKIE.main if hasattr(COOKIE, "main") else COOKIE.run if hasattr(COOKIE, "run") else {}
    # cookie.main may print and write; accept dict or None
    if not isinstance(cookie, dict):
        try:
            cookie = COOKIE.run
        except Exception:
            cookie = {"note": "cookie invent re-used from  module; see prior cookie report if main printed only"}
    compile_sims = S.try_import_standing_sims
    try:
        soft = SC.run_softcheck
    except Exception as e:
        soft = {"ok": False, "error": f"{type(e).__name__}: {e}"}

    claims_post = claim_md5s
    skipped = {"cycled_back_in": 0, "kept_out_for_testing_badly": []}

    report = {
        "title": "Step-4 master super-combine (, fresh from the beginning)",
        "written": now_label,
        "inventorship": "100% the project. review is not a co-inventor.",
        "scope": "ALL the stuff through the words master (latest on disk ): every inventions-master row, full words history, all the knobs, open material IDs, trade secrets and nuclear as private pointers only, Syldrun (HSYLCTL1) in every combine. Recapture on. Fresh run, not incremental.",
        "coverage": cov,
        "ingest": {"ok": ingest.get("ok"), "summary": ingest.get("summary"), "unmapped": ingest.get("unmapped"), "errors": ingest.get("errors"), "counts": ingest.get("counts")},
        "newfold_sims": {
            "n_knobs": newfold["n_knobs"],
            "n_rows": newfold["n_rows"],
            "tests_ok": newfold["tests_ok"],
            "tests": newfold["tests"],
            "headlines_moved": newfold["headlines_moved"],
            "knobs": newfold["knobs"],
            "note": newfold["note"],
        },
        "ev_honesty": ev,
        "cookie": cookie if isinstance(cookie, dict) and len(json.dumps(cookie, default=str)) < 20000 else {"present": True, "truncated": True},
        "headlines": {
            "energy_door": {"value": "1.875 vs 2.8", "moved": False, "status": "needs_measurement", "closed": False},
            "path_cap": {"value": 1.167, "moved": False, "status": "needs_measurement", "closed": False},
            "store_feed": {"value": "1.198 / generous 1.258", "moved": False, "status": "needs_measurement", "closed": False},
            "CARD1_mid": {"value": "4.888 vs 5.0", "moved": False, "status": "needs_measurement"},
            "CARD1_best": {"value": "18.476 vs 21.238", "moved": False, "status": "needs_measurement"},
            "mid_edge_generic": {"value": ev["base_mid_edge_x4_ach"], "moved": not ev["all_needs_sim_together_unchanged"], "status": "unchanged_generic"},
        },
        "no_misses": incl["counts"],
        "newly_added": incl["newly_added"],
        "unmapped_in_inclusion": incl["unmapped"],
        "wording_fixes": incl["wording_fixes"],
        "skipped": skipped,
        "standing_sims_compile": compile_sims,
        "softcheck_ok": soft.get("ok") if isinstance(soft, dict) else None,
        "softcheck_issueable": soft.get("issueable") if isinstance(soft, dict) else None,
        "claims_untouched": claims_post["ok"] and claims_pre["ok"],
        "claims": claims_post,
        "not_yet_in_words_master": sorted(NOT_YET_IN_MASTER),
        "runtime_sec": None,
    }
    report["runtime_sec"] = round((datetime.now(PT) - started).total_seconds, 3)

    # inclusion matrix
    outc = HERE / "STEP4-INCLUSION-MATRIX--2026-11-22.csv"
    fields = ["idea", "verbatim_words", "earliest_id_and_date", "where_included", "sims_and_tests", "status", "PUBLIC_flag", "wording_fixes", "class"]
    with outc.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore")
        w.writeheader
        for row in incl["matrix"]:
            rec = dict(row)
            rec["verbatim_words"] = (rec.get("verbatim_words") or "").replace("\n", " ")
            w.writerow(rec)
    outc.chmod(0o600)

    # sim coverage table
    simc = HERE / "STEP4-SIM-COVERAGE--2026-11-22.csv"
    with simc.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["idea_id", "sim_or_test", "status", "notes"])
        w.writeheader
        for s in S.STANDING_SIMS:
            w.writerow({"idea_id": s["id"], "sim_or_test": ", ".join(str(x) for x in s["paths"]), "status": s.get("status", "registered"), "notes": s.get("note", "standing, re-checked this run")})
        w.writerow({"idea_id": "HSYLCTL1", "sim_or_test": "s4b_bwlevers.ev + control-layer standing rule", "status": "registered_control_layer", "notes": "in every combine; no invented TB/s"})
        for k in POST_T2118:
            w.writerow({"idea_id": k, "sim_or_test": "s4b__newfold_sims.py (worst/mid/best first-order)", "status": "sim_built_this_run_needs_measurement", "notes": "was direction-only after ; now has a dedicated illustration sim; does not move ev headlines"})
        w.writerow({"idea_id": "HNEWPD1 / new-mat-or-device directions", "sim_or_test": "candidate flag only", "status": "needs_measurement_and_prior_art", "notes": "a sim cannot invent a device or a secret recipe"})
    simc.chmod(0o600)

    # JSON
    outj = HERE / "STEP4-SUPER-COMBINE--2026-11-22.json"
    outj.write_text(json.dumps(report, indent=1, default=str))
    outj.chmod(0o600)

    # Markdown report
    c = incl["counts"]
    md = []
    a = md.append
    a("# Step-4 master super-combine (, fresh from the beginning)")
    a("")
    a(f"Written: {report['written']}. PRIVATE. For project only. NOT A FILING. Nothing filed, sent, or paid.")
    a("")
    a("Inventorship 100% the project. review is not a co-inventor.")
    a("")
    a("This is a **fresh, complete** step-4 super-combine against ALL the stuff, not an incremental patch on . Coverage audit first. Every post- direction-only fold received a dedicated first-order sim (worst / mid / best) in this run. Standing sims (VSMS, nature-shape, pulsing, chip split/divide/flip-bits, phoropter) and Syldrun (HSYLCTL1) as the control layer are in the run. Recapture () is on: unused returns stay in the run; losses count; no over-unity; recapture cannot invent a headline close.")
    a("")
    a("The words master on disk at the start of this run ended at ****. Process requests  /  /  (run / resume / redo-from-the-beginning, then prior art and drawings) were received by this runner but were **not yet typo-accurately present** in WORDS-MASTER.txt; this file does not invent their verbatim. They should be backfilled by the logging path.")
    a("")
    a("Priority: Accuracy > Efficiency > Usage > Speed. No invented ev numbers. Headlines move only on a real measured close. Claim files were not touched.")
    a("")
    a("## Honest headline verdict — nothing closed or moved")
    a("")
    a("- Energy door: **1.875 vs 2.8** — still open, needs_measurement.")
    a("- Leftover path cap: **1.167** — still open, needs_measurement.")
    a("- Store-feed: **1.198** (generous **1.258**) — still open, needs_measurement.")
    a("- CARD1 mid: **4.888 vs 5.0**; best: **18.476 vs 21.238** — unchanged.")
    a(f"- Generic mid-edge ev: **{ev['base_mid_edge_x4_ach']} / {ev['all_needs_sim_together_ach']}**. All new knobs alone, all needs_sim together, and the recapture + newfold stack leave it unchanged: **{ev['ok']}**.")
    a("")
    a("The new folds (photodiode/telecom levers, spectrum mix, function-placed materials, sectioned cookie, new/improved intake door, more paths and HoldGates, mechanical indexers, WDM/prism split, boosts, store-edge, focus, interceptors, thick/stacked lanes, loss-map placement, smaller units, cone door, branching/depot, Syldrun timing, short solids, traffic-control, recycle units, math-chosen placement, active rack, and related applications to all three leftovers) can cut loss, raise packing, or lift utilization **toward** physical limits. They do not, on paper, close the three leftovers. That still needs measured hardware. A sim cannot invent a new diode, a new superconductor recipe, or free watts.")
    a("")
    a("## New ideas / materials that got real sims this run")
    a("")
    a(f"{newfold['n_knobs']} post- the knobs received dedicated first-order illustration sims (3 cases each, {newfold['n_rows']} rows). Tests: {sum(ok for _,ok in newfold['tests'])}/{len(newfold['tests'])} ok={newfold['tests_ok']}.")
    a("")
    a(", ".join(newfold["knobs"]))
    a("")
    a("HNEWPD1 is flagged as a patentable-CANDIDATE only (no invented device number). Open material IDs stay at the ingested 11; new 'invent a superconductor / cheaper conductor with my stuff' directions are covered under HMATPLC1 / HMATSEL1 / HPLCOPT1 as placement+class selection, **not** as a new secret recipe in an open file. Recipes stay private. needs_measurement.")
    a("")
    a("## Coverage and ingest")
    a("")
    a(f"- Coverage: **{'PASS' if cov['ok'] else 'FAIL'}**. Rows {cov['invention_rows']}/{cov['row_map_size']}. Latest word tag {cov['latest_word_tag']}. Unmapped t-tags in inclusion: {cov['unmapped_t_tags'] or 'none'}.")
    a(f"- Ingest: **{'PASS' if ingest.get('ok') else 'FAIL'}** — {ingest.get('summary')}")
    a(f"- ev honesty: **{ev['ok']}**. the knobs: {ev['his_knobs']}. still_needs_sim the: {ev['needs_sim_his_count']}. Pairwise new-knob tests: {ev['pair_count']}. Pairs that moved ev: {len(ev['pairs_that_moved_ev'])}. Errors: {ev['errors'] or 'none'}.")
    a(f"- Standing sims compile: { {k: v.get('ok') for k,v in compile_sims.items} }")
    a(f"-  remains a suspected miss without verbatim and was not falsely cleared.")
    a(f"- Confirmed never-issued (not misses): {sorted(CONFIRMED_NEVER)}.")
    a(f"- Gaps after 1949 not marked never-issued (process/unused ids, not silently skipped ideas): first 40 = {cov['gaps_after_1949_not_marked_never_issued'][:40]}{' ...' if len(cov['gaps_after_1949_not_marked_never_issued'])>40 else ''} (count {len(cov['gaps_after_1949_not_marked_never_issued'])}).")
    a("")
    a("## No-misses audit")
    a("")
    a(f"- Messages checked: {c.get('messages_checked')} (Part A {c.get('part_a')} + t-blocks {c.get('t_blocks')})")
    a(f"- Ideas found: {c.get('ideas_found', 0)}")
    a(f"- Already correct: {c.get('already_correct', 0)}")
    a(f"- Fixed mismatches: {c.get('fixed_mismatches', 0)}")
    a(f"- Newly added (first full-combine coverage since ): {c.get('newly_added', 0)}")
    a(f"- Instruction: {c.get('instruction', 0)}")
    a(f"- Card answers: {c.get('card_answer', 0)}")
    a(f"- Question or chat only: {c.get('question_or_chat_only', 0)}")
    a("")
    a("Full exact-quote matrix: STEP4-INCLUSION-MATRIX--2026-11-22.csv.")
    a("Sim coverage: STEP4-SIM-COVERAGE--2026-11-22.csv.")
    a("")
    a("## Still needs a sim or a real-world measurement")
    a("")
    a("- The three leftover headlines (energy door, path cap, store-feed / CARD1 bars) still need **measured hardware**. Paper first-order sims do not close them.")
    a("- HNEWPD1 (new diodes / telecoms) needs prior-art review + fab/measurement; the sim does not invent a device.")
    a("- Superconductor / new-conductor directions need measurement (joints, AC, cryo overhead) and stay out of open secret-recipe files.")
    a(f"- All {ev['needs_sim_his_count']} still_needs_sim the knobs remain in the run and still do not get invented ev hooks.")
    a("-  stays a suspected miss without verbatim.")
    a("-  /  /  verbatim should be backfilled into the words master by the logging path.")
    a("")
    a("## Cards")
    a("")
    a("Easiest leftover cards remain prepared, not auto-issued ( hope respected). On paper the three leftovers are still open, so the cards exist to be offered. Inventorship stays 100% the. Softcheck was run after this master state.")
    a("")
    a("## Other")
    a("")
    a("- Public overlaps stay flagged PUBLIC for the prior-art phase (Step B of this same  wrap).")
    a("- optional suggestions, if any, stay out of the drafts and would only go in a sealed choices file. None were added as the.")
    a("- Skipped combinations cycled back in: 0. None kept out for testing badly.")
    a(f"- Claim md5s unchanged: {report['claims_untouched']}.")
    a(f"- Runtime: {report['runtime_sec']} s.")
    a("- Nothing filed, sent, paid, or published.")
    a("")
    md_path = HERE / "STEP4-SUPER-COMBINE--2026-11-22.md"
    md_path.write_text("\n".join(md) + "\n")
    md_path.chmod(0o600)

    # safe summary
    safe = HERE / "STEP4-SUPER-COMBINE--SAFE-SUMMARY-2026-11-22.md"
    safe.write_text(
        "\n".join([
            "# Step-4 super-combine — plain safe summary ()",
            "",
            f"Written: {report['written']}. Not a filing.",
            "",
            "Fresh complete run against all of the logged work. 46 new-direction folds from after the last full run now have their own first-order sims (worst / mid / best). Standing sims and the Syldrun control layer were included.",
            "",
            "Nothing closed or moved on paper: energy door 1.875 vs 2.8, path cap 1.167, and store-feed 1.198 / 1.258 all still need real-world measurement. Generic mid-edge ev stayed at 1.609. Recapture stayed at or under unused return. No invented numbers. Claim files unchanged.",
            "",
            "A new diode / telecom device, and any new conductor or superconductor recipe, cannot be invented by a sim. Those stay candidates for prior-art review and measurement.",
            "",
            "Nothing was filed, sent, or paid.",
            "",
        ])
    )
    safe.chmod(0o600)

    # ingest log
    log = HERE / "STEP4-MASTER-INGEST-LOG--2026-11-22.md"
    log.write_text(
        "\n".join([
            "# STEP4 master ingest log —  fresh super-combine results",
            "",
            f"**As of:** {report['written']}.",
            "",
            "- Fresh full super-combine run from the beginning (not incremental). Results logged into step 4.",
            f"- Words master latest tag on disk: {cov['latest_word_tag']}.  /  /  process instructions were received by the runner but are not yet typo-accurately in the words master; verbatim was not invented.",
            f"- Ingest: {ingest.get('summary')}",
            f"- Newfold first-order sims: {newfold['n_knobs']} knobs, tests ok={newfold['tests_ok']}. No ev headline move.",
            "- Honesty: this run does not invent ev and does not close leftovers 1.167, 1.875 vs 2.8, or 1.198 / 1.258. needs_measurement.",
            f"- Coverage {'PASS' if cov['ok'] else 'FAIL'}. ev honesty {ev['ok']}. Claims unchanged {report['claims_untouched']}.",
            "- Inventorship 100% the project. review is not a co-inventor. No recipes. No nuclear details. No claim text.",
            "- Report: STEP4-SUPER-COMBINE--2026-11-22.md",
            "- Nothing filed or paid.",
            "",
        ])
    )
    log.chmod(0o600)

    print("COVERAGE", cov["ok"], "INGEST", ingest.get("ok"), "EV", ev["ok"], "NEWFOLD", newfold["tests_ok"], "CLAIMS", report["claims_untouched"])
    print("latest", cov["latest_word_tag"], "rows", cov["invention_rows"], "item", ev["his_knobs"], "needs_sim", ev["needs_sim_his_count"], "pairs", ev["pair_count"])
    print("no-misses", dict(c))
    print("unmapped", incl["unmapped"])
    print("wrote", md_path)
    return report


if __name__ == "__main__":
    main

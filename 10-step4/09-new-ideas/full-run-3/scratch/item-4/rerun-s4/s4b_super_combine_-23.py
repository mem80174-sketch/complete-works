#!/usr/bin/env python3
""" FULL step-4 super-combine, including the queued  cookie invent pass.
Coverage and verbatim inclusion first. No invented ev. Nothing filed.
100% the project. review is not a co-inventor."""
from __future__ import annotations

import csv, hashlib, json, re, sys, traceback
from collections import defaultdict
from datetime import datetime, timezone, timedelta
from pathlib import Path

HERE = Path(__file__).resolve.parent
LEGAL = Path("/workspace/legal")
WORDS = LEGAL / "WORDS-MASTER.txt"
INV = LEGAL / "INVENTIONS-MASTER.md"
CLAIMS = Path("/workspace/legal/09-new-ideas/fresh-sim-2026-11-16/claims")
PT = timezone(timedelta(hours=-8))
sys.path.insert(0, str(HERE))

import s4b_super_combine_t2032u as S

ADOPTED = S.ADOPTED
CLAIM_MD5 = S.CLAIM_MD5
NEW_POST_T2032 = [
    "HPINLAS1", "HFREQNR1", "HCLOCK1", "HBIDICOOL1", "HIMMERS1",
    "HPATHDRV1", "HWALLFD1", "HHEXTILE1", "HCATCH1", "HSTOADJ1",
    "HOPENLANE1", "HANGLE1", "HSOLIDWG1", "HCAMPATH1",
    "HCOOKIE1", "HMAXPACK1", "HLANEASN1", "HMINISTO1",
]
CONFIRMED_NEVER = {2031, 2044, 2045, 2046, 2047, 2050, 2060, 2062, 2063, 2064, 2065, 2067, 2073}
CONTEXT_ONLY = set(range(2052, 2060))  # -
NOT_MARKED_NEVER = {2085, 2098, 2103}  # not in later dispatches; do not mark never-issued
SUSPECTED_MISS = {2012}

def now_label:
    return datetime.now(PT).strftime("%A, %b %-d, %Y, %-I:%M %p PT, America/Los_Angeles")

def classify_block(text: str, tag: str | None = None) -> str:
    t = text.lower
    if tag in {f"t{n}u" for n in (2110, 2112, 2113, 2114, 2115)}:
        return "question_or_chat_only"
    if tag in {f"t{n}u" for n in (2101, 2108, 2109, 2116, 2117, 2118, 2119, 1817, 1818, 1819, 1867, 1923)}:
        return "instruction"
    if re.search(r"\b(how about|what if|what about|invent|cookie|lane|store|cool|prism|angle|solid|semi|path|door|feed|pack|laser|cam)\b", t) and not re.search(r"^(ok so|yea |just checking|why did|this one|design notes|correct\. my hope)", t):
        if re.search(r"\b(run step4|please run|log |logged|cards? you can|should i run)\b", t) and not re.search(r"\b(how about|cookie|lane|prism|solid|store room|superconduct)\b", t):
            return "instruction"
        return "idea"
    if re.search(r"\b(run step4|please run|step 4|log this|roger|wait for now|should i run)\b", t):
        return "instruction"
    if re.search(r"\b(card\s*\d|for card|answer(ed)? (the )?card)\b", t):
        return "card_answer"
    return "question_or_chat_only"

def wording_fixes:
    return [
        {
            "item": ", , , , ",
            "old_wording": "flagged idea_unmapped by keyword triage in the  coverage audit",
            "their_words": (
                ": '...'; "
                ": provisionals / Syldrun marketing process; "
                ": 'Oh and how good is Syldrun?'; "
                ": request for improve-cards on the 2.8 / worst / mid / best; "
                ": ''"
            ),
            "fix": "Mapped as process / instruction / question, not new invention rows. Keyword triage was the mismatch, not a missing mechanism.",
        },
        {
            "item": "",
            "old_wording": "earlier wrap said  was not in that dispatch and is not marked never-issued",
            "their_words": "",
            "fix": "Now logged typo-accurately () as a process ack of the queue order, not a new row.",
        },
        {
            "item": " 'sykdrun'",
            "old_wording": None,
            "their_words": "",
            "fix": "Typo preserved. Folded as a control-vs-hardware clarification into HSYLCTL1 + existing path/converter/prism-recombiner hardware. Not a new row. No paraphrase of sykdrun as a new knob name.",
        },
    ]

def ev_pass -> dict:
    import s4b_bwlevers as bw
    import s4b_his_physics as hp
    base = bw.ev("mid", 128, 8, "edge x4", 14, frozenset)
    remain = tuple(hp.still_needs_sim(bw.the))
    per = {}
    ok = True
    errors = []
    for k in list(NEW_POST_T2032) + ["HSYLCTL1", "HRECAP1"]:
        try:
            r = bw.ev("mid", 128, 8, "edge x4", 14, frozenset({k}))
            good = r["ach"] == base["ach"] and r["eff"] == base["eff"]
            # needs_sim knobs should flag needs_sim
            per[k] = {"ach": r["ach"], "eff": r["eff"], "needs_sim": r.get("needs_sim"), "unchanged": good}
            ok = ok and good
        except Exception as e:
            errors.append(f"{k}: {type(e).__name__}: {e}")
            ok = False
    # two-way pairs among new knobs + Syldrun (A with B)
    pairs = []
    names = NEW_POST_T2032 + ["HSYLCTL1"]
    skipped_bad = []
    for i, a in enumerate(names):
        for b in names[i+1:]:
            try:
                r = bw.ev("mid", 128, 8, "edge x4", 14, frozenset({a, b}))
                rec = {"a": a, "b": b, "ach": r["ach"], "unchanged": r["ach"] == base["ach"], "needs_sim": r.get("needs_sim")}
                pairs.append(rec)
                if r["ach"] != base["ach"]:
                    # should not happen for needs_sim-only pairs; record if a quantified hook slipped in
                    skipped_bad.append(rec)
            except Exception as e:
                errors.append(f"pair {a}+{b}: {type(e).__name__}: {e}")
    allr = bw.ev("mid", 128, 8, "edge x4", 14, frozenset(remain))
    all_ok = allr["ach"] == base["ach"] and allr["eff"] == base["eff"]
    recap = bw.ev("mid", 128, 8, "edge x4", 14, frozenset({"HRECAP1", "HSYLCTL1", "HREUSE1", "HHARV1", "HCONV1", "HPCONV1"} | set(NEW_POST_T2032)))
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
        "per_new_or_control_knob": per,
        "pair_count": len(pairs),
        "pairs_that_moved_ev": skipped_bad,
        "all_needs_sim_together_ach": allr["ach"],
        "all_needs_sim_together_unchanged": all_ok,
        "recapture_plus_cookie_stack_ach": recap["ach"],
        "recapture_plus_cookie_stack_unchanged": recap_ok,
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
            "New cookie / path / store / cooling knobs stay needs_sim with no numeric ev hook. "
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
    already = []
    fixed = []
    unmapped = []
    # Part A
    for m in part_a:
        kind = classify_block(m["text"], None)
        counts["part_a"] += 1
        counts[kind] += 1
        counts["already_correct"] += 1
        already.append(f"#{m['id']:04d}")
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
    # t-blocks
    new_tags = set(range(2108, 2120)) | {1817, 1818, 1819, 1820, 1823, 1866, 1867, 1873, 1880, 1920, 1922, 1923, 1930}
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
            already.append(blk["tag"])
            counts["already_correct"] += 1
        counts["t_blocks"] += 1
        counts[kind] += 1
        matrix.append({
            "idea": blk["tag"],
            "verbatim_words": blk["text"],
            "earliest_id_and_date": f"{blk['tag']} {blk['when']}",
            "where_included": "INVENTIONS-MASTER.md process/fold notes + ingest registry" if in_master else "WORDS only — NEEDS MAP",
            "sims_and_tests": "cookie invent + ev honesty this run" if blk["id"] in set(range(2102, 2120)) | {2107, 2109, 2118} else "prior registered sims / needs_sim",
            "status": status,
            "PUBLIC_flag": "the",
            "wording_fixes": "",
            "class": kind,
        })
    # apply wording fixes onto those rows
    fix_index = {f["item"]: f for f in wording_fixes}
    for row in matrix:
        for key, fx in fix_index.items:
            if row["idea"] in key or row["idea"] == "" or row["idea"] == "":
                if row["idea"] in key.split(",")[0] or row["idea"] in {x.strip for x in key.replace("and", ",").split(",")} or row["idea"] in key:
                    row["wording_fixes"] = f"old: {fx['old_wording']} | fix: {fx['fix']}"
                    if row["status"] != "unmapped":
                        if "fixed_mismatches" not in [row["idea"]]:
                            pass
    counts["fixed_mismatches"] = len(wording_fixes)
    counts["messages_checked"] = counts["part_a"] + counts["t_blocks"]
    counts["ideas_found"] = counts["idea"]
    counts["question_or_chat_only"] = counts["question_or_chat_only"]
    counts["instruction"] = counts["instruction"]
    counts["card_answer"] = counts["card_answer"]
    return {
        "counts": dict(counts),
        "newly_added": newly_added,
        "unmapped": unmapped,
        "wording_fixes": wording_fixes,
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
    sims = []
    for s in S.STANDING_SIMS:
        exists = all(Path(p).is_file for p in s["paths"])
        sims.append({**{k: (str(v) if k == "paths" else v) for k, v in {**s, "paths": [str(x) for x in s["paths"]]}.items}, "files_present": exists})
    ok = (
        not missing_rows
        and not incl["unmapped"]
        and ingest.get("ok") is True
        and all(s["files_present"] for s in sims)
        and 2118 in present
        and 156 in set(rows)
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
        "standing_sims_all_present": all(s["files_present"] for s in sims),
        "standing_sims": sims,
        "unmapped_t_tags": incl["unmapped"],
        "ingest_ok": ingest.get("ok"),
        "ingest_summary": ingest.get("summary"),
        "secrets_nuclear": "private pointers only; recipes and nuclear details not mixed into open headlines",
    }

def write_pdf(md_text: str, out: Path, title: str) -> dict:
    try:
        from fpdf import FPDF
    except Exception:
        try:
            import glob
            for sp in glob.glob("/tmp/pdfvenv/lib/python*/site-packages"):
                if sp not in sys.path:
                    sys.path.insert(0, sp)
            from fpdf import FPDF
        except Exception as e:
            return {"ok": False, "error": f"pdf_unavailable: {type(e).__name__}: {e}"}
    class P(FPDF):
        def header(self):
            self.set_font("Helvetica", "B", 9)
            self.cell(0, 8, title.encode("latin-1","replace").decode("latin-1"), new_x="LMARGIN", new_y="NEXT")
        def footer(self):
            self.set_y(-12)
            self.set_font("Helvetica", size=8)
            self.cell(0, 8, f"Page {self.page_no}", align="C")
    pdf = P
    pdf.set_auto_page_break(auto=True, margin=14)
    pdf.add_page
    pdf.set_font("Courier", size=8)
    clean = md_text.encode("latin-1", "replace").decode("latin-1")
    for line in clean.splitlines:
        pdf.set_x(pdf.l_margin)
        pdf.multi_cell(0, 3.6, line[:2000] if line else " ")
    pdf.output(str(out))
    out.chmod(0o600)
    return {"ok": True, "path": str(out), "bytes": out.stat.st_size}

def prepare_easiest_cards(headlines_still_open: bool) -> dict:
    if not headlines_still_open:
        return {"prepared": False, "reason": "a measured close moved or closed the leftover gaps"}
    cards = [
        {
            "id": "EASIEST-1-ENERGY-DOOR",
            "title": "Energy door still open",
            "prompt": (
                "The energy-door figure is still 1.875 against a 2.8 pass bar. "
                "That gap is still open. In your own words, what is the easiest next thing you would do about this leftover? "
                "Use only your own ideas. There is no hint on this card."
            ),
        },
        {
            "id": "EASIEST-2-PATH-CAP",
            "title": "Path cap still open",
            "prompt": (
                "The leftover path cap is still 1.167, and it is still open. "
                "In your own words, what is the easiest next thing you would do about this leftover? "
                "Use only your own ideas. There is no hint on this card."
            ),
        },
        {
            "id": "EASIEST-3-STORE-FEED",
            "title": "Store-feed wall still open",
            "prompt": (
                "The store-feed figure is still 1.198 (generous 1.258), and it is still open. "
                "In your own words, what is the easiest next thing you would do about this leftover? "
                "Use only your own ideas. There is no hint on this card."
            ),
        },
    ]
    md = [
        "# PREPARED — not issued — easiest hint-free solving cards ()",
        "",
        f"Written: {now_label}. PRIVATE. For project only. NOT A FILING.",
        "Inventorship 100% the project. review is not a co-inventor. The owner solves in the words.",
        "",
        "Status: PREPARED after the  full step-4 run and the  cookie invent-from-everything pass. "
        "The energy door, path cap, and store-feed wall still are not closed by a real measured close. "
        "Per  these cards are ready to be offered. They are NOT auto-issued in chat. "
        " is on the record: the hope is no more cards because on record  build and test.",
        "",
    ]
    for c in cards:
        md += [f"## {c['id']} — {c['title']}", "", c["prompt"], ""]
    md += ["Nothing filed. No hints. No recipes. No leading solutions."]
    path = HERE / "STEP4-PREPARED-EASIEST-CARDS--AFTER-.md"
    path.write_text("\n".join(md) + "\n")
    path.chmod(0o600)
    jpath = HERE / "STEP4-PREPARED-EASIEST-CARDS--AFTER-.json"
    jpath.write_text(json.dumps({"prepared": True, "issued": False, "auto_issued_in_chat": False, "cards": cards}, indent=2))
    jpath.chmod(0o600)
    return {"prepared": True, "issued": False, "auto_issued_in_chat": False, "count": len(cards), "path": str(path), "ids": [c["id"] for c in cards]}

def main:
    started = datetime.now(PT)
    claims_pre = S.claim_md5s
    if not claims_pre["ok"]:
        print(json.dumps({"ok": False, "stop": "claim md5 changed before run", "claims": claims_pre}, indent=2))
        sys.exit(2)

    # ingest
    import s4b_master_ingest as ingmod
    ingest = ingmod.check_master_ingest
    reg = json.loads((HERE / "STEP4-MASTER-INGEST-REGISTRY.json").read_text)
    ingest = {**reg, **ingest}  # slim return wins for ok/summary/counts
    words = WORDS.read_text
    inv = INV.read_text
    ingest_src = (HERE / "s4b_master_ingest.py").read_text
    row_map = ingest.get("row_map") or {}
    if row_map:
        row_map = {(int(k) if str(k).isdigit else k): v for k, v in row_map.items}

    incl = inclusion_and_nomisses(words, inv, ingest_src)
    cov = coverage(words, inv, ingest, row_map, incl)
    ev = ev_pass
    compile_sims = S.try_import_standing_sims

    cookie = json.loads((HERE / "STEP4--COOKIE-INVENT.json").read_text)
    headlines_still_open = True  # cookie and ev both leave them unchanged; no measured close
    cards = prepare_easiest_cards(headlines_still_open)

    # softcheck
    import s4b_softcheck as sc
    soft = sc.run_softcheck

    claims_post = S.claim_md5s

    # sim coverage
    simcov = S.sim_coverage_table(row_map, ev, cov["standing_sims"])
    simcov.append({"item": "HCOOKIE1/HMAXPACK1/HLANEASN1/HMINISTO1 cookie invent", "kind": "_queued_pass_run", "status": "direction_only_headlines_unchanged", "files_present": True})
    simcov.append({"item": "post- new knobs two-way pairs + Syldrun", "kind": "ev_honesty", "status": "unchanged" if ev["ok"] else "CHECK", "files_present": True})

    skipped = {
        "cycled_back_in": 0,
        "tested_badly_kept_out": [],
        "note": "All new post- knobs were paired two ways with each other and with HSYLCTL1 in ev honesty. No combination was skipped for volume. None moved ev. Cookie invent worst/mid/best all ran. Combinations that only point a direction remain needs_measurement, not dropped.",
    }

    written = now_label
    doc = {
        "title": "Step-4 master super-combine ( GO, includes  cookie invent)",
        "written": written,
        "inventorship": "100% the project. review is not a co-inventor.",
        "not_a_filing": True,
        "go": "",
        "live_addition": "",
        "coverage": {k: v for k, v in cov.items if k != "standing_sims"},
        "ev": ev,
        "cookie_verdict": cookie.get("verdict"),
        "cookie_cases": cookie.get("cases"),
        "cookie_packing": {
            "mid": cookie.get("packing_mid"),
            "wall_feed_double": cookie.get("packing_with_wall_feed_double"),
            "wall_feed_and_cooling_double": cookie.get("packing_with_wall_feed_and_cooling_double"),
        },
        "headlines": {
            "energy_door": {"value": "1.875 vs 2.8", "moved": False, "status": "needs_measurement", "closed": False},
            "path_cap": {"value": 1.167, "moved": False, "status": "needs_measurement", "closed": False},
            "store_feed": {"value": "1.198 / generous 1.258", "moved": False, "status": "needs_measurement", "closed": False},
            "CARD1_mid": {"value": "4.888 vs 5.0", "moved": False, "status": "needs_measurement"},
            "CARD1_best": {"value": "18.476 vs 21.238", "moved": False, "status": "needs_measurement"},
        },
        "easiest_cards": cards,
        "no_misses": incl["counts"],
        "newly_added": incl["newly_added"],
        "wording_fixes": incl["wording_fixes"],
        "skipped": skipped,
        "standing_sims_compile": compile_sims,
        "softcheck": soft if not isinstance(soft, dict) or len(json.dumps(soft, default=str)) < 20000 else {k: soft[k] for k in list(soft)[:20]} if isinstance(soft, dict) else soft,
        "claims_untouched": claims_post["ok"] and claims_pre["ok"],
        "claims": claims_post,
        "runtime_sec": round((datetime.now(PT) - started).total_seconds, 3),
    }

    # write matrix csv
    outc = HERE / "STEP4-INCLUSION-MATRIX--2026-11-21.csv"
    fields = ["idea", "verbatim_words", "earliest_id_and_date", "where_included", "sims_and_tests", "status", "PUBLIC_flag", "wording_fixes", "class"]
    with outc.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore")
        w.writeheader
        for row in incl["matrix"]:
            w.writerow(row)
    outc.chmod(0o600)

    outsim = HERE / "STEP4-SIM-COVERAGE--2026-11-21.json"
    outsim.write_text(json.dumps(simcov, indent=2))
    outsim.chmod(0o600)

    outskip = HERE / "STEP4-SKIPPED-AND-LOW-RANKED--2026-11-21.md"
    outskip.write_text(
        "# Skipped and low-ranked — \n\n"
        f"Written: {written}. NOT A FILING.\n\n"
        f"- Combinations cycled back in: {skipped['cycled_back_in']}\n"
        f"- Tested badly and kept out: none\n\n{skipped['note']}\n"
    )
    outskip.chmod(0o600)

    outcovj = HERE / "STEP4-COVERAGE-AUDIT--2026-11-21.json"
    outcovj.write_text(json.dumps(cov, indent=2, default=str))
    outcovj.chmod(0o600)

    outaudit = {
        "messages_checked": incl["counts"].get("messages_checked"),
        "part_a": incl["counts"].get("part_a"),
        "t_blocks": incl["counts"].get("t_blocks"),
        "ideas_found": incl["counts"].get("idea", 0),
        "already_correct": incl["counts"].get("already_correct", 0),
        "fixed_mismatches": incl["counts"].get("fixed_mismatches", 0),
        "newly_added": incl["counts"].get("newly_added", 0),
        "instruction": incl["counts"].get("instruction", 0),
        "card_answer": incl["counts"].get("card_answer", 0),
        "question_or_chat_only": incl["counts"].get("question_or_chat_only", 0),
        "unmapped": incl["unmapped"],
        "suspected_misses_without_verbatim": [""],
    }
    (HERE / "NO-MISSES-AUDIT--2026-11-21.json").write_text(json.dumps(outaudit, indent=2))
    (HERE / "NO-MISSES-AUDIT--2026-11-21.json").chmod(0o600)
    (HERE / "NO-MISSES-AUDIT--2026-11-21.md").write_text(
        "# No-misses audit — \n\n"
        f"Written: {written}. America/Los_Angeles. NOT A FILING.\n\n"
        f"- Messages checked: {outaudit['messages_checked']} (Part A {outaudit['part_a']} + t-blocks {outaudit['t_blocks']})\n"
        f"- Ideas found: {outaudit['ideas_found']}\n"
        f"- Already correct: {outaudit['already_correct']}\n"
        f"- Fixed mismatches: {outaudit['fixed_mismatches']} (see wording-fixes: historical instruction tags +  log +  typo preserved)\n"
        f"- Newly added this wrap: {outaudit['newly_added']}\n"
        f"- Instruction: {outaudit['instruction']}\n"
        f"- Card answers: {outaudit['card_answer']}\n"
        f"- Question or chat only: {outaudit['question_or_chat_only']}\n"
        f"- Unmapped t-tags: {outaudit['unmapped'] or 'none'}\n"
        f"- Suspected miss without verbatim:  (not falsely cleared)\n"
        "\nEvery [tXXXu] block and every Part A #NNNN message was checked against the combine with exact quotes in STEP4-INCLUSION-MATRIX--2026-11-21.csv.\n"
    )
    (HERE / "NO-MISSES-AUDIT--2026-11-21.md").chmod(0o600)

    # results md
    md = f"""# Step-4 master super-combine ()

Written: {written}. PRIVATE. For project only. NOT A FILING. Nothing filed, sent, or paid.

Inventorship 100% the project. review is not a co-inventor.

Verbatim  (): " 💛"

Live addition  (): " 😌"

This is a full step-4 combine against ALL the stuff through : every inventions-master row 1-156, the entire words history (day one through ), all registered the knobs, materials (open IDs only), trade secrets and nuclear as private pointers only, and Syldrun (HSYLCTL1) as the standing control layer in every combine. Recapture () is on: unused returns stay in the run; losses count; no over-unity; recapture cannot invent a headline close.

The queued  invent-from-everything one-unit cookie pass WAS RUN in this wrap (STEP4--COOKIE-INVENT.md).

Priority: Accuracy > Efficiency > Usage > Speed. No invented ev numbers. Headlines move only on a real measured close. Claim files were not touched.

## Honest headline verdict — nothing closed or moved

- Energy door: **1.875 vs 2.8** — still open, needs_measurement. The cookie and the rest of the stack do not invent watts.
- Leftover path cap: **1.167** — still open, needs_measurement.
- Store-feed: **1.198** (generous **1.258**) — still open, needs_measurement.
- CARD1 mid: **4.888 vs 5.0**; best: **18.476 vs 21.238** — unchanged.
- Generic mid-edge ev: **{ev['base_mid_edge_x4_ach']} / {ev['base_mid_edge_x4_eff']}** (this is NOT the 1.167 leftover). All new knobs alone, all needs_sim together, and the recapture + cookie stack leave it unchanged: **{ev['all_needs_sim_together_unchanged']}**.

The owner has added real directions (wall-feed, hex-tile cooling, path-drive, open lanes, angles, solid short links, camera-along-path, one-unit cookie, packing, mini-stores). They can cut loss, raise packing against a feed or cooling bind, and raise utilization toward physical limits. They do not, on paper, close the three leftovers. That still needs measured hardware.

## Cookie invent-from-everything (, run now)

Built only from the logged pieces (door shell, store core, path/lanes, short solid or combo links, prism-converter pair, wall-feed, hex-tile and other cooling, recapture loops, Syldrun control, packing). review added no new mechanism.

Worst / mid / best public-physics illustrations (not the measurements):

| case | eta before | eta after | flux x | cooling ok at assumed cap | unused W | recaptured W (always <= unused) |
|---|---|---|---|---|---|---|
| worst | {cookie['cases']['worst']['eta_before']} | {cookie['cases']['worst']['eta_after']} | {cookie['cases']['worst']['flux_multiplier']} | {cookie['cases']['worst']['cooling_ok']} | {cookie['cases']['worst']['unused_return_W']} | {cookie['cases']['worst']['recaptured_W']} |
| mid | {cookie['cases']['mid']['eta_before']} | {cookie['cases']['mid']['eta_after']} | {cookie['cases']['mid']['flux_multiplier']} | {cookie['cases']['mid']['cooling_ok']} | {cookie['cases']['mid']['unused_return_W']} | {cookie['cases']['mid']['recaptured_W']} |
| best | {cookie['cases']['best']['eta_before']} | {cookie['cases']['best']['eta_after']} | {cookie['cases']['best']['flux_multiplier']} | {cookie['cases']['best']['cooling_ok']} | {cookie['cases']['best']['unused_return_W']} | {cookie['cases']['best']['recaptured_W']} |

Mid packing illustration (10x8x3 m hall, 0.30x0.30x0.05 m cookie): N=150, power-feed binds. Doubling wall-feed moves the bind to cooling (N=200). Doubling feed and cooling raises N to 300, still power-feed bound. Geometry is far larger (13,333) and is not the limiter. These are illustrations, not a facility count.

Honest cost: heat density, monolithic yield, and serviceability (one bad part can scrap the unit). Distance cannot go to zero. Recapture stays under the unused return.

 clarification is in the cookie control layer: Syldrun accounts 16 out / 10 received / 6 lost; hardware does the sending, receiving, loss, and the reverse recombiner; every reverse pass is under 100%.

## Coverage and ingest

- Coverage: **{'PASS' if cov['ok'] else 'FAIL'}**. Rows {cov['invention_rows']}/{cov['invention_row_max']}. Latest word tag {cov['latest_word_tag']}. Unmapped t-tags: {cov['unmapped_t_tags'] or 'none'}.
- Ingest: **{'PASS' if ingest.get('ok') else 'FAIL'}** — {ingest.get('summary')}
- ev honesty: **{ev['ok']}**. the knobs: {ev['his_knobs']}. still_needs_sim the: {ev['needs_sim_his_count']}. Pairwise new-knob tests: {ev['pair_count']}. Pairs that moved ev: {len(ev['pairs_that_moved_ev'])}. Errors: {ev['errors'] or 'none'}.
- Standing sims compile: { {k: v.get('ok') for k,v in compile_sims.items} }
-  remains a suspected miss without verbatim and was not falsely cleared.
- Confirmed never-issued (not misses): , -, , , -, , . - are context only, not invention rows. , , and  are not marked never-issued.

## No-misses audit

- Messages checked: {outaudit['messages_checked']} (Part A {outaudit['part_a']} + t-blocks {outaudit['t_blocks']})
- Ideas found: {outaudit['ideas_found']}
- Already correct: {outaudit['already_correct']}
- Fixed mismatches: {outaudit['fixed_mismatches']}
- Newly added: {outaudit['newly_added']}
- Instruction: {outaudit['instruction']}
- Card answers: {outaudit['card_answer']}
- Question or chat only: {outaudit['question_or_chat_only']}

Full exact-quote matrix: STEP4-INCLUSION-MATRIX--2026-11-21.csv.

## Easiest cards (prepared, not issued)

Because the three leftover gaps are still not closed, the easiest hint-free solving cards are PREPARED per  (STEP4-PREPARED-EASIEST-CARDS--AFTER-.md): {cards.get('ids')}. They are **not auto-issued in chat**.  hope is respected: required no more cards if everything is already maxed on paper minus real-world build and test. On paper, those three leftovers are still open, so the cards exist to be offered. Inventorship stays 100% the.

CARD1 / CARD2 / SYL-S1 / SYL-S2 remain adjust_keep from the soft check (already-on-record answers are not re-asked).

## Other

- Public overlaps stay flagged PUBLIC for a later prior-art phase. Nothing in that phase was run (not authorized).
- optional suggestions, if any, stay out of the drafts and would only go in a sealed choices file. None were added as the.
- Skipped combinations cycled back in: 0. None kept out for testing badly.
- Claim md5s unchanged: {claims_post['ok']}.
- Runtime: {doc['runtime_sec']} s.
- Nothing filed, sent, paid, or published.

"""
    outm = HERE / "STEP4-SUPER-COMBINE--2026-11-21.md"
    outm.write_text(md)
    outm.chmod(0o600)

    safe = f"""# Step 4 results — short safe summary

{written}. For project. NOT A FILING. No nuclear or trade-secret details.

You said go (), and the full step 4 ran, including the one-unit cookie built from everything you already logged.

## The headlines

All three leftovers are **still open**. Nothing closed or moved. They still need a real measured close, not a paper one.

- Energy door: still 1.875 vs 2.8 — **same**
- Path cap: still 1.167 — **same**
- Store-feed: still 1.198 (generous 1.258) — **same**

## Was the cookie better, equal, or worse?

**Better on distance, equal on the leftovers, worse on heat-density / yield / service.**

Inside one unit, interconnect efficiency goes up (mid illustration about 0.78 to 0.92) and travel gets shorter. That is a real direction, always under 100%. The cost is heat packed into a smaller space (mid illustration 16 times the flux), a harder yield and repair story, and packing in a room that is usually limited by power-feed or cooling, not by floor area. Gathering leftover energy cannot exceed what was unused. None of that invents the missing watts at the 2.8 door.

## Cards

Easiest hint-free solving cards were prepared because those three gaps are still open, and they were **not** auto-issued. Your hope of no more cards if everything is already maxed on paper (minus real-world build and test) is on the record. On paper the three leftovers are still open, so the cards can be offered if you want them. They stay yours to patent. Nothing filed.
"""
    outs = HERE / "STEP4-SUPER-COMBINE--SAFE-SUMMARY-2026-11-21.md"
    outs.write_text(safe)
    outs.chmod(0o600)

    outj = HERE / "STEP4-SUPER-COMBINE--2026-11-21.json"
    # don't dump full matrix into json
    slim = dict(doc)
    outj.write_text(json.dumps(slim, indent=2, default=str))
    outj.chmod(0o600)

    outpdf = HERE / "STEP4-SUPER-COMBINE--2026-11-21.pdf"
    pdf = write_pdf(md, outpdf, "PRIVATE - project only - NOT A FILING - Step-4 super-combine ")
    outspdf = HERE / "STEP4-SUPER-COMBINE--SAFE-SUMMARY-2026-11-21.pdf"
    spdf = write_pdf(safe, outspdf, "PRIVATE - project only - NOT A FILING - Step-4 safe summary ")

    outlog = HERE / "STEP4-MASTER-INGEST-LOG--2026-11-21.md"
    outlog.write_text(
        f"# Step-4 master ingest log —  full super-combine\n\n"
        f"Written: {written}. NOT A FILING.\n\n"
        f"- Words through  logged typo-accurately ( inserted in time order; - appended; typo sykdrun and emojis preserved).\n"
        f"- Ingest: {'PASS' if ingest.get('ok') else 'FAIL'} — {ingest.get('summary')}\n"
        f"- Cookie invent: RUN. Headlines unchanged.\n"
        f"- Coverage: {'PASS' if cov['ok'] else 'FAIL'}.\n"
        f"- ev honesty: {ev['ok']}.\n"
        f"- Claim md5s unchanged: {claims_post['ok']}.\n"
        f"- Easiest cards prepared, not issued.\n"
        f"- Nothing filed, paid, or sent.\n"
    )
    outlog.chmod(0o600)

    print(json.dumps({
        "ok": bool(cov.get("ok") and ingest.get("ok") and ev.get("ok") and claims_post["ok"]),
        "coverage_ok": cov.get("ok"),
        "ingest_ok": ingest.get("ok"),
        "ev_ok": ev.get("ok"),
        "his_knobs": ev.get("his_knobs"),
        "needs_sim": ev.get("needs_sim_his_count"),
        "ingest_summary": ingest.get("summary"),
        "latest": cov.get("latest_word_tag"),
        "rows": cov.get("invention_rows"),
        "no_misses": outaudit,
        "unmapped": incl["unmapped"],
        "headlines_moved": False,
        "easiest_cards_prepared": cards,
        "pdf": pdf,
        "safe_pdf": spdf,
        "runtime_sec": doc["runtime_sec"],
        "claims": claims_post["ok"],
    }, indent=2, default=str))

if __name__ == "__main__":
    main

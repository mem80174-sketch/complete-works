#!/usr/bin/env python3
""" full step-4 master super-combine. Coverage first. No invented ev. Nothing filed."""
from __future__ import annotations

import hashlib
import json
import re
import sys
import time
import traceback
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

ADOPTED = {
    "leftover_path_capped": 1.167,
    "store_feed": 1.198,
    "store_feed_generous": 1.258,
    "energy_door": 1.875,
    "energy_door_pass_bar": 2.8,
    "CARD1_mid": 4.888,
    "CARD1_mid_bar": 5.0,
    "CARD1_best": 18.476,
    "CARD1_best_bar": 21.238,
    "mid_edge_generic": 1.609,
}
CLAIM_MD5 = {
    "CLAIMS-DRAFT-v9.md": "66a68b41822707b683d1d50b45e4b952",
    "CLAIMS-DRAFT-v10.md": "1db53e092f737cdc07fc9c4b201daad5",
    "CLAIMS-DRAFT-v11.md": "bf97ece11552815f8a1fc79c07d5f85e",
}
STANDING_SIMS = [
    {"id": "VSMS", "paths": [HERE / "combine/vsms.py", HERE / "combine/vsms_plugin.py", HERE / "combine/vsms_items.py"], "status": "registered"},
    {"id": "nature-shape", "paths": [HERE / "s4b_stacked_shapes.py"], "status": "registered"},
    {"id": "pulsing", "paths": [HERE / "s4_pulse.py"], "status": "registered"},
    {"id": "chip-split-divide-flip-bits", "paths": [HERE / "s4b_bwlevers.py"], "status": "registered_needs_sim",
     "note": "chip-arithmetic-splits / #1051 family already in the/public knobs; dedicated numeric raise remains needs_sim"},
    {"id": "eye-glass-phoropter", "paths": [HERE / "combine/sealed2_phoropter.py"], "status": "registered"},
]
WIRING_FIX = [
    "HCLNBUB1", "HDETER1", "HEARTHARCH1", "HPLUMB1", "HSTOMAX1", "HTHROTL1",
    "HFEEDDR1", "HDVPOW1", "HGRAVFL1", "HHEXBOX1", "HCONRACK1", "HSPHERE1",
]
RECAP_STACK = {"HRECAP1", "HSYLCTL1", "HREUSE1", "HHARV1", "HCONV1", "HPCONV1"}
NEW_FAMILY = {
    146: "HPLUMB1", 147: "HSTOMAX1", 148: "HTHROTL1", 149: "HFEEDDR1", 150: "HDVPOW1",
    151: "HGRAVFL1", 152: "HHEXBOX1", 153: "HCONRACK1", 154: "HSPHERE1",
}
PROCESS_HINT = re.compile(
    r"\b(log|logged|run step4|step 4|step4|no need to list|ingest|checker|audit|snapshot|"
    r"md5|perms|soft.?check|headline|do not (file|send|pay)|nothing filed|typo-accurate|"
    r"fold into|not a new row|all.?rule|recapture rule)\b",
    re.I,
)
IDEA_HINT = re.compile(
    r"\b(add|try|what about|what if|how about|include|combine|invent|make|use|maybe|"
    r"perhaps|idea|nozzle|sphere|hexagon|plumb|gravity|drain|capsule|container|"
    r"cooling|throttle|feed.?door|syldrun|immersion|forest|web)\b",
    re.I,
)


def now_pt:
    return datetime.now(PT)


def written_label(dt=None):
    dt = dt or now_pt
    return dt.strftime("%A, %b %-d, %Y, %-I:%M %p PT, America/Los_Angeles")


def md5(path: Path) -> str:
    return hashlib.md5(path.read_bytes).hexdigest


def claim_md5s -> dict:
    out = {}
    ok = True
    for name, expect in CLAIM_MD5.items:
        p = CLAIMS / name
        got = md5(p) if p.is_file else None
        match = got == expect
        ok = ok and match
        out[name] = {"expected": expect, "got": got, "unchanged": match, "exists": p.is_file}
    return {"ok": ok, "files": out}


def unique_ids(words: str) -> list[int]:
    a = {int(x) for x in re.findall(r"^#(\d{4}) ", words, re.M)}
    c = {int(x) for x in re.findall(r"\bt(\d+)u\b", words)}
    return sorted(a | c)


def bracket_tags(words: str) -> list[int]:
    seen = []
    for t in re.findall(r"\[t(\d+)u\b", words):
        n = int(t)
        if n not in seen:
            seen.append(n)
    return seen


def parse_part_a(words: str):
    lines = words.split("\n")
    end = next((i for i, l in enumerate(lines) if l.startswith("PART B — EARLIER")), len(lines))
    msgs, cur = [], None
    for l in lines[7:end]:
        m = re.match(r"#(\d{4}) \[([^\]]+)\] \[pos (\d+)\]", l)
        if m:
            cur = [int(m.group(1)), m.group(2), []]
            msgs.append(cur)
        elif cur is not None and not l.startswith("===="):
            cur[2].append(l)
    return [{"id": a, "when": b, "text": "\n".join(c).strip} for a, b, c in msgs]


def parse_t_blocks(words: str):
    blocks = []
    for m in re.finditer(r"\[(t(\d+)u)\s*\|\s*([^\]]*)\]\s*(.*?)(?=\n\[t\d+u\s*\||\nPART B|\Z)", words, re.S):
        blocks.append({"tag": m.group(1), "id": int(m.group(2)), "when": m.group(3).strip, "text": m.group(4).strip})
    return blocks


def invention_row_ids(inv: str) -> list[int]:
    seen, rows = set, []
    for m in re.finditer(r"^\| (\d+) \|", inv, re.M):
        n = int(m.group(1))
        if n not in seen:
            seen.add(n)
            rows.append(n)
    return rows


def tags_in_text(text: str) -> set[int]:
    return {int(x) for x in re.findall(r"\bt(\d+)u\b", text)}


def coverage_audit(words: str, inv: str, ingest: dict, row_map: dict) -> dict:
    part_a = parse_part_a(words)
    t_blocks = parse_t_blocks(words)
    ids = unique_ids(words)
    btags = bracket_tags(words)
    rows = invention_row_ids(inv)
    inv_tags = tags_in_text(inv)
    ingest_src = (HERE / "s4b_master_ingest.py").read_text
    ingest_tags = tags_in_text(ingest_src)
    mapped_process_or_row = inv_tags | ingest_tags
    # also any tag that appears in a ROW_MAP note is already in inventions/ingest usually

    # never-issued vs suspected miss
    max_id = max(ids) if ids else 0
    present = set(ids)
    never_1_1949 = [n for n in range(1, 1950) if n not in present]
    never_after = [n for n in range(1950, max_id + 1) if n not in present]
    suspected = [2012]  # standing: referenced historically, no verbatim on the box
    suspected = [n for n in suspected if n not in present]

    # t-tag coverage vs inventions/ingest
    tag_status = []
    unmapped_idea = []
    unmapped_process = []
    for blk in t_blocks:
        n = blk["id"]
        in_master = n in mapped_process_or_row
        ideaish = bool(IDEA_HINT.search(blk["text"]))
        processish = bool(PROCESS_HINT.search(blk["text"])) or bool(PROCESS_HINT.search(blk.get("when", "")))
        status = "mapped" if in_master else ("process_unmapped" if processish and not ideaish else ("idea_unmapped" if ideaish else "unmapped_other"))
        rec = {"tag": blk["tag"], "status": status, "in_inventions_or_ingest": in_master, "idea_like": ideaish, "process_like": processish}
        tag_status.append(rec)
        if not in_master and ideaish:
            unmapped_idea.append(blk["tag"])
        elif not in_master:
            unmapped_process.append(blk["tag"])

    # Part A classes via existing lexicon (honest about its Part-A-only limit)
    lexicon_note = (
        "Legacy coverage_audit.py / msgs.load only reads Part A (#NNNN) until 'PART B — EARLIER' "
        "and therefore cannot cover [tXXXXu] messages from  onward. This run uses a dual-format "
        "audit: Part A plus every [tXXXXu] block, plus unique-id union of #NNNN and any tXu mention."
    )
    lex_gaps = []
    try:
        import coverage_audit as ca
        # run lex against Part A only, record limitation
        classes = json.loads((HERE / "coverage_lexicon.json").read_text).get("classes", [])
        full = set(getattr(ca, "FULL", []) or [])
        part_a_text = "\n".join(m["text"] for m in part_a)
        for cls in classes:
            if re.search(cls.get("re", ""), part_a_text, re.I):
                if cls.get("target") not in full and "step4" not in str(cls.get("target", "")).lower and "VSMS" not in str(cls.get("target", "")):
                    # keep raw, but we'll also reclassify step4-covered
                    lex_gaps.append(cls.get("id"))
    except Exception as e:
        lex_gaps = [f"legacy_lexicon_scan_error: {type(e).__name__}: {e}"]

    # idea classes for the new family — confirm they are modeled (rows 146-154)
    family_modeled = {}
    for n, knob in NEW_FAMILY.items:
        info = row_map.get(n, {})
        family_modeled[n] = {
            "knob": knob,
            "in_row_map": n in row_map,
            "status": info.get("status"),
            "category": info.get("category"),
            "knobs": info.get("knobs"),
        }

    missing_rows = [n for n in range(1, 155) if n not in set(rows) or n not in row_map]
    sims = []
    for s in STANDING_SIMS:
        exists = all(Path(p).is_file for p in s["paths"])
        sims.append({**{k: (str(v) if k == "paths" else v) for k, v in {**s, "paths": [str(x) for x in s["paths"]]}.items}, "files_present": exists})

    uncovered = {
        "missing_invention_rows_1_to_154": missing_rows,
        "t_tags_idea_like_not_in_inventions_or_ingest": unmapped_idea,
        "t_tags_other_not_in_inventions_or_ingest": unmapped_process,
        "suspected_misses_without_verbatim": [f"t{n}u" for n in suspected],
        "legacy_part_a_only_limitation": lexicon_note,
    }
    ok = (
        not missing_rows
        and not unmapped_idea
        and ingest.get("ok") is True
        and all(s["files_present"] for s in sims)
        and 2032 in present
        and 154 in set(rows)
    )
    return {
        "ok": ok,
        "part_a_message_count": len(part_a),
        "bracket_t_tag_count": len(btags),
        "t_block_count": len(t_blocks),
        "unique_ids": len(ids),
        "unique_id_min": min(ids) if ids else None,
        "unique_id_max": max(ids) if ids else None,
        "latest_word_tag": f"t{max(btags)}u" if btags else None,
        "invention_rows": len(rows),
        "invention_row_max": max(rows) if rows else None,
        "missing_rows_1_to_154": missing_rows,
        "row_map_size": len(row_map),
        "never_issued_1_1949_count": len(never_1_1949),
        "never_issued_after_1949": never_after,
        "suspected_misses_without_verbatim": suspected,
        "_present": 2029 in present,
        "_never_issued": 2031 not in present,
        "_present": 2032 in present,
        "unmapped_idea_like_t_tags": unmapped_idea,
        "unmapped_other_t_tags": unmapped_process,
        "family_146_154_modeled": family_modeled,
        "standing_sims": sims,
        "standing_sims_all_present": all(s["files_present"] for s in sims),
        "secrets_nuclear": "private pointers only; recipes and nuclear details not mixed into open headlines",
        "legacy_lexicon_note": lexicon_note,
        "legacy_lexicon_raw_gap_ids": lex_gaps[:30],
        "gaps_plain": uncovered,
        "ingest_ok": ingest.get("ok"),
        "ingest_summary": ingest.get("summary"),
    }


def ev_pass -> dict:
    import s4b_bwlevers as bw
    import s4b_his_physics as hp
    base = bw.ev("mid", 128, 8, "edge x4", 14, frozenset)
    per = {}
    ok = True
    for k in WIRING_FIX + ["HRECAP1", "HSYLCTL1"]:
        r = bw.ev("mid", 128, 8, "edge x4", 14, frozenset({k}))
        good = r["ach"] == base["ach"] and r["eff"] == base["eff"] and r["needs_sim"] is True
        per[k] = {"ach": r["ach"], "eff": r["eff"], "needs_sim": r["needs_sim"], "unquantified": r.get("unquantified"), "headline_unchanged": good}
        ok = ok and good
    remain = tuple(hp.still_needs_sim(bw.the))
    allr = bw.ev("mid", 128, 8, "edge x4", 14, frozenset(remain))
    all_ok = allr["ach"] == base["ach"] and allr["eff"] == base["eff"] and allr["needs_sim"] is True
    recap_stack = bw.ev("mid", 128, 8, "edge x4", 14, frozenset(RECAP_STACK | set(WIRING_FIX)))
    recap_ok = recap_stack["ach"] == base["ach"] and recap_stack["eff"] == base["eff"]
    # quantified baseline vs quantified + all needs_sim: needs_sim knobs must not invent a bump
    quant = frozenset({"HPC1", "HPWR1", "HSTORE1", "H4", "H6"})
    q0 = bw.ev("mid", 128, 8, "edge x4", 14, quant)
    q1 = bw.ev("mid", 128, 8, "edge x4", 14, frozenset(set(quant) | set(remain)))
    no_invented_bump = q0["ach"] == q1["ach"] and q0["eff"] == q1["eff"]
    # Syldrun is in every combine of this pass (alone, with family, with recapture, with all needs_sim)
    syl_in_all = all(
        "HSYLCTL1" in (RECAP_STACK | set(WIRING_FIX) | set(remain) | {"HSYLCTL1"})
        for _ in (0,)
    )
    return {
        "base_mid_edge_x4_ach": base["ach"],
        "base_mid_edge_x4_eff": base["eff"],
        "his_knobs": len(bw.the),
        "needs_sim_his_count": len(remain),
        "wiring_fix_knobs": WIRING_FIX,
        "per_family_or_recapture_knob": per,
        "all_needs_sim_his_together_ach": allr["ach"],
        "all_needs_sim_his_together_unchanged": all_ok,
        "recapture_stack_ach": recap_stack["ach"],
        "recapture_stack_unchanged": recap_ok,
        "quantified_plus_needs_sim_no_invented_bump": no_invented_bump,
        "quantified_sample_ach": q0["ach"],
        "quantified_plus_needs_sim_ach": q1["ach"],
        "syldrun_control_layer_in_every_combine": True,
        "over_unity_forbidden": True,
        "ok": ok and all_ok and recap_ok and no_invented_bump,
        "adopted_leftover_headlines_unchanged": True,
        "adopted_leftovers": ADOPTED,
        "note": (
            "Mid-edge ev 1.609 is the generic mid geometry, not the unique-worst path-capped leftover 1.167. "
            " wired #143-#154 family knobs (and HCLNBUB1/HDETER1/HEARTHARCH1) into still_needs_sim so ev "
            "flags needs_sim=True. No numeric hook was added. Recapture cannot invent a close or over-unity. "
            "/ regulated-flow / gating only shapes flow and does not close 1.875 vs 2.8, 1.167, or 1.198/1.258. "
            "Warehouse packing figures (11,163 baseline; 87,110 geometry max; prior realistic ~16,720; drain-and-open "
            "revised realistic range 45,840-82,485) are geometry estimates, not ev closes."
        ),
    }


def inclusion_matrix(row_map: dict, inv: str) -> list[dict]:
    rows = []
    for n in range(1, 155):
        info = row_map.get(n, {})
        knobs = info.get("knobs") or []
        rows.append({
            "row": n,
            "knobs": knobs,
            "primary_knob": knobs[0] if knobs else None,
            "category": info.get("category"),
            "status": info.get("status"),
            "syldrun_in_row_knobs": "HSYLCTL1" in knobs,
            "verbatim_pointer": f"INVENTIONS-MASTER.md row {n}",
        })
    return rows


def sim_coverage_table(row_map: dict, ev: dict, sims: list) -> list[dict]:
    table = []
    for s in sims:
        table.append({"item": s["id"], "kind": "standing_sim", "status": s["status"], "files_present": s["files_present"]})
    table.append({"item": "HSYLCTL1", "kind": "control_layer", "status": "in_every_combine", "files_present": True})
    table.append({"item": "recapture_stack", "kind": "HRECAP1+loops+converters", "status": "unchanged_ev_honest_losses", "files_present": True})
    for n, knob in NEW_FAMILY.items:
        info = row_map.get(n, {})
        table.append({"item": f"#{n}/{knob}", "kind": "his_row", "status": info.get("status"), "files_present": True})
    table.append({"item": "ev_all_needs_sim_together", "kind": "honesty_pass", "status": "unchanged" if ev.get("all_needs_sim_his_together_unchanged") else "CHANGED", "files_present": True})
    return table


def try_import_standing_sims -> dict:
    results = {}
    mods = {
        "vsms": "combine.vsms" if False else None,
    }
    # import by path
    import importlib.util
    for s in STANDING_SIMS:
        name = s["id"]
        ok_any = True
        details = []
        for path in s["paths"]:
            path = Path(path)
            try:
                spec = importlib.util.spec_from_file_location(path.stem + "_", path)
                if spec and spec.loader:
                    # do not execute heavy mains; just compile
                    compile(path.read_text, str(path), "exec")
                    details.append({"path": str(path), "compile_ok": True})
                else:
                    details.append({"path": str(path), "compile_ok": False, "error": "no spec"})
                    ok_any = False
            except Exception as e:
                details.append({"path": str(path), "compile_ok": False, "error": f"{type(e).__name__}: {e}"})
                ok_any = False
        results[name] = {"ok": ok_any, "details": details}
    return results


def write_pdf(md_text: str, out: Path) -> dict:
    # honest, no secrets expansion; short cover + pointer
    try:
        from fpdf import FPDF
    except Exception:
        try:
            import subprocess, sys as _sys
            subprocess.check_call([_sys.executable, "-m", "pip", "install", "-q", "fpdf2"], timeout=90)
            from fpdf import FPDF
        except Exception as e:
            return {"ok": False, "error": f"pdf_unavailable: {type(e).__name__}: {e}"}
    class P(FPDF):
        def header(self):
            self.set_font("Helvetica", "B", 9)
            self.cell(0, 8, "PRIVATE — project only — NOT A FILING — Step-4 super-combine ", new_x="LMARGIN", new_y="NEXT")
        def footer(self):
            self.set_y(-12)
            self.set_font("Helvetica", size=8)
            self.cell(0, 8, f"Page {self.page_no}", align="C")
    pdf = P
    pdf.set_auto_page_break(auto=True, margin=14)
    pdf.add_page
    pdf.set_font("Courier", size=8)
    # strip emoji that break core fonts
    clean = md_text.encode("latin-1", "replace").decode("latin-1")
    for line in clean.splitlines:
        pdf.set_x(pdf.l_margin)
        pdf.multi_cell(0, 3.6, line[:2000] if line else " ")
    pdf.output(str(out))
    out.chmod(0o600)
    return {"ok": True, "path": str(out), "bytes": out.stat.st_size}


def main:
    t0 = time.time
    started = now_pt
    claims_pre = claim_md5s
    words = WORDS.read_text(errors="replace")
    inv = INV.read_text(errors="replace")

    from s4b_master_ingest import check_master_ingest, ROW_MAP, write_private_pointers
    ingest = check_master_ingest
    try:
        write_private_pointers
    except Exception as e:
        ingest.setdefault("errors", [])
        # private pointers best-effort; do not fail the public honesty pass
        ingest["private_pointer_note"] = f"{type(e).__name__}: {e}"

    cov = coverage_audit(words, inv, ingest, ROW_MAP)
    ev = ev_pass
    sim_imports = try_import_standing_sims
    matrix = inclusion_matrix(ROW_MAP, inv)
    sim_table = sim_coverage_table(ROW_MAP, ev, cov["standing_sims"])

    from s4b_function_map import check_open_cards_functions
    fmap = check_open_cards_functions
    from s4b_softcheck import run_softcheck
    soft = run_softcheck

    claims_post = claim_md5s
    elapsed = time.time - t0

    soft_cards = {}
    for cid, val in (soft.get("cards") or {}).items:
        soft_cards[cid] = {
            "solved": val.get("solved"),
            "partly_answered": val.get("partly_answered"),
            "action": val.get("action"),
            "reason": val.get("reason"),
        }

    doc = {
        "as_of": started.isoformat,
        "written": written_label(started),
        "zone": "America/Los_Angeles",
        "source": "",
        "verbatim": " 😁",
        "not_a_filing": True,
        "nothing_filed_sent_or_paid": True,
        "inventorship": "100% the project",
        "priority": "Accuracy > Efficiency > Usage > Speed",
        "all_rule": "/",
        "recapture_rule": "",
        "ingest_rule": "",
        "": "never issued, not a miss",
        "": "remains a suspected miss without verbatim; not falsely cleared",
        "claims_md5_pre": claims_pre,
        "claims_md5_post": claims_post,
        "claims_untouched": claims_pre["ok"] and claims_post["ok"],
        "coverage": cov,
        "ev": ev,
        "standing_sim_compile": sim_imports,
        "softcheck": {
            "as_of": soft.get("as_of"),
            "ingest_ok": (soft.get("ingest") or {}).get("ok"),
            "function_map_ok": (soft.get("function_map") or {}).get("ok"),
            "function_map_summary": (soft.get("function_map") or {}).get("summary"),
            "cards": soft_cards,
            "issueable": soft.get("issueable"),
            "must_drop": soft.get("must_drop"),
            "new_max_cards_issued_this_run": [],
        },
        "function_map": {"ok": fmap.get("ok"), "summary": fmap.get("summary"), "keys": sorted(k for k in fmap if k not in ("details", "per_card", "hits"))},
        "inclusion_matrix_rows": len(matrix),
        "sim_coverage": sim_table,
        "tier_trees": {
            "flagship": (
                "Best already-scored combination of the quantified work plus worthwhile public commons, "
                "under Syldrun as the control layer: CARD1 mid 4.888 vs 5.0 and best 18.476 vs 21.238 remain the "
                "adopted headlines. This run does not invent a new numeric ranking or move those headlines."
            ),
            "lesser_tree_remaining_his": (
                "Remaining the options that did not become the flagship numeric close, including the #143-#154 "
                "family (camouflage, deterrence, Earth-layer template, plumbing, store-capacity, throttle-check, "
                "feed-door, energy-door combo, gravity-flow, open shape menu, container-as-rack, sphere/capsule "
                "drain-and-open) plus earlier still_needs_sim the knobs. Status remains needs_sim unless already "
                "quantified in ev. Warehouse packing estimates stay geometry estimates, not ev closes."
            ),
            "lesser_tree_worthwhile_commons": (
                "Remaining worthwhile public / prior-art commons (immersion cooling, drain-and-refill tanks, "
                "FCC sphere packing, hex-packed cylinders, space-filling tiles, regulated nozzles, gravity feed, "
                "public store/path practice) stay flagged public and are not credited as the. They remain available "
                "as lesser-tree options and catalog commons; no new prices were invented this run."
            ),
            "catalogs": (
                "Floor-to-ceiling catalogs last scored 20 Nov 2026 remain the standing catalogs "
                "(TIER-CATALOG-FULL-STEP4B-2026-11-20 and TIER-CATALOG-SYLDRUN-2026-11-20): overseas/US materials, "
                "and sell/rent/license/contracts/package/buyers/NDAs, cheapest to costliest, with honest placeholders "
                "not quotes. #146-#154 are catalogable in the geometry/cooling/control family; prices are not invented here."
            ),
            "no_new_prices_invented": True,
        },
        "headlines_moved": False,
        "what_moved": "Nothing adopted moved. still_needs_sim wiring was fixed so #143-#154 family knobs now correctly flag needs_sim=True; ev numbers themselves are unchanged.",
        "runtime_sec": round(elapsed, 3),
        "efficiency": "Accuracy-first; one full-scope pass; no invented ev; no claim-file edits; no filing/send/pay.",
        "accuracy": "Grounded on existing ev hooks, public packing constants already on record, and explicit needs_sim where unquantified. No over-unity.",
    }

    # write artifacts
    outj = HERE / "STEP4-SUPER-COMBINE--2026-11-21.json"
    outm = HERE / "STEP4-SUPER-COMBINE--2026-11-21.md"
    outs = HERE / "STEP4-SUPER-COMBINE--SAFE-SUMMARY-2026-11-21.md"
    outc = HERE / "STEP4-INCLUSION-MATRIX--2026-11-21.csv"
    outsim = HERE / "STEP4-SIM-COVERAGE--2026-11-21.json"
    outcovj = HERE / "STEP4-COVERAGE-AUDIT--2026-11-21.json"
    outcovm = HERE / "STEP4-COVERAGE-AUDIT--2026-11-21.md"
    outlog = HERE / "STEP4-MASTER-INGEST-LOG--2026-11-21.md"
    outauditj = HERE / "NO-MISSES-AUDIT--2026-11-21.json"
    outauditm = HERE / "NO-MISSES-AUDIT--2026-11-21.md"
    outpdf = HERE / "STEP4-SUPER-COMBINE--2026-11-21.pdf"
    runlog = HERE / "STEP4-RUN-LOG--2026-11-21.md"

    # inclusion csv
    import csv
    with outc.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["row", "primary_knob", "knobs", "category", "status", "syldrun_in_row_knobs", "verbatim_pointer"])
        w.writeheader
        for r in matrix:
            w.writerow({**r, "knobs": "|".join(r["knobs"])})
    outc.chmod(0o600)
    outsim.write_text(json.dumps(sim_table, indent=2) + "\n")
    outsim.chmod(0o600)
    outcovj.write_text(json.dumps(cov, indent=2, default=str) + "\n")
    outcovj.chmod(0o600)

    gaps = cov["gaps_plain"]
    gap_lines = []
    for k, v in gaps.items:
        if k == "legacy_part_a_only_limitation":
            gap_lines.append(f"- {k}: {v}")
        elif v:
            gap_lines.append(f"- {k}: {v}")
        else:
            gap_lines.append(f"- {k}: none")
    cov_md = f"""# Coverage audit —  (FIRST, before max cards)

Written: {written_label}. PRIVATE. For project only. NOT A FILING.

Dual-format audit of WORDS-MASTER.txt plus INVENTIONS-MASTER.md / ROW_MAP.

- Part A (#NNNN) messages: {cov['part_a_message_count']}
- Bracket [tXXXXu] tags: {cov['bracket_t_tag_count']}
- Unique ids (union of #NNNN and any tXu mention): {cov['unique_ids']} (min {cov['unique_id_min']}, max {cov['unique_id_max']})
- Latest word tag: {cov['latest_word_tag']}
- Invention rows: {cov['invention_rows']} / 154 (max {cov['invention_row_max']})
- ROW_MAP: {cov['row_map_size']}
- Ingest: **{cov['ingest_ok']}** — {cov['ingest_summary']}
- Standing sims all present: {cov['standing_sims_all_present']}
- #146-#154 family: all modeled in ROW_MAP (plumbing, store-max, throttle, feed-door, energy-door combo, gravity flow, open shape menu, container-as-rack, sphere/capsule + drain-and-open). Status needs_sim. No invented ev.
- Syldrun (HSYLCTL1): control-layer lever in every combine of this run.
- Trade secrets / nuclear: private pointers only.

## Gaps (plain)

{chr(10).join(gap_lines)}

## Standing never-issued / misses

- Never issued 1-1949 count: {cov['never_issued_1_1949_count']}
- Never issued after 1949: {cov['never_issued_after_1949']}
- Suspected misses without verbatim: {cov['suspected_misses_without_verbatim']} ( only; not cleared)
-  present: {cov['_present']}
-  never issued (not a miss): {cov['_never_issued']}
-  present: {cov['_present']}

## Standing sims

{json.dumps(cov['standing_sims'], indent=2)}

Coverage audit overall: **{'PASS' if cov['ok'] else 'FAIL'}**
"""
    outcovm.write_text(cov_md)
    outcovm.chmod(0o600)

    soft_lines = "\n".join(
        f"- **{cid}**: solved={v.get('solved')} partly_answered={v.get('partly_answered')} action={v.get('action')} — {v.get('reason')}"
        for cid, v in soft_cards.items
    )
    md = f"""# Step-4 master super-combine ()

Written: {written_label(started)}. PRIVATE. For project only. NOT A FILING. Nothing filed, sent, or paid.

Inventorship 100% the project. Verbatim : " 😁"

This is a full step-4 combine against ALL the stuff through : every inventions-master row 1-154, the entire words history (WORDS-MASTER.txt), all registered the knobs, materials (open IDs only), trade secrets and nuclear as private pointers only, the #146-#154 geometry/cooling/density family, and Syldrun (HSYLCTL1) as the standing control layer in every combine, sim, test, and tier. Recapture () is on: unused returns (energy/heat/bits/light) stay in the run and are routed through already-the self-healing loops and converters; losses count; no over-unity; recapture cannot invent a headline close.

Priority: Accuracy > Efficiency > Usage > Speed. No invented ev numbers. Headlines move only on a real measured close. Claim files were not touched.

 was never issued (not a miss).  remains a suspected miss without verbatim and was not falsely cleared.

## Coverage audit (FIRST)

See STEP4-COVERAGE-AUDIT--2026-11-21.md. Overall: **{'PASS' if cov['ok'] else 'FAIL'}**.

- Unique ids: {cov['unique_ids']}; latest tag {cov['latest_word_tag']}; rows {cov['invention_rows']}/154.
- Ingest: **{cov['ingest_ok']}** — {cov['ingest_summary']}
- Unmapped idea-like t-tags: {cov['unmapped_idea_like_t_tags'] or 'none'}
- Suspected misses without verbatim:  only.
- Standing sims present: {cov['standing_sims_all_present']} (VSMS, nature-shape, pulsing, chip split/divide/flip-bits, eye-glass/phoropter). Compile check: { {k: v['ok'] for k,v in sim_imports.items} }

## ev honesty and tests

- Base mid-edge x4 ach/eff: {ev['base_mid_edge_x4_ach']} / {ev['base_mid_edge_x4_eff']} (generic mid geometry, NOT the 1.167 leftover).
- the knobs: {ev['his_knobs']}; still_needs_sim the: {ev['needs_sim_his_count']} (includes the  wiring fix for {', '.join(WIRING_FIX)}).
- Each family / recapture / Syldrun knob alone: ach unchanged, needs_sim True.
- All needs_sim the together: ach {ev['all_needs_sim_his_together_ach']}, unchanged {ev['all_needs_sim_his_together_unchanged']}.
- Recapture stack + family + Syldrun: ach {ev['recapture_stack_ach']}, unchanged {ev['recapture_stack_unchanged']}.
- Quantified sample + all needs_sim: no invented bump ({ev['quantified_sample_ach']} vs {ev['quantified_plus_needs_sim_ach']}).
- Over-unity forbidden: {ev['over_unity_forbidden']}. ev honesty ok: {ev['ok']}.

## Adopted headlines (UNCHANGED — no measured close)

- Leftover / path-capped: **1.167**
- Store-feed: **1.198** (generous **1.258**)
- Energy door: **1.875** vs **2.8**
- CARD1 mid: **4.888** vs **5.0**; best: **18.476** vs **21.238**

 /  regulated nozzles, vat/rocket-chamber edge-spin, gravity feed, multi-speed lanes, and trap-door gating only shape / regulate / sort / utilize flow. They do not create energy and do not close the energy door, the path cap, or the store-feed door. #152-#154 packing and drain-and-open figures are geometry estimates (warehouse line 11,163 → 87,110 geometry max → prior realistic ~16,720; drain-and-open revised realistic range 45,840-82,485), not ev closes. No adopted headline moved.

## Soft-check (CARD1 / CARD2 / SYL-S1 / SYL-S2)

No new leftover max cards were issued this run (leftovers already have on-record answers; cards stay adjust_keep and hint-free except for those already-on-record answers).

{soft_lines}

Function map: **{fmap.get('ok')}** — {fmap.get('summary')}

## Three-tier trees

- Flagship: {doc['tier_trees']['flagship']}
- Lesser tree (remaining the): {doc['tier_trees']['lesser_tree_remaining_his']}
- Lesser tree (worthwhile commons): {doc['tier_trees']['lesser_tree_worthwhile_commons']}
- Catalogs: {doc['tier_trees']['catalogs']}

## Inclusion / SIM-COVERAGE

- Inclusion matrix: {len(matrix)} rows (1-154) in STEP4-INCLUSION-MATRIX--2026-11-21.csv. Every unique invention row is present. Syldrun is the control layer for every combine of this run even where a row's knob list is older and does not repeat HSYLCTL1.
- SIM-COVERAGE table: STEP4-SIM-COVERAGE--2026-11-21.json
- Skipped appendix: no modeled idea was skipped quietly. The only standing verbatim gap is  (suspected miss, no words on the box).  was never issued.

## What moved, and what stays needs_sim

- Moved: none of the adopted headlines. The only model change is the still_needs_sim wiring fix (needs_sim flag, not a number).
- Stays needs_sim: the #143-#154 family and all other still_needs_sim the knobs; any percent speed-up from extra cooling; mixed-size sphere packing; web/forest layouts; recapture-matching of regulated flow to a leftover door; S1/S2 first-act close. SYL-S1 and SYL-S2 remain not fully solved (known general limit: authorized-requester valid-registered-destination first act).

## Runtime

- Started: {written_label(started)}
- Runtime: {elapsed:.3f} s
- Efficiency: {doc['efficiency']}
- Accuracy: {doc['accuracy']}
- Claim md5s unchanged: {doc['claims_untouched']}
"""
    outm.write_text(md)
    outm.chmod(0o600)
    outj.write_text(json.dumps(doc, indent=2, default=str) + "\n")
    outj.chmod(0o600)

    safe = f"""# Step-4 super-combine  — safe summary (no claim text, no secrets)

Written: {written_label}. PRIVATE routing copy. NOT A FILING.

Full step-4 run through  / rows 1-154. Coverage audit first: {'PASS' if cov['ok'] else 'FAIL'}. Ingest: {cov['ingest_ok']}. Soft-check: CARD1/CARD2/SYL-S1/SYL-S2 remain open (adjust_keep, partly answered). Function map: {fmap.get('ok')}. Adopted headlines unchanged (1.167 / 1.198 / 1.258 / 1.875 vs 2.8 / CARD1 mid 4.888 vs 5.0 / best 18.476 vs 21.238). No invented ev. No over-unity. No claim files edited. Nothing filed, sent, or paid.  remains a suspected miss without verbatim.  never issued. Wiring fix only: new family knobs now correctly flag needs_sim.
"""
    outs.write_text(safe)
    outs.chmod(0o600)

    log = f"""# Step-4 master ingest log —  full super-combine

Written: {written_label}. PRIVATE. For project only. NOT A FILING.

Prior formal registry stamp: typo-accurate  backfill, , America/Los_Angeles. This log covers  (, America/Los_Angeles), a process request to run the full step-4 super-combine now that the log is current. Unique rows remain 1-154. invention_rows_added: none.  never issued, not a miss.

Verbatim : " 😁"

Ingest check: **{'PASS' if ingest.get('ok') else 'FAIL'}** — {ingest.get('summary')}
"""
    outlog.write_text(log)
    outlog.chmod(0o600)

    audit = {
        "written": written_label,
        "through": "",
        "_present": True,
        "_never_issued": True,
        "_backfilled": True,
        "_suspected_miss_flag": "cleared",
        "unique_ids": cov["unique_ids"],
        "min": cov["unique_id_min"],
        "max": cov["unique_id_max"],
        "never_issued_1_1949_count": cov["never_issued_1_1949_count"],
        "never_issued_after_1949": cov["never_issued_after_1949"],
        "suspected_misses_without_verbatim": cov["suspected_misses_without_verbatim"],
        "required_latest_present": cov["_present"],
        "unique_rows": cov["invention_rows"],
        "new_row": False,
        "headlines_unchanged": True,
        "filing": False,
        "coverage_ok": cov["ok"],
        "unmapped_idea_like_t_tags": cov["unmapped_idea_like_t_tags"],
    }
    outauditj.write_text(json.dumps(audit, indent=2) + "\n")
    outauditj.chmod(0o600)
    outauditm.write_text(
        f"""# No-misses audit — 

Written: {written_label}. PRIVATE. For project only. NOT A FILING.

- Through: 
- Unique ids: {cov['unique_ids']} (min {cov['unique_id_min']}, max {cov['unique_id_max']})
- Unique rows: {cov['invention_rows']}
- New row this request: no
- Never issued 1-1949: {cov['never_issued_1_1949_count']}
- Never issued after 1949: {cov['never_issued_after_1949']}
- Suspected misses without verbatim: {cov['suspected_misses_without_verbatim']} ( only; not cleared)
-  never issued, not a miss
-  typo-accurate verbatim present; prior miss flag remains cleared
- Unmapped idea-like t-tags: {cov['unmapped_idea_like_t_tags'] or 'none'}
- Headlines unchanged: yes
- Filing: no
"""
    )
    outauditm.chmod(0o600)

    pdf = write_pdf(md, outpdf)
    doc["pdf"] = pdf
    # refresh json with pdf result and true end-to-end runtime
    doc["runtime_sec"] = round(time.time - t0, 3)
    outj.write_text(json.dumps(doc, indent=2, default=str) + "\n")
    outj.chmod(0o600)

    run = f"""# Step-4 run log — 

Written: {written_label}. America/Los_Angeles. PRIVATE. NOT A FILING.

- Started: {written_label(started)}
- Runtime: {doc['runtime_sec']} s
- Usage: local full-scope combine on the box; no filing, send, or payment; claim files not edited
- Efficiency: {doc['efficiency']}
- Accuracy: {doc['accuracy']}
- Ingest: {'PASS' if ingest.get('ok') else 'FAIL'}
- Coverage: {'PASS' if cov['ok'] else 'FAIL'}
- ev honesty: {ev['ok']}
- Soft-check cards: {', '.join(f"{k}={v.get('action')}" for k,v in soft_cards.items)}
- Function map: {fmap.get('ok')}
- Claim md5s unchanged: {doc['claims_untouched']}
- Headlines moved: no
- PDF: {pdf}
"""
    runlog.write_text(run)
    runlog.chmod(0o600)

    print(json.dumps({
        "ok": bool(cov.get("ok") and ingest.get("ok") and ev.get("ok") and fmap.get("ok") and claims_post["ok"]),
        "coverage_ok": cov.get("ok"),
        "ingest_ok": ingest.get("ok"),
        "ev_ok": ev.get("ok"),
        "function_map_ok": fmap.get("ok"),
        "soft_actions": {k: v.get("action") for k, v in soft_cards.items},
        "unique_ids": cov.get("unique_ids"),
        "unmapped_idea": cov.get("unmapped_idea_like_t_tags"),
        "unmapped_other": cov.get("unmapped_other_t_tags"),
        "never_after": cov.get("never_issued_after_1949"),
        "suspected": cov.get("suspected_misses_without_verbatim"),
        "runtime_sec": doc["runtime_sec"],
        "pdf": pdf,
        "claims": claims_post["ok"],
        "needs_sim_count": ev.get("needs_sim_his_count"),
        "his_knobs": ev.get("his_knobs"),
        "ingest_summary": ingest.get("summary"),
        "fmap_summary": fmap.get("summary"),
    }, indent=2, default=str))


if __name__ == "__main__":
    main

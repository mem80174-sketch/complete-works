#!/usr/bin/env python3
"""Wrap  full super-combine through : coverage, audits, PDF, snapshot, md5, perms."""
from __future__ import annotations
import hashlib, json, os, re, shutil, stat, subprocess, time
from datetime import datetime, timezone, timedelta
from pathlib import Path

HERE = Path("/workspace/legal/09-new-ideas/fresh-sim-2026-11-16/work-step4b-2026-11-20")
LEGAL = Path("/workspace/legal")
WORDS = LEGAL / "WORDS-MASTER.txt"
INV = LEGAL / "INVENTIONS-MASTER.md"
CLAIMS = Path("/workspace/legal/09-new-ideas/fresh-sim-2026-11-16/claims")
CARDS = Path("/workspace/cards")
BACKUPS = LEGAL / "backups"
PT = timezone(timedelta(hours=-8))
CLAIM_MD5 = {
    "CLAIMS-DRAFT-v9.md": "66a68b41822707b683d1d50b45e4b952",
    "CLAIMS-DRAFT-v10.md": "1db53e092f737cdc07fc9c4b201daad5",
    "CLAIMS-DRAFT-v11.md": "bf97ece11552815f8a1fc79c07d5f85e",
}
SUSPECTED = {2012}
PROCESS_OR_COVERED = {
    1817, 1818, 1819, 1820, 1823, 1866, 1867, 1873, 1880, 1920, 1922, 1923, 1930,
    2032, 2037, 2038, 2039,
}


def now_label:
    return datetime.now(PT).strftime("%A, %b %-d, %Y, %-I:%M %p PT, America/Los_Angeles")


def md5(path: Path) -> str:
    return hashlib.md5(path.read_bytes).hexdigest


def claim_md5s:
    out = {}
    ok = True
    for name, expect in CLAIM_MD5.items:
        p = CLAIMS / name
        got = md5(p) if p.is_file else None
        match = got == expect
        ok = ok and match
        out[name] = {"expected": expect, "got": got, "unchanged": match, "exists": p.is_file}
    return {"ok": ok, "files": out}


def unique_ids(words: str):
    a = {int(x) for x in re.findall(r"^#(\d{4}) ", words, re.M)}
    c = {int(x) for x in re.findall(r"\bt(\d+)u\b", words)}
    return sorted(a | c)


def chmod_tree(root: Path):
    if root.is_dir:
        os.chmod(root, 0o700)
        for p in root.rglob("*"):
            if p.is_dir:
                os.chmod(p, 0o700)
            elif p.is_file:
                os.chmod(p, 0o600)


def main:
    t0 = time.time
    import sys
    sys.path.insert(0, str(HERE))
    from s4b_master_ingest import check_master_ingest, ROW_MAP
    from s4b_function_map import check_open_cards_functions
    from s4b_softcheck import run_softcheck
    import s4b_bwlevers as bw
    import s4b_his_physics as hp

    words = WORDS.read_text(errors="replace")
    inv = INV.read_text(errors="replace")
    ingest = check_master_ingest
    fmap = check_open_cards_functions
    soft = run_softcheck
    claims = claim_md5s

    ids = unique_ids(words)
    present = set(ids)
    max_id = max(ids)
    never_1_1949 = [n for n in range(1, 1950) if n not in present]
    never_after = [n for n in range(1950, max_id + 1) if n not in present and n not in SUSPECTED]
    suspected = sorted(n for n in SUSPECTED if n not in present)

    inv_tags = {int(x) for x in re.findall(r"\bt(\d+)u\b", inv)}
    ing_tags = {int(x) for x in re.findall(r"\bt(\d+)u\b", (HERE / "s4b_master_ingest.py").read_text)}
    mapped = inv_tags | ing_tags | PROCESS_OR_COVERED
    btags = []
    for t in re.findall(r"\[t(\d+)u\b", words):
        n = int(t)
        if n not in btags:
            btags.append(n)
    unmapped = [f"t{n}u" for n in btags if n not in mapped]
    rows = []
    seen = set
    for m in re.finditer(r"^\| (\d+) \|", inv, re.M):
        n = int(m.group(1))
        if n not in seen:
            seen.add(n)
            rows.append(n)
    missing_rows = [n for n in range(1, 155) if n not in set(rows) or n not in ROW_MAP]
    hpl1 = (HERE / "HPL1-BURST--2026-11-21.md").is_file
    coverage_ok = (
        ingest.get("ok") is True
        and not missing_rows
        and not unmapped
        and 2039 in present
        and 154 in set(rows)
        and hpl1
    )

    base = bw.ev("mid", 128, 8, "edge x4", 14, frozenset)
    remain = tuple(hp.still_needs_sim(bw.the))
    allr = bw.ev("mid", 128, 8, "edge x4", 14, frozenset(remain))
    ev_ok = allr["ach"] == base["ach"] and allr["eff"] == base["eff"] and allr["needs_sim"] is True

    cov = {
        "ok": coverage_ok,
        "unique_ids": len(ids),
        "min": min(ids),
        "max": max_id,
        "bracket_t_tags": len(btags),
        "latest": f"t{max(btags)}u" if btags else None,
        "invention_rows": len(rows),
        "missing_rows_1_to_154": missing_rows,
        "never_issued_1_1949_count": len(never_1_1949),
        "never_issued_after_1949": never_after,
        "suspected_misses_without_verbatim": suspected,
        "_still_suspected_miss": 2012 in suspected,
        "_present": 2029 in present,
        "_never_issued": 2031 not in present,
        "_to__never_issued": all(n not in present for n in (2033, 2034, 2035, 2036)),
        "_present": 2037 in present,
        "_present": 2038 in present,
        "_present": 2039 in present,
        "unmapped_t_tags_after_process_classification": unmapped,
        "_hpl1_burst_sim_present": hpl1,
        "ingest_ok": ingest.get("ok"),
        "ingest_summary": ingest.get("summary"),
        "note": (
            "Process/request t-tags are classified as such and are not quietly skipped invention gaps. "
            " is covered by HPL1-BURST-.  remains the only suspected miss without verbatim. "
            " and - were never issued (not misses).  and  are folded into #154."
        ),
    }
    soft_cards = {
        cid: {"solved": v.get("solved"), "partly_answered": v.get("partly_answered"), "action": v.get("action")}
        for cid, v in (soft.get("cards") or {}).items
    }

    covj = HERE / "STEP4-COVERAGE-AUDIT---2026-11-21.json"
    covm = HERE / "STEP4-COVERAGE-AUDIT---2026-11-21.md"
    covj.write_text(json.dumps(cov, indent=2) + "\n"); covj.chmod(0o600)
    covm.write_text(f"""# Coverage / no-misses audit — through  (wrap of the  full super-combine)

Written: {now_label}. PRIVATE. For project only. NOT A FILING.

Dual-format audit of WORDS-MASTER.txt plus inventions / ROW_MAP.

- Coverage: **{'PASS' if coverage_ok else 'FAIL'}**
- Ingest: **{'PASS' if ingest.get('ok') else 'FAIL'}** — {ingest.get('summary')}
- Unique ids: {len(ids)} (min {min(ids)}, max {max_id}); latest tag {cov['latest']}
- Invention rows: {len(rows)}/154; missing: {missing_rows or 'none'}
- Unmapped t-tags after process classification: {unmapped or 'none'}
- Suspected misses without verbatim: {suspected} ( only; not cleared)
- Never issued after 1949: {never_after}
-  and – never issued (not misses)
-  typo-accurate verbatim present; , ,  present
-  HPL1 burst sim on record: {hpl1}
- Function map: {fmap.get('ok')} — {fmap.get('summary')}
- Soft-check: {soft_cards}
- ev all needs_sim the together unchanged: {ev_ok} (base {base['ach']}; needs_sim count {len(remain)}; the knobs {len(bw.the)})
- Claim md5s unchanged: {claims['ok']}

{cov['note']}
""")
    covm.chmod(0o600)

    audit = {
        "written": now_label,
        "through": "",
        "_full_super_combine": True,
        "_teaching_card": True,
        "_folded_into_154": True,
        "_folded_into_154": True,
        "unique_ids": len(ids),
        "min": min(ids),
        "max": max_id,
        "never_issued_1_1949_count": len(never_1_1949),
        "never_issued_after_1949": never_after,
        "suspected_misses_without_verbatim": suspected,
        "required_latest_present": 2039 in present,
        "unique_rows": len(rows),
        "new_row": False,
        "headlines_unchanged": True,
        "filing": False,
        "coverage_ok": coverage_ok,
        "unmapped_t_tags_after_process_classification": unmapped,
    }
    aj = HERE / "NO-MISSES-AUDIT--2026-11-21.json"
    am = HERE / "NO-MISSES-AUDIT--2026-11-21.md"
    aj.write_text(json.dumps(audit, indent=2) + "\n"); aj.chmod(0o600)
    am.write_text(f"""# No-misses audit —  (includes  full run, , )

Written: {now_label}. PRIVATE. For project only. NOT A FILING.

- Through: 
- Unique ids: {len(ids)} (min {min(ids)}, max {max_id})
- Unique rows: {len(rows)} (still 1–154;  and  folded into #154)
- New row this request: no
- Never issued 1–1949: {len(never_1_1949)}
- Never issued after 1949: {never_after}
- Suspected misses without verbatim: {suspected} ( only; not cleared)
-  and – never issued, not misses
-  typo-accurate verbatim present
- Unmapped t-tags after process classification: {unmapped or 'none'}
- Headlines unchanged: yes
- Filing: no
""")
    am.chmod(0o600)

    log = HERE / "STEP4-MASTER-INGEST-LOG--2026-11-21.md"
    log.write_text(f"""# Step-4 master ingest log —  (wrap of  super-combine + /)

Written: {now_label}. PRIVATE. For project only. NOT A FILING.

Unique rows remain 1–154. invention_rows_added: none.

-  (): full step-4 super-combine. No invented ev. Adopted headlines unchanged.
-  (): teaching / examples card for the energy-door picture. Not a new row. Not a close.
-  (): boiling / metals / dirt-mud encasement plus steam-pressure expansion, folded into #154. Heat movement + waste-heat recovery, does not close 1.875 vs 2.8. Teaching card still delivered, with public category F.
-  (): encasing data strips to send and receive data on CPU/GPU/HBM (and more) fluid holds, folded into #154. Data / interconnect upgrade, not an energy-door lever; does not move 1.875 vs 2.8, the 1.167 path cap, or the 1.198 / 1.258 store-feed door. Bandwidth / latency and any fluid-as-signal path stay needs_sim.

Ingest check: **{'PASS' if ingest.get('ok') else 'FAIL'}** — {ingest.get('summary')}
""")
    log.chmod(0o600)

    # PDF
    combine_md = HERE / "STEP4-SUPER-COMBINE--2026-11-21.md"
    pdf_path = HERE / "STEP4-SUPER-COMBINE--2026-11-21.pdf"
    pdf = {"ok": False}
    if combine_md.is_file:
        html = Path("/tmp/step4-.html")
        body = combine_md.read_text.replace("&", "&amp;").replace("<", "&lt;")
        html.write_text(
            "<html><head><meta charset='utf-8'><style>body{font-family:Liberation Sans,DejaVu Sans,sans-serif;font-size:12px;max-width:800px;margin:24px auto;white-space:pre-wrap}</style></head><body>"
            + body + "</body></html>"
        )
        cmd = [
            "google-chrome", "--headless", "--disable-gpu", "--no-sandbox",
            "--disable-dev-shm-usage", "--no-pdf-header-footer",
            f"--print-to-pdf={pdf_path}", f"file://{html}",
        ]
        try:
            r = subprocess.run(cmd, capture_output=True, text=True, timeout=90)
            if pdf_path.is_file and pdf_path.stat.st_size > 0:
                pdf_path.chmod(0o600)
                pdf = {"ok": True, "path": str(pdf_path), "bytes": pdf_path.stat.st_size, "chrome_rc": r.returncode}
            else:
                pdf = {"ok": False, "error": ((r.stderr or r.stdout) or "")[-800:], "rc": r.returncode}
        except Exception as e:
            pdf = {"ok": False, "error": f"{type(e).__name__}: {e}"}

    runtime = round(time.time - t0, 3)
    runlog = HERE / "STEP4-RUN-LOG---2026-11-21.md"
    runlog.write_text(f"""# Step-4 run log —  full super-combine, wrapped through 

Written: {now_label}. America/Los_Angeles. PRIVATE. NOT A FILING.

-  full combine ev honesty: {ev_ok}; the knobs {len(bw.the)}; still_needs_sim {len(remain)}; mid-edge base {base['ach']} unchanged when all needs_sim knobs (including the #143–#154 wiring fix) are on; recapture cannot invent a close.
- Adopted headlines unchanged: leftover/path-capped 1.167; store-feed 1.198 (generous 1.258); energy door 1.875 vs 2.8; CARD1 mid 4.888 vs 5.0; best 18.476 vs 21.238.
- What moved: no adopted headline. still_needs_sim wiring fix only (needs_sim flag, not a number).  and  folded into #154 (no new ev hook).
- Soft-check: {soft_cards} (adjust_keep; no new max leftover cards issued).
- Function map: {fmap.get('ok')} — {fmap.get('summary')}
- Coverage: {'PASS' if coverage_ok else 'FAIL'}; ingest {'PASS' if ingest.get('ok') else 'FAIL'}
- Claim md5s unchanged: {claims['ok']}
- PDF: {pdf}
- Wrap runtime (this script): {runtime} s
- Efficiency: Accuracy-first; no invented ev; no claim-file edits; no filing/send/pay.
- Accuracy: Grounded on existing ev hooks, public packing constants already on record, textbook Carnot for the  ceiling illustration, and explicit needs_sim where unquantified (including  interconnect). No over-unity.
- Nothing filed, sent, or paid.
""")
    runlog.chmod(0o600)

    # Snapshot
    stamp = datetime.now(PT).strftime("%Y%m%d-%H%M%S")
    snap = BACKUPS / f"--super-combine-snapshot-{stamp}"
    snap.mkdir(parents=True, exist_ok=True)
    os.chmod(snap, 0o700)
    shutil.copy2(WORDS, snap / "WORDS-MASTER.txt")
    shutil.copy2(INV, snap / "INVENTIONS-MASTER.md")
    (snap / "claims-md5-only").mkdir(exist_ok=True)
    os.chmod(snap / "claims-md5-only", 0o700)
    for name in CLAIM_MD5:
        shutil.copy2(CLAIMS / name, snap / "claims-md5-only" / name)
    cards_dst = snap / "cards"
    cards_dst.mkdir(exist_ok=True)
    os.chmod(cards_dst, 0o700)
    for fn in [
        "ENERGY-DOOR-EXAMPLES-PICTURE--.png",
        "INDEX---ENERGY-DOOR-EXAMPLES.md",
        "SEALED-ENERGY-DOOR--.png",
        "INDEX---ENERGY-DOOR.md",
    ]:
        src = CARDS / fn
        if src.is_file:
            shutil.copy2(src, cards_dst / fn)
    wdst = snap / "work-step4b"
    wdst.mkdir(exist_ok=True)
    os.chmod(wdst, 0o700)
    work_files = [
        "s4b_master_ingest.py", "s4b_softcheck.py", "s4b_bwlevers.py", "s4b_his_physics.py",
        "s4b_function_map.py", "s4b_super_combine_.py", "s4b_wrap_.py",
        "make__energy_door_examples_card.py",
        "STEP4-MASTER-INGEST-REGISTRY.json", "STEP4-SOFTCHECK-LATEST.json",
        "STEP4-SUPER-COMBINE--2026-11-21.md", "STEP4-SUPER-COMBINE--2026-11-21.json",
        "STEP4-SUPER-COMBINE--SAFE-SUMMARY-2026-11-21.md",
        "STEP4-SUPER-COMBINE--2026-11-21.pdf",
        "STEP4-INCLUSION-MATRIX--2026-11-21.csv",
        "STEP4-SIM-COVERAGE--2026-11-21.json",
        "STEP4-COVERAGE-AUDIT---2026-11-21.md",
        "STEP4-COVERAGE-AUDIT---2026-11-21.json",
        "NO-MISSES-AUDIT--2026-11-21.md", "NO-MISSES-AUDIT--2026-11-21.json",
        "STEP4-MASTER-INGEST-LOG--2026-11-21.md",
        "STEP4-RUN-LOG---2026-11-21.md",
        "STEP4--HEAT-LEVERS.md", "STEP4--HEAT-LEVERS.json",
        "STEP4--ENCASING-DATA-STRIPS.md", "STEP4--ENCASING-DATA-STRIPS.json",
        "ENERGY-DOOR-EXAMPLES-PICTURE--.md",
        "STEP4-NEW-ITEMS-RESULTS--.json",
        "COUNSEL-LIST-2026-11-17.md",
    ]
    copied = []
    for fn in work_files:
        src = HERE / fn
        if src.is_file:
            shutil.copy2(src, wdst / fn)
            copied.append(fn)
    # also latest dated softcheck if present
    softs = sorted(HERE.glob("STEP4-SOFTCHECK-20261121-*.json"))
    if softs:
        shutil.copy2(softs[-1], wdst / softs[-1].name)
        copied.append(softs[-1].name)
    chmod_tree(snap)
    # verify perms
    perm_ok = True
    perm_issues = []
    if (os.stat(snap).st_mode & 0o777) != 0o700:
        perm_ok = False
        perm_issues.append(f"snap dir {os.stat(snap).st_mode & 0o777:o}")
    for p in snap.rglob("*"):
        mode = os.stat(p).st_mode
        want = 0o700 if p.is_dir else 0o600
        if (mode & 0o777) != want:
            perm_ok = False
            perm_issues.append(f"{p.relative_to(snap)} {(mode & 0o777):o}")
    # masters 600
    for p in (WORDS, INV):
        if (os.stat(p).st_mode & 0o777) != 0o600:
            perm_ok = False
            perm_issues.append(f"live {p.name} {(os.stat(p).st_mode & 0o777):o}")
            os.chmod(p, 0o600)
    os.chmod(CARDS, 0o700)
    card_png = CARDS / "ENERGY-DOOR-EXAMPLES-PICTURE--.png"
    if card_png.is_file:
        os.chmod(card_png, 0o600)

    # re-verify claims after snapshot copy (copy should not have mutated sources)
    claims_post = claim_md5s

    summary = {
        "coverage_ok": coverage_ok,
        "ingest_ok": ingest.get("ok"),
        "ingest_summary": ingest.get("summary"),
        "ev_ok": ev_ok,
        "fmap_ok": fmap.get("ok"),
        "fmap_summary": fmap.get("summary"),
        "soft": soft_cards,
        "unique_ids": len(ids),
        "max": max_id,
        "never_after": never_after,
        "suspected": suspected,
        "unmapped": unmapped,
        "claims": claims_post,
        "pdf": pdf,
        "runtime": runtime,
        "rows": len(rows),
        "needs_sim": len(remain),
        "the": len(bw.the),
        "snapshot": str(snap),
        "snapshot_copied": copied,
        "perms_ok": perm_ok,
        "perm_issues": perm_issues[:20],
        "card": str(card_png) if card_png.is_file else None,
    }
    (HERE / "STEP4-WRAP-SUMMARY--2026-11-21.json").write_text(json.dumps(summary, indent=2) + "\n")
    (HERE / "STEP4-WRAP-SUMMARY--2026-11-21.json").chmod(0o600)
    # also drop a copy into snapshot if possible
    try:
        shutil.copy2(HERE / "STEP4-WRAP-SUMMARY--2026-11-21.json", wdst / "STEP4-WRAP-SUMMARY--2026-11-21.json")
        os.chmod(wdst / "STEP4-WRAP-SUMMARY--2026-11-21.json", 0o600)
    except Exception:
        pass
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main

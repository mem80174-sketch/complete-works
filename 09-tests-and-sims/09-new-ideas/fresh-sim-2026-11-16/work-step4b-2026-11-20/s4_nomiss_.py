#!/usr/bin/env python3
"""No-misses audit t1 through  against step 4 and the S1/S2 sims ().

Maps every message id that actually exists in the words master. Integer ids that
were never issued (for example , ) are listed as never-issued, not as
misses. Syldrun security mechanisms are checked against the S1/S2 registry-stack
overlay. Does not add duplicate invention rows. Nothing filed.
"""
from __future__ import annotations

import json, os, re, datetime
from pathlib import Path
from collections import defaultdict

LEGAL = Path("/workspace/legal")
W = Path("/workspace/legal/09-new-ideas/fresh-sim-2026-11-16/work-step4b-2026-11-20")
WORDS = LEGAL / "WORDS-MASTER.txt"
INV = LEGAL / "INVENTIONS-MASTER.md"
OUT_MD = W / "NO-MISSES-AUDIT--2026-11-21.md"
OUT_JSON = W / "NO-MISSES-AUDIT--2026-11-21.json"

# Patterns that mean a Syldrun / security mechanism (for S1/S2 wiring check).
SYL_SEC = {
    "entry_marking": re.compile(r"entry (box|point|mark)|marked in as many ways|at the entry box have everything marked", re.I),
    "temp_encasing": re.compile(r"encas(?:e|ing|ings)|updating encasings", re.I),
    "blackholes": re.compile(r"black\s*holes?|blockholes|one way black", re.I),
    "sealed_teleporter_rooms": re.compile(r"teleport|sealed from the outside|clean rooms", re.I),
    "initial_box": re.compile(r"initial (box|entry box|shadow)|super safety box", re.I),
    "endless_cores": re.compile(r"endless (core|mazes|connect)|super safety endless", re.I),
    "prestage_over_3": re.compile(r"over Maybe 3|auto placed into the super safety|bots over", re.I),
    "kill_code": re.compile(r"kill code", re.I),
    "dmz_key_mesh": re.compile(r"\bDMZ\b|key mesh|shielded moving volleys|return fire", re.I),
    "counter_swarm": re.compile(r"counter swarms?|counter bots|attracting mark", re.I),
    "quarantine": re.compile(r"quarantin|erase or scramble|export to external drive", re.I),
    "observers": re.compile(r"\bobservers?\b", re.I),
    "tiers": re.compile(r"\btiers?\b", re.I),
    "vet_all": re.compile(r"launching all things first into|launch everything first into a temp", re.I),
}

PROC = re.compile(
    r"^(yes|ok|okay|thanks|thank you|please|log( this)?|include|got it|cool|lol|please 🙏|👍|👌|😄|😅|😌)[\s.!?💛🙏😁]*$",
    re.I,
)

def extract_ids(text: str):
    """Return dict id_int -> list of (kind, start, snippet).

    Early messages in this master are logged as #0001..#1279. Later messages are
    tNNu (from about  /  onward, in several header spellings).
    """
    hits = defaultdict(list)
    for m in re.finditer(r"\[t(\d+)u\b", text, re.I):
        hits[int(m.group(1))].append(("bracket_t", m.start(), m.group(0)))
    for m in re.finditer(r"(?i)(?<![A-Za-z0-9])t(\d+)u\b", text):
        hits[int(m.group(1))].append(("tNNu", m.start(), "t"+m.group(1)+"u"))
    # Part A message numbers: a line starting with #0001 .. #1279
    for m in re.finditer(r"(?m)^#0*(\d+)\s+\[", text):
        n=int(m.group(1))
        if 1 <= n <= 1949:
            hits[n].append(("hash_header", m.start(), m.group(0)[:20]))
    return hits

def chunk_by_tags(text: str):
    """Split on t-ids / #ids appearing as message headers."""
    # Use the same function-map style plus looser headers
    pat = re.compile(
        r"(?m)(?:^\[t(\d+)u\b|^\[t(\d+)u\s*\||"
        r"^\[(?:Nov[^]]*|2026[^]]*)\s*,?\s*t(\d+)u|"
        r"^(?:\[[^\]]*\]\s*)?t(\d+)u\s*:)",
        re.I,
    )
    ms = list(pat.finditer(text))
    chunks = {}
    if not ms:
        return chunks
    for i, m in enumerate(ms):
        tid = next(g for g in m.groups() if g)
        end = ms[i+1].start() if i+1 < len(ms) else len(text)
        body = text[m.start():end]
        chunks.setdefault(int(tid), "")
        chunks[int(tid)] += "\n" + body
    return chunks

def invention_row_ids(inv_text: str):
    rows = []
    for m in re.finditer(r"(?m)^\|\s*(\d+)\s*\|", inv_text):
        rows.append(int(m.group(1)))
    return rows

def main():
    text = WORDS.read_text(errors="replace")
    inv = INV.read_text(errors="replace") if INV.exists() else ""
    hits = extract_ids(text)
    present = sorted(hits)
    never = [i for i in range(1, 1950) if i not in hits]
    chunks = chunk_by_tags(text)
    # also attach any leftover tags we found but didn't chunk
    for i in present:
        if i not in chunks:
            chunks[i] = ""

    # mapping sources
    inv_l = inv.lower()
    # files that mention each recent tag
    step4_files = []
    for p in W.rglob("*"):
        if not p.is_file():
            continue
        sp = str(p)
        if "/backups/" in sp or p.suffix not in {".md", ".py", ".json", ".csv", ".txt"}:
            continue
        if p.stat().st_size > 8_000_000:
            continue
        step4_files.append(p)

    # Syldrun security messages
    syl_msgs = defaultdict(list)
    unmapped_idea = []
    classified = {}
    for i, body in chunks.items():
        if i > 1949:
            continue
        low = body.lower()
        themes = [name for name, pat in SYL_SEC.items() if pat.search(body)]
        in_inv = (f"t{i}u" in inv) or (f"t{i}u".lower() in inv_l)
        short = re.sub(r"\s+", " ", body)[0:240]
        is_proc = bool(PROC.search(re.sub(r"\s+", " ", body).strip()[:80]))
        has_idea_verb = bool(re.search(r"\b(add|try|include|make|have|use|invent|also|plus|apply|test|design)\b", low))
        if themes:
            for th in themes:
                syl_msgs[th].append(i)
        status = "mapped_chunk"
        if not body.strip():
            status = "id_present_no_chunk"
        elif is_proc and not themes and not has_idea_verb:
            status = "procedural"
        classified[i] = dict(themes=themes, in_inventions_master=in_inv, status=status, chars=len(body))

    # required latest tags
    required = [1943, 1944, 1945, 1947, 1949, 1952, 1953, 1954, 1955, 1956, 1957]
    required_ok = {t: t in hits for t in required}

    # S1/S2 registry stack
    stack_path = W / "SYL-S1-S2-REGISTRY-STACK--.json"
    stack = json.loads(stack_path.read_text()) if stack_path.exists() else None

    rows = invention_row_ids(inv)
    row_max = max(rows) if rows else 0
    missing_rows = [n for n in range(1, row_max+1) if n not in rows]

    # Wiring check: every SYL_SEC theme must appear in the stack registry or already-in list
    wired = {}
    if stack:
        blob = json.dumps(stack).lower()
        for name in SYL_SEC:
            wired[name] = name.replace("_", " ") in blob or name in blob or any(
                k in blob for k in {
                    "entry_marking": ["entry mark", "y26", "k_entry"],
                    "temp_encasing": ["encasing", "s4b_encasing"],
                    "blackholes": ["blackhole", "black-hole", "black hole"],
                    "sealed_teleporter_rooms": ["teleport", "update_room", "k_update"],
                    "initial_box": ["initial box", "safety box", "vet_all", "vet-all"],
                    "endless_cores": ["endless", "k_maze"],
                    "prestage_over_3": ["prestage", "pre-stage", ""],
                    "kill_code": ["kill code", "killswitch"],
                    "dmz_key_mesh": ["dmz", "key mesh", "k_keys"],
                    "counter_swarm": ["counter-swarm", "k8"],
                    "quarantine": ["quarantine"],
                    "observers": ["observer"],
                    "tiers": ["tier"],
                    "vet_all": ["vet-all", "vetall", "y08"],
                }[name]
            )
    else:
        wired = {name: False for name in SYL_SEC}

    unwired = [k for k, v in wired.items() if not v]
    latest = [t for t in required if t not in hits]
    gaps = []
    if never:
        # never-issued is not a content miss
        pass
    if latest:
        gaps.append({"missing_required_logged_tags": latest})
    if missing_rows:
        gaps.append({"invention_rows_missing_from_table": missing_rows})
    if unwired:
        gaps.append({"syl_security_themes_not_in_s1s2_stack_file": unwired})
    if stack is None:
        gaps.append({"s1s2_registry_stack_results_missing": str(stack_path)})
    chk = W / "SYLDRUN-SECURITY-MECHANISM-CHECKLIST---2026-11-21.md"
    if not chk.is_file():
        gaps.append({"security_mechanism_checklist_missing": str(chk)})
    xapply = W / "SYL-S1-S2-LATEFIND-CROSSAPPLY---2026-11-21.md"
    if not xapply.is_file():
        gaps.append({"latefind_crossapply_report_missing": str(xapply)})

    payload = dict(
        as_of="2026-11-21T11:31:00-08:00",
        zone="America/Los_Angeles",
        through="",
        words_master=str(WORDS),
        ids_present=len(present),
        ids_min=present[0] if present else None,
        ids_max=present[-1] if present else None,
        never_issued_in_1_to_1949=never,
        never_issued_count=len(never),
        required_latest_logged=required_ok,
        invention_rows_in_table=len(rows),
        invention_rows_missing=missing_rows,
        syl_security_message_counts={k: len(v) for k, v in syl_msgs.items()},
        syl_security_wired_in_s1s2_stack=wired,
        s1s2_stack_present=bool(stack),
        s1s2_solved=(stack or {}).get("solved"),
        gaps=gaps,
        honesty="Never-issued integers are not misses. Mapping is against the words master and step-4 registry, not a claim that every short ack is an invention row. Nothing filed.",
    )
    OUT_JSON.write_text(json.dumps(payload, indent=2) + "\n")
    os.chmod(OUT_JSON, 0o600)

    lines = []
    lines.append("# No-misses audit, t1 through ")
    lines.append("")
    lines.append("Written: Saturday, Nov 21, 2026, America/Los_Angeles. PRIVATE. For project only. NOT A FILING.")
    lines.append("")
    lines.append(f"project,  (, verbatim): \"audit through  (includes - late finds, removal, checklist, and cross-apply) 😌\"")
    lines.append("")
    lines.append(f"- Unique message ids present in the words master: **{len(present)}** (min t{present[0]}u, max t{present[-1]}u).")
    lines.append(f"- Integers in 1..1949 that were **never issued** (not misses): **{len(never)}**, including  and  (no such messages exist).")
    lines.append(f"- Latest required logs: , , , ,  present = **{required_ok}**.")
    lines.append(f"- Inventions-master table rows found: **{len(rows)}**. Missing row numbers: {missing_rows or 'none'}.")
    lines.append("")
    lines.append("## Syldrun security mechanisms vs the S1/S2 sims")
    lines.append("")
    lines.append("These were already in the step-4 registry (: \"......\"). No duplicate rows were added. The gap was that the S1/S2 swarm sims were not using most of them. That is now pulled in by `syl_s1s2_registry_stack_.py` and the cross-card function-map checker.")
    lines.append("")
    lines.append("| Mechanism | Messages tagged in the words master (count) | Wired into the S1/S2 registry stack overlay |")
    lines.append("|---|---|---|")
    for name in SYL_SEC:
        lines.append(f"| {name} | {len(syl_msgs.get(name, []))} | {'yes' if wired.get(name) else 'NO'} |")
    lines.append("")
    if gaps:
        lines.append("## Gaps")
        lines.append("")
        for g in gaps:
            lines.append(f"- {g}")
        lines.append("")
    else:
        lines.append("## Gaps")
        lines.append("")
        lines.append("No remaining audit gaps on required logs, invention-row numbering, or Syldrun security wiring into the S1/S2 overlay. S1 and S2 themselves remain open leftovers (see the registry-stack report); that is a result, not a missed mechanism.")
        lines.append("")
    lines.append("Nothing filed. Inventorship 100% the project.")
    lines.append("")
    OUT_MD.write_text("\n".join(lines))
    os.chmod(OUT_MD, 0o600)
    print("present", len(present), "never", len(never), "gaps", gaps, "wired", wired)
    print("WROTE", OUT_MD)
    return payload

if __name__ == "__main__":
    main()

import csv, json, os, re

BASE = "/workspace/legal/step4-dayone-2026-12-31"
GAP = os.path.join(BASE, "gapfill")

with open(os.path.join(BASE, "TESTED.csv")) as f:
    tested = list(csv.DictReader(f))
tested_text = "\n".join(f"{r.get('name','')} | {r.get('version','')} | {r.get('key_result','')}" for r in tested).lower()

# Load all words to get full text of key candidate missing messages
by_id = {}
for p in ["/workspace/legal/day-one-rebuild-2026-12-29/WORDS-COMPLETE.jsonl", os.path.join(BASE, "words/WORDS-DAY1-TO-.jsonl")]:
    if not os.path.exists(p): continue
    with open(p, encoding="utf-8", errors="replace") as f:
        for idx, line in enumerate(f, 1):
            if idx == 2633: continue
            try: o = json.loads(line)
            except: continue
            mid = str(o.get("id", o.get("msg_id", "")))
            if mid: by_id[mid] = o

# Check specific candidate missing ideas/fixes/uses against TESTED.csv
CANDIDATES = [
    ("", "Solid-to-liquid propellant pod option (pods holding solid feedstock converted to liquid fuel)", r"solid.*liquid|solid.*propellant|solid.*convert"),
    ("", "Stacked pod layout: engine-warmed bottom battery pod + middle cargo + top fuel pod", r"battery pod.*bottom|bottom.*battery pod|engine.*warm.*battery"),
    ("", "Staged Earth-orbit tanker + Mars mission ship carrying fuel, lander, and workers together", r"orbit.*tanker.*mars|tanker.*earth orbit"),
    ("", "Ship extra-tonnage mission carrying landing pad + workers + fuel together", r"landing pad.*worker|extra tonnage"),
    ("", "Meteor-interlock push-and-twist cylinder section detachment on splitting ship", r"meteor interlock|splits apart"),
    ("", "Multi-room configurable sealed cylinder escape pods with mission survival loadout", r"escape pod.*multi.?room|survival.*escape pod"),
    ("", "Quick-drop Mars landing cylinder pods (eject and land directly on Mars)", r"quick drop.*mars|shoot out.*deploy.*mars"),
    ("", "Why ship had less payload on some missions (full-reuse vs expendable fuel pod vs all-in mass budget)", r"|designed to have more"),
    ("", "Steel furnace + retrofit + Hexformer staged build (no cutting everything)", r"furnace.*hexformer|furnace.*transformer"),
    ("", "Steel-slag rebar mixed with coal/steel byproduct into Hexformer core/structure", r"rebar.*hexformer|slag.*rebar"),
    ("card@2750", "Space-facing cold quantum rack cooled by space radiator (A9)", r"space.?facing.*quantum|quantum.*space radiator"),
    ("", "Spider garbage-collection and recycling loop (HSPYGARB1, )", r"spider garbage|hspygarb"),
    ("", " ()", r"memory stick tier|plug.?in memory stick"),
    ("", "Drone add-on and choices #191-#195", r"191.*195|drone.*spider"),
    ("", "New rocket hull geometry designed to match or exceed Starship cargo volume", r"|new rocket type"),
    ("", "Cargo hull Dec 18 fix that saved fuel", r"|saved fuel"),
]

print("=== CANDIDATE STILL-MISSING CHECK VS TESTED.CSV ===")
for mid, desc, pat in CANDIDATES:
    in_tested = bool(re.search(pat, tested_text, re.I))
    full_txt = str(by_id.get(mid, {}).get("text", by_id.get(mid, {}).get("content", "")))[:260].replace("\n", " ")
    print(f"[{'IN_TESTED' if in_tested else 'MISSING  '}] {mid:12s} | {desc[:62]:62s} | quote: {full_txt[:110]}")

# Also dump concise summaries of each of the 25 needs_sim items from needs25_briefs.json
with open(os.path.join(GAP, "needs25_briefs.json")) as f:
    briefs = json.load(f)
print("\n=== 25 NEEDS_SIM DOSSIER HEADERS ===")
for iid, b in briefs.items():
    first_lines = " | ".join(l.strip() for l in b["dossier_excerpt"].splitlines() if l.strip() and not l.startswith("---"))[:180]
    w0 = b["sample_words"][0][2][:110].replace("\n", " ") if b["sample_words"] else "(no word hit)"
    print(f"{iid:16s} | {b['name'][:36]:36s} | D: {first_lines[:110]} | W: {w0[:80]}")

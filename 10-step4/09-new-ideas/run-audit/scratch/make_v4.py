#!/usr/bin/env python3
"""Build v4 claim-review and drawing-trace PDFs after  decisions. Does not overwrite v1/v2/v3."""
from __future__ import annotations
import json, re, html, shutil, sys
from pathlib import Path
from datetime import datetime
from reportlab.lib.pagesizes import letter
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_LEFT, TA_CENTER
from reportlab.lib.colors import HexColor

ROOT = Path("repo-path/legal")
P5 = Path("repo-path/legal/09-new-ideas/run-file-ready-phase5-")
P4 = Path("repo-path/legal/09-new-ideas/run-claims-phase4-")
DRAW = Path("repo-path/legal/09-new-ideas/run-drawings-phase3-")
SCR = P5 / "scratch"

FILED_META = {
    "PPA-1": ("64/204,907", "Nov 23, 2026"),
    "PPA-2": ("64/204,951", "Nov 23, 2026"),
    "PPA-3": ("64/204,976", "Nov 23, 2026"),
    "PPA-4": ("64/204,991", "Nov 23, 2026"),
    "PPA-5": ("64/205,008", "Nov 23, 2026"),
    "PPA-6": ("64/205,021", "Nov 23, 2026"),
    "PPA-FS-A": ("64/205,038", "Nov 23, 2026"),
    "PPA-FS-B": ("64/205,050", "Nov 23, 2026"),
    "PPA-FS-C": ("64/205,061", "Nov 23, 2026"),
    "PPA-FS-D": ("64/205,065", "Nov 23, 2026"),
    "PPA-FS-E": ("64/205,075", "Nov 23, 2026"),
    "PPA-FS-F": ("64/205,084", "Nov 23, 2026"),
    "PPA-FS-G": ("64/205,090", "Nov 23, 2026"),
    "PPA-14": ("64/205,094", "Nov 23, 2026"),
    "PPA-15": ("64/205,101", "Nov 23, 2026"),
    "PPA-16": ("64/205,358", "Nov 24, 2026"),
    "PPA-17": ("64/206,028", "Nov 24, 2026"),
    "PPA-18": ("64/206,175", "Nov 24 or 25, 2026 — counsel must confirm the official filing date from the filing receipt"),
}
CLAIM_TO_FILED = {
    "N-PPA1": "PPA-1", "N-PPA2": "PPA-2", "N-PPA3": "PPA-3", "N-PPA4": "PPA-4",
    "N-PPA5": "PPA-5", "N-PPA6": "PPA-6", "N-FSA": "PPA-FS-A", "N-FSB": "PPA-FS-B",
    "N-FSC": "PPA-FS-C", "N-FSD": "PPA-FS-D", "N-FSE": "PPA-FS-E", "N-FSF": "PPA-FS-F",
    "N-FSG": "PPA-FS-G", "N-PPA14": "PPA-14", "N-PPA15": "PPA-15", "N-PPA16": "PPA-16",
    "N-PPA17": "PPA-17", "N-PPA18": "PPA-18",
}
DRAW_TO_FILED = {
    "A-PPA-1": "PPA-1", "A-PPA-2": "PPA-2", "A-PPA-3": "PPA-3", "A-PPA-4": "PPA-4",
    "A-PPA-5": "PPA-5", "A-PPA-6": "PPA-6", "A-PPA-14": "PPA-14", "A-PPA-15": "PPA-15",
    "A-PPA-16": "PPA-16", "A-PPA-17": "PPA-17", "A-PPA-18": "PPA-18",
    "A-FS-A": "PPA-FS-A", "A-FS-B": "PPA-FS-B", "A-FS-C": "PPA-FS-C",
    "A-FS-D": "PPA-FS-D", "A-FS-E": "PPA-FS-E", "A-FS-F": "PPA-FS-F", "A-FS-G": "PPA-FS-G",
}

def clean(s: str) -> str:
    s = s.replace("\u000c", " ")
    s = re.sub(r"[ \t]+", " ", s)
    s = re.sub(r"\n{3,}", "\n\n", s)
    return s.strip

def filed_label(fam, page):
    app, date = FILED_META[fam]
    lab = f"Filed {fam} text, p.{page} ({date})"
    return lab, date, app

def Q(words, source, date="", footnote="", kind="the", cut=False):
    return {"words": clean(words), "source": source, "date": date, "footnote": footnote, "kind": kind, "cut": cut}

# --- load filed claim 1 and fix pages ---
C1 = json.loads((SCR / "filed-claim1-.json").read_text)
PAGES = json.loads((SCR / "corpus/filed-pages.json").read_text)["pages"]

def fix_page(fam, claim):
    if not claim:
        return None
    # distinctive 40-char window after "1."
    key = clean(re.sub(r"^1\.\s*(?:\([^)]+\)\s*[—-]?\s*)?", "", claim))[:48]
    last = None
    for p in PAGES:
        if p["family"] != fam:
            continue
        if key[:28] in clean(p["text"]):
            last = p["page"]
    return last

for fam, d in C1.items:
    if d.get("claim1"):
        d["claim1"] = clean(d["claim1"])
        d["claim_page"] = fix_page(fam, d["claim1"]) or d.get("claim_page")
    if d.get("invention"):
        inv = clean(d["invention"])
        # drop bad "understood without overstatement" and packing mid text
        if "without overstatement" in inv.lower or inv.lower.startswith("the invention is understood"):
            d["invention"] = None
        elif "FIELD OF THE INVENTION" in inv or inv.startswith("The invention") or "project" in inv or inv.startswith("Technical field") or "The invention relates" in inv:
            d["invention"] = inv
        else:
            d["invention"] = None

def filed_quotes(fam, limit=2):
    d = C1[fam]
    app, date = FILED_META[fam]
    out = []
    if d.get("claim1") and d.get("claim_page"):
        lab, date, app = filed_label(fam, d["claim_page"])
        out.append(Q(d["claim1"], lab, date, app, "filed"))
    elif d.get("claim1"):
        lab = f"Filed {fam} text ({FILED_META[fam][1]})"
        out.append(Q(d["claim1"], lab, FILED_META[fam][1], FILED_META[fam][0], "filed"))
    if d.get("invention") and limit > 1:
        page = d.get("inv_page") or 1
        lab, date, app = filed_label(fam, page)
        # only add if not hugely overlapping
        out.append(Q(d["invention"], lab, date, app, "filed"))
    return out[:limit]

# words-master verified quotes
WM = {
    "": Q(
        "",
        "your words, Nov 29, 2026", "Nov 29, 2026", ""),
    "": Q(
        "",
        "your words, Nov 29, 2026", "Nov 29, 2026", ""),
    "": Q(
        "",
        "your words, Nov 29, 2026", "Nov 29, 2026", "", cut=True),
    "": Q("And my optical is the whole combo.", "your words, Nov 29, 2026", "Nov 29, 2026", ""),
    "": Q(
        "",
        "your words, Nov 29, 2026", "Nov 29, 2026", ""),
    "": Q(
        ".",
        "your words (words master; cup stacking / light-only paths)", "Nov 2026", ""),
    "": Q(
        "",
        "your words, Nov 29, 2026", "Nov 29, 2026", ""),
    "": Q(
        "?",
        "your words, Nov 29, 2026", "Nov 29, 2026", ""),
    "": Q("?", "your words, Nov 29, 2026", "Nov 29, 2026", ""),
    "": Q(
        "",
        "your words, Nov 29, 2026", "Nov 29, 2026", ""),
    "factory": Q(
        "Construct whole factories using all things. Super fast construction. Maybe a self building machine that builds from the inside out or reverse or best way. Ideally stacked with all mats and fuel, solar and electric or whatever, so it can go straight to a site",
        "your words, from the ref-item-14 log append, Nov 24, 2026", "Nov 24, 2026", "ref-item-14 log"),
    "roadlegal": Q(
        ".",
        "your words, Nov 24, 2026 (relayed verbatim in the ref-item-14 log)", "Nov 24, 2026", "ref-item-14 log"),
    "": Q(
        "",
        "your words, Nov 29, 2026", "Nov 29, 2026", ""),
    "steam": Q(
        ".",
        "your words (inventions log / later steam-riser words)", "Nov 29, 2026", "inventions #343 / related"),
    "": Q("", "your words, Nov 26, 2026", "Nov 26, 2026", ""),
    "": Q("", "your words, Nov 26, 2026", "Nov 26, 2026", ""),
    "": Q("When I first started X I invented something called HelioMesh / It was for space. Unlimited energy. I had it all priced out and working. There was a start now smaller version then the grand one to build upon the small.", "your words, Sep 26, 2026 (your X post, logged Nov 26, 2026)", "Sep 26, 2026", ""),
    "": Q("", "your words, Nov 29, 2026", "Nov 29, 2026", ""),
    "": Q(".", "your words, Nov 29, 2026", "Nov 29, 2026", ""),
    "": Q("", "your words, Nov 29, 2026", "Nov 29, 2026", ""),
    "": Q("?", "your words, Nov 29, 2026", "Nov 29, 2026", ""),
    "": Q("Or ions", "your words, Nov 29, 2026", "Nov 29, 2026", ""),
    "": Q("?", "your words, Nov 29, 2026", "Nov 29, 2026", ""),
    "": Q("With the lift and whatnot", "your words, Nov 29, 2026", "Nov 29, 2026", ""),
    "": Q(".", "your words, Nov 29, 2026", "Nov 29, 2026", ""),
    "": Q("1 yes\n2 not sure\n3 .\nMake ", "your words, Nov 29, 2026", "Nov 29, 2026", ""),
    "-1": Q("1 yes", "your words, Nov 29, 2026, approving the “level enough” / no-numeric-threshold vehicle wording", "Nov 29, 2026", " item 1"),
    "-2": Q("2 not sure", "your words, Nov 29, 2026, about the sewage-rated ride-through with a solar trickle and a solids-removing spider dock — removed from all claims; held unclaimed only; do not file as the", "Nov 29, 2026", " item 2"),
    "-3": Q(".", "your words, Nov 29, 2026, on mark numbers: each number unique, and each number mapping to exactly one part", "Nov 29, 2026", " item 3"),
}

# PPA-19 unfiled claim 1
PPA19_C1 = clean("""1. A modular factory system, comprising: a plurality of self-propelled work units, each work unit comprising a body and a plurality of appendages; the factory system being divisible into a plurality of road-legal sections configured to travel separately on a public road and later to rejoin at joints; and a park-and-level interlock configured to permit a rejoin of sections only when the sections to be joined are in a parked state and a level state, or a state within a permitted inclination.""")

# PN-7 draft claim 1 (optional-drafted; not found as the earlier words)
PN7_C1 = clean("""1. A sewage ride-through apparatus for a building, comprising: a sewage-rated pump (1602) in a pit (1600); a level sensor (1604) in the pit; a ride-through store (1608) and a drive inverter (1610) connected to power the pump; a transfer switch (1614) switching the pump between utility power and the ride-through store; a solar trickle input (1612); and a spider service unit (1616) that docks at a pit docking port (1618) and removes solids from the pit into a solids haul container (1620).""")

# PN-4 draft cup/light (draft parts text)
PN4_CUP = clean("""Cup carrier (F13): In the carrier path. To hold the item in a cup form. Open cup or bowl shape. Light path (F13): Alongside the cup path. To carry the signal by light. Optical fibre or free-space path. Cup-light coupler (F13): Between the paths. To pass items or signal between the paths.""")

def load_wm_entry(tid):
    # already in WM if needed
    return WM.get(tid)

# --- catalog + extra  modes ---
catalog = json.loads((SCR / "claims-catalog.json").read_text)
rows = catalog["rows"]
# : remove sewage ride-through independent and any sewage dependents from the claim set
def _is_sewage(r):
    plain = (r.get("plain") or r.get("text") or "")
    n = str(r.get("n") or "")
    fid = r.get("family_id") or ""
    if fid == "U-PN7" and ("Sewage" in plain or (n.endswith("1") and "carried" in n) or "sewage" in plain.lower):
        return True
    if "sewage-rated ride-through" in plain.lower or "sewage ride-through" in plain.lower:
        return True
    return False
_dropped = [r for r in rows if _is_sewage(r)]
rows = [r for r in rows if not _is_sewage(r)]
print(" dropped sewage claim rows:", len(_dropped), "remaining catalog rows:", len(rows))
for r in _dropped:
    print("  dropped", r.get("family_id"), r.get("claim_kind"), r.get("n"), (r.get("plain") or "")[:80])

NEW_MODES = [
    dict(family_id="U-PN4-PPA21", kind="unfiled-update", dest="PN-4 / PPA-21",
         title="PN-4 (PPA-21) improvements, including FIG. 12 / measuring part",
         traces=",", claim_kind="dependent", n="d-cup-stack",
         plain="License / buyer mode: just the cup stack, as its own option in the path chain.",
         text="optional PROPOSAL of a dependent / license mode from  words: a cup-stack path option, licensable on its own.",
         parts="", figs="", sources=",", lesser=True, optional=True, added=" from "),
    dict(family_id="U-PN4-PPA21", kind="unfiled-update", dest="PN-4 / PPA-21",
         title="PN-4 (PPA-21) improvements, including FIG. 12 / measuring part",
         traces=",", claim_kind="dependent", n="d-halfpipe",
         plain="License / buyer mode: more with the halfpipe, as its own option in the path chain.",
         text="optional PROPOSAL of a dependent / license mode from  words: a halfpipe path option, licensable on its own.",
         parts="", figs="", sources=",", lesser=True, optional=True, added=" from "),
    dict(family_id="U-PN4-PPA21", kind="unfiled-update", dest="PN-4 / PPA-21",
         title="PN-4 (PPA-21) improvements, including FIG. 12 / measuring part",
         traces=",", claim_kind="dependent", n="d-stacked-open-top",
         plain="License / buyer mode: fully stacked with the open at the top, as its own option in the path chain.",
         text="optional PROPOSAL of a dependent / license mode from  words: fully stacked with open at top, licensable on its own.",
         parts="", figs="", sources=",", lesser=True, optional=True, added=" from "),
    dict(family_id="U-PN4-PPA21", kind="unfiled-update", dest="PN-4 / PPA-21",
         title="PN-4 (PPA-21) improvements, including FIG. 12 / measuring part",
         traces=",", claim_kind="dependent", n="d-light-only",
         plain="License / buyer mode: the best light-only path, with fewer parts, as its own option in the path chain.",
         text="optional PROPOSAL of a dependent / license mode from  and  words: light-only / fewer-parts option, licensable on its own. The no-light case stays a mode too ().",
         parts="", figs="", sources=",,", lesser=True, optional=True, added=" from "),
]
# insert new modes after other U-PN4 dependents
idx = max(i for i,r in enumerate(rows) if r["family_id"]=="U-PN4-PPA21")
for j, nm in enumerate(NEW_MODES):
    rows.insert(idx+1+j, nm)

# also pick steam quote from inventions if better — already in WM

def quotes_for(row):
    fid, ck, n, plain = row["family_id"], row["claim_kind"], row["n"], row.get("plain") or ""
    lesser = row.get("lesser") or "lesser" in (n or "").lower or "lesser" in plain.lower
    qs = []
    flag = None  # 'needs_ok' text or None
    # lesser option
    if lesser:
        qs.append(WM[""])
        return qs, flag
    # filed NP cores
    if fid in CLAIM_TO_FILED and ck == "independent":
        return filed_quotes(CLAIM_TO_FILED[fid]), flag
    # specific overrides
    if fid == "U-PN7" and ("Sewage" in plain or n.endswith("1") and "carried" in n):
        # : these rows are dropped from the catalog before this function runs.
        flag = "held unclaimed — do not file as the ()"
        qs = [WM["-2"]]
        return qs, flag
    if fid == "U-PN6" and ("warmth" in plain.lower or n == "d1"):
        return [WM[""]], flag
    if fid == "U-PN4-PPA21" and "F13" in n:
        return [WM[""], WM[""], Q(PN4_CUP, "Unfiled PN-4 / PPA-21 draft (), cup + light-path parts list", "", "PN-4 F13 parts", "draft")], flag
    if fid == "U-PN4-PPA21" and "proposed B" in n:
        # level-enough: filed PPA-1 has a level sensor; approved the wording on  (“1 yes”)
        fq = filed_quotes("PPA-1", limit=1)
        flag = None
        note = Q(
            "The filed service-vehicle text already has a level sensor (see the quote above). Card P57 asked what should count as “level enough” and how that check would be used. The “test-chosen method, no numeric threshold” line was my wording to leave the exact rule to tests. On Nov 29, 2026 you approved that wording (: “1 yes”). This page logs that as your approval of that wording.",
            "note: my earlier wording, approved by you on ",
            "Nov 29, 2026", " item 1", "note")
        return fq + [WM["-1"], note], flag
    if fid == "U-PN4-PPA21" and "proposed A" in n:
        return [WM[""]], flag
    if fid.startswith("U-PN4") and n.startswith("d-"):
        qs = [WM[""]]
        if "light" in n:
            qs.append(WM[""])
        qs.append(WM[""])
        return qs, flag
    if fid == "U-PPA19" and ck == "independent":
        return [
            WM["factory"],
            WM["roadlegal"],
            Q(PPA19_C1, "Unfiled PPA-19 draft text, claims section", "", "PPA-19 draft claim 1", "draft"),
        ], flag
    if fid == "X-A1-cooling" and "wrapped" in plain.lower:
        return [WM[""], WM[""], WM[""]], flag
    if fid in ("U-PN7", "X-A8-ice-steam") and ("Ice store" in plain or "always above" in plain or "amended 21" in n):
        return [WM[""], WM[""]], flag
    if fid in ("X-A8-ice-steam", "U-PN6") and ("riser" in plain.lower or "Isolated" in plain or "credit" in plain.lower):
        # steam words + keep
        return [WM["steam"], WM[""]], flag
    if "optical" in plain.lower or fid in ("N-FSA",) or "whole combo" in plain.lower or "whole optical" in plain.lower:
        return [WM[""]] + (filed_quotes("PPA-FS-A", 1) if fid.startswith("N-") or fid.startswith("X-") or "optical" in (row.get("title") or "").lower else []), flag

    if fid in ("U-PN5C", "X-A6-heliomesh") and ck=="independent":
        return [WM[""], WM[""], WM[""], WM[""], WM[""]][:4], flag
    if fid=="X-A9-hazmat":
        # recommendation not to hang a core independent; the hedges are the source
        return [WM[""], WM[""], WM[""]], flag
    if "fuel" in plain.lower or "store-and-fill" in plain.lower or "arms/tools" in plain.lower:
        return [WM[""]], flag
    # fuel / helpers / water aliases use search from earlier matches if we tagged them
    return None, flag  # defer

# For remaining rows, use curated fallback from earlier matches if quality-ok, else filed, else needs_ok
MATCH = json.loads((SCR / "matches-.json").read_text)
match_index = {(r["family_id"], r["claim_kind"], r["n"]): r for r in MATCH["claims"]}

JUNK = ("Status: draft, not filed", "pending", "optional PROPOSAL", "What should count")

def acceptable_auto(q, plain):
    w = q.get("words") or ""
    if any(j.lower in w.lower for j in ("pending |", "Status: draft, not filed", "Cards written:")):
        return False
    if q.get("kind") in ("log",) and "ANSWERS-LOG" in (q.get("source") or "").upper:
        return False
    # require 2 distinctive tokens from plain
    stop = set("the a an and or of to for in on at by with from as is are was were be this that not claim claims comprising wherein filed already draft existing optional mode combination generic standing alone core later".split)
    pt = [t for t in re.findall(r"[a-z0-9]{5,}", (plain or "").lower) if t not in stop]
    wt = set(re.findall(r"[a-z0-9]{5,}", w.lower))
    if pt and len(set(pt) & wt) < 2 and q.get("kind") != "filed":
        return False
    return True

def finalize(row):
    qs, flag = quotes_for(row)
    if qs is not None:
        return qs, flag
    # auto from match file with quality filter
    key = (row["family_id"], row["claim_kind"], row["n"])
    auto = match_index.get(key, {}).get("quotes") or []
    kept = []
    for q in auto:
        qq = Q(q["words"], q.get("source") or q.get("kind"), q.get("date") or "", q.get("footnote") or "", q.get("kind") or "the", q.get("cut", False))
        if acceptable_auto(q, row.get("plain") or ""):
            kept.append(qq)
        if len(kept) >= 3:
            break
    # aliases
    aliases = {
        ("X-A5-fuel", "independent", "proposed B"): ("U-PN5B", "independent", "proposed B"),
        ("X-A5-fuel", "independent", "proposed A"): ("U-PN5B", "independent", "proposed A"),
        ("X-A7-water", "independent", "proposed A"): ("U-PN5A", "independent", "proposed A"),
        ("X-A7-water", "independent", "proposed B"): ("U-PN5A", "independent", "proposed B"),
    }
    if (not kept) and key in aliases:
        other = match_index.get(aliases[key], {})
        for q in other.get("quotes") or []:
            if acceptable_auto(q, other.get("plain") or row.get("plain") or ""):
                kept.append(Q(q["words"], q.get("source") or "", q.get("date") or "", q.get("footnote") or "", q.get("kind") or "the", q.get("cut", False)))
    if kept:
        return kept[:3], None
    # last resort: if family maps to filed, use that even for dependents that aren't lesser? only if independent already handled
    flag = "my wording — needs your OK or drop"
    return [], flag

built = []
needs = []
for row in rows:
    qs, flag = finalize(row)
    rec = dict(row)
    rec["quotes"] = qs
    rec["flag"] = flag
    if flag and str(flag).startswith("held unclaimed"):
        rec["held"] = True
        continue
    if (not qs) or flag == "my wording — needs your OK or drop":
        # still list if flagged even with draft quote
        if flag:
            needs.append(rec)
        elif not qs:
            rec["flag"] = "my wording — needs your OK or drop"
            needs.append(rec)
    built.append(rec)

print("rows", len(built), "flagged_or_empty", len(needs))
for r in needs:
    print(" ", r["family_id"], r["claim_kind"], r["n"], "quotes", len(r["quotes"]), r["flag"])

# drawings
sys.path.insert(0, str(DRAW / "scratch"))
from family_defs import family_defs
draw_built = []
draw_needs = []
for fam in family_defs:
    pref = DRAW_TO_FILED.get(fam["id"])
    qs = []
    flag = None
    if pref:
        qs = filed_quotes(pref, 2)
    elif fam["id"] == "A-PN4-FIG12":
        qs = [WM[""], WM[""]]
    elif fam["id"] == "A-MARKS-P75-P78":
        flag = None
        qs = [WM["-3"], Q(
            "These unique mark bands (intake 2101+, path 2201+, and the rest) were reserved so the placeholders would not be mixed up with your already-used part numbers. That bookkeeping was optional work (). You may still change it. It is not itself your invention. On Nov 29, 2026 you said the numbers are good as long as each is different and corresponds correctly (). The  audit checked uniqueness and correspondence, added formal rows for 48A, 60A, 60B, 48C and 60C, distinguished A-PPA-2 buoyancy-cell names 104 vs 204, and noted PN-7 1668 corresponds to B-A8 1010, with 1026 already shared.",
            "note on reserved mark bands, after your  approval",
            "Nov 29, 2026", ",  item 3", "note")]
    elif fam["id"].startswith("B-A8"):
        qs = [WM[""], WM[""]]
    elif fam["id"].startswith("B-A3") or fam["id"]=="A-FS-A":
        qs = [WM[""]] + filed_quotes("PPA-FS-A", 1)
    elif fam["id"].startswith("B-A1"):
        qs = [WM[""], WM[""]]
    elif fam["id"].startswith("B-A2"):
        qs = [WM[""], WM[""]] + filed_quotes("PPA-1", 1)
    elif fam["id"].startswith("B-A5"):
        qs = [WM[""]]
    elif fam["id"].startswith("B-A6"):
        qs = [WM[""], WM[""], WM[""]]
    elif fam["id"].startswith("B-A9"):
        qs = [WM[""], WM[""]]
    else:
        # use drawing matches if quality-ok
        dm = next((d for d in MATCH["drawings"] if d["id"]==fam["id"]), None)
        if dm:
            for q in dm.get("quotes") or []:
                if acceptable_auto(q, fam.get("title") or ""):
                    qs.append(Q(q["words"], q.get("source") or "", q.get("date") or "", q.get("footnote") or "", q.get("kind") or "the", q.get("cut", False)))
                if len(qs)>=2:
                    break
        if not qs:
            flag = "my wording — needs your OK or drop"
    rec = {"id": fam["id"], "title": fam.get("title",""), "notes": fam.get("notes",""), "traces": fam.get("traces",""), "special": fam.get("special") or [], "quotes": qs, "flag": flag}
    if flag or not qs:
        if not rec["flag"]:
            rec["flag"] = "my wording — needs your OK or drop"
        draw_needs.append(rec)
    draw_built.append(rec)

print("drawings", len(draw_built), "flagged", len(draw_needs))
for d in draw_needs:
    print("  DRAW", d["id"], "quotes", len(d["quotes"]))

# persist
outj = {"claims": built, "drawings": draw_built, "needs": [
    {"family": r["family_id"], "claim": f"{r['claim_kind']} {r['n']}: {r['plain']}", "flag": r["flag"], "has_draft_quote": bool(r["quotes"])} for r in needs
], "draw_needs": [{"family": d["id"], "title": d["title"], "flag": d["flag"]} for d in draw_needs]}
(Path("repo-path/legal/09-new-ideas/run-audit-/scratch") / "v4-pages-data.json").write_text(json.dumps(outj, ensure_ascii=False, indent=2))
(Path("repo-path/legal/09-new-ideas/run-audit-/scratch") / "v4-pages-data.json").chmod(0o600)

# ---------- PDF typography ----------
styles = getSampleStyleSheet
styles.add(ParagraphStyle(name="Kicker", fontName="Times-Bold", fontSize=11, leading=14, textColor=HexColor("#222"), spaceAfter=4))
styles.add(ParagraphStyle(name="H1", fontName="Times-Bold", fontSize=18, leading=22, spaceAfter=10))
styles.add(ParagraphStyle(name="H2", fontName="Times-Bold", fontSize=16, leading=20, spaceAfter=8))
styles.add(ParagraphStyle(name="Body", fontName="Times-Roman", fontSize=13, leading=18, spaceAfter=8))
styles.add(ParagraphStyle(name="Quote", fontName="Times-Italic", fontSize=13, leading=18, leftIndent=10, rightIndent=6, spaceBefore=2, spaceAfter=8))
styles.add(ParagraphStyle(name="QuoteLabel", fontName="Times-Bold", fontSize=12, leading=16, spaceBefore=6, spaceAfter=2))
styles.add(ParagraphStyle(name="Note", fontName="Times-Roman", fontSize=9, leading=12, textColor=HexColor("#333"), spaceBefore=10))
styles.add(ParagraphStyle(name="Box", fontName="Times-Roman", fontSize=13, leading=20, spaceAfter=3))
styles.add(ParagraphStyle(name="Center", fontName="Times-Italic", fontSize=12, leading=16, alignment=TA_CENTER, spaceAfter=10))
styles.add(ParagraphStyle(name="Warn", fontName="Times-Bold", fontSize=13, leading=18, spaceAfter=8))

def P(text, style="Body"):
    return Paragraph(html.escape(text).replace("\n", "<br/>"), styles[style])

def footer(canvas, doc):
    canvas.saveState
    canvas.setFont("Times-Roman", 8)
    canvas.drawString(0.65*inch, 0.4*inch, "Draft for your review  ·  not filed  ·  v4")
    canvas.drawRightString(letter[0]-0.65*inch, 0.4*inch, f"Page {doc.page}")
    canvas.restoreState

def quote_block(story, q):
    kind = q.get("kind")
    cut = "  (excerpt of a longer message; words not changed)" if q.get("cut") else ""
    if kind == "filed":
        lab = f"Your filed words ({q['source']}){cut}:"
    elif kind == "draft":
        lab = f"From an unfiled draft, based on your words ({q['source']}){cut}:"
    elif kind == "note":
        lab = f"A plain note ({q['source']}){cut}:"
    elif kind == "needs_ok":
        lab = f"My wording — needs your OK or drop. ({q['source']}){cut}"
    else:
        # the words
        date = q.get("date") or ""
        if date and date not in q["source"]:
            lab = f"Your words ({date}){cut}:"
        else:
            lab = f"Your words ({q['source']}){cut}:" if "your words" not in (q["source"] or "").lower else f"{q['source']}{cut}:"
    story.append(P(lab, "QuoteLabel"))
    story.append(P("“" + q["words"] + "”", "Quote"))

def claim_flow(r):
    story = []
    story.append(P(r["title"], "H2"))
    kindlab = "Independent / outline" if r["claim_kind"]=="independent" else "Dependent / mode"
    story.append(P(f"{kindlab} {r['n']}", "Kicker"))
    if r.get("added"):
        story.append(P("Added in this check, from a later message of yours, so it is not missing from the set.", "Body"))
    story.append(P("What this covers, in plain language:", "QuoteLabel"))
    story.append(P(r["plain"] or "(this option is a lesser / buyer choice)", "Body"))
    if r.get("lesser") or "lesser" in (r.get("n") or "").lower:
        story.append(P("This is a lesser / buyer option, kept so you have a choice. It is not being used as the main claim if it overlaps known public art.", "Body"))
    if r.get("flag") and not r.get("quotes"):
        story.append(P("My wording — needs your OK or drop. After a full day-one search of your words master, the 18 filed texts, unfiled drafts, decisions logs, inventions log, Project-tooling shares, notebooks, and transcripts, I still do not have a saved quote of yours that this item can stand on.", "Warn"))
    for q in r.get("quotes") or []:
        quote_block(story, q)
    if r.get("optional") and r.get("text"):
        w = r["text"]
        w = re.sub(r"\b(t\d+u[a-z0-9]*)\b", "", w)
        w = re.sub(r"\(\s*(P\d+[A-Z]?|Q\d+)(,\s*(P\d+[A-Z]?|Q\d+))*\s*;?[^)]*\)", "", w)
        w = re.sub(r"\(\s*\)", "", w)
        w = re.sub(r"\s+([.,;:])", r"\1", w)
        w = re.sub(r" {2,}", " ", w).strip
        if len(w) > 800:
            w = w[:800].rsplit(" ", 1)[0] + "…"
        if r.get("flag"):
            story.append(P("My wording — needs your OK or drop:", "QuoteLabel"))
        elif r.get("quotes"):
            story.append(P("My wording, based on your words:", "QuoteLabel"))
        else:
            story.append(P("My wording — needs your OK or drop:", "QuoteLabel"))
        story.append(P(w, "Body"))
    story.append(P("Your decision:", "QuoteLabel"))
    story.append(P("[    ]  Approve", "Box"))
    story.append(P("[    ]  Change (write how on the line below)", "Box"))
    story.append(P("[    ]  Drop", "Box"))
    story.append(P("________________________________________________________________", "Box"))
    notes = []
    for q in r.get("quotes") or []:
        if q.get("footnote"):
            notes.append(str(q["footnote"]))
    if notes:
        story.append(P("Message marks or application numbers (only for the file, not the words): " + ", ".join(dict.fromkeys(notes)), "Note"))
    return story

INTRO = (
    "This is version 4 of the claim review. Versions 1, 2 and 3 were not overwritten. "
    "It keeps the full day-one source search from version 3, and applies your Nov 29, 2026 answers (). "
    "1. You approved the “level enough” / no-numeric-threshold vehicle wording (“1 yes”). That is logged as your approval of that wording. "
    "2. You said you are not sure about the sewage-rated ride-through with a solar trickle and a solids-removing spider dock (“2 not sure”). That combination is removed from all claims and kept only as an unclaimed option on the hold list. It is not filed as yours. "
    "3. On mark numbers you said they are good as long as each is different and corresponds correctly. The audit checked that, and draft parts lists were corrected where a formal row or a name was missing. "
    "For every filed family, the quote is your actual filed text (usually claim 1), with a plain date and the page. "
    "Your own chat words are in quotation marks with a plain date. Draft wording that is not your saved words is labelled plainly. "
    "I never write “no quote” here. If an item still does not rest on your saved or filed words, it is marked “My wording — needs your OK or drop.” "
    "Approve / Change / Drop boxes are kept. This is a draft for your review. Nothing has been filed, sent, or paid."
)
DECISIONS = (
    "Your words, Nov 29, 2026 (): “.” "
    "A full issue audit of the 18 filed provisionals and of everything planned for filing is in "
    "repo-path/legal/09-new-ideas/run-audit-/FULL-ISSUE-AUDIT-.md. "
    "Filed packets were not edited."
)

def build_review_pdf:
    out = P4 / "CLAIM-REVIEW-SHEETS--v4.pdf"
    doc = SimpleDocTemplate(str(out), pagesize=letter,
        leftMargin=0.65*inch, rightMargin=0.65*inch, topMargin=0.55*inch, bottomMargin=0.65*inch,
        title="Claim review v4 — your words next to each claim",
        author="the project work product (draft; for the review)")
    story = [P("Claim review — your words next to each claim (v4)", "H1"),
             P("Sunday, November 29, 2026, after  (Pacific Time). Versions 1–3 were not overwritten.", "Center"),
             P(INTRO, "Body"), P(DECISIONS, "Body"), PageBreak]
    for i, r in enumerate(built):
        if i:
            story.append(PageBreak)
        story.extend(claim_flow(r))
    story.append(PageBreak)
    story.append(P("Held unclaimed — not a claim in this review", "H1"))
    story.append(P(
        "The sewage-rated ride-through with a solar trickle and a solids-removing spider dock is not in this claim set. You said you are not sure (: “2 not sure”). It is kept only on the hold list. Do not file it as yours.",
        "Body"))
    story.append(PageBreak)
    story.append(P("Items that still need your OK or a drop", "H1"))
    story.append(P(
        "These are the items that, after the full day-one search, still do not rest only on a saved quote of yours or on your filed text. Each is labelled “My wording — needs your OK or drop” on its own page too.",
        "Body"))
    if not needs:
        story.append(P("None of the remaining claim items in this v4 review are marked “needs your OK or drop.” Approve / Change / Drop boxes are still on every claim page. The full filed and to-be-filed issue audit is a separate report.", "Body"))
    else:
        for n, r in enumerate(needs, 1):
            story.append(P(f"{n}. {r['title']} — {r['claim_kind']} {r['n']}: {r['plain'] or r['n']}", "Body"))
    doc.build(story, onFirstPage=footer, onLaterPages=footer)
    out.chmod(0o600)
    # copies
    shutil.copy2(out, P5 / out.name)
    (P5 / out.name).chmod(0o600)
    from pypdf import PdfReader
    return out, len(PdfReader(str(out)).pages)

def build_draw_pdf:
    out = DRAW / "DRAWING-INDEX-TRACE-PLAIN--v4.pdf"
    doc = SimpleDocTemplate(str(out), pagesize=letter,
        leftMargin=0.65*inch, rightMargin=0.65*inch, topMargin=0.55*inch, bottomMargin=0.65*inch,
        title="Drawing index — your words (v4)",
        author="the project work product (draft; for the review)")
    story = [P("Drawing index — your words (v4)", "H1"),
             P("Sunday, November 29, 2026, after  (Pacific Time). Versions 1–3 were not overwritten. This does not replace the first drawing index.", "Center"),
             P("For each drawing family: what the sheets are, then your words in quotation marks with a plain date and the source name. For the 18 filed families, the quote is your filed text. Message marks are only in a small note.", "Body"),
             PageBreak]
    for i, d in enumerate(draw_built):
        if i:
            story.append(PageBreak)
        story.append(P(d["title"], "H2"))
        figs = ", ".join(str(a) for a,_,_ in (d.get("special") or [])) or "standard set (list, overall, sections, steps, modes)"
        story.append(P("Figures in this set include: " + figs + ".", "Body"))
        if d.get("flag") and not d.get("quotes"):
            story.append(P("My wording — needs your OK or drop. After the full day-one search I still do not have a saved or filed quote that this drawing family can stand on.", "Warn"))
        for q in d.get("quotes") or []:
            quote_block(story, q)
        notes = [str(q.get("footnote")) for q in d.get("quotes") or [] if q.get("footnote")]
        if notes:
            story.append(P("Message marks or application numbers (only for the file, not the words): " + ", ".join(dict.fromkeys(notes)), "Note"))
    if draw_needs:
        story.append(PageBreak)
        story.append(P("Drawing families that still need your OK or a drop", "H1"))
        for n,d in enumerate(draw_needs, 1):
            story.append(P(f"{n}. {d['id']} — {d['title']}", "Body"))
    doc.build(story, onFirstPage=footer, onLaterPages=footer)
    out.chmod(0o600)
    shutil.copy2(out, P4 / out.name)
    (P4 / out.name).chmod(0o600)
    shutil.copy2(out, P5 / out.name)
    (P5 / out.name).chmod(0o600)
    from pypdf import PdfReader
    return out, len(PdfReader(str(out)).pages)

def write_markdown:
    md = ["# Claim review — your words next to each claim (v4)", "",
          "Sunday, November 29, 2026, after  (Pacific Time). Versions 1–3 were not overwritten. Draft for your review. Not filed.", "", INTRO, "", DECISIONS, ""]
    for r in built:
        md += [f"## {r['title']}", "", f"**{r['claim_kind']} {r['n']}**", "", r.get("plain") or "", ""]
        if r.get("flag") and not r.get("quotes"):
            md += ["**My wording — needs your OK or drop.**", ""]
        for q in r.get("quotes") or []:
            cut = " (excerpt of a longer message; words not changed)" if q.get("cut") else ""
            if q.get("kind")=="filed":
                lab = f"Your filed words ({q['source']}){cut}:"
            elif q.get("kind")=="draft":
                lab = f"From an unfiled draft, based on your words ({q['source']}){cut}:"
            elif q.get("kind")=="note":
                lab = f"A plain note ({q['source']}){cut}:"
            elif q.get("kind")=="needs_ok":
                lab = f"My wording — needs your OK or drop. ({q['source']}){cut}"
            else:
                lab = f"Your words ({q.get('date') or q['source']}){cut}:"
            md += [lab, "", f"> “{q['words']}”", ""]
        md += ["Your decision:", "", "[    ] Approve    [    ] Change (write how)    [    ] Drop", "", "---", ""]
    md += ["# Held unclaimed — not a claim in this review", "",
           "The sewage-rated ride-through with a solar trickle and a solids-removing spider dock is not in this claim set. You said you are not sure (: “2 not sure”). It is kept only on HOLD-LIST-.md. Do not file it as yours.", ""]
    if needs:
        md += ["# Items that still need your OK or a drop", ""]
        for n,r in enumerate(needs, 1):
            md.append(f"{n}. {r['title']} — {r['claim_kind']} {r['n']}: {r['plain'] or r['n']}")
    else:
        md += ["# Items that still need your OK or a drop", "", "None of the remaining claim items in this v4 review are marked “needs your OK or drop.” Approve / Change / Drop boxes are still on every page for your review of the claims themselves. The full filed and to-be-filed issue audit is a separate report.", ""]
    path = P4 / "CLAIM-REVIEW-SHEETS--v4.md"
    path.write_text("\n".join(md), encoding="utf-8")
    path.chmod(0o600)
    shutil.copy2(path, P5 / path.name)
    (P5 / path.name).chmod(0o600)
    # drawing md
    dmd = ["# Drawing index — your words (v4)", "", "Sunday, November 29, 2026, after  (Pacific Time). Versions 1–3 were not overwritten. This does not replace the first drawing index.", ""]
    for d in draw_built:
        dmd += [f"## {d['title']}", ""]
        for q in d.get("quotes") or []:
            dmd += [f"Your words / filed words ({q['source']}):", "", f"> “{q['words']}”", ""]
        if d.get("flag"):
            dmd += ["**My wording — needs your OK or drop.**", ""]
        dmd += ["---", ""]
    dp = DRAW / "DRAWING-INDEX-TRACE-PLAIN--v4.md"
    dp.write_text("\n".join(dmd), encoding="utf-8")
    dp.chmod(0o600)
    shutil.copy2(dp, P4 / dp.name)
    shutil.copy2(dp, P5 / dp.name)
    (P4 / dp.name).chmod(0o600)
    (P5 / dp.name).chmod(0o600)

def write_trace:
    import csv
    path = P4 / "CLAIM-TRACE--v4.csv"
    with path.open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["family","claim_kind","n","plain","source","date","footnote","quote","flag"])
        for r in built:
            if not r.get("quotes"):
                w.writerow([r["family_id"], r["claim_kind"], r["n"], r.get("plain"), "", "", "", "", r.get("flag") or ""])
            for q in r.get("quotes") or []:
                w.writerow([r["family_id"], r["claim_kind"], r["n"], r.get("plain"), q["source"], q.get("date"), q.get("footnote"), q["words"], r.get("flag") or ""])
    path.chmod(0o600)
    shutil.copy2(path, P5 / path.name)
    (P5 / path.name).chmod(0o600)

if __name__ == "__main__":
    write_markdown
    write_trace
    p, n = build_review_pdf
    print("REVIEW", p, n)
    dp, dn = build_draw_pdf
    print("DRAW", dp, dn)
    print("NEEDS", len(needs), "DRAW_NEEDS", len(draw_needs))

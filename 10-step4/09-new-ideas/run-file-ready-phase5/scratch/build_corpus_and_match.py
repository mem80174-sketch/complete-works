#!/usr/bin/env python3
"""Full day-one source corpus and claim/drawing quote match. Read-only on filed packets."""
from __future__ import annotations
import json, re, sys, subprocess, hashlib
from pathlib import Path
from collections import defaultdict
from datetime import datetime

ROOT = Path("repo-path/legal")
OUT = Path("repo-path/legal/09-new-ideas/run-file-ready-phase5-/scratch")
CORPUS = OUT / "corpus"
CLAIMS_P4 = Path("repo-path/legal/09-new-ideas/run-claims-phase4-")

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
    "PPA-18": ("64/206,175", "Nov 25, 2026"),
}

CLAIM_TO_FILED = {
    "N-PPA1": "PPA-1", "N-PPA2": "PPA-2", "N-PPA3": "PPA-3", "N-PPA4": "PPA-4",
    "N-PPA5": "PPA-5", "N-PPA6": "PPA-6", "N-FSA": "PPA-FS-A", "N-FSB": "PPA-FS-B",
    "N-FSC": "PPA-FS-C", "N-FSD": "PPA-FS-D", "N-FSE": "PPA-FS-E", "N-FSF": "PPA-FS-F",
    "N-FSG": "PPA-FS-G", "N-PPA14": "PPA-14", "N-PPA15": "PPA-15", "N-PPA16": "PPA-16",
    "N-PPA17": "PPA-17", "N-PPA18": "PPA-18",
}
DRAW_TO_FILED = {f"A-{k}": k for k in FILED_META}
# A-FS-A maps to PPA-FS-A
DRAW_TO_FILED.update({
    "A-FS-A": "PPA-FS-A", "A-FS-B": "PPA-FS-B", "A-FS-C": "PPA-FS-C",
    "A-FS-D": "PPA-FS-D", "A-FS-E": "PPA-FS-E", "A-FS-F": "PPA-FS-F", "A-FS-G": "PPA-FS-G",
    "A-PPA-1": "PPA-1", "A-PPA-2": "PPA-2", "A-PPA-3": "PPA-3", "A-PPA-4": "PPA-4",
    "A-PPA-5": "PPA-5", "A-PPA-6": "PPA-6", "A-PPA-14": "PPA-14", "A-PPA-15": "PPA-15",
    "A-PPA-16": "PPA-16", "A-PPA-17": "PPA-17", "A-PPA-18": "PPA-18",
})

STOP = set("""
the a an and or of to for in on at by with from as is are was were be been being
this that those these it its the her their your our my we you the owner she they them
not no nor if then than so such also into over under out up down only just
claim claims claimed comprising wherein further said apparatus system method
generic standing alone core later filed already draft existing optional mode
modes combination combo not a as the this that independent dependent outline
proposed carried amended lesser buyer option public art tests test chosen
""".split)

# extra query terms by family / topic
EXTRA = {
    "N-PPA2": "fibre fiber reinforced ice pykrete sawdust pulp cold core floating module buoyancy thermosyphon",
    "N-PPA3": "lightweight sandwich hull foam core cementitious pontoon PX-L PX-S skin",
    "N-PPA4": "power island compute campus co-located modular wellspring electricity cooling",
    "N-PPA5": "orbit orbital assemble return pack rechargeable sunreach solar compute block",
    "N-PPA6": "fab park repeating kit modular shell clean room multi-fab swiftforge",
    "N-PPA1": "service care vehicle self-propelled work bay lift ramp split shell roof side starhitch",
    "N-FSA": "optical memory hold until change path shorter longer value dependent prism",
    "N-FSB": "intake cone inner door indexing release",
    "N-FSC": "multi-lane path loss-map branching halfpipe lane capsule",
    "N-FSD": "edge-length store front buffer local recycle",
    "N-FSE": "function-placed regions rack frame sectioned unit material",
    "N-FSF": "control layer syldrun coordinating",
    "N-FSG": "container rack enclosure flood empty seal wall-as-rack housing",
    "N-PPA14": "compatibility bridging GPU translator CUDA software platform sealed-zone instruction",
    "N-PPA15": "marking one-way containment owner-controlled stop malicious software agents swarms sealed-bubble hand-off",
    "N-PPA16": "chambered super-cable superunit super cable garden hose path",
    "N-PPA17": "light-decoded hybrid core multi-lane converter recapture processor light instructions",
    "N-PPA18": "equal-length superlink accounting loss-follower test cores H-tree branching share spare",
    "U-PN4-PPA21": "cup shaped carrier light path stacked cup ledger measuring syldrun level vehicle halfpipe",
    "U-PN6": "isolated riser leftover steam credit tenant owner tools worker warmth vote saving",
    "U-PN7": "sewage rated ride-through solar trickle spider dock solids pump wastewater",
    "U-PPA19": "modular self-building factory road-legal split sections additive construction work units",
    "X-A1-cooling": "both sides wrapped hybrid mixed cooling block plate wrap double-sided",
    "X-A5-fuel": "flying helpers scouting hive fuel store fill arms tools depot switch charges",
    "X-A7-water": "sectional lock vacuum seal leak sense water waste protective",
    "X-A8-ice-steam": "isolated riser leftover steam credit tenant ice above fire below",
}

SYN = {
    "fibre": ["fiber", "pykrete", "sawdust", "reinforced"],
    "fiber": ["fibre", "pykrete", "sawdust"],
    "sewage": ["wastewater", "waste water", "sewer", "solids", "spider"],
    "wrapped": ["wrap", "both sides", "double-sided", "double sided"],
    "factory": ["fab", "self-building", "self building", "modular factory"],
    "cup": ["cups", "stacked-cup", "stacked cup", "cup stack", "cup-shaped"],
    "riser": ["leftover steam", "isolated riser", "steam hookup"],
    "translator": ["CUDA", "compatibility", "GPU software"],
    "containment": ["one-way", "owner-controlled", "malicious", "marking"],
    "superlink": ["h-tree", "equal-length", "equal length", "branching"],
    "super-cable": ["super cable", "supercable", "chambered"],
    "sandwich": ["foam-cored", "foam cored", "lightweight hull"],
    "optical": ["hold-until-change", "hold until change", "light path"],
    "warmth": ["worker warmth", "tenant vote", "warming workers"],
}

MONTHS = {1:"Jan",2:"Feb",3:"Mar",4:"Apr",5:"May",6:"Jun",7:"Jul",8:"Aug",9:"Sep",10:"Oct",11:"Nov",12:"Dec"}

def plain_date(s: str) -> str:
    if not s:
        return ""
    s = s.strip
    # already like Nov 29, 2026
    m = re.search(r'(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Sept|Oct|Nov|Dec)[a-z]*\.?\s+(\d{1,2}),?\s+(\d{4})', s, re.I)
    if m:
        mon = m.group(1)[:3].title
        if mon == "Sep":
            mon = "Sep"
        return f"{mon} {int(m.group(2))}, {m.group(3)}"
    m = re.search(r'(\d{4})-(\d{2})-(\d{2})', s)
    if m:
        return f"{MONTHS[int(m.group(2))]} {int(m.group(3))}, {m.group(1)}"
    return s

def toks(text: str) -> list[str]:
    return [w for w in re.findall(r"[a-z0-9]+(?:-[a-z0-9]+)?", (text or "").lower) if len(w) >= 4 and w not in STOP]

def add_record(records, rec):
    rec = dict(rec)
    rec["text"] = (rec.get("text") or "").strip
    if len(rec["text"]) < 20:
        return
    rec["_id"] = f"{rec.get('kind')}:{rec.get('label')}:{hashlib.md5(rec['text'][:400].encode('utf-8','replace')).hexdigest[:10]}"
    records.append(rec)

def chunk_text(text: str) -> list[str]:
    text = text.replace("\r", "")
    # claims: split on numbered claims
    parts = re.split(r"\n\s*(?=\d+\.\s+[A-Z])", text)
    if len(parts) <= 1:
        parts = re.split(r"\n\s*\n+", text)
    out = []
    buf = ""
    for p in parts:
        p = p.strip
        if not p:
            continue
        if len(buf) + len(p) < 900:
            buf = (buf + "\n\n" + p).strip
        else:
            if buf:
                out.append(buf)
            buf = p if len(p) < 2500 else p[:2500]
    if buf:
        out.append(buf[:2500])
    return out or ([text[:2500]] if text.strip else [])

def extract_pdf_pages(pdf: Path) -> list[str]:
    dest = CORPUS / "unfiled" / (pdf.stem + ".txt")
    dest.parent.mkdir(parents=True, exist_ok=True)
    subprocess.check_call(["pdftotext", "-layout", "-enc", "UTF-8", str(pdf), str(dest)])
    dest.chmod(0o600)
    pages = dest.read_text(encoding="utf-8", errors="replace").split("\f")
    if pages and not pages[-1].strip:
        pages = pages[:-1]
    return pages

# ---------- build records ----------
def load_words_master(records, counts):
    sys.path.insert(0, str(CLAIMS_P4 / "scratch"))
    import parse_words
    # parse_words may expose a function; fall back to the json index + refresh
    idx_path = CLAIMS_P4 / "scratch" / "words-index-.json"
    # rebuild quickly
    text = (ROOT / "WORDS-MASTER.txt").read_text(encoding="utf-8", errors="replace")
    # reuse parse if available
    entries = {}
    if getattr(parse_words, "entries", None):
        entries = parse_words.entries
    if not entries:
        try:
            if hasattr(parse_words, "parse"):
                entries = parse_words.parse(str(ROOT / "WORDS-MASTER.txt"))
        except Exception:
            entries = {}
    if not entries:
        # robust patterns A-D from earlier work
        pat = re.compile(
            r"\[(?:t(\d+u[a-z0-9]*)\s*\|?\s*([^\]]+)\]|(?:(\d{4}-\d{2}-\d{2}[^\]]*)\]\s*t(\d+u[a-z0-9]*)))",
            re.I,
        )
        # simpler line-based
        blocks = re.split(r"\n(?=\[)", text)
        for b in blocks:
            m = re.match(r"\[t(\d+u[a-z0-9]*)\s*\|\s*([^\]]+)\]\s*(.*)", b, re.S)
            if m:
                entries["t"+m.group(1)] = {"id": "t"+m.group(1), "date": m.group(2).strip, "text": m.group(3).strip}
                continue
            m = re.match(r"\[t(\d+u[a-z0-9]*)\s+([^\]]+)\]\s*(.*)", b, re.S)
            if m:
                entries["t"+m.group(1)] = {"id": "t"+m.group(1), "date": m.group(2).strip, "text": m.group(3).strip}
                continue
            m = re.match(r"\[(\d{4}-\d{2}-\d{2}[^\]]*)\]\s*t(\d+u[a-z0-9]*)[^\n]*:\s*(.*)", b, re.S)
            if m:
                entries["t"+m.group(2)] = {"id": "t"+m.group(2), "date": m.group(1).strip, "text": m.group(3).strip}
    n = 0
    for tid, e in (entries.items if isinstance(entries, dict) else []):
        body = e.get("text") or e.get("words") or ""
        date = plain_date(e.get("date") or "")
        for ch in chunk_text(body):
            add_record(records, {
                "kind": "words-master",
                "label": f"your words, {date}" if date else "your words (words master)",
                "date": date,
                "footnote": tid,
                "family": "",
                "page": None,
                "text": ch,
                "prio": 2,
            })
            n += 1
    counts["words-master-entries"] = len(entries)
    counts["words-master-chunks"] = n
    return entries

def load_filed(records, counts):
    data = json.loads((CORPUS / "filed-pages.json").read_text)
    n = 0
    for pg in data["pages"]:
        fam = pg["family"]
        app, date = FILED_META.get(fam, ("", "filed date on the cover"))
        page = pg["page"]
        label = f"Filed {fam} text, p.{page}"
        if date:
            label += f" ({date})"
        for ch in chunk_text(pg["text"]):
            add_record(records, {
                "kind": "filed",
                "label": label,
                "date": date,
                "footnote": app,
                "family": fam,
                "page": page,
                "text": ch,
                "prio": 1 if fam else 3,
            })
            n += 1
    counts["filed-pages"] = len(data["pages"])
    counts["filed-chunks"] = n
    counts["filed-families"] = 18

def load_unfiled_pdfs(records, counts):
    files = [
        (ROOT / "ppa-19-packet-2026-11-27/PPA-19-specification-and-claims.pdf", "Unfiled PPA-19 draft text", "PPA-19"),
        (ROOT / "ppa-20-build-detail-draft/PPA-20A-specification-and-claims.pdf", "Unfiled PPA-20A draft text", "PPA-20A"),
        (ROOT / "ppa-20b-build-detail-draft/PPA-20B-specification-and-claims.pdf", "Unfiled PPA-20B draft text", "PPA-20B"),
    ]
    n = 0
    for pdf, lab, fam in files:
        if not pdf.exists:
            continue
        pages = extract_pdf_pages(pdf)
        for i, pg in enumerate(pages, 1):
            for ch in chunk_text(pg):
                add_record(records, {
                    "kind": "unfiled-draft",
                    "label": f"{lab}, p.{i}",
                    "date": "",
                    "footnote": fam,
                    "family": fam,
                    "page": i,
                    "text": ch,
                    "prio": 3,
                })
                n += 1
        counts[f"unfiled-{fam}-pages"] = len(pages)
    counts["unfiled-packet-chunks"] = n

def load_md_file(records, path: Path, kind: str, label: str, date: str = "", prio: int = 4, family: str = ""):
    if not path.exists:
        return 0
    try:
        text = path.read_text(encoding="utf-8", errors="replace")
    except Exception:
        return 0
    n = 0
    for ch in chunk_text(text):
        add_record(records, {
            "kind": kind,
            "label": label,
            "date": date,
            "footnote": path.name,
            "family": family,
            "page": None,
            "text": ch,
            "prio": prio,
        })
        n += 1
    return n

def load_drafts_and_logs(records, counts):
    drafts = [
        (ROOT / "09-new-ideas/run-pick5-/ppa21/PPA-21-IMPROVEMENTS-PROVISIONAL-DRAFT-.md", "Unfiled PN-4 / PPA-21 draft ()", "PN-4"),
        (ROOT / "09-new-ideas/run-pick5-/split/PN-5A-WATER-WASTE-AND-PROTECTIVE-WORKS-DRAFT-.md", "Unfiled PN-5A draft ()", "PN-5A"),
        (ROOT / "09-new-ideas/run-pick5-/split/PN-5B-REMOTE-POWER-AND-FUEL-DRAFT-.md", "Unfiled PN-5B draft ()", "PN-5B"),
        (ROOT / "09-new-ideas/run-pick5-/split/PN-5C-SPACE-SERVICES-DRAFT-.md", "Unfiled PN-5C draft ()", "PN-5C"),
        (ROOT / "09-new-ideas/run-pick5-/split/PN-5D-LOGISTICS-VEHICLES-AND-METHODS-DRAFT-.md", "Unfiled PN-5D draft ()", "PN-5D"),
        (ROOT / "09-new-ideas/run-pick5-/b1/PN-6-STEAM-RISER-RETROFIT-PROVISIONAL-DRAFT-.md", "Unfiled PN-6 draft ()", "PN-6"),
        (ROOT / "09-new-ideas/run-pick5-/pn7/PN-7-WATER-SIDE-RETROFITS-PROVISIONAL-DRAFT-.md", "Unfiled PN-7 draft ()", "PN-7"),
        (CLAIMS_P4 / "updated-drafts/PN-7-WATER-SIDE-RETROFITS-PROVISIONAL-DRAFT-.md", "Unfiled PN-7 updated draft ()", "PN-7"),
        (ROOT / "09-new-ideas/run-pick5-/pn3/PN-3-FIN-BLOCK-PROVISIONAL-DRAFT-.md", "Unfiled PN-3 draft ()", "PN-3"),
    ]
    n = 0
    for path, lab, fam in drafts:
        n += load_md_file(records, path, "unfiled-draft", lab, "", 3, fam)
    counts["unfiled-md-chunks"] = n
    # 02-patents source drafts (not a substitute for filed PDFs)
    n2 = 0
    for path in sorted((ROOT / "02-patents").glob("PPA-*.md")):
        n2 += load_md_file(records, path, "source-draft", f"PPA source draft ({path.name})", "", 5, path.stem.split("-")[0]+"-"+path.stem.split("-")[1] if path.stem.startswith("PPA-") else "")
    counts["02-patents-md-chunks"] = n2
    logs = [
        (ROOT / "09-new-ideas/fresh-sim-2026-11-16/project-WORDS-FROM-CHAT.txt", "early chat words file", "Nov 16, 2026"),
        (ROOT / "09-new-ideas/fresh-sim-2026-11-16/project-WORDS-FULLTEXT-CHECK.txt", "full-text words check file", "Nov 16, 2026"),
        (ROOT / "09-new-ideas/fresh-sim-2026-11-16/project-WORDS-ORIGINAL6-ERA.txt", "original-six-era words file", ""),
        (ROOT / "09-new-ideas/fresh-sim-2026-11-16/DECISIONS-ROUND-2026-11-17.md", "decisions log, Nov 17, 2026", "Nov 17, 2026"),
        (ROOT / "09-new-ideas/run-55-problems-/ANSWERS-LOG.md", "question-card answers log", ""),
        (ROOT / "09-new-ideas/run-dayone-check-/ANSWERS-LOG-.md", "day-one answers log ()", ""),
        (ROOT / "09-new-ideas/notebook-pages-/NOTEBOOK-TRANSCRIPT-.md", "notebook transcript", ""),
        (ROOT / "09-new-ideas/shared-ideas/IDEAS-LOG-SHARED.md", "Project-tooling-share ideas log", ""),
        (ROOT / "09-new-ideas/big-run-/C-SERIES-RUN-.md", "C-series run log", ""),
        (ROOT / "09-new-ideas/improve-list/project-DECISIONS.md", "project decisions file", ""),
    ]
    n3 = 0
    for path, lab, date in logs:
        n3 += load_md_file(records, path, "log", lab if not date else f"{lab}", date, 4)
    counts["log-chunks"] = n3

def load_inventions_master(records, counts):
    path = ROOT / "INVENTIONS-MASTER.md"
    text = path.read_text(encoding="utf-8", errors="replace")
    n = 0
    for line in text.splitlines:
        if not line.startswith("|"):
            continue
        cols = [c.strip for c in line.strip.strip("|").split("|")]
        if len(cols) < 4:
            continue
        label = cols[2] if len(cols) > 2 else ""
        if not label.upper.startswith("the"):
            continue
        words = cols[3]
        # strip wrapping quotes
        m = re.search(r"[“\"](.+)[”\"]", words, re.S)
        body = m.group(1) if m else words
        src = cols[4] if len(cols) > 4 else ""
        date = plain_date(src)
        if len(body) < 20:
            continue
        add_record(records, {
            "kind": "inventions-master",
            "label": f"inventions log" + (f", {date}" if date else ""),
            "date": date,
            "footnote": src[:80],
            "family": "",
            "page": None,
            "text": body,
            "prio": 3,
        })
        n += 1
    counts["inventions-master-the-rows"] = n

def load_project-tooling_and_transcripts(records, counts):
    n = 0
    skip = ("trade-secrets-private", "nuclear-private", "/sealed/", "SSA-RECORDS")
    paths = list(Path("repo-path/legal/private-log").rglob("CONVERSATION*.txt"))
    paths += list(Path("repo-path/legal/private-log").rglob("*.txt"))
    seen = set
    for path in paths:
        if str(path) in seen:
            continue
        seen.add(str(path))
        if any(s in str(path) for s in skip):
            continue
        try:
            text = path.read_text(encoding="utf-8", errors="replace")
        except Exception:
            continue
        # try to split user turns
        turns = re.split(r"\n(?=(?:User|project|You|Human|Prompt)\s*[:\-])", text, flags=re.I)
        if len(turns) < 2:
            turns = chunk_text(text)
            for ch in turns:
                add_record(records, {
                    "kind": "project-tooling-share",
                    "label": f"Project-tooling-share chat ({path.parent.name})",
                    "date": "",
                    "footnote": path.name,
                    "family": "",
                    "page": None,
                    "text": ch,
                    "prio": 4,
                })
                n += 1
        else:
            for t in turns:
                # skip obvious optional-only if labeled
                if re.match(r"(Project-tooling|Optional|System)\s*[:\-]", t, re.I):
                    continue
                for ch in chunk_text(t):
                    add_record(records, {
                        "kind": "project-tooling-share",
                        "label": f"Project-tooling-share chat ({path.parent.name})",
                        "date": "",
                        "footnote": path.name,
                        "family": "",
                        "page": None,
                        "text": ch,
                        "prio": 4,
                    })
                    n += 1
    counts["project-tooling-share-chunks"] = n
    n2 = 0
    for path in Path("repo-path/cloud-agent-transcripts").glob("*.jsonl"):
        try:
            for line in path.read_text(encoding="utf-8", errors="replace").splitlines:
                if not line.strip:
                    continue
                obj = json.loads(line)
                role = (obj.get("role") or obj.get("author") or obj.get("type") or "")
                content = obj.get("content") or obj.get("text") or ""
                if isinstance(content, list):
                    content = " ".join(str(x) for x in content)
                if not isinstance(content, str):
                    content = str(content)
                if str(role).lower not in ("user", "human", "project", "") and "user" not in str(role).lower:
                    # still keep if short and might be the? skip optional
                    if str(role).lower in ("optional", "tool", "system"):
                        continue
                for ch in chunk_text(content):
                    add_record(records, {
                        "kind": "transcript",
                        "label": "chat transcript",
                        "date": "",
                        "footnote": path.name,
                        "family": "",
                        "page": None,
                        "text": ch,
                        "prio": 5,
                    })
                    n2 += 1
        except Exception as e:
            print("transcript skip", path, e)
    counts["cloud-transcript-chunks"] = n2

def build_index(records):
    inv = defaultdict(list)
    for i, r in enumerate(records):
        for w in set(toks(r["text"])):
            inv[w].append(i)
    return inv

def query_terms(text: str) -> set[str]:
    t = toks(text)
    extra = set
    low = text.lower
    for k, vals in SYN.items:
        if k in low or k in t:
            for v in vals:
                extra.update(toks(v))
    return set(t) | extra

def score_record(rec, terms: set[str], prefer_family: str = "") -> float:
    rt = set(toks(rec["text"]))
    overlap = terms & rt
    if len(overlap) < 2:
        return 0.0
    sc = float(len(overlap))
    # bonus if distinctive (rare-ish long) terms match
    sc += 0.5 * sum(1 for w in overlap if len(w) >= 7)
    if prefer_family and rec.get("family") == prefer_family and rec.get("kind") == "filed":
        sc += 8
        # bonus for claim-like
        if re.search(r"^\s*1\.\s+A ", rec["text"]) or "What is claimed" in rec["text"] or rec["text"].lstrip.startswith("1."):
            sc += 6
        if re.search(r"The invention", rec["text"], re.I):
            sc += 3
    if rec.get("kind") == "words-master":
        sc += 2
    if rec.get("kind") == "unfiled-draft" and prefer_family and (prefer_family in (rec.get("family") or "") or rec.get("family") in prefer_family):
        sc += 4
    # penalize very generic short
    sc -= rec.get("prio", 3) * 0.05
    return sc

def excerpt(text: str, terms: set[str], limit=700) -> tuple[str, bool]:
    text = re.sub(r"[ \t]+", " ", text).strip
    # if already short
    if len(text) <= limit and (text.count("\n") <= 8 or not terms):
        return text, False
    sents = re.split(r"(?<=[.!?])\s+|\n+", text)
    scored = []
    for s in sents:
        st = set(toks(s))
        sc = len(st & terms)
        if sc:
            scored.append((sc, s.strip))
    scored.sort(key=lambda x: -x[0])
    picked = []
    used = set
    for sc, s in scored:
        if s in used:
            continue
        if sc >= 2 or (sc >= 1 and not picked):
            picked.append(s)
            used.add(s)
        if len(" ".join(picked)) >= limit or len(picked) >= 4:
            break
    if not picked:
        return text[:limit].rsplit(" ", 1)[0], True
    out = " ".join(picked)
    cut = out != text and len(out) < len(text)
    if len(out) > limit:
        out = out[:limit].rsplit(" ", 1)[0]
        cut = True
    return out, cut

def search(records, inv, query: str, prefer_family: str = "", limit=3, allow_kinds=None) -> list[dict]:
    terms = query_terms(query)
    if not terms:
        return []
    cand = set
    for w in terms:
        for i in inv.get(w, []):
            cand.add(i)
    scored = []
    for i in cand:
        rec = records[i]
        if allow_kinds and rec["kind"] not in allow_kinds:
            continue
        sc = score_record(rec, terms, prefer_family)
        if sc <= 0:
            continue
        scored.append((sc, i))
    scored.sort(key=lambda x: -x[0])
    out = []
    seen_txt = set
    for sc, i in scored:
        rec = records[i]
        words, cut = excerpt(rec["text"], terms)
        key = re.sub(r"\s+", " ", words.lower)[:200]
        if key in seen_txt:
            continue
        seen_txt.add(key)
        out.append({
            "words": words,
            "cut": cut,
            "date": rec.get("date") or "",
            "source": rec["label"],
            "kind": rec["kind"],
            "footnote": rec.get("footnote") or "",
            "family": rec.get("family") or "",
            "page": rec.get("page"),
            "score": round(sc, 2),
        })
        if len(out) >= limit:
            break
    return out

def main:
    records = []
    counts = {}
    print("loading words master...")
    entries = load_words_master(records, counts)
    print("  entries", counts.get("words-master-entries"), "chunks", counts.get("words-master-chunks"))
    print("loading filed...")
    load_filed(records, counts)
    print("  pages", counts.get("filed-pages"), "chunks", counts.get("filed-chunks"))
    print("loading unfiled packets...")
    load_unfiled_pdfs(records, counts)
    print("loading drafts and logs...")
    load_drafts_and_logs(records, counts)
    print("loading inventions master...")
    load_inventions_master(records, counts)
    print("  the rows", counts.get("inventions-master-the-rows"))
    print("loading project-tooling shares and transcripts...")
    load_project-tooling_and_transcripts(records, counts)
    counts["total-records"] = len(records)
    print("TOTAL records", len(records))
    print(json.dumps(counts, indent=2))
    inv = build_index(records)
    # persist corpus counts and a compact records meta (not full text dump of project-tooling if huge)
    (OUT / "source-counts-.json").write_text(json.dumps(counts, indent=2))
    (OUT / "source-counts-.json").chmod(0o600)

    catalog = json.loads((OUT / "claims-catalog.json").read_text)
    rows = catalog["rows"]

    # alias reuse
    aliases = {
        ("X-A5-fuel", "independent", "proposed B"): ("U-PN5B", "independent", "proposed B"),
        ("X-A5-fuel", "independent", "proposed A"): ("U-PN5B", "independent", "proposed A"),
        ("X-A7-water", "independent", "proposed A"): ("U-PN5A", "independent", "proposed A"),
        ("X-A7-water", "independent", "proposed B"): ("U-PN5A", "independent", "proposed B"),
        ("X-A8-ice-steam", "independent", "proposed A"): ("U-PN7", "independent", "amended 21"),
        ("X-A8-ice-steam", "independent", "proposed B"): ("U-PN6", "independent", "carried / proposed A"),
    }

    def prefer_for(row):
        return CLAIM_TO_FILED.get(row["family_id"], "")

    def query_for(row):
        parts = [row["plain"], row["title"], row.get("text",""), EXTRA.get(row["family_id"], "")]
        return " ".join(parts)

    results = []
    # first pass
    cache = {}
    def match_row(row, pass_extra=""):
        key = (row["family_id"], row["claim_kind"], row["n"])
        q = query_for(row) + " " + pass_extra
        pref = prefer_for(row)
        # filed families: first try filed only, then broaden
        hits = []
        if pref:
            hits = search(records, inv, q, prefer_family=pref, limit=3, allow_kinds={"filed"})
        if len(hits) < 2:
            more = search(records, inv, q, prefer_family=pref, limit=5)
            # merge unique
            have = {h["words"][:120] for h in hits}
            for h in more:
                if h["words"][:120] not in have:
                    hits.append(h)
                    have.add(h["words"][:120])
                if len(hits) >= 3:
                    break
        # lesser: always try 
        if row.get("lesser") or "lesser" in (row.get("n") or "").lower:
            lesser_hits = search(records, inv, " plenty of options for buyers ", prefer_family="", limit=2, allow_kinds={"words-master"})
            if lesser_hits:
                hits = [h for h in hits if "lesser versions" not in h["words"].lower][:2] + lesser_hits[:1]
        return hits[:3]

    # map for alias after first compute
    by_key = {}
    for row in rows:
        hits = match_row(row)
        rec = {**row, "quotes": hits, "pass": 1}
        results.append(rec)
        by_key[(row["family_id"], row["claim_kind"], row["n"])] = rec

    # apply aliases if target has quotes and source doesn't / weak
    for src, dst in aliases.items:
        if src in by_key and dst in by_key:
            if (not by_key[src]["quotes"]) or (by_key[dst]["quotes"] and by_key[src]["quotes"][0]["score"] < by_key[dst]["quotes"][0]["score"] - 1):
                # copy if destination has good quotes
                if by_key[dst]["quotes"]:
                    by_key[src]["quotes"] = by_key[dst]["quotes"]
                    by_key[src]["alias_of"] = list(dst)

    # loop: retry empties and weak (<2 overlap filed or score < 3)
    for loop in range(2, 5):
        weak = [r for r in results if not r["quotes"] or (r["quotes"] and r["quotes"][0]["score"] < 3 and r["family_id"] in CLAIM_TO_FILED)]
        if not weak:
            break
        print(f"loop {loop}: retrying {len(weak)}")
        for r in weak:
            extra = EXTRA.get(r["family_id"], "")
            # add title words from filed meta
            pref = prefer_for(r)
            extra += " " + r["plain"] + " " + r["title"]
            hits = match_row(r, extra)
            if hits and (not r["quotes"] or hits[0]["score"] >= (r["quotes"][0]["score"] if r["quotes"] else 0)):
                r["quotes"] = hits
                r["pass"] = loop

    missing = [r for r in results if not r["quotes"]]
    print("claims with quotes", sum(1 for r in results if r["quotes"]), "/", len(results), "missing", len(missing))
    for r in missing:
        print("  MISS", r["family_id"], r["claim_kind"], r["n"], ":", r["plain"][:100])

    # drawings
    sys.path.insert(0, str(ROOT / "09-new-ideas/run-drawings-phase3-/scratch"))
    from family_defs import family_defs
    drawings = []
    for fam in family_defs:
        pref = DRAW_TO_FILED.get(fam["id"], "")
        q = " ".join([fam.get("title",""), fam.get("notes",""), fam.get("traces",""), EXTRA.get(fam["id"], "")])
        # also map A-PPA-2 to N-PPA2 extras
        hits = []
        if pref:
            hits = search(records, inv, q + " " + (FILED_META.get(pref, ("",""))[0] or ""), prefer_family=pref, limit=3, allow_kinds={"filed"})
        if len(hits) < 2:
            more = search(records, inv, q, prefer_family=pref, limit=5)
            have = {h["words"][:120] for h in hits}
            for h in more:
                if h["words"][:120] not in have:
                    hits.append(h)
                if len(hits) >= 3:
                    break
        drawings.append({
            "id": fam["id"],
            "title": fam.get("title",""),
            "notes": fam.get("notes",""),
            "traces": fam.get("traces",""),
            "special": fam.get("special") or [],
            "quotes": hits[:3],
        })
    dmiss = [d for d in drawings if not d["quotes"]]
    print("drawings with quotes", sum(1 for d in drawings if d["quotes"]), "/", len(drawings), "missing", len(dmiss))
    for d in dmiss:
        print("  DRAW MISS", d["id"], d["title"][:80])

    out = {
        "counts": counts,
        "claims": results,
        "drawings": drawings,
        "claim_missing": [{"family": r["family_id"], "claim": f"{r['claim_kind']} {r['n']}: {r['plain']}"} for r in missing],
        "draw_missing": [{"family": d["id"], "title": d["title"]} for d in dmiss],
    }
    dest = OUT / "matches-.json"
    dest.write_text(json.dumps(out, ensure_ascii=False, indent=2))
    dest.chmod(0o600)
    print("WROTE", dest)
    # also stash words entry count
    print("words entries", counts.get("words-master-entries"))

if __name__ == "__main__":
    main

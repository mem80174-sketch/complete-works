#!/usr/bin/env python3
"""v2 claim review + drawing trace: the actual words, not code-like ids. Do not overwrite v1."""
from __future__ import annotations
import html, json, re, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve.parent))
from phase4_catalog import FAMILIES

ROOT = Path("/workspace/legal/09-new-ideas/run-claims-phase4-")
IDX = json.loads((ROOT / "scratch/words-index-.json").read_text)
ENTRIES = IDX["entries"]
CARDS = IDX["cards"]
# extra manual card links where the answer message header does not repeat the card id
CARDS.setdefault("P62", [])
for tid in ("", "", "", ""):
    if tid not in CARDS["P62"]:
        CARDS["P62"].append(tid)

STOP_EARLY = {
    "tests","test","claim","claims","already","filed","mode","modes","option","options",
    "later","draft","system","comprising","method","apparatus","words","with","from",
    "that","this","each","they","would","could","should","stay","stays","buyer","lesser",
    "standing","alone","public","core","outline","proposed","optional","proposal",
}
TID_RE = re.compile(r"\b(t\d+u[a-z0-9]*)\b")
CARD_RE = re.compile(r"\bP(\d{1,3})\b")
ANNOT_RE = re.compile(
    r"^(?:\((?:P\d+[^)]*|reply to[^)]*|typed answer[^)]*|question[^)]*)\)\s*:?\s*)+",
    re.I,
)


def clean_words(body: str) -> str:
    s = (body or "").strip
    # drop leading logger annotations / card labels
    s = ANNOT_RE.sub("", s)
    s = re.sub(r"^(?:P\d+\s+)", "", s)  # e.g. "P19 the fuel..."
    s = s.strip
    # unwrap a wrapping quote around the whole message or first paragraph
    if s.startswith('"'):
        # strip one layer of wrapping quotes if present at start/end
        if s.endswith('"') and s.count('"') == 2:
            s = s[1:-1].strip
        elif "\n" in s:
            first, rest = s.split("\n", 1)
            if first.endswith('"') and first.startswith('"'):
                s = first[1:-1].strip + "\n" + rest
            elif first.startswith('"'):
                s = first[1:].strip + "\n" + rest
        else:
            s = s[1:].lstrip
            if s.endswith('"'):
                s = s[:-1].rstrip
    s = s.replace("\r\n", "\n")
    # collapse 3+ newlines
    s = re.sub(r"\n{3,}", "\n\n", s)
    return s.strip


def excerpt(s: str, limit=700, prefer: str = "") -> tuple[str, bool]:
    s = s.strip
    # If a long message has several numbered answers, prefer the sentences that match the claim.
    if prefer and (len(s) > 200 or "\n" in s):
        parts = re.split(r"\n+", s)
        scored = []
        keys = [w.lower for w in re.findall(r"[a-zA-Z]{4,}", prefer)]
        keys = [w for w in keys if w not in STOP_EARLY]
        for part in parts:
            sc = sum(1 for w in set(keys) if w in part.lower)
            if sc:
                scored.append((sc, part.strip))
        if scored:
            scored.sort(key=lambda x: -x[0])
            pick = " ".join(p for _, p in scored[:4] if p)
            if pick:
                if pick != s:
                    return pick, True
    if len(s) <= limit:
        return s, False
    cut = s.rfind(".", 350, limit)
    if cut < 400:
        cut = s.rfind(" ", 350, limit)
    if cut < 400:
        cut = limit
    return s[: cut + 1].strip, True


def lookup_tid(tid: str, prefer: str = ""):
    e = ENTRIES.get(tid)
    if not e:
        return None
    words, was_cut = excerpt(clean_words(e["text"]), prefer=prefer)
    if not words:
        return None
    return {"id": tid, "date": e["plain_date"], "words": words, "cut": was_cut}


def tags_from(s: str) -> list[str]:
    if not s:
        return []
    tids = TID_RE.findall(s)
    cards = [f"P{int(n)}" for n in CARD_RE.findall(s)]
    # unique, preserve order
    out = []
    for x in tids + cards:
        if x not in out:
            out.append(x)
    return out


# Process / generic tags that should not stand in for a claim-specific quote
GENERIC = {"", "", "", "", "", ""}
LESSER = {""}

STOP = {
    "tests","test","claim","claims","already","filed","mode","modes","option","options",
    "later","draft","system","comprising","method","apparatus","words","with","from",
    "that","this","each","they","would","could","should","stay","stays","buyer","lesser",
    "standing","alone","public","core","outline","proposed","optional","proposal",
    "existing","drafted","family","families","independent","dependent","combination",
    "combo","source","sources","parts","drawings","phase","kept","keep","using",
    "based","wording","not","and","the","for","your","you","the","her","their",
    "being","been","have","has","were","was","will","into","over","under","than",
    "also","only","just","more","most","some","any","all","other","such","than",
}
def _score(qtext: str, needle: str) -> int:
    if not needle:
        return 0
    words = [w.lower for w in re.findall(r"[a-zA-Z]{4,}", needle)]
    hay = (qtext or "").lower
    return sum(1 for w in set(words) if w not in STOP and w in hay)

def _collect(tids, context, seen):
    found = []
    for tid in tids:
        if tid in seen:
            continue
        q = lookup_tid(tid, prefer=context)
        if not q:
            continue
        q = dict(q)
        q["_score"] = _score(q["words"], context) if context else 1
        found.append(q)
        seen.add(tid)
    return found

def quotes_for(tags: list[str], limit=3, prefer_claim=True, context="", allow_lesser=False) -> list[dict]:
    seen = set
    explicit = []
    cards = []
    for t in tags:
        if t in GENERIC:
            continue
        if t.startswith("t"):
            if t in LESSER and not allow_lesser:
                continue
            explicit.append(t)
        elif t.startswith("P"):
            for tid in reversed(CARDS.get(t) or []):
                if tid not in GENERIC and (allow_lesser or tid not in LESSER):
                    cards.append(tid)
    found = _collect(explicit, context, seen)
    if allow_lesser:
        found += _collect([""], context, seen)
    # Only expand card histories if we still have no explicit t-id quotes
    if not found:
        card_hits = _collect(cards, context, seen)
        found = [q for q in card_hits if q.get("_score", 0) >= 2]
    return found[:limit]


def footnote(qs: list[dict]) -> str:
    if not qs:
        return ""
    return "Message marks (only for the file, not the words): " + ", ".join(q["id"] for q in qs)



def build_review_pages:
    # ---------- build review pages (structured) ----------
    missing = []  # list of {family, claim, reason}


    def rec_missing(fam_id, claim, reason):
        missing.append({"family": fam_id, "claim": claim, "reason": reason})


    pages = []  # list of dicts for rendering


    def add_page(**k):
        pages.append(k)


    # intro
    add_page(
        kind="intro",
        title="Claim review — your words next to each claim",
        body=(
            "This is a second, easier-to-read version of the Phase 4 claim review. "
            "It does not replace the first version.\n\n"
            "For each claim you will see, in plain language, what it covers; then YOUR words, "
            "copied exactly from the words master, in quotation marks, with a plain date "
            "(for example, Nov 29, 2026). Where the claim wording is mine, it says so: "
            "“my wording, based on your words: ‘…’”.\n\n"
            "The little letter-and-number marks (like message labels) are only in a small note at the bottom, "
            "so you can see where the quote was taken from. They are not a substitute for your words.\n\n"
            "Each claim has Approve / Change / Drop boxes. These are drafts for your review. "
            "Nothing has been filed or sent."
        ),
    )

    for fam in FAMILIES:
        # family intro short page if needed? skip — go claim by claim
        for ind in fam["independents"]:
            # Claim-level sources first; family traces only as fallback
            claim_tags = tags_from(ind.get("sources", ""))
            family_tags = tags_from(fam.get("traces", ""))
            ctx = ind["plain"]
            # Core independents: do not treat the general "keep lesser versions" message as the quote for the invention itself.
            qs = quotes_for(claim_tags, limit=3, context=ctx, allow_lesser=False)
            qs = [q for q in qs if q.get("_score", 0) >= 1] or qs  # explicit t-ids may have score 0; keep them only if from claim_tags
            # If quotes came from claim tags, keep even if score is 0 (the owner pointed us there).
            if not qs:
                fb = quotes_for(family_tags, limit=3, context=ctx, allow_lesser=False)
                qs = [q for q in fb if q.get("_score", 0) >= 2]
            if not qs:
                rec_missing(fam["id"], f"independent {ind['n']}: {ind['plain']}",
                            "No words-master quote found that matches this claim. Sources: "
                            + (ind.get("sources") or fam.get("traces") or "(no source tags)"))
            add_page(
                kind="claim",
                family=fam["id"],
                family_title=fam["title"],
                dest=fam["dest"],
                claim_label=f"Independent / outline {ind['n']}",
                plain=ind["plain"].replace("The ", "Your ").replace("the ", "your "),
                my_wording=ind["text"],
                quotes=qs,
                optional=True,  # proposed claim text is optional wording
                approvals=[f"Approve this claim as drafted?", *(fam.get("approvals") or [])][:3],
                lesser=False,
            )
        for dep in fam.get("dependents") or []:
            allow_lesser = bool(dep.get("lesser")) or "lesser" in (dep.get("text","").lower + dep.get("sources","").lower) or "" in (dep.get("sources") or "")
            claim_tags = tags_from(dep.get("sources", ""))
            family_tags = tags_from(fam.get("traces", ""))
            ctx = dep["text"]
            qs = quotes_for(claim_tags, limit=2, context=ctx, allow_lesser=allow_lesser)
            if not qs:
                qs = quotes_for(family_tags, limit=2, context=ctx, allow_lesser=allow_lesser)
            if not qs:
                rec_missing(fam["id"], f"dependent {dep['n']}: {dep['text'][:160]}",
                            "No words-master quote found that matches this option. Sources: "
                            + (dep.get("sources") or "(no source tags)"))
            add_page(
                kind="claim",
                family=fam["id"],
                family_title=fam["title"],
                dest=fam["dest"],
                claim_label=f"Added option / dependent {dep['n']} (goes with {dep.get('of','')})",
                plain=dep["text"],
                my_wording=dep["text"] if dep.get("optional") else None,
                quotes=qs,
                optional=bool(dep.get("optional")),
                approvals=["Approve this option?", "Change it?", "Drop it?"],
                lesser=bool(dep.get("lesser")),
            )

    # missing summary page(s) appended at end of md/pdf too

    # ---------- markdown v2 ----------
    def md_escape_quote(s):
        return s.replace("\n", "\n> ")


    md = []
    md.append("# Claim review v2 — your words next to each claim")
    md.append("")
    md.append(" (America/Los_Angeles). Draft for your review. Nothing filed or sent. This file does not replace the first version.")
    md.append("")

    def emit_md_page(p):
        if p["kind"] == "intro":
            md.append(f"## {p['title']}")
            md.append("")
            md.append(p["body"])
            md.append("")
            return
        md.append(f"## {p['family_title']}")
        md.append("")
        md.append(f"**{p['claim_label']}**")
        md.append("")
        md.append(f"What this covers, in plain language: {p['plain']}")
        md.append("")
        if p.get("lesser"):
            md.append("This is a lesser / buyer option, kept so you have a choice. It is not being used as the main claim if it overlaps known public art.")
            md.append("")
        if p["quotes"]:
            for q in p["quotes"]:
                cut = " (excerpt of a longer message; words not changed)" if q.get("cut") else ""
                md.append(f"Your words ({q['date']}){cut}:")
                md.append("")
                md.append(f"> “{md_escape_quote(q['words'])}”")
                md.append("")
        else:
            md.append("**No quote of your words was found in the words master for this item.** It may rest on an already-filed paper, an unfiled draft, or a source tag that does not point to a saved message. See the list at the end.")
            md.append("")
        if p.get("optional") and p.get("my_wording"):
            w = p["my_wording"]
            if len(w) > 900:
                w = w[:900].rsplit(" ", 1)[0] + "…"
            if p["quotes"]:
                md.append("My wording, based on your words:")
            else:
                md.append("My wording (no matching quote of your words was found in the words master for this item):")
            md.append("")
            md.append(f"> {w}")
            md.append("")
        md.append("Your decision:")
        md.append("")
        md.append("| Approve | Change (write how) | Drop |")
        md.append("|---|---|---|")
        for a in p.get("approvals") or ["Approve?"]:
            md.append(f"| ☐ {a} |  | ☐ |")
        md.append("")
        if p["quotes"]:
            md.append(f"*{footnote(p['quotes'])}*")
            md.append("")
        md.append("---")
        md.append("")

    for p in pages:
        emit_md_page(p)

    md.append("## Items with no quote of your words")
    md.append("")
    if not missing:
        md.append("Every claim or option in this review has at least one quoted message from the words master.")
    else:
        md.append("These items did not get a verbatim quote from the words master. They are listed plainly so you can see the gaps.")
        md.append("")
        for i, m in enumerate(missing, 1):
            md.append(f"{i}. **{m['family']}** — {m['claim']}")
            md.append(f"   Why: {m['reason']}")
            md.append("")

    md_path = ROOT / "CLAIM-REVIEW-SHEETS--v2.md"
    md_path.write_text("\n".join(md), encoding="utf-8")
    md_path.chmod(0o600)
    print("MD pages", len(pages), "missing", len(missing), "bytes", md_path.stat.st_size)

    # save missing json
    (ROOT / "scratch/missing-quotes-.json").write_text(json.dumps(missing, indent=2), encoding="utf-8")

    # stash pages for pdf in a pickle-free json (quotes included)
    # may be large
    (ROOT / "scratch/review-v2-pages.json").write_text(json.dumps({"pages": pages, "missing": missing}, ensure_ascii=False), encoding="utf-8")
    print("ok stash")

if __name__ == '__main__':
    build_review_pages

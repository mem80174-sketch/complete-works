#!/usr/bin/env python3
import re, json
from pathlib import Path
from datetime import datetime

text = Path("/workspace/legal/WORDS-MASTER.txt").read_text(encoding="utf-8", errors="replace")

a = list(re.finditer(r"^\[(t\d+u[a-z0-9]*)\s*(?:\|\s*)?([^\]]*)\]\s*", text, re.M))
b = list(re.finditer(r"^\[(\d{4}-\d{2}-\d{2}[^\]]*)\]\s*(t\d+u[a-z0-9]*)\b\s*", text, re.M))

hits = []
for m in a:
    hits.append((m.start(), m.end(), m.group(1), m.group(2).strip()))
for m in b:
    hits.append((m.start(), m.end(), m.group(2), m.group(1).strip()))
hits.sort(key=lambda h: h[0])
uniq = []
seen = set()
for h in hits:
    if h[0] in seen:
        continue
    seen.add(h[0])
    uniq.append(h)
hits = uniq

def plain_date(s):
    s = s or ""
    m = re.search(r"(20\d{2})-(\d{2})-(\d{2})", s)
    if m:
        return datetime(int(m.group(1)), int(m.group(2)), int(m.group(3))).strftime("%b %-d, %Y")
    m = re.search(r"(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*\.?\s+(\d{1,2}),?\s+(20\d{2})", s, re.I)
    if m:
        mo = datetime.strptime(m.group(1)[:3], "%b").month
        return datetime(int(m.group(3)), mo, int(m.group(2))).strftime("%b %-d, %Y")
    return s or "(date not on the entry)"

entries = {}
for i, h in enumerate(hits):
    start, hdr_end, tid, date_raw = h
    body_end = hits[i + 1][0] if i + 1 < len(hits) else len(text)
    body = text[hdr_end:body_end].strip()
    entries[tid] = {"id": tid, "date_raw": date_raw, "plain_date": plain_date(date_raw), "text": body}

card_index = {}
card_re = re.compile(r"\bP(\d{1,3})\b")
for tid, e in entries.items():
    head = (e["date_raw"] + "\n" + e["text"][:500])
    for num in card_re.findall(head):
        key = "P" + str(int(num))
        card_index.setdefault(key, []).append(tid)

dest = Path("/workspace/legal/09-new-ideas/run-claims-phase4-/scratch/words-index-.json")
dest.write_text(json.dumps({"count": len(entries), "entries": entries, "cards": card_index}), encoding="utf-8")
dest.chmod(0o600)
print("parsed", len(entries), "cards", len(card_index))
e = entries.get("")
print("", e["plain_date"] if e else None)
print((e["text"][:240] if e else "MISSING"))

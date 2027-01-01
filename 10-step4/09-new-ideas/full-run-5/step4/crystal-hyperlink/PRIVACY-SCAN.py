#!/usr/bin/env python3
import re, sys, json, os, collections
from pathlib import Path
root = Path(sys.argv[1]); cats = {
 "private-project-name": r"syl[\s_-]*drun", "birth/age": r"\b(date of birth|DOB|born on|birthday|birth date|birthdate)\b", "email": r"[\w.+-]+@[\w-]+\.[\w.-]+", "phone": r"(?<!\d)(\+?1[ .-]?)?\(?\d{3}\)?[ .-]\d{3}[ .-]\d{4}(?!\d)",
 "street-address": r"\b\d{1,5} [A-Z][a-z]+ (Street|St|Avenue|Ave|Road|Rd|Drive|Dr|Lane|Ln|Blvd|Court|Ct)\b", "ssn-like": r"\b\d{3}-\d{2}-\d{4}\b", "master-file-ref": r"ALL-WORDS-MASTER", "credential": r"(password|passphrase|api[_ -]?key|secret key)\s*[:=]",
 "holdgate-term": r"hold[\s_-]*gate|per[\s_-]*tooth[\s_-]*hold|clog[\s_-]*store", "capsule-term": r"capsule", "electric-path-term": r"electric[\s_-]*path|path[\s_-]*carrier|stack(ed|ing)[\s_-]*cups?|hopping[\s_-]*path|jumping[\s_-]*path|path[\s_-]*dots|electric[\s_-]*dots", "private-layer-ref": r"PRIVATE-LAYER|PRIVATE-BOOST"}
hits = collections.defaultdict(list); n = 0; nb = 0
TERMS = ("private-project-name", "holdgate-term", "capsule-term", "electric-path-term", "master-file-ref")
name_hits = collections.defaultdict(list); bin_hits = collections.defaultdict(list)
for p in root.rglob("*"):
    if p.is_file():
        rel = str(p.relative_to(root))
        for c in TERMS:
            if re.search(cats[c], rel, flags=re.I): name_hits[c].append(rel)
        if p.suffix.lower() in {".mp3", ".wav", ".png", ".npz", ".pdf", ".svg", ".html"} and ".lake" not in p.parts:
            try:
                b = p.read_bytes().decode("latin-1"); nb += 1
                for c in TERMS:
                    k = len(re.findall(cats[c], b, flags=re.I))
                    if k: bin_hits[c].append((rel, k))
            except Exception: pass
    if not p.is_file() or p.suffix.lower() not in {".md", ".json", ".csv", ".txt", ".py", ".lean", ".tex", ".sha256", ".log"} or p.name.startswith("PRIVACY-SCAN") or "PRIVACY-AUDIT" in p.name: continue
    try: s = p.read_text(errors="ignore")
    except Exception: continue
    n += 1
    for c, rx in cats.items():
        m = re.findall(rx, s, flags=re.I if c in ("holdgate-term", "capsule-term", "electric-path-term", "private-project-name", "birth/age", "master-file-ref", "credential", "private-layer-ref") else 0)
        if m: hits[c].append((str(p.relative_to(root)), len(m)))
print("text files scanned", n, "binary/media files scanned", nb)
for c in cats:
    nl = [h for h in hits[c] if ".lake" not in h[0]]; print("%-22s files %d (outside .lake %d) matches %d (outside .lake %d) | filename hits %d | media hits %d | %s" % (c, len(hits[c]), len(nl), sum(k for _, k in hits[c]), sum(k for _, k in nl), len(name_hits.get(c, [])), len(bin_hits.get(c, [])), nl[:6]))

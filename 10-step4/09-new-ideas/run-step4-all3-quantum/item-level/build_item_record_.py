#!/usr/bin/env python3
""": build the item-level Step 4 record from the reproduced  arrays."""
import csv, json, os, re, collections
import numpy as np
RUN = "/workspace/legal/09-new-ideas/run-step4-all3-quantum-"
HERE = RUN + "/item-level-"
PRIV = "/workspace/legal/trade-secrets-private/step4-item-level-"
PK = "/workspace/legal/provisional-packets-new/"
os.umask(0o077)

m = json.load(open(HERE + "/reproduced-meta-ITEM-LEVEL-.json"))
z = np.load(HERE + "/reproduced-arrays-ITEM-LEVEL-.npz")
ids, desc, origin = m["ids"], m["desc"], m["origin"]
n = len(ids); ix = {k: i for i, k in enumerate(ids)}
S, TW, neg, ispub, ispriv, okj, X = z["S"], z["TW"], z["neg"], z["ispub"], z["ispriv"], z["okj"], z["X"]
tg = m["type_groups"]
SEAL, TS = set(m["SEALROWS"]), set(m["TSROWS"])

KNOBS = [  # (column key, knob id, type label)
    ("T1a", "Q-R2-BOUNCE-RECAP-1", "Type 1"), ("T1b", "Q-R2-PARITY-ROUTER-1", "Type 1"),
    ("", "Q-R2-4K-SPECIES-MAG-1", "Type 1"), ("T1d", "Q-R2-TRIPOD-SHOTTY-1", "Type 1"),
    ("T1e", "Q-R2-FADING-WAVE-1", "Type 1"),
    ("T2a", "Q-ION-OPENMID-TRAP-1", "Type 2"), ("T2b", "Q-ION-POLAR-TIMING-012", "Type 2"),
    ("", "Q-ION-PRISM-RECAP-1", "Type 2"), ("T2d", "Q-ION-MAG-CRYO-SHIELD-1", "Type 2"),
    ("T3a", "Q-PHOT3D-ZEROVAC-1", "Type 3"), ("T3b", "Q-PHOT3D-FUSION-GOLDEN-1", "Type 3"),
    ("", "Q-PHOT3D-SNSPD-PARITY-1", "Type 3"),
    ("X", "Q-ALL3-INTEROP-TIE-1", "Cross-type"),
]
assert [k for _, k, _ in KNOBS] == [k for g in ("Type1_SolidHybrid", "Type2_TrappedIon", "Type3_Pure3DPhotonic", "CrossType_Interop") for k in tg[g]]

def ascii_(s):
    for a, b in (("\u2014", "-"), ("\u2013", "-"), ("\u2212", "-"), ("\u2010", "-"), ("\u2011", "-"), ("\u2012", "-"), ("\u2015", "-")):
        s = s.replace(a, b)
    return s

def clean(s, lim=None):
    s = ascii_(s).replace("\r", " ").replace("\n", " ").replace("|", "/").replace("\t", " ")
    s = re.sub(r"\s+", " ", s).strip()
    if lim and len(s) > lim: s = s[:lim - 3].rstrip() + "..."
    return s

# ---------- messages ----------
LM = json.load(open(PRIV + "/loader-messages-PRIVATE-.json"))
def tnum(i):
    q = re.match(r"t(\d+)u", i); return int(q.group(1)) if q else None
MSG = [x for x in LM if tnum(x["id"]) is None or tnum(x["id"]) <= 7435]
msg_date = {}
for x in MSG:
    msg_date.setdefault(x["id"], x["date"])
msg_text = collections.defaultdict(list)
for x in MSG: msg_text[x["id"]].append(x["txt"])

CHAT_RE = re.compile(r"^(ok|okay|yes|yeah|yep|nope|no|thanks|thank you|cool|nice|lol|haha|great|good|please|run|go|sure|awesome|perfect|wow|sweet|got it|sounds good|love it|ty|thx|hmm|huh|wait|what\??|why\??|how\??|ready\??|oh phew)[s!.,?\U00010000-\U0001ffff]*$", re.I)
def is_chat(txt):
    txt = txt.strip()
    return (len(txt) < 22 and bool(CHAT_RE.match(txt))) or (
        txt.endswith("?") and len(txt) < 30 and not re.search(r"(quantum|qubit|ion|photonic|0/1|dome|prism|laser|cryo|syldrun|tamper|prior|patent|all 3|three)", txt, re.I))

# ---------- privacy ----------
def private_kind(i):
    k, d, o = ids[i], desc[i], origin[i]
    mm = re.fullmatch(r"INV(\d{3})", k)
    if mm and int(mm.group(1)) in SEAL: return "sealed vault row"
    if mm and int(mm.group(1)) in TS: return "trade-secret pointer row"
    if ispriv[i]: return "private pointer (script ispriv)"
    if k.startswith(("SEAL-", "SEALED-", "NUC", "NUCLEAR-", "TS-")) or o.upper().startswith(("SEALED", "TRADE SECRET")) \
       or o.lower().startswith("private pointer") or re.search(r"^\s*(?:row#\d+\s*)?[^()]{0,80}\(private pointer", d, re.I) or k.endswith("-PTR"):
        return "sealed/trade-secret/nuclear pointer"
    return ""

# ---------- master rows ----------
def master_row(i):
    mm = re.fullmatch(r"INV(\d{3})", ids[i])
    return int(mm.group(1)) if mm else None
cited_rows = [sorted({int(r) for r in re.findall(r"(?:row\s*#|#)(\d{1,3})\b", desc[i] + " " + origin[i]) if 1 <= int(r) <= 450}) for i in range(n)]

# ---------- earliest id/date ----------
TID = re.compile(r"\bt(\d{1,4})u(a\d+)?\b")
def earliest(i):
    refs = []
    for src in (origin[i], desc[i]):
        for q in TID.finditer(src):
            refs.append((int(q.group(1)), q.group(0)))
    refs += [(int(q.group(1)), q.group(0)) for q in TID.finditer(ids[i])]
    if refs:
        num, tid = min(refs)
        d = msg_date.get(tid, "")
        if not d:
            base = re.match(r"t\d+u", tid).group(0); d = msg_date.get(base, "")
        return tid, d, "cited t-id in item origin/description" if tid not in ids[i] or TID.search(origin[i] + desc[i]) else "t-id in item id"
    q = re.search(r"#(\d{4})\b", origin[i] + " " + desc[i])
    if q and ("#" + q.group(1)) in msg_date:
        return "#" + q.group(1), msg_date["#" + q.group(1)], "cited Part A message"
    q = re.search(r"\b(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*\.?\s+\d{1,2}(?:,?\s+2026)?|\b2026-\d\d-\d\d\b|\b\d{1,2}\s+(?:Nov|Dec)\b", origin[i] + " " + desc[i])
    if q:
        return "(no message id)", q.group(0), "date text only in origin/description"
    return "", "", "not recorded in catalog entry"

# ---------- top-10 partners (original method) ----------
top_of = collections.defaultdict(list)   # item idx -> knobs for which it is a top-10 open partner
for col, k, _ in KNOBS:
    i = ix[k]
    order = [j for j in np.argsort(-TW[i]) if j != i and okj[j]][:10]
    for j in order: top_of[j].append(col)
knob_cols = {ix[k]: col for col, k, _ in KNOBS}

# ---------- spec text ----------
specs = {
    "bundle": open(PK + "MYSTERIUM-BUNDLE-001/01-MYSTERIUM-BUNDLE-001-SPECIFICATION.md", encoding="utf-8").read(),
    "q4k": open(PK + "MYSTERIUM-Q4K-001/01-MYSTERIUM-Q4K-001-SPECIFICATION.md", encoding="utf-8").read(),
}
def spec_match(i):
    k = ids[i]
    res = {}
    for name, t in specs.items():
        if len(k) >= 5 and re.search(r"(?<![A-Za-z0-9-])" + re.escape(k) + r"(?![A-Za-z0-9-])", t):
            res[name] = "yes (catalog id found in specification text)"
        else:
            res[name] = "not checked"
    return res

# ---------- message -> item mapping ----------
item_refs = []
for i in range(n):
    s = origin[i] + " " + desc[i] + " " + ids[i]
    refs = {q.group(0) for q in TID.finditer(s)}
    refs |= {"#" + q.group(1) for q in re.finditer(r"#(\d{4})\b", s) if ("#" + q.group(1)) in msg_date}
    item_refs.append(refs)
msg_to_items = collections.defaultdict(set)
for i, refs in enumerate(item_refs):
    for r in refs:
        msg_to_items[r].add(i)
        base = re.match(r"t\d+u", r)
        if base and base.group(0) != r: msg_to_items[base.group(0)].add(i)

# ---------- rows ----------
rows_open, rows_priv = [], []
status_count = collections.Counter()
type_status = {t: collections.Counter() for t in ("Type 1", "Type 2", "Type 3", "Cross-type")}
for i in range(n):
    pk = private_kind(i)
    mr = master_row(i)
    kind = ""
    if mr is not None:
        kind = "SEALED" if mr in SEAL else ("TRADE_SECRET_PTR" if mr in TS else "OPEN")
    eid, edate, ehow = earliest(i)
    pub = "PUBLIC" if (ispub[i] or origin[i].upper().startswith("PUBLIC")) else ""
    rec = collections.OrderedDict()
    rec["catalog_index"] = i + 1
    rec["item_id"] = ids[i]
    if pk:
        rec["description_or_verbatim"] = "[private: listed by id only; description kept in private file]"
        rec["earliest_id_and_date"] = "[private]"
    else:
        d = desc[i]
        quotes = re.findall(r'"([^"]{3,})"', d)
        rec["description_or_verbatim"] = clean(d)
        rec["earliest_id_and_date"] = (eid + (" (" + clean(edate) + ")" if edate else "")) if eid else "not recorded"
    rec["earliest_source"] = "[private]" if pk else ehow
    rec["inventions_master_row"] = ("row %d" % mr) if mr is not None else ""
    rec["inventions_master_kind"] = kind
    rec["other_master_rows_cited"] = "" if pk else " ".join(str(r) for r in cited_rows[i])
    rec["PUBLIC_flag"] = pub
    rec["private_pointer"] = pk
    rec["negative_physics_flag"] = "yes" if neg[i] else "no"
    rec["tag_count"] = int(X[i].sum())
    best = {}
    tested_all = True
    for col, k, typ in KNOBS:
        j = ix[k]
        if i == j:
            rec[col + "_two_way"] = "self"; rec[col + "_fwd_knob_to_item"] = "self"; rec[col + "_rev_item_to_knob"] = "self"
            continue
        tw = float(TW[j, i]); fwd = float(S[j, i]); rev = float(S[i, j])
        if not (np.isfinite(fwd) and np.isfinite(rev)): tested_all = False
        rec[col + "_two_way"] = "%.4f" % tw
        rec[col + "_fwd_knob_to_item"] = "%.4f" % fwd
        rec[col + "_rev_item_to_knob"] = "%.4f" % rev
        best[typ] = max(best.get(typ, -1e18), tw)
    for typ, key in (("Type 1", "best_two_way_type1"), ("Type 2", "best_two_way_type2"), ("Type 3", "best_two_way_type3"), ("Cross-type", "best_two_way_crosstype")):
        rec[key] = "%.4f" % best[typ] if typ in best else "self"
    allbest = max(best.values()) if best else None
    rec["best_two_way_any_quantum_knob"] = "%.4f" % allbest if allbest is not None else ""
    # status
    if neg[i]:
        st = "excluded for negative physics / over-unity"
    elif i in knob_cols or ids[i] == "HSYLCTL1":
        st = "included (quantum knob or standing control-layer knob named in the  inclusion matrix)"
    elif i in top_of:
        st = "included (top-10 partner of quantum knob " + ",".join(top_of[i]) + ")"
    elif allbest is not None and allbest <= 0:
        st = "low-ranked (two-way score <= 0 against every quantum knob)"
    elif tested_all:
        st = "tested"
    else:
        st = "NOT TESTED"
    rec["status"] = st
    # per-type status
    for typ in type_status:
        cols = [c for c, k, t in KNOBS if t == typ]
        if neg[i]: s2 = "excluded (negative physics / over-unity)"
        elif i in knob_cols and knob_cols[i] in cols: s2 = "quantum knob of this type (self)"
        elif any(c in top_of.get(i, []) for c in cols): s2 = "included (top-10 partner)"
        elif typ in best and best[typ] <= 0: s2 = "low-ranked (best two-way <= 0)"
        elif typ not in best: s2 = "quantum knob of another type"
        else: s2 = "tested"
        rec["status_" + typ.lower().replace(" ", "").replace("-", "")] = s2
        type_status[typ][s2] += 1
    status_count[st.split(" (")[0]] += 1
    sm = spec_match(i)
    rec["in_MYSTERIUM-BUNDLE-001_spec"] = sm["bundle"]
    rec["in_MYSTERIUM-Q4K-001_spec"] = sm["q4k"]
    cited = sorted(msg_to_items and item_refs[i])
    rec["message_ids_cited_by_item"] = "" if pk else " ".join(cited)
    rec["tested_against_all_13_knobs"] = "yes" if tested_all else "no"
    rows_open.append(rec)
    pr = collections.OrderedDict(rec)
    pr["description_or_verbatim"] = clean(desc[i]); pr["earliest_id_and_date"] = (eid + (" (" + clean(edate) + ")" if edate else "")) if eid else "not recorded"
    pr["earliest_source"] = ehow; pr["other_master_rows_cited"] = " ".join(str(r) for r in cited_rows[i])
    pr["message_ids_cited_by_item"] = " ".join(cited)
    rows_priv.append(pr)

cols = list(rows_open[0].keys())
def wcsv(path, rows):
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(rows)
    os.chmod(path, 0o600)
wcsv(HERE + "/INCLUSION-MATRIX-ITEM-LEVEL-.csv", rows_open)
wcsv(PRIV + "/INCLUSION-MATRIX-ITEM-LEVEL-PRIVATE-FULL-.csv", rows_priv)

# ---------- message mapping ----------
mrows = []
mcount = collections.Counter()
for x in MSG:
    its = sorted(msg_to_items.get(x["id"], set()))
    chat = is_chat(x["txt"])
    cat = "chat or question-only (script rule)" if chat else ("idea/instruction cited by catalog item(s)" if its else "idea/instruction not cited by any catalog item id reference")
    mcount[cat] += 1
    priv_items = [ids[j] for j in its if private_kind(j)]
    mrows.append(collections.OrderedDict([
        ("message_id", x["id"]), ("date", clean(x["date"])),
        ("message_class", cat),
        ("mapped_item_count", len(its)),
        ("mapped_item_ids", " ".join(ids[j] for j in its)),
        ("mapped_items_that_are_private_pointers", len(priv_items)),
    ]))
with open(HERE + "/MESSAGE-TO-ITEM-MAP-ITEM-LEVEL-.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(mrows[0].keys())); w.writeheader(); w.writerows(mrows)
os.chmod(HERE + "/MESSAGE-TO-ITEM-MAP-ITEM-LEVEL-.csv", 0o600)

# ---------- checks ----------
inv_rows_present = sorted(master_row(i) for i in range(n) if master_row(i) is not None)
checks = {
    "catalog_items": n,
    "unique_ids": len(set(ids)),
    "rows_written_open_csv": len(rows_open),
    "inventions_master_rows_expected": 450,
    "inventions_master_rows_present": len(inv_rows_present),
    "inventions_master_rows_missing": [r for r in range(1, 451) if r not in set(inv_rows_present)],
    "status_counts": dict(status_count),
    "status_by_type": {t: dict(c) for t, c in type_status.items()},
    "not_tested_items": [r["item_id"] for r in rows_open if r["tested_against_all_13_knobs"] != "yes"],
    "negative_flag_items": [ids[i] for i in range(n) if neg[i]],
    "private_items_redacted_in_open_files": sum(1 for i in range(n) if private_kind(i)),
    "private_kind_counts": dict(collections.Counter(private_kind(i) for i in range(n) if private_kind(i))),
    "public_flagged_items": sum(1 for r in rows_open if r["PUBLIC_flag"] == "PUBLIC"),
    "earliest_id_found": sum(1 for i in range(n) if earliest(i)[0].startswith(("t", "#"))),
    "earliest_date_only": sum(1 for i in range(n) if earliest(i)[0] == "(no message id)"),
    "earliest_not_recorded": sum(1 for i in range(n) if earliest(i)[2] == "not recorded in catalog entry"),
    "spec_bundle_yes": sum(1 for r in rows_open if r["in_MYSTERIUM-BUNDLE-001_spec"].startswith("yes")),
    "spec_q4k_yes": sum(1 for r in rows_open if r["in_MYSTERIUM-Q4K-001_spec"].startswith("yes")),
    "spec_bundle_yes_ids": [r["item_id"] for r in rows_open if r["in_MYSTERIUM-BUNDLE-001_spec"].startswith("yes")],
    "spec_q4k_yes_ids": [r["item_id"] for r in rows_open if r["in_MYSTERIUM-Q4K-001_spec"].startswith("yes")],
    "messages_loader_total_now": len(LM),
    "messages_through_": len(MSG),
    "messages_after__excluded": len(LM) - len(MSG),
    "message_classes": dict(mcount),
    "messages_mapped_to_at_least_one_item": sum(1 for r in mrows if r["mapped_item_count"] > 0),
    "distinct_top10_partners": len(top_of),
}
json.dump(checks, open(HERE + "/CHECKS-ITEM-LEVEL-.json", "w"), indent=2)
os.chmod(HERE + "/CHECKS-ITEM-LEVEL-.json", 0o600)
print(json.dumps(checks, indent=1))

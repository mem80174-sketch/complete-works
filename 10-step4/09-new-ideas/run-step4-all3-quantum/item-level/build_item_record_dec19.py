#!/usr/bin/env python3
"""
Dec 19, 2026 Private item-by-item records check on Step 4 item-level private records.
Closes Gap 1 (real subject-matter comparison against MYSTERIUM-BUNDLE-001 and MYSTERIUM-Q4K-001),
Gap 2 (content matching of uncited idea/instruction messages to catalog items + unmatched list),
and Gap 3 (earliest message ID and date recovery from MASTER log, INVENTIONS-MASTER, and catalog).
Writes ONLY new *-DEC19.* files beside existing *-.* files. Never modifies any packet file.
"""
import csv, json, math, os, re, collections
import numpy as np

os.umask(0o077)

RUN = "repo-path/legal/09-new-ideas/run-step4-all3-quantum-"
HERE = RUN + "/item-level-"
PRIV = "repo-path/legal/trade-secrets-private/step4-item-level-"
PK = "repo-path/legal/provisional-packets-new/"
MASTER_WORDS = "repo-path/legal/WORDS-MASTER.txt"
INV_MASTER = "repo-path/legal/INVENTIONS-MASTER.md"

SPEC_B_PATH = PK + "MYSTERIUM-BUNDLE-001/01-MYSTERIUM-BUNDLE-001-SPECIFICATION.md"
SPEC_Q_PATH = PK + "MYSTERIUM-Q4K-001/01-MYSTERIUM-Q4K-001-SPECIFICATION.md"

NON_ASCII_HYPHENS = ("\u2014", "\u2013", "\u2212", "\u2010", "\u2011", "\u2012", "\u2015", "\u00ad", "\ufe58", "\ufe63", "\uff0d")
def ascii_(s):
    if not isinstance(s, str):
        s = str(s)
    for a in NON_ASCII_HYPHENS:
        s = s.replace(a, "-")
    return s

def clean(s, lim=None):
    s = ascii_(s).replace("\r", " ").replace("\n", " ").replace("|", "/").replace("\t", " ")
    s = re.sub(r"\s+", " ", s).strip
    if lim and len(s) > lim:
        s = s[:lim - 3].rstrip + "..."
    return s

# ---------- Load reproduced  meta & arrays ----------
m = json.load(open(HERE + "/reproduced-meta-ITEM-LEVEL-.json", encoding="utf-8"))
z = np.load(HERE + "/reproduced-arrays-ITEM-LEVEL-.npz")
ids, desc, origin = m["ids"], m["desc"], m["origin"]
n = len(ids)
ix = {k: i for i, k in enumerate(ids)}
S, TW, neg, ispub, ispriv, okj, X = z["S"], z["TW"], z["neg"], z["ispub"], z["ispriv"], z["okj"], z["X"]
tg = m["type_groups"]
SEAL, TS = set(m["SEALROWS"]), set(m["TSROWS"])

KNOBS = [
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

# ---------- Privacy classification (identical to ) ----------
def private_kind(i):
    k, d, o = ids[i], desc[i], origin[i]
    mm = re.fullmatch(r"INV(\d{3})", k)
    if mm and int(mm.group(1)) in SEAL: return "sealed vault row"
    if mm and int(mm.group(1)) in TS: return "trade-secret pointer row"
    if ispriv[i]: return "private pointer (script ispriv)"
    if k.startswith(("SEAL-", "SEALED-", "NUC", "NUCLEAR-", "TS-")) or o.upper.startswith(("SEALED", "TRADE SECRET")) \
       or o.lower.startswith("private pointer") or re.search(r"^\s*(?:row#\d+\s*)?[^]{0,80}\(private pointer", d, re.I) or k.endswith("-PTR"):
        return "sealed/trade-secret/nuclear pointer"
    return ""

priv_flags = [private_kind(i) for i in range(n)]

def master_row(i):
    mm = re.fullmatch(r"INV(\d{3})", ids[i])
    return int(mm.group(1)) if mm else None

cited_rows = [sorted({int(r) for r in re.findall(r"(?:row\s*#|#)(\d{1,3})\b", desc[i] + " " + origin[i]) if 1 <= int(r) <= 450}) for i in range(n)]

# ---------- Load messages through  ----------
LM = json.load(open(PRIV + "/loader-messages-PRIVATE-.json", encoding="utf-8"))
def tnum(i):
    q = re.match(r"t(\d+)u", i, re.I)
    return int(q.group(1)) if q else None
MSG = [x for x in LM if tnum(x["id"]) is None or tnum(x["id"]) <= 7435]
assert len(MSG) == 7278, f"Expected 7278 messages through , got {len(MSG)}"
msg_id_canon = {x["id"].lower: x["id"] for x in MSG}

CHAT_RE = re.compile(r"^(ok|okay|yes|yeah|yep|nope|no|thanks|thank you|cool|nice|lol|haha|great|good|please|run|go|sure|awesome|perfect|wow|sweet|got it|sounds good|love it|ty|thx|hmm|huh|wait|what\??|why\??|how\??|ready\??|oh phew)[s!.,?\U00010000-\U0001ffff]*$", re.I)
def is_chat(txt):
    txt = txt.strip
    return (len(txt) < 22 and bool(CHAT_RE.match(txt))) or (
        txt.endswith("?") and len(txt) < 30 and not re.search(r"(quantum|qubit|ion|photonic|0/1|dome|prism|laser|cryo|syldrun|tamper|prior|patent|all 3|three)", txt, re.I))

# ==============================================================================
# GAP 3: EARLIEST MESSAGE ID AND DATE RECOVERY
# ==============================================================================
DATE_PAT = re.compile(
    r"(2026-\d\d-\d\d(?:\s+\d{1,2}:\d\d(?::\d\d)?(?:\s*[AP]M)?(?:\s*P[SD]?T)?)?|"
    r"(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*\.?\s+\d{1,2}(?:-\d{1,2})?,?\s+2026(?:\s*,?\s*\d{1,2}:\d\d(?:\s*[AP]M)?(?:\s*P[SD]?T)?)?|"
    r"(?:Nov|Dec)\s+\d{1,2}\s+2026)", re.I
)

msg_date = {}
for x in MSG:
    if x["date"].strip:
        msg_date.setdefault(x["id"].lower, clean(x["date"]))

tid_date_master = {}
with open(MASTER_WORDS, encoding="utf-8", errors="replace") as f:
    for ln in f:
        if len(ln) > 380:
            continue
        tids = re.findall(r"(?<![A-Za-z0-9])t\d{1,4}u(?:a\d+)?(?![A-Za-z])", ln, re.I)
        if tids:
            dm = DATE_PAT.search(ln)
            if dm:
                dt = clean(dm.group(1))
                for full in tids:
                    fl = full.lower
                    tid_date_master.setdefault(fl, dt)
                    base = re.match(r"t\d+u", fl).group(0)
                    tid_date_master.setdefault(base, dt)

def lookup_date(tid):
    tl = tid.lower
    if tl in msg_date: return msg_date[tl]
    base = re.match(r"t\d+u", tl)
    if base and base.group(0) in msg_date: return msg_date[base.group(0)]
    if tl in tid_date_master: return tid_date_master[tl]
    if base and base.group(0) in tid_date_master: return tid_date_master[base.group(0)]
    return ""

inv_row_info = {}
with open(INV_MASTER, encoding="utf-8", errors="replace") as f:
    for ln in f:
        qm = re.match(r"^\|\s*(\d{1,3})\s*\|(.+)$", ln)
        if qm:
            rnum = int(qm.group(1))
            if 1 <= rnum <= 450:
                inv_row_info[rnum] = ln

TID_TEXT = re.compile(r"(?<![A-Za-z0-9])t(\d{1,4})u(a\d+)?(?![A-Za-z0-9])", re.I)
TID_ID = re.compile(r"(?<![A-Za-z0-9])t(\d{1,4})u(a\d+)?(?=\d|\b|[^A-Za-z]|$)", re.I)
TS_RE = re.compile(r"(?<![A-Za-z0-9])t(\d{1,4})s(\d+)\b", re.I)
HASH_RE = re.compile(r"#(\d{4})\b")

def extract_tids(text, is_id=False):
    pat = TID_ID if is_id else TID_TEXT
    out = []
    for q in pat.finditer(text):
        num = int(q.group(1))
        if 1 <= num <= 7500:
            suffix = (q.group(2) or "").lower
            out.append((num, f"t{num}u{suffix}"))
    return out

# Compute earliest for INV001..INV450 from INVENTIONS-MASTER.md
inv_earliest = {}
for rnum in range(1, 451):
    ln = inv_row_info.get(rnum, "")
    refs = extract_tids(ln)
    if refs:
        num, tid = min(refs)
        dt = lookup_date(tid)
        if not dt:
            dm = DATE_PAT.search(ln)
            if dm: dt = clean(dm.group(1))
        inv_earliest[rnum] = (tid, dt, "INVENTIONS-MASTER.md row")
        continue
    hids = [("#" + q.group(1)) for q in HASH_RE.finditer(ln) if ("#" + q.group(1)) in msg_date]
    if hids:
        hid = min(hids)
        inv_earliest[rnum] = (hid, msg_date[hid], "INVENTIONS-MASTER.md Part A ref")
        continue
    dm = DATE_PAT.search(ln)
    if dm:
        inv_earliest[rnum] = ("(no message id)", clean(dm.group(1)), "INVENTIONS-MASTER.md date")

# Also map PPA-N -> earliest from INV001..INV034 rows in INVENTIONS-MASTER.md
ppa_earliest = {}
for rnum, ln in inv_row_info.items:
    for q in re.finditer(r"\bPPA-(\d{1,2})\b", ln):
        key = "PPA-" + q.group(1)
        if key not in ppa_earliest and rnum in inv_earliest:
            ppa_earliest[key] = inv_earliest[rnum]

earliest_rec = []
earliest_source_counts = collections.Counter
for i in range(n):
    k, d, o = ids[i], desc[i], origin[i]
    refs = extract_tids(o) + extract_tids(d) + extract_tids(k, is_id=True)
    mm = master_row(i)
    eid, edate, ehow = "", "", ""
    if refs:
        num, tid = min(refs)
        dt = lookup_date(tid)
        if not dt:
            dm = DATE_PAT.search(o + " " + d)
            if dm: dt = clean(dm.group(1))
        eid, edate = tid, dt
        ehow = "cited t-id in item origin/description" if (extract_tids(o) or extract_tids(d)) else "t-id in item id"
    if mm is not None and mm in inv_earliest:
        ieid, iedate, iehow = inv_earliest[mm]
        if not eid:
            eid, edate, ehow = ieid, iedate, iehow
        elif ieid.startswith("t") and eid.startswith("t") and tnum(ieid) < tnum(eid):
            eid, edate, ehow = ieid, iedate or edate, iehow + " (earlier than catalog text)"
        elif not edate and iedate:
            edate = iedate
    if not eid:
        hids = [("#" + q.group(1)) for q in HASH_RE.finditer(o + " " + d) if ("#" + q.group(1)) in msg_date]
        if hids:
            hid = min(hids)
            eid, edate, ehow = hid, msg_date[hid], "cited Part A message"
    if not eid:
        ts = TS_RE.findall(o + " " + d + " " + k)
        if ts:
            num = min(int(x[0]) for x in ts)
            tid = f"t{num}u"
            dt = lookup_date(tid)
            if dt:
                eid, edate, ehow = tid, dt, "derived from session turn ref (t###s####)"
    if not eid:
        c_eids = [inv_earliest[r] for r in cited_rows[i] if r in inv_earliest and inv_earliest[r][0].startswith(("t", "#"))]
        if c_eids:
            c_eids.sort(key=lambda x: (0 if x[0].startswith("#") else 1, int(re.findall(r"\d+", x[0])[0])))
            eid, edate, ehow = c_eids[0][0], c_eids[0][1], "inherited from cited master row"
    if not eid:
        qp = re.search(r"\bPPA-(\d{1,2})\b", k + " " + d + " " + o)
        if qp and ("PPA-" + qp.group(1)) in ppa_earliest:
            peid, pedate, _ = ppa_earliest["PPA-" + qp.group(1)]
            if peid.startswith(("t", "#")):
                eid, edate, ehow = peid, pedate, "inherited from filed PPA master row"
            elif pedate:
                eid, edate, ehow = "(no message id)", pedate, "date from filed PPA master row"
    if not eid:
        dm = DATE_PAT.search(o + " " + d)
        if not dm:
            dm = re.search(r"\b(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*\.?\s+\d{1,2}(?:,?\s+2026)?|\b2026-\d\d-\d\d\b|\b\d{1,2}\s+(?:Nov|Dec)\b", o + " " + d)
        if dm:
            eid, edate, ehow = "(no message id)", clean(dm.group(0)), "date text only in origin/description"
        else:
            eid, edate, ehow = "", "", "not recorded"
    earliest_rec.append((eid, edate, ehow))
    earliest_source_counts[ehow] += 1

# ==============================================================================
# GAP 1: REAL SUBJECT-MATTER COMPARISON AGAINST BOTH SPECIFICATIONS
# ==============================================================================
def parse_paragraphs(path, is_q4k=False):
    lines = open(path, encoding="utf-8").read.splitlines
    paras = []
    cur_part = "PART I" if is_q4k else "UMBRELLA"
    cur_head = "Title"
    p_buf = []
    p_start = 1
    p_num = 0
    def flush(end_ln):
        nonlocal p_buf, p_num
        txt = " ".join(x.strip for x in p_buf if x.strip)
        if txt and not re.fullmatch(r"[\|\-\s:]+", txt):
            p_num += 1
            paras.append({
                "pnum": p_num, "part": cur_part, "heading": clean(cur_head, 90),
                "line_start": p_start, "line_end": end_ln, "text": txt
            })
        p_buf = []
    for idx, ln in enumerate(lines, 1):
        if ln.startswith("#"):
            flush(idx - 1)
            h = ln.lstrip("#").strip
            if re.match(r"^PART\s+[IVX]+\b", h):
                cur_part = re.match(r"^PART\s+[IVX]+", h).group(0)
            elif h.startswith("ABSTRACT"): cur_part = "ABSTRACT"
            elif h.startswith("MODULAR COMMERCIAL LICENSING"): cur_part = "LICENSING TIERS"
            elif h.startswith("UNIFIED PARTS"): cur_part = "UNIFIED PARTS LIST"
            elif h.startswith("UNIFIED STEP-BY-STEP"): cur_part = "UNIFIED ASSEMBLY"
            elif h.startswith("PUBLIC MATERIALS"): cur_part = "PUBLIC MATERIALS"
            cur_head = h
            p_start = idx + 1
        elif not ln.strip:
            flush(idx - 1); p_start = idx + 1
        elif ln.startswith("|"):
            flush(idx - 1); p_start = idx; p_buf = [ln]; flush(idx); p_start = idx + 1
        else:
            if not p_buf: p_start = idx
            p_buf.append(ln)
    flush(len(lines))
    return paras

pb = parse_paragraphs(SPEC_B_PATH, is_q4k=False)
pq = parse_paragraphs(SPEC_Q_PATH, is_q4k=True)
spec_b_raw = open(SPEC_B_PATH, encoding="utf-8").read
spec_q_raw = open(SPEC_Q_PATH, encoding="utf-8").read

SPEC_STOP = set("""the and for with that this from into onto over under near via per are was were been being have has had not but can may will would could should shall all any each every some more most less such than then when where which while who what how why its the her our their your they them these those one two three four five six seven eight nine ten also only just even still both either neither between among through across about around within without against along during before after above below out off down back away here there now way use used using uses make made making makes built build based form part parts system systems unit units item items idea ideas thing things stuff work works working said says logged already verbatim row rows card cards turn turns add adds added adding new old full same other another open close high low big small large wide thin long short fast slow good best better top side sides end ends line lines layer layers path paths flow type types mode modes the project review patent provisional application filed filing related public private pointer sealed trade secret rule rules standing run runs step step4 combine loop matrix words direction need note number tier options physical components ordinary generic materials secrets making register tag-fix mats thin air sense own derived included middle plus because inside outside single multi dual shared standard modular compact direct active passive local global total main primary secondary first second third fourth fifth sixth seventh eighth ninth tenth level levels stage stages phase phases unit-level cross-system architecture architectural embodiment embodiments figure fig figs table list summary background field description detail detailed""".split)

def spec_tok(text):
    toks = re.findall(r"[a-z0-9][a-z0-9/-]{1,}", text.lower)
    out = []
    for t in toks:
        if t in SPEC_STOP or len(t) <= 2 or t.isdigit: continue
        if re.fullmatch(r"t\d+u[a-z0-9]*", t) or re.fullmatch(r"row#?\d+", t) or re.fullmatch(r"ppa-?\d+", t) or re.fullmatch(r"64/\d+", t): continue
        out.append(t)
    return out

def build_spec_inv_index(paras):
    N = len(paras)
    df = collections.Counter
    doc_tf, doc_len, doc_low = [], [], []
    inv = collections.defaultdict(list)
    for idx, p in enumerate(paras):
        toks = spec_tok(p["text"] + " " + p["heading"])
        tf = collections.Counter(toks)
        doc_tf.append(tf); doc_len.append(len(toks))
        doc_low.append((p["heading"] + " " + p["text"]).lower)
        for t in tf:
            df[t] += 1
            inv[t].append(idx)
    avgdl = sum(doc_len) / max(1, N)
    idf = {t: math.log((N - c + 0.5) / (c + 0.5) + 1.0) for t, c in df.items}
    return doc_tf, doc_len, avgdl, idf, doc_low, inv

b_idx = build_spec_inv_index(pb)
q_idx = build_spec_inv_index(pq)

def search_spec_fast(query_text, paras, idx_tuple):
    doc_tf, doc_len, avgdl, idf, doc_low, inv = idx_tuple
    qtoks = list(dict.fromkeys(spec_tok(query_text)))
    if not qtoks:
        return 0.0, None, [], 0, 0.0
    cand = set
    for t in qtoks:
        if t in inv:
            cand.update(inv[t])
    if not cand:
        return 0.0, None, [], 0, 0.0
    k1, b = 1.5, 0.75
    bigrams = [qtoks[k] + " " + qtoks[k+1] for k in range(len(qtoks)-1)]
    best = (0.0, None, [], 0, 0.0)
    for i in cand:
        tf = doc_tf[i]
        matched = [t for t in qtoks if t in tf]
        dl = doc_len[i]
        score = sum(idf[t] * (tf[t] * (k1 + 1)) / (tf[t] + k1 * (1 - b + b * dl / avgdl)) for t in matched)
        bgh = sum(1 for bg in bigrams if bg in doc_low[i])
        score += 3.5 * bgh
        cov = len(matched) / max(1, min(len(qtoks), 12))
        if score > best[0]:
            best = (score, paras[i], matched, bgh, cov)
    return best

Q4K_SCOPE_RE = re.compile(r"\b(quantum|qubit|qubits|qec|trapped-ion|ion trap|all-photonic|photonic|snspd|snv|t-center|purcell|serrodyne|fading-dot|fading dot|4\s*k\b|4k\b|cryo|cryogenic|superconduct|entangl|coherence|decoherence|t-gate|optical\s+router|parity\s+entry|parity\s+gate|snell|euler-bend|tripod|open-middle|stacked-cup|half-pipe|polarization-timed|golden-ratio|type-ii\s+fusion|bullseye|bragg|nanobeam|tamper-protect|potting|zeroization|racklink)\b", re.I)
BUNDLE_EXTRA_RE = re.compile(r"\b(hex-body|capsule\s+dome|dome\s+cluster|breathable\s+membrane|etfe|eptfe|active-optics\s+weave|honeycomb\s+dome|tapered-cone|foaming\s+coupler|crater-sea|sea-city|moon-pool|earth-sheltered|subsea\s+data|waste-heat\s+cascad|swim\s+lake|city-on-a-mound|mound\s+city|vertical\s+city|elevated\s+city|tube-track|octagonal\s+elevated|brine\s+valor|salt-gradient|salt\s+valor|desert-to-farmland|controlled\s+evaporation|ocean-to-crater|underwater\s+waterway|space-relay\s+hub|overhead\s+space-relay)\b", re.I)
RULE_RE = re.compile(r"\b(standing\s+rule|standing\s+rules|standing\s+apply-all\s+rule|full\s+combine\s+loop|direction,\s*100%\s*project|meta-rule|rule\s+for\s+every\s+later\s+run)\b", re.I)

# Manual curated overrides for verified edge cases (checked directly against both specs)
# - Syldrun control layer (HSYLCTL1, INV107): functional timing/scheduling/tamper-protected control layer is in both specs,
#   but "Syldrun" name/architecture is not explicitly named -> "partly found".
# - DOME-BREATHABLE-MEMBRANE-1, DOME-HYBRID-WEAVE-1, DOME-COMMS-HUB-1, DOME-CLUSTER-1, DOME-JOINTS-RIBS-1:
#   all 5 are core Part II modules of MYSTERIUM-BUNDLE-001 ("found" in Bundle, "not part of this packet" in Q4K).
# - HSPILL2 (compute campus waste heat to swim lakes / habitats): core Part IV.3 of Bundle ("found" in Bundle, "not part of this packet" in Q4K).
MANUAL_SPEC_OVERRIDES = {
    "HSYLCTL1": ("partly found", "partly found", "Functional timing/scheduling/tamper-protected control layer present; Syldrun name not explicit"),
    "INV107": ("partly found", "partly found", "Functional timing/scheduling/tamper-protected control layer present; Syldrun name not explicit"),
    "DOME-CLUSTER-1": ("found", "not part of this packet", "Part II Module A hex-body capsule dome cluster (Bundle only)"),
    "DOME-BREATHABLE-MEMBRANE-1": ("found", "not part of this packet", "Part II Module B breathable ETFE/ePTFE membrane (Bundle only)"),
    "DOME-HYBRID-WEAVE-1": ("found", "not part of this packet", "Part II Module B 20%-30% active-optics weave (Bundle only)"),
    "DOME-COMMS-HUB-1": ("found", "not part of this packet", "Part II Module C overhead space-relay comms hub (Bundle only)"),
    "DOME-JOINTS-RIBS-1": ("found", "not part of this packet", "Part II Module A.4 tapered-cone foaming couplers and thermal ribs (Bundle only)"),
    "HSPILL2": ("found", "not part of this packet", "Part IV.3 waste-heat cascading from compute pods to swim lakes and habitats (Bundle only)"),
}

def classify_spec(iid, d, is_priv, raw_spec, paras, idx_tuple, is_q4k):
    sc, p, mat, bg, cov = search_spec_fast(d, paras, idx_tuple)
    # Build evidence string (strictly zero private text for private items!)
    def mk_ev(note=""):
        if not p:
            return note or "no matching section"
        loc = f"{p['part']} | {p['heading']} (lines {p['line_start']}-{p['line_end']})"
        if is_priv:
            return loc
        if note:
            return f"{loc} [{note}]"
        return loc

    # Check manual override first
    if iid in MANUAL_SPEC_OVERRIDES:
        st_b, st_q, why = MANUAL_SPEC_OVERRIDES[iid]
        st = st_q if is_q4k else st_b
        if st == "not part of this packet":
            return st, ""
        return st, mk_ev("" if is_priv else why)

    # Check exact catalog ID in spec
    if len(iid) >= 5 and re.search(r"(?<![A-Za-z0-9-])" + re.escape(iid) + r"(?![A-Za-z0-9-])", raw_spec):
        sc2, p2, mat2, bg2, cov2 = search_spec_fast(iid + " " + d, paras, idx_tuple)
        if p2: p = p2
        return "found", mk_ev("exact catalog id and subject matter in spec")

    is_rule = bool(RULE_RE.search(d))
    in_q4k_scope = (iid.startswith("Q-") or bool(Q4K_SCOPE_RE.search(d))) and not is_rule
    in_bundle_extra = (iid.startswith("DOME-") or bool(BUNDLE_EXTRA_RE.search(d))) and not is_rule
    in_scope = in_q4k_scope if is_q4k else (in_q4k_scope or in_bundle_extra)

    # Require at least 1 matching technical bigram for "found" so long bag-of-words don't false-positive
    if (sc >= 34.0 and len(mat) >= 5 and bg >= 2) or (sc >= 26.0 and len(mat) >= 4 and bg >= 2 and cov >= 0.35) or (sc >= 42.0 and len(mat) >= 6 and bg >= 1):
        return "found", mk_ev(f"score={sc:.1f}, terms={len(mat)}, bigrams={bg}")
    if (sc >= 20.0 and len(mat) >= 4 and bg >= 1) or (sc >= 25.0 and len(mat) >= 5) or (in_scope and sc >= 16.0 and len(mat) >= 3 and bg >= 1):
        return "partly found", mk_ev(f"score={sc:.1f}, terms={len(mat)}, bigrams={bg}")
    if in_scope and (sc >= 11.0 and len(mat) >= 3):
        return "unclear", mk_ev(f"borderline score={sc:.1f}, terms={len(mat)}")
    if not in_scope and (sc >= 21.0 and len(mat) >= 4):
        return "unclear", mk_ev(f"term overlap score={sc:.1f}, terms={len(mat)}")
    if in_scope:
        return "not found", ""
    return "not part of this packet", ""

spec_b_res = []
spec_q_res = []
for i in range(n):
    is_p = bool(priv_flags[i])
    sb = classify_spec(ids[i], desc[i], is_p, spec_b_raw, pb, b_idx, is_q4k=False)
    sq = classify_spec(ids[i], desc[i], is_p, spec_q_raw, pq, q_idx, is_q4k=True)
    spec_b_res.append(sb)
    spec_q_res.append(sq)

# ==============================================================================
# GAP 2: MESSAGE-TO-ITEM MAPPING (EXACT ID CITATIONS + CONTENT MATCHING)
# ==============================================================================
# Step 2a: Exact ID citations (case-insensitive + trailing digit in item_id + INV_MASTER)
item_refs = []
msg_to_items_id = collections.defaultdict(set)
for i in range(n):
    refs = set
    for q in TID_TEXT.finditer(origin[i] + " " + desc[i]):
        refs.add(f"t{int(q.group(1))}u{(q.group(2) or '').lower}")
    for q in TID_ID.finditer(ids[i]):
        refs.add(f"t{int(q.group(1))}u{(q.group(2) or '').lower}")
    for q in HASH_RE.finditer(origin[i] + " " + desc[i]):
        h = "#" + q.group(1)
        if h in msg_id_canon: refs.add(h)
    mm = master_row(i)
    if mm is not None and mm in inv_row_info:
        ln = inv_row_info[mm]
        for q in TID_TEXT.finditer(ln):
            refs.add(f"t{int(q.group(1))}u{(q.group(2) or '').lower}")
        for q in HASH_RE.finditer(ln):
            h = "#" + q.group(1)
            if h in msg_id_canon: refs.add(h)
    item_refs.append(sorted(refs))
    for r in refs:
        if r in msg_id_canon:
            msg_to_items_id[msg_id_canon[r]].add(i)
        base = re.match(r"t\d+u", r)
        if base and base.group(0) in msg_id_canon:
            msg_to_items_id[msg_id_canon[base.group(0)]].add(i)

# Step 2b: Clean technical TF-IDF + curated project-name matching for uncited non-chat messages
MSG_STOP = SPEC_STOP | set("""please thanks thank you okay yes yeah yep nope sure cool nice great good check checks checked checking list file files pdf email gmail send sent draft drafts read write save saved update updated fix fixed look looking see know think want need like just really maybe actually going gonna gotta dont doesnt didnt cant wont isnt arent let lets put get got give gave take took keep kept tell told ask asked try tried start started stop stopped done doing project-tooling bot sir legal able rent aunt sell money lawyer erin claims claim proof drawings drawing strong pick picked reminder anything everything something nothing possible completed showing world choices choice usage broad narrow foreign license licensing tiers search wait don forget forgot cover method methods uspto patents nonprovisional nda outreach company companies buyer buyers investor investors price cost fee fees dollar dollars time today tomorrow tonight yesterday morning night evening week month year hour hours minute minutes chat message messages log note notes chart page pages link links screenshot screenshots image images video app apps website account login password sign signed signing form forms sheet sheets box folder zip download upload copy paste print back next last left right ready finish finished yet already probably very much many few lot lots kind kinds sort place area case issue problem question answer help mean means meant saying talk talking hear heard feel feels seem seems sound sounds thought plan plans test tests testing sim sims simulation simulations math audit verify verified fixing remove removed change changed create created worse worst bigger biggest smaller smallest faster fastest slower higher highest lower lowest longer shorter wider thinner thick thicker heavy lighter hard easy easier simple clean clear real true whole entire double triple extra different someone anyone everyone nobody somebody anybody everybody somewhere anywhere everywhere nowhere yea yup nah hmm huh wow lol haha omg idk imo btw fyi etc aka pro con max min avg est approx inc incl excl misc ref refs sec par col num idx val qty amt pct deg lvl ver rev std alt opt req rec def ext int sub pre post non anti auto semi poly mono""".split)

def msg_tok(text):
    out = []
    for t in re.findall(r"[a-z0-9][a-z0-9/-]{2,}", text.lower):
        if t in MSG_STOP or t.isdigit: continue
        if re.fullmatch(r"t\d+u[a-z0-9]*", t) or re.fullmatch(r"row#?\d+", t) or re.fullmatch(r"ppa-?\d+", t): continue
        out.append(t)
    return out

# Curated distinctive project/system codenames -> catalog indices
PROJECT_NAMES = [
    "starhitch", "lifehaven", "pykrete", "wellspring", "sunreach", "swiftforge",
    "syldrun", "heliomesh", "racklink", "supercable", "hyperid", "twinpath",
    "parashotty", "para-shotty", "mysterium", "serrodyne", "snspd", "etfe", "eptfe",
    "crater-sea", "sea-city", "tube-track", "mobius", "fading-dot", "open-middle",
    "stacked-cup", "half-pipe", "hex-body", "capsule dome", "city-on-a-mound",
    "crystal hyperlink", "moon-pool", "snell", "purcell", "nanobeam", "t-center",
    "bullseye", "bragg", "diamond light-trap", "tamper potting", "zeroization",
    "water highway", "swro", "desalination", "aquifer", "pykrete-x", "storecell",
]
proj_to_items = collections.defaultdict(list)
for i in range(n):
    low = (ids[i] + " " + desc[i]).lower
    for pn in PROJECT_NAMES:
        if pn in low:
            proj_to_items[pn].append(i)

# Build TF-IDF inverted index over the 3,113 catalog items
cat_df = collections.Counter
cat_tf = []
for i in range(n):
    tf = collections.Counter(msg_tok(ids[i] + " " + desc[i]))
    cat_tf.append(tf)
    for t in tf: cat_df[t] += 1

cat_idf = {t: math.log((n + 1) / (c + 1)) + 1.0 for t, c in cat_df.items}
cat_norms = []
cat_inv = collections.defaultdict(list)
for i in range(n):
    vec = {t: (1.0 + math.log(c)) * cat_idf[t] for t, c in cat_tf[i].items}
    norm = math.sqrt(sum(v*v for v in vec.values)) or 1.0
    cat_norms.append(norm)
    for t, w in vec.items:
        cat_inv[t].append((i, w))

# Sensitivity detector for redacting private/sealed text in open UNMATCHED file
SENSITIVE_RE = re.compile(r"\b(sealed|vault|trade\s+secret|nuclear|weapon|missile|bomb|warhead|classified|stealth|radar|laser\s+weapon|military|defense|drone\s+swarm|biological|chemical\s+weapon|explosive|uranium|plutonium|fission|fusion\s+bomb|emp|jammer|railgun|secret\s+sauce|nda|proprietary)\b", re.I)

msg_map_open = []
msg_map_priv = []
unmatched_open = []
unmatched_priv = []
msg_method_counts = collections.Counter
msg_class_counts = collections.Counter

for x in MSG:
    mid = x["id"]
    mdate = clean(x["date"])
    txt = x["txt"]
    chat = is_chat(txt)
    id_its = sorted(msg_to_items_id.get(mid, set))
    if chat:
        method = "chat/question-only"
        mclass = "chat or question-only (script rule)"
        its = id_its
        basis_open = "script chat/question rule" + (f" (also cited by {len(its)} item(s))" if its else "")
        basis_priv = basis_open
    elif id_its:
        method = "id-cited"
        mclass = "idea/instruction cited by catalog item(s)"
        its = id_its
        basis_open = f"exact catalog id/master citation ({len(its)} item(s))"
        basis_priv = basis_open
    else:
        # Try content matching
        low_txt = txt.lower
        # 1. Project name match
        pn_hits = {}
        for pn, item_list in proj_to_items.items:
            if re.search(r"(?<![a-z0-9])" + re.escape(pn) + r"(?![a-z0-9])", low_txt):
                for j in item_list[:5]:
                    pn_hits[j] = pn
        # 2. Technical TF-IDF cosine
        mtoks = msg_tok(txt)
        mtf = collections.Counter(mtoks)
        mvec = {t: (1.0 + math.log(c)) * cat_idf[t] for t, c in mtf.items if t in cat_idf}
        scored = []
        if mvec:
            mnorm = math.sqrt(sum(v*v for v in mvec.values)) or 1.0
            dots = collections.defaultdict(float)
            shared = collections.defaultdict(list)
            for t, mw in mvec.items:
                for j, iw in cat_inv[t]:
                    dots[j] += mw * iw
                    shared[j].append(t)
            for j, dot in dots.items:
                cos = dot / (mnorm * cat_norms[j])
                sh = shared[j]
                top_idf = max(cat_idf[t] for t in sh)
                if (cos >= 0.24 and len(sh) >= 3 and top_idf >= 3.5) or (cos >= 0.34 and len(sh) >= 2 and all(cat_idf[t] >= 4.2 for t in sh)):
                    scored.append((cos, j, sh))
            scored.sort(key=lambda z: -z[0])

        matched_ids = []
        basis_parts_open = []
        basis_parts_priv = []
        if scored:
            top_cos = scored[0][0]
            for cos, j, sh in scored[:3]:
                if cos >= top_cos * 0.85:
                    matched_ids.append(j)
            any_priv = any(priv_flags[j] for j in matched_ids)
            basis_parts_open.append(f"tfidf-cos={top_cos:.3f} (terms={len(scored[0][2])})")
            if any_priv:
                basis_parts_priv.append(f"tfidf-cos={top_cos:.3f} ({','.join(scored[0][2][:4])})")
            else:
                basis_parts_open[-1] += f" [{','.join(scored[0][2][:4])}]"
                basis_parts_priv.append(basis_parts_open[-1])
        if pn_hits:
            for j in sorted(pn_hits.keys)[:3]:
                if j not in matched_ids:
                    matched_ids.append(j)
            any_priv = any(priv_flags[j] for j in matched_ids)
            pns = sorted(set(pn_hits.values))[:3]
            if any_priv:
                basis_parts_open.append("project-name match")
            else:
                basis_parts_open.append(f"project-name={','.join(pns)}")
            basis_parts_priv.append(f"project-name={','.join(pns)}")

        if matched_ids:
            method = "content-matched"
            mclass = "idea/instruction matched to catalog item(s) by content"
            its = sorted(set(matched_ids))
            basis_open = "; ".join(basis_parts_open)
            basis_priv = "; ".join(basis_parts_priv)
        else:
            method = "unmatched idea/instruction"
            mclass = "idea/instruction unmatched after id + content pass"
            its = []
            basis_open = "no qualifying id or technical content match"
            basis_priv = basis_open

            # Add to unmatched lists (redact sensitive/private text in open file)
            is_sens = bool(SENSITIVE_RE.search(txt))
            # Also redact long technical messages (> 160 chars) in open file to avoid leaking unfiled invention text
            open_txt = "[redacted in open file; full text kept in private file]" if (is_sens or len(txt.strip) > 160) else clean(txt, 160)
            unmatched_open.append(collections.OrderedDict([
                ("message_id", mid),
                ("date", mdate),
                ("char_length", len(txt.strip)),
                ("redacted_in_open", "yes" if (is_sens or len(txt.strip) > 160) else "no"),
                ("message_text_or_redacted", open_txt),
            ]))
            unmatched_priv.append(collections.OrderedDict([
                ("message_id", mid),
                ("date", mdate),
                ("char_length", len(txt.strip)),
                ("message_text_full", clean(txt)),
            ]))

    msg_method_counts[method] += 1
    msg_class_counts[mclass] += 1
    priv_cnt = sum(1 for j in its if priv_flags[j])
    row_o = collections.OrderedDict([
        ("message_id", mid),
        ("date", mdate),
        ("message_class", mclass),
        ("match_method", method),
        ("mapped_item_count", len(its)),
        ("mapped_item_ids", " ".join(ids[j] for j in its)),
        ("mapped_items_that_are_private_pointers", priv_cnt),
        ("match_basis_or_score", clean(basis_open)),
    ])
    row_p = collections.OrderedDict(row_o)
    row_p["match_basis_or_score"] = clean(basis_priv)
    row_p["message_text_full"] = clean(txt, 500)
    msg_map_open.append(row_o)
    msg_map_priv.append(row_p)

# ==============================================================================
# BUILD ITEM-LEVEL MATRIX ROWS (OPEN + PRIVATE)
# ==============================================================================
top_of = collections.defaultdict(list)
for col, k, _ in KNOBS:
    i = ix[k]
    order = [j for j in np.argsort(-TW[i]) if j != i and okj[j]][:10]
    for j in order: top_of[j].append(col)
knob_cols = {ix[k]: col for col, k, _ in KNOBS}

rows_open, rows_priv = [], []
status_count = collections.Counter
type_status = {t: collections.Counter for t in ("Type 1", "Type 2", "Type 3", "Cross-type")}
spec_b_counts = collections.Counter
spec_q_counts = collections.Counter
inc_spec_b = collections.Counter
inc_spec_q = collections.Counter

for i in range(n):
    pk = priv_flags[i]
    mr = master_row(i)
    kind = ""
    if mr is not None:
        kind = "SEALED" if mr in SEAL else ("TRADE_SECRET_PTR" if mr in TS else "OPEN")
    eid, edate, ehow = earliest_rec[i]
    eid_str = (eid + (" (" + clean(edate) + ")" if edate else "")) if eid else "not recorded"
    pub = "PUBLIC" if (ispub[i] or origin[i].upper.startswith("PUBLIC")) else ""
    rec = collections.OrderedDict
    rec["catalog_index"] = i + 1
    rec["item_id"] = ids[i]
    if pk:
        rec["description_or_verbatim"] = "[private: listed by id only; description kept in private file]"
        rec["earliest_id_and_date"] = "[private]"
    else:
        rec["description_or_verbatim"] = clean(desc[i])
        rec["earliest_id_and_date"] = eid_str
    rec["earliest_source"] = "[private]" if pk else ehow
    rec["inventions_master_row"] = ("row %d" % mr) if mr is not None else ""
    rec["inventions_master_kind"] = kind
    rec["other_master_rows_cited"] = "" if pk else " ".join(str(r) for r in cited_rows[i])
    rec["PUBLIC_flag"] = pub
    rec["private_pointer"] = pk
    rec["negative_physics_flag"] = "yes" if neg[i] else "no"
    rec["tag_count"] = int(X[i].sum)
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
    allbest = max(best.values) if best else None
    rec["best_two_way_any_quantum_knob"] = "%.4f" % allbest if allbest is not None else ""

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
    for typ in type_status:
        cols_t = [c for c, k, t in KNOBS if t == typ]
        if neg[i]: s2 = "excluded (negative physics / over-unity)"
        elif i in knob_cols and knob_cols[i] in cols_t: s2 = "quantum knob of this type (self)"
        elif any(c in top_of.get(i, []) for c in cols_t): s2 = "included (top-10 partner)"
        elif typ in best and best[typ] <= 0: s2 = "low-ranked (best two-way <= 0)"
        elif typ not in best: s2 = "quantum knob of another type"
        else: s2 = "tested"
        rec["status_" + typ.lower.replace(" ", "").replace("-", "")] = s2
        type_status[typ][s2] += 1
    status_count[st.split(" (")[0]] += 1

    sb_st, sb_ev = spec_b_res[i]
    sq_st, sq_ev = spec_q_res[i]
    rec["in_MYSTERIUM-BUNDLE-001_spec"] = sb_st
    rec["MYSTERIUM-BUNDLE-001_evidence"] = clean(sb_ev)
    rec["in_MYSTERIUM-Q4K-001_spec"] = sq_st
    rec["MYSTERIUM-Q4K-001_evidence"] = clean(sq_ev)
    spec_b_counts[sb_st] += 1
    spec_q_counts[sq_st] += 1
    if st.startswith("included"):
        inc_spec_b[sb_st] += 1
        inc_spec_q[sq_st] += 1

    rec["message_ids_cited_by_item"] = "" if pk else " ".join(item_refs[i])
    rec["tested_against_all_13_knobs"] = "yes" if tested_all else "no"
    rows_open.append(rec)

    pr = collections.OrderedDict(rec)
    pr["description_or_verbatim"] = clean(desc[i])
    pr["earliest_id_and_date"] = eid_str
    pr["earliest_source"] = ehow
    pr["other_master_rows_cited"] = " ".join(str(r) for r in cited_rows[i])
    pr["message_ids_cited_by_item"] = " ".join(item_refs[i])
    rows_priv.append(pr)

def write_csv(path, rows):
    cols = list(rows[0].keys)
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols)
        w.writeheader
        w.writerows(rows)
    os.chmod(path, 0o600)

write_csv(HERE + "/INCLUSION-MATRIX-ITEM-LEVEL-DEC19.csv", rows_open)
write_csv(PRIV + "/INCLUSION-MATRIX-ITEM-LEVEL-PRIVATE-FULL-DEC19.csv", rows_priv)
write_csv(HERE + "/MESSAGE-TO-ITEM-MAP-ITEM-LEVEL-DEC19.csv", msg_map_open)
write_csv(PRIV + "/MESSAGE-TO-ITEM-MAP-PRIVATE-FULL-DEC19.csv", msg_map_priv)
write_csv(HERE + "/UNMATCHED-IDEA-MESSAGES-DEC19.csv", unmatched_open)
write_csv(PRIV + "/UNMATCHED-IDEA-MESSAGES-PRIVATE-FULL-DEC19.csv", unmatched_priv)

# ---------- Checks JSON ----------
inv_rows_present = sorted(master_row(i) for i in range(n) if master_row(i) is not None)
earliest_id_found = sum(1 for eid, _, _ in earliest_rec if eid.startswith(("t", "#")))
earliest_id_with_date = sum(1 for eid, dt, _ in earliest_rec if eid.startswith(("t", "#")) and dt)
earliest_id_no_date = earliest_id_found - earliest_id_with_date
earliest_date_only = sum(1 for eid, _, _ in earliest_rec if eid == "(no message id)")
earliest_not_recorded = sum(1 for eid, _, _ in earliest_rec if not eid)

checks = {
    "run_label": "DEC19",
    "catalog_items": n,
    "unique_ids": len(set(ids)),
    "rows_written_open_csv": len(rows_open),
    "rows_written_private_csv": len(rows_priv),
    "inventions_master_rows_expected": 450,
    "inventions_master_rows_present": len(inv_rows_present),
    "inventions_master_rows_missing": [r for r in range(1, 451) if r not in set(inv_rows_present)],
    "status_counts": dict(status_count),
    "status_by_type": {t: dict(c) for t, c in type_status.items},
    "not_tested_items": [r["item_id"] for r in rows_open if r["tested_against_all_13_knobs"] != "yes"],
    "negative_flag_items": [ids[i] for i in range(n) if neg[i]],
    "private_items_redacted_in_open_files": sum(1 for x in priv_flags if x),
    "private_kind_counts": dict(collections.Counter(x for x in priv_flags if x)),
    "public_flagged_items": sum(1 for r in rows_open if r["PUBLIC_flag"] == "PUBLIC"),
    "gap1_bundle_spec_counts": dict(spec_b_counts),
    "gap1_q4k_spec_counts": dict(spec_q_counts),
    "gap1_included_73_bundle_counts": dict(inc_spec_b),
    "gap1_included_73_q4k_counts": dict(inc_spec_q),
    "gap2_messages_loader_total": len(LM),
    "gap2_messages_through_": len(MSG),
    "gap2_messages_after__excluded": len(LM) - len(MSG),
    "gap2_match_method_counts": dict(msg_method_counts),
    "gap2_message_class_counts": dict(msg_class_counts),
    "gap2_messages_mapped_to_at_least_one_item": sum(1 for r in msg_map_open if r["mapped_item_count"] > 0),
    "gap2_unmatched_idea_messages": len(unmatched_open),
    "gap2_unmatched_redacted_in_open": sum(1 for r in unmatched_open if r["redacted_in_open"] == "yes"),
    "gap3_earliest_id_found": earliest_id_found,
    "gap3_earliest_id_with_date": earliest_id_with_date,
    "gap3_earliest_id_missing_date": earliest_id_no_date,
    "gap3_earliest_date_only": earliest_date_only,
    "gap3_earliest_not_recorded": earliest_not_recorded,
    "gap3_earliest_source_counts": dict(earliest_source_counts),
    "distinct_top10_partners": len(top_of),
}
with open(HERE + "/CHECKS-ITEM-LEVEL-DEC19.json", "w", encoding="utf-8") as f:
    json.dump(checks, f, indent=2)
os.chmod(HERE + "/CHECKS-ITEM-LEVEL-DEC19.json", 0o600)

print(json.dumps(checks, indent=2))
print("\n=== SPOT CHECK: 10 CONTENT-MATCHED MESSAGES ===")
cm = [r for r in msg_map_priv if r["match_method"] == "content-matched"]
for r in cm[:10]:
    print(f"  {r['message_id']:8s} -> {r['mapped_item_ids']:28s} | {r['match_basis_or_score'][:45]:45s} | {r['message_text_full'][:65]}")

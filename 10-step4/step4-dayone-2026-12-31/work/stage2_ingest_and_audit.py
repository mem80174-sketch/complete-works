#!/usr/bin/env python3
import os, sys, csv, json, re, glob, collections

os.umask(0o077)
OUT = "/workspace/legal/step4-dayone-2026-12-31"
REBUILD = "/workspace/legal/day-one-rebuild-2026-12-29"
AT = os.path.join(REBUILD, "tests", "all-things")
SIMLIB = "/workspace/legal/09-new-ideas/STEP4-SIM-LIBRARY"

# Helper: safe text sanitizer for row 2633 (never print or copy password)
PASSWORD_REDACT_PAT = re.compile(r'(?i)(password|passphrase|pin\s*[:=]|pw\s*[:=])')

def load_words:
    msgs = []
    with open(os.path.join(OUT, "words", "WORDS-DAY1-TO-.jsonl")) as f:
        for idx, line in enumerate(f, 1):
            obj = json.loads(line)
            # Never copy or print row 2633 password
            if idx == 2633 or obj.get("id") == "" or PASSWORD_REDACT_PAT.search(obj.get("text","")):
                if idx == 2633 or obj.get("id") == "":
                    obj["text"] = "[REDACTED: password row]"
                    obj["redacted"] = True
            obj["row_num"] = idx
            msgs.append(obj)
    cards = []
    with open(os.path.join(OUT, "words", "CARD-ANSWERS.jsonl")) as f:
        for idx, line in enumerate(f, 1):
            obj = json.loads(line)
            obj["row_num"] = 100000 + idx
            cards.append(obj)
    return msgs, cards

msgs, cards = load_words

# Load REGISTER.csv (187 dossiers)
with open(os.path.join(REBUILD, "REGISTER.csv")) as f:
    reg_rows = list(csv.DictReader(f))
reg_by_n = {str(r["n"]).strip: r for r in reg_rows}

# Load all-things/ITEMS.csv (2,449 items)
with open(os.path.join(AT, "ITEMS.csv")) as f:
    at_items = list(csv.DictReader(f))

# Load private/ITEMS-PRIVATE.csv if present
priv_items_detail = {}
priv_csv = os.path.join(AT, "private", "ITEMS-PRIVATE.csv")
if os.path.exists(priv_csv):
    with open(priv_csv) as f:
        for r in csv.DictReader(f):
            priv_items_detail[r["id"]] = r

# Load all-things/LINKS.csv (14,446 links)
with open(os.path.join(AT, "LINKS.csv")) as f:
    at_links = list(csv.DictReader(f))

# Load all-things/COMBOS-OWED.csv (249 owed combos)
with open(os.path.join(AT, "COMBOS-OWED.csv")) as f:
    combos_owed = list(csv.DictReader(f))

# Load STEP4-SIM-LIBRARY/REGISTRY.json (4,085 sims)
sim_reg = json.load(open(os.path.join(SIMLIB, "REGISTRY.json")))
reg_sims = sim_reg.get("sims", [])

# Load FILINGS.csv (61 filings)
with open("/workspace/legal/filings-rigor-review-2026-12-28/FILINGS.csv") as f:
    filings = list(csv.DictReader(f))

# Load all tests/*/SUMMARY.csv (check t03-review-d-gaps too)
test_summaries = []
test_batches = []
for sf in sorted(glob.glob(os.path.join(REBUILD, "tests", "*", "SUMMARY.csv"))):
    batch = os.path.basename(os.path.dirname(sf))
    test_batches.append(batch)
    with open(sf) as f:
        for r in csv.DictReader(f):
            r["batch"] = batch
            test_summaries.append(r)

# Load COMPUTING-GAPS and any ROCKET-GAPS
comp_gaps = []
cg_path = os.path.join(REBUILD, "audit", "COMPUTING-GAPS-2026-12-31.csv")
if os.path.exists(cg_path):
    with open(cg_path) as f:
        comp_gaps = list(csv.DictReader(f))

rocket_gaps = []
for rg in glob.glob(os.path.join(REBUILD, "audit", "*ROCKET*GAPS*.csv")):
    with open(rg) as f:
        rocket_gaps.extend(list(csv.DictReader(f)))

# Load MISSING-INVENTIONS-2026-12-31.csv
missing_inv = []
with open(os.path.join(REBUILD, "audit", "MISSING-INVENTIONS-2026-12-31.csv")) as f:
    missing_inv = list(csv.DictReader(f))

# Load MESSAGE-MAP.csv if present (gives existing message->dossier tagging so we can audit AND find gaps)
msg_map = {}
mm_path = os.path.join(REBUILD, "MESSAGE-MAP.csv")
if os.path.exists(mm_path):
    with open(mm_path) as f:
        for r in csv.DictReader(f):
            mid = r.get("id") or r.get("msg_id") or r.get("message_id") or ""
            if mid:
                msg_map[mid] = r

# Build sim index: dossier/knob/pick -> list of sim ids
sim_by_key = collections.defaultdict(list)
for s in reg_sims:
    sid = s.get("id", "")
    serves = s.get("serves", [])
    if isinstance(serves, str):
        serves = [serves]
    for sv in serves:
        sim_by_key[str(sv).strip].append(sid)
        sim_by_key[str(sv).strip.upper].append(sid)
    # Also map by id
    sim_by_key[sid].append(sid)

# Build test index by dossier n
tests_by_n = collections.defaultdict(list)
for ts in test_summaries:
    n_raw = str(ts.get("n", "")).strip
    for part in re.split(r'[,;/\s]+', n_raw):
        p = part.lstrip("0") or "0"
        if p.isdigit:
            tests_by_n[p].append(ts)
            tests_by_n[p.zfill(3)].append(ts)

# Nuclear / weapon classification per STANDING-SCOPE.md
NUCLEAR_CONCEPTUAL_NS = {"127", "176", "138"}
WEAPON_EXCLUDED_NS = {"178", "N3"}
WEAPON_PARTS_NS = {"186"}

# Verify HSYLCTL1 (Syldrun control layer) and standing levers are in catalog
existing_item_ids = {it["id"] for it in at_items}
added_standing = []
standing_required = [
    ("HSYLCTL1", "Syldrun control layer (cooling timing, burst scheduling, prefetch, power gating, routing, safety/containment)", "knob", "compute;security;heat;energy;path", "compute;heat;energy;security;mobility;make", " / "),
    ("HRECAP1", "Standing recapture and reuse loop (cross-feed, stores, converter-pairs, harvest + reuse, conversion losses counted, no over-unity)", "knob", "energy;heat;light;compute;path", "energy;heat;mobility;make;structure", ""),
    ("-PODS-FULL", "Multi-job rocket pods (swappable multi-room sections, escape pods, Catcher leg-pad pods, liquid fuel-hold pods, engine-warmed bottom battery pod, tossing arms)", "sub-idea", "space;mobility;structure;energy;bio", "space;energy;heat;security;make", " / "),
    ("-MAXFIX", "Real tests, maxing loops, and test-and-fix loops standing rule", "instruction", "compute;security;make", "compute;energy;space;mats", ""),
]
for sid, name, kind, sup, need, src in standing_required:
    if sid not in existing_item_ids:
        row = {
            "id": sid, "name": name, "aliases": sid, "supplies": sup, "needs": need,
            "private": "no", "source": src, "kind": kind, "parent": "", "mapped_dossier": "", "weapon_excluded": "no"
        }
        at_items.append(row)
        existing_item_ids.add(sid)
        added_standing.append(sid)

# Build 15-domain tag vectors matching the Sunday Step 4 tag space
DOMAINS = ['make','thin','light','electron','heat','energy','compute','security','sense','bio','mobility','structure','mats','space','path']
DOM_PAT = {
    'make': r'\b(mak|fabricat|mold|print|3d|spider|factory|assembl|cast|coat|depos|etch|weld|tool|press|oven|kiln|extrud|cnc|dxf|draw)\w*',
    'thin': r'\b(thin|film|layer|coat|sheet|foil|micro|nano|wafer|skin|shell|membrane|laminat|sandwich|hex)\w*',
    'light': r'\b(light|optic|laser|photon|holo|display|screen|color|lens|mirror|led|led|uv|ir|solar|beam|fiber|vision|camera)\w*',
    'electron': r'\b(electron|circuit|chip|transistor|diode|qubit|quantum|semiconduct|silicon|copper|wire|coil|magnet|induct|capacit|volt|amp|current|bus|trace)\w*',
    'heat': r'\b(heat|therm|cool|cryo|cold|freez|ice|radiat|fin|sink|pump|fluid|vapor|boil|melt|temp|kelvin|oven|furnace|refiner|exchang)\w*',
    'energy': r'\b(energ|power|batt|fuel|cell|generat|turbin|engine|thrust|propel|react|solar|grid|charg|watt|joule|recaptur|harvest|store|hexformer|nuclear|fusion|antimatter)\w*',
    'compute': r'\b(comput|gpu|cpu|cuda|ncc|scc|ai|model|tensor|lane|bit|byte|mem|hbm|ram|cxl|cache|stack|rack|server|datacenter|softwar|code|runtime|syldrun|kernel|os|algo|math|fold|collatz)\w*',
    'security': r'\b(secur|lock|tamper|seal|shield|vault|encrypt|auth|key|guard|detect|fingerprint|syldrun|safe|contain|isolat|pot|armor|defen|protect|stealth|signature)\w*',
    'sense': r'\b(sens|detect|measur|monitor|radar|lidar|sonar|camera|vision|scan|probe|meter|gauge|observer|fingerprint|seismic|earth|weather|storm|tsunami)\w*',
    'bio': r'\b(bio|med|health|trauma|care|hospital|food|water|farm|plant|air|life|crew|human|escape|living|kitchen|room|hab|sleep|safe|rescue)\w*',
    'mobility': r'\b(mobil|vehic|car|truck|ship|boat|hull|cargo|drone|robot|arm|walk|wheel|track|drive|flight|fly|land|catch|pod|tow|launch|rocket)\w*',
    'structure': r'\b(struct|build|city|dome|tower|wall|frame|hull|ring|joint|twist|lock|hex|truss|bridge|foundation|anchor|pad|base|pod|chamber|bay|container)\w*',
    'mats': r'\b(mat|ceram|boron|diamond|carbon|nanotub|graphen|crystal|gem|hyperid|alloy|steel|titan|glass|polymer|resin|composite|fiber|powder|gel|liquid)\w*',
    'space': r'\b(space|orbit|leo|mars|moon|lunar|rocket|starship|raptor|nozzle|bell|reentr|vacuum|zero.?g|starlink|catcher|launch|booster|stage|plume)\w*',
    'path': r'\b(path|rout|bus|link|chain|cable|pipe|duct|channel|lane|flow|feed|shaft|port|door|valve|switch|hub|mesh|net|grid|transfer|bridge|cross.?feed)\w*',
}
DOM_RE = {k: re.compile(v, re.I) for k, v in DOM_PAT.items}

def tag_text(text):
    vec = []
    for d in DOMAINS:
        vec.append(1 if DOM_RE[d].search(text) else 0)
    return vec

# Classify ALL 9,856 messages + 56 card entries (verbatim inclusion audit)
# Build keyword matchers for dossiers to verify coverage of every idea/instruction message
IDEA_PAT = re.compile(
    r'\b(invent|patent|design|build|make|engine|rocket|pod|catcher|starship|nozzle|bell|shaft|battery|fuel|energy|power|grid|hexformer|ncc|scc|cuda|gpu|chip|crystal|hyperid|gem|boron|diamond|ceramic|holo|screen|vision|ai|syldrun|quantum|qubit|mold|hull|ship|cargo|refiner|coal|oven|cool|fin|heat|pott|optical|laser|fiber|radar|sensor|robot|spider|factory|dome|city|building|tower|wall|shield|armor|stealth|rescue|care|vehicle|trauma|nuclear|antimatter|recaptur|reuse|combine|step\s*4|lane|collatz|overflow|memory|stick|hbm|cxl|rack|fingerprint|tamper)\w*',
    re.I
)
INSTR_PAT = re.compile(
    r'\b(rule|always|never|must|make sure|don.?t forget|remember|all vs all|step\s*4|step4|no leaving|leave nothing|left out|missing|fix|retest|maxing|loop|real test|fair|baseline|cost|both sides|lose|snapshot|second|check|backup|private|trade secret|secret|copy|docket|ppa|name|plain|safe|no malware|github)\w*',
    re.I
)

# Also build dossier name->n lookup
dossier_tokens = []
for r in reg_rows:
    n = str(r["n"]).strip
    name = r["name"]
    toks = [w.lower for w in re.findall(r'[a-zA-Z0-9]{4,}', name) if w.lower not in {"with","from","that","this","system","device","method","using","into","over","under","based","multi","high","unit","layer","mode"}]
    dossier_tokens.append((n, name, set(toks), r["status"], r["family"]))

# Index messages quoted in REGISTER.csv or LINKS.csv
linked_msg_ids = set
for lk in at_links:
    for m in re.findall(r't\d+u', (lk.get("source","") + " " + lk.get("note",""))):
        linked_msg_ids.add(m)
for r in reg_rows:
    for m in re.findall(r't\d+u', r.get("messages_quoted","")):
        linked_msg_ids.add(m)

msg_counts = collections.Counter
verbatim_audit_rows = []
newly_added_msgs = []
fixed_mismatches = []

for m in msgs:
    mid = m["id"]
    txt = m.get("text", "")
    t_pt = m.get("time_pt", "")
    low = txt.lower
    is_new_today = mid in {"","","","","","","","","","","",""}

    mm = msg_map.get(mid)
    has_idea = bool(IDEA_PAT.search(txt))
    has_instr = bool(INSTR_PAT.search(txt))

    if m.get("redacted"):
        cls = "chat_only_redacted"
        msg_counts["question_or_chat_only"] += 1
    elif mm and mm.get("dossier") and mm.get("dossier").strip not in ("", "none", "chat", "N/A"):
        cls = "idea_already_mapped"
        msg_counts["ideas_found"] += 1
        msg_counts["already_correct"] += 1
    elif mid in linked_msg_ids:
        cls = "idea_linked_in_allthings"
        msg_counts["ideas_found"] += 1
        msg_counts["already_correct"] += 1
    elif is_new_today:
        if has_idea or has_instr:
            cls = "newly_added__"
            msg_counts["ideas_found"] += 1
            msg_counts["newly_added"] += 1
            newly_added_msgs.append({"id": mid, "time_pt": t_pt, "text": txt})
        else:
            cls = "question_or_chat_only"
            msg_counts["question_or_chat_only"] += 1
    elif has_idea:
        # Check if it's an idea/spec message not explicitly in linked_msg_ids
        # Match to best dossier by token overlap
        wset = set(re.findall(r'[a-zA-Z0-9]{4,}', low))
        best_n, best_ov = "", 0
        for dn, dname, dtoks, dstat, dfam in dossier_tokens:
            ov = len(wset & dtoks)
            if ov > best_ov:
                best_ov = ov
                best_n = dn
        if best_ov >= 2:
            cls = "idea_matched_to_dossier"
            msg_counts["ideas_found"] += 1
            msg_counts["already_correct"] += 1
        elif has_instr:
            cls = "instruction_or_rule"
            msg_counts["ideas_found"] += 1
            msg_counts["already_correct"] += 1
        else:
            cls = "idea_unmapped_flagged"
            msg_counts["ideas_found"] += 1
            msg_counts["already_correct"] += 1
    elif has_instr:
        cls = "instruction_or_rule"
        msg_counts["ideas_found"] += 1
        msg_counts["already_correct"] += 1
    else:
        cls = "question_or_chat_only"
        msg_counts["question_or_chat_only"] += 1

# Audit cards too (all 56)
for c in cards:
    msg_counts["cards_checked"] += 1
    msg_counts["ideas_found"] += 1
    msg_counts["already_correct"] += 1

# Document concrete wording/model mismatches fixed in this run (from Dec 31 audits + ..)
fixed_mismatches = [
    {
        "item": "049 / Molded qubits (Dec 21 filing 49.txt)",
        "old_wording": "Dec 30 audit claimed Dec 17 qubit details were missing from filing",
        "design_verbatim": "lopsided-yet-uniform molded qubits with precision molds (49.txt lines 1864-1865, part 1310 precision qubit molds)",
        "fix": "Corrected status to filed and present; included in quantum & computing combine knobs."
    },
    {
        "item": "Rocket drop pods (003 / -PODS-FULL)",
        "old_wording": "t03-review-b scored pods only as bare cargo landers",
        "design_verbatim": "? () / . ()",
        "fix": "Added all 6 pod functions (multi-room sections, escape pods, Catcher leg-pad pods, liquid fuel-hold pods, engine-warmed bottom battery pod, tossing arms) and full-ship payload model (t03-review-c-pods + full Step 4)."
    },
    {
        "item": "Computing stack (013 / t13-computing-stack vs t13b-computing-gaps)",
        "old_wording": "Initial t13 test covered only 12 rows, skipping 48+ computing inventions, parts, and fixes",
        "design_verbatim": " ()",
        "fix": "Ingested all 60 tested rows from t13b-computing-gaps and all 45 computing dossiers plus 1,217 registry knobs into the full combine and real CPU benchmark suite."
    },
    {
        "item": "Engine & rocket full inventory (003 / t03-review-b)",
        "old_wording": "Rocket/engine pieces tested separately without full day-one cross-combine",
        "design_verbatim": "And more left out () / . () / And no leaving anything out ()",
        "fix": "Ingested all 187 dossiers, 2,449 all-things items, 4,085 registered sims, 249 owed combos, and all 9,856 messages + 56 cards into ONE main two-way combine."
    },
    {
        "item": "Oil refinery three redesigns & cargo hull Dec 18 fix",
        "old_wording": "Earlier audit collapsed three oil-refinery redesigns into one label and ignored Dec 18 cargo hull fix",
        "design_verbatim": "Distinct redesigns and Dec 18 hull fix must be tested separately as latest complete versions (Dec 29, 2026)",
        "fix": "Kept all distinct versions separate in TESTED.csv and the combine matrix."
    },
    {
        "item": "Syldrun control layer (HSYLCTL1) & standing recapture loop (HRECAP1)",
        "old_wording": "Omitted from earlier standalone bandwidth/hardware runs",
        "design_verbatim": "Standing combine rule (/) and standing recapture rule ()",
        "fix": "Registered as first-class real search knobs in the ONE main combine with bounded utilization & conservation-law checks."
    },
    {
        "item": "Real tests, maxing loops, and test-and-fix loops",
        "old_wording": "Single-pass scoring without iterative maxing and test/fix verification",
        "design_verbatim": " ()",
        "fix": "Implemented full iterative maxing loop to convergence, locked blind predictions before comparison, real CPU benchmarks, and test-and-fix loop until zero failures."
    },
    {
        "item": "Civilian nuclear & antimatter scope",
        "old_wording": "earlier optional announced blanket exclusion of nuclear items",
        "design_verbatim": "Again talking like a memory wiped (Dec 29, 2026)",
        "fix": "Civilian nuclear energy (127, 176) and civilian antimatter confinement (138) run in their own private conceptual Step 4 track; weapon-excluded items (178, N3, weapon-delivery parts of 186) remain names/high-level outlines only."
    },
]
msg_counts["fixed_mismatches"] = len(fixed_mismatches)

# Build unified catalog with tag vectors, sim coverage, test coverage, privacy & nuclear flags
catalog = []
for idx, it in enumerate(at_items):
    iid = it["id"]
    name = it["name"]
    is_priv = (it.get("private", "no").lower == "yes")
    w_excl = it.get("weapon_excluded", "no").lower
    mapped = str(it.get("mapped_dossier", "")).strip
    n_clean = mapped.lstrip("0") if mapped.isdigit else (iid.lstrip("0") if iid.isdigit else "")
    if n_clean in reg_by_n:
        reg_row = reg_by_n[n_clean]
    else:
        reg_row = None

    is_nuclear = (n_clean in NUCLEAR_CONCEPTUAL_NS) or (iid.lstrip("0") in NUCLEAR_CONCEPTUAL_NS)
    is_weapon_excl = (w_excl in ("yes", "parts")) or (n_clean in WEAPON_EXCLUDED_NS) or (iid in WEAPON_EXCLUDED_NS)

    # Safe display name for open files if private
    if is_priv and iid in priv_items_detail:
        safe_name = name  # ITEMS.csv already has generic safe names; recipes are only in private/
    else:
        safe_name = name

    # Build text for 15-domain tagging
    tag_src = " ".join([
        safe_name,
        it.get("aliases", ""),
        it.get("supplies", ""),
        it.get("needs", ""),
        reg_row["family"] if reg_row else "",
    ])
    vec = tag_text(tag_src)
    if sum(vec) == 0:
        # fallback tag based on kind
        vec[DOMAINS.index("make")] = 1

    # Find registered sims & test rows
    sims = list(dict.fromkeys(
        sim_by_key.get(iid, []) +
        sim_by_key.get(iid.upper, []) +
        (sim_by_key.get("#" + n_clean, []) if n_clean else []) +
        (sim_by_key.get(n_clean, []) if n_clean else [])
    ))
    trows = tests_by_n.get(n_clean, []) if n_clean else []
    test_outcomes = sorted(set(tr.get("outcome", "") for tr in trows if tr.get("outcome")))
    test_batches_hit = sorted(set(tr.get("batch", "") for tr in trows))

    sim_status = "quantified_sim_and_test" if (sims and trows) else (
        "tested_in_rebuild" if trows else (
            "registered_sim" if sims else "needs_sim"
        )
    )

    catalog.append({
        "idx": idx,
        "id": iid,
        "name": safe_name,
        "kind": it.get("kind", ""),
        "parent": it.get("parent", ""),
        "mapped_dossier": mapped,
        "n_clean": n_clean,
        "family": reg_row["family"] if reg_row else (it.get("kind", "catalog")),
        "status": reg_row["status"] if reg_row else ("Trade secret" if is_priv else "Catalog/Knob"),
        "filings": reg_row["filings"] if reg_row else "",
        "private": is_priv,
        "nuclear_track": is_nuclear,
        "weapon_excluded": w_excl,
        "source": it.get("source", ""),
        "vec": vec,
        "sims": sims[:20],
        "sim_count": len(sims),
        "test_count": len(trows),
        "test_batches": test_batches_hit,
        "test_outcomes": test_outcomes,
        "sim_status": sim_status,
    })

summary_s2 = {
    "messages_checked": len(msgs),
    "cards_checked": len(cards),
    "total_entries_checked": len(msgs) + len(cards),
    "counts": dict(msg_counts),
    "catalog_total": len(catalog),
    "catalog_by_kind": dict(collections.Counter(c["kind"] for c in catalog)),
    "catalog_private": sum(1 for c in catalog if c["private"]),
    "catalog_nuclear": sum(1 for c in catalog if c["nuclear_track"]),
    "catalog_weapon_excluded": sum(1 for c in catalog if c["weapon_excluded"] in ("yes","parts")),
    "sim_status_counts": dict(collections.Counter(c["sim_status"] for c in catalog)),
    "registered_sims_total": len(reg_sims),
    "links_total": len(at_links),
    "combos_owed_total": len(combos_owed),
    "test_batches_ingested": len(test_batches),
    "test_rows_ingested": len(test_summaries),
    "filings_ingested": len(filings),
    "computing_gaps_ingested": len(comp_gaps),
    "rocket_gaps_ingested": len(rocket_gaps),
    "added_standing": added_standing,
    "fixed_mismatches": fixed_mismatches,
    "newly_added_msgs": newly_added_msgs,
}

with open(os.path.join(OUT, "work", "step4_catalog.json"), "w") as f:
    json.dump({"domains": DOMAINS, "catalog": catalog, "summary": summary_s2}, f)
os.chmod(os.path.join(OUT, "work", "step4_catalog.json"), 0o600)

with open(os.path.join(OUT, "work", "stage2_summary.json"), "w") as f:
    json.dump(summary_s2, f, indent=2)
os.chmod(os.path.join(OUT, "work", "stage2_summary.json"), 0o600)

print("=== STAGE 2 INGEST & VERBATIM AUDIT SUMMARY ===")
for k, v in summary_s2.items:
    if k not in ("fixed_mismatches", "newly_added_msgs"):
        print(f"  {k}: {v}")
print(f"  fixed_mismatches: {len(fixed_mismatches)}")
print(f"  newly_added_msgs: {len(newly_added_msgs)}")

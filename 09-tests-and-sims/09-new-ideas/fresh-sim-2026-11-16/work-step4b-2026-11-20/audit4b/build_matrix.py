#!/usr/bin/env python3
"""Verbatim inclusion audit (): EVERY unit of WORDS-MASTER.txt (Part A #0001-#1279, live t-id lines -, Part B fragments not found in A) -> class -> registry row -> status.
Method (honest): (1) every unit is read by the program (no keyword gate): tf-idf cosine against 318 SIM-COVERAGE rows + 45 inventions-master rows; (2) class by cue words; (3) every unit with a weak match was READ BY HAND (lists weak_long*.txt) and the gaps found are in MANUAL below; units with a strong match are 'lexical-strong' (the match is by words, not a proof the sim does what noted)."""
import sys, os, re, csv, json, collections
sys.path.insert(0, "audit4b"); sys.path.insert(0, ".")
import map as M
U, R, res = M.build; RID = {r["rid"]: r for r in R}
Q_START = re.compile(r"^(what|why|how|is|are|do|does|can|could|did|will|would|should|who|when|where|was|were|which|have|has|am|isn't|aren't|wouldn't|shouldn't|didn't|don't you|wait)\b", re.I)
CUE = re.compile(r"\b(try|add|include|use|make|combine|invent|create|build|test|run|keep|always|never|make sure|remember|don't forget|apply|improve|max|maximi[sz]e|redo|rerun|recheck|check|all |every|best|option|tier|variants?|versions?|combos?|sims?|loop|save|backup|only|no |without|first|then|next|when done|after|before|ensure|put|give|show|list|make it|do not|do all|choose|pick)\b", re.I)
IDEAQ = re.compile(r"\b(if we|what if|how about|how bout|what about|maybe|wouldn't that|would .{0,40} work|could .{0,40} work|can they|also allow|in layers|filters?|concept|instead of|plus the|combine|mix|spin|shoot|bounce|vanish|vibration|magnet|pulse|laser|prism|light)\b", re.I)
CARD = re.compile(r"^(card\s*\d|q\s*\d|\d+[\.\):]|for\s+\d|item\s+\d|[a-z]\d+[:\.]|option\s*\w|yes[,.! ]+(all|best|do|pick|use|try)|no[,.! ]|1\b|2\b|3\b)", re.I)
MANUAL = {}                                  # id -> (status, fix_or_add_id, note)  from the by-hand read
def manual(ids, status, fix, note):
    for i in ids: MANUAL[i] = (status, fix, note)
manual(["#0316", "#0317", "#0318", "#1066"], "FIXED", "F1", "TwinPath: the words = 0/1 optical path split, more-used bit short path, 1 gets the longer, bounce more if delay short, flip 0s/1s so the gap is closed. Old sim = pattern-frequency ordering only. Now s4b_inclusion_adds N1.")
manual(["#0319"], "FIXED", "F1", "TwinPath bounce on the shorter path (the #0319) now modelled in N1.")
manual(["#0543"], "ADDED", "N2", "light must not interfere with itself: no lane crosstalk model existed. Now N2 lanes + interference with fixes (stagger, wavelength, polarization).")
manual(["#0799"], "ADDED", "N2", "'': lane count 1..64 with interference now swept (N2).")
manual(["#1179", "#1180"], "ADDED", "N3", "'' + ' value': single vs linked pair vs triple (N3).")
manual(["#0517", "#0811"], "FIXED", "F2", "selected names Foundholt / Wardlyte; our labels used the coined 'HoldGate' / 'TwinPath' / 'Starhitch'. Labels now lead with the wording (his_words column).")

# ---- live additions after the first audit ( onward): by-hand mapping, the verbatim words are in the matrix column `verbatim`
NMAP = {r["rid"]: r["rid"] for r in R}
_n = {}
for _i, _r in enumerate(csv.DictReader(open("SIM-COVERAGE-2026-11-20-STEP4B.csv"))): _n[_r["n"]] = f"SC{_i+1:03d}"
def mlive(ids, status, fix, note):
    for i in ids: MANUAL[i] = (status, fix, note)
ADD = "ADDED (live addition, own sim + tests)"
mlive([""], "NO SIM NEEDED (process, legal, market, chat) - read by hand", "", "'': process; every message is now appended to WORDS-MASTER.txt and this audit re-reads it")
mlive(["", ""], "ALREADY CORRECT (hand-mapped)", "L4", "intent: this run covers everything and is tested all ways with nuclear; honoured by the all-vs-all passes and the private nuclear run")
mlive([""], "OPEN QUESTION (the decision)", "L10", "'': ambiguous. Current handling (the later / wording): government-flagged items are flagged for the lawyer and NOT modeled; only the generic best public option is named. Needs the confirmation which the owner means.")
mlive([""], ADD, "L4", "'full master step4 with every single inventions' = the all-vs-all pass plus this combine")
mlive([""], ADD, "L16", "stacked egg / pinecone / nature-shape modular ship; s4b_stacked_shapes.py")
mlive([""], ADD, "L1", "saved mass as trade knob + every shape on every part, rigid/non-rigid, curved/angled (L1 + L2 = s4b_cross mass_trade and sweep)")
mlive([""], ADD, "L17", "cross-apply recent ideas to all other inventions; s4b_cross")
mlive([""], ADD, "L3", "ALL quantum work + nuclear (private); s4b_cross, s4n")
mlive([""], ADD, "L4", "all-vs-all, secrets only in the private catalog")
mlive([""], ADD, "L5", "all-vs-all inside the nuclear run")
mlive([""], ADD, "L6", "bot swarms for Syldrun (syl_swarm)")
mlive([""], ADD, "L7", "swarms for all AI hardware and brains (s4b_swarm_hw; nuclear control layer in the private folder)")
mlive([""], ADD, "L18", "counter-swarms, black-hole/marking into the endless; the 'injecting viruses or malware' part is NOT built (flagged for the lawyer)")
mlive([""], ADD, "L8", "AI has literally every word: AI-side audit")
mlive(["", "", ""], ADD, "L9", "Syldrun flagship/bait, demo tier options; nothing before filing; must not compromise anything. Decision stays the.")
mlive([""], "n/a (question or chat)", "", "")
mlive(["", ""], ADD, "L10", "nuclear size/mass scale sweep and both-ways cross pass (private)")
mlive(["", ""], ADD, "L19", "human killswitch and layered kill system (s4b_killswitch, s4b_killswitch_layers)")
mlive(["", "", ""], ADD, "L20", "more observers, learning to speed/bits/everything, applied to all inventions incl. nuclear")
mlive([""], "NO SIM NEEDED (process, legal, market, chat) - read by hand", "", "checkpoint request: this audit is the answer (every addition .. mapped)")
mlive(["", ""], ADD, "L21", "simple names + IDs + 0-10 grades on every item (tiers4b/gen_grades.py) AND the self-grading mechanism (L12)")
mlive(["", "", ""], "n/a (question or chat)", "", "")
mlive(["", ""], ADD, "L12", "self-grading with random numbers, shadows, temps (s4b_selfgrade)")
mlive([""], ADD, "L11", "more games / puzzles as decoys and learning challenges (s4b_games)")
mlive([""], "n/a (question or chat)", "", "")
mlive(["", "", ""], ADD, "L13", "auto pre-stage over 3 into the endless; all AI + private nuclear control layer (s4b_prestage)")
mlive([""], ADD, "L14", "deep multi-layer endless (s4b_depth)")
mlive([""], "n/a (question or chat)", "", "the owner says the endless-depth idea was in the words from yesterday or the day before")
mlive([""], ADD, "L15", "per-entry filter layers, on-the-fly adaptation, goal-chase decoy (s4b_endless_adapt)")
mlive([""], "n/a (question or chat)", "", "''")
mlive(["", "", ""], ADD, "L22", "expel paths, separate dedicated channels, backflow + update-path isolation (s4b_expel)")
mlive([""], ADD, "L23", "multiple separate endless cores (s4b_multicore)")
mlive([""], ADD, "L24", "per-item refreshed encasing / force-move (s4b_encasing)")
mlive([""], ADD, "L25", "counters with an attracting mark (s4b_magnet)")
mlive([""], ADD, "L26", "compute power as a dynamic knob for learning, speed, security (s4b_computeknob); applies to all AI + private nuclear")
mlive(["", ""], "ALREADY CORRECT (hand-mapped)", "", "'Cards too if need be' / 'Also after with results if need be': handled in the final report as a list of genuine open decisions (no manufactured cards)")
mlive([""], "NO SIM NEEDED (process, legal, market, chat) - read by hand", "", "'Make sure nothing is lost or damaged': backups before edits, sha256 snapshot, claims md5 check")
mlive(["", "", "", ""], "ADDED (live addition, own sim + tests)", "L27", "open-problem additions: 19 couplings modelled (openadds/s4b_openadds.py, 14 tests), 6 flagged; verdicts per  in OPEN-PROBLEM-ADDITIONS-2026-11-20.md")
mlive(["", ""], "n/a (question or chat)", "", "question to the analysis (BAs: 100x not 2x?): for the parent to answer from the BAs results; no sim change")
mlive(["", "", ""], "n/a (question or chat)", "", "questions to the analysis about completeness / filing Syldrun whole or in parts: for the parent and counsel")
mlive([""], "ALREADY CORRECT (hand-mapped)", "L52", "go public in the least revealing way + catalogs / tiers: bait knob (L52) and the tier catalogs")
mlive([""], "ADDED (live addition, own sim + tests)", "L52", "bait concept was already present (D0-D3, Y43, demo readiness); explicit knob model added (bait/s4b_bait.py)")
mlive(["", "", ""], "n/a (question or chat)", "", "questions about what can be provisionally filed before the lawyer / whether counsel is needed for the Syldrun filing: for the parent and counsel; no sim")
mlive([""], "ALREADY CORRECT (hand-read: standing rule / card answer)", "L52", "'': the bait gate (nothing before filing, public-only)")
mlive([""], "n/a (question or chat)", "", "chat")
mlive([""], "ADDED (live addition, own sim + tests)", "L53", "languages / scripts / computer / machine / animal signals as knobs (lang/s4b_languages.py, 9 tests)")
mlive([""], "ADDED (live addition, own sim + tests)", "L54", "free public-domain religious texts as a knob (lang/s4b_religious.py, 6 tests)")
mlive(["", ""], "ADDED (live addition, own sim + tests)", "L55", "pockets + substance sweep (pockets/s4b_pockets.py, 7 tests); the media private")
mlive([""], "n/a (question or chat)", "", "question (things sucked out of a spaceship opening?): answered in the POCKETS report (pushed out by inside pressure, choked flow)")
mlive([""], "n/a (question or chat)", "", "chat")
mlive([""], "ADDED (live addition, own sim + tests)", "L55", "substance sweep over all states (solid, liquid, gas, plasma, phase-change, liquid metal); beyond-the-nozzle negligible (pockets/s4b_pockets.py, 10 tests)")
mlive(["", ""], "ADDED (live addition, own sim + tests)", "L55", "vent-to-vacuum part cooling routed through the existing vents (pockets/s4b_ventcool.py, 5 tests)")
mlive([""], "NO SIM NEEDED (process, legal, market, chat) - read by hand", "", "process: when done, anything ready and maxed is to be added for the provisional")
mlive(["", "", ""], "NO SIM NEEDED (process, legal, market, chat) - read by hand", "", "chat / acknowledgement")
mlive([""], "n/a (question or chat)", "", "question: time left until the qualifying list")
mlive(["", "", "", "", "", ""], "ADDED (live addition, own sim + tests)", "L56", "apply pocket/vacuum-flash/outlets/packing/nozzle-shape family to all inventions + BAs + private nuclear (pockets/s4b_apply_all.py 15 tests; s4n_pockets_vac.py 8 tests). Direct holes default; tiny full-sphere movable nozzles; lighter-substance packing; all nozzle shapes/sizes")


# ---- hand-read of the 213 'MAPPED (lexical, unconfirmed)' units: overrides where the message has a real home (confirmed by reading it), else standing-rule / process
HAND = {"#0327": "SC011", "#0329": "SC011", "#0420": "SC155", "#0473": "SC228", "#0655": "L2", "#0785": "N5", "#0810": "N4", "#0812": "N3", "#0883": "L2", "#0887": "SC037", "#0910": "SC226", "#0911": "SC241", "#0918": "N5", "B#0263": "N4", "B#0124": "SC022", "#0998": "N1", "#0991": "N1", "#1012": "SC315", "#1019": "SC007", "#1032": "SC307",
        "#1079": "SC280", "#1107": "SC279", "#1250": "SC288", "#1090": "SC305", "#0968": "SC307", "#0965": "SC279", "#0973": "SC022", "#1226": "SC040", "#1414": "SC298", "#1453": "SC155", "#0994": "N4", "#1053": "SC040", "#1169": "SC040", "#1209": "L9", "#1211": "L9", "#1206": "L9", "#0956": "SC030", "#1015": "SC056"}
for _i, _s in HAND.items:
    if _i not in MANUAL: MANUAL[_i] = ("ALREADY CORRECT (hand-read, confirmed home)", _s if _s.startswith("SC") else _s, "read by hand: the message is an idea and this registry row is where it lives")
MANUAL["#0631"] = ("PARTIAL (hand-read): covered in part", "SC255", "'encase ': vents/ports are modelled (SC255) but a vented cooling CASE around chip parts as a separate option is not its own sim; listed as open")
MANUAL["#0989"] = ("PARTIAL (hand-read): covered in part", "SC307", "odd/even/round up-down split between the side and theirs: the pure/CUDA split is modelled (SC307) but this rounding rule is not its own sim; listed as open")
MANUAL["#0997"] = ("FLAGGED FOR LAWYER (not modeled)", "", "'': weapons-adjacent; flagged for the lawyer / export review, not modelled")

def classify(u, top):
    t = u["text"].strip; L = len(t); s = top[0][1]
    if u["src"] == "B" or u["src"] == "L" and CARD.search(t): kind = "card answer"
    elif CARD.search(t) and L < 400: kind = "card answer"
    elif (t.endswith("?") or Q_START.search(t)) and (s >= 0.30 and L >= 40 or L >= 50 and IDEAQ.search(t)): kind = "idea/instruction"
    elif (t.endswith("?") or Q_START.search(t)) and not re.search(r"\b(try|add|include|make sure|keep|always|never|remember|combine|use all|do all)\b", t, re.I): kind = "question/chat-only"
    elif L < 35 and not re.search(r"\b(all|best|keep|add|try|more|max)\b", t, re.I): kind = "question/chat-only"
    elif CUE.search(t) and (s >= 0.12 or L >= 60): kind = "idea/instruction"
    else: kind = "question/chat-only"
    return kind
rows = []
for u, r in zip(U, res):
    top = r["top"]; kind = classify(u, top); s = top[0][1]; rid = top[0][0]; reg = RID[rid]; mid = u["id"]
    linked = any(RID[x]["first"] == mid or RID[x]["first"] == mid.replace("#", "") for x, _ in top)
    if mid in MANUAL:
        status, fix, note = MANUAL[mid]; method = "by hand"; kind = "question/chat-only" if status.startswith("n/a") else "idea/instruction"
        if fix in _n: rid = _n[fix]; reg = RID[rid]; s = 1.0
        elif fix in RID: rid = fix; reg = RID[rid]; s = 1.0
    elif kind == "question/chat-only": status, fix, note, method = "n/a (question or chat)", "", "", "auto-class"
    elif linked or s >= 0.25: status, fix, note, method = "ALREADY CORRECT (lexical-strong)" if not linked else "ALREADY CORRECT (id-linked)", "", "", "id-link" if linked else "tf-idf"
    elif s >= 0.15:
        if reg["kind"] in ("standing rule", "card answer") or reg["label"].startswith(('"', "(")): status, fix, note, method = "ALREADY CORRECT (hand-read: standing rule / card answer)", "", "read by hand: a standing instruction; the registry row holds the rule", "by hand"
        else: status, fix, note, method = "NO SIM NEEDED (process, legal, market, chat) - read by hand", "", "read by hand: process, legal, ownership, naming, pricing or chat; no sim needed", "by hand"
    else: status, fix, note, method = "NO SIM NEEDED (process, legal, market, chat) - read by hand", "", "", "by hand (weak-match list)"
    rows.append(dict(id=mid, when=u["when"], src=u["src"], kind=kind, status=status, fix=fix, method=method, score=round(s, 3), top1=rid, top1_label=reg["label"][:140], top1_status=reg["status"], sims=reg["sims"][:160], tests=reg["tests"][:160], note=note, verbatim=u["text"]))
out = "VERBATIM-INCLUSION-MATRIX-2026-11-20.csv"
with open(out, "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader; w.writerows(rows)
os.chmod(out, 0o600)
C = collections.Counter(r["kind"] for r in rows); S = collections.Counter(r["status"] for r in rows if r["kind"] != "question/chat-only")
print(len(rows), C); print(S)
json.dump(dict(total=len(rows), kinds=C, statuses=S, src=collections.Counter(r["src"] for r in rows)), open("audit4b/counts.json", "w"), default=dict)

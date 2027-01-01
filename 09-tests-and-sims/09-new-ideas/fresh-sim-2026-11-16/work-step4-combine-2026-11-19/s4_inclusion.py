#!/usr/bin/env python3
"""FINAL INCLUSION PASS (project ). Goes line by line through every message of WORDS-MASTER.txt (Part A day one through the appended t-messages) and every row of INVENTIONS-MASTER.md (inventions, sweep items, standing rules, decisions),
and records for each: idea -> earliest message id / date -> where included -> status. Writes INCLUSION-MATRIX-2026-11-20.md/.csv, INCLUSION-LEDGER-2026-11-20.csv, ck/inclusion.json. Read-only on the masters."""
import os, sys, re, json, csv, glob, collections
W = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, W)
import gen_s4_b as B
MASTER = "/workspace/legal/WORDS-MASTER.txt"; INV = "/workspace/legal/INVENTIONS-MASTER.md"; FS = os.path.dirname(W)
L = open(MASTER, errors="replace").read.split("\n"); iB = next(i for i, l in enumerate(L) if l.startswith("PART B — EARLIER")); iA0 = next(i for i, l in enumerate(L) if l.startswith("#0001"))
msgs = []; cur = None
for l in L[iA0:iB]:
    m = re.match(r"#(\d{4}) \[(\d{4}-\d\d-\d\d) (\d\d:\d\d)[^\]]*\]", l)
    if m: cur = [m.group(1), m.group(2) + " " + m.group(3), []]; msgs.append(cur); continue
    if cur is not None and not l.startswith("====") and l.strip and not re.match(r"\[pos|<search", l.strip): cur[2].append(l.strip)
A = [(a, d, " ".join(t)) for a, d, t in msgs]
Cm = []; cc = None
for l in L[iB:]:
    m = re.match(r"\[(\d{4}-\d\d-\d\d) (\d{1,2}:\d\d [AP]M) PT\] (t\d{4}u)", l)
    if m: cc = [m.group(3), m.group(1) + " " + m.group(2), [l.split(m.group(3), 1)[1]]]; Cm.append(cc); continue
    if l.startswith("[") and "card answer" in l[:80].lower: cc = ["card-answers", l[1:20], [l]]; Cm.append(cc); continue
    if cc is not None and l.strip and not l.startswith("["): cc[2].append(l.strip)
C = [(a, d, " ".join(t)) for a, d, t in Cm]
def earliest(rx):
    r = re.compile(rx, re.I)
    for a, d, t in A:
        if r.search(t): return f"#{a}", d
    for a, d, t in C:
        if r.search(t): return a, d
    return None, None
# ---------------------------------------------------------------- inventions master rows -> inclusion
INVROWS = {
 1: (r"starhitch|trailer|er 911|robot arms", "PPA-1 family: s4_post, s4_flow E5, s4_enable; BAs route 2 / part B (the AI arms)", "INCLUDED"),
 2: (r"pykrete|sawdust|dry ice|unsinkable", "PPA-2 / PPA-3 families: s4_post, s4_flow E5; cold stores in s4_incl_sims (dry ice, pykrete)", "INCLUDED (dry ice ADDED in this pass)"),
 3: (r"wellspring|data centers? and cities|reusable power", "PPA-4 family: s4_post, s4_flow E5, s4_heatlight H4", "INCLUDED"),
 4: (r"sunreach|orbital|starship|chargeable power", "PPA-5 family: s4_post, s4_flow E5, s4_heatlight (sink 270 K), s4_enable radiative", "INCLUDED"),
 5: (r"swiftforge|factory and memory|build factory", "PPA-6 family: s4_post, s4_flow E5; BAs film making part B (fast rebuild, recovery on arms)", "INCLUDED"),
 6: (r"deep holes|under ocean|filled with water", "place / climate: ground / water sinks in the PPA-4 / PPA-5 sink temperatures (s4_heatlight DOM); full place sweep from earlier steps", "PARTLY (step 4 uses sink temperatures only; place sweep = earlier steps)"),
 7: (r"remove the wires|prism design", "combine optical lanes (earlier); s4_enable (prism steering / splitting, optical data energy); s4_bas laser routes", "INCLUDED"),
 8: (r"split the light|0s and one for 1s|twinpath", "s4_reverse R1 (cheap-check-first), s4_enable (pattern TwinPath)", "INCLUDED"),
 9: (r"storing on the top|holdgate|light to store", "combine HoldGate knobs (earlier steps); s4_enable pulsed", "INCLUDED"),
 10: (r"pulsed the laser|pulsed laser|pulsed", "s4_reverse R2 pulsed monitors; s4_enable pulsed heat-affected zone; s4_pulse (pulsing across power, heating, cooling, magnets, lasers, fluids, data, BAs: )", "INCLUDED (widened by )"),
 11: (r"interposer|base the hbm|design the base", "combine base / interposer knobs (earlier); s4_bas stack baseline", "INCLUDED"),
 12: (r"tray lasers|rack power|power supply and cooling at the racks", "combine racks domain; s4_enable power by light (isolation, energy cost); s4_flow E5 racks", "INCLUDED"),
 13: (r"more copper|absorb the excess heat|change the base", "cooling stack: s4_bas baseline (Cu pillars, spreader), s4_channels", "INCLUDED"),
 14: (r"ceramic", "s4_enable (ceramic ripple buffer, ceramic stencil wear); combine base ceramics", "INCLUDED"),
 15: (r"sound or frequency|vibrations", "s4_incl_sims sound: thermoacoustic cooling, ultrasound streaming, vibration harvest; s4_flow E1", "ADDED in this pass"),
 16: (r"vacuums? like in outer space|vacuum", "s4_film, s4_enable radiative vacuum, R9 air-gap, s4_heatlight H1", "INCLUDED"),
 17: (r"radiator", "s4_heatlight H1 (light / radiative limit), s4_enable, s4_flow cooling domain", "INCLUDED"),
 18: (r"optimize for each place|outer space, earth, underground", "s4_flow / s4_heatlight sink temperatures per domain; earlier place sweep", "PARTLY (see #6)"),
 19: (r"angel degrees|angle degrees|change angel", "s4_enable (prism beam angle error budget); combine tilt / angle knobs (earlier)", "INCLUDED"),
 20: (r"variations so that if demos fail|made is US only|plus made with allies", "all options kept (step 4 rule 'keep all options'); supply-chain variants = earlier catalog steps", "KEPT (no sim)"),
 21: (r"egg shaped|shell shapes|golden ratio", "s4_reverse R4 (golden-angle layouts), s4_film (strips), shapes class in earlier VSMS sims", "INCLUDED"),
 22: (r"reversing things so they heat up|space foil", "s4_flow E3 (recovery as the reverse), s4_enable (foil / vacuum covers), s4_film", "INCLUDED"),
 23: (r"\bor magnets\b|magnets", "s4_bas route 6 (magnetic carrier), s4_incl_sims magnets (SMES, magnetocaloric, MHD pump), MAG-1..4 (VSMS)", "INCLUDED (magnet numbers ADDED in this pass)"),
 24: (r"", "s4_incl_sims magnets (mu-metal shield factor)", "ADDED in this pass"),
 25: (r"magnetic fields can be stored|converted into energy", "s4_incl_sims magnets (field-energy store vs battery, cryo cost)", "ADDED in this pass"),
 26: (r"loop system where one feeds heat|battery or storage device like i did", "s4_flow E5 (diversion targets, storage), s4_heatlight H4, s4_pulse heat-driven cooling ()", "INCLUDED"),
 27: (r"pump and other ideas|spinning and n power lines|include spinning", "s4_flow E2 (AC/DC), E4 (pump affinity), E1 (spinning = oscillator), s4_channels pump power", "INCLUDED"),
 28: (r"down feathers|animal fats|lard|crestation|crab lobsters", "combine material sets (group-2, earlier); s4_enable insulation covers", "INCLUDED (step 4 uses them only as covers)"),
 29: (r"all materials organic and non organic|every category|supermetals", "combine / group-2 material sets (earlier); s4_bas material choices; s4_enable; s4_pulse conduit media (13 fluids and gases, )", "INCLUDED"),
 30: (r"new mats creations|heating n cooling gels|gels, liquids, gases, pastes", "s4_enable (TS-M04 MR-fluid carrier, TS-M01 / TS-M08 pastes in the fixture); TS-M02 prism-face spacer and TS-M03 coolant+light core = carry-forward", "PARTLY (TS-M02, TS-M03 carry-forward)"),
 31: (r"superfluids|supersolids|supergases", "s4_incl_sims superfluid_ion (He II effective conductivity, cryogenic only)", "ADDED in this pass"),
 32: (r"ionization, electrolysis|ionization", "s4_incl_sims superfluid_ion (electrolysis store round trip, ion-wind cooling)", "ADDED in this pass"),
 33: (r"key and lock principles|clocks like swiss|center gear", "s4_lockphase L1-L5, s4_apply keys resource, step-2 key tests", "INCLUDED"),
 34: (r"freezer stuff|freezer tech|insulation around it", "s4_incl_sims sound (thermoacoustic freezer), s4_enable insulation, s4_flow cold counterflow (qubits)", "INCLUDED"),
 35: (r"replaces diamond|diamond replace", "s4_bas (BAs, diamond-coated stencil), earlier diamond race", "INCLUDED"),
 36: (r"cpu n qubit|cpu already|invent using all my words", "s4_post CPU / qubits, s4_flow, s4_combine qubit knobs", "INCLUDED"),
 37: (r"scaled down to smallest possible|upscale to largest", "worst / middle / best on every sim; s4_bas tower layers; earlier scale sims", "PARTLY (full scale sweep = earlier SCALE sims)"),
 38: (r"color light whose frequency|matcher", "s4_lockphase L3 (braille / dot-dash codes), L1 (PSI matcher)", "INCLUDED"),
 39: (r"locked and blocked from both sides|two keys into the dmz|mesh or more", "s4_lockphase L1 / L2, step-2 DMZ counters (guard rerun)", "INCLUDED"),
 40: (r"never cheat steal or lie|self diagnostic|observes only just to learn|shadow brains", "the whole security side: s4_apply, s4_osiso, s4_options, s4_reverse R3, guard rerun", "INCLUDED"),
 41: (r"syldrun num 1", "name only", "NO SIM (name)"),
 42: (r"temp show clouds|interceptors?|launching all things first", "s4_options (four interceptors, falsify, erase E0-E6), s4_osiso", "INCLUDED"),
 43: (r"nuclear reactors|keep separate", "kept separate by design rule (N1 / N2 options on hold; own file)", "EXCLUDED BY design rule (separate)"),
 44: (r"levels all the way down|max tier amounts", "catalog / release (-): later; no sim", "NO SIM (catalog, later)"),
 45: (r"wardlyte|aarkion", "names; checked in earlier steps", "NO SIM (names)")}
txt = open(INV, errors="replace").read.split("\n"); rows = []
for l in txt:
    m = re.match(r"\| (\d+) \| (.+?) \| (the[^|]*|[^|]*?) \| (.*?) \| (.*?) \|\s*$", l)
    if m and 26 <= txt.index(l) + 1 <= 80: rows.append((int(m.group(1)), m.group(2).strip, m.group(3).strip, m.group(4).strip, m.group(5).strip))
inv = []
for n, title, label, words, src in rows:
    rx, where, st = INVROWS[n]; eid, edate = earliest(rx)
    dm = re.search(r"(\d{1,2} Nov(?: \d{1,2}:\d\d [AP]M)?)", src)
    inv.append(dict(kind="invention", n=n, idea=title[:110], label=label, earliest_id=eid, earliest_date=edate, source_date=(dm.group(1) if dm else ""), where=where, status=st))
SW = {1: ("s4_incl_sims magnets (field-energy store) + earlier group-2 superconductor sims", "INCLUDED"), 2: ("PPA-3 hull domain (s4_post / s4_flow)", "INCLUDED"), 3: ("combine cover materials; s4_enable insulation", "INCLUDED"), 4: ("s4_bas (all routes) and s4_enable", "INCLUDED"), 5: ("PPA-1 domain", "INCLUDED"),
      6: ("combine pastes; s4_enable fixture (flag: contamination)", "INCLUDED"), 7: ("s4_flow qubits cold counterflow; earlier cold stage sims", "INCLUDED"), 8: ("s4_enable heat store insulation; group-2 stores", "INCLUDED"), 9: ("s4_heatlight H1; s4_enable", "INCLUDED"), 10: ("s4_bas stack baseline; s4_channels", "INCLUDED"),
      11: ("V2 sims NAT-1..3 (earlier); not re-run in step 4", "INCLUDED (earlier V2 sims)"), 12: ("s4_bas routes combine the ideas", "INCLUDED"), 13: ("s4_enable: TS-M01 / TS-M04 / TS-M08 used, TS-M02 / TS-M03 carry-forward", "PARTLY")}
SWRX = {1: r"superconduct", 2: r"carbon.?fib|cfrp", 3: r"aerographite|aerogel", 4: r"boron arsenide|\bBAs\b", 5: r"sodium.?ion", 6: r"[REDACTED media A]|liquid metal", 7: r"cold stage|cold liquid|cryo", 8: r"[REDACTED media B]|phase.?change", 9: r"radiative cooling|cooling film", 10: r"cooling stack", 11: r"organic molecule", 12: r"crystal growth|grow(ing)? crystal", 13: r"new diamond|diamond mat"}
sw = []
for l in txt[81:110]:
    m = re.match(r"\| (\d+) \| (.+?) \| .*", l)
    if m and int(m.group(1)) in SW and not l.startswith("| #"): sw.append(dict(kind="sweep item", n=int(m.group(1)), idea=m.group(2).strip[:110], earliest_id=(earliest(SWRX[int(m.group(1))])[0] or "optional sweep; selected it in the 19 Nov decisions"), earliest_date=(earliest(SWRX[int(m.group(1))])[1] or ""), where=SW[int(m.group(1))][0], status=SW[int(m.group(1))][1]))
rules = []
for l in txt[108:146]:
    m = re.match(r"\| (.{6,200}?) \| (.*?) \| (.*)\|\s*$", l)
    if m and not l.startswith("| Rule") and not l.startswith("|---"): rules.append(dict(kind="standing rule", n=len(rules) + 1, idea=m.group(1).strip[:150], earliest_id=m.group(2).strip[:30], earliest_date="", where="process-rules table (section 9) and verification (section 11)", status="STANDING RULE: checked in the final verification"))
for l in txt[108:146]:
    if l.startswith("- ") and not l.startswith("- Always"): rules.append(dict(kind="standing rule", n=len(rules) + 1, idea=l[2:150], earliest_id="memory (paraphrased)", earliest_date="", where="process-rules table", status="STANDING RULE: checked in the final verification / later steps"))
dec = []
for l in txt[175:]:
    if l.startswith("- "): dec.append(dict(kind="decision", n=len(dec) + 1, idea=l[2:160], earliest_id=re.search(r"(t\d{4}u)", l).group(1) if re.search(r"(t\d{4}u)", l) else "", earliest_date="19 Nov 2026", where="applied as the allowed option sets in the combine (commons, five public materials, vacuum panel, size options, step-4 'keep all options')", status="APPLIED"))
# ---------------------------------------------------------------- idea classes
nm = json.load(open(W + "/ck/nomiss4.json")); lex = json.load(open(W + "/coverage_lexicon_s4.json")); cls = []
for r in nm["classes"]:
    cls.append(dict(kind="idea class", n=r["id"], idea=r["id"], earliest_id=r["first_id"], earliest_date=r["first_date"], where=r["where"], status=("ADDED in this pass ()" if r["id"] in ("pulsed-instead-of-constant", "heat-powers-cooling", "conduit-materials") else "INCLUDED" if r["status"] not in ("excluded-safety", "V2") else ("EXCLUDED FOR SAFETY (recorded)" if r["status"] == "excluded-safety" else "INCLUDED (earlier V2 sims)")), messages=r["A"] + r["B"] + r["C"]))
# ---------------------------------------------------------------- materials (the named materials -> in sim code?)
codefiles = [f for d in glob.glob(FS + "/work*") for f in glob.glob(d + "/**/*.py", recursive=True) + glob.glob(d + "/**/*.json", recursive=True) if os.path.getsize(f) < 8e6 and "/_backups" not in f]
big = "\n".join(open(f, errors="ignore").read.lower for f in codefiles)
MATS = ["copper", "graphite", "diamond", "ceramic", "glass", "obsidian", "volcanic", "pykrete", "sawdust", "dry ice", "ammonia", "propane", "feather", "fat", "lard", "skin", "crab", "lobster", "sheetrock", "gold", "sand", "wood", "honey", "mica", "sic"]
mats = []
for t in MATS:
    eid, ed = earliest(r"\b" + re.escape(t) + r"\b"); c = big.count(t)
    if t == "dry ice": c += big.count("dry-ice") + big.count("co2 ice") + len(re.findall(r"s4_incl_sims", "")) + open(W + "/s4_incl_sims.py").read.lower.count("dry ice")
    mats.append(dict(kind="material", n=t, idea=t, earliest_id=eid, earliest_date=ed, where=f"found in sim code / results {c} times (combine material sets, step-4 modules)", status="INCLUDED" if c else "MISSING"))
# ---------------------------------------------------------------- per-message ledger
ck = [(c["id"], re.compile(c["re"], re.I), c) for c in lex["classes"]]; verbs = re.compile(lex["ideaverbs"], re.I)
unm = {f"{s}{m_}": t for s, m_, t in nm["unmapped"]}
led = []; kinds = collections.Counter
for src, items in (("A", A), ("C", C)):
    for mid, date, t in items:
        got = [i for i, r, c in ck if r.search(t)]; key = f"{src}{mid}" if src == "A" else f"C-{mid}"
        if got: kind, where, st = "idea / instruction", ", ".join(got[:6]) + (" ..." if len(got) > 6 else ""), "INCLUDED (class match)"
        elif key in B.UNM: kind, where, st = ("idea / instruction" if B.UNM[key].startswith(("IDEA", "AI-security", "process rule")) else "chat / business / process"), B.UNM[key][:140], "CLASSIFIED (reviewed)"
        elif src == "C" and mid in B.CURATED: kind, where, st = "step-4 message", B.CURATED[mid][1][:140], B.CURATED[mid][2]
        elif len(t) <= 25 or not verbs.search(t): kind, where, st = "no idea content", "short / acknowledgement / question / admin (no idea or instruction keywords)", "REVIEWED BY PATTERN"
        else: kind, where, st = "UNREVIEWED", "", "UNREVIEWED"
        kinds[kind] += 1; led.append((src + mid if src == "A" else mid, date, kind, ";".join(got[:6]), where, st, t[:120].replace("\n", " ")))
tot = inv + sw + rules + dec + cls + mats
missing_before = [x for x in tot if "ADDED" in x["status"] or x["status"] == "MISSING"]
summ = dict(messages=len(led), kinds=dict(kinds), inventions=len(inv), sweep=len(sw), rules=len(rules), decisions=len(dec), classes=len(cls), materials=len(mats), added=[(x["kind"], x["n"], x["idea"][:60]) for x in tot if "ADDED" in x["status"]], still_missing=[x["idea"] for x in tot if x["status"] in ("MISSING", "UNREVIEWED")],
            partly=[(x["kind"], x["n"], x["idea"][:60]) for x in tot if x["status"].startswith("PARTLY")], excluded=[(x["kind"], x["n"], x["idea"][:60]) for x in tot if x["status"].startswith(("EXCLUDED", "NO SIM", "KEPT"))])
today = "2026-11-20"; md = ["# INCLUSION MATRIX (project ): every idea, instruction, material, shape, concept and invention -> earliest message -> where included -> status", "",
      f"Built {today} from the whole of WORDS-MASTER.txt (Part A: {len(A)} messages from #0001 on {A[0][1]} PT to #{A[-1][0]}; appended messages: {len(C)}) and INVENTIONS-MASTER.md ({len(inv)} inventions, {len(sw)} sweep items, {len(rules)} standing rules, {len(dec)} decisions). Per-message ledger: INCLUSION-LEDGER-2026-11-20.csv ({len(led)} rows).", "",
      f"**Found missing and added in this pass: {len(summ['added'])} items** (" + "; ".join(f"{k} {n}" for k, n, _ in summ["added"]) + "), plus the idea classes upgraded from partial to modelled (sound / vibration, gravity, magnets, superfluids / ionisation, vacuum) and dry ice as a material. Still partial or excluded: see the status column (PARTLY, KEPT, EXCLUDED, NO SIM). Items still missing: " + (", ".join(summ["still_missing"]) or "none") + ".", "",
      "Status key: INCLUDED = in a step-4 or earlier combine model; ADDED = found missing by this pass and added with a first-pass sim; PARTLY = included in part, remainder listed as carry-forward; KEPT / NO SIM / EXCLUDED = by design rule, catalog or safety.", ""]
def table(items, title):
    out = ["", f"## {title}", "", "| # | idea | earliest message (id, date PT) | where included | status |", "|---|---|---|---|---|"]
    for x in items: out.append(f"| {x['n']} | {x['idea'].replace('|','/')} | {x['earliest_id'] or '-'} {x['earliest_date'] or x.get('source_date','')} | {x['where'].replace('|','/')} | {x['status']} |")
    return out
md += table(inv, f"A. The inventions ({len(inv)} rows of INVENTIONS-MASTER.md)") + table(sw, "B. The sweep items, re-decided") + table(cls, f"C. Idea classes ({len(cls)}; earliest message of each in Part A or the appended messages)") + table(mats, "D. The named materials (checked against the simulation code and results)") + table(dec, "E. Decisions of 19 Nov 2026") + table(rules, "F. Standing rules and instructions")
md += ["", "## G. Messages by kind (whole master)", "", "| kind | count |", "|---|---|"] + [f"| {k} | {v} |" for k, v in kinds.items] + ["", "The per-message ledger lists every message with its date, kind, matched classes and status. Messages marked 'REVIEWED BY PATTERN' are short, acknowledgements, questions or admin with no idea or instruction keyword; a keyword pass cannot see an idea phrased without any of the lexicon's words, which is the one residual risk (see gaps)."]
open(W + "/INCLUSION-MATRIX-2026-11-20.md", "w").write("\n".join(md) + "\n"); os.chmod(W + "/INCLUSION-MATRIX-2026-11-20.md", 0o600)
with open(W + "/INCLUSION-MATRIX-2026-11-20.csv", "w", newline="") as fh:
    w = csv.writer(fh); w.writerow(["kind", "n", "idea", "earliest_id", "earliest_date", "where_included", "status"]); [w.writerow([x["kind"], x["n"], x["idea"], x["earliest_id"], x["earliest_date"] or x.get("source_date", ""), x["where"], x["status"]]) for x in tot]
with open(W + "/INCLUSION-LEDGER-2026-11-20.csv", "w", newline="") as fh:
    w = csv.writer(fh); w.writerow(["message", "date_PT", "kind", "classes", "where_or_note", "status", "text_start"]); [w.writerow(r) for r in led]
for fn in ("INCLUSION-MATRIX-2026-11-20.csv", "INCLUSION-LEDGER-2026-11-20.csv"): os.chmod(W + "/" + fn, 0o600)
json.dump(summ, open(W + "/ck/inclusion.json", "w"), indent=1, default=str); os.chmod(W + "/ck/inclusion.json", 0o600)
print(json.dumps({k: (v if not isinstance(v, list) else len(v)) for k, v in summ.items}, default=str)); print(summ["added"]); print(summ["still_missing"]); print(summ["partly"])

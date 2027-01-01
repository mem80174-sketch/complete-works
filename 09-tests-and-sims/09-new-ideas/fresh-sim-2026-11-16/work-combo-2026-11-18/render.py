# -*- coding: utf-8 -*-
import sys, os, re, datetime
sys.path.insert(0, os.path.dirname(__file__))
from data import PIECES, FLAGS, C, VERDICT, TITLES
BASE = "/workspace/legal/09-new-ideas/fresh-sim-2026-11-16/"
NOW = sys.argv[1] if len(sys.argv) > 1 else "12:55 AM"
STAMP = f"18 Nov 2026, about {NOW} PT"
REQ = ". 💛"

def shortdate(d):
    return d.split(" PT")[0] + (" PT" if " PT" in d else "")

def tag(code):
    name, date, quote, refs, basis = PIECES[code]
    if date.startswith("CONCEPT"):
        return f"{code}: {refs}"
    return f"{code}: {shortdate(date)}; {refs}"

def tag32(code):
    name, date, quote, refs, basis = PIECES[code]
    if quote:
        return f"{name} ({date}): “{quote}” [{refs}]"
    return f"{name} ({date if not date.startswith('CONCEPT') else refs}; {refs if not date.startswith('CONCEPT') else 'draft piece'})"

def tags(codes):
    return "; ".join(tag(c) for c in codes)

ORDER = ["P1","P2","P3","P4","P5","P6","P7","P8","P9"]
def counts(pid):
    t = sum(1 for c in C[pid] if c["typ"]=="T"); j = sum(1 for c in C[pid] if c["typ"]=="J")
    return t, j
def n_useful(pid):
    return sum(1 for c in C[pid] if c["strength"] in ("DIRECT","ASSIST"))
tot_T = sum(counts(p)[0] for p in ORDER); tot_J = sum(counts(p)[1] for p in ORDER)
tot = tot_T + tot_J

def esc(s): return s.replace("|","/")

L = []
w = L.append
w("# CPU and quantum combo pass: what the pieces give for the open problems")
w("")
w("> **Simple version**")
w("> Your pieces fit the CPU and quantum gaps only as support, not as the missing core parts. I joined only your own words and drafts, " + str(tot) + " ways in all. Package, timing, fan space and warm-side cooling are covered. A core, math unit, cache rules, qubit, error fix and cold stage are still yours to describe. Nothing here is a qubit. Classical light gating is not quantum.")
w("")
w(f"**{STAMP}.** Private. Not a filing. Not legal advice. Nothing filed, sent, paid or contacted. Content only: no sims, drawings or claims were run or changed. Claims v9, v10 and v11 were read only.")
w("")
w("**The request (18 Nov 2026, , verbatim):** “" + REQ + "”")
w("")
w("Sources: `CPU-QUBIT-COVERAGE-TEST-2026-11-17.md` (§E Q1-Q8), `CPU-OPEN-PROBLEMS-2026-11-18.md`, `CPU-FINDING-2026-11-17.md`, `ALLWAYS-MATRIX` and `ALLWAYS-PASS-SUMMARY` (17 Nov), CONCEPT §§11, 24, 26-31, claims v11 (read only), the idea log, `DECISIONS-ROUND-2026-11-17.md`, `CORRECTIONS-LOG.md`, `project-WORDS-*.txt`, and the original-6 PPA drafts. The chat transcript was not readable from this worker. The words come from the idea log and the word files, which quote them with dates.")
w("")
w("## 1. Result at a glance")
w("")
w("| Problem | Verdict | Ways found (already in drafts / new joins) | What the owner gets |")
w("|---|---|---|---|")
for p in ORDER:
    t, j = counts(p)
    v, s = VERDICT[p]
    if p == "P5":
        s = f"Every use named is covered, and {j + sum(1 for c in C[p] if c['typ']=='T' and c['id'] in ('5.10',))} more come from the words."
    w(f"| {TITLES[p].split(' (')[0] if p=='P9' else TITLES[p]} | **{v}** | {t} / {j} | {s} |")
w("")
w(f"Totals: {tot} ways ({tot_T} already in the drafts, read together; {tot_J} new joins of the tagged pieces, pending the pick).")
w("")
w("Quantum honesty: classical optical gating is not a qubit, not error correction, not a quantum memory, not a quantum sensor and not a quantum key link. Where a way only gives control, timing, cooling or data-path support, it carries the flag Q.")
w("")
w("## 2. How to read this")
w("")
w("- **Type T:** the way is already in the drafts. This file only reads the pieces together. **Type J:** a new join of the tagged pieces. It is not in the drafts. It waits for the pick.")
w("- **Strength:** DIRECT = the piece does that job. ASSIST = it helps the job. WEAK = it touches the job. NONE = it looks like the job but is not.")
w("- **Verdict scale (same as the 17 Nov coverage test):** COVERED = the words or drafts already do the job. PARTLY = the pieces can sit in the role but the whole part is not described. STILL GAP = nothing of the describes it.")
w("- **Basis:** W = the words. D = in the draft files, origin confirmed 17 Nov 2026,  (“1. Yes 2. Yes go”), counsel decides inventorship. P = the pick on a card.")
w("- **Flags:** " + " ".join(f"**{k}** {v}" for k, v in FLAGS.items))
w("- A dash in the matrix means no sensible role was found. It does not mean forgotten.")
w("- Nothing here invents a core, ALU, cache rule, clock tree, qubit, error code, fridge, quantum memory, sensor, source or key link. Anything that would need one is a problem for the owner in Section 8.")
w("")
w("## 3. The pieces and their source tags")
w("")
w("| Code | Piece | Date (PT) or draft | The words (verbatim) or draft | Basis |")
w("|---|---|---|---|---|")
for code, (name, date, quote, refs, basis) in PIECES.items:
    qd = f"“{quote}” Drafts: {refs}" if quote else f"Draft piece. {refs}"
    w(f"| {code} | {esc(name)} | {esc(date)} | {esc(qd)} | {basis} |")
w("")
w("## 4. The combinations, problem by problem")
w("")
for p in ORDER:
    v, s = VERDICT[p]
    t, j = counts(p)
    w(f"### {TITLES[p]}")
    w("")
    w(f"**Verdict: {v}.** {s} ({len(C[p])} ways: {t} already in drafts, {j} new joins; {n_useful(p)} DIRECT or ASSIST.)")
    w("")
    if p == "P9":
        w("Sub-verdicts: **9a control and readout rack: COVERED as a use** (the words 2:20 and , 17 Nov; claim 198), but fibre control of qubits is published art. **9b timing: PARTLY** (a timing-reference slot only). **9c quantum memory: STILL GAP.** **9d photon sources and detectors: PARTLY** (classical sources and a classical detector path only). **9e sensing: STILL GAP** (a data path only). **9f secure links: STILL GAP** (a classical link monitor only).")
        w("")
    w("| ID | Pieces | Source tags | What it gives | Type | Strength | Flags | Limit |")
    w("|---|---|---|---|---|---|---|---|")
    for c in C[p]:
        w(f"| {c['id']} | {', '.join(c['pieces'])} | {esc(tags(c['pieces']))} | {esc(c['text'])} | {c['typ']} | {c['strength']} | {', '.join(c['flags']) or '-'} | {esc(c['limit'])} |")
    w("")
    miss = {
    "P1":"Missing: how a core reads, decodes and runs an instruction; the pipeline; the instruction set. Wish only:  16 Nov “” and  17 Nov “I want to design my own new CPU”.",
    "P2":"Missing: add, subtract, magnitude compare. The same-or-different test is not an ALU.",
    "P3":"Missing: line size, which level keeps what, replacement, coherence; an architectural register file. The holds are register-like only.",
    "P4":"Missing: a core clock source, clock tree and domains. The timing serves the memory path.",
    "P5":"Missing: only a use that is not on any of the lists. Claim 197 lists the named uses; the extra joins here are not in claim 197 and claims are frozen.",
    "P6":"Missing: everything. No qubit kind is in the words.",
    "P7":"Missing: everything. The fault tolerance is classical.",
    "P8":"Missing: how to make the cold stage smaller or cheaper. The pieces touch only the warm side, cold-running electronics and a cold site.",
    "P9":"Missing: quantum memory, quantum sensor, quantum or entangled photon sources and detectors, secure-link physics, and the source of a timing reference.",
    }[p]
    w(miss)
    w("")
w("## 5. Matrix: piece against problem")
w("")
w("● = DIRECT or ASSIST in at least one way. ○ = WEAK or NONE only. — = no sensible role found.")
w("")
w("| Code | " + " | ".join(ORDER) + " |")
w("|---|" + "---|"*len(ORDER))
rank = {"DIRECT":2,"ASSIST":2,"WEAK":1,"NONE":1}
for code in PIECES:
    row = []
    for p in ORDER:
        m = 0
        for c in C[p]:
            if code in c["pieces"]:
                m = max(m, rank[c["strength"]])
        row.append("●" if m==2 else ("○" if m==1 else "—"))
    w(f"| {code} | " + " | ".join(row) + " |")
w("")
w("## 6. What the owner gets today with no new words")
w("")
w("**CPU package bundle (T, DIRECT or ASSIST):** an open or licensed core, fed over the optical memory links (1.1, 1.2); latch as the nearest level and towers as the bulk (3.1, 3.2); timing for the links from the latch deskew, the early gate, shutters and short-path tuning (4.1-4.4); no-fan cooling with a pump on heat plus power, flood-gate valves and dropping the biggest power cost (1.7); and the freed fan volume used as claim 197 names (5.1-5.5), plus the battery, heat-loop, shielding and insulation uses if selection open them (5.6-5.8, 5.10).")
w("")
w("**Quantum-rack bundle (T, with flag Q):** the same package as the classical control, memory, timing and cooling rack around someone else's quantum processor (6.1, 9a.1); the path and latches running cold next to a cryogenic system with the honest limits (8.1); pumps and flood gates on the warm side (8.2); a cold, space-facing site and a site cold store as concepts (8.3, 8.4); gated classical light sources (9d.1). No qubit, error correction, fridge, quantum memory, sensor or key link is in it.")
w("")
w("## 7. Risk flags for counsel and the prior-art sanity check")
w("")
w("**Patentability risks**")
w("- **Crowded art on the CPU side (K1).** Photonic latches, optical SRAM and optical caches are published and demonstrated, including a 2025 foundry-made cross-coupled photonic latch (IEDM 2025) and a shared optical L1 cache design (2022). Optical clock distribution is old and well published, including Intel patents from around 1999 and 2000 and a 2023 femtosecond demonstration. Reconfigurable optical math units and a 2-bit all-optical CPU have been shown. The edge in these areas is hold-until-change that keeps the light dark, TwinPath, and the package. Do not claim an optical cache, optical clock or optical ALU in general.")
w("- **Crowded art on the quantum side (K1).** Optical fibre control and readout of superconducting qubits is published (Nature 2021; all-optical readout in Nature Physics; 2025 preprints). The control-rack use alone is weak. It needs HoldGate, TwinPath or gating to carry it. Quantum key distribution, satellite links and quantum seals are large fields. Quantum memory protocols are large. Fire-on-change sensors are already flagged HIGH risk in the improve list.")
w("- **TwinPath near a qubit-converter family (K2).** Published qubit-converter art uses two rails, an unequal delay line, a fast switch and a clock (one listing shows US 12566355; the earlier prior-art file lists US12019354B2; counsel should confirm the numbers). TwinPath is classical, value-dependent delay and is not a qubit. A lawyer should check that no reading of it lands on that family. Do not describe TwinPath as a qubit or as a qubit encoder.")
w("- **Inventorship (I).** Pieces from CONCEPT §11 (cold, radiation-hard, tamper-evident, reroute, colour per layer, fibre) are draft-basis D. Their specifics are not in the chat words. Counsel decides. Joins that rest on them are less safe.")
w("- **Obvious joins (O).** Putting a known part in freed volume, or joining two known parts, may not stand alone. The value is in the combination with the core pieces.")
w("- **Public disclosure.** Everything here is private. Posting, pitching or showing it before the filing, or without an NDA, can hurt rights. The new joins are not in the two provisionals yet. Nothing filed.")
w("- **Trade secrets (TS).** Shield recipes, settings, cutoffs and suppliers stay secret.")
w("")
w("**Export and military (X).** Quantum items and cryogenics are export-controlled. In the US a September 2024 rule added controls on quantum computers, cryogenic cooling systems that reach 0.1 K or below at stated power, cryo-CMOS and parametric amplifiers, cryogenic wafer probing, and the related software and technology (for example ECCN 3A904 and 4A906). A fridge or cryogenic design, a quantum rack for foreign buyers, and radiation-hard or tamper-evident variants may need a lawyer's export review. All of that stays generic and held for counsel. Nothing military was added. The generic Military line already flagged in claims v7 is unchanged.")
w("")
w("**Prior-art sanity check (generic words only, 18 Nov 2026, ; no claim text, no secrets).** Queries and what they showed:")
w("")
w("| Query (generic) | Finding | Link |")
w("|---|---|---|")
w("| optical memory latch buffer between processor and memory, photonic cache | Photonic latch for on-chip memory on a foundry platform (IEDM 2025); 16 GHz optical cache (2013); shared optical L1 cache (2022). | https://doi.org/10.1109/iedm50572.2025.11353814 ; https://doi.org/10.1109/jlt.2013.2290741 ; https://doi.org/10.1145/3531012 |")
w("| dual-rail photonic qubit, path delay line, time-bin qubit | Two-rail qubits converted with unequal delay and a switch; patent listing; on-chip converter preprint. | https://exa.ai/library/legal/patent/jzd0hf1hqyn ; https://arxiv.org/abs/2511.16350 |")
w("| export controls, quantum computers, dilution refrigerators, cryogenic | BIS interim final rule 6 Sep 2024: 3A904 cryogenic systems, 3A901 cryo-CMOS and amplifiers, 4A906 quantum computers. | https://www.federalregister.gov/documents/2024/09/06/2024-19633/commerce-control-list-additions-and-revisions-implementation-of-controls-on-advanced-technologies |")
w("| optical clock distribution on chip | Optical clock networks, Intel optical clock patents, 2023 femtosecond comb clock demonstration. | https://www.nature.com/articles/s41467-023-38122-3 ; https://www.freepatentsonline.com/6125217.html |")
w("| optical fibre link from room-temperature electronics to a cryogenic quantum processor | Photonic control and readout of superconducting qubits, 2021 and later. | https://www.nature.com/articles/s41586-021-03268-x ; https://www.nature.com/articles/s41567-024-02741-4 |")
w("| all-optical logic gate, photonic arithmetic unit | Reconfigurable optical ALU (2026), optical adders, 2-bit all-optical CPU (2024). | https://www.nature.com/articles/s41467-026-75750-x ; https://arxiv.org/html/2403.00045v1 |")
w("| quantum key distribution free-space satellite, tamper detection | Satellite QKD and quantum seals are established. | https://www.nature.com/articles/nature23655 ; https://arxiv.org/abs/1508.05334 |")
w("| quantum memory, photonic storage of photon states | Rare-earth and atomic-ensemble memories are a mature field. | https://arxiv.org/pdf/1502.00307 |")
w("| quantum sensor readout electronics | Standard photodiode, ADC and FPGA servo paths for magnetometers and clocks. | https://tf.nist.gov/general/pdf/2947.pdf |")
w("| quantum error correction decoder, real-time, sparse detection events | FPGA decoders in under a microsecond; event-driven sparse decoding is known. | https://arxiv.org/html/2410.05202v1 |")
w("| JWST passive cooling radiator temperature | Passive radiators about 35-40 K; the mid-infrared instrument needs an active cryocooler to about 6-7 K. | https://science.nasa.gov/mission/webb/cryocooler/ |")
w("")
w("This is a light keyword look, not a patent search and not a clearance opinion. It cannot prove anything is free to use.")
w("")
w("## 8. Remaining open problems")
w("")
w("The short list, written as problems to solve in the words, is in `CPU-OPEN-PROBLEMS-2026-11-18.md`. Problems 1 to 4 and 8 are narrower now because the pieces nearest to each are listed. Problem 5 is nearly closed. Problems 6, 7 and 9c to 9f are unchanged: nothing of the sits there.")
w("")
w("## 9. What was and was not done")
w("")
w("- Written: this file, the updated `CPU-OPEN-PROBLEMS-2026-11-18.md`, `STRINGENT-CHECK-combo-pass-2026-11-18.md`, a CONCEPT §32 draft tagged “content pass, pending the pick”, and log lines in the idea log, `DECISIONS-ROUND-2026-11-17.md` and `CORRECTIONS-LOG.md`.")
w("- Backed up before editing: the five edited files, in `/workspace/legal/backups/` with the suffix `.pre-combo-pass-*`. Snapshot tarball: see Section 10.")
w("- Not touched: claims (v9, v10, v11 md5 unchanged), drawings, sims, charts, market and money files. No sims, no drawings, no claims. The owner gets asked before any full refresh.")
w("- Not done and not allowed without the owner: sending anything to the lawyer, filing, spending, sharing outside.")
w("")
w("## 10. Snapshot")
w("")
w("Snapshot tarball: `/workspace/legal/backups/FRESH-SIM-combo-pass-20261118-005122.tgz` with a `.sha256` file beside it. Pre-edit copies: `/workspace/legal/backups/*.pre-combo-pass-20261118-004641`.")
open(BASE + "CPU-QUANTUM-COMBO-PASS-2026-11-18.md", "w").write("\n".join(L) + "\n")

# ---------------- open problems
O = []
o = O.append
o("# CPU / qubit open problems for project (updated 18 Nov 2026, about " + NOW + " PT)")
o("")
o("> **Simple version**")
o("> These are problems, not answers. Answer any you like in your own words, in any order. Skip any you don't want. Whatever you write is yours and gets logged word for word. The combo pass already joined your pieces. These are what is left.")
o("")
o("Requested verbatim  18 Nov: \" 🙏\"")
o("Check result: Q1-Q8 (CPU-QUBIT-COVERAGE-TEST §E) were posed 17 Nov . No later message of the answers any of them.")
o("Then, verbatim  18 Nov: \"" + REQ + "\"")
o("Combo pass result: `CPU-QUANTUM-COMBO-PASS-2026-11-18.md`. Nothing new was invented. No design was added for any problem below.")
o("")
o("Old labels: P1 core, P2 math unit, P3 cache and registers, P4 core clock, P5 fan space, P6 qubit, P7 quantum error correction, P8 cold fridge. New: P9 quantum beyond qubits.")
o("")
o("## The problems")
o("")
p5T = [c["title"] for c in C["P5"] if c["typ"]=="T"]
p5J = [c["title"] for c in C["P5"] if c["typ"]=="J"]
probs = [
("1","P1 Core","How would you have your core fetch an instruction, know what it means, and run it?","Your pieces nearest: the optical memory link into the processor, HoldGate, TwinPath, the early gate, the activity signal.","Narrower: the feed path is covered. Decode and run are open."),
("2","P2 Math unit","How would your chip add, subtract and compare numbers while using little power?","Nearest: the same-or-different bit test, the different arrival times of a 0 and a 1, the early gate.","Open. Only a same-or-different test exists."),
("3","P3 Cache levels","How many levels of fast memory do you want near the core, what lives in each, and what decides what stays?","Nearest: the latch, the tower, the three placements, 1, 2, 4 or up to 48 towers.","Narrower: levels by placement can be built from your pieces. The rules are open."),
("3b","P3 Registers","What should hold the numbers the core is working on right now?","Nearest: HoldGate holds.","Open."),
("4","P4 Core clock","What keeps every part of the core in step? Does your core need a beat at all?","Nearest: the common timing reference, the early gate, pulsed light, shutters, bounces.","Narrower: timing for your links is covered. A core clock is open."),
("5","P5 Fan space","Is there any use for that space that is not on either list below?","Already in your drafts (claim 197 and §31): " + "; ".join(p5T) + ". New joins from your own words, waiting for your pick: " + "; ".join(p5J) + ".","Nearly closed."),
("6","P6 Qubit","What would you make that holds a 0 and a 1 at once without being disturbed?","Nearest: none. Your two-path split routes by bit value. It is not a qubit.","Open. Nothing of yours is here."),
("7","P7 Quantum errors","How would you catch and fix errors in a qubit?","Nearest: none. Your fault tolerance is classical.","Open."),
("8","P8 Cold fridge","How would you make cooling near absolute zero smaller or cheaper?","Nearest: cold-running latches, warm-side pumps, a cold space-facing site, a fibre-ice cold store.","Narrower: warm side is covered. The cold stage is open."),
("9a","P9a Quantum control and readout","Which part of the link between the warm rack and the cold system should be yours?","Nearest: your control paths, HoldGate, gating, the early gate.","Covered as a use. What is yours to add is open."),
("9b","P9b Quantum timing","Where should your common timing reference come from?","Nearest: the latch that lines paths up to one reference.","Open."),
("9c","P9c Quantum memory","Do you want to store a quantum state, and what would hold it?","Nearest: none. HoldGate holds a classical bit.","Open."),
("9d","P9d Photon sources and detectors","Do you want your own sources or detectors for single photons or photon pairs, and what kind?","Nearest: your gated classical sources and your detector plus latch.","Open."),
("9e","P9e Quantum sensing","What would you sense, and how would your pieces read it?","Nearest: your data path and gating.","Open."),
("9f","P9f Secure links","Do you want a link that can tell when someone listens, and how would it know?","Nearest: your path monitor. It is not a quantum key link.","Open."),
]
for n, t, q, near, st in probs:
    o(f"**{n}. {t}.** {q}")
    o(f"   {near} {st}")
    o("")
o("Rules that still hold: the ideas stay the; any answer is logged verbatim with the date; nothing is filed, sent, paid or shared; military stays generic and held for counsel; trade secrets stay under NDA; nuclear stays separate.")
open(BASE + "CPU-OPEN-PROBLEMS-2026-11-18.md", "w").write("\n".join(O) + "\n")

# ---------------- concept 32
S = []
s = S.append
s("## 32. CPU and quantum combo pass: the pieces joined for the open CPU and quantum problems (content pass, pending the pick)")
s("")
s(f"Added {STAMP}, after project asked : “{REQ}” This section only joins pieces already on record: the recorded words, or pieces in the draft files (Sections 3-31 of this written concept and claims draft v11, read only). It adds no processor core, instruction set, arithmetic unit, cache rule, clock tree, qubit, error-correction method, fridge, quantum memory, quantum sensor, single-photon source or detector, or quantum key link. Classical optical gating is not quantum. Items marked T are already in the drafts and are listed to show the role. Items marked J are new joins. Every item is tagged \"content pass, pending the pick\". Nothing here is a claim. Military stays generic and held for counsel. Quantum and cryogenic items are held for counsel export review. Recipes and settings stay trade secrets. Nuclear is not part of this section. The full list, with the flagged weak joins, is in `fresh-sim-2026-11-16/CPU-QUANTUM-COMBO-PASS-2026-11-18.md`.")
s("")
k = 0
for p in ORDER:
    items = [c for c in C[p] if c["inc32"]]
    if not items: continue
    s(f"### 32.{ORDER.index(p)+1} {TITLES[p].split(' (')[0] if p=='P9' else TITLES[p]}")
    s("")
    for c in items:
        k += 1
        bs = sorted({PIECES[x][4] for x in c["pieces"]})
        basis = "/".join(bs)
        s(f"**32-{k}. {c['title']}.** [{c['typ']}; basis {basis}; flags {', '.join(c['flags']) or 'none'}] {c['text']} *Source:* {'; '.join(tag32(x) for x in c['pieces'])}. *Tradeoff:* {c['limit']} *Status:* content pass, pending the pick.")
        s("")
s("### 32.10 Status")
s("")
s("Content pass only. Pending the pick. No sims, drawings or claims were run or changed. Claims v9, v10 and v11 are untouched. Open problems for the owner are in `CPU-OPEN-PROBLEMS-2026-11-18.md`. Nothing filed, sent, paid or contacted.")
s("")
open(BASE + "work-combo-2026-11-18/CONCEPT-S32-draft.md", "w").write("\n".join(S) + "\n")
print("tot", tot, tot_T, tot_J, "inc32", k)

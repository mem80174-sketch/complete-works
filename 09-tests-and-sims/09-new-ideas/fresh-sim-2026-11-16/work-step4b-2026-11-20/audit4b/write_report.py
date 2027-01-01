import csv, json, collections, sys, re, os
sys.path.insert(0, "audit4b"); import map as M, numpy as np
rows = list(csv.DictReader(open("VERBATIM-INCLUSION-MATRIX-2026-11-20.csv")))
K = collections.Counter(r["kind"] for r in rows); S = collections.Counter(r["status"] for r in rows if r["kind"] != "question/chat-only"); SRC = collections.Counter(r["src"] for r in rows)
lf = json.load(open("audit4b/label_flags.json")); inc = json.load(open("ck/inclusion_adds.json"))
R = M.registry; sc = [r for r in R if r["rid"].startswith("SC")]; im = [r for r in R if r["rid"].startswith("IM")]
docs = [M.toks(r["text"]) for r in R]; import math
df = collections.Counter(w for d in docs for w in set(d)); idf = {w: math.log(len(docs) / (1 + c)) + 1 for w, c in df.items}
def v(ts):
    c = collections.Counter(ts); d = {w: (1 + math.log(n)) * idf[w] for w, n in c.items}; n = math.sqrt(sum(x * x for x in d.values)) or 1; return {w: x / n for w, x in d.items}
scv = [v(M.toks(r["text"])) for r in sc]; imrows = []
for r in im:
    a = v(M.toks(r["text"])); best = max(range(len(sc)), key=lambda j: sum(a.get(w, 0) * scv[j].get(w, 0) for w in a)); s = sum(a.get(w, 0) * scv[best].get(w, 0) for w in a)
    imrows.append((r["rid"], r["label"][:90], sc[best]["rid"], sc[best]["label"][:70], round(s, 2), sc[best]["status"]))
idea_n = K["idea/instruction"] + K["card answer"]
fixed = [r for r in rows if r["status"] == "FIXED"]; added = [r for r in rows if r["status"] == "ADDED"]
LASTL = max((r['id'] for r in rows if r['src']=='L'), key=lambda x: int(re.sub(r'\D','',x)))
L = []; A = L.append
A("# VERBATIM INCLUSION AUDIT of step 4b against ALL of the words (), 2026-11-20 (PRIVATE, mode 600)\n")
A("The order (): \".\" Matrix with the exact words for every message: `VERBATIM-INCLUSION-MATRIX-2026-11-20.csv` (full verbatim text in the last column). Trade secrets and nuclear stay private: this file, the matrix and the csv are mode 600, nothing was sent.\n")
A("## 0. What was and was not checked (read this first)\n")
A(f"- **Units read: {len(rows)}** = {SRC['A']} Part A messages (#0001-#1279, main chat, 8 Nov to 19 Nov UTC) + {SRC['L']} live t-id messages (-{LASTL}, includes every message through the latest) + {SRC['B']} Part B fragments (card answers and snippets that are NOT found inside Part A). Part B items found inside Part A were not double counted.")
# Dynamic hole: re-read the master and list every still-missing t-id in the historically gapped ranges. Do not invent their text.
import pathlib as _pl
_master = open("/workspace/legal/WORDS-MASTER.txt", errors="replace").read
_have = set(int(m.group(1)) for m in re.finditer(r"\bt(\d+)u\b", _master))
def _missing(lo, hi):
    return [f"t{i}u" for i in range(lo, hi+1) if i not in _have]
def _ranges(ids):
    if not ids: return "none (all present)"
    out=[]; s=e=ids[0]
    for x in ids[1:]+[""]:
        if int(x[1:-1]) == int(e[1:-1])+1: e=x
        else:
            out.append(s if s==e else f"{s}–{e}"); s=e=x
    return ", ".join(out)
_m1273 = _missing(1273, 1402); _m1560 = _missing(1560, 1560); _m1625 = _missing(1625, 1628)
_still = _m1273 + _m1560 + _m1625
A("- **The words master was re-checked for the previously flagged gaps.** – and  are now present in the master (backfilled) and are included in this audit. " + (f"**Still missing, so still UNCHECKED (do not invent their text; recover from the transcript by these ids / row refs): {_ranges(_still)} — {len(_still)} ids.** Full list: " + ", ".join(_still) + "." if _still else "No remaining gaps in those ranges.") + " Some of – may be non-user ids. SearchTranscripts here cannot read the main chat. The parent (which can) should append any still-missing messages; the audit script re-runs on the new file in about 15 seconds (`audit4b/build_matrix.py`). Until then those messages are UNCHECKED, not 'not the'.")
A("- Method: every unit is scored by a program (tf-idf cosine against {len(sc)} SIM-COVERAGE rows + 45 inventions-master rows), not by a keyword gate. Units with a weak match (all 515 long ones and the idea-bearing short ones) were READ BY HAND. A strong match is by words only; it shows where the idea went, not that the sim does what noted. The by-hand check of 'does the knob, sim and test do what noted' was done for the gaps below and for the rows whose label differs from the words, not for each of the lexically-mapped messages. Those are listed as 'MAPPED (lexical, unconfirmed)' for a later pass or for you.\n")
A("## 1. Counts\n"); A("| Item | Count |\n|---|---|")
A(f"| Messages checked (units) | {len(rows)} |\n| Ideas found (idea or instruction messages + card answers) | {idea_n} ({K['idea/instruction']} idea/instruction + {K['card answer']} card answers) |")
A(f"| Already correct | {S['ALREADY CORRECT (id-linked)'] + S['ALREADY CORRECT (lexical-strong)']} ({S['ALREADY CORRECT (id-linked)']} id-linked to a registry row, {S['ALREADY CORRECT (lexical-strong)']} strong word match) |")
A("| Status of every idea/instruction/card unit | " + "; ".join(f"{k}: {v}" for k, v in S.most_common) + " |")
A(f"| Still only mapped by words (unconfirmed) | {S['MAPPED (lexical, unconfirmed)']} (was 213 before the by-hand pass) |")
A(f"| No sim needed (process, legal, market, chat), read by hand, ideas only | {S['NO SIM NEEDED (process, legal, market, chat) - read by hand']} |")
A(f"| Partial / flagged / open (listed in section 7) | {S['PARTIAL (hand-read): covered in part']} partial; {S['FLAGGED FOR LAWYER (not modeled)']} flagged for lawyer; {S['OPEN QUESTION (the decision)']} open question |")
A(f"| Fixed mismatches | 4 semantic fixes (F1-F4 below, {len(fixed)} messages) + {lf['flag']['LABEL NOT IN WORDS (coined or paraphrased)']} registry labels that now carry the verbatim words |")
A(f"| Newly added (own sims and tests) | 3 (N1 is the F1 rebuild; N2 lanes + interference, N3 linked latches), {len(added)} messages, 35/35 tests pass, plus the observer-learning test |\n| Question or chat-only messages | {K['question/chat-only']} |\n")
A("The class split is by cue words and then corrected by hand for the weak-match list; it will have errors on short messages. Source: matrix column `kind`.\n")
A("## 2. Mismatches found and fixed (old wording / the words / fix)\n")
A("| # | Old (ours) | The words (verbatim) | Fix |\n|---|---|---|---|")
rw = lambda i: next(r["verbatim"] for r in rows if r["id"] == i).replace("|", "/").replace("\n", " ")
A(f"| F1 | Row 8 label 'common bit takes the short path (TwinPath)'; sim = Zipf pattern ordering of switch steps (s4_enable a_twinpath_patterns), no 0/1 split, no flip, no bounce | #0316 \"{rw('#0316')[:330]}\" / #0317 \"{rw('#0317')[:260]}\" / #0318 \"{rw('#0318')}\" | New sim N1 (s4b_inclusion_adds): 0 short/1 long, flipped, adaptive more-used-short, periodic flip, bounces added until the delay is met; row 8 relabelled with the words |")
A("| F2 | Coined names used as labels (Starhitch, Lifehaven, Pykrete-X, Wellspring, Sunreach, Swiftforge, TwinPath, HoldGate) | #0811 \"?\" / #0517 \"Found Foundholt Wardlyte for now.\" | New csv columns `his_words_verbatim` and `label_check` on every registry row; coined names stay only as handles. HoldGate is flagged as our handle for the 'storing on the top parts' + 'latch' words |")
A("| F3 | Syldrun observer (Y02) was run without learning: solo 36/46/52%, removing it cost +0.1/0/0 pts | #1134 \".\" | New observer-learning test (syl_observer.py): 6 learning passes after the checks, main + 3 sub observers, central-store feedback, drift and poisoning guards (see SYL-OBSERVER-LEARNING-2026-11-20.md) |")
A("| F4 | Registry rows presented the analysis-only items (95-105 C tower goal, 50-100 um graphite wrap, 'diamond-like film' k=8, BAs as 'your own word') with no flag | Inventions master section 'Not the, never adopted' and  \"\" | Marked ASST-ONLY / PUBLIC in the audit; BAs card already closed by  (no change to numbers) |")
A("")
A("## 3. Newly added (what the sims say)\n")
for c in ("worst", "mid", "best"):
    t = inc["N1_twinpath_bits"][c]; r = t["rows"]; k = "adaptive: the more-used bit gets the short path (the main rule)"; kp = "adaptive + periodic flip (the 'so the gap is closed')"
    A(f"- **N1 TwinPath, {c}** (1-bit share {t['params']['p1']:.2f}): bounces added {t['bounces_added']}, delay met {t['delay_met']}; light needed vs every bit on the delayed long path: adaptive {r[k]['energy_vs_long_reference']:.3f}, periodic flip {r[kp]['energy_vs_long_reference']:.3f}; heat gap between the paths: adaptive {r[k]['heat_gap']:.2f}, periodic flip {r[kp]['heat_gap']:.2f}. {'At 50/50 bits the split gives the same light as fixed or flipped; the saving comes from skew.' if c == 'worst' else ''}")
A("  Honest reading: the split saves light only against 'send every bit down the long path'; against equal short paths it always costs more (the lower-bound row). Periodic flip narrows the heat gap but does not close it (path losses differ), so 'so the gap is closed' is only partly achieved.")
for c in ("worst", "mid", "best"):
    L2 = inc["N2_lanes_interference"][c]; A(f"- **N2 lanes, {c}**: max lanes inside a 0.5 dB penalty cap: none {L2['none']['max_lanes_within_cap']}, time-slot stagger {L2['time-slot stagger']['max_lanes_within_cap']}, wavelength offset {L2['wavelength offset (alternate lanes)']['max_lanes_within_cap']}, all three {L2['stagger + wavelength + polarization (alternate)']['max_lanes_within_cap']}; single lane has no interference. Throughput at that count {L2['stagger + wavelength + polarization (alternate)']['throughput_gbps_at_max']} Gb/s, {L2['stagger + wavelength + polarization (alternate)']['pj_per_bit_at_max']:.2f} pJ/bit (all assumptions A).")
for c in ("worst", "mid", "best"):
    l = inc["N3_linked_latches"][c]["rows"]; A(f"- **N3 latches, {c}**: undetected error single {l['single latch']['undetected']:.1e}, linked pair {l['two linked latches (compare, same time same value)']['undetected']:.1e} (detects {l['two linked latches (compare, same time same value)']['detected']:.1e}, false alarms from skew {l['two linked latches (compare, same time same value)']['false_alarm']:.1e}), triple vote {l['three latches (vote)']['undetected']:.1e}.")
A("\n## 4. Every row of INVENTIONS-MASTER.md (section 1, 45 rows) -> best registry row\n"); A("| Master row | Invention | Best registry row | Registry label | Match | Registry status |\n|---|---|---|---|---|---|")
for a, b, c, d, e, f in imrows: A(f"| {a} | {b} | {c} | {d} | {e} | {f} |")
A("\nMatches under 0.15 are weak; read them as 'check by hand'. The 13 sweep items and the standing-rule rows of the master are rows of the registry already (kinds `sweep item`, `standing rule`).\n")
A("## 5. Labels not in the words (133): first 40\n"); A("| Registry # | Kind | Label | The earliest message |\n|---|---|---|---|")
for n, k, l, e in lf["low"][:40]: A(f"| {n} | {k} | {l.replace('|', '/')} | {e} |")
A("\nThe rest are in SIM-COVERAGE-2026-11-20-STEP4B.csv (column `label_check`). They are summaries, not errors by themselves; each now has the verbatim words next to it.\n")
A("## 7. Final pass (this run): hand-read of the weak matches, live messages through " + LASTL + ", wording fixes\n")
A("- The 213 units that had only a words-based match were read one by one. 36 were confirmed to a registry row by hand; 44 are standing instructions or card answers whose registry row holds the rule; the rest (about 130) are process, legal, ownership, naming, pricing or chat and need no sim. A few short lines in that list were skimmed rather than studied, so treat 'no sim needed' as my reading, not a certainty. The 128 'lexical-strong' and 43 'id-linked' rows are matched by wording or id and were not each re-read.")
A("- Partial or flagged after the by-hand pass: #0631 (encase in a vented cooling case: vents are modelled, a separate case option is not), #0989 (odd/even/round split between the side and others: not its own sim), #0997 (space defenders shooting volleys while shielded and moving: weapons-adjacent, flagged for the lawyer, not modelled).")
A("- Wording items in this pass: registry rows L11-L26 (the - additions) were appended with the verbatim words in the column his_words_verbatim, so they carry the wording rather than ours. No new semantic mismatch of the earlier F1-F4 kind was identified in this window. The one wording difference still open is  ('') versus the build's 'flagged for lawyer, not modeled' (the decision). Earlier fixes F1-F4 stand.")
A("- New live messages since the last audit, the exact words and where each went ( onward): see the table below.\n")
A("| ID | The words (verbatim) | Status | Where |\n|---|---|---|---|")
_seen = set
for r in rows:
    if r["src"] == "L" and int(re.sub(r"\D", "", r["id"])) >= 1560 and (r["id"], r["verbatim"]) not in _seen:
        _seen.add((r["id"], r["verbatim"])); A(f"| {r['id']} | {r['verbatim'][:260].replace('|','/').replace(chr(10),' ')} | {r['status'][:40]} | {(r['sims'] or r['note'])[:120].replace('|','/')} |")
A("")
A("## 6. Public / the flags\n- Nuclear stays in `nuclear-private/` (separate run). Trade secrets stay in the private catalogs. Neither was copied into any shared file by this audit.\n")
open("VERBATIM-INCLUSION-AUDIT-2026-11-20.md", "w").write("\n".join(L) + "\n"); os.chmod("VERBATIM-INCLUSION-AUDIT-2026-11-20.md", 0o600)
print(K, S, SRC)

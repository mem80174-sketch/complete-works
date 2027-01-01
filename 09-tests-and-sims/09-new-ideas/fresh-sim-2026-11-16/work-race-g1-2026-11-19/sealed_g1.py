#!/usr/bin/env python3
"""Builds the Lane B sealed choices G1-1.. from the checkpoints; writes the addendum into the sealed file once (backup first); make_report2 lists the titles only."""
import json, os, sys, shutil, collections, datetime
HERE = os.path.dirname(os.path.abspath(__file__)); FS = os.path.dirname(HERE); CK = HERE + "/ck"; L = lambda p: json.load(open(p)); SF = FS + "/SEALED-OPTIONAL-CONCLUSIONS-2026-11-18.md"
S = L(CK + "/race_rows.json")["sealed"]; DL = L(CK + "/diamond_lanes.json"); COL = L(CK + "/cooling_lanes.json"); CO = L(CK + "/cooling_all.json"); PPA = L(CK + "/ppa.json"); DM = L(CK + "/diamond_all.json")
def grp(p): return {k: v for k, v in S.items if k.split("|")[0] == p}
def c(x, n=240): s = json.dumps(x, default=str); return s if len(s) <= n else s[:n] + "..."
ch = []
ch.append(("G1-1", "Package and chip-line settings where Lane B's own search won (15 tier x case sets)", "; ".join(f"{k[3:]}: {c(v, 170)}" for k, v in grp("T1").items) + " (lane B matched or beat the setups in 12 of 15 by wider option lists, higher wall power in several; thermal limits assumed)."))
ch.append(("G1-2", "Routing, TIM compound, readout and cold-line picks of Lane B", " ".join([f"{k}: {c(v, 100)};" for k, v in {**grp("T2"), **grp("T3"), **grp("T6"), **grp("T7")}.items])))
ch.append(("G1-3", "CPU core picks of Lane B: registers, near memory, cores, math unit, brain pools", " ".join(f"{k}: {c(v, 110)};" for k, v in {**grp("C2add"), **grp("C3"), **grp("C5"), **grp("C6"), **grp("BR")}.items)))
sl = CO["slope_sensitivity"]
ch.append(("G1-4", "Cooling: keep the setups; add a freezer-style stage (R134a, R1234yf or small-charge indirect R290) only where it pays", f"At the assumed 0.4% throughput per kelvin the setups win all 225 package cells. Freezer-style plus the enhancements wins the hot-desert and tropical-humid worst cells from 0.8%/K upward (30 of 225 cells). The quantum-rack warm side (15 kW at a 20 C supply) needs it in 6 of 15 climate/case sets. Optimiser lanes: A won 36 of 45, tie 9. Refrigerant rule and secondary-loop choice are mine (R290 flammable, indirect only); the enhancements are the."))
dd = []
for k, v in DL.items: dd.append(f"{k}: B {c(v['B']['best'], 120)} J {v['B']['J']:.4g}")
ch.append(("G1-5", "Diamond replacement picks where public candidates enter the winning combos (Lane B search results)", " | ".join(dd)))
ch.append(("G1-6", "Quantum-side picks of Lane B", f"Q2 calibration schedule: {c({k: S[k] for k in S if k.startswith('Q2|')}, 500)}. Q3 coldest stage: {c(grp('Q3'), 500)}. Q4 memory: {c({k: v['best'] for k, v in grp('Q4').items}, 500)}. Photon gate/detector: {c(grp('PH'), 500)}. Sensing: {c(grp('Q6'), 700)}. Lane B won the coldest stage by about 3% with a thicker film and kevlar or foil-aerogel supports; Lane A won quantum memory by its release filters plus the central store."))
pp = collections.defaultdict(list)
for k, v in PPA.items:
    it, use, pl, cs = k.split("|"); pp[(it, pl, cs)].append(v["B"]["best"])
ch.append(("G1-7", "Original six PPA-1..6: Lane B life, overhaul and spares picks (per item, place, case; first use shown)", " ".join(f"{it}/{pl}/{cs}: {b[0][0]}yr, overhaul {b[0][1]}, spares {b[0][2]};" for (it, pl, cs), b in pp.items)))
ch.append(("G1-8", "Where the shadow-copy decision changed", "Earlier (software layouts, item 23) I advised against shadow copies of the other side's instructions.  answer is about pre-operation proceed checks on the qubit side, a different thing; the software advice stands, the qubit-side check is built as noted."))
ch.append(("G1-9", "Sealed file access", "As relayed (): only project, and the lawyer if needed. This applies to this file and to the sealed secrets store; nothing in either is opened for anyone else."))
def write:
    txt = "\n\n## Group-1 race addendum (19 Nov 2026): my own additions as numbered choices, optional side only\nSource work: `work-race-g1-2026-11-19/`. Nothing here is adopted, claimed, drawn or filed. All figures modeled stand-ins (A). The public race report refers to this section by name only.\n" + "\n".join(f"- **{i}. {t}.** {x}" for i, t, x in ch) + "\n"
    cur = open(SF).read
    if "Group-1 race addendum" in cur: cur = cur[:cur.index("\n\n## Group-1 race addendum")]
    else: shutil.copy(SF, SF + ".pre-g1-" + datetime.datetime.now.strftime("%H%M%S"))
    open(SF, "w").write(cur + txt)
if __name__ == "__main__": write; print(len(ch), "choices written;", os.path.getsize(SF), "bytes")

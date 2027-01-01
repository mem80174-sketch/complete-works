#!/usr/bin/env python3
import json, os, glob, math, sys, datetime
HERE = os.path.dirname(os.path.abspath(__file__)); FS = os.path.dirname(HERE); OLD = FS + "/work-race-2026-11-18"; CK = HERE + "/ck"
L = lambda p: json.load(open(p))
TIERS = ["Gen-1_today", "Gen-1_near", "Gen-1_ceiling", "Gen-2_near", "Gen-2_ceiling"]; CS = ("worst", "mid", "best"); CSN = {"worst": "worst", "mid": "middle", "best": "best"}
rows = []        # (group, item, case, A, B, higher_better, note)
def add(g, item, case, a, b, hb=True, note=""): rows.append(dict(g=g, item=item, case=case, A=a, B=b, hb=hb, note=note))
def t1(lane, tier, case):
    r = L((OLD + f"/ck_{lane}/t1_{tier}.json") if case == "worst" else (CK + f"/t1_{lane}_{tier}_{case}.json"))
    f = r["final"][case] if case == "worst" else r["final"]; b = r["baseline"][case] if case == "worst" else r["baseline"]
    return r, f, b
sealed = {}
for tier in TIERS:
    for c in CS:
        ra, fa, ba = t1("A", tier, c); rb, fb, bb = t1("B", tier, c)
        add("Optical memory / chip line + CPU package (feed TB/s, summed over C/M/P classes)", f"{tier.replace('_', '|')}", c, fa["J"], fb["J"], True, f"the saved {ba['J']:.1f}")
        eff = lambda f: (sum(f[x]["TBs"] for x in "CMP") / sum(f[x]["wall_kW"] for x in "CMP")) if "C" in f else 0
        rows[-1]["effA"], rows[-1]["effB"], rows[-1]["base"] = eff(fa), eff(fb), ba["J"]
        sealed[f"T1|{tier}|{c}"] = rb["best"]
for n in (1024, 2048, 4096):
    for c in CS:
        a = L(CK + f"/t2_A_{n}_{c}.json"); b = L(CK + f"/t2_B_{n}_{c}.json"); add("Optical memory / chip line: lane routing and spares (success x yield / (1+spare))", f"{n} endpoints", c, a["J"], b["J"], True, f"the saved {a['the']:.4f}"); sealed[f"T2|{n}|{c}"] = b["best"]
for c in CS:
    a = L(CK + f"/t3_A_{c}.json"); b = L(CK + f"/t3_B_{c}.json"); add("Materials: thermal-interface compound (1/R, mm2K/W)", "TIM", c, a["J"], b["J"], True, f"the liquid-metal base {a['J_base']:.4f}"); sealed[f"T3|{c}"] = b["best"] + f" ({b.get('maturity')})"
q = L(CK + "/q_all.json")
for c in CS:
    a, b = q[f"t6_A_{c}"], q[f"t6_B_{c}"]; add("Qubits / quantum (classical support only, flag Q): readout", "reads to reach 1e-6 error (1/reads)", c, a["J"], b["J"], True, f"the majority-of-{a['reads']}"); sealed[f"T6|{c}"] = b["best"]
    a, b = q[f"t7_A_{c}"], q[f"t7_B_{c}"]; add("Qubits / quantum + materials: cold-stage line (lines per 1.5 W stage)", "4 K line load", c, a["J"], b["J"], True, f"the fibre base {a['J_base']:.3g}"); sealed[f"T7|{c}"] = b["best"]
Q2 = L(CK + "/q2.json")
for c in CS:
    v = Q2[c]; add("Qubits / quantum (classical support only, flag Q): readout", "Q2 pre-operation shadow check (good ops per time, error priced)", c, v["A"]["J"], v["B"]["J"], True, "the: shadow before each op; B: periodic calibration"); sealed[f"Q2|{c}"] = v["B"]["best"]
PH = L(CK + "/photon.json"); SE = L(CK + "/sense.json")
for c in CS:
    add("Qubits / quantum (classical support only, flag Q): readout", "Card 5 photon source gate: single photons per pulse, halved at g2(0)=0.05", c, PH[c]["A"]["J"], PH[c]["B"]["J"], True, "heralded count-gated source"); sealed[f"PH|{c}"] = PH[c]["B"]["best"]
    add("Qubits / quantum (classical support only, flag Q): readout", "Q6 sensing all appropriate targets (1/cost-weighted residual)", c, SE[c]["A"]["J"], SE[c]["B"]["J"], True, "the sensors vs standard + public quantum sensors"); sealed[f"Q6|{c}"] = {t: v["sensor"] for t, v in SE[c]["B"]["choice"].items}
QM = L(CK + "/qmem.json"); CSD = L(CK + "/coldstage.json"); PPA = L(CK + "/ppa.json")
for c in CS:
    add("Qubits / quantum (classical support only, flag Q): readout", "Card 4 quantum memory (classical analog: pair + filters + central store + shadow check)", c, QM[c]["A"]["J"], QM[c]["B"]["J"], True, "the linked pair/filters/central store vs standard majority + scrub + master reference"); sealed[f"Q4|{c}"] = QM[c]["B"]
    add("Qubits / quantum (classical support only, flag Q): readout", "Q3 coldest stage: qubits per cost (scaled sim + insulation + thin spread)", c, CSD[c]["A"]["J"], CSD[c]["B"]["J"], True, "the three ideas vs wider standard option list"); sealed[f"Q3|{c}"] = CSD[c]["B"]
for k, v in PPA.items:
    it, use, pl, c = k.split("|"); add("Original six PPA-1..6: operating life and overhaul interval by testing ()", f"{it} {use} / {pl}", c, v["A"]["J"], v["B"]["J"], True, "value per levelised cost")
    sealed[f"PPA|{k}"] = v["B"]["best"]
K = L(CK + "/core_all.json"); AR = L(CK + "/arith.json"); BR = L(CK + "/brain_all.json"); G = "CPU core (the software answers applied, )"
LK = L(CK + "/link.json")
for c in CS:
    k = K[CSN[c]]; ar = AR[CSN[c]]
    add(G, "C1b linked HoldGates meet in the middle (good value per time, silent error priced)", c, LK[c]["A"]["J"], LK[c]["B"]["J"], True, "the linked holder vs standard dual-rail synchronizer + checker")
    add(G, "C1 order-to-answer flow: filter units per instruction (lower better)", c, k["c1"]["A"]["units_per_instr"], k["c1"]["B"]["units_per_instr"], False, "tailored order vs one fixed order; both caught 100% of faults")
    add(G, "C2 math unit: adder (speed x power)", c, ar["add"][ar["add_winner"]]["J"], ar["lane_B_standard"]["J_add"], True, f"sweep pick {ar['add_winner']}"); sealed[f"C2add|{c}"] = ar["add_winner"]
    add(G, "C2 math unit: multiplier (speed x power)", c, ar["mul"][ar["mul_winner"]]["J"], ar["lane_B_standard"]["J_mul"], True, f"sweep pick {ar['mul_winner']}")
    add(G, "C3 registers (yield / cycles / area)", c, k["c3"]["A"]["J"], k["c3"]["B"]["J"], True, f"the default {k['c3']['his_default']['J']:.3f}; swept {k['c3']['A']['best']}"); sealed[f"C3|{c}"] = k["c3"]["B"]["best"]
    add(G, "C4 core beat covered by the link timing (max GHz at word loss <= 1e-9)", c, k["c4"]["A"]["max_beat_GHz"] or 0, k["c4"]["B"]["max_beat_GHz"] or 0, True, "latch + assigned delays vs global-clock skew budget")
    add(G, "C5 near-memory room and rule (latency x room)", c, k["c5"]["A"]["J"], k["c5"]["B"]["J"], True, f"design rule, room {k['c5']['A']['room']} (hit {k['c5']['A']['hit']:.2f})"); sealed[f"C5|{c}"] = k["c5"]["B"]
    add(G, "C6 cores and size (speedup)", c, k["c6"]["A"]["speedup"], k["c6"]["B"]["speedup"], True, f"the mix {k['c6']['A']['best']}"); sealed[f"C6|{c}"] = k["c6"]["B"]["best"]
for dom in ("software", "cpu_core", "quantum_ctl"):
    for c in CS:
        b = BR[f"{dom}|{CSN[c]}"]; add("Brain structure (): mains x 3 subs, central store, shadows, reflections, observers", dom, c, b["A"]["J"], b["B"]["J"], True, f"the 3-sub+store form {b['A_3sub_store']['J']:.3f}"); sealed[f"BR|{dom}|{c}"] = b["B"]["best"]
for r in rows:
    a, b = r["A"], r["B"]; x, y = (a, b) if r["hb"] else (-a, -b); m = max(abs(a), abs(b)) or 1
    r["w"] = "tie" if abs(a - b) / m < 0.005 else ("A" if x > y else "B"); r["d"] = (a / b - 1) * 100 if b else float("nan")
tal = {}
for r in rows: tal.setdefault(r["g"], {"A": 0, "B": 0, "tie": 0})[r["w"]] += 1
tot = {"A": sum(v["A"] for v in tal.values), "B": sum(v["B"] for v in tal.values), "tie": sum(v["tie"] for v in tal.values)}
json.dump(dict(rows=rows, tally=tal, total=tot, sealed=sealed), open(CK + "/race_rows.json", "w"), indent=1, default=str)
print(tot); [print(g[:50], v) for g, v in tal.items]

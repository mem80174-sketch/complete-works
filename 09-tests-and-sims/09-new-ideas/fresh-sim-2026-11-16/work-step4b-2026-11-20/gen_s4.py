#!/usr/bin/env python3
"""assembles STEP4-COMBINE-RESULTS-2026-11-19.md from result files"""
import json, os, sys, statistics, collections, glob, time
W = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, W)
from gen_s4_a import *
import gen_s4_b as B
import gen_s4_c as Cc
import gen_s4_d as D
def pend(x): return x if x is not None else "(pending)"
PL = J("combine/ck/plateau.json"); FS = os.path.dirname(W)
def sec_combine:
    L = []
    if not PL: return ["(combine rounds pending)"]
    L += ["Objective in these rounds: the same score as the loop 2 flagship search (speed = J, energy = J per watt, equal, security-first), but multiplied by **availability** and charged the isolation overhead for the best separate-resource option (R0..R7) chosen inside every design (the security concept is an inner option, so it can change which design wins). Every round re-searches all 72 task rows x 3 cases = 216 cells with Lane A multi-start, exhaustive tower x path x qubit-link x memory x multiple x base x paste sweeps, all-pairs polish, seeded from the previous round's best. 'Change' compares the best score of each cell with the previous round (a search that never loses should never go down).", ""]
    L += tab(["step", "cells", "mean change", "geometric mean", "largest rise", "largest fall", "cells rising > 0.5%", "cells falling"], [[s["step"], s["n"], f"{s['mean_pct']:+.3f}%", f"{s['geomean_pct']:+.3f}%", f"{s['max_pct']:+.2f}%", f"{s['min_pct']:+.4f}%", s["cells_up_over_0p5"], s["cells_down"]] for s in PL["steps"]])
    L += ["", f"**Plateau:** {'REACHED' if PL.get('plateau') else 'NOT reached'} (rule: improvement under 0.5% for two consecutive rounds; rounds run: {', '.join('r%d' % r for r in PL['rounds'])}). The first step compares against the loop 2 flagship re-scored under the new availability objective, so it shows the gain from letting the search use the security options; it does not count toward the plateau.", ""]
    H = PL["heads"]; last = PL["last_round"]
    L += [f"**Final round (r{last}) results per workload, tier and objective.** 'x nominal' = tokens per second versus the plain baseline chip, ignoring failures. 'x real' = same, multiplied by availability and compared with the plain baseline that has no separate resources (what you actually get over a mission). Option = chosen isolation option; availability shown for plain (R0) and chosen.", ""]
    rows = []
    for k, v in H.items:
        wl, tier, o = k.split("|")
        rows.append([wl, tier, o] + [f"{v[c]['x_nominal']:.2f} / {v[c]['x_effective']:.2f} ({v[c]['sec']}, {pc(v[c]['avail_r0'])}->{pc(v[c]['avail'])})" for c in CS])
    L += tab(["workload", "memory tier", "objective", "worst: x nominal / x real", "middle", "best"], rows)
    L += ["", "How often each isolation option won across the 216 cells: " + ", ".join(f"{k}: {v}" for k, v in sorted(PL["sec_option_counts"].items)) + "."]
    return L
def sec_checks:
    L = []
    for fn in sorted(glob.glob(W + "/combine/ck/checks_s4_r*.json")):
        r = json.load(open(fn))["res"]; rn = fn.rsplit("_r", 1)[1].split(".")[0]
        L += [f"**Stringent checks after round {rn}: {sum(1 for x in r if x[2])}/{len(r)} pass.**", ""] + tab(["id", "check", "result", "detail"], [[x[0], x[1][:170], "PASS" if x[2] else "FAIL", str(x[3])[:80]] for x in r]) + [""]
    return L or ["(checks pending)"]
def sec_guard:
    g = J("ck/guard_summary.json"); 
    if not g: return ["(stage-test rerun pending)"]
    L = [f"The 776 step-2 stage tests were rerun in an isolated copy of the step-2 working tree (the original is untouched): {g['tests']} tests, {g['attacks']} attacks of which {g['attacks_stopped']} stopped, {g['legit']} legitimate cases of which {g['legit_ok']} passed. The set of tests that did not pass is {'IDENTICAL' if g['same_failures_as_step2'] else 'DIFFERENT'} to step 2's {g['step2_failures']} ({g['failures']} now). Each of those failures is an attack or bad input on an ORIGINAL Syldrun part that step 2 closed with a counter living in the working copy (counter tests -, , , -, -, all in this rerun): counter tests passing now {g['counter_ok']}/{g['counter_n']}.", ""]
    L += tab(["failure in step 2", "counter test ids", "counter result now"], g["rows"])
    L += ["", g.get("note", "")]
    return L
def headline:
    L = []
    if PL and "heads" in PL:
        H = PL["heads"]; k = "decode-70B-b256-8k|m up to 8 (free)|speed"; v = H.get(k)
        if v: L.append(f"- **Flagship (decode a 70B model, free memory tier):** {v['worst']['x_nominal']:.2f}x / {v['mid']['x_nominal']:.2f}x / {v['best']['x_nominal']:.2f}x the plain baseline speed (worst / middle / best); counting failures and the separate-resource option, {v['worst']['x_effective']:.2f}x / {v['mid']['x_effective']:.2f}x / {v['best']['x_effective']:.2f}x. Availability goes from {pc(v['mid']['avail_r0'])} (all shared) to {pc(v['mid']['avail'])} (middle case).")
        st = [s for s in PL["steps"] if not s["step"].startswith("r8")]
        L.append(f"- **Plateau:** {'reached' if PL.get('plateau') else 'NOT reached'}; last two rounds changed the 216 best scores by " + " and ".join(f"{s['mean_pct']:+.3f}%" for s in st[-2:]) + " on average (rule: under 0.5% twice).")
    p = J("ck/post_results.json")
    if p: 
        gs = p["item_gain_summary"]; gf = p["fam_gain_summary"]
        L.append("- **AI/security ideas applied to everything else** (availability-adjusted usefulness gain, averaged over the " + str(len({k.rsplit('|',1)[0] for k in gs})) + " item domains and the 6 PPA families): " + "; ".join(f"{c} {statistics.mean([v for k, v in list(gs.items) + list(gf.items) if k.endswith('|'+c)]):+.1f}%" for c in CS) + " (A: failure rates are assumptions; the worst case gains most).")
    d = J("ck/flow_results.json")
    if d:
        e5 = d["E5_net_balance"]
        L.append("- **Run-on-its-own / energy recovery (-), 16 designs:** cut in outside energy " + " / ".join(f"{pc(min(r[c]['cut_in_outside_energy'] for r in e5.values),0)}-{pc(max(r[c]['cut_in_outside_energy'] for r in e5.values),0)}" for c in CS) + " (worst / middle / best, range over designs); share of that cut coming from recovery at slow-down points " + " / ".join(f"{pc(statistics.mean([r[c]['share_of_cut_from_recovery'] for r in e5.values if r[c]['share_of_cut_from_recovery'] is not None]),0)}" for c in CS) + " on average; self-run fraction " + " / ".join(f"{pc(statistics.mean([r[c]['self_run_fraction'] for r in e5.values]),0)}" for c in CS) + " on average. Speed-ups cost energy and only slow-downs free it; no free energy anywhere (balance closes to 0.0).")
    b = J("ck/bas_results.json")
    if b:
        ro = b["routes"]; tw = b["tower"]
        L.append("- **BAs film ( routes, the):** in the single-layer stack even a perfect thin BAs film lowers the path temperature by only " + " / ".join(f"{ro[c]['results']['reference: perfect-quality film 0.5 um (no route losses)']['gain_vs_his_aln_pct']:.2f}%" for c in CS) + " versus the AlN film; it matters only in stacks that pay for it many times (32 bond layers: " + " / ".join(f"{[x for x in tw[c]['rows'] if x['N']==32 and x['t_um']==0.5][0]['gain_pct']:.0f}%" for c in CS) + "). The sixth route (, magnets plus a temporary magnetic coating) works as a carrier for placement, not as a thinning method: a coated flake crosses a 300 nm pore in 0.4-21 ms with 26-79 nm position error, but BAs itself is nonmagnetic and any iron residue can cut the film's conductivity by 20% to 99% (A). Of the five making routes: diamond-edge slicing, laser thinning and large-tile joining are plausible, obsidian cannot cut BAs (softer), stencil layers give a porous low-conductivity film, and tool-shrinking is limited by measurement. Arsenic handling is the practical limit.")
    en = J("ck/enable_results.json"); hl = J("ck/heatlight_results.json"); chn = J("ck/channels_results.json")
    if en and hl and chn:
        a = en["A"]; C_ = hl["C"]; ai = chn["all_inventions"]; fl = J("ck/flow_results.json")["E5_net_balance"]
        L.append("- **The prism / materials as enablers ():** a prism-split laser makes BAs thinning " + " / ".join(f"x{a['prism_laser'][c]['speedup']:.1f}" for c in CS) + " faster; optical data links save " + " / ".join(pc(en["B"]["optical_data_energy"][c]["saving_of_data_movement_energy"], 0) for c in CS) + " of data-movement energy; light as a POWER carrier costs several times the energy of a wire, so it is for isolation only; vacuum alone removes under 1 W/cm2 of process heat.")
        L.append("- **Heat leaving as light / converted to power ():** at chip temperatures (330-400 K) the best device recovers only " + " / ".join(f"{pc(max(C_['CPU'][c]['eff'],0),1)}" for c in CS) + " of the heat (CPU, worst / middle / best; Carnot is " + pc(C_["CPU"]["mid"]["carnot"], 0) + "), and guided thermal light carries about 0.002-0.02 W/cm2 at 350 K (a chip makes 100); both only matter for hot sources (500 K and up). No perpetual-motion claim: checks assert efficiency is below Carnot everywhere.")
        sav = chn["best_saving"]; L.append("- **Coated channels inside the tree / vein / root / helix shapes ():** shape lowers the hot-spot rise by 40-55% (cluster-root or helix, coated); the coating adds " + " / ".join(pc(sav[c][0], 0) for c in CS) + " less pump power and lower fouling; a mirror coating lifts light transmission through these shapes to 3-35% / 50-82% / 84-95%.")
        L.append("- **Everything stacked, cut in outside energy (flow -> + enablers -> + heat conversion -> + channels), averaged over the 16 inventions:** " + "; ".join(f"{c}: {pc(statistics.mean(fl[d][c]['cut_in_outside_energy'] for d in fl),0)} -> {pc(statistics.mean(ai[d][c]['cut_with_channels'] for d in ai),0)}" for c in CS) + " (A; post-processing, not yet combine-search knobs).")
    pu = J("ck/pulse_results.json")
    if pu:
        hc = pu["heat_cooling"]["per_invention"]; fl_ = pu["pulsing"]["flow"]
        L.append("- **Pulsing, heat-driven cooling, conduit media ():** hard on/off pumping costs 1/duty times the pump power (do not), pulsatile flow saves " + " / ".join(pc(fl_[c]["pump_saving"], 0) for c in CS) + " of pump power only if it thins the boundary layer enough; data links, burst-mode converters, latching magnets and pulsed lasers save real energy; heat-driven cooling returns " + " / ".join(pc(statistics.mean(hc[d][c]["saving_of_outside_energy"] for d in hc), 1) for c in CS) + " of outside energy on average (16 inventions; zero below about 328 K drive temperature); water stays near-best as a conduit at fixed channel shape (A).")
    so = J("ck/stack_opt.json"); inc = J("ck/inclusion.json")
    if so:
        sm = so["_summary"]; L.append("- **Full stacked set, improved (all add-ons as per-invention switches with costs and overlaps):** mean cut in outside energy " + " / ".join(f"{pc(sm['mean_cut_best'][c],0)}" for c in CS) + " (worst / middle / best) at the best subset, versus " + " / ".join(f"{pc(sm['mean_cut_all_on'][c],0)}" for c in CS) + " with everything switched on (A).")
    if inc:
        L.append(f"- **Final inclusion pass ():** all {inc['messages']} of the messages and all {inc['inventions']} inventions-master rows checked against step 4 with earliest dates (INCLUSION-MATRIX-2026-11-20); {len(inc['added'])} inventions-master rows found missing and added (sound, magnets numbers, magnetic shielding, field storage, superfluids, ionisation, dry ice); {len(inc['partly'])} partly included and carried forward; {len(inc['still_missing'])} still missing.")
    o = J("ck/osiso_results.json")
    if o:
        lk = {p: sum(1 for a in v["attacks"] if a["res"] == "LEAK") for p, v in o["profiles"].items}; names = list(lk)
        L.append(f"- **Real OS-level isolation (namespaces + seccomp, on this box):** benign attack probes leaking: {lk[names[0]]}/21 with nothing, {lk[names[-1]]}/21 with the full profile; Syldrun's real Lane A job gives the identical result inside every profile; sandbox start-up costs only a few milliseconds. No cgroups possible without privileges (stand-in: limits).")
    L.append("- **All the other items:** see sections 5-9 (lock-phase prototypes, falsify, four interceptors, SiC, reverse-direction micro-experiments).")
    return L
def build:
    nm = J("ck/nomiss4.json"); L = []
    L += ["# STEP 4 RESULTS: two-way combine of the AI/security side and everything else, looped until plateau", "", f"Dated {time.strftime('%b %d, %Y %I:%M %p')} PT (America/Los_Angeles). Local only; nothing filed, paid, sent or published. Numbers marked (A) rest on assumptions. Every sim has worst / middle / best.", "", "## 0. The main numbers (plain)", ""] + headline
    L += ["", "**Public-concept note:** AC and DC current, pendulums and resonance, and regenerative recovery (taking back energy when something slows) are all well-known public concepts. They are not anyone's to claim by themselves. What can be the is how combines and applies them across the inventions (staged boosts and slow-downs, the diversion of the freed energy, running things non-stop or on their own). This report keeps that line: the physics is public, the combinations are the.", "", "## 1. What was done", "",
          "1. Start audit of every registered sim (COVERAGE-AUDIT-STEP4-START).", "2. Two-way combine: (a) AI/security side onto CPU, GPU, HBM, optical memory, racks, cooling, materials, qubits and the six original PPA families; (b) reverse micro-experiments from the other side back onto Syldrun and the AI/security side. Options kept open.", "3. The open step-2 items carried in: real OS isolation, falsify, the four interceptor kinds separately, lock-phase designs, a real SiC test, and counters for the step-2 failures.", "4. Loop combine plus stringent checks until plateau.", "5. - (AC/DC, pendulums, staged boosts and slow-downs, run-on-its-own, net balance, low-input boosts),  (film wraps) and // (BAs film routes, the inventions as enablers, magnetic carrier).", "6. Full no-misses audit of all the words, including instructions.", ""]
    L += ["## 2. Forward combine: the security concept as an inner option in every design, looped to plateau", "", "First the model: availability of each invention under the eight-resource concept (///: safety and every resource on its own power, with backups).", ""] + sec_forward
    L += ["", "### 2a. The flagship combine rounds", ""] + sec_combine + ["", "### 2b. Stringent checks", ""] + sec_checks
    L += ["", "## 3. The AI/security ideas applied to every item and family", ""] + B.sec_post
    L += ["", "## 4. AC/DC, pendulums, staged speed-boost / slow-down, run-on-its-own (-)", ""] + sec_flow + ["", "### Zero- or low-added-input boosts ()", ""] + sec_boost + ["", "### Physics, numerics and limits", ""] + sec_physics
    L += ["", "### 4a. The prism / optical work and the materials as enablers across all concepts ()", ""] + Cc.sec_enable
    L += ["", "### 4b. Heat leaving as light, and heat converted to usable energy ()", ""] + Cc.sec_heatlight
    L += ["", "### 4c. Coated channels inside the tree, vein, root and helix designs ()", ""] + Cc.sec_channels
    L += ["", "### 4d. Everything stacked: cut in outside energy per invention", ""] + Cc.sec_ladder
    L += ["", "### 4e. Ideas of the the inclusion pass found missing: first-pass sims ()", ""] + Cc.sec_incl_sims
    L += ["", "### 4f. The improvement loop on the full stacked set ( / )", ""] + Cc.sec_stack
    L += ["", "### 4g. Pulsing instead of constant flow: power, heating, cooling, magnets, lasers, fluids, data ()", ""] + Cc.sec_pulse
    L += ["", "### 4h. Excess heat used to power cooling ()", ""] + Cc.sec_heatcool
    L += ["", "### 4i. Conduit materials: fluids, gases and the rest, plus the new things ()", ""] + Cc.sec_conduit
    L += ["", "## 5. Reverse direction: the other inventions' ideas applied to Syldrun and the AI/security side", ""] + sec_reverse
    L += ["", "## 6. Open step-2 items carried into step 4", ""] + sec_carry
    L += ["", "### 6a. The step-2 failures: counters", ""] + sec_guard
    L += ["", "## 7. The film wraps ( / )", ""] + B.sec_film
    L += ["", "## 8. Boron arsenide (BAs) film: the making routes (, magnetic carrier ) and the inventions as enablers ()", ""] + B.sec_bas + ["", "### 8a. BAs film making with pulsing, heat-driven cooling and conduit media ()", ""] + Cc.sec_bas_pulse + ["", "### 8b. BAs growth: arsenic recapture, dilution / solution growth, dosed injection, liquid trap, intermittent feed (, , )", ""] + Cc.sec_growth + ["", "### 8c. Filling rough spots, gaps, voids and grain boundaries with the next-best conductors; larger vs smaller grains (, )", ""] + Cc.sec_fill + ["", "### 8d. Vessels, spin and reverse spin, multi-chambers, generic PUBLIC designs, webs, canals and locks (-)", ""] + Cc.sec_vessel + ["", "### 8e. Near-net-shape growth in a ported mold and large seed crystals (, )", ""] + Cc.sec_mold + ["", "### 8f. Rocket-engine, nozzle and heat-shield application track, PUBLIC inputs (, ) and the six engine goals", ""] + Cc.sec_rocket + [""] + Cc.sec_rocket2 + ["", "### 8g. The throat ideas: tree / root / vein channels with BAs, rifled swirl wall, self-sealing sheets, magnets, the BAs methods, suction; and every engine / throat combination (, , )", ""] + D.sec_throat + [""] + D.sec_allcombos + ["", "### 8h. VEHICLE-SHAPE track: new vehicle shapes, umbrella, fins, vents, eggs (-)", ""] + D.sec_vehicle + ["", "### 8i. SPIN module: ascent, landing burn and reentry (, )", ""] + D.sec_spin + ["", "### 8i2. SHED-JACKET and SNAKE-DESIGN modules ()", ""] + D.sec_shed + ["", "### 8i3. COUNTER-AGENT module: gas / liquid / solid / supers, continuous vs pulsed vs controlled bursts (, )", ""] + D.sec_counter + ["", "### 8j. Combine-space cycle-in and the SKIPPED-AND-LOW-RANKED appendix (, )", ""] + D.sec_cycle + [""] + D.sec_appendix
    L += ["", "## 9. No-misses audit (all the words since day one, including instructions)", "", "### 9a. Where each step-4 test draws on the earlier words (earliest dates)", ""] + Cc.sec_prov + ["", "### 9a2. The final inclusion pass ( / )", ""] + Cc.sec_inclusion + ["", "### 9b. The audit", ""] + B.sec_audit + ["", "### Process rules and instructions", ""] + B.sec_proc
    L += ["", "## 10. Honest gaps and assumptions", ""] + (J("ck/gaps.json") or {"lines": ["(pending)"]})["lines"]
    L += ["", "## 11. Verification", ""] + Cc.sec_final_checks + [""] + (J("ck/verify.json") or {"lines": ["(pending)"]})["lines"]
    return L
if __name__ == "__main__":
    out = W + "/STEP4-COMBINE-RESULTS-2026-11-19.md"; open(out, "w").write("\n".join(build) + "\n"); os.chmod(out, 0o600); print("wrote", out, len(open(out).read))

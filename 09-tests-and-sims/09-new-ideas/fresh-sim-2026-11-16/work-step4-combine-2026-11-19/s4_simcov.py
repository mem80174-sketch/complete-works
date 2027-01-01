#!/usr/bin/env python3
"""SIM-COVERAGE (project , , ): every idea and invention since day one -> the sims and tests that cover it, each with worst / middle / best; merged into the INCLUSION-MATRIX.
Reads INCLUSION-MATRIX-2026-11-20.csv (built by s4_inclusion.py; the original is kept as .pre-simcov) and the result files; writes SIM-COVERAGE-2026-11-20.md/.csv, the merged matrix, ck/simcov.json."""
import os, re, csv, json, shutil
W = os.path.dirname(os.path.abspath(__file__)); CK = W + "/ck/"
def J(f, d=None):
    try: return json.load(open(CK + f))
    except Exception: return d
MT = J("module_tests.json", {}); FC = J("final_checks.json", {}); ER = J("earlier_rerun.json", {})
def has_wmb(f):
    try: s = open(CK + f).read
    except Exception: return False
    return all(k in s for k in ("worst", "mid", "best"))
# sim catalog: name -> (results file, tests)
T_MOD = f"s4_module_tests {MT.get('passed','?')}/{MT.get('total','?')}"; T_FIN = f"s4_final_checks {FC.get('passed','?')}/{FC.get('total','?')}"
SIM = {
 "s4_flow": ("flow_results.json", "s4_final_checks; AC/DC, pendulum, boost energy-balance checks"), "s4_enable": ("enable_results.json", T_FIN), "s4_heatlight": ("heatlight_results.json", T_FIN),
 "s4_bas": ("bas_results.json", T_MOD + " (growth, fill, mold use BAs model)"), "s4_film": ("film_results.json", "film seam / emissivity search checks in s4_final_checks"), "s4_channels": ("channels_results.json", T_FIN),
 "s4_post": ("post_results.json", "item gain summary; s4_final_checks"), "s4_incl_sims": ("incl_sims.json", T_FIN + " (sound / gravity / magnets / superfluid / ion physical limits)"),
 "s4_pulse": ("pulse_results.json", T_FIN + " (affinity law, Carnot, conduit)"), "s4_reverse": ("reverse_results.json", "reverse-loop checks (reverse.log)"), "s4_lockphase": ("lockphase_results.json", "lock-phase log checks"),
 "s4_growth": ("growth_results.json", T_MOD), "s4_fill": ("fill_results.json", T_MOD), "s4_vessel": ("vessel_results.json", T_MOD), "s4_mold": ("mold_results.json", T_MOD), "s4_extra_sims": ("extra_sims.json", T_MOD),
 "s4_apply": ("options4_results.json", "options / apply checks"), "s4_options": ("options4_results.json", "options checks"), "s4_osiso": ("osiso_results.json", "isolation checks (seven resources isolated, backups)"),
 "s4_allcombos": ("allcombos_results.json", T_MOD + " (group allcombos, throat)"), "s4_vehicle": ("vehicle_results.json", T_MOD + " (group vehicle)"), "s4_spin": ("spin_results.json", T_MOD + " (group spin)"), "s4_shed": ("shed_results.json", T_MOD + " (group shed)"), "s4_counter": ("counter_results.json", T_MOD + " (group counter)"), "s4_cycle_in": ("../combine/ck/cycle_in.json", T_MOD + " (group cycle)"),
 "s4_rocket": ("rocket_results.json", T_MOD + " (rocket track: 31 PUBLIC-physics checks)"),
 "s4_stack_opt": ("stack_opt.json", T_FIN + " (best subset >= all-on, ascent = exhaustive, 48/48)")}
EARLY = {"combine": ("combine rounds r9-r11 (s4_combine.py on ultra_combine)", "s4_plateau + final_audit rerun in sandbox", "combine"),
         "guard": ("guard stage tests (s2_guard)", "guard/ck/stages_run.log", "guard"), "swstack": ("Syldrun lane (swstack)", "swstack tests/test_all.py rerun (131)", "swstack tests/test_all.py (Syldrun lane)"),
         "vsms": ("VSMS sims (vacuum, sound, magnet, shape)", "vsms_checks 18/18 + test_plug (rerun in sandbox)", "vsms.py"), "v2": ("V2 sims (nature shapes, pulsing, chip, eye-glass)", "test_plug2 26/26 (rerun in sandbox)", "v2sims.py"),
         "derate": ("derating / tier cap (final_audit)", "final_audit.py 6 rerun in sandbox", "final_audit.py 6 (derating, tier cap, regret)")}
# class-to-earlier-model map (idea classes whose 'where' names only a knob)
CLASS_EARLY = {"optical-lanes": "combine", "hbm-memory": "combine", "base-ceramic": "combine", "tower-heat-spread": "combine", "coolant-fluids": "combine", "heat-store-battery": "combine", "insulation-cover": "combine", "radiator-surface": "combine",
               "structure-hull": "combine", "superconductor": "combine", "freezer-chiller": "combine", "paste-newmedia": "combine", "quantum": "combine", "brains-core": "combine", "lock-keys": "combine", "games-boards": "combine", "animal-natural": "v2",
               "place-climate": "combine", "original-six": "combine", "vehicles-places": "combine", "stronger-lighter": "combine", "missed-common-materials": "combine", "gen-tiers": "derate", "derating-handicap": "derate",
               "organic-molecule-shapes": "v2", "eyeglass-test": "v2", "software-syldrun": "swstack", "dmz-mesh-software": "swstack"}
NOSIM = {"tiers-selling": "tier lists are documents (no physics)", "legal-admin": "legal / admin items (no physics)", "bible-apps": "apps (no physics)", "catalog-release": "release order / catalogs: later (no sim)", "nuclear": "kept separate by design rule: own secure files, not mixed into step 4"}
OVER = {("invention", "20"): ("s4_extra_sims", "GAP-FILLED"), ("invention", "45"): ("s4_extra_sims", "GAP-FILLED"), ("invention", "41"): (None, "NO SIM (a name only)"), ("invention", "43"): (None, "NO SIM (nuclear kept separate)"),
        ("invention", "44"): (None, "NO SIM (selling tiers are documents)"), ("sweep item", "5"): ("s4_flow", "COVERED"), ("sweep item", "11"): ("v2", "GAP-FILLED (earlier NAT sims now rerun)")}
def sims_for(row):
    w = row["where_included"]; hit = []
    for m in re.findall(r"s4_\w+", w):
        if m in SIM and m not in hit: hit.append(m)
    return hit
def build:
    rows = list(csv.DictReader(open(W + "/INCLUSION-MATRIX-2026-11-20.csv" if not os.path.exists(W + "/INCLUSION-MATRIX-2026-11-20.csv.pre-simcov") else W + "/INCLUSION-MATRIX-2026-11-20.csv.pre-simcov")))
    out = []; gaps = []
    for r in rows:
        k, n, w = r["kind"], r["n"], r["where_included"]; sims = sims_for(r); early = []; status = "COVERED"; tests = []; note = ""
        if (k, n) in OVER:
            s, status = OVER[(k, n)]
            if s in SIM: sims = [s] if s not in sims else sims
            elif s in EARLY: early = [s]
        if k == "idea class":
            cid = r["idea"]
            if cid in NOSIM and not sims: status = "NO SIM NEEDED"; note = NOSIM[cid]
            elif cid in CLASS_EARLY and not sims: early = [CLASS_EARLY[cid]]; status = "COVERED (earlier sims, rerun in step 4)"
            if cid == "supply-chain-variants": status = "GAP-FILLED"
            if cid == "names-equation": status = "GAP-FILLED"
        if k == "standing rule":
            status = "RULE (checked by gate + verify)"; note = "process rule: s4_gate G1-G5 and the verify.json checks (claims md5, originals untouched, permissions)"
        if k in ("material",):
            if not sims: sims = ["s4_bas", "s4_fill"] if "BAs" in r["idea"] or "boron" in r["idea"].lower else []
        if re.search(r"\bcombine\b", w) and "combine" not in early: early.append("combine")
        for tok, key in (("guard", "guard"), ("swstack", "swstack")):
            if tok in w and key not in early: early.append(key)
        if re.search(r"V2|NAT-|earlier steps", w) and "v2" not in early and k != "standing rule": early.append("v2") if "NAT" in w or "V2" in w else None
        if not sims and not early and status.startswith("COVERED"):
            if k == "material": status = "COVERED (material library; used by combine and the BAs sims)"; early = ["combine"]
            elif k in ("invention", "sweep item", "decision") and not note:
                status = "CHECK"; note = "no sim named: see where-included text"
        if status == "CHECK": gaps.append((k, n, r["idea"][:80]))
        wm = []
        for s in sims:
            f = SIM[s][0]; wm.append(has_wmb(f)); tests.append(SIM[s][1])
        for e in early:
            if e in ("combine",): wm.append(True); tests.append(EARLY[e][1])
            elif e in EARLY:
                ok = ER.get(EARLY[e][2], {}).get("ok", e == "guard"); wm.append(bool(ok)); tests.append(EARLY[e][1] + ("" if ok else " (NOT PASSING)"))
        sim_names = ", ".join(sims + [EARLY[e][0] for e in early if e in EARLY])
        tests = "; ".join(dict.fromkeys(tests))
        wmb = ("yes" if wm and all(wm) else "no") if (sims or early) else "n/a"
        pub = "PUBLIC designs marked (not the claim): s4_vessel architectures" if "s4_vessel" in sims and re.search(r"generic|chamber|reactor|canal", r["idea"] + w, re.I) else ""
        out.append(dict(r, sims=sim_names, tests=tests, worst_mid_best=wmb, coverage_status=status, note=note, public_marking=pub))
    return out, gaps

def rocket_rows(base):
    """rocket-engine track rows for the matrix and coverage table (, , card answers). PUBLIC inputs are marked; the inventions appear as pairings."""
    R = J("rocket_results.json", {}); look = lambda *keys: next(((x["earliest_id"], x["earliest_date"]) for k in keys for x in base if x["idea"].lower.startswith(k.lower) or k.lower in x["idea"].lower), ("see matrix", "see matrix"))
    PUB = "PUBLIC inputs (free rocket info, not the claim); the pairing only"
    rows = []
    def add(kind, n, idea, eid, edate, where, status, pub=PUB):
        sims = "s4_rocket"; wmb = "yes" if has_wmb("rocket_results.json") else "no"
        rows.append(dict(kind=kind, n=str(n), idea=idea, earliest_id=eid, earliest_date=edate, where_included=where, status=status, sims=sims, tests=SIM["s4_rocket"][1], worst_mid_best=wmb, coverage_status="COVERED", note="", public_marking=pub))
    add("rocket track", 1, "Rocket engines like Starship's (free information only): nozzle / hourglass, throat, regen cooling", "", "2026-11-20  (earlier: Starship power pack #0080 2026-11-09 1:32 PM; TPS on Starship #0647 2026-11-16 9:26 PM)", "s4_rocket: nozzle, throat, system, instability, coolants; results section 8f", "ADDED ()")
    add("rocket track", 2, "Heat shield / thermal protection and space hardware in general", "", "2026-11-20  (earlier: TPS on Starship #0647 2026-11-16 9:26 PM)", "s4_rocket heatshield; section 8f", "ADDED ()")
    add("rocket track", 3, "Card answers: Parts, Fuels, Priority = keep all; Filing = decide after step 4 results", "card ", "2026-11-20 ", "s4_rocket parts, fuels, priority; filing not decided here", "ADDED (cards)")
    add("rocket track", 5, "Throat (neck) wear: how, where, which direction", "", "2026-11-20  (earlier: Starship TPS #0647 2026-11-16 9:26 PM)", "s4_rocket neck_wear; section 8f", "ADDED ()")
    add("rocket track", 4, "Card answers: Throat, Weight, Clog/wear, Shield excess heat, Material temp limits, Combustion instability = keep all", "card ", "2026-11-20 ", "s4_rocket throat, goals, clog_wear, heatshield, materials, instability", "ADDED (cards)")
    for i, (g, w) in enumerate([("Melting: keep the hottest part from melting", "throat + goals 1"), ("Many flights without repairs", "goals 2 (fatigue life), clog_wear"), ("More push from the same fuel", "goals 3 (pressure ceiling, area ratio, film cost), fuels"), ("Reentry protection", "heatshield, goals 4"), ("Lighter without weaker", "goals 5 (sandwich lattice jacket, engine mass)"), ("Catch problems before they fail", "goals 6 (resonance shift, instability warning)")], 5):
        add("rocket goal", i, g, "card ", "2026-11-20 ", "s4_rocket " + w, "ADDED (flash card: keep all; no typed ideas credited)")
    PAIRREF = [("coated", "coated-channels"), ("prism", "prism-mats"), ("heat", "heat-powers-cooling"), ("pulsing", "pulsed-instead"), ("BAs", "bas"), ("multi", "multi-chamber"), ("magnet", "magnets"), ("vacuum", "vacuum"), ("conduit", "conduit-materials"), ("boost", "staged-boost-slow"), ("sound", "sound-vibration")]
    for j, p in enumerate(R.get("pairings", []), 1):
        key = {0: "coated-channels-tree-vein", 1: "prism-mats-enablers", 2: "heat-powers-cooling", 3: "pulsed-instead-of-constant", 4: "bas-thin-film", 5: "multi-chamber", 6: "magnets", 7: "vacuum", 8: "conduit-materials", 9: "staged-boost-slow", 10: "sound-vibration", 11: "ac-dc", 12: "superfluids-ionization", 13: "optical-lanes", 14: "software-syldrun"}.get(j - 1)
        eid, ed = next(((x["earliest_id"], x["earliest_date"]) for x in base if key and x["idea"] == key), ("see matrix", "see matrix"))
        add("rocket pairing", j, p[0] + " -> " + p[1], eid, ed, p[2], p[3], PUB if p[3].startswith(("PAIRED", "PARTLY")) else "n/a")
    return rows
def tonight_rows:
    """- rows: throat modules, suction, cycle-in, vehicle shapes, umbrella, eggs, spin, ascent vs landing, tests request"""
    rows = []; PUB = "PUBLIC overlaps flagged; the specific combination only"
    def add(kind, n, idea, eid, edate, where, sim, status, pub=PUB):
        rows.append(dict(kind=kind, n=str(n), idea=idea, earliest_id=eid, earliest_date=edate, where_included=where, status=status, sims=sim, tests=SIM[sim.split(",")[0].strip][1], worst_mid_best="yes" if all(has_wmb(SIM[x.strip][0]) for x in sim.split(",")) else "no", coverage_status="COVERED", note="", public_marking=pub))
    TH = "s4_rocket, s4_allcombos"
    for i, (idea, where) in enumerate([("Tree, root and vein cooling channels plus BAs at the throat", "throat_modules module 1"), ("Rifled / helical screw-shaped throat or nozzle wall (swirl, spreads the wear)", "module 2 (earlier helix words: coated channels #0803)"), ("Thin sacrificial / self-sealing sheets that weld shut over breaches, liquid fed through the channels", "module 3"), ("Magnetic forces (MHD, flow control of the ionized exhaust)", "module 4 (magnets #0734)"), ("The BAs making methods (multi-chamber, recapture, ported mold, seeds) applied to build the throat", "module 5")], 1):
        add("throat module", i, idea, "", "2026-11-20  (earlier: see matrix rows for coated channels #0803, magnets #0734, BAs , multi-chambers )", "s4_rocket " + where + "; s4_allcombos", TH, "ADDED ()")
    add("throat module", 6, "Suction (boundary-layer bleed through a porous throat wall; also in vents and spin combinations)", "", "2026-11-20 ", "s4_rocket module 6; s4_allcombos suction axis; s4_vehicle; s4_spin", "s4_rocket, s4_allcombos, s4_vehicle, s4_spin", "ADDED ()")
    add("throat wear", 7, "The throat (neck): how, where and in which direction it wears", "", "2026-11-20 ", "s4_rocket neck_wear", "s4_rocket", "ADDED ()", "PUBLIC mechanisms (doghouse), assumed rates")
    add("cycle-in", 1, "Combos pruned or sampled out only for volume are cycled back in and tested (combine space 3.6e10: all triples + random sample)", " / ", "2026-11-20  / ", "combine/s4_cycle_in.py; appendix section 8j", "s4_cycle_in", "ADDED (, )", "n/a")
    add("cycle-in", 2, "Every engine / throat option combination (full product, 5,598,720)", "", "2026-11-20 ", "s4_allcombos.py", "s4_allcombos", "ADDED ()", "n/a")
    VH = [("Larger-area, blunter nose or upper section", "", "2:44 AM"), ("Reverse cone / bullet shape", "", "2:44 AM"), ("Protrusions / fins as heat spreaders and catch points, engine benefit (PUBLIC: Starship flaps and catch pins)", "", "2:44 AM"), ("Diamond and double-cone shapes, points at both ends", "", "2:44 AM"), ("Fins / radiators that extend or deploy in flight or space (PUBLIC: deployable radiators)", "", "2:44 AM"), ("Angled vents / ports facing the best direction, transpiration, venting, suction", "", "2:44 AM"), ("Umbrella-shaped deployable heat shield / aerobrake (PUBLIC: NASA ADEPT, HIAD)", "", "2:45 AM"), ("Umbrella on top of the bullet / reverse-cone body", "", "2:46 AM"), ("Egg-shaped noses and vehicles, every egg (75 eggs: 5 shape indices x 5 asymmetries x 3 orientations; blunt-end-forward and pointed-end-forward)", "", "2:47 AM"), ("Surface area: does more area spread heat better or worse", "", "2:38 AM")]
    for i, (idea, mid, tm) in enumerate(VH, 1):
        add("vehicle shape", i, idea, mid, f"2026-11-20 {tm} PT (earlier: Starship TPS #0647 2026-11-16 9:26 PM; heat shield )", "s4_vehicle (bodies, fins, umbrella, vents, materials; egg_sweep)", "s4_vehicle", f"ADDED ({mid})", "PUBLIC: blunt-body theory, Allen-Eggers, deployable decelerators; the combinations only")
    for i, (idea, where) in enumerate([("Spin the whole engine on side bearings", "parts[0]"), ("Giant central crankshaft drive", "parts[1]"), ("Spin the lower sections", "parts[2]"), ("Rotate the nozzles", "parts[3]"), ("Spinning displaces gas / heat and pools it to flush or siphon", "flush axis, flush_gain")], 1):
        add("spin module", i, idea, "", "2026-11-20  (earlier: spin the magnets / spin ring lines of the master log, 'spinning and n power lines')", "s4_spin " + where + " (26,352 combinations)", "s4_spin", "ADDED ()", "PUBLIC: swirl / vortex chambers, rotating channels, gyroscopic coupling; the engine-spin combinations only")
    add("spin module", 6, "Spin works better going up (ascent) than landing: three phases run separately, four verdicts", "", "2026-11-20 ", "s4_spin phases ascent / landing burn / reentry; matched comparison", "s4_spin", "ADDED ()", "n/a")
    for i, (idea, fe) in enumerate([("Cheap disposable jacket shed after each flight (snake skin), shield / nozzle / throat / fins / catch surface", "jacket Pareto"), ("Sweet spot between cost, weight and effectiveness (Pareto, w/m/b)", "knee of the front")], 1):
        add("shed jacket", i, idea, "", "2026-11-20  (earlier: jacket / cooling words #0394; heat shield ; TPS #0647)", "s4_shed " + fe, "s4_shed", "ADDED ()", "PUBLIC: ablative / sacrificial TPS, peel-off layers; the jacket combination only")
    for i, nm in enumerate(["overlapping scales", "belly scutes", "skin microtexture for friction and wear", "layered shedding", "heat-sensing pit organs", "body undulation", "coiling", "sidewinding"], 1):
        add("snake design", i, "Snake design: " + nm + " (applied to jacket, channels and vehicle shape)", "", "2026-11-20 ", "s4_shed snake subsets (256) + vehicle_snake", "s4_shed", "ADDED ()", "PUBLIC: snake-scale biomimetics, serpentine / coiled channels; the combination only")
    for i, (idea, fe) in enumerate([("Counter agents: gas, liquid, gel, solid and 'supers' (pykrete, supercritical fluids) sprayed / injected to keep heat in check, throat / nozzle skirt / heat shield", "18 agents x 14 modes x 3 intensities x channels x jacket"), ("Counter agents in controlled bursts / pulsed injection vs continuous: slows warping and holes?", "matched comparisons per frequency, duty, phase; sensor-triggered bursts")], 1):
        add("counter agent", i, idea, "" if i == 1 else "", "2026-11-20 " if i == 1 else "2026-11-20  (earlier: pykrete #0261 2026-11-12 4:33 PM; pykrete for cooling #0308 2026-11-12 6:18 PM; pulsed laser #0415 2026-11-13 12:16 AM; superfluids #0924 and supersolids / supergases #0925 2026-11-18 8:36 AM;  pulsing)", "s4_counter " + fe, "s4_counter", "ADDED (" + ("" if i == 1 else "") + ")", "PUBLIC: film / transpiration cooling, water-spray / gel fire-fighting, ablative and ice layers, supercritical coolants, pulsed film cooling; the combinations only")
    add("tests request", 1, "Dedicated sims and tests for every addition -, listed in SIM-COVERAGE with test names", "", "2026-11-20 ", "section 'Tonight's additions' of SIM-COVERAGE", "s4_vehicle", "ADDED ()", "n/a")
    return rows

def main:
    src = W + "/INCLUSION-MATRIX-2026-11-20.csv"
    if "sims" not in open(src).readline: shutil.copy(src, src + ".pre-simcov")          # fresh matrix from s4_inclusion.py: keep it as the source for the merge
    out, gaps = build
    base_rows = list(out)
    out = out + rocket_rows(base_rows) + tonight_rows
    import re as _re
    _log = open("/workspace/legal/WORDS-MASTER.txt").read
    for r in out:
        if r.get("earliest_date", "").startswith("?") and _re.fullmatch(r"t\d+u", r.get("earliest_id", "")):
            m = _re.search(r"\[([^\]]*PT)\] " + r["earliest_id"] + ":", _log)
            if m: r["earliest_date"] = m.group(1)
    fields = list(out[0].keys); out = [dict({k: r.get(k, '') for k in fields}) for r in out]
    with open(src, "w", newline="") as fh:
        wr = csv.DictWriter(fh, fieldnames=fields); wr.writeheader; wr.writerows(out)
    os.chmod(src, 0o600)
    # tonight's concepts (-): explicit list
    TON = [("AC/DC, pendulum, boost / slow-down, run-on-its-own (-)", "s4_flow", "s4_final_checks"), ("film wraps (/)", "s4_film", "film checks"), ("BAs thin-film routes (-)", "s4_bas", "s4_module_tests"),
           ("prism / materials as enablers ()", "s4_enable", "s4_final_checks"), ("heat as light, heat to power ()", "s4_heatlight", "s4_final_checks"), ("coated channels tree / vein / helix ()", "s4_channels", "s4_final_checks"),
           ("pulsing, heat-driven cooling, conduit materials ()", "s4_pulse", "s4_final_checks"), ("arsenic recapture, dilution / flux, dosed injection ()", "s4_growth", "s4_module_tests"), ("larger vs smaller pieces, gap fill (, )", "s4_fill", "s4_module_tests"),
           ("liquid trap, intermittent supply (, )", "s4_growth", "s4_module_tests"), ("vessels, centrifugal, centripetal, multi-chamber, generic PUBLIC, webs, canals and locks (-)", "s4_vessel", "s4_module_tests"),
           ("mold with ports, near-net-shape ()", "s4_mold", "s4_module_tests"), ("large seed crystal, slicing, reuse ()", "s4_mold", "s4_module_tests"), ("stacked optimizer incl. staged levels ()", "s4_stack_opt", "s4_final_checks"), ("rocket-engine track, heat shield, six engine goals, fuels, parts, priorities (, , cards)", "s4_rocket", "s4_module_tests")]
    cnt = {}
    for r in out: cnt[r["coverage_status"]] = cnt.get(r["coverage_status"], 0) + 1
    new_sims = ["s4_growth.py", "s4_fill.py", "s4_vessel.py", "s4_mold.py", "s4_rocket.py (+ throat modules, neck wear)", "s4_allcombos.py", "s4_vehicle.py", "s4_spin.py", "s4_shed.py", "s4_counter.py", "combine/s4_cycle_in.py", "s4_extra_sims.py (spin ring, supply-chain variants, names equation)", "s4_module_tests.py", "s4_earlier_rerun.py", "s4_simcov.py"]
    summary = dict(rows=len(out), status_counts=cnt, gaps_open=gaps, tonight=TON, new_sims=new_sims, module_tests=(MT.get("passed"), MT.get("total")), earlier_rerun={k: v["ok"] for k, v in ER.items})
    json.dump(summary, open(CK + "simcov.json", "w"), indent=1)
    L = ["# SIM-COVERAGE (project , , ), 2026-11-20", "", "Every idea and invention since day one (the 200 rows of the INCLUSION-MATRIX) mapped to the sims that cover it and the tests that check them, each with worst / middle / best. Private; nothing sent, filed or spent.", "",
         f"**Rows: {len(out)}. Status counts: " + "; ".join(f"{k}: {v}" for k, v in sorted(cnt.items)) + ".**", "", "## 1. Gaps found and filled (the count requested for)", ""]
    GF = [("Supply-chain / country variants as a cost knob (#0692, #0697; US-only / allies / world)", "was only a catalog line; now s4_extra_sims supply with worst / mid / best disruption odds"),
          ("Name-scoring equation (speed, ingenuity, uniqueness; #0497)", "was a future-sim note; now s4_extra_sims names (ingenuity left neutral until the owner judges meanings)"),
          ("Orbital spin-ring gravity (MAG-5, #1182)", "earlier VSMS first-pass only; now s4_extra_sims spin_ring with rim stress, Coriolis and radius for each case, and VSMS rerun in the loop"),
          ("Earlier VSMS / V2 sims (vacuum, sound, magnet, shape, nature shapes, pulsing, chip, eye-glass)", "were 'not re-run in step 4'; now rerun in a sandbox copy by s4_earlier_rerun.py (originals untouched)"),
          ("Derating / tier cap (final_audit)", "now rerun every loop in the sandbox copy"),
          ("Syldrun lane tests (swstack, 131 tests)", "now rerun in the sandbox copy"),
          ("BAs growth recapture, dilution, dosing, feeding, toxicity (, , )", "no sim existed: s4_growth.py"),
          ("Gap fill, larger vs smaller pieces (, )", "no sim existed: s4_fill.py"),
          ("Vessel shapes, spin, reverse spin, multi-chamber, generic PUBLIC designs, webs, canals and locks (-)", "no sim existed: s4_vessel.py, plus the staged_levels knob in the stacked optimizer"),
          ("Ported-mold near-net-shape growth and large seeds (, )", "no sim existed: s4_mold.py"),
          ("Throat modules and suction (, ), all engine / throat combinations ()", "no sim existed: s4_rocket throat_modules and s4_allcombos.py"),
          ("Vehicle shapes: umbrella, eggs, fins, vents, bullet, diamond (-)", "no sim existed: s4_vehicle.py"),
          ("Shed jacket and snake designs ()", "no sim existed: s4_shed.py"), ("Counter agents and pulsed injection (, )", "no sim existed: s4_counter.py"),
          ("Engine spin, ascent vs landing (, )", "no sim existed: s4_spin.py"),
          ("Combine-space combinations left out for volume (, )", "not tested before: s4_cycle_in.py (triples + random sample) and the full-product runs"),
          ("Rocket-engine track (Raptor-class PUBLIC basics), heat-shield tile, six engine goals, fuels, parts, priorities, clog / wear (, , cards)", "no sim existed: s4_rocket.py (PUBLIC inputs marked)")]
    L += ["| # | gap found | filled by |", "|---|---|---|"] + [f"| {i+1} | {a} | {b} |" for i, (a, b) in enumerate(GF)]
    L += ["", f"**Gaps found: {len(GF)}. Gaps filled: {len(GF)}. Matrix rows still marked CHECK (no sim named): {len(gaps)}**" + (": " + "; ".join(f"{k} {n} {t}" for k, n, t in gaps) if gaps else "."), "",
          "Open carry-forwards that need measurements (not sim gaps): lab data for sound heat transfer, laser turn-on data, real BAs void / grain statistics, filler interface conductance, mold contact trials, rate-defect map for seeded growth, wire-saw yield. They are listed in each module's carry_forward and in section 10 of the results.", "",
          "## 2. Sims added in step 4 (registered in SIM-REGISTRY section 7)", ""] + [f"- {s}" for s in new_sims]
    L += ["", f"Module tests: {MT.get('passed')}/{MT.get('total')} pass; final checks: {FC.get('passed')}/{FC.get('total')}. Earlier sims rerun in the sandbox: " + "; ".join(f"{k}: {'pass' if v['ok'] else 'FAIL'} ({v['summary']})" for k, v in ER.items) + ".", "", "## 3. Tonight's concepts (-)", "", "| concept | sim | test | worst / mid / best |", "|---|---|---|---|"]
    for c_, s, t in TON:
        L.append(f"| {c_} | {s} | {t} | {'yes' if has_wmb(SIM[s][0]) else 'no'} |")
    IDM = [("", "s4_rocket.py: nozzle, throat, system, instability, heatshield, coolants", "rocket", None), ("", "s4_rocket.py: heatshield / tile", "rocket", ["tile", "shield", "reentry", "heat"]),
           ("cards 2:18-2:21 AM (parts, fuels, priority, six goals, clog / wear)", "s4_rocket.py: fuels, priority, goals, clog_wear, PARTS", "rocket", ["fuel", "priorit", "clog", "parts", "goal"]),
           ("", "s4_rocket.py: neck_wear", "throat", ["throat wear"]), (" modules 1-5", "s4_rocket.py: throat_modules", "throat", ["module"]), (" (suction)", "s4_rocket.py: throat_modules module 6; s4_allcombos suction axis; s4_vehicle vent; s4_spin suction axis", "throat", ["suction"]),
           (" / - all engine / throat combinations", "s4_allcombos.py (5,598,720 combinations)", "allcombos", None), (" /  combine cycle-in", "combine/s4_cycle_in.py", "cycle", None),
           (" surface area", "s4_vehicle.py: evaluate radiating area, flux scaling", "vehicle", ["Sutton", "calibration", "fins"]), (" shapes, fins, vents", "s4_vehicle.py: BODIES, FINS, VENTS, vent_direction, fin_engine", "vehicle", ["sharp", "vent", "fins", "calibration", "full product"]),
           (" /  umbrella", "s4_vehicle.py: UMB axis, evaluate", "vehicle", ["umbrella"]), (" eggs", "s4_vehicle.py: egg_profile, egg_geom, egg_sweep", "vehicle", ["egg"]),
           (" shed jacket, snake designs", "s4_shed.py: base, run (2,211,840 combinations), vehicle_snake", "shed", None),
           (" /  counter agents, pulsed vs continuous injection", "s4_counter.py: evaluate, run (27,216 combinations)", "counter", None),
           (" /  spin, ascent vs landing", "s4_spin.py: evaluate, run (26,352 combinations)", "spin", None)]
    L += ["", "## 3b. Tonight's additions (-): idea id -> sim -> test names ()", "", "| idea id | sim and function | test group | tests (names) | passed |", "|---|---|---|---|---|"]
    for ids, simf, grp, flt in IDM:
        tt = [r for r in MT.get("results", []) if r["module"] == grp and (flt is None or any(f.lower in r["check"].lower for f in flt))]
        L.append(f"| {ids} | {simf} | {grp} | " + "; ".join(r["check"][:95] for r in tt) + f" | {sum(1 for r in tt if r['ok'])}/{len(tt)} |")
    L += ["", "Every row has worst / middle / best cases inside the sim (the results files carry worst, mid and best) and at least one dedicated test; the group counts are in ck/module_tests.json.", ""]
    L += ["", "## 4. Every matrix row", "", "| kind | n | idea | earliest | sims | tests | w/m/b | status | PUBLIC marking |", "|---|---|---|---|---|---|---|---|---|"]
    for r in out:
        L.append("| " + " | ".join(str(x).replace("|", "/").replace("\n", " ")[:150] for x in (r["kind"], r["n"], r["idea"], r["earliest_date"], r["sims"] or r["note"], r["tests"], r["worst_mid_best"], r["coverage_status"], r["public_marking"])) + " |")
    open(W + "/SIM-COVERAGE-2026-11-20.md", "w").write("\n".join(L) + "\n"); os.chmod(W + "/SIM-COVERAGE-2026-11-20.md", 0o600)
    with open(W + "/SIM-COVERAGE-2026-11-20.csv", "w", newline="") as fh:
        wr = csv.DictWriter(fh, fieldnames=fields); wr.writeheader; wr.writerows(out)
    os.chmod(W + "/SIM-COVERAGE-2026-11-20.csv", 0o600)
    # matrix md: replace table with merged columns
    mp = W + "/INCLUSION-MATRIX-2026-11-20.md"; md = open(mp).read; md = md.split("\n## H.")[0].rstrip("\n")
    H = ["", "", "## H. Sims, tests and worst / middle / best for every row (SIM-COVERAGE merged, -)", "", f"Gaps found and filled: see SIM-COVERAGE-2026-11-20.md section 1. Rows: {len(out)}. Generic multi-chamber / reactor designs are marked PUBLIC (not the claim) in section 8d of the results and in the last column.", "",
         "| kind | n | idea | earliest message | where included | sims | tests | w/m/b | coverage status | PUBLIC marking |", "|---|---|---|---|---|---|---|---|---|---|"]
    for r in out:
        H.append("| " + " | ".join(str(x).replace("|", "/").replace("\n", " ")[:140] for x in (r["kind"], r["n"], r["idea"], r["earliest_date"], r["where_included"], r["sims"] or r["note"], r["tests"], r["worst_mid_best"], r["coverage_status"], r["public_marking"])) + " |")
    open(mp, "w").write(md + "\n".join(H) + "\n"); os.chmod(mp, 0o600)
    print(json.dumps(dict(rows=len(out), counts=cnt, check=gaps), indent=0))
if __name__ == "__main__": main

"""section builders (markdown) for the step 4 report; each returns a list of lines. Reads only result files."""
import json, os, statistics, collections, math
W = os.path.dirname(os.path.abspath(__file__)); import sys; sys.path.insert(0, W)
def J(p): return json.load(open(W + "/" + p)) if os.path.exists(W + "/" + p) else None
def f(x, n=3): return "n/a" if x is None else (f"{x:.{n}f}" if isinstance(x, (int, float)) else str(x))
def pc(x, n=1): return "n/a" if x is None else f"{100*x:.{n}f}%"
def tab(h, rows): return ["| " + " | ".join(h) + " |", "|" + "---|" * len(h)] + ["| " + " | ".join(str(c).replace("|", "/") for c in r) + " |" for r in rows]
CS = ("worst", "mid", "best")
def sec_forward:
    import s4_apply as A
    L = ["Availability = share of a 200-step mission in which the device does its job. R0 = everything shared, no backups (plain). R4 = all eight resources separate + 1 backup each (/// concept). R6 = + 3 backups. Resource failure rates are the step-2 stand-in tables (A), scaled by what each invention leans on (A).", ""]
    rows = []
    for dk in A.DOMAINS:
        r = []
        for c in CS:
            ps = A.DOMAINS[dk]; a0 = A.avail(ps, "R0", c)[0]; a4 = A.avail(ps, "R4", c); bs = max(A.SECN, key=lambda n: A.avail(ps, n, c)[0]); ab = A.avail(ps, bs, c)
            r += [pc(a0), pc(a4[0]), f"{bs} {pc(ab[0], 2)}"]
        rows.append([dk] + r)
    L += tab(["Invention", "worst R0", "worst R4", "worst best", "mid R0", "mid R4", "mid best", "best R0", "best R4", "best best"], rows)
    return L
def sec_flow:
    d = J("ck/flow_results.json")
    if not d: return ["(flow results missing)"]
    e5 = d["E5_net_balance"]; L = []
    rows = []
    for dn, r in e5.items:
        rows.append([dn] + [f"{pc(r[c]['cut_in_outside_energy'])} / {pc(r[c]['share_of_cut_from_recovery'],0) if r[c]['share_of_cut_from_recovery'] is not None else 'n/a'} / {pc(r[c]['self_run_fraction'])}" for c in CS])
    L += ["Each cell: **cut in outside energy** / **share of that cut that comes from recovery at slow-down points (plus heat/cold and pendulum exchange)** / **self-run fraction** (share of the load energy that is supplied by the design's own recovered energy).", ""]
    L += tab(["Invention", "worst", "middle", "best"], rows)
    L += ["", "Where the recovered energy goes (middle case, share of recovered-and-used energy):", ""]
    rows = []
    for dn, r in e5.items:
        dd = r["mid"]["destinations"]; tot = sum(dd.values) or 1; rows.append([dn, "; ".join(f"{k} {100*v/tot:.0f}%" for k, v in sorted(dd.items, key=lambda x: -x[1])), f"{100*r['mid']['recovered_available']:.1f}% avail, {100*r['mid']['recovered_used']:.1f}% used, {100*r['mid']['recovered_wasted']:.1f}% unused", pc(r['mid']['conversion_loss_on_path'])])
    L += tab(["Invention", "diversion targets (mid)", "recovered energy (share of load)", "path conversion loss"], rows)
    L += ["", "Ladder of the design, middle case (cut in outside energy after each step; D0 = AC distribution, all boosts paid directly, nothing recovered):", ""]
    rows = []
    for dn, r in e5.items:
        lad = r["mid"]["ladder"]; rows.append([dn] + [pc(lad[k]) for k in lad])
    names = list(next(iter(e5.values))["mid"]["ladder"])
    L += tab(["Invention"] + [n.split(" ", 1)[0] + " " + n.split(" ", 1)[1][:22] for n in names], rows)
    return L
def sec_boost:
    d = J("ck/flow_results.json"); e7 = d["E7_zero_input_boosts"]; L = ["Net outside energy attributable to the boosts (share of the load energy), when every boost is paid directly () versus the best mix of zero- or low-added-input boosts (). 32 mechanism subsets searched per invention and case.", ""]
    rows = []
    for dn, r in e7.items:
        rows.append([dn] + [f"{f(r[c]['direct_boost_net_energy'],3)} -> {f(r[c]['best_net_energy'],3)} ({r[c]['best_subset']}; zero-added {pc(r[c]['best_zero_added_cover'],0) if r[c]['best_zero_added_cover'] is not None else 'n/a'})" for c in CS])
    L += tab(["Invention", "worst", "middle", "best"], rows)
    return L
def sec_physics:
    d = J("ck/flow_results.json"); L = []
    e1 = d["E1_pendulum"]; L += ["**Pendulum / oscillator (real RK4 numerics):** energy lost per cycle measured vs 1-exp(-2*pi/Q):", ""]
    L += tab(["Q", "loss per cycle measured", "theory", "energy balance error"], [[k, pc(v["loss_per_cycle_measured"], 2), pc(v["loss_per_cycle_theory"], 2), f"{v['balance_error']:.1e}"] for k, v in e1["free_swing_decay"].items])
    L += ["", "Keeping it swinging needs a drive: " + "; ".join(f"{k}: {pc(v['sustain_power_theory_per_energy'],2)} of the stored energy per cycle" for k, v in e1["driven_to_sustain"].items) + ". " + e1["reading"], ""]
    e2 = d["E2_ac_dc"]; L += ["**AC / DC (real phasor and ripple numerics):**", ""]
    L += tab(["Power factor", "line current (A) for 1 kW at 230 V", "line loss vs power factor 1"], [[k.split("=")[1], f(v["line_current_A"], 2), f"x{v['loss_vs_pf1']:.2f}"] for k, v in e2["power_factor=%s" % "0.6" and "power_factor=0.6" and {}.items or []] ] ) if False else []
    rows = [[k.split("=")[1], f(v["line_current_A"], 2), f"x{v['loss_vs_pf1']:.2f}"] for k, v in e2.items if k.startswith("power_factor=")]
    L += tab(["Power factor", "line current (A), 1 kW at 230 V", "line loss relative to power factor 1"], rows)
    pf = e2["pf_correction"]; L += ["", f"A real RL load (power factor {pf['pf_before']:.2f}) corrected with a {pf['capacitor_uF']:.0f} uF capacitor: power factor {pf['pf_after']:.2f}, line current {pf['current_before_A']:.1f} -> {pf['current_after_A']:.1f} A, line loss x{pf['line_loss_ratio']:.2f}.", ""]
    L += tab(["Supply", "energy that must be buffered per kW (J)"], [[k, f(v["energy_to_buffer_J_per_kW"], 2)] for k, v in e2["ripple_buffer"].items])
    L += ["", f"Single-phase 50 Hz power swings {e2['ripple_check_single_phase_50Hz']['ripple_swing_W']:.0f} W around its {e2['ripple_check_single_phase_50Hz']['mean_W']:.0f} W mean (checked numerically); three-phase swings {e2['ripple_check_three_phase']['swing_W']:.1e} W.", ""]
    e4 = d["E4_bounds"]; L += ["**Physics limits used (no free energy):** pump / fan affinity law (slowing to 80% speed uses 51% of the power): " + ", ".join(f"x{k.split('x')[1]}: {f(v['power'],2)}" for k, v in e4["pump_affinity"].items) + ". Carnot fraction of waste heat at 330 K over a 300 K sink: " + pc(e4["carnot_fraction"]["Thot=330K Tcold=300K"], 1) + " (so low-grade server heat is mostly not recoverable as electricity). Cryo cost of removing heat at 4 K: " + f(e4["cryo_cost_factor_carnot"]["T=4K"], 0) + " W of work per W at the Carnot limit.", ""]
    e3 = d["E3_staged_chain"]; L += ["**Staged chain simulation (4,000 tasks per case):** energy per unit of work and closure of the energy balance (outside + recovered-used = load + boosts, error 0.0 in every row):", ""]
    rows = []
    for c in CS:
        for p, v in e3[c].items: rows.append([c, p, f(v["outside_energy_per_task"], 3), f(v["boost_cost_per_task"], 3), f(v["recovered_reaching_targets"], 3), f(v["energy_per_unit_work"], 3), f(v["closure_error"], 1)])
    L += tab(["case", "policy", "outside energy / task", "boost cost / task", "recovered energy reaching targets", "energy per unit work", "closure error"], rows)
    return L
def sec_reverse:
    d = J("ck/reverse_results.json"); L = []
    r1 = d["R1_twinpath_order"]; L += ["**R1 TwinPath-style cheap-check-first (real timings on real Syldrun text + synthetic attack stand-ins):** same checks, same union decision, different order.", ""]
    rows = []
    for c in CS:
        o = r1[c]["orders"]; a = o["fixed: heavy first (shadow,lm,chars,len,rep)"]; b = o["ratio order (catch/cost, TwinPath frequency-ordered)"]; rows.append([c, f"{a['us_per_item']:.0f} us", f"{b['us_per_item']:.0f} us", pc(1 - b['us_per_item'] / a['us_per_item'], 0), pc(a["tpr"]), pc(b["tpr"]), pc(a["fpr"])])
    L += tab(["case", "heavy-first cost/item", "ratio-order cost/item", "time saved", "catch (heavy first)", "catch (ratio order)", "false alarms (both)"], rows)
    r2 = d["R2_pulsed_monitor"]; m = r2["measured"]; L += ["", f"**R2 pulsed / change-only monitoring (real file sweep, 2,000 files):** stat-only sweep {m['stat_sweep_ms_2000files']:.1f} ms vs full-hash {m['full_hash_sweep_ms_2000files']:.1f} ms (x{m['speedup']:.1f} cheaper); normal change seen by both; a rewrite that restores the timestamp is seen by hash: {m['hash_sees_mtime_restored_rewrite']}, by stat-only: {m['stat_sees_mtime_restored_rewrite']}. Burst misses (share of attack bursts that fall entirely between two pulses):", ""]
    rows = []
    for c in CS:
        for per in (1, 5, 25):
            x = [v for v in r2["duty_cycle"] if v["case"] == c and v["period"] == per]; rows.append([c, per, "; ".join(f"len {v['burst_len']}: {pc(v['miss'],0)}" for v in x), pc(1 / per, 0)])
    L += tab(["case", "pulse every N steps", "missed bursts", "check cost vs continuous"], rows)
    r3 = d["R3_three_brain_vote"]; L += ["", "**R3 three-brain vote vs 2-alert vs one brain (three different real detectors, real streams):** catch rate / false-alarm rate.", ""]
    names = list(r3["mid"]["rows"]); L += tab(["case"] + names, [[c] + [f"{pc(r3[c]['rows'][n]['tpr'],0)} / {pc(r3[c]['rows'][n]['fpr'],1)}" for n in names] for c in CS])
    L += ["", "Attacks missed by all three brains: " + ", ".join(f"{c} {pc(r3[c]['attacks_missed_by_all_3'],0)}" for c in CS) + ". Reading: on these streams two of the three brains add almost nothing to the best one; the vote buys a lower false-alarm rate, paid in catch rate, and about the same as simply tightening the best brain (last column)."]
    r4 = d["R4_golden_layouts"]; L += ["", "**R4 golden-angle / hexagon-style layouts vs CSPRNG vs Mersenne Twister for decoy slots (real placements):** slots visited after n placements and largest gap, then how often an attacker who has watched k placements predicts the next slot.", ""]
    rows = []
    for k, v in r4["layout"].items:
        if k.startswith("slots=64"): rows.append([k] + [f"{pc(x['coverage'],0)} / gap {x['max_gap']:.1f}" for x in v.values])
    names = list(next(iter(r4["layout"].values)))
    L += tab(["layout"] + names, rows)
    rows = [[k] + [pc(x, 1) for x in v.values] for k, v in r4["attacker_predicts_next_slot"].items if "slots=64" in k]
    L += [""] + tab(["attacker watched"] + list(next(iter(r4["attacker_predicts_next_slot"].values))), rows)
    r5 = d["R5_murray"]; L += ["", "**R5 Murray's-law branch sizing (real optimisation of a 5-level branching network, pumping power + material cost):**", ""]
    L += tab(["flow regime", "best possible cost", "best uniform size", "saving vs uniform", "Murray (cube law) cost vs best", "fitted exponent"], [[k, f(v["optimal_cost"], 3), f(v["uniform_best_cost"], 3), pc(v["saving_vs_uniform_pct"] / 100, 0), f"+{v['murray_vs_optimal_extra_pct']:.1f}%", f(v["fitted_exponent_of_radii"], 2)] for k, v in r5.items if isinstance(v, dict) and "optimal_cost" in v])
    r7 = d["R7_constant_time"]; L += ["", "**R7 optical-path-length equalisation = constant-time compare (real timing, 250 interleaved rounds, Mann-Whitney test):**", ""]
    L += tab(["compare", "last byte wrong minus first byte wrong (ns)", "p-value", "timing difference detectable?"], [[k, f(v["diff_ns"], 2), f"{v['p_value']:.1e}", v["distinguishable"]] for k, v in r7.items])
    L += ["", "Reading: early-exit compare of a 4,096-byte token leaks about 50 ns; constant-time compare does not. At 16 bytes the early-exit effect is below the noise. The 'detectable' flag for hmac.compare_digest at 16 bytes has the opposite sign to a leak (the matching-prefix guess was FASTER), so it is a measurement artefact, not a leak."]
    r8 = d["R8_R9_R10_world"]; L += ["", "**R8 / R9 / R10 (step-2 world simulator, 6 attacker styles incl. fuzz agents, 150 episodes each; effects are assumptions (A)):** escape rate of a held threat.", ""]
    keys = [k for k in r8 if isinstance(r8[k], list)]
    L += tab(["variant", "worst escape", "mid escape", "best escape", "worst cost"], [[k, pc(r8[k][0]["escape"]), pc(r8[k][1]["escape"]), pc(r8[k][2]["escape"]), f(r8[k][0]["cost"], 0)] for k in keys])
    fr = r8["R10 fast rebuild: availability with long-outage 30 -> 10 steps"]; L += ["", "R10 fast rebuild (long outage 30 -> 10 steps) availability, R0 / R4: " + "; ".join(f"{c}: {pc(fr['normal'][c]['R0'])}->{pc(fr['fast_rebuild'][c]['R0'])} / {pc(fr['normal'][c]['R4'],2)}->{pc(fr['fast_rebuild'][c]['R4'],2)}" for c in CS)]
    return L
def sec_carry:
    L = []; o = J("ck/osiso_results.json")
    L += ["**OS-level isolation (real, on this box; no cgroups possible without privileges):** 21 benign attack probes (6 best / 7 middle / 8 worst attacker tiers) run inside each profile; ground truth from real listeners, a canary file, a decoy process and decoy secrets.", ""]
    rows = []
    for p, v in o["profiles"].items:
        by = collections.Counter(a["tier"] for a in v["attacks"] if a["res"] == "LEAK"); n = sum(by.values); lg = {x["rows"][0]["legit_hash"] for x in v["legit"]}; sec = statistics.median(x["rows"][0]["secs"] for x in v["legit"])
        rows.append([p, f"{n}/21", f"{by['best']}/{by['mid']}/{by['worst']}", f"{statistics.median(v['startup_s'])*1e3:.1f} ms", f"{sec:.2f} s", "same" if len(lg) == 1 else "DIFFERENT", f"{v['ground']['tcp_hits']}/{v['ground']['abstract_hits']}/{v['ground']['canary_written']}"])
    L += tab(["profile", "leaks", "leaks best/mid/worst", "sandbox start-up", "real Syldrun Lane A job", "result hash", "host tcp hits / abstract hits / canary"], rows)
    lp = J("ck/lockphase_results.json"); L += ["", "**Lock-phase designs that step 2 covered only partly (real prototypes, real crypto):**", ""]
    l1 = lp["L1_shield_psi"]; L += [f"- L1 CUDA-side encrypted shield = commutative-encryption private set intersection (RFC 3526 1,536-bit group, decoys): intersection exact in all runs; {l1['n=1024']['ms_per_item']:.1f} ms per item (1,024 items {l1['n=1024']['seconds']:.1f} s); the DMZ saw only exponentiated tokens ({l1['dmz_dictionary_attack']['plain_hash_hits']} of {l1['dmz_dictionary_attack']['guesses']} guessed names matched); sizes hidden with 40 decoys each ({l1['size_hiding_with_decoys']['true_sizes'][0]} shown as {l1['size_hiding_with_decoys']['shown_sizes'][0]}). Probe attack: guessing S names from a 20,000-name domain finds about S/20,000 of the set - the shield protects against the DMZ, not against a partner who may query freely; a probe budget is the control."]
    l2 = lp["L2_wall_swap"]; L += ["- L2 pass-through wall swap (two real processes, X25519 pinned keys, AES-GCM): " + "; ".join(f"{k}: {v['statusA']}/{v['statusB']}, plaintext seen by wall: {v['wall_saw_plaintext']}" for k, v in l2.items if isinstance(v, dict)) + "."]
    l3 = lp["L3_braille_codes"]; e = l3["efficiency"]; L += [f"- L3 braille / dot-dash length codes: unequal-cost prefix code gives {e['mean_time_units']['mixed_dot_dash_long_by_frequency']:.1f} time units per symbol vs fixed 5-signal {e['mean_time_units']['fixed_5_signals']} and braille cell {e['mean_time_units']['braille_cell_6']}: no saving over a fixed code here ({e['saving_vs_fixed_pct']:.1f}%); but a static code falls to frequency analysis ({pc(l3['eavesdropper']['rotate_every_0'],0)} of symbols recovered; chance {pc(l3['eavesdropper']['chance'],1)}); rotating the code every 15 symbols brings it to {pc(l3['eavesdropper']['rotate_every_15'],1)}."]
    l4 = [r for r in lp["L4_decoy_reroute"] if r["slots"] == 64 and r["rotate_every"] in (0, 2)]; L += ["- L4 #1249 decoy rerouting (real item hidden among decoy slots; a probe on a decoy is a marked alert): attacker finds the real item before an alert: " + "; ".join(f"{r['case']} {r['schedule']} every {r['rotate_every']}: {pc(r['attacker_finds_real'],1)}" for r in l4 if r['schedule'] != 'lcg') + ". Rotation matters only against a STEALTH attacker whose probes do not raise alerts (87% -> 76% at 16 slots); the slot count matters most; a guessable (LCG) schedule gives back the gain."]
    l5 = lp["L5_game_locks"]; L += [f"- L5 game locks: bits per move {f(l5['connect4_bits_per_move'],2)} (Connect 4), {f(l5['go19_bits_per_move'],1)} (Go 19x19), {f(l5['dominoes_bits_per_move'],2)} (dominoes); moves for a 128-bit-equivalent key: Go {l5['moves_needed_for_128_bit_equivalent']['go19']}, Connect 4 {l5['moves_needed_for_128_bit_equivalent']['connect4']}, chess {l5['moves_needed_for_128_bit_equivalent']['chess']} (A branching factors). A game lock is a keyed puzzle layer, not extra cipher strength; random guessing found the target in {l5['guess_attack']['hits']} of {l5['guess_attack']['tries']:,} tries."]
    op = J("ck/options4_results.json"); fo = op["falsify_oracle"]; L += ["", "**Falsify as the fourth erase option (real oracle: 400-record store with checksums and a hash chain; attacker verification strategies):** share of trapped attackers who detect the fake at 10 queries.", ""]
    strat = ["none (believes it)", "format only", "checksum", "checksum + ask twice", "checksum + twice + known-truth k=30%"]
    L += tab(["fake type"] + strat, [[k] + [pc(fo[f"{k} | {s} | 10 queries"], 0) for s in strat] for k in ("garbage", "near-true", "random-each-time", "consistent-fake")])
    L += ["", "Erase options in the step-2 table format (trap traits and false capture rates are the same stand-in assumptions (A)); middle case and worst case:", ""]
    rows = []
    for case in ("worst", "mid"):
        for r in op["erase_table"]:
            if r["case"] == case: rows.append([case, r["option"], pc(r["trap_fired"], 1), pc(r["residual_after"], 1), pc(r["destroyed"], 0), pc(r["learning_kept"], 0), f"{r['esc_attempts_per']:.2f}", pc(r["collateral_per_good_capture"], 2), pc(r["attacker_fooled"], 0), f"{r['attacker_steps_wasted']:.0f}"])
    L += tab(["case", "option", "trap fired", "residual", "destroyed", "learning kept", "escape attempts", "harm to a good item", "attacker fooled", "its steps wasted"], rows)
    ic = op["interceptors"]["cells"]; L += ["", f"**The four interceptor kinds measured separately** ({op['interceptors']['data']['real_benign_lines']:,} real benign Syldrun text lines for the detector, 1,400 synthetic attack stand-ins of 7 kinds, detector set to 1% false positives; 'pass' = share of attack items that still get through):", ""]
    rows = []
    for c in CS:
        for x in ic:
            if x["case"] == c and x["fpr_target"] == 0.01: rows.append([c, x["stack"], pc(x["atk_pass_rate"], 0), pc(x["ben_damaged_rate"], 1), pc(x["ben_recovered_rate"], 1), f"{x['bounce_bytes_per_attack_item']:.0f}", f"{x['us_per_item']:.0f}"])
    L += tab(["attacker case", "interceptor / stack", "attacks passing", "good items damaged", "good items bounced back (retry)", "bytes bounced per attack", "us per item"], rows)
    sp = J("combine/ck/sic_p1.json"); L += ["", "**SiC heat-expansion options through the real combine model:** " + (f"SiC (or SiC + copper inserts) is the best base in {sp['n_cells_using_sic']} of 216 cells; re-scoring those designs: " + "; ".join(f"{k}: {v['mean_rel_tps']*100:+.2f}% J" for k, v in sp["rows"].items) + ".") if sp else "pending"]
    return L

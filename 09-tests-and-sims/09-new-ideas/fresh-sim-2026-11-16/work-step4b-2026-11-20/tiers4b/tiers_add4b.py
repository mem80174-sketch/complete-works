# executed inside gen_s4b_tiers.py (uses F, Sy, Nc, add_csv, OUTC, table, pct, J, W, NUC, CS). Adds the - results as tiered options with worst/mid/best "good" figures (higher = better).
NPJ = NUC + "/ck/"
RUNG6 = ["lite", "budget", "good", "better", "best", "max"]
def good3(vals): return " / ".join(f"{100 * v:.0f}%" for v in vals)
def addsec(cat, title, intro, rows, line, kind="SW", offer="license | rent | contract", flag="stand-in model (A)", pdir=None):
    A = OUTC[cat]["md"].append; A(f"## {title}\n"); A(intro + "\n")
    A("\n".join(table(["Rung", "Option", "Good figure, worst / mid / best (higher is better)"], [[r, n, good3(v)] for r, n, v in rows])) + "\n")
    for r, n, v in rows: add_csv(cat, line, r, n, kind, "good w/m/b " + good3(v), offer=offer, flag=flag)
def pick(res, key, sub): return [res[key.format(c=c)][sub] for c in CS]
def build(cat, pre, tag):
    pp = J(pre + "prestage_main.json" if tag == "AI" else NPJ + "prestage_nuclear.json")["res"]; dom = "Syldrun (brains/filters)" if tag == "AI" else "NUCLEAR control/AI layer (private, conceptual)"
    PL = list(next(iter(pp.values)))
    sel = [PL[0], PL[5], PL[2], PL[3], PL[4]]
    addsec(cat, f"Auto pre-stage of agents over 3 into the endless () [{tag}]", "Good figure = share of malicious agents that did NOT cause harm outside (1 minus escape), middle-sized population.", [(r, p, [1 - pp[f"{dom}|{c}|n2"][p]["escape"] for c in CS]) for r, p in zip(RUNG6, sel)], "PS:" + tag)
    dp = J(W + "/ck/depth_main.json")["res"]; sp = [("lite", "HOM", 3), ("budget", "DIV", 20), ("good", "DIV", 40), ("better", "DIV+PROC", 40), ("best", "DIV+PROC", 100), ("max", "DIV+PROC", 200)]
    addsec(cat, f"Deep layered endless () [{tag}]", "Good figure = 1 minus the chance an adaptive attacker reaches the exit within the horizon. Layer types: maze, puzzle, mirror-house, game, dead end, bounce-back, gate.", [(r, f"{d} design, {L} layers", [1 - dp[f"{c}|{d}|adaptive|{L}"]["p_escape"] for c in CS]) for r, d, L in sp], "DEP:" + tag)
    ex = J(W + "/ck/expel_main.json" if tag == "AI" else NPJ + "expel_nuclear.json")["res"]; ED = list(dict.fromkeys(k.split("|")[0] for k in ex)); S3 = [k.split("|")[2] for k in ex][2]
    addsec(cat, f"Expel paths (-) [{tag}]", "Good figure = expel success when the update channel is under attack. Separate channels also keep the update path untouched and stop backflow.", [(r, d, [ex[f"{d}|{c}|{S3}"]["success"] for c in CS]) for r, d in zip(RUNG6, [ED[0], ED[1], ED[2], ED[3], ED[4], ED[5]])], "EXP:" + tag)
    mc = J(W + "/ck/multicore_main.json" if tag == "AI" else NPJ + "multicore_nuclear.json")["res"]
    sm = [("lite", "R1 all in one core", 1), ("budget", "R2 grouped by type", 10), ("good", "R3 random per threat", 3), ("better", "R3 random per threat", 10), ("best", "R4 diverse core designs + random", 10), ("max", "R4 diverse core designs + random", 30)]
    addsec(cat, f"Multiple separate endless cores () [{tag}]", "Good figure = 1 minus the share of contained threats freed when a crack happens (100 threats). More cores = higher cost.", [(r, f"{k}, {M} core(s)", [1 - mc[f"{k}|{M}|100|{c}"]["freed"] for c in CS]) for r, k, M in sm], "MC:" + tag)
    en = J(W + "/ck/encasing_main.json" if tag == "AI" else NPJ + "encasing_nuclear.json")["res"]; ND = list(dict.fromkeys(k.split("|")[0] for k in en))
    addsec(cat, f"Per-item refreshed encasing / force-move () [{tag}]", "Good figure = force-move success.", [(r, d, [en[f"{d}|{c}"]["success"] for c in CS]) for r, d in zip(RUNG6, [ND[0], ND[1], ND[4], ND[2], ND[5], ND[6]])], "ENC:" + tag)
    mg = J(W + "/ck/magnet_main.json" if tag == "AI" else NPJ + "magnet_nuclear.json")["res"]; MD = list(dict.fromkeys(k.split("|")[0] for k in mg))
    addsec(cat, f"Counters with an attracting mark () [{tag}]", "Good figure = retention of a 100-threat swarm.", [(r, d, [mg[f"{d}|100|{c}"]["retention"] for c in CS]) for r, d in zip(RUNG6, MD)], "MAG:" + tag)
    ck = J(W + "/ck/computeknob_main.json" if tag == "AI" else NPJ + "computeknob_nuclear.json")["res"]; CD = list(dict.fromkeys(k.split("|")[0] for k in ck))
    addsec(cat, f"Compute power as a dynamic knob () [{tag}]", "Good figure = catch of real attack waves while an attacker is also forcing fake surges (throughput cost in the report).", [(r, d, [ck[f"{d}|{c}|forcing"]["catch"] for c in CS]) for r, d in zip(RUNG6, CD)], "CK:" + tag)
    ks = J(W + "/ck/killswitch_layers.json"); LAY = list(dict.fromkeys(k.split("|")[0] for k in ks)); ALL = [k.split("|")[2] for k in ks][5]
    addsec(cat, f"Human killswitch and layered kill (, ) [{tag}]", "Good figure = kill succeeds in the combined worst scenario (observer dead + adaptive attacker + swarm + fast breakout). No option reaches 100%.", [(r, LAY[i], [ks[f"{LAY[i]}|{c}|{ALL}"]["success"] for c in CS]) for r, i in zip(["budget", "good", "better", "best", "max"], [0, 2, 4, 6, 7])], "KS:" + tag)
    ea = J(W + "/ck/endless_adapt_main.json")["f"]
    fs = [("lite", "all static", 1), ("budget", "all static", 8), ("good", "mixed (half temp)", 8), ("better", "all temp (clouds/phantoms)", 8), ("best", "all temp (clouds/phantoms)", 16), ("max", "all temp (clouds/phantoms)", 32)]
    addsec(cat, f"Per-entry filter layers, temp or not () [{tag}]", "Good figure = catch of an adaptive attacker at a fixed 1% false-alarm rate.", [(r, f"{k}, {F} layers", [ea[f"{c}|{k}|adaptive|{F}"]["catch"] for c in CS]) for r, k, F in fs], "FIL:" + tag)
    sg = J(W + "/ck/selfgrade_main.json")["main"] if tag == "AI" else J(NPJ + "selfgrade_all.json")["nuclear"]; SD = list(dict.fromkeys(k.split("|")[1] for k in sg))
    addsec(cat, f"Self-naming / numbering / grading mechanism (, , ) [{tag}]", "Good figure = performance under attack (0 = random pick, 1 = oracle), clipped at 0.", [(r, d, [max(0.0, sg[f"{c}|{d}"]["attack"]["perf"]) for c in CS]) for r, d in zip(["lite", "budget", "good", "better", "best", "max"], [SD[1], SD[2], SD[3], SD[4], SD[5], SD[6]])], "SG:" + tag)
if True:
    build("syldrun", W + "/ck/", "AI"); build("nuclear", NPJ, "NUC")
    # games (Syldrun only; the engine is generic, the private control-layer note refers to it)
    g = J(W + "/ck/games.json"); real = g["real"]; V = g["value"]
    rows = sorted(g["table"], key=lambda k: -V["mid"][k])
    A = OUTC["syldrun"]["md"].append; A("## Games and puzzles as decoys / learning challenges ()\n\nVerdict from the measured / stand-in decoy value (see MORE-GAMES report). Added games: reversi, backgammon, shogi, xiangqi, nim, sliding puzzles, sudoku, nonograms, mazes of mazes, labyrinths, card/bluffing, hanoi, constraint/matching, procedural endless levels, adaptive traps.\n")
    A("\n".join(table(["Game / puzzle", "Basis", "Verdict"], [[k, "measured" if g["table"][k]["measured"] else "stand-in", "REAL VALUE" if all(real[c][k] for c in CS) else "real vs generic/naive attackers only" if real["mid"][k] else "JUST COST"] for k in rows])) + "\n")
    for k in rows: add_csv("syldrun", "GM", "good", "decoy game: " + k, "SW", "games: " + ("real value" if all(real[c][k] for c in CS) else "real vs generic only" if real["mid"][k] else "just cost"), offer="license | rent | contract", flag="measured" if g["table"][k]["measured"] else "stand-in")
    # shared (all AI) sections in the full catalog
    lr = J(W + "/ck/learning_all.json"); A = OUTC["full"]["md"].append
    A("## 7. Learning layer applied to all inventions (-)\n\nSee `OBSERVER-COUNT-AND-LEARNING-ALL-2026-11-20.md`: the learning layer helps where there is something to tune (thermal control, routing, calibration, process yield) and is honestly 'not meaningful' elsewhere.\n")
    sh = J(W + "/ck/stacked_shapes_results.json"); rows = []
    for rg, key in (("lite", "baseline"), ("good", "single_best_overall")): rows.append((rg, "single hull: " + ("stainless cylinder, belly first (baseline)" if key == "baseline" else "best single nature shape"), [min(1, sh[c][key]["payload_gain_pct"] / 100) for c in CS]))
    sb = {c: max((v for v in sh[c]["stacked_best"].values), key=lambda x: x["payload_gain_pct"]) for c in CS}
    rows.append(("best", "stacked egg / pinecone / nature-shape modular ship ( design)", [min(1, sb[c]["payload_gain_pct"] / 100) for c in CS]))
    A("## 8. Stacked nature-shape ship (, )\n\nGood figure = payload gain over the stainless-cylinder baseline at the same mass (capped at 100% for display). Public basics: modular/detachable spacecraft and stacked stages. The: the stacked nature-shape design and its joining. Saved mass as a trade knob (keep / payload / local reinforcement): see CROSS-APPLICATION write-up.\n")
    A("\n".join(table(["Rung", "Option", "Payload gain w / m / b"], [[r, n, good3(v)] for r, n, v in rows])) + "\n")
    for r, n, v in rows: add_csv("full", "SHIP", r, n, "ASSY", "good w/m/b " + good3(v), flag="stand-in model (A); public basics flagged")
    # compute knob + killswitch also in the full catalog
    ck = J(W + "/ck/computeknob_main.json")["res"]; CD = list(dict.fromkeys(k.split("|")[0] for k in ck))
    addsec("full", "9. Compute power as a dynamic knob ()", "Same results as in the Syldrun catalog; applies to all the AI hardware and brains.", [(r, d, [ck[f"{d}|{c}|forcing"]["catch"] for c in CS]) for r, d in zip(RUNG6, CD)], "CK:ALL")
    # ---- open-problem additions (-): PUBLIC open problems; only the coupling is tested; NOT credited as the inventions
    od = J(W + "/ck/openadds_main.json"); import importlib.util as _iu
    _sp = _iu.spec_from_file_location("oar", W + "/openadds/s4b_openadds_report.py")
    def _verdict(k):
        g = [od[k]["res"][c]["gain"] for c in CS]
        if g[1] >= 0.05 and g[0] >= -0.005: return "WORTH IT"
        if g[0] >= 0.05 and g[1] >= -0.005: return "WORTH IT (worst case)"
        if g[1] >= 0.02: return "SMALL GAIN"
        return "NOT WORTH IT"
    SYLD = ("A1", "A2", "A4", "A5")
    for cat, keys, sec in (("full", [k for k in od if not k.startswith("_")], "10"), ("syldrun", SYLD, "9")):
        A = OUTC[cat]["md"].append
        A(f"## {sec}. Open-problem additions (-): public open problems, the coupling tested\n\nThese are NOT the inventions; the open problem is public. Only the specific coupling to the existing inventions is tested (see `OPEN-PROBLEM-ADDITIONS-2026-11-20.md`). Good figure before (best public) -> after (the coupling), worst / mid / best; definitions per item. Grades for these are capped at 5.\n")
        A("\n".join(table(["ID", "Open problem + the coupling", "Good before -> after (w / m / b)", "Verdict"], [[k, od[k]["name"], " / ".join(f"{od[k]['res'][c]['before']['good']:.2f}->{od[k]['res'][c]['after']['good']:.2f}" for c in CS), _verdict(k)] for k in keys])) + "\n")
        for k in keys:
            add_csv(cat, "OPEN:" + k, "good", od[k]["name"] + " [open problem; coupling only]", "SW" if k in SYLD else "ASSY", f"open-problem: {_verdict(k)}; after good w/m/b " + " / ".join(f"{od[k]['res'][c]['after']['good']:.2f}" for c in CS), offer="license | contract (after counsel search)", flag="stand-in model (A); OPEN PROBLEM, not the invention")
        fl = [(k, v) for k, v in od["_flagged"].items if k != "F1" and (cat == "full" or k in ("A3", "A6"))]
        A("Flagged and kept OUT of the fileable-additions set (prior-art cautions only, not graded): " + "; ".join(f"{k} {v[0]}: {v[1]}" for k, v in fl) + "\n")
        for k, v in fl: add_csv(cat, "OPENFLAG:" + k, "lite", v[0] + " [prior-art caution, not built]", "NOTE", "flagged: " + v[1][:120], offer="none", flag="prior-art caution, not graded")
    A = OUTC["nuclear"]["md"].append
    A("## Open-problem additions (-)\n\nF1 (fusion tritium-breeding blankets / first wall) is export-control and government-sensitive: flagged for lawyer, not modeled, no grade. No other open-problem addition touches the nuclear run.\n")
    add_csv("nuclear", "OPENFLAG:F1", "lite", "Fusion breeding blanket / first wall [flagged for lawyer, not modeled]", "NOTE", "flagged: export control (EAR / 10 CFR 810)", offer="none", flag="flagged for lawyer, not modeled")
    for _k in [k for k in OUTC if k not in ("full", "syldrun", "nuclear")]:
        OUTC[_k]["md"].append("## Open-problem additions (-)\n\nNone of the 19 modelled open-problem couplings is a trade secret in this build; they are in the full / Syldrun catalogs. Nothing here changed.\n")
    # ---- BAIT / demo design knob (, , , )
    bt = J(W + "/ck/bait_main.json")["res"]; A = OUTC["syldrun"]["md"].append
    BK = [("lite", "D0 public swarm challenge, Syldrun only, public-only, after filing, clean-room", "D0|syldrun|public-only|filed|cleanroom"), ("good", "D1 public-methods sample, Syldrun only, public-only, after filing, clean-room (recommended bait)", "D1|syldrun|public-only|filed|cleanroom"), ("better", "D1 public-methods sample, Syldrun + AI sample, public-only, after filing, clean-room", "D1|syldrun+ai|public-only|filed|cleanroom")]
    A("## 10. BAIT / demo design knob ()\n\nNet good = lure - 2 x claim risk (stand-in). Hard gate: nothing before a filing is on record; a public bait uses ONLY free public things; D2 / D3 run the stack and are not bait. Details: `BAIT-DEMO-KNOB-SYLDRUN-2026-11-20.md`.\n")
    A("\n".join(table(["Rung", "Bait option", "Net good w / m / b"], [[r, n, " / ".join(f"{bt[c]['rows'][k]['good']:.2f}" for c in CS)] for r, n, k in BK])) + "\n")
    for r, n, k in BK: add_csv("syldrun", "BAIT", r, n, "SW", "good w/m/b " + " / ".join(f"{100 * max(0, bt[c]['rows'][k]['good']):.0f}%" for c in CS), offer="free (bait) after filing", flag="stand-in model (A); demo decision is the")
    # ---- languages / scripts / computer / machine / animal signals ()
    lg = J(W + "/ck/languages_main.json")
    LR = [("full", "LANG", "lite", "Plain bytes / base64 transport (machine codes: densest per byte)", [1, 1, 1]),
          ("full", "LANG", "good", "CJK / Hangul packing for character-limited channels and short IDs (0.43x characters of base64, more bytes)", [0.57, 0.57, 0.57]),
          ("syldrun", "LANG", "good", "Few-symbol repeated alarm sets (animal-style) for killswitch / quarantine signalling", [max(0, 1 - 20 * lg["res"][c]["alarm"]["table"][lg["res"][c]["alarm"]["after"]]["error"]) for c in CS]),
          ("syldrun", "LANG", "better", "Puzzle / maze / goal-chase content from 16 language families (human, ancient, programming, machine, animal grammars), in place", [min(1, (lg["res"][c]["decoy_puzzle"]["table"]["16 fam, in-place"]["busy_x"] - 1) / 3) for c in CS])]
    for cat, line, rung, name, v in LR:
        add_csv(cat, line, rung, name, "SW", "good w/m/b " + good3(v), offer="license | contract", flag="measured (Unicode / encoders) or stand-in (A); public representations, not the inventions")
    for cat in ("full", "syldrun"):
        OUTC[cat]["md"].append("## Languages, scripts, computer / machine codes, animal signals ()\n\nPublic representations used as knobs, not inventions. Helped: character-limited channels and short IDs (CJK / Hangul), alarm signalling (few symbols + repeats), puzzle / maze / goal-chase variety. Did not help: storage, bandwidth, compression, security by obscure script (0 bits against an attacker who knows the scheme), mirror-house realism (out-of-place scripts look fake). Details: `LANGUAGES-SCRIPTS-ANIMAL-SIGNALS-KNOBS-2026-11-20.md`.\n")
    OUTC["nuclear"]["md"].append("## Languages / signals ()\n\nOnly the alarm-signalling result transfers to the control layer (few well-separated symbols with repeats). See the private note.\n")
    add_csv("nuclear", "LANG", "good", "Few-symbol repeated alarm sets on the control layer (conceptual)", "SW", "good w/m/b " + good3([max(0, 1 - 20 * lg["res"][c]["alarm"]["table"][lg["res"][c]["alarm"]["after"]]["error"]) for c in CS]), offer="private", flag="stand-in model (A)")
    # ---- free religious texts ()
    rg = J(W + "/ck/religious_main.json")
    add_csv("syldrun", "RELTX", "lite", "Free religious texts as puzzle / riddle / goal-chase content (NOT in mirror-houses)", "SW", "good w/m/b " + good3([min(1, (rg["res"][c]["busy_21fam"] / rg["res"][c]["busy_16fam"] - 1) * 5) for c in CS]), offer="license | contract", flag="measured texts + stand-in busy-time (A); public-domain sources only")
    add_csv("full", "RELTX", "lite", "Religious-text dictionary for compressing archaic / religious text (about 10% smaller); no gain on system data", "SW", "good w/m/b " + good3([0.1, 0.1, 0.1]), offer="none", flag="measured; public-domain sources only")
    for cat in ("full", "syldrun"): OUTC[cat]["md"].append("## Free religious texts ()\n\nPublic-domain texts only. Helped: puzzle / riddle / goal-chase variety (small) and dictionary compression of similar text. Did not help: mirror-house realism (a simple attacker spots them, AUC about 1.0), compression of system data, security. Details: `RELIGIOUS-TEXTS-KNOB-2026-11-20.md`.\n")
    # ---- pockets and substances (, )
    pk = J(W + "/ck/pockets_main.json")["public"]
    for rung, u in (("lite", "insulation filler"), ("good", "heat sink"), ("good", "film / boundary injection"), ("better", "thrust (released in vacuum)"), ("better", "mass storage"), ("best", "heat storage (per kg)"), ("best", "cooling channel (pumped coolant)"), ("lite", "beyond the nozzle (released into vacuum)")):
        add_csv("full", "POCKET", rung, f"Pockets for {u}: best substance {pk[u]['mid']['best']} (worst / mid / best: " + " / ".join(pk[u][c]['best'] for c in CS) + ")", "ASSY", "good w/m/b " + good3([0.6, 0.6, 0.6]), offer="license | contract", flag="first-order physics (A); public physics, the placement only")
    OUTC["full"]["md"].append("## Pockets of air / gas / fluid and the substance sweep (, )\n\nWinners: water for cooling, film injection, mass and heat storage; vacuum (or xenon / krypton) for insulation; self-pressurising liquids (ammonia, propane, CO2) for released-mass thrust; hydrogen / helium for buoyancy. Plain air rarely wins. 4-16 separate pockets (or check-valved) give damage tolerance. Details: `POCKETS-AND-SUBSTANCES-2026-11-20.md`.\n")
    for _k in [k for k in OUTC if k not in ("full", "syldrun", "nuclear")]:
        OUTC[_k]["md"].append("## Pockets: the media in the substance sweep ()\n\nHis heat-store medium won heat storage per volume (worst, mid); the liquid-metal paste base won the pumped cooling channel; the TS-M-family classes won no pocket use. See `POCKETS-the-MEDIA-PRIVATE-2026-11-20.md`.\n")
        add_csv(_k, "POCKET", "better", "The liquid-metal paste base as pumped coolant (private)", "MAT", "good w/m/b " + good3([0.6, 0.6, 0.6]), offer="trade secret", flag="first-order physics (A); stand-in properties")
        add_csv(_k, "POCKET", "good", "The heat-store medium as pocket fill for heat storage per volume (private)", "MAT", "good w/m/b " + good3([0.6, 0.6, 0.0]), offer="trade secret", flag="first-order physics (A); stand-in properties")
    vc = J(W + "/ck/ventcool_main.json")["res"]
    add_csv("full", "POCKET", "better", "Vent-to-vacuum part cooling routed through the angled vents (useful angle, check valve for ascent)", "ASSY", "good w/m/b " + good3([0.55, 0.55, 0.55]), offer="license | contract", flag="first-order physics (A); VENTCOOL -; packaging / mass gain, part 1-7 C hotter")
    OUTC["full"]["md"].append("Vent-to-vacuum part cooling through the existing vents (, ): helps by avoiding a separate hole and aiming the small vapour thrust usefully; costs 1-7 C at the part and needs a check valve during ascent. Extendable vents add nothing for flow (choked).\n")

    # --- - apply-all / default direct hole / movable nozzles / packing / shapes ---
    try:
        AA = J(W + "/ck/apply_all_main.json")["res"]
        add_csv("full", "POCKET", "best", "Default direct rounded hole for vacuum-vented / flash cooling (kept / improved cooling numbers vs vents)", "ASSY", "direct hole cooler than vents by several C in the matched compare; rounded Cd 0.95 vs sharp 0.61", offer="license | contract", flag="first-order physics (A);  default outlet")
        add_csv("full", "POCKET", "better", "Tiny movable full-sphere (4 pi sr) nozzles that can hit any area, one direction at a time per nozzle", "ASSY", "beats a fixed hole when a hot-spot must be tracked (about 3-5 C in the matched 100 W compare); single-axis 360 cannot hit the poles", offer="license | contract", flag="first-order physics (A); ")
        add_csv("full", "POCKET", "good", "BAs spreader + vacuum-flash cooling (public material in the stack)", "ASSY", "mid/best k beats copper, more so on a remote evap; worst k 250 loses to copper; most of the drop vs a 60 C sink is the flash itself", offer="license | contract", flag="first-order physics (A); ; BAs is public, this use in the stack can be the")
        add_csv("full", "POCKET", "lite", "Compressed-air / light-gas packing for release and cooling ()", "ASSY", "honest: lighter gas does not carry more mass in less volume; 700 bar packs more per litre but not per tank kg; water ice wins stored cooling", offer="license | contract", flag="first-order physics (A); ")
        add_csv("full", "POCKET", "budget", "Nozzle shape, size, width and expansion-ratio sweep for dump / flash outlets ()", "ASSY", "mass flow is set by throat area and Cd; shape sets Isp, coverage and atmospheric loss; slit/showerhead for parts, bell/trumpet for rocket dump", offer="license | contract", flag="first-order physics (A); ")
        OUTC["full"]["md"].append("Vacuum-flash / outlet / packing / nozzle family applied to all inventions (-): direct rounded holes are the default for cooling numbers (cooler than vents in the matched compare). A tiny full-sphere movable nozzle can improve those numbers when a hot-spot or a pointing job is real. Lighter compressed gases do not carry more mass in less volume. Details: `POCKETS-APPLY-ALL-2026-11-20.md`. The private nuclear run of the same family stays in nuclear-private/.\n")
        add_csv("syldrun", "POCKET", "lite", "Pocket / vacuum-flash / nozzle family: no physical role on Syldrun software", "NOTE", "N/A", offer="none", flag="does not apply")
        NUCp = "/workspace/legal/nuclear-private/step4-nuclear-2026-11-20/ck/pockets_vac_nuclear.json"
        import os as _os
        if _os.path.exists(NUCp):
            add_csv("nuclear", "POCKET", "best", "Closed-loop vacuum flash / vacuum ice / flash tanks on N1 N2 N4 (conceptual, public practice + the enablers only where already in the nuclear run)", "ASSY", "direct showerhead/bell on water or ammonia after removing a wrong thrust credit; coolant recycled", offer="private", flag="conceptual only (A); -; not a core design")
            add_csv("nuclear", "POCKET", "better", "BAs on nuclear-side cooling hardware (compact high-flux face), conceptual", "ASSY", "mid/best slightly beats copper under-die; worst k 250 loses; not a MW plant-HX game-changer", offer="private", flag="conceptual only (A); ")
            add_csv("nuclear", "POCKET", "good", "Generic wall film/flash/movable-nozzle cooling (N6), conceptual — not a fusion first wall", "ASSY", "movable full-sphere can point at a moving hot region; F1 stays flagged and is not this item", offer="private", flag="conceptual only (A)")
            add_csv("nuclear", "POCKET", "lite", "Space nuclear-electric waste-heat path (SZ), conceptual — not thermal propulsion", "ASSY", "closed loop + radiator for long missions; open dump is a short-pulse mass tradeoff; thermal propulsion stays flagged", offer="private", flag="conceptual only (A)")
            add_csv("nuclear", "POCKET", "lite", "Vacuum / gas pockets as radiation shielding (N5) — no help", "NOTE", "good w/m/b 0% / 0% / 0%", offer="private", flag="honest no-help; a pocket does not cut radiation dose; specific shield design is flagged, not modelled")
            OUTC["nuclear"]["md"].append("Pocket / vacuum-flash / outlet / nozzle family on the private nuclear run (-), conceptual only. Flagged topics (core, fuel, enrichment, weapons, shield design, safety, thermal propulsion, F1 first wall) were not modelled and have no grade. Details stay in `POCKETS-VACUUM-BAS-NUCLEAR-PRIVATE-2026-11-20.md`.\n")
    except Exception as _e:
        raise

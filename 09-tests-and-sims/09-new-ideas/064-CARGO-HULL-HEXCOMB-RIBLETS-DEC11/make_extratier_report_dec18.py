import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
o = json.load(open(os.path.join(HERE, "results_extratier_dec18.json")))
L = []
w = L.append
def f(x, n=2): return "{:,.{n}f}".format(x, n=n)
def money(x): return ("-" if x < 0 else "") + "$" + "{:,.0f}".format(abs(x))
def pb(x): return "never" if x is None else "%.2f" % x

w("# Cargo hull: extra-tier stability, air-draft ceiling, and build-cost payback (Dec 18, 2026)")
w("")
w("Answers the Dec 18 question  (\"?\") and  (\".\").")
w("")
w("Paper model only. Nothing was built, tank-tested, filed, signed, sent, posted or paid. No filed USPTO original, receipt, or private lawyer claims file was changed. Inputs come from the Dec 18 cost and re-optimization run (cost-reopt-dec18/results_cost_reopt_dec18.json).")
w("")
w("Tags: [PUBLISHED] outside source or standard, [DERIVED] closed form, [MODELED] this model, [ASSUMED] input picked here.")
w("")
w("Script: CARGO-HULL-EXTRATIER-STABILITY-PAYBACK-DEC18.py (deterministic, re-run gives identical results_extratier_dec18.json).")
w("")
w("## 1. Short answer")
w("")
summary = []
for so in o["ships"]:
    for d in so["designs"]:
        g = d["governing"]
        strict = d["max_extra_by_limit"][g]
        usable = d["max_extra_usable_by_limit"][g]
        rs = d["rows"][strict]; ru = d["rows"][usable]
        best_teu_row = max((r for r in d["rows"] if r["usable"]), key=lambda r: r["teu_usable"])
        summary.append((so["ship"], d, strict, usable, best_teu_row))
w("**Stability, not bridge or crane height, sets the extra-tier ceiling on every hull in this model.** At the light-draft worst case, every hull with up to +3 extra deck tiers stays under the Panama Canal limit (57.91 m), the Bayonne Bridge (65.5 m), the Suez Canal (68 m), and the assumed port-crane reach.")
w("")
w("| Ship | Hull | Fully loaded extra deck tiers allowed (GM >= 0.5 m and wind heel within limit) | Total tiers at that point (hold + deck) | Max extra tiers usable with active ballast / deck-weight control | Best usable containers, TEU | Governing air-draft limit |")
w("|---|---|---|---|---|---|---|")
for ship, d, strict, usable, b in summary:
    rs = d["rows"][strict]
    w("| %s | %s (%s m) | +%d | %d (%d + %d) | +%d | %s | %s |" % (ship, d["label"], f(d["hull"]["L"],0), strict, rs["total_tiers"], rs["hold_tiers"], rs["deck_tiers"], usable, f(b["teu_usable"],1), d["governing"]))
w("")
w("Reading the table: the stretched feeder (101 m) cannot carry any fully loaded extra deck tier; its narrow 16 m beam leaves too little stability. The enlarged 266 m Panamax already carries its extra tier from the Dec 18 re-optimization, and one more tier is only usable if the top deck boxes are kept light or partly swapped for low ballast. The enlarged 366 m ship can take all +3 extra deck tiers fully loaded in this model.")
w("")
w("## 2. Method and inputs")
w("")
w("- Hydrostatics [DERIVED/PUBLISHED approximations]: waterplane coefficient Cw = (1 + 2 Cb) / 3 [ASSUMED approximation]; KB = T (5/6 - Cb / (3 Cw)) (Morrish); BM = Cw B^2 / (12 Cb T); KM = KB + BM.")
w("- Loading [ASSUMED]: lightship KG = 0.70 D (feeder), 0.66 D (Panamax), 0.64 D (300 m); fuel and stores 10% of deadweight at 0.45 D; hold cargo 14 t/TEU, deck cargo 10 t/TEU average; hold filled first; remaining displacement carried as low ballast (KG about 1 m); +0.10 m free-surface allowance.")
w("- Tier counts [ASSUMED typical]: feeder 2 hold + 3 deck, Panamax 6 + 6, 300 m 9 + 9 at baseline depth; hold tiers grow when hull depth grows. Per-tier TEU is scaled so the +0 tier count reproduces the Dec 18 TEU of each hull.")
w("- Criteria: IMO IS Code 2008 intact GM >= 0.15 m [PUBLISHED]; container-ship operating target GM 0.5 to 1.5 m [ASSUMED typical]; steady wind heel from 504 Pa wind pressure [PUBLISHED] limited to 16 deg or 80% of the deck-edge immersion angle, whichever is less [PUBLISHED weather-criterion limits].")
w("- Air draft [DERIVED] = (D - draft) + max(deck tiers x 2.591 m + 0.6 m hatch, 8 m fixed deckhouse). Light-draft worst case uses 60% of design draft [ASSUMED].")
w("- Air-draft limits [PUBLISHED]: Panama Canal (Bridge of the Americas) 57.91 m, one limit for both lock sets; Bayonne Bridge 215 ft = 65.5 m; Suez Canal 68 m (SCA Rules of Navigation Art. 52). Port crane reach above water: feeder 38 m, Panamax 45 m, large ship-to-shore crane 52 m [ASSUMED typical].")
w("- Active control: where a fully loaded extra tier fails, the model swaps high deck cargo weight for low ballast at fixed displacement until GM and wind heel pass, and counts the containers given up.")
w("")
for so in o["ships"]:
    w("## 3.%d %s" % (o["ships"].index(so) + 1, so["ship"]))
    w("")
    for d in so["designs"]:
        h = d["hull"]
        w("### %s: L %s m, B %s m, T %s m, D %s m, Cb %s, displacement %s t, lightship %s t" % (d["label"], f(h["L"],0), f(h["B"],2), f(h["T"],2), f(h["D"],2), f(h["Cb"],2), f(h["disp_t"],0), f(h["lightship_t"],0)))
        w("")
        w("| Extra deck tiers | Hold + deck tiers | KB, m | BM, m | KM, m | KG, m | GM, m | GM check | Steady wind heel, deg | Deck-edge angle, deg | Ballast aboard, t | Ballast capacity, t | Air draft design / light draft, m | TEU fully loaded | Swap deck cargo to ballast, t (TEU) | TEU usable | Usable? |")
        w("|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|")
        for r in d["rows"]:
            chk = "fails 0.15 m" if r["GM"] < 0.15 else ("below 0.5 m target" if r["GM"] < 0.5 else ("above 1.5 m (stiff roll)" if r["GM"] > 1.5 else "in 0.5-1.5 m band"))
            heel = "n/a (GM <= 0)" if r["GM"] <= 0 else f(r["wind_heel_deg"],1)
            tu = "no" if r["teu_usable"] is None else f(r["teu_usable"],1)
            w("| +%d | %d + %d | %s | %s | %s | %s | %s | %s | %s | %s | %s | %s | %s / %s | %s | %s (%s) | %s | %s |" % (
                r["extra"], r["hold_tiers"], r["deck_tiers"], f(r["KB"]), f(r["BM"]), f(r["KM"]), f(r["KG"]), f(r["GM"]), chk, heel, f(r["deck_edge_deg"],1),
                f(r["ballast_t"],0), f(r["ballast_capacity_t"],0), f(r["air_draft_design_m"],1), f(r["air_draft_light_m"],1), f(r["teu"],1),
                f(r["swap_deck_cargo_to_ballast_t"],0), f(r["swap_teu_lost"],1), tu, "yes" if r["usable"] else "no"))
        w("")
        w("Air-draft clearance at the light-draft worst case, highest extra tier modeled (+3): %s m vs Panama 57.91 m, Bayonne 65.5 m, Suez 68 m, port crane %s m: %s." % (
            f(d["rows"][3]["air_draft_light_m"],1), f(d["limits"]["Port crane"],0), "passes all" if all(d["rows"][3]["air_ok"].values()) else "FAILS one or more"))
        w("")
w("## 4. Build cost, payback and 20-year NPV")
w("")
w("Incremental shipyard cost over the baseline conventional ship [ASSUMED unit costs]:")
w("")
w("- Stretched hulls: extra lightship steel at USD 3,000 / 4,000 / 5,500 per tonne installed (low / normal / high).")
w("- Enlarged hulls: newbuild price scaled by (displacement ratio) ^ 0.45 / 0.55 / 0.65. Reference newbuild prices: feeder USD 22 million [ASSUMED, scaled down from a 2,500 TEU feeder order at USD 43.1-47.5 million per ship disclosed Dec 17, 2026]; Panamax USD 63.3 million (Dec 14, 2026 assessment); 300 m class USD 120 million [ASSUMED interpolation between about USD 115 million for 8,700 TEU and USD 150 million for 13,000 TEU].")
w("- Hexcomb decks, hatch covers and bulkheads: premium USD 150 / 250 / 400 per m2 over 30% of the wetted-surface-equivalent area; none credited on the 300 m class, where the Dec 11 sweep found no equal-stiffness hexcomb panel.")
w("- Riblet film: USD 25 / 40 / 60 per m2 of wetted surface.")
w("- Wave/fouling sensor set, retractable waterline collar, and stability/ballast/air-draft controller: feeder USD 0.25 / 0.40 / 0.65 million; Panamax USD 0.50 / 0.80 / 1.30 million; 300 m USD 0.80 / 1.20 / 2.00 million.")
w("- Lashing bridges for each extra deck tier: USD 0.15 / 0.40 / 0.80 million per tier.")
w("")
w("Annual benefit = Dec 18 fuel-cost change vs baseline + gross freight contribution of added containers (85% load, laden voyages per year as Dec 11) + freight from usable extra-tier containers. Worst = lowest of the 9 fuel/freight combinations with high capex; best = highest combination with low capex. NPV at 8% over 20 years [ASSUMED]. Revenue is gross freight contribution, not profit after port, cargo-handling, crew or canal costs.")
w("")
for so in o["ships"]:
    for d in so["designs"]:
        w("### %s, %s" % (so["ship"], d["label"]))
        w("")
        c = d["costs"]
        w("| Cost item | Low | Normal | High |")
        w("|---|---|---|---|")
        for k, lab in (("enlargement_or_steel", "Extra hull steel / enlargement"), ("hexcomb", "Hexcomb decks, hatches, bulkheads"), ("riblet", "Riblet film"), ("equipment", "Sensors, collar, stability controller")):
            w("| %s | %s | %s | %s |" % (lab, money(c["low"][k]), money(c["normal"][k]), money(c["high"][k])))
        w("| **Total (+0 extra tiers)** | **%s** | **%s** | **%s** |" % (money(c["low"]["total"]), money(c["normal"]["total"]), money(c["high"]["total"])))
        w("")
        w("| Extra deck tiers | Usable container gain vs +0, TEU | Annual benefit worst / normal / best | Capex worst / normal / best | Simple payback, years, worst / normal / best | 20-yr NPV worst / normal / best |")
        w("|---|---|---|---|---|---|")
        for p, r in zip(d["payback"], d["rows"]):
            R = p["results"]
            note = "" if r["usable"] else " (not usable)"
            w("| +%d%s | %s | %s / %s / %s | %s / %s / %s | %s / %s / %s | %s / %s / %s |" % (p["extra"], note, f(r["teu_gain_usable_vs_plus0"],1),
                money(R["low"]["annual"]), money(R["normal"]["annual"]), money(R["high"]["annual"]),
                money(R["low"]["capex"]), money(R["normal"]["capex"]), money(R["high"]["capex"]),
                pb(R["low"]["payback_years"]), pb(R["normal"]["payback_years"]), pb(R["high"]["payback_years"]),
                money(R["low"]["npv20"]), money(R["normal"]["npv20"]), money(R["high"]["npv20"])))
        w("")
w("## 5. Limits and honest caveats")
w("")
w("1. Paper model with approximate hydrostatics and assumed loading, KG and tier counts. A class-approved stability booklet, inclining experiment, and loading computer check are needed before any tier claim.")
w("2. GM above 1.5 m means a stiff, quick roll that is hard on lashings and crew; it is not a safety failure but needs lashing checks.")
w("3. Stack weight (about 192 t per stack), lashing loads, hatch-cover strength, and hull-girder bending with higher stacks are not checked here.")
w("4. Extra-tier revenue assumes the added slots are sold at the same freight and load factor.")
w("5. Enlarged-hull paybacks are dominated by gross freight from many more containers; port, crane, berth and canal limits beyond air draft, and operating costs, are not deducted.")
w("")
w("Deterministic script, fixed constants, no randomness.")
open(os.path.join(HERE, "CARGO-HULL-EXTRATIER-STABILITY-PAYBACK-DEC18.md"), "w").write("\n".join(L) + "\n")
print("written", len(L))

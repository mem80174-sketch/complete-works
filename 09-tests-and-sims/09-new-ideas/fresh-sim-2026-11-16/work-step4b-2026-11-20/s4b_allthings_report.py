#!/usr/bin/env python3
"""Builds ALL-the-THINGS-MAX-STEP4-2026-11-20.md and CARD-MENU-STEP4B-2026-11-20.md (open files only)."""
import json, os
W = os.path.dirname(os.path.abspath(__file__)); os.chdir(W); F = os.path.dirname(W)
d = json.load(open("ck/allthings_main.json")); CS = ["worst", "mid", "best"]; A, B1, B2, C, D, T = d["A"], d["B1"], d["B2"], d["C"], d["D"], d["tests"]
L = []; a = L.append
a("# MAX STEP 4: all the things applied (, ) -- prism home test, P2 thermal max, pocket store-up / speed-burst, and all AI / applicable things")
a("20 Nov 2026, PT. Mode 600. Embedded in STEP4B-FULL-WRITEUP. Model values (A), worst/mid/best; PUBLIC marked. Model / pointer, not proof. optional-engineering options appear only as codes (C1-C5); their wording is in the sealed file and the neutral card menu.")
a("**Reading note (fixed after - were logged):** 'P2' is the ~2500 W/m-K better-boron thermal-conductivity target (: ''; : 'Take P2 to max'). Section B1 (chip thermal stack with the 2500 target slot) is the INTENDED P2 result. Section B2 (PPA-2 Pykrete-X cold store) is kept only as a labelled secondary note, not the P2 answer.\n")
a("## A. Prism home test (free ray-optics sim: Snell, Fresnel, Cauchy dispersion; " + str(A["cases"]["mid"]["n"]) + " setups per case)\n")
for m, v in A["physics"].items: a(f"- {m}: n = {v['n_589']}, critical angle to air {v['crit_air_deg']} deg, to water {v['crit_water_deg']} deg.")
for cs in CS:
    x = A["cases"][cs]; b, t_, dp, fr = x["best"], x["best_tir"], x["best_disp"], x["best_free"]
    a(f"- **{cs}:** best overall: {b['m']}, {b['sh']}, back face {b['back']}, {b['light']}, enclosure {b['encl']}, screen {b['d']} m (TIR + colour split both shown: {x['both_in_one_setup']}). Best colour split: {dp['m']}, {dp['sh']}, {dp['light']} at {dp['d']} m ({dp['disp']['sep_mm']} mm spread vs {dp['disp']['blur_mm']} mm blur). Best all-free (no purchase): {fr['m']}, {fr['sh']}, {fr['light']} ({fr['disp']['sep_mm'] if fr['disp'] else '-'} mm spread).")
a("- **Plain read:** the TIR demo is strongest with a 45-90-45 glass or acrylic prism: air behind the back face bounces the beam (total internal reflection); a drop of water or the TS-M01 paste behind it lets the beam escape. A water-filled prism cannot show the bounce against water (critical angle ~88 deg). The colour split is clearest with a 60-deg prism and a phone white light through a slit at ~2 m. All free sim; the real demo is home-scale (class-2 pointers only, never at eyes). It shows the ideas, not data rates.\n")
a("## B1. P2 (INTENDED): the ~2500 W/m-K target taken to max in the full chip thermal stack, every spreader x TIM x cooling x enclosure (" + str(next(iter(B1.values))["mid"]["combos"]) + " combos per invention per case)\n")
a("| Invention | Case | Baseline (Cu + paste + loop + box) C | Best closed-loop pick C | Pick | Best incl. open-loop flash C | Incl. UNPROVEN 2500 target C |"); a("|---|---|---|---|---|---|---|")
for inv, v in B1.items:
    for cs in CS:
        x = v[cs]; a(f"| {inv} | {cs} | {x['baseline_C']} | {x['best_ground']['Tj']} | {' / '.join(x['best_ground']['combo'])} | {x['best_any_proven']['Tj']} | {x['best_incl_unproven']['Tj']} |")
a("\n**Plain read (P2 answer):** with the stack taken to max, the 2500 target is picked only in the best case and buys just 0.3-0.6 C over the best proven pick; in worst and mid it adds nothing over diamond / enriched c-BN. The die temperature is set by the TIM and the cooling, not the spreader: the direct holes + aimable nozzles with indium or liquid-metal TIM and a diamond (PUBLIC) spreader cut 13-29 C mid. So 'crushing' P2 in a chip means the cooling + TIM stack, and the 2500 crystal stays an unproven, low-leverage extra here (it may matter more in large-area or very high heat-flux uses not modelled here). Open-loop flash adds ~1-4 C more but spends coolant mass.\n")
a("## B2. SECONDARY NOTE (not the intended P2): PPA-2 Pykrete-X cold store max (50 L module, every store x cover)\n")
for cs in CS:
    x = B2[cs]; a(f"- **{cs}:** longest hold: {x['best_hold']['store']} + {x['best_hold']['cover']}: ~{x['best_hold']['hold_h']} h; most cooling per kg: {x['best_per_kg']['store']} ({x['best_per_kg']['kJ_per_kg']} kJ/kg, needs venting).")
a("- **Plain read:** plain or the fibre-ice (TS-M06) with the best cover holds longest (fibre-ice trades ~5-14% stored cold for strength); dry ice stores the most per kg but leaks faster because it is so much colder. Thermal bridges (lid, seams) dominate once the cover is good.\n")
a("## C. Pocket store-up / speed-burst (the concept) on the optical link + store\n")
for cs in CS:
    x = C[cs]; b = x["best"]
    a(f"- **{cs}:** sustained {x['sustained_TBps']} TB/s. Best burst: {b['burst_TBps']} TB/s for ~{b['seconds']} s ({b['grams']} g {'pocket option C2 (sealed)' if 'C2' in b['pocket'] else b['pocket']}, x{b['burst_x']} power), then ~{b['recharge_s']} s recharge; cycle average {b['cycle_average_TBps']} TB/s.")
a("- **Plain read:** pockets let the link run above its sustained power for seconds to minutes (mid: about 7.5 TB/s for ~2.8 minutes with a 40 g pocket), which beats 2.8 and even 5.6 **in burst only**. The average over a burst + recharge cycle cannot exceed what the cooling removes, so the sustained figure does not rise. Best case gains nothing from bursts because the store's bank count is its cap there.\n")
a("## D. Apply to all AI and anything applicable (worst / mid / best)\n")
a("| System | Case | Result | The things used |"); a("|---|---|---|---|")
for r in D["rows"]: a(f"| {r[0]} | {r[1]} | {r[2]} | {r[3]} |")
a("\nTokens/s uses the PUBLIC memory-bound roofline (decode speed ~ bandwidth / bytes per token), capped by compute headroom. Energy rows reuse the earlier step-4 combine (model). Rows marked ASSUMED are placeholders, not derived. PUBLIC parts: spreaders (diamond, c-BN, BAs), TIMs, PCM, roofline, co-packaged optics; the: the combinations, pockets/burst, cooling family, optical store, pillar light-in, scheduling, kill/dead-man/duress.\n")
a("## Tests\n")
a(f"Free sim/maths, all run: Snell critical angles, Fresnel reflectance, Cauchy dispersion ray trace ({A['cases']['mid']['n']*3} setups), spreading-resistance thermal stack (all combos x 5 inventions x 3 cases), cold-store latent/leak balance, burst/recharge energy balance (cycle average checked against sustained), roofline. Home-scale (qualitative): the prism demo. Lab-only (flagged, not run): real Tj with any TIM/spreader stack, nozzle h on real hardware, PCM pocket cycling life, store and link burst behaviour on silicon, cold-store hold in a real module. Self-tests {sum(1 for _, ok in T if ok)}/{len(T)} pass.")
open("ALL-the-THINGS-MAX-STEP4-2026-11-20.md", "w").write("\n".join(L) + "\n")
# sealed optional-engineering file is kept only in ../SEALED-STEP4B-ALLTHINGS-2026-11-20.md (not regenerated here, so no sealed wording sits in this open script)
assert os.path.exists(os.path.join(F, "SEALED-STEP4B-ALLTHINGS-2026-11-20.md"))
# neutral card menu (safe to show the owner)
M = ["# CARD MENU for project (step 4b: bandwidth, pockets, P2 thermal), 20 Nov 2026 PT", "",
     "**Read first:** these cards are neutral prompts, options for you to pick from. They contain no mechanism or reasoning on purpose. the analysis is not an inventor (AI cannot be named as an inventor under current US law) and offers these only as choices; whether any card affects inventorship is a question for your patent attorney, not for us. If you pick one, note in your own words what you chose and why.", "",
     "| Code | Neutral choice | Your options | File | New this run? |", "|---|---|---|---|---|"]
rows = [("S1", "Optical-memory read option", "SEALED-STEP4B-BANDWIDTH-2026-11-20.md", "earlier today (bandwidth pass)"),
        ("S2", "Link power-sharing option", "SEALED-STEP4B-BANDWIDTH-2026-11-20.md", "earlier today (bandwidth pass)"),
        ("S3", "Hollow-core path option", "SEALED-STEP4B-BANDWIDTH-2026-11-20.md", "earlier today (bandwidth pass)"),
        ("S4", "Ring-cooling option", "SEALED-STEP4B-BANDWIDTH-2026-11-20.md", "earlier today (bandwidth pass)"),
        ("S5", "Light-source option", "SEALED-STEP4B-BANDWIDTH-2026-11-20.md", "earlier today (bandwidth pass)"),
        ("S6", "Lever-combination set (13 sets)", "SEALED-STEP4B-BANDWIDTH-2026-11-20.md", "earlier today (bandwidth pass)"),
        ("C1", "Prism home-test setting option", "SEALED-STEP4B-ALLTHINGS-2026-11-20.md", "NEW"),
        ("C2", "Pocket trigger option", "SEALED-STEP4B-ALLTHINGS-2026-11-20.md", "NEW"),
        ("C3", "Kill-switch energy option", "SEALED-STEP4B-ALLTHINGS-2026-11-20.md", "NEW (not simulated yet)"),
        ("C4", "Burst timing option", "SEALED-STEP4B-ALLTHINGS-2026-11-20.md", "NEW (not simulated yet)"),
        ("C5", "Rack pocket option", "SEALED-STEP4B-ALLTHINGS-2026-11-20.md", "NEW (not simulated yet)"),
        ("P1", "Feedstock option for a later lab test", "trade-secrets-private/BETTER-BORON-PHYSICS-POINTER-PRIVATE-2026-11-20.md", "earlier today; private; YOU ANSWERED (: later)"),
        ("P2", "Keep or retire the 2500 target", "trade-secrets-private/BETTER-BORON-PHYSICS-POINTER-PRIVATE-2026-11-20.md", "earlier today; private; YOU ANSWERED (: crush it if we can; result in ALL-the-THINGS B1)")]
for c, n, f, new in rows: M.append(f"| {c} | {n} | {'answered by you' if 'ANSWERED' in new else '1) keep  2) drop  3) test later (free sim)  4) ask counsel'} | {f} | {new} |")
M += ["", "**Already yours (not carded, from your own words):** pockets store-up / speed-burst; pillar and prism shapes (round, square, triangle, V, hollow O, centre pillar); HoldGate; TwinPath; optical memory; your cooling family (direct holes, 360+ aimable nozzles, compressed air, flash/vacuum, egg/tight enclosures); TS-M01–TS-M10 media; energy scheduling (boost / slow-down, DC, pendulum recovery); kill switch with manual + dead-man + duress, codes 1 normal / 4 kill / 7 duress; US-only, Syldrun-bait-first release.",
      "", "**Outside this run:** older sealed choice files from 18-19 Nov (for example SEALED-IMPROVE-1-CHOICES and SEALED-STEP4) still hold earlier optional choices; they are not repeated here."]
open(os.path.join(W, "CARD-MENU-STEP4B-2026-11-20.md"), "w").write("\n".join(M) + "\n"); print("ok")

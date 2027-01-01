import json, os, sys
B='/workspace/legal/09-new-ideas/'; O=json.load(open(B+'packet-B2-runs/RUNS-B2.json'))
CMPN={'C':'C (Commercial)','M':'M (second of the c m p tiers; its hosts stay held for counsel and none is described)','P':'P (Private / top grade)'}
def tier_md(t):
    rows=['| Tier | Pick | Performance | Cost index | Custom parts | Max import reliance | C/M/P |','|---|---|---|---|---|---|---|']
    for k,v in t['tiers'].items: rows.append(f"| {k} | {v['config']} | {v['performance']} | {v['cost_index']} | {v['custom_parts']} | {v['max_import_reliance_pct']} % | {v['cmp']} |")
    by={'C':[],'M':[],'P':[]}
    for k,v in t['tiers'].items: by[v['cmp']].append(k.split(' ',1)[-1] if k[0].isdigit else k)
    s='\n'.join(rows)+f"\n\nGrid: {t['grid']} configurations. Basis: {t['basis']}.\n\n**Presented in C, M, P order:**\n"
    for c in 'CMP': s+=f"- {CMPN[c]}: "+(', '.join(by[c]) if by[c] else 'no tier pick lands here; the spec grade list names its M or P parts')+"\n"
    return s
HEAD="Run Thursday, Dec 10, 2026, after  (America/Los_Angeles). Script: ../packet-B2-runs/runs_b2.py; numbers: ../packet-B2-runs/RUNS-B2.json; drawings and PDFs: ../packet-B2-runs/b2_build.py; checks: ../packet-B2-runs/leak_audit_b2.py. Labels: PUBLIC (cited, not rounded), DERIVED, MODELED, ASSUMED. Nothing was built or measured. the project is the sole inventor; the AI assistant is not a co-inventor.\n"
CHECKS="## Checks\n- Dash scan (em, en, figure dash, minus sign) of every file in the packet: see FINISH line at the end; must be 0 outside the official USPTO form.\n- 7-word overlap scan of the spec text and drawing text against 122 sealed, private and trade-secret roots (2,038 files; the root list is in ../packet-B2-runs/leak_audit_b2.py): 0 hits. Positive control in ../packet-B2-runs/CONTROL.txt.\n- 7-word overlap scan against the words log (to catch verbatim quotes of the notes; line 512 skipped and never read out): 0 hits after paraphrasing four phrases.\n- Term scan of the spec and drawings for the sealed and held word list (build_common.LEAK plus the extra list in leak_audit_b2.py): 0 hits (the only hits of the space-host word are inside the word spaced).\n"
def runs(slug, title, walks, combos, leftovers, cards, key):
    t=O[key]['tiers']
    md=f"# {title} RUNS, Dec 10, 2026\n\n{HEAD}\n## Walks from where the owner started\n"+walks+"\n## Cross-combinations (filed 34, batch 1, batch 2; sealed items excluded)\n| Combo | Link | Result | In the packet |\n|---|---|---|---|\n"+combos+"\n## Six tiers\n"+tier_md(t)+"\n## Leftovers to watch (exact gaps, kept, not tossed)\n"+leftovers+"\n## Card questions\n"+cards+"\n"+CHECKS
    open(B+slug+'/RUNS-DEC10.md','w').write(md)
L=O['#11']; W=O['#14']; P=O['#17+#18']; G=O['#20']
runs('packet-B2-gel-ring-lightgate','#11 gel-ring LightGate (JX-PPA-044)',
 f"""the owner started at the prism and gate reworked for light, a pretzel-ribbon loop, a gel diode mat, per-color loops by the reverse prism, one shared entry, coiled loops, golden-ratio sizing, double-sided walls and a gel feed (Dec 6, 1:25-). Earlier full run:../full-run- (RESULTS, SIM-COVERAGE, sizing-), cited, not rerun.
- **Hold of light held as light (DERIVED):** """+'; '.join(f"{k}: {v:.6g} s" for k,v in L['hold_s'].items)+f""".
- **Walls (DERIVED):** """+'; '.join(f"{k}: {v['periods_leak_1e_3']} periods for 1e-3, {v['periods_leak_1e_6']} for 1e-6, stopband {v['stopband_fraction']:.6g}" for k,v in L['walls'].items)+f""".
- **Shared tip electro-optic shift (DERIVED):** """+'; '.join(f"{k}: delta n {v['delta_n']:.6g}, {v['linewidths_at_Q_4p22e8']:.6g} linewidths at Q 4.22e8" for k,v in L['eo_shift'].items)+f""". One tip replaces N doors.
- **Sizing (cited MODELED):** {L['sizing_cited']}.
- **Walk of the earlier run (MODELED):** 5.76 ps to 134 us over 4 iterations (gel to Si3N4 to CaF2; door 7.6 to 30.6 dB), material limit 247 us.
""",
 """| #11 x PN-9A 64/210,233 (filed) | reverse prism in a clear mat; monitor PINs; crystal unit | used as the owner version (L3, L4) and the lock | 6.1, 6.7; claims 11, 16, 20 |
| #11 x the filed gate | the gate reworked for light | the later words put the gate into the tip, so no separate gate; filed gate named only as an option, no internals | 1.0 cross-reference |
| #11 x #383 hybrid store | none direct | not computed | not added |
| #11 x #382 layers | none direct | not computed | not added |
| #11 x #386 lanes | none direct | not computed | not added |
| #11 x #18 coil sensing | none direct | not computed | not added |
| #11 x #20 gravity (the loops-lower words, ) | Test 52b | orientation-independent: 1.09e-16 per metre shift, zero net around a loop | not claimed; leftover |
""",
 """- Loops lower and longer for gravity (): model gives 1.09e-16 per metre shift, about 1e-10 to 2e-10 of one linewidth, net zero around a closed loop. Gap: no loss mechanism found that depends on up or down; recheck if a gel shows a direction-dependent loss.
- Spinning pin magnet per loop (): fixed garnet in the feed beat it in the model; inside the loop the hold fell from 351 ns to 35 ps. Gap: no data on a spinning pin's field at loop scale.
- Gel hold near-miss: this run gives 0.8503 ns at 0.23 dB/cm with index 1.35 ASSUMED; the Dec 6 run gave 843 ps. Gap 0.0073 ns, from the index and loss rounding in the earlier run.
- Thermo-optic tip weight 0.5 is ASSUMED; no switching-time run.
- Double-wall 73 % / 95 % come from published concentrator data, a different geometry; not run for loops.
- Rare-earth mix prices: needs_measurement (abundance only).
- Light knot as a particle: not supported; only a knotted path or a knotted output field.
- Deformed (chaotic) gel-ring cavity (HOLD-LIST  entry): an optional-listed use, not in the words; not added. Recheck when #27 chaos uses run.
- Insertion loss of the merged splitter and switch at the tip: not modeled.
""", "None. Every required part is in the words or filled by the runs from public parts.", '#11')
runs('packet-B2-waste-energy-hubs','#14 waste-to-energy hubs and mobile units (JX-PPA-045)',
 f"""the owner started at toilet waste, trash and the rest made into power, fuel or energy at hubs, as a faster, practical version of the work-unit loop, plus mobile units (Dec 4, 7:14-). Ordinary conversion routes only.
- **Methane (DERIVED from PUBLIC):** {W['HHV_CH4_MJ_per_Nm3 (DERIVED)']:.6g} MJ per Nm3, {W['HHV_CH4_kWh_per_Nm3 (DERIVED)']:.6g} kWh per Nm3.
- **Per tonne mixed (MODELED, ASSUMED inputs):** """+'; '.join(f"{k}: CH4 {v['CH4_Nm3']:.4g} Nm3, wet {v['kWh_e_wet']:.5g} kWh_e, dry {v['kWh_e_dry']:.5g} kWh_e, total {v['kWh_e_total']:.5g} kWh_e, heat {v['kWh_th_wet']:.5g} kWh_th" for k,v in W['per_tonne'].items)+f""".
- **Hub or mobile unit (MODELED):** """+'; '.join(f"{k}: e {v['haul_primary_kWh_per_t_km_round_trip']:.5g} kWh per t-km, d* {v['one_way_km_where_equal']:.5g} km" for k,v in W['break_even_km'].items)+f""".
""",
 f"""| #14 x PPA-19 64/209,179 (filed) | the words: what the work units could do, made practical | work units collect on return legs and feed hubs and units | claims 11, 16 |
| #14 x PN-9C (JX-PPA-039) | engine exhaust heat | EPA reciprocating-engine exhaust 382.22 to 537.78 C (DERIVED); duct share 0.0722 at 450 C, 0.1281 at 500 C | 6.5; claim 7 |
| #14 x #383 (JX-PPA-041) | store for the generators | capacitor share 1 - 1/r: 0.5, 0.6667, 0.8, 0.9 at r 2, 3, 5, 10 | 6.5; claim 8 |
| #14 x #384 (JX-PPA-042) | drying with engine heat | 0.36265 / 0.6617 / 0.8976 kg/h water per kW heat (from the #384 run) | 6.5; claim 6 |
| #14 x #20 gravity | waste to the hub by gravity () | receiving floor below delivery level | claim 12; drop line in JX-PPA-047 |
| #14 x #382 layers, #386 lanes | none direct | not computed | not added |
""",
 """- All yield inputs ASSUMED (dry share, volatile solids, methane yield, efficiencies, dry-stream energy). Gap: site waste mix, tipping fees and power prices.
- Diesel 38.6 MJ/L and truck fuel use ASSUMED; d* moves with them.
- Mobile unit at 0.70 / 0.80 / 0.90 of hub yield ASSUMED.
- Near-miss: the top of the published engine exhaust range (537.78 C) sits between the split-cell walk points 500 C (0.1281) and 550 C (0.1729); no value computed at 537.78 C.
- Emission permits and digestate pathogen rules per jurisdiction: not run.
- The waste-factory elevator bin and raised community belong to the data-center group items (#6, #8); only the gravity receiving floor is used here.
""", "None. The parts are ordinary equipment named by the run; the words give the hubs, the mobile units and the tie to the work units.", '#14')
runs('packet-B2-pipe-protection-sensing','#17 + #18 pipe protection and sensing (JX-PPA-046)',
 f"""the owner started at tiny pins using the water and waste electrons, reversible to make a barrier; anodes or diodes under a protective layer; cheap inflatable liners that stick and later flush out; rods to the side with DC or AC (Dec 7, 1:30-); and paired electric-lead and magnetic-coil sensing for the city-center pipes and pipes in general ().
- **Bare-steel current (DERIVED from PUBLIC 2 mA/ft2):** {P['i_bare_A_per_m2 (DERIVED)']:.6g} A per m2.
- **Pin life walk, 5 / 20 / 50 / 100 g (DERIVED):** see RUNS-B2.json pin_life_years; e.g. 20 g zinc 0.07823 y bare, 0.7823 y coated; 20 g Al Type I 0.2991 y bare, 2.9907 y coated.
- **Reach of one pin (MODELED):** """+'; '.join(f"{k}: spacing {v['pin_spacing_m']:.4g} m" for k,v in P['reach'].items)+f""".
- **Liner life (DERIVED):** """+'; '.join(f"{k}: {v:.5g} y" for k,v in P['liner_life_years'].items)+f""".
- **Coil field (DERIVED):** """+'; '.join(f"{k}: {v:.5g} nT" for k,v in P['coil_field_nT'].items)+f""". Lead voltage (ASSUMED steel 1.6e-7 ohm m): """+'; '.join(f"{k}: {v:.5g} uV/m" for k,v in P['lead_voltage_uV_per_m'].items)+f""".
- **Wall loss to resistance rise (DERIVED):** 5 % 0.05263, 10 % 0.1111, 20 % 0.25, 30 % 0.42857.
""",
 """| #17 x #18 | same pipes | coil and leads read pin current and wall loss; insulating liner makes a flow section | claims 1, 9, 15 |
| #17/#18 x PN-8E2 64/209,410 and PPA-19 64/209,179 (filed) | the inspection and work units | units place pins and liners and read sensors | claim 11; P3 |
| #17/#18 x PN-8D 64/209,407 (filed) | gravity and aqueduct plumbing loops | host for P4 | 6.7 |
| #17/#18 x #20 gravity | drop lines | flow section measures drop-line mass | JX-PPA-047 claim 9 |
| #17/#18 x #14 hubs | waste-water lines into hubs | host only | not claimed here |
| #17/#18 x #383, #382, #386, PN-9C | none direct | not computed | not added |
""",
 """- Magnetic field from the pins (the words): no published mechanism found by which a static field stops corrosion in protection practice; protection here is by current. Gap: untested; recheck with any new data.
- Reverse the pins to make a barrier: used as barrier mode with a diode. The other reading (reversed polarity) would make the pipe anodic and corrode it, so it is not used. Gap: the intended meaning not confirmed; the run fills barrier mode, so not a card.
- Charges caught and held from natural processes: modeled as galvanic current; no charge storage is claimed.
- AC on the rods: used for sensing only; AC for protection is not supported (AC corrosion risk).
- Reach model inputs ASSUMED; half the driving voltage at the pin ASSUMED.
- Steel resistivity 1.6e-7 ohm m ASSUMED.
- Drinking-water approval of a zinc-bearing liner (NSF/ANSI 61 or the local rule) not checked.
- Breakdown rate of the liner tube materials named (PVA, PLA, PHA) in pipe flow: no source read; not claimed.
- Pressure rating with pins through the wall: not run.
""", "None. The run fills every required part from the words and published protection practice.", '#17+#18')
runs('packet-B2-gravity-uses','#20 gravity for maneuvering, bouncing and power (JX-PPA-047)',
 f"""the owner started at using gravity's force to maneuver, bounce and power things (Dec 4, 8:10-), and at waste going downhill by gravity (). Honest balance: net energy only through a height cycle whose lift comes from outside.
- **Per tonne per 10 m (DERIVED from 9.80665):** {G['kWh_per_tonne_per_10_m (DERIVED)']:.6g} kWh.
- **Height cycle (MODELED):** """+'; '.join(f"{k}: free-lift return {v['return_kWh_per_t_10m']:.6g}, paid-lift net {v['net_with_grid_lift']:.6g} kWh per t per 10 m" for k,v in G['height_cycle'].items)+f""".
- **Rebounds (DERIVED, e ASSUMED):** """+'; '.join(f"{k}: keeps {v['kept_per_bounce']:.4g}, 90 % lost in {v['bounces_to_lose_90pct']:.4g} bounces, top-up {v['top_up_share_per_hop']:.4g}" for k,v in G['bounce'].items)+f""".
- **Ballast tilt (DERIVED):** """+'; '.join(f"{k}: {v:.5g} deg" for k,v in G['ballast_tilt_deg'].items)+""".
""",
 """| #20 x FS-C 64/205,061 (filed) | half-pipe lanes on a decline | carriers steer by ballast, harvest on the decline | claim 5 |
| #20 x PPA-19 64/209,179 (filed) | work units | mover as a work unit | claim 6 |
| #20 x PN-8D 64/209,407 (filed) | pendulums; gravity and aqueduct loops | drop lines in plumbing loops | claim 11 |
| #20 x #14 | waste downhill to the hub | drop line ending at a hub | claim 10 |
| #20 x #18 | flow section | measures drop-line mass | claim 9 |
| #20 x #383 | store | battery and capacitor, capacitor takes landing peaks | claim 4 |
| #20 x #11 LightGate | loops lower | no effect (Test 52b) | not added |
""",
 """-  ideas on a self-triggering chain of forces and on changing gravity: not used. Gap (ledger): no measured spin or charge coupling to gravity beyond general relativity; that framing stays in private notes.
- Rebound coefficient, mover mass and hop height: not in the words; the run keeps them general (e swept 0.6 to 0.95, ASSUMED).
- Round-trip efficiencies 0.70 / 0.80 / 0.85 ASSUMED.
- Water lifted by evaporation depends on the data-center group item #7 (rain poles); used only as a source of height here.
- Speed boost from the earth's shape (): reads as an orbital use, a space host, held for counsel; not included.
- Gravity energy per tonne is small (0.027241 kWh per 10 m); value sits in streams that fall anyway and in movers on descending paths.
""", "None. The run fills the mover and drop-line parts from the words and ordinary equipment.", '#20')
print('ok')

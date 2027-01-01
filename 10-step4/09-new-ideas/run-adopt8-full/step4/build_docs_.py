import sys,json,re,os,datetime
sys.path.insert(0,'/workspace/legal/09-new-ideas/STEP4-SIM-LIBRARY'); import simlib as S
G='/workspace/legal/09-new-ideas/'; RUN=G+'run-adopt8-full-/'; R=G+'run-all-/step4/'
J=lambda f: json.load(open(R+f))
nsA=J('NEEDS-SIM-CHECK-T3255A.json'); nsU=J('NEEDS-SIM-CHECK-.json'); rA=J('COMBINE-T3255A-RUNALL.json'); rU=J('COMBINE--RUNALL.json')
sides=J('ADOPT10-ALL-SIDES-.json'); inc=J('INCLUSION-PER-MESSAGE-.json')
flagA=J('FLAGGED-MESSAGES-T3255A.json'); zero=J('ZERO-ROWS-.json'); topn=J('TOP-NEW-COMBOS-.json')
p1=S.p1_zoned_getter_tiers_t3255u; p2=S.p2_valved_neck_tiers_t3255u; p3=S.p3_docked_miniracks_tiers_t3255u; p4=S.p4_both_ends_mli_tiers_t3255u; p5=S.p5_airgap_modeC_small_tiers_t3255u
p6=S.p6_vote_more_sensors_t3255u; p7=S.p7_lean_hive_tiers_t3255u; p8=S.p8_rigid_core_flex_edges_t3255u; cup=S.cup_ricochet_path_hybrid_t3255u; pol=S.polarization_stack_t3255u
dio=S.diodes_everywhere_t3255u; ms=S.materials_sweep_t3255u; mm=S.materials_making_matrix_t3255u
m3=p3['rows'][1]['overhead_pct']; f3=p3['rows'][1]['fault_domain_pct_things']
c6=p6['cases'][1]['table']; r2=p2['rows'][1]; r7=p7['rows'][1]
cross=rU['cross']
def top(k,n=4): return ', '.join('%s %.2f'%(a,b) for a,b in cross[k]['top'][:n])
tests=open(RUN+'scratch/tests-final.txt').read.strip if os.path.exists(RUN+'scratch/tests-final.txt') else 'TESTS-PENDING'
ver_end=open(RUN+'scratch/verify-end-summary.txt').read.strip if os.path.exists(RUN+'scratch/verify-end-summary.txt') else 'END-CHECK-PENDING'
words=sum(1 for _ in open('/workspace/legal/WORDS-MASTER.txt',encoding='utf-8'))
nsims=nsU['registry_sims']
# ---------------- RESULTS ----------------
res=f"""# RESULTS — : adopt 8 picks (SC--1..8) + full combine loop incl. materials-making (Nov 28, 2026, 12:23-)
Owner: the project (sole inventor). Free screen only, NOT a paid FTO. Nothing filed, sent, paid, ordered or contacted. All numbers are worst / mid / best or tier values; ASSUMED inputs are labelled; every one needs a bench test before it is relied on. No over-unity anywhere (ricochet and recapture only move or lose energy).

## What happened
1. - words were logged verbatim (words log {words:,} lines; backups made first). 2. selected all 8 sealed choices SC--1..8 (): they are the now, keys PICK--1..8, with the extras as knobs HA8-TIERS1, HA8-MORE1, HA8-SHAPE1, HA8-BREATH1, HA8-MATS1. 3. Pick-4 = the CUP stacking (confirmed ). 4. New modes from the words: HCUPRIC1 (cup + ricochet + light-only path hybrid), HPOLSTACK1 (polarization stacking), HAIRSMALL1 (smaller no-light cases), HDIODE1 (diodes where they help). 5. Then the FULL combine loop (): everything filed and unfiled, every item vs every other both ways, with the materials-making angle (HMATMAKE1 + 17 making-method nodes HMM-01..17 + materials sweep + making matrix).
Order followed: add new -> combine (pass A adopt) -> sims/tests -> full loop (pass B) -> DEEP free named prior-art screen -> filing-readiness notes only.

## Run facts
| | Pass A (adopt) | Pass B (full loop) |
|---|---|---|
| Items | {rA['n_items']:,} | {rU['n_items']:,} |
| Pairs scored | {rA['pairs_total']:,} | {rU['pairs_total']:,} |
| Skipped | {rA['skipped']} | {rU['skipped']} |
| New/edited knobs | {rA['new_knobs']} | {rU['new_knobs']} |
| Rows (inventions master) | {rA['rows_in_combine']}/{rA['rows_in_combine']} | {rU['rows_in_combine']}/{rU['rows_in_combine']} |
| needs_sim | {nsA['needs_sim']} | {nsU['needs_sim']} |
| Top-10 concentration | {rA['top10_concentration']} | {rU['top10_concentration']} (limit ~0.40) |
- Messages audited: {rU['msgs']:,} (last ). Mean coverage {rU['mean_cov']}. Flagged {rU['flagged']} (same set as ; / thumbs chat only).
- Sims: {nsims} registered (+15 new, all with worst/mid/best). Ran OK {nsU['ran_ok']}, errors {len(nsU['errors'])}. Tests: {tests}.
- Zero-score rows: {len(zero['zero_rows'])} (same intentional set as ).
- Checksums: START 54/54 protected + 132/132 packets (scratch/verify-start-.log). END: {ver_end}
- Scores in the combine are tag-affinity POINTERS (which items to look at together); the sims and the screen below carry the findings.

## Per pick (the words -> result; C = least, M = mid, P = best tier; all other options stay selectable modes)
| Pick | The extra | C / M / P tiers (numbers) | Verdict |
|---|---|---|---|
| PICK--1 zoned getter texture | yes | H2 pumping of the capsule wall: C smooth film {p1['tiers']['C']} / M zoned {p1['tiers']['M']} / P zoned + hex-comb {p1['tiers']['P']} L/s ({p1['tiers']['M']/p1['tiers']['C']:.2f}x / {p1['tiers']['P']/p1['tiers']['C']:.2f}x). Smooth zone 15 %, texture gains 1.5 / 2.5 ASSUMED | YES. Combination-only (laser-etch + NEG is public) |
| PICK--2 valved sausage neck | yes | capacity lost per mission at p=2 %/segment (ASSUMED): C open neck no valve {r2['C open neck no valve']} % / M one latch {r2['M one latch']} % / P two latches + vote {r2['P two latches + vote']} %; closed ring seam {r2['closed ring seam (no shared fluid)']} % | YES. Neck bore stays >= 0.6-0.7 of body |
| PICK--3 docked mini-racks | + best-option tiers | overhead at 8 things: one unit {m3['all-one-unit']} %, C dock {m3['docked C']} %, M dock + valves {m3['docked M']} %, P dock + valves + hot-swap {m3['docked P']} %, mini-rack per thing {m3['mini-rack per thing']} %. One fault takes down {f3['all-one-unit']} % (one unit) vs {f3['docked M']} % (M/P docks) | YES. M is the balance, P for service, C cheapest |
| PICK--4 both-ends MLI jacket | + best-option tiers | radiative heat reaching the inner (lower is better): plain double jacket 0.5 / C both ends {p4['tiers']['C']} / M full-length extra layer {p4['tiers']['M']} / P 10-layer MLI {p4['tiers']['P']} real ({p4['tiers']['ideal_P']} ideal; 2x degradation ASSUMED) | YES |
| PICK--5 air-gap Mode C | + smaller versions as an option | seconds to leak a 256-bit key through a 10 b/s LED: C opaque case {p5['worst']:.3g} s (7.1 h) / M gasketed light-tight {p5['mid']:.3g} s (296 days) / P double wall + coating + diode {p5['best']:.3g} s (~811 years); transmittance 1e-3 / 1e-6 / 1e-9 ASSUMED | LOCKED IN. Small cans cost {p5['small_vs_big']['area_ratio_cans_over_case']}x the area and {p5['small_vs_big']['seam_ratio']}x the seam of one case (100 modules, 5 cm) |
| PICK--6 fused amber vote | + is MORE good? | mid-sensor miss chance (d=75 %, false alarm 2 %, common-cause 10 %, ASSUMED): 2-of-3 {c6[3]['2-of-N']['miss_pct']} % / 2-of-4 {c6[4]['2-of-N']['miss_pct']} % / 2-of-5 {c6[5]['2-of-N']['miss_pct']} % / 2-of-8 {c6[8]['2-of-N']['miss_pct']} % (floor set by common cause). False alarm 2-of-5 {c6[5]['2-of-N']['false_alarm_pct']} % | YES. More helps up to about 4-5 INDEPENDENT methods; beyond that < 1 point per extra sensor, correlated sensors add nothing |
| PICK--7 lean hive | + best and other tiers | uncovered loss at p=2 % (ASSUMED): C 2 pooled spares (3.1 % overhead) {r7['hive pooled 2']} % / M 4 pooled (6.25 %) {r7['hive pooled 4']} % / P 1 local per pack + 2 pooled (9.4 %) {r7['hybrid 1 local + 2 pooled (6 spares)']} %; for reference 4 local spares {r7['local 1 per pack (4 spares)']} %, none {r7['no spare']} % | YES. Pooled beats local at the same spare count |
| PICK--8 rigid core + flex edges | + best shape, breathable? | tile perimeter per sqrt(area): hexagon {p8['tiers']['shape_perimeter']['hexagon']} vs square {p8['tiers']['shape_perimeter']['square']} vs triangle {p8['tiers']['shape_perimeter']['triangle']} ({100*(1-p8['tiers']['seam_hex_vs_square']):.1f} % less seam); hex dots pack 0.907 vs 0.785. Breathable 20 % holes: bends {p8['best']}x easier, keeps 80 % conduction, strain concentration ~3x | HEXAGON wins. Breathable edges GOOD only on air-cooled unsealed strips; solid strips where sealed/vacuum/immersed |
| ALL: try all mats + the + hybrids/combos | yes | {len(S._MATS_T3255U)} materials, {len(S._MATS_T3255U)-len(ms['open'])} with public data, the included; roles ranked below | see Materials |

##  twist: cup + ricochet-path hybrid (HCUPRIC1, kept SEPARATE from plain cup and plain light-only)
- Reading A, paths: carriers sit in the cup of their neighbours AND ride a continuous guide the whole way ("holding them in place the whole way"), with ricochet. Exact statics: a top carrier on 3 neighbours tips at {cup['hold_g']['3-cup']} g, on 4 at {cup['hold_g']['4-cup']} g. A guide wall at 45 / 60 / 75 deg holds to {cup['hold_g']['guide tan(theta)'][0]} / {cup['hold_g']['guide tan(theta)'][1]} / {cup['hold_g']['guide tan(theta)'][2]} g (wall angles ASSUMED).
- Ricochet keeps e^2 of the kinetic energy per bounce ({cup['ke_kept_per_bounce']} for e = 0.5 / 0.8 / 0.95) and {cup['ke_after_bounces']} after 3 bounces: it hands energy front-to-back and loses some each time; it never adds energy.
- Reading B, heat: a segmented cup sleeve around the GPU coolant core keeps {cup['sleeve_area_x_endcap']} x end-cap contact area at 4 / 6 / 12 segments vs 3.0x for a continuous sleeve (1 mm seams ASSUMED).
- Modes kept: light-only (#261, simplest, stays under cable cap 20), plain cup (#258), CUP-GUIDE (new), CUP-GUIDE + light (both; capsule lambda reused from , hypothetical, v OPEN: 9.60 / 10.20 / 17.40 for 4Dx10Dx4D). Throughput is NOT re-derived or invented here.

## : polarization stacking (HPOLSTACK1)
- **Never used before as stacking.** Word log + master: the owner used "polarization" as reverse polarization / charge lift (#258, #251, ), chamber-fin polarization (#263, ), polarization gates on latches (#270), mantis-shrimp polarization sensing (#285, ), "polarization n reverse n diodes" () and the tsunami stop (#316). Never as stacked polarization lanes or stacked polarizers.
- So it was tried as a NEW separate mode. (1) PDM lanes: 2 per waveguide; stacked N layers each with PDM = {pol['worst']} / {pol['mid']} / {pol['best']} lanes at N = 1 / 4 / 8 (crosstalk and polarization loss limit it; bench test). (2) A stacked crossed-polarizer baffle on a light-tight window leaks about {[float('%.2g'%x) for x in pol['leak_per_pair']]} per pair at extinction ratio 1e3 / 1e4 / 1e5 and 0.5 deg misalignment. (3) polarization-keyed latch gate and (4) polarimetric eye stay OPEN.
- Nearest art: AvicenaTech US 11,815,712 and GlobalFoundries US 10,429,581 (both verified this turn). So it is a mode, not a standalone keeper.

## Where data diodes / diodes helped (HDIODE1)
{dio['n_yes']} of {len(dio['where'])} places genuinely better; {sum(1 for v in dio['where'].values if v['helps']=='MAYBE')} maybe:
""" + '\n'.join('- **%s**: %s (%s). %s'%(k,v['diode'],v['helps'],v['why']) for k,v in dio['where'].items) + f"""
- Biggest hard number: hive pooled-spares bus at 10 A loses {dio['worst']} W with a silicon diode, {dio['mid']} W Schottky, {dio['best']} W ideal-diode MOSFET ({dio['worst']/dio['best']:.0f}x less than silicon; ASSUMED datasheet orders). Not worth it inside the ion trap or CPU logic.

## Materials (all mats + the + hybrids)
""" + '\n'.join('- %s: %s'%(k,', '.join('%s (%s)'%(n,v) for n,v in vv)) for k,vv in ms['ranks'].items) + f"""
- Hybrids: """ + '; '.join('%s = %s'%(k,v) for k,v in ms['hybrids'].items) + f"""
- OPEN, never invented: {ms['open']}. the: CFRP (claim 7), sodium acetate + 5 vol% CF (TS-M06), AlN + 20 % Cu pillars (the alt; art CN104064478B), aerogel, BAs, liquid metal, PCM in Cu foam.

## Full-loop materials-making sweep (HMATMAKE1 + HMM-01..17; row #282, #30, , , sweep item 12)
- {len(mm['methods'])} making methods x {len(mm['by_target'])} targets = {mm['matrix_cells']} cells; {mm['worst']} scored, {mm['mid']} natural fits (score 3). Qualitative rubric, not measured.
- Targets with the most natural fits: """ + ', '.join('%s %d'%(k,v) for k,v in sorted(mm['by_target'].items,key=lambda x:-x[1])[:6]) + f"""
- Methods covering the most targets (score >= 2): """ + ', '.join('%s %d'%(k,v) for k,v in sorted(mm['by_method_fit2plus'].items,key=lambda x:-x[1])[:6]) + f"""
- New options from the loop (all optional ideas, so SEALED choices SC--1..8, not the until picked): laser-textured NEG far wall; two-latch voted neck; ideal-diode hive bus; polarizer baffle on the Mode C window; printed guide rail with detents; cast TS-M06 PCM in printed hex-comb; rounded-hole air-cooled flex edges; CVD graphite/BAs skin on hex tiles.
- HMATMAKE1 strongest partners in the combine: {top('HMATMAKE1',6)}. HFULLLOOP1 strongest: {top('HFULLLOOP1',5)}.

## Two-way, every side (strongest partners per new pick/mode; two-way scores)
""" + '\n'.join('- %s: %s'%(k,top(k,4)) for k in ['PICK--%d'%i for i in range(1,9)]+['HCUPRIC1','HPOLSTACK1','HAIRSMALL1','HDIODE1']) + f"""
Top new pair overall: {topn['top_new_pairs'][0]}. Each of the 8 picks fits at least 4 of 5 sides (sim adopt8_everywhere_: 36 of 40 cells).

## Standalone vs combination-only (free screen)
- **Candidate standalone keepers (LOW confidence; paid search needed):** (1) the open sausage-neck GPU capsule chain carrying a shared coolant run AND the light/data link through the neck, now with a latch (valve/isolation parts are known art: US 11,882,678, US 2025/0311172 A1, US 11,812,587; only the combined neck-with-link was not found); (2) the CUP-GUIDE hybrid (cups held by a continuous guide with ricochet; nearest US 3,937,147, US 6,374,746) - concept-level, throughput still OPEN.
- Everything else is combination-only or an anticipated element kept as a mode: zoned getter, docked racks, MLI tiers, fused vote, lean hive, hex core + flex edges, polarization stacking, diodes, air-gap Mode C.

## Sealed
- 8 new optional design choices SC--1..8 (sealed/ only). Named-only: SEAL-MIL-, SEAL-AIRGAPC-. Still-sealed total 23.

## Interpretation flags
- "polar car cup stacking" confirmed as cup stacking (). The "" is read as #261 HSTRIPATH1 light-only mode; if intended a different light-only path row, the hybrid sim still holds but its label should change.
- "no light case" is read as the light-tight Mode C case; "smaller versions" as per-module cans.
- US 12,754,252 is Volvo's pack-reconfiguration patent (verified); it is weaker art for the hive than WO 2023/064777 A1 and US 2013/0020998 A1.

## Open to improve
See the last section of SAFE-SUMMARY and the final report: bench tests (getter texture gain, valve leak-by, dock overhead, MLI degradation, LED leak transmittance, sensor d/f/common-cause, perforated-strip fatigue, cup-guide dynamics), paid FTO, CFD for the neck, real numbers for TS-M01 / aerographite, and the OK on sealed choices.
"""
open(RUN+'RESULTS-.md','w').write(res)
print(len(res))

# ---------------- PRIOR-ART ----------------
pa="""# PRIOR-ART CLAIM-BY-CLAIM SCREEN —  (free web screen; NOT a paid FTO; nothing filed)
Verdicts: holds = no close single reference found; combination-only = elements known, the combination not found in one reference; anticipated = one reference shows the element. Links were taken from public search results this turn (Nov 28, 2026); 2026 application numbers come from the search index, so verify every id before relying on it.

| # | Element | Closest named art (id / link) | Element-by-element | Verdict |
|---|---|---|---|---|
| 1a | PICK-1 zoned getter: smooth near the ion, rough/hex-comb far wall | CN109082636A (laser-etch zigzag grooves then sputtered NEG film) https://eureka.patsnap.com/patent-CN109082636A ; doi 10.1088/1748-0221/17/08/ (Ti-Zr-V on laser-etched Cu, activates 180 C) ; doi 10.1002/admi.202201671 (rough NEG on laser-structured Cu, 250 C) ; CERN US 6,468,043 B1 https://patents.google.com/patent/US6468043B1 | rough/textured NEG film known incl. laser-etched; zoning smooth-near-ion vs rough-far-wall inside a qubit capsule not found | laser-textured NEG anticipated as an element; zoned hybrid combination-only |
| 1b | P tier hex-comb relief + NEG | US 8,846,551 B2 (ultrafast laser texturing of surfaces) https://patents.google.com/patent/US8846551B2/en ; CN109082636A | texturing known | anticipated element |
| 2a | PICK-2 valve closes one segment on fault | US 11,882,678 (redundant shut-off ball valves, rack manifolds) https://exa.ai/library/legal/patent/vmmyj7h9c6s ; US 2025/0311172 A1 (per-node electronically closed valves isolate a leaking tray) https://www.patents-review.com/a/20250311172-liquid-cooling-system-flow-control-based-per-node-valves.html ; US 2026/0092749 A1 (leak-triggered automated disconnect) ; US 2026/0343786 A1 (CDU solenoid shut-off) | fault-isolation valves and two valves in series are known | anticipated element |
| 2b | open narrow neck between capsule segments carrying shared coolant AND the light/data link | Intel EMIB US 8,064,224 B2 https://patents.google.com/patent/US8064224B2 ; US 5,178,191 ; US 11,812,587 (sealed chassis modules share a two-phase condenser, blind-mate) https://exa.ai/library/legal/patent/qpdfq9f9cb7 ; Patsnap modular pipeline cooling (fluid connector between hollow sections) | modular shared coolant known; neck that also carries the compute link between capsule segments not found | holds on free screen (LOW; paid search) |
| 3 | PICK-3 docked mini-racks into one unit | US 2026/0313860 A1 (modular liquid-cooled rack, hot-swap) https://exa.ai/library/legal/patent/d6g53njdb4c ; US 2021/0307208 A1 (blind-mate liquid cooling) ; US 11,672,099 ; US 11,812,587 ; IBM US 2009/0086428 A1 https://www.freepatentsonline.com/y2009/0086428.html | docking to shared manifold with isolation known; with the gap-as-channel capsule racks not found | docking anticipated; combination-only here |
| 4 | PICK-4 both-ends-only MLI / extra jacket tiers | US 4,819,450 (MLI + end rings, cryostat) https://patents.google.com/patent/US4819450A/en ; US 4,694,663 ; US 2024/0379257 A1 (superconducting shield for ion trap) https://patentsdb.com/patent/US2024379257A1 | MLI, ends, extra shields known; ion-trap capsule with tiers not found together | combination-only |
| 5a | PICK-5 air-gap Mode C light-tight case + diode IN | US 6,987,461 (Lockheed, optical emanations from LEDs) https://www.freepatentsonline.com/6987461.html ; US 12,452,280 (detecting optical-channel leaks) ; Waterfall US 7,649,452 B2 ; Jones EVT06 data diode paper https://www.usenix.org/legacy/events/evt06/tech/full_papers/jones/jones_html/ ; Guri arXiv 1706.01140 | all parts known | anticipated (mode only) |
| 5b | smaller per-module cans | ordinary EMI/light shield cans | known | anticipated (option) |
| 6 | PICK-6 fused amber vote, more sensors | CN110911772A (3-level multi-sensor coupling) https://patents.google.com/patent/CN110911772A/zh ; CN110398699A https://eureka.patsnap.com/patent-CN110398699A ; CN122815207A (multi-source fusion) ; CN121878470 (smoke, temp, gas, pressure, sound) ; US 9,203,122 ; US 12,416,514 ; Nexceris US 2018/0003685 A1 | multi-sensor voting/fusion for runaway warning known; prism sub-bands + tongue + the amber staging together not found | combination-only (element anticipated) |
| 7 | PICK-7 lean hive (pooled spares), tiers | WO 2023/064777 A1 (reconfigurable BESS) https://patents.google.com/patent/WO2023064777A1/en ; US 2013/0020998 A1 (spare cell swapped in by MOSFET virtual connection) ; US 12,754,252 B2 (VERIFIED: Volvo Truck, granted Oct 6, 2026; state-of-health-based pack replacement/reconfiguration; not a pooled-spare hive) https://exa.ai/library/legal/patent/vl7v2zd3p4q | spare swap and pack reconfiguration known; pooled spares across packs tied to the superunit/superlink not found | combination-only |
| 8a | PICK-8 hexagonal flat core | US 12,040,500 (conformable pack, hexagonal cell array in flexible shell with slits/perforations) https://exa.ai/library/legal/patent/2g6d03220dk ; EP3799148B1 ; CN107658393A | hex arrays and perforated flexible shells known | anticipated element |
| 8b | breathable flex edges, solid where sealed | US 12,744,279 (perforated struts vent path) ; Hanon US 11,024,901 ; US 2022/0311087 A1 | venting/perforation known; per-zone rule (breathe only where air-cooled) not found | combination-only |
| 9 | HCUPRIC1 cups held by a continuous guide, ricochet, light-only split | US 3,937,147 (nested capsules on monorail) https://patents.justia.com/patent/3937147 ; US 6,374,746 B1 (platooned capsules) https://patents.google.com/patent/US6374746B1/en ; US 4,289,429 (pipeline capsules) | nesting, platooning, guided capsules known; carriers stacked in neighbours' cups AND held by a guide with ricochet boosts not found | holds on free screen (LOW; concept-level) |
| 10 | HPOLSTACK1 polarization stacking | AvicenaTech US 11,815,712 https://exa.ai/library/legal/patent/wt1hmv9nq0w (PDM, multi-layer planar waveguides) ; GlobalFoundries US 10,429,581 https://pubchem.ncbi.nlm.nih.gov/patent/US-10429581-B1 (stacked waveguide polarization splitter) | PDM and stacked polarization splitting known | anticipated element (mode) |
| 11 | HDIODE1 diodes / ideal diode OR-ing in hive, docks | US 2018/0287398 A1 (batteries each in series with a diode to a shared bus) https://patentsdb.com/patent/US2018287398A1 ; US 11,777,334 (diodes + cross-tie ring bus) https://patents.us/US11777334 ; US 2026/0246122 A1 | diode OR-ing known | anticipated element; combination-only in hive+dock |
| 12a | PCM sleeve with sodium acetate + carbon (the TS-M06) | Honeywell US 8,016,022 (PCM capsule, carbon-fibre honeycomb) https://www.freepatentsonline.com/8016022.html ; US 12,669,292 (PCM heat exchanger, CF shell) ; CN101805591A (hydrated salt + expanded graphite) ; CN121379534 (sodium acetate trihydrate + carbon nanofiber) | PCM + carbon known | combination-only |
| 12b | the AlN + 20 % Cu pillars | CN104064478B | known | anticipated (usable only inside the combinations) |
| 13 | making methods (laser, printing, casting, lamination, CVD) | generic manufacturing art | public | PUBLIC; only the applications count |

Paid FTO and claim drafting are for counsel (counsel). Nothing was filed or sent.
"""
open(RUN+'PRIOR-ART-CLAIM-SCREEN-.md','w').write(pa)

# ---------------- INCLUSION MATRIX ----------------
words_rows=[
('PICK--1 zoned getter texture','"1. Yes" () on SC--1',', Nov 27-28 2026','p1_zoned_getter_tiers_','.test_p1','the (picked)','no','none'),
('PICK--2 valved sausage neck','"2. Yes 5. Yes"','','p2_valved_neck_tiers_','.test_p2_valve_helps','the (picked)','valves known','none'),
('PICK--3 docked mini-racks','"3. Yes" + "Have the best n other option tiers" (, same as num4)','','p3_docked_miniracks_tiers_','.test_p3_dock_between','the (picked)','docking known','none'),
('PICK--4 both-ends MLI','"."','','p4_both_ends_mli_tiers_','.test_p4_mli_order','the (picked)','MLI known','none'),
('PICK--5 air-gap Mode C','"5. Yes" + "."',' / ','p5_airgap_modeC_small_tiers_','.test_p5_leak_and_small','the (picked)','air gap known','label fix: old "Mode C light-tight shielded case" -> the words "no light case"; smaller versions added'),
('PICK--6 fused amber vote','"."','','p6_vote_more_sensors_','.test_p6_vote_monotone_then_floor','the (picked)','voting known','none'),
('PICK--7 lean hive','"."','','p7_lean_hive_tiers_','.test_p7_*','the (picked)','pooled spares partly known','none'),
('PICK--8 rigid core + flex edges','"."','','p8_rigid_core_flex_edges_','.test_p8_hex_best_and_breathe','the (picked)','hex/perforation known','none'),
('HA8-MATS1 all mats + mine + hybrids + combos','""','','materials_sweep_','.test_materials_open_not_invented','the','public data','none'),
('HCUPRIC1 cup + ricochet-path hybrid','"."','','cup_ricochet_path_hybrid_','.test_cup_ricochet','the','nearby art','pick-4 wording fix: old "path/polar stacking" -> confirmed "polar car cup stacking" ("I meant the cup like you thought")'),
('HPOLSTACK1 polarization stacking','""','','polarization_stack_','.test_polarization_new_mode_not_overunity','the','PDM known','checked: never used as stacking; used only as reverse polar / fins / gates / eye'),
('HAIRSMALL1 smaller ."','','p5_airgap_modeC_small_tiers_','.test_p5_leak_and_small','the','shield cans known','none'),
('HDIODE1 diodes where better','"."','','diodes_everywhere_','.test_diodes','the','diodes known','none'),
('HA8-TIERS1 / HA8-MORE1 / HA8-SHAPE1 / HA8-BREATH1','see rows above ( extras)','','p3,p4,p7 / p6 / p8','.*','the','-','none'),
('HFULLLOOP1 full loop all filed + unfiled','"."','','adopt8_everywhere_ + combine pass B (2,209 items, 4,877,472 pairs)','.test_everywhere_and_sealed','the','-','none'),
('HMATMAKE1 + HMM-01..17 mats making','""','','materials_making_matrix_','.test_making_matrix','the (existing pieces #282, #30, ,  as nodes)','public methods','none'),
(' /  / ','"This is awesome 😃" / "" / "I gave thumbs up 👍 🙌"',', , ','-','-','chat only','-','none'),
]
side_n=lambda k: sides.get(k,{}).get('nonzero_partners','-')
key_for={'PICK--1':'PICK--1','PICK--2':'PICK--2','PICK--3':'PICK--3','PICK--4':'PICK--4','PICK--5':'PICK--5','PICK--6':'PICK--6','PICK--7':'PICK--7','PICK--8':'PICK--8'}
im='# INCLUSION MATRIX — \nVerbatim inclusion audit: every one of the %s messages in the words log (day one through ) was checked (INCLUSION-PER-MESSAGE-.json); the new ones are below.\n\n| Idea | The verbatim words | Earliest id and date | Where included (sim) | Test | Status | PUBLIC flag | Wording fixes |\n|---|---|---|---|---|---|---|---|\n'%format(rU['msgs'],',')
for r in words_rows: im+='| '+' | '.join(r)+' |\n'
im+='\n## Key participation (nonzero partners in the full combine)\n| Key | Source | In combine | Nonzero partners |\n|---|---|---|---|\n'
for k,v in sides.items: im+='| %s | - | yes | %s |\n'%(k,v['nonzero_partners'])
im+='\nDropped from knobs because now PICKs: CHOICE--1..8. New sealed keys: CHOICE--1..8 (sealed/ only), SEAL-MIL-, SEAL-AIRGAPC- (named only).\n'
open(RUN+'INCLUSION-MATRIX-.md','w').write(im)

# ---------------- SIM COVERAGE ----------------
newsims=[x['function'] for x in json.load(open(G+'STEP4-SIM-LIBRARY/REGISTRY.json'))['sims'] if x.get('added','').startswith('')]
sc=f"""# SIM COVERAGE — 
- Registry: {nsims} sims (+{len(newsims)} this turn). Ran OK: {nsU['ran_ok']}. Errors: {len(nsU['errors'])}. needs_sim = {nsU['needs_sim']} (pass A {nsA['needs_sim']}, pass B {nsU['needs_sim']}); unserved new keys 0; picks unserved 0 (36 picks incl. PICK--1..8); skipped 0; missing 0.
- Tests: {tests} (class : 15 tests).
- New sims (each with worst / mid / best and C/M/P tiers where asked), key -> sim:
""" + '\n'.join('  - %s'%f for f in newsims) + """
- Gaps found and added this run: tier tables for picks 3, 4, 7; vote-size sweep (pick 6); tile-shape and perforation model (pick 8); cup+ricochet hybrid; polarization stacking; diodes map; materials sweep; materials-making matrix; the neck-valve fault model (pick 2).
- Bench tests flagged: getter texture gain and smooth-zone fraction; valve leak-by and actuation; dock overhead; MLI real degradation; case light transmittance; sensor detection / false-alarm / common-cause; perforated-strip fatigue (stress concentration ~3x); cup-guide dynamics (wall angle, restitution); PDM crosstalk; diode losses; TS-M01 / aerographite values (OPEN).
"""
open(RUN+'SIM-COVERAGE-.md','w').write(sc)

# ---------------- NO MISSES ----------------
ids=['','','','','','','']
nm="""# NO-MISSES —  (the words since day one: ideas and instructions)
Counts: messages checked %s; mean coverage %s; flagged %s (the same 38 as : older chat / non-invention rows, listed in FLAGGED-MESSAGES-.json); new this run: 7 messages (-). Of the 7: ideas / instructions found 11, already correct 0, fixed mismatches 1 (pick-4 wording), newly added 11, question or chat only 3 (, , ).

| The item (verbatim) | Where handled |
|---|---|
| "I meant the cup like you thought" | pick-4 = cup stacking confirmed; HNESTPACK1 / PICK--4 stand |
| "" | HCUPRIC1 + cup_ricochet_path_hybrid_ (separate from plain cup and plain light-only) |
| "Def need the no light case" | PICK--5, p5_airgap_modeC_small_tiers_ |
| "" | HAIRSMALL1, small-can numbers, decision rule |
| "" | HDIODE1, diodes_everywhere_ |
| "Send 8 choices now" | done in chat (8 choices SC--1..8); picked in  |
| "" | HPOLSTACK1; checked: never used as stacking |
|  1-8 (all Yes) + extras (tiers 3/4/7, more votes 6, best shape + breathable 8, all mats + mine + hybrids + combos) | PICK--1..8, HA8-* , materials_sweep_ |
|  /  thumbs,  "This is awesome" | chat only |
| "" | combine pass B, HFULLLOOP1, HMATMAKE1, HMM-01..17, materials_making_matrix_ |

Words log: - verbatim logged (9,618 -> %s lines). Header typos fixed twice with backups (nested parentheses broke the loader's header match; the words untouched).

## - words (verbatim copy from WORDS-MASTER.txt)
```
"""%(format(rU['msgs'],','),rU['mean_cov'],rU['flagged'],format(words,','))
txt=open('/workspace/legal/WORDS-MASTER.txt',encoding='utf-8').read
i=txt.index(''); nm+=txt[i:].strip+'\n```\n'
open(RUN+'NO-MISSES-.md','w').write(nm)

# ---------------- SKIPPED ----------------
sk=f"""# SKIPPED AND LOW-RANKED — 
- Skipped pairs: {rU['skipped']} of {rU['pairs_total']:,} (pass B); {rA['skipped']} of {rA['pairs_total']:,} (pass A). Low-ranked pairs cycled back in: {rU['lowq_cycled_back']:,}.
- Zero-score rows: {len(zero['zero_rows'])}, the same intentional set as  (policy / business / unknown-pointer rows, plus INV289 for the no-over-unity guard).
- Lowest-ranked new knob: HA8-MATS1 (its tags are broad, so it ranks low but still has partners; top {cross['HA8-MATS1']['top'][0]}).
- Honest no-fits: diodes inside the ion trap and CPU logic (nothing gained beyond ESD); breathable edges on sealed/vacuum/immersed parts; cups-only holding above 0.35-0.71 g without a guide; getter texture near the ion (patch potentials); accelerator ion implant as an in-box step (outside facility only); obsidian-sharp edges for the new picks (score 0-1).
- Not run: paid FTO, CFD for the neck, any bench test.
"""
open(RUN+'SKIPPED-AND-LOW-RANKED-.md','w').write(sk)

# ---------------- SAFE SUMMARY ----------------
ss=f"""# SAFE SUMMARY —  (outward-safe; no secret, nuclear or military content)
the project adopted eight more options as the, added the extensions, and had them modeled against all the other inventions in a full combine loop that also covers the materials-making ideas.
- **Getter wall (qubit capsule):** a zoned wall (smooth near the active area, textured far away) pumps about {p1['tiers']['M']/p1['tiers']['C']:.1f}x more gas than a smooth wall, and a hex-comb version about {p1['tiers']['P']/p1['tiers']['C']:.1f}x (assumed texture gains).
- **GPU capsule chain:** a latch at each narrow neck cuts the capacity lost to a leak from about {r2['C open neck no valve']} % to about {r2['M one latch']} % (assumed fault rates); two latches with a vote about {r2['P two latches + vote']} %.
- **Racks / insulation / spares:** docked mini-racks cost {m3['docked M']} % overhead (vs {m3['all-one-unit']} % one unit, {m3['mini-rack per thing']} % one each) and isolate faults; an extra both-ends jacket layer cuts radiated heat to {p4['tiers']['C']}, a full layer to {p4['tiers']['M']}, ten-layer MLI to about {p4['tiers']['P']} (vs 0.5); pooled spare modules beat local ones at the same spare count.
- **Battery warning:** more sensors help up to about 4-5 independent methods; extra sensors of the same kind add nothing.
- **Flat tiles:** hexagons give the least seam length; breathable (perforated) flex edges bend easier but only suit air-cooled, unsealed parts.
- **Light-tight case with a one-way data diode:** locked in, with smaller per-module versions as an option.
- **New modes:** a cup-stacking + guide-rail + ricochet hybrid; polarization stacking (new to the record, known in the art); diodes where they help (6 of 10 places).
- **Materials:** a sweep over public and the materials and a materials-making matrix ({mm['mid']} natural fits of {mm['worst']} scored cells).

All results are free-screen estimates with assumed inputs; nothing was filed, sent or paid.

## Still open to improve
Bench tests (see SIM-COVERAGE); paid search on the open sausage-neck chain and the cup-guide hybrid; real property data for the TS-M01 and aerographite; the decision on the 8 new sealed choices; confirming that "" means #261.
"""
open(RUN+'SAFE-SUMMARY-.md','w').write(ss)
print('docs ok')

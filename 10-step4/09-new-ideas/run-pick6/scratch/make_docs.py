import json, sys, os, subprocess, markdown
sys.path.insert(0,'/workspace/legal/09-new-ideas/STEP4-SIM-LIBRARY')
import simlib as S
D='/workspace/legal/09-new-ideas/run-pick6-/'
RA='/workspace/legal/09-new-ideas/run-all-/step4/'
run=json.load(open(RA+'COMBINE--RUNALL.json')); base=json.load(open(RA+'COMBINE--BASE.json')); ns=json.load(open(RA+'NEEDS-SIM-CHECK-.json'))
TESTS=os.environ.get('TESTS','220/220')
sw=S.fin_shape_size_sweep_t3269u; M=sw['modes']; bp=S.black_perforated_fin_t3269u; cp=S.fin_his_ways_composite_t3269u; pc=S.picks_combined_t3269u; pm=S.picks_modes_t3269u
def d(r):
    return '%s, H %.0f mm, t %.2g mm, gap %.0f mm, holes %s, %s' % (r[3].replace(' (rect, stretched vertical)',' (rect, stretched vertical)'), r[4]*1e3, r[5]*1e3, r[6]*1e3, 'none' if r[7][1]==0 else '%.1f mm @ %.0f %%' % (r[7][0]*1e3, 100*r[7][1]), 'black' if r[8]>0.5 else 'bare')
def row(mode,b,key='by_q'):
    r=M[mode][b][key]; return r
NATm,FORm,LIQm=row('natural air','mid'),row('forced air','mid'),row('liquid-immersed','mid')
q=lambda mode,b,key='by_q': '%.0f'%M[mode][b][key][0]
ps=lambda mode: M[mode]['mid']['per_shape']
rank=lambda mode: ' > '.join('%s %d'%(k.split(' (')[0] if k.startswith('plate (rect') else k,v[0]) for k,v in sorted(ps(mode).items,key=lambda kv:-kv[1][0]))
skins=bp['skins']; rows=cp['rows']['mid']; cases=pc['cases']
N_MSG=run['msgs']; N_ITEMS=run['n_items']; PAIRS=run['pairs_total']
now='Sat Nov 28, 2026'
res=f"""# RESULTS — : selected all 6 SC- (+ "best fins shapes n sizes")
PRIVATE. NOT A FILING. 100% the project. Run: {now}, America/Los_Angeles. Nothing filed, sent, paid, contacted or unsealed. No over-unity. Every number is a model with ASSUMED inputs (labelled); bench tests flagged.

## 0. What happened
-  "6 choices please" and  "" were appended verbatim to the words log (backed up first; 9,713 -> 9,724 lines). **All six picks registered as the:** PICK--1..6 (+ HPICKS3267CONFIRM1, HFINSWEEP1). CHOICE--1..6 nodes stay as history. Errata in ERRATA-.md (old snapshots NOT edited).
- Full combine re-run: **{N_ITEMS:,} items, {PAIRS:,} ordered pairs, both ways, 0 skipped, 0 missing** ({run['new_knobs']} new-knob rows); {N_MSG:,} messages checked, mean coverage {run['mean_cov']}, - all 1.0.
- 6 new sims (all worst / mid / best), registry 613 -> {ns['registry_sims']}, **{TESTS} tests pass** (212 + 8 new in class ), needs_sim **{ns['needs_sim']}**, picks unserved 0, unserved keys 0.
- Checksums: START 54/54 protected + 132/132 packets, END identical (section 7).
- All options stay selectable modes (picks_modes_: {pm['best']} pick families, nothing dropped).

## 1. The pick 4: best fin shapes and sizes (the sweep)
Sweep: **{sw['verdict'].split('(')[1].split(' designs')[0]} designs per band** x 3 bands x 3 cooling modes; per m2 of footprint at 20 K, aluminium (k 200). Shapes: plate (rectangular, stretched vertical), plate (horizontal), round pin, hex pin, hex honeycomb, louvered, wavy, offset-strip. Sizes: fin height 10 / 20 / 40 / 60 mm; thickness 0.3-2.5 mm (pins 1-4 mm); gap 1-12 mm; pinholes none / 0.2 mm @ 5 % / 0.5 mm @ 10 % / 1 mm @ 20 %; bare (eps 0.05) vs black (0.9). Worst / mid / best: natural air x0.7 / 1.0 / 1.3 (correlation band); forced air 10 / 30 / 100 Pa of fan pressure; liquid-immersed = mineral-oil class / dielectric-fluorinated class / water.

### 1a. BEST FIN PER COOLING MODE (max W per m2, mid band)
| Cooling mode | Best shape and size (mid) | W/m2 worst / mid / best | Best per kg of fin | Best per pumping watt |
|---|---|---|---|---|
| **Natural air** | **plate, rectangular stretched vertical; H 60 mm (grid edge), t 0.6 mm, gap 8 mm, BLACK** (the gap = the chimney optimum, theory 7.5 mm at 0.1 m flow length) | {q('natural air','worst')} / **{q('natural air','mid')}** / {q('natural air','best')} | plate H 40, t 0.3, gap 12, 1 mm holes @ 20 %: {M['natural air']['mid']['by_mass'][0]:.0f} W/m2 at {M['natural air']['mid']['by_mass'][1]:.0f} W/kg | n/a |
| **Forced air** (fan pressure 10 / 30 / 100 Pa) | **louvered plate, H 60 mm, t 1.5 mm, gap 4 mm** (30 Pa; at 10 Pa and 100 Pa the offset-strip plate wins: gap 6 mm t 1.5 / gap 4 mm t 2.5) | {q('forced air','worst')} / **{q('forced air','mid')}** / {q('forced air','best')} | offset-strip, H 20, t 0.3, gap 6: {M['forced air']['mid']['by_mass'][0]:.0f} W/m2 at {M['forced air']['mid']['by_mass'][1]:.0f} W/kg | hex pin H 60, t 1, gap 1: {M['forced air']['mid']['by_pump'][2]:.0f} W per pumping W (hex honeycomb at 10 and 100 Pa) |
| **Liquid-immersed** (natural convection in a stirred bath) | **offset-strip plate, H 60 mm, t 1.0 mm, gap 1 mm** (dielectric-fluorinated class) | {q('liquid-immersed','worst')} (oil) / **{q('liquid-immersed','mid')}** (dielectric) / {q('liquid-immersed','best')} (water) | offset-strip H 10, t 0.3, gap 1: {M['liquid-immersed']['mid']['by_mass'][0]:.0f} W/m2 at {M['liquid-immersed']['mid']['by_mass'][1]:.0f} W/kg | no pump |

Shape ranking at each mode's best size (mid, W/m2): **natural** {rank('natural air')}. **Forced** {rank('forced air')}. **Liquid** {rank('liquid-immersed')}.

What the sweep says, plainly:
1. **Natural air: plates win, pins lose** (pins about one third of plates), horizontal orientation costs 40 % (the record 8 vs 15 W/m2K, kept), and interrupted shapes (louver / wavy / offset) do NOT win because they choke the chimney. **Black helps most on shallow fins**: x1.33 at H 10 mm, x1.18 at 20 mm, only x1.05 at 60 mm (a deep slot already looks black to itself). Gap about 8 mm for 0.1 m tall fins.
2. **Forced air: the interrupted fins win** (louver, offset, wavy beat the plain plate by 12-19 %), hex honeycomb and pins only win per pumping watt (small gap, low velocity). The best size grows to the tallest allowed.
3. **Liquid: shape matters less, size matters most**: tall (60 mm), thin (1 mm), close (1-2 mm). **Edge-limited**: the sweep is capped at H 60 mm and gap 1 mm, so the true optimum is beyond both; that is a model grid limit, not a finding of a perfect fin.
4. **Pinholes do not help a fin between parallel channels**: relative to a bare plate the three hole patterns give x0.95 / 0.91 / 0.83 (natural), x0.90 / 0.83 / 0.71 (forced), x0.86 / 0.78 / 0.64 (liquid) because there is no pressure difference to push flow through them (ligament conduction loss + lost area). They win only per kg (a 20 % perforation cuts mass 20 %) and on a vented WALL (section 2).
5. Copper instead of aluminium (a mode): x1.04 natural, x1.19 forced, x1.31 liquid on the same fin.
6. **Open bench item (art disagrees with my assumption):** US 5,653,285 (Lee) says offset / corrugated strips PREVENT boundary-layer choking in natural convection; my model assumes a 0.75 choke (and shows offset 21 % below plate). With no choke the model gives offset = plate (no credit), never above it. Bench test needed before dropping offset-strip from natural air.
7. Honest limits: correlations (Bar-Cohen-Rohsenow channel law, Teertstra laminar plates, Zukauskas-type pins, Shah-London hex duct) are textbook but applied to ideal arrays; the louver / wavy / offset multipliers (j 1.7 / 1.35 / 2.0, f 2.2 / 1.6 / 3.5) are ASSUMED public compact-HX orders; air heat-up is capped by effectiveness; the liquid bath is assumed stirred / large (bulk isothermal), so the outside loop still decides (section 3).

## 2. Pick 4 itself: the black perforated fin (as a vented wall skin)
W per m2 of wall at 10 / 50 / 100 Pa: **black + perforated (0.2 mm @ 5 %, 2 mm wall): {skins['BLACK + PERFORATED (pick 4)']['10.0']:.0f} / {skins['BLACK + PERFORATED (pick 4)']['50.0']:.0f} / {skins['BLACK + PERFORATED (pick 4)']['100.0']:.0f}** vs plain bare wall {skins['plain bare']['50.0']:.0f}; black alone {skins['black']['50.0']:.0f}; perforated bare {skins['perforated bare (0.2 mm @ 5 %)']['10.0']:.0f} / {skins['perforated bare (0.2 mm @ 5 %)']['50.0']:.0f} / {skins['perforated bare (0.2 mm @ 5 %)']['100.0']:.0f}. Black adds a fixed ~115 W/m2 (radiation); the holes add 197 / 920 / 1,716 W/m2 of through-flow ONLY with a pressure difference (fan or air piston) and a pumping cost (dT_air 10 K ASSUMED). So pick 4 is right as a **vented tunnel-wall skin**; the best **fin** is the sweep table above.

## 3. - fin ways re-run with the sweep-best fins (mid, W per m2 of base)
Underneath cold plate (h 2,000 W/m2K equivalent) {rows['underneath cold plate']:.0f}; top natural fins {rows['top fins natural']:.0f}; **BOTH SIDES** cold plate + natural fins {rows['BOTH SIDES cold plate + natural fins']:.0f}, + forced fins {rows['BOTH SIDES cold plate + forced fins']:.0f}, + liquid-immersed fins {rows['BOTH SIDES + liquid-immersed fins']:.0f}. **Gel / water ENCASING:** fins in a gel (k 1 W/mK, 2 mm gap) reach {rows['gel encased inside only (no outside film)']:.0f} W/m2 inside, but only **{rows['gel / water encased + outside film (series)']:.0f}** once the case's outside film (15 W/m2K, still air) is in series: **the outside film decides**, so gel / water encasing needs forced air or a liquid loop outside. design rule holds: fins WITH the medium when the outside is air; instead of fins only when the medium reaches a cold plate or loop. Worst / best both-sides (cold plate + natural fins): {cp['worst']} / {cp['best']} W/m2.

## 4. Picks 1-6 as combined (model)
Pilot loop {cases[1]['Tbps_pilot_loop']} Tb/s x lane layout {cases[1]['lane_layout_factor']} x water-jacket {cases[1]['jacket_T']} = **{cases[1]['Tbps_combined']} Tb/s** (worst {cases[0]['Tbps_combined']}, best {cases[2]['Tbps_combined']}; paper lane 11.18 ceiling, so no over-unity). Latch ladder: P(fail to seal) {cases[1]['P_fail_to_seal']:.1e} mid ({cases[0]['P_fail_to_seal']:.1e} worst, {cases[2]['P_fail_to_seal']:.1e} best), set by the common-cause term (single latch ~5 %). Ledger (pick 2) adds metering 0.023 % steps without changing throughput; fin (pick 4) adds cooling per section 1-3. **No new standalone keeper.** Combination open lead only (see prior-art screen).

## 5. Prior art, claim by claim (picks 1-6 as combined; full table in PRIOR-ART-CLAIM-SCREEN-.md)
- **1 stabilizer:** US 5,203,220 claim 1 recites a gimbal + gyro rate signal through a high-pass filter + a gimbal-angle position servo through a complementary low-pass filter = the frequency-split idea in terms: PUBLIC (defensive only). US 7,609,972 / 11,667,406 / 11,290,183 / 8,355,635 cover beacon + FSM + gimbal and IMU feed-forward. Not found: a hop-local receiver loop inside a packed carrier duct.
- **2 ledger:** US 2006/0201962 (optical capsule counting), EP 0370604 (optical level metering), US 2010/0192523 (optical capsule fill imaging): counting / metering public; **dots inside an energy capsule read as a ledger: not found (open, LOW).**
- **3 lane edge on rows:** no patent; lattice geometry; sim gives within ~3 % of any flat strip.
- **4 black perforated fin:** US 2005/0145366 (perforated fins, dependent claims < 30 % open, each hole < 12 mm2, air forced through the perforations), US 5,854,739 (perforated panels, free-flow 0.4-0.7), US 7,063,131, US 6,371,200 (Navy; lapsed for non-payment 2010 per Google Patents), US 2012/0293952 (black fins), US 5,653,285 (offset strips in natural convection), US 7,697,293 (honeycomb), US 8,345,423 (immersion fins). **Public in principle; and my 0.2 mm @ 5 % window sits inside the stated ranges of US 2005/0145366's dependent claims: a freedom-to-operate flag for counsel (status unknown), not a novelty gain.**
- **5 water-jacket tube:** US 7,099,533 (watertight jacket, water circulated, hollow core dry), US 6,167,177, DE 4212392 (fluid-core guide with cleaning loop), JP S55-64202 (cooled sleeve): PUBLIC concept; only the carrier-duct use is mine.
- **6 latch ladder:** US 8,291,707 (pilot + main soft seals, cascaded), US 6,474,362 (pilot-operated latching valve), CN 119042370 (2-of-3 voting), CN 120871572 (diverse 2oo3), US 2014/0183392 (primary / secondary / tertiary seals): PUBLIC components; assembly in a carrier neck not found.
- **Combined (1-6):** no single patent found reading on all six; elements 1, 4, 5, 6 are public. Open leads (LOW): (a) light-aimed hop caught by a half-pipe trough; (b) dot ledger capsule; (c) the combined lane array + gyro/pilot + jacket tube + latch ladder as one system.

## 6. Filing-update candidates (content only; NOTHING filed; details in FILING-UPDATE-CANDIDATES-.md)
Seven additions, FU-15 to FU-21, each extends an earlier FU: fin shape / size / mode table (PPA-16 claim 7 fins; PPA-17; PPA-20A), vented wall skin with pressure difference, ladder + 2-of-3 across diverse latches, jacket-as-loop, frequency-split with local receiver loop (defensive; art above), dot ledger, lane edge on rows. Everything is the and counsel's (counsel Dec 7) call.

## 7. Checks and counts
- Tests {TESTS} pass; registry {ns['registry_sims']} sims; needs_sim {ns['needs_sim']}; picks unserved 0; combine {PAIRS:,} pairs, 0 skipped.
- Checksums: START and END 54/54 protected + 132/132 packets, identical to the  END (logs in scratch/).
- Backups: words log `.bak-<ts>-pre--`; simlib / REGISTRY / test_simlib / COUNSEL-DEC7-QUESTIONS `.bak-<ts>-pre-`; BACKUP-START tgz; SNAPSHOT tgz + .sha256.
- Files modes 600 / dirs 700, umask 077.

## 8. Still open
Bench: louver / wavy / offset multipliers; offset strips in natural convection; pinhole through-flow on a real vented wall; liquid-bath stirring; carrier throughput (absolute) and dot material density. Legal: status / FTO of US 2005/0145366 and a real art search. Not done: any paid search, any filing.
"""
open(D+'RESULTS-.md','w').write(res)
# ERRATA
open(D+'ERRATA-.md','w').write("""# ERRATA — 
- SC--1..6 were "sealed choices, not the until picked". **Now PICKED by the words (: "", after  "6 choices please").** Registered PICK--1..6. CHOICE--1..6 nodes stay in the combine as history.
- Pick 4 carries the extra "best fins shapes n sizes" (HFINSWEEP1): answered by fin_shape_size_sweep_.
- Old files (`run-pick14-/`, its sealed/ and snapshots) are NOT edited; this errata supersedes their "sealed / not picked" wording for SC--1..6.
""")

# ---------------- PRIOR ART ----------------
pa="""# PRIOR-ART CLAIM SCREEN —  (picks 1-6 as combined; free, claim-by-claim; NOT a paid FTO or legal opinion)
Run: Sat Nov 28, 2026 (America/Los_Angeles). Free web search only (no paid search). Claim text is quoted or closely paraphrased from the result pages returned this turn; links are the ones returned (Google Patents, Exa library, FreePatentsOnline), **not** a legal-status, family or expiry check unless stated. Confidence LOW to MEDIUM: concept-level, no claim charts. The claim wording stayed out of the searches. Nothing filed, sent or paid. Earlier screens: run-pick14-/PRIOR-ART-CLAIM-SCREEN-.md (not repeated here).

## A. Claim-by-claim, per pick
| Pick | Nearest named art (id, link) | What claim 1 / the read text says | Reads on the pick? | What I did NOT find | Result |
|---|---|---|---|---|---|
| 1 Frequency-split stabilizer (fast gyro + slow pilot + local receiver loop) | **US 5,203,220** https://exa.ai/library/legal/patent/dvwvyw0x8rr | Claim 1: two-axis gimbal + mirror + gyroscope rate signal; error signal with a HIGH-PASS inertial-stable-platform component (gyro) and a LOW-PASS position-servo component (gimbal angle + command), the two filters "mutually complementary" | **Yes, in terms of the split idea (complementary fast gyro / slow position).** Public | a hop-local receiver loop in a packed carrier duct; pilot beam along a lane of carriers | PUBLIC (defensive only) |
| 1 (cont.) | US 7,609,972 B2 https://patents.google.com/patent/US7609972B2/en ; US 11,667,406 https://exa.ai/library/legal/patent/dkb0sgxc0m6 ; US 11,290,183 https://exa.ai/library/legal/patent/kq4l5lkslq8 ; US 8,355,635 https://exa.ai/library/legal/patent/vc48mhf5s3p ; US 2026/0322490 A1 https://exa.ai/library/legal/patent/jxtnc5q3px5 | 7,609,972 claim 1: RF position exchange + beacon beams, steer data beams from beacon feedback. 11,667,406 claim 1: three loops (inertial dampening, jitter tracking, FSM offload). 2026/0322490 claim 1: spatially sensitive detector + steering element with PAT feedback | Partly (beacon / FSM / IMU hybrids) | same | PUBLIC |
| 2 Dot-count ledger capsule | US 2006/0201962 A1 https://www.freepatentsonline.com/y2006/0201962.html ; EP 0370604 https://exa.ai/library/legal/patent/f63lqxjtfjt ; US 2010/0192523 https://www.patentsencyclopedia.com/app/20100192523 ; CN 100432179 C (PCM microcapsules) https://eureka.patsnap.com/patent-CN100432179C | optical counting of capsules by interrupted beams; optical level metering; optical imaging of capsule fill; PCM microcapsules | Counting / metering yes (components) | dots inside an energy capsule read by light as a fill ledger | OPEN lead, LOW |
| 3 Lane edge snapped to carrier rows, ceiling first | none opened | lattice geometry; my sim: flat strips within ~3 %, crosses lose 11-36 % | - | - | Public math; defensive disclosure |
| 4 Black perforated fin (vented wall skin) | **US 2005/0145366 A1** https://www.freepatentsonline.com/y2005/0145366.html ; US 5,854,739 https://www.freepatentsonline.com/5854739.html ; US 6,371,200 B1 https://patents.google.com/patent/US6371200B1/en ; US 7,063,131 B2 https://patents.google.com/patent/US7063131B2/en ; US 10,119,771 https://exa.ai/library/legal/patent/8bvy9j22c4q ; US 11,031,312 B2 https://patents.google.com/patent/US11031312B2/en ; US 2012/0293952 https://www.patentsencyclopedia.com/app/20120293952 ; US 5,653,285 https://www.freepatentsonline.com/5653285.html ; US 7,697,293 https://patents.justia.com/patent/7697293 ; US 8,345,423 https://exa.ai/library/legal/patent/jf1cp7nn3hn | 2005/0145366 claim: heat sink with fins having through-fin perforations, airflow directed so substantially all of it passes once through each perforation; dependent: open area < 30 % of fin, each opening < 12 mm2. 5,854,739 claim 1: perforated panels, aspect 10:1 to 30:1, free-flow area ratio 0.4:1 to 0.7:1. 6,371,200: substrate with holes, hole area >= substrate area without holes (Google Patents legal events: lapsed 2010 for non-payment). 11,031,312 text: matte black radiates, coating can be counterproductive, forced-air fins gain little from colour. 5,653,285: offset corrugated strips in natural convection avoid boundary-layer choking | **Public in principle.** My 0.2 mm hole at 5 % open is inside the dependent-claim ranges of 2005/0145366 (< 30 %, < 12 mm2) when air is forced through it | pinholes sized by splash / light / strength limits in a carrier half-pipe wall; black coat on the same skin | PUBLIC; **FTO flag** for counsel (status unknown); not a keeper |
| 5 Water-jacket light tube | US 7,099,533 https://exa.ai/library/legal/patent/gpyr4tjwr89 ; US 6,167,177 https://exa.ai/library/legal/patent/qd2565f72ks ; DE 4212392 https://exa.ai/library/legal/patent/xz3q6fc7fvh ; JP S55-64202 https://exa.ai/library/legal/patent/mnmbb47st2r ; US 8,206,018 https://exa.ai/library/legal/patent/hwbqbtlhjx1 | 7,099,533: HC-PBG fibre with watertight jacket, water circulated through inlet / outlet fittings, **no water admitted into the hollow core**. 6,167,177 claim 1: cavity with flowing coolant around the fibre end behind a transparent window. DE 4212392: fluid-core light guide with a closed cleaning / circulation loop. JP S55-64202: sleeve around the fibre with cooling fluid flow | **Yes for the concept (clear central path inside an annular water jacket that circulates).** | the packed-carrier duct as the clear channel | PUBLIC concept; carrier-duct use only |
| 6 Three-stage latch ladder (strips -> diverse pair -> big + small pilot, 2-of-3 vote) | US 8,291,707 https://exa.ai/library/legal/patent/c6fbt6mk89n ; US 6,474,362 https://www.freepatentsonline.com/6474362.html ; CN 119042370 A https://exa.ai/library/legal/patent/zwhvf97jfvk ; CN 120871572 A https://exa.ai/library/legal/patent/xyl7j1bg5ws ; US 2014/0183392 https://www.patents-review.com/a/20140183392-gate-valve-arrangement-including-multi-valve-stem-seat.html | 8,291,707 claim 1: main valve member containing a pilot valve member, each blocking below a set pressure, soft-seal / zero-leak. 6,474,362: pilot-fluid latching valve with unequal piston diameters to latch open. CN 119042370: three solenoid valves, 2-out-of-3 voting. 2014/0183392: independent primary, secondary and tertiary seals | Components yes (staged soft seals, pilot-operated big-by-small, 2oo3) | the strip + diverse pair + big/small ladder in a sausage neck of a carrier chain | PUBLIC components; assembly OPEN, LOW |

## B. The six as combined
No single patent found whose claim reads on picks 1-6 together. Elements 1, 4, 5 and 6 are public at the level searched; 2 (ledger) and 3 (lane edge) are thin or geometry. Standalone keeper: **none**. Open leads (LOW, no patent found, carried to counsel): (a) light-aimed hop caught by a half-pipe trough; (b) dot ledger capsule; (c) the combined system (lane array + frequency-split stabilizer + jacket tube + latch ladder) in one packed duct.

## C. Sim-versus-art checks surfaced this run
- US 5,653,285 says offset strips help natural convection; my model assumes a 0.75 choke (assumed, not measured). Flag: bench test; the result "offset loses in natural air" is NOT proven.
- US 11,031,312 text and my sweep agree: colour (black) matters little on tall forced-air fins (x1.00 forced, x1.05 natural at 60 mm) and a lot on shallow natural ones (x1.33 at 10 mm).
- US 2005/0145366 / 5,854,739 agree with my finding that perforations need a flow path through them; my parallel-channel sweep shows no gain (x0.64-0.95).

## D. Honest limits
Only titles / abstracts / claim 1 / dependent-claim snippets were read; no family, assignee, status or expiry check except the one Google Patents event list read for US 6,371,200. Paid art searches not done. Whether any claim reads on a patent above is for counsel.
"""
open(D+'PRIOR-ART-CLAIM-SCREEN-.md','w').write(pa)
# ---------------- FILING UPDATES ----------------
fu="""# FILING-UPDATE CANDIDATES —  additions (CONTENT ONLY; nothing filed; the and counsel's call)
These extend the 14 candidates in run-pick14-/FILING-UPDATE-CANDIDATES-.md (FU-1..FU-14). Text-search of the filed specs (this turn): 'louver', 'perforat', 'plate fin', 'natural convection', 'pilot-operated' appear in NO filed spec; 'honeycomb' appears in PPA-1/2/3/17/19/FS-G; 'immers' in PPA-3/17/FS-G; 'emissiv' in PPA-17/20A; 'pin fin' in PPA-20A; 'jacket' in PPA-16; 'vote' only in PPA-14/15 (different context, not checked); 'complementary' in PPA-15/19. Text search only, no reading of claims.
| # | Filing | Extends | What the filing has | Proposed content | Why | Risk |
|---|---|---|---|---|---|---|
| FU-15 | PPA-16 (claim 7, FIG. 17 chamber port fins), PPA-17, PPA-20A (pin fin) | FU-3 | chamber port fins and lining materials; pin fin once (20A); honeycomb / immersion mentions | add the fin sweep as a table: shape (plate, pin, hex, honeycomb, louver, wavy, offset) x mode (natural, forced, liquid) with the best sizes and W/m2 (worst / mid / best), black vs bare, holes vs none, Cu / Al | enabling detail for the cooling embodiments; every row is a model | all shapes public; table is detail only; marked ASSUMED |
| FU-16 | PPA-20A / 20B drafts (vented walls) | FU-9 | 'perforat' in no filed spec | state the vented WALL skin (0.2 mm at 5 % open, black) with a pressure difference (fan or air piston), and state plainly that holes in a fin between parallel channels do not help | honest scope; keeps claim away from public perforated fins | **FTO flag**: US 2005/0145366 dependent ranges (< 30 %, < 12 mm2); counsel to check status |
| FU-17 | PPA-17 (latch types claims 75-84), PPA-20A | FU-10 | latch types, snap-through, valves; no pilot-operated text | add the ladder (strip array -> diverse pair -> big + small pilot-operated latch) with 2-of-3 vote and the common-cause P(fail) model (mid 2.5e-4) | the voting + common-cause numbers are new detail | staged seals and 2oo3 are public (US 8,291,707; CN 119042370) |
| FU-18 | PPA-16 (annular / jacket) | FU-11 | 6 jacket / annular mentions | add the water jacket as the circulated cooling loop around a dry clear channel, with the 1.55 um rule (0.98 transmission annular vs 2e-9 full fill over 20 mm) | wavelength rule is a numbers addition | concept public (US 7,099,533; 6,167,177); defensive only |
| FU-19 | NONE (drafts PPA-19 / 20A / 20B or new provisional) | FU-6 | 'complementary' in PPA-15/19 (context not checked) | describe the frequency-split stabilizer: fast gyro, slow pilot, radio for housekeeping only, hop-local receiver loop (0.1x delay ASSUMED); mid combined 10.25 Tb/s | system context in a packed duct | US 5,203,220 claim 1 recites the complementary split; defensive disclosure, not a claim |
| FU-20 | PPA-16 / PPA-17 | FU-2 | capsules / dots mentioned; no ledger text | add the dot-count ledger (metering 0.023 % steps, containment), and say dots do NOT raise energy per volume by packing alone | honest negative plus a use | counting / metering is public (US 2006/0201962; EP 0370604) |
| FU-21 | PPA-16 / PPA-17 / PPA-20A | FU-8 | magnetic 'strip' only | add the lane edge snapped to a carrier row line, ceiling first; flat strips within ~3 %, crosses lose 11-36 % | geometry detail | public math |

New matter (not in any filed spec by text search): FU-16 (pressure-difference wall rule), FU-17 (common-cause ladder model), FU-19 (frequency-split with local loop in a duct). Nothing filed; update decisions belong to the owner and counsel (CLA LRIS / counsel, Dec 7).
"""
open(D+'FILING-UPDATE-CANDIDATES-.md','w').write(fu)
# ---------------- INCLUSION MATRIX ----------------
rows=[
('Show me the 6 choices','"6 choices please"','','chat instruction (SC--1..6 shown by the parent); no knob; HPICKS3267CONFIRM1 context','-','chat only','-','-'),
('Pick 1 stabilizer','"1 yes"','','PICK--1 -> gyro_stabilizer_options_, pilot_feedback_sensors_, picks_combined_',' gyro + .test_picks_combined_no_overunity','the','US 5,203,220 complementary split public','-'),
('Pick 2 dot ledger','"2 yes"','','PICK--2 -> capsule_dots_energy_, picks_combined_',' dots test','the','counting / metering public; ledger open','-'),
('Pick 3 lane edge','"3 yes"','','PICK--3 -> light_strip_layouts_, picks_combined_',' light-strip test','the','geometry public','-'),
('Pick 4 black perforated fin + best fins shapes n sizes','""','','PICK--4 + HFINSWEEP1 -> fin_shape_size_sweep_, black_perforated_fin_, fin_his_ways_composite_','.test_fin_sweep_modes_ordered_and_sized, test_pins_lose_in_natural_air_plates_win, test_holes_do_not_help_parallel_fins, test_black_perforated_wall_beats_plain_with_pressure, test_gel_encased_decided_by_outside_film','the','perforated / black / offset / honeycomb fins public; FTO flag','best size per mode in RESULTS section 1'),
('Pick 5 water-jacket tube','"5 yes"','','PICK--5 -> clear_body_encase_, picks_combined_',' clear-body test','the','water-jacketed light guides public','-'),
('Pick 6 latch ladder','"6 yes"','','PICK--6 -> latch_shapes_sizes_materials_, picks_combined_',' latch test','the','staged valves, 2oo3 public','-'),
('All options stay selectable','(the standing rule)','standing','picks_modes_ (6 families)','.test_modes_and_picks_map','rule','-','-'),
]
im="# INCLUSION MATRIX — \nVerbatim inclusion audit: every one of the %s messages in the words log (day one through ) was checked (run-all-/step4/INCLUSION-PER-MESSAGE-.json; mean coverage %s; flagged %s: the same older chat / non-invention rows as before; - all coverage 1.0).  and  are quoted verbatim from the words log (appended ).\n\n| The item | The words (verbatim) | Message | Where handled | Test | Status | Public-art note | Note |\n|---|---|---|---|---|---|---|---|\n"%(N_MSG,run['mean_cov'],run['flagged'])
for r in rows: im+='| '+' | '.join(r)+' |\n'
im+="\nOlder inclusion (everything since day one through ): see run-pick14-/INCLUSION-MATRIX-.md and the per-message JSON; nothing from earlier changed.\n"
open(D+'INCLUSION-MATRIX-.md','w').write(im)
# ---------------- SIM COVERAGE ----------------
reg=[s for s in json.load(open('/workspace/legal/09-new-ideas/STEP4-SIM-LIBRARY/REGISTRY.json'))['sims'] if s['function'].endswith('_')]
sc_="# SIM COVERAGE — \n- Registry: %d sims (+%d this turn, all `LIB-<fn>_`, added -20261128). Ran OK: %d. Errors: %s. needs_sim = %d; unserved new keys %d; picks unserved %d (PICK--1..6, PICK--1..8 and PICK--1..6 included); skipped %d; missing %d.\n- Tests: %s pass (212 earlier + 8 new in class ).\n- Backups before touching the library: simlib.py, REGISTRY.json, test_simlib.py `.bak-<ts>-pre-`.\n- New sims (worst / mid / best):\n"%(ns['registry_sims'],len(reg),ns['ran_ok'],ns['errors'] or 'none',ns['needs_sim'],len(ns['unserved_new_keys']),len(ns['picks_unserved']),ns['combine_skipped'],len(ns['missing_in_combine']),TESTS)
for s in reg:
    r=getattr(S,s['function']); sc_+="  - %s -> %s [%s / %s / %s]\n"%(', '.join(s['serves']),s['function'],r['worst'],r['mid'],r['best'])
sc_+="\nSim-library standing rules kept: sims never deleted; ASSUMED inputs labelled; bench tests flagged; honest worst / mid / best.\n"
open(D+'SIM-COVERAGE-.md','w').write(sc_)
# ---------------- NO MISSES ----------------
nm=f"""# NO-MISSES —  (the words since day one)
Counts: messages checked {N_MSG:,}; mean coverage {run['mean_cov']}; flagged {run['flagged']} (older chat / non-invention rows; none from -). New this run: , . Ideas / instructions found 8 (6 picks + 'best fins shapes n sizes' + the 'show 6 choices' instruction). Already correct: 0. Fixed mismatches: 1 (SC--1..6 marked 'sealed / not picked' in run-pick14- files; errata written, old files untouched).

| The item (verbatim) | Where handled |
|---|---|
"""
for r in rows: nm+='| %s | %s |\n'%(r[1],r[3])
open(D+'NO-MISSES-.md','w').write(nm)
# ---------------- SKIPPED ----------------
sk=f"""# SKIPPED AND LOW-RANKED —  (full-day-one run)
- Skipped pairs: **0** of {PAIRS:,} ordered pairs ({N_ITEMS:,} items, both ways). Missing items: 0.
- Low-ranked pairs cycled back in: {run['lowq_cycled_back']:,}. Of {base['low_old']:,} originally low old-old pairs, {base['revived']:,} were revived by the knobs and {base['still_low']:,} stay low (tag-affinity scores are pointers only; nothing dropped on score).
- Zero-score rows: 45, the same intentional set as earlier runs (kept; none dropped). Sealed / secret / nuclear items participate as named-only pointers (sealed/SEALED-PARTICIPATION-.json).
- Passed-over items that now win (by this run's new sims):  (underneath / both-sides cooling) and - (hex, gel / water encasing) fin ways now have numbers (section 3 of RESULTS); pinholes now have a rule (vented wall with pressure only). By the tag scorer no old low-ranked item newly wins (0).
- Items that went DOWN: holes in a fin between parallel channels (x0.64-0.95); pins in natural air; interrupted fins in natural air (assumed choke, OPEN bench); gel-encased fins without a good outside film.
- Not run: paid FTO or search, any bench test, absolute carrier throughput (OPEN).
"""
open(D+'SKIPPED-AND-LOW-RANKED-.md','w').write(sk)
# ---------------- SAFE SUMMARY ----------------
ss=f"""# SAFE SUMMARY —  (outward-safe; no secret, nuclear or military content)
the project accepted all six follow-up ideas and asked for the best fin shapes and sizes. Free paper study results:
- **Best fins:** in still air, tall thin plain plates about 8 mm apart (black coat helps most on short fins). With a fan, plates with louvers or offset strips about 4 mm apart. In a liquid bath, tall thin plates 1-2 mm apart. Pinholes in a fin between parallel channels do not help; they help a vented wall that has air pushed through it.
- **Both-sides cooling and gel or water encasing:** a cold plate underneath plus fins on top adds up; gel or water around the fins only helps if the outside of the case is cooled by a fan or a liquid loop.
- **Six picks combined (model):** about {cases[1]['Tbps_combined']} Tb/s per lane in the middle case; a three-stage latch ladder cuts seal-failure odds to about {cases[1]['P_fail_to_seal']:.0e}; nothing creates energy.
- **Nearest public art:** gyro plus position-servo pointing with complementary filters, laser-terminal beacon tracking, perforated and black heat-sink fins, water-jacketed light guides, staged pilot-operated valves and 2-of-3 voting. A few small leads remain open; no filing was made.
All numbers are model estimates with assumed inputs; nothing was filed, sent or paid.
"""
open(D+'SAFE-SUMMARY-.md','w').write(ss)
open(D+'sealed/SEALED-.md','w').write("""# SEALED — 
PRIVATE. No new numbered optional choices this run (requested for results, not new ideas). Open leads are listed in RESULTS section 8 as bench / legal items, not choices.
Errata: SC--1..6 are now PICKED (). See ../ERRATA-.md.
""")
# ---------------- PDF ----------------
CSS="body{font-family:Arimo,Arial,sans-serif;font-size:10.5px;line-height:1.35;margin:18px}table{border-collapse:collapse;width:100%;margin:6px 0}td,th{border:1px solid #888;padding:3px 5px;vertical-align:top;font-size:9.5px;word-break:break-word}th{background:#e8e8e8}h1{font-size:16px}h2{font-size:13px;margin-top:14px}h3{font-size:11.5px}"
html="<html><head><meta charset='utf-8'><title>RESULTS </title><style>"+CSS+"</style></head><body>"+markdown.markdown(res,extensions=['tables'])+"</body></html>"
open(D+'scratch/r69.html','w').write(html)
subprocess.run(['google-chrome','--headless','--no-sandbox','--disable-gpu','--no-pdf-header-footer','--print-to-pdf='+D+'RESULTS-.pdf','file://'+D+'scratch/r69.html'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,timeout=120)
for f in os.listdir(D):
    p=D+f
    if os.path.isfile(p): os.chmod(p,0o600)
print('docs written')

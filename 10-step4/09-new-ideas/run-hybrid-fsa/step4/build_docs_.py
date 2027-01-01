import sys, json, os, subprocess
sys.path.insert(0,'/workspace/legal/09-new-ideas/STEP4-SIM-LIBRARY'); import simlib as S
G='/workspace/legal/09-new-ideas/'; RUN=G+'run-hybrid-fsa-/'; R=G+'run-all-/step4/'
J=lambda f: json.load(open(R+f))
ns=J('NEEDS-SIM-CHECK-.json'); ru=J('COMBINE--RUNALL.json')
L=S.hcupric2_light_side_t3258u; B=S.hcupric2_split_blend_t3258u; H=S.hcupric2_rail_hold_t3258u; T=S.hcupric2_clear_through_t3258u; V=S.hcupric2_verdict_t3258u
T20=S.hcupric2_clear_through_t3258u(carriers_in_hop=20,L_hop_m=0.4); T10=S.hcupric2_clear_through_t3258u(carriers_in_hop=10,L_hop_m=0.2)
def lm(c): return '; '.join('%s: %d ch, coupling %.2f, %.3g Tb/s'%(m['label'].split(' (')[0],m['channels'],m['coupling_eta'],m['Tbps_effective']) for m in c['modes'])
def w(name,txt):
    open(RUN+name,'w').write(txt); os.chmod(RUN+name,0o600)
tests=open(RUN+'scratch/tests-final.txt').read.strip.splitlines[-1]
split_rows=''.join('| %s | rail %.2f D | %d | %d | %s b=%sD | %.3f | %.3f | %.3f |\n'%(d['duct_D'],d['rail_t_D'],d['pure_cup_per_D'],d['pure_light_channels'],d['best_split']['layout'],d['best_split']['b_D'],d['best_split']['x_cups'],d['best_split']['y_light'],d['best_split']['x_plus_y']) for d in B['ducts'])
nd=H['rail_top_needed']
res=f"""# RESULTS — : cup + ricochet-path hybrid (HCUPRIC2) re-run PROPERLY against the filed light-only path (Nov 28, 2026, 9:46-)
Owner: the project (sole inventor). Free screen only, NOT a paid FTO. Nothing filed, sent, paid, ordered or contacted. All numbers are worst / mid / best; ASSUMED inputs are labelled; every one needs a bench test. No over-unity: ricochet only moves or loses energy (e^2 per bounce kept), light only loses.

## What happened
1. , ,  words were logged verbatim first (words log 9,646 -> 9,656 lines; backup `WORDS-MASTER.txt.bak-20261128-095053-pre--` taken before the append). 2. Checksums verified at start (54/54 protected + 132/132 packets, identical to the previous end log) and BACKUP-START tgz taken. 3. New knobs: HCUPRIC2 (hybrid re-run, ), HFSLIGHT1 (the filed light-only path with one big / many small / fewer-larger all kept, ), HCLEARTHRU1 ( "clear so light energy can pass thru", fed into the hybrid). 4. Six new sims (+1 sealed-runner) registered, 7 new tests. 5. Full combine (every item vs every other, both ways) re-run. 6. DEEP free named prior-art screen. 7.  "send the 8" = SC--1..8 were sent in chat by the parent; they stay sealed, none picked.
Order followed: log -> backup -> verify -> add new -> combine -> sims/tests -> needs_sim = 0 -> prior-art screen -> filing-readiness notes only.

## IMPORTANT: which filing is the ""
The parent identified it as PPA-FS-A (64/205,038). The record shows two things, and the hybrid models BOTH light sides:
- **PPA-FS-A as filed** = optical memory hold-until-change + value-dependent unequal-delay paths in a computing package (prism optical stack, free-space column up the stack). Its filed text does not describe shooting light through a carrier path.
- **the words fit #261 better:**  () "... Kinda like my optic cable... Prism optic maybe?" () then  (11:44 PM) "... make a light cable" = #261 HSTRIPATH1, filed as **PPA-16 (64/205,358) section 8.3 and claim 6** (light cable of prisms/lasers/diodes, coupling chambers) and **claim 7 (cable carries both light and discrete energy carriers, in the same cable or in parallel cables)**. That came right AFTER cup stacking (-), as the owner remembers, and it is the "" (no store, no feed). FS-A's prism optic is its ancestor (the "optic cable" the owner forgot the name of).
- **PPA-FS-C (64/205,061)** also holds: S07 no-cable links "free-space light or lasers" and S09 / claims 45-48 stacked-cup packing with half-pipe walls or ceiling and ricochet; claim 45-48 are literally the cup + guide + ricochet.
So: the light side is the same free-space physics in all three (FS-A column, FS-C S07, PPA-16 cable); only the hop length differs (FS-A package scale ~5 mm, #261 cable hops ~1-10 m). Please confirm with the owner which the owner means; every mode is kept either way.

## Run facts
| | This run (full loop) |
|---|---|
| Items | {ru['n_items']:,} |
| Pairs scored (both ways) | {ru['pairs_total']:,} |
| Skipped | {ru['skipped']} |
| New/edited knobs | {ru['new_knobs']} (3 the + 6 sealed choices + earlier) |
| Rows (inventions master) | {ru['rows_in_combine']}/{ru['rows']} |
| needs_sim | {ns['needs_sim']} |
| Top-10 concentration | {ru['top10_concentration']} (limit ~0.40) |
- Messages audited: {ru['msgs']:,} (last ). Mean coverage {ru['mean_cov']}. Flagged {ru['flagged']} (same 38 as before; - are all covered).
- Low-ranked pairs cycled back in: {ru['lowq_cycled_back']:,}.
- Sims: {ns['registry_sims']} registered (+7 new, all with worst/mid/best). Ran OK {ns['ran_ok']}, errors {ns['errors']}. Tests: {tests} (169 earlier + 7 new in class ).
- Checksums: START 54/54 protected + 132/132 packets (scratch/verify-start-.log). END: 54/54 protected + 132/132 packets OK, byte-identical to the start log (scratch/verify-end-.log), .
- Scores in the combine are tag-affinity POINTERS; the sims and the screen carry the findings.

## The re-run (HCUPRIC2): how it was modelled
The split ("", "") is modelled four ways, all kept as modes:
1. **Light side (hcupric2_light_side_)**: Gaussian free-space beams, optimal waist w0 = sqrt(lam L / pi), channels on a pitch k*w(L), lane rates from the prism concept section 8.4 (25.6 / 51.2 / 102.4 Gb/s), pointing jitter ASSUMED. Three kept modes: ONE big beam, MANY small, FEWER larger.
2. **Area split (hcupric2_split_blend_)**: one W x H duct (carrier diameters D), a light strip (side layout S or ceiling layout C) + a guide rail, exact lattice count of carriers vs a pure cup duct (x) and diffraction grid of beams vs a pure light duct (y). Baseline = alternating the path between light-only hops and cup sections: x + y = 1.000.
3. **Rail hold (hcupric2_rail_hold_)**: exact statics of a carrier in cups with a rail ledge; ricochet as damper only.
4. **Through-clear-carriers (hcupric2_clear_through_)**:  idea; the light goes straight THROUGH the cup stack (clear carriers), giving up no lane area.

## Light side numbers (the filed free-space path; worst / mid / best = D 10 / 20 / 50 mm, hop 10 / 3 / 1 m, jitter 1 / 0.5 / 0.1 mrad; all ASSUMED)
| Case | Modes (channels, coupling after pointing loss, effective Tb/s) | Best mode |
|---|---|---|
| worst | {lm(L['cases'][0])} | {L['cases'][0]['best_mode']} |
| mid | {lm(L['cases'][1])} | {L['cases'][1]['best_mode']} |
| best | {lm(L['cases'][2])} | {L['cases'][2]['best_mode']} |
- **One big or lots of smalls?** Many smalls win on count (channels ~ area / (lam L)) but are the most exposed to pointing jitter; one big beam is the most jitter-tolerant and always a single lane. Mid case break-even: fewer-larger (x2 waist) beats many-smalls once jitter passes about 0.7 mrad at a 3 m hop. Shortening the hop (relay/coupling can every 1 m instead of 3 m) takes the mid many-smalls case from 5.4 to 26.9 Tb/s on paper. Diffraction is not the practical cap (a laser, modulator and detector per lane are), so the channel counts are ceilings, not deliverables.
- Package scale (FS-A column, L = 5 mm ASSUMED): ~{L['package_scale']['channels_per_mm2']:.0f} channels per mm2 by the same law.
- Light that ricochets off a mirror-lined lane only loses: R = 0.99 keeps {L['mirror_bounce_survival'][0.99][5]} after 5 bounces. The straight shot has none.

## Cup + guide rail hold (the "holding them in place the whole way")
- Plain cups (exact statics): 3-cup tips at **{H['cup_hold_g']['3-cup edge']} g** toward an edge ({H['cup_hold_g']['3-cup vertex']} g toward a vertex); 4-cup at **{H['cup_hold_g']['4-cup edge']} g** toward an edge ({H['cup_hold_g']['4-cup vertex']} g toward a vertex).
- A rail ledge at 0.29 / 0.50 / 0.74 of the carrier radius above the carrier base holds to **1.00 / 1.73 / 3.73 g** (tan of the contact angle 45 / 60 / 75 deg; exact for a rigid frictionless sphere). Worst / mid / best headline: {H['worst']} / {H['mid']} / {H['best']} g (no rail / 60 deg / 75 deg).
- **New, honest limit:** the rail helps ONLY the layers it reaches. A rail that reaches only the lower half of a stack leaves the upper carriers at the cup-only {H['worst']} g. Whole-stack hold needs the rail at the top carrier's contact height: 5 layers {nd[5]['rail_top_for_all_layers_D']} D (1 g at {nd[5]['rail_top_for_1.00g_D']} D), 8 layers {nd[8]['rail_top_for_all_layers_D']} D. That is effectively a half-pipe wall or ceiling duct, exactly the FS-C wording. Whole-stack hold is then limited by wall strength, not geometry (bench test).
- Vertical: plain cup lifts out at 1 g upward; a ceiling stops lift-out up to its strength (bench).
- Ricochet: keeps e^2 = {H['ke_kept_per_bounce']} of kinetic energy per bounce (e = 0.5 / 0.8 / 0.95); needs {list(H['bounces_to_10pct_lateral_KE'].values)} bounces to damp lateral energy to 10 %. It settles carriers; it never adds energy and is kept as a holding/guiding trick only.

## Split / blend capacity (area split vs the length/time split baseline)
Real splits only (both sides keep >= 20 % of their pure capacity); x = carriers vs pure cup duct, y = light channels vs pure light duct:
| Duct | Rail | Pure cup per D of length | Pure light channels | Best split | x | y | x+y |
|---|---|---|---|---|---|---|---|
{split_rows}
- The lattice count matches  windows within 5 % (4x4: {B['check_vs_']['4x4'][0]} vs 17.4; 10x10: {B['check_vs_']['10x10'][0]} vs 118.6), so about 5 % is the counting tolerance: **x+y <= ~1.05 means no capacity gain**. The ceiling layout (C) beats the side strip (S) in every size (6x6: 0.941 vs 0.854).
- **Verdict on the area split: no hidden capacity multiplier.** Using one tube for both jobs costs a little capacity (rail + whole-carrier rounding). What it buys is both jobs at once (a light lane that never stops while carriers move, no second cable; already disclosed in the PPA-16 claim 7) plus the rail hold.

## Through-clear-carriers ( idea) — the one on-paper exception
Light shot through the carrier stack gives up no lane area (carriers stay at full flow, x = 1) but crosses 2 surfaces per carrier. Survival (worst / mid / best = uncoated 4 % / 0.5 % / 0.2 % per surface, ASSUMED coatings): after 150 carriers (3 m hop) {T['worst']:.1e} / {T['mid']:.3f} / {T['best']:.3f}; x+y = {T['x_plus_y_through']}. With SHORT hops (coupling cans every 10 / 20 carriers = 0.2 / 0.4 m): x+y = {T10['x_plus_y_through']} / {T20['x_plus_y_through']}. Touching spheres are a paraxially stable lens waveguide (ball f = 0.75 D, d/f = 1.33 < 4); real balls have large aberration (bench). Through-channels are one grid per carrier file ({T['through_channels']} vs {T['free_lane_channels_same_duct']} free-lane channels in a 4x4 duct at 3 m). Needs clear-shell, clear-fill (or windowed) carriers; any opaque carrier blocks the beam. Sanity check: published sphere-chain work gives about 0.27 dB per sphere reflection loss at n = 1.58 (Astratov group, APL 2012), consistent with the uncoated number here.

## Does it beat FS-A alone, plain cup stacking, or is it only a combination?
- **vs plain cup stacking (FS-C S09, claims 45-48):** hold gain +{H['mid']-H['worst']:.2f} g (mid) up to +{H['best']-H['worst']:.2f} g (best) but ONLY where a rail/half-pipe/ceiling reaches each layer; gives up carriers for a light lane (about 36 % at the best 6x6 split); adds a never-stopping light lane.
- **vs light-only alone (FS-A column / FS-C S07 / #261 cable):** adds matter-carrying and a store-less buffer of loaded carriers; gives up ~70 % of the light channels at the best 6x6 split; light is exposed to carrier vibration (use fewer-larger beams or the through mode with a damped rail).
- **Capacity:** the area split is COMBINATION-ONLY (x+y 0.86 / 0.94 / 1.01 vs 1.000, inside tolerance). The through-clear-carrier mode is the only route to a capacity gain on paper (+7 % at 150 carriers with 0.5 % AR; about +30 % to +39 % with 10-20 carrier hops and AR), and it is bench-dependent.
- **Throughput status:** RELATIVE throughput is now CLOSED (no capacity multiplier from the area split; ricochet adds nothing). ABSOLUTE throughput stays OPEN: carrier speed v, capsule energy content, capsule size D, real beam alignment and per-lane electronics are not known and are not invented here.

## Standalone vs combination-only (free screen; see PRIOR-ART-CLAIM-SCREEN-.md)
- Already in the filings: cup + half-pipe/ceiling + ricochet (FS-C S09, claims 45-48); light cable + capsules in the same or parallel cables (PPA-16 claims 6-7); free-space light links (FS-C S07). So the hybrid as such is NOT a new keeper; it is covered by the provisionals' disclosure.
- **Candidate standalone keeper (LOW confidence; paid search needed):** a rail-guided duct where the light shoots THROUGH a stack of clear, AR-coated stacked-cup carriers (through-clear-carrier mode), with hops sized to the transmission budget. Nearest named art: US 5,950,543 (Oster, ET3: laser in side alignment tubes along an evacuated capsule tube; capsules are not in the beam), US 3,101,472 (Goubau lens beam waveguide: chain of lenses relays a beam), Astratov et al. APL 2012 (chains of dielectric spheres as periodically focusing waveguides, non-patent). Carriers that are themselves the relay lenses of a data/energy beam while also carrying payload was not found.
- Everything else (beam size vs jitter trade, many/one/fewer beams, rail height rule, ricochet damping) is public optics/statics or combination-only: modes.

## Sealed
- 6 new optional design choices SC--1..6 (sealed/ only). Still-sealed total 29 (SC--1..8 sent but not picked, 15 older, 6 new). No new named-only secret/nuclear/military items.

## Interpretation flags
- "": FS-A vs #261 / PPA-16 (see above); needs the confirmation.
- "split" read as an area/length/function split; "holding them in place the whole way" read as a continuous guide along the length AND up the height.
-  "clear so light energy can pass thru" is applied here as clear carriers; intended it for the solid short paths, so this is an extension (kept as a mode HCLEARTHRU1, the words, new use).

## Open to improve
Bench tests: rail hold with real cups (dynamics, friction, wall strength), beam pointing jitter next to ricochet vibration, AR-coated clear carrier transmission and aberration, lane electronics, dust/scatter in a long hop; paid FTO on the through-clear-carrier keeper candidate; real carrier speed and size to turn relative into absolute throughput; and the confirmation of FS-A vs #261.
"""
w('RESULTS-.md',res)
# PRIOR ART
pa="""# PRIOR-ART CLAIM SCREEN —  (free, claim-by-claim; NOT a paid FTO; claim language is mine, kept out of any public search)
All links opened or confirmed this turn unless marked earlier. LOW confidence everywhere: concept-level, no claim charts.

| # | Candidate claim element (the / HCUPRIC2) | Named nearest art | What it covers | What I did NOT find | Result |
|---|---|---|---|---|---|
| 1 | Cups held by a continuous guide with ricochet (HCUPRIC1) | US 3,937,147 (nested capsules on monorail) https://patents.justia.com/patent/3937147 ; US 6,374,746 B1 https://patents.google.com/patent/US6374746B1/en ; US 4,289,429 (earlier screen) | nesting, platooning, guided capsules | carriers stacked in neighbours' cups AND held by a rail with ricochet damping | Already in the FS-C S09 / claims 45-48; combination-only vs art |
| 2 | Light cable + capsules in the same duct or parallel ducts | the PPA-16 (64/205,358) claim 7; US 5,950,543 B (Oster, ET3; laser comms along an evacuated capsule tube) https://patents.google.com/patent/US5950543A/en | laser beams in alignment tubes along a capsule tube, optical comms to capsules | light lane partitioned inside the carrier duct by the cup guide rail | Already disclosed by the PPA-16 claim 7; art covers the general idea. Combination-only |
| 3 | Free-space light lane(s): one big beam / many parallel / fewer larger | US 11,109,122 B1 (Microsoft, free-space optics to interconnect computing nodes) https://patents.google.com/patent/US11109122B1/en ; US 8,301,028 B2 (Davidson, Hamilton, Hyde et al., data center free-space optical comms; assignee not verified) https://patents.google.com/patent/US8301028B2/en ; US 2008/0317406 A1 (Santori, Fattal, Wu et al., HP; collimated beam array + refocus lens + receiver array) https://patents.google.com/patent/US20080317406A1/en ; AvicenaTech US 11,815,712 (earlier) | free-space/collimated parallel optical links in computing | the trade of beam size vs pointing jitter inside a carrier duct | Public optics; kept as modes |
| 4 | Chain of lenses/clear spheres relaying a beam (periodic focusing) | US 3,101,472 (Goubau, Beam Guidance Inc., lens beam waveguide, 1963, expired) https://patents.google.com/patent/US3101472A/en ; IEEE TMTT 1964, "Some Aspects of Beam Waveguides for Long Distance Transmission at Optical Frequencies" https://doi.org/10.1109/tmtt.1964.1125786 ; Astratov et al., Appl. Phys. Lett. 2012 https://doi.org/10.1063/1.3684246 (sphere chains, periodically focused modes) | stable periodic lens guides, sphere-chain waveguides, coating-limited loss | the lenses/spheres being PAYLOAD CARRIERS in motion in a rail duct that also carries energy | Element anticipated; the moving payload-carrier-as-relay combination not found (LOW) |
| 5 | Through-clear-carrier mode: light through a stack of clear AR-coated stacked-cup carriers, hop sized to transmission | US 3,101,472, Astratov APL 2012 (above); US 5,950,543 (beam beside, not through, capsules) | relay lenses; light beside capsules | carriers that are both payload and relay, stacked in cups, in a rail duct | **Candidate standalone keeper, LOW, paid search needed** |
| 6 | Rail-height rule (rail must reach the top carrier contact height for whole-stack hold) | public statics (rigid-body tipping) | - | - | Public math; spec detail only |
| 7 | Ricochet as lossy damper (e^2 per bounce) | public restitution mechanics | - | - | Public; mode |

Nearest-art notes
- US 5,950,543 B (Daryl Oster, ET3.com, filed 1997-10-10, expired) discloses lasers in evacuated alignment tubes used for ultra-high-speed digital communication to capsules; the beam is beside, not through, the capsules.
- The earlier HCUPRIC1 screen (US 3,937,147; US 6,374,746 B1; US 4,289,429) stands.
- Filing status: cup + half-pipe/ceiling + ricochet (FS-C 64/205,061 S09, claims 45-48), light cable (PPA-16 64/205,358 claim 6), light + capsules same or parallel cable (PPA-16 claim 7), free-space light/laser links (FS-C S07) are all in the provisionals. Anything beyond those (rail-partitioned light lane inside the cup duct, through-clear-carrier mode, rail-height rule, beam-size vs jitter rule) would be new matter for a non-provisional or a supplement; provisionals' 12-month window from Nov 22-24, 2026 runs to about Nov 2027. Nothing filed.
"""
w('PRIOR-ART-CLAIM-SCREEN-.md',pa)
w('SIM-COVERAGE-.md',f"""# SIM COVERAGE — 
- Registry: {ns['registry_sims']} sims (+7 this turn). Ran OK: {ns['ran_ok']}. Errors: {ns['errors']}. needs_sim = {ns['needs_sim']}; unserved new keys {len(ns['unserved_new_keys'])}; picks unserved {len(ns['picks_unserved'])}; skipped {ns['combine_skipped']}; missing {len(ns['missing_in_combine'])}.
- Tests: {tests} (169 earlier + 7 new in class : lattice count vs  windows, Gaussian waist round-trip, light modes/jitter ordering, no free capacity in the split, exact rail hold + ricochet only loses, clear-through loss + stability, verdict/modes/sealed).
- New sims, key -> sim (each with worst / mid / best):
  - HCUPRIC2, HFSLIGHT1 -> hcupric2_light_side_ (.test_light_side_modes_and_jitter)
  - HCUPRIC2 -> hcupric2_split_blend_ (test_split_blend_no_free_capacity, test_lattice_count_matches__windows)
  - HCUPRIC2, HCUPRIC1 -> hcupric2_rail_hold_ (test_rail_hold_exact)
  - HCUPRIC2, HCLEARTHRU1 -> hcupric2_clear_through_ (test_clear_through_loses_and_is_stable)
  - HCUPRIC2 -> hcupric2_verdict_; HCUPRIC2, HFSLIGHT1 -> hcupric2_modes_ (8 modes kept)
  - CHOICE--1..6 -> sealed_choices_ (test_verdict_and_modes_and_sealed)
- Gaps found and added: HCUPRIC1 used only the wall angle and a reused lambda; it had no real light side, no layer-coverage rule for the rail, no capacity yardstick and no through-light mode. Now covered. Not added (needs bench or real data): carrier speed v, real capsule size, lane electronics.
""")
w('SKIPPED-AND-LOW-RANKED-.md',f"""# SKIPPED AND LOW-RANKED — 
- Skipped pairs: 0 of {ru['pairs_total']:,}. Low-ranked pairs cycled back in: {ru['lowq_cycled_back']:,}.
- Zero-score rows: 45, the same intentional set as .
- Honest no-fits / not-better: area split as a capacity gain (x+y <= ~1.0); one big beam as a throughput mode (1 lane); uncoated clear carriers over long hops (dead after ~10 carriers); a partial rail (upper layers stay at the cup-only hold); ricochet as a power source (never).
- Not run: paid FTO, any bench test, absolute carrier throughput (v OPEN).
""")
w('SAFE-SUMMARY-.md',f"""# SAFE SUMMARY —  (outward-safe; no secret, nuclear or military content)
the project cup-stacking + guide-rail + ricochet idea was re-modelled against the filed light-only path (light/laser shot straight through free space) as one combined tube.
- **Hold:** plain stacked cups tip at about 0.35-0.71 g; a guide rail raises that to 1.0 / 1.7 / 3.7 g, but only for the layers the rail reaches, so the rail has to rise to the top carrier (a half-pipe wall or ceiling duct).
- **Light:** many small parallel beams carry the most but are most sensitive to pointing jitter; one big beam is the most forgiving and only one lane; fewer-larger beams are the middle. Shorter hops help a lot.
- **Capacity:** putting a light lane and the carriers in one tube costs a little capacity versus alternating the path between the two modes (about 0.86-1.01 of 1.00); the benefit is doing both jobs at once, not extra capacity. Ricochet only settles carriers; it never adds energy.
- **One idea that could add capacity on paper:** light passing through clear, anti-reflection-coated carriers (+7 % to about +39 % depending on hop length and coating); needs bench tests.
- Nearest public art: lens-chain beam guides (1960s), sphere-chain waveguides, laser links along capsule tubes (ET3) and free-space data-center optics. the filings already disclose the cup + rail + ricochet and light + carrier cable ideas.
All numbers are free-screen estimates with assumed inputs; nothing was filed, sent or paid.

## Still open
Bench tests; paid search on the through-clear-carrier idea; real carrier speed and size; the confirmation of which filed light path intended.
""")
open(RUN+'scratch/builder.ok','w').write('ok')

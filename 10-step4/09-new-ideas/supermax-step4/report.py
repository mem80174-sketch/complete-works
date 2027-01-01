import json,markdown,subprocess,os
R='/workspace/legal/09-new-ideas/supermax-step4-/'
D=json.load(open(R+'sims/SUPERMAX--RESULTS.json')); L=json.load(open('/workspace/legal/09-new-ideas/allsims-/LIBRARY-ALL-RESULTS.json'))
A=json.load(open('/workspace/legal/09-new-ideas/allsims-/ALLSIMS--RESULTS.json'))
N=json.load(open('/workspace/legal/nuclear-private/step4-nuclear-/NUCLEAR-STEP4--PRIVATE-RESULTS.json'))
def v(k): x=L['LIB-'+k]; return f"{x['worst']} / {x['mid']} / {x['best']}"
T=json.loads(L['LIB-units_73_table']['note'])
import collections; C=collections.Counter(x['status'] for x in A.values)
def rows(s): return ', '.join('#'+k for k in sorted(A,key=int) if A[k]['status']==s)
u=lambda k,c: T[k][c]
L2=['# All outstanding sims () + tsunami fans/suction/vortex/counter-wave/rising breaker () + whole/linked/mix units and redundancy ()\n',
'PRIVATE.  (America/Los_Angeles). Sole inventor the project, 100% the. Nothing filed, sent or paid. No claims or drawings. First-order desk sims, not proof. Secrets and nuclear are named only.\n',
'The words, logged verbatim with backups first:',
'-  3:53 PM: "."',
'-  3:57 PM: "?"',
'-  3:59 PM: ""\n',
'## Order followed (add, then combine, then sims and tests)\n',
'1. **Add:**  knobs (large fans, suction, both, vortex, counter-wave, rising shaped breaker with sizes/shapes) and  knobs (whole unit, linked units, mix, shared power, maintenance checks, Syldrun reroute, redundancy) folded into row #316. No new rows.',
'2. **Combine:** all x all, both ways, with #42–#52 and everything else.',
'3. **Sims and tests:** 52 new sims built and registered (library now 94), then every library sim re-run, plus the 108-row sweep.\n',
'## 1. Outstanding needs_sim rows ()\n',
f"- **needs_sim left: 0.** All 161 rows are closed: 53 earlier, 108 now. Every row in the master now says what closed it.",
f"- **Of the 108:** {C['RESOLVED-PASS']} PASS, {C['RESOLVED-PARTIAL']} PARTIAL, {C['RESOLVED-FAIL']} FAIL, and **{C['PHYSICAL-TEST-NEEDED']} physical-test-needed** (the sim was run, but the key number can only come from a build or a test).",
f"- **PARTIAL:** {rows('RESOLVED-PARTIAL')}. These work, with limits. Examples: ambient harvest only runs tiny loads; 224G over long copper fails, so optics are needed past 1–2 m; glass fiber is near its loss floor; low-grade heat returns only 3–12%.",
f"- **FAIL:** {rows('RESOLVED-FAIL')}, removing the analog front entirely. As worded it is impossible, because every real-world input is analog until it is sampled. The reworded version (#222, minimal analog) PASSES.",
'- **Physical-test-needed (30), with reasons:**',
'  - Path mechanisms whose capacity gain must be measured on a bench or FPGA build: #110, #164, #167, #172, #173, #177, #183, #257. The queue sim shows they pay off only above about 5% net gain; with no gain, the small overhead makes things worse (p99 wait 1.15x).',
'  - Security layers. Catch rate and independence can only come from a red-team test on the built system: #87, #91, #127–#137, #143, #144. On paper the layers pass (escape 3e-4 at mid).',
'  - #206 photonic refocus for the ADC: photonic bench.',
'  - #43 nuclear and #294 sealed fusion: private runs, regulated, physical-only.',
'  - #296–#299 trade-secret making methods: private runs; a lab making run is needed to measure yield and properties.',
'- **Library re-run:** 94 sims: 67 PASS, 10 PARTIAL, 13 FAIL, 1 CORRECTION, 1 reference, 1 rule, 1 physical-test-needed. The physical one is the the-store bar: no measured kWh/kg yet, so one must be built and weighed. The earlier FAILs are final physics results (aiming a reflected wave, sand scour, fans/suction/counter-wave), not open work.',
'- **Fix made in #52:** sensors now ADD to the yearly survey instead of replacing it. Toe time past critical scour, sensors vs survey only: worst 4.3% vs 15.5%, mid 0.01% vs 0.22%. PASS.\n',
'## 2. Tsunami pieces (), worst / mid / best wave (amplitude 7.5 / 1.9 / 0.75 m at 20 m depth)\n',
f"Reference energy flux: {v('tsu_flux')} MW per metre of crest, sustained for 10–30 minutes.\n",
'| Piece | Result (worst / mid / best) | What it means |','|---|---|---|',
f"| Large air fans | push {v('fans_72')} of the force needed | **FAIL.** Air is about 850x lighter than water. 10 km of fans would draw 3–41 GW and still do nothing |",
f"| Underwater fans (thrusters) | {v('thrust_72')} GW per 10 km | **FAIL.** The largest power plants are 1–8 GW, and the thrusters make waves of their own |",
f"| Suction | {v('suction_72')} x the world's biggest pump station | **FAIL along a coast:** 1–54 GW, plus somewhere to put the water. PARTIAL only as drawdown at a small harbor mouth |",
f"| Active vortex | same power as thrusters | **FAIL** |",
f"| Passive vortex pile belt (50 rows, ~300 m) | crest left {v('vortex_belt_72')} | **HELPS:** cuts a big wave to about 20% and a mid wave to about 51%. Cost is about $50bn per 10 km. Needs a flume test |",
f"| Counter-wave | {v('counter_wave_72')} km of wave-maker stroke | **FAIL**, same as the earlier wave-cancel fail: km-long strokes, 0.4–40 GW, and exact phase over a 10–50 km wave |",
f"| Rising shaped breaker (MOSE-like caisson/flap), 2/4/8 m above water | crest cut {v('rising_barrier_72')} | **PASS mid/best (fully blocked).** Worst overtops, cutting only 23%; a tall 8 m recurve top cuts 85%. Load is 4.15 / 0.84 / 0.31 MN/m, so it needs #48 piles. Cost about $5bn per km |",
f"| Rise time vs a near-field warning (30 / 10 / 5 min gates) | up in time {v('rise_vs_warning')} | **Worst FAILS:** 30-minute gates miss most local waves. Fast 5-minute air/buoyant flaps with automatic rise PASS (99.5%). Far-field waves give hours of warning |",
f"| Energy from fans/suction/counter-wave | {v('harvest_72')} | **FAIL.** All three consume GW. Recapture rule holds: no over-unity |",
f"| **Combined:** belt + rising barrier on the #42–#52 wall | expected crest left {v('combo_72')} | **PASS mid/best (92% and 99.6% cut).** Worst is limited by gate rise time, which fast flaps fix |",
'\n**What helps:** the rising breaker (most of all), the passive vortex belt, shape (a recurve top halves overtopping), and fast rise. **What fails:** fans, suction, active vortex and counter-wave, all because the power needed is GW scale. That is physics, not a design choice.\n',
'## 3. Whole vs linked vs mix units, power, checks, reroute, redundancy ()\n',
'Setup: 40 gates per tsunami demand. P95 = chance that at least 95% of gates rise. P0 = chance that none rise. The sim includes common-cause failure from the same quake (beta 10/5/2%) and grid loss in the quake (70/50/30%).\n',
'| Config / redundancy | Worst: share up, P95, P0 | Mid: share up, P95, P0 | Best: share up, P95, P0 |','|---|---|---|---|']
for k in T:
    L2.append(f"| {k} | "+' | '.join(f"{u(k,c)['share_up']}, {u(k,c)['P_all_95pct']}, {u(k,c)['P_zero']}" for c in ('worst','mid','best'))+' |')
L2+=['',
'- **(a) One whole unit:** it has a single point of failure. At N, half the time nothing rises in the worst case (P0 0.50). 2N cuts that to 0.07, but common cause still bites.',
'- **(b) Separate linked units:** no all-down case (P0 0). Syldrun reroutes from healthy neighbors, but a quake that drops the grid still costs gates (worst P95 0.15–0.29).',
'- **(c) Mix (best):** per-gate stored energy, plus a shared bus, plus Syldrun-linked controllers. Worst P95 0.65–0.68, mid 0.99, best 1.0. It never fails all at once. Redundancy matters less here because the stored energy already covers the grid. The worst case is capped by actuator fail-on-demand (5%), which the self-checks address.',
f"- **Self-checks:** chance a gate is silently broken when needed: {v('selfcheck_73')} (yearly / monthly / weekly partial-rise test). Monthly cuts hidden faults about 25x.",
f"- **Power:** {v('power_73')} MW per gate during the rise (about 128 kWh of stored air per gate). Store it AT the gate; wave/solar refills it in 0.5–6.4 h. The grid is a top-up, not the lifeline. Fans and suction would need GW, so they cannot be powered this way.",
f"- **Ask-first (#302):** {v('askfirst_73')} minutes of delay if rise waited for a human. Rule used: rise and lower are reversible, so they happen automatically on a verified warning, with notify and human abort. Irreversible steps stay ask-first: marine repairs, cutting a cable, flooding a gate chamber, dumping stores, abandoning a section.\n",
'## Combine counts\n',
f"- **Items:** {D['n_items']:,} (316 rows, 45 picks, HSYLCTL1, materials, secrets as pointers, 12 new / knobs).",
f"- **Pairs:** {D['pairs_total']:,} both ways ({D['_pairs_new']:,} new). Skipped: **0**. Revived {D['revived']:,}. Physics-flagged {D['neg_pairs_unordered']:,}, never lifted. Cycled back: {D['lowq_cycled_back']:,}.",
'- **Strongest new links:** vortex with Syldrun (3.9), #50 and #46; reroute with #316 and #46; suction with Syldrun. Rising breaker links most to HTSU1, #46 and #52.',
f"- **Verbatim audit:** {D['msgs']:,} entries through , mean coverage {D['mean_cov']}. The 42 flagged lines are the same chat/link lines as before. No gaps.",
f"- **Nuclear private run, conceptual:** {N['ordered_pairs_both_ways']:,} pairs, 0 skipped. Counts only.",
'- **Tests:** library 8/8 OK; software 176/176 OK; kit S7 24/24.\n',
'',]
TC=json.loads(L['LIB-tiers_316_check']['note'])
def tl(k): x=TC[k]; return f"crest left {x[0]} / {x[1]} / {x[2]} (worst / mid / best wave); up in time {x[3]['P_up_in_time']}; P95 gates up {' / '.join(str(y) for y in x[3]['P95_gates_up'])}"
L2+=['## Tiers, regraded  (C < M < P: P is the best spec, C the least; listed C, then M, then P)\n',
'The words (, 4:08 PM, verbatim): "." No exceptions were given for #316.\n',
'- **C (Commercial), base spec:**',
'  - Spec: mix-config flap gates with a 10-min rise, a 4 m sloped top, no pile belt, N (one controller, one power path), and one stored-energy unit per gate.',
'  - Also: monthly self-checks, the #47 apron, #48 piles and #52 sensors, behind the #45/#49 two-line wall.',
'  - Energy: wave and/or solar trickle, grid top-up.',
f"  - Sim: {tl('C')}.",
'- **M (Military), middle spec:**',
'  - Spec: 7-min flaps, a 6 m recurve top, a 20-row pile belt, N+1 (two controllers), and stored energy per gate.',
'  - Also: monthly self-checks and the worst-case pile band.',
'  - Advanced or dangerous M items (hardening, acoustic tracking, gate-as-blockade, hardened vacuum parts) stay in secrets per , named only. Misuse flags apply ().',
f"  - Sim: {tl('M')}.",
'- **P (Private), top spec, at any scale (estate, island, port):**',
'  - Spec: the fastest 5-min air/buoyant flaps, a tall 8 m recurve top, a 50-row pile belt (doubles as the #46 sensor mount and a reef), and 2N (two controllers plus two power paths).',
'  - Also: its own stored energy per gate, weekly self-checks, wave/solar plus grid, and the full #42–#52 set.',
f"  - Sim: {tl('P')}.",
f"- **Order check:** {L['LIB-tiers_316_check']['verdict']}. The P95 gate figures barely move from N+1 to 2N in the mix config (within sim noise), so P's edge comes from rise speed, top height and the belt. 2N's real gain is against common-cause loss, which helps most in the whole-unit config.\n",
'## Tier-order check of other tier tables (found ; FIXED : "")\n',
'- **FUEL-ENERGY-.md:** both best-combo sections regraded. The sims were re-run (options_.py, with the C ≤ M ≤ P order asserted).',
'  - Sunny site: C 13 / 24 / 37%, M 28 / 48 / 72%, P 53 / 90 / 100%.',
'  - Grid site: C 26 / 29 / 34%, M 100% (1.25x headroom), P 100% (3.75x headroom, builds up to about 1.5 MW).',
'- **tsunami-/RESULTS-.md:** the versions table, sizes S0–S5 (P full spec at every size) and best combos are regraded and listed C, M, P.',
'  - Belt left: C none (1.0), M 0.38 / 0.72 / 0.87, P 0.20 / 0.51 / 0.73. P also gets the tuned gap (wall crest 0.74 / 0.58 / 0.41).',
'  - Chambers: C 10, M 20, P 30 MW/km.',
'- **SUPERMAX-RESULTS-.md** and **RESULTS-PICKS47-50.md:** tier lines regraded.',
'  - #47–#50 belt: C 0.5 km (crest 0.74), M 1 km (0.58), P 2 km (0.41).',
'- **CEILING-v4.md (older prism doc):** values were already C < M < P, but the columns were listed P, M, C. Reordered to C, M, P in the working doc and its 8 sim-tree copies.',
'- **Filed packets:** no mismatches. PPA-16 §8.13 already gives the private configuration the full combination.',
'- **This file (#316):** fixed above. It was C = N+1, M = 2N, P = a short flap at N+1.\n']
L2+=['## New sealed choices (not picked; the to decide)\n',
'- #53 Fast air-blown buoyant flap gates (about 5 min rise) in place of 30-min gates.',
'- #54 A passive vortex pile belt of about 50 rows seaward of the wall, doubling as the #46 sensor mount and a reef habitat.',
'- #55 Per-gate stored rise energy (air or hydraulic accumulator) with wave/solar trickle refill.',
'- #56 A monthly partial-rise self-check of every gate, logged to Syldrun.',
'- All four were simmed in this run, under the standing rule.\n',
'## PPA-19 note (for counsel; nothing filed)\n',
'- The owner is holding PPA-19 until it is full.',
'- Candidates for the #316 add-on: the rising breaker as a dependent of the two-line wall, the mix power/reroute architecture, and automatic rise with ask-first only for irreversible steps.',
'- Fans, suction and counter-wave should not be claimed as working, because the physics fails.\n',
'Files: ../allsims-/ (run_all.py, ALLSIMS--RESULTS.json, LIBRARY-ALL-RESULTS.json); this folder (run.py, report.py, sims/); ../STEP4-SIM-LIBRARY/ (94 sims registered). Private: nuclear-private/ALLSIMS--NUCLEAR-FUSION-PRIVATE.json, trade-secrets-private/ALLSIMS--TS-PRIVATE.json, nuclear-private/step4-nuclear-/.']
open(R+'RESULTS--.md','w').write('\n'.join(L2)+'\n')
css='body{font-family:DejaVu Sans,Arial;font-size:9.5px;margin:18px}table{border-collapse:collapse;width:100%}td,th{border:1px solid #999;padding:2px 4px;vertical-align:top}'
h=markdown.markdown('\n'.join(L2),extensions=['tables']); open(R+'t.html','w').write(f'<!doctype html><meta charset="utf-8"><style>{css}</style>{h}')
subprocess.run(['google-chrome','--headless=new','--no-sandbox','--disable-gpu','--no-pdf-header-footer',f'--print-to-pdf={R}RESULTS--.pdf','file://'+R+'t.html'],stderr=subprocess.DEVNULL,stdout=subprocess.DEVNULL,timeout=120); os.remove(R+'t.html')

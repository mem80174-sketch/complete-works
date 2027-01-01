import json
D=json.load(open('all_inv.json')); R=json.load(open('runtime_check.json')); FS=json.load(open('failsafe_check.json')); Rr=json.load(open('rules_check.json'))
C=("worst","mid","best"); L=[]; A=L.append
def p(x,d=2): return f"{x:.{d}f}"
A("# All-inventions pass, 18 Nov 2026 (, )")
A("")
A("PRIVATE. Written  for the project. The words:  (2:02 PM): \" 🙏\";  (2:18 PM): \" 😃😄🤗☺️💛💛💛\";  (2:32 PM): \"\". **'Double instructions' has no earlier source in the log; it is read as the twice-given ask (the 1:22 PM and 2:02 PM asks) to max all inventions while the software is finished. Say if you meant something else.**")
A("")
A("Rules kept: the-only baselines (taken from the saved results, not rerun); my improvements only as numbered choices (Section 5) or in the sealed file; hint-free open items; secrets named only; worst, middle and best everywhere; nuclear stays in its own folder (`../reactor-and-portfolio/`, not in this pass); military stays generic; `rb_sealed.py` was not rerun; no money, sending or filing. Every figure marked (A) is my assumption.")
A("")
A("## 1. Invention by invention: the baseline, what helped, runtimes, what is open")
A("")
A("'Runtime' here means the modelled time or feed rate each invention was measured in: feed in TB/s and cores fed for the chip pieces, route and lookup time in ns, readout error for the qubits, ns and energy per instruction for the software. Levers act on different quantities, so they are reported side by side and NOT multiplied into the TB/s figures.")
A("")
B=D['B_chip']
def tbs(k): return f"{B[k]['worst']:,.1f} / {B[k]['mid']:,.1f} / {B[k]['best']:,.1f} (paper {B[k]['paper']:,.1f})"
cp={ (r['set'],r['towers'],r['bits']):r for r in D['B_cpu']}
r4=cp[('Gen-2|near',4,4096)]; r1=cp[('Gen-1|today',2,1024)]
core=[r for r in D['B_core'] if r['set']=='Gen-2|ceiling'][0]
S1=D['S1']['4096']
def s1(route,mods): 
    r=[x for x in S1 if x['route']==route and x['mods']==mods][0]; return r
v011=s1('veins8','011'); v000=s1('veins8','000'); t8=s1('tree8','011'); pr=s1('prism16','011')
A("| Invention | The-only baseline (worst / middle / best) | Best result with today's levers (worst / middle / best) | Helped | Not helped | Open items (hint-free) |")
A("|---|---|---|---|---|---|")
A(f"| Optical memory / chip line (K01 to K32) | feed TB/s: Gen-1 today {tbs('Gen-1|today')}; Gen-2 ceiling {tbs('Gen-2|ceiling')}; Gen-4 high {tbs('Gen-4 high (A)')} | route at 4,096 endpoints: veins with 8 branches, HoldGate and TwinPath on: success {' / '.join(p(x*100,1)+'%' for x in v011['success'])}, route time {' / '.join(p(x,3) for x in v011['latency_ns'])} ns (without HoldGate and TwinPath: {' / '.join(p(x,3) for x in v000['latency_ns'])} ns); the A6 global spares 5%: lane-set yield {' / '.join(p(r['worst' if i==0 else ('mid' if i==1 else 'best')]['yield_']*100,2)+'%' for i,r in enumerate([[x for x in D['S2'] if x['lanes']==4096 and x['option'].startswith('the A6 spares 5%')][0]]*3))} | veins routing; HoldGate; TwinPath; A6 spares; latch deskew (lane word 99.99999% to 100%) | brain-style local groups and mirrored halves for lane spares (worse than the global spares); prism router (match); DMZ, wall, relay (no secrets on lanes) | real lane failure rate; real light margin of a built link; which tiles share a hub |")
A(f"| CPU package (9 pieces) | towers feed, Gen-1 today, 2 towers x 1,024 lanes: TB/s {r1['worst']['TBs']} / {r1['mid']['TBs']} / {r1['best']['TBs']}, cores fed {r1['worst']['cores_fed']:,} / {r1['mid']['cores_fed']:,} / {r1['best']['cores_fed']:,} | Gen-2 near, 4 towers x 4,096 lanes: {r4['worst']['TBs']} / {r4['mid']['TBs']} / {r4['best']['TBs']} TB/s, cores fed {r4['worst']['cores_fed']:,} / {r4['mid']['cores_fed']:,} / {r4['best']['cores_fed']:,} (the saved result, unchanged); tower yield with the 5% spares at 4,096 lanes as above | A6 spares (tower yield); veins routing inside a tower; HoldGate | local erasure groups and mirroring (at 4,096 lanes: worst-case yield 0% to 0.14%, middle 6% to 66%, against 99.9% and 100% for the spares) | tower lane count per package; real spare cost in area |")
A(f"| Core | cores fed at Gen-2 ceiling: {core['worst']['cores_fed']:,} / {core['mid']['cores_fed']:,} / {core['best']['cores_fed']:,} ({core['worst']['TBs']:,.0f} / {core['mid']['TBs']:,.0f} / {core['best']['TBs']:,.0f} TB/s) | unchanged: its feed is the chip line's feed | feed-side levers above (spares, routing) | all security and wall levers (no secrets in the feed) | what one core needs per second; core count per tower |")
q=D['S4']
A(f"| Qubits | no quantum figure in the saved results; readout stays classical | classical majority vote: worst case readout error 1e-2 for one read falls to {q[0]['vote_3']:.1e} / {q[0]['vote_5']:.1e} / {q[0]['vote_7']:.1e} with 3 / 5 / 7 reads; middle 1e-3 falls to {q[1]['vote_3']:.1e} (3 reads); best 1e-4 falls to {q[2]['vote_3']:.1e} (3 reads) | majority vote of the readout (a classical error fix) | everything else; no quantum advantage claimed or tested | whether any qubit step is needed in the match path (it was not); a measured readout error |")
A("| Original six (PPA-1 to PPA-6) | the saved shell, media and heat results in `REDO-ALL-INVENTIONS-2026-11-18.md` Section 5 (not rerun) | unchanged | none of today's levers apply (vehicle, fibre-ice module, hull, power island, orbital blocks, fab park carry no matched code, wall or lane routing) | all | their own runtime model does not exist: what each is to run for and how long |")
w=D['S5']
def f5(n,k): return " / ".join(p(x,3 if x<1 else 2) for x in w[n][k])
A(f"| Software (translator) | open until today; the arithmetic  exact; plan of tiers | direct (no DMZ): match {' / '.join(p(x*100,4)+'%' for x in w['20000']['direct']['chain_worst_mid_best'])}, {f5('20000','direct') if False else ' / '.join(p(x,2) for x in w['20000']['direct']['latency_ns'])} ns; full DMZ winner (veins8, Dos pair-sum 3-key mesh, , two repeats): match {' / '.join(p(x*100,4)+'%' for x in w['20000']['full_dmz']['chain_worst_mid_best'])}, {' / '.join(p(x,2) for x in w['20000']['full_dmz']['latency_ns'])} ns, {' / '.join(p(x,1) for x in w['20000']['full_dmz']['energy_pJ'])} pJ per instruction (20,000 instructions) | the DMZ winner;  arithmetic; latch; two repeats; check and cutoff; lateral inhibition and mirrored halves (worst case 99.9998%) | thin wall (bypass {' / '.join(p(x*100,1)+'%' for x in w['20000']['bypass']['chain_worst_mid_best'])}); shoot-through ({p(w['20000']['shoot']['chain_worst_mid_best'][0]*100,1)}% worst); the one-way relay ({p(w['20000']['relay_his']['chain_worst_mid_best'][0]*100,1)}% worst); prism router; the games and puzzle keys (tie) | the 4 open stubs of `STUBS-VS-the-IDEAS-2026-11-18.md` (items 10, 12, 18, 19) and the overflow answer |")
A("")
A("## 2. Details behind the table")
A("")
A("**2a. Routing at the tile and tower sizes (route only, worst / middle / best).** 4,096 endpoints (1,024 and 2,048 give the same top rows):")
A("")
A("| Route (the modifiers: spares / HoldGate / TwinPath) | Success | Route time ns |")
A("|---|---|---|")
for rt,md in (("none","000"),("table","000"),("tree8","011"),("roots8","011"),("veins4","011"),("veins8","000"),("veins8","011"),("veins8","111"),("prism16","011"),("prism32","011"),("grid","011"),("domino","011")):
    rr=[x for x in S1 if x['route']==rt and x['mods']==md]
    if not rr: continue
    rr=rr[0]; A(f"| {rt} ({md}) | {' / '.join(p(x*100,1)+'%' for x in rr['success'])} | {' / '.join(p(x,3) for x in rr['latency_ns'])} |")
A("")
A("**2b. Tower and lane-set yield (lane failure 4% / 1% / 0.1% (A)).** Share of lane sets with enough good lanes, and area added:")
A("")
A("| Lanes | Option | Yield worst / middle / best | Area added |")
A("|---:|---|---|---:|")
for r in D['S2']:
    A(f"| {r['lanes']:,} | {r['option']} | {' / '.join(p(r[c]['yield_']*100,2)+'%' for c in C)} | {r['area_overhead']*100:.0f}% |")
A("")
A("The global spare pool wins at every size; the brain-style local groups and mirrored halves fail in the worst case. (Spread over the whole tower, 'any 8 of 16' storage is the same arithmetic as the spare pool.)")
A("")
A("**2c. Return fire on a lane word.** With the latch the word is exact 99.99999% / 100% / 100%; one repeat makes the worst-case wrong word 4e-15. Return fire is not needed on lanes; it matters for routes and the software link.")
A("")
A("**2d. Software runtimes by case.** From Result tables of `CORE-QUBITS-SOFTWARE-FROM-the-IDEAS-2026-11-18.md` 4.3l and Sections 8 and 9 of `STUBS-VS-the-IDEAS-2026-11-18.md`: the winner's time is 14.9 / 3.0 / 0.93 ns per instruction (worst / middle / best); the failsafe stack adds 1.8% / 2.5% / 4.5%; background backup adds under 2% below about 90% load; the thin wall adds 4.5 ns (bypass) to 8.6 ns (shoot-through) in the worst case.")
A("")
A("## 3. Each invention marked helped or not, by lever")
A("")
A("H = helped, N = no help, - = does not apply, E = a tie with what is on record.")
A("")
A("| Lever (the idea) | Chip line | CPU package | Core | Qubits | Original six | Software |")
A("|---|---|---|---|---|---|---|")
for row in [("Veins and loops routing ()","H","H","-","-","-","H (winner)"),("HoldGate and TwinPath","H","H","-","-","-","H"),("Spare lanes, reroute (A6)","H","H","H (via feed)","-","-","H"),("Latch, timing, volleys ( to )","H","-","-","-","-","H"),("Return fire, repeats","-","-","-","-","-","H"),("Exact whole arithmetic ()","-","-","-","-","-","H"),("DMZ, key mesh, shielded volleys","-","-","-","-","-","H (R1, R2)"),("Key families (games, mazes, puzzle, organic)","-","-","-","-","-","E (tie)"),("Prism-angle router (item 16)","N (match) / H (latency)","N","-","-","-","N (match) / H (latency)"),("Brain signalling and storage (item 18)","N (spares) / E","N","-","-","-","H (lateral inhibition, mirrored halves)"),("Thin wall, shoot-through at speeds and lengths (items 21, 22)","-","-","-","-","-","N (costs worst-case match)"),("One-way relay (item 20)","-","-","-","-","-","N (fails R1 worst case)"),("Majority vote of reads","-","-","-","H (classical)","-","-"),("Check, cutoff, self diagnostic (, )","H","H","H","-","-","H"),("Priority sort, backup, learning ()","-","-","-","-","-","H (below 90% load)")]:
    A("| "+" | ".join(row)+" |")
A("")
A("## 4. The rules applied as constraints")
A("")
A(" (R1 never take others' data, R2 always protect all data, R3 always run perfectly) is applied to the software only (the hardware inventions carry no other side's data). Passing R1, R2 and practical R3: the full DMZ winner, and the winner with lateral inhibition and mirrored halves (STUBS-VS-the-IDEAS Section 6). The thin wall and the one-way relay are therefore not used in the best software setup.")
A("")
A("## 5. My improvements, as numbered choices (CHOICES until project picks)")
A("")
A("1. **Choice 1:** keep the global spare pool (A6, 5% to 10%) for lane sets and towers; do not use local groups or mirrored halves for lanes (at 4,096 lanes: worst-case yield 0% to 0.14%, middle 6% to 66%).")
A("2. **Choice 2:** veins with 8 branches plus HoldGate and TwinPath for tile and tower routing (route time 1.6 / 0.09 / 0.004 ns against 4.0 / 0.4 / 0.04 without HoldGate and TwinPath).")
A("3. **Choice 3:** optional prism-angle router on non-critical lookups only: 50 to 60 times faster route time, 85% to 100% match, so it needs two repeats and does not replace veins.")
A("4. **Choice 4:** at the translator's table, lateral inhibition plus mirrored halves (worst-case match 99.9983% to 99.9998%; still working when the table is halved).")
A("5. **Choice 5:** the check, cutoff and latch together on every software link (wrong words 7e-12 / 5e-14 / 2e-16 per word for 1.8% / 2.5% / 4.5% of speed).")
A("6. **Choice 6:** backup in the background, never inline, and only below about 90% load.")
A("7. **Choice 7:** do not use the thin wall or the one-way relay in the software while 'always run perfectly' means 100% in the worst case.")
A("8. **Choice 8:** majority vote of 3 or 5 reads for any qubit readout.")
A("optional conclusions beyond these numbers are in `SEALED-OPTIONAL-CONCLUSIONS-2026-11-18.md` (not here).")
A("")
A("## 6. Open items (hint-free)")
A("")
for t in ["Real lane failure rate and light margin of a built link (the model uses 0.1% to 4%).","Real beam spread of a prism-angle router.","Real mixing loss and timing tolerance of a thin wall.","Real structure of the words (decides whether any shortest form is shorter).","Real command frequencies of the workload (decides the short-path size).","Real server uptime.","What the original six are each to run for.","The 4 open software stubs (prices, short-path size, pure version, platform name) and the overflow answer; see `STUBS-VS-the-IDEAS-2026-11-18.md`, with pictures in `visuals-open-2026-11-18/`."]: A("- "+t)
A("")
A("## 7. Method and checks")
A("`work-allinv-2026-11-18/all_inv.py` (routing, yield, return fire, qubit vote, software runtimes), `stubs_test.py`, `rules_check.py`, `ops_check.py`, `runtime_check.py`, `failsafe_check.py`. Baselines are copied from `rb_summary.json` and `core_sims.json` and were not rerun; `rb_sealed.py` was not run. Nuclear, military and any money, export or filing item were not touched.")
open('../ALL-INVENTIONS-PASS-2026-11-18.md','w').write("\n".join(L)+"\n")

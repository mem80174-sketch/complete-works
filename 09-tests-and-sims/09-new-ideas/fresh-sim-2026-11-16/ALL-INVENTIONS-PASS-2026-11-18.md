# All-inventions pass, 18 Nov 2026 

PRIVATE. Written for the project. The words: (2:02 PM): " 🙏"; (2:18 PM): " 😃😄🤗☺️💛💛💛"; (2:32 PM): . **'Double instructions' has no earlier source in the log; it is read as the twice-given ask (the 1:22 PM and 2:02 PM asks) to max all inventions while the software is finished. Say if you meant something else.**

Rules kept: the-only baselines (taken from the saved results, not rerun); my improvements only as numbered choices (Section 5) or in the sealed file; hint-free open items; secrets named only; worst, middle and best everywhere; nuclear stays in its own folder (`../reactor-and-portfolio/`, not in this pass); military stays generic; `rb_sealed.py` was not rerun; no money, sending or filing. Every figure marked (A) is my assumption.

## 1. Invention by invention: the baseline, what helped, runtimes, what is open

'Runtime' here means the modelled time or feed rate each invention was measured in: feed in TB/s and cores fed for the chip pieces, route and lookup time in ns, readout error for the qubits, ns and energy per instruction for the software. Levers act on different quantities, so they are reported side by side and NOT multiplied into the TB/s figures.

| Invention | The-only baseline (worst / middle / best) | Best result with today's levers (worst / middle / best) | Helped | Not helped | Open items (hint-free) |
|---|---|---|---|---|---|
| Optical memory / chip line (K01 to K32) | feed TB/s: Gen-1 today 30.2 / 60.1 / 131.6 (paper 110.6); Gen-2 ceiling 4,223.7 / 8,603.0 / 18,850.8 (paper 14,942.2); Gen-4 high 33,628.9 / 67,908.6 / 149,201.9 (paper 118,554.6) | route at 4,096 endpoints: veins with 8 branches, HoldGate and TwinPath on: success 98.6% / 100.0% / 100.0%, route time 1.624 / 0.088 / 0.004 ns (without HoldGate and TwinPath: 4.000 / 0.400 / 0.040 ns); the A6 global spares 5%: lane-set yield 99.91% / 100.00% / 100.00% | veins routing; HoldGate; TwinPath; A6 spares; latch deskew (lane word 99.99999% to 100%) | brain-style local groups and mirrored halves for lane spares (worse than the global spares); prism router (match); DMZ, wall, relay (no secrets on lanes) | real lane failure rate; real light margin of a built link; which tiles share a hub |
| CPU package (9 pieces) | towers feed, Gen-1 today, 2 towers x 1,024 lanes: TB/s 1.26 / 2.5 / 5.49, cores fed 63 / 379 / 1,714 | Gen-2 near, 4 towers x 4,096 lanes: 14.83 / 29.73 / 64.55 TB/s, cores fed 742 / 4,504 / 20,171 (the saved result, unchanged); tower yield with the 5% spares at 4,096 lanes as above | A6 spares (tower yield); veins routing inside a tower; HoldGate | local erasure groups and mirroring (at 4,096 lanes: worst-case yield 0% to 0.14%, middle 6% to 66%, against 99.9% and 100% for the spares) | tower lane count per package; real spare cost in area |
| Core | cores fed at Gen-2 ceiling: 211,186 / 1,303,482 / 5,890,869 (4,224 / 8,603 / 18,851 TB/s) | unchanged: its feed is the chip line's feed | feed-side levers above (spares, routing) | all security and wall levers (no secrets in the feed) | what one core needs per second; core count per tower |
| Qubits | no quantum figure in the saved results; readout stays classical | classical majority vote: worst case readout error 1e-2 for one read falls to 3.0e-04 / 9.9e-06 / 3.4e-07 with 3 / 5 / 7 reads; middle 1e-3 falls to 3.0e-06 (3 reads); best 1e-4 falls to 3.0e-08 (3 reads) | majority vote of the readout (a classical error fix) | everything else; no quantum advantage claimed or tested | whether any qubit step is needed in the match path (it was not); a measured readout error |
| Original six (PPA-1 to PPA-6) | the saved shell, media and heat results in `REDO-ALL-INVENTIONS-2026-11-18.md` Section 5 (not rerun) | unchanged | none of today's levers apply (vehicle, fibre-ice module, hull, power island, orbital blocks, fab park carry no matched code, wall or lane routing) | all | their own runtime model does not exist: what each is to run for and how long |
| Software (translator) | open until today; the arithmetic exact; plan of tiers | direct (no DMZ): match 99.9983% / 100.0000% / 100.0000%, 5.82 / 1.83 / 0.67 ns; full DMZ winner (veins8, Dos pair-sum 3-key mesh, two repeats): match 99.9983% / 100.0000% / 100.0000%, 14.92 / 3.02 / 0.93 ns, 20.3 / 12.2 / 6.2 pJ per instruction (20,000 instructions) | the DMZ winner; arithmetic; latch; two repeats; check and cutoff; lateral inhibition and mirrored halves (worst case 99.9998%) | thin wall (bypass 98.1% / 100.0% / 100.0%); shoot-through (92.1% worst); the one-way relay (97.6% worst); prism router; the games and puzzle keys (tie) | the 4 open stubs of `STUBS-VS-the-IDEAS-2026-11-18.md` (items 10, 12, 18, 19) and the overflow answer |

## 2. Details behind the table

**2a. Routing at the tile and tower sizes (route only, worst / middle / best).** 4,096 endpoints (1,024 and 2,048 give the same top rows):

| Route (the modifiers: spares / HoldGate / TwinPath) | Success | Route time ns |
|---|---|---|
| none (000) | 0.0% / 0.0% / 0.0% | 0.000 / 0.000 / 0.000 |
| table (000) | 0.0% / 0.0% / 1.7% | 0.300 / 0.100 / 0.050 |
| tree8 (011) | 84.5% / 96.1% / 99.6% | 1.624 / 0.088 / 0.004 |
| roots8 (011) | 71.5% / 92.3% / 99.2% | 1.624 / 0.088 / 0.004 |
| veins4 (011) | 94.3% / 99.9% / 100.0% | 2.436 / 0.132 / 0.007 |
| veins8 (000) | 98.6% / 100.0% / 100.0% | 4.000 / 0.400 / 0.040 |
| veins8 (011) | 98.6% / 100.0% / 100.0% | 1.624 / 0.088 / 0.004 |
| veins8 (111) | 98.6% / 100.0% / 100.0% | 1.624 / 0.088 / 0.004 |
| prism16 (011) | 88.4% / 97.0% / 99.7% | 0.024 / 0.013 / 0.007 |
| prism32 (011) | 73.3% / 97.0% / 99.7% | 0.024 / 0.013 / 0.007 |

**2b. Tower and lane-set yield (lane failure 4% / 1% / 0.1% (A)).** Share of lane sets with enough good lanes, and area added:

| Lanes | Option | Yield worst / middle / best | Area added |
|---:|---|---|---:|
| 1,024 | no spares | 0.00% / 0.00% / 35.90% | 0% |
| 1,024 | the A6 spares 5% (global pool) | 94.97% / 100.00% / 100.00% | 5% |
| 1,024 | the A6 spares 10% (global pool) | 100.00% / 100.00% / 100.00% | 10% |
| 1,024 | groups of 16 with 1 spare each (brain-style local) | 0.01% / 49.48% / 99.24% | 6% |
| 1,024 | groups of 16 with 2 spares each | 20.79% / 96.80% / 100.00% | 12% |
| 1,024 | mirrored halves (two full copies, brain hemispheres) | 19.40% / 90.27% / 99.90% | 100% |
| 2,048 | no spares | 0.00% / 0.00% / 12.89% | 0% |
| 2,048 | the A6 spares 5% (global pool) | 98.79% / 100.00% / 100.00% | 5% |
| 2,048 | the A6 spares 10% (global pool) | 100.00% / 100.00% / 100.00% | 10% |
| 2,048 | groups of 16 with 1 spare each (brain-style local) | 0.00% / 24.48% / 98.49% | 6% |
| 2,048 | groups of 16 with 2 spares each | 4.32% / 93.70% / 99.99% | 12% |
| 2,048 | mirrored halves (two full copies, brain hemispheres) | 3.76% / 81.48% / 99.80% | 100% |
| 4,096 | no spares | 0.00% / 0.00% / 1.66% | 0% |
| 4,096 | the A6 spares 5% (global pool) | 99.91% / 100.00% / 100.00% | 5% |
| 4,096 | the A6 spares 10% (global pool) | 100.00% / 100.00% / 100.00% | 10% |
| 4,096 | groups of 16 with 1 spare each (brain-style local) | 0.00% / 6.00% / 97.00% | 6% |
| 4,096 | groups of 16 with 2 spares each | 0.19% / 87.80% / 99.99% | 12% |
| 4,096 | mirrored halves (two full copies, brain hemispheres) | 0.14% / 66.39% / 99.59% | 100% |

The global spare pool wins at every size; the brain-style local groups and mirrored halves fail in the worst case. (Spread over the whole tower, 'any 8 of 16' storage is the same arithmetic as the spare pool.)

**2c. Return fire on a lane word.** With the latch the word is exact 99.99999% / 100% / 100%; one repeat makes the worst-case wrong word 4e-15. Return fire is not needed on lanes; it matters for routes and the software link.

**2d. Software runtimes by case.** From Result tables of `CORE-QUBITS-SOFTWARE-FROM-the-IDEAS-2026-11-18.md` 4.3l and Sections 8 and 9 of `STUBS-VS-the-IDEAS-2026-11-18.md`: the winner's time is 14.9 / 3.0 / 0.93 ns per instruction (worst / middle / best); the failsafe stack adds 1.8% / 2.5% / 4.5%; background backup adds under 2% below about 90% load; the thin wall adds 4.5 ns (bypass) to 8.6 ns (shoot-through) in the worst case.

## 3. Each invention marked helped or not, by lever

H = helped, N = no help, - = does not apply, E = a tie with what is on record.

| Lever (the idea) | Chip line | CPU package | Core | Qubits | Original six | Software |
|---|---|---|---|---|---|---|
| Veins and loops routing  | H | H | - | - | - | H (winner) |
| HoldGate and TwinPath | H | H | - | - | - | H |
| Spare lanes, reroute (A6) | H | H | H (via feed) | - | - | H |
| Latch, timing, volleys (to) | H | - | - | - | - | H |
| Return fire, repeats | - | - | - | - | - | H |
| Exact whole arithmetic  | - | - | - | - | - | H |
| DMZ, key mesh, shielded volleys | - | - | - | - | - | H (R1, R2) |
| Key families (games, mazes, puzzle, organic) | - | - | - | - | - | E (tie) |
| Prism-angle router (item 16) | N (match) / H (latency) | N | - | - | - | N (match) / H (latency) |
| Brain signalling and storage (item 18) | N (spares) / E | N | - | - | - | H (lateral inhibition, mirrored halves) |
| Thin wall, shoot-through at speeds and lengths (items 21, 22) | - | - | - | - | - | N (costs worst-case match) |
| One-way relay (item 20) | - | - | - | - | - | N (fails R1 worst case) |
| Majority vote of reads | - | - | - | H (classical) | - | - |
| Check, cutoff, self diagnostic  | H | H | H | - | - | H |
| Priority sort, backup, learning  | - | - | - | - | - | H (below 90% load) |

## 4. The rules applied as constraints

 (R1 never take others' data, R2 always protect all data, R3 always run perfectly) is applied to the software only (the hardware inventions carry no other side's data). Passing R1, R2 and practical R3: the full DMZ winner, and the winner with lateral inhibition and mirrored halves (STUBS-VS-the-IDEAS Section 6). The thin wall and the one-way relay are therefore not used in the best software setup.

## 5. My improvements, as numbered choices (CHOICES until project picks)

1. **Choice 1:** keep the global spare pool (A6, 5% to 10%) for lane sets and towers; do not use local groups or mirrored halves for lanes (at 4,096 lanes: worst-case yield 0% to 0.14%, middle 6% to 66%).
2. **Choice 2:** veins with 8 branches plus HoldGate and TwinPath for tile and tower routing (route time 1.6 / 0.09 / 0.004 ns against 4.0 / 0.4 / 0.04 without HoldGate and TwinPath).
3. **Choice 3:** optional prism-angle router on non-critical lookups only: 50 to 60 times faster route time, 85% to 100% match, so it needs two repeats and does not replace veins.
4. **Choice 4:** at the translator's table, lateral inhibition plus mirrored halves (worst-case match 99.9983% to 99.9998%; still working when the table is halved).
5. **Choice 5:** the check, cutoff and latch together on every software link (wrong words 7e-12 / 5e-14 / 2e-16 per word for 1.8% / 2.5% / 4.5% of speed).
6. **Choice 6:** backup in the background, never inline, and only below about 90% load.
7. **Choice 7:** do not use the thin wall or the one-way relay in the software while 'always run perfectly' means 100% in the worst case.
8. **Choice 8:** majority vote of 3 or 5 reads for any qubit readout.
optional conclusions beyond these numbers are in `SEALED-OPTIONAL-CONCLUSIONS-2026-11-18.md` (not here).

## 6. Open items (hint-free)

- Real lane failure rate and light margin of a built link (the model uses 0.1% to 4%).
- Real beam spread of a prism-angle router.
- Real mixing loss and timing tolerance of a thin wall.
- Real structure of the words (decides whether any shortest form is shorter).
- Real command frequencies of the workload (decides the short-path size).
- Real server uptime.
- What the original six are each to run for.
- The 4 open software stubs (prices, short-path size, pure version, platform name) and the overflow answer; see `STUBS-VS-the-IDEAS-2026-11-18.md`, with pictures in `visuals-open-2026-11-18/`.

## 7. Method and checks
`work-allinv-2026-11-18/all_inv.py` (routing, yield, return fire, qubit vote, software runtimes), `stubs_test.py`, `rules_check.py`, `ops_check.py`, `runtime_check.py`, `failsafe_check.py`. Baselines are copied from `rb_summary.json` and `core_sims.json` and were not rerun; `rb_sealed.py` was not run. Nuclear, military and any money, export or filing item were not touched.

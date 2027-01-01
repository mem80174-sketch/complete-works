# What still needs lab proof (neutral list, fresh pass 16 Nov 2026 PT)

PRIVATE. Neutral list: each item is something the simulations ASSUME or ESTIMATE that only a physical test can confirm. It is not a list of weaknesses, and not legal advice. Grouped by area. Items 1–46 are carried from the fresh base-v6 system check (`work/prism-concept/base-v6/results/system_check_v6.json`, same 46 as before the pass). Items 47 onward are new in this pass.

| # | Area | Item |
|---|---|---|
| 1 | thermal | ring drift, athermal ring (A: 0.008 nm/K, TiO2/polymer clad), Private 30 C loop |
| 2 | thermal | ring drift, athermal ring (A: 0.008 nm/K, TiO2/polymer clad), Commercial 45 C loop |
| 3 | thermal | ring drift, athermal ring (A: 0.008 nm/K, TiO2/polymer clad), Military (+5 C, extended range) |
| 4 | thermal | comb laser wavelength drift (tray module with TEC, A: +/-0.5 K, 0.1 nm/K) |
| 5 | power | core droop on 50 % activity step, hub tile (feed-forward from latch count) |
| 6 | power | core droop on 50 % activity step, receiving end only (local sensing) |
| 7 | power | core droop on 50 % activity step, both ends (local sensing) |
| 8 | timing | metastability, 2-flop synchronizer at 2 GHz word clock, 1e7 lanes |
| 9 | timing | metastability, 3-flop synchronizer at 2 GHz word clock, 1e7 lanes |
| 10 | timing | metastability, 2-flop synchronizer at 1 GHz word clock, 1e7 lanes |
| 11 | timing | error recovery: CRC fail -> replay; count mismatch -> resend full held state |
| 12 | failure_modes | tray laser failure -> rack shelf backup |
| 13 | failure_modes | hub tile failure |
| 14 | control | package regulator feed-forward loop (A: delay 2e-06 s, gain K=min(0.4/T, inner/10)) |
| 15 | control | light routing loop (A: delay 0.0001 s, gain K=min(0.4/T, inner/10)) |
| 16 | control | energy storage dispatch loop (A: delay 0.05 s, gain K=min(0.4/T, inner/10)) |
| 17 | control | coolant valves loop (A: delay 2 s, gain K=min(0.4/T, inner/10)) |
| 18 | control | pumps loop (A: delay 5 s, gain K=min(0.4/T, inner/10)) |
| 19 | control | grid ramp shaping loop (A: delay 30 s, gain K=min(0.4/T, inner/10)) |
| 20 | control | job placement loop (A: delay 120 s, gain K=min(0.4/T, inner/10)) |
| 21 | control | job placement herding (jobs chase changing latches -> more changes there) |
| 22 | mechanical | die-to-base shift at coupler, glass core (B2), assembly (200 K) |
| 23 | mechanical | die-to-base shift at coupler, glass core (B2), operating cycle (60 K) |
| 24 | mechanical | die-to-base shift at coupler, silicon interposer (B1) on organic, assembly (200 K) |
| 25 | mechanical | die-to-base shift at coupler, silicon interposer (B1) on organic, operating cycle (60 K) |
| 26 | mechanical | die-to-base shift at coupler, CoWoS-L organic + Si bridges (B0opt), assembly (200 K) |
| 27 | mechanical | die-to-base shift at coupler, CoWoS-L organic + Si bridges (B0opt), operating cycle (60 K) |
| 28 | mechanical | die-to-base shift at coupler, CoWoS-L + light bridges, AFTER FIX (couplers on the Si bridge, fibre on CTE-matched block) |
| 29 | mechanical | glass panel warpage |
| 30 | yield | package assembly yield pref Gen-1|Value|T3 Datacentre |
| 31 | yield | package assembly yield pref Gen-1|Value|T3 Datacentre + tile rework |
| 32 | yield | package assembly yield pref Gen-2|Best|T4 Hyperscale |
| 33 | yield | package assembly yield pref Gen-2|Best|T4 Hyperscale + tile rework |
| 34 | yield | package assembly yield base_B1 Gen-1|Value|T3 Datacentre |
| 35 | yield | package assembly yield base_B1 Gen-1|Value|T3 Datacentre + tile rework |
| 36 | yield | package assembly yield base_B1 Gen-2|Best|T4 Hyperscale |
| 37 | yield | package assembly yield base_B1 Gen-2|Best|T4 Hyperscale + tile rework |
| 38 | yield | package assembly yield base_B0opt Gen-1|Value|T3 Datacentre |
| 39 | yield | package assembly yield base_B0opt Gen-1|Value|T3 Datacentre + tile rework |
| 40 | yield | package assembly yield base_B0opt Gen-2|Best|T4 Hyperscale |
| 41 | yield | package assembly yield base_B0opt Gen-2|Best|T4 Hyperscale + tile rework |
| 42 | testability | tile known-good test |
| 43 | testability | in-package self test |
| 44 | reliability | laser life with latch gating |
| 45 | reliability | glass through-via thermal cycling |
| 46 | reliability | photodiode / latch ageing |
| 47 | optical/model | Link-model results depend on the random-number path (±0.2 % at T4 Best, up to ±2.8 % at T2); measured link margins are needed to pin the boundary cells |
| 48 | endpoint | Endpoint layer carrying capacity at 30 µm pitch / 50 % I/O area (sets Gen-2 Best T4 delivered 14,730 vs built 15,237 TB/s) |
| 49 | CPU | Optical die-to-die energy in a CPU package (0.16–0.27 pJ/b assumed incl. gated laser) vs ~0.3–2 pJ/b electrical |
| 50 | CPU | Fraction of CPU power that is long/off-die data movement in real server workloads (Monte-Carlo range assumed) |
| 51 | CPU | Latency of an optical hop plus latch (sets the 13–28 % DRAM and 21–36 % core-to-core latency cuts) |
| 52 | CPU | Package yield with 16 light tiles on a bridge base (90.4 % assumed) and on glass (73.8 %) |
| 53 | vent | Valve / flap response time at package level (0.2 s assumed), board 0.5 s, tray 1 s, rack 3 s |
| 54 | vent | Thermal time constant die→coolant (1 s liquid, 8 s air assumed) and the split of thermal resistance (50/30/20 % conduction/convection/coolant) |
| 55 | vent | How far ahead the latch activity signal and the job scheduler can see a load step (0–1 s assumed) |
| 56 | vent | Minimum safe thermal margin with fast predictive valves (5 % floor assumed: sensor accuracy + ageing) |
| 57 | vent | Mean-temperature rise (+1–12 K) vs swing reduction: net wear-out and solder-fatigue life (Arrhenius 0.7 eV, Coffin–Manson n=2 assumed) |
| 58 | vent | Valve / damper failure rate (MTBF 200k–1M h assumed) and fail-open behaviour |
| 59 | vent | Valve pressure-drop penalty (+5 % per valved level assumed) |
| 60 | supply | US glass-core plant reaching volume (end-2026 target) — sets the best tier's 30-month timeline |
| 61 | supply | US HBM packaging (Q3 2029) — sets every all-US timeline |
| 62 | optics | Prism / tap turning faces: total internal reflection margin with the real backing (air, coolant, oxide, underfill) and beam spread; mirror-coat reflectivity (0.98–0.995 assumed). Fallbacks: report §25 F1 |
| 63 | thermal | Two-phase in-stack cooling C5 (30 mm²K/W cavity, 6.5 top). Gen-2 ceiling drops 55 % on C4 (§25 F8) |
| 64 | optics | Athermal ring filters holding 64 colours; Gen-2 ceiling drops 66 % at 32 colours (§25 F7) |
| 65 | thermal | Hollow coolant-core tower (20–30 % core): needs invention + side-wall vs core heat split (§22) |
| 66 | thermal | Oval pin fins: heat transfer at equal pump power (crude 1.36×, parallel 2-D +26–39 %) — needs 3-D CFD and a test (§24) |
| 67 | thermal/model | Coolant inlet below 30 °C (sea, lake, fjord builds, §23): model margin is linear and extrapolated |
| 68 | optics | Beam entry tilt tolerance (±1.6–3.8° for 0.5 dB) and facet back-reflection in the real assembly (§24) |
| 69 | timing | 25 Gb/s latch as a fallback (+1.1 % at Gen-2 ceiling in the model; §25 F3) |
| 70 | Gen-3/4 | C6a/C6b/C7 cooling levels, 40–64 Gb/s latches, 0.25–0.45 pJ/b memory energy (all assumed; §22.5) |
| 71 | space | Radiator emissivity switching range 0.32–0.9 and two-phase loop in micro-gravity (§21) |
| 72 | acoustic | Piezo valve 5 ms response and life (§20) |
| 73 | cooling | Ribbed / spiral tower wall cooling gain (rests on a linear side-cooling assumption; parallel-env-angles §5) |
| 74 | optics | Prism face angle tolerance and real underfill index (LN fails above n ≈ 1.5 at 47°; parallel §4.1) |
| 75 | optics | Gen-1 today light-budget step (merged model: −8.3 % at 1 dB extra loss) |
| 76 | space | Ceramic radiator end-of-life emissivity (+15 % vs +40 % area margin) |
| 77 | acoustic/optics | Latch-error-steered micro-aligner bandwidth and drift |
| 78 | cooling | Elongated (2.6–3:1) pin merit in 3-D with real coolant Pr (CFD then test) |
| 79 | cooling | Leaf-vein loop network flow under a clog (real manifold) |
| 80 | hot (optional-suggested) | DRAM / latch data retention at 95–105 °C (§28.1) |
| 81 | hot | Laser and detector life and dark current at 105 °C (§28.1) |
| 82 | hot | Solder / bond fatigue with 105 °C cycling (§28.1) |
| 83 | power | Predictive margin cut (−5 points) vs core droop 3 % at a 50 % step; needs on-base decoupling (§28.2) |
| 84 | latch | More latches per path / latches inside the tower: energy and endpoint heat (§31 #9); bidirectional lanes (§31 #10b) |
| 85 | storage | Latch-predicted PCM store charge / discharge on Earth (§29) |
| 86 | space | Sunshade / OSR reduction of absorbed environment on a representative orbit or thermal-vac test (A: ENV 150→50; §34) |
| 87 | magnetic | Stray-field map at the lasers / latches with MHD or bearing magnets plus yoke, Halbach and distance, before any mu-metal can is sized (§34) |
| 88 | cooling | GaInSn MHD pump compatibility, barriers against Al attack, and optical bit-error rate in the residual field (§34) |
| 89 | latch | If an MRAM-style HoldGate cell is pursued: retention at 95–105 °C, and field immunity of neighbouring optics (§34) |
| 90 | storage | Sealed tallow / lard PCM aging (rancidity, melt-point drift) only if that Earth-store alternate is actually used (§34) |
| 91 | power | Tray/rack electrical-buffer droop response versus the 3 % core-droop note (extends item 83; §34.4) |
| 92 | thermal/packaging | Confirm a ~160 L/min class CDU / hose / connector set can be packaged with a T4 module at the already-modelled wall power (independent check 7; integration test, not new physics). Added 17 Nov 2026, 2:53 AM recheck. |

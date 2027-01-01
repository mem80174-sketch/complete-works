# CANAL-LOCK-LEFTOVERS-REPORT - canal-lock rooms, extra parallel channels and Christmascene geometry vs the Wave-2 public leftovers (Dec 11, 2026)

Run: Fri Dec 11, 2026, evening PT (America/Los_Angeles). . Public families only. Builds on ALL-AGAINST-ALL-PUBLIC-WAVE2-DEC11 (Wave 2). Simulation and report only: no packet, spec, filing card, claim file, PDF or permission outside this folder was touched. No claim work and no claim text. Nothing was built, bench-tested, filed, sent or posted.

Tags: [PUBLISHED] as printed by a named source, [DERIVED] arithmetic on published or textbook relations, [MODELED] output of this run, [ASSUMED] an input chosen for a sweep or a representative value that must be replaced by a datasheet or a measurement. Numbers are printed exactly as the script wrote them (full precision, no rounding). Every figure is a paper model and needs bench verification before any performance statement leaves draft. Published materials and the published Christmascene molecule are bars only and are never claimed on their own.

Determinism: two separate runs of sims/sim_canal_lock_leftovers.py gave identical results; canonical results SHA-256 4cc5707ff39d332eb3ad5ab2ac07f26926e247362ca7b34c6d1b82eab5723f5b, results file SHA-256 957c34fe15419d4b13fe61f0df3882f2ae98feb88167560d89e01efe43c48b71.

## 1. Scoreboard: the 4 Wave-2 leftovers, before vs after (all [MODELED] unless tagged)

| Leftover | Wave-2 figure | New figure | Winning setup | Honest cost or limit |
|---|---|---|---|---|
| 1. physically consistent spoof (all 4 channels moved together) | catch 0.121 [MODELED], gap 0.879 [MODELED] | catch 1 [MODELED], gap 0 [MODELED] | canal-lock room + 2 extra orthogonal channels + keyed challenge + closed-hold step check | false reject 0.01175 [MODELED]; a consistent change on every channel including the extra ones is caught only 0.009 [MODELED] |
| 2. two-stage core-mantle resonance peak | peak 24.6427 [MODELED] (rise 14.5886 [MODELED] over single stage 10.0541 [DERIVED]) | peak 4.3404695548557894 [MODELED] | tmd_core_m0.2_f0_t0.9_z0.2 (parallel tuned-mass bypass channel on the core) | band -51.22848581420289 [MODELED] vs -51.24948233571983 [MODELED] (gives up 0.02099652151694187 [MODELED] dB); added mass 0.6 [DERIVED] kg per kg payload (0.2 [ASSUMED] of the core mass); tuned-mass stroke 7.769821651732848 [MODELED] x base motion |
| 3. graphite heated through its face | penalty 224.909 [MODELED] vs copper 44.518 [MODELED] (lumped formula) | 2-D model: 1 mm graphite with radial edge-on channels 18.492863610789808 [MODELED] vs copper 51.99723559446349 [MODELED]; equal-mass best 6.926291465737231 [MODELED] | td0mm_edge_on_radial_graphite_f1; best without ideal radial branching td0.3mm_edge_on_random_graphite_f0.3 at 9.988291595122254 [MODELED] | the 2-D model also shows the Wave-2 hybrid figure 5.18007 [MODELED] rises to 34.37485658222468 [MODELED] once the graphite through-plane path is counted |
| 4. 055 graphene layer optical cost | 0.0227478 [MODELED] per layer; relay 0.966287 [MODELED] with 1 full layer | relay 0.9840331658487711 [MODELED] at 1000 ohm/sq (square rib grid, 8 layers in the ribs) | open clear apertures with graphene ribs | only wins when the needed conductance is below one full layer; at 125 ohm/sq the square grid is 0.01438110452017416 [MODELED] below the full sheet |

## 2. Leftover 1 - canal-lock signal admission room + extra orthogonal channels

Model: the Wave-2 synthetic plant (shared AR(1) 0.995 [ASSUMED] state, sd 0.8 [ASSUMED], operating cycle 0.6 [ASSUMED] at period 50 [ASSUMED] samples) feeds 4 main channels (optical, thermal, acoustic, electrical; gains 1, 0.8, 0.6, 1.2 [ASSUMED]; thermal lag 2 [ASSUMED]) plus 2 extra orthogonal channels (impedance gain 0.9 lag 1, timing/phase gain 0.7 lag 3 [ASSUMED]) on a separate sensing path the attacker of the main path does not reach [ASSUMED]. Sensor noise sd 0.1 [ASSUMED]. Each block is 64 [ASSUMED] samples: samples 0 to 31 fill Lock Chamber 1 with the upstream gate open, then the upstream gate closes and the held state only relaxes (tau 200 [ASSUMED] samples) while a keyed 32 [ASSUMED]-bit plus/minus-1 perturbation (amplitude 0.1 [ASSUMED] state units, low-pass alpha 0.3 [ASSUMED]) is driven into the held state. Checks: C1 extra-channel cross-check (predict the extra channels from the main ones), C2 keyed challenge response (fitted response amplitude vs the expected one), C3 closed-hold step (CUSUM on the held-state residual). The downstream gate opens only if every check passes; any flag diverts the block to the dump/bleed lane. Thresholds are set on 4000 [ASSUMED] normal blocks for a joint false reject of 0.01 [ASSUMED] and scored on 4000 fresh normal blocks and 1000 [ASSUMED] blocks per attack type. Spoof size 0.5 [ASSUMED] state sd as in Wave 2.

Attack types: K1 Wave-2 type consistent spoof on the 4 main channels (onset anywhere in the block); K2 same change present before admission; K3 consistent change on all 6 channels before admission (sensor-equivalent to a genuine input); K4 replay of a recorded block (old key) on all 6 channels; K6 a real step inside the closed chamber; K7 a slow ramp inside the closed chamber.

| Setup | false reject | K1_wave2_consistent_spoof_main4 | K2_pre_admission_consistent_main4 | K3_pre_admission_consistent_all6 | K4_replay_all6_old_key | K6_in_chamber_step_during_dwell | K7_in_chamber_slow_ramp_during_dwell |
|---|---|---|---|---|---|---|---|
| extra_channels_only_no_lock | 0.00975 [MODELED] | 1 [MODELED] | 1 [MODELED] | 0.013 [MODELED] | 0.011 [MODELED] | 0.004 [MODELED] | 0.012 [MODELED] |
| full_canal_lock_plus_extra_channels | 0.01175 [MODELED] | 1 [MODELED] | 1 [MODELED] | 0.009 [MODELED] | 0.766 [MODELED] | 1 [MODELED] | 0.006 [MODELED] |
| lock_challenge_and_hold_main4_only | 0.0115 [MODELED] | 0.491 [MODELED] | 0.014 [MODELED] | 0.007 [MODELED] | 0.696 [MODELED] | 1 [MODELED] | 0.008 [MODELED] |

Single checks inside the full setup (each alone at 0.01 [ASSUMED] false reject):

| Check | K1_wave2_consistent_spoof_main4 | K2_pre_admission_consistent_main4 | K3_pre_admission_consistent_all6 | K4_replay_all6_old_key | K6_in_chamber_step_during_dwell | K7_in_chamber_slow_ramp_during_dwell |
|---|---|---|---|---|---|---|
| C1_extra_channel_cross_check | 1 [MODELED] | 1 [MODELED] | 0.013 [MODELED] | 0.011 [MODELED] | 0.004 [MODELED] | 0.012 [MODELED] |
| C2_keyed_challenge_response | 0.232 [MODELED] | 0.01 [MODELED] | 0.006 [MODELED] | 0.804 [MODELED] | 0.639 [MODELED] | 0.015 [MODELED] |
| C3_closed_hold_step | 0.489 [MODELED] | 0.01 [MODELED] | 0.01 [MODELED] | 0.214 [MODELED] | 1 [MODELED] | 0.016 [MODELED] |

Lock cycle cost: fill 32 [ASSUMED], seal 2 [ASSUMED], dwell 32 [ASSUMED], open 2 [ASSUMED], drain 8 [ASSUMED] samples; cycle 76 [DERIVED]. Throughput with 1, 2, 3 chambers in rotation: 0.42105263157894735 [DERIVED], 0.8421052631578947 [DERIVED], 1 [DERIVED]; chambers for full throughput 3 [DERIVED]. Added latency: mean 52 [DERIVED] samples, max 68 [DERIVED] samples (at 1000 [ASSUMED] Hz that is 52 [DERIVED] ms mean, 68 [DERIVED] ms max). Chance that a synthetic stream matches a fresh key by luck: 2.3283064365386963e-10 [DERIVED] per block.

Plain reading:
- The Wave-2 gap closes in this model because the extra orthogonal channels sit on a path the spoof does not reach (C1 alone catches K1 and K2 at 1 [MODELED]). Without extra channels, the lock alone (challenge + hold step, main 4 only) catches the Wave-2 type 0.491 [MODELED], and only when the change starts after the seal.
- The closed hold turns any change that starts inside the closed chamber into a visible step (K6 1 [MODELED]), and the keyed challenge catches replay of old blocks at 0.766 [MODELED] (raising the challenge amplitude or dwell would raise this; not swept).
- Honest edge cases: a change that is consistent on every channel, including the extra ones, and already present at admission (K3, 0.009 [MODELED]) cannot be told apart from a genuine input by any sensing check; a slow ramp inside the chamber that follows the hold relaxation (K7, 0.006 [MODELED]) also passes. Closing those needs a commanded reference (what the input should be) or an admission envelope set by policy, not more sensing.

## 3. Leftover 2 - canal-lock staged bleed damping + parallel bypass channels on the two-stage mount

Model: the Wave-2 best two-stage core-mantle mount (core mass ratio 3 [ASSUMED], equal stiffness split 1 [ASSUMED], single-stage fn 2 [ASSUMED] Hz, damping 0.05 [ASSUMED]), base-motion transmissibility from 0.1 to 400 Hz. Reproduced baseline: two-stage peak 24.642719979930256 [MODELED], band -51.24948233571983 [MODELED] dB; single stage peak 10.054082108484296 [DERIVED], band -26.66752818976871 [DERIVED] dB; modes at 1.3664546618115128 [MODELED] and 3.335336294183711 [MODELED] Hz. 316 [MODELED] candidates: extra parallel viscous damper core-to-base (Kelvin), one-chamber lock bleed (spring in series with an orifice dashpot, Maxwell) core-to-base or payload-to-core, staged 2-chamber bleed tuned to both modes, and a parallel tuned-mass bypass channel on the core or on the payload.

| Branch | lowest peak (name) | peak | band dB 10-200 Hz | tuned-mass stroke |
|---|---|---|---|---|
| kelvin | kelvin_c2_extra_zeta_1 | 1.9776119742463676 [MODELED] | -34.46017577911386 [MODELED] | n/a |
| maxwell_bleed_core_base | maxwell_bleed_core_base_kd3_f1_s2 | 2.6304835666670985 [MODELED] | -40.287070298403535 [MODELED] | n/a |
| maxwell_bleed_payload_core | maxwell_bleed_payload_core_kd3_f1_s2 | 14.867169314765535 [MODELED] | -38.62778677318519 [MODELED] | n/a |
| staged_2chamber | staged_2chamber_bleed_core_base_kd1_s2 | 2.957670498193382 [MODELED] | -42.317786973558086 [MODELED] | n/a |
| tmd_core | tmd_core_m0.2_f0_t0.9_z0.2 | 4.3404695548557894 [MODELED] | -51.22848581420289 [MODELED] | 7.769821651732848 [MODELED] |
| tmd_payload | tmd_payload_m0.2_f0_t0.95_z0.2 | 5.787376430502863 [MODELED] | -51.22639534255733 [MODELED] | 13.63905057661212 [MODELED] |

Tuned-mass bypass on the core, best within 1 dB of the Wave-2 band, by added mass (fraction of the core mass), with the fair control of bolting the same mass rigidly to the core:

| Added mass | setup | peak | band dB | band given up dB | rigid same-mass band dB | rigid same-mass peak | stroke |
|---|---|---|---|---|---|---|---|
| m0.02 | tmd_core_m0.02_f0_t1_z0.1 | 11.368992214406353 [MODELED] | -51.24625759386417 [MODELED] | 0.0032247418556607954 [MODELED] | -51.43132660187209 [MODELED] | 24.824722410334445 [MODELED] | 41.70318071575731 [MODELED] |
| m0.05 | tmd_core_m0.05_f0_t0.95_z0.1 | 7.8900754432922735 [MODELED] | -51.2422353448581 [MODELED] | 0.007246990861730751 [MODELED] | -51.69715119947252 [MODELED] | 24.96008361989314 [MODELED] | 23.834179482878056 [MODELED] |
| m0.1 | tmd_core_m0.1_f0_t0.95_z0.2 | 6.133637117703536 [MODELED] | -51.23758186683449 [MODELED] | 0.011900468885343685 [MODELED] | -52.12288268693176 [MODELED] | 25.393373648796885 [MODELED] | 11.909431735283723 [MODELED] |
| m0.2 | tmd_core_m0.2_f0_t0.9_z0.2 | 4.3404695548557894 [MODELED] | -51.22848581420289 [MODELED] | 0.02099652151694187 [MODELED] | -52.916456061391784 [MODELED] | 26.002776206603016 [MODELED] | 7.769821651732848 [MODELED] |

Combo (best tuned-mass bypass + best lock bleed): peak 2.089897921237548 [MODELED], band -40.26909283702892 [MODELED] dB. Lowest peak at any band cost: kelvin_c2_extra_zeta_1, peak 1.9776119742463676 [MODELED], band -34.46017577911386 [MODELED] dB.

Plain reading:
- Every damper that joins the core to the base (extra viscous, one-chamber bleed, staged 2-chamber bleed) flattens the peak but opens a high-frequency path and gives up band isolation (exact band dB per branch in the table above). No such candidate kept the band at or below the Wave-2 -51.24948233571983 [MODELED] dB figure.
- The parallel tuned-mass bypass on the core adds no path from the base, so it keeps the band within 0.02099652151694187 [MODELED] dB while dropping the peak from 24.642719979930256 [MODELED] to 4.3404695548557894 [MODELED], below the single-stage peak. Costs: the added mass, a large tuned-mass stroke, and 1.6879702471888933 [MODELED] dB less band isolation than the same mass bolted on rigidly (which keeps the high peak).
- The lock bleed on payload-to-core lowers the peak only to 14.867169314765535 [MODELED] and also gives up band; the staged lock chambers flatten the peak only by trading band isolation.

## 4. Leftover 3 - extra parallel vertical heat channels (edge-on graphite, copper vias, diamond entry)

Model: axisymmetric 2-D (r, z) finite-volume spreader, 100 [ASSUMED] W into a 0.005 [ASSUMED] m radius spot, back face h 5000 [ASSUMED] W/m2K, outer radius 0.1 [ASSUMED] m; copper k 401 [PUBLISHED], graphite in-plane 1700 [ASSUMED], through-plane 5 [ASSUMED], diamond 2000 [ASSUMED] W/mK. Channel layers are smeared as an anisotropic composite (parallel mixing [ASSUMED]). Radial edge-on graphite assumes ideal branching lamellae so k_r = k_z = 1700 [ASSUMED]; random-orientation edge-on graphite uses k_r = sqrt(1700 x 5) [ASSUMED]. Equal areal mass = 1 mm copper (8.96 [DERIVED] kg/m2), as in Wave 2. Peak = hottest surface point; spot mean = average over the spot.

Method check against Wave 2: the Wave-2 lumped formula gives copper 1 mm 44.51800954845581 [MODELED] and graphite 1 mm face 269.42718532784875 [MODELED] (anchors reproduced). The 2-D model gives copper 1 mm peak 51.99723559446349 [MODELED] (spot mean 43.859225101226926 [MODELED]) and graphite 1 mm face peak 67.13623648493746 [MODELED] (spot mean 57.7925475699404 [MODELED]), a face penalty of 15.139000890473966 [MODELED]: the lumped formula forced all heat through the full thickness under the spot, so the 224.909 K penalty was mostly a model artifact. The same 2-D model shows the Wave-2 hybrid (0.3 mm diamond + 3.7645238095238103 [DERIVED] mm flat graphite) at 34.37485658222468 [MODELED], not 5.18007 [MODELED], because the dropped graphite through-plane path matters. Grid check with doubled z cells: copper 51.99537106173259 [MODELED], graphite 66.50809521863337 [MODELED], hybrid 33.3102695866381 [MODELED].

Equal thickness 1 mm, graphite sheet with vertical channel fill f (peak K, penalty vs copper 1 mm 2-D peak):

| Channel | f | peak | penalty vs copper |
|---|---|---|---|
| cu_vias | 0.02 [ASSUMED] | 43.39626899343399 [MODELED] | -8.600966601029498 [MODELED] |
| cu_vias | 0.05 [ASSUMED] | 33.88693432720639 [MODELED] | -18.1103012672571 [MODELED] |
| cu_vias | 0.1 [ASSUMED] | 28.66687704187708 [MODELED] | -23.33035855258641 [MODELED] |
| cu_vias | 0.2 [ASSUMED] | 25.958751459781734 [MODELED] | -26.038484134681756 [MODELED] |
| cu_vias | 0.5 [ASSUMED] | 28.36894557330181 [MODELED] | -23.62829002116168 [MODELED] |
| cu_vias | 1 [ASSUMED] | 51.99723559446349 [MODELED] | 0 [MODELED] |
| edge_on_radial_graphite | 0.02 [ASSUMED] | 28.544399262480432 [MODELED] | -23.452836331983058 [MODELED] |
| edge_on_radial_graphite | 0.05 [ASSUMED] | 23.133700249898244 [MODELED] | -28.863535344565246 [MODELED] |
| edge_on_radial_graphite | 0.1 [ASSUMED] | 20.833914186612358 [MODELED] | -31.163321407851132 [MODELED] |
| edge_on_radial_graphite | 0.2 [ASSUMED] | 19.561936093339934 [MODELED] | -32.43529950112355 [MODELED] |
| edge_on_radial_graphite | 0.5 [ASSUMED] | 18.763474134485964 [MODELED] | -33.23376145997753 [MODELED] |
| edge_on_radial_graphite | 1 [ASSUMED] | 18.492863610789808 [MODELED] | -33.50437198367368 [MODELED] |
| edge_on_random_graphite | 0.02 [ASSUMED] | 28.848878327428526 [MODELED] | -23.148357267034964 [MODELED] |
| edge_on_random_graphite | 0.05 [ASSUMED] | 23.84108734715021 [MODELED] | -28.15614824731328 [MODELED] |
| edge_on_random_graphite | 0.1 [ASSUMED] | 22.268225026362476 [MODELED] | -29.729010568101014 [MODELED] |
| edge_on_random_graphite | 0.2 [ASSUMED] | 22.674966011838155 [MODELED] | -29.322269582625335 [MODELED] |
| edge_on_random_graphite | 0.5 [ASSUMED] | 29.745038587608267 [MODELED] | -22.252197006855223 [MODELED] |
| edge_on_random_graphite | 1 [ASSUMED] | 118.81183227800535 [MODELED] | 66.81459668354186 [MODELED] |

Equal areal mass (diamond entry td, channel fill f; selected rows, all rows in the JSON):

| Setup | peak | spot mean | spreader mm | gain vs copper equal mass (51.99723559446349 [MODELED]) |
|---|---|---|---|---|
| td0.1mm_cu_vias_f0 | 54.37258074557453 [MODELED] | 45.65226614678269 [MODELED] | 4.099285714285715 [DERIVED] | 0.9563135477746405 [MODELED] |
| td0.1mm_cu_vias_f0.1 | 21.344180864223155 [MODELED] | 18.082933611137843 [MODELED] | 3.0899138549892324 [DERIVED] | 2.436131699090903 [MODELED] |
| td0.1mm_cu_vias_f0.3 | 17.538453025965406 [MODELED] | 15.173666912682215 [MODELED] | 2.0703463203463204 [DERIVED] | 2.964756100066659 [MODELED] |
| td0.1mm_cu_vias_f1 | 40.051439828432734 [MODELED] | 34.1842344664232 [MODELED] | 0.9607700892857145 [DERIVED] | 1.2982613313579396 [MODELED] |
| td0.1mm_edge_on_radial_graphite_f0 | 54.37258074557453 [MODELED] | 45.65226614678269 [MODELED] | 4.099285714285715 [DERIVED] | 0.9563135477746405 [MODELED] |
| td0.1mm_edge_on_radial_graphite_f0.1 | 12.067304940280033 [MODELED] | 10.37203302596853 [MODELED] | 4.099285714285715 [DERIVED] | 4.30893524708234 [MODELED] |
| td0.1mm_edge_on_radial_graphite_f0.3 | 8.694545066147947 [MODELED] | 7.63695782504356 [MODELED] | 4.099285714285715 [DERIVED] | 5.98044350783962 [MODELED] |
| td0.1mm_edge_on_radial_graphite_f1 | 6.946763857032953 [MODELED] | 6.246198767178903 [MODELED] | 4.099285714285715 [DERIVED] | 7.485101935892224 [MODELED] |
| td0.1mm_edge_on_random_graphite_f0 | 54.37258074557453 [MODELED] | 45.65226614678269 [MODELED] | 4.099285714285715 [DERIVED] | 0.9563135477746405 [MODELED] |
| td0.1mm_edge_on_random_graphite_f0.1 | 12.666086831318518 [MODELED] | 10.884817984638318 [MODELED] | 4.099285714285715 [DERIVED] | 4.105232838440179 [MODELED] |
| td0.1mm_edge_on_random_graphite_f0.3 | 10.529552929203103 [MODELED] | 9.25230387173153 [MODELED] | 4.099285714285715 [DERIVED] | 4.938218739586956 [MODELED] |
| td0.1mm_edge_on_random_graphite_f1 | 40.39321003308643 [MODELED] | 34.4608178254708 [MODELED] | 4.099285714285715 [DERIVED] | 1.2872766376297426 [MODELED] |
| td0.2mm_cu_vias_f0 | 41.55841484697219 [MODELED] | 35.62355905505748 [MODELED] | 3.9319047619047622 [DERIVED] | 1.2511842856838857 [MODELED] |
| td0.2mm_cu_vias_f0.1 | 19.029511735661043 [MODELED] | 16.173975233873303 [MODELED] | 2.963747307968414 [DERIVED] | 2.7324524305592868 [MODELED] |
| td0.2mm_cu_vias_f0.3 | 16.301083170170095 [MODELED] | 14.132490643217972 [MODELED] | 1.9858104858104861 [DERIVED] | 3.1898024843904236 [MODELED] |
| td0.2mm_cu_vias_f1 | 32.99470133572219 [MODELED] | 28.409647168883343 [MODELED] | 0.9215401785714287 [DERIVED] | 1.5759268455074007 [MODELED] |
| td0.2mm_edge_on_radial_graphite_f0 | 41.55841484697219 [MODELED] | 35.62355905505748 [MODELED] | 3.9319047619047622 [DERIVED] | 1.2511842856838857 [MODELED] |
| td0.2mm_edge_on_radial_graphite_f0.1 | 11.449430183232199 [MODELED] | 9.83879624604546 [MODELED] | 3.9319047619047622 [DERIVED] | 4.541469292560423 [MODELED] |
| td0.2mm_edge_on_radial_graphite_f0.3 | 8.529511705075684 [MODELED] | 7.491760888241974 [MODELED] | 3.9319047619047622 [DERIVED] | 6.096156191862815 [MODELED] |
| td0.2mm_edge_on_radial_graphite_f1 | 6.9698697885020495 [MODELED] | 6.2667930029659935 [MODELED] | 3.9319047619047622 [DERIVED] | 7.460287949746423 [MODELED] |
| td0.2mm_edge_on_random_graphite_f0 | 41.55841484697219 [MODELED] | 35.62355905505748 [MODELED] | 3.9319047619047622 [DERIVED] | 1.2511842856838857 [MODELED] |
| td0.2mm_edge_on_random_graphite_f0.1 | 11.982367776224194 [MODELED] | 10.298725150724088 [MODELED] | 3.9319047619047622 [DERIVED] | 4.33947918854887 [MODELED] |
| td0.2mm_edge_on_random_graphite_f0.3 | 10.242348074655533 [MODELED] | 9.001910025667994 [MODELED] | 3.9319047619047622 [DERIVED] | 5.076690932143725 [MODELED] |
| td0.2mm_edge_on_random_graphite_f1 | 33.20465185636512 [MODELED] | 28.581885697693814 [MODELED] | 3.9319047619047622 [DERIVED] | 1.5659623783857248 [MODELED] |
| td0.3mm_cu_vias_f0 | 34.37485658222468 [MODELED] | 29.86919946919677 [MODELED] | 3.7645238095238103 [DERIVED] | 1.5126531646782604 [MODELED] |
| td0.3mm_cu_vias_f0.1 | 17.276762581428606 [MODELED] | 14.77026581284525 [MODELED] | 2.8375807609475956 [DERIVED] | 3.0096631443183184 [MODELED] |
| td0.3mm_cu_vias_f0.3 | 15.283056765647034 [MODELED] | 13.298192975459745 [MODELED] | 1.9012746512746515 [DERIVED] | 3.402279818219474 [MODELED] |
| td0.3mm_cu_vias_f1 | 28.271277877849162 [MODELED] | 24.505914300245575 [MODELED] | 0.882310267857143 [DERIVED] | 1.8392248068561436 [MODELED] |
| td0.3mm_edge_on_radial_graphite_f0 | 34.37485658222468 [MODELED] | 29.86919946919677 [MODELED] | 3.7645238095238103 [DERIVED] | 1.5126531646782604 [MODELED] |
| td0.3mm_edge_on_radial_graphite_f0.1 | 10.924234244110036 [MODELED] | 9.409914243168291 [MODELED] | 3.7645238095238103 [DERIVED] | 4.759805990291592 [MODELED] |
| td0.3mm_edge_on_radial_graphite_f0.3 | 8.384370109302024 [MODELED] | 7.372755755122632 [MODELED] | 3.7645238095238103 [DERIVED] | 6.201686580697965 [MODELED] |
| td0.3mm_edge_on_radial_graphite_f1 | 6.9956498667368505 [MODELED] | 6.291035479433885 [MODELED] | 3.7645238095238103 [DERIVED] | 7.432795606552821 [MODELED] |
| td0.3mm_edge_on_random_graphite_f0 | 34.37485658222468 [MODELED] | 29.86919946919677 [MODELED] | 3.7645238095238103 [DERIVED] | 1.5126531646782604 [MODELED] |
| td0.3mm_edge_on_random_graphite_f0.1 | 11.404629519685402 [MODELED] | 9.828321972242469 [MODELED] | 3.7645238095238103 [DERIVED] | 4.559309489599083 [MODELED] |
| td0.3mm_edge_on_random_graphite_f0.3 | 9.988291595122254 [MODELED] | 8.791080310234005 [MODELED] | 3.7645238095238103 [DERIVED] | 5.205818742802438 [MODELED] |
| td0.3mm_edge_on_random_graphite_f1 | 28.41247621247356 [MODELED] | 24.622953976749635 [MODELED] | 3.7645238095238103 [DERIVED] | 1.8300846151394512 [MODELED] |
| td0mm_cu_vias_f0 | 84.1372647934557 [MODELED] | 79.0443401717161 [MODELED] | 4.266666666666667 [DERIVED] | 0.6180048248788318 [MODELED] |
| td0mm_cu_vias_f0.1 | 24.470036057900654 [MODELED] | 21.229130840129322 [MODELED] | 3.216080402010051 [DERIVED] | 2.124934980538172 [MODELED] |
| td0mm_cu_vias_f0.3 | 19.05827446195846 [MODELED] | 16.591073327335955 [MODELED] | 2.1548821548821553 [DERIVED] | 2.728328616436567 [MODELED] |
| td0mm_cu_vias_f1 | 51.99723559446349 [MODELED] | 43.859225101226926 [MODELED] | 1 [DERIVED] | 1 [MODELED] |
| td0mm_edge_on_radial_graphite_f0 | 84.1372647934557 [MODELED] | 79.0443401717161 [MODELED] | 4.266666666666667 [DERIVED] | 0.6180048248788318 [MODELED] |
| td0mm_edge_on_radial_graphite_f0.1 | 12.791527758722289 [MODELED] | 11.122712355233482 [MODELED] | 4.266666666666667 [DERIVED] | 4.064974612513162 [MODELED] |
| td0mm_edge_on_radial_graphite_f0.3 | 8.880461180454834 [MODELED] | 7.828825517646982 [MODELED] | 4.266666666666667 [DERIVED] | 5.855240458559195 [MODELED] |
| td0mm_edge_on_radial_graphite_f1 | 6.926291465737231 [MODELED] | 6.2313313566177335 [MODELED] | 4.266666666666667 [DERIVED] | 7.507226031662375 [MODELED] |
| td0mm_edge_on_random_graphite_f0 | 84.1372647934557 [MODELED] | 79.0443401717161 [MODELED] | 4.266666666666667 [DERIVED] | 0.6180048248788318 [MODELED] |
| td0mm_edge_on_random_graphite_f0.1 | 13.473428820942551 [MODELED] | 11.708222559854269 [MODELED] | 4.266666666666667 [DERIVED] | 3.8592429800527905 [MODELED] |
| td0mm_edge_on_random_graphite_f0.3 | 10.852870109019477 [MODELED] | 9.570067303845851 [MODELED] | 4.266666666666667 [DERIVED] | 4.791104571614676 [MODELED] |
| td0mm_edge_on_random_graphite_f1 | 52.64973409053915 [MODELED] | 44.378220919326054 [MODELED] | 4.266666666666667 [DERIVED] | 0.9876068035794143 [MODELED] |

Christmas-tree (branched, tapered) channel layout at the same channel mass as a uniform 0.1 fill, with 0.3 mm diamond entry (fill ~ (r/a)^-p outside the spot):

| Layout | peak | gain vs copper equal mass |
|---|---|---|
| cu_vias_taper_p0.5_mean_fill_0p1 | 13.473627492007312 [MODELED] | 3.8591860748197737 [MODELED] |
| cu_vias_taper_p0_mean_fill_0p1 | 17.276762581428606 [MODELED] | 3.0096631443183184 [MODELED] |
| cu_vias_taper_p1.5_mean_fill_0p1 | 16.782221598843492 [MODELED] | 3.0983523419835404 [MODELED] |
| cu_vias_taper_p1_mean_fill_0p1 | 14.704086484382852 [MODELED] | 3.5362438632069755 [MODELED] |
| edge_on_radial_graphite_taper_p0.5_mean_fill_0p1 | 8.224983363266196 [MODELED] | 6.32186513916729 [MODELED] |
| edge_on_radial_graphite_taper_p0_mean_fill_0p1 | 10.924234244110036 [MODELED] | 4.759805990291592 [MODELED] |
| edge_on_radial_graphite_taper_p1.5_mean_fill_0p1 | 7.01895813037478 [MODELED] | 7.40811308867105 [MODELED] |
| edge_on_radial_graphite_taper_p1_mean_fill_0p1 | 7.017907452856438 [MODELED] | 7.40922218535377 [MODELED] |

Plain reading: vertical channels are the lever that makes graphite work through its face. Copper vias do best near 0.2 to 0.3 [ASSUMED sweep values] fill (more fill makes the sheet heavy and thin); edge-on graphite keeps improving up to full edge-on if the lamellae branch radially. A tree taper (dense under the spot, thinning outward) beats a uniform fill at the same channel mass: copper 17.276762581428606 [MODELED] to 13.473627492007312 [MODELED], edge-on radial graphite 10.924234244110036 [MODELED] to 7.017907452856438 [MODELED].

## 5. Leftover 4 - extra parallel clear-window channels (graphene ribs around open apertures, 055 / 062)

Model: relay factor 0.989035 [MODELED, Wave 2] x graphene transmission 0.977 per layer [PUBLISHED Nair et al. 2008]; sheet resistance 125 ohm/sq for 1 layer and 30 ohm/sq for 4 doped layers [PUBLISHED Bae et al. 2010], 62.5 and 15 ohm/sq for 2 and 8 layers [ASSUMED]. Square grid fill 1-(1-w/p)^2, Rs = Rs_n p/w; triangle grid fill 1-(1-w/p)^3, Rs = Rs_n/(1.5 w/p); one-direction lines fill w/p, Rs = Rs_n p/w (one polarization only); thin-rib regime w/p up to 0.3 [ASSUMED]. Far-field shielding 20 log10(1 + Z0/(2 Rs)) [DERIVED]. Pitch 0.00001 [ASSUMED] m gives first diffraction order at 3.152858804046428 [DERIVED] deg for 550 nm light; the mesh acts as a sheet only below about 14999999999999.998 [DERIVED] Hz.

Best relay transmission at equal sheet resistance (layers in the ribs, rib fill):

| Target Rs ohm/sq | shield dB | full sheet | square grid | triangle grid | lines (1 polarization) |
|---|---|---|---|---|---|
| 1000 | 1.4989981938919785 [DERIVED] | 0.9662871949999999 [MODELED] (1 layers) | 0.9840331658487711 [MODELED] (8 layers, fill 0.029774999999999996 [DERIVED]) | 0.9840455969395246 [MODELED] (8 layers, fill 0.029700999999999977 [DERIVED]) | 0.9865151843066857 [MODELED] (8 layers, fill 0.015 [DERIVED]) |
| 125 | 7.982813849499149 [DERIVED] | 0.9662871949999999 [MODELED] (1 layers) | 0.9519060904798258 [MODELED] (4 layers, fill 0.4224 [DERIVED]) | 0.9532337302747896 [MODELED] (4 layers, fill 0.4072960000000001 [DERIVED]) | 0.9688764744534852 [MODELED] (8 layers, fill 0.12 [DERIVED]) |
| 15 | 22.64370573841105 [DERIVED] | 0.8210472871123768 [MODELED] (8 layers) | not reachable | not reachable | not reachable |
| 250 | 4.877920371300093 [DERIVED] | 0.9662871949999999 [MODELED] (1 layers) | 0.9694812302198806 [MODELED] (8 layers, fill 0.11640000000000006 [DERIVED]) | 0.9700882900271528 [MODELED] (2 layers, fill 0.42129629629629617 [DERIVED]) | 0.9789557372267426 [MODELED] (8 layers, fill 0.06 [DERIVED]) |
| 30 | 17.241241743592557 [DERIVED] | 0.9011351195071634 [MODELED] (4 layers) | not reachable | not reachable | not reachable |
| 500 | 2.776977501483204 [DERIVED] | 0.9662871949999999 [MODELED] (1 layers) | 0.9791069261683415 [MODELED] (8 layers, fill 0.05910000000000004 [DERIVED]) | 0.9794514340046296 [MODELED] (1 layers, fill 0.42129629629629617 [DERIVED]) | 0.9839953686133713 [MODELED] (8 layers, fill 0.03 [DERIVED]) |

Plain reading: at equal conductance a square or triangle rib grid loses about 2 [DERIVED] times more light than a full sheet (lines lose 1 [DERIVED] times but work for one polarization only). The clear-window grid helps only where the skin needs less conductance than one full layer gives: at 1000 ohm/sq the relay goes from 0.9662871949999999 [MODELED] to 0.9840331658487711 [MODELED]. Costs: open apertures lose gas-barrier coverage and membrane continuity, and periodic ribs scatter a small share out of the zero order (for example 0.00031471633943541005 [MODELED] for a 4-layer square grid at w/p 0.1).

## 6. Christmascene sweep (molecule facts + macro stepped-tree hexagonal geometry)

Published facts: Christmascene is a single open-shell nanographene molecule of 39 [PUBLISHED] carbon atoms, about 1 [PUBLISHED] nm tall, with about 50000 [PUBLISHED] molecules across a hair width; it came out of triangulene work, where reactive unpaired edge electrons are the known issue (MPI of Microstructure Physics, INL, Empa, TU Dresden news, Dec 10, 2026). Derived: footprint 1.0209424083769634 [DERIVED] nm2 at graphene areal density 38.2 [ASSUMED] atoms/nm2, so 979487179487179500 [DERIVED] molecules per m2 for one monolayer. Not measured anywhere public, so every coating figure is [ASSUMED]: absorption per full monolayer 0.023 [ASSUMED] (taken equal to graphene), sheet resistance unmeasured (isolated molecules give no lateral conduction unless fused [ASSUMED]), and one monolayer still passes 0.977 [ASSUMED] of light, so it cannot replace CNT black in baffles.

Macro stepped-tree hexagonal tiles (hex grid counts, each seam shared by 2 tiles):

| Tile | hexes | perimeter edges | seam edges per hex | single-hit damage share of a 461-hex panel |
|---|---|---|---|---|
| hex_flower_7 | 7 [DERIVED] | 18 [DERIVED] | 1.2857142857142858 [DERIVED] | 0.015184381778741865 [DERIVED] |
| tree_3rows_trunk1 | 7 [DERIVED] | 20 [DERIVED] | 1.4285714285714286 [DERIVED] | 0.015184381778741865 [DERIVED] |
| tree_4rows_trunk1 | 11 [DERIVED] | 26 [DERIVED] | 1.1818181818181819 [DERIVED] | 0.02386117136659436 [DERIVED] |
| tree_5rows_trunk2 | 17 [DERIVED] | 36 [DERIVED] | 1.0588235294117647 [DERIVED] | 0.0368763557483731 [DERIVED] |
| triangle_4rows_no_trunk | 10 [DERIVED] | 24 [DERIVED] | 1.2 [DERIVED] | 0.021691973969631236 [DERIVED] |

Equal-path tree manifold vs ladder header (flow maldistribution (max-min)/mean over N parallel channels; tree 0 [DERIVED]):

| N | header/branch 0.01 | 0.05 | 0.2 |
|---|---|---|---|
| 8 | 0.11613151317054393 [MODELED] | 0.5145228215767634 [MODELED] | 1.4468085106382989 [MODELED] |
| 16 | 0.5005228378241998 [MODELED] | 1.7795751161996836 [MODELED] | 3.6340627471658338 [MODELED] |
| 32 | 1.680043036826276 [MODELED] | 4.256523577016701 [MODELED] | 7.412194162344595 [MODELED] |

Stepped tree baffle edges, extra suppression per forced extra bounce (bounce count per step is [ASSUMED] geometry, needs ray tracing): black paint (R 0.05 [ASSUMED]) 13.010299956639813 [DERIVED] dB per bounce, CNT black (R 1e-4 [ASSUMED]) 40 [DERIVED] dB per bounce.

Staged pressure canal locks for 064 at 100 m (total 1005181.625 [DERIVED] Pa): per-gate pressure 1, 2, 3, 5 stages = 1005181.625 [DERIVED], 502590.8125 [DERIVED], 335060.5416666667 [DERIVED], 201036.325 [DERIVED] Pa; per-gate plate thickness 1 [DERIVED], 0.7071067811865475 [DERIVED], 0.5773502691896258 [DERIVED], 0.4472135954999579 [DERIVED]; total gate material 1 [DERIVED], 1.4142135623730951 [DERIVED], 1.7320508075688772 [DERIVED], 2.23606797749979 [DERIVED]. Twisted stacks of tree tiles add 0 [DERIVED] in-plane (Wave 2).

Where Christmascene helps vs neutral vs worse: the tree idea helps as a branching layout (tapered heat channels, equal-path flow lanes, staged locks); tree tiles of 7 hexes give the same single-hit share as a hex flower but 0.1428571428571428 [DERIVED] more seam edges per hex (worse for light or field leaks, possibly better for crack deflection, not modeled); bigger tree tiles cut seams but raise the damage share; the molecule itself is neutral for these families until its film properties are measured.

## 7. Family-by-family and combo / hybrid sweep

| Family | levers | outcome | numbers |
|---|---|---|---|
| 039 duct waste-heat recovery | spoof_lock, vibration_lock, tree_manifold | neutral: air films govern walls (Wave 2) | spoof lock: Wave-2 type catch 1.0, false reject 0.01175; vibration lock bleed / bypass: peak 4.3404695548557894 at band -51.22848581420289 dB; tree manifold: ladder N16 ratio 0.05 maldistribution 1.7795751161996836 -> equal-path tree 0 [DERIVED] |
| 040 multi-lane flow network | spoof_lock, vibration_lock, tree_manifold | helps: equal-path tree lanes remove ladder maldistribution | spoof lock: Wave-2 type catch 1.0, false reject 0.01175; vibration lock bleed / bypass: peak 4.3404695548557894 at band -51.22848581420289 dB; tree manifold: ladder N16 ratio 0.05 maldistribution 1.7795751161996836 -> equal-path tree 0 [DERIVED] |
| 041 hybrid battery-supercap split | spoof_lock | neutral: no tree geometry lever; molecular electrode unmeasured | spoof lock: Wave-2 type catch 1.0, false reject 0.01175 |
| 042 salt-liquid drying regeneration | spoof_lock, tree_manifold | helps (flow split) / neutral (walls) | spoof lock: Wave-2 type catch 1.0, false reject 0.01175; tree manifold: ladder N16 ratio 0.05 maldistribution 1.7795751161996836 -> equal-path tree 0 [DERIVED] |
| 043 triangulated net | spoof_lock, vibration_lock, tree_tiles | mixed: tree tiles longer seams; same single-hit share at 7 hexes | spoof lock: Wave-2 type catch 1.0, false reject 0.01175; vibration lock bleed / bypass: peak 4.3404695548557894 at band -51.22848581420289 dB; tree tiles: seam edges per hex 1.4285714285714286 (tree 3 rows + trunk) vs 1.2857142857142858 (hex flower) |
| 044 tunable gel-on-Si3N4 light gate | spoof_lock, clear_window_grid | neutral: grid only if a conductive skin is needed | spoof lock: Wave-2 type catch 1.0, false reject 0.01175; clear-window grid: at 1000 ohm/sq square grid relay T 0.9840331658487711 vs full sheet 0.9662871949999999 |
| 045 waste-energy hubs | spoof_lock, vibration_lock, tree_manifold | helps (flow split) / neutral (walls) | spoof lock: Wave-2 type catch 1.0, false reject 0.01175; vibration lock bleed / bypass: peak 4.3404695548557894 at band -51.22848581420289 dB; tree manifold: ladder N16 ratio 0.05 maldistribution 1.7795751161996836 -> equal-path tree 0 [DERIVED] |
| 046 pipe pins | spoof_lock | neutral: coating role unmeasured; galvanic risk kept | spoof lock: Wave-2 type catch 1.0, false reject 0.01175 |
| 047 gravity movers | spoof_lock, vibration_lock, tree_tiles | helps: lock bleed / tuned bypass on pod mounts | spoof lock: Wave-2 type catch 1.0, false reject 0.01175; vibration lock bleed / bypass: peak 4.3404695548557894 at band -51.22848581420289 dB; tree tiles: seam edges per hex 1.4285714285714286 (tree 3 rows + trunk) vs 1.2857142857142858 (hex flower) |
| 048 gel computing medium + cooled skin | spoof_lock, heat_channels, tree_manifold | helps: vertical channels and tree taper; tree manifold for microchannels | spoof lock: Wave-2 type catch 1.0, false reject 0.01175; heat channels: best equal-mass peak 6.926291465737231 K (td0mm_edge_on_radial_graphite_f1); tree manifold: ladder N16 ratio 0.05 maldistribution 1.7795751161996836 -> equal-path tree 0 [DERIVED] |
| 049 direct-facet VCSEL light power link | spoof_lock, heat_channels | helps: vertical channels under emitters | spoof lock: Wave-2 type catch 1.0, false reject 0.01175; heat channels: best equal-mass peak 6.926291465737231 K (td0mm_edge_on_radial_graphite_f1) |
| 050 earth-sheltered Dataplex | spoof_lock, heat_channels, vibration_lock | helps: heat channels + mount bleed | spoof lock: Wave-2 type catch 1.0, false reject 0.01175; heat channels: best equal-mass peak 6.926291465737231 K (td0mm_edge_on_radial_graphite_f1); vibration lock bleed / bypass: peak 4.3404695548557894 at band -51.22848581420289 dB |
| 051 wave/energy-split barrier bank | spoof_lock, tree_tiles, staged_pressure_locks | not modeled for wave basins; tiles mixed | spoof lock: Wave-2 type catch 1.0, false reject 0.01175; tree tiles: seam edges per hex 1.4285714285714286 (tree 3 rows + trunk) vs 1.2857142857142858 (hex flower); 3 staged locks: gate dP 335060.5416666667 Pa (from 1005181.625), total gate material x1.7320508075688772 |
| 053 chaos / alternating fins | spoof_lock, vibration_lock | neutral: air film dominates fins | spoof lock: Wave-2 type catch 1.0, false reject 0.01175; vibration lock bleed / bypass: peak 4.3404695548557894 at band -51.22848581420289 dB |
| 054 hearing strip | spoof_lock, vibration_lock | mixed: added damping must not mask the sensed band (not modeled) | spoof lock: Wave-2 type catch 1.0, false reject 0.01175; vibration lock bleed / bypass: peak 4.3404695548557894 at band -51.22848581420289 dB |
| 055 see-through relay | spoof_lock, clear_window_grid | helps only below one-layer conductance; worse at equal conductance | spoof lock: Wave-2 type catch 1.0, false reject 0.01175; clear-window grid: at 1000 ohm/sq square grid relay T 0.9840331658487711 vs full sheet 0.9662871949999999 |
| 057 earth detector network | spoof_lock, vibration_lock | mixed: mount damping vs sensed signal (not modeled) | spoof lock: Wave-2 type catch 1.0, false reject 0.01175; vibration lock bleed / bypass: peak 4.3404695548557894 at band -51.22848581420289 dB |
| 062 cone-tip liquid-lens zoom | spoof_lock, clear_window_grid, vibration_lock | mixed: grid scatter into side orders | spoof lock: Wave-2 type catch 1.0, false reject 0.01175; clear-window grid: at 1000 ohm/sq square grid relay T 0.9840331658487711 vs full sheet 0.9662871949999999; vibration lock bleed / bypass: peak 4.3404695548557894 at band -51.22848581420289 dB |
| 063 one-way optical prism gate | spoof_lock, stepped_baffles, vibration_lock | helps if steps add bounces [ASSUMED geometry]; molecular coating cannot replace CNT black | spoof lock: Wave-2 type catch 1.0, false reject 0.01175; stepped baffle: +40.0 dB per extra bounce with CNT black, +13.010299956639813 dB with black paint [ASSUMED bounce count]; vibration lock bleed / bypass: peak 4.3404695548557894 at band -51.22848581420289 dB |
| 064 mobile underwater tunnels | spoof_lock, staged_pressure_locks, tree_tiles | helps per gate; total gate material rises | spoof lock: Wave-2 type catch 1.0, false reject 0.01175; 3 staged locks: gate dP 335060.5416666667 Pa (from 1005181.625), total gate material x1.7320508075688772; tree tiles: seam edges per hex 1.4285714285714286 (tree 3 rows + trunk) vs 1.2857142857142858 (hex flower) |

Combos and hybrids:

| Combo | levers | plan | numbers |
|---|---|---|---|
| 043+047+050 mount hybrid | vibration_lock, tree_tiles | lock bleed / tuned bypass mount under tree-tile shells | vibration lock bleed / bypass: peak 4.3404695548557894 at band -51.22848581420289 dB; tree tiles: seam edges per hex 1.4285714285714286 (tree 3 rows + trunk) vs 1.2857142857142858 (hex flower) |
| 048+049+050 heat hybrid | heat_channels, tree_manifold | tree-tapered vertical channels under diamond entry plus equal-path coolant lanes | heat channels: best equal-mass peak 6.926291465737231 K (td0mm_edge_on_radial_graphite_f1); tree manifold: ladder N16 ratio 0.05 maldistribution 1.7795751161996836 -> equal-path tree 0 [DERIVED] |
| 055+062+063 optics hybrid | clear_window_grid, stepped_baffles | open-aperture grids where a skin is required plus stepped dark baffles | clear-window grid: at 1000 ohm/sq square grid relay T 0.9840331658487711 vs full sheet 0.9662871949999999; stepped baffle: +40.0 dB per extra bounce with CNT black, +13.010299956639813 dB with black paint [ASSUMED bounce count] |
| 064+051 marine hybrid | staged_pressure_locks, tree_tiles | staged pressure locks plus interlocked tile liners | 3 staged locks: gate dP 335060.5416666667 Pa (from 1005181.625), total gate material x1.7320508075688772; tree tiles: seam edges per hex 1.4285714285714286 (tree 3 rows + trunk) vs 1.2857142857142858 (hex flower) |
| all electronic families | spoof_lock | canal-lock admission room with extra orthogonal channels in front of every controller | spoof lock: Wave-2 type catch 1.0, false reject 0.01175 |

Filed provisionals: the 34 filed provisionals are not re-simulated one by one; the spoof lock applies wherever a filed spec has a controller and two or more sensor channels; the mount, heat-channel and tile rows apply to housings, mounts and heat paths; shared rows only.

Number tags in this section: spoof-lock, mount and heat figures are [MODELED]; manifold ladder figures [MODELED], tree 0 [DERIVED]; tile, baffle and lock-stage figures [DERIVED] on [ASSUMED] geometry.

## 8. Leftovers to watch (exact gaps; none dropped)

- [L1] pre-admission consistent change on all 6 channels (sensor-equivalent to a genuine input): miss share: 0.991 [MODELED]
- [L1] in-chamber slow ramp during dwell: miss share: 0.994 [MODELED]
- [L1] Wave-2 type consistent spoof on main 4: remaining miss share: 0 [MODELED]
- [L1] replay of a recorded block (old key) on all 6 channels: miss share: 0.23399999999999999 [MODELED]
- [L1] single chamber throughput short of 1: 0.5789473684210527 [DERIVED]
- [L2] best tuned-mass bypass within 1 dB: band dB given up vs Wave-2 two-stage: 0.02099652151694187 [MODELED] dB
- [L2] best tuned-mass bypass: band isolation short of a rigid bolt-on of the same mass: 1.6879702471888933 [MODELED] dB
- [L2] best tuned-mass bypass: peak relative stroke of the tuned mass (per unit base motion): 7.769821651732848 [MODELED]
- [L2] best tuned-mass bypass peak minus single-stage peak (negative means below the single stage): -5.713612553628507 [MODELED]
- [L2] lowest peak at any band cost: band dB given up vs Wave-2 two-stage: 16.789306556605972 [MODELED] dB
- [L3] Wave-2 hybrid (0.3 mm diamond + flat graphite) once the graphite through-plane path is counted: peak rise above the Wave-2 5.18007 K figure: 29.19478658222468 [MODELED] K
- [L3] Wave-2 lumped formula penalty (224.909 K) vs 2-D model penalty for 1 mm graphite through its face (method gap): 209.76999910952603 [MODELED] K
- [L3] grid check: hybrid peak change when z cells are doubled: 1.0645869955865805 [MODELED] K
- [L3] random-orientation edge-on graphite vs ideal radial branching, best equal-mass peaks gap: 3.062000129385023 [MODELED] K
- [L4] square grid at equal sheet resistance to a full 1 layer (125 ohm/sq): transmission short of the full sheet: 0.01438110452017416 [MODELED]
- [L4] no thin-rib grid (w/p up to 0.3, up to 8 layers) reaches 30 ohm/sq; lowest grid sheet resistance reached (ohm/sq): 33.333333333333336 [DERIVED] ohm/sq
- [L4] open apertures: gas-barrier coverage lost at the 1000 ohm/sq square grid: 0.970225 [DERIVED]
- [L4] best 1000 ohm/sq square grid: transmission still below a bare relay: 0.005001834151228901 [MODELED]
- [X] Christmascene molecular coating properties (conductance, absorption, stability) unmeasured: 0 [ASSUMED]
- [X] tree_3rows_trunk1 tile vs hex flower: extra seam edges per hex (more seam = more leak paths for light and fields): 0.1428571428571428 [DERIVED]
- [X] staged pressure locks: total gate material rise at 3 stages: 0.7320508075688772 [DERIVED]
- [L2] damping across the core to the base: no candidate kept the full Wave-2 band; smallest band loss among those dampers is in the by-branch table [MODELED]
- [L1] challenge amplitude, dwell length and key length were not swept; K4 replay catch may move with them [ASSUMED]
- [X] crack deflection from stepped tile seams is not modeled; bounce count per baffle step needs ray tracing [ASSUMED]

## 9. Honest limits of this run

- Every figure is a paper model on simple physics (synthetic 6-channel plant, 2-mass mount with lumped elements, axisymmetric smeared-composite heat model, far-field thin-film shielding, ideal resistor manifolds). Each needs bench verification.
- The spoof result depends on the extra channels being on a path the attacker does not reach [ASSUMED]; if the attacker reaches every channel, the remaining catch is the K3 row.
- The heat model replaces the Wave-2 lumped formula and changes two Wave-2 figures (face penalty and hybrid); both old and new are printed above so nothing is hidden.
- Christmascene film properties are unmeasured; only its published atom count, size and open-shell class are used.

## 10. Files

- CANAL-LOCK-LEFTOVERS-REPORT.md (this file)
- sims/sim_canal_lock_leftovers.py (python3 with numpy and scipy; a few seconds per run)
- results/sim_canal_lock_leftovers.json
- CHECKSUMS.txt

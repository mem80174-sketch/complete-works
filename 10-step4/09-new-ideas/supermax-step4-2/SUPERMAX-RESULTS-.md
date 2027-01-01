# Step-4 super combine — results

PRIVATE. (America/Los_Angeles). Sole inventor the project, 100% the. Nothing filed, sent or paid. No claims or drawings. Sims are first-order public physics, not proof. Unknowns are needs_sim. No over-unity. Secrets and nuclear are named only.

The words (verbatim): "?" · "." ·  (all logged with a backup first).

## Counts

- **Items:** 1,242. That covers all 316 rows, including #316 tsunami; 13 §2 materials; 43 register pointers; 752 knobs; 39 picks; 11 new the knobs; HSYLCTL1; private pointers; and 26 PUBLIC items.
  - The picks are #1–#27, #29–#33 and #40–#46. #28 was declined.
  - The new the knobs are:
    - the tsunami knobs;
    - the C→M→P order and misuse flags ;
    - options ;
    - sensors and gate restored to Commercial ;
    - the energy options menu.
- **Pairs:** 1,541,322, both ways. Skipped: **0**. Both directions are really scored: 1,143,200 pairs differ from their reverse.
- **Old pairs:** changed by half a link or more: 21,528. Revived: **18,174**, of which 7,924 come from the picks alone. Still low: 289,450.
- **Physics-flagged:** 23,408, never lifted. Cycled back for the next run: 15,436.
- **Words:** 2,385 entries checked, from day one through. Mean coverage 0.979. 42 entries were flagged, the same chat and link lines as before. No invention gaps. – are each fully covered (1.0).
- **Nuclear private run, conceptual:** 263,304 pairs, 0 skipped. Counts only.

## New sims built and kept (standing rule)

- New library: `09-new-ideas/STEP4-SIM-LIBRARY/simlib.py` with REGISTRY.json and tests (3 tests OK). It holds 35 new reusable sims.
- The registry also lists every older sim script, so later runs reuse them.
- **Results of the 35:** PASS 26, PARTIAL 3, FAIL 4, CORRECTION 1, needs_sim 1.

| Sim | Serves | Worst | Mid | Best | Unit | Verdict |
|---|---|---|---|---|---|---|
| averaging | #184 | 2.0 | 4.0 | 10.0 | SNR gain from averaging N samples (noise dampener) | PASS, at N times the time or parts |
| bore_dissipation | #316 spray/upward, #316 breaking | 1.0 | 0.365 | 0.1474 | share of incident flux lost in the bore / spray at the wall | PARTIAL: only big waves lose a real share; spray does not "stop" a wave |
| breaking_load | #316 breaking | 1427 | 212 | 63 | t per m submerged weight to resist sliding under breaking load | FAIL worst (> Kamaishi 1,200 t/m) unless piled/anchored; PASS mid/best |
| bundling | #166 | 0.615 | 0.928 | 0.974 | link efficiency (payload share) | PASS: bundling small bits raises efficiency from 0.62 to 0.97 |
| channel_squeeze | #163 | speed x4.0, drop x16.0 | speed x2.04, drop x4.16 | speed x1.23, drop x1.52 | squeezing radius to ratio r (flow speed 1/r^2, laminar pressure drop 1/r^4) | PASS as a throttle; costs pressure |
| clockgate_breakeven | #125 | 100 | 1 | 0.02 | us idle break-even: leave on if idle shorter than this | PASS as a rule: leave on for short idles, gate long idles |
| contact_force | #211 | 1.0 | 0.45 | 0.22 | mOhm contact resistance (Holm ~F^-1/2) | PASS: screw-on (high force) beats snap (low force) on resistance; metal threads help |
| coolant_rank | #93 | air 1.0 | water ~3,500x air (vol. heat capacity) | liquid metal Ga: k ~30x water | relative coolant strength | PASS (ranking only; costs/corrosion apply) |
| emitter_life | pick#25 | 500 | 50000 | 500000 | hours (field-emitter, ion back-bombardment ~1/pressure) | PASS only if vacuum held near 1e-7 Pa (pair with getter #22); FAIL at 1e-5 Pa |
| flood_pump | #146 | 2.12 | 0.71 | 0.177 | kW pump to flood a 40 ft container in 0.5/1/2 h | PASS |
| getter_life | pick#22 | 0.864 | 864.2 | 432077 | years | PASS at mid/best (metal or welded/frit seal); FAIL with elastomer seals |
| heat_pump_cop | #22 | 2.75 | 4.71 | 11.0 | heat-pump COP (half of Carnot) | PASS: reverse-mode heating moves 1.4-5.5x the power as heat; it does not make energy |
| immersion_h | #154 | 500 W/m2K single-phase | 1,500 W/m2K forced single-phase | 10,000+ W/m2K two-phase | heat transfer coefficient | PASS: shared medium per-component housings cool well |
| level_crossing_adc | #197 | 0.5 | 0.9 | 0.99 | share of conversions saved by hold-until-change (event-driven) vs fixed rate | PASS for sparse signals; no saving for busy signals |
| mask_drift_span | pick#23, RV6 | 0.208 | 1.04 | 10.4 | max span m (Invar, drift <= hole/4) | PASS for spans up to ~0.2-10 m with Invar; steel 10x shorter |
| mode_coupling | #202 | 0.284 | 0.749 | 0.992 | coupling efficiency (Gaussian mode match) | PASS with tapers/lenses that match modes ("pull light into the end") |
| nems_switch | #226 | 1 us | 100 ns | 10 ns | switch time (MEMS/NEMS relay) vs CMOS ~10 ps | PARTIAL: zero leakage when off, but 1,000-100,000x slower; use for power gating, not logic |
| optical_store_density | #126 | 0.42 | 13.8 | 610 | bits per um^2 footprint (1 bit per lambda^2 per layer) | FAIL vs DRAM (~500 bits/um^2) unless ~100 layers at short wavelength; needs_sim for volumetric |
| pd_energy_bit | #218 | 50.0 | 6.4 | 0.5 | fJ per bit (C V^2) at the photodiode receiver | PASS |
| photonic_adc_enob | #216 | 7.0 | 8.8 | 10.3 | ENOB at 10 GHz limited by sampling jitter | PASS: optical sampling (10 fs) gives ~3 more bits than electronic (100 fs) |
| photons_per_bit | #191 | 0.1282 | 0.01282 | 0.002565 | fJ per bit at the receiver (photons x hv) | PASS: right-sizing toward ~20 photons cuts optical energy 50x; quantum limit ~10 photons at BER 1e-9 |
| pooled_buffer | #85 | 0.5 | 0.75 | 0.88 | share of buffer size saved by pooling N users (independent peaks) | PASS |
| prism_gdd | #190 | 136.0 | 13.6 | 1.36 | ps of pulse spread to undo (prism/grating compressor handles ps-level) | PASS for short links; long links need fibre-based compensation |
| prisms_transmission | #82 | 0.665 | 0.904 | 0.975 | transmission through 5 prisms (2 faces each) | PASS with AR coatings; uncoated 5 prisms lose 34% |
| reflect_spread | pick#44 | 0.101 | 0.226 | 0.319 | reflected amplitude at 20 km as a share of incident | FAIL to aim (wall shorter than the wavelength spreads it everywhere seaward); impact on neighbors is reduced by spreading, not by angle |
| scour_armor | #316 scour | 2.02 | 0.76 | 0.252 | min armor stone size m for the lee apron (Shields 0.05) | PASS with an armored lee apron; sand (0.2 mm) FAILS at all cases (Kamaishi lesson) |
| si_loss | #204 | 200 | 5.0 | 0.1 | dB loss in silicon waveguide (fibre 0.2 dB/km) | PASS on chip; FAIL for long distance |
| site_recapture | #119 recapture, #305 energy | 0.35 | 0.72 | 1.55 | % of daily site work recaptured as electricity (crane lowering + braking) | CORRECTION: work recapture is ~0.3-1.3%, not the 2/6/12% used in; heat (#32) is the big recapture |
| skin_ratio | #83 | 1.17 | 1.0 | 1.0 | approx AC/DC resistance ratio at 60 Hz (skin depth 8.5 mm) | PASS: DC avoids skin and reactive losses on big conductors |
| spring_store | #171 | 0.05 | 0.15 | 0.3 | kJ/kg steel spring (LFP ~540 kJ/kg) | FAIL as a bulk store; PASS as a short power buffer |
| store_breakeven | #305 energy (the stores) | 3.87 | 3.96 | 0.148 | kWh/kg the store must deliver to match diesel / HVO / LFP per section | needs_sim: no measured kWh/kg for the stores yet; to beat diesel it needs ~26x LFP |
| thermosiphon | #151 | 21.1 | 42.2 | 84.5 | Pa of free driving head (gravity/aqueduct loop) | PASS for low-flow loops; too weak for dense racks without a pump |
| twoline | pick#45 | 0.998 | 0.74 | 0.414 | wall crest with belt in front, share of wall-only crest (worst = worst gap, belt 0.5 km; mid = median gap, 1 km; best = best gap, 2 km) | PASS: two lines cut the wall crest; gap spacing matters (some gaps resonate) |
| wall_attn | #232, #237 | metal: none passes (skin depth ~1.3 um at 2.4 GHz) | concrete 20 cm: ~10-20 dB | wood/drywall: 2-5 dB | through-material radio loss | PASS through non-metal; FAIL through metal (use ultrasonic or a port, on record) |
| wide_core_bw | #200 | step-index MM ~20 MHz km | graded MM ~500-4,700 MHz km | single-mode >100 GHz km | bandwidth-distance | PARTIAL: a wider core takes in more but carries less bandwidth-distance |

## Open sims, now done

- **#22 getter:**
  - About 860 years at mid with metal seals, so PASS.
  - Elastomer seals give under 1 year, so FAIL. The seal class decides.
- **#23 Invar mask:**
  - Holes stay on target over spans of about 1 m (mid) with Invar. Steel only manages about 0.1 m.
  - PASS for placement. The RV6 store itself is still needs_sim.
- **#25 vacuum-channel parts:**
  - About 50,000 h when the vacuum is held near 1e-7 Pa, and only about 500 h at 1e-5 Pa.
  - PASS only paired with the #22 getter. A bench test is needed.
- **Tsunami spray / upward and bore:**
  - If the wave arrives as a bore, the share lost at the wall is about 15% / 37% / up to all of it (best / mid / worst). This is an upper bound.
  - A long tsunami wave usually does not break at 20 m depth.
  - PARTIAL: spray does not stop a wave. A CFD/flume test is still needed for the real split.
- **Tsunami scour:**
  - The lee overflow runs at 4–12 m/s, which needs armor stone of about 0.25 / 0.76 / 2.0 m.
  - Sand fails in every case. PASS only with an armored apron. This is the Kamaishi failure mode.
- **Breaking waves:**
  - With an impulse factor of 1.2–2×, the wall needs 63 / 212 / 1,427 t per m (best / mid / worst).
  - The worst case exceeds Kamaishi (1,200 t/m), so it FAILS unless piled or anchored. Mid and best PASS.
- **Bounce-back landing (#44):**
  - A wall 1–10 km long is shorter than the tsunami wavelength (about 17 km), so the reflection spreads everywhere seaward. Angling cannot aim it. **FAIL to aim.**
  - Spreading cuts it to about 10–32% of the incident amplitude 20 km away. Neighbors see a small add, not a full redirect.
- **Two-line (#45):**
  - A pillar belt in front of the wall cuts the wall crest to 0.74× (mid) and 0.41× (2 km belt, best gap).
  - At a bad (resonant) gap it barely helps (1.0×). PASS: the gap must be tuned.
- **the energy stores and recapture in the fuel numbers:**
  - To match diesel per section, the store would have to deliver about 3.9 kWh/kg (about 26× LFP). No measured value exists, so it stays needs_sim and is not counted.
  - Site work recapture (crane lowering, braking) is only about 0.35 / 0.72 / 1.55%. The heat recapture of #32 (about 55 MWh_th per diesel section) is the big one.

## Corrections and new failures

- **CORRECTION (hybrids):** I had used a 2/6/12% recapture add-on, which was too high. The corrected mid values are:
  - diesel hybrid 64.5 MWh (was 67.9);
  - HVO hybrid 66.1 (was 69.6);
  - LNG 52.8;
  - methanol 28.6.
  - A hybrid now stores slightly less than pure diesel (66.9). Pick hybrids for part-load efficiency, silent running, peaks and regen, not for the most MWh. The tier picks stay the same.
- **New FAILs:**
  - #44 cannot aim the bounce-back.
  - The worst-case breaking load on a 20 m wall needs piles or anchors.
  - Scour on sand.
  - #126 light/pixel store density versus DRAM, unless about 100 layers at short wavelength.
  - #171 springs as a bulk store (a buffer only).
  - #204 silicon guides over long distance (fine on chip).
- **PARTIAL:**
  - #226 tiny switches (1,000× slower than CMOS; good for power gating);
  - #200 wide cores (more in, less bandwidth-distance);
  - tsunami spray/bore.

## needs_sim rows: done vs remaining

- This run did 26 rows, ranked by money and claim risk: #22, #82, #83, #85, #93, #125, #126, #146, #151, #154, #163, #166, #171, #184, #190, #191, #197, #200, #202, #204, #211, #216, #218, #226, #232, #237.
- Total done is **53 of 161**. **108 remain**, and 7 of those are named-only secret or sealed rows that cannot be simmed in open files.
- The rest are abstract path/lane rows such as #164, #172, #177, #229 and #233–#236. They need the definitions before an honest sim, and they stay in the queue.

## Tier order and misuse flags (always C, then M, then P; regraded : C < M < P — C least, M middle, P best, P at any scale)

- **C (Commercial), base:**
  - Tsunami: a bay-mouth single-line wall plus wave chambers (#40/#41), with the acoustic sensors and harbor gate restored as safety features .
  - Energy: diesel/HVO hybrid, LFP counterweight (#30), and a 0.5 MWp site array: 13 / 24 / 37% covered.
- **M (Military), middle:**
  - Tsunami: a two-line wall (#45) with a 20-row belt, hardened, plus islanded power. The advanced or dangerous M items stay in secrets , named only.
  - Energy: JP-8 hybrid, LFP/LTO, a 1 MWp array plus the roofed ring (#33), swap (#31) and heat (#32): 28 / 48 / 72% covered.
- **P (Private), best, at any scale:**
  - Tsunami: the full two-line wall with a 50-row belt, tuned gap (#49), apron (#47), piles (#48), sensors (#52), the safety sensors, and 2N islanded storage.
  - Energy: HVO hybrid, LFP/Na-ion, a 2 MWp array, the roofed ring, small wind, swap and heat, with grid/MCS up to 1.5 MW: 53 / 90 / 100% covered.
- **Misuse flags, named only:**
  - acoustic tracking sensors (surveillance);
  - the harbor gate (blockade);
  - #25 hardened vacuum-channel parts (export control);
  - wave redirect (#44; it cannot aim anyway).
- Only trade secrets keep a method fully out of others' hands. A filed patent is published, though licenses can limit field of use. Ask counsel.

## PPA-19 scope changes (for counsel; nothing filed)

- **Add as riders:**
  - #23 Invar mask placement (its sim now passes);
  - #25 paired with #22 as one sealed vacuum module.
- **Add to the #305 family:**
  - #26/#30 counterweight energy section;
  - #27 roofed ring;
  - #29 corner space.
- **Description only (public bases, weak claims):** #31, #32, #33.
- **#316 tsunami:**
  - At most a short add-on.
  - Include #45 two-line with a tuned gap, #42 reversible damper control, and #43 emergency pre-approval inside narrowed #302.
  - Do **not** claim aiming the bounce-back (#44 fails). Claim a scour apron and anchoring only as public-based dependents.
- **Regression:** 176 software tests OK. Kit S7 24/24.

## New sealed choices (not picked)

- #47 Armored lee apron and toe protection for the caisson wall (scour sim).
- #[card@11334] load.
- #[card@11334] at design time, checked by the two-line sim.
- #50 One sealed vacuum module combining the #22 getter with #25 vacuum-channel parts.

Files: run.py, sims_.py, sims/, INCLUSION-MATRIX-.md, SIM-COVERAGE-.md, SKIPPED-AND-LOW-RANKED-.md, NO-MISSES-AUDIT-.md. Library:../STEP4-SIM-LIBRARY/.

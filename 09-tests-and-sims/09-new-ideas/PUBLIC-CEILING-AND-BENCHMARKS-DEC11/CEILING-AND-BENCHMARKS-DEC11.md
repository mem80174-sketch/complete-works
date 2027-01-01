# CEILING-AND-BENCHMARKS-DEC11 - public max-ceiling physics checks and missing world-best benchmarks

Run: Fri Dec 11, 2026, about 5:11 to (America/Los_Angeles).. Public packets only. No claim work and no claim text. Nothing was built, bench-tested, filed, sent or posted. Packet folders and master files were read only; nothing outside this folder was changed.
Tags: [PUBLISHED] = figure printed by a source named below; [DERIVED] = arithmetic on published relations; [MODELED] = output of the script in this folder; [ASSUMED] = input chosen for a sweep. No measured or published value is rounded. Computed values are printed as they appear in results/ceiling_benchmarks_dec11.json (6 significant digits).
Script: sims/ceiling_benchmarks_dec11.py (python3, numpy, scipy; seeded, deterministic). Outputs: results/ceiling_benchmarks_dec11.json and results/published_figures_dec11.csv (every published figure with its source and source level).
Comparison words used: modeled above, matches, below, different niche. Nothing of it has been built or bench-tested, so every comparison is modeled against a published figure and needs prototype proof before any performance statement leaves draft. Published products and figures are benchmarks only; they are not the and are not to be claimed on their own, and where a published figure appears it is only a limit of the combination.
Source level: opened = the page text was read this pass; listing = a search listing, title or an earlier run's citation was used and the primary page was not read this pass.

## A. 050 earth-sheltered data center - PUE model

Model: PUE = 1 + distribution loss + (cooling + misc) / transformer efficiency. Distribution loss = 1 / (transformer x UPS x PDU efficiency) - 1. Cooling = air-moving fans (pressure rise / (fan efficiency x rho x cp x air temperature rise)) + desiccant-stage fan pressure for the hours it runs + evaporative pumps + mechanical trim hours / chiller COP, all on the heat left after the earth cover's share. UPS 0.97 double conversion and 0.99 eConversion are [PUBLISHED, opened, Schneider Electric Galaxy VS]; every other input is [ASSUMED] and listed in the JSON.

| Case | PUE [MODELED] | Distribution | Fans | Desiccant fans | Evap pumps | Mechanical trim | Misc |
|---|---|---|---|---|---|---|---|
| Best (UPS 0.99, 250 Pa, fan 0.70, 15 K, cover 0.05, no trim) | 1.04821 | 0.0202783 | 0.0191167 | 0.000764669 | 0.00290779 | 0 | 0.005 |
| Mid (UPS 0.97, 400 Pa, fan 0.60, 12 K, cover 0.02, trim 0.05 of hours at COP 6) | 1.12825 | 0.0518598 | 0.0474386 | 0.00444737 | 0.00515411 | 0.00859019 | 0.01 |
| Worst (UPS 0.94, 600 Pa, fan 0.50, 10 K, cover 0.004, trim 0.20 of hours at COP 4.5) | 1.30573 | 0.0964774 | 0.108558 | 0.018093 | 0.0109209 | 0.0485374 | 0.02 |
| Best + liquid to chip (fans 30 percent, pumps 0.01) | 1.04158 | 0.0202783 | 0.00573502 | 0.000764669 | 0.00969264 | 0 | 0.005 |
| Best with no UPS (the Lefdal "below 1.10" offer basis) | 1.03778 | 0.0100755 | 0.0189256 | 0.000757023 | 0.00287872 | 0 | 0.005 |

Monte Carlo, 200,000 draws, every input uniform across its worst-to-best range [MODELED]: P5 1.10872, P50 1.14987, P95 1.19447, mean 1.15051. Share of draws below Google 1.09: 0.004405; below Natick 1.07: 0.000005; below Lefdal 1.15: 0.502; below the Uptime 2025 average 1.54: 1.

Published bars:
- Google: 2025 fleet-wide trailing twelve-month PUE 1.09, all sources of overhead; 2026 yearly report fleet quarterly 1.08, TTM 1.09; best campus TTM 1.04 (Central Ohio, Lancaster) [PUBLISHED, opened, datacenters.google/efficiency].
- Microsoft Project Natick (Northern Isles): PUE 1.07 [PUBLISHED, opened, DCD Natick analysis; the natick.azurewebsites.net page returned HTTP 500 this pass].
- Lefdal Mine Datacenter: 1.15 guaranteed with 2N UPS and inline cooling; below 1.10 guaranteed without UPS and with direct liquid or immersion cooling; range 1.08 to 1.15 with 8 C seawater [PUBLISHED, opened, lefdalmine.com].
- Uptime Institute 2025 global survey average 1.54 [PUBLISHED, opened as quoted on the Google page].

Overhead (PUE - 1) ratios [DERIVED]: best case 0.535667 of Google's overhead, 0.688714 of Natick's, 0.3214 of Lefdal's 1.15; mid case 1.425 of Google's, 1.83214 of Natick's, 0.855 of Lefdal's, 0.2375 of the Uptime average; worst case 3.397 of Google's and 0.566167 of the Uptime average.

Plain words: on paper the best case (1.04821) sits below Google's fleet 1.09 and Natick's 1.07 and 0.00821 above Google's best campus (1.04); the mid case (1.12825) sits between Google and Lefdal's 1.15; the worst case (1.30573) is still well under the 1.54 industry average. The honest driver is not the earth cover: the cover sink is 0.004 to 0.05 of the heat (a 100 MW hall would need 2,000,000 to 25,000,000 m2 of cover if it were the only sink [DERIVED]). PUE is set by UPS mode, fan pressure, air temperature rise and how many hours need mechanical trim, which depend on a named site's climate. Comparison word: modeled above Google and Natick for the best case only; matches Lefdal's range for the mid case; below the bars for the worst case. Note that Google's 1.09 is a measured fleet average over a year and the figure is a design model, so the comparison is model versus measurement.

## B. World-best benchmarks for the 4 newly built packets

### B1. #385 AI vision (lawyer-held packet; benchmark only)
- Published bars: VisionZip keeps nearly 95 percent of performance with only 10 percent of visual tokens and cuts prefill time 8x on LLaVA-NeXT 7B [PUBLISHED, opened, arXiv 2412.04467]; FastV drops 50 percent of image tokens after layer 2 for a 45 percent FLOPs reduction with nearly no loss [PUBLISHED, opened, arXiv 2403.06764 (ECCV 2024)]; event pixel latency under 100 us at 1000 lux (Prophesee IMX636) [PUBLISHED, listing, prior run].
- The change gate [MODELED, prior run GAP-SIMS vision_385]: at activity duty 0.05 and false-alarm 0.001 the gate sends 0.096667 of a fixed 1 fps sampler's tokens, a 10.3448x reduction [DERIVED], which is 1.03448x VisionZip's 10x. Duty 0.15: 0.19667 (5.08466x). False-alarm 0.01: 0.36667 (2.72725x). Busy scene (duty 0.4, 5 fps, full frame): 2.0467 of fixed, so 0.488591x (it costs more).
- Stacked ceiling [MODELED, independence ASSUMED, accuracy not tested]: the gate chooses which frames, token pruning thins each frame, so they multiply: 0.0096667 of fixed tokens (103.448x) at duty 0.05; 50.8466x at duty 0.15; 27.2725x at false-alarm 0.01.
- Latency per selected frame (7B model, prior-run FLOP inputs): 28.4638 ms; with prefill tokens cut to 10 percent 4.0027 ms; with FastV's 45 percent cut on prefill 16.2332 ms [DERIVED]. A 30 fps camera adds up to 33.3333 ms of frame wait, so after pruning the camera, not the model, sets latency unless an event sensor is used.
- Comparison word: matches the VisionZip token bar at low activity (1.03448x) and is below it in busy scenes; different niche overall (frame selection vs in-frame pruning); the stacked figure is a model, not a measured accuracy.

### B2. 056 heat-spreading seed
- Published bars: CVD diamond Element Six TM200 above 2000 W/mK at 293 K, grades to 2200 W/mK [PUBLISHED, opened]; Panasonic PGS graphite sheet 700 to 1950 W/(m K) in plane [PUBLISHED, opened]; the seed material 1300 W/mK [PUBLISHED, opened in the 056 RUNS file, Science doi 10.1126/science.aat5522]; copper 401 W/mK (the value implied by the 056 RUNS ratios).
- Spreading drop relative to copper at equal size and thickness (drop scales as 1/k) [DERIVED]: seed 0.445556 / 0.401 / 0.308462 (900 / 1000 / 1300); PGS top grade 0.205641; diamond 2000: 0.2005; diamond 2200: 0.182273.
- Seed 1300 over the bars [DERIVED]: 0.590909 of diamond 2200, 0.65 of diamond 2000, 0.666667 of PGS 1950. Useful half-width scales as sqrt(k): diamond 2200 reaches 1.30089x the seed's width.
- Comparison word: below diamond and top-grade graphite sheet on conductivity alone. The edge must come from the seed's role in the combination (an isotropic cubic crystal grown in place, unlike in-plane-only graphite sheet, and cheaper than CVD diamond per area, both still to be shown); the vapor-chamber effective conductivity figure was not opened this pass (leftover).

### B3. 057 earth-detector network
- Published bars: White Rabbit timing, sub-nanosecond accuracy and picoseconds precision over typical 10 km links [PUBLISHED, opened, CERN]; Silixa Carina engineered-fibre DAS, 100x (20 dB) lower noise floor than standard fibre [PUBLISHED, opened]; fully distributed fibre strain sensor at 1e-12 strain per root Hz [PUBLISHED, listing, J. Lightwave Technol. 2019 title]; NOAA DART 15 s sampling [PUBLISHED, opened in the 057 RUNS file].
- Dual-path arrival-time resolution [DERIVED, Cramer-Rao bound sigma = 1 / (2 pi B_rms sqrt(2 E/N0))]: 35.5881 ms (1 Hz rms bandwidth, E/N0 10) down to 0.00355881 ms (1000 Hz, E/N0 1000). Examples: 10 Hz at E/N0 100 gives 1.1254 ms, which is 1.66671 m in water (1481 m/s) or 3.37619 m in rock at 3000 m/s; 100 Hz at E/N0 1000 gives 0.0355881 ms (0.052706 m in water).
- The clock is not the limit: White Rabbit's 1 ns is 0.000280993 of even the best case above [DERIVED], so signal bandwidth and signal-to-noise set the resolution, and site noise sets those.
- Station count: scatter 1 / 0.5 / 0.25 / 0.125 of a 4-station value for 4 / 16 / 64 / 256 stations [DERIVED].
- Comparison word: different niche. The network has no stated strain noise floor, so no ratio to the DAS bars is made; a DAS fibre could be one of the station types (today version). DART's 15 s sampling resolves only below 0.0333333 Hz [DERIVED], so the dual-path stations sampled at 100 Hz class rates target faster events than DART does.

### B4. 063 air-gap / prism / gate
- Published bars: free-space and fibre isolators 30 to 40 dB typical, at least 55 dB in tandem [PUBLISHED, listing, RP Photonics and Thorlabs via the GAP-SIMS ROW450 report; the Thorlabs page returned an empty page this pass]; thin-film lithium niobate modulator, 30 dB extinction, 1.4 V half-wave voltage, 210 Gbit/s at 100 Gbaud, response measured 35 to 100 GHz [PUBLISHED, opened, Nature 2018]; all-optical switching about 46 fs at 80 fJ in lithium niobate nanophotonics [PUBLISHED, opened, Nature Photonics 2022] and 260 fs at 35 fJ in graphene plasmonics [PUBLISHED, opened, Nature Photonics 2020]; commercial one-way data diode up to 100 Gbps [PUBLISHED, opened, Owl Talon Torrent].
- The dark-lined entry trap [DERIVED from R^n]: 3 bounces give 39.0309 / 50.9691 / 60 dB (lining reflectance 0.05 / 0.02 / 0.01 [ASSUMED]); 5 bounces 65.0515 / 84.9485 / 100 dB. Against a 40 dB isolator: -0.9691 / +10.9691 / +20 dB at 3 bounces. Vent tube below cutoff: 31.993 dB per diameter, 95.9789 dB at 3 D, 159.965 dB at 5 D.
- Split-reference readout cost on the main path [DERIVED]: tap 0.001 takes 0.00434512 dB (reference at -30 dB); 0.01 takes 0.0436481 dB (-20 dB); 0.05 takes 0.222764 dB (-13.0103 dB).
- Comparison word: different niche. A dark trap removes stray light by absorption; it is not a non-reciprocal isolator (a static linear structure cannot isolate, Jalas et al. 2013, prior run). As stray-light suppression the mid and best trap at 3 bounces is modeled above a 40 dB isolator's figure, and 5 bounces is modeled above the 55 dB tandem figure in all three cases. Data-diode throughput is not compared (the unit holds and gates; it is not a link).

## C. Ceiling checks on new upgrades and remaining below-bar items

### C1. 048 gel computing (thin/aerogel carrier, D1 / D2 / D3 media, trapping, hex cup-stacking housings)
- Published bars: Flex-RV bendable 32-bit RISC-V on IGZO thin-film transistors at 60 kHz, under 6 mW [PUBLISHED, opened, Nature 2024]; GaAs Schottky diodes from about 100 GHz to over 2 THz [PUBLISHED, opened, Virginia Diodes]; RSFQ T flip-flop to 770 GHz [PUBLISHED, listing, IEEE 1999].
- D1 polymer diode gel, transit bound 10 kHz to 1 GHz [MODELED, RUNS-DEC11-GEL]: 0.166667x to 16666.7x Flex-RV's 60 kHz clock; the mid band 111.1111 kHz to 11.1111 MHz is 1.85185x to 185.185x. A transit frequency is not a clock: at 20 device delays per cycle [ASSUMED] the mid band gives 0.0925926x to 9.25925x Flex-RV.
- D2 field-aligned micro-diode fluid, RC bound [MODELED]: 354.831 GHz at Rs 100 ohm is 0.177416 of VDI's 2 THz top; Rs 10 ohm 3.5483 THz (1.77415x); the 22.177 THz top case is 11.0885x the VDI top and is an RC-only bound that ignores transit time and parasitics, so it is not a credible ceiling. Loose contact at 1 Mohm drops it to 35.4796 MHz (0.0000177398 of 2 THz), which is why the trapping and hex cup-stacking housings that hold contact matter.
- D3 superconducting diode fabric (superconducting characteristic frequency) [MODELED]: 0.0628049 / 0.12561 / 0.314025 / 0.628049 of the 770 GHz RSFQ bar at IcRn 0.1 / 0.2 / 0.5 / 1.0 mV. Matching 770 GHz needs IcRn 1.59223 mV [DERIVED].
- Carrier: a 10 K rise with no cooling loop takes 41.813 s in heavy gel and 0.2 s in aerogel web (209.065x faster) [MODELED], so the lighter carrier depends on the active loop.
- Comparison word: D1 modeled above Flex-RV in its mid-to-high band (device bound, unbuilt); D2 matches the published GaAs diode band at Rs 10 to 100 ohm; D3 below the RSFQ bar unless IcRn reaches 1.59223 mV.

### C2. 051 wave barriers and all watercraft, 064 underwater tunnels - 10 to 12 s counter-wave split and golden-ratio timing
Model: the published-theory two-row barrier (Ursell 1947, deep water, 10 m draft, Pierson-Moskowitz sea, same code as PUBLIC-20) followed by a 50/50 split into a short path and a long path that is longer by half the peak wavelength (78.0388 m at 10 s, 112.376 m at 12 s) and rejoined at a 50/50 junction; energy not passed leaves by the junction's other port (sent sideways or back) or is lost in the long path. Long-path amplitude kept alpha = 1, 0.9, 0.7 [ASSUMED]. "Blocked" means not passed behind the device.

| Peak period | Two rows only [MODELED] | Split only, alpha 1 | Two rows + split, alpha 1 | alpha 0.9 | alpha 0.7 |
|---|---|---|---|---|---|
| 10 s | 0.495615 | 0.64452 | 0.887053 | 0.897087 | 0.909589 |
| 12 s | 0.296395 | 0.64452 | 0.820106 | 0.836337 | 0.858243 |

- Lift [DERIVED]: at 10 s, blocked rises from 0.495615 to 0.887053 (passed energy falls from 0.504385 to 0.112947, 4.46566x less); at 12 s from 0.296395 to 0.820106 (passed 0.703605 to 0.179894, 3.91122x less).
- At the exact design period a perfect split cancels to 0 (machine precision); a long-path amplitude of 0.9 leaves 0.0025 and 0.7 leaves 0.0225 at that one period. Over a real sea the split alone blocks 0.64452 at both periods because the sea spreads energy across periods and the half-wave condition holds at one period only. Higher alpha-loss numbers look better only because damping in the long path is counted as removed energy.
- Phase-error sensitivity (two rows + split): 10 s: path length error 1 / 5 / 10 / 20 percent gives 0.886772 / 0.885082 / 0.881881 / 0.872488; phase error 10 / 30 / 60 / 90 deg gives 0.890459 / 0.884296 / 0.844967 / 0.779605. 12 s: length error 0.818792 / 0.812289 / 0.801215 / 0.769242; phase error 0.81625 / 0.793492 / 0.727945 / 0.641031. At one period the leftover is sin^2(error/2): 0.00759612 at 10 deg, 0.0669873 at 30 deg, 0.25 at 60 deg, 0.5 at 90 deg. A small phase error of 10 deg slightly raises the broadband figure at 10 s because it moves the notch toward the longer periods the rows block least.
- Period mismatch: a split tuned for 10 s still blocks 0.673848 in a 12 s sea; tuned for 12 s it blocks 0.531266 in a 10 s sea (split only).
- Golden-ratio row spacing, three rows of 10 m draft, mean and minimum blocked over 6 / 8 / 10 / 12 / 14 s seas [MODELED]: golden 40 then 64.7214 m: mean 0.583922, minimum 0.206332; equal spacing with the same total length (52.3607 m twice): mean 0.556799, minimum 0.196495 (golden adds 0.027123 mean and 0.009837 minimum). Golden 50 then 80.9017 m: mean 0.582281, minimum 0.212445, against equal 65.4508 m twice: 0.552162 and 0.200489. Order matters: golden with the short gap second (40 then 24.7214 m) gives mean 0.551207 and minimum 0.174426, below equal 40 / 40 m (0.551039 and 0.179641 minimum).
- 064 tunnel at depth: the share of surface wave energy flux left below depth d is exp(-2kd) [DERIVED]: 10 s: 0.447027 at 10 m, 0.199833 at 20 m, 0.0178513 at 50 m, 0.000318669 at 100 m, 3.23609e-11 at 300 m; 12 s: 0.571711, 0.326853, 0.0610776, 0.00373047, 5.19149e-8. So at 50 to 300 m the tunnel body already sits below most swell energy; the split and golden timing matter for the docking ends, shallow approaches and surface links.
- Comparison word: modeled above the earlier two-row figures (49.6 percent to 88.7053 percent at 10 s, 29.6 percent to 82.0106 percent at 12 s); no published commercial breakwater transmission figure was opened, so no world-best ratio is made. Each split needs a 78 to 112 m long channel per element.

### C3. Gel light-gate loop (044) with the fastest published switches
Hold time of the loop tau = n / (c alpha). Gel loop at 0.1 dB/cm (n 1.40 [ASSUMED]) tau 2.02811 ns; energy kept while the gate closes exp(-t_switch / tau) [DERIVED]:

| Switch | t_switch | t / tau | Kept during switching |
|---|---|---|---|
| Published TFLN-on-Si3N4 switch, under 3 ns (OFC 2025, listing) | 3 ns | 1.47921 | 0.227818 |
| TFLN 100 GHz class modulator, 10-90 rise 0.35 / bandwidth | 3.5 ps | 0.00172574 | 0.998276 |
| Graphene plasmonic all-optical (opened) | 260 fs | 0.000128198 | 0.999872 |
| Lithium niobate all-optical (opened) | 46 fs | 0.0000226812 | 0.999977 |

- Lift: 3 ns to 3.5 ps keeps 4.3819x more light at 0.1 dB/cm; 33.9223x at 0.23 dB/cm (tau 0.850295 ns); 1.15922x at 0.01 dB/cm (tau 20.2811 ns).
- Ceiling: a fast switch fixes the closing loss, not the hold. After closing, light still fades with tau (2.02811 ns at 0.1 dB/cm). A 1 us hold needs 0.000202811 dB/cm (n 1.40) [DERIVED]; the published Si3N4 ring (Q 4.22e8) holds 351.732 ns. The 3.5 ps rise uses the 100 GHz response range of the Nature 2018 modulator, whose numeric 3 dB bandwidth was listing level this pass.
- Comparison word: with a ps or fs switch the gel gate matches the switching bar; its hold stays below the Si3N4 and CaF2 loops by the loss ratio.

### C4. Unit arrays and central light source (049)
- Published bars: photonic power converter 68.9 +/- 2.8 percent at 858 nm and 11.4 W/cm2 [PUBLISHED, listing, Helmers 2021]; 975 nm broad-area diode lasers 76 percent at 10 C and 85 percent at -50 C [PUBLISHED, opened, Crump et al. 2006].
- Electric out per electric in = catch x 0.689 x source efficiency [DERIVED]: one 4 cm2 face at 0.05 m: 0.00438631 / 0.00614084 / 0.00666719 / 0.00745673 for source 0.5 / 0.7 / 0.76 / 0.85; hex faces of the truncated icosahedron (catch 0.71862): 0.247565 / 0.34659 / 0.376298 / 0.42086; full ideal enclosure: 0.3445 / 0.4823 / 0.52364 / 0.58565.
- Flux: 100 W at 0.05 m gives 0.0279219 of the 11.4 W/cm2 record test flux; reaching 11.4 W/cm2 over a whole shell needs 3581.42 W at 0.05 m, 14325.7 W at 0.1 m, 128931 W at 0.3 m. Each watt out at 0.689 leaves 0.451379 W of heat in the converters.
- Ceiling: 0.52364 electric out per electric in at room temperature with a full enclosure (0.58565 with a -50 C laser), 0.376298 with hex faces only. The 68.9 percent converter figure is at 858 nm and the 76 percent laser at 975 nm, so the product is an upper bound from two unmatched records, not a matched pair (leftover).
- Comparison word: below the record flux at the current source; the full-shell ceiling matches the product of the two published records by construction.

### C5. Anatomy hearing strips (054) to 20,000 Hz
Model: clamped-clamped strip across a slot b in water, f = (4.730^2 / 2 pi)(t / b^2) sqrt(E / 12 rho) / sqrt(1 + G rho_w b / (rho t)), G 0.5 / 0.67 / 0.8 [ASSUMED], same relation as runs_f7.py (reproduces 7600.3 Hz for 25 um PVDF at 1 mm).
- Thinning lowers the pitch: 9 um PVDF at 1 mm gives 1675.39 Hz, below the 25 um figure. Thicker film raises it: 52 um at 1 mm gives 22069.4 Hz; 20 kHz at a 1 mm slot needs 48.5659 um PVDF [DERIVED].
- Slot width for 20 kHz in water (worst / mid / best G): 25 um PVDF 0.712363 / 0.675079 / 0.653136 mm; 9 um PVDF 0.388894 / 0.367976 / 0.355736 mm; thin-film AlN [ASSUMED E 330 GPa, 3260 kg/m3] 1 um 0.279431 / 0.263797 / 0.254727 mm, 2 um 0.42292 / 0.399377 / 0.385705 mm; silicon [ASSUMED 169 GPa, 2329] 1 um 0.244632 / 0.230905 / 0.222947 mm.
- Published bars: human hearing 20 Hz to 20 kHz and a piezoelectric MEMS artificial basilar membrane with tonotopy 2.92 to 12.6 kHz [PUBLISHED, opened, Scientific Reports 5:12447, 2015]; MEMS membranes 2 to 20 kHz [PUBLISHED, listing, prior run].
- Comparison word: the 25 um PVDF strip reaches 20,000 Hz by narrowing its slot to 0.675079 mm (mid) or by using 48.5659 um film at 1 mm, which is modeled above the 12.6 kHz opened MEMS bar and matches the human top. The ask "thin it" points the wrong way for pitch; thinning helps sensitivity, while narrower slots or thicker or stiffer films raise the top.

## Leftovers to watch (exact gaps kept)
- 050: no named site; PUE inputs are [ASSUMED]; the best case 1.04821 depends on 0.99 eConversion UPS and zero mechanical-trim hours. Monte Carlo P50 1.14987 is 0.05987 above Google's 1.09 and 0.07987 above Natick's 1.07. Natick's own site returned HTTP 500; 1.07 is from DCD.
- 050: Uptime 1.54 is quoted second-hand on Google's page; the earlier file's 1.56 (2024) stays listing level.
- #385: stacking the gate with in-frame pruning assumes independence; no accuracy was measured. VisionZip's 95 percent is an average over 11 benchmarks, not per scene.
- 056: vapor-chamber effective conductivity was not opened (sciencedirect and a CityU page returned empty pages); seed 1300 is 0.590909 of diamond 2200.
- 057: no strain noise floor stated for the stations; the 1e-12 strain per root Hz DAS figure is listing level (IEEE fetch timed out). Old leftover kept: catcher 1.0 vs 1.4629 (gap 0.4629).
- 063: isolator 30 to 40 dB and 55 dB tandem figures are listing level (Thorlabs empty page this pass); worst-case trap at 3 bounces is 0.9691 dB short of a 40 dB isolator.
- 048: D2 top 22.177 THz is RC-only; D3 needs IcRn 1.59223 mV for 770 GHz; RSFQ 770 GHz is listing level; foam and aerogel shock cushioning still not modeled.
- 051 / 064: the split needs a 78.0388 m (10 s) or 112.376 m (12 s) long path per element; finite depth, channel friction, directional spread and real junction losses are not modeled (tank test or BEM). Golden spacing tested on 2 layouts only; reversed order lost 0.005215 minimum against equal 40 / 40 m. No published commercial breakwater transmission figure opened.
- 044 gel gate: the 100 GHz figure for the Nature 2018 modulator is listing level for the numeric bandwidth; hold time stays 2.02811 ns at 0.1 dB/cm, 0.000202811 dB/cm needed for 1 us.
- 049: 858 nm converter and 975 nm laser records are unmatched wavelengths; converter efficiency at 0.31831 W/cm2 still not found.
- 054: AlN and Si constants are [ASSUMED] handbook values; added-mass G is [ASSUMED]; strip damping in water not modeled.

## Sources
Opened this pass: datacenters.google/efficiency (Google PUE 1.09, 1.08, 1.04; Uptime 2025 1.54 quoted); DCD Project Natick analysis (1.07); lefdalmine.com lower power usage and cooling pages (1.15, below 1.10, 1.08 to 1.15, 8 C seawater); Schneider Electric Galaxy VS brochure (97 percent double conversion, 99 percent eConversion); arXiv 2412.04467 VisionZip; arXiv 2403.06764 FastV; e6cvd.com TM200 (above 2000 W/mK; grades 1000 / 1800 / 2000 / 2200); Panasonic PGS catalogue (700 to 1950 W/(m K)); white-rabbit.web.cern.ch; silixa.com Carina; nature.com s41586-018-0551-y (TFLN modulator); nature.com s41566-022-01044-5 (46 fs, 80 fJ); nature.com s41566-019-0547-7 (260 fs, 35 fJ); owlcyberdefense.com Talon Torrent (100 Gbps); nature.com s41586-024-07976-y (Flex-RV 60 kHz, under 6 mW); vadiodes.com (100 GHz to over 2 THz); opg.optica.org QELS 2006 JWB24 (76 percent, 85 percent); nature.com srep12447 (2.92 to 12.6 kHz; 20 Hz to 20 kHz).
Listing level or prior-run citation: J. Lightwave Technol. 2019 1e-12 strain per root Hz; IEEE 1999 RSFQ 770 GHz; Helmers 2021 68.9 percent; Prophesee IMX636; RP Photonics and Thorlabs isolator ranges; OFC 2025 TFLN-on-Si3N4 switch; Ursell 1947 via Porter and Evans 2013 (PUBLIC-20 code); Science doi 10.1126/science.aat5522; NOAA DART.
Fetch failures this pass (status as returned): natick.azurewebsites.net HTTP 500; thorlabs.com empty page; agupubs DAS paper timed out; doi 10.1109/jlt.2019.2904560 timed out; sciencedirect vapor-chamber paper and scholars.cityu.edu.hk returned empty pages.

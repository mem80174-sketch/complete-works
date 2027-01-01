# Console max-ceiling improvement and stress-test report (private)
Date: 2026-12-12. Owner: the project. Scope: ordinary commercial hardware only, plus the four cross-referenced provisionals in their ordinary-parts modes (PN-3 64/209,221 lowest-class liquid block; PPA-FS-E 64/205,075 modular repairable units; PPA-FS-G 64/205,090 hex enclosure menu; PN-8A 64/209,401 sec 8.40 ordinary-parts folding screen). No claim text. Tags: [PUBLISHED], [MODELED], [DERIVED], [ASSUMED].
Files: console_max_ceiling_loop.py (script), console_max_ceiling_loop_output.txt (raw output, 7 loops, iteration ledger, key findings). Built on console_heatfirst_vent_mesh_study.py (same geometry and air model). First-pass screens, not CFD, not prototype data; most inputs are [ASSUMED] and are listed in the raw output next to each result.

## Top bottlenecks caught and the fix that raised the ceiling

### Loop 1 - Thermal, dust, Qi pad, cartridges (5-wall, 12 deg, 125.76 mm hex)
- Hidden term: the vent study's core lump is 0.0991 Pa [MODELED]; a real fin stack or PN-3 radiator drops far more. With a dense core (20.0 Pa extra [ASSUMED]) and 30% mesh plus intake clogging, the 180 mm axial gives exhaust 50.29 C at 350 W and 55.35 C at 420 W [MODELED], outside both targets (50.0 C and 55.0 C [ASSUMED]). The 200 mm axial gives 47.59 C and 52.10 C, inside both. The 180 mm radial blower gives 38.32 C and 40.98 C but is 10.10 mm too tall for the component zone.
- Fit conflict from the swap: component zone is 70.50 mm; the 200 mm axial stack misses by 0.10 mm and its square corners miss the cartridge faces by 8.70 mm [DERIVED, stack heights ASSUMED]. Fix: round shroud ring (gap +32.72 mm) and recover at least 0.10 mm of stack height. The 12 deg center plenum gap is only 10.00 mm, so no fan can sit in the ceiling plenum.
- Dust: 30% mesh clogging costs 0.909% to 3.688% of flow, mesh plus intake filter 2.113% to 13.279% [MODELED]. The intake filter matters more than the exhaust mesh.
- 420 W spike: 70 W for 30 s into a 1.2 kg aluminum mass is 1.951 K [DERIVED]; air swap time 0.448 s, so the spike is a metal-temperature event.
- Qi pad (target 38.0 C): plenum heat is solved by a 3.0 mm aerogel-class barrier at 0 W (36.45 C at 50.0 C plenum; 38.74 C at 55.0 C). Qi self-heating dominates: 5 W reaches 53.26 C and 15 W 82.29 C at 55.0 C plenum without a spreader. Best stack: 6.0 mm barrier plus a 3.0x lateral spreader gives 37.03 C at 5 W, 52.26 C at 15 W. 15 W stays outside target in every stack tested. The barrier costs center height: 10.00 mm gap becomes 7.00 mm with 3.0 mm added. No metal inside the coil footprint.
- Cartridges: a 45 kPa gasket pushes back 113.77 N, more than 12 magnets at 6.0 N (72.00 N), so it self-ejects. Soft 8 kPa gasket with 4 magnets nets 3.77 N. Floating on any gasket the cartridge natural frequency (96.5 to 228.9 Hz) sits in the fan blade-pass range (58.3 to 233.3 Hz), transmissibility about 5.1. Fix: hard-stop keyed bosses plus preload; in-band (10 to 25 N net) combinations found: 8 x 4.0 N, 10 x 4.0 N, 8 x 5.0 N, 6 x 6.0 N on the soft gasket. Preload ratio 51.5 against 0.5 g at 8 x 6.0 N. Leak at 0.10 to 1.00 mm perimeter gap is 0.635% to 6.354% of wall flow; on exhaust walls it only short-circuits the louver, the dust risk is at the intake filter, so reuse the gasket and bosses there.

### Loop 2 - Ring controller (Tank and Morph)
- The stated 28.0 mm well and 30.0 to 32.0 mm collar are too small for a 17.0 mm cap with 5.0 mm travel (needs 29.0 mm well, 33.0 mm collar). Fix: 16.0 mm cap and travel limited to 4.5 mm (27.0 mm well, 31.0 mm collar) [DERIVED].
- Ring diameter cannot serve both thumb ends: XL clearance plus small-thumb reach margin sums to +0.00 mm (travel 5.0, button 8.0) or +0.50 mm (travel 4.5, button 8.0), independent of ring diameter. Ring 46.0 mm gives XL flank force 34.62 gf at the 1000 gf peak, outside the 32.5 gf target; ring 49.0 mm gives -0.50 mm small-thumb reach margin. 21 combinations reach zero margin on both ends; none reach 0.5 mm and 2.0 mm. Margin has to come from travel, button size, or a size-adaptive cap and collar kit on the single faceplate. Dome 72.5 to 80.0 gf on the cardinal buttons adds margin.
- Morph seam: magnets alone carry 14.4 N shear against 1275 N drop inertia (1.0 m, 2.0 mm crush [ASSUMED]). 4 tapered steel pins in glass-filled boss give shear safety factor 1.51; 2 bayonet hooks give 2.51 against 382 N rebound tension. Play prying margin 1.60x with 4 magnets.
- Grips: telescoping slide wobble 0.333 mm at 0.10 mm clearance and 30 mm engagement (50.0 mm engagement holds 0.20 mm); 5475 adjustment cycles in 5 years against a 10,000 cycle target; sleeve hook strain 2.250% at 8.0 mm length is outside the 2.0% ABS-class limit, 1.440% at 10.0 mm is inside.

### Loop 3 - Keyboard and folding screen
- Screen alone tips backward at 3.29 N top-edge force at 25 deg lean against a 4.0 N touch; with halves 7.97 N, with keyboard 13.51 N (target 8.0 N [DERIVED]).
- With halves docked and no keyboard the center of mass is near the front line: 0.12 N forward-pull tips it at 15 deg lean (0.68 N at 25 deg). Grips resting on the desk are not modeled.
- Handheld mass 1.14 kg (1.54 kg with keyboard) against a 0.90 kg comfort ceiling [ASSUMED]; budget is 140 g per half at a 0.62 kg screen.
- A single 0.20 kg keyboard half needs mu 0.306 at a 0.6 N horizontal key push [ASSUMED]; dusty glass 0.25 and oily wood 0.30 fall short. Fix: pad compound mu at least 0.50 (1.63x) with a wipe-clean texture.
- Pogo data and power on the rails: 7300 docking cycles in 5 years against a 100,000 cycle class rating [ASSUMED]; wired path 1.0 ms frame against 7.5 ms shortest BLE interval [PUBLISHED].

### Loop 4 - Cartridges
- 5.0 W NVMe-class in a sealed plastic cartridge: 167.7 C steady, throttle in 219.1 s. Aluminum shell: 120.6 C, 360.6 s. Cage clamped to the front plate (6.0 K/W): 80.0 C, no throttle in 1800 s; with front-plate intake air (4.0 K/W): 70.0 C. UFS-class at 2.5 W: 57.5 C and 52.5 C in those two options.
- Bare M.2 rated about 50 cycles [PUBLISHED class value] against 7300 swaps in 5 years; use a cartridge contact set rated 10,000 cycles (SD-class reference) plus a replaceable console-side contact module.
- Pin-sequence window 10.0 ms against 32.0 ms to flush a 64 MB cache at 2000 MB/s [ASSUMED]; fix: latch until unmount plus flush-on-idle.
- NVMe has no physical write-protect pin; use the WP# pin of a small separate Museum Save flash, slider through a pull-up so a lost slider fails to protected.
- ESD: 15 kV air needs about 5.0 mm to jump; grounded lip within 1.0 mm of signal contacts, contacts recessed 1.5 mm, long ground pin, low-capacitance TVS per line.

### Loop 5 - Tandem booster
- Uncompressed 4K 120 Hz 8-bit return is 23.888 Gbps [DERIVED]: 108.6% of an assumed 22.0 Gbps USB4 PCIe tunnel, 74.6% of 32.0 Gbps, 37.9% of OCuLink PCIe 4.0 x4 usable 63.015 Gbps. One frame takes 9.048 ms and 6.221 ms on the two tunnel cases against an 8.333 ms frame period; 3.159 ms on OCuLink. Fix: 3:1 compression or a dedicated display path; prefer OCuLink for the return path.
- Sync round trips per frame within a 10% budget: 83.3 on USB4 (10.0 us [ASSUMED]) versus 833.3 on OCuLink (1.0 us [ASSUMED]); batch commands.
- USB PD 3.1 EPR tops at 240 W [PUBLISHED], below the 350 W console: power over the cable is a top-up only. Class II supply Y-capacitor discharge 7.92 uJ per connect [DERIVED, 2.2 nF assumed]: use grounded supplies on both ends, shell-first mating, TVS, bus power off until link training; OCuLink is power-down-before-connect.
- PN-3 headroom: with the dense core, air path capacity at 55.0 C exhaust is 415.2 W (180 mm axial, clogged), outside the 420 W spike, and 464.9 W (200 mm axial). The liquid block moves heat into the loop (0.717 L/min for 250 W at a 5 K rise) but the exhaust-air limit still sets sustained watts.

### Loop 6 - Legacy converters, archive, Trophy Vault
- 5 V CMOS-threshold parts need 3.50 V highs: a 3.3 V host misses by 0.20 V, a 1.8 V host by 1.70 V; 5.0 V into a 3.3 V card is 1.40 V over the assumed absolute maximum. Fix: keyed shells per family, adapter-ID resistor read at 1.0 mA before any rail, rail off by default, soft start (6.6 mA inrush), translators in high impedance until rail good plus 10.0 ms, ground-first pins, TVS.
- Hardware write gate in the data path (default-off write lines, low-supply block): decision time 6400x faster than one byte at 250 kHz. Firmware alone is not the lock.
- Read integrity: one-byte XOR misses 0.3906% of corruptions; two full passes plus SHA-256 give about 4.00e-06 undetected errors per image at an assumed 0.001 frame error rate. Cap at 5 passes.
- Vault: sandboxed parsers; show "date not recorded" where a format has no date; label shared items "archived from original media". Legal boundary list (owner media only, no bundled firmware, no circumvention of access controls on encrypted media, descriptive trademark use) is for counsel to confirm.

### Loop 7 - Combinations
Gasket plus keyed bosses plus hard-stop magnets (cartridges and intake filter); aerogel barrier plus lateral spreader under the Qi pad; hardware write gate in the Memory Card Hub; magnets plus tapered pins plus bayonet hooks on the Morph seam; cartridge shell clamped to the front plate using the front-wall intake; pogo data and power on halves and rails with wireless as fallback; pad compound mu 0.50 or more on keyboard halves, screen feet and kickstand.

## Leftovers to watch (open prototype tests, with exact gaps)
1. Real fin stack and PN-3 radiator pressure drop and a real fan P-Q curve with stall dip (all Loop 1 flows use generic curves). 200 mm fit gap is -0.10 mm height, -8.70 mm square corners.
2. Qi pad surface temperature with a phone at 5 W and 15 W; 15 W is at 52.26 C best case in the model against 38.0 C. Check Qi efficiency with the barrier and spreader fitted.
3. Cartridge rattle and whistle across 50 to 100% fan speed; net retention after 1,000 pop-outs; months-long dust loading and clog detection.
4. Thumb-mold test (18.0 to 26.0 mm) on a force plate for ring, collar, cap and dome choices; real stick travel against the assumed 5.0 mm.
5. Morph drop test (1.0 m, hardwood and concrete), pins, bosses and hooks; 10,000 cycle tests of the 3-click slide and snap sleeve.
6. Real component masses; tilt-table tip test; whether docked grips touch the desk; pad mu on glass, lacquered wood and dusty film.
7. Cartridge thermal soak in the front slot at 350 W with a 420 W spike; WP# part datasheet and brownout behavior; ESD gun test at 8 kV contact and 15 kV air; 10,000 cycle mating test.
8. USB4 and OCuLink real throughput and latency at 0.5 m and 1.0 m; hot-plug and ground-loop touch test with Class I and Class II supplies.
9. Sacrificial card per family: measured voltage and idle current; replay with the gate in place and hash-compare after 50 archive runs; which save formats carry dates; counsel review of the legal list.
10. Near-misses kept: 200 mm axial slack of 0.10 mm; ring size at the zero-margin edge for both thumb ends; foam-free mesh option stays as is.

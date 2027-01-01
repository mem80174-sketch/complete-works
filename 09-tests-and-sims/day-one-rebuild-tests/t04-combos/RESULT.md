# GEM and three-tier interconnect combinations

Builds on the checked t04 models (copper wire energy, gel conduction cell). Run: ./run_all.sh. Inputs: inputs.json. Raw: raw/.

Checks: copper 1 mm switching energy 49 fJ matches the hand value; bare gel resistance matches the closed form; negative-exponent products checked against exact fractions.

## Three-tier interconnect system (interconnect_combos.py)
Job: deliver one value from a core to 256 exits. Metric: pJ per delivered value.

Each partner:
- Tiny negative-exponent scaling (the design): executed mantissa and exponent multiply. After 200 chained multiplies a 48-bit mantissa holds 1.8e-14 relative error and a 53-bit mantissa 5.6e-16. float64 overflows on a long chain of 3s. Against a 512-bit word, a 64-bit payload cuts link energy to about 0.13. Against float64 at the same precision it costs about the same bits (1.02x). Beyond float64 range it beats a two-word extended format (15.3 against 33.9 pJ) and is about even with block floating point sharing one exponent (14.3 pJ). Exact results need every significant bit carried; at 512 significant bits there is no saving. Carrier-encoded b^k saves 2 to 4 bits per value.
- Roots, veins and Flashpoints: any-direction routes are 23.6 percent shorter than Manhattan, 45 degree routes 19.7 percent. Exit-pin Flashpoint saves 86 percent on a 512-bit value with a 64-bit payload, exit bay 76, mid-path 42, root 8. Flashpoint conversion costs about 1.7 percent of the wide-word energy at 0.5 fJ per mux; break-even path is 0.1 mm (0.02 to 0.4 mm over 0.1 to 2 fJ). Murray taper at equal volume cuts fluid loss 90 percent and electrical loss 75 percent; the electrical optimum is 80 percent. A data tree uses 150 mm of wire against 978 mm for direct links but each bit travels 4.7 against 3.8 mm.
- Crystal unit: stacking 256 nodes in 4 layers cuts mean link energy from 563 to 287 fJ per bit, 16 layers to 156. Once stacked, the shorter hops leave little for optics: 400 fJ optics save 4 percent at 4 layers and nothing at 16. Laser through crystal keeps 89 percent over 50 mm at 0.1 dB/cm.
- Super cable and Superunit: at equal volume a radial superunit has the same mean path as a rack (678 against 685 mm). At 1.5x and 2x density link energy falls 7 and 12 percent. Power and optics sharing a jacket heat the optics 2 to 50 K depending on loss and jacket. A 400 V bus loses 75 W against 5.2 kW at 48 V on the same 100 mm2.
- Multi-lane paths: power-gated shoulder lanes cut delay from 6.4 to 0.19 ticks at 70 percent load, using 1.09 lane-ticks per packet against 1.14 for low-power idle. At 85 percent they are about even (1.09 against 1.10).
- Rack-edge storage: spreading the store along the bus cuts bus loss from 43 W to under 3 W with 4 segments. Net gain turns negative if each doubling of segments costs 0.02 points of converter efficiency. As a data store, 50 mm from compute costs 1.65 pJ per bit against 4.5 at 1 m.
- Security hooks: three fallback planes give 99.9 percent survival at an assumed 8 percent plane failure, falling to 99.6 percent with 5 percent common cause. Cost about 3.3 percent idle power and 13 percent area (filed estimates). Three separate channel domains match redundant copper unless failures are shared.
- Crystal wrap and path-cut: a 0.7 dB optical switch adds 3.5 to 7 percent to optical link energy. A 50 ohm copper switch adds 35 ps.
- The materials: cladding permittivity 2.0 against low-k 2.7 cuts wire energy 24 percent. Lower conductor resistivity only trims delay. Unmeasured; bench measurement needed.
- Reuse: thermoelectric recovery from 60 C returns 1.9 percent.

Combined system, 10 mm die, 512-bit values: baseline 136 pJ; plus payload 32.8; plus roots and exit Flashpoints 15.3; with security, wrap and reuse 15.5. float64 with 45 degree routes is 13.7, so for ordinary numbers the combined design is about even to slightly worse.
100 mm package: baseline 1380 pJ; payload and roots on copper 135; with 2 pJ wireless 112; with assumed 400 fJ optics 39.9. float64 with 45 degree routes 140. Optics must be below about 1.6 pJ per bit to help here.

## GEM body system (gem_combos.py)
Job: the staged 424 W, 0.274 m2, 10 mm body. Coolant and lid resistance of 4.6 K added on both sides.

- Heat: staged GEM 4.72 K against 4.63 K for a potted board on a cold plate, about even. At 10 W/cm2 on a strong cold plate, staged GEM 8.9 K, best 1 mm-gap spacing 5.4 K, board 2.7 K.
- New materials: dispersed filler tops out near 1.4 W/mK at 30 percent. Replacing graphite sheets with slag-basalt ceramic is worse (7.5 K); diamond or boron arsenide sheets only match graphite. To replace silicon, a continuous skeleton is needed: 10 percent diamond gives about 200 W/mK, 50 percent SiC about 60.
- Tamper potting: a 100 um shell at 0.5 W/mK adds 2 K at 1 W/cm2; the heat window adds 0.3 K.
- Flood, empty and seal: filling the 2.7 L body with 465 mPa s gel takes 52 s through a 10 mm port and 14 min through 5 mm. Sixteen bodies on one 20 mm header take 104 s. Softening a thermal gel by 20 K costs about 220 kJ.
- Hybrid store: for a 1 hour run with 5x pulses, the hybrid is 4.3 kg against 5.1 kg for the best single battery. With 2x pulses or 4 hour runs the energy battery alone is lighter. Converter mass decides the 10x case. Gel carrier at 70 percent cell share adds 43 percent mass.
- Fuel mixes: a solid oxide fuel cell beats batteries after 1.4 h at 100 W/kg or 6.7 h at 20 W/kg. Diesel is lighter at 24 h unless the fuel cell exceeds about 100 W/kg. Small 424 W fuel cells are not common products.
- Super-battery: 7 to 10 kg for 24 h on assumed cell figures, against 7.5 kg for fuel cell plus hybrid. Hot stages need 20 to 40 mm insulation at 110 C and far more at 700 C, so they cannot sit in the gel.
- Gelled fuel: 1 to 8 percent gellant costs that share of fuel energy. A 1 mm sensor module needs 1.4 Pa yield stress to stay put. At 50 Pa, pumping through a 10 mm line rises from 32 to 85 kPa, and a 0.5 mm crack in a 2 mm wall holds under 0.1 m head.
- Manufacturing feedstock: holding ceramic slurry needs 0.1 to 1.9 Pa and metal paste 0.3 to 5.6 Pa, inside the published 0.1 to 10 Pa range for embedded printing. Thermal setting takes 7 s at 1 mm and 12 min at 10 mm. This matches existing embedded printing; the reversible hardening is the added feature and needs a bench test.
- Ceramic-hex panel: replacing 10 percent of the core with gel adds 3.4 kg/m2 and still floats; the limit is about half the core. As an enclosure wall it passes 47 W/m2 at 20 K, so compute inside needs its own coolant loop.
- Body armor: a 1.2 ms stiffening response is fast enough for falls (23 ms warning at 0.1 m) and thrown objects, but not for fast fragments unless seen from about 0.5 m or more. At equal 20 mm stroke, a constant-force yield layer lowers peak force from 4.8 kN to 4.0 kN at 800 N yield and 2.4 kN at 2.4 kN yield. Typical magnetorheological fluid gives about 500 N over 100 cm2, so the needed yield force is several times higher. A 5 mm layer weighs 5 to 15 kg/m2. Trigger energy about 1 J per 100 cm2.
- Reuse: thermoelectric recovery 4.7 W; leftover light about 9 W if light-powered; 2.6 kg of gel recoverable. A 30 percent phase-change share absorbs 6.5 min of full load.
- HoldGate and tensor engine: gating unchanged values saves 10 percent at an assumed 20 percent link share. 8-bit math with residual carry cuts sum error from 0.13 to 0.01. Both are close to standard clock gating and low-bit math.
- Robot medical scans: GEM torso compute is 2.7 L and 2.7 kg, plus 3.3 kg of battery per hour.

Combined GEM: alone 471 W wall, 4.72 K, 6.0 kg store. With new mats, HoldGate, tensor engine, security, tamper, hybrid store and reuse: 302 W, 3.06 K, 3.07 kg. A board given the same low-bit math and gating: 287 W, 2.82 K, 3.44 kg.

## Engine tech (engine_combos.py)
- GEM has no role in the hot engine wall: 100 um of gel would see thousands of kelvin at 119 MW/m2. Gelled fuel costs 1 to 2 s of Isp. A GEM power body for the hybrid rocket feed weighs 820 to 1370 kg against 700 kg for a standard pack. A soft GEM mount cuts a 0.5 ms shock to 0.18 but amplifies 10 ms shocks. A ground power unit can feed about 890 GEM bodies per MW of fuel.
- The interconnect has little energy role: 200 engine sensors use under 1 mW of link power. Its real role is keeping the two hybrid feeds electrically separate with optical or wireless links and trimming harness mass, which a standard bus also does.

## Combination status
42 owed rows: 33 modeled, 8 left for t08a-review, 1 still owed (COMBOS-DONE.csv). 22 further pairings are listed in COMBOS-OWED.csv. lookup --check passes.

## Limits
Link, mux, security and converter figures are assumed and swept. Super-battery and fuel cell masses are assumed. Armor model is one-dimensional. Cost is not modeled for most partners.

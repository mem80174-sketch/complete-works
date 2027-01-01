# Super-battery test

The Super-battery is the battery and fuel system. The owner started from batteries made out of waste refinery streams, then asked to add plentiful chlorine or ammonia and aluminum and combine the battery with a fuel, then chose the 3>1>2 cascade with a fast depot swap. Later the owner put it in the Hexformer and in a spacecraft pod.

Fairest reading: the cascade can be much lighter than a battery-only vehicle, and lighter than a standard fuel cell plus lithium battery. Whether it beats a diesel hybrid on weight depends on two things not yet shown in hardware: a light fuel cell (about 100 to 140 W/kg, against 18 to 25 W/kg today) and an aluminum-sulfur cell that delivers high power from a thick electrode. On daily cost, a plain lithium iron phosphate (LFP) battery is cheaper in every case tested.

## How it was tested

- Each version runs a full duty cycle (car 60 kWh, truck 800 kWh, construction site 800 kWh) with peaks and braking recovery.
- Whole-system mass counts cells, pack, insulation, cooler, fuel cell, fuel, tank, converter, aluminum-air cassette with its water, and capacitor when used.
- Daily cost counts energy, aluminum recycling, and replacement of each part over its life.
- Baselines: LFP and NMC packs (BNEF 2025 prices, EVE LF105 datasheet), sodium-ion (CATL Naxtra), a standard fuel cell plus LFP hybrid (Nissan e-Bio Fuel Cell), and a series diesel hybrid (Cummins X15 class).
- Validation: the pouch model reproduces the Pang 2022 Nature table (8.95 Ah Al-S, 2.65 Ah LFP). The aluminum-air model reproduces the ELTECH 1987 design (271 vs 272 kg aluminum, 741 vs 721 Wh/kg). Energy balances close exactly.
- Inputs are in inputs.csv. Code is core.py, system.py, run.py, combos.py, more.py. Raw outputs are in raw/.

## 1. Supercharged batteries from waste (Dec 24)

Outcome: mixed.

- Silicon-carbon LFP: 433 kg and $12/day in the car, against 481 kg and $11/day for LFP. The cell gain is 11%. It matches LFP cost only if it lasts about 3,800 cycles.
- Sodium-ion: 523 kg and $10/day. Stationary storage costs $0.022/kWh against $0.028 for LFP. It stays cheaper up to $118/kWh.
- Aerogel fire barrier adds about 0.014 kg per kWh.

## 2. Battery combined with a fuel, chlorine or ammonia and aluminum (Dec 25)

Outcome: mixed.

- Truck with silicon-carbon LFP and an ethanol fuel cell: 1,858 kg and $247/day. The battery alone is 5,775 kg. The same fuel cell with plain LFP is 1,954 kg and $242/day.
- Jet-type fuel 1,802 kg, ethylene 1,898 kg, ammonia 1,997 kg ($437/day).
- With today's 25 W/kg fuel cell: 5,089 kg.
- Silicon-carbon LFP with aluminum-air: 1,800 kg and $421/day.
- Chemistry limits: aluminum-sulfur 1,178 Wh/kg of active material, aluminum-chlorine 1,206, aluminum-air 8,046 per kg of aluminum.

## 3. Tier C: aluminum-sulfur battery alone

Outcome: depends on an unmeasured property.

- Car: 315 kg with the projected cell, 736 kg with the demonstrated thick electrode. LFP 481 kg, NMC 399 kg.
- Truck: 4,058 kg projected, 9,408 kg demonstrated, LFP 6,419 kg, NMC 5,318 kg.
- Break-even capacity: about 940 mAh/g to beat NMC and 800 to beat LFP. Demonstrated thick electrodes reach 520.
- Keeping it warm costs about 4.5 kWh/day in the car. A cold start takes 7 kWh, and it stays molten about 4.4 hours unpowered.
- Cost: $17/day against $11 for LFP in the car. Stationary storage $0.129/kWh against $0.028; it needs about 3,500 cycles.

## 4. Aluminum-air swap cassette

Outcome: mixed.

- Cassette 999, 689 or 336 Wh/kg (optimistic, middle, Phinergy-like). Recycling round trip 22%, 18%, 16%.
- Truck with an LFP buffer: 1,525, 1,873 or 3,051 kg, against 6,419 kg for LFP.
- Energy cost about $400/day against $120 for LFP. Recycling power must cost under $0.055/kWh to match diesel and under $0.024 to match LFP.
- A 5 minute swap replaces a 40 minute charge at 1.2 MW.

## 5. Tier M: fuel cell plus aluminum-sulfur

Outcome: mixed.

- Truck: 1,479 kg (541 Wh/kg) and $271/day. LFP plus the same fuel cell 1,954 kg and $242/day. Diesel hybrid 1,426 kg and $270/day.
- Energy cost $115/day against $257 for diesel, but the fuel cell costs about $300,000.
- Break-even against diesel: fuel cell 139 W/kg and $2,986/kW.
- Kept warm between shifts: 1,170 kg. Limited to 3C peak: 1,619 kg cold start, 1,453 kg warm.
- Demonstrated electrode: 2,045 kg. Today's fuel cell: 4,230 kg.
- The heat jacket adds nothing while running because the battery's own losses cover the 0.27 kW heat loss. The remaining need is idle hours.
- Construction site: 1,225 kg against 1,144 kg diesel. Car: 205 kg against 481 kg LFP, or 255 kg at 3C.

## 6. Tier P: full 3>1>2 cascade

Outcome: mixed.

- Truck: 1,494 kg and $351/day, overall efficiency 28%. Hydrogen cross-feed recovers 57 kWh and saves 16 kg.
- Lightest option for 2 to 4 hour duties. From 8 hours the diesel hybrid is slightly lighter.
- Car: 178 kg, or 247 kg at 3C.
- A 20% reserve cassette weighs 265 kg; the same energy as extra ethanol weighs 45 kg.

## 7. Hexformer use

Outcome: loses.

- Transformer oil runs about 43 C at half load and 75 C at full load, too cool to heat a 105 C battery directly. A heat pump would need 2.1 kW.
- 20 MWh backup: $0.127/kWh aluminum-sulfur, $0.028 LFP, $0.020 sodium-ion.
- A 1 second swell holds 2.8 kWh. Capturing it with a 5 MW capacitor costs about $300,000.

## 8. Spacecraft power pod

Outcome: depends on an unmeasured property.

- 25 t pod: 4.6 MWh usable (183 Wh/kg), 12.9 kW through a lunar night. Demonstrated electrode 1.7 MWh. Space Li-ion 4.0 MWh. Regenerative fuel cell targets 8 to 15 MWh.
- Warming the pod takes 590 kWh, about 7 MW during a 5 minute burn, a small share of engine heat.
- Electric pump for the hybrid rocket feed: 994 kg projected, 2,274 kg demonstrated, 1,168 kg power LFP.
- Dropping 10% of mass gains about 350 m/s. The flip costs about 260 kg of propellant.

## Combined latest design and best combination

All features on together (cascade, warm keeping, exhaust water recovery, heat store, better converter, cooler, cushion wall, ceramic surround, Li-ion capacitor): 1,116 kg and $334/day on the truck.

Best found by search over battery type, fuel, cascade and features:

- Lightest: aluminum-sulfur, jet-type fuel cell kept warm, aluminum-air cassette with exhaust water recovery, better converter and cooler. 1,060 kg and $362/day (1,003 kg with the assumed structural savings). This runs the battery at 12C and replaces it every 51 days.
- Lightest at a 3C limit: the same mix at 1,327 kg and $345/day. Without aluminum-air: 1,348 kg and $318/day.
- Cheapest: sodium-ion with a small ethanol fuel cell, 5,440 kg and $170/day.
- Demonstrated electrode, lightest: 1,220 kg at 12C.

Baselines given the same standard-practice features (warm-kept fuel cell): LFP 1,734 kg and $243/day, NMC 1,609 kg, power LFP 1,529 kg, diesel hybrid 1,426 kg and $270/day, LFP alone 6,419 kg and $140/day.

Warm-kept Tier M beats diesel on weight if the fuel cell reaches about 98 W/kg.

## Partner combinations

- Hybrid battery and capacitor store: adds 72 to 177 kg without shrinking the aluminum-sulfur pack, because energy rather than power sets its size.
- Mineral refinery: each kWh of aluminum-sulfur needs 0.65 kg chlorine, 0.58 kg aluminum and 0.77 kg sulfur.
- New fuel and power mixes: SOFC-GT raises efficiency to 60% but adds 175 kg. Li-S buffer 2,258 kg.
- Hex-lock wheel: four-wheel braking recovery saves about 150 kg; wheel-well charging saves 4 kg of cable.
- 200 MPGe car: aluminum-sulfur pack 223 kg against 343 kg, but standby heat lowers MPGe to 156 at 100 miles a day.
- Recapture: exhaust water recovery saves 91 kg on the cascade. A heat store adds 40 to 100 kg for under $2/day.
- Ground engine plus aluminum-sulfur: 859 kg at 12C, 1,173 kg at 3C, against 1,426 kg with LFP.
- Sea-salt marine duty: seawater saves 216 kg over 48 hours; Tier M is 2,822 kg against 2,921 kg diesel.
- Control layer: preheating the fuel cell saves 309 kg.
- Campus, buried vault, steam and salt pond heat: host heat barely changes storage cost.

## Earlier tests

The Christmas model claimed 1,008 Wh/kg. With water carried and a 130 W/kg fuel cell the same module gives 615 Wh/kg. The fair retest's same-mass comparison still holds (0.60 of the energy of extra ethanol), but on a real duty cycle Tier M is 24% lighter than LFP with the same fuel cell. The pod estimate of 25 MWh falls to 4.6 MWh of rechargeable storage. See PRIOR-TESTS.csv. The claimed 5x to 8x aluminum-air advantage comes out at about 2.4x to 7.2x an LFP pack at 139 Wh/kg.

## What was included

- WORDS-USED.csv: 737 entries from the messages, sibling inventions, the surrounding sessions, accepted proposals and fuel picks.
- LATER-KNOBS-USED.csv: 43 of 137 later knobs modeled.
- Combinations: 58 modeled, 40 owed, 46 screened out. 9 pairings owed by earlier batches were modeled.

## Limits

Duty cycles are simplified. Aluminum-sulfur power comes from thin-electrode data. Fuel cell weight and cost are targets. Structural savings from the cushion wall and ceramic surround are assumed. Many partner results are first-order estimates.

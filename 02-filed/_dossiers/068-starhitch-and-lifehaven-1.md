# 068 Starhitch and Lifehaven (#1)

## Versions retained

- Nov 6, Splitbay, a self-driving split trailer mobile mechanic with robot arms and two humanoid robots, from the project-tooling chat saved.
- Nov 8, Starhitch, the self-driving service vehicle, and Lifehaven, the mobile ER trauma version (to).
- Nov 23, the filed single long body with an interlocked deployable work bay.
- Nov 27, the split body restored with five opening options, individual drive sections and driving in any direction (to).
- Nov 29, an independent drive shaft per tire, drive parts on the sides, and the assembly order with the floor as the lift.

## Latest complete design

A self-driving, street-legal service vehicle with no tractor, in a sleek long body. The mechanic version, Starhitch, splits open down the middle so the shells slide apart in parallel. Which sections open is chosen per build, from all four sides plus floor and roof down to a center split only. Engine, battery and other drive parts sit on the sides, and each tire has its own drive shaft and vertical suspension, so the body can move in any direction. The floor is the lift itself, and a vehicle drives on and in. Robot arms on the sides do the work with stocked parts, fluids and fuel, and one or two humanoid robots help, oversee and talk to people. The care version, Lifehaven, is a mobile ER for 911 calls where robots work with AI or remote doctors. A combination body carries both. Independent safety interlocks keep the body from moving while anything is open. The owner assembles it by fitting the arms into the sides and roof while the chassis, lift, drives and suspension are built, then joining the finished sections. Tiers: towed or service body for commercial, combination body for middle, split body for private.

## What is in the filed text

- Filing of 11/23/2026 (64/204,907), T/01.txt:54-75: Summary.
- Filing of 11/23/2026 (64/204,907), T/01.txt:110-262: Vehicle, interlocks, service, care and combination versions.
- Filing of 11/23/2026 (64/204,907), T/01.txt:264-360: Claims 1 to 20.
- Filing of 11/23/2026 (64/204,907), T/01.txt:373-405: Later methods and combinations.
- Filing of 11/30/2026 (64/209,196), T/21.txt:210-363: Parts, wiring, split body, assembly and tiers.
- Filing of 11/30/2026 (64/209,196), T/21.txt:1636-1651: Claims 1 and 2.
- Filing of 11/30/2026 (64/209,196), T/21.txt:1681-1689: Claims 9 and 10 on the split body.
- Filing of 12/01/2026 (64/209,404), T/29.txt:328-357: Independent drive shaft per tire.
- Filing of 12/01/2026 (64/209,404), T/29.txt:2247-2249: Claim 2.
- Filing of 12/01/2026 (64/209,409), T/31.txt:1716-1777: Splitbay options as chain entries.
- Filing of 12/01/2026 (64/209,410), T/32.txt:1113-1124: Opening pattern chain entry.
- Filing of 12/21/2026 (64/225,569), T/51.txt:165-236: Corrective follow-on module.


## Missing or altered

- The assembly order, with arms installed in the sides and roof while the chassis, lift and drives are built and the floor as the lift itself, is not filed. The filed order is an optional design choice that puts the battery low in the body (T/21.txt:350-361), while the owner put the drive parts on the sides. Side placement is stated only in the placeholder section at T/29.txt:328-348.
- The ER trauma version with robots working through AI or remote doctors is not described. The care version has no robots (T/01.txt:218-234), and the split-body section names emergency care without describing it (T/21.txt:328).
- required the vehicle completely autonomous. The first filing limits the robot arm to supervised use and driverless travel to a separately approved future capability (T/01.txt:209-214, 254-255). The later split-body section calls the body self-driving and says repair is autonomous (T/21.txt:328-340).
- The split-body parts have no reference numerals or drawings of their own (T/21.txt:328-349).
- The independent drive shaft section is a placeholder with a cut-off quote (T/29.txt:328-348).
- The Splitbay chain entries quote an unrelated message (T/31.txt:1721-1722). The power-nose option (T/31.txt:1766-1767) conflicts with the later instruction to put drive parts on the sides.
- The corrective module uses a generic template and leaves out the split body and robots (T/51.txt:165-236). The follow-on for the build-detail filing describes only compute hardware (T/51.txt:798-813).
- Leftover draft labels remain in the build-detail filing (T/21.txt:8-10, 214-215), which the owner objected to.
- A 400 kWh pack is 260 kWh short of the worst-case need (03-unfiled/03-nonprovisionals/NP-1/check_numbers_2026-11-16.py:22). retained all battery sizes as options.
- The Splitbay app was public by Nov 7 and unpublished Nov 12.
- The sodium-ion cold-weather pack accepted for this vehicle is not filed for it. The chain ledger matched it to sodium-ion cells in the spider factory (T/26.txt:303).

## Assumed values (not measured)

- Given value: One or two humanoid robots; all four sides plus floor and roof open.
- Assumed value: 45 ft long, 102 in closed width and 224 in deployed width from the project-tooling model; 400 to 700 kWh battery; about 1.38 m of split stroke per side; lift of 2 to 5 t.

## Parts, assembly and drawings

Parts list in T/21.txt:210-314 and T/51.txt:195-221. Drawings.

## Scope note

Read all 390 rows tagged to this entry in the source map, searched all rows for Starhitch, Lifehaven, Splitbay, trailer and mobile ER, and checked ALL-tagged design changes. Quoted 50 design-relevant rows; the rest were scheduling, status, comparison, outreach or process chatter. Rows quoted from outside the entry's tags: (row 3165), (row 7994). Civilian service and care vehicles. The Splitbay detail also sits in the add-on catalog (143).

## Test inputs

- Intended purpose: Bring vehicle repair and emergency care to people in a self-driving vehicle.
- Metric that matters: Energy per shift, deployment time, repair throughput and interlock safety.
- Strongest real-world alternative: A self-propelled electric truck chassis such as the Tesla Semi and commercial mobile clinics.
- Versions to test separately: Single body with work bay; split body in each opening option; care version; combination body; towed body.
- Combinations from the full day-one set: accepted a sodium-ion cold-weather pack, reused the split tech in the spider factory and asked for all the methods and materials to improve existing things. Included for the full day-one set in every run, including the engine, battery, fuel and energy tech and the reuse and healing tech, and for sealed and unfiled items to be included. Syldrun is the control layer required in every test.
- Earlier models: 03-unfiled/03-nonprovisionals/NP-1/check_numbers_2026-11-16.py; 11-software/legal-src/starhitch.txt; 09-tests-and-sims/STEP4-SIM-LIBRARY/simlib.py; 09-tests-and-sims/fair-retest-2026-12-29/batch3-other/tests/68.py

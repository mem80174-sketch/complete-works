# CLAIM-OPEN PREP — three candidates for the paid professional search and the Dec 7 counsel intake 

**Date:** (America/Los_Angeles). **Mode:** 600. **All the** (source tags below). This is content only: **nothing filed, sent or paid.** It is a free screen, which is **not** a paid FTO or patentability opinion; a professional search is required. Syldrun is not named in any claim text. Sealed or nuclear items are named only.
**The words (verbatim):** "." (PICK-SC9 extended to all three.)

**Honest headline from tonight's deeper screen:** all three got **narrower**. New close art turned up for each one, listed below. Each still has a remaining wedge, but each wedge is narrow and carries real obviousness (§103) risk. That is exactly why counsel should search these first.

---
## 1. B1: steam-riser-preserving heat-pump retrofit (the: B1 filing pick, /; PICK-B1)

**Wedge (narrowed):** electrify an occupied multifamily building that has one-pipe steam while **keeping the existing steam risers and radiators as a vapor system**. The building is **not** converted to hydronic (which needs added return risers). The retrofit is done **riser by riser (B1b staged)**:
- each converted riser becomes its own sealed, sub-atmospheric vapor zone;
- a per-riser vapor generator supplies that zone and is driven by a heat-pump loop;
- leak-tolerant vacuum-boost control runs each zone;
- unconverted risers keep running on the legacy boiler steam in the same building;
- dispatch is E-auto (heat pump or gas, whichever is cheaper at the time).

**Distinguishing limitation to search:** all of the following together:
- (i) per-riser isolated vapor zones;
- (ii) a heat-pump-driven vapor source per zone;
- (iii) coexistence with legacy steam on the same main during staging;
- (iv) no added return risers or new radiators.

**Named prior art (closest first):**
- WO 2012/093310 A2 / US 2011/0198406 A1. Converts existing one-pipe steam to vapor/vacuum with natural vacuum. The vapor source may be a heat pump. **This is the closest reference.**
- "Vacuum boost" one-pipe retrofit study (HeatingHelp PDF, single 2-family house; vacuum pump on the vent openings).
- US 2020/0025394 A1 (subatmospheric heating; steam temperature set by vacuum depth).
- US 1,727,965 (Dunham-type vacuum steam, 1920s).
- Public forum disclosure (HeatingHelp, Feb 2022): a two-stage heat pump with water as the 2nd stage feeding existing steam radiators.
- Hydronic conversion guides (steambalancing.com; Burnham; IEA-DHC 1990) with "displacement" (heat pump plus the existing boiler).
- NRDC 2019 multifamily heat-pump retrofit report.
- Dispatch art: US 11,994,308 B2; US 4,971,136; US 2012/0248212 A1; US 2012/0029725 A1; US 11,193,691 B2.

**Honest numbers (sim b1_steam_hp_, worst / mid / best):**
- required supply 91.3 / 77.1 / 68.1 °C;
- E-auto saving vs gas 0 / 0 / 52%.

**Honest status:** heat-pump vacuum steam *as such* is public. Only the staged, per-riser, occupied-building combination is plausibly open. Obviousness risk: **high**. Worst: nothing patentable beyond the dispatch details. Mid: narrow method claims on the staged per-riser conversion. Best: the method plus the per-riser generator apparatus. No dollar figure is invented here.

**PPA-21 placement:** lead section of the **buildings / HVAC** group. The C2+C3 pick and the hypocaust (PICK-SC5) go in as dependents.

**Draft search queries for counsel:**
- CPC F24D 1/02, F24D 1/08, F24D 19/10, F24D 3/18, F24D 11/02, F24D 12/02, F25B 30/02
- ("one-pipe" OR "single pipe") AND steam AND (vacuum OR subatmospheric OR vapor) AND "heat pump" AND (riser OR zone)
- (convert OR retrofit) AND "steam heating" AND "heat pump" AND (staged OR "riser-by-riser" OR "partial") AND occupied
- "vapor generator" AND "per riser" OR "each riser" AND "heat pump" AND radiator
- the citations forward and backward of WO 2012/093310 and US 2011/0198406

**Draft claim scope (for counsel to test, not filed):**
- Method: converting a building having a plurality of steam risers. For a first riser: isolate it, evacuate it to a sub-atmospheric vapor zone, and supply vapor from a heat-pump-driven generator, while a second riser keeps operating on boiler steam. Repeat for further risers.
- Dependents:
  - vacuum-boost leak-tolerant cycling;
  - outdoor-reset vapor temperature;
  - cheaper-at-the-time dispatch;
  - radiator oversize survey sets the minimum zone temperature;
  - hypocaust / PCM wall loop as an added emitter.

---
## 2. Spin edge-reinforcement of thinned parts (the:  vortex seed; PICK-SC1)

**Wedge (narrowed):** during the liquid or precursor stage, spin a thinned part, die or wafer, or ultra-thin glass. A coat or underfill **carrying a dense or tough particulate or fibre filler** is spun on, and the centrifugal force **grades the filler to peak concentration at the outer rim**. The coat is then cured in that graded state, so the edge (where cracks start) is the strongest region. This is optionally preceded by the edge healing / bond-counter step and the software targeting .

**Distinguishing limitation to search:**
- a **centrifugally rim-graded filler concentration** in an edge-protective coat on a part **thinned to ≤ ~50 µm**;
- **plus** a pre-coat edge-healing step.

**Named prior art (closest first):**
- **US 7,579,044 / US 8,408,222** (Brewer Science). An annular baffle redirects the spin coat onto the wafer edge and back rim to protect thinned wafers. **New tonight; very close.**
- US 8,441,136 (edge protection layer on a thinned wafer, 5–50 µm, spin-on option).
- US 9,105,465 (edge conditioning / rounding for thinned wafers).
- US 2024/0087905 A1 (wafer edge protection film composition).
- Centrifugal graded casting: US 5,980,792 (denser material to the periphery), US 6,136,452, WO 97/40285.
- Vortex fluidic device: WO 2012/034164 / US 2013/0289282.
- EP 3,710,402 A1.
- US 6,844,378 (magnetic spin-coating).

**Honest numbers (sim vortex_edge_):**
- rim densify time 186.5 / 21 / 1.87 s (1k / 3k / 10k rpm);
- spin-thinned film 1.07 / 0.36 / 0.11 µm.
- Context: thinned-die floor 48 / 24 / 10.8 µm; thin-part safety factor 2.39 / 4.79 / 10.7.
- Atom/electron sorting at lab rpm does **not** work: the ratio is ~1, and the force on electrons is ~1e-11 of a 1 V/m field.

**Honest status:** both halves are public. Spin edge coats exist (Brewer), and centrifugal rim grading exists (US 5,980,792). So the combination faces a **high** §103 risk unless it gives a non-obvious result, such as a measured edge-strength gain over a uniform edge coat. Worst: obvious combination. Mid: narrow claims with the filler-gradient and thickness limits plus edge healing. Best: the same, backed by test data.

**Counsel question:** should this be filed or **kept as a trade secret** (a process that cannot be seen in the part)?

**PPA-21 placement:** **making-methods** section, as a dependent family under the thinning / edge-healing methods. It is not a standalone lead.

**Draft search queries:**
- CPC H01L 21/304, H01L 21/56, H01L 23/31, B05D 1/005, B22D 13/02, C03C 17/00, B28B 1/20
- (spin OR centrifugal) AND (filler OR particle) AND (gradient OR graded) AND (edge OR periphery OR rim) AND (thinned OR "ultra-thin") AND (wafer OR die OR glass)
- "edge protection" AND wafer AND spin AND (particle OR filler) AND concentration
- forward citations of US 7,579,044 and US 5,980,792

**Draft claim scope (for counsel to test):**
- Method: provide a part thinned to ≤ X µm; apply a curable coat containing a filler of density above the matrix; spin at ≥ N rpm for ≥ t s so that the filler fraction at the rim exceeds the centre by ≥ k×; cure.
- Dependents:
  - pre-coat edge healing;
  - software-targeted spin profile;
  - ultra-thin glass;
  - die underfill.

---
## 3. Leg-mounted contact-taste sorting (the: / tongue + spider family; PICK-SC3)

**Wedge:** a chemo-sensor array (cross-reactive e-tongue) on the **load-bearing feet, legs or suckers of a legged or creature-form mobile robot**. The robot tastes material **by stepping on or touching it while moving**, and the classification drives sort, pick or route decisions:
- garbage patches;
- mats;
- feedstock;
- seabed.

The learning passes improve the classifier. The "universal tongue" stays the umbrella (kept selectable).

**Distinguishing limitation to search:**
- the chemical contact sensor is **on a locomotion limb, not a gripper or fixed station**;
- sensing happens **during gait contact**;
- the result feeds a **sorting** action.

**Named prior art:**
- Robot fingertip taste sensors (Kim et al., *ACS Sensors* 2018, doi 10.1021/acssensors.8b00778): printed electrochemical taste on a robotic glove. **Closest; new tonight.**
- Waste-sorting robots with suction and pressure, vision, or NIR/X-ray sensing (US 11,660,762; EP 0706838 A1; US 2016/0228920 A1).
- US 10,682,774 B2 (sensorized gripper, non-contact).
- E-tongues: US 8,004,152 B2; US 2025/0314610 A1; Penn State graphene-ISFET + ML (*Nature* 2024).

No reference found tonight puts **chemical contact sensing on robot feet for sorting**.

**Honest numbers (sims):**
- learning accuracy after 12 passes 0.785 / 0.909 / 0.971 (tongue_learning_curve_);
- toy array classification 0.80 / 0.999 / 0.999 (tongue_all_species_; toy model only).

**Honest status:** **medium** §103 risk (fingertip taste + sorting robot + legged robot are each public). The strongest of the three on novelty. Worst: obvious. Mid: narrow apparatus + method claims. Best: those claims plus a foot-pad sensor design that survives load and abrasion.

**PPA-21 placement:** **spider / creature** section (carry forward from PPA-19 #305 family), as a lead apparatus claim.

**Draft search queries:**
- CPC B25J 13/08, B25J 19/02, B62D 57/032, B07C 5/34, G01N 27/416, G01N 33/00, B09B 3/00
- (legged OR walking OR hexapod OR quadruped OR "foot" OR "leg" OR sucker) AND robot AND (chemical OR electrochemical OR "electronic tongue" OR taste) AND sensor AND (sort OR classify OR waste OR debris)
- "foot pad" AND chemosensor AND robot
- forward citations of the ACS Sensors 2018 robotic taste paper

**Draft claim scope (for counsel to test):**
- Apparatus: a legged mobile robot having a plurality of locomotion limbs, at least one limb carrying a contact chemo-sensor array at a ground-contact surface, and a controller that classifies material contacted during gait and commands a sort / pick / route action.
- Dependents:
  - suction-cup (sucker) sensor;
  - replaceable sensor pad (quick-swap, the #305 plug-and-play);
  - learning passes;
  - underwater use.

---
**Counsel file:** these three are added at the top of `counsel/COUNSEL-DEC7-QUESTIONS.md` as **top search priorities** (verified by grep after the append).

# Hybrid rocket feed

the hybrid rocket feed pairs a stronger electric feed with another feed that is not connected to it, so either still works if the other fails. After unloading in space, arms deploy solar panels with diamond compound-eye lenses and diodes to recharge the battery.

## How it was tested
An orbital tug with 20 kN of thrust, 4 t of methalox, 1 t of cargo and a 30 bar chamber. The baseline is two gas-generator engines with engine-out capability, at 4700 m/s and 99.937 percent reliability. A twin expander-cycle pair reaches 4745 m/s and is the stronger but less common choice for methalox.

Validation: Rutherford pump power 82 kW against 74 published; RS-25 class Isp 441 s against 452; Stretched Lens Array 371 W/m2 against 375 at room temperature. A Merlin-class engine comes out at 339 kg against about 470, so large-engine masses run light. Differences under about 1 percent are called about even.

## Results by version

**Earlier coupled feed.** Loses on reliability. Coupling the electric and turbine drives on one shaft gives 4661 m/s and 99.60 percent reliability. Break-even: none.

**Tier C, electric pump with pressure-fed backup.** Loses. 3967 m/s at 30 bar, 4421 at 10 bar, against 4700. Reliability 99.74 percent. Break-even: No battery weight closes the gap.

**Tier M, electric pump with gas-generator backup.** Mixed. 4654 m/s against 4700, about even. Reliability 99.74 percent beats one engine at 99.40 but trails two at 99.94 because the chamber is shared. Break-even: Battery of 470 Wh/kg at 10C.

**Tier P, Tier M plus Hall thruster.** Mixed. 4514 m/s. The Hall thruster gives 0.30 N and 138 m/s over 40 days, raising the chance of keeping some thrust to 99.995 percent. Break-even: No battery weight closes the gap.

**Two separate drives, electric the stronger.** Mixed. 4679 m/s against 4700, about even. Reliability 99.985 percent against 99.937 if unlike drives share fewer common failures. Break-even: Battery of 376 Wh/kg at 10C; reliability ties if common cause is equal.

**Both feeds together into one chamber.** Mixed. 4680 m/s, about even. Reliability 99.74 percent, limited by the shared chamber. Break-even: Battery of 373 Wh/kg at 10C.

**Cluster of many engines.** About even. Six engines give 4658 m/s against 4648 for six gas-generator engines. Break-even: Battery of 723 Wh/kg against the twin baseline.

**Valve diagnostics.** Depends on an unmeasured property. Tier M reliability rises from 99.74 to 99.78 percent if 80 percent of valve faults are caught. Break-even: Catch rate needs a bench test.

**Diamond compound-eye lenses.** Mixed. Coated 2 mm diamond lenslets at 20x give 260 W/kg against 225 for a roll-out array and 236 for silicone. At 5 mm they give 215. Bare diamond gives 167. Break-even: Lenslets of roughly 3 mm or smaller.

**Diodes.** About even. Photodiode absorbers are the solar cells. Rejecting infrared adds about 3 W/kg. A passive one-way optic cannot raise brightness. Break-even: none.

**Solar arms.** Matches standard practice. Deployable arms give about twice the power of fixed body panels, as standard deployable arrays do. A 2.5 kW array recharges the two-drive battery in 6.2 h. Break-even: none.

**Combined latest design.** About even. Two drives with four burns, diagnostics and diamond lenslet arms give 4686 m/s against 4680, with 4.7 h of recharging. Break-even: Two or more burns; one burn gives 4653 m/s.

Electric propulsion beside a chemical engine, another reading, cuts the starting mass for a 4000 m/s trip from 4459 kg to 3599 kg when half the trip is electric, but takes 94 days.

Losing one of two engines adds about 13 m/s of finite-burn loss on a 1500 m/s orbit raise.

## What changed from the first pass

- The battery now uses a real power cell instead of an effective 125 Wh/kg, and the turbopump mass uses a published correlation.
- The electric drive carries the larger share, as project described.
- Unlike drives can share fewer common failures than twin identical engines.
- The Hall thruster is sized to the array and credited for slow recovery.
- Recharging between burns is modeled, and the solar arms are counted in the vehicle mass.
- The compound eye is modeled as many small lenslets instead of one thick lens.
- On the first pass's 100 kN, 60 bar stage the gap remains: Tier M 6156 and two drives 6287 against 6484 m/s, or 6427 with four burns.

## Combinations

- Hybrid battery and capacitor store: 4665 m/s, slightly behind a single power cell.
- Super-battery: 4623 m/s; its aluminum-sulfur cell would need 385 Wh/kg at 10C.
- Fuel mixes: hydrogen raises both sides; a fuel cell would need 1280 W/kg.
- Rocket nozzle: a larger expansion of 300 gives 4820 m/s; only the expansion ratio was modeled.
- Spacecraft pods dropping spent battery: +20 m/s.
- Drop pod landing burn: 3373 against 3332 m/s, though the turbopump correlation is weak at that small size.
- Waste hauling: 3427 against 3430 m/s.
- HelioMesh beamed power at 20 kW recharges in 0.5 h.
- HyperIDs and the crystal unit were treated as the flight and diagnostic computer; each kilogram costs 1.8 m/s. GEM as a battery carrier would need 376 Wh/kg.
- Syldrun watching the feed is modeled as the fault precheck.

**Best combination:** two separate drives with the electric one carrying 55 percent, three burns with recharging between them, valve diagnostics, diamond lenslet arms and the larger hull nozzle expansion. That gives 4837 m/s, against 4680 for the standard baseline and 4829 if the baseline also had that expansion. Most of that gain comes from the larger expansion.

48 combination pairings modeled and 113 owed. 382 messages and 28 earlier tests were used.

## Limits
Failure rates, common cause, pack overhead and arm mass are assumed. Restart, chill-down, battery cycling life and the cost of diamond lenslets are left out. Multi-burn recharging only works once in orbit. Sibling engine tests were retested only where they meet the feed.

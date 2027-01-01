# Hybrid rocket feed

## What was tested
An upper stage with 100 kN of thrust, 20 t of methalox and a 60 bar chamber. The electric pump needs 439 kW for 713 s, which is 87 kWh and a 696 kg battery. Baseline: two gas-generator engines with one-engine-out capability. The pump power model gives 82 kW for a Rutherford-class engine at 50 bar, against 74 kW published.

## Results by version
| Version | Propulsion mass | Isp | Delta-v | Reliability |
|---|---|---|---|---|
| Single gas generator | 81 kg | 356.5 s | 6507 m/s | 0.9940 |
| Twin gas generator (baseline) | 94 kg | 356.5 s | 6497 m/s | 0.9988 |
| Electric pump only | 789 kg | 363.7 s | 6118 m/s | 0.9940 |
| Tier C, electric with pressure-fed backup | 1294 kg | 363.7 s | 5802 m/s | 0.9975 |
| Tier M, electric with gas-generator backup | 845 kg | 363.7 s | 6080 m/s | 0.9975 |
| Tier P, Tier M plus Hall thruster | 1245 kg | 363.7 s | 5831 m/s | 0.9975 |
| Two separate drives | 442 kg | 360.1 s | 6296 m/s | 0.9988 |
| Electric carrying 30 percent beside a gas generator | 311 kg | 358.6 s | 6368 m/s | 0.9975 |

**Tier C.** Loses. The tanks must hold the backup pressure, and the backup gives only a quarter of the thrust.
**Tier M.** Loses on delta-v. Reliability beats a single engine but trails the twin baseline unless feed failures exceed about 1 percent. Break-even battery: about 940 Wh/kg.
**Tier P.** Loses on delta-v. A 5 kW Hall thruster gives 0.31 N. With 100 kg of xenon it adds 484 m/s over 66 days, so it is a slow orbital backup only.
**Two separate drives.** Mixed. Matches the baseline reliability and is the closest full-independence option, 200 m/s behind. Break-even battery: about 630 Wh/kg.
**Shared feed.** The lightest hybrid, 129 m/s behind. Break-even battery: about 760 Wh/kg.

At 20 bar the gap narrows to 62 m/s for Tier M and 24 m/s for two drives. On a Raptor-size booster engine the electric feed would weigh 36 t.

Valve diagnostics raise Tier M reliability from 0.9975 to 0.9979 if they catch 80 percent of valve faults.

## Solar recharge
A 50 m2 flat array recharges the 87 kWh battery in about 8 hours in low orbit.
- Bare diamond lens: loses. Reflection at both faces passes only 68 percent of the light, giving 70 W/kg against 182 W/kg for a roll-out array.
- Coated diamond lens 0.1 mm thick: 158 W/kg. It beats a rigid flat array (154 W/kg) and trails the roll-out.
- Break-even lens mass against the roll-out is 0.46 kg/m2, about 0.13 mm of diamond.

## Combinations
- Hybrid battery and capacitor store: 6134 m/s.
- Jettisoning half the battery midway, as with spacecraft pods: 6284 m/s.
- Aluminum-sulfur and aluminum-air stores are heavier here because their power per kilogram is low.
- A fuel cell at 2 kW/kg would weigh 268 kg against 696 kg of battery.
- Beamed power at 100 kW recharges in about an hour.
- Engine heat can warm the battery easily.

## Limits
Failure rates, turbopump mass and array structure are assumed. The battery is carried for the whole burn. Restart and chill-down are not modeled.

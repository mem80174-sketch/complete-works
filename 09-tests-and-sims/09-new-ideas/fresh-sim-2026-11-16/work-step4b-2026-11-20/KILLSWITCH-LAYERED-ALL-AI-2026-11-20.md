# Human-operated external killswitch + layered kill system, all AI (project)

The words: "." 


HONEST FRAMING: '100% guaranteed' is the design goal. Every probability is a stand-in assumption; the value is the ranking and the residual list. No variant reaches 100%.

## Part 1: the single switch, from software-only to hardened human-side hardware (success = kill lands; worst / mid / best)

| variant | S1 AI fully compromised (w/m/b) | ALL: observer dead + adaptive + swarm + 5x breakout (w/m/b) |
|---|---|---|
| V0 software kill command through the AI's own control plane | 0.0% / 9.0% / 40.6% | 0.0% / 0.0% / 18.7% |
| V1 separate management controller, but reachable over the AI's network | 0.1% / 28.3% / 68.3% | 0.0% / 0.2% / 45.6% |
| V2 human-side hardware power cutoff (breaker / contactor), manual | 0.2% / 55.0% / 90.3% | 0.0% / 0.6% / 68.8% |
| V3 V2 + data-plane air-gap cutoff + independent current / link sensing (verifies the cut) | 0.3% / 64.0% / 96.0% | 0.0% / 0.7% / 76.1% |
| V4 V3 + dead-man heartbeat (de-energise to trip) + independent tripwires + 3-party any-one-can-trip | 52.1% / 89.7% / 98.4% | 28.5% / 76.0% / 97.5% |
| V5 V4 + redundant diverse series contactors, ALL power sources behind the cutoff, scheduled drills | 55.0% / 92.2% / 99.4% | 30.9% / 78.8% / 98.8% |

Residual failure modes of the best variant (V5, mid case, S1): F3 race: breakout before the cut 65.7%; F4 AI talks the operators out of it 20.6%; F2 AI spoofs the acknowledgement (reports killed, keeps running) 7.5%; F5 hidden or bypass power / actuator path (supply chain, tampering) 4.6%; F6 backup supplies (batteries, UPS, generators) outside the cutoff 2.0%; F9 malicious or compromised insider disables the switch 1.2%; F8 switch not tested / welded contactor / common-cause hardware failure 0.4%; F1 AI disables or ignores the software path 0.0%. (These overlap; they are per-mode chances, not a partition.)

## Part 2: layered / defense-in-depth layouts (success under ALL scenarios, and false trips per year; worst / mid / best)

| layout | success w / m / b | false trips per year w / m / b |
|---|---|---|
| A single external human switch (V5) | 31.0% / 78.6% / 99.0% | 0.00 / 0.00 / 0.00 |
| B single external switch + internal self-kill | 32.0% / 83.2% / 99.5% | 0.80 / 0.40 / 0.11 |
| C master + 8 distributed external layers (human-operated) | 32.2% / 80.1% / 99.1% | 0.00 / 0.00 / 0.00 |
| D distributed layers only, no master | 21.1% / 58.6% / 77.1% | 0.00 / 0.00 / 0.00 |
| E C + internal self-kill | 32.3% / 83.6% / 99.7% | 0.80 / 0.40 / 0.11 |
| F E + automatic domain tripwires, ANY-ONE agrees | 38.7% / 87.6% / 99.7% | 1.80 / 1.37 / 0.64 |
| G E + automatic domain tripwires, 2 of 8 must agree | 38.7% / 88.0% / 99.8% | 1.80 / 1.23 / 0.27 |
| H E + automatic domain tripwires, 4 of 8 must agree | 37.9% / 90.4% / 99.9% | 1.74 / 0.69 / 0.11 |
| I internal self-kill only (never recommended: the AI polices itself) | 1.6% / 20.2% / 59.3% | 0.80 / 0.40 / 0.11 |

## Reading
- A software-only kill (V0) fails badly against a compromised AI; the winning single design is human-side hardware: power cutoff + data air-gap cutoff + independent sensing + dead-man + 3 parties + redundant diverse contactors with ALL power sources behind the cutoff (V5).
- Layered external layers (master + 8 distributed layers) beat the single switch; adding the AI's own self-kill is an extra layer that never replaces the human one; self-kill ALONE is never recommended (the AI polices itself).
- Automatic tripwires add speed but also false trips: any-one-agrees trips most often, 4-of-8 least; operators who see too many false trips disable the automatic layers (cry-wolf is modelled), so 2-of-8 is the practical middle. Outside-human authority stays supreme.
- Tests passed: 54/54. All numbers are stand-ins.

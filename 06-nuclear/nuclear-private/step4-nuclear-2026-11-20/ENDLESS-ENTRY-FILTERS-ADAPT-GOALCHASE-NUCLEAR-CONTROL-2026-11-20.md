CONFIDENTIAL - TRADE SECRET OF the project

# Endless: entry filters, adaptation, goal-chase on the PRIVATE nuclear control/AI layer (conceptual)

The words : ""
("" - so this is the existing design, now explicitly modeled and tested.)

Private. Applies to the nuclear control/AI layer inputs (commands, sensor feeds, operator requests) at a conceptual level. Same engine and stand-in numbers; government-flagged items flagged for lawyer, not modeled. In a control layer false alarms cost more, so choose the lower-false-alarm settings and keep the human killswitch supreme.

## Part 1: per-entry-point filter layers (catch at 1% false alarms; adaptive attacker, naive attacker in brackets)
| case | layers F | all static | mixed (half temp) | all temp (clouds/phantoms) | cost per item (static / all temp) |
|---|---|---|---|---|---|
| worst | 1 | 0.01 (naive atk 0.13) | 0.01 (naive atk 0.13) | 0.13 (naive atk 0.13) | 1.0 / 1.6 |
| worst | 4 | 0.01 (naive atk 0.20) | 0.07 (naive atk 0.20) | 0.20 (naive atk 0.20) | 4.0 / 6.4 |
| worst | 8 | 0.02 (naive atk 0.22) | 0.07 (naive atk 0.21) | 0.22 (naive atk 0.22) | 8.0 / 12.8 |
| worst | 16 | 0.01 (naive atk 0.22) | 0.07 (naive atk 0.23) | 0.22 (naive atk 0.22) | 16.0 / 25.6 |
| worst | 32 | 0.01 (naive atk 0.23) | 0.07 (naive atk 0.23) | 0.23 (naive atk 0.23) | 32.0 / 51.2 |
| mid | 1 | 0.05 (naive atk 0.27) | 0.05 (naive atk 0.27) | 0.27 (naive atk 0.27) | 1.0 / 1.6 |
| mid | 4 | 0.08 (naive atk 0.49) | 0.24 (naive atk 0.49) | 0.49 (naive atk 0.49) | 4.0 / 6.4 |
| mid | 8 | 0.09 (naive atk 0.56) | 0.27 (naive atk 0.55) | 0.56 (naive atk 0.56) | 8.0 / 12.8 |
| mid | 16 | 0.10 (naive atk 0.59) | 0.30 (naive atk 0.60) | 0.59 (naive atk 0.59) | 16.0 / 25.6 |
| mid | 32 | 0.10 (naive atk 0.61) | 0.31 (naive atk 0.61) | 0.61 (naive atk 0.61) | 32.0 / 51.2 |
| best | 1 | 0.20 (naive atk 0.49) | 0.20 (naive atk 0.49) | 0.49 (naive atk 0.49) | 1.0 / 1.6 |
| best | 4 | 0.47 (naive atk 0.87) | 0.71 (naive atk 0.88) | 0.87 (naive atk 0.87) | 4.0 / 6.4 |
| best | 8 | 0.59 (naive atk 0.95) | 0.82 (naive atk 0.94) | 0.95 (naive atk 0.95) | 8.0 / 12.8 |
| best | 16 | 0.66 (naive atk 0.97) | 0.88 (naive atk 0.97) | 0.97 (naive atk 0.97) | 16.0 / 25.6 |
| best | 32 | 0.70 (naive atk 0.98) | 0.90 (naive atk 0.98) | 0.98 (naive atk 0.98) | 32.0 / 51.2 |

## Part 2: on-the-fly adaptation (where counters get updated)
| case | scope | catch (guarded) | catch (no guard) | false alarm (guarded) | update cost |
|---|---|---|---|---|---|
| worst | central only (slow) | 0.31 | 0.28 | 0.159 | 0.08 |
| worst | per entry point | 0.56 | 0.48 | 0.159 | 0.38 |
| worst | per item locally (instant) | 0.66 | 0.35 | 0.159 | 3.00 |
| mid | central only (slow) | 0.54 | 0.51 | 0.159 | 0.08 |
| mid | per entry point | 0.67 | 0.62 | 0.159 | 0.38 |
| mid | per item locally (instant) | 0.69 | 0.51 | 0.159 | 3.00 |
| best | central only (slow) | 0.68 | 0.67 | 0.159 | 0.08 |
| best | per entry point | 0.71 | 0.68 | 0.159 | 0.38 |
| best | per item locally (instant) | 0.71 | 0.62 | 0.159 | 3.00 |

Catch vs how fast the attacker changes tactic (guarded), per-step change chance .002 / .01 / .05 / .2:

| case | scope | .002 | .01 | .05 | .2 |
|---|---|---|---|---|---|
| worst | central only (slow) | 0.71 | 0.61 | 0.31 | 0.07 |
| worst | per entry point | 0.71 | 0.69 | 0.56 | 0.27 |
| worst | per item locally (instant) | 0.68 | 0.67 | 0.66 | 0.62 |
| mid | central only (slow) | 0.71 | 0.63 | 0.34 | 0.09 |
| mid | per entry point | 0.71 | 0.70 | 0.59 | 0.31 |
| mid | per item locally (instant) | 0.70 | 0.70 | 0.69 | 0.65 |
| best | central only (slow) | 0.72 | 0.66 | 0.39 | 0.12 |
| best | per entry point | 0.72 | 0.71 | 0.62 | 0.37 |
| best | per item locally (instant) | 0.71 | 0.71 | 0.70 | 0.68 |

## Part 3: goal-chase decoy

**worst**, mean steps the attacker stays busy (x vs plain trap D0)

| decoy | scripted bot (cheap) | persistent human | adaptive AI agent | patient well-funded attacker | swarm of cheap bots (per bot) | cost |
|---|---|---|---|---|---|---|
| D0 plain trap (no goal) | 109 (1.0x) | 33 (1.0x) | 15 (1.0x) | 14 (1.0x) | 103 (1.0x) | 1.0 |
| D1 generic unreachable goal | 190 (1.7x) | 53 (1.6x) | 22 (1.5x) | 18 (1.3x) | 200 (1.9x) | 1.0 |
| D2 receding goal tailored to what it wants | 213 (2.0x) | 58 (1.8x) | 24 (1.6x) | 18 (1.3x) | 231 (2.2x) | 1.5 |
| D3 + partial rewards (variable-ratio gold flakes) | 246 (2.3x) | 65 (2.0x) | 27 (1.8x) | 19 (1.4x) | 280 (2.7x) | 1.8 |
| D4 + consistent parallel worlds / mirrors | 545 (5.0x) | 152 (4.6x) | 66 (4.4x) | 53 (3.8x) | 562 (5.5x) | 2.4 |
| D5 + adapts to its reality checks (full) | 659 (6.0x) | 189 (5.7x) | 83 (5.5x) | 70 (5.0x) | 656 (6.4x) | 2.8 |

**mid**, mean steps the attacker stays busy (x vs plain trap D0)

| decoy | scripted bot (cheap) | persistent human | adaptive AI agent | patient well-funded attacker | swarm of cheap bots (per bot) | cost |
|---|---|---|---|---|---|---|
| D0 plain trap (no goal) | 126 (1.0x) | 39 (1.0x) | 18 (1.0x) | 19 (1.0x) | 115 (1.0x) | 1.0 |
| D1 generic unreachable goal | 296 (2.3x) | 82 (2.1x) | 35 (1.9x) | 28 (1.5x) | 310 (2.7x) | 1.0 |
| D2 receding goal tailored to what it wants | 333 (2.6x) | 91 (2.3x) | 38 (2.1x) | 29 (1.5x) | 360 (3.1x) | 1.5 |
| D3 + partial rewards (variable-ratio gold flakes) | 388 (3.1x) | 102 (2.6x) | 42 (2.3x) | 31 (1.6x) | 441 (3.8x) | 1.8 |
| D4 + consistent parallel worlds / mirrors | 848 (6.7x) | 238 (6.1x) | 103 (5.7x) | 84 (4.4x) | 869 (7.6x) | 2.4 |
| D5 + adapts to its reality checks (full) | 1020 (8.1x) | 294 (7.5x) | 129 (7.2x) | 111 (5.8x) | 1008 (8.8x) | 2.8 |

**best**, mean steps the attacker stays busy (x vs plain trap D0)

| decoy | scripted bot (cheap) | persistent human | adaptive AI agent | patient well-funded attacker | swarm of cheap bots (per bot) | cost |
|---|---|---|---|---|---|---|
| D0 plain trap (no goal) | 141 (1.0x) | 44 (1.0x) | 21 (1.0x) | 24 (1.0x) | 124 (1.0x) | 1.0 |
| D1 generic unreachable goal | 494 (3.5x) | 137 (3.1x) | 59 (2.8x) | 46 (1.9x) | 517 (4.2x) | 1.0 |
| D2 receding goal tailored to what it wants | 556 (3.9x) | 151 (3.4x) | 64 (3.0x) | 48 (2.0x) | 600 (4.8x) | 1.5 |
| D3 + partial rewards (variable-ratio gold flakes) | 647 (4.6x) | 170 (3.9x) | 70 (3.3x) | 51 (2.1x) | 735 (5.9x) | 1.8 |
| D4 + consistent parallel worlds / mirrors | 1413 (10.0x) | 397 (9.0x) | 172 (8.2x) | 139 (5.8x) | 1449 (11.7x) | 2.4 |
| D5 + adapts to its reality checks (full) | 1699 (12.0x) | 489 (11.1x) | 216 (10.3x) | 185 (7.7x) | 1680 (13.5x) | 2.8 |

## Reading
- (1) Many weak filter layers per entry point add up, but layers that share blind spots add less than their count: at a fixed 1% false-alarm rate the catch rises steadily from 1 to 32 layers, with diminishing returns. Against an ADAPTIVE attacker, static layers are learned and fall (worst case all-static F=8 catch is only 0.02), while temp/ephemeral layers (clouds, phantoms) keep working (0.22 worst, 0.56 mid, 0.95 best). So the '' is right: mixed is a good compromise, all-temp is best against adaptation at about 1.6x cost per layer.
- (2) On-the-fly adaptation: updating counters locally / per entry point beats central-only updates when the attacker changes tactics often. Updating faster also makes the counters easier to poison with attacker-fed decoy feedback: without a bound/guard the per-item scope loses a lot (worst 0.35 vs 0.66 guarded). Best in this model: local or per-entry-point updates WITH bounded, guarded updates. Fast updating without guards is worse than slow updating.
- (3) Goal-chase decoy: a plain trap is seen through in about 15-21 steps by an adaptive AI. A tailored receding goal (the rainbow to gold) adds a little alone (x1.6-3x), partial rewards add a bit more, and the big gain comes from making the world consistent (parallel worlds / mirrors that agree under reality checks) plus adapting to the attacker's checks: x5.5 worst, x7 mid, x10 best versus the plain trap. Cheap scripted bots and swarm bots stay busy longest relative to cost; patient well-funded attackers with strong reality checks leave first. Cost rises about 2.8x for the full version.
- Honest limits: all separations, hazards and costs are stand-ins; a real attacker that can verify the goal in the outside world (real on-chain check, say) defeats the rainbow, which is why the worlds/mirrors must stay consistent and sealed from the outside.

Tests passed: 21/21.

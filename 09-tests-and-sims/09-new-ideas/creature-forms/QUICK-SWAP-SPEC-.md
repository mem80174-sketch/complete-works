# QUICK-SWAP-SPEC- — plug-and-play swaps on every piece, unit and combined 

Builds on the: coupler 180 + tool-changer 182 (PPA-19 §4); terrain kits 1001–1009 swapped at coupler 180 (PPA-19 v4 §17); dock 754 with latch, charge contacts and pack exchanger (PPA-19 §16, pick #192); SPLITBAY drive sections and split body (#1,); split into worker sections and rejoin (#148); detachable arms/hands ; swap only after park + level + stabilise (SP6/HX5); independent mechanical stop (PPA-19 §9); ask-first undoable observer (#302); Syldrun control layer (HSYLCTL1).

## Interface (one family, scaled by class)
| Layer | What it is | Notes |
|---|---|---|
| Mechanical | Tapered guide cone + 3 kinematic pins for alignment; dual lock (primary wedge/hook + secondary pin) | lock state sensed on both locks; pull test before use |
| Power | Blind-mate DC contacts, sized by class; de-energised before break | battery/fuel pods use the same frame  |
| Data | Contact or short-range optical/RF link; tag ID on every part (what it is, hours, last service) | Syldrun reads the tag, checks fit and limits |
| Fluid (optional) | Dry-break hydraulic/coolant couplers | leak check after connect |
| Alignment aids | Vision fiducials on each part + coupler, compliance in the wrist | lets the unit swap itself |
| Safety | Park/level/stabilise interlock; independent mechanical stop; ask-first release; undo (re-fit old part) | worst-case sim shows lock detection must be ≥99.9% |

## Self-swap sequence (each unit with its own arms)
1. park, level, stabilise (interlock)
2. undock lock (verify unlocked)
3. power/data/fluid couplers de-energise + disconnect
4. set old part in caddy slot
5. pick new part (vision ID + tag check)
6. align (cone + kinematic pins)
7. mechanical lock (dual lock)
8. couplers connect + leak/continuity check
9. function test + Syldrun ask-first release

The old part goes into a caddy slot on the unit, the hive (178), the carrier (#324) or a mobile kit  — "stock the old and swap new". Worn parts are serviced in batches off the job.

## Two levels 
- **Independent unit:** swaps its own tools, terrain kits, battery/fuel pods, resource bins and maintenance modules.
- **Combined full unit:** the joined sections swap the same way, and any section can pop off  to be swapped or to work alone while the rest keep going.
- **What is swappable ("any piece that makes sense"):** tools/heads, hands, claws, tail tools, shell/plate modules, legs/feet and terrain kits, sensor pods, battery/fuel pods, resource bins/hoppers, maintenance modules (pumps, motors, controllers), whole sections.

## Swap times and reliability (sims)
| Class | Self-swap min (worst / **mid** / best) |
|---|---|
| micro | 0.95 / **0.46** / 0.23 |
| mini | 1.58 / **0.77** / 0.45 |
| standard | 3.95 / **2.3** / 1.21 |
| large | 7.11 / **3.83** / 2.26 |
| mega | 14.21 / **7.65** / 4.52 |

Coupler life 4.6 / **17.1** / 68.5 years; undetected bad locks per unit over 10 years 0.438 / **0.00876** / 0.00015. Manual crew swap for comparison: 30 / **20** / 15 min.

PUBLIC prior art to design around/with: fully hydraulic quick couplers (OilQuick, Steelwrist SQ), robot tool changers (ATI, Stäubli), battery-swap stations (e.g. NIO), ISO 13031 quick-coupler safety.

# Standalone Build Guide: Graphite-Electrode-Free Tiered Steel Scrap Furnace

## 1. What It Is

This steel-recycling furnace eliminates consumable graphite arc electrodes and grid-flickering arc bore-in by vertically stacking controlled-temperature liquation tiers above an induction-heated steel hearth. Mixed scrap first sheds aluminum (~660 C) and copper/tin (~1,085 C) into separate recovery taps before the stripped steel melts smoothly by medium-frequency induction, while a non-graphite top heat source keeps the lighter floating slag (~3.0 g/cm3 over ~7.0 g/cm3 steel) fluid.

## 2. Materials

| Subsystem | Commercial / Pilot Tier | Middle / Industrial Mill Tier | Best / High-Purity Closed-Loop Tier |
| --- | --- | --- | --- |
| Refractory tiers | High-alumina castable refractory (upper Al/Cu tiers); magnesia-spinel brick (steel hearth) | Zoned SiC-bonded alumina (liquation decks) + magnesia-chrome/alumina-magnesia-carbon hearth | Vacuum-compatible high-purity magnesia-alumina refractory with embedded wear thermocouples |
| Induction & top slag heater | Water-cooled hollow C11000 copper coil; oxy-fuel non-graphite top burner | Medium-frequency IGBT induction inverter + water-cooled copper coil + non-graphite plasma or oxy-fuel top heater | Multi-zone independently controlled induction coils + closed inert-atmosphere plasma top heater |
| Structural & off-gas | ASTM A36 structural steel shell; carbon-steel baghouse ducting | Water-cooled steel shell jacket + ceramic-fiber filter baghouse + waste-heat boiler | Full closed-loop dust zinc/iron recovery + heat-recuperated scrap preheater |

## 3. Parts List (BOM)

| Subsystem (Spec 54) | Key Parts |
| --- | --- |
| Scrap Prep & Charge Lock | Shredded-scrap dryer/preheater, sealed top charge hopper, inert/exhaust gas lock |
| Tiered Liquation Shaft | Upper aluminum-liquation deck (~660 C) with sloped hearth and Al tap spout; middle copper/tin-liquation deck (~1,085 C) with Cu tap spout; refractory drop-gates |
| Induction Steel Hearth | Bottom crucible (>1,550 C), water-cooled hollow copper induction coil, laminated silicon-steel magnetic yokes, medium-frequency IGBT power supply & capacitor bank |
| Non-Graphite Slag Heater & Taps | Overhead plasma torch or oxy-fuel burner aimed at slag layer, insulated slag-skimming notch, bottom/tilting steel tap spout |
| Off-Gas & Cooling | Closed-loop deionized coil-cooling water skid with redundant pumps and flow switches, fume hood, spark arrestor, baghouse dust collector |

## 4. How Each Part Is Made

- **Refractory shaft & crucible:** Form and ram or brick-line the three temperature-stepped decks inside a bolted/welded steel containment shell; cure refractory slowly on a controlled dry-out ramp to avoid steam spalling.
- **Induction coil:** Bend heavy-wall rectangular hollow C11000 copper tubing into precision turns, braze water/power manifolds, insulate turns with high-temp fiberglass/mica tape and castable coil grout, and clamp magnetic flux-shunt yokes around the outside.
- **Tap spouts & top heater:** Cast SiC/alumina launder spouts at the 660 C, 1,085 C, and >1,550 C levels; mount retractable non-graphite plasma or oxy-fuel burner in the water-cooled roof port.

## 5. Step-by-Step Assembly

1. **Foundation & shell:** Pour refractory-protected concrete pit (dry, zero standing water); erect steel furnace frame and lower crucible shell.
2. **Coil & refractory install:** Mount water-cooled copper induction coil and magnetic yokes; install crucible lining and upper Al/Cu liquation decks; run slow dry-out schedule.
3. **Power & cooling hookup:** Connect IGBT inverter, capacitor bank, and closed-loop coil-cooling skid; test redundant flow/temperature trip interlocks.
4. **Top heater & off-gas:** Install roof ring, non-graphite slag burner/plasma torch, fume hood, and baghouse; verify negative draft before first charge.

## 6. How to Test It and What "Working" Looks Like

- **Dry-run & electrical check:** Energize induction coil at low power with test steel billet; verify smooth grid power factor and zero harmonic flicker compared to electric-arc bore-in.
- **Mixed-scrap melt trial:** Charge dried shredded auto/appliance scrap; working means aluminum drains cleanly at ~660 C, copper drains at ~1,085 C (reducing residual Cu in finished steel; exact ppm target: to be set by testing), floating slag (~3.0 g/cm3) stays fluid under the top heater without crusting, and molten steel (~7.0 g/cm3) taps cleanly at target chemistry.

## 7. Options, Choices, and Tiers

- **Tier 1 (Commercial / Mini-Mill Pilot):** Batch tiered liquation + induction crucible with oxy-fuel top slag heater (1 to 10 t/heat).
- **Tier 2 (Middle / Continuous Industrial Mill):** Continuous-feed tiered shaft + IGBT induction hearth + plasma top heater + Al/Cu/dust recovery.
- **Tier 3 (Best / Clean-Steel & Low-Carbon):** Renewable-powered induction + inert-gas plasma slag heater + waste-heat ORC power recovery.

## 8. Safety Notes

- **Steam-explosion prevention (CRITICAL):** Never charge wet, snow-covered, or sealed-hollow scrap into molten metal; pre-dry all scrap above 150 C and keep the furnace pit 100% dry.
- **Coil-leak & molten-metal protection:** Install ground-leak detector inside the crucible lining to trip induction power immediately if metal penetrates refractory; require full aluminized foundry PPE and NFPA 86 / OSHA 1910 compliance.

## 9. Source Files in This Repo

- `02-filed/54-steel-scrap-furnace-without-graphite-electrodes-that-first-melts/spec-54.txt`
- `03-unfiled/improved-designs/04-energy-factories-and-materials/IMPROVED-DESIGN.md`
- `10-step4/step4-dayone-2026-12-31/TESTED.csv`

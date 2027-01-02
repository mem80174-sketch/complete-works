# Heat-activated split cells (#379)

Uses waste heat from surrounding equipment to keep an energy storage cell active for charging and discharging.

[All inventions](../../README.md) | [Build guide](../02-devices-and-computing-BUILD-GUIDE.md) | [Specification](../../02-filed/50-heliomesh-space-based-power-network-generic-civil-power-and-logi/spec-50.txt) | [Full dossier](../../02-filed/_dossiers/021-heat-activated-split-cells-379.md)

## How it works

Purpose: use waste heat that a host already throws off to keep a storage cell active, so the cell can release energy and be recharged in reverse.

Core design (full draft [PN-9C-spec-v5-dec11.md](../../09-tests-and-sims/09-new-ideas/packet-JX-PPA-039-PN-9C/src/PN-9C-spec-v5-dec11.md)):
- An insulated jacket on the host's exhaust or hot path, with a damper.
- Graded zones down the exhaust. Hotter oxide-ion cells sit upstream and proton-conducting cells sit downstream, with a sensor at each boundary.
- Each split cell has an ion-conducting layer, two electrodes, two sealed chambers, an interconnect and a seal. Variants hold both reactants, one on each side, several sections, or an open side where air is part of the item.
- In normal running the host's heat keeps the layer conducting. Forward, the held reactants release energy. In reverse, an electric input restores them while the host runs.
- A heat store charged by the same exhaust keeps the cells hot for a while after the host stops.
- A fast buffer carries peaks so the cells are sized to the average load.
- A warm-side loop can regenerate a salt-liquid desiccant for cooling.
- A control layer routes heat and energy and assigns each host by its measured exhaust temperature.

Hosts: everyday engines, generators, furnaces and plants, the filed heat-making systems, and the spider units, work units, hives and air crane. Space hosts were held for a lawyer on Dec 10; sealed and unfiled items were to be prepared.

Later additions: alternating-turn and tree-vein channels in the warm-side loop and jacket, vortex cooling and a static bleed rod.

Filed version: an exhaust intake, two graded thermal zones, sealed heat-storage cells in each zone and a downstream condenser for water. Mode C passive buffering, Mode M thermoelectric extraction, Mode P combined heat, power and water.

Tiers: in the full draft C is a thermoelectric skin, M a warm-side cascade and P the split cell lane.

Works with: Control layer, Self-refilling lanes, Chaos cooling paths, Crystal unit, the battery and capacitor hybrid store, the salt-liquid dryer, and the battery and energy engine inventions.

## Parts, materials and assembly

Filed parts and assembly: [Spec 50, lines 1772-1793](../../02-filed/50-heliomesh-space-based-power-network-generic-civil-power-and-logi/spec-50.txt#L1772-L1793) and [Spec 36, lines 304-332](../../02-filed/36-common-control-firmware-and-safety-module-plus-parts-lists-and-a/spec-36.txt#L304-L332). Full draft drawings:.

## Versions, options and tiers

- Dec 1: heat-activated split cells that hold both reactants, one and one, or combinations, and can run in reverse.
- Dec 1: extensions that steer ions with ion-trapping principles or the new magnetism.
- Dec 10 to 11: the full draft of graded sealed split cells on a host's exhaust.
- Dec 11 to 20: the filed exhaust-heat zones with sealed heat-storage cells and a water condenser.

## Specification details

- [Spec 50, lines 1760-1799](../../02-filed/50-heliomesh-space-based-power-network-generic-civil-power-and-logi/spec-50.txt#L1760-L1799): PART 1: EXHAUST-HEAT GRADED THERMAL ZONES WITH HOST-HEATED SEALED STORAGE CELLS (FIG. 1)
- [Spec 50, lines 2031-2095](../../02-filed/50-heliomesh-space-based-power-network-generic-civil-power-and-logi/spec-50.txt#L2031-L2095): SELECTABLE TIERS AND OPTIONS FOR EACH PART
- [Spec 35, lines 251-284](../../02-filed/35-six-improvements-one-way-optical-gate-cargo-hull-staged-ballast/spec-35.txt#L251-L284)
- [Spec 36, lines 304-341](../../02-filed/36-common-control-firmware-and-safety-module-plus-parts-lists-and-a/spec-36.txt#L304-L341)
- [Spec 44, lines 1044-1050](../../02-filed/44-six-part-infrastructure-bundle-buried-data-center-desiccant-cool/spec-44.txt#L1044-L1050)
- [Spec 44, lines 1080-1085](../../02-filed/44-six-part-infrastructure-bundle-buried-data-center-desiccant-cool/spec-44.txt#L1080-L1085)
- [Spec 44, lines 1360-1363](../../02-filed/44-six-part-infrastructure-bundle-buried-data-center-desiccant-cool/spec-44.txt#L1360-L1363)
- [Spec 43, lines 1639-1647](../../02-filed/43-six-part-computing-bundle-gel-held-light-powered-modules-unit-ar/spec-43.txt#L1639-L1647)

## Test data

[Test data for this invention](test-data/021-heat-activated-split-cells-379.csv) | [Full combined test data](../../10-step4/step4-dayone-2026-12-31/TESTED.csv)

---

[Previous: Chaos cooling paths (#410 to #437, 28 placements)](020-chaos-cooling-paths-410-to-437-28-placements.md) | [Invention pages](README.md) | [Next: Self-refilling lanes (#386)](022-self-refilling-lanes-386.md)

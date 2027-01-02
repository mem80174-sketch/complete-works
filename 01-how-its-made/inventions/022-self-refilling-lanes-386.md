# Self-refilling lanes (#386)

Refills material, coolant and signal paths and switches between wide and narrow passages using a fixed part.

[All inventions](../../README.md) | [Build guide](../02-devices-and-computing-BUILD-GUIDE.md) | [Specification](../../02-filed/50-heliomesh-space-based-power-network-generic-civil-power-and-logi/spec-50.txt) | [Full dossier](../../02-filed/_dossiers/022-self-refilling-lanes-386.md)

## How it works

Purpose: lanes that refill themselves and can be switched between wide and thin by one fixed part, for material, coolant and signal paths.

Core design (full draft [PPA-386-spec-v8-dec11.md](../../09-tests-and-sims/09-new-ideas/ppa-386-lanes-draft/src/PPA-386-spec-v8-dec11.md)):
- A lane bed, such as a tray, drum, belt, plate or stream, moves past a fixed shaper.
- The shaper has a smooth zone that turns lanes thin and a notched zone that cuts them wide.
- Wide lanes draw loose carrier in from their sides and fill ahead of the shaper. Thin lanes change only at the shaper.
- A controller senses demand and picks which lanes meet which zone by shifting the bed sideways or lifting a zone.
- The medium can be liquid, gas, gel, powder, a magnetic or charged medium, light or waves. Sand is only an optional test medium.

Modes: material mode re-forms grooves in a surface; coolant mode switches channels between more flow and more heat contact; path mode switches data, light or charge lanes between surge capacity and precision.

Options added: more shapers in a plus, cross or more arms; half-length arms; uneven spacing; adjustable comb pins; folding segments to change angles; tilts; zigzag or wavy segments; lanes formed by ions, polarity or magnets with no moving parts; diodes and dimples along the shapers; an all-light version where lane width sets where bounces land; one to four or more prisms, normal or reverse as best for each unit.

Run-found additions accepted: eight bars, 16-level comb pins, photodiodes, ferrite magnets, a yield-stress gel, a six-arm shaper, and steel and UHMW-PE hybrid shapers.

Tiers: A request covered for C, M and P plus the cheaper, faster and supply-based tiers.

Works with: Multi-lane signal paths inside a computing package, Color-coded optical processor core, Super cable and Superunit, Heat-activated split cells, Chaos cooling paths, Gel computing, Control layer, and the salt-liquid dryer and hybrid store.

## Parts, materials and assembly

Filed parts and assembly: [Spec 50, lines 1811-1825](../../02-filed/50-heliomesh-space-based-power-network-generic-civil-power-and-logi/spec-50.txt#L1811-L1825) and [Spec 36, lines 348-370](../../02-filed/36-common-control-firmware-and-safety-module-plus-parts-lists-and-a/spec-36.txt#L348-L370). Full draft drawings:.

## Versions, options and tiers

- Dec 2: self-refilling wide and thin lanes with a fixed shaper.
- Dec 2: extra shapers, field-formed lanes, diodes, prisms and dimples.
- Dec 10 to 11: the full draft with the eight-bar setup, gel lanes, six-arm shaper and hybrid materials.
- Dec 11: a multi-lane flow network with riblet lanes and hydraulic ram lanes.
- Dec 20: the filed two-zone lane shaper in a cooling channel.

## Specification details

- [Spec 50, lines 1801-1836](../../02-filed/50-heliomesh-space-based-power-network-generic-civil-power-and-logi/spec-50.txt#L1801-L1836): PART 2: SELF-RESHAPING AND TWO-ZONE FIXED WIDE-AND-THIN FLUID AND THERMAL LANE SHAPER FAMILY (FIG. 2)
- [Spec 50, lines 2031-2041](../../02-filed/50-heliomesh-space-based-power-network-generic-civil-power-and-logi/spec-50.txt#L2031-L2041): SELECTABLE TIERS AND OPTIONS FOR EACH PART
- [Spec 35, lines 286-318](../../02-filed/35-six-improvements-one-way-optical-gate-cargo-hull-staged-ballast/spec-35.txt#L286-L318)
- [Spec 36, lines 348-378](../../02-filed/36-common-control-firmware-and-safety-module-plus-parts-lists-and-a/spec-36.txt#L348-L378)
- [Spec 44, lines 810-816](../../02-filed/44-six-part-infrastructure-bundle-buried-data-center-desiccant-cool/spec-44.txt#L810-L816)
- [Spec 44, lines 1098-1102](../../02-filed/44-six-part-infrastructure-bundle-buried-data-center-desiccant-cool/spec-44.txt#L1098-L1102)
- [Spec 43, lines 1660-1674](../../02-filed/43-six-part-computing-bundle-gel-held-light-powered-modules-unit-ar/spec-43.txt#L1660-L1674)
- [Spec 45, lines 1415-1424](../../02-filed/45-five-part-bundle-stabilized-vessels-mobile-underwater-tunnels-in/spec-45.txt#L1415-L1424)

## Test data

[Test data for this invention](test-data/022-self-refilling-lanes-386.csv) | [Full combined test data](../../10-step4/step4-dayone-2026-12-31/TESTED.csv)

---

[Previous: Heat-activated split cells (#379)](021-heat-activated-split-cells-379.md) | [Invention pages](README.md) | [Next: Tiny BA seed (#49)](023-tiny-ba-seed-49.md)

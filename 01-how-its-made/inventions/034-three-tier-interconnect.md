# Three-tier interconnect

Reduces the energy used to move data by selecting a suitable link for each distance.

[All inventions](../../README.md) | [Build guide](../02-devices-and-computing-BUILD-GUIDE.md) | [Specification](../../02-filed/60-compute-engines-with-residual-carry-arithmetic-3d-interconnects/spec-60.txt) | [Full dossier](../../02-filed/_dossiers/034-three-tier-interconnect.md)

## How it works

Purpose: cut the energy spent moving data by choosing the right link for each distance.

The design: the laser, prism and crystal tech replaces wires. Where wires are still needed, the new materials, with or without GEM or as hybrids, are combined with a little copper. Waves, which can hop past things, are used where they are fast enough at that distance. required this in the new CUDA code and the Syldrun security CUDA.

Filed form: three tiers chosen per hop. Short hops use copper with hybrid cladding. Hops beyond a crossover distance use laser-prism-crystal waveguides, optionally with several wavelengths, carrying compact negative-exponent values to exit Flashpoints. Wireless EM, mmWave or THz links are used selectively for broadcast, sync and bypass. Acoustic waves serve local thermal and tamper sensing. The Syldrun control layer schedules traffic and isolates each channel domain.

Tiers: Tier C, M and P each have three options on each side ([Spec 60, lines 1307-1322](../../02-filed/60-compute-engines-with-residual-carry-arithmetic-3d-interconnects/spec-60.txt#L1307-L1322)).

Works with: the Crystal unit, GEM, the new materials, the Roots, veins and Flashpoints, the Tiny negative-exponent scaling, the security hooks and the Super cable.

## Parts, materials and assembly

No dedicated parts list or assembly. The Part VI materials list mentions copper local hops and laser-prism-crystal waveguides ([Spec 60, lines 2525-2526](../../02-filed/60-compute-engines-with-residual-carry-arithmetic-3d-interconnects/spec-60.txt#L2525-L2526)).

## Versions, options and tiers

- Nov 21: solid paths for short distances and beamed light, laser or radio for long ones.
- Nov 22: clear or hollow pipes for short paths, new fiber media and no-cable links.
- Dec 27: laser, prism and crystal paths replacing wires, wires made with the new materials and GEM, and waves that hop past obstacles.
- Dec 27: the same lasers and waves carrying b^k scale tiers.

## Specification details

- [Spec 60, lines 1236-1322](../../02-filed/60-compute-engines-with-residual-carry-arithmetic-3d-interconnects/spec-60.txt#L1236-L1322)
- [Spec 60, lines 1793-1804](../../02-filed/60-compute-engines-with-residual-carry-arithmetic-3d-interconnects/spec-60.txt#L1793-L1804)
- [Spec 60, lines 3236-3261](../../02-filed/60-compute-engines-with-residual-carry-arithmetic-3d-interconnects/spec-60.txt#L3236-L3261): Claim: A three-tier hybrid interconnect for a compute system
- [Spec 09, lines 224-251](../../02-filed/09-multi-lane-signal-paths-and-branching-inside-a-computing-package/spec-09.txt#L224-L251)
- [Spec 08, lines 16-17](../../02-filed/08-cone-intake-and-indexing-release-for-a-computing-package/spec-08.txt#L16-L17)
- [Spec 16, lines 325-326](../../02-filed/16-multi-chamber-power-and-signal-cable-with-boards-wrapped-around/spec-16.txt#L325-L326)
- [Spec 42, lines 317-360](../../02-filed/42-eleven-invention-hardware-bundle-from-gel-computing-and-vehicles/spec-42.txt#L317-L360): PART I - GEL ENERGY MATTER (GEM): HARDEN-ON-COMMAND DIELECTRIC GEL HOST FOR DISPERSED SEALED COMPUTING MODULES (FIG. 1 - FIG. 2)

## Test data

[Test data for this invention](test-data/034-three-tier-interconnect.csv) | [Full combined test data](../../10-step4/step4-dayone-2026-12-31/TESTED.csv)

---

[Previous: Roots, veins and Flashpoints](033-roots-veins-and-flashpoints.md) | [Invention pages](README.md) | [Next: 4 K quantum computer](035-4-k-quantum-computer.md)

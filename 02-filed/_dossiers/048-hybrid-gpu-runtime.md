# 048 Hybrid GPU runtime

## Versions retained

- Nov 18 to 23, the original hybrid Cuda replacement, filed as the Cuda replacement (dossier 047).
- Dec 17, the outward-facing hybrid GPU runtime written from those ideas and the Dec 17 combine, with required tamper protection added.
- Dec 20, the same runtime filed inside the compute and tamper bundle.
- Dec 27, direct native Cuda, the hybrid translator and independent fallback planes on the zero-drift engine.

## Latest complete design

A hybrid parallel compute runtime that accepts work from a host application and sends each kernel down the legacy GPU path, the native path, or both at once, with whole-difference rounding before results return. Every transfer crosses an encrypted staging boundary with a one-way wipe-to-placeholder relay, an isolated matching zone and verified erasure. Capabilities unlock by tier through owner-signed tokens and per-unit keyed boxes behind a fail-closed lock. A separate builder and checker, a quarantine hold gate, an observer and an owner halt switch guard dispatch. The compute hardware sits in a potted, tamper-meshed module that erases its keys on intrusion and is re-keyed only through an owner service port. The build chain runs from existing equipment through a hybrid upgrade to full native silicon, and the top version adds the four-mode memory pool, optical coupling and a thermal and power co-scheduler. Tiers in the filing are C handheld, M console and P rack. The later rule makes C commercial, M middle and military, and P private, each with several options. The Dec 27 additions put direct native Cuda and independent fallback Cuda planes beside the hybrid path.

## What is in the filed text

- Filing of 12/21/2026 (64/225,561), T/48.txt:1620-1675: Title, filing note, field, background and summary.
- Filing of 12/21/2026 (64/225,561), T/48.txt:1677-1698: Tier C, M and P definitions.
- Filing of 12/21/2026 (64/225,561), T/48.txt:1700-1717: Three-stage build chain.
- Filing of 12/21/2026 (64/225,561), T/48.txt:1736-1804: Detailed description, sections 7.1 to 7.6.
- Filing of 12/21/2026 (64/225,561), T/48.txt:1807-1987: Bill of parts.
- Filing of 12/21/2026 (64/225,561), T/48.txt:1990-2042: Ten-step assembly and commissioning sequence.
- Filing of 11/23/2026 (64/205,094), T/14.txt:47-74: Earlier Cuda replacement summary.
- Filing of 12/27/2026 (64/235,581), T/60.txt:937-964: Later native and hybrid CUDA bridge with independent fallback planes.


## Missing or altered

- The runtime's tiers do not follow the tier rule. C is a handheld, M is a living-room console and P is a rack node (T/48.txt:1680-1698), while M was defined as middle and military and P as private, with several options in each. The tamper section in the same bundle does use the tier names (T/48.txt:1612-1613).
- Tier C does not get concurrent dual-path execution, which unlocks only at Tier M (T/48.txt:1688). The original hybrid carries both paths at every tier.
- The filed performance figures come from typed-in assumptions. The feed throughput and kernel throughput ratios are products of fixed utilization and overhead values (10-step4/09-new-ideas/STEP4-SUPER-COMBINE-2026-12-17/SYLDRUN-CUDA-ADDON-2026-12-17/run_syldrun_cuda_open_addon.py:182-210).
- Numerals and figure numbers repeat inside the bundle. 100, 102, 104, 108, 110, 114 and 116 name tamper parts in the preceding section (T/48.txt:1129-1159), 200 and 300 name container and memory parts (T/48.txt:62, 126), and FIG. 1 starts again four times in the bundle drawings.
- The runtime section has no cross-reference to the earlier Cuda replacement filing and no abstract. The Dec 27 bridge cites only the earlier filing (T/60.txt:941-942).
- The other matching-zone alternatives, the bypass, thin wall, shoot-through and volley, and the meshing key teeth are not in this section. They remain in the earlier filing (T/14.txt:196-253). Brains, the routing tree and the shadow command table also stay only there (T/14.txt:272-306).
- The best mode is an optional-written description (T/48.txt:1797-1800). Step 3 bolts the thermal baseplate onto the die before the mesh is wrapped and the module is potted (T/48.txt:2005-2026), and the sequence does not say how the mesh closes around that joint.
- Claims were kept private on purpose (03-unfiled/mysterium-syl-gpu-001-2026-12-17/private-claims-and-counsel/DRAFT-CLAIMS-PRIVATE.md). The deep internals stay sealed.
- A request covered about writing the actual software on Dec 17 (to). No implementation of this runtime was found.

## Assumed values (not measured)

- Given value: No numbers of the are specific to this runtime. The tier counts and key counts come from the Cuda replacement (dossier 047).
- Assumed value: All filed values: 15 to 25 W and 45 to 120 W envelopes, the work-per-watt multipliers of about 1.64, 2.15 and 2.63, the 3.20 TB/s feed limit, kernel throughput ratios of about 1.14 to 1.95, the containment fractions, and the mesh, potting, temperature and 10 microsecond erasure figures.

## Parts, assembly and drawings

Bill of parts T/48.txt:1807-1987 and assembly T/48.txt:1990-2042. Drawings are pages 17 to 24 of.

## Scope note

Read all 420 rows tagged to this entry in the source map, searched all rows for Cuda, runtime, tamper, potting and SYL-GPU, and checked ALL-tagged design changes. Quoted 42 design-relevant rows; the rest were scheduling, status, comparison, outreach or process chatter. Rows quoted from outside the entry's tags: (row 6773), (row 6783), (row 6785), (row 6786), (row 6885), (row 7458), (row 7460), (row 8117), (row 8155), (row 8158), (row 9411), (row 9412). This is the Dec 17 outward-facing version of the Cuda replacement (047). The shared Nov 18 history is in dossier 047. Tamper protection is dossier 025 and the zero-drift engine is 027.

## Test inputs

- Intended purpose: Move existing GPU programs onto the native hardware while keeping data encrypted and erased in transit and the hardware tamper protected.
- Metric that matters: Programs that run, result agreement, work per watt including encryption and erasure overhead, and time to erase keys after a tamper event.
- Strongest real-world alternative: Native CUDA and a standard translation runtime such as ZLUDA or HIP, with a commercial tamper-resistant secure module.
- Versions to test separately: Legacy-only, native-only and concurrent dual-path modes; Stages 1 to 3; Tiers C, M and P; and the runtime joined to the Dec 27 native bridge and fallback planes.
- Combinations from the full day-one set: The Dec 17 combine paired it with the four-mode memory pool, the optical LightGate, required tamper protection and AI vision (10-step4/09-new-ideas/STEP4-SUPER-COMBINE-2026-12-17/SYLDRUN-CUDA-ADDON-2026-12-17/NEW-COMBOS-FOUND.md). added direct native Cuda and independent fallback planes. Included for the full day-one set in every run, including the engine, battery, fuel and energy tech and the reuse and healing tech, and for sealed and unfiled items to be included. Syldrun is the control layer required in every test.
- Earlier models: 10-step4/09-new-ideas/STEP4-SUPER-COMBINE-2026-12-17/SYLDRUN-CUDA-ADDON-2026-12-17/run_syldrun_cuda_open_addon.py; 10-step4/09-new-ideas/STEP4-SUPER-COMBINE-2026-12-17/SYLDRUN-CUDA-ADDON-2026-12-17/SYLDRUN-CUDA-STEP4-RESULTS.md; 09-tests-and-sims/fair-retest-2026-12-29/batch1-devices/08-gpu-bridge/bridge.py; 09-tests-and-sims/fair-retest-2026-12-29/batch1-devices/08-gpu-bridge/supplement.py

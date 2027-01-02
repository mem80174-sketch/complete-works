# AI vision (#385)

Enables AI to perceive images, video and the surrounding world directly and display information in return.

[All inventions](../../README.md) | [Build guide](../02-devices-and-computing-BUILD-GUIDE.md) | [Specification](../../02-filed/42-eleven-invention-hardware-bundle-from-gel-computing-and-vehicles/spec-42.txt) | [Full dossier](../../02-filed/_dossiers/026-ai-vision-385.md)

## How it works

Purpose: let an AI see and watch images, video and the world directly, and show things back.

Software pipeline: a visual input feeds a change-detection stage that compares new data with a held reference. A frame-selection stage holds the scene until something changes and then forwards only the changed frames or regions, with a periodic refresh. A perception model builds a scene representation for the control layer. It can be a plug-in or built in, and required a multimodal link.

Safeguards, all required: privacy by design, no military use, deepfake protection and limited surveillance. Nothing reaches the control layer unless all four are active.

Upgrades added: automatic fallback during busy scenes, chained or resized to cut overhead; logs the system can pull from; a tuner that slows or speeds sensing with scene activity; split paths, extra lanes and timing for slow and fast changes.

Sensing shell: three or more eyes on many sides, combining light with echo and radio sensing and prism or older TV color separation. The shell is a faceted diamond shape, stacked or arranged around the center with cones pointing in and out, capped or uncapped, with golden-ratio, Fibonacci and chaos placement. Some eyes are black and white, and some can take X-ray or MRI-style data.

Inner eye: one, three or six inner eyes seeing in all directions, some with flipped sight, surrounded by layers of screens of different sizes. Screen eyes can shake and tilt. A dark box keeps out stray light. A layered pin matrix measures depth.

Control: a vision brain with three brains and three observers that keep their own logs, and a second three-and-three set for power, reuse, tuning and timing.

Power: cleaners, reuse loops shaped like converters on the sides, cooling, a storage unit and reverse prisms to save power.

Output: recorders for playback, two-way streaming so the AI can project images from one or several angles, and zoom lenses.

Tiers: civilian only. Military versions are excluded.

Works with: HoldGate and TwinPath, Color-coded optical processor core, Control layer, Chaos cooling paths, Multi-lane signal paths inside a computing package, Self-refilling lanes, Air-gap computer, Probe stack and golden-ratio timing, Old-TV mechanisms, the holoscreen, the robot medical scans and the Syldrun software.

## Parts, materials and assembly

Parts and assembly: [Spec 42, lines 1729-1783](../../02-filed/42-eleven-invention-hardware-bundle-from-gel-computing-and-vehicles/spec-42.txt#L1729-L1783) and [Spec 42, lines 2976-3163](../../02-filed/42-eleven-invention-hardware-bundle-from-gel-computing-and-vehicles/spec-42.txt#L2976-L3163), and [Spec 48, lines 2306-2392](../../02-filed/48-compute-bundle-four-selectable-storage-and-compute-modes-tamper/spec-48.txt#L2306-L2392).

## Versions, options and tiers

- Dec 2: change-driven AI vision with required privacy, no-military, deepfake and limited-surveillance safeguards.
- Dec 11: auto-fallback, scene logs, three or more eyes, echo and radio sensing, a dark box and a pin-matrix depth layer.
- Dec 11: the diamond shell with inner eyes, vision and power brains, recorders, two-way projection and zoom.
- Dec 12: a multimodal link to an AI, civilian only.

## Specification details

- [Spec 42, lines 1492-1560](../../02-filed/42-eleven-invention-hardware-bundle-from-gel-computing-and-vehicles/spec-42.txt#L1492-L1560): PART XII - CHANGE-DRIVEN AI VISUAL PERCEPTION, MULTI-EYE RADIAL OPTICAL SHELL, AND MANDATORY SAFEGUARDS (FIG. 25 - FIG. 31)
- [Spec 42, lines 1562-1620](../../02-filed/42-eleven-invention-hardware-bundle-from-gel-computing-and-vehicles/spec-42.txt#L1562-L1620)
- [Spec 42, lines 1622-1663](../../02-filed/42-eleven-invention-hardware-bundle-from-gel-computing-and-vehicles/spec-42.txt#L1622-L1663): XII.6 Safeguard stage, required elements (FIG. 28)
- [Spec 42, lines 1665-1797](../../02-filed/42-eleven-invention-hardware-bundle-from-gel-computing-and-vehicles/spec-42.txt#L1665-L1797): XII.7 Method (FIG. 29)
- [Spec 42, lines 1799-1912](../../02-filed/42-eleven-invention-hardware-bundle-from-gel-computing-and-vehicles/spec-42.txt#L1799-L1912)
- [Spec 42, lines 1914-2062](../../02-filed/42-eleven-invention-hardware-bundle-from-gel-computing-and-vehicles/spec-42.txt#L1914-L2062): XII.16 Firmware, embedded control, non-volatile memory and signed update path
- [Spec 42, lines 2065-2101](../../02-filed/42-eleven-invention-hardware-bundle-from-gel-computing-and-vehicles/spec-42.txt#L2065-L2101): XII.19 Cross-System Tie-Ins of Part XII to Parts I through XI
- [Spec 42, lines 2976-3163](../../02-filed/42-eleven-invention-hardware-bundle-from-gel-computing-and-vehicles/spec-42.txt#L2976-L3163)
- [Spec 42, lines 455-506](../../02-filed/42-eleven-invention-hardware-bundle-from-gel-computing-and-vehicles/spec-42.txt#L455-L506): PART IV - AUTONOMOUS ROBOT ON-SITE MULTI-MODAL MEDICAL SCANNING SYSTEM AND AGE-SCHEDULED TAMPER-PROTECTED MEDICAL CLOUD (FIG. 7 - FIG. 8)
- [Spec 48, lines 2044-2392](../../02-filed/48-compute-bundle-four-selectable-storage-and-compute-modes-tamper/spec-48.txt#L2044-L2392)
- [Spec 48, lines 2394-2497](../../02-filed/48-compute-bundle-four-selectable-storage-and-compute-modes-tamper/spec-48.txt#L2394-L2497)
- [Spec 48, lines 2546-2672](../../02-filed/48-compute-bundle-four-selectable-storage-and-compute-modes-tamper/spec-48.txt#L2546-L2672): 6.17 Product and scaling tiers

## Test data

[Test data for this invention](test-data/026-ai-vision-385.csv) | [Full combined test data](../../10-step4/step4-dayone-2026-12-31/TESTED.csv)

---

[Previous: Tamper-protected potted cores](025-tamper-protected-potted-cores.md) | [Invention pages](README.md) | [Next: Zero-drift HoldGate tensor engine (the gpu Cuda software tpu hybrid)](027-zero-drift-holdgate-tensor-engine-the-gpu-cuda-sof.md)

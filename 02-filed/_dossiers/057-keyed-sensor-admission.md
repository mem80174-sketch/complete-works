# 057 Keyed sensor admission

## Versions retained

- Dec 11, first model: a canal-lock admission room with two extra orthogonal channels, a keyed challenge and a closed-hold step check.
- Dec 11, second model and filed form: five channels with unequal time constants, each gated by its own keyed iris, with four checks and an optional signed outside reference.
- Dec 11, other options named: six channels, different sizes or widths, and chaos, golden-ratio or Fibonacci spacing or hybrids of them.

## Latest complete design

Sensor readings pass into a canal-lock admission room through an entry gate and split across several channels. The channels work individually and coordinate, and they differ in size or width. In the filed form there are five channels with unequal time constants and equal apertures, each with an iris driven by a keyed chaotic schedule from a per-block key. While the entry gate is closed, the room runs a cross-channel consistency check, a keyed challenge, a closed-hold step check and a hold-trend check, and can compare against a signed outside reference. The exit gate opens only when all pass. The room is placed in front of controllers such as the vision change gate, the battery and capacitor selector, duct zone controllers and detector network nodes. Tiers: no C, M or P tiers are given for it. The filing uses a three-stage build chain of existing, retrofit and integrated versions.

## What is in the filed text

- Filing of 12/11/2026 (64/218,343), T/35.txt:54-55: Summary.
- Filing of 12/11/2026 (64/218,343), T/35.txt:228-247: Parts, operation and modeled results.
- Filing of 12/11/2026 (64/218,343), T/35.txt:269-277: One of 13 repeated family mentions.
- Filing of 12/11/2026 (64/218,343), T/35.txt:725-737: Electronics and safety.
- Filing of 12/11/2026 (64/218,343), T/35.txt:946-962: Claims 24 to 28.
- Filing of 12/12/2026 (64/218,617), T/36.txt:1065-1106: Renumbered parts and assembly sequence.
- Filing of 12/19/2026 (64/224,716), T/40.txt:4840-4866: Parts list and start of a generic assembly order.


## Missing or altered

- Claim 24 is limited to exactly five channels with equal apertures (T/35.txt:946-951). The six channels, different sizes or widths, and golden-ratio, Fibonacci and hybrid spacing are not kept as options. The model found three, five and six channels within the noise of each other (09-tests-and-sims/09-new-ideas/ASYMMETRIC-CHANNELS-TUNING-FORK-DEC11/ASYMMETRIC-CHANNELS-TUNING-FORK-REPORT.md:22, 40).
- The four checks are named but not explained, and the labels D1, C2, C3 and C4 are left over from the model (T/35.txt:231-232). No time constants, dwell length or challenge size are given.
- The keyed challenge, the checks and the signed outside reference were optional additions. The claims were reviewed and filing followed.
- The same results paragraph is repeated 13 times across the family embodiments (for example T/35.txt:269-277).
- The follow-on renumbers the parts from 600-634 to 1600-1634 (T/36.txt:1065-1090). Another follow-on treats the input field as a base structure (T/40.txt:4864).
- No C, M or P tiers are stated for this system.
- The related idea of using diodes, HoldGates or LightGates in canal locks went into the optical gate of the same filing.
- All results come from a synthetic plant. Small ramps are still mostly missed, and a real upstream change needs the signed outside reference (ASYMMETRIC-CHANNELS-TUNING-FORK-REPORT.md:13-14).

## Assumed values (not measured)

- Given value: Six channels, if that is the best number.
- Assumed value: Five channels; mean catch 0.9704; false reject 0.0135; upstream miss 0.986 without and 0.036 with the signed reference; the 64-sample block and other model inputs.

## Parts, assembly and drawings

Parts T/35.txt:228-233 and assembly T/36.txt:1092-1106. Drawing FIG. 6.

## Scope note

Read all 2 rows tagged to this entry in the source map, searched all rows for canal, canal lock, spoof and admission, and checked ALL-tagged design changes. Quoted 11 design-relevant rows; the rest were scheduling, status, comparison, outreach or process chatter. Rows quoted from outside the entry's tags: (row 1534), (row 2375), (row 3616), (row 6409), (row 6422), (row 6466), (row 6475), (row 6482), (row 6485). The tuning-fork damper in the same message belongs to the vibration mount (095). The canal-lock doors of the water tunnel are in 085.

## Test inputs

- Intended purpose: Keep spoofed or faulty sensor readings out of a controller.
- Metric that matters: Catch rate for each kind of spoof, false reject rate on good readings, and added delay.
- Strongest real-world alternative: An authenticated sensor bus with a signed outside reference.
- Versions to test separately: The first canal-lock room with two extra channels; the filed five-channel form; six channels; golden-ratio, Fibonacci and hybrid spacing; unequal widths; with and without the signed outside reference.
- Combinations from the full day-one set: canal locks were linked to diodes, HoldGates and LightGates and to chaos, golden-ratio and Fibonacci patterns. The filing places it in front of the vision, battery, duct and detector controllers (T/35.txt:956-959). Included for the full day-one set in every run, including the engine, battery, fuel and energy tech and the reuse and healing tech, and for sealed and unfiled items to be included. Syldrun is the control layer required in every test.
- Earlier models: 09-tests-and-sims/09-new-ideas/PUBLIC-WAVE2-LEFTOVERS-CANAL-LOCK-DEC11/sims/sim_canal_lock_leftovers.py; 09-tests-and-sims/09-new-ideas/ASYMMETRIC-CHANNELS-TUNING-FORK-DEC11/sims/sim_asym_channels_tuning_fork.py; 09-tests-and-sims/fair-retest-2026-12-29/batch3-other/tests/57.py

# 088 Gyro stabilization (#390)

## Versions retained

- Nov 28: a gyroscope or like device that stays upright or helps wobble, on any host.
- Nov 29: the order of engagement, dampers first, reuse of damper energy, then gyro with AI or Syldrun, optionally encased.
- Dec 2: gyro stabilization for things generally and inside the inner-gyro ship.
- Dec 5: spinning with the three magnetic types to pull or stabilize.
- Dec 17 and Dec 23: the stabilizer on quantum-computer couplers and the steel furnace.

## Latest complete design

Purpose: keep a host steady and upright, and reuse the energy of the motion it removes.

The design: when a something may use that energy, then the gyro takes over together with AI or Syldrun, with Syldrun probably running the whole thing. Depending on the host and its size, the unit can be encased for shock absorption as long as heat is not an issue.

Filed form: stabilization stack 11150. Dampers 11151 act first; recapture 11152 stores part of the damper work in a battery, capacitor or hybrid store; gyroscope 11153 is one or more flywheels on gimbals; rate gate 11154 applies gyro torque only above a set motion rate; controller 11155 reads inertial sensors 11157; enclosure 11156 sits on shock mounts 11158 with a heat path 11159. The stack may be fitted to vessels, beam pointing stages, vehicles, work units, racks and machine housings. Alternating fins on the enclosure heat path and snap catchers in the damper stack come from the chaotic-path picks. The Dec 11 filing adds an eddy-current rod, a skyhook coil and a retractable waterline collar to the damper-first gyro stack.

Tiers: the vessel filing uses build stages B0 to B4 instead of named C, M and P tiers. B0 is a bought gyro and bought regenerative dampers on one controller; B1 adds the rate gate, damper-first order and recapture; B2 to B4 add the shell vessel and the units. The Dec 11 filing has three stages from a commercial gyro to an integrated stack. A protective military-tier vessel carries the damper-first gyro.

## What is in the filed text

- Filing of 12/01/2026 (64/209,404), T/29.txt:1563-1572: Gyroscope for any host, from.
- Filing of 12/11/2026 (64/218,343), T/35.txt:552-572: Damper-first gyro stack with eddy-current rod, skyhook coil and retractable collar.
- Filing of 12/12/2026 (64/218,617), T/36.txt:663-690: Catch-up parts and assembly for that stack.
- Filing of 12/19/2026 (64/224,727), T/45.txt:174-192: Stabilization stack, order of engagement and other hosts.
- Filing of 12/19/2026 (64/224,727), T/45.txt:261-270: Two versions and build chain B0 to B4.
- Filing of 12/19/2026 (64/224,727), T/45.txt:341-343: Rate gate as a comfort-to-harvest setting.
- Filing of 12/19/2026 (64/224,727), T/45.txt:358-372: Chaotic-path fins and snap catchers on the stack.
- Filing of 12/19/2026 (64/224,718), T/41.txt:572-573: Gyroscopic tip-tilt stabilizer on the quantum-computer coupler.
- Filing of 12/23/2026 (64/228,045), T/54.txt:278-279: Gyroscopic or damped stabilizer on the steel furnace crucible.
- Filing of 12/23/2026 (64/229,159), T/55.txt:107-139: Protective vessel with an internal damper-first gyro stabilizer.


## Missing or altered

- The rate gate 11154 is the optional way of expressing the 'Then the gyro takes over'. provided no threshold.
- The Syldrun control appears in the vessel filing only as a general-purpose controller 11155 (T/45.txt:180-181). The earlier gyroscope entry links to the control layer (T/29.txt:1567-1568).
- Spinning with the three magnetic types to pull or stabilize is not described for the gyroscope. It was said in the virtual-bench discussion and it was not marked for filing. Related diamagnetic levitation supports are filed for other parts (T/08.txt:38, T/11.txt:39, T/12.txt:40).
- The vessel filing has no named C, M and P tiers for this stack, although a request covered that the ships follow C, M and P. The B0 to B4 build chain stands in for them.

## Assumed values (not measured)

- Given value: None.
- Assumed value: All damping ratios, the gyro torque limit, the gate value, harvest efficiency and the modeled roll figures.

## Parts, assembly and drawings

Filed parts: T/45.txt:432-510. Assembly: T/45.txt:270-291 and 511-517.

## Scope note

Read all 12 rows tagged to this entry in the source map, searched all rows for gyro and gyroscope, and checked ALL-tagged design changes. Quoted 11 design-relevant rows; the rest were scheduling, status, comparison, outreach or process chatter. Rows quoted from outside the entry's tags: (row 4191), (row 8622), (row 8623).

## Test inputs

- Intended purpose: Reduce motion and vibration of a vessel or other host while recapturing some of the motion energy.
- Metric that matters: Roll or vibration amplitude, power drawn, energy recaptured, mass and cost.
- Strongest real-world alternative: A commercial marine gyrostabilizer such as a Seakeeper, alone and paired with a ride-control system.
- Versions to test separately: Damper-first stack with gated gyro; stack with eddy-current rod and skyhook coil; stack on a beam pointing stage; stack inside the inner-gyro ship.
- Combinations from the full day-one set: The inner-gyro ship, the shock dampening and vibration reuse, the vibration mount from the Dec 11 filing, the chaotic-path snap catchers, the Hybrid battery and capacitor store for recapture, and the levitation core. Included for the full day-one set in every run, including the engine, battery, fuel and energy tech and the reuse and healing tech, and for sealed and unfiled items to be included. Syldrun is the control layer required in every test.
- Earlier models: 09-tests-and-sims/09-new-ideas/packet-B2-vessel-gyro/runs/runs_vessel_gyro.py; 09-tests-and-sims/09-new-ideas/DEEP-SIMS-31-DEC10/sims/run_31_sims.py; 09-tests-and-sims/fair-retest-2026-12-29/batch3-other/tests/88.py

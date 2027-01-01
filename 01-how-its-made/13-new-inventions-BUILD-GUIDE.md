# Build Guide: New Inventions

## 1. What It Is

This family covers 3 newer unfiled entries added to the catalog: an interactive 3D periodic table web application (#185), bio-inspired creature-form robotic combinations (#186), and the Syldrun space-unit retrieval architecture (#187). Entry #185 is pure browser software ready to build with standard web tooling, while #186 and #187 are early hardware/integration concepts built on the robotics (Family 07) and Syldrun security (Family 09) platforms.

## 2. Materials

| Entry | Commercial / Prototype Tier | Middle / Production Tier | Best / Advanced Tier |
| --- | --- | --- | --- |
| Interactive 3D Periodic Table (#185) | Software only: TypeScript, WebGPU/Three.js, glTF 2.0, NIST & Materials Project public APIs | Self-hosted web app + local offline chemical-property database + classroom/VR mode | Volumetric 3D export + live integration with materials-simulation datasets |
| Creature-form combos (#186) | 3D-printed PLA/PETG/nylon links; hobby/industrial brushless servos; COTS IMU & LiPo battery | Carbon-fiber/7075-T6 limbs; IP67 sealed actuators; ROS 2 / Spec 36 safety controller | Multi-terrain articulated chassis combining legged + rolling/climbing modes (endurance & payload: to be set by testing) |
| Syldrun space-unit retrieve (#187) | Benchtop authenticated docking/capture test rig (aluminum frame, optical target, RoT board) | Space-rated IDSS/grapple capture fixture + authenticated Syldrun command-lock hardware | Autonomous orbital retrieval tug with hardware-verified Switchoff and safe-deorbit/return cradle (orbital rendezvous GNC: to be set by testing) |

## 3. Parts List (BOM)

- **3D Periodic Table (#185):** Browser client (WebGPU/WebGL), element-property JSON dataset (NIST/Materials Project), 3D orbital/crystal-lattice shader library, glTF 2.0 exporter.
- **Creature-Form Combos (#186):** Articulated multi-segment frame, modular joint actuators with encoders, interchangeable terrain feet/grippers, central power & safety MCU (Spec 36), stereo vision/LiDAR module.
- **Syldrun Space-Unit Retrieve (#187):** Authenticated hardware Root of Trust (TPM/FPGA), encrypted RF/optical command transceiver, mechanical grapple/docking interface, physical Switchoff kill-relay, debris/unit capture cradle.

## 4. How Each Part Is Made

- **3D Periodic Table:** Standard TypeScript/Vite web build pipeline; bundle NIST atomic spectra and crystal structures as static JSON/binary assets; run automated browser CI tests.
- **Creature-Form Combos:** 3D-print prototype links (SLS nylon/CF-nylon) or CNC-machine 7075-T6 production joints; assemble standard brushless-motor + planetary/harmonic actuator pods.
- **Syldrun Retrieval Rig:** Fabricate grapple mechanism on 5-axis CNC; populate audited security PCB with Syldrun RoT and Switchoff relay (see Guide 09).

## 5. Step-by-Step Assembly

1. **3D Periodic Table:** Initialize WebGPU scene, load element dataset, render 3D shell/crystal models with interactive filter/slice controls, and expose glTF 2.0 export button.
2. **Creature-Form prototype:** Bolt modular limb segments to central spine, wire CAN-FD actuator bus and Spec 36 safety controller, calibrate joint zero-offsets, and load gait controller.
3. **Syldrun space-unit retrieve bench test:** Mount grapple mechanism on 6-DOF test table, wire Syldrun keyed-admission verifier, and test authenticated capture/release and unauthenticated lockout.

## 6. How to Test It and What "Working" Looks Like

- **3D Periodic Table:** Loads in modern desktop/mobile browsers at >=60 FPS, displays accurate NIST atomic numbers/weights/orbitals, and exports valid glTF 2.0 files.
- **Creature-Form Combos:** Traverses stairs, gravel, and obstacles while staying within actuator torque and temperature limits (full terrain benchmarks: to be set by testing).
- **Syldrun Space-Unit Retrieve:** Rejects 100% of unauthenticated capture/release commands; executes clean mechanical capture and safe-mode Switchoff on authenticated command (orbital docking dynamics: to be set by testing).

## 7. Options, Choices, and Tiers

- **Tier 1 (Cheapest / Software & Bench):** Browser-based 3D Periodic Table (#185); 3D-printed desktop creature-form robot; ground benchtop Syldrun command-lock demo.
- **Tier 2 (Middle / Field Prototype):** Offline classroom/lab 3D Periodic Table; weather-sealed industrial creature-form inspection robot; hardware-in-the-loop orbital retrieval grapple testbed.
- **Tier 3 (Best / Flight & Production):** Full materials-database 3D platform; ruggedized planetary bio-inspired fleet; flight-qualified Syldrun space-unit retrieval tug.

## 8. Safety Notes

- **Robotics (#186):** Include physical E-stop and torque-limiting joint controllers to prevent pinch injuries during testing.
- **Space retrieval (#187):** Civilian/defensive satellite servicing and debris-retrieval scope only; enforce strict cryptographic authentication and fail-safe abort so a retrieval tug cannot collide with or hijack an unauthorized spacecraft.

## 9. Source Files in This Repo

- `03-unfiled/improved-designs/13-new/IMPROVED-DESIGN.md`
- `03-unfiled/dossiers/IMPROVED-DESIGN.md`
- `04-trade-secrets/dossiers/186-creature-form-combos.md`
- `04-trade-secrets/dossiers/187-syldrun-space-unit-retrieve.md`
- `10-step4/step4-dayone-2026-12-31/TESTED.csv`

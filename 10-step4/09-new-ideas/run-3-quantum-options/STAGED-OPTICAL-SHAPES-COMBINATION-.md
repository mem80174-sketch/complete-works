# Staged Combination Note - Input Fan-Out & Exit Laser-Point Optics 

Status: HELD - do not run simulation or prior-art search until project gives explicit go-ahead ("But sont run yet").

## What to Combine Into the Existing 3-Option Quantum + Para-Shotty Package
Combine the three-shape optical pair from / with all prior pieces in :
1. **Input wide-spread fan-out stage:** Ball / sphere lens (fast focus then widest quick angular spread) and biconcave diverger (immediate spread without crossing) feeding the master laser(s) into the edge-to-edge cone-funnel micro-channel prism manifold.
2. **Channel & launch stage:** Monolithic angled, reflective-coated cone-funnel micro-channels (2D and 3D variants, 10-20 deg p-polarized oblique launch or Brewster-cut faces, optional sacrificial prism + multi-color laser machining).
3. **Exit tight-beam stage:** Aspheric / parabolic exit microlens facets (sharp pinpoint focus, low spherical aberration) and cone-shaped axicon exit facets (long non-diffracting Bessel needle beam) vs standard spherical convex facets.

## Questions to Re-Test Once project Gives the Go-Ahead
- Does pairing ball/sphere fan-out + cone funnels + aspheric/axicon exit facets shift the 250-500 um exit-aperture sweet spot or allow denser channel packing?
- Does it change the **outer shell ranking** (hexagonal prism vs truncated octahedron vs rhombic dodecahedron vs diamond-cut faceted shell vs cube vs cylinder)?
- Does it change the **emitter count / layout ranking** (3-way 120-deg tripod vs 4-way tetrahedron vs stacked tiers)?
- Does it shift the **Option 1 / Option 2 / Option 3** rankings or unlock new **build-chain tiers** (both 2D and 3D)?
- Real prior-art screen on the combined ball-lens fan-out + cone-funnel manifold + aspheric/axicon exit array inside a cryogenic optical QEC decoder.

## Locked Design Candidates for the 4 Missing Pieces (-)
- **#1 LOCKED :** Crystal-LightGate (`JX-PPA-044` shared entry tip that acts as both splitter and switch, swapping gel + thermo-optic tip for solid crystal waveguide + cryo Pockels BTO/TFLN-on-diamond or superconducting-assisted tip) + HyperID deterministic optical routing tags + lightweight GEM timing/power-budget governor.
- **#2 LOCKED (-):** Optical syndrome-to-correction map using Hexagonal 2D Color Code patches (7/6, 19/18, 37/36 data/dot counts - 24% fewer qubits than square at d=5, 3-dot interior error triangles matching the 3-way 120-deg tripod) + polarization/time-bin 0/1 optical encoding (plus shaking/distance for Option 3 ion-trap logic/shuttling) + Crystal-LightGate HIT/MISS steering (zero-HIT overflow triggers Tier 2) + Pauli-frame label tracking in HyperID/GEM with physical pulse fallback.
- **#3 LOCKED (-):** All 3 baseline levers (micro-strain piezo/electrostatic + DC Stark + HyperID color-bin pairing) PLUS templated/molded pre-stressed diamond arches & CVD stress-filling passivation PLUS active ACDC serrodyne electro-optic frequency-shifting split-path loop (shifts off-color photons by +/-Delta_f per loop pass so 737.001 nm and 737.005 nm meet at 737.003 nm; passive loops alone conserve wavelength, active phase-ramp modulation performs the real frequency shift).

## Target #4 - LOCKED (Dec 17 2026, 20:52 PT)
- **Alignment & vibration stabilization (test all together and head-to-head):**
  - Passive kinematic V-groove + fixed sapphire-ball radial self-centering locks (balls stay seated on one hex face and slide microscopically along radial V-grooves during 300 K -> 4 K contraction).
  - Tapered-cone connecting hex edge (conical frustum / Morse-style wedge collar that seats tighter during thermal contraction, plus hybrid tapered collar + 3-pad kinematic contact to prevent over-constraint binding).
  - Expanded-beam flat microlens windows on the 3 catcher/handoff walls + matched-CTE hex frames.
  - **Active optical photo-stabilizer / gyro loop:** OIS voice-coil / cryo-piezo fine-steering tip-tilt mirror or floating cryo-optical stabilizer with gyro/inertial feedback to cancel 1-2 Hz pulse-tube cryocooler vibration and micron drift.
- **Clean-room fabrication routes (test all 3 + real prior-art screen vs Corning US 9,758,876 B2, US 10,435,796, US 9,953,912):**
  1. **Pre-perforated sacrificial stencil/cover layer:** sacrificial sheet pre-patterned with larger aligned relief/pilot holes (matching the finished array layout, not tiny unless needed) to split drilling workload, vent plasma/debris, speed throughput, and separate structurally from solid-coverplate drilling claims.
  2. **Wafer-stack & direct fusion-bond:** etch ultra-smooth 2D half-channels and cone funnels into thin wafers, then direct-bond into one seamless 3D hex block (noted by project as close to the confidential fabrication methods - keep trade-secret process specifics vaulted if needed).
  3. **Grayscale lithography / replication molding / bulk internal femtosecond etching:** direct 3D channel formation with zero sacrificial top sheet.
- **ALL 4 TARGETS LOCKED.** Still **HELD** pending the explicit go-ahead to run the combined simulation + real prior-art screen.

## Thermal Wrap, Multi-Aperture Windows, Shock-Foam & Hybrid Twist-Wrap - LOCKED (-, Dec 17 2026, 20:59 PT)
- **#1 CTE-matched cold clamp:** Test HyperID structural/routing core and the custom matched-CTE materials alongside soft indium / braided OFHC copper / diamond-SiC clamps (GEM excluded from rigid 4 K clamp where CTE mismatch would stress optics).
- **#2 Multi-opening handoff walls (2, 4, 6, 8+ micro-windows per hex face):** Test perforated multi-aperture hex walls instead of one big cutout - allows thermal clamp bridges right between apertures for higher cooling area + wall stiffness with zero optical clipping as long as each aperture >= 2-3x expanded beam waist (plus parallel multi-channel wavelength/time-bin throughput).
- **#3 4 K core architecture (HyperID vs GEM):** Test HyperID as the ultra-low-heat deterministic routing core inside the 4 K stage (solid-state conduction + minimal mW budget) while GEM runs as the lightweight outer-stage / warm-stage timing, thermal, and power-budget governor (or cryo-safe passive monitor).
- **#4 Foaming / porous cooling for shock & vibration damping:** Test HyperID / GEM open-cell foaming cooling layers (cryo-compatible metallic/carbon foam at 4 K, foaming cooling on warm/intermediate stages) to damp 1-2 Hz pulse-tube vibration and mechanical shock while conducting heat.
- **#5 Hybrid twist-wrap cooling:** Test braided/twisted dual-path cooling wrap combining a fast low-mass cooldown path with a higher-capacity damped thermal-flywheel layer for best of both worlds.
- **STATUS: STILL HELD** pending the explicit go-ahead to launch the combined simulation + real prior-art screen.

## Additional Mechanical Coupler Families for Target #4 - LOCKED (Dec 17 2026, 21:00 PT)
- Include the **snap-lock**, **half-pipe**, **stacked-cup**, and **racklink** mechanical coupler geometries in the Target #4 hex-wall alignment & cryogenic contraction comparison alongside kinematic V-groove + sapphire balls, tapered-cone wedge collars, expanded-beam flat microlens windows, and active OIS/gyro stabilization.

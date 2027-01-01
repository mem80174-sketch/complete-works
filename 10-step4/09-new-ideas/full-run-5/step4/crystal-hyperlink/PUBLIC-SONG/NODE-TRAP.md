# NODE-TRAP : what can sit in the cancelled space

Credit: the project, with the AI assistant review (project-tooling). Numbers come from `detector/DETECTOR-B2-NODE-TRAP-RESULTS-.json`. PNGs: `detector/NODE-TRAP-KHZ-SWEEP.png`, `NODE-TRAP-FORCE-VS-SIZE-.png`, `DOUBLE-HELIX-VORTEX-.png`.

**Ions and electrons: no.** An ion is molecule-sized: its acoustic trap depth is ~1e-8 kT or less, and it collides with gas molecules ~1e9-1e10 times per second, so it simply moves with the air. The continuum radiation-force picture does not even apply. A free electron in air attaches to O2 within ~10-100 ns and is then an ion. Neither can be acoustically trapped; charged particles are trapped with electric/magnetic fields (Paul/Penning traps).

**Droplets and smoke: yes, at ultrasound.** The Gor'kov radiation force pushes small dense particles to pressure nodes. At the 72 Hz still point (1 Pa) the force on a 10 um droplet is ~1e-9 of its weight, which is useless. At a 40 kHz node (~2.5 kPa, TinyLev class) the same droplet is held at ~2x its weight. Levitation threshold for small droplets: ~1699 Pa.

**The right kHz (38-42 kHz sweep).** 41 kHz (one of the the numbers) is WORSE than 40 kHz for transducers that resonate at 40.0 kHz: the drive response falls to ~71% amplitude, so stiffness falls to ~53% despite the 5% larger k^2, and the node pressure drops toward the levitation threshold (1779 Pa vs threshold 1699 Pa). If your transducer batch actually resonates near 41 kHz, 41 would be better for that batch: tune to the measured resonance, not to a number. Gor'kov needs ka << 1. At 40 kHz: 0.5 mm droplet ka=0.18 (ok), 1 mm ka=0.37 (marginal), 2 mm ka=0.73 (beyond small-particle limit; numbers are indicative only). Droplet diameter vs lambda/2 = 4.29 mm. EVOLVE-SEARCH agrees: the best 41 kHz design is about half as stiff as the best 40 kHz one.

**Millikan in the node.** Displacement per electron = eE/K:
| droplet um | E (V/m) | dz per e (um) | Brownian rms (um) |
|---|---|---|---|
| 2 | 2e+04 | 25.93 | 5.72 |
| 2 | 5e+04 | 64.81 | 5.72 |
| 5 | 2e+04 | 1.66 | 1.45 |
| 5 | 5e+04 | 4.15 | 1.45 |
| 10 | 2e+04 | 0.21 | 0.51 |
| 10 | 5e+04 | 0.52 | 0.51 |
| 20 | 2e+04 | 0.03 | 0.18 |
| 20 | 5e+04 | 0.06 | 0.18 |
Delta z per electron = eE/K. 2e4 V/m = 200 V across 10 mm (current-limited supply). Single-e steps are resolvable when dz_per_e exceeds a few times the Brownian rms after averaging; smaller droplets give bigger steps. Gravity sag must stay well inside lambda/4 (2.1 mm).

**Paul-trap cousin (tier 2, high-voltage safety: current-limited supply, enclosure).** 55 Hz/1e+04 e: q=0.77 stable; 55 Hz/1e+05 e: q=7.69 unstable; 55 Hz/1e+06 e: q=76.87 unstable; 60 Hz/1e+04 e: q=0.65 stable; 60 Hz/1e+05 e: q=6.46 unstable; 60 Hz/1e+06 e: q=64.59 unstable; 72 Hz/1e+04 e: q=0.45 stable; 72 Hz/1e+05 e: q=4.49 unstable; 72 Hz/1e+06 e: q=44.85 unstable. Ideal-quadrupole Mathieu criterion q<0.908 (ring trap approximately). Drive frequency can be set to a song note (55 Hz Fibonacci, 60 Hz mains, 72 Hz the numbers).

**Ferrofluid droplet in a rotating field.** Body torque mu0*chi''*H^2*V (rotating field, Brownian relaxation) vs air rotational drag 8*pi*eta_air*r^3*Omega gives Omega = mu0*chi''*H^2/(6 eta_air), size-independent. Spin cannot exceed the field rotation rate (synchronous limit); acoustic-trap torques and droplet deformation will lower it. Tesla values are a SWEEP, not a claimed magnet value. Brownian relaxation 1.9e-05 s. Example: 10 Hz, 2 mT -> 8.2 rev/s. Plain oil and smoke: Plain silicone oil chi ~ -7.5e-6 (ASSUMED, water-like). Diamagnetic levitation needs B dB/dz ~ 1.6e3 T^2/m, i.e. ~10-16 T fields (Berry & Geim, Eur. J. Phys. 18, 307, 1997). The field effect on plain oil and smoke is negligible.

**Magnets.** The science layer uses ONE configuration (a rotating 5 mT coil pair). The song layer keeps all three magnet types.

**Penning tier (describe only).** Lab-level only, no build: single electrons/ions held by ~1 T plus an electrostatic quadrupole in vacuum (Dehmelt; Nobel Prize 1989 with Paul). Electron cyclotron frequency is 28 GHz per tesla. Rotating-wall compression of non-neutral plasmas (Huang, Anderegg, Hollmann, Driscoll & O'Neil, PRL 78, 875, 1997) is the physics cousin of the forward/reverse rotating-field idea.

**DOUBLE-HELIX (Chambord's double-helix staircase is commonly attributed to Leonardo da Vinci's influence (attribution, not proven).)** Marzo et al., Nat. Commun. 6, 8661 (2015) (twin trap, vortex, bottle); Baresch, Thomas & Marchiano, PRL 116, 024301 (2016) (single-beam tweezers). Stiffness at the same pressure: single vortex 6.6e-05 N/m, counter-twisted 2.5e-04/1.8e-05 N/m, plain node 1.9e-03 N/m. The +l/-l sum is an azimuthal standing pattern (cos(l phi)) with a nodal plane through the axis; it confines along one transverse direction only. A single vortex confines radially at its on-axis null. Both are weaker and more complex than the plain standing-wave node at the same pressure, so DOUBLE-HELIX stays an EXTENSION (song layer + optional), not a science-layer secondary.

**EVOLVE-SEARCH result.** The hand design (top and bottom arrays in antiphase, i.e. a still point at the core) is already optimal: the best evolved phases gain x1.0003, and vortex seeds l=1 and l=2 end weaker. See `evolve/EVOLVE-SEARCH.md`.

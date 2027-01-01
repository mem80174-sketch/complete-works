# — allocation (SC outside, semi/silver inside, lasers) and path-drive sim

PRIVATE. NOT A FILING. 100% the project. review is not a co-inventor.
No invented ev. No over-unity. Headlines unchanged.

Self-tests: **PASS** (13 passed, 0 failed).

## Design allocation

- Outside the energy door: Superconductor buses/lines (#24 / #25 / #13 SC-bus option). Zero DC I2R in the cold conductor; cooling work counts; not new energy. Type-correct for moving real watts at the outside / supply side of the energy door, in amounts choice open, with hard/easy supply notes already on record (NbTi easier but colder plant; REBCO warmer but pricier; iron-based M7-class less mature).
- Inside the door: Semiconductor and silver or copper or combos for fine, low-power, high-density signal and heat control (#13 / #32 / #122). Silver has slightly lower resistivity than copper (~1.59e-8 vs ~1.68e-8 ohm-m at ~20 C) but is costlier; aluminum is the lighter same-R floor; doping and the injecting ideas can tune semiconductors. Tiers and supply notes already on record. Not new energy.
- Links: Lasers, pinhole I/O, and prisms (#155 / #7 / #10) for the links. Public and the optical bounds already on record; the pJ/bit still needs_measurement. Prisms used to steer also belong to the path-drive idea; they add loss.

Allocating SC outside and semi/silver inside does not manufacture missing watts and does not close 1.875 vs 2.8 without a measured usable-watt close.

## Path-drive (angled guides / prisms + push-pull) vs a passive loop

On paper, angled guides or prisms that steer traffic, plus an active push-pull that drives items forward, can raise useful path throughput versus a passive loop that stalls or recycles to the start. Useful throughput is modeled as T = C * u * (1-r), with r cut by steering and idle filled (in part) by the drive, and T never above capacity C. That is a direction, not a measured close of 1.167. Steer and drive cost energy (prisms also add optical loss if the path is light). Net energy help cannot exceed avoided recycle energy minus steer and drive energy (same honesty as #156). If the path is already full of useful traffic and nothing is recycling, this does not raise throughput and the drive is a cost. Syldrun can schedule the push-pull; controller energy is a cost; hardware still sets the ceiling.

**Does this touch 1.167 on paper?** No. It points a direction for how the road could work better (less recycle, less stall). It does not change the on-record leftover 1.167 and must not be reported as a headline move. A measured unique-worst leftover path result would be required before 1.167 could move.

Formula: T = C * u * (1-r); r1 = r * (1-steer); u1 = min(1, u0 + (1-u0)*drive_fill); net energy <= avoided recycle minus steer and drive energy.

Illustrations (C=1, scenarios, not the measurements):

- mid_stall_and_recycle: u0=0.5, r0=0.5, steer=0.5, drive_fill=0.5 → T0=0.250, T1=0.562, ratio=2.25.
- perfect_steer_no_drive: u0=0.5, r0=0.5, steer=1.0, drive_fill=0.0 → T0=0.250, T1=0.500, ratio=2.0.
- drive_only_fills_idle: u0=0.5, r0=0.5, steer=0.0, drive_fill=1.0 → T0=0.250, T1=0.500, ratio=2.0.
- already_full_no_recycle: u0=1.0, r0=0.0, steer=0.5, drive_fill=0.5 → T0=1.000, T1=1.000, ratio=1.0.
- full_but_still_recycling: u0=1.0, r0=0.5, steer=0.5, drive_fill=0.5 → T0=0.500, T1=0.750, ratio=1.5.
- bad_passive_loop: u0=0.2, r0=0.8, steer=0.5, drive_fill=0.5 → T0=0.040, T1=0.360, ratio=9.000000000000002.
- idle_but_no_recycle: u0=0.5, r0=0.0, steer=0.5, drive_fill=0.5 → T0=0.500, T1=0.750, ratio=1.5.

Mid example: a half-used loop that recycles half its traffic (T0=0.25 of capacity) can rise to T1=0.5625 of capacity if steering cuts recycle in half and the drive fills half the idle — a direction, not a measured 1.167 close. Mid numbers in this run: T0=0.25, T1=0.5625.

Already-full, no-recycle path: T1=T0=1.0 (no throughput gain; drive is a cost).

Energy illustrations (per useful item, relative units):

- avoided 0.25, steer 0.05, drive 0.10 → net 0.10 (net help in this scenario).
- avoided 0.25, steer 0.05, drive 0.40 → net -0.20 (net cost)
- avoided 0.00, steer 0.05, drive 0.10 → net -0.15 (net cost)

Needs measurement: the recycle or misroute fraction r, stall/idle u, and path capacity C on the unique-worst leftover path. Steer effectiveness of the angled guides / prisms (how much r actually falls) and their insertion loss or energy. Push-pull drive: speed or utilization gain versus drive energy and any added congestion. Re-measure the adopted unique-worst leftover path result (still 1.167 on record).

: Wait for now — logged as a process hold, not a new invention row.

Nothing filed.

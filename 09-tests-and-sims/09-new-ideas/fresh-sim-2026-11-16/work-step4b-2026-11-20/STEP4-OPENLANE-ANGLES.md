# — one wide-open lane vs many narrow lanes, and angles vs prisms (no split)

PRIVATE. NOT A FILING. 100% the project. review is not a co-inventor.
No invented ev. No over-unity. Headlines unchanged.

Self-tests: **PASS** (13 passed, 0 failed).

## (a) One giant open lane vs many narrow lanes (HOPENLANE1)

Wider can give more raw capacity (more usable aperture or more modes / traffic). Thinner isolated lanes can stay closer to low-dispersion, higher bandwidth-distance behavior, which is the honest sense of 'thinner is faster'. But 'lower speed means more energy loss to the next place' is not a general law of a linear guide: attenuation is primarily a function of length and the loss coefficient, not transit time. Where slower can still cost useful energy is modal dispersion / ISI (more energy per useful bit, or a lower useful rate) or time-dependent dwell leakage. Those are needs_measurement, not assumed closes.

A single giant open lane can carry more than one thin lane, and it can beat a many-lane array of the same total aperture when divider-wall waste or wall absorption dominates. It can lose to many thin isolated lanes when modal dispersion, mixing, or lack of isolation in the open lane dominates. So this is a real trade, not an automatic win. Adding some fast thin lanes plus a wide open lane is a hybrid that keeps both sides of the trade. HPATHDRV1 angled drive still applies on whatever lane geometry is chosen. Always under 100%. This POINTS A DIRECTION only.

**Does this touch 1.167 on paper?** No. It points a direction for how the road could be laid out (open lane, or open plus some fast lanes). It does not change the on-record leftover 1.167 and must not be reported as a headline move. A measured unique-worst leftover path result would be required before 1.167 could move.

Illustrations (same total aperture = 1, scenarios, not the measurements):

- eight_narrow_with_walls_low_dispersion: n=8, wall_frac=0.2, disp=0.05 → useful=0.76.
- one_open_lane_higher_dispersion: n=1, wall_frac=0.0, disp=0.3 → useful=0.7.
- eight_narrow_heavy_wall_waste: n=8, wall_frac=0.35, disp=0.05 → useful=0.6175.
- one_open_lane_moderate_dispersion: n=1, wall_frac=0.0, disp=0.15 → useful=0.85.
- one_open_lane_if_dispersion_stays_low: n=1, wall_frac=0.0, disp=0.05 → useful=0.95.
- hybrid_open_plus_some_fast: n=1 open + 4 thin, wall_frac=0.05, disp=mixed → useful=0.7625.

Low-wall case: eight narrow lanes useful=0.76000 can beat a more-dispersive open lane useful=0.70000.
Heavy-wall case: a moderate-dispersion open lane useful=0.85000 can beat a wall-heavy narrow array useful=0.61750.
The trade is not automatic. A hybrid (open plus some fast thin lanes) keeps both sides.

Needs measurement: the useful throughput, delay or dispersion, and energy per useful item for many narrow isolated lanes vs one open lane of the same total aperture, including wall waste. A hybrid (open plus some fast thin lanes) on the unique-worst leftover path (still 1.167 on record).

## (b) Angles default, prism only when splitting (HANGLE1)

When color or wavelength split is not being used, a prism is the wrong default steering tool: a transmissive prism adds at least two surface losses plus bulk and unused dispersion. A plain angled reflector, guide, or TIR facet steers without that extra transmissive path, and in public optics that usually means lower insertion loss. So 'angles default, prism only when splitting' is type-correct. If split is needed, a prism (or grating) is the right tool and that cost is paid for a reason. Putting the laser — and a prism only if splitting — after the angle-steer / at the start of the open lane can avoid sending the beam through unused prism stages on the long run (fewer elements, less insertion loss). That does not cancel wide-lane dispersion: the lane still sets group delay and spreading, so 'because it's already fast ' should not be overclaimed. Adding some fast lanes is the honest complement.

**Do angles-only genuinely cut loss vs prisms when no color-split is used?** Yes, in public optics, for steering-only (no color-split). Uncoated n=1.5 two-surface prism transmission is 0.9216 at this Fresnel illustration; even a mid illustration metal or dielectric angle reflector is higher. the coatings, angle, scatter, and wavelength still need_measurement. This loss cut is a direction only and does not move 1.167.

Public Fresnel illustration: n=1.5, one-face R=0.04000000000000001, uncoated two-face T=0.9216.

Insertion-loss illustrations (not the coatings):

- uncoated_glass_prism_n1.5_two_surfaces (prism): eta=0.9216. Public Fresnel at normal incidence, n=1.5, two surfaces, no bulk loss. R=0.04 per face.
- AR_coated_prism_1pct_per_face_illustration (prism): eta=0.9801. Illustration of a better prism (1% residual per face, two faces). Still two surfaces plus any bulk/scatter not counted here.
- al_metal_angle_reflector_illustration (angle): eta=0.9000. Order-of-magnitude public bare-aluminum visible reflectance illustration, not a the coating.
- ag_or_enhanced_metal_angle_reflector_illustration (angle): eta=0.9700. Order-of-magnitude public enhanced silver / protected-metal illustration, not a the coating.
- dielectric_mirror_or_clean_TIR_facet_illustration (angle): eta=0.9950. Order-of-magnitude public high-reflector or clean TIR facet illustration; scatter and coating still need_measurement.

Needs measurement: the insertion loss of angled guides / reflectors / TIR facets vs the prisms at the working wavelength, with and without color-split. Placement: laser (and prism only if splitting) after the steer/open-lane section vs before, including coupling into the open lane and any fast lanes.

Nothing filed.

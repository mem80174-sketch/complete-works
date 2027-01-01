# — solid structures vs optical cables, and camera/pixel tech along the path

PRIVATE. NOT A FILING. 100% the project. review is not a co-inventor.
No invented ev. No over-unity. Headlines unchanged.
All numbers below are public order-of-magnitude illustrations, not the measurements.

Self-tests: **PASS** (13 passed, 0 failed).

## (a) Solid integrated waveguide vs fiber cable (HSOLIDWG1)

A solid structure here means an integrated or planar waveguide, or a free-space-in-solid light path, versus a flexible optical-fiber cable. Solid can work better on short, dense, on-package or dock runs when it avoids repeated fiber connectors and chip-to-fiber couplings, or when a lower-loss solid (polymer or glass PLC class) over a short length beats the connector stack a jumper would pay. It does not automatically beat a short fiber jumper: a mid silicon-strip centimeter can still lose to a two-connector fiber jumper, because dB/cm adds up even over 1 cm. Fiber still wins for long low-loss runs. Silica SMF at ~0.2 dB/km is orders of magnitude lower per unit length than typical integrated or board waveguides, so at meters to kilometers the cable is the type-correct medium. Per-unit-length loss and coupling depend on material and fab and need_measurement. Always under 100%. Keep tiers and hard/easy supply notes: silica fiber is the mature long-reach option; polymer/glass PLC is a mid board-scale option; Si/SiN PICs are denser and fab-heavier for short reach. This POINTS A DIRECTION only.

**When can solid beat fiber?** Short, dense, on-package or dock paths that stay in the solid and avoid chip-to-fiber hops, or short board paths in a lower-loss solid whose length loss is less than the fiber connector/coupling stack.

**When does fiber still win?** Any long run (meters+), and also short jumpers when the solid's dB/cm over that length exceeds two modest connectors — typical of mid silicon-strip centimeters versus a simple fiber jumper.

**Does this touch 1.167 on paper?** No. Layout and medium choice can cut coupling or length loss on paper, but this does not change the on-record leftover 1.167 and must not be reported as a headline move.

Illustration cases (dB and linear eta):

- fiber_1cm_two_connectors: L=0.01 m, 0.6000 dB, eta=0.870963. Short fiber jumper with two modest connectors. Propagation is negligible; connectors dominate.
- polymer_1cm_monolithic: L=0.01 m, 0.1000 dB, eta=0.977237. 1 cm already inside a solid polymer/glass structure; no mid-run fiber connectors.
- silicon_1cm_monolithic: L=0.01 m, 2.0000 dB, eta=0.630957. 1 cm already inside a Si waveguide; no mid-run fiber connectors. Still pays the dB/cm.
- fiber_1cm_offchip_then_jumper: L=0.01 m, 4.6000 dB, eta=0.346737. If the path must leave a PIC, travel a 1 cm jumper, and re-enter: two chip-to-fiber couplings plus connectors (illustrated as 2.3 dB per end).
- silicon_1cm_stays_on_package: L=0.01 m, 2.0000 dB, eta=0.630957. Same 1 cm stays in the solid on-package path, avoiding those chip-to-fiber hops.
- fiber_10cm_two_connectors: L=0.1 m, 0.6000 dB, eta=0.87096. 10 cm fiber jumper, two connectors.
- polymer_10cm_monolithic: L=0.1 m, 1.0000 dB, eta=0.794328. 10 cm solid polymer/glass, no mid connectors.
- silicon_10cm_monolithic: L=0.1 m, 20.0000 dB, eta=0.01. 10 cm Si strip — dB/cm starts to hurt.
- fiber_10m_two_connectors: L=10.0 m, 0.6020 dB, eta=0.870563. 10 m silica fiber, two connectors. Propagation still tiny.
- polymer_10m_monolithic: L=10.0 m, 100.0000 dB, eta=0. 10 m of mid polymer/glass — length loss dominates badly.
- silicon_10m_monolithic: L=10.0 m, 2000.0000 dB, eta=0. 10 m of Si strip — not a usable long-run medium in this band.

1 cm: polymer solid 0.10 dB beats a two-connector fiber jumper 0.60 dB; mid Si strip 2.00 dB loses to that same jumper. But if the fiber path must leave a PIC and re-enter (4.60 dB in this chip-to-fiber stack), staying in the 1 cm Si solid (2.00 dB) can win.
10 m: silica fiber 0.6020 dB beats mid polymer 100.0 dB and mid Si 2000.0 dB by a wide margin.

Needs measurement: the insertion and coupling loss for solid waveguides or free-space-in-solid versus fiber cables at the working length and wavelength, including every hop. Which sections of the path are short-reach docks versus long cable runs.

## (b) Camera / pixel  (HCAMPATH1)

Camera or pixel-sensor , is a sensing and read-out option, not a way to make new bits or watts. As a MONITOR or tap, it can watch alignment, health, and many channels at once, including free-space detection without a fiber connector, and can feed Syldrun. A tap always takes some already-supplied path power (main path keeps 1 minus the tap). As an actual DATA-LINK detector, a pixel array can read many spatial channels in parallel at short reach, with or without fiber. That parallelism is real, but public camera and CMOS-sensor rates are typically much slower than dedicated telecom photodiodes, so it is usually not a faster replacement for a max-rate single link. Readout energy, fill-factor, noise, and collection efficiency count. Always under 100%.

Direction: useful as a monitor / alignment / health layer, and as a possible short-reach parallel detector, with or without cables. It does not manufacture bits or watts, and a tap taxes the main path. This POINTS A DIRECTION only and does not move 1.167.

**Does this touch 1.167 on paper?** No. Monitoring or a slower parallel detector does not close or move the adopted leftover path cap of 1.167.

Monitor-tap illustrations (5% tap, not a the tap):

- tap_on_fiber_1cm: eta 0.8710 → 0.8274 after a 5% tap.
- tap_on_polymer_1cm: eta 0.9772 → 0.9284 after a 5% tap.

Parallel-read rate illustrations (relative units, not the):

- one_telecom_PD_illustration: channels=1, rate_rel=1000.0, throughput_rel=1000.0. Dedicated high-speed detector as a rate reference (relative units).
- camera_16_pixels_illustration: channels=16, rate_rel=1.0, throughput_rel=16.0. 16-pixel parallel read at a much lower per-channel rate. Parallelism helps many moderate-rate channels or a monitor, not a max-rate single link.
- camera_256_pixels_illustration: channels=256, rate_rel=1.0, throughput_rel=256.0. More spatial channels raise aggregate only if each pixel is actually carrying useful traffic at that rate. Collection, fill-factor, noise, and readout energy still count.

Needs measurement: the tap fraction, main-path penalty, and the actual alignment or health benefit to Syldrun. the per-channel rate, aggregate throughput, energy per useful bit, and SNR of a path-side pixel/camera array versus dedicated detectors, with and without cable.

Tied to existing camera/pixel work, including SYLDRUN-CAM-PIXEL-PRINCIPLES--2026-11-21.md, and rows #111 / #112 / #113 / #126.

Nothing filed.

CONFIDENTIAL - TRADE SECRET OF the project

# HONEST TRADE-OFFS, FRICTION MAP AND OPEN NOTES - SYLDRUN 5 NEW LAYERS

PRIVATE. Sole inventor the project. Never into any packet, safe summary or public file. No claim text. Not legal advice; counsel confirms. Nothing filed, signed, paid, sent or posted. Written (America/Los_Angeles), asked in /. Labels: [PUBLISHED] source figure as printed, [DERIVED] math on published figures, [MODELED] generic model output, [ASSUMED] placeholder input. Every score here is a [MODELED] pointer, never a measured catch rate. Syldrun has never been red-teamed. Code: sims/syldrun_5layer_stress.py; every number is in sims/SYLDRUN_5LAYER_STRESS.json.

These are engineering costs and open questions only. No fixes are proposed here; the inventive answers stay the.

## 1. False-positive friction
### Mandatory 2-way verification on every action (L1) [MODELED, inputs ASSUMED]
Minutes per day spent verifying:
| Actions per day | 2 s each | 5 s each | 10 s each |
|---|---|---|---|
| 50 | 1.66667 | 4.16667 | 8.33333 |
| 200 | 6.66667 | 16.6667 | 33.3333 |
| 1000 | 33.3333 | 83.3333 | 166.667 |
Trade-off: verify-everything is the strongest K1 piece, but at machine-speed action counts (scripts, services, agents) per-action human checks stop scaling; how simple actions are tiered vs upper-tier actions decides the user-experience latency. The loud alarm and quorum add people-time on top.

### 1-bit lockdown false positives (L4) [MODELED, inputs ASSUMED]
False lockdowns per day = bits per day x per-bit false-alarm chance:
| Link | per-bit 1e-9 | 1e-12 | 1e-15 |
|---|---|---|---|
| 1 Mbit/s | 86.4 | 0.0864 | 8.64e-05 |
| 100 Mbit/s | 8640 | 8.64 | 0.00864 |
| 1 Gbit/s | 86400 | 86.4 | 0.0864 |
| 10 Gbit/s | 864000 | 864 | 0.864 |
Trade-off: project chose to accept conservative false positives over missed leaks. At gigabit rates the per-bit false-alarm chance has to be extremely small (around 1e-15 for under one lockdown a day at 10 Gbit/s), or lockdowns become a self-inflicted outage, and a lockdown that an attacker can trigger on purpose turns into the same DoS lever L5 was built to avoid. How bits are grouped before a lockdown fires is the tuning knob project already left open ("tunable later").

## 2. Day-one bootstrap (L3, open since Dec 10)
- The very first personal confirmation device has to be trusted before any Syldrun exists to vouch for it. Everything L3 checks later leans on that first device and on the tag registry behind the barcodes / QR codes.
- the own answer so far: build it in the vault chain of custody, with watchers, blind crews and compartmentalization; the open note is how the owner confirms the first unit is genuine when on record no prior trusted device to compare against.
- A sleeper part that behaves during quarantine and wakes later stays the hardest K3 case; quarantine time is finite and a patient sleeper can outwait it. K3 remains the weakest class in every model row.

## 3. Cloud-temp latency and 1-bit log scaling
### Added time from cloud-temp staging (L2) [MODELED, inputs ASSUMED]
Seconds per day added:
| Added per action | 200 actions | 1000 | 10000 |
|---|---|---|---|
| 5 ms | 1 | 5 | 50 |
| 20 ms | 4 | 20 | 200 |
| 50 ms | 10 | 50 | 500 |
| 150 ms | 30 | 150 | 1500 |
Total time is small for people; the real cost is per-action delay for interactive or real-time work (control loops, trading, games, calls) and the air-gap transfer steps, which are not modeled here. Rolling memory also grows with every session kept.

### Storage for the isolated 1-bit log (L4) [MODELED, tag size ASSUMED; decimal TB per day]
| Link | 1 tag bit per bit | 8 | 32 |
|---|---|---|---|
| 1 Mbit/s | 0.0108 | 0.0864 | 0.3456 |
| 100 Mbit/s | 1.08 | 8.64 | 34.56 |
| 1 Gbit/s | 10.8 | 86.4 | 345.6 |
| 10 Gbit/s | 108 | 864 | 3456 |
Trade-off: marking every single bit across every door and trace at full link speed is a storage and bandwidth load of its own; because the sorter runs completely apart, it also needs its own hardware path that keeps up with the link without sharing it.

## 4. Other honest notes
- Jail flood: the jail keeps the live system up per session, but if an attacker can force many sessions into jail at once on a small system, the effect approaches a shutoff (10 of 10 sessions = 1.0 of service in the model).
- Release check: "verified clean" release is a decision point an attacker with valid credentials will aim at (see L1 x L5 in the independence matrix).
- Chaos everywhere: one shared entropy source would correlate every layer at once; L4 also has to tell chaos apart from an attack, which means some knowledge of the chaos schedule lives next to the logs.
- Biometric and blood tiers bring privacy, consent and medical-handling rules that belong to counsel, not math.
- Surprise checks every few years barely touch a 14-day dwell (0.0189954 at a 2-year cadence [DERIVED]); daily checks and rolling memory carry that window.

## 5. What math alone cannot settle (needs real red-team or hardware prototype work)
1. Real detect chances per layer (every 0.3 / 0.5 / 0.7 here is a placeholder): needs a red team running the five classes against a built prototype.
2. Real inter-layer rho: needs fault-injection and shared-dependency testing on the actual hosts, devices, clocks and entropy sources.
3. Sensor floor for power / heat flicker detection: needs bench measurement of noise vs the smallest real leak signal.
4. 1-bit sorter false-alarm rate at real link speeds and its storage path: needs a hardware prototype on live traffic.
5. Guard-bot intercept time vs the 22 s hand-off: needs timed live drills.
6. Sandbox / jail escape resistance and cloud-temp host isolation: needs penetration testing.
7. Sleeper-chip detection through quarantine: needs implanted test parts (a known-bad sample program) run through the L3 chain.
8. Human factors: verification fatigue, alarm fatigue, crew rotation logistics, collusion attempts by staged insiders.

## Leftovers to watch
- K5 baseline weights are new and [ASSUMED]; K1 to K4 baselines reuse the earlier weights.
- The exponential hand-off shape around the 22 s median is [ASSUMED]; the real spread is not published in what we hold.
- Copula results at rho 0 differ from the exact product by Monte Carlo noise (for example K1 after: 0.00343 copula vs 0.00351959 exact).

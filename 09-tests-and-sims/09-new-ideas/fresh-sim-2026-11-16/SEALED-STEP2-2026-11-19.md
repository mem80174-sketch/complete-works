# SEALED - STEP 2 - optional-engineering items (2026-11-19)

Everything below came from the analysis (not from the words) during step 2. They are marked so they are not mistaken for the ideas. the own requirements are in WORDS-MASTER.txt and the idea file.

Guard and counters (code in s2_guard.py): HardenedDmz (frozen DMZ, refuses replacement); checked_resolve (agree-twice name resolution); safe_open_session; capped_shadow (size and time caps on shadow commands); safe_veins and safe_lookup (bounds on vein branching and lookups); safe_check_setup and safe_unlock (strict setup validation and expiry-clock rules); the w2 wrapper.
Containment world: the corroboration rule (>= N independent marks before a gate pulls); the reroute-and-revet knob; the plausibility gate; the reroute hops; parallel-world mechanics (hop probability, decoy suspicion, clearing assumptions); failover parameters (repair time, fencing); learning rate and know curve; stress case.
Marks: the marks prototype with 8 kinds (tag, hash, canary, watermark, honeyfield, provenance, timenonce, shadow) - the instruction was "mark in as many ways as possible"; the choice of these eight is the optional.
Compute: layouts C0-C5; cross-talk channel test; monitor-priority variant (C5); the lease-and-fencing failover prototype; dead-man-switch threat.
Resources: the isolation model (P, RHO, BLAST, SHARE, GAP, OPEN, SW tables) and configurations R0-R7.
Update dimension: the design details (HMAC-pinned vendor key, separate dimension / entry-point / box keys, clearance token, entry stamp, replay nonces, accelerated-clock dry-run with horizon, soft anomaly flags); the box's content-based update recognition; direct-to-box refusal.
RNG: SecureRng / SeededRng / FixedRng classes, the statistical self-tests, the fail-closed gate, the Mersenne Twister recovery demonstration.
Knowledge pack: the grade scheme (G2/G1/G0), source choice and every module (numerics, optimizer, statistics, cost, licensing); modules with no measured benefit are kept but not wired.
Framework: outcome classes (blocked, safe-error, passed, LEAK, exposed, fp), ATT&CK / CAPEC / CWE / OWASP tagging, placement tests and the overhead measurement method, redundancy ablation.
Items that are the but implemented with optional choices: nested depth values (1-8), shadow timeout grid, erase option implementations (E0-E5).

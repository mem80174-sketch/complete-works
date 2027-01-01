# STEP4 — deeper prior-art review (step 3), through 

**As of:**, America/Los_Angeles.  
**Source words:** ("?"), plus typo-accurate process messages – and –.  
**Inventorship:** 100% the project. review is not a co-inventor.  
**This is not a legal opinion, a patentability opinion, a freedom-to-operate opinion, or a clearance.** It is a free, deeper knockout / landscape review only. A later professional search, and a USPTO Patent Public Search (PPUBS) session this environment still could not complete, can still find closer art. **"Not found this pass" does not mean "clear."**

## Hard rules honored

- NOTHING was filed, paid, commissioned, or sent.
- Public queries used **generic / public-physics terms only**. No claim text, no secret recipes, and no nuclear details were put into any public search.
- Trade secrets and nuclear stayed as private pointers only (zero public queries).
- Scope: all open, public, non-secret inventions **through ** (including HNEWOUTDR1). Yes — that is "up to this part too."
- Headlines are unchanged. This review does not move or close energy door 1.875 vs 2.8, path cap 1.167, or store-feed 1.198 / generous 1.258.

## What "best" was this pass

Continue and deepen **step 3** (prior-art review of the closest hits), with special focus on the most promising DISTINCT item from the 16 Nov 2026 and passes: **frequent-value-on-the-shorter-path + hold-until-change lane gating** (and, if kept, **change-count as an activity signal**). Formal drawings (step 4) stay planned, not drawn, until the owner sees this review and says go. The paid add-on stays queued, not paid.

Carry-forward baselines (not replaced):
- `09-tests-and-sims/09-new-ideas/searches/PRIOR-ART-AND-TM-2026-11-16.md`
- `STEP4--FREE-PRIOR-PATENT-SEARCH-LOG.md`

---

## Special focus: short-path + hold-until-change (and change-count)

### Verdict (honest)

**Not clear.** This deeper pass still did **not** find a public patent that teaches the specific **combination**:
1. encoding a classical 0/1 (or similar data value) by sending the **more frequent value on the shorter, lower-loss path**, especially on a processor-to-store / processor-to-memory package lane, **plus**
2. a hold latch that **holds the last value and gates the lane light off until the value changes**, **plus** (if kept)
3. using a **latch-change count as an activity signal** for power or cooling.

Each of those pieces, **standing alone**, has public art (High or Medium). The **combination as such** remains **Lower on this pass / not found**. That is a distinguish target for later claims and for Package B figures, if go is given. It is **not** a clearance, not a measured leftover close, and not a finding that a later search cannot uncover closer combination art.

### Deeper reads on the closest pieces

**A. Unequal path lengths, or "shorter route," standing alone — public / crowded; not the the combination.**

- **US8068743B2** (LightTime; expired, still prior art): short and long optical waveguides used to define **timing / pulse recombination**, not to assign a more frequent classical data value to the shorter, lower-loss path. Carry-forward from 16 Nov. Risk to "two different path lengths" standing alone: **High**. Risk to frequent-value-on-short-path encoding: still **not established by this reference**.
- **US12019354B2** (time-bin qubit converter): delay-path / dual-rail encoding in a **quantum time-bin** setting. Not confirmed as classical frequent-value-on-short-path package-lane encoding.
- **US12554172B2**, "Raster multiplexing in photonic circuits" (granted 17 Feb 2026): **quantum dual-rail** encoding (which waveguide holds the photon is logical 0 vs 1). That is path-as-bit in a quantum sense, not "the more frequent classical value takes the shorter, lower-loss path."
- **US9225614B2**, "Service and application layer optimization using variable rate optical transmission" (Google): the application layer maps **high-priority / high-value packets** to higher-quality optical lanes and lower-priority traffic to lower-quality lanes; shorter links can have higher capacity / lower cost per bit. This is **QoS / priority / application mapping** onto better or shorter links, **not** encoding a bit value by path length, and not a package hold-latch. **Medium** nearby for "better traffic on the better/shorter lane." **Does not, on the record opened, teach** frequent-value-on-the-shorter-path as a 0/1 lane encoding.
- **US20250094093A1 / US12585411B2** (Apple, "Optics-Based Distributed Unified Memory System"; application published 20 Mar 2025, grant recorded 24 Mar 2026 on the Google Patents record opened tonight). Opened more deeply this pass. It teaches optically attached memory packages, a cache next to memory controllers, and an optical interconnect fabric with **at least two networks having heterogeneous operational characteristics**, including (on the specification language opened) a **shorter route for a first network** than for a second, and a relaxed-ordered network. That is **two fabrics with different route lengths / ordering for memory vs other traffic**. It is a priority review item for store-adjacent optical memory and for "a shorter route" standing alone (**High-Medium** on those standalone elements). It does **not**, on the portions opened, teach frequent-value-on-the-shorter-path bit encoding, hold-until-change lane gating, or a latch-change count as an activity signal.

**B. Hold / latch / gate the light off, standing alone — public / crowded; not the the combination.**

- **US7787719B1** (Sandia optical data latch): optical latch as a device. **High** standalone (16 Nov, confirmed).
- **US4964687**, **US7126731**, **US7848601**, **US7953307**, **US8363990**: further optical / set-reset latches. **High** standalone (confirmed).
- **US4497068A** (Eaton; expired): opened more deeply tonight. It transmits **only the transitions** of the data; pulse **width** (T1 vs T2) indicates a transition to logic 1 or logic 0; a receiver reconstitutes the level. This is **transition-only optical transmission**, **Medium** for "fire only on a change" standing alone. It is **not** a hold latch that keeps the last value on a package lane and gates that lane's light off until the stored value changes, and it does not assign the frequent value to a shorter path.
- Idle / no-traffic / unplugged **laser-off** in optical links is public: **US8532495B2**, **US8712236B2**, EcoLaser / LaC scholarly work (16 Nov Group H); plus tonight **US20130129359A1** (disable transmission when data are absent / idle), **US10320487B2** (standby, laser disabled when no connection), **US20170279593A1 / US10171168B2** (disable laser and other transceiver parts when no traffic). **High / Medium** for idle-off or burst-mode laser power management standing alone. **Not found** on these records: per-lane hold-until-the-held-value-changes gating on a package data path.

**C. Change-count / activity signal for power or cooling, standing alone — public in electronics; not found as a photonic-lane latch-change driving a package coolant valve.**

- Electrical / GPU **toggle counts, latch enables, and flip-flop activity** used to estimate power and to throttle clocks or meet a power budget are public: **US8060765B1**, **US12355429B2**, **US12099392**, **US11137815**, **US10909283**. **High** for activity-based power management standing alone.
- **US8107234B2**: load / hot-spot dependent coolant flow in a data center (general activity-based cooling). **High** for workload-aware cooling standing alone (with 16 Nov Group J, e.g. US20260178091A1).
- This pass still did **not** find a reference that takes a **change count from hold latches on short/long package optical lanes** and uses that count as the activity signal to drive a substrate regulator or coolant valve. That sub-combination remains **Lower on this pass / not found**, and is still **not clear**.

### Combination conclusion

The most promising DISTINCT item survives this deeper pass as **not found in the public patents opened**, with closer nearby art now on the record (Apple two-network shorter-route optical memory fabric; Google QoS-to-better/shorter-lanes; Eaton transition-only pulse-width encoding, reread; idle-off transceivers; electrical toggle-count power management). Counsel should still run the same generic queries in USPTO PPUBS and should read US12585411B2, US9225614B2, and US4497068A against any later claims. **Do not describe this combination as "clear."**

---

## Updated per-invention (family) landscape — public standalone vs the combinations that survive this pass

"Survives" here means only: this free review did not find a public teaching of that **combination as such**. It does not mean the combination is novel as a matter of law, patentable, or ready to file.

### Family 1 — Optical path, latch, memory, and package (rows #7–#11, #46–#48, later path/cookie knobs)

| Standalone element | Landscape this pass | the combination that survives as not-found (not cleared) |
|---|---|---|
| Glass interposer / glass-core optical substrate / photonic tiles | **High** public (Lightmatter, Intel, Celestial AI) | Do not claim the glass interposer standing alone. |
| Optical latch as a device | **High** public | Do not claim "an optical latch" standing alone. |
| Unequal short/long optical path lengths | **High** public for timing; **Medium** for QoS-to-shorter/better lanes (US9225614B2) and two-network shorter routes (US12585411B2) | **Frequent-value-on-the-shorter-path classical lane encoding** still not found. |
| Transition-only or idle-off optical transmission | **High / Medium** public (Eaton; idle-off transceivers; EcoLaser/LaC) | **Hold-until-change lane gating** (light off while the held value is unchanged, on a package lane) still not found as such. |
| Optical memory with photodiode readout | **High** public | the prism-stack + smart readout routing remains combination-level. |
| On-package solid waveguides vs fiber | **High** public | the all-solid-short + cookie + clear-vs-conducting roles remain combination-level. |
| Shared / backup / tray or rack lasers | **High** public (16 Nov Group I) | the combination with lane latches holding through a source switch-over still not found (16 Nov, not withdrawn). |
| **The DISTINCT combo: frequent-value-on-short-path + hold-until-change (+ change-count activity signal)** | Pieces public; **combo not found** | **Main distinguish target.** Not clear. Best current candidate for later claims / Package B figures. |

### Family 2 — Store, doors, feed, and energy door (rows #147–#150; HSTOADJ1, HMINISTO1, HFEEDDR1, HDVPOW1, HNEWOUTDR1 /)

| Standalone element | Landscape this pass | the combination that survives as not-found (not cleared) |
|---|---|---|
| Near-memory / cache next to optical interfaces | **High-Medium** public (US12585411B2 and earlier near/far memory art) | Store-next-to-path + mini-stores + feed-door in **this** model remains combination-level. Priority review: US12585411B2. |
| Wider / parallel I/O, busbars, wall or rear rack power | **High** public | the door / distribution / wall-feed arrangement remains combination-level. |
| Lower-loss connectors, contacts, feeder apertures, ordinary intake gates | **High** public (PNEWOUTDR1) | **HNEWOUTDR1** new or improved outside power-intake door/gate is a **patentable-CANDIDATE** only (prior-art + real build needed). Direction only; does not create energy; does not close 1.875 vs 2.8. |
| PV, TEG, regenerative recovery, digital efficiency | **High** public | the recapture / hybrid / Syldrun routing combo remains combination-level and still cannot over-unity. |

### Family 3 — Cooling, plumbing, packing (rows #6, #12, #13, #16–#18, #146, #151–#154)

| Standalone element | Landscape this pass | the combination that survives as not-found (not cleared) |
|---|---|---|
| Immersion, hybrid immersion, microchannel cold plates | **High** public | Do not claim immersion standing alone. |
| Gravity-assisted or passive-return coolant | **High-Medium** public | the aqueduct / water-wheel + #146 flood/empty/seal plumbing remains combination-level. |
| Honeycomb / hex packing; spherical vessels | **Medium** public | the hex-box + container-as-rack + per-component sphere housings in a shared conductive medium remains combination-level. |
| Workload-aware power and cooling | **High** public | Latch-change-count from the short/long lanes as the cooling/power signal remains not-found (see special focus). |

### Family 4 — Already-drawn PPA / NP families (rows #1–#5; NP-7 portable charging enclosure)

| Family | Landscape this pass | Note |
|---|---|---|
| NP-1 / PPA-1 service and care vehicle | Towable workshop field **High-Medium** crowded (US4516308, US4981318, US7588278, US12065005) | Existing figures; review before any later nonprovisional move. Not cleared. |
| NP-2 / PPA-2 fibre-ice / Pykrete-X module | Ice-composite art **High-Medium**, especially **US6712558** | Existing figures; review against US6712558. Not cleared. |
| NP-3 hull / sandwich shell | Not re-opened in depth tonight | Already drawn; later PPUBS / add-on. |
| NP-4 campus, NP-5 orbital, NP-6 fab park | Public campus / plant / orbital-compute backdrop is crowded | Keep figures on the arrangements. Not cleared. |
| NP-7 portable charging enclosure | Already drawn; not a leftover-card figure | Later review; not re-opened in depth tonight. |

### Family 5 — Mixed bands, new diodes / telecoms, pinhole I/O (–; rows #155–#156)

| Standalone element | Landscape this pass | the combination that survives as not-found (not cleared) |
|---|---|---|
| Radio / IR / UV / free-space optical for longer distance | **High** public (US7039265 and related) | Assignment of those public bands inside the cookie / lanes is combination-level only. Does not close the 3 leftover cards. |
| Existing photodiodes, telecoms, diodes | **High** public | **HNEWPD1** remains a patentable-CANDIDATE only, not a sim-invented or cleared device. |
| Common-aperture / small-aperture laser transceivers | **Medium** public | the pinhole-anywhere / watt-to-bit placement remains combination-level. |

### Family 6 — Function-placed materials, cookie, sectioning (HMATPLC1, HCOOKIE1, HSECTION1, HSOLIDWG1)

Public standalone: ordinary use of semiconductors, superconductors, chiplets / MCMs, solid waveguides, electrical conductors. the function-by-placement map, one-unit or sectioned cookie, and clear-waveguide vs conducting-solid roles remain combination-level, direction only, not cleared, and do not move headlines.

### Family 7 — Syldrun / keys / security (rows #33, #38–#42, #127–#144)

No public search of secret methods. High-level multi-agent / observer / deterrence ideas are a crowded software-architecture backdrop. the locked stack stays combination-level and private as to operational details. **Not cleared. No public queries of secrets.**

### Family 8 — Materials catalogs and trade secrets (rows #14, #28–#32, #35, and private pointers)

Public material classes standing alone are public. Secret recipes were **not** searched publicly and are not on this landscape as claims. Private-only conceptual pointer check remains the rule.

### Family 9 — Nuclear (row #43)

**No public drawings. No public queries.** Conceptual and private pointer only.

### Family 10 — Names and commercial tiers (rows #44–#45)

The 16 Nov 2026 name-only trademark knockout remains the baseline. Not invention figures. Not re-run tonight.

---

## Still incomplete (honest limits)

- USPTO PPUBS interactive search still was **not fully queried**.
- Not every one of the 156 rows had its own new query tonight; families were reviewed, and the DISTINCT path/latch combination was deepened with opened records.
- Some leads remain not fully opened (for example US20180286360A1, "Adaptive multibit bus for energy optimization," appearing among the Apple patent's citations; 16 Nov burst-mode and tray-aggregation leads that were already flagged).
- Scholarly literature beyond the already-logged EcoLaser / LaC items was not exhaustively reviewed.
- A counsel-level claim chart was not written (claims stay md5-frozen; no claim text was used in queries).

Those remain natural targets for a later paid add-on, if the owner gives an explicit go after seeing drawings + prior-art results + claims.

## Confirmations

Nothing filed. Nothing paid. No add-on purchased. No illustrator commissioned. No claim text, secret recipes, or nuclear details were used as public search terms. Headlines unchanged. CARD1 and CARD2 stay open. The short-path + hold-until-change combination is **not clear**; it is **not found** as a combination on the public patents opened in this free review.

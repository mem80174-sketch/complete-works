# Preliminary prior-art and trademark searches — 16 November 2026

**Prepared:** 16 November 2026, evening, America/Los_Angeles (Pacific Time), by project-tooling for project.  
**Status:** Complete for this preliminary pass. Nothing was filed, signed up for, paid for, or downloaded. The invention was not disclosed in any public search query.

**This is not a legal opinion.** It is a free, preliminary knockout / landscape pass only. It is not a patentability, freedom-to-operate, clearance, or infringement opinion, and it is not a substitute for a professional search by a registered patent attorney or a trademark attorney. A full search can still find closer art than what is listed here. project must approve any later filing or spend.

**How this pass was limited**
- Queries used **generic technical terms only**. No product or company brand names, and no unique coined method names, were used in prior-art queries.
- Trademark checks for the two coined names were run as **name-only** searches. Those names were not combined with technical subject matter.
- If a source or record could not be opened or confirmed, it is marked **not found** or **not verified this pass**. Nothing is invented.

**Sources used, and what could not be completed**

| Source | URL | Result this pass |
|---|---|---|
| Google Patents | https://patents.google.com/ | Used as the working patent database. Individual records below were opened. |
| USPTO Patent Public Search | https://ppubs.uspto.gov/pubwebapp/ | The site loaded, but it is an interactive web app and **could not be queried** from this environment. Counsel should still run the same generic queries there. Google Patents indexes USPTO publications and grants; it is not a substitute for a PPUBS session. |
| Free scholarly sources | publisher / DOI pages; abstracts only | EcoLaser (and the related LaC paper) identified from public bibliographic pages. PDFs were not downloaded. |
| USPTO Trademark Search | https://tmsearch.uspto.gov/ | Landing page opened. It is an interactive, WAF-protected app and **was not fully queried**. project or counsel should run the exact and similar searches there before any filing (about five minutes per name). See https://tmsearch.uspto.gov/search/search-information |
| USPTO TSDR | https://tsdr.uspto.gov/ | Linked for the one close mark that was found on a public USPTO mirror. |
| Trademarkia (public USPTO mirror) | https://www.trademarkia.com/ | Exact-word and close-name searches were opened and are reported below. This is a mirror, not the official USPTO search. |
| WIPO Global Brand Database | https://branddb.wipo.int/branddb | The site is an interactive app and **was not fully queried**. No web-indexed WIPO record for either exact name was found. Counsel should still search Brand DB. |
| CA Secretary of State BizFile | https://bizfileonline.sos.ca.gov/search/business | The official search is an interactive app (bot-protected) and **was not fully queried**. No web-indexed California entity for either exact name was found. project or counsel should run the official search before forming an LLC. |
| General web search | — | Name-only searches for the two coined names and close spellings. |
| USPTO Law School Clinic page | https://www.uspto.gov/learning-and-resources/ip-policy/public-information-about-practitioners/law-school-clinic-1 | Opened. |
| USPTO Trademark Assistance Center | https://www.uspto.gov/learning-and-resources/support-centers/trademark-assistance-center | Opened. |
| CA SOS LLC forms and fees | https://www.sos.ca.gov/business-programs/business-entities/forms/limited-liability-companies-california-domestic | Opened. |
| CA FTB LLC tax pages | https://www.ftb.ca.gov/file/business/types/limited-liability-company/index.html and https://www.ftb.ca.gov/forms/whats-new.html | Opened. Last updated on the What's New page: 28 August 2026. |

---

## A. Prior art — claim groups G, H, I, and J

Claim groups are taken from the private draft in `09-tests-and-sims/09-new-ideas/prism-concept/base-v6/BASE-v6.md` §7 (suggestions only, for counsel). The searches used plain technical terms for the methods in those groups, not draft claim language and not brand or coined method names.

**Generic query families used (plain language):**
- optical path length / short path / long path encoding of a data bit
- optical or photonic latch; laser gated or pulsed only on a change or transition
- activity or workload signal driving power, cooling, energy storage, grid draw, optical routing, or job placement
- glass-core interposer or substrate with silicon photonic tiles or waveguides, including between a processor and stacked memory
- shared or redundant laser source for a server tray, shelf, chassis, or rack, including backup switching

Risk ratings below are preliminary and qualitative: **High** = the element, standing alone, is crowded or has very close structural art; **Medium** = nearby art exists but is distinguishable on the facts opened here; **Lower** = this pass did not find a reference that teaches the combination as drafted. "Lower" does not mean "clear."

### Group G — package substrate / interposer

Draft hooks: value-dependent short and long optical paths between a processor site and memory sites, with the more frequent value on the shorter path (G1); paths that continue into an endpoint tile and end at a hold latch, preferably at separate set and reset inputs with no optical re-merge (G2/G2a); a hold latch that holds the last value, with the lane's light gated off while the latch holds (G3); latch-placement options including a hub tile that counts changes and drives a substrate regulator and/or a coolant valve (G4); substrate options including a glass core with through-glass vias, glass waveguides, and silicon photonic tiles (G5(a), preferred).

#### Closest references opened this pass

**G-1. US20240353614A1**, "Optical communication substrate using glass interposer," Lightmatter, Inc., filed 18 April 2024, published 24 October 2024, pending (as of the Google Patents record: notice of allowance mailed 2 July 2026).  
https://patents.google.com/patent/US20240353614A1/en  
- **Overlaps:** A glass interposer used as an optical communication substrate. Multiple smaller photonic integrated circuits (tiles) are connected by the glass interposer rather than one large PIC, specifically to improve yield. Waveguides / couplers on the glass; pick-and-place of known-good photonic reticles. This is very close to draft G5(a) as a packaging structure.  
- **Does not overlap (on the record opened):** Value-dependent short/long-path encoding; a hold latch that gates lane light off until the value changes; using a latch-change count as an activity signal for power or cooling.  
- **Risk to G5(a) standing alone: High.** Risk to G1–G3: not established by this reference alone.

**G-2. US20240176070A1**, "Photonic integrated circuit packages including substrates with glass cores," Intel Corporation, filed 28 November 2022, published 30 May 2024, pending.  
https://patents.google.com/patent/US20240176070A1/en  
- **Overlaps:** A package substrate with a glass core; a photonic integrated circuit electrically coupled through dielectric/conductive pathways; an optical pathway **through the glass core** between the PIC and another optical component. Directly occupies "glass-core substrate with an optical path in the glass."  
- **Does not overlap (on the record opened):** Value-dependent short/long-path data encoding; hold-until-change lane gating; latch-change activity control; a GPU-to-HBM lane format as such.  
- **Risk to G5(a) standing alone: High.**

**G-3. US12237871B2**, "Photonic communication platform and related methods for increasing yield," Lightmatter, Inc., filed 27 March 2023, granted 25 February 2025.  
https://patents.google.com/patent/US12237871B2/en  
- **Overlaps:** A photonic interposer built from photonic tiles, with methods aimed at increasing yield. The specification discusses photonic interposers that interconnect ASICs over distances that electrical die-to-die interfaces cannot reach. Close to a large silicon / tiled photonic interposer (draft G5(b) and the "silicon light tiles" part of G5(a)).  
- **Does not overlap (on the record opened):** Value-dependent short/long paths; hold-until-change gating; latch-change power/cooling control.  
- **Risk to G5(b) and to "photonic tiles on an interposer" standing alone: High.**

**G-4. US12671504B2**, "Photonic programmable interconnect configurations," Lightmatter, Inc., filed 22 November 2023, granted 17 June 2026, published 30 June 2026.  
https://patents.google.com/patent/US12671504B2/en  
- **Overlaps:** Intra-chip communication on a **tiled photonic interposer**. An array of photonic tiles; electrical lanes in one direction and photonic lanes in the other. Directly occupies tiled photonic-interposer routing, including (from the public abstract) hybrid electrical/optical tile communication.  
- **Does not overlap (on the record opened):** Value-dependent short/long-path encoding of a bit; hold latch with laser gated off until the value changes.  
- **Risk to G5 tiled-photonic-interposer structure: High.**

**G-5. US20230296854A1 / US11835777B2**, "Optical multi-die interconnect bridge (omib)," Celestial AI Inc., filed 17 March 2023, published 21 September 2023, granted 5 December 2023 as US11835777B2.  
https://patents.google.com/patent/US20230296854A1/en  
https://patents.google.com/patent/US11835777B2/en  
- **Overlaps:** A bridging element that carries photonic paths between interconnect regions of a package, with a split photonic transceiver (part in the bridge, part in a die) and short electrical links. This is close to draft G5(c) (a light-carrying bridge in a package, CoWoS-L / OMIB class).  
- **Does not overlap (on the record opened):** Value-dependent short/long-path encoding; hold-until-change gating; latch-change activity control.  
- **Risk to G5(c) standing alone: High.**

**G-6. US8068743B2**, "System and method for precise, accurate and stable optical timing information definition," inventor James P. Siepmann, assigned to LightTime, LLC (later the Ronald H. and Jane K. Johnson Irrevocable Endowment Trust), filed 22 October 2003, granted 29 November 2011, **expired 29 November 2023** for non-payment of the maintenance fee (lapsed record dated 1 January 2024). Expired patents remain prior art.  
https://patents.google.com/patent/US8068743B2/en  
- **Overlaps:** Multiple optical waveguides of different, time-quantifiable lengths. Pulses travel the short and long paths and are recombined. This is the closest "short path and long path" patent opened here.  
- **Does not overlap:** The paths are used to define timing / frequency of a pulse train, not to encode a data value. Nothing in the opened abstract or claims assigns a more frequent data value to the shorter, lower-loss path, or uses the paths as a processor-to-memory lane.  
- **Risk to G1: Medium** for the general idea of unequal optical path lengths; **Lower** for value-dependent encoding with the frequent value on the short path.  
- Note: an earlier internal note had described this patent more loosely as a "switch between short and long paths, by timing." The specification opened this pass is a timing/frequency generator, not a data-path selector.

**G-7. US4497068A**, "Encoding system for optic data link," Eaton Corporation, filed 25 January 1982, granted 29 January 1985, **expired 31 January 1993** for non-payment.  
https://patents.google.com/patent/US4497068A/en  
- **Overlaps:** The transmitter fires an optical pulse only on a data transition (leading edge vs trailing edge). Pulse **width** (T1 vs T2) tells the receiver which transition occurred. A flip-flop at the receiver holds the reconstituted 0 or 1 until the next transition. This is genuine "send light only on change, and hold the last value" art, but the coding is pulse width, not path length.  
- **Does not overlap:** Short vs long optical paths; frequent value on the short path; a photonic latch whose state gates a package or interposer laser; use of a change count for power or cooling.  
- **Risk to G3 (hold + fire on change), as a general idea: Medium.** Risk to G1 (path-length coding): Lower.

**G-8. US7787719B1**, "Optical data latch," Sandia Corporation / National Technology & Engineering Solutions of Sandia, LLC (U.S. Department of Energy rights), filed 11 September 2009, granted 31 August 2010, 12th-year fee paid (still active on the record opened).  
https://patents.google.com/patent/US7787719B1/en  
- **Overlaps:** A bistable optical data latch (cross-coupled optical logic gates with waveguide photodetectors and electroabsorption modulators) that stores one optical bit until it is changed. Cascadable. This occupies "photonic latch that holds state until the value changes" as a device.  
- **Does not overlap:** Placement at the end of a processor-to-memory package lane; gating a lane laser off while the latch holds; using the change count as a package activity signal; value-dependent short/long paths; set and reset by two unequal-length paths that are not optically re-merged.  
- **Risk to "an optical latch" standing alone: High.** Risk to G3 as a **lane-gating and activity-signal** combination: Medium to Lower.

**G-9. US5900956A**, "Optically encoded signals," British Telecommunications PLC, granted 4 May 1999, expired-lifetime on the record opened.  
https://patents.google.com/patent/US5900956A/en  
- Opened because a search snippet suggested path-length encoding. **The actual patent is not close.** It is a method of recognizing an optically encoded binary word (for example a packet address) by a bit-wise optical AND, including in a nonlinear crystal. It is not short/long-path bit encoding and is listed so the miss is on the record.

**Search hit not fully opened this pass (flagged for counsel, not relied on):**  
US12019354B2, "Time-bin qubit converter," https://patents.google.com/patent/US12019354B2/en — public snippets describe a silicon-photonic dual-rail waveguide with a delay line that converts spatial modes into time bins (qubit conversion). That is delay-path encoding, but in a quantum time-bin setting. The specification was **not opened** this pass. Even on the snippet, it does not appear to assign a frequent classical data value to a shorter, lower-loss path in a GPU-to-memory package.

#### Group G risk and suggested narrowing

| Draft hook | Preliminary risk | Why |
|---|---|---|
| G5 glass core + Si photonic tiles + glass waveguides, standing alone | **High** | Lightmatter glass interposer + tiles (G-1, G-3, G-4) and Intel glass-core optical pathway (G-2) are close structural art. Celestial AI OMIB (G-5) is close to the bridge embodiment. |
| G5(b) one large silicon photonic interposer, standing alone | **High** | Lightmatter tiled photonic-interposer patents. |
| G3 optical hold latch, standing alone | **High** as a device (Sandia G-8). **Medium** as "fire only on a transition" (Eaton G-7). | The latch itself is known. |
| Laser / link gating by idle or link presence | **Medium** (see Group H references) | Known in optical transceivers; not, on this pass, tied to a per-lane hold-until-value-changes latch on a package base. |
| G1 value-dependent short/long paths, frequent value on the short path | **Lower on this pass** | Unequal path lengths are known for timing (G-6) and (if confirmed) time-bin conversion. Transition-only transmission is known (G-7). **Not found** in this pass: encoding a classical 0/1 by sending the more frequent value on the shorter, lower-loss path, especially on a processor-to-memory package lane. |
| G2/G2a paths into the tile, ending at separate set/reset inputs with no optical re-merge | **Lower on this pass** | Not found in the records opened. |
| G1 or G3 combined with G4(c) (latch-change count drives IVR / coolant) | **Lower on this pass** when the claims require that combination | See Group J: predictive power and cooling are known from job/workload data, not from a package-lane latch-change count. |

**Suggested narrowing (for counsel, not claim text):** Do not claim a glass-core interposer, photonic tiles, or GPU-to-HBM optical waveguides standing alone. Tie independent claims to the methods that this pass did not find in the opened art: (1) value-dependent short/long paths with the more frequent value on the shorter path; (2) a hold latch that holds the last received value and gates that lane's light off while the value is unchanged; (3) preferably the G2/G2a structure (paths continue into the endpoint tile and terminate at separate set and reset inputs, with no receive-and-re-drive stage and no optical re-merge); (4) a hub that counts latch changes and uses that count as the activity signal for a substrate regulator and/or a coolant valve. List G5(a)(b)(c) and G4(a)(b)(c) as embodiments, not as the only inventive hook.

---

### Group H — board / module

Draft hooks: off-package links that reuse the G1/G3 lane format over fibre, with idle-off when latches hold (H1); board power path and coolant manifold driven ahead of time by the latch-change signal (H2, H3).

#### Closest references opened this pass

**H-1. US8532495B2** (from US20120020675A1), "Method for energy efficient pulsing operation of transceivers of a networked device," originally Hewlett-Packard Development Company, L.P.; later Hewlett Packard Enterprise Development LP and Valtrus Innovations Ltd., filed 23 July 2010, granted 10 September 2013, **expired 10 September 2025** for non-payment (lapsed record dated 13 October 2025). Expired patents remain prior art.  
https://patents.google.com/patent/US8532495B2/en  
https://patents.google.com/patent/US20120020675A1/en  
- **Overlaps:** The laser of an optical transceiver is pulsed (on/off) when there is no valid receive energy from a link partner. When valid energy appears, the transmitter is **latched on** so the link stays up. This is laser gating plus a latch, but the latch is a **link-presence** latch, not a data-value latch.  
- **Does not overlap:** Gating by a change in the held data value; value-dependent short/long paths; using a change count to drive board power or coolant.  
- **Risk to "gate a laser when the link is idle / down": Medium to High.** Risk to H1 as drafted (G1/G3 lanes, idle-off while a value latch holds): Medium to Lower.

**H-2. US8712236B2**, "Power management implementation in an optical link," Intel Corporation, filed 21 December 2010, granted 29 April 2014, **expired 29 April 2018** for non-payment.  
https://patents.google.com/patent/US8712236B2/en  
- **Overlaps:** Power management for an optical link in a dynamic connect/disconnect setting. The abstract and the public commentary opened with it describe low-duty-cycle pulses for connection detection, an idle state, and a resume into high-speed active transmission. Occupies "optical-link power management / idle pulsing."  
- **Does not overlap:** Per-lane hold-until-value-changes gating; value-dependent paths; board IVR or coolant driven by a latch-change count.  
- **Risk to generic optical-link power management: Medium to High** (even though this patent is expired, the disclosure is prior art). Risk to H1/H2 as drafted: Medium to Lower.

**H-3. EcoLaser (scholarly, not a patent).** Yigit Demir and Nikos Hardavellas, "EcoLaser: An Adaptive Laser Control for Energy-Efficient On-Chip Photonic Interconnects," ISLPED 2014. DOI: https://doi.org/10.1145/2627369.2627620  
Related paper identified from the same public pages, specification/PDF **not downloaded**: "LaC: Integrating Laser Control in a Photonic Interconnect" (2014).  
- **Overlaps:** Adaptive control that turns photonic-interconnect data-channel lasers off during idle periods and keeps them on when traffic is high, with hysteresis so the laser does not chatter. This is the closest academic "gate the laser by activity" work opened here.  
- **Does not overlap (from the public bibliographic/abstract material opened):** A hold latch on a package or board lane that stores the last data value and fires only when that value changes; value-dependent short/long paths; using a latch-change count to pre-position board power or coolant.  
- **Risk to "turn lasers off when idle": Medium to High** as a general idea. Risk to H1 as drafted: Medium.

**Search hit not fully opened this pass:** US20150023660A1, "System, method and apparatus for power saving using burst-mode transmission over point-to-point physical connections." Secondary indexes describe a Broadcom application, filed 27 August 2013, published 22 January 2015, in which a PHY turns a laser on for a burst and off after a guard period. https://patents.google.com/patent/US20150023660A1/en — **specification not opened on Google Patents this pass.** Treat as a lead for counsel, not as a verified claim-by-claim comparison.

Group G references G-7 (Eaton transition-only pulses + flip-flop) and G-8 (Sandia optical latch) also apply to H1.

#### Group H risk and suggested narrowing

- **High / Medium** for any claim on optical-link power management, burst-mode lasers, or idle-off transceivers standing alone (H-1, H-2, EcoLaser).  
- **Lower** where H1 requires the G1/G3 lane format (value-dependent paths plus a hold latch that keeps the lane dark while the value is unchanged) and where H2/H3 require the **latch-change signal**, not generic link activity or job-scheduler load, as the feed-forward control for the board power path and coolant manifold.

**Suggested narrowing:** Make H1 depend on, or incorporate, G1 and G3. Do not claim "an accelerator board with optical off-package links" or "predictive board cooling" in isolation. State explicitly that idle-off means the hold latch is holding an unchanged value, not merely that a link partner is absent or a FIFO is empty.

---

### Group I — tray / node

Draft hooks: several boards share an optical midplane of G1/G3 lanes (I1); light-source options, with the preferred option a per-tray source plus a rack shelf as backup through a break-before-make optical switch, the lane latches holding their values during switch-over (I2(c)); a tray controller that sums board latch-change rates into a load forecast (I3).

#### Closest references opened this pass

**I-1. US20250310667A1**, "Redundant laser source for optical systems," Mellanox Technologies, Ltd., filed 19 February 2025 (priority 29 March 2024), published 2 October 2025, pending.  
https://patents.google.com/patent/US20250310667A1/en  
- **Overlaps:** In co-packaged optics systems, a plurality of external laser source (ELS) units plus a redundant ELS (RELS), an optical switch, and a control circuit that detects failure of a first ELS and substitutes the RELS. The opened description includes activation, warm-up, and calibration of the backup lasers. This is the closest "laser source plus switched backup" reference opened here.  
- **Does not overlap (on the record opened):** A **tray** laser with a **rack shelf** as the backup; break-before-make with **lane latches holding data values** through the switch-over; G1/G3 lane format; summing latch-change rates to forecast tray pumps or converter phase-shedding.  
- **Risk to "redundant / backup laser source" standing alone: High.** Risk to preferred I2(c) as drafted: Medium.

**I-2. US12483813B2**, "Aggregation of multiplexed optical transceivers in server chassis to establish fabric topology," Cisco Technology, Inc., filed 18 January 2023, granted 25 November 2025.  
https://patents.google.com/patent/US12483813B2/en  
- **Overlaps:** In a server chassis, multiplexed optical transceivers (DWDM mux/demux) are aggregated to interconnect blade servers and a switch module. A **laser source** feeds the aggregated transceivers; the abstract states that servicing is done by installing or replacing a laser source, and that redundancy/scaling can be done by selecting laser sources with expanded wavelength ranges. This is close to a shared chassis/shelf laser feeding tray or blade optics.  
- **Does not overlap (on the record opened):** Per-tray lasers with a rack-shelf backup and break-before-make; latches that hold lane values during switch-over; G1/G3 coding; latch-change load forecasting.  
- **Risk to "shared chassis / shelf laser" standing alone: High.** Risk to I2(c) as drafted: Medium.

**Search hits not fully opened this pass (leads only):**  
- US20160066070A1, "Network aggregation in a computing shelf/tray" — title is on point for tray/shelf optical aggregation; specification **not opened**. https://patents.google.com/patent/US20160066070A1/en  
- US7831151, "Redundant optical device array," and US8699871, "Optical network with shared laser array" — titles/snippets flag redundant or shared lasers; specifications **not opened**.  
- US20250035850A1, "Optical system having optical supply sub-system with redundant light source" — title only, **not opened**.

I3 (summed latch-change forecast for pumps, valves, and phase-shedding) is discussed with Group J.

#### Group I risk and suggested narrowing

- **High** for shared or redundant lasers, chassis aggregation, and backup ELS switching standing alone (I-1, I-2).  
- **Medium** for I2(c) unless the claims also require the lane latches to hold values through a break-before-make switch-over from a tray source to a rack shelf (that combination was **not found** in the records opened).  
- **Lower** where I1 and I3 require the G1/G3 lane format and a forecast built from summed latch-change rates.

**Suggested narrowing:** Claim I2(c) as a tray-level source with a rack-shelf backup, break-before-make switching, and explicit holding of lane values in the latches during the switch-over — not "a redundant external laser" in the abstract. Keep I2(a) and I2(b) as embodiments. Make the midplane and the tray controller depend on the G1/G3 lanes and the latch-change signal.

---

### Group J — rack additions (extending earlier group F)

Draft hooks: a rack-scale fabric of G1/G3 gated lanes (J1); uses of the summed latch-change signal at three levels — coolant and power (L1); plus energy-storage dispatch and grid-ramp smoothing (L2); plus routing light to lanes forecast to change and placing jobs where latches are changing (L3, preferred) (J2); nested loops with each outer loop at least five times slower, and job-placement hysteresis / move-rate limits (J3).

#### Closest references opened this pass

**J-1. US20260178091A1**, "System and method for workload-aware facility control," Phaidra, Inc., filed 19 December 2025 (priority 20 December 2024), published 25 June 2026, pending.  
https://patents.google.com/patent/US20260178091A1/en  
- **Overlaps:** In a data-center implementation, control agents take physical state and **job-scheduling data**, predict future power and heat load, set cooling and power setpoints, and can allocate, delay, or reschedule jobs based on predicted thermal and power constraints. This is close, standing alone, to L1 (coolant and power) and to the job-placement part of L3.  
- **Does not overlap (on the record opened):** The forecast is not a summed **latch-change** rate from gated optical lanes. It does not teach routing light to lanes that are forecast to change, or placing jobs where those latches are changing, or nesting control loops off that optical activity signal.  
- **Risk to generic workload-aware power, cooling, and job placement: High.** Risk to J2 as drafted (signal = summed latch-change from G3 lanes, including optical routing): Medium to Lower.

**Search hits not fully opened this pass (leads only, titles/snippets only):**  
- US20260020197, "Method and system for optimizing cooling resources in a data center based on workload prediction" — https://patents.google.com/patent/US20260020197A1/en (not opened).  
- US20250335246, "Optimizing server and data center cooling using intelligent workload scheduling" — not opened.  
- US12206748, "Data center job scheduling using machine learning" — not opened.  
These titles confirm that predictive cooling and power-aware job placement are a crowded field. They should be opened by counsel. None of the snippets mentioned an optical latch or a lane-change activity signal.

No reference opened in this pass taught **energy-storage dispatch or grid-ramp smoothing driven by a summed optical-lane latch-change forecast** (J2 L2). Generic data-center energy-storage and grid-response art almost certainly exists and was **not fully searched**. Treat L2 as only preliminarily reviewed.

#### Group J risk and suggested narrowing

- **High** for claims on workload-aware or predictive cooling, power control, or job placement standing alone.  
- **Medium to Lower** where every J2 level is limited to a forecast taken from the summed change rate of the hold latches on the G1/G3 lanes, and where L3 also requires routing light toward lanes forecast to change.  
- J3 (nested timescales and hysteresis) should stay in the claims if L3 is pursued; this pass did not look for nested-loop control art in isolation, so do not treat J3 as independently novel.

**Suggested narrowing:** Do not claim a "workload-aware rack" or "predictive coolant valves" in the abstract. Define the activity signal as the summed latch-change rate from the gated optical lanes, and claim L1, L2, and L3 as levels of use of **that** signal. Keep the nested-loop timing and the job-move hysteresis as dependents of L3.

---

### Combination view (G+H+I+J together)

**Crowded, standing alone:** glass-core and tiled photonic interposers; optical bridges in a package; optical latches as devices; laser idle/burst/link-presence gating; shared or redundant lasers in a chassis or CPO system; workload-aware power, cooling, and job placement.

**Not found in this pass (which means "not found here," not "does not exist"):**
1. Encoding a classical data value by choosing a short or a long optical path, with the more frequent value on the shorter, lower-loss path, on a processor-to-memory package lane (or reused at board, tray, and rack).  
2. Combining that path coding with a hold latch whose set and reset inputs are the two paths, with no optical re-merge and no receive-and-re-drive stage.  
3. Gating the lane's light off for as long as that hold latch holds an unchanged value, as distinct from gating on link presence, FIFO emptiness, or network idle.  
4. Using the **count or rate of those latch changes** as the feed-forward signal for package, board, tray, and rack power, cooling, energy storage, grid ramp, optical routing, and job placement, especially as a nested ladder.  
5. A per-tray laser with a rack-shelf backup, break-before-make switch-over, and lane latches that hold their values through the switch-over.

Those five combinations are the most defensible hooks this pass supports. They are unproven. A professional search may still find closer art.

---

## B. Trademark knockout — 'Wardlyte' and 'Foundholt'

**Not a clearance opinion.** A knockout search only catches obvious conflicts. Official USPTO Trademark Search, WIPO Global Brand Database, and California BizFile were **not fully queried** (interactive apps). The results below are from Trademarkia (a public USPTO mirror), TSDR links, and a general web search. Classes of interest: **9** (computers, chips, software) and **42** (design, engineering, SaaS). Nothing was reserved, filed, or paid for.

### B1. Wardlyte (intended chip-family name)

**Exact "Wardlyte"**
- Trademarkia USPTO-mirror search, opened 16 November 2026: **"0 Trademark Results found for 'wardlyte'."**  
  https://www.trademarkia.com/search/trademarks?query=wardlyte  
- General web search for the exact string: **no company, product, or trademark record found** in the results returned.
- Web-indexed California entity: **not found**. Official BizFile was not run.
- WIPO Brand DB: interactive search **not completed**; no web-indexed WIPO record found.

**Close spellings checked on the same USPTO mirror**
- "Wardlite": **0 results.** https://www.trademarkia.com/search/trademarks?query=wardlite  
- "Wardly": **0 results.** https://www.trademarkia.com/search/trademarks?query=wardly  
- "Ward light" (two words): the mirror returned a very large, tokenized set of marks that merely contain "WARD" or "LIGHT." Those are not "Ward Light" as a unitary mark. Individual "WARD" marks in unrelated goods (pipe fittings, paper machinery, streaming, and one Class 9 mark for musical recordings — ZZ WARD, serial 85707737) were **not treated as confusingly similar** on this knockout, but counsel should still review Class 9 "WARD" marks on the official search.

**Closest mark actually opened**
- **YARDLIGHT**, serial **97276867**, applicant Norman William Liefke (Surrey, BC, individual), filed 21 February 2022. Status on the mirror as of **6 October 2026: Live/Pending**, last office action "SUSPENSION INQUIRY — MAILED." Not registered. Filing basis includes intent-to-use and Section 44(d).  
  Classes: **9** (security lights) and **11** (outdoor / landscape / path lighting).  
  Trademarkia record: https://www.trademarkia.com/yardlight-97276867  
  Official status: https://tsdr.uspto.gov/#caseNumber=97276867&caseType=SERIAL_NO&searchType=statusSearch  
- Related: **REGAL IDEAS YARDLIGHT**, serial **99646669**, same applicant, filed 11 February 2026, Live/Pending as of 10 September 2026, Class **11** only (outdoor lighting). Listed on the same yardlight search page: https://www.trademarkia.com/search/trademarks?query=yardlight

**Common-law / web noise (not a USPTO registration found here)**
- **Wardly** (different spelling), construction certificate-of-insurance software, https://www.wardly.ai/about  
- "Ward Lighting" appears as a Honolulu lighting-fixtures business name in web directories. No USPTO registration for that exact name was confirmed in this pass.

**Preliminary Wardlyte risk: Low to medium.** No exact USPTO-mirror hit and no web-indexed company of that spelling were found. The live pending **YARDLIGHT** mark is the one issue to give counsel: it is phonetically close and is pending in **Class 9**, but the goods opened on the record are security and outdoor lights, not semiconductors or chip-design services. That is a goods-and-channels question, not a clear knockout. Official tmsearch, WIPO, and a full similarity search (including Ward Light, Worldlyte, Wordlyte, and design marks) still need to be run before filing.

### B2. Foundholt (intended LLC / house name)

**Exact "Foundholt"**
- Trademarkia USPTO-mirror search, opened 16 November 2026: **"0 Trademark Results found for 'foundholt'."**  
  https://www.trademarkia.com/search/trademarks?query=foundholt  
- "Foundhold": **0 results.** https://www.trademarkia.com/search/trademarks?query=foundhold  
- General web search for the exact string and for "Foundholt LLC": **no company, product, or trademark record found** in the results returned.
- Web-indexed California entity: **not found**. Official BizFile was not run.
- WIPO Brand DB: interactive search **not completed**; no web-indexed WIPO record found.

**Preliminary Foundholt risk: Low on this pass.** No exact or close USPTO-mirror hit, and no web-indexed business of that name, was found. Counsel should still run official tmsearch (including Found Hold, Foundholt, Fonholt, Foundholt in Classes 9 and 42 and in any other class project might later use), WIPO Brand DB, and the official California BizFile search, plus a common-law web and domain check, before forming the LLC or filing a mark.

### B3. Before any filing (reminders only, not advice)

- An intent-to-use U.S. trademark application requires a genuine plan to use the name in commerce.  
- List only goods and services the business will actually offer. Over-claiming can later be used to attack a registration.  
- Forming a California LLC does not, by itself, create trademark rights.  
- Do not put either brand name in patent claim text. The patent should keep descriptive technical terms.

---

## C. Free trademark help, and California LLC steps and costs

### C1. USPTO Law School Clinic Certification Program

Official list (opened 16 November 2026):  
https://www.uspto.gov/learning-and-resources/ip-policy/public-information-about-practitioners/law-school-clinic-1  

Clinics provide pro bono patent and/or trademark help to clients they accept. **Acceptance is always at the school's discretion** and is subject to that school's income and subject-matter rules. No clinic was contacted, and no application was submitted.

**Best geographic fits for California (Riverside County), and remote options:**

| School | Practice | Geographic rule (from the USPTO table) | Contact | Notes for project |
|---|---|---|---|---|
| **University of California, Irvine School of Law** | Trademarks | California only; **preference to Orange, Los Angeles, San Bernardino, and Riverside counties** | IPATintake@law.uci.edu | Closest formal geographic fit. Trademark only. |
| **University of San Diego School of Law** | Patents and Trademarks | **Southern California only** | eclinic@sandiego.edu | Strong fit if required both patent and trademark help from one clinic. |
| **California Western School of Law** (San Diego) | Trademarks | **All United States** | TrademarkClinic@cwsl.edu | Remote-capable on the official geographic rule. Trademark only. Clinic page: https://www.cwsl.edu/experiential_learning/clinics/trademark_clinic.html |
| **University of San Francisco School of Law** | Patents and Trademarks | **All United States** | lawclinic@usfca.edu | Remote-capable; both patent and trademark. https://www.usfca.edu/law/engaged-learning/law-clinics/create-law-clinic |
| Thomas Jefferson School of Law (San Diego) | Patents and Trademarks | Patents: San Diego, Imperial, and Riverside Counties. **Trademarks: San Diego County only** | TrademarkClinic@tjsl.edu / PatentClinic@tjsl.edu | California is Riverside County, so **trademark intake may be out of area**; patent intake may be in area. |
| Loyola Law School (Los Angeles) | Trademarks | Los Angeles Metropolitan Area | TMClinicInfo@lls.edu | California may or may not qualify; ask the clinic. |
| UCLA School of Law | **Patents only** | All United States (preference to Southern California) | uspto@law.ucla.edu | Useful if a patent clinic is wanted; not a trademark clinic. |

Other nationwide trademark clinics on the same official list, if the Southern California clinics cannot take the matter, include (among others) Arizona State University, Mitchell Hamline (trademarks, all U.S.), New York Law School, UNH Franklin Pierce, University of Akron, University of Illinois Chicago, University of St. Thomas, University of Tennessee, Vanderbilt, and Wake Forest. Contact emails are on the USPTO page above.

Questions about the program itself: LawSchoolInformation@uspto.gov, phone 571-272-4097.

### C2. USPTO Trademark Assistance Center (TAC)

https://www.uspto.gov/learning-and-resources/support-centers/trademark-assistance-center  

- Email: TrademarkAssistanceCenter@uspto.gov  
- Phone, toll free: 1-800-786-9199 (press 1)  
- Local / international: 1-571-272-9250 (press 0)  
- Hours: Monday–Friday, **9:00 a.m. to 4:00 p.m. Eastern Time** (6:00 a.m. to 1:00 p.m. Pacific Time), closed on federal holidays.

TAC can help with process and status questions. On the official page, TAC **cannot** give legal advice, cannot conduct a pre-filing trademark search, and cannot pre-approve filings. For those, use a clinic or a private attorney.

### C3. Forming a California LLC — steps and official costs

Nothing was filed or reserved in this pass. Official sources opened:

- CA SOS domestic LLC forms and fees: https://www.sos.ca.gov/business-programs/business-entities/forms/limited-liability-companies-california-domestic  
- Statement of Information fees: https://www.sos.ca.gov/business-programs/business-entities/forms/limited-liability-companies-statement-information  
- File online (fastest, official): https://bizfileonline.sos.ca.gov/  
- SOS Business Entities phone: (916) 653-6814  
- CA Franchise Tax Board, LLC overview: https://www.ftb.ca.gov/file/business/types/limited-liability-company/index.html  
- FTB "What's New with Tax Forms" (last updated 28 August 2026): https://www.ftb.ca.gov/forms/whats-new.html  
- SOS FAQs: https://www.sos.ca.gov/business-programs/business-entities/faqs  

**Typical steps (from those pages; not a filing):**
1. Choose a distinguishable name. Search it on official BizFile before filing. Optional name reservation: **$10.00** (SOS fee table).  
2. Appoint an agent for service of process who can receive service in California.  
3. File Articles of Organization, **Form LLC-1**, online at bizfileonline.sos.ca.gov (fastest; SOS says five days or less) or by mail / in person. **Filing fee: $70.00.**  
4. File a Statement of Information, **Form LLC-12**, **within 90 days** of initial registration, and then **every two years**. **Fee: $20.00.** SOS can assess a **$250** penalty if it is not filed (FTB collects that penalty for SOS).  
5. Pay the California annual LLC tax to the Franchise Tax Board with Form FTB 3522. On the FTB LLC page, every LLC organized or doing business in California owes an **$800** annual tax, including in the first year if formed in **2026**. It is due by the **15th day of the 4th month** after the start of the taxable year (and after SOS filing, for the first year). The 2021–2023 first-year waiver has ended.  
6. **Starting in tax years beginning on or after 1 January 2027 and before 1 January 2030**, FTB's What's New page (SB 122) states that the annual tax for an LLC that is required to file a California return is **reduced from $800 to $400 for its first taxable year only**. That is a 2027–2029 rule, not a 2026 rule.  
7. If California income is $250,000 or more, an additional LLC fee applies (FTB table: $900 to $11,790). Pay with FTB 3536. File FTB Form 568.  
8. Other usual items, not SOS filing fees: an EIN from the IRS (free), a written operating agreement (not filed with SOS), and any city or county licenses.

**Rough first-year official cost if organized in 2026, before licenses or professional fees:** $70 (LLC-1) + $20 (first Statement of Information) + $800 (first-year FTB annual tax) = **$890**, plus $10 if a name is reserved, plus any income-based LLC fee if it applies. This ignores attorney fees, registered-agent fees, and local licenses.

SOS warns about misleading "business solicitation" letters after a filing. Use only official SOS and FTB sites.

---

## Record of what was and was not done

- No patent or trademark application was drafted for filing, filed, or paid for.  
- No clinic, attorney, or government office was contacted.  
- No account was created on USPTO, WIPO, or CA SOS.  
- No official PDFs were downloaded.  
- The invention was not described in any public query.  
- Official interactive searches that remain for project or counsel before any filing: USPTO Patent Public Search, USPTO Trademark Search, WIPO Global Brand Database, and CA BizFile business search.


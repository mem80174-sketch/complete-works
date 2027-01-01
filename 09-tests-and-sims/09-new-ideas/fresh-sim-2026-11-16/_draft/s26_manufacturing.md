## 26. Making it: packaging steps and factories (project, 12:14 AM)

**In plain words:**
- **Your latch can test each memory tile itself before it is glued in.** Throwing out bad tiles early is the biggest saving: about 4–12 % off the cost of each good package, plus tens to hundreds of dollars less tester time.
- **Fastest and cheapest factory route:** rent existing US and allied packaging lines (Intel New Mexico, Amkor Arizona from late 2027, TSMC Taiwan). Don't buy land.
- **A dedicated new US plant** is a roughly 4-year, $2 billion-class project. It only makes sense for the US-only / secret version or at large volume.

*the idea (12:14 AM, 17 Nov 2026, logged in the decisions log). Process details below are implementation options. Inventorship is for counsel. No NVIDIA-confidential information was used; every outside figure is public and cited. Estimates are marked (A).*

### 26.1 Where your methods make packaging faster, easier or cheaper
Script: `sims/mfg_screen.py` → `results/mfg_screen.json`. Yields use the base-v6 model's own structure: base/panel yield × 99.5 % per tile attach. 44 tiles on glass (Gen-2 Best T4) or 22 on the bridge base. Second check: 0.80 × 0.995⁴⁴ = 64.2 %, which matches the model's 64 %.

| Packaging step (public cost data) | Your method used | How | Effect (estimate) | Claim? |
|---|---|---|---|---|
| **Known-good-die test before bonding.** KGD costs $5–15 per chiplet; chiplet designs add 15–30 % test cost; once bonded, a part can't be reworked ([Silicon Analysts](https://siliconanalysts.com/analysis/cowos-packaging-cost-chiplet-vs-monolithic-2026)) | **HoldGate latch + change counts as a built-in self-test (BIST).** Write a pattern, read it back through TwinPath short/long paths, and compare latch change counts (the same count-mismatch check the design already uses for error recovery) | Bad tiles are sorted out before attach (A: per-attach yield 99.5 → 99.7–99.8 %) | **Gen-2 Best glass: package yield 60–68 % → 66–78 %. Cost per good package −8.5 to −12.4 %** (packaging + tile share). Bridge base: 88 → 92–94 % (−4 to −6 %) | **Yes: method-of-manufacture embodiment** |
| Tester time: wafer sort $5–15/die, final $20–50+, burn-in $15–30+, system-level $10–50+ (same source) | Same BIST, run in parallel on every tile | External tester time −30–50 % (A) | **$50–245 per package (24 chiplets); $82–410 (46 chiplets)**, on a test bill of $165–490 / $275–820 | Yes (BIST via latch counts) |
| **Rework** (impossible once bonded in CoWoS-class flows) | **Modular towers on a light-coupled seat** (light crosses an optical gap, so fewer bonds per tower), plus the tile-rework option already in base-v6 | Swap a failed tower or tile | Yield with rework: glass 73–83 % (vs 60–68 %); bridge 97 % (model system check: 64 → 78 %, 88 → 97 %) | **Yes** (replaceable optical tower module) |
| **Burn-in / test heat control.** 1 kW+ parts in test need active thermal control; a failed package is worth $30k–50k at rack stage ([SemiEngineering](https://semiengineering.com/test-struggles-to-keep-pace-with-ai/)) | **Latch-activity signal as feed-forward to the test handler's thermal head** (the same signal used for predictive cooling in service) | Less temperature overshoot → fewer false fails, shorter soaks | Not quantified (needs a handler model); small but real | Yes (test-flow embodiment); **prior art likely** (active thermal control in testers): counsel |
| Laser power during test / burn-in | **Latch-driven laser gating** | Lasers are on only when bits change, so test-cell power and heat fall | Link energy −18–23 % (0.22 vs 0.267 pJ/b, base-v6) | Covered by the existing gating claims |
| Interposer / substrate | **Ceramic AlN / LTCC carriers** (§16) | LTCC co-fires cavities, vents and coolant channels in one firing; AlN matches Si expansion | Rugged / space line only. Loses as the main base at today's sheet sizes (§16) | Yes (co-fired carrier with integrated coolant / vent channels) |
| Warpage / thermal steps | **Shapes (§22): 4:1 rectangle towers, sun-ray layout**; CTE-matched glass / AlN | Lower stress along the long axis (A); more sites against the GPU | Not quantified | Alternate only |
| Optical co-packaging (fibre attach, alignment) | Glass waveguides + glass fibre attach (base-v6: +0.5 dB); expanded-beam coupling (handed to the parallel angle job) | Passive alignment instead of active | Faster attach (A); not quantified | Alternate |
| Vented case | — | Adds valves and assembly steps | **Makes assembly slightly harder**. Honest: no manufacturing gain | — |

### 26.2 Factory strategy by sourcing variant and tier
Sourced facts:
- **Amkor Peoria AZ:**
  - CHIPS award up to $407M on $1.7B expected capital spend
  - mass production expected end-2027; 14,500 wafers and 3.7M units per month ([NIST](https://www.nist.gov/chips/amkor-technology-inc-arizona-peoria))
  - now ~$12B over two phases, 170 acres, 93,000 m² cleanroom; phase 2 done by end-2029 ([Amkor](https://ir.amkor.com/news-releases/news-release-details/amkor-technology-announces-phase-2-arizona-advanced-packaging))
- **Intel Rio Rancho NM (Fab 9):** operational since January 2024 with $500M CHIPS; EMIB-T in production 2026; external packaging customers include Amazon and Cisco ([Tom's Hardware](https://www.tomshardware.com/tech-industry/semiconductors/intel-reportedly-in-talks-with-google-and-amazon-over-advanced-packaging), [CNBC](https://www.cnbc.com/2026/04/08/tsmc-nvidia-advanced-packaging-intel.html))
- **TSMC Arizona packaging:** CoWoS / 3D-IC opening by 2029 ([Reuters](https://www.reuters.com/world/asia-pacific/tsmc-plans-open-chip-packaging-plant-arizona-by-2029-executive-says-2026-04-22/))
- **TSMC Taiwan CoWoS:** ~120–130k wafers per month in 2026, with NVIDIA taking ~60 % (Silicon Analysts)
- **Land:**
  - North Phoenix next to TSMC: ~$239k per acre (June 2026 state auction)
  - Casa Grande: ~$231k per acre (40 acres, Jan 2026) ([Colliers](https://www.colliers.com/en/news/phoenix/the-phoenix-cre-brief-jul-9-2026), [Pinal Post](https://pinalpost.com/sunlit-arizona-purchases-40-acres-for-manufacturing-facility-in-casa-grande-for-9-2m/))
  - Texas LAMP campus: power 60 MW (Oct 2026) → 240 MW (2027) → 600–1,000 MW+ (2028–30); 50M+ gallons of water storage ([LAMP](https://lamptx.com/site-selection/))

| Variant | Fastest / cheapest path | Middle path | Best path | Land / site | Time to first unit |
|---|---|---|---|---|---|
| **US-only (secrecy-capable)** | Contract Intel EMIB / EMIB-T (NM, AZ) for the bridge-base tiers; Amkor Peoria from end-2027. No capital spend; NDAs + US-person-only lines (deemed-export rules) | Lease a dedicated cleanroom bay at Amkor / Intel and add tower-attach, optical-alignment and latch-BIST test cells (brownfield; cost needs quotes) | **Greenfield US plant** for glass-core + tower assembly near Absolics (GA) or the Arizona corridor. Benchmark: Amkor phase 1 ≈ $1.7–2B, CHIPS share ~20–24 % | Packaging-scale sites run 100–170 acres (Amkor). At $150–239k per acre that is **≈ $15–41M of land**. Power and water must be confirmed in writing (Texas / Arizona checklists) | Contract: as the US-only tier (40 months, waiting for US HBM). Greenfield: ~4 years (Amkor: announced Nov 2023 → production end-2027) |
| **US + allies** | TSMC CoWoS-L (Taiwan) / Intel EMIB; allied OSATs (Japan, Korea) | Same + a US tower-attach / test cell | TSMC Arizona packaging (2029) + Absolics glass | No land | 18–30 months (tier table) |
| **Global** | Allied lines + licensed Malaysia / Singapore / Vietnam assembly and test (licences needed after the 16 Nov 2026 BIS rule). **No advanced assembly in D:5 countries** | — | — | No land | Like allies, plus licence time |
| **Cost-capped** | Existing contract capacity only. Bridge base (B0opt) tiers; no glass core | — | Glass core moves to Gen-3 if its yield stays < 80 % | None | 18–21 months |
| **Abundant materials** | Same lines. Si power stages, ferrite motors, Al / dielectric mirrors, Si prism faces, AlN / LTCC (Al, Si, N are plentiful) | — | — | — | Unchanged |

**Honest notes:**
- **Capacity:** CoWoS access is the real bottleneck (NVIDIA holds most of it). Intel EMIB and Amkor are the realistic US doors for a new entrant.
- **Greenfield risk:** it is slow. It also carries water and power permitting risk in Arizona (local concerns about Intel's NM water use are on record, WIRED).
- **What's not here:** no capital or land numbers beyond the sources above. Brownfield cell costs need supplier quotes.

### 26.3 Flags for project (claims / legal; nothing acted on)
1. **New method-of-manufacture embodiments** (draft for counsel):
   - (a) latch-count BIST and known-good-tile sorting before bonding
   - (b) TwinPath short/long paths used as a built-in optical loopback for calibration at test
   - (c) activity-signal feed-forward thermal control during test / burn-in
   - (d) replaceable optically-coupled tower modules
   - (e) co-fired ceramic tower carrier with integrated coolant / vent channels
2. **Prior art is likely** for generic BIST / loopback, tester active thermal control and co-fired ceramic channels. Value comes only from tying them to the HoldGate latch, TwinPath and the activity signal.
3. **Secrecy vs patents:** a US-only secret line can keep *process* know-how as a trade secret. Anything put in a patent becomes public. **Counsel and project need to decide which manufacturing methods to patent and which to keep secret** before any filing.
4. **Export / deemed-export:** sharing process details with foreign staff or allied plants may need licences.
5. **NVIDIA:** all packaging facts above are public. No NVIDIA-specific process is assumed or claimed.

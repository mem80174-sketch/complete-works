# Portfolio rundown: everything the methods can improve, and what to pursue first (PRIVATE)

CONFIDENTIAL — the project. 16 Nov 2026 (PT). Business input from review (project-tooling), review role. **Not legal, tax or investment advice. Nothing filed, sent, shared or paid for.** The inventions are the. Product mappings marked *(option)* are review implementation options.

the request (pt475u): *" … and separate a full breakdown … ."*

## 0. The honest frame (read before any number)
- **Most patents earn nothing.** In Georgia Tech's statewide survey, about **9 %** of independent inventors reported commercial success through licensing a patent (innovate.gatech.edu/georgia-invention-survey). So the **most likely** outcome for any single item below is **$0**.
- **A ceiling for scale:** Rambus, one of the most successful memory-IP licensors (decades, a large portfolio, licensees including NVIDIA, Samsung, SK hynix and Micron), earned **$279.4 M** in patent and technology royalties in 2025 (Rambus FY2025 results; 10‑K). Any "max" for the chip family above that is fantasy-level.
- All revenue figures below are **estimates**. Each row states its basis: a sourced market size times an assumed share times a royalty rate from sourced comparables. The assumed shares and rates are **estimates, not sourced**.
- **Royalty comparables (sourced):**
  - LES 2021 high-tech survey: average **4.82 %**, or 3.77 % for patent-only licences (`09-new-ideas/LICENSING-FIELDS-AND-IDEAS.md`).
  - Rambus memory-controller licences: **1–2 %** per unit, and an older DDR SDRAM rate of **3.5 %** (rambus.com EC settlement; EE Times).
  - Interface IP: commonly **1.5–2.5 %** of chip ASP (IndexBox, secondary).
  - A single family inside a crowded chip normally gets far less because of royalty stacking. **0.1–1 % is used here (estimate).**
- **Government fees (micro entity, USPTO schedule as in the v3 memo):**
  - provisional **$65**
  - non-provisional **$400** (filing $70 + search $154 + exam $176)
  - issue **$258**
  - maintenance **$430 / $808 / $1,656**
  - That is about **$3,617** over a patent's life, before attorney fees (attorney fees not sourced), extra claims or RCEs ($300).
- **Micro-entity cap (37 CFR 1.29(a)(2), opened today):** micro fees are lost once the owner is named on **more than four previously filed** applications. **Provisionals do not count.** So **provisionals are the cheap way to lock dates**, and the **first five non-provisionals should be the most valuable ones.** Divisionals and continuations count as filed applications. Licensing to a large company can also end micro status for that application (1.29(a)(4)), so counsel should check each time.

## 1. Product and market rundown

Buyer ease: **1 = easiest** … **5 = hardest**. Cost-to-worth-it lists government fees plus the work needed (from `CHECK-SUMMARY-2026-11-16.md` and the v3/v4 files).

### Chip family (priority family)
**1. Prism optical memory tower (HBM-class memory).**
- **What improves:** bandwidth of 101 TB/s buildable-today Private versus 32 TB/s for 8× HBM4E (ceiling-v4), with near-term and ceiling headroom.
- **Recommendation:** **Patent + non-exclusive licence by field**, plus one time-limited proof-of-concept partner (v3 memo).
- **Buyers:** SK hynix, Samsung, Micron, and CXMT (CXMT has export-control issues). Ease **3**: few buyers but huge budgets. They want a bench demo and granted claims.
- **Cost to worth-it:** provisional $65 now, non-provisional $400 within 12 months, a professional search (est. $1–3k, unsourced), and a **bench demo** of the prism split, latch and 16-high stacking. The demo cost is not sourced, so ideally the POC partner funds it.

**2. Component licences.** These are claim groups A (path selector), B (latch + gating), C (cooling layer + glass pillar), D (tower) and E (package).
- **What improves:** each can be licensed alone (v3 memo §2).
- **Recommendation:** **License A+B first.** They are the core and the hardest to design around. C is the most crowded (IBM, Micron, Microsoft).
- **Buyers:** photonics firms (Ayar Labs, Lightmatter, Celestial AI, Intel, Broadcom), memory-controller IP firms (Rambus, Synopsys, Cadence), and packaging firms (TSMC, ASE, Amkor). Ease **3** for A/B and **4** for C.
- **Cost:** the same family, with divisionals later at about $400–730 each plus the attorney.

**3. GPUs / AI accelerators** *(option: GPU-side claims, not a new GPU)*.
- **What improves:**
  - the GPU-side controller that drives the latch, gating and colour addressing;
  - look-ahead power/VR from the latch signal (v4 candidate A);
  - tier switching under a power cap (D).
- **Recommendation:** add these as GPU-side claims in the chip family. **Do not design a whole GPU.** It would add little claim value for very large cost. GPU-side claims let every GPU that uses the memory infringe, which is the "entire base improves" idea.
- **Buyers:** NVIDIA, AMD, and custom-ASIC makers (Google, Amazon, Broadcom, Marvell). Ease **4**. NVIDIA's data-centre revenue was $62.3 B in a single quarter (FQ4 FY2026, via R&M HBM report), so the buyer is rich but hard to reach and litigation-ready.
- **Cost:** in the same provisional, $0 extra.

**4. Interconnect and networking optics.**
- **What improves:** the comb-laser shelf over fibre (−23 % package power, +26–49 % TB/s under a cap, v4) and latch-gated links.
- **Recommendation:** **Patent (group F / dependent claims) + licence.** External laser sources are known (OIF ELSFP), so only the latch/gating tie is a candidate.
- **Buyers:** Broadcom, NVIDIA (networking), Coherent, Lumentum, Ayar Labs, Cisco. Ease **3**. The CPO market is forecast at about **$4.67 B by 2030** (Claight, secondary).
- **Cost:** in the same family.

**5. Data-centre rack power and cooling control.**
- **What improves:** latch/gating-driven predictive coolant and VR (margin 15 → 10 %, +6.4 % TB/s), and the cold/warm loop split (v4).
- **Recommendation:** **Patent (group F) + non-exclusive licence.** 800 VDC and warm water are known, so claim only the latch-signal tie.
- **Buyers:** Vertiv, Schneider, CoolIT, Motivair, Supermicro and hyperscalers. Ease **2–3**: many buyers, used to licensing. The liquid-cooling market was **$5.47 B in 2025** (GlobeNewswire/R&M). Another report says $16.16 B by 2030+, with a different scope, so the figures conflict.
- **Cost:** in the same family. It can only be shown together with the chip.

**6. Edge, phone and PC memory** *(option: T1–T2 tiers, LPDDR-class low-power links using latch gating)*.
- **What improves:** power at bursty traffic (gating cuts package power about in half at bursty load, from earlier studies).
- **Recommendation:** licence by field to edge makers (v4 tiers).
- **Buyers:** Qualcomm, MediaTek, Apple, and memory makers. Ease **4**.
- **Cost:** in the same family.

### Reactor components (`REACTOR-CONCEPTS.md`)
**7. Reactor-backed data centre control + ice buffer (R5).**
- **What improves:** a flat-running reactor with campus swings absorbed by predictive control and Cold-Core ice. 10 MW × 6 h ≈ 650 t of ice.
- **Recommendation:** fold it into the **NP-4 Wellspring** text before filing (new matter).
- **Buyers:** Google/Kairos, Amazon/X-energy, data-centre developers. Ease **3**.
- **Cost:** $0 extra if folded into NP-4 before it is filed.

**8. Fibre latch telemetry and heat-pipe health monitoring (R1, R3).**
- **What improves:** event-flagged radiation-tolerant sensing and failed-heat-pipe detection.
- **Recommendation:** **one separate reactor provisional ($65)** within 180 days (AEA §151(c)). Then license, or partner through a national-lab CRADA.
- **Buyers:** fibre-sensing firms, microreactor vendors (Westinghouse eVinci and others). Ease **4**: small, slow, safety-qualified market.
- **Cost:** $65, plus radiation test data from a lab partner.

**9. Hot-channel predictive margin (R2), PCHE + fibre (R4), plant optical links (R6), modular park (R7).**
- **What improves:** a 1–3 % uprate is worth about $0.38–1.15 M per year per 80 MWe unit (estimate, `sanity_calcs.py`).
- **Recommendation:** mostly **prior art or weak**. Keep R2 only as a dependent claim, and R7 as know-how.
- **Buyers:** HTGR vendors, Heatric. Ease **5**.
- **Cost:** low priority.

### The other six inventions (scores from `CHECK-SUMMARY-2026-11-16.md`)
**10. NP-1 Starhitch / Lifehaven (FIX).**
- **What improves:** a service or care vehicle with an interlocked work bay.
- **Recommendation:** **File** (public SPLITBAY page; US deadline before 7 Nov 2027). Licence to upfitters.
- **Buyers:** RV, ambulance and service-body upfitters (for example REV Group, Winnebago and Knapheide type firms). Ease **3–4**.
- **Cost:** $400 plus fixes that are mostly rewording (sensor 45 channel, claim fold).

**11. NP-4 Wellspring power island + compute campus (FIX).**
- **What improves:** a co-located power island, curtailable tie, DC distribution and heat export.
- **Recommendation:** **File** (X-post disclosure; deadline about 11 Nov 2027). Licence or sell to developers. It is the natural home for R5 and the rack recipe.
- **Buyers:** hyperscalers, power developers (Lancium-type), utilities. Ease **3**.
- **Cost:** $400 plus new matter (heat pump, store size, interconnection definition).

**12. NP-2 Cold-Core / Warmcrete (FIX).**
- **What improves:** a fibre-ice module and foam pontoon, plus a new data-centre and reactor ice-buffer use.
- **Recommendation:** file after the chip, or pause.
- **Buyers:** cold-chain and thermal-storage firms (CALMAC/Trane type), marine works. Ease **4**.
- **Cost:** $400 plus wording fixes and two additions.

**13. NP-6 Swiftforge multi-fab park (FIX, borderline WEAK).**
- **What improves:** shared gas island, precast yard and power island.
- **Recommendation:** pause. Better as know-how or consulting than a patent.
- **Buyers:** Air Products, Linde, fab developers, states. Ease **5**.
- **Cost:** $400 plus new matter (oxygen column / Kr-Xe) and about 14 IDS references.

**14. NP-3 PX hull (WEAK → FIX, export-control flag).**
- **What improves:** a lightweight hull with foam-glass blocks.
- **Recommendation:** **pause** until export and secrecy review.
- **Buyers:** shipyards, US Navy. Ease **5**: ITAR-controlled.
- **Cost:** $400 plus a restructure plus counsel review (not sourced).

**15. NP-5 Sunreach orbital compute (WEAK, export-control flag).**
- **What improves:** orbital compute and return packs.
- **Recommendation:** **reconsider or drop.** The field is crowded (US7611097B2, Suncatcher, Starcloud).
- **Buyers:** space-compute start-ups. Ease **5**.
- **Cost:** $400 is likely wasted.

### New spin-off areas (review suggestions, unsearched)
**16. Industrial and grid fibre sensing** *(option: R1 telemetry for pipelines, battery packs and substations)*.
- **What improves:** event-only reporting with gated lasers.
- **Recommendation:** a dependent claim in the reactor provisional, broadened to "harsh environment".
- **Buyers:** Luna, AP Sensing, Halliburton (fibre DTS). Ease **3**.
- **Cost:** $0 extra if written broadly.

## 2. Full breakdown: revenue estimates (all ESTIMATES; per year unless noted)

"Likely" = the single most probable outcome. "Low" = modest success (one option or evaluation licence, or one small licensee). "High" = a few running-royalty licensees. "Max" = a speculative ceiling that requires adoption at scale and granted, enforced claims. **Do not add the rows together.** Rows 1–6 overlap (it is one family, and the same chip cannot pay royalties four times).

| # | Item | Likely | Low | High | Max (speculative) | Basis |
|---|---|---|---|---|---|---|
| 1 | Prism memory tower | $0 | $50k–$500k one-time option | **~$10 M/yr** | **~$100–300 M/yr** (Rambus-scale) | HBM market $35 B in 2025, $50.5–60 B in 2026, $166.9 B forecast for 2036 (R&M; BofA via SK hynix; Yole). High = 2 % adoption × $100 B (2030, interpolated, estimate) × 0.5 %. Max = 20 % × $166.9 B × 1 % = $334 M, capped at Rambus's actual $279 M |
| 2 | Components A–E | $0 | $25k–$250k | $1–5 M/yr | Included in row 1 | Field licences to photonics and IP firms at 1–2 % (Rambus) on small IP sub-markets |
| 3 | GPU-side claims | $0 | $0–$250k | $5–25 M/yr (one licensee) | ~$250 M/yr (overlaps row 1) | ~$250 B/yr GPU data-centre revenue (4 × $62.3 B quarter, estimate) × 0.01–0.1 % |
| 4 | Optics / comb shelf | $0 | $25k–$100k | $1–3 M/yr | ~$9 M/yr | $4.67 B CPO by 2030 × 10 % share × 2 % |
| 5 | Rack power/cooling control | $0 | $25k–$100k | $1–3 M/yr | ~$10 M/yr | ~$10 B liquid-cooling market (between the two conflicting reports, estimate) × 10 % × 1 % |
| 6 | Edge / low-power memory | $0 | $0–$100k | $0.5–2 M/yr | ~$20 M/yr | A slice of the mobile DRAM market (no sourced size used) at 0.1 %; weakest basis |
| 7 | Reactor + DC ice buffer (in NP-4) | $0 | $25k–$100k | $0.5–2 M/yr | ~$5 M/yr | Big Tech SMR deals (Google 500 MW; Amazon 5 GW); per-site licence fee assumed |
| 8 | Reactor fibre telemetry (R1/R3) | $0 | $10k–$50k | $0.2–1 M/yr | ~$3–16 M total over the build-out | Amazon 5 GW ≈ 62 Xe-100 units × $50k–$250k per unit (estimate, `sanity_calcs.py`) |
| 9 | R2/R4/R6/R7 | $0 | $0 | $0–$0.4 M/yr | ~$1 M/yr per unit-family | 1–3 % uprate = $0.38–1.15 M/yr per 80 MWe unit (calc); licensor gets a slice |
| 10 | NP-1 Starhitch | $0 | $5k–$50k advance | $0.2–1 M/yr | ~$2 M/yr | 3–7 % of wholesale (consumer comparables); max = 500 units/yr × $150k × 3 % (unit count and price estimated) |
| 11 | NP-4 Wellspring | $0 | $50k–$250k sale | $0.5–2 M/yr | ~$5 M sale or yr | Brokered US patent market only $158 M total in 2024 (IAM/Richardson Oliver), so big sales are rare |
| 12 | NP-2 Cold-Core | $0 | $0–$50k | $0.1–0.5 M/yr | ~$2 M/yr | Niche thermal storage; no sourced market size used |
| 13 | NP-6 Swiftforge | $0 | $0 | $0–$0.25 M | ~$1–5 M one-time | Few fab parks; know-how sale |
| 14 | NP-3 Hull | $0 | $0 | Unknown | Unknown | ITAR; a government buyer may claim use rights (28 U.S.C. 1498, not reviewed here) |
| 15 | NP-5 Sunreach | $0 | $0 | ~$0 | ~$0.5 M | Crowded art; likely unpatentable as drafted |
| 16 | Industrial fibre sensing | $0 | $10k–$50k | $0.2–1 M/yr | ~$3 M/yr | Grows if R1 is written broadly |

**Portfolio-level read (estimate):**
- Realistic expected outcome: **$0–$0.5 M total over 5 years**. That means one or two option or evaluation licences, most likely on the chip or Wellspring.
- Good outcome: **about $1–10 M/yr**, if the chip gets a bench demo, granted A/B claims and 2–3 licensees.
- Max: **about $100–300 M/yr**, almost all from the chip family. That would make project a Rambus-sized licensor, which took Rambus decades.

## 3. Priority order (chip first; cheapest moves that fund the rest)

1. **Chip provisional, one filing, $65.** Put in everything: A–E, GPU-side claims, group F rack control, comb shelf, tiers and ranges. Do this once the chips are final, after LLC formation and assignment if counsel agrees (v3 memo §4).
2. **NP-1 and NP-4 non-provisionals, $400 each**, filed well before Nov 2027 (disclosure clocks). Fold reactor R5 and the ice buffer into NP-4 first.
3. **Chip non-provisional, $400**, within 12 months of the chip provisional. Use one of the **first five micro slots**. Put the chip ahead of NP-2/3/5/6 so it gets micro fees.
4. **Proof-of-concept partner** (NDA, after filing, only with the OK): one time-limited exclusive in one field that funds the bench demo. This is what turns the chip from $0 to licensable.
5. **Reactor provisional (R1 + R3 + R16 broadened), $65**, within 180 days of today's ideas (about mid-May 2027) to satisfy AEA §151(c), or drop them.
6. **NP-2, then NP-6**, paid from chip or Wellspring income.
7. **NP-3, NP-5:** last, after export review, or drop NP-5.

**Total government fees for steps 1–3 and 5: about $1,330** ($65 + $400 + $400 + $400 + $65). Issue and maintenance fees come later, only if allowed. Attorney help: see `05-pro-bono/` (CIAP, law-school clinics, USPTO Pro Bono).

## 4. Should the other inventions pause while the chip is finished?

**Yes, pause new engineering on all of them**, with three exceptions that protect what is already on record:
1. **Keep the calendar.** NP-1 (SPLITBAY, before 7 Nov 2027) and NP-4 (X posts, about 11 Nov 2027) must be filed in time. NP-2/NP-3 may share the X-post clock, so counsel should confirm. Pausing until about **Q2 2027** still leaves margin (opinion).
2. **NP-1 and NP-4 fixes are small** (mostly wording plus a few additions). They can be done in one short session right after the chip provisional.
3. **Reactor ideas:** don't develop further now. Either file the small reactor provisional by about mid-May 2027 or drop them (AEA 180-day report rule).

**Why:**
- The chip is the only item with a Rambus-type upside, and its field is moving fast (many 2026 filings, per CHECK-SUMMARY).
- Every month of delay risks someone else's earlier filing date.
- Splitting focus across seven inventions is how solo inventors run out of money and time.
- **On the GPU idea:** don't design a GPU. Add GPU-side claims to the chip family instead. That is the cheapest way to make the "entire base" pay.

## Sources (opened 16 Nov 2026 unless noted)
- Georgia invention survey: https://innovate.gatech.edu/georgia-invention-survey/
- Rambus FY2025 results: https://investor.rambus.com/press-releases/press-release-details/2026/Rambus-Reports-Fourth-Quarter-and-Fiscal-Year-2025-Financial-Results/default.aspx ; 10-K: https://www.sec.gov/Archives/edgar/data/917273/000119312526057101/rmbs-20251231.htm ; segment split: https://stockanalysis.com/stocks/rmbs/revenue/
- Rambus royalty rates: https://www.rambus.com/european-commission-accepts-rambus-commitments-in-final-settlement/ ; https://www.eetimes.com/rambus-says-ddr-sdram-licensees-pay-3-5-royalty/
- HBM market: https://www.researchandmarkets.com/reports/6288341/high-bandwidth-memory-hbm-market-size-share ; https://news.skhynix.com/en/2026-market-outlook-focus-on-the-hbm-led-memory-supercycle/ ; https://www.sourcebyspec.com/news/hbm-revenue-share-in-2026-sk-hynix-at-50-samsung-closes-to-33.html
- Liquid cooling: https://www.globenewswire.com/news-release/2025/08/29/3141503/0/en/5-47-bn-data-center-liquid-cooling-markets-global-forecast-2025-2030-a-deep-dive-into-efficiency-and-sustainability-trends.html ; https://www.globenewswire.com/news-release/2026/2/4/3232076/0/en/data-center-liquid-cooling-market-report-2026-16-16-bn-opportunities-trends-competitive-landscape-strategies-and-forecasts-2020-2025-2025-2030f-2035f.html
- CPO market (secondary): https://hub.claight.com/statistics/co-packaged-optics-market
- 37 CFR 1.29: https://www.ecfr.gov/current/title-37/chapter-I/subchapter-A/part-1/subject-group-ECFR4c9a3a1a4f0d7cc/section-1.29
- Fees, licensing structure: `../prism-concept/lawyer-package/v3/06-LICENSING-MONETIZATION-MEMO.md`. LES, consumer rates and the brokered market: `../LICENSING-FIELDS-AND-IDEAS.md`. Chip numbers: `../prism-concept/ceiling-v4/CEILING-v4.md`. Scores and deadlines: `../../CHECK-SUMMARY-2026-11-16.md`, `../../00-CHECKLIST.md`.
- Reactor sources: see `REACTOR-CONCEPTS.md`.

## Not found or not checked
- Attorney fees, bench-demo cost and professional-search cost (the $1–3k figure is an unsourced estimate).
- Any comparable licence for an optical memory concept from a solo inventor.
- Mobile-DRAM and nuclear-I&C market sizes (not used as facts).
- 28 U.S.C. 1498 implications for NP-3 (not reviewed).

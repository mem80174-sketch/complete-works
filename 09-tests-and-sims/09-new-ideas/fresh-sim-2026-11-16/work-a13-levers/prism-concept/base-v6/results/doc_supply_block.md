### Reading the cost table
- **Per unit.** COGS per package is about $0.12–0.33M in T3 racks and $1.3–1.7M in a T4 Best rack (A). The large T4 Best packages carry more compute and HBM each.
- **Per TB/s.** COGS per TB/s falls with every tier: Gen-2 goes from $330–346 per TB/s (T3, cheapest) to $109–114 per TB/s (T4 Best, best-in-slot) (A). That is where the methods pay.
- **kW-parity pricing.** At the same $/kW as the reference rack, gross margin stays at about 65–74 % in every tier. The higher subsystem cost of the faster tiers is absorbed, and the buyer gets 3.2–15.0× the memory TB/s per kW for the same money.
- **Value-share pricing.** Keeping 10–25 % of the per-kW advantage lifts margin to about 77–94 % (A). The upper end assumes a buyer pays $82–174M for a 1 MW rack, which is untested. Treat it as a ceiling, not a forecast.
- **Production speed.**
  - First units: May 2028 (cheapest), Aug 2028 (in-between) and May 2029 (best-in-slot) (A: index months from Nov 2026).
  - Volume: 6–12 months after first units.
  - Capacity caps for this product alone: about 700–6,800 racks a year, depending on tier and allocation (A).

### Component supply map (as of 16 Nov 2026)

| Component (generic) | Where made today | Volume status | Single-source / concentration risk | Friendly alternates | Sources |
|---|---|---|---|---|---|
| Glass-core base (B2) | US (Georgia; first dedicated plant, Phase 1 12,000 m²/yr); Korea pre-production lines | Not in volume. The US plant is in customer qualification, targeting end-2026, after missing 2024 and 2025 targets. Korean lines target a 2027 pre-production start, with full volume 2028 or later; one maker is reported to have slipped to ~2030 | **High.** Effectively one supplier in volume window | Korea (two makers), Japan/Taiwan panel lines later; the bridge-based interposer (B0opt) as fallback base | [Korean Tech Texas](https://koreantechtexas.com/korean-glass-substrate-race-covington-georgia/); [Weekly Silicon](https://weeklysilicon.com/fabs/absolics-covington-ga); [TrendForce Sep 2026](https://www.trendforce.com/news/2026/09/23/news-boe-joins-glass-substrate-race-as-samsung-electro-mechanics-skc-lg-eye-2027-2028-ramp/); [TrendForce Jan 2026](https://www.trendforce.com/news/2026/01/13/news-lg-reportedly-delays-glass-substrate-commercialization-to-2030-on-demand-uncertainty/); [digitaltoday](https://www.digitaltoday.co.kr/en/view/125847/glass-substrate-market-big-tech-qualification-test-results-near-mass-production-timing-diverges) |
| Bridge-based interposer / large-package assembly (B0opt) | Taiwan (≈130k wafers/month end-2026, doubling by 2028) | In volume | **High.** One foundry dominates; capacity sold out to large buyers | US: Arizona OSAT advanced-packaging campus, Phase 1 production early 2028; Korea/Japan OSATs | [TrendForce](https://www.trendforce.com/news/2026/09/14/news-tsmc-reportedly-targets-22-2nm-16-3nm-capacity-boost-by-mid-2027-cowos-to-double-by-2028/); [Amkor IR](https://ir.amkor.com/news-releases/news-release-details/amkor-announces-new-site-us-semiconductor-advanced-packaging-and); [West Valley Post](https://westvalleypost.com/amkor-peoria-chip-campus-12-billion/) |
| HBM stacks | Korea (two makers, 83 % of HBM revenue Q2 2026); third maker Taiwan/Japan/Singapore | In volume, tight. First US HBM packaging (Indiana) starts volume Q3 2029 | **High.** Three suppliers, two in one country | US (Indiana, 2029), Japan/Taiwan (third maker) | [Counterpoint](https://counterpointresearch.com/en/insights/global-dram-and-hbm-market-share); [Yonhap](https://en.yna.co.kr/view/AEN20260903010700320); [Reuters](https://www.reuters.com/world/asia-pacific/sk-hynix-holds-groundbreaking-ceremony-4-billion-indiana-ai-chip-packaging-2026-08-27/); [SK hynix newsroom](https://news.skhynix.com/en/groundbreaking-ceremony-in-indiana/) |
| Silicon-photonics light tiles / optical engines | Taiwan (foundry co-packaged-optics platform in volume 2H 2026); US/Israel/Singapore specialty foundries | Ramping; optical-engine yield and packaging capacity named as bottlenecks | Medium–high | US and Singapore specialty photonics foundries; Europe research fabs | [TrendForce May 2026](https://www.trendforce.com/news/2026/05/18/news-tsmc-targets-2h26-coupe-on-substrate-nvidia-could-eye-long-term-substrate-deals-amid-cpo-push/); [TrendForce Jul 2026](https://www.trendforce.com/presscenter/news/20260727-13151.html); [CommonWealth](https://english.cw.com.tw/article/article.action?id=4958) |
| InP lasers (tray and shelf sources) | US, Japan, China, Europe | **Short.** Demand exceeds supply by >30 % in 2026, likely through 2027–28. A new US InP fab starts ramping mid-2028 | **High.** Plus the InP substrate and indium-chemical licences below | US (new 6-inch InP fab, 2028), Japan, Europe | [MLQ / Lumentum](https://mlq.ai/news/lumentum-says-ai-laser-demand-exceeds-supply-by-more-than-30-as-inp-capacity-lags/); [Lumentum IR](https://investor.lumentum.com/financial-news-releases/news-details/2026/Lumentum-Announces-New-U-S--Manufacturing-Facility-to-Produce-Advanced-Lasers-for-the-Worlds-Largest-AI-Data-Centers/default.aspx) |
| Indium / InP substrates, gallium, germanium | China dominant | Licensed exports. InP needs a Chinese export licence since 4 Feb 2025, with slow approvals. The US-specific Ga/Ge/Sb ban is suspended only **until 27 Nov 2026**, and licences are still required | **High.** Policy risk 11 days out | Non-China refiners (Japan, Korea, Canada, Europe); recycling; stockpile (A) | [Reuters Jun 2026](https://www.reuters.com/world/china/chinas-control-over-indium-phosphide-exports-threatens-ai-data-centre-rollout-2026-06-11/); [USGS MCS 2026](https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-indium.pdf); [Reuters Nov 2025](https://www.reuters.com/world/china/china-suspends-ban-exports-gallium-germanium-antimony-us-2025-11-09/); [MOFCOM 2025 No. 72](https://www.mofcom.gov.cn/zwgk/zcfb/art/2025/art_5c68985a6b1a46778e2e8dbff1bb1601.html) |

**What single-source risk does to the tiers:**
- The cheapest and in-between tiers depend on Taiwan advanced packaging, Korean HBM and InP lasers.
- Best-in-slot adds glass-core supply, which is not yet in volume.
- Every tier keeps the bridge-based interposer as a fallback base, since all three bases stay claimed as embodiments. That fallback is the main hedge for best-in-slot.
- Tray + shelf backup also lets a shelf-only build ship if InP tray sources are short. This is an implementation option.

### US tariffs and trade deals (as of 16 Nov 2026)
- **Section 232 duty on chips.** Proclamation of 14 Jan 2026, effective 15 Jan 2026: a 25 % duty on advanced chips in two narrow performance/DRAM-bandwidth bands. These cover H200/MI325X-class parts (TPP 14,000–17,500 with 4,500–5,000 GB/s; TPP 20,800–21,100 with 5,800–6,200 GB/s).
  - The duty does **not** apply to imports for US data centres, US R&D, US startups, US public-sector use and other listed uses.
  - The White House said broader chip tariffs may follow.
  - These products are well above both bands. As read, the duty does not apply unless the bands are widened. Re-check before any import.
  - Sources: [White House proclamation](https://www.whitehouse.gov/presidential-actions/2026/01/adjusting-imports-of-semiconductors-semiconductor-manufacturing-equipment-and-their-derivative-products-into-the-united-states/); [fact sheet](https://www.whitehouse.gov/fact-sheets/2026/01/fact-sheet-president-donald-j-trump-takes-action-on-certain-advanced-computing-chips-to-protect-americas-economic-and-national-security/); [CBP CSMS #67400472](https://content.govdelivery.com/accounts/USDHSCBP/bulletins/4047318); [Annex](https://www.whitehouse.gov/wp-content/uploads/2026/01/2026SemiConductor.prc_.rel-ANNEX.pdf).
- **US–Taiwan agreement (15 Jan 2026).**
  - Reciprocal tariff on Taiwanese goods capped at 15 %.
  - Taiwanese firms building US chip capacity may import 2.5× planned capacity free of Section 232 duty during construction, and 1.5× after completion.
  - Taiwan commits $250B in direct investment plus $250B in credit guarantees.
  - Sources: [Commerce fact sheet](https://content.govdelivery.com/accounts/USDOC/bulletins/4049bf0); [Reuters](https://www.reuters.com/world/china/us-taiwan-reach-trade-deal-focused-semiconductors-commerce-department-says-2026-01-15/); [CNBC](https://www.cnbc.com/2026/01/15/us-taiwan-chips-deal-china.html).
- **US–Korea (joint fact sheet, 13–14 Nov 2025).** Future Section 232 chip tariffs will give Korea terms no less favourable than any partner with equal or larger chip trade, which Korean officials read as no worse than Taiwan. Sources: [White House](https://www.whitehouse.gov/fact-sheets/2025/11/joint-fact-sheet-on-president-donald-j-trumps-meeting-with-president-lee-jae-myung/); [Korea Times full text](https://www.koreatimes.co.kr/foreignaffairs/20251114/full-text-joint-fact-sheet-on-korea-us-trade-deal).
- **China-origin chips.** These carry Section 301 duties on top of other tariffs. The rate is not re-verified in this pass, so confirm it before quoting (open item).

### US export controls, EAR/BIS (as of 16 Nov 2026)
- **The product itself.** These packages far exceed the advanced-computing thresholds (ECCN 3A090/4A090 class). Expect licence requirements for many destinations. HBM is controlled under 3A090.c.
  - License Exception HBM (15 CFR 740.25) covers only HBM below 3.3 GB/s/mm² bandwidth density, under exporter and packaging-site conditions. Whether these HBM stacks qualify is a counsel item.
  - Sources: [eCFR 740.25](https://www.ecfr.gov/current/title-15/subtitle-B/chapter-VII/subchapter-C/part-740/section-740.25); [Federal Register 2024-28270](https://www.federalregister.gov/documents/2024/12/05/2024-28270/foreign-produced-direct-product-rule-additions-and-refinements-to-controls-for-advanced-computing).
- **China/Macau (rule effective 15 Jan 2026).**
  - Case-by-case review applies only to chips below TPP 21,000 and below 6,500 GB/s DRAM bandwidth, with certifications and a 50 % volume cap.
  - Anything above those levels, which includes all tiers here, stays under the stricter policy.
  - Source: [Federal Register 2026-00789](https://www.federalregister.gov/documents/2026/01/15/2026-00789/revision-to-license-review-policy-for-advanced-computing-commodities).
- **New interim final rule (16 Nov 2026, today).**
  - Licence now required for advanced chips to Indonesia, Malaysia, Singapore, Thailand and Brazil, unless the end user's ultimate parent is US-headquartered (with reporting).
  - Restrictions on overseas data centres that supply significant compute to firms headquartered in D:5 countries or Macau.
  - Tighter presumptions for foundries and packagers.
  - Formal rescission of the AI diffusion rule.
  - The rule takes effect on Federal Register publication.
  - Sources: [BIS IFR text](https://www.bis.gov/media/documents/rin-0694-ak50.pdf); [KPMG](https://kpmg.com/us/en/taxnewsflash/news/2026/11/commerce-advanced-semiconductor-export-controls.html); [Fortune](https://fortune.com/2026/11/16/new-commerce-rule-nvidia-chip-singapore-malaysia-china/).
  - Note: Singapore is a HBM packaging site for one supplier. Moving controlled items there now needs a licence check.
- **Technology, not just hardware.** Licensing the methods, or sharing design files with foreign persons (including foreign staff in the US), can be a controlled export of technology (deemed export). **Flag for counsel before any licensing talks.** This is not legal advice.

### Allied vs restricted countries (making and selling)

| Group | Countries (examples) | Make | Sell | Notes |
|---|---|---|---|---|
| Core allied, deal-covered | US, Taiwan, Korea, Japan | Yes (all key steps exist here) | Yes, licence checks per EAR | Taiwan/Korea tariff terms above; Japan holds HBM, laser and substrate supply |
| Allied, other | EU members, UK, Canada, Australia | Partial (photonics, lasers, research fabs) | Generally yes, licence checks per EAR | Friendly alternates for lasers and photonics |
| Licence-required since 16 Nov 2026 | Indonesia, Malaysia, Singapore, Thailand, Brazil | Assembly/test only with licence diligence | Licence needed unless US-parent end user | Diversion-risk countries named in the IFR |
| Restricted | China, Macau, other D:5 (e.g. Russia, Iran, North Korea) | No | No (presumption of denial above thresholds; remote-access limits) | Also the main source of indium, gallium and germanium inputs |

Country groups are summarised from the cited rules. Confirm the current Supplement 1 to Part 740 lists before acting.

### Friendly-country sourcing plan (implementation options)
1. **Base.** Dual-qualify the glass-core base (US plant plus one Korean line) and keep the bridge-based interposer as a claimed fallback. Use US packaging (Arizona, 2028) where the timeline allows.
2. **HBM.** Contract two of the three makers. The US Indiana site (2029) covers the Gen-2 best-in-slot volume window.
3. **Lasers.** Source tray lasers from at least two InP makers in US/Japan/Europe. Keep the rack-shelf backup in the design so either source can carry the rack.
4. **Minerals.** Qualify non-China indium and InP substrate supply, and hold a buffer stock (A: size to cover the ramp). Watch the 27 Nov 2026 end of the Ga/Ge/Sb ban suspension.
5. **Sales.** Sell first into US and core-allied data centres. US data-centre imports are outside the Section 232 duty as read.

### Cost/supply limits
- All $ figures are estimates from public anchors and stated assumptions. Each "(A)" column moves with its assumption.
- The 20 % subsystem share and the value-share range matter most.
- No supplier quotes were requested and nothing was sent.
- Policy facts are as of 16 Nov 2026 and change often. Today's BIS rule may be amended on Federal Register publication.
- The 12-site Gen-2 T4 Best build is not costed separately. It uses 8 packages instead of 7, with fewer tiles each.

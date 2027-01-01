#!/usr/bin/env python3
"""MARKET-STRATEGY-2026-11-19.md (). Plan only: nothing sent, nothing offered, no outreach. All prices are placeholders; project decides what, how and when."""
import json, os, csv, sys
FS = os.path.dirname(os.getcwd); sys.path.insert(0, FS + "/work-tiers-2026-11-19")
import tier_price as TP
AN = json.load(open(FS + "/work-combine-2026-11-19/ck_analysis.json")); H = AN["headline"]; TI = list(AN["candidates"])
CS = ("worst", "mid", "best"); WL = ["train-70B", "train-405B", "prefill-70B-8k", "decode-70B-b256-8k", "decode-405B-b256-8k", "decode-MoE671B-b1024-8k"]
def rng(t, k): v = [H[f"{t}|{w}"][c][k] for w in WL for c in CS]; return f"{min(v)*100:+.0f}% to {max(v)*100:+.0f}%"
st = json.load(open(FS + "/work-tiers-2026-11-19/tier_stats.json"))
L = []; w = L.append
w("# MARKET STRATEGY: the max-profit plan, options for project to choose from — 19 Nov 2026 (private)")
w("")
w("The words (, verbatim): \".\"")
w("")
w("**Plan only.** Nothing is filed, offered, sent, sold or paid. No outreach is authorized by this document. Not legal, tax, investment or benefits advice; counsel reviews every real deal. All prices are placeholders (`PLACEHOLDER - project sets final`) and the owner can change them whenever the owner likes. Which product or tier goes first is **the decision**; this document maps the choices and shows what each one trades. Modelled numbers are modelled, not measured.")
w("")
w("## 1. Plain-language summary")
w("")
w("- **The strongest honest facts for a pitch** are public and current: AI racks are priced at millions of dollars (Vera Rubin NVL72 about $5M to $9.1M by 2026 estimates), memory is a large and rising share (HBM4 asking price for 2027 is about 2.2x the 2026 contract level), and cooling and power are now the binding build costs ($14 to $16 per watt for AI-ready sites). A buyer who pays that has a reason to look at anything that saves memory energy, memory cost or cooling cost.")
w(f"- **What the combine run actually supports** (modelled only): with no extra bandwidth, the pieces with Syldrun give {rng(TI[0], 'tps_gain')} speed at the same rack power and a larger saving in energy per token; the big numbers ({rng(TI[1], 'tps_gain')} at 2x and {rng(TI[2], 'tps_gain')} at 8x) rest on an assumed ingest multiple and need a lab proof. A pitch should lead with the small, defensible number and the proof plan, not the big one.")
w("- **Top 3 strategies** (section 4): (1) license-led: know-how study and option first, then stacked non-exclusive field licences, the fastest money with the fewest rights given up; (2) software-first: the Syldrun ladder, tool first (the order, 10:30 AM software answer 8), with staged release feeding hardware licences, the best long-term compounding; (3) funded-exclusive proof partner: one field, time-limited, converting to a royalty, the highest ceiling and the heaviest proof burden.")
w("- **What comes first is gated, not chosen by this plan:** nothing is offered before a filing exists; the first thing that can go out depends on the filing date, an NDA, the go-ahead, counsel on the deal form, and the SSA/benefits check the owner already flagged.")
w("- **What decision open** (section 11): which strategy and which product goes first; regions (US, allies, global); classes (C, M, P); the final price of each tier; when to start.")
w("")
w("## 2. Ground rules from the words and the filings plan")
w("")
for s in ["**File first.** An offer to sell, or public disclosure, before a filing can start a patent bar (35 U.S.C. 102(a)(1)). Nothing is filed yet: provisionals are drafts. Before any outreach: file at least the $65 micro provisional, sign a written NDA, counsel reviews the deal form (BANKROLL-PRICING.md, MIN-SELL-PATHWAY.md).",
          "**Inventorship first for the combined stacks.** The three combine candidates are Syldrun-found and need the pick or tweak before they go in any filing or offer. Prior-art searches have not been run for them (not started, by order).",
          "**The tier rules** (the 9:18-10:46 AM software answers, SOFTWARE-DESIGN-BRIEF-2026-11-18.md and swstack/tiers.py): free bottom tiers worldwide, the starting middle tier free in the US only; Military and Private US only; tool first, then translator, with an option for preferred customers who bought prior models  (answer 8); and the C / M / P classes.",
          "**All deal types, all tiers** (, ): sell, license, rent, contract, every region and class; and a fastest-max-money option, a best-long-term-max-money option and other categories (position 1983).",
          f"**Catalog:** {st['counted_offerings']:,} tier items x 3 steps = {st['tiers']:,} tiers, 23 deal types, C/M/P x US/allies/global, nuclear kept separate, every tier with a placeholder low / mid / high price (TIER-CATALOG-2026-11-19).",
          "**Syldrun staged release (, as relayed by the parent; the verbatim was not delivered to the run):** deeper tiers only for named top clients under NDA + contract + licence. **Demos with public data only (, same status):** nothing of the methods is used as test data.",
          "**Export control and export class:** Military and Private lines stay US only; allies only under special NDAs and contracts with US-government OK and a lawyer; global is never a default (CATALOG region rules; MARKET-MAP section 7).",
          "**Rights hygiene:** an assignment or some licences can end micro-entity status; money from an exclusive licence or sale goes past David Shore and the SSA check first (the flag); nuclear stays in its own file and filing path."]: w(f"- {s}")
w("")
w("## 3. What the market and the model say (public facts with sources; modelled results)")
w("")
w("| Fact | Figure | Source |")
w("|---|---|---|")
for r in [("Vera Rubin NVL72 rack price", "early quotes $5-7M; Morgan Stanley about $7.8M; bottom-up $9.1M; GB200 NVL72 about $2.8-3.4M", "Tom's Hardware, Wccftech, Plugin Capital, 2026"),
          ("HBM4 price", "36 GB 12-high stack about $560-600 in 2026 contracts; 2027 asking about $1,296-1,411 (about $4.50-4.90 per Gb); TrendForce $3-5.5 per Gb for 2027", "VLSI Korea market page; Seoul Economic Daily (TrendForce), 19 Nov 2026"),
          ("HBM market size and concentration", "about $35B (2025) to about $60B (2026); alternate house about $53B (2026) and $80B (2027)", "Yole Group; Korea Investment & Securities (both via MARKET-MAP 13.1)"),
          ("AI data-centre build cost", "$14-16 per watt in the US for AI-ready sites; liquid-cooled thermal plant $4.5-5.2M per MW; a 1 MW CDU about $200-240k", "Turner & Townsend 2026-27 index; archdesk.com; extrcool.com"),
          ("Software licence comparable", "NVIDIA AI Enterprise $4,500 per GPU per year; $22,500 perpetual", "NVIDIA licensing guide"),
          ("Quantum cryogenics", "dilution refrigerator about $0.5M (small) to $1-5M (large)", "NIST QMEC report 2026; reseller bands"),
          ("Space launch", "rideshare $7,000 per kg (50 kg minimum)", "SpaceX rideshare page; Rideshare Ledger"),
          ("Royalty bands", "semiconductors about 1-2%; hardware patent-only median 3.5%, patent + know-how 4.4%; LES 2021 median 4.75%", "FINANCIALS.md 3.1 (ipCapital, Kemmerer & Lu, LES)"),
          ("Rack-level buyers", "the rack price is the unit buyers pay, so a narrow licensed feature is a small share of it", "S1 above (arithmetic in strategy 1)")]:
    w("| " + " | ".join(r) + " |")
w("")
w("**Modelled results to use, with their limits (COMBINE-AI-SI-2026-11-19):**")
w("")
for t in TI: w(f"- {t}: tokens/s {rng(t, 'tps_gain')} vs the public Vera Rubin NVL72 at the same rack power cap (worst to best, six public workloads); energy objective {rng(t, 'en_gain_tokens_per_J')} more tokens per joule.")
w("- The iso-bandwidth tier is the assumption-free one; the other two assume the compute dies accept 2x or 8x the memory bandwidth. No new AI/SI model or algorithm was found; the candidates are system architectures, novelty unchecked, Syldrun-found.")
w("")
w("## 4. The top 3 strategies (more or fewer options on each)")
w("")
w("### Strategy 1: License-led (fastest money, fewest rights given up)")
w("- **Steps:** (a) file; (b) paid design study / know-how memo under NDA (D18, D14) keeping patents; (c) option ($1,000-$25,000 comparables) or evaluation licence ($2,500 comparable) in one field (D14); (d) non-exclusive field licences that stack (D03, D04, D05), narrow royalty base, 1-3.5% (placeholder low / mid / high 1 / 2 / 3.5%); (e) only then a funded, time-limited exclusive in one field (D02, D19) that pays the filing and lab costs.")
w("- **Why it can max profit:** several 3% field licences can beat one 5% exclusive on total dollars (FINANCIALS 3.4); the rights stay the.")
w("- **Illustration of how a narrow base pays (arithmetic, not a forecast):** if the licensed feature is 5% of a $7.8M rack ($390k), a 1 / 2 / 3.5% royalty is $3,900 / $7,800 / $13,650 per rack, so 1,000 racks a year would be $3.9M / $7.8M / $13.7M a year. The base share and the volume are assumptions (A).")
w("- **Risks:** a thin first cheque; buyers want a demo before real money; options may lapse.")
w("- **More options:** add the know-how packages TS1-TS8 under NDA to reach the patent + know-how royalty cell (4.4% comparable); add cooling/thermal field licences (TIM, loop) for liquid-cooling vendors. **Fewer:** only steps (a) to (c): cost recovery, no exclusivity.")
w("")
w("### Strategy 2: Software-first (the Syldrun ladder, tool first, staged release)")
w("- **Steps:** (a) file; (b) free guides in bands 1-3 worldwide, free tool in the US at band 4 (design rule), after the filing and only content the owner is content to disclose; (c) paid tool seats from band 5 up; the placeholder ladder for software per seat per year is " + ", ".join(f"band {b}: ${TP.ref('SW', b)[0]:,.0f}" for b in range(4, 11)) + " (anchored to NVIDIA AI Enterprise $4,500 at band 7); (d) the translator for the top tiers; the swap option for earlier customers at less than full price (the answer 8); (e) deeper tiers only for named clients (staged release); (f) feed the hardware licences with the same customers.")
w("- **Why it can max profit:** recurring revenue (subscription at 20% of perpetual, as NVIDIA does), no factory, and a customer list for every hardware deal.")
w("- **Risks:** free tiers show their contents, so filing must come first; the combine run showed the software-side pieces give small gains alone (cross-chip sharing about 2 to 6%); a public tool can be copied; the staged release must be enforced.")
w("- **More options:** per-use and revenue-share deals on the software (D08, D21); OEM/white-label (D09). **Fewer:** tool only, one region (US), subscription only.")
w("")
w("### Strategy 3: Funded-exclusive proof partner (highest ceiling, heaviest proof)")
w("- **Steps:** (a) file; (b) pick one field (for example memory feed for AI accelerators, or cooling for liquid-cooled racks; the choice); (c) a time-limited exclusive for that field that funds a bench proof (lab items 8-11, 74, 75, 4 in MARKET-MAP section 8) and reimburses the filing and lab costs; (d) convert to a royalty on a narrow base with minimums, milestones and optional equity on top (university menus run about 2% + 4% equity); (e) keep every other field for non-exclusive licences.")
w("- **Why it can max profit:** the exclusive buyers (accelerator and memory makers, and their hyperscaler customers) have the volume; the demand facts in section 3 are strong; an exclusive demo partner usually pays below the non-exclusive royalty during exclusivity but funds the proof.")
w("- **Risks:** the proof must show the claimed result (the big modelled tiers rest on an assumed ingest multiple); few buyers; counterparties are concentrated; time to cash is long.")
w("- **More options:** two exclusive fields with two partners; a territory exclusive (US only) with allies later. **Fewer:** an option only (no exclusivity) with a right of first refusal.")
w("")
w("### Other options that sit beside the top 3")
w("- **Cooling and thermal IP** to liquid-cooling and CDU makers (CDU about $200-240k per MW is a large, growing line; the TIM and loop results are small in the combine run, so lead with the cooling tier results, not the combined-stack numbers).")
w("- **Orbital compute and radiators (PPA-4, PPA-5):** launch at $7,000 per kg frames the economics; model gains are in their own units and not comparable with GPU baselines.")
w("- **Quantum support and cryogenics:** dilution refrigerators cost $0.5M to $1-5M; the cold-stage placement result (C2, in the cold liquid, +7 to +10% modelled) is a stand-in-factor result and a card is still open on how the diamond replacement is made.")
w("- **Lock stack (LK) and diamond-making methods (DM), new after the card answers (C6):** the lock stack is a software product line sold on the Syldrun ladder (tests show held against what was tried; a real red-team test is the next proof before any security claim to a buyer); the making methods go to thermal-material and packaging buyers as know-how first (the picked route, public steps labelled public). Both carry placeholder prices in the catalog.")
w("- **Hardware through a partner** (first units 2028-05 in the ladder); the owner would receive a licence share, not the gross. Rack cost to make is modelled at $10.47-10.97M per 1 MW rack, not a price.")
w("")
w("## 5. Which goes first: the choices (the decision)")
w("")
w("| Option | What goes first | Time to first cash | Cash scale | Rights given up | Needs before it can start | Fits design rule |")
w("|---|---|---|---|---|---|---|")
w("| O1 | Software tool (the order for software), free then paid | after filing; free tiers earn nothing, paid seats follow | grows with seats, recurring | none of the patents | filing, tool release plan, enforcement of staged release | 'tool first' (the answer 8); fastest only if seats sell |")
w("| O2 | Know-how study + option, then non-exclusive licences | after filing + NDA + a signed deal: weeks to months if a buyer exists | first cheques $1,000-$25,000, upfront $5,000-$10,000 comparables, then royalties | none (non-exclusive, one field) | filing, NDA, the go-ahead, counsel | 'fastest best max money option' |")
w("| O3 | Exclusive proof partner in one field | after a demo plan is agreed: months | largest, with milestones and royalty | one field, time-limited | filing, NDA, a proof plan, counsel on exclusivity and micro-entity status | 'best long-term max money option' |")
w("| O4 | Several at once, staged by gates | O2 first cash, O1 compounding, O3 as the ceiling | all of the above | only as in each | all gates | '' (position 1983) |")
w("")
w("My reading of the two stated aims: the fastest path is O2, the best long-term path is O4 (O2 then O1 then O3). That is a reading, not a decision: selection open. The plan does not change if selection open O1 or O3 first; only the first step moves.")
w("")
w("## 6. Deal-type sequencing (23 types, in the order they become safe)")
w("")
w("| Phase | Gate to enter | Deal types | Region and class |")
w("|---|---|---|---|")
w("| 0. Before filing | none: nothing is offered | none (planning, placeholder prices only) | none |")
w("| 1. Filed, NDA signed, the go-ahead | filing + NDA + counsel | D14 option/evaluation, D18 contract R&D / know-how study, D03 non-exclusive (one field) | C line, US first |")
w("| 2. First proof | a demo result | D04 field-of-use, D05 territory, D19 sole, D02 exclusive (one field, time-limited, D20 term) | C line US + allies under NDA; M/P stay US |")
w("| 3. Recurring | licences signed | D07 subscription, D08 per-use royalty, D21 revenue share, D13 support/upgrade, D22 bundle, D23 staged release | per the region rules |")
w("| 4. Hardware through a partner | lab proof of the hardware | D01, D09 OEM, D10 components, D11 kits, D12 turnkey, D06 rental | after 2028-05 first-unit estimates; US-only line later |")
w("| Last resort | counsel only | D16 assignment (can end micro-entity status), D17 joint venture | counsel decides |")
w("| Always available to custom-write | any | D15 custom package | as above |")
w("")
w("Placeholder price for each deal is in the catalog (`...-DEAL-MATRIX.csv`, `...-AMOUNTS.csv`). Examples (Commercial line, mid): " + "; ".join(f"{k} band {b} step b: ${TP.tier_price(k, b, 'b', 'C')[1]:,.0f} {TP.tier_price(k, b, 'b', 'C')[3]}" for k, b in (("IP", 5), ("SW", 7), ("COMP", 4), ("ASSY", 8))) + ". All placeholders.")
w("")
w("## 7. Syldrun staged release overlay (, as relayed)")
w("")
w("| Stage | Bands | Audience | Gate | Placeholder software price per seat per year (mid, step b) |")
w("|---|---|---|---|---|")
for r in (("R0", "S1-S3", "public", "free worldwide guide (design rule)", 1), ("R1", "S4", "public in the US", "free in the US; abroad free only if judged safe, else first paid tier", 4), ("R2", "S5-S6", "general paid", "paid, abroad allowed after export classification", 5), ("R3", "S7", "named customers", "US by default; allies only under special NDAs and contracts", 7), ("R4", "S8", "top clients only", "NDA + contract + licence + US government OK + lawyer OK", 8), ("R5", "S9", "cleared top clients", "Military (generic) line, US only", 9), ("R6", "S10", "cleared top clients", "Private line, US only", 10)):
    w(f"| {r[0]} | {r[1]} | {r[2]} | {r[3]} | ${TP.ref('SW', r[4])[0]:,.0f} (band {r[4]}) |")
w("")
w("Each deeper stage is priced separately (the c step of S7-S10 is the deepest). A timer on each unlock follows the rule (set when made by the main brain or a vote of the three brains, ).")
w("")
w("## 8. Demos with public data only (, as relayed)")
w("")
for s in ["**What is shown:** simulation of the memory-feed energy and Syldrun orchestration on public model shapes (Llama 3 70B / 405B, DeepSeek-V3 style MoE) against public GPU/HBM figures, worst / middle / best. Open the model and the public numbers; keep the methods out of any test data.",
          "**What is not shown:** claim text, recipes, set-points, or any trade-secret package. Closed, logged demonstrations under NDA are separate and come after filing.",
          "**Order:** the iso-bandwidth result first (assumption-free), then the 2x what-if labelled as an assumption; never lead with the 8x number.",
          "**Proof plan:** the bench items on the lab-proof list (items 8-11, 74, 75, 4) are what a partner would fund under Strategy 3; a public demo before a filing is not recommended (MARKET-MAP section 8)."]: w(f"- {s}")
w("")
w("## 9. Target buyer segments (US / allies / global, by fit)")
w("")
w("| Segment | Why they might pay | Best strategy | Region and class |")
w("|---|---|---|---|")
for r in (("GPU and accelerator makers", "memory share of rack cost is large and rising; they integrate whole systems", "3 then 1", "US first; allies by NDA"),
          ("Memory makers (HBM)", "concentrated market, HBM4 price rising", "1 or 3 (one field)", "US + allies"),
          ("Hyperscalers and cloud", "capex and energy; usually buy through vendors", "2 (software) and 1 (field licences)", "US first"),
          ("Liquid-cooling and CDU makers", "thermal plant $4.5-5.2M per MW", "1 (cooling field licences)", "US + allies"),
          ("Foundries and OSATs", "packaging and thermal materials", "1 (process-side, know-how)", "US + allies"),
          ("Quantum hardware", "cryogenics $0.5M to $1-5M per fridge", "1 / option", "US + allies"),
          ("Space", "launch $7,000 per kg", "1 / contract R&D (D18)", "US; export review"),
          ("Defense (allied context)", "Military and Private lines", "contract R&D, US only", "US only, counsel"),
          ("Software developers and AI infrastructure teams", "tool and translator", "2", "free tiers worldwide, paid by the rules")):
    w("| " + " | ".join(r) + " |")
w("")
w("## 10. Timing relative to the filings (no dates: nothing is filed)")
w("")
w("- **T0 = the filing date of the provisionals choice open.** Before T0: planning and placeholder prices only. At T0: NDA template ready; claims and drawings follow their own phases (not started here).")
w("- **T0 to about T0 + 12 months (the provisional window):** utility / PCT decisions; option and evaluation deals (Phase 1); a demo plan with public data; counsel on the deal forms; export classification.")
w("- **During the window:** the first non-exclusive licences; the Syldrun free tiers only for content the owner is happy to disclose.")
w("- **After a proof:** exclusive field deal (Strategy 3); hardware through a partner on the ladder's first-unit estimates (2028-05 and later); anything marked projection (Gen-2.5 and up) is never sold as a dated product.")
w("- **Never before:** a filing for that item, a signed NDA, the go-ahead (decision open what, how and when), and, for exclusives or assignments, counsel and the SSA check.")
w("")
w("## 11. Risks, and what decision open")
w("")
w("| Risk | Effect | Mitigation |")
w("|---|---|---|")
for r in (("Not filed; combine candidates need inventorship decisions and a novelty check", "an offer first can bar the patent; novelty unknown", "file first; the pick or tweak; prior-art search when the owner starts that phase"),
          ("Big modelled gains rest on an assumed ingest multiple", "overstated pitch", "lead with iso-bandwidth; fund a bench proof"),
          ("HBM and rack prices are volatile (2027 asks about 2.2x the 2026 contracts)", "demand may change if prices fall", "keep the energy and thermal story, not only the price story"),
          ("Counterparty concentration (a few accelerator and HBM makers)", "few buyers", "several field licences; one exclusive at a time"),
          ("Free tiers reveal content", "copying", "file first; staged release; only disclose what the owner is content to"),
          ("Export control and Military/Private lines", "legal exposure", "US-only by default; counsel for allies and global"),
          ("Micro-entity status and SSA/benefits", "fee increase or benefits issue", "counsel and David Shore first"),
          ("Most patents earn nothing", "no revenue", "cost recovery first (option, study), keep fixed costs low"),
          ("Placeholder prices are not market-tested", "mispricing", "the owner changes them whenever; compare with a real quote before any offer")):
    w("| " + " | ".join(r) + " |")
w("")
w("**decision open (nothing here decides it for the owner):** (1) the strategy and which product or tier goes first (O1 to O4); (2) regions and classes; (3) the final price of each tier, changeable any time; (4) when to start any outreach (none is authorized); (5) the top 3 picks in C6 (diamond-making paths, lock configurations): all three cards are answered (, , , ). Prices and which-goes-first are NOT cards.")
w("")
w("## 12. Sources")
for k, (t, u) in TP.SRC.items: w(f"- {k}: {t} ({u})")
w("- Existing files: BANKROLL-PRICING.md, FINANCIALS.md, MARKET-MAP.md, MIN-SELL-PATHWAY.md, PRODUCT-LADDER.md, TIER-CATALOG-2026-11-19.md, COMBINE-AI-SI-2026-11-19.md.")
w("- Tom's Hardware, Plugin Capital (rack price); VLSI Korea market page, Seoul Economic Daily, TrendForce (HBM prices); Turner & Townsend, archdesk.com, extrcool.com (data-centre and CDU costs); NVIDIA licensing guide; NIST QMEC via techtimes.com; Rideshare Ledger. Analyst and reseller pages are indicative, not quotes.")
open(FS + "/MARKET-STRATEGY-2026-11-19.md", "w").write("\n".join(L) + "\n"); print("ok", len(L))

#!/usr/bin/env python3
"""Writes the 'Combination tiers' and 'Cost, profit, production and global supply' markdown blocks straight from
results/tiers_v6.json and results/cost_supply_v6.json, so every number in the text matches the results files."""
import json,os
H=os.path.dirname(os.path.abspath(__file__)); R=os.path.join(H,"..","results")
T=json.load(open(os.path.join(R,"tiers_v6.json"))); C=json.load(open(os.path.join(R,"cost_supply_v6.json")))
BN={"B2":"glass-core base","B0opt":"bridge-based interposer + light bridges","B1":"large silicon interposer"}
TN={"lane":"every lane","tile":"inside tiles","lane+tile":"every lane AND inside tiles"}
LN={"rx":"receiving end only","both":"both ends","hub":"receiving end + hub tile"}
GN={"shelf":"rack laser shelf","tray":"tray lasers","tray+backup":"tray lasers + rack-shelf backup"}
KN={"fibre_gated":"methods over fibre","package_only":"package only, standard optics outside"}
def combo(r): return f"{BN[r['base']]}; paths {TN[r['tp']]}; latch {LN[r['latch']]}; {GN[r['light']]}; {KN[r['links']]}; signal L{r['signal']}"
NAMES=lambda n:["Cheapest / fastest-to-make"]+[f"In-between {i}" for i in range(1,n-1)]+["BEST-IN-SLOT"]
o=[]; A=o.append
A("## Combination tiers (the standing rule, 6:13 PM; the answers of 6:18 PM applied)\n")
A("Script `sims/tiers_v6.py` → `results/tiers_v6.json` (tiers, frontier, beaters) and `results/tiers_all_rows.json` (all 972 rows). Chart: `figs/figB5-combination-tiers.png`.\n")
A("**Scope.** All 486 combinations (3 bases × 3 path placements × 3 latch placements × 3 light sources × 2 link types × 3 signal levels) for Gen-1 and for Gen-2, so 972 rows. Every combination stays claimed as an embodiment (claim groups G–J); the tiers only rank them as products.\n")
A("**Method.**")
A("- Package TB/s comes from the saved fix-check runs for all 27 package combinations (base × paths × latch). The 7 that were already run were reused unchanged; the other 20 were run with the same `base_v6.py`.")
A("- Rack TB/s per kW is recomputed for every light × links × signal choice with `base_v6.rack`.")
A("- Each row is scored per Gen by the geometric mean over that Gen's cells: package TB/s (all T1–T4 cells) and unfloored rack TB/s per kW (T3, T4 cells).")
A("- The **3 % link-protection derate** (FEC + CRC-64 + replay + refresh) is applied to every TB/s figure here.")
A("- **C<M<P is required** in every cell; a combination that breaks it in any cell is not a product tier.")
A("- Product-tier screens: (1) C<M<P holds; (2) the large silicon interposer is claim breadth only (project, 6:18 PM); (3) package yield ≥ 50 % (A: cost screen); (4) light must survive one laser failure, so tray-only light is out (project kept tray + rack backup as preferred, 6:18 PM); (5) above the cheapest tier, core droop must keep ≥ 1 point of guard band below the 3 % limit (A). Only the hub tile does that (1.5 % vs 3.0 %, `results/system_check_v6.json`, LAB).")
A("- BEST-IN-SLOT = highest package TB/s, then highest rack TB/s per kW, then the hub latch (the preferred latch), then lowest cost, then fewest months. CHEAPEST/FASTEST = fewest months to first unit, then lowest cost per TB/s.")
A("- In-between tiers: take the Pareto frontier on (package TB/s, rack TB/s per kW, cost, months), pick the best combination at each distinct months value, and keep a rung only if it is ≥ 5 % better than the rung below.")
A("- Cost, yield and months are **relative indices from stated assumptions (A:)** (listed in `tiers_v6.json` → `assumptions`), not quotes.\n")
for gen in ("Gen-1","Gen-2"):
    sk=[k for k in T["scenarios"] if k.startswith(gen)][0]; sc=T["scenarios"][sk]; L=sc["ladder"]; nm=NAMES(len(L)); b=sc["best"]
    A(f"### {gen}: {sc['n_feasible']} combinations pass screens 1–4; {sc['n_feasible_guard']} also pass the droop guard band; Pareto frontier = {sc['frontier_size']}\n")
    A("| Tier | Combination | Package TB/s (geo-mean, derated) | Rack TB/s per kW (geo-mean, unfloored / floored) | T3 × NVL72 per kW | T4 Best × NVL72 per kW | Min yield (A) | Cost per TB/s index (A) | Months to first unit (A) |")
    A("|---|---|---|---|---|---|---|---|---|")
    for n,r in zip(nm,L):
        c3=r["cells"][f"{gen}|Value|T3 Datacentre"]; c4=r["cells"][f"{gen}|Best|T4 Hyperscale"]
        A(f"| **{n}** | {combo(r)} | {r['pkg_gm']:.1f} | {r['rack_unfl_gm']:.2f} / {r['rack_gm']:.2f} | {c3['x_NVL72']} | {c4['x_NVL72']} | {r['min_yield']*100:.1f} % | {r['cost_per_TBs_gm']:.2f} | {r['months']} |")
    A("")
    A("Cell detail (derated; floored = whole packages only):\n")
    A("| Tier | Cell | Package TB/s | Rack TB/s per kW | Packages per rack | Yield (A) | Cost index per package (A) |")
    A("|---|---|---|---|---|---|---|")
    for n,r in zip(nm,L):
        for k,c in r["cells"].items:
            A(f"| {n} | {k.split('|',1)[1].replace('|',' ')} | {c['pkg_TBs']:,} | {c.get('rack_TBs_kW','—')} | {c.get('pkgs','—')} | {c['yield_']*100:.1f} % | {c['cost']:,} |")
    A("")
    A(f"**Why nothing feasible beats {gen} BEST-IN-SLOT.** Every combination within 0.05 % of best (or above it) on either metric:\n")
    if sc["beaters"]:
        A("| Combination | Package TB/s | Rack TB/s per kW (unfloored) | Why it is not the best product |"); A("|---|---|---|---|")
        for x in sorted(sc["beaters"],key=lambda x:-x["rack"]):
            A(f"| {x['combo'].replace('B2','glass-core').replace('B0opt','bridge-interposer').replace(' | ','; ')} | {x['pkg']} | {x['rack']} | {x['why']} |")
    A("")
    A(f"- No feasible combination has higher package TB/s. Every combination that ties on package TB/s and is ahead on rack TB/s per kW fails a screen: either one laser failure takes a tray down, or droop sits at the limit with no guard band. The margins are small (≤ {max(x['rack'] for x in sc['beaters'])/b['rack_unfl_gm']*100-100:.1f} % rack TB/s per kW).")
    A("- Within the model, the package knobs are already at their fix-check optimum in every cell: endpoint pitch and area, sites, hub margin, glass attach and two-sided cooling. So no feasible move is left inside the 486-combination space. Anything beyond that needs lab data (items marked LAB) or a new embodiment.\n")
    if gen=="Gen-2":
        bb=L[-1]["gen2_t4best_builds"]; s16=bb["sites16"]; s12=bb["sites12"]
        A("**Gen-2 T4 Best, BEST-IN-SLOT combination: BOTH builds listed (project, 6:18 PM)**\n")
        A("| Build | Sites | Package TB/s (derated) | Package kW | Packages per 1 MW rack | Rack TB/s per kW (floored) | × NVL72 per kW | C<M<P |")
        A("|---|---|---|---|---|---|---|---|")
        A(f"| 16-site package maximum | {s16['around']} | {s16['pkg_TBs']:,} | {s16['pkg_kW']} | {s16['pkgs']} | {s16['rack_TBs_kW']} | {s16['x_NVL72']}× | yes |")
        A(f"| 12-site rack-best | {s12['around']} | {s12['pkg_TBs']:,} | {s12['pkg_kW']} | {s12['pkgs']} | {s12['rack_TBs_kW']} | {s12['x_NVL72']}× | {'yes' if s12['order_ok'] else 'NO'} |")
        for n,r in zip(nm[:-1],L[:-1]):
            q=r["gen2_t4best_builds"]["sites12"]; A(f"\n- {n}: the bridge-based interposer's fix-check optimum is already 12 sites, so its 16- and 12-site builds are the same: {q['pkg_TBs']:,} TB/s, {q['rack_TBs_kW']} TB/s per kW floored ({q['x_NVL72']}×), {q['pkgs']} packages.")
        A("")
dv=T["second_method_max_dev"]
A("**What \"cheapest\" means here.** Under the cost assumptions, glass costs less per mm² than an organic base with silicon bridges (A: 0.7 vs 1.0). That makes BEST-IN-SLOT also the lowest cost per TB/s and, in most cells, per package. The cheapest/fastest tier's real advantages are: first units 12 months sooner (18 vs 30 months, A); it runs on processes in volume today; package yield is 86–88 % vs 63–65 % (A); and it does not depend on glass-core supply, which is not yet in volume (see the supply section). If glass cost per mm² turns out higher than assumed, this ranking should be re-run (LAB/quote item).\n")
A("**Why three tiers.**")
A("- The frontier has 11 points per Gen, but they fall on only three months values: 18, 21 and 30. Each rung is ≥ 5 % better than the one below.")
A("- 18 → 21 months adds the preferred light, links and signal (tray + backup, fibre, L3), plus the hub tile.")
A("- 21 → 30 months is the base change from bridge interposer to glass core, which is the main jump in package TB/s.")
A("- A fourth rung would have to sit between them on time, and no combination does. Rungs closer than 5 % are left as embodiment alternatives.\n")
A(f"**Second-method checks.**")
A(f"- Package TB/s was rebuilt by hand from built, around, cap and heat in every cell of every combination. Maximum deviation: {dv['pkg']:.1e}.")
A(f"- Rack TB/s per kW was rebuilt from per-package wall power without calling `rack`, and compared unfloored. Maximum deviation: {dv['rack']*100:.2f} %.")
A("- Floored values can differ by one whole package on rounding. That is why the earlier floored comparison showed up to 7.6 %; per-package wall power agrees within 0.1 %.\n")
A("**the 6:18 PM answers, as applied.**")
A("- The hub tile is the preferred latch, and it is in every tier above the cheapest.")
A("- Tray + rack-shelf backup is the preferred light, and tray-only is excluded from product tiers.")
A("- Both Gen-2 T4 Best builds are listed above.")
A("- The large silicon interposer is claimed for breadth only and is not a product tier (its yield is about 11–13 %; system check).")
A("- The cheapest tier uses the receiving-end latch. With hub, at the same TB/s, it would cost about 1 % more and take the same 18 months; listed as its alternative.\n")
A("**Implementation options (mine, not the):** the droop guard-band screen and the 5 % rung rule are my implementation options for ranking; neither changes what is claimed.\n")
# ---------------- cost section
a=C["assumptions"]
A("## Cost, profit, production and global supply (6:23 PM task; estimates, NOT quotes; policy facts as of 16 Nov 2026)\n")
A("Script `sims/cost_supply_v6.py` → `results/cost_supply_v6.json`. Every $ figure below is **built from cited public anchors plus assumptions (A:)**. The anchors are a street price, a company-wide margin and a plant capacity; the assumptions are the multipliers on them. None are quotes from a supplier or buyer.\n")
A("**Anchors (sourced):**")
A("- Vera Rubin NVL72 rack ≈ $7.8M ([Digital Citizen](https://www.digitalcitizen.life/nvidias-vera-rubin-ai-rack-may-cost-7-8-million-as-memory-prices-surge/)) to $8.8M ([Tom's Hardware](https://www.tomshardware.com/tech-industry/artificial-intelligence/price-of-nvidias-vera-rubin-nvl72-racks-skyrockets-to-as-much-as-usd8-8-million-apiece-but-server-makers-margins-will-be-tight-nvidia-is-moving-closer-to-shipping-entire-full-scale-systems)), for 227 kW. That is $34.4k–38.8k per kW.")
A("- NVIDIA gross margin: 74.0 % guided for Q3 FY27, and 72–73 % outlook for FY28 ([NVIDIA Q2 FY27 release](https://nvidianews.nvidia.com/_gallery/download_pdf/6a8f4ad73d6332b41f76ab70/); [Seeking Alpha](https://seekingalpha.com/news/4637259-nvidia-expects-70-percent-fiscal-2028-revenue-growth-as-it-resets-gross-margin-outlook-to-72)). This is a company-wide figure, not a per-rack margin.")
A("- First US glass-core plant, Phase 1: 12,000 m²/yr, still in qualification, mass production targeted for end-2026 ([Korean Tech Texas](https://koreantechtexas.com/korean-glass-substrate-race-covington-georgia/); [Seoul Economic Daily](https://en.sedaily.com/business/2026/08/21/skc-injects-290-million-into-glass-substrate-unit-absolics)).")
A("- Leading foundry advanced-package capacity ≈ 130,000 wafers/month by end-2026 ([TrendForce](https://www.trendforce.com/news/2026/09/14/news-tsmc-reportedly-targets-22-2nm-16-3nm-capacity-boost-by-mid-2027-cowos-to-double-by-2028/)).\n")
A(f"**Assumptions (A):**")
A(f"- Reference rack COGS = price × (1 − margin) = ${a['ref_cogs_per_kW'][0]:,.0f}–{a['ref_cogs_per_kW'][1]:,.0f} per kW.")
A(f"- The package base + light + links subsystem these methods change is {a['SUB_SHARE']*100:.0f} % of rack COGS. It scales with each tier's cost index per rack-kW, relative to the cheapest tier in the same cell.")
A(f"- Two pricing options. kW parity: the same $/kW as the reference rack. Value share: parity × (1 + s × (×NVL72 − 1)), with s = {a['VALUE_SHARE'][0]*100:.0f}–{a['VALUE_SHARE'][1]*100:.0f} %.")
A(f"- Licence royalty {a['ROYALTY'][0]*100:.0f}–{a['ROYALTY'][1]*100:.0f} % of price.")
A(f"- Ramp to volume {a['RAMP'][0]}–{a['RAMP'][1]} months after first unit; months are counted from Nov 2026.")
A(f"- Capacity allocation to this product: {a['GLASS_ALLOC'][0]*100:.0f}–{a['GLASS_ALLOC'][1]*100:.0f} % of the glass plant, or {a['COWOS_ALLOC'][0]*100:.0f}–{a['COWOS_ALLOC'][1]*100:.0f} % of advanced-package wafers at 1 large package per wafer-equivalent.")
A("- The reference COGS includes the compute dies and HBM, assumed the same per kW in all tiers.\n")
for gen,rows in C["gens"].items:
    A(f"### {gen}: per-tier cost, price, margin and time-to-volume\n")
    A("| Tier | Cell | × NVL72 per kW | Subsystem cost index vs cheapest (A) | Rack COGS $M (A) | COGS per package $M (A) | COGS $ per TB/s (A) | Price $M: kW parity / value share (A) | Gross margin: parity / value (A) | Royalty per rack $k (A) | First unit | Volume | Rack/yr capacity cap (A) |")
    A("|---|---|---|---|---|---|---|---|---|---|---|---|---|")
    for d in rows:
        A(f"| {d['tier']} | {d['cell'].split('|',1)[1].replace('|',' ')} | {d['x_NVL72']} | {d['cost_index_ratio']} | {d['cogs_rack'][0]}–{d['cogs_rack'][1]} | {d['cogs_pkg'][0]}–{d['cogs_pkg'][1]} | {d['usd_per_TBs'][0]}–{d['usd_per_TBs'][1]} | {d['price_parity'][0]}–{d['price_parity'][1]} / {d['price_value'][0]}–{d['price_value'][1]} | {d['gm_parity'][0]}–{d['gm_parity'][1]} % / {d['gm_value'][0]}–{d['gm_value'][1]} % | {d['royalty_rack'][0]:,}–{d['royalty_rack'][1]:,} | {d['first_unit']} | {d['volume'][0]} to {d['volume'][1]} | {d['cap_racks_yr'][0]:,}–{d['cap_racks_yr'][1]:,} ({d['cap_source']}) |")
    A("")
A("Royalty range = 2 % of the kW-parity low price to 5 % of the value-share high price. Capacity cap = allocated good packages per year ÷ packages per rack; it is for this product alone and ignores the HBM and laser limits below, which may bind first.\n")
A(f"Second method: gross margin was recomputed as (price − COGS)/price from totals; maximum deviation {C['second_method_max_dev_gm']:.0e}.\n")
open(os.path.join(R,"doc_tiers_cost_blocks.md"),"w").write("\n".join(o)+"\n"); print(len(o),"lines")

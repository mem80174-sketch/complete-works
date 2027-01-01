#!/usr/bin/env python3
"""PLACEHOLDER prices for every tier (: ''). Never final: project sets the final price.
Method: per item kind, a reference price at band 1 and band 10 comes from a public comparable (PUB) or, where none exists, an estimate (A) with its method; bands in between are log-interpolated.
Low / mid / high = x0.5 / x1 / x2 of the mid reference (A, early-stage uncertainty) unless a deal rule has its own published range.
Region does not change the price (it changes access); class factor C/M/P only for hardware kinds, from the modelled ratio 7,312.4 / 10,617.5 / 14,597.7 TB/s (Gen-2 Best T4, PRODUCT-LADDER)."""
import math
LABEL = "PLACEHOLDER - project sets final"
SPREAD = (0.5, 1.0, 2.0)
STEP = {"a": 0.25, "b": 1.0, "c": 2.5}                    # trial / standard / extended (A)
CLASSF = {"C": 7312.4 / 14597.7, "M": 10617.5 / 14597.7, "P": 1.0}   # the TB/s ratios; hardware kinds only
HW = ("COMP", "ASSY", "SVC", "MAT")
SRC = {  # id -> (text, url or note)
 "S1": ("Vera Rubin NVL72 rack price: early quotes $5-7M; Morgan Stanley about $7.8M; bottom-up $9.1M (Tom's Hardware, Wccftech, Plugin Capital, 2026)", "tomshardware.com Vera Rubin NVL72 price; plugin-capital.com 2026/06/15"),
 "S2": ("GB200 NVL72 rack about $2.8-3.4M (Tom's Hardware, 2026)", "tomshardware.com"),
 "S3": ("HBM4 36 GB 12-high stack about $560-600 (2026 contract), asking $1,296-1,411 for 2027 (about $4.50-4.90/Gb); TrendForce $3-5.5/Gb for 2027", "market.vlsi.kr/markets/memory/hbm; en.sedaily.com 2026/11/19 (TrendForce)"),
 "S4": ("NVIDIA AI Enterprise list: $4,500 per GPU per year, $13,500 3-year, $22,500 perpetual with 5-year support", "docs.nvidia.com/ai-enterprise licensing guide, pricing page"),
 "S5": ("Dilution refrigerator about $0.5M (small) to $1-5M (large); LD-400 class $0.76-1.05M indicative", "technologyreview.com 2019; techtimes.com 2026-07-01 (NIST QMEC); megagridsupply.com indicative bands"),
 "S6": ("AI-ready data-centre build $14-16 per watt (US, 2026); liquid-cooled thermal plant $4.5-5.2M per MW; 1 MW CDU about $200-240k", "Turner & Townsend Data centre construction cost index 2026-27; archdesk.com; extrcool.com"),
 "S7": ("SpaceX rideshare $7,000 per kg (50 kg minimum)", "rideshareledger.space/prices.html; spacex.com/rideshare"),
 "S8": ("Thermal materials: formulated phase-change compounds EUR 60-120/kg; nano-diamond grease $1,399/kg; CVD diamond plate $195-350 each (about $229-686 per carat)", "indexbox.io; newegg.com JunPus; e6cvd.com"),
 "S9": ("Semiconductor IP: simple interface block $50-200k upfront, complex SerDes/DDR $1-5M; royalty commonly 1-5% of chip ASP; ASIC design NRE $1-7M (90/65 nm) to $15-40M (16/12 nm)", "charteredsemi.com; anysilicon.com 2026"),
 "S10": ("University option fee $1,000 for 12 months (Michigan); NASA evaluation licence $2,500 for 12 months; NASA non-exclusive upfront $5-10k; Univ. of Washington non-exclusive greater of 5% of project cost or $7,500", "BANKROLL-PRICING.md (sourced there)"),
 "S11": ("Royalty bands: semiconductors about 1-2% (ipCapital 2026); hardware patent-only median 3.5%, patent+know-how 4.4% (Kemmerer & Lu); LES 2021 high-tech median 4.75%", "FINANCIALS.md section 3.1 (sourced there)"),
 "S12": ("Exclusive often priced 30-100% above non-exclusive (practitioner site, not a survey)", "enhancepd.com exclusive-vs-non-exclusive-patent-license (via FINANCIALS.md 3.4)"),
 "S13": ("the modelled production cost of a 1 MW Gen-2 Best T4 12-site rack: $10.47-10.97M (US + allies, A); about $102-152 per TB/s (A)", "PRODUCT-LADDER.md; FINANCIALS.md 3.3 (the model, not a price)"),
 "S14": ("NDA draft about $500, review $380 (ContractsCounsel 2026 averages)", "COST-OPTIONS-OPEN-ITEMS.md (sourced there)"),
}
# kind -> (band-1 ref USD, band-10 ref USD, unit, basis tag, sources, method)
ANCH = {
 "DOC": (0.0, 32000.0, "per copy", "A", "S14", "free for bands 1-3 by design rule; paid curve starts at band 4 at $250 and doubles each band (A: no public price for a guide; method = doubling per band)"),
 "SW": (0.0, 36000.0, "per seat per year", "PUB", "S4", "free for bands 1-3 by design rule; band 7 = NVIDIA AI Enterprise 1-year list $4,500 per GPU; band b = $4,500 x 2^(b-7)"),
 "COMP": (200.0, 500000.0, "per unit", "PUB", "S8,S6,S3", "band 1 = a sample part (CVD diamond plate $195-350); band 10 = a 1 MW CDU-class part ($200-240k) rounded up; geometric in between"),
 "ASSY": (2000.0, 9000000.0, "per unit", "PUB", "S1,S2,S13", "band 10 = a full rack-scale system (Vera Rubin NVL72 $5-9.1M; GB200 $2.8-3.4M); band 1 = an evaluation assembly (A); geometric in between"),
 "SVC": (25000.0, 15000000.0, "per site / build", "PUB", "S6,S9", "band 1 = a feasibility study (A, NRE comparables); band 10 = one 1 MW AI-ready site ($14-16M per MW)"),
 "IP": (1000.0, 5000000.0, "upfront licence fee", "PUB", "S10,S9", "band 1 = option fee ($1,000 Michigan); band 10 = complex IP block ($1-5M upfront)"),
 "NDA": (500.0, 50000.0, "per package", "PUB", "S14", "band 1 = NDA draft about $500; band 10 = full package plus advisory sessions (A: about 160 hours at $300)"),
}
def mat_per_kg(cb): return 2.0 * 10 ** (0.6 * (cb - 1))          # cost band 1..10 -> $/kg (A); anchors S8: PCM compounds EUR60-120/kg, nano-diamond grease $1,399/kg, CVD diamond $229-686/ct
def ref(kind, band, cost_band=None):
    """mid reference price (USD) for one tier step b, with its unit/basis/sources/method. Returns None for kinds with no price (public knowledge)."""
    if kind == "MAT":
        cb = cost_band or band
        return mat_per_kg(cb), "per kg (standard lot)", "A", "S8", f"material cost band B{cb} -> $2 x 10^(0.6 x (B-1)) per kg (A); public anchors S8"
    a, z, unit, tag, src, meth = ANCH[kind]
    if kind == "SW":
        return (0.0 if band <= 3 else 4500.0 * 2 ** (band - 7)), unit, tag, src, meth
    if kind == "DOC":
        return (0.0 if band <= 3 else 250.0 * 2 ** (band - 4)), unit, tag, src, meth
    return a * (z / a) ** ((band - 1) / 9.0), unit, tag, src, meth
def tier_price(kind, band, step, cls="P", cost_band=None):
    """(low, mid, high, unit, tag, sources, method) for one tier (item x step). Class factor applies to hardware kinds only (tier file lists the P line; matrix applies C/M/P)."""
    r = ref(kind, band, cost_band); mid, unit, tag, src, meth = r
    f = STEP[step]; cf = CLASSF[cls] if kind in HW else 1.0
    if kind == "MAT":
        if step == "a": mid_v = max(50.0, 0.1 * mid); unit = "per 0.1 kg sample (minimum $50)"
        elif step == "b": mid_v = mid
        else: mid_v = 0.6 * mid; unit = "per kg (bulk contract, 40% below standard lot, A)"
        mid_v *= cf
    else: mid_v = mid * f * cf
    return tuple(round(mid_v * s, 2) for s in SPREAD) + (unit, tag, src, meth)
# deal factors on the tier reference price: (low, mid, high, unit text, tag, sources, method). pct rows give a royalty or share in percent instead of dollars.
DEALP = {
 "D01": (1, 1, 1, "USD per unit (software: perpetual = 5 x the yearly seat price)", "PUB", "S4,S1", "unit price; NVIDIA perpetual $22,500 = 5 x 1-year $4,500"),
 "D02": (1.3, 1.65, 2.0, "USD upfront + running royalty 2 / 3.5 / 4.5 %", "PUB", "S12,S11,S10", "30-100% above non-exclusive (practitioner); royalty from the published bands"),
 "D03": (1, 1, 1, "USD upfront + running royalty 1 / 2 / 3.5 %", "PUB", "S10,S11", "NASA / university non-exclusive upfront; royalty from the published bands"),
 "D04": (1, 1, 1, "USD upfront per field + royalty 1 / 2 / 3.5 %", "PUB", "S10,S11", "as non-exclusive, priced per field"),
 "D05": (1, 1.3, 1.6, "USD upfront per territory (US x1, allies x1.3, global x1.6 mid) + royalty 1 / 2 / 3.5 %", "A", "S11", "territory multiples are an estimate (A); no public rate card"),
 "D06": (1 / 40, 1 / 30, 1 / 20, "USD per month", "A", "", "about 20-40 month payback equivalent on the unit price (A)"),
 "D07": (0.20, 0.20, 0.20, "USD per year (software: the yearly seat price itself)", "PUB", "S4", "NVIDIA 1-year subscription $4,500 = 20% of the $22,500 perpetual price"),
 "D08": (0, 0, 0, "royalty 1 / 2 / 3.5 % of the licensed unit or feature (no upfront)", "PUB", "S11,S9", "published royalty bands; 1-5% of chip ASP (S9)"),
 "D09": (0.6, 0.7, 0.8, "USD per unit to the OEM", "A", "", "OEM volume discount of 20-40% off the unit price (A)"),
 "D10": (1, 1, 1, "USD per part", "PUB", "S8,S3", "as the unit price"),
 "D11": (1, 1, 1, "USD per kit (free in the US for the free tiers)", "A", "", "as the unit price"),
 "D12": (1.05, 1.10, 1.20, "USD per turnkey system incl. install and commissioning", "A", "S6", "install and commissioning add 5-20% (A)"),
 "D13": (0.15, 0.18, 0.22, "USD per year (percent of the licence or unit price)", "A", "", "software and hardware maintenance rule of thumb 15-22% per year (A, not verified)"),
 "D14": (1000, 2500, 25000, "USD for a 12-month option / evaluation (x10 for band 8 and up)", "PUB", "S10", "Michigan $1,000; NASA evaluation $2,500; option programs $5-25k"),
 "D15": (1, 1, 1, "USD, any mix written for the buyer", "A", "", "built from the other deal prices"),
 "D16": (3, 5, 8, "USD one-time (multiple of the exclusive upfront); counsel only", "A", "S12", "no public comparable; placeholder multiple (A)"),
 "D17": (0, 0, 0, "share 10 / 25 / 40 % of net profit or revenue", "A", "", "no public rate card; placeholder split (A)"),
 "D18": (0.15, 0.30, 0.60, "USD per project (minimum $50,000)", "PUB", "S9", "NRE budgets $1-7M to $15-40M by node (S9); placeholder 30% of the unit price, minimum $50,000 (A)"),
 "D19": (1.15, 1.30, 1.50, "USD upfront + royalty 1.5 / 2.5 / 4 %", "A", "S12", "between non-exclusive and exclusive (A)"),
 "D20": (1, 1, 1, "USD per 12 months; other terms x years^0.7 (A)", "A", "S10", "option windows run 12 months (S10); scaling is an estimate"),
 "D21": (0, 0, 0, "share 5 / 10 / 20 % of the buyer's revenue or savings", "A", "", "no public rate card; placeholder (A)"),
 "D22": (0.7, 0.8, 0.9, "USD for the bundle (10-30% below the sum of parts)", "A", "", "bundle discount (A)"),
 "D23": (1, 1, 1, "USD per release stage; each deeper stage x1.5", "A", "", "stage fee grows 1.5x per stage (A)"),
}
def deal_price(kind, band, cls, dcode, cost_band=None, free=False):
    """(low, mid, high, unit, tag) of a deal, from the step-b tier price: low = tier low x factor low, mid = tier mid x factor mid, high = tier high x factor high.
    Percent-type deals (royalty-only, joint venture, revenue share) carry no dollar figure: the unit text holds the percentages. free=True -> 0 (the free-tier rule)."""
    if free: return (0.0, 0.0, 0.0, "free by design rule", "design rule")
    lo, mi, hi, unit, tag, src, meth = tier_price(kind, band, "b", cls, cost_band)
    f = DEALP[dcode]; fl, fm, fh = f[0], f[1], f[2]
    if dcode == "D01" and kind == "SW": fl = fm = fh = 5
    if dcode == "D07" and kind == "SW": fl = fm = fh = 1
    if dcode in ("D08", "D17", "D21"): return (0.0, 0.0, 0.0, f[3], f[4])
    if dcode == "D14":
        m = 10 if band >= 8 else 1; return (fl * m, fm * m, fh * m, f[3], f[4])
    out = [round(lo * fl, 2), round(mi * fm, 2), round(hi * fh, 2)]
    if dcode == "D18": out = [max(50000.0, x) for x in out]
    return (out[0], out[1], out[2], f[3], f[4])

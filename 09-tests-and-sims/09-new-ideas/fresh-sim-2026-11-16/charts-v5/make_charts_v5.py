#!/usr/bin/env python3
"""Foundholt / Wardlyte decision charts — 17 Nov 2026, after .

Phone-readable review charts from stored / sourced figures only.
Estimates and judgment scores are labelled. Not quotes, not a valuation of
the LLC, not an offer. No claim text, recipes, or secret process details.
Nothing filed, sent, or contacted.
"""
from __future__ import annotations

from pathlib import Path

import matplotlib
matplotlib.use("Agg")
matplotlib.rcParams["text.parse_math"] = False
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
from matplotlib.patches import FancyBboxPatch, Rectangle
import numpy as np

HERE = Path(__file__).resolve.parent
NAVY = "#1B365D"
GOLD = "#C4A35A"
TEAL = "#2A6F7F"
RUST = "#B04A32"
GREEN = "#2E7D4F"
SLATE = "#4A5560"
LIGHT = "#F4F1EA"
INK = "#1A1A1A"
GRID = "#D8D3C8"

# 1080 px wide at 120 dpi
DPI = 120
W = 9.0  # inches → 1080 px


def new_fig(h_in: float):
    fig = plt.figure(figsize=(W, h_in), facecolor="white", dpi=DPI)
    fig.subplots_adjust(left=0.10, right=0.96, top=0.86, bottom=0.14)
    return fig


def banner(fig, title: str, subtitle: str):
    fig.text(0.04, 0.97, "FOUNDHOLT  ·  WARDLYTE", fontsize=9, color=GOLD,
             fontweight="bold", ha="left", va="top")
    fig.text(0.96, 0.97, "PRIVATE  ·  17 Nov 2026 PT", fontsize=8, color=SLATE,
             ha="right", va="top")
    fig.text(0.04, 0.935, title, fontsize=17, color=NAVY, fontweight="bold",
             ha="left", va="top", wrap=True)
    fig.text(0.04, 0.888, subtitle, fontsize=9.5, color=SLATE, ha="left", va="top")


def footer(fig, source: str):
    fig.text(0.04, 0.025,
             "Estimates / sourced comparables — not a quote, forecast, or offer. Nothing filed, sold, or contacted.",
             fontsize=7.5, color=SLATE, ha="left", va="bottom")
    fig.text(0.04, 0.008, source, fontsize=7, color=SLATE, ha="left", va="bottom")


def save(fig, name: str):
    path = HERE / name
    fig.savefig(path, dpi=DPI, facecolor="white", edgecolor="none")
    plt.close(fig)
    print("wrote", path)
    return path


def chart01:
    fig = new_fig(16.0)
    banner(fig, "1. Fee options — what each path costs",
           "Stacked priced-line envelopes from COST-OPTIONS (). Midpoints of each band; whiskers = low–high total.")

    # Fine stacks: USPTO, Legal (attorney+entity), Drawings, Search, Other IP, Lab
    cats = ["USPTO", "Legal\n(attorney)", "Drawings", "Search", "Other IP\n(PCT/TM/NDA/LLC)", "Lab"]
    colors = [NAVY, TEAL, GOLD, "#6B8F71", "#8C6B4F", RUST]
    # A, B, C  low and high per category
    A_lo = np.array([65, 0, 0, 0, 0, 0], dtype=float)
    A_hi = np.array([65, 0, 0, 1400, 0, 0], dtype=float)
    B_lo = np.array([465, 7800, 2550, 1500, 895, 35400], dtype=float)
    B_hi = np.array([4985, 16600, 4500, 5000, 10015, 51320], dtype=float)
    C_lo = np.array([5178, 15900, 2550, 2500, 8263, 95720], dtype=float)
    C_hi = np.array([5538, 29800, 4500, 5000, 16010, 257570], dtype=float)
    stacks = [(A_lo, A_hi, "A. Cheapest\n$65–$1,465"),
              (B_lo, B_hi, "B. In-between\n$48,610–$92,420"),
              (C_lo, C_hi, "C. Pay-all\n$130,111–$318,418")]

    ax = fig.add_axes([0.12, 0.46, 0.80, 0.36])
    x = np.arange(3)
    width = 0.62
    for i, (lo, hi, lab) in enumerate(stacks):
        mid = (lo + hi) / 2
        bottom = 0.0
        for j, (m, c) in enumerate(zip(mid, colors)):
            ax.bar(i, m, width, bottom=bottom, color=c, edgecolor="white", linewidth=0.6,
                   label=cats[j] if i == 0 else None)
            bottom += m
        tot_lo, tot_hi = lo.sum, hi.sum
        ax.errorbar(i, (tot_lo + tot_hi) / 2, yerr=[[(tot_lo + tot_hi) / 2 - tot_lo],
                                                    [tot_hi - (tot_lo + tot_hi) / 2]],
                    fmt="none", ecolor=INK, capsize=6, elinewidth=1.2, zorder=5)
        ax.text(i, tot_hi * 1.04 if i < 2 else tot_hi * 1.02,
                f"${tot_lo:,.0f}–\n${tot_hi:,.0f}", ha="center", va="bottom",
                fontsize=8, color=INK, fontweight="bold")
    ax.set_xticks(x)
    ax.set_xticklabels([s[2] for s in stacks], fontsize=9)
    ax.set_ylabel("USD  (midpoint of each band)", fontsize=10, color=INK)
    ax.set_ylim(0, 380000)
    ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda v, _: f"${v/1000:.0f}k" if v else "$0"))
    ax.tick_params(labelsize=9)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.set_facecolor("white")
    ax.yaxis.grid(True, color=GRID, linewidth=0.6)
    ax.set_axisbelow(True)
    ax.legend(loc="upper left", fontsize=8, frameon=False, ncol=2)
    ax.set_title("Go-now priced lines only  ·  production rack COGS $10.47–10.97 M is NOT in these totals",
                 fontsize=8.5, color=SLATE, loc="left", pad=8)
    # Cheapest is invisible on a $350k scale — label it beside the axis.
    ax.annotate("A is $65 floor\n($65–$1,465 with search)\nPaid-provisional alternate\n$2,065–$7,465 is not this bar",
                xy=(0, 2500), xytext=(-0.32, 160000),
                fontsize=7.5, color=NAVY,
                arrowprops=dict(arrowstyle="-|>", color=NAVY, lw=0.9),
                ha="left", va="bottom",
                bbox=dict(boxstyle="round,pad=0.30", facecolor=LIGHT, edgecolor=NAVY, linewidth=0.6),
                annotation_clip=False)

    # USPTO vs claim set
    ax2 = fig.add_axes([0.22, 0.16, 0.72, 0.24])
    labels = ["3 ind. / 20 total\nrecast utility",
              "Track One\n(recast only)",
              "14/100 as costed\n(10:18 envelope)",
              "Live 14/174",
              "If 17/174"]
    vals = [400, 1303, 4920, 7880, 8240]
    notes = ["$400 official",
             "$400+$903\ncap: 4 ind. / 30 total\nNOT usable on 14/174",
             "$4,920\n(historical envelope)",
             "$7,880\nlive v6 draft",
             "$8,240\nif 96, 99, 100 count"]
    bar_c = [TEAL, GOLD, SLATE, NAVY, NAVY]
    bars = ax2.barh(range(len(vals))[::-1], vals, color=bar_c, height=0.64, edgecolor="white")
    ax2.set_yticks(range(len(vals))[::-1])
    ax2.set_yticklabels(labels, fontsize=8)
    ax2.set_xlabel("Micro-entity official filing fees, USD", fontsize=9)
    ax2.xaxis.set_major_formatter(plt.FuncFormatter(lambda v, _: f"${v:,.0f}"))
    ax2.spines["top"].set_visible(False)
    ax2.spines["right"].set_visible(False)
    ax2.set_xlim(0, 11000)
    ax2.xaxis.grid(True, color=GRID, linewidth=0.6)
    ax2.set_axisbelow(True)
    for y, v, n in zip(range(len(vals))[::-1], vals, notes):
        ax2.text(v + 150, y, n.replace("\n", " · "), va="center", fontsize=7, color=INK)
    ax2.set_title("USPTO official fees vs claim set  ·  issue $258 and maintenance $2,894 are later, not in these bars",
                  fontsize=8.5, color=SLATE, loc="left", pad=6)

    footer(fig, "Sources: COST-OPTIONS-OPEN-ITEMS.md §4; USPTO fee schedule verified 17 Nov 2026 PT (FINANCIALS.md). "
           "Live 14/174 fees are $7,880 / $8,240 — a few thousand above the 14/100 figures inside the B/C envelopes; same tier. "
           "Paid-provisional alternate A is $2,065–$7,465 (not the free-first bar).")
    return save(fig, "01-fee-options.png")


def chart02:
    fig = new_fig(15.5)
    banner(fig, "2. License prices — ranked for bankroll and later value",
           "Upfront ranges are published comparables for an unfiled/undemoed idea (weak end). Royalties do not pay today's bills.")

    rows = [
        # name, up_lo, up_hi, roy_lo, roy_hi, ev_rank, speed_rank, note
        ("Eval licence\n(NASA-class)", 2500, 2500, 0, 0, 6, 1, "Covers $65–$1,465. No commercial sale."),
        ("Option, one field\n12 months", 1000, 25000, 0, 0, 5, 1, "Realistic early $1k–$10k; published $5k–$25k."),
        ("Non-exclusive field\npatent licence", 5000, 15000, 1.0, 2.0, 2, 3, "Honest start $5k–$15k. Wide $10k–$500k bands are for mature portfolios — not used here."),
        ("Exclusive, one field\n(program upfront)", 15000, 22500, 1.0, 2.0, 3, 4, "UW/Wisconsin/NW cells ~$15k, or 10–15% of project. All-fields cell $22.5k."),
        ("Funded demo exclusive\none field + reimbursement", 15000, 318000, 1.0, 2.0, 1, 4, "Best path to in-between / pay-all. The high is reimbursed lab/legal spend, not a sticker price."),
        ("Know-how / NDA bundle\n(with a patent licence)", 0, 0, 3.5, 4.5, 2, 3, "No invented upfront. Patent+know-how median 4.4% vs bare 3.5% (2010). Attach to a field licence."),
        ("Full exclusive\n(all fields)", 22500, 22500, 1.0, 2.0, 4, 5, "Highest concentration of rights given up. May not maximize long-run money vs stacked fields."),
    ]

    # Left: upfront ranges (log)
    ax1 = fig.add_axes([0.30, 0.46, 0.62, 0.28])
    y = np.arange(len(rows))[::-1]
    for i, r in enumerate(rows):
        lo, hi = r[1], r[2]
        yi = y[i]
        if lo == 0 and hi == 0:
            ax1.text(2000, yi, "No sourced sticker  ·  negotiate with C or F", va="center", fontsize=8, color=SLATE)
            continue
        ax1.barh(yi, hi - lo if hi > lo else hi * 0.08, left=lo if hi > lo else lo * 0.92,
                 height=0.5, color=TEAL, alpha=0.9, edgecolor=NAVY, linewidth=0.6)
        if hi == lo:
            ax1.plot([lo], [yi], "o", color=NAVY, markersize=8)
            ax1.text(lo * 1.15, yi, f"${lo:,.0f}", va="center", fontsize=8, color=INK)
        else:
            ax1.text(hi * 1.08, yi, f"${lo:,.0f}–${hi:,.0f}", va="center", fontsize=8, color=INK)
    ax1.set_xscale("log")
    ax1.set_xlim(700, 800000)
    ax1.set_xticks([1000, 10000, 100000])
    ax1.set_xticklabels(["$1,000", "$10,000", "$100,000"])
    ax1.set_yticks(y)
    ax1.set_yticklabels([r[0] for r in rows], fontsize=8)
    ax1.set_xlabel("Upfront cash range, USD  (log scale)", fontsize=9)
    ax1.set_title("Upfront / first cash  ·  comparables, not quotes", fontsize=9, color=NAVY, loc="left")
    ax1.spines["top"].set_visible(False)
    ax1.spines["right"].set_visible(False)
    ax1.xaxis.grid(True, color=GRID, which="both", linewidth=0.5)
    ax1.set_axisbelow(True)

    # Royalty ranges
    ax2 = fig.add_axes([0.30, 0.14, 0.62, 0.26])
    for i, r in enumerate(rows):
        a, b = r[3], r[4]
        yi = y[i]
        if b == 0:
            ax2.text(0.15, yi, "No running royalty (eval / option until converted)", va="center", fontsize=8, color=SLATE)
            continue
        ax2.barh(yi, b - a, left=a, height=0.5, color=GOLD, edgecolor=NAVY, linewidth=0.6)
        ax2.text(b + 0.12, yi, f"{a:g}–{b:g}%", va="center", fontsize=8, color=INK)
    # markers for hardware neighbourhood
    ax2.axvline(3.5, color=SLATE, ls="--", lw=0.8)
    ax2.axvline(4.5, color=SLATE, ls="--", lw=0.8)
    ax2.axvline(5.0, color=RUST, ls=":", lw=0.9)
    ax2.set_ylim(-0.7, 7.2)
    ax2.text(3.55, 0.15, "3.5% bare-patent", fontsize=6.5, color=SLATE, ha="left")
    ax2.text(4.55, 0.15, "4.4–4.5%", fontsize=6.5, color=SLATE, ha="left")
    ax2.text(5.08, 1.3, "4.5–5%\ntarget", fontsize=6.5, color=RUST, ha="left")
    ax2.set_yticks(y)
    ax2.set_yticklabels([r[0] for r in rows], fontsize=8)
    ax2.set_xlim(0, 6.8)
    ax2.set_xlabel("Running royalty neighbourhood, % of a NARROW licensed base  (not rack ASP)", fontsize=8)
    ax2.set_title("Later royalties  ·  years, not today's cash  ·  first hardware units 2028-05",
                  fontsize=9, color=NAVY, loc="left")
    ax2.spines["top"].set_visible(False)
    ax2.spines["right"].set_visible(False)
    ax2.xaxis.grid(True, color=GRID, linewidth=0.5)
    ax2.set_axisbelow(True)

    fig.text(0.04, 0.868, "RANK  (judgment, labelled — not a dollar forecast)", fontsize=8,
             color=NAVY, fontweight="bold")
    fig.text(0.04, 0.848,
             "By total expected value (coverage + what the owner keeps + later royalty optionality):\n"
             "   1  Funded demo exclusive     2  Non-exclusive fields + know-how (stack)     3  Exclusive one-field upfront\n"
             "   4  Full exclusive     5  Option     6  Eval     ·  Know-how has no solo sticker; attach it to 1 or 2.\n"
             "By time-to-cash:  Eval / option  →  non-exclusive licence  →  exclusive / funded demo  →  royalties (2028+).",
             fontsize=8, color=INK, va="top")

    footer(fig, "Sources: BANKROLL-PRICING.md (NASA $2,500 eval; options $1k–$25k; non-ex $5k–$15k start; UW/Wisconsin/NW exclusive cells; "
           "IEEE $175–$235/hr not plotted). Royalties: ipCapital 2026 1–2% semiconductor typical; Kemmerer & Lu 2010 hardware 3.5% / 4.4%; "
           "LES 2021 high-tech avg 4.82% (FINANCIALS.md §3). The 4.5–5% is an ambitious target.")
    return save(fig, "02-license-ranking.png")


def chart03:
    fig = new_fig(14.8)
    banner(fig, "3. Selling prices — SKU ladder and family-sale comps",
           "Hardware figures are stored models (A). No product ASP or family-sale price was invented.")

    ax = fig.add_axes([0.10, 0.54, 0.84, 0.30])
    names = ["Cheapest / fastest\nbridge base (B0opt)", "Middle\nin-between / cost-cap T4", "Max best\nGen-2 Best T4 Private"]
    x = np.arange(3)
    # performance multiple
    mult = [8.7, 11.5, 16.8]
    colors = [TEAL, GOLD, NAVY]
    bars = ax.bar(x, mult, color=colors, width=0.55, edgecolor="white")
    ax.set_ylabel("Rack ×  vs Vera Rubin NVL72  (per kW)", fontsize=10)
    ax.set_xticks(x)
    ax.set_xticklabels(names, fontsize=9)
    ax.set_ylim(0, 22)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.yaxis.grid(True, color=GRID)
    ax.set_axisbelow(True)
    details = [
        "8,887.2 TB/s · 87.8% yield (A)\nFirst unit 2028-05\nSale price: not forecast",
        "11.5× · $145–$152 / TB/s\n(US+allies COGS basis, A)\nFirst unit 2028-08",
        "15,286.3 TB/s at 83.54 kW\n1 MW rack COGS $10.47–$10.97 M (A)\nFirst unit 2029-05",
    ]
    ax.set_ylim(0, 26)
    for i, (m, d) in enumerate(zip(mult, details)):
        ax.text(i, m + 0.5, f"{m}×", ha="center", fontsize=13, fontweight="bold", color=NAVY)
        ax.text(i, m + 2.2, d, ha="center", va="bottom", fontsize=7.5, color=INK)
    ax.set_title("Foundholt / Wardlyte hardware ladder  ·  COGS is not profit; recommended posture is licence, not a project-owned factory",
                 fontsize=8.5, color=SLATE, loc="left")

    # Family sale / assignment
    ax2 = fig.add_axes([0.08, 0.16, 0.86, 0.30])
    ax2.set_xlim(0, 10)
    ax2.set_ylim(0, 6)
    ax2.axis("off")
    ax2.set_title("Sale of a patent family / assignment  —  no Foundholt sale price was invented",
                  fontsize=10, color=NAVY, loc="left", pad=8)

    boxes = [
        (0.2, 3.2, 4.5, 2.4, LIGHT, "This portfolio, today",
         "Unfiled, undemoed.\nNo public comparable was found\nfor selling a slice of this family.\nCore HoldGate / TwinPath / tower\nshould not be sold to bankroll fees.\nSSA / Shore flag if any sale money."),
        (5.1, 3.2, 4.6, 2.4, "#E8F0EA", "Issued-patent market comps\n(not a quote for this idea)",
         "AST IP3 2025 (HTTP 200):\n47 deals, range $20k–$500k,\navg $109,340 / lot,\n$91,767 / family.\nMedian submission ask $75k.\n98% of asks under $500k."),
        (0.2, 0.15, 9.5, 2.7, "#F7EEE8", "How to read this",
         "Those comps are for evaluated, usually granted families sold into a defensive program —\n"
         "not an unfiled idea and not a product company. IAM / Richardson Oliver 2025: 2024 secondary\n"
         "patent market size $158 M (HTTP 200; medians sit behind the paywall and are not repeated here).\n"
         "A sale could in theory cover any fee tier if the price were high enough — that is not a forecast.\n"
         "The owner would keep only what the assignment carves out."),
    ]
    for x0, y0, w, h, fc, title, body in boxes:
        ax2.add_patch(FancyBboxPatch((x0, y0), w, h, boxstyle="round,pad=0.08,rounding_size=0.15",
                                     facecolor=fc, edgecolor=NAVY, linewidth=0.8))
        ax2.text(x0 + 0.15, y0 + h - 0.2, title, fontsize=8.5, fontweight="bold", color=NAVY, va="top")
        ax2.text(x0 + 0.15, y0 + h - 0.85, body, fontsize=7.8, color=INK, va="top")

    footer(fig, "Sources: PRODUCT-LADDER.md / FULL-REPORT-v5.md (stored TB/s, ×, dates, COGS). "
           "AST IP3 2025: https://www.einpresswire.com/article/897501445/… (200). "
           "IAM 17 Sep 2025, Richardson Oliver Patent Market Report: 2024 secondary market $158 M (200). "
           "US-only line first unit 2030-03 is later and not a separate sale price.")
    return save(fig, "03-sale-prices.png")


def chart04:
    fig = new_fig(16.2)
    banner(fig, "4. Buyer map — cash, demand, and non-monetary value",
           "Scores are labeled judgment (1=low, 5=high) from MARKET-MAP, not a survey. Not a contact or outreach list.")

    buyers = [
        "Accelerator / GPU vendors\n(e.g. NVIDIA, AMD class)",
        "Hyperscalers\n(via a vendor, usually)",
        "xAI-class AI compute\n(Musk co., example)",
        "Tesla-class auto / edge\n(Musk co., example)",
        "SpaceX-class space / vacuum\n(Musk co., example)",
        "Photonics / process firms",
        "Defense / primes\n(M-line, US/allies)",
        "Edge / workstation OEMs",
        "University / research",
        "Unrestricted global volume",
    ]
    # WTP, demand, strategic NM, speed, risk
    scores = np.array([
        [5, 5, 4, 3, 2],
        [3, 5, 4, 2, 2],
        [3, 4, 5, 3, 2],
        [3, 3, 5, 3, 2],
        [4, 3, 5, 2, 3],
        [3, 3, 3, 4, 2],
        [4, 3, 4, 2, 4],
        [3, 2, 2, 3, 2],
        [1, 2, 2, 3, 3],
        [3, 4, 2, 2, 5],
    ], dtype=float)
    cols = ["Willing to\npay more", "Demand", "Strategic\n(non-monetary)", "Speed\nto a deal", "Risk\n(higher=worse)"]
    geo = ["US / allies", "US / allies", "US", "US / allies", "US", "US / allies", "US / allies only", "US / allies", "US / allies first", "Global — export review"]
    needs = [
        "Core IP + package / tower; funded demo exclusive in one field.",
        "Rack / turnkey through a vendor; volume later, slower direct deals.",
        "Compute density and power; credibility and launch speed may beat a higher cash bid.",
        "Edge / auto-class power and hook-ups already on the ladder — not a picked SKU.",
        "Space / vacuum / radiator embodiments (FIG. 21, 28); ITAR / export care.",
        "Process, PIC, cooling, or materials field licence + know-how under NDA.",
        "Military line, US-only or allies; secrecy / export risk is higher.",
        "Cheapest / fastest 2028-05 packages and cut-downs.",
        "Demo / lab path; publication and IP terms first. Low cash.",
        "Not a default sale. Counsel and export review before any grant.",
    ]

    ax = fig.add_axes([0.28, 0.48, 0.50, 0.38])
    # For risk, keep raw (high is worse) but use a different colormap note
    im = ax.imshow(scores, cmap="YlGn", vmin=1, vmax=5, aspect="auto")
    # overlay risk column with a redder map by drawing text only; keep one cmap and label risk clearly
    ax.set_xticks(range(5))
    ax.set_xticklabels(cols, fontsize=8)
    ax.set_yticks(range(len(buyers)))
    ax.set_yticklabels(buyers, fontsize=7.5)
    ax.tick_params(length=0)
    ax.set_xticks(np.arange(-0.5, 5, 1), minor=True)
    ax.set_yticks(np.arange(-0.5, len(buyers), 1), minor=True)
    ax.grid(which="minor", color="white", linewidth=1.2)
    for i in range(len(buyers)):
        for j in range(5):
            val = int(scores[i, j])
            # risk column: darker red text if high
            color = "white" if (j == 4 and val >= 4) or (j < 4 and val >= 4) else INK
            if j == 4:
                color = "white" if val >= 4 else INK
            ax.text(j, i, str(val), ha="center", va="center", fontsize=11,
                    fontweight="bold", color=color)
    # retint risk column background
    for i, r in enumerate(scores[:, 4]):
        # draw a translucent hatch note via text only
        pass
    ax.set_title("Judgment scores 1–5   ·   Risk column: 5 = highest risk (export, publication, or rights giveaway)",
                 fontsize=8, color=SLATE, loc="left")
    cbar = fig.colorbar(im, ax=ax, fraction=0.03, pad=0.02)
    cbar.set_ticks([1, 2, 3, 4, 5])
    cbar.ax.tick_params(labelsize=7)
    cbar.set_label("Score", fontsize=8)

    # Needs list
    ax2 = fig.add_axes([0.06, 0.12, 0.88, 0.20])
    ax2.axis("off")
    ax2.set_title("What each buyer needs / wants from the ladder   ·   geo default also shown",
                  fontsize=9, color=NAVY, loc="left")
    lines = []
    for b, g, n in zip(buyers, geo, needs):
        short = b.replace("\n", " ")
        lines.append(f"•  {short}  [{g}]  —  {n}")
    ax2.text(0.0, 1.0, "\n".join(lines), fontsize=7.2, color=INK, va="top", family="DejaVu Sans")

    fig.text(0.06, 0.345,
             "Non-monetary rule (the, ): a buyer who pays less in cash but offers more reach, credibility,\n"
             "distribution, launch speed, or follow-on deals — e.g. a Musk-company example — may be worth more in total.\n"
             "Keep the core and other fields.",
             fontsize=8, color=NAVY, va="bottom", fontweight="bold")

    footer(fig, "Sources: MARKET-MAP.md §§13–14; BANKROLL-PRICING.md; project  standing buyer rule. "
           "Named companies are classes / examples, not targets. Export and adversary sales still go through counsel.")
    return save(fig, "04-buyer-map.png")


def chart05:
    fig = new_fig(15.8)
    banner(fig, "5. Value by stage — honest ladder, not invented billions",
           "An unfiled idea is not a billion-dollar LLC. Public ranges are cited. Billions need scale, not a slogan.")

    stages = [
        "1. Idea, unfiled",
        "2. Provisional filed\n($65 micro)",
        "3. Demo / data",
        "4. Utility filed",
        "5. Patent granted",
        "6. First licence",
        "7. Products /\nrevenue",
        "8. Funded company /\nstrategic partner",
    ]
    # Display as qualitative bands with sourced anchors (log dollars where sourced)
    # I'll draw a vertical ladder with range bars where we have numbers, and "no sourced valuation" otherwise.
    ax = fig.add_axes([0.30, 0.14, 0.48, 0.62])
    y = np.arange(len(stages))[::-1]
    ax.set_yticks(y)
    ax.set_yticklabels(stages, fontsize=8)
    ax.set_xscale("log")
    ax.set_xlim(50, 2e10)
    ax.set_xlabel("USD  (log)  —  only where a public or stored range exists", fontsize=9)
    ax.set_xticks([100, 1000, 1e4, 1e5, 1e6, 1e7, 1e8, 1e9])
    ax.set_xticklabels(["$100", "$1k", "$10k", "$100k", "$1M", "$10M", "$100M", "$1B"])
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.xaxis.grid(True, color=GRID, which="both", linewidth=0.5)
    ax.set_axisbeneath = True
    ax.set_axisbelow(True)

    def span(yi, lo, hi, color, label, alpha=0.9):
        ax.barh(yi, hi - lo, left=lo, height=0.45, color=color, alpha=alpha, edgecolor=NAVY, linewidth=0.5)
        ax.text(hi * 1.15, yi, label, va="center", fontsize=7, color=INK)

    # 1 idea: option/eval class if anyone pays
    span(y[0], 1000, 25000, TEAL, "If a party pays:\n$1k–$25k class\n(not a valuation)")
    # 2 provisional: still that class, plus a filing date
    span(y[1], 1000, 25000, TEAL, "Same cash class\n+ a filing date")
    # 3 demo: better leverage, still not Carta seed automatically
    span(y[2], 2500, 15000, GOLD, "Better leverage\n(not a seed value)")
    # 4 utility
    span(y[3], 5000, 15000, GOLD, "Upfront still\n$5k–$15k start")
    # 5 granted: AST comps
    span(y[4], 20000, 500000, NAVY, "AST IP3 2025\n$20k–$500k deals\navg ~$109k / lot")
    # 6 first licence: upfront + royalty optionality (upfront shown)
    span(y[5], 5000, 15000, GOLD, "Upfront $5k–$15k\n+ later royalty if sales")
    # 7 products: do not plot COGS as value. Annotate.
    ax.plot([10.47e6], [y[6]], marker="D", color=RUST, markersize=8)
    ax.text(10.47e6 * 1.2, y[6],
            "Rack COGS\n$10.47–$10.97 M (A)\npartner cost,\nnot the profit",
            va="center", fontsize=6.5, color=RUST)
    # 8 funded company — Carta, with caveat
    span(y[7], 24e6, 78.7e6, GREEN, "Carta Q4 2025\nseed $24 M\nSeries A $78.7 M\n(funded startups,\nnot this LLC today)")

    ax.axvline(1e9, color=RUST, ls="--", lw=0.9)
    ax.text(1.15e9, y[0] + 0.55, "$1 B line\n(late scale)", fontsize=7, color=RUST, ha="left")

    fig.text(0.04, 0.868, "What would move Foundholt toward billions (not a promise):", fontsize=9,
             color=NAVY, fontweight="bold")
    fig.text(0.04, 0.848,
             "Granted claims + a working demo + adoption at scale (royalties on a large narrow base, or a real product company\n"
             "with customers). Carta’s late-stage medians are for funded companies, not patent ideas. Trillions are not supported\n"
             "by patent-sale or early-stage VC data. Most patents still earn nothing (COST-OPTIONS). This is not a valuation of the LLC.",
             fontsize=8, color=INK, va="top")

    footer(fig, "Sources: BANKROLL-PRICING.md; AST IP3 2025 (200); IAM/Richardson Oliver 2024 market size $158 M (200). "
           "Carta Q4 2025 seed $24 M / Series A $78.7 M from https://carta.com/data/record-setting-valuations/ and "
           "Q4 2025 review (box fetch 403; figures from those public pages via web search, 17 Nov 2026 PT). "
           "Carta figures are all-sector cap-table medians for funded startups.")
    return save(fig, "05-value-by-stage.png")


def chart06:
    fig = new_fig(12.5)
    banner(fig, "6. Bankroll path — recommended sequence, not a signed plan",
           "File first. Cash from a partner, not from selling the core. Times are typical if a willing party exists — no outreach has started.")

    ax = fig.add_axes([0.08, 0.18, 0.88, 0.66])
    ax.set_xlim(0, 12)
    ax.set_ylim(0, 8)
    ax.axis("off")

    steps = [
        (0.2, 5.6, 2.0, 1.8, NAVY, "1. $65\nprovisional", "Days once the owner\nsays go. Stops the\non-sale clock.\nMust be first."),
        (2.5, 5.6, 2.0, 1.8, TEAL, "2. Written\nNDA", "Before any\ntechnical talk.\nNo claim text or\nrecipes in a first note."),
        (4.8, 5.6, 2.0, 1.8, GOLD, "3. Eval or\noption", "$1k–$25k class.\nCovers $65 and\nusually search.\nWeeks–months."),
        (7.1, 5.6, 2.2, 1.8, "#3D6B4F", "4. Funded demo\nexclusive, 1 field", "Partner reimburses\nattorney, drawings,\nsearch, utility, lab.\nMonths. 18–24 mo window."),
        (9.6, 5.6, 2.1, 1.8, RUST, "5. In-between /\npay-all funded", "$48.6k–$92.4k or\n$130k–$318k paid\nby the partner,\nnot the pocket."),
    ]
    for i, (x0, y0, w, h, c, title, body) in enumerate(steps):
        ax.add_patch(FancyBboxPatch((x0, y0), w, h, boxstyle="round,pad=0.06,rounding_size=0.12",
                                    facecolor=c, edgecolor="white", linewidth=1))
        ax.text(x0 + w / 2, y0 + h - 0.2, title, ha="center", va="top", fontsize=8.5,
                fontweight="bold", color="white")
        ax.text(x0 + w / 2, y0 + 0.12, body, ha="center", va="bottom", fontsize=7, color="white")
        if i < len(steps) - 1:
            ax.annotate("", xy=(steps[i + 1][0] - 0.05, y0 + h / 2),
                        xytext=(x0 + w + 0.05, y0 + h / 2),
                        arrowprops=dict(arrowstyle="-|>", color=NAVY, lw=1.4))

    # Coverage bars
    ax.text(0.2, 5.15, "What each step can pay for", fontsize=9, color=NAVY, fontweight="bold")
    covers = [
        (0.2, "Step 1", "Official cheapest only ($65).", TEAL),
        (0.2, "Step 3", "Cheapest + search-only ($65–$1,465). Not in-between.", GOLD),
        (0.2, "Step 4–5", "Only realistic path to in-between and pay-all labs (AIM / hours).", RUST),
    ]
    # three horizontal coverage lanes
    lanes = [
        (4.4, "Cheapest\n$65–$1,465", 2.5, 5.5, TEAL, "Steps 1 and 3 are enough"),
        (3.3, "In-between\n$48.6k–$92.4k", 7.1, 11.7, GOLD, "Needs step 4 reimbursement"),
        (2.2, "Pay-all\n$130k–$318k", 9.6, 11.7, RUST, "Partner funds MPW/lab"),
    ]
    for y0, lab, x0, x1, c, note in lanes:
        ax.barh(y0, x1 - x0, left=x0, height=0.7, color=c, alpha=0.85, edgecolor="white")
        ax.text(0.15, y0, lab, va="center", ha="left", fontsize=8, color=INK, fontweight="bold")
        ax.text((x0 + x1) / 2, y0, note, va="center", ha="center", fontsize=7.5, color="white", fontweight="bold")

    ax.text(0.2, 1.4, "Keep: core HoldGate / TwinPath / tower family, all unlicensed fields, trade secrets under NDA.\n"
            "Check: micro-entity before any exclusive or assignment; David Shore / SSA flag if it is sale or exclusive-licence money;\n"
            "export review before global or foreign filing. counsel booking stays paused. This chart is not authorization to start outreach.",
            fontsize=8, color=INK, va="top")

    footer(fig, "Sources: BANKROLL-PRICING.md ranked routes; COST-OPTIONS envelopes; 35 U.S.C. 102(a)(1) on-sale / disclosure bar. "
           "18–24 month exclusive window is a planning figure already in FINANCIALS.md, not a signed term.")
    return save(fig, "06-bankroll-timeline.png")


def chart07:
    fig = new_fig(13.8)
    banner(fig, "7. Strategy routes — money, speed, control, risk",
           "Judgment scores 1–5, labelled as such. Max money is not always max upfront. Keep what is the.")

    routes = [
        "Licence only\n(stack non-exclusive fields)",
        "Licence + know-how\n(NDA trade secrets)",
        "Factory / OSAT partner\n(the owner licenses; they build)",
        "Sell a family\n(assignment)",
        "Strategic partner\n(funded demo + distribution)",
    ]
    dims = ["Money\n(long-run)", "Speed\nto cash", "Control\nhe keeps", "Risk\n(higher=worse)", "Non-monetary\nupside"]
    # scores
    M = np.array([
        [4, 4, 5, 2, 3],
        [5, 3, 4, 2, 3],
        [3, 2, 3, 3, 3],
        [2, 2, 1, 5, 1],  # money unsourced — scored low because core sale is not recommended; not a hidden high
        [4, 3, 4, 3, 5],
    ], dtype=float)

    ax = fig.add_axes([0.28, 0.42, 0.62, 0.42])
    im = ax.imshow(M, cmap="YlGn", vmin=1, vmax=5, aspect="auto")
    ax.set_xticks(range(5))
    ax.set_xticklabels(dims, fontsize=8)
    ax.set_yticks(range(5))
    ax.set_yticklabels(routes, fontsize=8)
    ax.tick_params(length=0)
    ax.set_xticks(np.arange(-0.5, 5, 1), minor=True)
    ax.set_yticks(np.arange(-0.5, 5, 1), minor=True)
    ax.grid(which="minor", color="white", linewidth=1.4)
    for i in range(5):
        for j in range(5):
            val = int(M[i, j])
            ax.text(j, i, str(val), ha="center", va="center", fontsize=13,
                    fontweight="bold", color="white" if val >= 4 else INK)
    cbar = fig.colorbar(im, ax=ax, fraction=0.04, pad=0.03)
    cbar.set_ticks([1, 2, 3, 4, 5])
    cbar.ax.tick_params(labelsize=8)
    ax.set_title("5 = high (except Risk, where 5 = most dangerous)", fontsize=8.5, color=SLATE, loc="left")

    ax2 = fig.add_axes([0.08, 0.13, 0.86, 0.26])
    ax2.axis("off")
    notes = (
        "Licence only — Best control. Stacking several non-exclusive fields can beat one 5% exclusive\n"
        "    on total dollars (FINANCIALS §3.4).\n"
        "Licence + know-how — Highest long-run money neighbourhood (4.4% median vs 3.5% bare). Secrets stay out of the patent.\n"
        "Factory partner — First units 2028–2030. The owner gets a licence share of a partner sale, not the $10.5 M COGS as profit.\n"
        "Sell a family — No sourced price. Selling the core is the worst control outcome and is not a bankroll tool.\n"
        "Strategic partner — Funded demo exclusive in one field + distribution / credibility (including a Musk-company\n"
        "    example). May accept a fair cash price; the non-monetary side can be the larger win. Keep other fields."
    )
    ax2.text(0, 1.0, notes, fontsize=7.8, color=INK, va="top")

    footer(fig, "Sources: FINANCIALS.md §§1, 3, 5; BANKROLL-PRICING.md; MARKET-MAP.md; project  non-monetary buyer rule. "
           "Scores are planning judgment, not a model output.")
    return save(fig, "07-strategy-matrix.png")


def main:
    paths = [chart01, chart02, chart03, chart04, chart05, chart06, chart07]
    pdf = HERE / "CHARTS-v5.pdf"
    with PdfPages(pdf) as pp:
        import matplotlib.image as mpimg
        for p in paths:
            img = mpimg.imread(p)
            h, w = img.shape[:2]
            # letter-ish portrait scaled from image aspect, or one image per page at 8.5 x fitted height
            page_w, page_h = 8.5, min(14.0, 8.5 * h / w + 0.2)
            ff = plt.figure(figsize=(page_w, page_h), facecolor="white")
            ax = ff.add_axes([0.02, 0.02, 0.96, 0.96])
            ax.imshow(img)
            ax.axis("off")
            pp.savefig(ff, facecolor="white")
            plt.close(ff)
    print("wrote", pdf)
    return paths + [pdf]


if __name__ == "__main__":
    main

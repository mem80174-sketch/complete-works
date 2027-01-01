#!/usr/bin/env python3
"""Easy-to-read money and market charts from already-sourced envelopes.
No new dollar figures. Not a quote, forecast, or contact list.
parse_math off. No dollar signs in labels (use USD).
17 Nov 2026, America/Los_Angeles, after .
"""
from __future__ import annotations
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Rectangle

HERE = Path(__file__).resolve.parent
plt.rcParams["text.parse_math"] = False
plt.rcParams["font.size"] = 9
plt.rcParams["axes.titlesize"] = 12
plt.rcParams["figure.facecolor"] = "white"


def footer(ax, extra=""):
    ax.text(0.5, 0.015,
            "Already-sourced planning figures. Not a quote, offer, forecast, or contact list. 17 Nov 2026 PT.  " + extra,
            transform=ax.transAxes, ha="center", va="bottom", fontsize=7, color="0.25")


def chart1:
    f, ax = plt.subplots(figsize=(11, 8.5))
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 10)
    ax.axis("off")
    ax.set_title("Who pays what — the owner covers the starter; a partner can fund the rest", pad=12, weight="bold")

    # three piles as boxes
    piles = [
        (0.4, 4.2, 2.9, 4.4, "A. Cheap / free-first",
         "Starter paperwork\nFloor USD 65\nWith search-only:\nUSD 65 to 1,465\nWith lawyer NDA\nand optional search:\nabout USD 365 to 2,265",
         "The owner should plan\nto pay this if no\ndeal appears"),
        (3.55, 4.2, 2.9, 4.4, "B. In-between",
         "Lawyer work, formal\ndrawings, a utility filing,\na modest lab\n\nUSD 48,610 to 92,420",
         "A PARTNER,\nafter a deal\nNot a self-fund plan"),
        (6.7, 4.2, 2.9, 4.4, "C. Pay-all / best",
         "Full legal path plus\na serious lab\n\nUSD 130,111 to 318,418",
         "A PARTNER or funder,\nafter a deal\nDo not self-fund this"),
    ]
    for x, y, w, h, title, body, who in piles:
        ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.08,rounding_size=0.15",
                                    facecolor="white", edgecolor="black", lw=1.2))
        ax.text(x + w/2, y + h - 0.45, title, ha="center", va="top", fontsize=10, weight="bold")
        ax.text(x + w/2, y + 2.15, body, ha="center", va="center", fontsize=8)
        ax.add_patch(Rectangle((x + 0.15, y + 0.2), w - 0.3, 1.35, fill=False, lw=0.8, ls="--"))
        ax.text(x + w/2, y + 0.87, who, ha="center", va="center", fontsize=8, weight="bold")

    ax.text(5, 3.6, "Office fees for the live 14/218 claim set (draft v11): USD 9,640, or USD 10,000 if 17 independents.\n(Without the 19 optional dependents added after v9: USD 8,880 / 9,240.) These sit inside piles B and C, not as a fourth pile.",
            ha="center", va="center", fontsize=8)
    ax.text(5, 2.9, "A production rack's build cost (about USD 10.47 to 10.97 million for one 1 MW Gen-2 Best T4 12-site rack) stays outside these piles. That is cost, not the profit.",
            ha="center", va="center", fontsize=8)
    ax.text(5, 2.1, "Non-money value still counts: a buyer who can build or put the work in the world can be worth more than the first cheque.\nThat is not a reason to sell the core family, and nobody has been contacted.",
            ha="center", va="center", fontsize=8)
    ax.text(5, 1.2, "File the USD 65 micro provisional before any offer, sale, or public disclosure. Ask David Shore, and SSA if needed, before sale or exclusive-licence money.",
            ha="center", va="center", fontsize=8)
    footer(ax, "Sources: COST-OPTIONS, MIN-SELL-PATHWAY, FINANCIALS.")
    f.tight_layout
    return f


def chart2:
    f, ax = plt.subplots(figsize=(11, 8.5))
    ax.set_xlim(0, 12)
    ax.set_ylim(0, 10)
    ax.axis("off")
    ax.set_title("The smallest-hit path  —  do these in order, then stop", pad=12, weight="bold")

    steps = [
        (0.3, 6.6, "1. The owner files first", "USD 65 starter paper\nplus a lawyer NDA\nplus an optional search"),
        (4.15, 6.6, "2. Paid know-how\nunder an NDA", "About USD 7,000 to 9,400\nper 40 hours\nCan cover the starter gap"),
        (8.0, 6.6, "3. Try-out licence", "About USD 2,500\nfor 12 months\n(class already sourced)"),
        (0.3, 3.3, "4. One-field option", "USD 1,000 to 10,000 early\n~12 months\nFee can apply to later costs"),
        (4.15, 3.3, "5. Narrow non-exclusive,\none field only", "About USD 5,000 to 15,000\nupfront start\nHe keeps every other field"),
        (8.0, 3.3, "6. Funded one-field demo\nexclusive, with return", "Buyer reimburses pile B or C\nLimited time, written\nreturn clause"),
    ]
    for x, y, title, body in steps:
        ax.add_patch(FancyBboxPatch((x, y), 3.55, 2.4, boxstyle="round,pad=0.08,rounding_size=0.12",
                                    facecolor="white", edgecolor="black", lw=1.2))
        ax.text(x + 1.775, y + 1.85, title, ha="center", va="center", fontsize=9, weight="bold")
        ax.text(x + 1.775, y + 0.8, body, ha="center", va="center", fontsize=8)

    # arrows along top row then down conceptually - simple text path
    for x in (3.85, 7.7):
        ax.annotate("", xy=(x + 0.25, 7.8), xytext=(x, 7.8),
                    arrowprops=dict(arrowstyle="-|>", color="black", lw=1.0))
    for x in (3.85, 7.7):
        ax.annotate("", xy=(x + 0.25, 4.5), xytext=(x, 4.5),
                    arrowprops=dict(arrowstyle="-|>", color="black", lw=1.0))
    ax.text(6, 2.7, "After step 3, continue with 4, then 5, then 6. Then stop.", ha="center", fontsize=9, weight="bold")
    ax.add_patch(FancyBboxPatch((1.5, 0.7), 9.0, 1.7, boxstyle="round,pad=0.08,rounding_size=0.12",
                                facecolor="white", edgecolor="black", lw=1.2, linestyle="--"))
    ax.text(6, 1.55, "7. Stop.  Do not sell the core family.  Do not give away all fields.\nDo not start with equity just to cover the USD 65.",
            ha="center", va="center", fontsize=9, weight="bold")
    footer(ax, "Sources: MIN-SELL-PATHWAY, BANKROLL-PRICING, COST-OPTIONS.")
    f.tight_layout
    return f


def chart3:
    f, ax = plt.subplots(figsize=(11, 8.5))
    ax.axis("off")
    ax.set_title("Who the buyers are, by place  —  category examples only, nobody contacted", pad=12, weight="bold")

    cols = ["Buyer type", "United States (examples)", "Allies (examples)", "Global\n(not a default to restricted parties)"]
    rows = [
        ["Cloud / hyperscalers", "Microsoft, Amazon, Google,\nMeta, Oracle (US parents)", "Allied cloud regions and\nsovereign clouds", "Same catalogue; restricted\ndestinations only through counsel"],
        ["GPU / accelerator /\nswitch makers", "NVIDIA, AMD, Intel,\nBroadcom, Marvell", "Same firms' allied fabs and\ncustom-ASIC work", "Same, with export review"],
        ["Foundries and packagers", "Intel Foundry, GlobalFoundries,\nUS packagers", "TSMC, Samsung, ASE / SPIL,\nAmkor, later Rapidus", "Other packagers only after\nexport review"],
        ["Memory suppliers", "Micron", "SK hynix, Samsung", "Chinese HBM efforts are not\na default path"],
        ["Telecom / networking", "US optical-component firms\n(Coherent, Lumentum listed)", "Allied optical firms", "Telecom OEMs with\nexport review"],
        ["Defense (generic line;\nnamed fields held)", "US government and US primes,\nafter review", "Major-ally programmes only\nas counsel structures them", "Not a default"],
        ["Cars", "US and allied Tier-1 / OEM\nprogrammes first", "Same", "Only with export and\nauto-grade rules"],
        ["Space", "US primes and panel/coat\nexamples already on file", "Airbus, Thales as already-listed\nexamples", "Only after export review"],
        ["Edge, workstations, labs", "US research and OEMs first", "Allied research and OEMs", "Academic licences are a counsel\nform, not a free publication"],
    ]
    # table
    colw = [0.20, 0.26, 0.26, 0.26]
    x0, y0 = 0.02, 0.88
    row_h = 0.078
    # header
    x = x0
    for w, c in zip(colw, cols):
        ax.add_patch(Rectangle((x, y0), w, 0.06, transform=ax.transAxes, fill=False, lw=1.0))
        ax.text(x + w/2, y0 + 0.03, c, transform=ax.transAxes, ha="center", va="center", fontsize=8, weight="bold")
        x += w
    for i, row in enumerate(rows):
        y = y0 - (i + 1) * row_h
        x = x0
        for w, cell in zip(colw, row):
            ax.add_patch(Rectangle((x, y), w, row_h, transform=ax.transAxes, fill=False, lw=0.8))
            ax.text(x + w/2, y + row_h/2, cell, transform=ax.transAxes, ha="center", va="center", fontsize=7)
            x += w
    ax.text(0.5, 0.08, "Honest best money path: a licence after filing, first in the United States or United States-plus-allies,\nmost likely through accelerator / GPU vendors and their cloud customers, on a narrow royalty base, preferably after a funded demo.",
            transform=ax.transAxes, ha="center", va="center", fontsize=8)
    footer(ax, "Source: MARKET-MAP section 13. Names are category examples, not a target list.")
    return f


def chart4:
    f, ax = plt.subplots(figsize=(11, 8.5))
    ax.set_title("Licence royalty neighbourhoods  —  sourced comparables, not a quote or a forecast", pad=12, weight="bold")
    labels = [
        "Typical semiconductor\n(ipCapital 2026)",
        "Hardware bare-patent median\n(Kemmerer and Lu 2010)",
        "Hardware patent + know-how\n(Kemmerer and Lu 2010)",
        "LES 2021 high-tech\naverage / median",
        "The ambitious target\n(more plausible with exclusivity,\nknow-how, or upfront + minimums)",
    ]
    # use mid or representative values for bars, annotate ranges
    lows = [1.0, 3.5, 4.4, 4.75, 4.5]
    highs = [2.0, 3.5, 4.4, 4.82, 5.0]
    mids = [(a+b)/2 for a,b in zip(lows, highs)]
    y = range(len(labels))
    ax.barh(list(y), mids, color="white", edgecolor="black", linewidth=1.2, height=0.55)
    for i, (lo, hi, mid) in enumerate(zip(lows, highs, mids)):
        if hi != lo:
            ax.plot([lo, hi], [i, i], color="black", lw=1.4)
            ax.plot([lo, lo], [i-0.12, i+0.12], color="black", lw=1.4)
            ax.plot([hi, hi], [i-0.12, i+0.12], color="black", lw=1.4)
            ax.text(hi + 0.12, i, f"{lo:g} to {hi:g} percent", va="center", fontsize=8)
        else:
            ax.text(mid + 0.12, i, f"{mid:g} percent", va="center", fontsize=8)
    ax.set_yticks(list(y))
    ax.set_yticklabels(labels)
    ax.set_xlabel("Running royalty neighbourhood (percent of a narrow licensed base, not of a full GPU or rack price)")
    ax.set_xlim(0, 7.2)
    ax.invert_yaxis
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.text(0.5, -0.16,
            "Base the royalty on the package, optical engine, or licensed feature — not the full GPU or rack price.\nStacking several non-exclusive field licences can beat one exclusive on total dollars.\nEarly cash is often an upfront, a study fee, or a funded demo, not this running rate alone.",
            transform=ax.transAxes, ha="center", va="top", fontsize=8)
    f.tight_layout(rect=(0.02, 0.14, 0.98, 0.96))
    ax.text(0.5, 0.02,
            "Already-sourced planning figures. Not a quote, offer, forecast, or contact list. 17 Nov 2026 PT.  Sources: FINANCIALS.md section 3; MARKET-MAP section 13.",
            transform=f.transFigure, ha="center", va="bottom", fontsize=7, color="0.25")
    return f


def chart5:
    import sys, collections
    sys.path.insert(0, str(HERE.parent / "allways"))
    from combos import COMBOS
    tg = {"G": "Chip Gen-1 to 4", "CP": "CPU package v2", "FQ": "Fanless build", "Q": "Quantum rack",
          "SC": "Scale ranges", "TI": "Tiers C / M / P", "FM": "Factory methods"}
    cnt = collections.Counter; w = collections.Counter
    for c in COMBOS:
        for t in c[3]:
            if t in tg:
                cnt[t] += 1
                if c[4] == "W": w[t] += 1
    keys = sorted(tg, key=lambda k: cnt[k])
    f, ax = plt.subplots(figsize=(11, 8.5))
    ax.barh([tg[k] for k in keys], [cnt[k] for k in keys], color="0.75", edgecolor="k", label="items from the drafts and the picks")
    ax.barh([tg[k] for k in keys], [w[k] for k in keys], color="0.35", edgecolor="k", label="of those, carried by the chat words")
    for i, k in enumerate(keys):
        ax.text(cnt[k] + 0.2, i, str(cnt[k]), va="center")
    ax.set_title("Where the older pieces improve the newer builds (item counts, no money)")
    ax.set_xlabel("Number of written items in CONCEPT section 31 that land on each build")
    ax.legend(loc="lower right")
    f.text(0.5, 0.02, "Counts only. A build with more items has more of the pieces already waiting to be used. Not a price, quote, or forecast. 17 Nov 2026 PT.", ha="center", fontsize=7, color="0.25")
    return f


def chart6:
    import json
    d = json.load(open(HERE.parent / "results" / "a7_tower_ratings_2026_11_17.json"))
    ks = ["k3", "k4", "k5", "k6"]; lab = ["3", "4", "5", "6"]
    f, ax = plt.subplots(figsize=(11, 8.5))
    import numpy as np
    x = np.arange(len(ks)); w = 0.36
    g1 = [d["by_gen"]["Gen-1"][k]["loss_weighted_pct"] for k in ks]
    g2 = [d["by_gen"]["Gen-2"][k]["loss_weighted_pct"] for k in ks]
    ax.bar(x - w/2, g1, w, color="0.75", edgecolor="k", label="Gen-1")
    ax.bar(x + w/2, g2, w, color="0.35", edgecolor="k", label="Gen-2")
    for i in range(len(ks)):
        ax.text(x[i] - w/2, g1[i] + 0.25, f"{g1[i]+1e-9:.1f}%", ha="center"); ax.text(x[i] + w/2, g2[i] + 0.25, f"{g2[i]+1e-9:.1f}%", ha="center")
    ax.set_xticks(x); ax.set_xticklabels([f"{l} standard ratings\n{d['by_gen']['Gen-1'][k]['pools']} spare pools per generation" for l, k in zip(lab, ks)])
    ax.set_ylim(0, 15.5)
    f.subplots_adjust(bottom=0.25)
    ax.axhline(0, color="k", lw=0.8)
    ax.set_ylabel("Throughput given up, weighted across the tiers (percent, model result)")
    ax.set_title("Few standard tower sizes with every tier distinct kept as an option (the pick of )", weight="bold")
    ax.legend(loc="upper right")
    f.text(0.5, 0.075, "The pick: six standard ratings per generation by default, and a fully distinct per-tier build as an optional client choice. Every distinct build gives up nothing\nin the model but needs its own spare pool per width (12 in Gen-1 and 18 in Gen-2 in the data, against 6 each). No cost or spare-rate figure exists, so none is shown.", ha="center", fontsize=8)
    f.text(0.5, 0.02, "Model result from existing data, rounding only down so heat does not rise. Not a rating or a quote. 17 Nov 2026 PT.", ha="center", fontsize=7, color="0.25")
    return f


def chart7:
    import json
    e = json.load(open(HERE.parent / "results" / "a13_ref_cooling_classes_2026_11_17.json"))
    widths = [8192, 12288, 16384]
    def res(knobs, cool, bits):
        oks = [r["ok"] for r in e["rows"] if r["knobs"] == knobs and r["cool"] == cool and r["bits"] == bits]
        return "all 3 lines" if all(oks) else ("Commercial only" if oks[0] and not any(oks[1:]) else ("none" if not any(oks) else "some"))
    f, axs = plt.subplots(1, 2, figsize=(11, 8.5))
    f.subplots_adjust(left=0.1, right=0.97, wspace=0.55, top=0.85, bottom=0.30)
    for ax, knobs, ttl in ((axs[0], "baseline knobs", "Cooling class alone"), (axs[1], "ALL FOUR knobs (margin 0.10, inlet 26)", "Plus the four relief levers together")):
        ax.set_xlim(0, 3); ax.set_ylim(-0.6, 5); ax.axis("off"); ax.set_title(ttl, weight="bold")
        for j, b in enumerate(widths): ax.text(j + 0.5, 4.55, f"{b:,} bits", ha="center", weight="bold")
        for i, c in enumerate(["C1", "C2", "C3", "C4", "C5"]):
            ax.text(-0.05, 3.5 - i * 0.8 + 0.15, c + (" (today)" if c == "C1" else ""), ha="right", va="center", weight="bold")
            for j, b in enumerate(widths):
                r = res(knobs, c, b)
                ax.add_patch(Rectangle((j + 0.04, 3.5 - i * 0.8 - 0.25), 0.92, 0.8 - 0.1, facecolor={"none": "white", "Commercial only": "0.85", "all 3 lines": "0.6"}.get(r, "0.9"), edgecolor="k"))
                ax.text(j + 0.5, 3.5 - i * 0.8 + 0.15, r, ha="center", va="center", fontsize=8)
    f.suptitle("Gen-1 today (C1 cooling): which cooling class makes each width thermally feasible (model result)", weight="bold")
    f.text(0.5, 0.15, "Plain words: the four levers (thermosyphon with assist, foam-glass shield, cooler loop, two-sided cooling) do not make Gen-1 feasible at these widths on their own.\nThe in-stack cooling class does: C2 at the smallest width, C3 at the middle, C4 and C5 at the largest.\nThe thermosyphon and the foam-glass shield have no term in the model, so they got no credit; a lab test is needed for them.", ha="center", fontsize=8)
    f.text(0.5, 0.03, "Model estimate from existing data, not a rating, claim, or quote. Widths are tower bit widths. 17 Nov 2026 PT.", ha="center", fontsize=7, color="0.25")
    return f



def main:
    figs = [chart1, chart2, chart3, chart4, chart5, chart6, chart7]
    names = [
        "01-who-pays-what.png",
        "02-min-sell-path.png",
        "03-buyers-us-allies-global.png",
        "04-royalty-neighbourhoods.png",
        "05-where-older-pieces-help-newer-builds.png",
        "06-tower-sizes-six-default-distinct-optional.png",
        "07-gen1-what-closes-the-gap.png",
    ]
    pdf = HERE / "CHARTS-PLAIN.pdf"
    with PdfPages(pdf) as pp:
        for f, name in zip(figs, names):
            f.savefig(HERE / name, dpi=150, facecolor="white")
            pp.savefig(f, facecolor="white")
            plt.close(f)
            print("wrote", name)
    print("wrote", pdf.name)


if __name__ == "__main__":
    main

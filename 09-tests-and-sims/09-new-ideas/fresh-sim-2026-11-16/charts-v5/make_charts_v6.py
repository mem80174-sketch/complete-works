#!/usr/bin/env python3
"""Foundholt / Wardlyte charts 8 and 9 — 17 Nov 2026, after 12:48 / .

Chart 1 v2: what project must fund the owner vs what a buyer can fund, by cost pile.
Min-sell pathway: smallest-hit order to cover that gap and keep moneymakers.

Phone-readable, ~1080 px wide, same palette as make_charts_v5.py.
Each new chart starts with a 'Simple version' box in plain words.
Estimates labelled. Not quotes. No claim text or recipes. Nothing contacted.
"""
from __future__ import annotations

from pathlib import Path

import matplotlib
matplotlib.use("Agg")
matplotlib.rcParams["text.parse_math"] = False
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
from matplotlib.patches import FancyBboxPatch, Rectangle
from PIL import Image

HERE = Path(__file__).resolve().parent
NAVY = "#1B365D"
GOLD = "#C4A35A"
TEAL = "#2A6F7F"
RUST = "#B04A32"
GREEN = "#2E7D4F"
SLATE = "#4A5560"
LIGHT = "#F4F1EA"
INK = "#1A1A1A"
GRID = "#D8D3C8"
CREAM = "#FBF7EE"

DPI = 120
W = 9.0  # inches → 1080 px


def new_fig(h_in: float):
    fig = plt.figure(figsize=(W, h_in), facecolor="white", dpi=DPI)
    fig.subplots_adjust(left=0.10, right=0.96, top=0.86, bottom=0.12)
    return fig


def banner(fig, title: str, subtitle: str):
    fig.text(0.04, 0.97, "FOUNDHOLT  ·  WARDLYTE", fontsize=9, color=GOLD,
             fontweight="bold", ha="left", va="top")
    fig.text(0.96, 0.97, "PRIVATE  ·  17 Nov 2026 PT", fontsize=8, color=SLATE,
             ha="right", va="top")
    fig.text(0.04, 0.935, title, fontsize=16, color=NAVY, fontweight="bold",
             ha="left", va="top", wrap=True)
    fig.text(0.04, 0.888, subtitle, fontsize=9, color=SLATE, ha="left", va="top")


def footer(fig, source: str):
    fig.text(0.04, 0.025,
             "Estimates / sourced comparables — not a quote, forecast, or offer. Nothing filed, sold, or contacted.",
             fontsize=7.5, color=SLATE, ha="left", va="bottom")
    fig.text(0.04, 0.008, source, fontsize=7, color=SLATE, ha="left", va="bottom")


def simple_box(fig, lines, y_top=0.86, height=0.13):
    """Plain-word 'Simple version' box. y_top is figure fraction."""
    ax = fig.add_axes([0.04, y_top - height, 0.92, height])
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis("off")
    ax.add_patch(FancyBboxPatch((0.0, 0.04), 1.0, 0.92,
                                boxstyle="round,pad=0.02,rounding_size=0.04",
                                facecolor=LIGHT, edgecolor=NAVY, linewidth=1.2,
                                transform=ax.transAxes, clip_on=False))
    ax.text(0.02, 0.82, "SIMPLE VERSION", fontsize=8, color=NAVY,
            fontweight="bold", ha="left", va="top", transform=ax.transAxes)
    body = "\n".join(lines)
    ax.text(0.02, 0.62, body, fontsize=9, color=INK, ha="left", va="top",
            transform=ax.transAxes, linespacing=1.35)
    return ax


def save(fig, name: str):
    path = HERE / name
    fig.savefig(path, dpi=DPI, facecolor="white", edgecolor="none")
    plt.close(fig)
    print("wrote", path)
    return path


def money(n):
    if n >= 1_000_000:
        return f"${n/1_000_000:.2f}M"
    if n >= 10_000:
        return f"${n:,.0f}"
    return f"${n:,.0f}"


def chart08():
    """Chart 1 v2 — self-fund vs buyer-fund, and the gap by pile."""
    fig = plt.figure(figsize=(W, 16.8), facecolor="white", dpi=DPI)
    banner(fig,
           "1v2. Who pays — you first, a buyer later",
           "Split of each cost pile into what you should plan to fund yourself and what a partner can fund after a deal.")
    simple_box(fig, [
        "1. Plan to pay the $65 filing and a privacy agreement yourself. Buyers usually will not pay those first.",
        "2. Cheap pile (A): you cover it (about $65 to $1,465, or up to about $2,265 with a lawyer NDA and a search).",
        "3. Middle pile (B, about $49k–$92k) and full pile (C, about $130k–$318k): a partner can pay these after a deal.",
        "4. A small try-out license can cover pile A. Only a funded one-field deal is a realistic way to cover B or C.",
        "5. Do not sell the patent family to pay these bills.",
    ], y_top=0.870, height=0.125)

    # Starter-gap panel — well below the simple box (box bottom = 0.870-0.125 = 0.745)
    ax1 = fig.add_axes([0.16, 0.60, 0.78, 0.105])
    ax1.set_xlim(0, 2600)
    ax1.set_ylim(-0.7, 0.7)
    ax1.barh([0], [2265], height=0.42, color=RUST, left=0, zorder=2)
    ax1.barh([0], [365], height=0.42, color=NAVY, left=0, zorder=3)
    ax1.plot([65, 65], [-0.32, 0.32], color=GOLD, lw=3, zorder=4)
    ax1.text(80, 0.48, "Floor  $65", color=NAVY, fontsize=8, ha="left", va="bottom", fontweight="bold")
    ax1.text(365, -0.48, "with lawyer NDA   ~$365", color=NAVY, fontsize=7.5, ha="center", va="top")
    ax1.text(2265, -0.48, "with NDA + search   ~$2,265", color=RUST, fontsize=7.5, ha="right", va="top")
    ax1.set_yticks([0])
    ax1.set_yticklabels(["Starter gap\n(every pile)"], fontsize=8.5, color=INK)
    ax1.set_xticks([0, 65, 365, 1000, 1465, 2265])
    ax1.set_xticklabels(["$0", "$65", "$365", "$1,000", "$1,465", "$2,265"], fontsize=8)
    ax1.tick_params(colors=SLATE)
    for sp in ax1.spines.values():
        sp.set_color(GRID)
    ax1.spines["top"].set_visible(False)
    ax1.spines["right"].set_visible(False)
    ax1.set_facecolor(CREAM)
    fig.text(0.16, 0.715, "What you should plan to pay first  —  same starter gap for every pile",
             fontsize=10, color=NAVY, ha="left", va="bottom")

    # Full-pile split, log x
    ax = fig.add_axes([0.16, 0.26, 0.78, 0.30])
    labels = ["C.  Pay-all", "B.  In-between", "A.  Cheap / starter"]
    self_lo = [365, 365, 65]
    self_hi = [2265, 2265, 1465]
    par_lo = [130111, 48610, 0]
    par_hi = [318418, 92420, 0]
    ys = [0, 1, 2]
    for y, lo, hi, s_lo, s_hi in zip(ys, par_lo, par_hi, self_lo, self_hi):
        ax.barh([y + 0.20], [s_hi], height=0.28, color=RUST, left=0, zorder=3)
        ax.barh([y + 0.20], [s_lo], height=0.28, color=NAVY, left=0, zorder=4)
        if hi > 0:
            ax.barh([y - 0.20], [hi], height=0.28, color=TEAL, left=0, zorder=3, alpha=0.95)
            ax.barh([y - 0.20], [lo], height=0.28, color="#1E5360", left=0, zorder=4)

    ax.text(2600, 2 + 0.20, "You:  $65–$1,465\n(+ NDA, up to ~$2,265)",
            fontsize=7.5, color=RUST, va="center", ha="left")
    ax.text(80, 2 - 0.20, "Buyer $0 until a deal  —  then they can repay pile A",
            fontsize=7.5, color=TEAL, va="center", ha="left")
    ax.text(2600, 1 + 0.20, "You first:  ~$365–$2,265",
            fontsize=7.5, color=RUST, va="center", ha="left")
    ax.text(92420 * 1.08, 1 - 0.20, "Partner can fund:\n$48,610–$92,420",
            fontsize=7.5, color=TEAL, va="center", ha="left")
    ax.text(2600, 0 + 0.20, "You first:  ~$365–$2,265",
            fontsize=7.5, color=RUST, va="center", ha="left")
    ax.text(318418 * 1.06, 0 - 0.20, "Partner can fund:\n$130,111–$318,418",
            fontsize=7.5, color=TEAL, va="center", ha="left")

    ax.set_xscale("log")
    ax.set_xlim(50, 1_400_000)
    ticks = [65, 365, 1000, 2265, 10000, 48610, 130111, 318418]
    ticklab = ["$65", "$365", "$1k", "$2.3k", "$10k", "$49k", "$130k", "$318k"]
    ax.set_xticks(ticks)
    ax.set_xticklabels(ticklab, fontsize=8)
    ax.set_yticks(ys)
    ax.set_yticklabels(labels, fontsize=9, color=INK)
    ax.set_facecolor(CREAM)
    ax.grid(axis="x", color=GRID, lw=0.6, zorder=0)
    ax.tick_params(colors=SLATE)
    for sp in ax.spines.values():
        sp.set_color(GRID)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    fig.text(0.16, 0.565, "Each pile, split   —   rust / navy = you first;   teal = a partner can fund after a deal",
             fontsize=10, color=NAVY, ha="left", va="bottom")
    # range captions under y labels, as fig text in axes coordinates is hard; add as axis text
    fig.text(0.16, 0.235, "Plain notes", fontsize=9, color=NAVY, fontweight="bold", ha="left")
    notes = (
        "• A try-out license (about $2,500 / 12 months, NASA public cell) or an early option\n"
        "  ($1,000–$10,000 realistic band) can cover pile A.\n"
        "• Those small deals do not pay for the middle or full lab. A funded one-field demo exclusive\n"
        "  that reimburses lawyer and lab bills is the realistic path for B or C.\n"
        "• Live USPTO fees for the current 14/174 set are $7,880 (or $8,240 at 17/174).\n"
        "  They sit inside the legal part of B and C, not in a fourth pile.\n"
        "• A production rack (about $10.47–$10.97 M to build) is outside these piles.\n"
        "  Do not treat it as a bill you must pay yourself.\n"
        "• A paid-provisional upgrade at $2,065–$7,465 is optional, not the first step.\n"
        "  The first step is the $65 filing."
    )
    fig.text(0.16, 0.228, notes, fontsize=8, color=INK, ha="left", va="top", linespacing=1.45)

    footer(fig, "Sources: COST-OPTIONS-OPEN-ITEMS.md §4; BANKROLL-PRICING.md; USPTO micro-entity schedule checked 17 Nov 2026 PT. Chart 1 v2 of the 12:26 set.")
    return save(fig, "08-self-fund-gap.png")


def chart09():
    """Min-sell pathway — smallest hits first, moneymakers kept."""
    fig = plt.figure(figsize=(W, 18.2), facecolor="white", dpi=DPI)
    banner(fig,
           "Min-sell path  —  fill the gap, keep the moneymakers",
           "Ordered from the smallest rights given up to the largest. Never sell the core family.")
    simple_box(fig, [
        "1. Your know-how can be the first, gentlest way to get paid. You keep the patents.",
        "2. Then a small try-out license, then an option in one field, then a narrow shared license in one field.",
        "3. Only if you need the big lawyer and lab bills paid: a funded exclusive in one field, for a limited time, with the rights coming back.",
        "4. Never sell the core patent family. Do not start by giving away a slice of the whole company just to pay the $65.",
        "5. Stop as soon as the gap you care about is covered.",
    ], y_top=0.872, height=0.118)

    ax = fig.add_axes([0.04, 0.175, 0.92, 0.56])
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 108)
    ax.axis("off")

    steps = [
        dict(y=91, n="0", title="You file first",
             lines=[
                 "Money:  You pay $65, plus about $300–$800 for a lawyer privacy agreement, plus $0–$1,400 if you buy a search.",
                 "Ready-to-talk total:  $65–$2,265.",
                 "Hit:  No rights given up.     Kept:  You still have everything.",
                 "This creates the starter gap. It does not fill it.",
             ],
             color=NAVY, last_bold=True),
        dict(y=74, n="1", title="Know-how / paid design study  (under a privacy agreement)",
             lines=[
                 "Money:  About $7,000–$9,400 for 40 hours, or $14,000–$18,800 for 80 hours (IEEE-style $175–$235/hour).",
                 "No invented know-how sticker.",
                 "Hit:  Your time, and only what the study actually says.     Kept:  All patents, all fields, unsold secrets.",
                 "Covers pile A / the starter gap.  Not the middle or full lab.",
             ],
             color=GREEN, last_bold=True),
        dict(y=57, n="2", title="Try-out (evaluation) license",
             lines=[
                 "Money:  About $2,500 for 12 months (NASA public evaluation license). No right to sell products.",
                 "Hit:  A temporary look only, if written that way.",
                 "Kept:  All patents and all commercial rights.",
                 "Covers pile A.  Not B or C.",
             ],
             color=TEAL, last_bold=True),
        dict(y=40, n="3", title="Option in one field, about 12 months",
             lines=[
                 "Money:  $1,000–$10,000 realistic early band; $5,000–$25,000 published neighbourhood. Fee can count toward patent costs.",
                 "Hit:  One field is parked for the term. You have not licensed it yet.",
                 "Kept:  All patents, every other field, and the field itself if they do not take the option.",
                 "Covers pile A, and a search if the fee is applied to patent costs.  Not B or C alone.",
             ],
             color=TEAL, last_bold=True),
        dict(y=23, n="4", title="Narrow shared (non-exclusive) license, one field",
             lines=[
                 "Money:  Honest starting upfront $5,000–$15,000. Later royalties, if any, do not pay today's bills.",
                 "Hit:  They may use it in one field. You may still license that field to others.",
                 "Kept:  The patents, every other field, and more licenses in that same field.",
                 "Covers pile A, and a slice of B legal costs if the contract says they repay them.",
             ],
             color=GOLD, last_bold=True),
        dict(y=4, n="5", title="Funded exclusive in one field, limited time, rights come back",
             lines=[
                 "Money:  Published exclusive fee cells are only about $15,000 / $22,500 — not enough for a lab.",
                 "The money that matters is a written promise to repay pile B ($48,610–$92,420) or pile C ($130,111–$318,418).",
                 "Hit:  Exclusive use in one field, for a limited time, if they pay and perform. Not a sale.",
                 "Kept:  The patents, every other field, and that field back when the term ends.     This step can cover B or C.",
             ],
             color=RUST, last_bold=False),
    ]

    for s in steps:
        y = s["y"]
        ax.add_patch(FancyBboxPatch((1.2, y), 97.4, 15.4,
                                    boxstyle="round,pad=0.3,rounding_size=0.6",
                                    facecolor=CREAM, edgecolor=s["color"], linewidth=1.3))
        ax.add_patch(plt.Circle((5.0, y + 12.2), 1.7, color=s["color"], zorder=3))
        ax.text(5.0, y + 12.2, s["n"], color="white", fontsize=9, ha="center", va="center",
                fontweight="bold", zorder=4)
        ax.text(8.0, y + 12.3, s["title"], fontsize=9, color=NAVY, fontweight="bold", va="center")
        for i, line in enumerate(s["lines"]):
            yy = y + 9.6 - i * 2.35
            last = (i == len(s["lines"]) - 1)
            ax.text(8.0, yy, line, fontsize=7.3,
                    color=(s["color"] if last else INK),
                    va="center", fontweight=("bold" if last else "normal"))

    fig.text(0.045, 0.162,
             "Do not add to this path: selling the core family; an all-fields exclusive; a broker lot sale of the patents;\nor giving a venture fund a share of the whole company just to pay the $65.",
             fontsize=8, color=RUST, ha="left", va="top")
    fig.text(0.045, 0.132,
             "My know-how?  Yes. A paid study or a narrow know-how license under a privacy agreement is step 1. Risks: a secret stops being a secret if you tell it, or if it later appears in a published patent; a sloppy contract can give work away; ask David Shore, and SSA if needed, before sale or exclusive-licence money; exclusive rights to a non-qualifying party can end the cheap USPTO fee rate.",
             fontsize=7.5, color=INK, ha="left", va="top", wrap=True)

    footer(fig, "Sources: BANKROLL-PRICING.md; COST-OPTIONS-OPEN-ITEMS.md §4. Full write-up: MIN-SELL-PATHWAY.md.")
    return save(fig, "09-min-sell-pathway.png")


def build_pdf():
    """CHARTS-v6.pdf = existing 01-07 plus new 08 and 09, one PNG per page."""
    names = [
        "01-fee-options.png",
        "02-license-ranking.png",
        "03-sale-prices.png",
        "04-buyer-map.png",
        "05-value-by-stage.png",
        "06-bankroll-timeline.png",
        "07-strategy-matrix.png",
        "08-self-fund-gap.png",
        "09-min-sell-pathway.png",
    ]
    out = HERE / "CHARTS-v6.pdf"
    pages = []
    for n in names:
        p = HERE / n
        if not p.exists():
            raise SystemExit(f"missing {p}")
        pages.append(p)

    # Convert PNGs to a multi-page PDF, each page sized to the PNG in inches at DPI
    pil_pages = []
    for p in pages:
        im = Image.open(p).convert("RGB")
        pil_pages.append(im)
    first, rest = pil_pages[0], pil_pages[1:]
    first.save(out, "PDF", resolution=DPI, save_all=True, append_images=rest)
    print("wrote", out, "pages", 1 + len(rest))
    return out


if __name__ == "__main__":
    chart08()
    chart09()
    build_pdf()

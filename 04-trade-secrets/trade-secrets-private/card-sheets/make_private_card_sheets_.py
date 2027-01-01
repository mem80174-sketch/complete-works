#!/usr/bin/env python3
"""PRIVATE card sheets for project, : TC1, TC2, X2.

Stays only in /workspace/legal/trade-secrets-private/card-sheets/.
Recites already-sealed prompts so the owner can decide. Does not recommend.
Does not extend any making or growth method.
"""
from __future__ import annotations

from pathlib import Path
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Rectangle

OUT = Path(__file__).resolve.parent
W, H, DPI = 1080, 1920, 120

GREY = "#d9dde3"
YEL = "#fff3b0"
BLU = "#cfe3ff"
INK = "#222222"
EDGE = "#444444"
MUTED = "#4a5568"
HEADER = "#4a1c1c"  # private: dark red-brown
WHITE = "#ffffff"
SOFT = "#f4f6f8"
CREAM = "#fff8e7"
PINK = "#fde8e8"
FONT = "DejaVu Sans"


def new_fig:
    fig, ax = plt.subplots(figsize=(W / DPI, H / DPI), dpi=DPI)
    ax.set_xlim(0, W)
    ax.set_ylim(0, H)
    ax.set_aspect("equal")
    ax.axis("off")
    fig.patch.set_facecolor(WHITE)
    ax.set_facecolor(WHITE)
    fig.subplots_adjust(left=0, right=1, top=1, bottom=0)
    return fig, ax


def rbox(ax, x, y, w, h, fc, ec=EDGE, lw=1.8, radius=14):
    patch = FancyBboxPatch(
        (x, y), w, h,
        boxstyle=f"round,pad=0,rounding_size={radius}",
        facecolor=fc, edgecolor=ec, linewidth=lw,
        clip_on=False, mutation_aspect=1, zorder=2,
    )
    ax.add_patch(patch)
    return patch


def txt(ax, x, y, s, fs, ha="center", va="center", weight="normal", color=INK):
    ax.text(
        x, y, s, fontsize=fs, ha=ha, va=va, weight=weight,
        color=color, fontfamily=FONT, linespacing=1.28, clip_on=False, zorder=5,
    )


def arrow(ax, x1, y1, x2, y2, lw=2.2, scale=16):
    ax.add_patch(
        FancyArrowPatch(
            (x1, y1), (x2, y2),
            arrowstyle="-|>", mutation_scale=scale, lw=lw,
            color="#333333", clip_on=False, zorder=4,
            connectionstyle="arc3,rad=0",
        )
    )


def wrap_lines(text, fs, width_px):
    px_per_pt = DPI / 72.0
    char_w = fs * px_per_pt * 0.52
    max_chars = max(10, int(width_px / char_w))
    words = text.split
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip
        if len(trial) <= max_chars:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines or [""]


def wrapped_text(ax, x, y, text, fs, width_px, ha="center", va="top",
                 weight="normal", color=INK, leading=1.25):
    lines = wrap_lines(text, fs, width_px)
    px_per_pt = DPI / 72.0
    lh = fs * px_per_pt * leading
    y0 = y if va == "top" else y + (len(lines) - 1) * lh / 2
    vas = "top" if va == "top" else "center"
    for i, line in enumerate(lines):
        ax.text(
            x, y0 - i * lh, line, fontsize=fs, ha=ha, va=vas,
            weight=weight, color=color, fontfamily=FONT, zorder=5, clip_on=False,
        )
    return len(lines) * lh


def save(fig, name):
    path = OUT / name
    fig.savefig(path, dpi=DPI, facecolor=WHITE)
    plt.close(fig)
    os.chmod(path, 0o600)
    return path


def chrome(ax, code, title):
    ax.add_patch(Rectangle((0, 1840), W, 80, facecolor=HEADER, edgecolor="none", zorder=2))
    txt(ax, 540, 1888, f"PRIVATE  ·  YOUR DECISION  ·  CARD {code}", 16, weight="bold", color=WHITE)
    txt(ax, 540, 1858, "Not applied  —  waiting on you  —  stays in the private folder only", 12, color="#f3d2d2")
    txt(ax, 540, 1798, title, 28, weight="bold")
    rbox(ax, 48, 1668, 984, 100, PINK, ec="#a33", lw=1.4, radius=12)
    wrapped_text(
        ax, 540, 1758,
        "PRIVATE sheet. Do not copy into open files. Neutral choice card only — it does not recommend an answer. "
        "the analysis is not an inventor. Under current US law an AI cannot be a named inventor. "
        "Any inventive contribution stays 100% yours. Inventorship and claim scope are questions for your patent attorney.",
        13, 940, ha="center", va="top", color="#3d3d3d", leading=1.25,
    )
    return 1660


def options_block(ax, y_top, labels):
    txt(ax, 72, y_top, "YOUR OPTIONS  (pick one — none is recommended here)", 13,
        ha="left", weight="bold", color=MUTED)
    y = y_top - 16
    gap_x, gap_y = 16, 14
    bw, bh = (984 - gap_x) / 2, 128
    coords = [
        (48, y - bh),
        (48 + bw + gap_x, y - bh),
        (48, y - 2 * bh - gap_y),
        (48 + bw + gap_x, y - 2 * bh - gap_y),
    ]
    for (x, yy), (num, title, meaning) in zip(coords, labels):
        rbox(ax, x, yy, bw, bh, GREY, radius=12)
        txt(ax, x + 28, yy + bh - 28, str(num), 22, ha="center", weight="bold")
        txt(ax, x + 52, yy + bh - 28, title, 15, ha="left", weight="bold")
        wrapped_text(
            ax, x + bw / 2, yy + bh - 52, meaning, 13, bw - 24,
            ha="center", va="top", color=MUTED, leading=1.22,
        )
    return coords[2][1]


def tradeoffs_block(ax, y_top, lines, height=210):
    y = y_top - height
    rbox(ax, 48, y, 984, height, SOFT, ec="#b0b6be", lw=1.2, radius=12)
    txt(ax, 72, y_top - 22, "PLAIN TRADE-OFFS  (process only — not a pick)", 12,
        ha="left", weight="bold", color=MUTED)
    body_y = y_top - 44
    px_per_pt = DPI / 72.0
    lh = 12 * px_per_pt * 1.22
    cursor = body_y
    for line in lines:
        for wline in wrap_lines(line, 12, 940):
            ax.text(
                72, cursor, wline, fontsize=12, ha="left", va="top",
                color=INK, fontfamily=FONT, zorder=5, clip_on=False,
            )
            cursor -= lh
        cursor -= lh * 0.15
    return y


def footer(ax, catalog):
    ax.add_patch(Rectangle((0, 0), W, 70, facecolor=HEADER, edgecolor="none", zorder=2))
    txt(
        ax, 540, 48,
        "How to answer: reply with the card code and 1, 2, 3, or 4, in your own words why.",
        12, color=WHITE,
    )
    txt(
        ax, 540, 24,
        f"PRIVATE  ·  {catalog}  ·  Stays in this folder only. Adds no invention. 20 Nov 2026, Pacific Time.",
        10, color="#f3d2d2",
    )


# ---------- diagrams ----------

def diag_tc1(ax, y_mid):
    rbox(ax, 48, y_mid - 90, 300, 180, GREY, radius=14)
    txt(ax, 198, y_mid + 50, "Liquid metal", 15, weight="bold")
    txt(ax, 198, y_mid - 10, "not allowed in\nsome uses\n(conductive;\ncorrosive to Al)", 12, color=MUTED)
    rbox(ax, 390, y_mid - 90, 300, 180, GREY, radius=14)
    txt(ax, 540, y_mid + 50, "Indium", 15, weight="bold")
    txt(ax, 540, y_mid, "works, but\ncan be too costly", 12, color=MUTED)
    rbox(ax, 732, y_mid - 90, 300, 180, YEL, radius=14)
    txt(ax, 882, y_mid + 40, "Your N1 paste\nas fallback  ?", 15, weight="bold")
    txt(ax, 882, y_mid - 20, "this use-case is\nthe sealed prompt", 12, color=MUTED)
    txt(ax, 540, y_mid - 125, "The paste itself is already yours. This card is only about this fallback use.", 13, color=MUTED)


def diag_tc2(ax, y_mid):
    rbox(ax, 80, y_mid - 20, 280, 140, GREY, radius=14)
    txt(ax, 220, y_mid + 50, "Your BAs method", 14, weight="bold")
    txt(ax, 220, y_mid + 10, "(method itself is\nalready a secret;\nnot changed here)", 11, color=MUTED)
    arrow(ax, 360, y_mid + 70, 500, y_mid + 100)
    arrow(ax, 360, y_mid + 20, 500, y_mid - 10)
    rbox(ax, 500, y_mid + 50, 500, 90, GREY, radius=14)
    txt(ax, 750, y_mid + 95, "General chip spreaders", 15, weight="bold")
    rbox(ax, 500, y_mid - 80, 500, 110, YEL, radius=14)
    txt(ax, 750, y_mid - 25, "Direct bonding onto\nGaN-class power devices  ?", 15, weight="bold")
    txt(ax, 540, y_mid - 125, "This card is about which product niche the method output is aimed at. Method untouched.", 13, color=MUTED)


def diag_x2(ax, y_mid):
    rbox(ax, 80, y_mid - 20, 280, 140, BLU, radius=14)
    txt(ax, 220, y_mid + 50, "Open card C2", 15, weight="bold")
    txt(ax, 220, y_mid + 10, "pocket trigger\noption (undecided)", 13, color=MUTED)
    rbox(ax, 420, y_mid - 20, 240, 140, YEL, radius=14)
    txt(ax, 540, y_mid + 50, "Involves an\nN-family medium", 14, weight="bold")
    arrow(ax, 360, y_mid + 50, 420, y_mid + 50)
    rbox(ax, 720, y_mid + 40, 280, 90, GREY, radius=12)
    txt(ax, 860, y_mid + 85, "Open catalog  ?", 14, weight="bold")
    rbox(ax, 720, y_mid - 80, 280, 90, GREY, radius=12)
    txt(ax, 860, y_mid - 35, "Private catalog  ?", 14, weight="bold")
    arrow(ax, 660, y_mid + 70, 720, y_mid + 85)
    arrow(ax, 660, y_mid + 20, 720, y_mid - 35)
    txt(ax, 540, y_mid - 125, "If you pick C2, which catalog should that card live in?", 13, color=MUTED)


OPTS_TC = [
    ("1", "Keep", "You include this option in your private work. Ask counsel first: it started as an optional prompt, not your words."),
    ("2", "Drop", "You set it aside. It is not used in models or filings. The sealed prompt stays only as a private record."),
    ("3", "Test later (free sim)", "No keep-or-drop yet. A later free sim can be run in the private folder. That does not change claims or inventorship."),
    ("4", "Ask counsel first", "Pause until your lawyer reviews it. Safest if inventorship, secrecy, or claim scope is unclear."),
]
OPTS_X2 = [
    ("1", "Open catalog", "If you keep C2, the card would live in the open catalog. That can put a trade-secret medium in an open file."),
    ("2", "Private catalog only", "If you keep C2, the card would live only in this private folder. The open C2 sheet would stay generic."),
    ("3", "Decide after C2", "Wait until you pick Keep or Drop on C2. If you drop C2, this placement question may not be needed."),
    ("4", "Ask counsel first", "Pause until your lawyer reviews catalog placement and secrecy. Nothing is moved or applied."),
]

TRADE_TC1 = [
    "• Keep: you adopt this fallback use of your already-yours N1 paste. The use-case framing started as an optional prompt, so a counsel check protects inventorship.",
    "• Drop: this fallback use is unused. Your N1 paste itself stays yours either way.",
    "• Test later: a private sim can compare N1 in the uses where liquid metal is not allowed. A sim does not file or assign inventorship.",
    "• Ask counsel: nothing is applied or dropped. Cautious if you are unsure about secrecy or claim scope.",
]
TRADE_TC2 = [
    "• Keep: you aim method output at that product niche. The method itself is not changed or extended. The niche choice started as an optional prompt, so a counsel check matters. Related flag X4: this would want both this folder (method) and the full catalog (product) — you would still decide that separately.",
    "• Drop: this niche aim is unused. Your method secret stays untouched either way.",
    "• Test later: any later test stays in this private folder and does not extend the making method.",
    "• Ask counsel: nothing is applied or dropped. Cautious if product-vs-method placement (X4) or inventorship is unclear.",
]
TRADE_X2 = [
    "• Open catalog: easier to see next to other open cards, but a trade-secret medium could sit in an open file (the same kind of issue as X1).",
    "• Private only: tighter secrecy. The open C2 sheet would not carry the medium. You would look here for the full card.",
    "• Decide after C2: avoids placing anything until you know whether C2 is even being kept.",
    "• Ask counsel: nothing is moved. Cautious if you are unsure how catalog placement affects trade-secret protection.",
]


def render(code, title, catalog, about, sealed_prompt, model, diag, opts, trade, fname):
    fig, ax = new_fig
    y = chrome(ax, code, title)
    about_h = 145
    y2 = y - 8 - about_h
    rbox(ax, 48, y2, 984, about_h, SOFT, ec="#b0b6be", lw=1.2, radius=12)
    txt(ax, 72, y - 28, "WHAT THIS DECISION IS", 12, ha="left", weight="bold", color=MUTED)
    wrapped_text(ax, 540, y - 48, about, 15, 940, ha="center", va="top", leading=1.25)

    # sealed prompt box (private sheet may recite it)
    sh = 155
    y3 = y2 - 12 - sh
    rbox(ax, 48, y3, 984, sh, CREAM, ec="#c9a227", lw=1.4, radius=12)
    txt(ax, 72, y2 - 32, "ALREADY-SEALED PROMPT  (recited only so you can decide; not a recommendation)", 11,
        ha="left", weight="bold", color="#6a5200")
    wrapped_text(ax, 540, y2 - 54, sealed_prompt, 14, 940, ha="center", va="top", leading=1.25)

    # model / note
    mh = 165
    y4 = y3 - 12 - mh
    rbox(ax, 48, y4, 984, mh, BLU, radius=12)
    txt(ax, 72, y3 - 32, "WHAT THE MODEL / RECORD ALREADY SHOWED  (not a recommendation)", 11,
        ha="left", weight="bold", color="#1a3658")
    wrapped_text(ax, 540, y3 - 54, model, 14, 940, ha="center", va="top", leading=1.25)

    txt(ax, 72, y4 - 22, "WHERE THIS SITS  (outline only)", 12, ha="left", weight="bold", color=MUTED)
    mid = (y4 - 36 + 820) / 2
    diag(ax, mid)

    y5 = options_block(ax, 800, opts)
    tradeoffs_block(ax, y5 - 16, trade, height=215)
    footer(ax, catalog)
    png = save(fig, fname + ".png")

    md = (
        f"# PRIVATE Card {code} — {title}\n\n"
        f"**PRIVATE. Stays only in** `/workspace/legal/trade-secrets-private/card-sheets/`.\n"
        f"Do not copy into open files.\n\n"
        f"**Status:** not applied. Waiting on your decision. 20 Nov 2026, Pacific Time.\n\n"
        f"**Read first.** Neutral choice card. It does not recommend an answer. the analysis is not an inventor. "
        f"Under current US law an AI cannot be a named inventor. Any inventive contribution stays 100% yours. "
        f"Inventorship and claim scope are questions for your patent attorney.\n\n"
        f"**Visual:** `{fname}.png`.\n\n"
        f"## What this decision is\n{about}\n\n"
        f"## Catalog\n{catalog}\n\n"
        f"## Already-sealed prompt (recited only so you can decide; not a recommendation)\n{sealed_prompt}\n\n"
        f"## What the model / record already showed (not a recommendation)\n{model}\n\n"
        f"## Your options\n"
        + "\n".join(f"{n}. **{ti}** — {m}" for n, ti, m in opts)
        + "\n\n## Plain trade-offs (process only — not a pick)\n"
        + "\n".join(trade)
        + f"\n\n## How to answer\nReply with **{code}** and **1, 2, 3, or 4**, in your own words why. Nothing is applied until you do.\n\n"
        "---\n*PRIVATE. This sheet adds no invention. Mode 600.*\n"
    )
    mdpath = OUT / (fname + ".md")
    mdpath.write_text(md)
    os.chmod(mdpath, 0o600)
    return png, mdpath


def render_index:
    fig, ax = new_fig
    ax.add_patch(Rectangle((0, 1840), W, 80, facecolor=HEADER, edgecolor="none", zorder=2))
    txt(ax, 540, 1888, "PRIVATE  ·  YOUR DECISION MENU", 18, weight="bold", color=WHITE)
    txt(ax, 540, 1858, "Not applied  —  stays in this folder only", 13, color="#f3d2d2")
    txt(ax, 540, 1790, "Private cards waiting on you", 28, weight="bold")
    rbox(ax, 48, 1648, 984, 114, PINK, ec="#a33", lw=1.4, radius=12)
    wrapped_text(
        ax, 540, 1746,
        "These three sheets stay in the private folder only. None were auto-applied. "
        "the analysis is not an inventor. An AI cannot be a named inventor under current US law. "
        "Inventive contribution stays 100% yours. Do not copy them into open files.",
        13, 940, ha="center", va="top", color="#3d3d3d", leading=1.25,
    )
    rows = [
        ("TC1", "Paste fallback option", "trade secrets  ·  "),
        ("TC2", "Making-method niche option", "trade secrets  ·  related flag X4"),
        ("X2", "If you keep C2, which catalog?", "cross-catalog placement"),
    ]
    # disclaimer bottom is 1660; list fully below
    y = 1636
    rbox(ax, 48, 1160, 984, y - 1160, SOFT, ec="#b0b6be", lw=1.2, radius=12)
    for i, (code, title, cat) in enumerate(rows):
        yy = y - 24 - i * 150 - 120
        rbox(ax, 70, yy, 940, 130, WHITE, ec="#c5cad1", lw=1.0, radius=10)
        rbox(ax, 90, yy + 33, 110, 64, GREY, radius=8)
        txt(ax, 145, yy + 65, code, 16, weight="bold")
        txt(ax, 230, yy + 80, title, 18, ha="left", weight="bold")
        txt(ax, 230, yy + 46, cat, 13, ha="left", color=MUTED)
    rbox(ax, 48, 680, 984, 450, CREAM, ec="#c9a227", lw=1.2, radius=12)
    txt(ax, 72, 1100, "ALSO STILL WAITING  (no sheets in this pack)", 13, ha="left", weight="bold", color="#6a5200")
    wrapped_text(
        ax, 540, 1070,
        "X3, X4, and X5 are earlier cross-catalog flags that were not part of this card-sheet pack "
        "(this pack covers S1-S6, C1-C7, X2, TC1, TC2). They remain your decisions and were not applied. "
        "X3: whether your private heat-store medium should also be used in the nuclear and power-electronics work. "
        "X4: if you keep TC2, whether it lives in both this folder (method) and the full catalog (product). "
        "X5: if you keep open card C6, how it should sit next to nuclear-site compute. "
        "Ask if you want the same kind of individual sheet for X3, X4, or X5.",
        15, 940, ha="center", va="top", leading=1.28,
    )
    footer(ax, "private cards only")
    return save(fig, "INDEX-PRIVATE-CARDS.png")


def main:
    jobs = [
        dict(
            code="TC1", title="Paste fallback option",
            catalog="trade-secrets-private",
            about="This is a keep / drop / test / counsel choice about a fallback use of your already-yours N1 paste. The paste itself stays yours either way. The fallback use-case did not come from your words. Still undecided.",
            sealed_prompt="Use your N1 paste where liquid metal is not allowed (electrically conductive, corrosive to aluminium) and indium is too costly.",
            model="In the private improve-pass model, N1 beat standard paste and, at its stand-in conductivity, trailed indium and liquid metal. Model only — not proof, and not a reason to pick this fallback.",
            diag=diag_tc1, opts=OPTS_TC, trade=TRADE_TC1,
            fname="CARD-TC1-paste-fallback",
        ),
        dict(
            code="TC2", title="Making-method niche option",
            catalog="trade-secrets-private  ·  related flag X4",
            about="This is a keep / drop / test / counsel choice about which product niche your already-secret BAs making method is aimed at. The method itself is not read, written, changed, or extended here. The niche aim did not come from your words. Still undecided.",
            sealed_prompt="Aim your BAs method output at direct bonding onto power devices (GaN class) rather than general chip spreaders.",
            model="Private improve-pass note: the value of your BAs method in chips is cost, size, CTE match, and direct integration, not peak conductivity. Public literature already reports BAs bonded to GaN devices. Pointer only — not a reason to pick this niche. Flag X4 is still yours and is not decided here.",
            diag=diag_tc2, opts=OPTS_TC, trade=TRADE_TC2,
            fname="CARD-TC2-making-method-niche",
        ),
        dict(
            code="X2", title="If you keep C2, which catalog?",
            catalog="cross-catalog placement  ·  private",
            about="Open card C2 (pocket trigger option) involves an N-family medium. This card is only about where that would live if you keep C2. It does not decide C2 itself, and it does not apply C2.",
            sealed_prompt="Cross-catalog flag X2, already written: open card C2 involves an N-family medium. If you pick C2, which catalog does it live in?",
            model="Nothing was placed. C2 is still undecided on the open side. A short open C2 sheet exists with no medium name. This private sheet is the place for the catalog-placement choice.",
            diag=diag_x2, opts=OPTS_X2, trade=TRADE_X2,
            fname="CARD-X2-c2-catalog-placement",
        ),
    ]
    for j in jobs:
        png, md = render(**j)
        print(f"OK {j['code']} {png.name} {md.name}")
    idx = render_index
    print(f"OK INDEX {idx.name}")


if __name__ == "__main__":
    main

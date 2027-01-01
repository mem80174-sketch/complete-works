#!/usr/bin/env python3
"""Patent-style black-and-white draft sheet renderer for Phase 3 ().
NEW sheets only. No dimensions unless passed in as already-the (we pass none).
"""
from __future__ import annotations

from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Rectangle, Circle, FancyArrowPatch, Polygon, Ellipse, Arc
from matplotlib.lines import Line2D
import math

# US letter, drawing area in inches
W, H = 8.5, 11.0
# margins (inches)
ML, MR, MB, MT = 0.6, 0.6, 0.85, 0.7


class Sheet:
    def __init__(self, family_id: str, fig_id: str, brief: str, sheet_no: int, sheet_total: int):
        self.family_id = family_id
        self.fig_id = fig_id
        self.brief = brief
        self.sheet_no = sheet_no
        self.sheet_total = sheet_total
        self.fig, self.ax = plt.subplots(figsize=(W, H), dpi=150)
        self.ax.set_xlim(0, W)
        self.ax.set_ylim(0, H)
        self.ax.set_aspect("equal")
        self.ax.axis("off")
        self.fig.patch.set_facecolor("white")
        self.ax.set_facecolor("white")
        self._frame
        self._header_footer
        # usable drawing region
        self.x0, self.x1 = ML + 0.05, W - MR - 0.05
        self.y0, self.y1 = MB + 0.55, H - MT - 0.35

    def _frame(self):
        # light border (draft; not a formal USPTO margin rule check)
        self.ax.add_patch(Rectangle((0.35, 0.4), W - 0.7, H - 0.75,
                                    fill=False, linewidth=0.6, edgecolor="black"))

    def _header_footer(self):
        self.ax.text(W / 2, H - 0.38,
                     "DRAFT — FOR the REVIEW  ·  NEW SHEET (does not amend any filed packet)",
                     ha="center", va="center", fontsize=7, color="black")
        self.ax.text(ML, 0.55, f"{self.family_id}    Sheet {self.sheet_no} of {self.sheet_total}",
                     ha="left", va="center", fontsize=7)
        self.ax.text(W - MR, 0.55, "No invented dimensions. TBD by tests/bench where noted.  modes kept.",
                     ha="right", va="center", fontsize=6)
        # FIG label
        self.ax.text(W / 2, 0.28, self.fig_id, ha="center", va="center",
                     fontsize=12, fontweight="bold")

    def text(self, x, y, s, size=8, ha="left", va="center", weight="normal", rot=0):
        self.ax.text(x, y, s, fontsize=size, ha=ha, va=va, fontweight=weight,
                     rotation=rot, color="black", zorder=5)

    def line(self, x1, y1, x2, y2, lw=1.0, style="-"):
        self.ax.plot([x1, x2], [y1, y2], color="black", lw=lw, ls=style, solid_capstyle="butt", zorder=3)

    def rect(self, x, y, w, h, lw=1.1, hatch=None):
        self.ax.add_patch(Rectangle((x, y), w, h, fill=False, linewidth=lw,
                                    edgecolor="black", hatch=hatch, zorder=2))

    def rrect(self, x, y, w, h, lw=1.1, rad=0.06):
        self.ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle=f"round,pad=0,rounding_size={rad}",
                                         fill=False, linewidth=lw, edgecolor="black", zorder=2))

    def circle(self, x, y, r, lw=1.1):
        self.ax.add_patch(Circle((x, y), r, fill=False, linewidth=lw, edgecolor="black", zorder=2))

    def arrow(self, x1, y1, x2, y2, lw=1.0):
        self.ax.annotate("", xy=(x2, y2), xytext=(x1, y1),
                         arrowprops=dict(arrowstyle="-|>", color="black", lw=lw), zorder=3)

    def callout(self, px, py, num, side="right", length=0.45, size=8):
        """Leader from a point on a part to a reference numeral."""
        if side == "right":
            self.line(px, py, px + length, py, lw=0.7)
            self.text(px + length + 0.06, py, str(num), size=size, ha="left", va="center", weight="bold")
        elif side == "left":
            self.line(px, py, px - length, py, lw=0.7)
            self.text(px - length - 0.06, py, str(num), size=size, ha="right", va="center", weight="bold")
        elif side == "up":
            self.line(px, py, px, py + length, lw=0.7)
            self.text(px, py + length + 0.08, str(num), size=size, ha="center", va="bottom", weight="bold")
        else:
            self.line(px, py, px, py - length, lw=0.7)
            self.text(px, py - length - 0.08, str(num), size=size, ha="center", va="top", weight="bold")

    def labeled_box(self, x, y, w, h, num, name, side="right", size=7):
        self.rect(x, y, w, h)
        # wrap name inside if room
        if name and w >= 0.9 and h >= 0.35:
            self.text(x + w / 2, y + h / 2, _wrap(name, 18 if w < 1.6 else 28),
                      size=6, ha="center", va="center")
        cx, cy = x + w, y + h * 0.7
        if side == "left":
            cx = x
        elif side == "up":
            cx, cy = x + w / 2, y + h
        elif side == "down":
            cx, cy = x + w / 2, y
        self.callout(cx if side in ("left", "right") else cx,
                     cy if side in ("up", "down") else cy,
                     num, side=side)

    def footnote(self, s):
        # wrap so text stays inside the border
        words=str(s).split
        lines, cur=[], ""
        for w in words:
            cand=(cur+" "+w).strip
            if len(cand)>98 and cur:
                lines.append(cur); cur=w
            else:
                cur=cand
        if cur: lines.append(cur)
        y=self.y0 + 0.08 + 0.14*max(0, len(lines)-1)
        self.text(self.x0, y, "\n".join(lines[:3]), size=6, ha="left", va="bottom")

    def title_line(self, s):
        self.text((self.x0 + self.x1) / 2, self.y1 - 0.08, s, size=8, ha="center", va="top")

    def save(self, png: Path, svg: Path):
        png.parent.mkdir(parents=True, exist_ok=True)
        svg.parent.mkdir(parents=True, exist_ok=True)
        self.fig.savefig(png, dpi=150, facecolor="white", bbox_inches="tight", pad_inches=0.05)
        self.fig.savefig(svg, facecolor="white", bbox_inches="tight", pad_inches=0.05)
        plt.close(self.fig)


def _wrap(s, n=22):
    s = str(s)
    if len(s) <= n:
        return s
    words = s.split
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip
        if len(t) > n and cur:
            lines.append(cur)
            cur = w
        else:
            cur = t
    if cur:
        lines.append(cur)
    return "\n".join(lines[:3])

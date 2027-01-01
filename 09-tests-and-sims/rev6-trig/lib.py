import math, numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, FancyArrow, Circle, Ellipse, Rectangle
W, H = 2400, 1600
ALL_TEXT = []
class Sheet:
    def __init__(self, fig_no, title, sheet_no):
        self.fig = plt.figure(figsize=(24, 16), dpi=100)
        self.ax = self.fig.add_axes([0, 0, 1, 1])
        ax = self.ax
        ax.set_xlim(0, W); ax.set_ylim(0, H); ax.axis("off")
        self.texts = []
        ax.add_patch(Rectangle((25, 25), W - 50, H - 50, fill=False, lw=3, ec="k"))
        self.text(W / 2, H - 80, "FIG. %d" % fig_no, 40, weight="bold")
        self.text(W / 2, H - 135, title, 24)
        self.text(W - 60, 52, "SHEET %d OF 4" % sheet_no, 14, ha="right")
        self.text(60, 52, "REV 6 DRAWER-FREE HEX DIAMOND CONSOLE AND ECOSYSTEM", 14, ha="left")
    def text(self, x, y, s, size=15, ha="center", va="center", weight="normal", rot=0, bg=False, color="k", style="normal"):
        kw = dict(ha=ha, va=va, fontsize=size, fontweight=weight, rotation=rot, color=color, family="DejaVu Sans", fontstyle=style, zorder=10)
        if bg: kw["bbox"] = dict(fc="white", ec="none", pad=2.0)
        t = self.ax.text(x, y, s, **kw)
        self.texts.append(t); ALL_TEXT.append(s)
        return t
    def poly(self, pts, fc="white", lw=2.2, z=2, ls="-", ec="k", hatch=None, closed=True):
        p = Polygon(pts, closed=closed, fc=fc, ec=ec, lw=lw, ls=ls, zorder=z, hatch=hatch)
        self.ax.add_patch(p); return p
    def rect(self, x0, y0, x1, y1, **kw): return self.poly([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], **kw)
    def line(self, pts, lw=2.0, ls="-", z=3, c="k"):
        a = np.array(pts); self.ax.plot(a[:, 0], a[:, 1], color=c, lw=lw, ls=ls, zorder=z, solid_capstyle="butt")
    def circ(self, x, y, r, **kw):
        kw.setdefault("fc", "white"); kw.setdefault("lw", 2); kw.setdefault("z", 3)
        c = Circle((x, y), r, fc=kw["fc"], ec=kw.get("ec", "k"), lw=kw["lw"], ls=kw.get("ls", "-"), zorder=kw["z"]); self.ax.add_patch(c); return c
    def silhouette(self, polys, lw=2.4, z=2):
        for p in polys:
            self.ax.add_patch(Polygon(p, closed=True, fc="k", ec="k", lw=2 * lw + 1, zorder=z, joinstyle="round"))
        for p in polys:
            self.ax.add_patch(Polygon(p, closed=True, fc="white", ec="white", lw=2 * lw - 3, zorder=z + 0.01, joinstyle="round"))
    def arrow_head(self, p0, p1, size=16, c="k", lw=2, fill=True):
        d = np.array(p1, float) - np.array(p0, float); L = np.hypot(*d); u = d / L; n = np.array([-u[1], u[0]])
        tip = np.array(p1, float); b = tip - u * size
        self.ax.add_patch(Polygon([tip, b + n * size * 0.36, b - n * size * 0.36], closed=True, fc=c if fill else "white", ec=c, lw=lw, zorder=6))
    def dim(self, p0, p1, label, off=0, size=14, ext=None, label_off=0, rot=None, both=True, ah=13):
        """dimension line from p0 to p1 (already at final location). ext: list of extension line segments."""
        if ext:
            for e in ext: self.line(e, lw=1.3, z=3)
        self.line([p0, p1], lw=1.6, z=4)
        self.arrow_head(p1, p0, 13, lw=1) if False else None
        self.arrow_head(p0, p1, ah, lw=1); self.arrow_head(p1, p0, ah, lw=1)
        mx, my = (p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2
        ang = math.degrees(math.atan2(p1[1] - p0[1], p1[0] - p0[0]))
        if rot is None: rot = ang if abs(ang) < 90 else ang - 180
        self.text(mx, my + label_off, label, size, rot=rot, bg=True)
    def solid_arrow(self, pts, w=14, head=30):
        """thick solid exhaust arrow along polyline end with head (straight last seg)."""
        self.line(pts[:-1] + [pts[-1]], lw=w * 0.6, z=6, c="k") if False else None
        a = np.array(pts, float); end = a[-1]; d = end - a[-2]; u = d / np.hypot(*d)
        base = end - u * head
        self.ax.plot(*zip(*(list(map(tuple, a[:-1])) + [tuple(base)])), color="k", lw=w * 0.5, zorder=6, solid_capstyle="butt", solid_joinstyle="round")
        n = np.array([-u[1], u[0]])
        self.ax.add_patch(Polygon([end, base + n * w * 0.9, base - n * w * 0.9], closed=True, fc="k", ec="k", lw=1, zorder=6))
    def hollow_arrow(self, pts, w=14, head=30):
        a = np.array(pts, float); end = a[-1]; d = end - a[-2]; u = d / np.hypot(*d)
        base = end - u * head
        n = np.array([-u[1], u[0]])
        body = list(map(tuple, a[:-1])) + [tuple(base)]
        # double outline for hollow body: black wide line then white narrower
        xs, ys = zip(*body)
        self.ax.plot(xs, ys, color="k", lw=w * 0.5 + 3.5, zorder=6, solid_capstyle="butt", solid_joinstyle="round")
        self.ax.plot(xs, ys, color="white", lw=w * 0.5 - 0.5, zorder=6.1, solid_capstyle="butt", solid_joinstyle="round")
        self.ax.add_patch(Polygon([end, base + n * w * 0.9, base - n * w * 0.9], closed=True, fc="white", ec="k", lw=2.2, zorder=6.2))
        t0 = a[0]; self.ax.plot([t0[0] - n[0] * w * 0.25, t0[0] + n[0] * w * 0.25], [t0[1] - n[1] * w * 0.25, t0[1] + n[1] * w * 0.25], color='k', lw=2.2, zorder=6.3) if False else None
    def thin_arrow(self, pts, lw=1.8, head=15):
        a = np.array(pts, float); end = a[-1]; d = end - a[-2]; u = d / np.hypot(*d); base = end - u * head * 0.8
        xs, ys = zip(*(list(map(tuple, a[:-1])) + [tuple(base)]))
        self.ax.plot(xs, ys, color="k", lw=lw, zorder=6, ls=(0, (6, 3)))
        self.arrow_head(a[-2] if False else base - u * 0.1, end, head, lw=1)
    def callout(self, n, lab, tgt, size=17, r=17, dot=True):
        """numeral at lab, leader to tgt"""
        t = self.text(lab[0], lab[1], str(n), size, weight="bold")
        d = np.array(tgt, float) - np.array(lab, float); L = np.hypot(*d); u = d / L
        w = 12 + 7 * len(str(n))
        # start at edge of text box along direction
        sx = abs(u[0]) and (w / abs(u[0])) or 1e9; sy = (14 / abs(u[1])) if abs(u[1]) > 1e-9 else 1e9
        k = min(sx, sy) + 3
        s = np.array(lab) + u * k
        self.line([s, tgt], lw=1.5, z=7)
        if dot: self.circ(tgt[0], tgt[1], 4.2, fc="k", lw=1, z=8)
    def legend(self, x0, y1, rows, title="KEY", colw=None, size=14, rowh=31, width=None, ncol=1, toff=80):
        """rows list of (num, text). box top-left x0,y1. returns bottom y"""
        n = len(rows); per = math.ceil(n / ncol)
        width = width or 520
        hgt = 52 + per * rowh + 14
        self.rect(x0, y1 - hgt, x0 + width * ncol, y1, fc="white", lw=2.2, z=1)
        self.text(x0 + 16, y1 - 26, title, 16, ha="left", weight="bold")
        for i, (num, s) in enumerate(rows):
            c, r = divmod(i, per)
            yy = y1 - 62 - r * rowh; xx = x0 + c * width
            self.text(xx + 16, yy, str(num), size, ha="left", weight="bold")
            self.text(xx + toff, yy, s, size, ha="left")
        return y1 - hgt
    def save(self, path):
        self.fig.canvas.draw()
        rend = self.fig.canvas.get_renderer()
        boxes = []
        for t in self.texts:
            if not t.get_text().strip(): continue
            bb = t.get_window_extent(rend)
            boxes.append((t.get_text(), bb))
        bad = []
        for i in range(len(boxes)):
            a = boxes[i][1]
            if a.x0 < 30 or a.x1 > W - 30 or a.y0 < 30 or a.y1 > H - 30: bad.append(("OUT", boxes[i][0]))
            for j in range(i + 1, len(boxes)):
                b = boxes[j][1]
                if a.x0 < b.x1 - 1 and b.x0 < a.x1 - 1 and a.y0 < b.y1 - 1 and b.y0 < a.y1 - 1:
                    bad.append((boxes[i][0], boxes[j][0]))
        self.fig.savefig(path, dpi=100, facecolor="white")
        plt.close(self.fig)
        return bad

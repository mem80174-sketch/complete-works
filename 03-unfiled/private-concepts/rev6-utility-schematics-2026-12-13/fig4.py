from lib import *
import ctrl as C
def rot(pts, c, deg):
    t = math.radians(deg); ct, st = math.cos(t), math.sin(t)
    return [(c[0] + (x - c[0]) * ct - (y - c[1]) * st, c[1] + (x - c[0]) * st + (y - c[1]) * ct) for x, y in pts]
def rrect(x0, y0, x1, y1, r, n=6):
    pts = []
    for (cx, cy, a0) in ((x1 - r, y1 - r, 0), (x0 + r, y1 - r, 90), (x0 + r, y0 + r, 180), (x1 - r, y0 + r, 270)):
        for k in range(n + 1):
            a = math.radians(a0 + 90 * k / n); pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    return pts
def half_icon(h=70):
    """controller half front silhouette scaled to height h px"""
    g = C.edge_poly(0, 2); hd = C.hull(C.flat(C.HEAD_PTS, 0, 2))
    allp = g + hd; x0 = min(p[0] for p in allp); x1 = max(p[0] for p in allp); z0 = min(p[1] for p in allp); z1 = max(p[1] for p in allp)
    k = h / (z1 - z0)
    cx = (x0 + x1) / 2
    return [[((x - cx) * k, (z - z0) * k - h / 2) for x, z in poly] for poly in (g, hd)], (x1 - x0) * k
def draw_icon(S, kind, c, size, ang=0.0, z=6):
    """draw a device icon centered at c, nominal height size, rotated ang"""
    polys = []
    if kind == "half":
        (g, hd), w = half_icon(size)
        polys = [rot([(c[0] + x, c[1] + y) for x, y in p], c, ang) for p in (g, hd)]
        S.silhouette(polys, lw=1.8, z=z)
    elif kind == "unified":
        (g, hd), w = half_icon(size)
        for sg in (1, -1):
            polys += [rot([(c[0] + sg * (0.56 * w + 0.0) + sg * x * 1.0, c[1] + y) for x, y in p], c, ang) for p in (g, hd)]
        br = [(c[0] - 0.6 * w, c[1] - size * 0.05), (c[0] + 0.6 * w, c[1] - size * 0.05), (c[0] + 0.6 * w, c[1] + size * 0.14), (c[0] - 0.6 * w, c[1] + size * 0.14)]
        polys.append(rot(br, c, ang))
        S.silhouette(polys, lw=1.6, z=z)
    elif kind == "handheld":
        w = size * 1.52; h = size
        p = rrect(c[0] - w / 2, c[1] - h / 2, c[0] + w / 2, c[1] + h / 2, size * 0.1)
        S.poly(rot(p, c, ang), lw=2.0, z=z)
        q = rrect(c[0] - w / 2 + 8, c[1] - h / 2 + 8, c[0] + w / 2 - 8, c[1] + h / 2 - 8, size * 0.06)
        S.poly(rot(q, c, ang), fc="white", lw=1.2, z=z + 0.1)
    elif kind == "keyboard":
        w = size * 1.5; h = size * 0.6
        S.poly(rot(rrect(c[0] - w / 2, c[1] - h / 2, c[0] + w / 2, c[1] + h / 2, 5), c, ang), lw=2.0, z=z)
        for r_ in range(3):
            for k in range(6):
                x0 = c[0] - w / 2 + 8 + k * (w - 16) / 6; y0 = c[1] - h / 2 + 7 + r_ * (h - 14) / 3
                S.poly(rot([(x0, y0), (x0 + (w - 16) / 6 - 3, y0), (x0 + (w - 16) / 6 - 3, y0 + (h - 14) / 3 - 3), (x0, y0 + (h - 14) / 3 - 3)], c, ang), lw=0.9, z=z + 0.1)
    elif kind == "mouse":
        w = size * 0.55; h = size * 0.85
        t = np.linspace(0, 2 * math.pi, 50)
        pts = [(c[0] + w / 2 * math.cos(u) * (1 + 0.15 * math.sin(u)), c[1] + h / 2 * math.sin(u)) for u in t]
        S.poly(rot(pts, c, ang), lw=2.0, z=z)
        S.line(rot([(c[0], c[1]), (c[0], c[1] + h / 2 - 2)], c, ang), lw=1.2, z=z + 0.1)
        S.line(rot([(c[0] - w / 2 + 4, c[1] + h * 0.1), (c[0] + w / 2 - 4, c[1] + h * 0.1)], c, ang), lw=1.2, z=z + 0.1)
K = 0.9
def forearm(S, x0, yc, L, w0, w1):
    top = [(x0 + L * t, yc + (w0 + (w1 - w0) * t) / 2) for t in np.linspace(0, 1, 12)]
    bot = [(x0 + L * t, yc - (w0 + (w1 - w0) * t) / 2) for t in np.linspace(0, 1, 12)][::-1]
    rr = w0 / 2
    cap2 = [(x0 - rr * math.sin(a), yc - rr * math.cos(a)) for a in np.linspace(0, math.pi, 16)]
    S.poly(top + bot + cap2, lw=2.4, z=2)
    S.line([(x0 + L, yc - w1 / 2 - 4), (x0 + L, yc + w1 / 2 + 4)], lw=1.4, ls=(0, (8, 4)), z=3)
def strap(S, xx, yc, hw_, K):
    """adjustable cuff strap: band around the forearm with a buckle on the outer face"""
    S.poly([(xx - 8 * K, yc - hw_ - 7 * K), (xx + 8 * K, yc - hw_ - 7 * K), (xx + 8 * K, yc + hw_ + 7 * K), (xx - 8 * K, yc + hw_ + 7 * K)], lw=1.8, z=4, fc="white")
    S.line([(xx - 8 * K, yc - hw_ - 3 * K), (xx + 8 * K, yc - hw_ - 3 * K)], lw=1.0, z=5)
    S.line([(xx - 8 * K, yc + hw_ + 3 * K), (xx + 8 * K, yc + hw_ + 3 * K)], lw=1.0, z=5)
def pivot(S, p, K, sq=False):
    if sq:
        S.poly(rrect(p[0] - 13 * K, p[1] - 13 * K, p[0] + 13 * K, p[1] + 13 * K, 3), lw=2.0, z=7, fc="white")
    S.circ(p[0], p[1], 9 * K, fc="white", lw=2.0, z=7.1); S.circ(p[0], p[1], 3.0, fc="k", z=8)
    for a_ in (45, 135, 225, 315):
        pass
def dovetail_latch(S, x0, yc_, K, z=6):
    """universal quick-release latch block with dovetail rail on its outer face (drawn pointing +x)"""
    w = 16 * K; h = 30 * K
    S.rect(x0, yc_ - h / 2, x0 + w, yc_ + h / 2, lw=2.0, z=z, fc="white")
    S.poly([(x0 + w, yc_ - 9 * K), (x0 + w + 9 * K, yc_ - 14 * K), (x0 + w + 9 * K, yc_ + 14 * K), (x0 + w, yc_ + 9 * K)], lw=2.0, z=z, fc="white")
    S.circ(x0 + w / 2, yc_, 4.0 * K, fc="white", lw=1.4, z=z + 0.1)
    return x0 + w + 9 * K
def holster(S, x0, yc, side, mode, stowed, dev):
    L = 330 * K; w0, w1 = 84 * K, 58 * K
    forearm(S, x0, yc, L, w0, w1)
    wid = lambda t: (w0 + (w1 - w0) * t) / 2
    sg = side
    info = {}
    # wrist cuff strap + forearm strap
    for tx in (0.16, 0.58):
        xx = x0 + L * tx
        strap(S, xx, yc, wid(tx), K)
        info["strap%.2f" % tx] = (xx, yc + sg * (wid(tx) + 7 * K))
    info["strap0.20"] = info["strap0.16"]
    # brace arm: tapered bar along the forearm, ending in a rounded heel at the wrist
    t_e = 0.86; xe = x0 + L * t_e
    ye_s = yc + sg * (wid(0.10) + 16 * K); ye_e = yc + sg * (wid(t_e) + 16 * K)
    xs = x0 + 30 * K
    bar = [(xs, ye_s - 9 * K), (xe, ye_e - 9 * K), (xe, ye_e + 9 * K), (xs, ye_s + 9 * K)]
    S.poly(bar, lw=2.2, z=4, fc="white")
    S.line([(xs + 6 * K, ye_s), (xe - 6 * K, ye_e)], lw=1.0, z=5)
    heel = [(xs, ye_s + 9 * K), (xs - 20 * K, ye_s + 7 * K), (xs - 28 * K, ye_s), (xs - 20 * K, ye_s - 7 * K), (xs, ye_s - 9 * K)]
    S.poly(heel, lw=2.0, z=4, fc="white")
    info["brace"] = ((xs + xe) / 2, (ys_ := (ye_s + ye_e) / 2)); info["heel"] = (xs - 22 * K, ye_s)
    if mode == "outside":
        # rear-folding flip-back hinge on a short riser bracket
        piv = (xe + 4 * K, ye_e + sg * 58 * K)
        S.poly([(xe - 9 * K, ye_e + sg * 9 * K), (xe + 9 * K, ye_e + sg * 9 * K), (piv[0] + 9 * K, piv[1] - sg * 12 * K), (piv[0] - 9 * K, piv[1] - sg * 12 * K)], lw=2.0, z=5, fc="white")
        pivot(S, piv, K, sq=True)
        info["hinge0"] = (xe, ye_e)
    else:
        # inside-forearm swivel pivot at the brace end, with a detent ring
        piv = (xe, ye_e)
        S.circ(piv[0], piv[1], 14 * K, fc="white", lw=1.4, z=6.5)
        pivot(S, piv, K)
    info["piv"] = piv
    ARM = 62 * K
    arm = [(piv[0] - 2 * K, piv[1] - 8 * K), (piv[0] + ARM, piv[1] - 8 * K), (piv[0] + ARM, piv[1] + 8 * K), (piv[0] - 2 * K, piv[1] + 8 * K)]
    DS = 92 * K
    def place(ang, zz=6, ghost=False):
        S.poly(rot(arm, piv, ang), lw=2.0, z=zz, fc="white")
        la = rot([(piv[0] + ARM, piv[1])], piv, ang)[0]
        # latch drawn in the rotated frame: build latch shapes then rotate
        w = 16 * K; h = 30 * K; x0l = piv[0] + ARM
        lat = [(x0l, piv[1] - h / 2), (x0l + w, piv[1] - h / 2), (x0l + w, piv[1] + h / 2), (x0l, piv[1] + h / 2)]
        dov = [(x0l + w, piv[1] - 9 * K), (x0l + w + 9 * K, piv[1] - 14 * K), (x0l + w + 9 * K, piv[1] + 14 * K), (x0l + w, piv[1] + 9 * K)]
        S.poly(rot(lat, piv, ang), lw=2.0, z=zz, fc="white")
        S.poly(rot(dov, piv, ang), lw=2.0, z=zz, fc="white")
        c = rot([(x0l + w / 2, piv[1])], piv, ang)[0]; S.circ(c[0], c[1], 4.0 * K, fc="white", lw=1.4, z=zz + 0.1)
        dc = (x0l + w + 9 * K + 62 * K, piv[1])
        draw_icon(S, dev, rot([dc], piv, ang)[0], DS, ang=ang, z=zz)
        return rot([(x0l + w / 2, piv[1])], piv, ang)[0], rot([dc], piv, ang)[0]
    if not stowed:
        lt, dv = place(0.0)
        info["latch"] = lt; info["dev"] = dv
        return info
    # ghost of deployed position
    S.poly(arm, lw=1.3, z=3, ls=(0, (6, 4)), fc="none")
    dc0 = (piv[0] + ARM + 25 * K + 62 * K, piv[1])
    S.poly([(dc0[0] - DS * 0.62, dc0[1] - DS * 0.5), (dc0[0] + DS * 0.62, dc0[1] - DS * 0.5), (dc0[0] + DS * 0.62, dc0[1] + DS * 0.5), (dc0[0] - DS * 0.62, dc0[1] + DS * 0.5)], lw=1.2, z=3, ls=(0, (3, 5)), fc="none")
    if mode == "inside": ang = -90.0 if sg == -1 else 90.0
    else: ang = 180.0 if sg == 1 else -180.0
    lt, dv = place(ang)
    r_ = ARM * 1.05
    ts = np.radians(np.linspace(0, ang, 40))
    pts = [(piv[0] + r_ * math.cos(u), piv[1] + r_ * math.sin(u)) for u in ts]
    S.line(pts[:-3], lw=2.0, z=7, ls=(0, (5, 3))); S.arrow_head(pts[-4], pts[-1], 15, lw=1)
    info["arc"] = pts[len(pts) // 2]; info["latch"] = lt; info["dev"] = dv
    return info
def EXTRA4(S, d):
    CL = S.callout
    # ---------- latch detail (top right) ----------
    S.text(2105, 1415, "UNIVERSAL QUICK-RELEASE LATCH", 15, weight="bold")
    S.text(2105, 1390, "AMBIDEXTROUS, SCHEMATIC", 12.5)
    lx, ly = 1955, 1250
    S.poly(rrect(lx - 95, ly - 70, lx + 95, ly + 70, 14), lw=3.0, z=2)
    S.poly([(lx - 70, ly + 40), (lx + 70, ly + 40), (lx + 52, ly + 14), (lx - 52, ly + 14)], lw=2.2, z=3)   # dovetail rail
    S.circ(lx, ly - 22, 22, fc="white", lw=2.4, z=4); S.circ(lx, ly - 22, 9, fc="white", lw=1.6, z=5)
    for sg in (1, -1):
        S.poly(rrect(lx + sg * 62 - 14, ly - 56, lx + sg * 62 + 14, ly - 4, 6), lw=2.2, z=4, fc="white")
        S.line([(lx + sg * 62, ly - 50), (lx + sg * 62, ly - 10)], lw=1.2, z=5)
    S.text(lx, ly - 90, "FRONT", 12.5)
    # side section
    sx_, sy_ = 2215, 1250
    S.rect(sx_ - 70, sy_ - 60, sx_ + 70, sy_ - 30, lw=2.6, z=2, hatch="///")        # device back
    S.poly([(sx_ - 55, sy_ - 30), (sx_ + 55, sy_ - 30), (sx_ + 55, sy_ + 6), (sx_ - 55, sy_ + 6)], lw=2.4, z=3, fc="white")  # latch body
    S.poly([(sx_ - 50, sy_ + 6), (sx_ + 50, sy_ + 6), (sx_ + 38, sy_ + 34), (sx_ - 38, sy_ + 34)], lw=2.4, z=3, fc="white")  # rail on holster
    S.rect(sx_ - 70, sy_ + 34, sx_ + 70, sy_ + 60, lw=2.6, z=2, hatch="///")        # holster arm
    xz = [(sx_ - 40 + k * 80 / 8.0, sy_ - 12 + (6 if k % 2 else -6)) for k in range(9)]
    S.line(xz, lw=1.6, z=5)                                                          # spring
    S.poly([(sx_ + 36, sy_ - 30), (sx_ + 52, sy_ - 30), (sx_ + 46, sy_ + 14), (sx_ + 36, sy_ + 14)], lw=2.0, z=5, fc="white")  # pawl
    S.text(sx_, sy_ - 90, "SIDE SECTION", 12.5)
    CL(228, (lx - 125, ly - 95), (lx - 90, ly - 62))
    CL(230, (lx - 125, ly + 40), (lx - 60, ly + 28))
    CL(232, (lx - 38, ly + 100) if False else (lx + 6, ly - 110), (lx + 4, ly - 36)) if False else None
    CL(232, (lx - 20, ly - 125), (lx - 12, ly - 38))
    CL(234, (lx + 130, ly - 95), (lx + 66, ly - 40))
    CL(236, (sx_ + 105, sy_ + 12), (sx_ + 44, sy_ - 8))
    # ---------- docking strip ----------
    S.text(2105, 1075, "ONE LATCH DOCKS ALL DEVICES", 15, weight="bold")
    items = [("half", "SPLIT HALF", 70), ("unified", "UNIFIED", 54), ("handheld", "HANDHELD", 56), ("keyboard", "KEYBOARD HALF", 56), ("mouse", "MOUSE", 64)]
    xs = [1880, 1990, 2120, 2250, 2335]
    xs = [1885, 2010, 2140, 2275]
    xs = [1898, 2010, 2122, 2235, 2335]
    for (kind, nm, sz), xc in zip(items, xs):
        draw_icon(S, kind, (xc, 1000), sz)
        S.rect(xc - 13, 925, xc + 13, 937, lw=2.0, z=5, fc="white", hatch="///")
        S.line([(xc, 937), (xc, 1000 - sz * 0.45)], lw=1.2, ls=(0, (4, 3)), z=4) if False else None
        S.text(xc, 895 if False else 900, nm, 11)
    # ---------- holster panels ----------
    X1, X2 = 90, 680; Y1, Y2 = 670, 290
    ins_d = holster(S, X1, Y1, -1, "inside", False, "unified")
    ins_s = holster(S, X2, Y1, -1, "inside", True, "half")
    out_d = holster(S, X1, Y2, 1, "outside", False, "handheld")
    out_s = holster(S, X2, Y2, 1, "outside", True, "half")
    S.text(X1 + 220, Y1 + 95, "LEFT HOLSTER, INSIDE FOREARM, DEPLOYED", 14, weight="bold")
    S.text(X2 + 220, Y1 + 95, "INSIDE FOREARM, SWIVEL-DOWN STOW", 14, weight="bold")
    S.text(X1 + 220, Y2 - 95, "RIGHT HOLSTER, OUTSIDE FOREARM, DEPLOYED", 14, weight="bold")
    S.text(X2 + 220, Y2 - 95, "OUTSIDE FOREARM, FLIP-BACK STOW", 14, weight="bold")
    # callouts panel 1 (inside, deployed): labels below forearm
    yl = Y1 - 100
    CL(210, (X1 + 40, Y1 + 62), (X1 + 40, Y1 + 30))
    CL(212, (X1 + 70, yl), ins_d["strap0.20"])
    CL(214, (X1 + 175, yl), ins_d["brace"])
    CL(216, (X1 + 270, yl), ins_d["piv"])
    CL(220, (X1 + 345, yl), ins_d["latch"])
    CL(222, (X1 + 455, yl), ins_d["dev"])
    # panel 2 (inside, stowed)
    CL(214, (X2 + 175, Y1 - 60), ins_s["brace"]) if False else None
    CL(224, (X2 + 400, Y1 - 120), ins_s["arc"])
    CL(222, (X2 + 190, Y1 - 190), ins_s["dev"])
    # panel 3 (outside, deployed): labels above
    yu = Y2 + 118
    CL(212, (X1 + 70, yu), out_d["strap0.20"])
    CL(214, (X1 + 175, yu), out_d["brace"])
    CL(218, (X1 + 275, yu), out_d["piv"])
    CL(220, (X1 + 350, yu), out_d["latch"])
    CL(222, (X1 + 528, Y2 + 60), out_d["dev"])
    # panel 4 (outside, flipped)
    CL(226, (X2 + 340, yu + 20), out_s["arc"])
    CL(222, (X2 + 170, yu + 20), out_s["dev"])
    # ---------- typing diagram ----------
    tx = 1540
    S.text(tx, 790, "MID-AIR, DESK-FREE TYPING", 15, weight="bold")
    S.text(tx, 765, "SPLIT KEYBOARD HALVES ON BOTH FOREARMS", 12.5)
    for sg in (-1, 1):
        ex = tx + sg * 270; ey = 300; wx = tx + sg * 105; wy = 520
        dxv, dyv = wx - ex, wy - ey; Ln = math.hypot(dxv, dyv); ang = math.degrees(math.atan2(dyv, dxv)); ca, sa = math.cos(math.radians(ang)), math.sin(math.radians(ang))
        fa = [(0, 36), (Ln, 25), (Ln, -25), (0, -36)]
        pts = [(ex + x * ca - y * sa, ey + x * sa + y * ca) for x, y in fa]
        S.poly(pts, lw=2.4, z=2)
        S.circ(ex, ey, 36, fc="white", lw=2.4, z=2.5)
        S.line([(wx + (-sa) * 30 + ca * 6, wy + ca * 30 + sa * 6), (wx - (-sa) * 30 + ca * 6, wy - ca * 30 + sa * 6)], lw=1.4, ls=(0, (8, 4)), z=3)
        kc = (tx + sg * 92, 650)
        draw_icon(S, "keyboard", kc, 88, ang=0)
        hx, hy = wx + ca * 10 - sg * 0, wy + sa * 10
        S.rect(wx - 14 + sg * (-4), wy + 36, wx + 14 + sg * (-4), wy + 52, lw=1.8, z=5, fc="white", hatch="///")
        S.line([(wx - 4 * sg, wy + 52), (kc[0] - sg * 30, kc[1] - 26)], lw=1.6, z=4)
    S.callout(222, (tx, 560), (tx - 60, 700)) if False else None
    S.text(tx, 222, "LEFT AND RIGHT HOLSTERS ARE MIRROR PAIRS", 13)
    S.text(tx, 200, "EITHER MOUNT MODE ON EITHER FOREARM", 13)
    S.text(tx, 178, "ADJUSTABLE FOREARM-AND-WRIST CUFF OR", 13)
    S.text(tx, 156, "EXTENDED FOREARM-PAST-ELBOW BRACE", 13)
    S.rect(tx - 330, 72, tx + 330, 134, lw=1.8, z=1)
    S.text(tx, 120, "NOMINAL [NOMINAL]: LATCH DOVETAIL 20-40 mm WIDE, 4-8 mm THICK", 11.5)
    S.text(tx, 102, "BRACE: WRIST-CUFF 150-250 mm; EXTENDED PAST ELBOW 300-450 mm", 11.5)
    S.text(tx, 84, "KICKSTAND 180 mm WIDE; THICKNESS 2-4 mm; RECESS 2-5 mm", 11.5)
    # ---------- legend ----------
    rows = [(200, "Companion screen, 270 x 190 x 12 mm"), (202, "Handheld, 8.0 in, 190 x 125 x 9 mm"), (204, "Edge cartridge slot, 60 x 45 x 8 mm"),
            (206, "Front stop foot, 74 mm"), (208, "Sideways kickstand, 180 mm"), (210, "Forearm, outline only"), (212, "Adjustable cuff strap"),
            (214, "Extended forearm brace"), (216, "Inside-forearm swivel pivot"), (218, "Outside-forearm flip-back hinge"),
            (220, "Universal quick-release latch"), (222, "Docked device"), (224, "Swivel-down stow, inside mode"), (226, "Flip-back stow, outside mode"),
            (228, "Latch body"), (230, "Dovetail rail"), (232, "Center release button"), (234, "Ambidextrous release tabs, L and R"), (236, "Spring and locking pawl"),
            (238, "3.5 mm TRRS headset jack, screens"), (240, "USB-C port, power delivery and data"),
            (242, "Extra USB-C or USB-A port, companion screen"), (244, "Wireless charging receiver, screens"),
            (246, "Side rail for controller half, handheld"),
            (248, "Stereo speaker grilles, screens")]
    S.legend(1860, 800, rows, width=510, size=12.5, rowh=24, toff=64)

    # ---------- added: stereo speaker grilles on the side bezels of both screens ----------
    def grille(cx, cy, h, n=5, w=7, gap=4):
        tot = n * w + (n - 1) * gap
        for k in range(n):
            x = cx - tot / 2 + k * (w + gap)
            S.rect(x, cy - h / 2, x + w, cy + h / 2, lw=1.2, z=6, fc="k")
    def hgrille(cx, cy, wlen, n=5, h=5, gap=3):
        tot = n * h + (n - 1) * gap
        for k in range(n):
            y = cy - tot / 2 + k * (h + gap)
            S.rect(cx - wlen / 2, y, cx + wlen / 2, y + h, lw=1.2, z=6, fc="k")
    # companion screen front: bezel 22 px, left and right side bezels
    hgrille(d["x0"] + 80, d["y0"] + 11, 80)
    hgrille(d["x0"] + d["W1"] - 80, d["y0"] + 11, 80)
    S.callout(248, (d["x0"] + 80, d["y0"] - 46), (d["x0"] + 80, d["y0"] + 3), size=15)
    # handheld front: bezel 16 px
    hgrille(d["x4"] + 62, d["y4"] + 8, 64)
    hgrille(d["x4"] + d["W4"] - 62, d["y4"] + 8, 64)
    S.callout(248, (d["x4"] + 62, d["y4"] - 46), (d["x4"] + 62, d["y4"] + 2), size=15)
    # ---------- added: edge views of headset jacks and ports, and handheld with controller halves on side rails ----------
    def usbc(cx, cy, w=30, h=10):
        S.poly(rrect(cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2, 5), lw=2.0, z=5, fc="white")
    def usba(cx, cy, w=34, h=12):
        S.rect(cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2, lw=2.0, z=5, fc="white")
    def jack(cx, cy, r=7):
        S.circ(cx, cy, r, fc="white", lw=2.0, z=5); S.circ(cx, cy, 3.0, fc="k", lw=1, z=6)
    def coil(cx, cy, r=13):
        S.circ(cx, cy, r, fc="white", lw=1.6, z=5, ls=(0, (4, 3))); S.circ(cx, cy, r * 0.55, fc="white", lw=1.4, z=5, ls=(0, (4, 3)))
    ay = 150
    # (a) companion screen, bottom edge view, 270 x 12 mm at s=1.5
    ax0 = 60
    S.text(ax0 + 202, 86, "COMPANION SCREEN 200, BOTTOM EDGE", 12, weight="bold")
    S.rect(ax0, ay - 9, ax0 + 405, ay + 9, lw=2.4, z=3)
    jack(ax0 + 45, ay); usbc(ax0 + 150, ay); usba(ax0 + 255, ay); coil(ax0 + 360, ay)
    S.callout(238, (ax0 + 45, ay - 36), (ax0 + 45, ay - 7), size=15)
    S.callout(240, (ax0 + 150, ay - 36), (ax0 + 150, ay - 5), size=15)
    S.callout(242, (ax0 + 255, ay - 36), (ax0 + 255, ay - 6), size=15)
    S.callout(244, (ax0 + 360, ay - 36), (ax0 + 360, ay - 13), size=15)
    # (b) handheld, bottom edge view, 190 x 9 mm
    bx0 = 520
    S.text(bx0 + 142, 86, "HANDHELD 202, BOTTOM EDGE", 12, weight="bold")
    S.rect(bx0, ay - 7, bx0 + 285, ay + 7, lw=2.4, z=3)
    jack(bx0 + 45, ay); usbc(bx0 + 142, ay); coil(bx0 + 240, ay, 11)
    S.callout(238, (bx0 + 45, ay - 36), (bx0 + 45, ay - 7), size=15)
    S.callout(240, (bx0 + 142, ay - 36), (bx0 + 142, ay - 5), size=15)
    S.callout(244, (bx0 + 240, ay - 36), (bx0 + 240, ay - 11), size=15)
    # (c) handheld with Morph halves attached on side rails
    cx0, cy0, hw, hh = 930, 70, 110, 76
    S.poly(rrect(cx0, cy0, cx0 + hw, cy0 + hh, 10), lw=2.4, z=3)
    for rx in (cx0 - 7, cx0 + hw):
        S.rect(rx, cy0 + 14, rx + 7, cy0 + hh - 14, lw=1.8, z=4, fc="white", hatch="////")
    S.poly([(cx0 - 7, cy0 + 6), (cx0 - 52, cy0 + 2), (cx0 - 60, cy0 + 38), (cx0 - 46, cy0 + hh + 4), (cx0 - 7, cy0 + hh - 6)], lw=2.0, z=3)
    S.poly([(cx0 + hw + 7, cy0 + 6), (cx0 + hw + 52, cy0 + 2), (cx0 + hw + 60, cy0 + 38), (cx0 + hw + 46, cy0 + hh + 4), (cx0 + hw + 7, cy0 + hh - 6)], lw=2.0, z=3)
    S.text(cx0 + hw / 2, 46, "HANDHELD 202 + MORPH HALVES 100 ON SIDE RAILS", 12, weight="bold")
    S.text(cx0 + hw / 2, cy0 + hh / 2, "202", 15, weight="bold")
    S.text(cx0 - 34, cy0 + hh / 2 - 4, "100", 14, weight="bold")
    S.text(cx0 + hw + 34, cy0 + hh / 2 - 4, "100", 14, weight="bold")
    S.callout(246, (cx0 + hw + 92, cy0 + hh - 6), (cx0 + hw + 3, cy0 + hh - 16), size=15)

def make():
    S = Sheet(4, "HANDHELD UNIT AND FOREARM-STRAP SWIVEL HOLSTERS WITH UNIVERSAL QUICK-RELEASE LATCH", 4)
    s = 1.8
    # ================= TOP BAND =================
    # (1) companion 270 x 190 x 12 front view
    x0, y0 = 110, 930
    W1, H1 = 270 * s, 190 * s
    S.poly(rrect(x0, y0, x0 + W1, y0 + H1, 22), lw=3.0, z=2)
    S.poly(rrect(x0 + 22, y0 + 22, x0 + W1 - 22, y0 + H1 - 22, 8), fc="white", lw=1.6, z=3)
    S.text(x0 + W1 / 2, y0 + H1 / 2, "8.0 IN SCREEN AREA", 13) if False else None
    # edge cartridge slot on right edge (60 long)
    cs = 60 * s
    sx = x0 + W1; sy = y0 + H1 / 2 - cs / 2
    S.rect(sx - 10, sy, sx + 4, sy + cs, lw=2.2, z=5, fc="white")
    S.rect(sx + 4, sy + 4, sx + 36, sy + cs - 4, lw=2.0, z=5, fc="white", ls=(0, (6, 3)))
    # front stop foot 74 mm along bottom edge
    fx0 = x0 + W1 / 2 - 37 * s
    S.rect(fx0, y0 - 9, fx0 + 74 * s, y0, lw=2.2, z=5, hatch="///")
    # dims
    S.dim((x0, y0 + H1 + 34), (x0 + W1, y0 + H1 + 34), "270 mm", ext=[[(x0, y0 + H1 + 4), (x0, y0 + H1 + 42)], [(x0 + W1, y0 + H1 + 4), (x0 + W1, y0 + H1 + 42)]], size=14)
    S.dim((x0 - 36, y0), (x0 - 36, y0 + H1), "", ext=[[(x0 - 4, y0), (x0 - 44, y0)], [(x0 - 4, y0 + H1), (x0 - 44, y0 + H1)]])
    S.text(x0 - 54, y0 + H1 / 2, "190 mm", 14, rot=90, bg=True)
    S.dim((fx0, y0 - 34), (fx0 + 74 * s, y0 - 34), "74 mm", ext=[[(fx0, y0 - 12), (fx0, y0 - 42)], [(fx0 + 74 * s, y0 - 12), (fx0 + 74 * s, y0 - 42)]], size=13)
    S.text(x0 + W1 / 2, y0 - 78, "COMPANION SCREEN, FRONT", 15, weight="bold"); S.text(x0 + W1 / 2, y0 - 102, "270 x 190 x 12 mm", 13)
    # (2) rear view with 180 mm kickstand
    x1 = 680
    S.poly(rrect(x1, y0, x1 + W1, y0 + H1, 22), lw=3.0, z=2)
    ks = 180 * s
    kx0 = x1 + W1 / 2 - ks / 2; ky0 = y0 + H1 * 0.28
    S.poly(rrect(kx0, ky0, kx0 + ks, ky0 + 46, 8), lw=2.4, z=4, fc="white")
    S.circ(kx0 + 16, ky0 + 23, 6, fc="k", z=5); S.circ(kx0 + ks - 16, ky0 + 23, 6, fc="k", z=5)
    S.line([(kx0 + 30, ky0 + 23), (kx0 + ks - 30, ky0 + 23)], lw=1.2, z=5)
    S.dim((kx0, ky0 + 46 + 40), (kx0 + ks, ky0 + 46 + 40), "180 mm", ext=[[(kx0, ky0 + 50), (kx0, ky0 + 46 + 48)], [(kx0 + ks, ky0 + 50), (kx0 + ks, ky0 + 46 + 48)]], size=14)
    S.rect(x1 + W1 / 2 - 37 * s, y0 - 9, x1 + W1 / 2 + 37 * s, y0, lw=2.2, z=5, hatch="///")
    S.text(x1 + W1 / 2, y0 - 78, "COMPANION SCREEN, REAR", 15, weight="bold"); S.text(x1 + W1 / 2, y0 - 102, "180 mm KICKSTAND, 74 mm FRONT STOP FOOT", 13)
    # (3) side view 12 mm with kickstand deployed
    xs3 = 1240; ys3 = 960
    th = 12 * s
    S.rect(xs3, ys3, xs3 + th, ys3 + 190 * s * 0.8, lw=3.0, z=2)
    # slanted kickstand strut
    S.poly([(xs3 + th, ys3 + 150), (xs3 + th + 100, ys3 + 15), (xs3 + th + 116, ys3 + 15), (xs3 + th + 12, ys3 + 160)], lw=2.2, z=3)
    S.circ(xs3 + th + 6, ys3 + 155, 6, fc="white", z=4)
    S.rect(xs3 - 12, ys3 - 7, xs3 + th + 30, ys3, lw=2.0, z=4, hatch="///")
    S.dim((xs3, ys3 + 190 * s * 0.8 + 30), (xs3 + th, ys3 + 190 * s * 0.8 + 30), "", ext=[[(xs3, ys3 + 190 * s * 0.8 + 4), (xs3, ys3 + 190 * s * 0.8 + 38)], [(xs3 + th, ys3 + 190 * s * 0.8 + 4), (xs3 + th, ys3 + 190 * s * 0.8 + 38)]], ah=6)
    S.text(xs3 + th + 8, ys3 + 190 * s * 0.8 + 62, "12 mm", 13, bg=True)
    S.text(xs3 + 60, y0 - 78, "SIDE VIEW", 15, weight="bold"); S.text(xs3 + 60, y0 - 102, "KICKSTAND OUT", 13)
    # (4) handheld 190x125x9
    x4 = 1390; y4 = 1000
    W4, H4 = 190 * s, 125 * s
    S.poly(rrect(x4, y4, x4 + W4, y4 + H4, 18), lw=3.0, z=2)
    S.poly(rrect(x4 + 16, y4 + 16, x4 + W4 - 16, y4 + H4 - 16, 6), fc="white", lw=1.6, z=3)
    cs4 = 60 * s; sy4 = y4 + H4 / 2 - cs4 / 2
    S.rect(x4 + W4 - 10, sy4, x4 + W4 + 4, sy4 + cs4, lw=2.2, z=5)
    S.rect(x4 + W4 + 4, sy4 + 4, x4 + W4 + 30, sy4 + cs4 - 4, lw=2.0, z=5, ls=(0, (6, 3)))
    S.dim((x4, y4 + H4 + 34), (x4 + W4, y4 + H4 + 34), "190 mm", ext=[[(x4, y4 + H4 + 4), (x4, y4 + H4 + 42)], [(x4 + W4, y4 + H4 + 4), (x4 + W4, y4 + H4 + 42)]], size=14)
    S.dim((x4 - 30, y4), (x4 - 30, y4 + H4), "", ext=[[(x4 - 4, y4), (x4 - 38, y4)], [(x4 - 4, y4 + H4), (x4 - 38, y4 + H4)]])
    S.text(x4 - 48, y4 + H4 / 2, "125 mm", 14, rot=90, bg=True)
    S.text(x4 + W4 / 2 + 10, y0 - 78, "HANDHELD, 8.0 IN", 15, weight="bold"); S.text(x4 + W4 / 2 + 10, y0 - 102, "190 x 125 x 9 mm", 13)
    # callouts top band
    CL = S.callout
    CL(200, (x0 + W1 * 0.3, y0 + H1 + 100), (x0 + W1 * 0.3, y0 + H1 - 40))
    CL(204, (x0 + W1 + 28, sy - 62), (sx + 20, sy + 20))
    CL(206, (x0 + 120, y0 + 100) if False else (x0 + 70, y0 + 80), (fx0 + 20, y0 - 5)) if False else None
    CL(210, (x1 + W1 * 0.5, y0 + H1 - 40), (x1 + W1 * 0.5, ky0 + 40)) if False else None
    CL(208, (x1 + W1 * 0.85, y0 + H1 - 38), (x1 + W1 * 0.8, ky0 + 30))
    CL(206, (x1 + W1 * 0.15, y0 + 60), (x1 + W1 / 2 - 37 * s + 20, y0 - 5))
    CL(202, (x4 + W4 * 0.5, y4 + H4 + 100), (x4 + W4 * 0.5, y4 + H4 - 40))
    CL(204, (x4 + W4 + 85, sy4 - 40), (x4 + W4 + 18, sy4 + 20))
    EXTRA4(S, dict(x0=x0, y0=y0, W1=W1, H1=H1, x1=x1, ky0=ky0, x4=x4, y4=y4, W4=W4, H4=H4))
    return S
if __name__ == "__main__":
    S = make(); print(S.save("t4.png"))

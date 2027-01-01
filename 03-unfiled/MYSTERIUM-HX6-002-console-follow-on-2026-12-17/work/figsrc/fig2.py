from lib import *
T8 = math.tan(math.radians(8)); TOPH = 191.218 / 2
def profile(S, cx, yb, s, f, h, dashed=False, z=2, lw=3.0):
    HB = f / 2; HWt = HB + 50 * T8
    pts = [(cx - s * HB, yb), (cx + s * HB, yb), (cx + s * HWt, yb + s * 50), (cx + s * TOPH, yb + s * h), (cx - s * TOPH, yb + s * h), (cx - s * HWt, yb + s * 50)]
    return S.poly(pts, fc="white", lw=lw, ls=(0, (7, 4)) if dashed else "-", z=z)
def seams(S, cx, yb, s, f, h):
    """facet seam lines of the faceted Hex Diamond, same construction as the rear view (hex edges projected)."""
    HB = f / 2; HWt = HB + 50 * T8
    Rb, Rw, Rt = HB * 2 / math.sqrt(3), HWt * 2 / math.sqrt(3), TOPH
    topw = lambda z: HWt - (HWt - TOPH) * (z - 50) / (h - 50)
    for sg in (-1, 1):
        S.line([(cx + sg * s * Rb / 2, yb), (cx + sg * s * Rw / 2, yb + s * 50)], lw=1.6, z=5)
        # crown: top hex rotated 30 deg, front/rear vertex; seam from waist edge end to the top vertex
        S.line([(cx + sg * s * Rw / 2, yb + s * 50), (cx, yb + s * h)], lw=1.4, z=5)
        S.line([(cx + sg * s * Rw / 2, yb + s * 50), (cx + sg * s * Rt, yb + s * h)], lw=1.4, z=5)
    S.line([(cx - s * HWt, yb + s * 50), (cx + s * HWt, yb + s * 50)], lw=1.3, ls=(0, (8, 4)), z=5)
def make():
    S = Sheet(2, "THREE DRAWER-FREE SIZES, REAR VIEW WITH I/O BAY, COMPANION DOCK AND CARTRIDGES", 2)
    s = 1.8; yb = 1010
    # ---- row 1: side profiles ----
    cols = [(420, 318.6973485926734, 150.0, "FLAGSHIP", "318.697 mm", 60), (1170, 318.6973485926734, 140.0, "SLEEK", "318.697 mm", 62), (1930, 300.0, 150.0, "COMPACT", "300 mm", 64)]
    for cx, f, h, nm, wl, num in cols:
        profile(S, cx, yb, s, f, h, z=3)
        if nm != "COMPACT": seams(S, cx, yb, s, f, h)
        if nm == "COMPACT":
            seams(S, cx, yb, s, f, h)
            profile(S, cx, yb, s, 290.0, h, dashed=True, z=4, lw=2.0)
        S.line([(cx - 400, yb), (cx + 400, yb)], lw=1.5, z=1) if False else None
        # width dims
        yd = yb - 58
        S.dim((cx - s * f / 2, yd), (cx + s * f / 2, yd), wl, ext=[[(cx - s * f / 2, yb - 6), (cx - s * f / 2, yd - 12)], [(cx + s * f / 2, yb - 6), (cx + s * f / 2, yd - 12)]], size=15)
        xl = cx - s * (f / 2 + 50 * T8) - 70
        S.dim((xl, yb), (xl, yb + s * h), ("%.1f mm" % h), ext=[[(cx - s * f / 2 - 8, yb), (xl - 12, yb)], [(cx - s * TOPH - 8, yb + s * h), (xl - 12, yb + s * h)]], size=15)
        S.text(cx, yb - 118, "%s  %.1f mm HEIGHT" % (nm, h) if nm != "COMPACT" else "COMPACT FOOTPRINT, 290-300 mm", 17, weight="bold") if False else None
        S.callout(num, (cx, yb + s * h + 52), (cx, yb + s * h - 8) if False else (cx + 40, yb + s * h))
    S.dim((380 - s * 145, yb - 0), (380 - s * 145, yb), "") if False else None
    # compact 290 dim
    cx = 1930; yd2 = yb - 28
    S.dim((cx - s * 145, yd2), (cx + s * 145, yd2), "290 mm", ext=[[(cx - s * 145, yb - 4), (cx - s * 145, yd2 - 8)], [(cx + s * 145, yb - 4), (cx + s * 145, yd2 - 8)]], size=14)
    # fix: compact 300 dim is lower; (drawn above at yb-58)
    S.text(420, 922, "FLAGSHIP: 318.697 x 150 mm", 17, weight="bold"); S.text(420, 894, "TOP F2F 191.218 mm [DERIVED]", 14)
    S.text(1170, 922, "SLEEK: 318.697 x 140 mm", 17, weight="bold"); S.text(1170, 894, "TOP F2F 191.218 mm [DERIVED]", 14)
    S.text(1930, 922, "COMPACT: 290-300 x 150 mm", 17, weight="bold"); S.text(1930, 894, "TOP F2F 191.218 mm [DERIVED]", 14)
    # ---- row 2: rear view ----
    s2 = 2.0; cx2 = 435; yb2 = 300
    R = 318.6973485926734 / math.sqrt(3)
    Rw = (318.6973485926734 / 2 + 50 * T8) * 2 / math.sqrt(3); Rt = 191.218 / 2
    sil = [(cx2 - s2 * R, yb2), (cx2 + s2 * R, yb2), (cx2 + s2 * Rw, yb2 + s2 * 50), (cx2 + s2 * Rt, yb2 + s2 * 150), (cx2 - s2 * Rt, yb2 + s2 * 150), (cx2 - s2 * Rw, yb2 + s2 * 50)]
    body = S.poly(sil, lw=3.2, z=2)
    # middle facet edges (below waist), crown facet edges
    mf0 = R / 2; mf1 = Rw / 2
    for sg in (-1, 1):
        S.line([(cx2 + sg * s2 * mf0, yb2), (cx2 + sg * s2 * mf1, yb2 + s2 * 50)], lw=2.2, z=4)
        S.line([(cx2 + sg * s2 * mf1, yb2 + s2 * 50), (cx2, yb2 + s2 * 150)], lw=1.6, z=4)
        S.line([(cx2 + sg * s2 * mf1, yb2 + s2 * 50), (cx2 + sg * s2 * Rt, yb2 + s2 * 150)], lw=1.6, z=4)
    S.line([(cx2 - s2 * Rw, yb2 + s2 * 50), (cx2 + s2 * Rw, yb2 + s2 * 50)], lw=1.4, ls=(0, (8, 4)), z=4)
    # 120 mm fans on flanking facets (ellipse width 120*cos60, height 120), clipped to outline
    for sg in (-1, 1):
        e = Ellipse((cx2 + sg * s2 * 140, yb2 + s2 * 60), s2 * 60, s2 * 120, fc="white", ec="k", lw=2.2, zorder=4)
        S.ax.add_patch(e); e.set_clip_path(body)
        for r_ in (0.3, 0.6, 0.9):
            e2 = Ellipse((cx2 + sg * s2 * 140, yb2 + s2 * 60), s2 * 60 * r_, s2 * 120 * r_, fc="none", ec="k", lw=1.2, zorder=4); S.ax.add_patch(e2); e2.set_clip_path(body)
        S.circ(cx2 + sg * s2 * 140, yb2 + s2 * 60, 5, fc="k", z=5)
    # I/O bay panel
    bx0, bx1 = cx2 - s2 * 80, cx2 + s2 * 80; by0, by1 = yb2 + s2 * 5, yb2 + s2 * 45
    S.rect(bx0, by0, bx1, by1, lw=2.4, z=4)
    names = ["Digital AV 2.1", "Packet video 2.1", "Ext. bus tandem", "Fast serial 1", "Fast serial 2", "2.5/10 Gb/s LAN", "Unified/legacy port 1", "Unified/legacy port 2", "Unified/legacy port 3",
             "All-in-One legacy converter dock port", "Optical audio", "3.5 mm audio", "AC inlet"]
    rowh = (by1 - by0) / 2
    for i in range(13):
        row = 0 if i < 7 else 1; k = i if i < 7 else i - 7; n = 7 if row == 0 else 6
        wcell = (bx1 - bx0) / n
        x0 = bx0 + k * wcell + 3; x1 = bx0 + (k + 1) * wcell - 3
        y1 = by1 - row * rowh - 3; y0 = by1 - (row + 1) * rowh + 3
        S.rect(x0, y0, x1, y1, lw=1.6, z=5)
        S.text((x0 + x1) / 2, (y0 + y1) / 2, str(41 + i), 13, weight="bold")
    # callouts rear
    S.callout(70, (cx2 - 40, yb2 - 70), (cx2 - 40, by0 + 1))  if False else None
    S.callout(76, (cx2, yb2 - 70), (cx2, by0 - 0.5))
    S.callout(70, (cx2 - s2 * 110, yb2 + s2 * 150 + 40), (cx2 - s2 * 30, yb2 + s2 * 100))
    S.callout(72, (cx2 - s2 * 175, yb2 + s2 * 130), (cx2 - s2 * 140, yb2 + s2 * 95))
    S.callout(74, (cx2 + s2 * 175, yb2 + s2 * 130), (cx2 + s2 * 140, yb2 + s2 * 95))
    # rear dims
    yd = yb2 - 120
    S.dim((cx2 - s2 * R, yd), (cx2 + s2 * R, yd), "FOOTPRINT SEEN FROM REAR (CORNER TO CORNER, DERIVED)", ext=[[(cx2 - s2 * R, yb2 - 6), (cx2 - s2 * R, yd - 12)], [(cx2 + s2 * R, yb2 - 6), (cx2 + s2 * R, yd - 12)]], size=13) if False else None
    S.text(cx2, yb2 + s2 * 150 + 110, "REAR VIEW, FLAGSHIP", 18, weight="bold")
    # ---- dock (top view) ----
    s3 = 1.5; dx0, dy0 = 900, 215; DW, DH = 290, 340
    S.poly([(dx0, dy0), (dx0 + s3 * DW, dy0), (dx0 + s3 * DW, dy0 + s3 * DH), (dx0, dy0 + s3 * DH)], lw=3.2, z=2)
    S.rect(dx0 + s3 * 10, dy0 + s3 * 10, dx0 + s3 * 280, dy0 + s3 * 200 + 0, lw=2.2, z=3) if False else None
    # pocket 270x190 (screen) at top
    px0, px1 = dx0 + s3 * 10, dx0 + s3 * 280; py1 = dy0 + s3 * DH - s3 * 10; py0 = py1 - s3 * 190
    S.rect(px0, py0, px1, py1, lw=2.2, z=3)
    S.rect(px0 + 14, py0 + 14, px1 - 14, py1 - 14, lw=1.4, z=3)
    # pad 100x110
    qx0 = dx0 + s3 * 20; qx1 = qx0 + s3 * 100; qy1 = py0 - s3 * 14; qy0 = qy1 - s3 * 110
    S.rect(qx0, qy0, qx1, qy1, lw=2.2, z=3)
    S.circ((qx0 + qx1) / 2, (qy0 + qy1) / 2, 34, fc="white", lw=1.6, z=4)
    S.circ((qx0 + qx1) / 2, (qy0 + qy1) / 2, 18, fc="white", lw=1.6, z=4)
    # tether
    S.line([(qx1, (qy0 + qy1) / 2), (qx1 + 60, (qy0 + qy1) / 2), (qx1 + 60, py0)], lw=2, ls=(0, (7, 4)), z=4)
    for k in range(3): S.rect(qx1 + 48 + 8 * k - 0, py0 - 6, qx1 + 54 + 8 * k, py0, lw=1.2, z=4, fc="k") if False else None
    S.callout(80, (dx0 - 60, dy0 + 40), (dx0 + 2, dy0 + 40))
    S.callout(82, (dx0 + s3 * DW + 60, dy0 + s3 * 140), (px1 - 2, py0 + s3 * 100) if False else (px1 - 20, (py0 + py1) / 2))
    S.callout(84, (dx0 - 60, (qy0 + qy1) / 2), (qx0 + 2, (qy0 + qy1) / 2))
    S.callout(86, (qx1 + 130, (qy0 + qy1) / 2 + 55), (qx1 + 60, (qy0 + qy1) / 2))
    S.dim((px0, py1 + 24), (px1, py1 + 24), "270 mm", ext=[[(px0, py1 + 3), (px0, py1 + 32)], [(px1, py1 + 3), (px1, py1 + 32)]], size=13) if False else None
    S.text(dx0 + s3 * DW / 2, dy0 + s3 * DH + 40, "COMPANION SCREEN DOCK, TOP VIEW", 17, weight="bold")
    S.text(dx0 + s3 * DW / 2, dy0 + s3 * DH + 70, "(case outline not dimensioned)", 14) if False else None
    S.text((px0 + px1) / 2, (py0 + py1) / 2, "SCREEN 270 x 190 x 12 mm", 14)
    S.text((qx0 + qx1) / 2, qy0 + 22, "PAD\n100 x 110 mm", 13)
    # ---- cartridges to scale ----
    s4 = 2.4; kx = 1480
    # universal 60x45x8
    u0x, u0y = kx, 205
    S.rect(u0x, u0y, u0x + s4 * 60, u0y + s4 * 45, lw=2.4, z=3)
    for k in range(6): S.rect(u0x + 6 + k * 12, u0y + 6, u0x + 12 + k * 12 - 0, u0y + 20, lw=1.2, z=4, hatch="///") if False else None
    for k in range(8): S.line([(u0x + 10 + k * 8, u0y + 6), (u0x + 10 + k * 8, u0y + 22)], lw=2, z=4)
    S.rect(u0x + s4 * 60 + 40, u0y, u0x + s4 * 60 + 40 + s4 * 8, u0y + s4 * 45, lw=2.4, z=3)
    S.dim((u0x, u0y - 22), (u0x + s4 * 60, u0y - 22), "60 mm", ext=[[(u0x, u0y - 4), (u0x, u0y - 30)], [(u0x + s4 * 60, u0y - 4), (u0x + s4 * 60, u0y - 30)]], size=13)
    S.dim((u0x - 24, u0y), (u0x - 24, u0y + s4 * 45), "45 mm", ext=[[(u0x - 4, u0y), (u0x - 32, u0y)], [(u0x - 4, u0y + s4 * 45), (u0x - 32, u0y + s4 * 45)]], size=13)
    ex = u0x + s4 * 60 + 40
    S.dim((ex, u0y + s4 * 45 + 24), (ex + s4 * 8, u0y + s4 * 45 + 24), "", ext=[[(ex, u0y + s4 * 45 + 3), (ex, u0y + s4 * 45 + 32)], [(ex + s4 * 8, u0y + s4 * 45 + 3), (ex + s4 * 8, u0y + s4 * 45 + 32)]], ah=7)
    S.text(ex + s4 * 4, u0y + s4 * 45 + 48, "8 mm", 13, bg=True)
    S.callout(90, (u0x + s4 * 30, u0y + s4 * 45 + 60), (u0x + s4 * 30, u0y + s4 * 45 - 4))
    # XL 68x88x13
    x0x, x0y = kx, 460
    S.rect(x0x, x0y, x0x + s4 * 68, x0y + s4 * 88, lw=2.4, z=3)
    for k in range(9): S.line([(x0x + 10 + k * 8, x0y + 6), (x0x + 10 + k * 8, x0y + 22)], lw=2, z=4)
    xx = x0x + s4 * 68 + 40
    S.rect(xx, x0y, xx + s4 * 13, x0y + s4 * 88, lw=2.4, z=3)
    S.dim((x0x, x0y - 24), (x0x + s4 * 68, x0y - 24), "68 mm", ext=[[(x0x, x0y - 4), (x0x, x0y - 32)], [(x0x + s4 * 68, x0y - 4), (x0x + s4 * 68, x0y - 32)]], size=13)
    S.dim((x0x - 24, x0y), (x0x - 24, x0y + s4 * 88), "88 mm", ext=[[(x0x - 4, x0y), (x0x - 32, x0y)], [(x0x - 4, x0y + s4 * 88), (x0x - 32, x0y + s4 * 88)]], size=13)
    S.dim((xx, x0y - 24), (xx + s4 * 13, x0y - 24), "", ext=[[(xx, x0y - 3), (xx, x0y - 32)], [(xx + s4 * 13, x0y - 3), (xx + s4 * 13, x0y - 32)]], ah=7)
    S.text(xx + s4 * 6.5, x0y - 46, "13 mm", 13, bg=True)
    S.callout(92, (x0x + s4 * 34, x0y + s4 * 88 + 75), (x0x + s4 * 34, x0y + s4 * 88 - 4))
    S.text(kx + 150, 800, "CARTRIDGES, SAME SCALE", 17, weight="bold") if False else None
    S.text(1640, 830, "CARTRIDGES, ONE SCALE", 17, weight="bold")
    S.text(1640, 800, "(top view and edge view)", 14)
    # scale bar 50 mm
    S.line([(kx, 125), (kx + s4 * 50, 125)], lw=3); S.line([(kx, 117), (kx, 133)], lw=2); S.line([(kx + s4 * 50, 117), (kx + s4 * 50, 133)], lw=2)
    S.text(kx + s4 * 50 + 14, 125, "50 mm", 13, ha="left")
    # legend
    rows = [(60, "Flagship outline, 318.697 x 150 mm"), (62, "Sleek outline, 318.697 x 140 mm"), (64, "Compact outline, 290-300 x 150 mm"),
            (70, "Flat middle rear facet"), (72, "Rear-left 120 mm exhaust facet"), (74, "Rear-right 120 mm exhaust facet"), (76, "Full I/O bay panel")]
    for i, n in enumerate(names): rows.append((41 + i, n))
    rows += [(80, "Companion screen dock case"), (82, "Screen pocket, 270 x 190 x 12 mm"), (84, "Charging pad, 100 x 110 mm"), (86, "Pogo and serial-bus tether"),
             (90, "Universal cartridge, 60 x 45 x 8 mm"), (92, "Optional XL cartridge, 68 x 88 x 13 mm"),
             (94, "Spring-loaded side walls, parallel locking portion"), (95, "Funnel lead-in taper, tangent arc"), (96, "Side wall springs"), (98, "Side wall lock"),
             (99, "Shared back connector")]
    rows.sort(key=lambda r: r[0])
    S.legend(1830, 870, rows, width=540, size=13, rowh=25)
    # ---------- DETAIL G: dual-size cartridge bay 34, funnel lead-in, two-state top view (insertion from the left) ----------
    import math as _m
    sc = 1.25
    cy = 156
    MOUTH, REST, LEAD = 72.0, 59.0, 24.0
    ddrop = (MOUTH - REST) / 2
    RARC = (LEAD * LEAD + ddrop * ddrop) / (2 * ddrop)
    def springv(ya, yb, x):
        pts = [(x, ya)]
        for k in range(5):
            pts.append((x + (5 if k % 2 == 0 else -5), ya + (yb - ya) * (k + 0.5) / 5))
        pts.append((x, yb))
        S.line(pts, lw=1.4, z=5)
    def arc_pts(cx_m, shift_end, back_x, n=30):
        pts = []
        for k in range(n + 1):
            u = LEAD * k / n
            y0 = (REST / 2 + RARC) - _m.sqrt(RARC * RARC - (u - LEAD) ** 2)
            pts.append((cx_m + u * sc, y0 + shift_end * (k / n)))
        pts.append((back_x, REST / 2 + shift_end))
        return pts
    def state(cx_m, cart_w, cart_d):
        bw, bh = 104 * sc, 84 * sc
        back_x = cx_m + bw
        S.rect(cx_m, cy - bh / 2, back_x, cy + bh / 2, lw=2.4, z=3)
        S.rect(back_x - 7 * sc, cy - 22 * sc, back_x - 3 * sc, cy + 22 * sc, lw=1.8, z=5, fc="white", hatch="////")
        cb = back_x - 7 * sc
        cw, cd = cart_w * sc, cart_d * sc
        S.rect(cb - cd, cy - cw / 2, cb, cy + cw / 2, lw=2.0, z=6, fc="white")
        shift = cart_w / 2 - REST / 2
        for sg in (-1, 1):
            wp = arc_pts(cx_m, shift, back_x - 2)
            S.line([(x, cy + sg * y * sc) for x, y in wp], lw=2.4, z=7)
            rp = arc_pts(cx_m, 0.0, back_x - 2)
            S.line([(x, cy + sg * y * sc) for x, y in rp], lw=1.3, z=7, ls=(0, (5, 3)))
            wy = cy + sg * cart_w / 2 * sc
            outer = cy + sg * (bh / 2 - 3)
            xs = max(cb - cd / 2, cx_m + LEAD * sc + 12)
            springv(wy + sg * 2, outer, xs)
            lx = cb - cd * 0.3
            S.poly([(lx - 4, wy), (lx, wy - sg * 4), (lx + 4, wy)], lw=1.4, z=8, fc="k")
        S.line([(cx_m - 34, cy), (cx_m - 8, cy)], lw=1.8, z=5)
        S.poly([(cx_m - 8, cy), (cx_m - 17, cy + 4), (cx_m - 17, cy - 4)], lw=1.4, z=5, fc="k")
        return back_x, cb, cd, bh
    top = cy + 42 * sc
    bot = cy - 42 * sc
    cxA = 190
    back_x, cb, cd, bh = state(cxA, 60, 45)
    S.callout(34, (cxA - 22, top - 14), (cxA + 1, top - 4), size=14)
    S.callout(90, (cb - cd / 2, cy), (cb - cd / 2, cy), size=14, dot=False)
    S.callout(95, (cxA - 44, cy - 22), (cxA + 7 * sc, cy - 34.6 * sc), size=14)
    S.callout(98, (back_x + 26, cy - 34), (cb - cd * 0.3, cy - 30 * sc), size=14)
    S.callout(94, (cb - cd * 0.75, top + 0) if False else (cxA + 60 * sc, top + 0), (cb - cd * 0.75, cy + 30 * sc), size=14)
    S.callout(96, (back_x + 26, top - 16), (max(cb - cd / 2, cxA + LEAD * sc + 12), cy + 30 * sc + 12), size=14)
    S.callout(99, (back_x + 26, cy + 6), (back_x - 5 * sc, cy + 16 * sc), size=14)
    cxB = 640
    back_x, cb, cd, bh = state(cxB, 68, 88)
    S.callout(92, (cb - cd / 2, cy), (cb - cd / 2, cy), size=14, dot=False)
    S.callout(95, (cxB - 26, cy - 24), (cxB + 7 * sc, cy - 35.0 * sc), size=14)
    S.callout(94, (cxB + 40 * sc, top + 0), (cb - cd * 0.75, cy + 34 * sc), size=14)
    S.callout(99, (back_x + 26, cy + 6), (back_x - 5 * sc, cy + 16 * sc), size=14)
    for k, (t, b) in enumerate([("DETAIL G: DUAL-SIZE CARTRIDGE BAY 34", True), ("TOP VIEW, FUNNEL LEAD-IN (TANGENT ARC)", True),
                                ("STATE A: UNIVERSAL 90 IN; STATE B: XL 92 IN", False), ("DASHED = WALLS AT REST, PARALLEL 59.0 mm", False)]):
        S.text(1115, 182 - k * 19, t, 12 if b else 11, weight="bold" if b else "normal")
    return S
if __name__ == "__main__":
    S = make(); print(S.save("t2.png"))

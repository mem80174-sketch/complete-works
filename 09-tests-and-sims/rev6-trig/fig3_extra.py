from lib import *
import ctrl as C
from fig3 import s, grip_front_pts
def cr(p0, p1, p2, p3, t):
    return tuple(0.5 * ((2 * p1[i]) + (-p0[i] + p2[i]) * t + (2 * p0[i] - 5 * p1[i] + 4 * p2[i] - p3[i]) * t * t + (-p0[i] + 3 * p1[i] - 3 * p2[i] + p3[i]) * t ** 3) for i in range(2))

def fan(S, items, xl, minsp=40, ymin=None, ymax=None):
    items = sorted(items, key=lambda it: -it[1][1])
    ys = [it[1][1] for it in items]
    for k in range(1, len(ys)):
        if ys[k - 1] - ys[k] < minsp: ys[k] = ys[k - 1] - minsp
    for (n_, tgt), y in zip(items, ys): S.callout(n_, (xl, y), tgt)
def EXTRA(S, L):
    TsU = L["TsU"]; TsS = L["TsS"]; xcU = L["xcU"]; xcS = L["xcS"]; yb = L["yb"]; xs0 = L["xs0"]; ys0 = L["ys0"]; Ts_ = L["Ts_"]; topU = L["topU"]; yt = L["yt"]
    side_proj = L["side_proj"]; bridge_x = L["bridge_x"]; SH = L["SH"]
    T = TsU[1]; Tl = TsU[-1]
    def FP(lx, off, h, TT=T): return TT(grip_front_pts(lx, h, off))
    # right-hand margin fan for unified front (labels at x=1118)
    fan(S, [(116, FP(6.0, 2.4, 96.8)), (118, FP(7.0, 6.6, 88.2)), (120, FP(6.0, 9.0, 72.0)), (122, FP(8.0, 1.8, 40.0)), (128, T(C.gw(*(lambda c: (c[0] + 12.5, c[1]))(C.cl(25.0)), 25.0))), (124, T(C.gw(*(lambda c: (c[0] + 14.0, c[1]))(C.cl(2.2)), 2.2)))], 1135)
    zc = lambda z: yb + s * (z - C.ZMIN)
    CL0 = S.callout
    CL0(110, (xcU - 52, zc(112)), (xcU - s * 43, zc(C.F(0, 0, 13)[2]) + 0)) if False else None
    CL0(108, (xcU - 215, zc(100)), (xcU - s * 62.0, zc(C.F(0, 25, 0)[2])))
    CL0(104, (xcU - 110, yb + s * 48), (xcU - 80, yb + s * 67.15))
    # side view right fan (labels at x=2338)
    fan(S, [(110, side_proj(0, 0) if False else Ts_(C.F(0, -2, 13))), (108, Ts_(C.F(-26, 0, 0))), (116, side_proj(96.8, 2.4)), (118, side_proj(88.2, 6.6)), (120, side_proj(72.0, 9.5)), (122, side_proj(40.0, 1.8)), (124, side_proj(2.2, 1.6)), (128, side_proj(20.0, 0.0))], 2338, minsp=42)
    # split view: callouts
    TS = TsS[-1]
    CL = S.callout
    CL(100, (xcS - s * 100, yb + 395), TS(C.gw(*(lambda c: (c[0] + 12.5, c[1]))(C.cl(30.0)), 30.0)) if False else (xcS - s * (C.gw(0, 0, 30.0)[0] + SH + 12.5), zc(C.gw(0, 0, 30.0)[2])))
    CL(106, (xcS, yb + s * 40), (xcS - 1, yb + s * 77))
    # top view callouts
    FTU = topU[1]
    fan(S, [(112, FTU(24.0, 4.0)), (110, FTU(0, 0)), (126, FTU(0, 11.5)), (114, FTU(8.5, -38.5))], 1135, minsp=44)
    CL(106, (xcU + 60, yt - 135), (xcU, yt + s * (C.C_at(82.0)[1] + 4.0 - 8.0)))
    CL(104, (xcU - 60, yt - 135), (xcU - 30, yt + s * (C.C_at(82.0)[1] + 4.0 - 6.0)))
    # ---------- Row C details ----------
    rowt = 415
    # ===== Detail A: thumbstick section =====
    sd = 8.5; xo, yo = 330, 215
    X = lambda r: xo + sd * r
    Z = lambda z: yo + sd * z
    S.text(xo, rowt, "DETAIL A, THUMBSTICK SECTION", 15, weight="bold")
    body = [(-34.5, 0), (-13.1, 0), (-13.1, -7.5), (13.1, -7.5), (13.1, 0), (34.5, 0), (34.5, -9), (-34.5, -9)]
    S.poly([(X(a_), Z(b_)) for a_, b_ in body], fc="white", lw=2.4, z=2, hatch="////")
    for sg in (1, -1):
        S.rect(X(sg * 17.5), Z(0), X(sg * 28.5), Z(2.0), lw=1.8, z=3)
    # stick assembly: ONE continuous Christmas-tree body, ribbed cone flaring all the way down into its own overhanging skirt
    piv = -5.0
    STEPS = [(4.8, 13.72), (4.8, 13.6)]
    # tiers from top down: (outer dia, z_bottom, z_top)
    TIERS = [(18.4, 7.6, 9.0), (16.2, 9.0, 10.3), (14.0, 10.3, 11.5), (11.8, 11.5, 12.6), (9.6, 12.6, 13.6)]
    right = [(0.0, 13.72), (3.9, 13.6)]
    for d, z0, z1 in reversed(TIERS):
        right.append((d / 2 - 1.0, z1)); right.append((d / 2, z0))
    # lower flared continuation: keeps widening from tier 1 (r 9.2) down to the skirt rim (outer dia 24.41) just above the face
    right += [(10.3, 6.3), (11.2, 5.0), (11.8, 3.7), (12.205, 2.4)]
    right += [(12.205, 1.2)]          # skirt rim, 1.2 mm thick
    right += [(9.6, 1.2)]             # skirt underside, overhanging the stop seat
    right += [(7.6, 0.2)]             # spherical underside down toward the pivot
    right += [(5.5, -0.6), (5.5, piv)]  # stem down to the gimbal pivot
    full = right + [(-x_, z_) for x_, z_ in reversed(right)]
    S.poly([(X(a_), Z(b_)) for a_, b_ in full], fc="white", lw=2.4, z=4)
    # rib lines following the cone, including the lower flared continuation down to the skirt
    for (ra, za, rb, zb) in ((8.6, 8.3, 7.4, 9.7), (7.4, 9.7, 6.2, 10.9), (6.2, 10.9, 5.0, 12.0), (5.0, 12.0, 3.9, 13.1),
                            (9.7, 6.9, 8.6, 8.3), (10.7, 5.7, 9.7, 6.9), (11.5, 4.4, 10.7, 5.7), (12.0, 3.0, 11.5, 4.4)):
        S.line([(X(-rb), Z(zb)), (X(rb), Z(zb))], lw=1.0, z=5)
    S.line([(X(-12.205), Z(1.2)), (X(12.205), Z(1.2))], lw=1.4, z=5)
    # seat arc r 10.4 (crash stop seat under the skirt)
    t = np.radians(np.linspace(20, 160, 40)); S.line([(X(10.4 * math.cos(u)), Z(piv + 10.4 * math.sin(u))) for u in t], lw=2.0, ls=(0, (6, 3)), z=5)
    # pivot marker
    S.circ(X(0), Z(piv), 5, fc="white", lw=1.8, z=6); S.line([(X(-9), Z(piv)), (X(9), Z(piv))], lw=1.2, z=6); S.line([(X(0), Z(piv - 3)), (X(0), Z(piv + 3))], lw=1.2, z=6)
    S.line([(X(0), Z(-9)), (X(0), Z(18.5))], lw=1.1, ls=(0, (14, 5, 2, 5)), z=1)
    # dims
    S.dim((X(-4.8), Z(15.6)), (X(4.8), Z(15.6)), "", ah=7, ext=[[(X(-4.8), Z(13.8)), (X(-4.8), Z(16.4))], [(X(4.8), Z(13.8)), (X(4.8), Z(16.4))]])
    S.text(X(0) + 70, Z(15.6), "9.6 mm", 13, bg=True)
    S.dim((X(-9.2), Z(18.2)), (X(9.2), Z(18.2), ), "18.4 mm", ext=[[(X(-9.2), Z(7.8)), (X(-9.2), Z(19.0))], [(X(9.2), Z(7.8)), (X(9.2), Z(19.0))]], size=13)
    xr = X(37.5)
    S.dim((xr, Z(0)), (xr, Z(13.72)), "", ah=7, ext=[[(X(10), Z(13.72)), (xr + 8, Z(13.72))], [(X(34.5), Z(0)), (xr + 8, Z(0))]])
    S.text(xr + 20, Z(6.9), "13.72 mm", 13, rot=90, bg=True)
    # callouts for detail A (labels left/right)
    CL(138, (X(-30), Z(12.5)), (X(-7.0), Z(10.3)))
    CL(126, (X(-30), Z(3.5)), (X(-11.0), Z(0.6)))
    CL(132, (X(-30), Z(-12.5)), (X(-13.1), Z(-5.5)))
    CL(134, (X(30), Z(-12.8)), (X(3.5), Z(piv)))
    CL(136, (X(13), Z(-12.8)) if False else (X(14), Z(-13.2)), (X(9.8), Z(piv + 3.5)))
    CL(112, (X(30), Z(6.0)), (X(23), Z(2.0)))
    # ===== Detail B: stair-step side detail =====
    sb = 6.0; x0b = 770; yb0 = 75
    XB = lambda ly: x0b + sb * ly
    HB_ = lambda h: yb0 + sb * (h - 62.0)
    S.text(x0b + 90, rowt, "DETAIL B, INDEX TRIO, SIDE", 15, weight="bold")
    hs = np.linspace(62, 102, 40)
    front = [(XB(C.rf(h)), HB_(h)) for h in hs]
    S.poly([(XB(-4), HB_(62)), (XB(C.rf(62)), HB_(62))] + front[1:] + [(XB(-4), HB_(102))], fc="white", lw=2.4, z=2, hatch="///")
    for hc, front_ly, prd_n in ((96.8, 19.682, 116), (88.2, 22.803, 118)):
        S.rect(XB(C.rf(hc) - 1.5), HB_(hc - 2.9), XB(front_ly), HB_(hc + 2.9), lw=2.2, z=4)
    # trigger C curve
    CP = [(83.0, -6.0), (80.4, -2.2), (79.0, 3.2), (76.2, 6.8), (73.0, 8.8), (69.6, 9.3), (66.8, 8.4), (65.0, 6.8), (64.0, 5.8)]
    sp = []
    for k in range(1, len(CP) - 2):
        for t in range(14): sp.append(cr(CP[k - 1], CP[k], CP[k + 1], CP[k + 2], t / 14.0))
    sp.append(CP[-2])
    tf = [(XB(C.rf(h) + off + 3.0), HB_(h)) for h, off in sp]; tb = [(XB(C.rf(h) + off - 3.0), HB_(h)) for h, off in sp]
    S.poly(tf + tb[::-1], fc="white", lw=2.2, z=5)
    # datum lines and dims
    yd1 = HB_(104) + 20
    for ly, hstart in ((19.682, 99.7), (22.803, 91.1), (28.7, 70.23)):
        S.line([(XB(ly), HB_(hstart) + 3), (XB(ly), yd1 + 30)], lw=1.2, z=3)
    S.dim((XB(19.682), yd1), (XB(22.803), yd1), "", ah=7)
    S.text(XB(19.682) - 8, yd1, "3.121 mm", 13, ha="right", bg=True)
    yd2 = yd1 + 38
    S.line([(XB(22.803), yd1 + 4), (XB(22.803), yd2 + 8)], lw=1.2, z=3)
    S.dim((XB(22.803), yd2), (XB(28.7), yd2), "", ah=7)
    S.text(XB(28.7) + 8, yd2, "5.897 mm", 13, ha="left", bg=True)
    S.line([(XB(28.7), yd1 + 30), (XB(28.7), yd2 + 8)], lw=1.2, z=3)
    S.text(XB(6), HB_(75), "GRIP", 15, weight="bold", bg=True)
    CL(116, (XB(40), HB_(98)), (XB(19.5), HB_(97.5)))
    CL(118, (XB(40), HB_(89)), (XB(22.5), HB_(88.0)))
    CL(120, (XB(40), HB_(72)), (XB(29.0), HB_(70.0)))
    S.text(XB(16), HB_(60.0), "CONCAVE C-CURVE", 13)
    S.text(XB(5), HB_(100), "FRONT", 13) if False else None
    # ===== Detail C: frontstrap pockets =====
    sc = 5.2; x0c = 1170; yc0 = 70
    XC = lambda ly: x0c + sc * ly
    HC = lambda h: yc0 + sc * (h - 10.0)
    S.text(x0c + 90, rowt, "DETAIL C, FRONTSTRAP POCKETS", 15, weight="bold")
    hs = np.linspace(10, 68, 80)
    S.poly([(XC(-4), HC(10))] + [(XC(C.rf(h)), HC(h)) for h in hs] + [(XC(-4), HC(68))], fc="white", lw=2.4, z=2, hatch="///")
    for k, h in enumerate(C.FS_H):
        S.poly([(XC(C.rf(hh)), HC(hh)) for hh in np.linspace(h - 6.2, h + 6.2, 8)] + [(XC(C.rf(hh) + 1.8), HC(hh)) for hh in np.linspace(h + 6.2, h - 6.2, 8)], fc="white", lw=2.0, z=4)
    xdim = XC(26)
    for h0, h1 in ((23, 40), (40, 57)):
        S.dim((xdim, HC(h0)), (xdim, HC(h1)), "", ah=7, ext=[[(XC(C.rf(h0) + 2), HC(h0)), (xdim + 8, HC(h0))], [(XC(C.rf(h1) + 2), HC(h1)), (xdim + 8, HC(h1))]])
        S.text(xdim + 22, HC((h0 + h1) / 2), "17.0 mm", 12, rot=90, bg=True)
    CL(122, (XC(14), HC(63.5)) if False else (XC(36), HC(63)), (XC(C.rf(57) + 1.8), HC(57)))
    # ===== Detail D: bridge =====
    sbr = 3.2; xb = 1690
    S.text(xb, rowt, "DETAIL D, REINFORCED BRIDGE", 15, weight="bold")
    bx = bridge_x; yE = 235
    el = [(xb - sbr * bx, yE), (xb + sbr * bx, yE), (xb + sbr * bx, yE + sbr * 24.7), (xb + sbr * bx * 0.55, yE + sbr * 19.0), (xb - sbr * bx * 0.55, yE + sbr * 19.0), (xb - sbr * bx, yE + sbr * 24.7)]
    S.poly(el, fc="white", lw=2.6, z=2)
    # internal truss diagonals
    nseg = 6
    xs_ = np.linspace(-bx * 0.9, bx * 0.9, nseg + 1)
    top_ = lambda x: 19.0 if abs(x) <= bx * 0.55 else 19.0 + (24.7 - 19.0) * (abs(x) - bx * 0.55) / (bx * 0.45)
    S.line([(xb + sbr * xs_[0], yE + 6), (xb + sbr * xs_[0], yE + sbr * top_(xs_[0]) - 6)], lw=1.2)
    for k in range(nseg):
        xa, xb2 = xs_[k], xs_[k + 1]
        ya, yb2_ = (6, sbr * top_(xb2) - 6) if k % 2 == 0 else (sbr * top_(xa) - 6, 6)
        S.line([(xb + sbr * xa, yE + ya), (xb + sbr * xb2, yE + yb2_)], lw=1.2)
        S.line([(xb + sbr * xb2, yE + 6), (xb + sbr * xb2, yE + sbr * top_(xb2) - 6)], lw=1.2)
    S.dim((xb - sbr * bx, yE - 26), (xb + sbr * bx, yE - 26), "133.51 mm SPAN BETWEEN GRIP AXES", ext=[[(xb - sbr * bx, yE - 4), (xb - sbr * bx, yE - 34)], [(xb + sbr * bx, yE - 4), (xb + sbr * bx, yE - 34)]], size=13)
    xh = xb + sbr * bx * 0.3
    S.dim((xh, yE), (xh, yE + sbr * 19.0), "", ah=7)
    S.text(xh + 56, yE + sbr * 9.5, "19.0 mm", 13, bg=True)
    S.text(xb + sbr * bx * 0.62, yE + sbr * 24.7 + 30, "END FLARE 30 PCT", 13)
    CL(104, (xb - sbr * bx * 0.35, yE + sbr * 40), (xb - sbr * bx * 0.35, yE + sbr * 19.0))
    # plan
    yp = 150; bowpx = lambda x: 9.0 * (1 - (x / bx) ** 2)
    xs2 = np.linspace(-bx, bx, 30)
    frn = [(xb + sbr * x, yp + sbr * (10.5 + bowpx(x))) for x in xs2]; bck = [(xb + sbr * x, yp + sbr * (-10.5 + bowpx(x))) for x in xs2]
    S.poly(frn + bck[::-1], fc="white", lw=2.6, z=2)
    for x in np.linspace(-bx * 0.9, bx * 0.9, 9):
        S.line([(xb + sbr * x, yp + sbr * (-10.5 + bowpx(x))), (xb + sbr * x, yp + sbr * (10.5 + bowpx(x)))], lw=1.2)
    S.text(xb, yp - 62, "PLAN: 21.0 mm DEEP, CENTER BOW FORWARD 9.0 mm", 13)
    S.text(xb, yp - 90, "OPEN CLEARANCE UNDER BRIDGE 67.15 mm", 13)
    # ---------- legend ----------
    rows = [(100, "Controller half (split mode)"), (104, "Reinforced squeeze-proof bridge"), (106, "Morph rail and seam"),
            (108, "Lowered integrated thumb/button face"), (110, "Christmas-tree thumbstick"), (112, "Eight-wedge button ring, per side"),
            (114, "Utility buttons, 2 per side"), (116, "Top bumper, tucked furthest inward"), (118, "Second bumper, mid-depth below it"),
            (120, "C-curved pistol trigger, concave"), (122, "Frontstrap finger pockets, 3 per grip"), (124, "Palm flange, F-16 style butt lip"),
            (126, "Dust-shield skirt (pressure denier)"), (128, "Pistol grip"), (132, "Groove bore, r 13.1 mm, 7.5 mm deep"),
            (134, "Gimbal pivot, 5.0 mm below face"), (136, "Crash-stop seat, 0.6 mm gap"), (138, "Ribbed tiers, 18.4 down to 9.6 mm")]
    S.text(2170, 856, "GRIP CANT 25.0 DEG INWARD", 12.5); S.text(2170, 832, "RAKE 19.0 DEG FORWARD, TWIST 8.0 DEG", 12.5); S.text(2170, 808, "FACE TILT 25.0 DEG IN, 16.0 DEG TO PLAYER", 12.5)
    yl = S.legend(1965, 790, rows, width=410, size=12, rowh=24, toff=66)
    cnt = [("1-16", "Ring wedges, 8 per side"), ("17-20", "Utility buttons"), ("21-22", "Triggers"), ("23-26", "Bumpers, 2 per side"), ("27-32", "Frontstrap, 3 per side")]
    ky = yl - 16
    S.rect(1965, ky - 44 - len(cnt) * 22 - 54, 2375, ky, lw=2.2, z=1)
    S.text(1981, ky - 24, "BUTTON COUNT (NUMBERED)", 14, ha="left", weight="bold")
    for i, (a_, b_) in enumerate(cnt):
        S.text(1981, ky - 46 - i * 22, a_, 12.5, ha="left", weight="bold"); S.text(2046, ky - 46 - i * 22, b_, 12.5, ha="left")
    S.text(1981, ky - 46 - len(cnt) * 22 - 8, "TOTAL 32 BUTTONS + 2 STICKS", 13, ha="left", weight="bold")
    S.text(1981, ky - 46 - len(cnt) * 22 - 30, "Sticks do not click", 12.5, ha="left")
    return S

from lib import *
def make():
    S = Sheet(1, "INTERNAL CROSS-SECTION AND AIRFLOW, DRAWER-FREE UPSIDE-DOWN HEX DIAMOND CONSOLE", 1)
    s = 3.1; cx = 800; y0 = 440
    X = lambda m: cx + s * m
    Z = lambda m: y0 + s * m
    HB = 318.6973485926734 / 2; t8 = math.tan(math.radians(8)); HW = HB + 50 * t8; HT = 191.218 / 2
    def hw(z, off=0.0):
        h = (HB + z * t8) if z <= 50 else (HW - (HW - HT) * (z - 50) / 100.0)
        return h - off
    ti = 4.2
    S.poly([(X(-HB), Z(0)), (X(HB), Z(0)), (X(HW), Z(50)), (X(HT), Z(150)), (X(-HT), Z(150)), (X(-HW), Z(50))], lw=3.2, z=2)
    S.line([(X(-210), Z(-6)), (X(210), Z(-6))], lw=2.2)
    for fx in (-135, 135):
        S.rect(X(fx - 12), Z(-6), X(fx + 12), Z(0), lw=2, z=3, hatch="////")
    S.poly([(X(-hw(4, ti)), Z(4)), (X(hw(4, ti)), Z(4)), (X(hw(50, ti)), Z(50)), (X(hw(146, ti)), Z(146)), (X(-hw(146, ti)), Z(146)), (X(-hw(50, ti)), Z(50))], fc="none", lw=1.6, z=3)
    # derived stack from base underside: spreader 0-3.0, hex FR-4 3.0-4.6, pad 4.6-5.6, VC 5.6-9.6, fins 9.6-79.34
    S.rect(X(-hw(0.3, ti)), Z(0), X(hw(0.3, ti)), Z(3.0), lw=1.8, z=3, hatch="xxx")
    S.rect(X(-110), Z(3.0), X(110), Z(4.6), lw=1.8, z=3)
    for a, b in ((-40, -12), (-8, 22), (28, 42)):
        S.rect(X(a), Z(4.6), X(b), Z(5.6), lw=1.2, z=3, hatch="..")
    S.rect(X(-75), Z(5.6), X(75), Z(9.6), lw=2, z=3, hatch="////")
    FT = 9.6 + 69.74
    for sg in (-1, 1):
        a, b = sorted((sg * 45, sg * 75))
        S.rect(X(a), Z(30), X(b), Z(FT), lw=2, z=3)
        for k in range(1, 8):
            xx = a + (b - a) * k / 8.0
            S.line([(X(xx), Z(30)), (X(xx), Z(FT))], lw=1.0, z=3)
    for xa, xb in ((-hw(121, ti), -65), (hw(121, ti), 75)):
        t = np.linspace(0, 1, 30); p0 = np.array([xa, 121.0]); p2 = np.array([xb, 124.0]); p1 = np.array([(xa * 0.6 + xb * 0.4), 128.5])
        S.line([(X(p[0]), Z(p[1])) for p in [((1 - u) ** 2 * p0 + 2 * u * (1 - u) * p1 + u * u * p2) for u in t]], lw=3.0, z=4)
    S.rect(X(-65), Z(124), X(75), Z(139), lw=2.4, z=4)
    S.rect(X(-62), Z(127), X(-51), Z(136), lw=1.2, z=4); S.rect(X(61), Z(127), X(72), Z(136), lw=1.2, z=4)
    S.rect(X(-12), Z(127), X(22), Z(136), lw=1.8, z=4, hatch="//")
    S.line([(X(-48), Z(131.5)), (X(-16), Z(131.5))], lw=1.4, z=4); S.line([(X(26), Z(131.5)), (X(58), Z(131.5))], lw=1.4, z=4)
    S.line([(X(-65), Z(150)), (X(75), Z(150))], lw=6, c="white", z=3.6)
    for k in range(10):
        xx = -65 + 140 * k / 10.0
        S.line([(X(xx), Z(139)), (X(xx + 11), Z(150))], lw=2.6, z=5)
    S.line([(X(-65), Z(139)), (X(-65), Z(150))], lw=2.4, z=5); S.line([(X(75), Z(139)), (X(75), Z(150))], lw=2.4, z=5)
    S.line([(X(5), Z(120)), (X(5), Z(158))], lw=1.2, ls=(0, (14, 5, 2, 5)), z=2)
    xw = lambda z: -hw(z)
    S.line([(X(xw(4)), Z(4)), (X(xw(48)), Z(48))], lw=6, c="white", z=3.6)
    for k in range(8):
        z = 6 + 42 * k / 7.0
        S.line([(X(xw(z) - 4), Z(z) + 8), (X(xw(z) + 8), Z(z) - 6)], lw=2.4, z=5)
    S.poly([(X(xw(6) + 14), Z(6)), (X(xw(6) + 20), Z(6)), (X(xw(46) + 20), Z(46)), (X(xw(46) + 14), Z(46))], fc="white", lw=1.8, z=4, hatch="....")
    # front 92 mm intake fan, frame z 4.0-96.0, 25 mm deep, tilted 1.0 deg, in the intake pocket behind the 44 mm chin louver
    fx0 = -150.0; fx1 = fx0 + 25.0
    S.rect(X(fx0), Z(4), X(fx1), Z(96), lw=2.4, z=4)
    S.rect(X(fx0 + 4), Z(44), X(fx1 - 4), Z(56), lw=1.4, z=4, hatch="//")
    S.line([(X((fx0 + fx1) / 2), Z(8)), (X((fx0 + fx1) / 2), Z(42))], lw=1.2, z=4); S.line([(X((fx0 + fx1) / 2), Z(58)), (X((fx0 + fx1) / 2), Z(92))], lw=1.2, z=4)
    # intake pocket: duct wall from inner front wall above the louver back to the fan top, turning chin air up to the fan face
    S.line([(X(xw(48) + 8), Z(48)), (X(fx0), Z(96))], lw=1.8, ls=(0, (7, 4)), z=4)
    S.thin_arrow([(X(xw(40) + 26), Z(40)), (X(fx0 - 22), Z(62)), (X(fx0 - 3), Z(80))], head=14)
    xc0 = -hw(113.5); xc1 = xc0 + 60
    S.rect(X(xc0), Z(109.5), X(xc1), Z(117.5), lw=2.2, z=4)
    S.rect(X(xc0 + 4), Z(111), X(xc1 - 8), Z(116), lw=1.2, z=4, hatch="..")
    xr = hw(25, ti)
    S.rect(X(xr - 30), Z(8), X(xr), Z(42), lw=2.2, z=4, hatch="xx")
    wz0, wz1 = 56, 92
    S.line([(X(hw(wz0)), Z(wz0)), (X(hw(wz1)), Z(wz1))], lw=7, c="white", z=3.6)
    S.line([(X(hw(wz0, ti)), Z(wz0)), (X(hw(wz1, ti)), Z(wz1))], lw=7, c="white", z=3.6)
    S.rect(X(hw(74, ti) - 22), Z(wz0 - 2), X(hw(74, ti) + 4), Z(wz1 + 2), lw=2.0, ls=(0, (6, 4)), z=4)
    S.hollow_arrow([(X(-200), Z(26)), (X(xw(26)) - 6, Z(26))], w=22, head=34)
    S.hollow_arrow([(X(-205), Z(-3)), (X(-170), Z(-3))], w=7, head=16)
    S.solid_arrow([(X(170), Z(-3)), (X(205), Z(-3))], w=7, head=16)
    S.thin_arrow([(X(-106), Z(52)), (X(-82), Z(60))], head=15)
    S.thin_arrow([(X(-106), Z(88)), (X(-84), Z(94))], head=15)
    S.thin_arrow([(X(-80), Z(66)), (X(-30), Z(66)), (X(-18), Z(92)), (X(-4), Z(118))], head=16)
    S.thin_arrow([(X(30), Z(66)), (X(86), Z(66)), (X(112), Z(68))], head=16)
    S.thin_arrow([(X(104), Z(119)), (X(80), Z(121))], head=15)
    S.solid_arrow([(X(-50), Z(158)), (X(-22), Z(186))], w=20, head=32)
    S.solid_arrow([(X(30), Z(158)), (X(58), Z(186))], w=20, head=32)
    S.solid_arrow([(X(hw(74) + 2), Z(74)), (X(hw(74) + 42), Z(74))], w=20, head=32)
    yb = Z(-6) - 55
    S.dim((X(-HB), yb), (X(HB), yb), "318.697 mm BASE FLAT-TO-FLAT", ext=[[(X(-HB), Z(0) - 4), (X(-HB), yb - 12)], [(X(HB), Z(0) - 4), (X(HB), yb - 12)]], size=15)
    xl = 62
    S.dim((xl, Z(0)), (xl, Z(150)), "150.0 mm", ext=[[(X(-HB) - 8, Z(0)), (xl - 12, Z(0))], [(X(-HT) - 8, Z(150)), (xl - 12, Z(150))]], size=15)
    yt = Z(150) + 215
    S.dim((X(-HT), yt), (X(HT), yt), "191.218 mm TOP FLAT-TO-FLAT", ext=[[(X(-HT), Z(150) + 8), (X(-HT), yt + 12)], [(X(HT), Z(150) + 8), (X(HT), yt + 12)]], size=15)
    xd = X(92)
    S.dim((xd, Z(30)), (xd, Z(FT)), "FIN HEIGHT 69.74 mm", ext=[[(X(75) + 6, Z(30)), (xd + 12, Z(30))], [(X(75) + 6, Z(FT)), (xd + 12, Z(FT))]], rot=90, size=14)
    xg = X(-60)
    S.line([(xg - 22, Z(-6)), (xg + 22, Z(-6))], lw=1.3, z=4)
    S.dim((xg, Z(-6)), (xg, Z(0)), "", ah=7)
    S.text(xg, Z(-6) - 26, "6.0 mm GAP", 13, bg=True)
    S.line([(X(0), Z(150) + 14), (X(0), Z(150) + 110)], lw=1.3); S.line([(X(5), Z(150) + 14), (X(5), Z(150) + 110)], lw=1.3)
    S.line([(X(-1) - 25, Z(150) + 80), (X(0) - 2, Z(150) + 80)], lw=1.3); S.arrow_head((X(-1) - 25, Z(150) + 80), (X(0), Z(150) + 80), 9, lw=1)
    S.arrow_head((X(5) + 30, Z(150) + 80), (X(5), Z(150) + 80), 9, lw=1); S.line([(X(5) + 3, Z(150) + 80), (X(5) + 30, Z(150) + 80)], lw=1.3)
    S.text(X(5) + 70, Z(150) + 80, "5.0 mm", 13, bg=True)
    C = S.callout
    C(10, (X(-HW) - 70, Z(78)), (X(-hw(78)) + 0, Z(78)))
    C(12, (X(-125), Z(150) + 90), (X(-88), Z(124.8)))
    C(14, (X(-80), Z(150) + 135), (X(-63), Z(131)))
    C(16, (X(105), Z(150) + 100), (X(63), Z(146)))
    C(18, (X(-22), Z(40)), (X(-22), Z(7.6)))
    C(20, (X(-30), Z(110)), (X(-52), Z(99)))
    C(22, (X(62), Z(-66)), (X(62), Z(3.8)))
    C(24, (X(-96), Z(-66)), (X(-96), Z(1.5)))
    C(26, (X(-150), Z(-48)), (X(-135), Z(-3)))
    C(28, (X(-168), Z(104)), (X(-137), Z(90)))
    C(30, (X(-HW) - 100, Z(36)), (X(xw(40)) + 1, Z(40)))
    C(32, (X(-HW) - 105, Z(8)), (X(xw(14)) + 19, Z(14)))
    C(34, (X(-HW) - 110, Z(135)), (X(xc0) + 6, Z(113.5)))
    C(36, (X(hw(74)) + 78, Z(112)), (X(hw(74, ti) - 10), Z(86)))
    C(40, (X(hw(25)) + 70, Z(10)), (X(xr - 12), Z(24)))
    rows = [(10, "Outer shell, 8.0 deg flare facets"), (12, "Inverted-bowl internal ceiling, plenum z 79.34-110.0"),
            (14, "140 mm top exhaust, shifted 5.0 mm rearward; zone z 110-150"), (16, "Top louvers, 45 deg, rear-pointing"),
            (18, "Lowered central vapor chamber, z 5.6-9.6"), (20, "Fin stack, 69.74 mm, z 9.6-79.34, r 45-75 mm"),
            (22, "Hot core hex FR-4 board, z 3.0-4.6"), (24, "Full-base aluminum spreader, z 0-3.0"),
            (26, "Feet, 6.0 mm under-base air gap"), (28, "Front 92 mm intake fan, z 4.0-96.0, in pocket"),
            (30, "Chin louver, 140.0 x 44.0 mm"), (32, "Pop-out dust filter cartridge"),
            (34, "Flush cartridge bay, 60 x 45 x 8 mm"), (36, "Rear 120 mm exhaust, 2x (off-plane)"),
            (38, "Lower-side 80 mm assist intake, 2x, front-left/right"), (40, "Middle rear facet I/O bay")]
    yb2 = S.legend(1470, 1420, rows, width=870, size=15, rowh=31)
    ky = yb2 - 24
    S.rect(1470, ky - 250, 2340, ky, lw=2.2, z=1)
    S.text(1486, ky - 26, "AIRFLOW SYMBOLS", 16, ha="left", weight="bold")
    S.hollow_arrow([(1500, ky - 72), (1590, ky - 72)], w=14, head=24); S.text(1620, ky - 72, "Intake air (hollow)", 15, ha="left")
    S.solid_arrow([(1500, ky - 120), (1590, ky - 120)], w=14, head=24); S.text(1620, ky - 120, "Exhaust air (solid)", 15, ha="left")
    S.thin_arrow([(1500, ky - 168), (1590, ky - 168)], head=15); S.text(1620, ky - 168, "Internal flow (dashed)", 15, ha="left")
    S.text(1486, ky - 218, "Ceiling rises to the top fan: no heat trap under the crown", 14, ha="left")
    pc = (1900, 300); R = 150
    S.text(1900, ky - 285, "PLAN VIEW, FAN LAYOUT G (FRONT AT LEFT)", 15)
    hexpts = [(pc[0] + R * math.cos(math.radians(a)), pc[1] + R * math.sin(math.radians(a))) for a in (30, 90, 150, 210, 270, 330)]
    S.poly(hexpts, lw=2.4, z=2)
    r2 = 191.218 / 318.697 * R
    tp = [(pc[0] + r2 * math.cos(math.radians(a)), pc[1] + r2 * math.sin(math.radians(a))) for a in range(0, 360, 60)]
    S.poly(tp, fc="none", ls=(0, (6, 3)), lw=1.4, z=3)
    k = R * 0.866 / (318.697 / 2)
    S.circ(pc[0] + 5 * k, pc[1], 70 * k, fc="white", lw=2, z=4); S.circ(pc[0] + 5 * k, pc[1], 6, fc="k", z=5)
    S.circ(pc[0] - R * 0.866 + 14 + 46 * k * 0.6, pc[1], 46 * k * 0.9 * 0.6 + 8, fc="white", lw=2, z=4)
    S.hollow_arrow([(pc[0] - R * 0.866 - 75, pc[1]), (pc[0] - R * 0.866 - 6, pc[1])], w=12, head=20)
    S.rect(pc[0] + R * 0.866 - 20, pc[1] - 30, pc[0] + R * 0.866, pc[1] + 30, lw=2, z=4, hatch="xx")
    for (i1, i2) in ((0, 1), (5, 4)):
        v1, v2 = hexpts[i1], hexpts[i2]; mx, my = (v1[0] + v2[0]) / 2, (v1[1] + v2[1]) / 2
        nrm = np.array([mx - pc[0], my - pc[1]]); nrm /= np.hypot(*nrm)
        S.circ(mx - nrm[0] * 24, my - nrm[1] * 24, 28, fc="white", lw=2, z=4)
        S.solid_arrow([(mx + nrm[0] * 4, my + nrm[1] * 4), (mx + nrm[0] * 62, my + nrm[1] * 62)], w=12, head=20)
    for (i1, i2) in ((1, 2), (4, 3)):
        v1, v2 = hexpts[i1], hexpts[i2]; mx, my = (v1[0] + v2[0]) / 2, (v1[1] + v2[1]) / 2
        nrm = np.array([mx - pc[0], my - pc[1]]); nrm /= np.hypot(*nrm)
        S.circ(mx - nrm[0] * 18, my - nrm[1] * 18, 21, fc="white", lw=2, z=4)
        S.hollow_arrow([(mx + nrm[0] * 62, my + nrm[1] * 62), (mx + nrm[0] * 6, my + nrm[1] * 6)], w=11, head=18)
    S.callout(14, (pc[0] - 40, pc[1] - 2 * R + 70) if False else (pc[0] + 30, pc[1] - 215), (pc[0] + 10, pc[1] - 25))
    S.callout(28, (pc[0] - R - 100, pc[1] + 55), (pc[0] - R * 0.866 + 30, pc[1] + 10))
    S.callout(36, (pc[0] + 150, pc[1] + 180), (pc[0] + R * 0.45, pc[1] + R * 0.75 - 22))
    S.callout(38, (pc[0] - 150, pc[1] + 180), (pc[0] - R * 0.45 + 2, pc[1] + R * 0.75 - 18))
    S.callout(40, (pc[0] + R + 60, pc[1] - 60), (pc[0] + R * 0.866 - 8, pc[1] - 8))
    S.text(pc[0] - R - 95, pc[1] - 30, "FRONT", 12)
    S.text(pc[0] + R + 70, pc[1] + 30, "MIDDLE REAR", 12)
    S.text(pc[0] - R * 0.95, pc[1] - R * 0.866 - 70, "FRONT-RIGHT", 11)
    S.text(pc[0] - R * 0.95, pc[1] + R * 0.866 + 78, "FRONT-LEFT", 11)
    S.text(pc[0] + R * 0.95, pc[1] + R * 0.866 + 78, "REAR-LEFT", 11)
    S.text(pc[0] + R * 0.95, pc[1] - R * 0.866 - 70, "REAR-RIGHT", 11)
    return S
if __name__ == "__main__":
    S = make(); print(S.save("t1.png"))

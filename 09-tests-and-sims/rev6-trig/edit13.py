
s=open('fig3_extra.py').read()
s=s.replace('''    CL(116, (XB(40), HB_(98)), MB(3.0, 97.4))
    CL(118, (XB(40), HB_(89)), MB(3.5, 88.6))
    CL(120, (XB(40), HB_(72)), MB(5.5, 68.0))
    CL(140, (XB(40), HB_(80.5)), MB(1.2 + 4.2, 81.0))
    CL(142, (XB(-12), HB_(84)), MB(1.2, 79.6))
    CL(146, (XB(-12), HB_(70)), MB(0.6, 69.0))
    CL(148, (XB(-12), HB_(64)), MB(-3.0, 68.8))''', '''    CL(116, (XB(33), HB_(100.5)), MB(3.0, 97.4))
    CL(118, (XB(36), HB_(90.5)), MB(3.5, 88.6))
    CL(120, (XB(38), HB_(70.0)), MB(5.5, 68.0))
    CL(140, (XB(36), HB_(80.0)), MB(1.2 + 4.6, 78.6))
    CL(142, (XB(-13), HB_(86)), MB(1.2, 79.6))
    CL(146, (XB(-13), HB_(73)), MB(-0.4, 70.0))
    CL(148, (XB(-13), HB_(62.5)), MB(-3.0, 66.8))
    # ===== alternate reverse-C trigger, same reinforcement =====
    sa = 3.6; xa0 = 1078; ya0 = 236
    def MA(f, h):
        return (xa0 + sa * (f + 6.0), ya0 + sa * (h - 58.0))
    S.text(xa0 + 62, rowt - 26, "ALT. REVERSE-C", 12, weight="bold")
    S.text(xa0 + 62, rowt - 44, "TRIGGER (150)", 12, weight="bold")
    TG.draw_trigger(S, MA, "reverse", sc=sa)
    TG.draw_stop(S, MA, "reverse")
    S.callout(150, (xa0 + 112, ya0 + sa * 8.0), MA(8.6, 68.0))
    S.callout(140, (xa0 - 4, ya0 + sa * 27.0), MA(1.2 - 4.4, 80.4))
    S.callout(142, (xa0 + 112, ya0 + sa * 24.0), MA(1.2, 79.6))
    S.callout(146, (xa0 - 6, ya0 + sa * 12.0), MA(-0.6, 70.0))
    S.callout(148, (xa0 - 4, ya0 + sa * 2.0), MA(-3.0, 66.8))
    # ===== pin section: steel pin through both grip side walls =====
    xp0 = 1046; yp0 = 118; spn = 3.4
    S.text(xp0 + 62, 214, "PIN SECTION", 12, weight="bold")
    wall = 3.0; inner = 16.0
    # grip side walls
    S.rect(xp0, yp0, xp0 + spn * wall, yp0 + spn * 14.0, fc="white", lw=1.8, z=4, hatch="///")
    xr2 = xp0 + spn * (wall + inner)
    S.rect(xr2, yp0, xr2 + spn * wall, yp0 + spn * 14.0, fc="white", lw=1.8, z=4, hatch="///")
    # trigger hub between the walls
    S.rect(xp0 + spn * (wall + 1.0), yp0 + spn * 2.0, xr2 - spn * 1.0, yp0 + spn * 12.0, fc="white", lw=1.8, z=4.2)
    # pin through both walls, bosses at each wall
    py_ = yp0 + spn * 7.0
    S.rect(xp0 - spn * 1.6, py_ - spn * 1.5, xr2 + spn * wall + spn * 1.6, py_ + spn * 1.5, fc="white", lw=1.6, z=5)
    for bx0 in (xp0 - spn * 1.6, xr2 + spn * wall):
        S.rect(bx0, py_ - spn * 3.2, bx0 + spn * 1.6, py_ + spn * 3.2, fc="white", lw=1.6, z=5.1)
    S.line([(xp0 - spn * 3.0, py_), (xr2 + spn * (wall + 3.0), py_)], lw=0.8, ls=(0, (10, 3, 2, 3)), z=5.2)
    S.callout(144, (xp0 + 4, yp0 - 26), (xp0 - spn * 0.8, py_ + spn * 3.2))
    S.callout(144, (xr2 + spn * wall + 22, yp0 - 26), (xr2 + spn * wall + spn * 0.8, py_ - spn * 3.2))
    S.callout(142, (xp0 + 62, yp0 + spn * 14.0 + 22), (xp0 + spn * 11.0, py_ + spn * 1.5))''')
open('fig3_extra.py','w').write(s)

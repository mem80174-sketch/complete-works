
s=open('fig3_extra.py').read()
a=s.index('    # ===== alternate reverse-C trigger, same reinforcement =====')
b=s.index('    S.callout(142, (xp0 + 62, yp0 + spn * 14.0 + 22), (xp0 + spn * 11.0, py_ + spn * 1.5))')+len('    S.callout(142, (xp0 + 62, yp0 + spn * 14.0 + 22), (xp0 + spn * 11.0, py_ + spn * 1.5))')
new='''    # ===== alternate reverse-C trigger, same reinforcement (left margin) =====
    sa = 5.0; xa0 = 70; ya0 = 930
    def MA(f, h):
        return (xa0 + sa * (f + 6.0), ya0 + sa * (h - 58.0))
    S.text(xa0 + 95, ya0 + sa * 36.0 + 34, "DETAIL E", 14, weight="bold")
    S.text(xa0 + 95, ya0 + sa * 36.0 + 14, "ALT. REVERSE-C TRIGGER", 12, weight="bold")
    TG.draw_trigger(S, MA, "reverse", sc=sa)
    TG.draw_stop(S, MA, "reverse")
    S.callout(150, (xa0 + 196, ya0 + sa * 9.0), MA(8.8, 68.0))
    S.callout(140, (xa0 + 4, ya0 + sa * 27.5), MA(1.2 - 4.6, 80.6))
    S.callout(142, (xa0 + 150, ya0 + sa * 25.5), MA(1.2, 79.6))
    S.callout(146, (xa0 - 2, ya0 + sa * 12.0), MA(-0.4, 70.0))
    S.callout(148, (xa0 - 2, ya0 + sa * 3.0), MA(-3.0, 66.8))
    # ===== pin section: steel pin through both grip side walls =====
    xp0 = 62; yp0 = 640; spn = 5.0
    S.text(xp0 + 100, yp0 + spn * 14.0 + 58, "DETAIL F, PIN SECTION", 13, weight="bold")
    S.text(xp0 + 100, yp0 + spn * 14.0 + 38, "PIN THROUGH BOTH SIDE WALLS", 11.5)
    wall = 3.0; inner = 16.0
    S.rect(xp0, yp0, xp0 + spn * wall, yp0 + spn * 14.0, fc="white", lw=1.8, z=4, hatch="///")
    xr2 = xp0 + spn * (wall + inner)
    S.rect(xr2, yp0, xr2 + spn * wall, yp0 + spn * 14.0, fc="white", lw=1.8, z=4, hatch="///")
    S.rect(xp0 + spn * (wall + 1.0), yp0 + spn * 2.0, xr2 - spn * 1.0, yp0 + spn * 12.0, fc="white", lw=1.8, z=4.2)
    py_ = yp0 + spn * 7.0
    S.rect(xp0 - spn * 1.6, py_ - spn * 1.5, xr2 + spn * wall + spn * 1.6, py_ + spn * 1.5, fc="white", lw=1.6, z=5)
    for bx0 in (xp0 - spn * 1.6, xr2 + spn * wall):
        S.rect(bx0, py_ - spn * 3.2, bx0 + spn * 1.6, py_ + spn * 3.2, fc="white", lw=1.6, z=5.1)
    S.line([(xp0 - spn * 3.0, py_), (xr2 + spn * (wall + 3.0), py_)], lw=0.8, ls=(0, (10, 3, 2, 3)), z=5.2)
    S.callout(144, (xp0 - 2, yp0 - 30), (xp0 - spn * 0.8, py_ - spn * 3.2))
    S.callout(144, (xr2 + spn * wall + 16, yp0 - 30), (xr2 + spn * wall + spn * 0.8, py_ - spn * 3.2))
    S.callout(142, (xp0 + spn * 11.0, yp0 + spn * 14.0 + 16), (xp0 + spn * 11.0, py_ + spn * 1.5))
    S.callout(140, (xr2 + spn * wall + 30, yp0 + spn * 3.0), (xr2 - spn * 1.0, yp0 + spn * 3.0))'''
s=s[:a]+new+s[b:]
open('fig3_extra.py','w').write(s)

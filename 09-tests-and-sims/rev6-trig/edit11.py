
s=open('fig3_extra.py').read()
if 'import trig' not in s:
    s=s.replace('import ctrl as C', 'import ctrl as C\nimport trig as TG', 1)
a=s.index('    for hc, front_ly, prd_n in ((96.8, 19.682, 116), (88.2, 22.803, 118)):')
b=s.index('    S.text(XB(5), HB_(100), "FRONT", 13) if False else None')
new='''    def MB(f, h):
        return (XB(C.rf(h) + f), HB_(h))
    # bumpers curved down and back toward the handle, following the shoulder outline
    for hc, prd_n in ((97.4, 116), (88.6, 118)):
        TG.draw_bumper(S, MB, hc, 7.2 if prd_n == 116 else 8.6)
    # sturdy normal-C trigger: thick root/hub, steel pivot pin, rib, hard stop
    TG.draw_trigger(S, MB, "normal", sc=sb)
    TG.draw_stop(S, MB, "normal")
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
    CL(116, (XB(40), HB_(98)), MB(3.0, 97.4))
    CL(118, (XB(40), HB_(89)), MB(3.5, 88.6))
    CL(120, (XB(40), HB_(72)), MB(5.5, 68.0))
    CL(140, (XB(40), HB_(80.5)), MB(1.2 + 4.2, 81.0))
    CL(142, (XB(-12), HB_(84)), MB(1.2, 79.6))
    CL(146, (XB(-12), HB_(70)), MB(0.6, 69.0))
    CL(148, (XB(-12), HB_(64)), MB(-3.0, 68.8))
    S.text(XB(14), HB_(56.5), "NORMAL-C TRIGGER, REINFORCED", 12)
'''
s=s[:a]+new+s[b:]
open('fig3_extra.py','w').write(s)

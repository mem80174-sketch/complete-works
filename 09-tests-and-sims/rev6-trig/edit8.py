
s=open('fig3.py').read()
s=s.replace('import ctrl as C\n', 'import ctrl as C\nimport trig as TG\n', 1)
s=s.replace('for nm in ("bumper_1_top", "bumper_2_mid", "fs_btn_0", "fs_btn_1", "fs_btn_2"):', 'for nm in ("fs_btn_0", "fs_btn_1", "fs_btn_2"):')
a=s.index('    # trigger spine C-curve, bumpers, pads in side view')
b=s.index('    S.poly(trig_poly(side_proj), fc="white", lw=1.8, z=4)')+len('    S.poly(trig_poly(side_proj), fc="white", lw=1.8, z=4)')
new='''    # reinforced normal-C trigger, curved bumpers (side view)
    def MSP(f, h):
        cx_, cy_ = C.cl(h); p = C.gw(cx_, cy_ + C.rf(h) + f, h); return Ts_(p)
    for hc_, pr_ in ((96.8, 6.4), (88.2, 8.0)):
        TG.draw_bumper(S, MSP, hc_, pr_)
    TG.draw_trigger(S, MSP, "normal", sc=s)
    TG.draw_stop(S, MSP, "normal")'''
s=s[:a]+new+s[b:]
# front view bumpers and trigger
a=s.index('            # bumpers: (h_center, half_h, half_w, proud)')
b=s.index('            c = np.mean(pts, axis=0); S.text(c[0], c[1], str(21 if sg == 1 else 22), 10, weight="bold")')+len('            c = np.mean(pts, axis=0); S.text(c[0], c[1], str(21 if sg == 1 else 22), 10, weight="bold")')
new='''            # bumpers: curved down and back toward the handle, following the shoulder (front view shows rounded ends)
            for (hc, hh_, ww, prd, num) in ((96.8, 2.9, 6.8, 2.4, 23), (88.2, 2.9, 7.4, 6.6, 25)):
                pts = []
                for lx in np.linspace(-ww, ww, 14):
                    pts.append(T(grip_front_pts(lx, hc + hh_ - 0.9 * (lx / ww) ** 2, prd)))
                for lx in np.linspace(ww, -ww, 14):
                    pts.append(T(grip_front_pts(lx, hc - hh_ - 1.6 * (1 - (lx / ww) ** 2) - 0.4, prd)))
                # rounded lower corners curling down
                S.poly(pts, fc="white", lw=1.8, z=4)
                c = np.mean(pts, axis=0); S.text(c[0], c[1] + 2, str(num + (0 if sg == 1 else 1)), 10, weight="bold")
            # trigger: sturdy normal-C, thick root at top, lower edge curved down and back
            pts = [T(grip_front_pts(lx, hh, 9.0)) for lx, hh in ((-6, 64.0), (6, 64.0))]
            pts += [T(grip_front_pts(lx, 63.2 - 1.8 * (1 - (lx / 6.0) ** 2), 9.0)) for lx in np.linspace(6, -6, 12)]
            pts = [T(grip_front_pts(-6, 64.0, 9.0)), T(grip_front_pts(6, 64.0, 9.0)), T(grip_front_pts(6, 83.0, 9.0))]
            pts += [T(grip_front_pts(lx, 84.2 - 1.2 * (lx / 6.0) ** 2, 9.0)) for lx in np.linspace(6, -6, 10)]
            pts += [T(grip_front_pts(-6, 83.0, 9.0))]
            pts += [T(grip_front_pts(lx, 62.6 - 1.6 * (1 - (lx / 6.0) ** 2), 9.0)) for lx in np.linspace(-6, 6, 12)]
            S.poly(pts, fc="white", lw=1.8, z=4)
            # steel pivot pin through both grip side walls, with a boss at each wall (hidden, dashed)
            hw_ = C.hw(83.2)
            pL = T(grip_front_pts(-hw_ - 1.2, 83.2, 1.2)); pR = T(grip_front_pts(hw_ + 1.2, 83.2, 1.2))
            S.line([pL, pR], lw=1.2, ls=(0, (5, 3)), z=4.6)
            for sgn in (-1, 1):
                for dd in (-1.5, 1.5):
                    q0 = T(grip_front_pts(sgn * hw_ + dd, 83.2 - 3.5, 1.2)); q1 = T(grip_front_pts(sgn * hw_ + dd, 83.2 + 3.5, 1.2))
                    S.line([q0, q1], lw=1.1, ls=(0, (4, 3)), z=4.6)
            c = np.mean(pts, axis=0); S.text(c[0], c[1], str(21 if sg == 1 else 22), 10, weight="bold")'''
s=s[:a]+new+s[b:]
open('fig3.py','w').write(s)

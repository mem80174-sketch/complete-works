from lib import *
import ctrl as C
import trig as TG
import json as _json, os as _os
SIL = _json.load(open(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "rev7_silhouettes.json")))
ZM_B = SIL["mn"][2]
def sil_part(name, side, view):
    return [tuple(p) for p in SIL["parts"]["%s|%s" % (name, side)][view]]
def sil_union(names, side, view):
    pts = []
    for n in names:
        pts += sil_part(n, side, view)
    return C.hull(pts)
BODY = ["grip_head_body", "ring_rim", "ring_floor"]
s = 2.8
ZM = C.ZMIN
def zf(p): return p[2] - ZM
FLOOR_Z = lambda z: z - ZM
def mirror(pts): return [(-x, y) for x, y in pts]
def arc(S, c, r, a0, a1, lw=1.6):
    t = np.radians(np.linspace(a0, a1, 30)); S.line([(c[0] + r * math.cos(u), c[1] + r * math.sin(u)) for u in t], lw=lw, z=5)
def grip_front_pts(lx, h, off):  # point on front surface + off
    cx, cy = C.cl(h); return C.gw(cx + lx, cy + C.rf(h) + off, h)
def make():
    S = Sheet(3, "CONTROLLER MORPH, ORTHOGRAPHIC VIEWS, SPLIT HALVES AND UNIFIED", 3)
    # ---------- helpers for projection ----------
    bridge_x = C.C_at(82.0)[0]            # grip axis x at bridge station
    def front_pts(i=0): return None
    def half_front(xc, yb, sg, split_shift=0.0):
        """draw one half in front view (sg=+1 right,-1 left). returns transform"""
        def T(p): return (xc + sg * s * (p[0] + split_shift), yb + s * (p[2] - ZM))
        g = [T(p) for p in [q for q in []]]
        side = "R" if sg == 1 else "L"
        body = [(xc + s * (x + sg * split_shift), yb + s * (z - ZM_B)) for x, z in sil_union(BODY, side, "front")]
        return T, [body]
    # ============ FRONT VIEWS ============
    def front_view(xc, yb, shift, split):
        polys = []; Ts = {}
        for sg in (1, -1):
            T, pl = half_front(xc, yb, sg, shift); polys += pl; Ts[sg] = T
        # bridge
        bx = (bridge_x + shift)
        zb0, zb1 = 67.15, 86.15
        if not split:
            bpoly = [(xc - s * bx, yb + s * zb0), (xc + s * bx, yb + s * zb0), (xc + s * bx, yb + s * (zb1 + 5.7)), (xc + s * bx * 0.55, yb + s * zb1), (xc - s * bx * 0.55, yb + s * zb1), (xc - s * bx, yb + s * (zb1 + 5.7))]
            polys.append(bpoly)
        else:
            for sg in (1, -1):
                bpoly = [(xc + sg * s * 2.0, yb + s * zb0), (xc + sg * s * bx, yb + s * zb0), (xc + sg * s * bx, yb + s * (zb1 + 5.7)), (xc + sg * s * bx * 0.55, yb + s * zb1), (xc + sg * s * 2.0, yb + s * zb1)]
                polys.append(bpoly)
        S.silhouette(polys, lw=2.4, z=2)
        if not split: S.line([(xc, yb + s * 67.15), (xc, yb + s * 86.15)], lw=1.4, ls=(0, (6, 3)), z=3)
        # grip axis line, forward controls for each half
        for sg in (1, -1):
            T = Ts[sg]
            # frontstrap pads
            for k, h in enumerate(C.FS_H):
                cx_, cy_ = C.cl(h)
                pts = []
                for lx, hh in ((-8.4, h - 6.2), (8.4, h - 6.2), (8.4, h + 6.2), (-8.4, h + 6.2)):
                    pts.append(T(grip_front_pts(lx, hh, 1.8)))
                S.poly(pts, fc="white", lw=1.5, z=4)
                c = np.mean(pts, axis=0)
                num = (27 + k) if sg == 1 else (30 + k)
                S.text(c[0], c[1], "B" + str(num), 9, weight="bold", bg=False)
            # bumpers: curved down and back toward the handle, following the shoulder (front view shows rounded ends)
            for (hc, hh_, ww, prd, num) in ((96.8, 2.9, 6.8, 2.4, 23), (88.2, 2.9, 7.4, 6.6, 25)):
                pts = []
                for lx in np.linspace(-ww, ww, 14):
                    pts.append(T(grip_front_pts(lx, hc + hh_ - 0.9 * (lx / ww) ** 2, prd)))
                for lx in np.linspace(ww, -ww, 14):
                    pts.append(T(grip_front_pts(lx, hc - hh_ - 1.6 * (1 - (lx / ww) ** 2) - 0.4, prd)))
                # rounded lower corners curling down
                S.poly(pts, fc="white", lw=1.8, z=4)
                c = np.mean(pts, axis=0); S.text(c[0], c[1] + 2, "B" + str(num + (0 if sg == 1 else 1)), 8.5, weight="bold")
            # trigger: sturdy normal-C, thick root at top, lower edge curved down and back
            pts = [T(grip_front_pts(lx, hh, 9.0)) for lx, hh in ((-6, 64.0), (6, 64.0))]
            pts += [T(grip_front_pts(lx, 63.2 - 1.8 * (1 - (lx / 6.0) ** 2), 9.0)) for lx in np.linspace(6, -6, 12)]
            pts = [T(grip_front_pts(-6, 64.0, 9.0)), T(grip_front_pts(6, 64.0, 9.0)), T(grip_front_pts(6, 83.0, 9.0))]
            pts += [T(grip_front_pts(lx, 84.2 - 1.2 * (lx / 6.0) ** 2, 9.0)) for lx in np.linspace(6, -6, 10)]
            pts += [T(grip_front_pts(-6, 83.0, 9.0))]
            pts += [T(grip_front_pts(lx, 62.6 - 1.6 * (1 - (lx / 6.0) ** 2), 9.0)) for lx in np.linspace(-6, 6, 12)]
            S.poly(pts, fc="white", lw=1.8, z=4)
            c = np.mean(pts, axis=0); S.text(c[0], c[1], "B" + str(21 if sg == 1 else 22), 9, weight="bold")
        return Ts
    # --- unified front
    xcU, yb = 700, 1010
    TsU = front_view(xcU, yb, 0.0, False)
    xcS = 1540; SH = 16.0
    TsS = front_view(xcS, yb, SH, True)
    S.text(xcU, 905, "FRONT VIEW, UNIFIED", 17, weight="bold")
    S.text(xcS, 905, "FRONT VIEW, SPLIT HALVES", 17, weight="bold")
    # dims unified
    W = 232.6; Hh = 124.2
    S.dim((xcU - s * W / 2, yb - 36), (xcU + s * W / 2, yb - 36), "232.6 mm", ext=[[(xcU - s * W / 2, yb + 4), (xcU - s * W / 2, yb - 44)], [(xcU + s * W / 2, yb + 4), (xcU + s * W / 2, yb - 44)]], size=14)
    xl = xcU - s * 116.5 - 44
    S.dim((xl, yb), (xl, yb + s * Hh), "", ext=[[(xcU - s * 116.5 + 4, yb), (xl - 10, yb)], [(xcU - s * 78, yb + s * Hh), (xl - 10, yb + s * Hh)]], size=14)
    S.text(xl - 18, yb + s * Hh / 2, "124.2 mm", 14, rot=90, bg=True)
    # clearance under bridge
    S.dim((xcU, yb), (xcU, yb + s * 67.15), "", ah=9)
    S.text(xcU, yb + s * 33, "67.15 mm", 13, rot=90, bg=True)
    # butt spacing
    S.dim((xcU - s * 102.91, yb - 70), (xcU + s * 102.91, yb - 70), "GRIP BUTT SPACING 205.83 mm", ext=[[(xcU - s * 102.91, yb - 2), (xcU - s * 102.91, yb - 78)], [(xcU + s * 102.91, yb - 2), (xcU + s * 102.91, yb - 78)]], size=14)
    # stick spacing 86.0
    ytop = yb + s * Hh
    S.dim((xcU - s * 43, ytop + 38), (xcU + s * 43, ytop + 38), "STICK SPACING 86.0 mm", ext=[[(xcU - s * 43, ytop - 40), (xcU - s * 43, ytop + 46)], [(xcU + s * 43, ytop - 40), (xcU + s * 43, ytop + 46)]], size=14)
    # bridge span dim
    S.dim((xcU - s * bridge_x, yb + s * 112), (xcU + s * bridge_x, yb + s * 112), "", ext=[]) if False else None
    # split arrows
    S.hollow_arrow([(xcS - 8, yb + s * 40), (xcS - s * 36, yb + s * 40)], w=10, head=18) if False else None
    S.text(xcS, yb + s * 80, "", 10)
    # ============ SIDE VIEW ============
    xs0, ys0 = 2185, 1010  # y=0 -> xs0
    def Ts_(p): return (xs0 + s * p[1], ys0 + s * (p[2] - ZM))
    sg_poly = [(xs0 + s * y, ys0 + s * (z - ZM_B)) for y, z in sil_union(BODY, "R", "side")]
    S.silhouette([sg_poly], lw=2.4, z=2)
    # trigger, bumpers and frontstrap buttons from the Rev 7 mesh (side outlines)
    for nm in ("fs_btn_0", "fs_btn_1", "fs_btn_2"):
        S.poly([(xs0 + s * y, ys0 + s * (z - ZM_B)) for y, z in sil_part(nm, "R", "side")], fc="white", lw=1.8, z=4)
    # side depth 93.5 mm (Rev 7 overall bbox depth_y)
    # bridge hidden outline (dashed)
    byc = C.C_at(82.0)[1] + 4.0
    S.rect(xs0 + s * (byc - 10.5), ys0 + s * 67.15, xs0 + s * (byc + 10.5), ys0 + s * 86.15, fc="none", lw=1.4, ls=(0, (6, 4)), z=4)
    # stick: Rev 7 mesh outlines (Christmas-tree stick flaring into its skirt collar)
    for nm, lw_ in (("tree_skirt_collar", 1.4), ("f16_christmas_tree_stick", 1.6)):
        S.poly([(xs0 + s * y, ys0 + s * (z - ZM_B)) for y, z in sil_part(nm, "R", "side")], fc="white", lw=lw_, z=5.2)
    def FS(y_, z_): p = C.F(0.0, y_, z_); return Ts_(p)
    if False:
     TIERS = [(18.4, 7.6, 9.0), (16.2, 9.0, 10.3), (14.0, 10.3, 11.5), (11.8, 11.5, 12.6), (9.6, 12.6, 13.6)]
    # face line
    # reinforced normal-C trigger, curved bumpers (side view)
    def MSP(f, h):
        cx_, cy_ = C.cl(h); p = C.gw(cx_, cy_ + C.rf(h) + f, h); return Ts_(p)
    for hc_, pr_ in ((97.4, 7.2), (88.6, 8.6)):
        TG.draw_bumper(S, MSP, hc_, pr_)
    TG.draw_trigger(S, MSP, "normal", sc=s)
    TG.draw_stop(S, MSP, "normal")
    def side_proj(h, off):
        cx_, cy_ = C.cl(h); p = C.gw(cx_, cy_ + C.rf(h) + off, h); return Ts_(p)
    ymin_, ymax_ = SIL["mn"][1], SIL["mx"][1]
    yd_ = ys0 - 36
    S.dim((xs0 + s * ymin_, yd_), (xs0 + s * ymax_, yd_), "DEPTH 93.5 mm", ext=[[(xs0 + s * ymin_, ys0 - 4), (xs0 + s * ymin_, yd_ - 10)], [(xs0 + s * ymax_, ys0 + 2), (xs0 + s * ymax_, yd_ - 10)]], size=14)
    S.text(xs0 - s * 8, 905, "SIDE VIEW", 17, weight="bold")
    S.text(xs0 - s * 8, 875, "(FRONT TO RIGHT)", 13)
    # rake angle, axis
    pb = Ts_(C.C_at(0.0)); pt = Ts_(C.C_at(100.0))
    S.line([pb, pt], lw=1.2, ls=(0, (14, 5, 2, 5)), z=5)
    S.line([pb, (pb[0], pb[1] + 330)], lw=1.2, ls=(0, (14, 5, 2, 5)), z=5)
    arc(S, pb, 150, 90 - 19 + 0.0, 90.0) if False else None
    # ============ TOP VIEWS ============
    yt = 700
    def top_view(xc, shift, split):
        polys = []
        for sg in (1, -1):
            side = "R" if sg == 1 else "L"
            g = [(xc + s * (x + sg * shift), yt + s * y) for x, y in sil_union(BODY, side, "top")]
            polys += [g]
        # bridge: bow forward 9.0, depth 21, forward offset 4.0
        by_ = C.C_at(82.0)[1] + 4.0
        bx = bridge_x + shift
        def bridge_pts(x0, x1):
            xs = np.linspace(x0, x1, 25); u = lambda x: 9.0 * (1 - (x / bx) ** 2)
            fr = [(xc + s * x, yt + s * (by_ + 10.5 + max(0, u(x)))) for x in xs]
            bk = [(xc + s * x, yt + s * (by_ - 10.5 + max(0, u(x)))) for x in xs]
            return fr + bk[::-1]
        if not split: polys.append(bridge_pts(-bx, bx))
        else:
            polys.append([(xc + sg * s * x[0] if False else x) for x in bridge_pts(2.0, bx)] if False else bridge_pts(2.0, bx)); polys.append(bridge_pts(-bx, -2.0))
        S.silhouette(polys, lw=2.4, z=2)
        if not split: S.line([(xc, yt + s * (C.C_at(82.0)[1] + 4.0 - 10.5)), (xc, yt + s * (C.C_at(82.0)[1] + 4.0 + 19.5))], lw=1.4, ls=(0, (6, 3)), z=3)
        res = {}
        for sg in (1, -1):
            # face frame mapping
            def FT(x, y, sg=sg): p = C.F(x, y, 0.0); return (xc + sg * s * (p[0] + shift), yt + s * p[1])
            # outline of face
            S.poly([FT(34.5 * math.cos(t), 42 * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 60)], fc="white", lw=1.6, z=3)
            S.poly([FT(31.9 * math.cos(t), 31.9 * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 60)], fc="white", lw=1.4, z=3.1)
            # eight wedges
            for j in range(8):
                a0 = 90 - 45 * j - 22.5 + 2.0; a1 = 90 - 45 * j + 22.5 - 2.0
                pts = [FT(17.5 * math.cos(math.radians(a0 + (a1 - a0) * k / 6.0)), 17.5 * math.sin(math.radians(a0 + (a1 - a0) * k / 6.0))) for k in range(7)] + \
                      [FT(28.5 * math.cos(math.radians(a1 - (a1 - a0) * k / 6.0)), 28.5 * math.sin(math.radians(a1 - (a1 - a0) * k / 6.0))) for k in range(7)]
                S.poly(pts, fc="white", lw=1.5, z=4)
                am = math.radians(90 - 45 * j); c = FT(23.0 * math.cos(am), 23.0 * math.sin(am))
                S.text(c[0], c[1], "B" + str((1 + j) if sg == 1 else (9 + j)), 8, weight="bold")
            S.poly([FT(17.5 * math.cos(t), 17.5 * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 40)], fc="white", lw=1.4, z=4)
            # stick: crown + skirt rings
            S.poly([FT(12.2 * math.cos(t), 12.2 * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 40)], fc="white", lw=1.4, z=4.2)
            S.poly([FT(9.2 * math.cos(t), 9.2 * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 40)], fc="white", lw=1.4, z=4.3)
            S.poly([FT(4.8 * math.cos(t), 4.8 * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 40)], fc="white", lw=1.4, z=4.4)
            # utility hexes
            for k, ux in enumerate((-8.5, 8.5)):
                pts = [FT(ux + 3.75 * 1.1547 * math.cos(math.radians(60 * q)), -38.5 + 3.75 * 1.1547 * math.sin(math.radians(60 * q))) for q in range(6)]
                S.poly(pts, fc="white", lw=1.4, z=4)
                c = FT(ux, -38.5); S.text(c[0], c[1], "B" + str((17 + k) if sg == 1 else (19 + k)), 6.5, weight="bold")
            res[sg] = FT
        # rail seam
        return res
    topU = top_view(xcU, 0.0, False)
    topS = top_view(xcS, SH, True)
    S.text(xcU, 480, "TOP VIEW, UNIFIED", 17, weight="bold")
    S.text(xcS, 480, "TOP VIEW, SPLIT HALVES", 17, weight="bold")
    # split-direction arrows (top view)
    S.hollow_arrow([(xcS - 10, yt + 60), (xcS - 70, yt + 60)], w=10, head=16)
    S.hollow_arrow([(xcS + 10, yt + 60), (xcS + 70, yt + 60)], w=10, head=16)
    import fig3_extra
    fig3_extra.EXTRA(S, locals())
    return S, locals()


if __name__ == "__main__":
    S, L = make(); print(S.save("t3.png"))

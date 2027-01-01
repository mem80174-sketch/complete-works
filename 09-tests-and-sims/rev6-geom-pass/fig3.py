from lib import *
import ctrl as C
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
        grip = [(xc + sg * s * (x + split_shift), yb + s * (z - ZM)) for x, z in C.edge_poly(0, 2)]
        head = [(xc + sg * s * (x + split_shift), yb + s * (z - ZM)) for x, z in C.hull(C.flat(C.HEAD_PTS, 0, 2))]
        return T, [grip, head]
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
                S.text(c[0], c[1], str(num), 10, weight="bold", bg=False)
            # bumpers: (h_center, half_h, half_w, proud)
            for (hc, hh_, ww, prd, num) in ((96.8, 2.9, 6.8, 2.4, 23), (88.2, 2.9, 7.4, 6.6, 25)):
                pts = [T(grip_front_pts(lx, hh, prd)) for lx, hh in ((-ww, hc - hh_), (ww, hc - hh_), (ww, hc + hh_), (-ww, hc + hh_))]
                S.poly(pts, fc="white", lw=1.8, z=4)
                c = np.mean(pts, axis=0); S.text(c[0], c[1], str(num + (0 if sg == 1 else 1)), 10, weight="bold")
            # trigger
            pts = [T(grip_front_pts(lx, hh, 9.0)) for lx, hh in ((-6, 64.0), (6, 64.0), (6, 83.0), (-6, 83.0))]
            S.poly(pts, fc="white", lw=1.8, z=4)
            c = np.mean(pts, axis=0); S.text(c[0], c[1], str(21 if sg == 1 else 22), 10, weight="bold")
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
    sg_poly = [(xs0 + s * y, ys0 + s * (z - ZM)) for y, z in C.edge_poly(1, 2)]
    hd_poly = [(xs0 + s * y, ys0 + s * (z - ZM)) for y, z in C.hull(C.flat(C.HEAD_PTS, 1, 2))]
    S.silhouette([sg_poly, hd_poly], lw=2.4, z=2)
    # bridge hidden outline (dashed)
    byc = C.C_at(82.0)[1] + 4.0
    S.rect(xs0 + s * (byc - 10.5), ys0 + s * 67.15, xs0 + s * (byc + 10.5), ys0 + s * 86.15, fc="none", lw=1.4, ls=(0, (6, 4)), z=4)
    # stick (tiers along face normal)
    TIERS = [(18.4, 7.6, 9.0), (16.2, 9.0, 10.3), (14.0, 10.3, 11.5), (11.8, 11.5, 12.6), (9.6, 12.6, 13.6)]
    def FS(y_, z_): p = C.F(0.0, y_, z_); return Ts_(p)
    S.poly([FS(-5.5, -5.0), FS(5.5, -5.0), FS(5.5, 7.6), FS(-5.5, 7.6)], fc="white", lw=1.6, z=5)
    for d, z0, z1 in TIERS:
        S.poly([FS(-d / 2, z0), FS(d / 2, z0), FS(d / 2 - 0.9, z1), FS(-d / 2 + 0.9, z1)], fc="white", lw=1.6, z=5.2)
    S.poly([FS(-12.2, 6.4), FS(12.2, 6.4), FS(12.2, 7.6), FS(-12.2, 7.6)], fc="white", lw=1.6, z=5.3)
    # face line
    S.line([FS(-34, 0.0), FS(-12.2, 0.0)], lw=2.0, z=5); S.line([FS(12.2, 0.0), FS(34, 0.0)], lw=2.0, z=5)
    # trigger spine C-curve, bumpers, pads in side view
    CP = [(83.0, -6.0), (80.4, -2.2), (79.0, 3.2), (76.2, 6.8), (73.0, 8.8), (69.6, 9.3), (66.8, 8.4), (65.0, 6.8), (64.0, 5.8)]
    def cr(p0, p1, p2, p3, t):
        return tuple(0.5 * ((2 * p1[i]) + (-p0[i] + p2[i]) * t + (2 * p0[i] - 5 * p1[i] + 4 * p2[i] - p3[i]) * t * t + (-p0[i] + 3 * p1[i] - 3 * p2[i] + p3[i]) * t ** 3) for i in range(2))
    spine = []
    for k in range(1, len(CP) - 2):
        for t in range(14): spine.append(cr(CP[k - 1], CP[k], CP[k + 1], CP[k + 2], t / 14.0))
    spine.append(CP[-2])
    def trig_poly(proj, th=3.0):
        fr, bk = [], []
        for h, off in spine:
            fr.append(proj(h, off + th)); bk.append(proj(h, off - th))
        return fr + bk[::-1]
    def side_proj(h, off):
        cx_, cy_ = C.cl(h); p = C.gw(cx_, cy_ + C.rf(h) + off, h); return Ts_(p)
    S.poly(trig_poly(side_proj), fc="white", lw=1.8, z=4)
    for (hc, hh_, prd) in ((96.8, 2.9, 2.4), (88.2, 2.9, 6.6)):
        pts = [side_proj(hh, prd) for hh in (hc - hh_, hc + hh_)] + [side_proj(hh, -0.5) for hh in (hc + hh_, hc - hh_)]
        S.poly(pts, fc="white", lw=1.8, z=4)
    for h in C.FS_H:
        pts = [side_proj(hh, 1.8) for hh in (h - 6.2, h + 6.2)] + [side_proj(hh, 0.0) for hh in (h + 6.2, h - 6.2)]
        S.poly(pts, fc="white", lw=1.6, z=4)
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
            g = [(xc + sg * s * (p[0] + shift), yt + s * p[1]) for p in C.hull([(q[0], q[1]) for r in C.RINGS.values() for q in r])]
            hd = [(xc + sg * s * (p[0] + shift), yt + s * p[1]) for p in C.hull(C.flat(C.HEAD_PTS, 0, 1))]
            polys += [g, hd]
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
                S.text(c[0], c[1], str((1 + j) if sg == 1 else (9 + j)), 9, weight="bold")
            S.poly([FT(17.5 * math.cos(t), 17.5 * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 40)], fc="white", lw=1.4, z=4)
            # stick: crown + skirt rings
            S.poly([FT(12.2 * math.cos(t), 12.2 * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 40)], fc="white", lw=1.4, z=4.2)
            S.poly([FT(9.2 * math.cos(t), 9.2 * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 40)], fc="white", lw=1.4, z=4.3)
            S.poly([FT(4.8 * math.cos(t), 4.8 * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 40)], fc="white", lw=1.4, z=4.4)
            # utility hexes
            for k, ux in enumerate((-8.5, 8.5)):
                pts = [FT(ux + 3.75 * 1.1547 * math.cos(math.radians(60 * q)), -38.5 + 3.75 * 1.1547 * math.sin(math.radians(60 * q))) for q in range(6)]
                S.poly(pts, fc="white", lw=1.4, z=4)
                c = FT(ux, -38.5); S.text(c[0], c[1], str((17 + k) if sg == 1 else (19 + k)), 8, weight="bold")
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

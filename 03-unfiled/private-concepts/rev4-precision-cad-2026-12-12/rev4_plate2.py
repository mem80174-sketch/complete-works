import math, json, sys
sys.path.insert(0, "/workspace/legal/private-concepts/rev4-precision-cad-2026-12-12")
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Rectangle, Circle, Ellipse, FancyArrowPatch, Arc, Wedge
import ctrl_geom as G
from rev4_plates import dim_h, dim_v, title_block, INK, DIM, RED, GRN, GRY, V, OUT
C = V["controller"]; SZ = C["grip_sizing"]; PC = C["pointer_cascade"]
GOLD, GREEN, BLUE, PURPLE = "#D4AF37", "#4E8C57", "#1D63DC", "#7B2CBF"
PLAT, NICK = "#c9ced4", "#a89f90"

def ell_poly(a, b, n=120, cx=0, cy=0):
    t = np.linspace(0, 2 * math.pi, n)
    return np.c_[cx + a * np.sin(t), cy + b * np.cos(t)]
def proj(p, i, j): return (p[i], p[j])

def plate2():
    fig = plt.figure(figsize=(26, 16), dpi=100, facecolor="white")
    title_block(fig, "REV 4 PLATE 2  |  Inverted-V (^) Handle-Grip Morph Controller, dimensioned orthographic sheet",
        "32 dedicated buttons, rigid non-clickable thumbsticks, Small bare core + snap-on Medium/Large grip clips + thin/standard swap panels. Millimetres unless noted.",
        "Tags: [PUBLISHED] locked spec  [DERIVED] computed  [MODELED] sim/biomech output  [ASSUMED] design pick (fore-aft depth 34.0, clip walls, loads, pod housing 34.5, bridge arch).  Private concept, not a filing.")
    gs = fig.add_gridspec(2, 3, left=0.03, right=0.985, top=0.935, bottom=0.04, hspace=0.12, wspace=0.07, width_ratios=[1.0, 1.0, 1.0])
    # ============ A. front elevation ============
    ax = fig.add_subplot(gs[0, 0]); ax.set_aspect("equal"); ax.axis("off")
    ax.set_title("A. FRONT VIEW (elevation, x-z): inverted-V arch, open center bay", loc="left", fontsize=11, fontweight="bold")
    for s_ in (1, -1):
        ws = np.linspace(G.W_TOP, G.W_BOT, 40)
        outer = [G.surf_pt(s_, w, 90, "M")[0] for w in ws]; inner = [G.surf_pt(s_, w, -90, "M")[0] for w in ws]
        ax.add_patch(Polygon([proj(p, 0, 2) for p in outer + inner[::-1]], closed=True, fc="#d7dade", ec=INK, lw=1.5))
        outer0 = [G.surf_pt(s_, w, 90, "S")[0] for w in ws]; inner0 = [G.surf_pt(s_, w, -90, "S")[0] for w in ws]
        ax.add_patch(Polygon([proj(p, 0, 2) for p in outer0 + inner0[::-1]], closed=True, fc="none", ec="#555", lw=0.8, ls="--"))
        o, ex, ey, n = G.pod_frame(s_)
        for rr, fc, ec, lw in ((34.5, "#b9bec4", INK, 1.3), (G.C["rim_out"], "#6b7078", "#333", 0.8), (G.C["ring_out"], "#2a2e36", "#222", 0.6)):
            pts = [tuple(np.array(o) + rr * (math.cos(t) * np.array(ex) + math.sin(t) * np.array(ey))) for t in np.linspace(0, 2 * math.pi, 90)]
            ax.add_patch(Polygon([proj(p, 0, 2) for p in pts], closed=True, fc=fc, ec=ec, lw=lw))
        ax.plot([o[0], o[0] + 14 * n[0]], [o[2], o[2] + 14 * n[2]], color=RED, lw=1.0)
        # trigger + bumper
        t, r, d = G.cluster_frame(s_)
        for ctr, (lt, lr, ld), col in ((G.trig_center(s_), (26, 10, 26), PLAT), (G.bump_center(s_), (36, 9, 8), PLAT)):
            cs = []
            for a_, b_, c_ in ((1, 1, 1), (1, 1, -1), (-1, 1, 1), (-1, 1, -1), (1, -1, 1), (1, -1, -1), (-1, -1, 1), (-1, -1, -1)):
                p = np.array(ctr) + a_ * lt / 2 * np.array(t) + b_ * lr / 2 * np.array(r) + c_ * ld / 2 * np.array(d)
                cs.append((p[0], p[2]))
            from scipy.spatial import ConvexHull
            h = ConvexHull(np.array(cs)); ax.add_patch(Polygon(np.array(cs)[h.vertices], closed=True, fc=col, ec=INK, lw=1.0, alpha=0.9))
    # bridge
    xs = np.linspace(-G.STICK_X, G.STICK_X, 60)
    top = [(x, G.bridge_z(x) + 4) for x in xs]; bot = [(x, G.bridge_z(x) - 4) for x in xs]
    ax.add_patch(Polygon(top + bot[::-1], closed=True, fc="#9aa0a7", ec=INK, lw=1.3))
    # dims
    dim_h(ax, -G.STICK_X, G.STICK_X, 52, "stick spacing 80.0", off=2)
    ax.plot([-G.STICK_X] * 2, [0, 52], color=DIM, lw=0.4); ax.plot([G.STICK_X] * 2, [0, 52], color=DIM, lw=0.4)
    zc = -45.0; xc = G.STICK_X + 45.0 * math.tan(G.PHI)
    dim_h(ax, -xc, xc, zc, "grip c/c 100.0 at 45.0 below sticks", off=2)
    ax.plot([-xc, -xc], [zc - 4, zc + 4], color=DIM, lw=0.6); ax.plot([xc, xc], [zc - 4, zc + 4], color=DIM, lw=0.6)
    zb = -66.0
    ws = np.linspace(G.W_TOP, G.W_BOT, 600)
    inner = [G.surf_pt(1, w, -90, "M")[0] for w in ws]
    i_ = int(np.argmin([abs(p[2] - zb) for p in inner])); xin = inner[i_][0]
    dim_h(ax, -xin, xin, zb, "open bay clear %.3f at z -66 (Medium clip)" % (2 * xin), off=-9, fs=8)
    ax.text(0, -92, "OPEN CENTER CAVITY (Morph screen bay)", ha="center", va="center", fontsize=9, color=GRN, fontweight="bold")
    ax.text(0, -16, "slim removable arch bridge", ha="center", fontsize=8, bbox=dict(fc="white", ec="none", pad=0.6))
    ax.add_patch(Arc((G.STICK_X, 0), 120, 120, theta1=-90, theta2=-90 + math.degrees(G.PHI), color=DIM, lw=1.2))
    ax.plot([G.STICK_X, G.STICK_X], [0, -75], color=DIM, lw=0.6, ls=":")
    ax.text(G.STICK_X + 30, -40, "12.5288 deg\narch turn per side", color=DIM, fontsize=8.5)
    ax.text(0, 66, "pods: 25.0 deg inward V-cant, 0.0 roll [PUBLISHED locked]", ha="center", fontsize=8)
    ax.set_xlim(-130, 150); ax.set_ylim(-125, 78)
    ax.plot([-120, -70], [-118, -118], color=INK, lw=2); ax.text(-95, -121, "50 mm", ha="center", va="top", fontsize=8)
    # ============ B. face plan with rings ============
    ax = fig.add_subplot(gs[0, 1]); ax.set_aspect("equal"); ax.axis("off")
    ax.set_title("B. FRONT VIEW (face plan): mirrored 8-button rings, utility buttons", loc="left", fontsize=11, fontweight="bold")
    PRIM = {"R": {1: 202.5, 2: 112.5, 3: 22.5, 4: 292.5}, "L": {1: 337.5, 2: 67.5, 3: 157.5, 4: 247.5}}
    cols = {1: GOLD, 2: GREEN, 3: BLUE, 4: PURPLE}
    for side, cx in (("L", -G.STICK_X), ("R", G.STICK_X)):
        ax.add_patch(Circle((cx, 0), 34.5, fc="#2b2e34", ec=INK, lw=1.4))
        prim = {v_: k for k, v_ in PRIM[side].items()}
        for j in range(8):
            a0_, a1_ = 45.0 * j, 45.0 * (j + 1); ac = (a0_ + a1_) / 2
            pri = ac in prim
            ax.add_patch(Wedge((cx, 0), 29.75, a0_ + 0.5, a1_ - 0.5, width=29.75 - 17.75, fc="#3a3f48" if pri else "#23262c", ec="#101113", lw=0.8))
            if pri:
                k = prim[ac]; rc = 23.75; gx, gy = cx + rc * math.cos(math.radians(ac)), rc * math.sin(math.radians(ac))
                if k == 1:
                    R_ = 4.3; ax.add_patch(Polygon([(gx + R_ * math.cos(math.radians(60 * i)), gy + R_ * math.sin(math.radians(60 * i))) for i in range(6)], closed=True, fc="none", ec=GOLD, lw=2.2))
                elif k == 2:
                    R_ = 4.6; ax.add_patch(Polygon([(gx + R_ * math.cos(math.radians(90 + 90 * i)), gy + R_ * math.sin(math.radians(90 + 90 * i))) for i in range(4)], closed=True, fc="none", ec=GREEN, lw=2.2))
                elif k == 3: ax.add_patch(Rectangle((gx - 1.2, gy - 4), 2.4, 8, fc=BLUE, ec="none"))
                else: ax.add_patch(Circle((gx, gy), 3.3, fc=PURPLE, ec="none"))
        ax.add_patch(Circle((cx, 0), 27 / 2, fc="#111", ec="#888", lw=0.6)); ax.add_patch(Circle((cx, 0), 8.0, fc="#2c3038", ec="#777", lw=0.8))
        ax.add_patch(Circle((cx, 0), 12.5, fc="none", ec=RED, lw=0.6, ls=":"))
        for dx in (-8, 8):
            ax.add_patch(Polygon([(cx + dx + 3.5 * math.cos(math.radians(60 * i + 30)) / math.cos(math.radians(30)) * 0.99, -40 + 3.5 * math.sin(math.radians(60 * i + 30)) / math.cos(math.radians(30)) * 0.99) for i in range(6)], closed=True, fc="#9aa1ad", ec=INK, lw=0.6))
        # trigger bumper outline (front, +y)
        t_, r_, d_ = G.cluster_frame(1 if side == "R" else -1)
        bc = G.bump_center(1 if side == "R" else -1); tc = G.trig_center(1 if side == "R" else -1)
        for ctr, (lt, lr) in ((bc, (36, 9)), (tc, (26, 10))):
            pts = [np.array(ctr) + a_ * lt / 2 * np.array(t_) + b_ * lr / 2 * np.array(r_) for a_, b_ in ((1, 1), (1, -1), (-1, -1), (-1, 1))]
            ax.add_patch(Polygon([(p[0], p[1]) for p in pts], closed=True, fc=PLAT, ec=INK, lw=1.0, alpha=0.85))
        # grips plan projection
        s_ = 1 if side == "R" else -1
        ws = np.linspace(G.W_TOP, G.W_BOT, 30)
        o = [G.surf_pt(s_, w, 90, "M")[0] for w in ws]; i_ = [G.surf_pt(s_, w, -90, "M")[0] for w in ws]
        ax.add_patch(Polygon([(p[0], p[1]) for p in o + i_[::-1]], closed=True, fc="#d7dade", ec=INK, lw=1.0, alpha=0.35, zorder=0))
    ax.add_patch(Rectangle((-G.STICK_X, -9), 2 * G.STICK_X, 18, fc="#9aa0a7", ec=INK, lw=1.0, alpha=0.5, zorder=0))
    dim_h(ax, -G.STICK_X, G.STICK_X, 50, "stick spacing 80.0", off=2)
    dim_h(ax, G.STICK_X - 29.75, G.STICK_X + 29.75, -52, "ring OD 59.5 (r 17.75 to 29.75)", off=-3, fs=8)
    ax.text(-G.STICK_X, -62, "1 gold flat-top hex (12-6 flats)   2 green diamond\n3 blue bar   4 purple circle   rim +1.1 raised concave, seams 1.0", fontsize=7.5, ha="left")
    ax.text(0, 62, "plan view, FRONT (screen side) at top", ha="center", fontsize=8, color="#333")
    ax.text(0, -78, "grips run back toward the player (plan projection splay %.1f deg [DERIVED])" % math.degrees(math.atan2(G.grip_frame(1)[0][0], -G.grip_frame(1)[0][1])), ha="center", fontsize=8)
    ax.set_xlim(-95, 95); ax.set_ylim(-90, 70)
    # ============ C. side view ============
    ax = fig.add_subplot(gs[0, 2]); ax.set_aspect("equal"); ax.axis("off")
    ax.set_title("C. SIDE VIEW (right grip, y-z): 19.0 deg rake, 12.0 deg pod tilt, frontstrap + pointer cascade", loc="left", fontsize=11, fontweight="bold")
    s_ = 1
    ws = np.linspace(G.W_TOP, G.W_BOT, 40)
    front = [G.surf_pt(s_, w, 0, "M")[0] for w in ws]; back = [G.surf_pt(s_, w, 180, "M")[0] for w in ws]
    ax.add_patch(Polygon([proj(p, 1, 2) for p in front + back[::-1]], closed=True, fc="#d7dade", ec=INK, lw=1.5))
    front0 = [G.surf_pt(s_, w, 0, "S")[0] for w in ws]; back0 = [G.surf_pt(s_, w, 180, "S")[0] for w in ws]
    ax.add_patch(Polygon([proj(p, 1, 2) for p in front0 + back0[::-1]], closed=True, fc="none", ec="#555", lw=0.8, ls="--"))
    o, ex, ey, n = G.pod_frame(s_)
    pts = [tuple(np.array(o) + rr * (math.cos(t) * np.array(ex) + math.sin(t) * np.array(ey))) for rr in (34.5,) for t in np.linspace(0, 2 * math.pi, 90)]
    pp = np.array([(p[1], p[2]) for p in pts])
    ax.add_patch(Polygon(pp, closed=True, fc="#9aa0a7", ec=INK, lw=1.0, alpha=0.8))
    e1 = np.array(o) - 34.5 * np.array(ey); e2 = np.array(o) + 34.5 * np.array(ey)
    ax.plot([e1[1], e2[1]], [e1[2], e2[2]], color=INK, lw=3)
    ax.plot([o[1], o[1] + 30 * n[1]], [o[2], o[2] + 30 * n[2]], color=RED, lw=1.0)
    ax.plot([o[1], o[1]], [o[2], o[2] + 36], color=RED, lw=0.6, ls=":")
    ax.add_patch(Arc((o[1], o[2]), 60, 60, theta1=90, theta2=90 + 12, color=RED, lw=1.0)); ax.text(o[1] - 14, o[2] + 33, "12.0 deg pod tilt\n(toward player)", color=RED, fontsize=8, ha="right")
    # vertical + rake
    a0p = G.axis_pt(s_, 0); a1p = G.axis_pt(s_, 125)
    ax.plot([a0p[1], a0p[1]], [a0p[2], a1p[2]], color=DIM, lw=0.7, ls=":")
    ax.plot([a0p[1], a1p[1]], [a0p[2], a1p[2]], color=DIM, lw=0.9, ls="--")
    ax.add_patch(Arc((a0p[1], a0p[2]), 130, 130, theta1=-90 - 19, theta2=-90, color=DIM, lw=1.2)); ax.text(a0p[1] - 18, a0p[2] - 70, "19.0 deg grip rake", color=DIM, fontsize=9, ha="right")
    # cluster
    t, r, d = G.cluster_frame(s_)
    for ctr, (lt, lr, ld), nm in ((G.trig_center(s_), (26, 10, 26), "trigger"), (G.bump_center(s_), (36, 9, 8), "bumper")):
        cs = []
        for a_, b_, c_ in ((1, 1, 1), (1, 1, -1), (-1, 1, 1), (-1, 1, -1), (1, -1, 1), (1, -1, -1), (-1, -1, 1), (-1, -1, -1)):
            p = np.array(ctr) + a_ * lt / 2 * np.array(t) + b_ * lr / 2 * np.array(r) + c_ * ld / 2 * np.array(d)
            cs.append((p[1], p[2]))
        from scipy.spatial import ConvexHull
        h = ConvexHull(np.array(cs)); ax.add_patch(Polygon(np.array(cs)[h.vertices], closed=True, fc=PLAT, ec=INK, lw=1.0))
        ax.annotate("brushed platinum %s" % nm, xy=(ctr[1] + 4, ctr[2]), xytext=(64, 40 if nm == "bumper" else 26), fontsize=8, va="center", arrowprops=dict(arrowstyle="-", lw=0.5, color="#555"))
    # buttons
    for k, w in enumerate([G.W_UP] + G.W_LOWER):
        c_ = G.THETA - 18.0 if k == 0 else -45.0
        p, nrm = G.surf_pt(s_, w, c_, "M", lift=1.5)
        dd = np.array(G.grip_frame(s_)[0])
        p0 = np.array(p) - dd * 7.5; p1 = np.array(p) + dd * 7.5
        ax.plot([p0[1], p1[1]], [p0[2], p1[2]], color=NICK, lw=7, solid_capstyle="round")
        ax.plot([p0[1], p1[1]], [p0[2], p1[2]], color=INK, lw=0.6, solid_capstyle="round", alpha=0.5)
        lab = "upper grip (satin nickel), %.1f deg off-axis" % (c_) if k == 0 else ["middle", "ring", "pinky"][k - 1] + " (10:30 right, 1:30 left)"
        ax.annotate(lab, xy=(p[1] + 3, p[2]), xytext=(64, 12 - k * 20), fontsize=7.5, va="center", arrowprops=dict(arrowstyle="-", lw=0.5, color="#555"))
    p, _ = G.surf_pt(s_, G.W_LOWER[0] + 9.5, -45.0, "M", lift=1.5)
    dim_v(ax, G.surf_pt(s_, G.W_LOWER[0], 0, "M")[0][1] + 40, G.surf_pt(s_, G.W_LOWER[0], 0, "M")[0][2], G.surf_pt(s_, G.W_LOWER[1], 0, "M")[0][2], "19.0 pitch", off=4, fs=8, ha="left")
    ax.text(64, 54, "stepped pointer cascade, rotated %.1f deg outward" % G.THETA, fontsize=8.5, ha="left", color="#1a1a1a", fontweight="bold")
    ax.text(-68, -112, "FRONT (screen) is to the right; grip length %.1f, palm swell +6%% [ASSUMED]" % (G.W_BOT - G.W_TOP), fontsize=8)
    ax.set_xlim(-70, 150); ax.set_ylim(-118, 62)
    # ============ D. force detail ============
    ax = fig.add_subplot(gs[1, 0]); ax.set_aspect("equal"); ax.axis("off")
    ax.set_title("D. DETAIL: opposing pull-push vectors (grip section at the upper grip, right hand, scale x2.2)", loc="left", fontsize=11, fontweight="bold")
    K = 2.2
    a_, b_ = G.axes_at(G.W_UP + 6, "M"); a_ *= K; b_ *= K
    ax.add_patch(Polygon(ell_poly(a_, b_), closed=True, fc="#d7dade", ec=INK, lw=1.5))
    a0_, b0_ = G.axes_at(G.W_UP + 6, "S", 0.0)
    ax.add_patch(Polygon(ell_poly(a0_ * K, b0_ * K), closed=True, fc="#9aa0a7", ec="#444", lw=1.0))
    ax.text(0, 0, "grip section", ha="center", va="center", fontsize=8)
    for hr in range(12):
        ang = math.radians(hr * 30); rr = 118
        ax.text(rr * math.sin(ang), rr * math.cos(ang) * 0.92, "%d" % (12 if hr == 0 else hr), ha="center", va="center", fontsize=8, color="#555")
    th = G.THETA; Lt = 38.0 * K
    u_t = np.array([math.sin(math.radians(th)), math.cos(math.radians(th))])
    tp = Lt * u_t
    ax.add_patch(Rectangle((tp[0] - 13 * K / 2 * 1.0, tp[1] - 5 * K / 2), 26 * K / 2, 10 * K / 2 * 1.0, angle=-th, rotation_point=tuple(tp), fc=PLAT, ec=INK, lw=1.2))
    ax.add_patch(FancyArrowPatch(tuple(tp + 14 * u_t), tuple(tp - 55 * u_t), arrowstyle="-|>", mutation_scale=22, color=GRN, lw=3))
    ax.text(tp[0], tp[1] + 30, "trigger pull (index), cluster %.1f deg outward" % th, fontsize=8.5, color=GRN, ha="center")
    for k in range(3):
        c_ = -45.0 + (k - 1) * 5.0
        p = np.array([a_ * math.sin(math.radians(c_)), b_ * math.cos(math.radians(c_))])
        nn = np.array([p[0] / a_ ** 2, p[1] / b_ ** 2]); nn = nn / np.linalg.norm(nn)
        ax.add_patch(Circle(tuple(p), 4.5, fc=NICK, ec=INK, lw=0.8))
        ax.add_patch(FancyArrowPatch(tuple(p + 46 * nn), tuple(p + 8 * nn), arrowstyle="-|>", mutation_scale=16, color=GRN, lw=2.2))
    ax.text(-82, 70, "frontstrap squeeze\nmiddle / ring / pinky\n10:30 (right hand)", fontsize=8.5, color=GRN, ha="right")
    pm = np.array([a_ * math.sin(math.radians(150)), b_ * math.cos(math.radians(150))])
    ax.add_patch(FancyArrowPatch(tuple(pm - np.array([0, 0.5])), tuple(pm + np.array([30, -48])), arrowstyle="-|>", mutation_scale=20, color=RED, lw=3))
    ax.text(pm[0] + 12, pm[1] - 70, "palm reaction (back-outer arc)", fontsize=8.5, color=RED)
    ax.text(0, -128, "twist torque = couple the palm cannot cancel [MODELED]; loads ASSUMED: grip 12.0 N total, trigger 0.15 to 0.80 of that", fontsize=7.5, ha="center")
    ax.set_xlim(-170, 215); ax.set_ylim(-140, 175)
    ins = ax.inset_axes([0.68, 0.52, 0.31, 0.40])
    th_s = sorted(float(k) for k in PC["mean_twist_by_theta"]); tw = [PC["mean_twist_by_theta"]["%.1f" % k] for k in th_s]
    ins.plot(th_s, tw, "-o", color=RED, ms=3, lw=1.3); ins.set_xlabel("pointer-cluster outward angle (deg)", fontsize=7); ins.set_ylabel("mean twist |T| N*mm", fontsize=7, color=RED)
    ins.tick_params(labelsize=7); ins2 = ins.twinx(); lf = sorted(float(k) for k in PC["lateral_force_by_theta"]); ins2.plot(lf, [PC["lateral_force_by_theta"]["%.1f" % k] for k in lf], "-s", color=DIM, ms=3, lw=1.1)
    ins2.set_ylabel("net lateral force N", fontsize=7, color=DIM); ins2.tick_params(labelsize=7)
    ins.set_title("4 to 18 deg sweep: twist minimum at %.1f deg (sweep floor)" % PC["optimal_deg_mean_twist"], fontsize=7.5)
    # ============ E. grip clips ============
    ax = fig.add_subplot(gs[1, 1]); ax.set_aspect("equal"); ax.axis("off")
    ax.set_title("E. DETAIL: Small bare core + thin/standard panels + snap-on Medium / Large clips (grip section)", loc="left", fontsize=11, fontweight="bold")
    a0c, b0c = SZ["core_semi_axes_mm"]
    def perim(a, b):
        h = ((a - b) / (a + b)) ** 2; return math.pi * (a + b) * (1 + 3 * h / (10 + math.sqrt(4 - 3 * h)))
    specs = [("Large clip +2.7 (95th)", a0c + 1.5 + 2.7, b0c + 2.7, "#5b6068", "-"), ("Medium clip +2.0 (50th)", a0c + 1.5 + 2.0, b0c + 2.0, "#7d838b", "-"),
             ("std panel 3.5", a0c + 3.5, b0c, "#aab0b8", "--"), ("thin panel 1.5", a0c + 1.5, b0c, "#c3c8ce", "-"), ("Small bare core (5th)", a0c, b0c, "#e8eaed", "-")]
    for nm, a_, b_, col, ls in specs:
        ax.add_patch(Polygon(ell_poly(a_, b_), closed=True, fc=col if ls == "-" else "none", ec=INK, lw=1.2, ls=ls, alpha=1.0))
    ax.add_patch(Polygon(ell_poly(a0c, b0c), closed=True, fc="#f3f4f6", ec=INK, lw=1.8, hatch="///"))
    y = 38
    for nm, a_, b_, col, ls in specs[::-1]:
        pass
    ax.text(0, 0, "core", ha="center", va="center", fontsize=8, bbox=dict(fc="white", ec="none", pad=0.5))
    def rowtxt(x, yy, txt, **kw):
        kw.setdefault("fontsize", 8.5); ax.text(x, yy, txt, **kw)
    for i, (nm, a_, b_, col, ls) in enumerate(specs):
        rowtxt(42, 34 - i * 7.5, "%s: %.3f mm circ, %.3f mm dia" % (nm, perim(a_, b_), perim(a_, b_) / math.pi), family="DejaVu Sans Mono", fontsize=8)
    dim_h(ax, -a0c - 4.2, a0c + 4.2, -b0c - 9, "", off=0)
    dim_h(ax, -(a0c + 4.2), a0c + 4.2, -26, "Medium clip lateral width %.3f" % (2 * (a0c + 3.5)), off=-3, fs=8)
    dim_v(ax, -(a0c + 12), -b0c - 2.0, b0c + 2.0, "Medium fore-aft %.3f" % (2 * (b0c + 2.0)), off=-3, fs=8, ha="right")
    dim_h(ax, -a0c, a0c, 22, "bare core lateral %.3f" % (2 * a0c), off=2, fs=8)
    dim_v(ax, a0c + 20, -b0c, b0c, "bare fore-aft %.3f" % (2 * b0c), off=3, fs=8)
    best = SZ["table"]
    lines = ["FIT PER HAND [MODELED optimum dia = 0.36 x hand breadth + 4.0]:"]
    for hk, nm in (("p5", "5th: Small core + thin 1.5"), ("p50", "50th: Medium clip 2.0 + thin"), ("p95", "95th: Large clip 2.7 + thin")):
        key = {"p5": ("none", "thin 1.5"), "p50": ("Medium clip 2.0", "thin 1.5"), "p95": ("Large clip 2.7", "thin 1.5")}[hk]
        r_ = [x for x in best if x["hand"] == hk and x["clip"] == key[0] and x["panel"] == key[1]][0]
        lines.append("%s: %.3f mm dia vs %.3f opt (%+.3f), fit %.2f" % (nm, r_["diam_mm"], r_["opt_diam_mm"], r_["err_mm"], r_["grip_fit"]))
    lines.append("Rev 3 124 mm grip was 39.470 dia: fit 51.34 / 75.10 / 83.74 (5th/50th/95th)")
    lines.append("std 3.5 panel adds %.3f mm circ over thin 1.5 on the core" % (perim(a0c + 3.5, b0c) - perim(a0c + 1.5, b0c)))
    lines.append("clip needs cutouts for 4 grip buttons + frontstrap row [ASSUMED]")
    for i, t_ in enumerate(lines): ax.text(-60, -34 - i * 6.2, t_, fontsize=8.2, family="DejaVu Sans Mono" if i else "DejaVu Sans", fontweight="bold" if i == 0 else "normal")
    ax.set_xlim(-65, 125); ax.set_ylim(-82, 50)
    # ============ F. numbers ============
    ax = fig.add_subplot(gs[1, 2]); ax.axis("off")
    ax.set_title("F. VERIFIED NUMBERS", loc="left", fontsize=11, fontweight="bold")
    D_ = C["dock"]
    rows = [("INPUTS [DERIVED count]", True), ("2 triggers + 2 bumpers + 16 ring + 8 grip + 4 utility = 32", False),
        ("thumbsticks: rigid-Z, no click (L3/R3 remapped)", False),
        ("GEOMETRY [PUBLISHED locked / DERIVED]", True), ("rake 19.0 deg, arch turn 12.5288 deg per side", False), ("stick spacing 80.0, grip c/c 100.0 (45.0 below)", False),
        ("pod V-cant 25.0, roll 0.0, tilt 12.0 toward player", False), ("ring r 17.75 to 29.75, rim 31.4 (+1.1), seams 1.0", False),
        ("SIZING [MODELED, ASSUMED walls]", True), ("core %.3f circ (%.3f x %.3f semi-axes)" % (SZ["core_circ_mm"], SZ["core_semi_axes_mm"][0], SZ["core_semi_axes_mm"][1]), False),
        ("clip walls: Medium 2.0 (exact %.3f), Large 2.7 (exact %.3f)" % (SZ["clip_wall_M_exact"], SZ["clip_wall_L_exact"]), False),
        ("POINTER CASCADE [MODELED]", True), ("twist-min cluster angle %.1f deg (sweep floor 4.0)" % PC["optimal_deg_mean_twist"], False),
        ("mean twist 0 deg 132.8 | 4 deg 141.8 | 18 deg 169.6 N*mm", False), ("net lateral force 4 deg 8.87 N down to 18 deg 7.61 N", False),
        ("model does not find an interior optimum; see report", False),
        ("MORPH RAIL DOCK [DERIVED]", True), ("pod tilt %.3f deg combined; keyed wedge %.2f mm over 62.8" % (D_["combined_tilt_deg"], D_["wedge_mm"]), False),
        ("leftover to watch: dock wedge / accordion trade", False)]
    y = 0.99
    for t_, hd in rows:
        ax.text(0.0, y, t_, fontsize=9.4 if hd else 9, fontweight="bold" if hd else "normal", va="top", transform=ax.transAxes, family="DejaVu Sans" if hd else "DejaVu Sans Mono")
        y -= 0.045 if hd else 0.040
    fig.savefig(OUT + "rev4_cad_plate2_inverted_v_controller.png", dpi=100, facecolor="white")
    plt.close(fig)

if __name__ == "__main__":
    plate2(); print("plate2 done")

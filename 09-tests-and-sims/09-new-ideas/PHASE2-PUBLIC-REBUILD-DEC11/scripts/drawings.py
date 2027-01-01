# -*- coding: utf-8 -*-
# USPTO-style black-and-white drawings, numerals only. Plain ASCII.
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle, Polygon, FancyArrow, Arc, Ellipse
import numpy as np
plt.rcParams["svg.fonttype"] = "none"
plt.rcParams["font.family"] = "DejaVu Sans"
plt.rcParams["svg.hashsalt"] = "phase2"
plt.rcParams["path.simplify"] = False

NUM = {
 1: [(100,"one-way optical gate housing"),(102,"entrance aperture with graded-index (moth-eye style) face"),(104,"optical diode gate (Faraday isolator)"),(106,"first lock chamber"),(108,"second lock chamber"),
     (110,"mechanical blade gate between lock chambers"),(112,"stepped hexagonal tree tiles (Christmascene shape) in carbon-nanotube black"),(114,"sunken parabola well"),(116,"pinpoint absorber at the well focus"),
     (118,"diode window over the well"),(120,"electrostatic bleed rod, outside the beam path"),(122,"bleed resistor to ground"),(124,"single-mode fiber receiver"),(126,"photodiode catcher at the diode reject port"),(128,"cooled wall")],
 2: [(200,"cargo hull"),(202,"sleek slightly rounded bow"),(204,"stem nose radius"),(206,"rounded-tip micro-riblet film on the wetted hull"),(208,"riblet cross-section detail with spacing s"),(210,"rounded riblet tip of radius r_tip"),
     (212,"retractable waterline collar with baffled hexcomb cells"),(214,"collar retraction actuator"),(216,"hexcomb sandwich deck panel"),(218,"hexcomb sandwich hatch cover"),(220,"hexcomb sandwich bulkhead"),
     (222,"hull-flush sea-chest sampling channel"),(224,"electrode pair"),(226,"permanent magnet"),(228,"piezo sensing rod"),(230,"sacrificial anode"),(232,"foul-release coating layer carrying the riblets")],
 3: [(300,"pressure hull or tunnel module"),(302,"valved seawater intake"),(304,"spring check valve"),(306,"motive nozzle"),(308,"staggered angled teeth (partial baffles)"),(310,"throat"),(312,"diffuser"),
     (314,"first ballast compartment"),(316,"second ballast compartment"),(318,"third ballast compartment"),(320,"interlocking lock gate between compartments"),(322,"isobaric pressure exchanger"),
     (324,"booster pump"),(326,"one-atmosphere gas bag"),(328,"recovery turbine"),(330,"discharge to sea")],
 4: [(400,"turbulent transport duct wall"),(402,"rounded-tip micro-riblets"),(404,"heat-transfer wall"),(406,"concave dimples"),(408,"laminar cold-plate microchannel"),(410,"smooth microchannel wall"),
     (412,"turbulent coolant supply manifold with riblets"),(414,"turbulent coolant return manifold with riblets"),(416,"water lane pipe with riblet liner"),(418,"hydraulic-ram drive pipe"),(420,"flow direction"),(422,"riblet detail showing spacing s and tip radius r_tip")],
 5: [(500,"supported core or payload mass"),(502,"base"),(504,"tuned mass"),(506,"voice-coil actuator"),(508,"inertial velocity sensor"),(510,"skyhook amplifier controller"),(512,"eddy-current damper rod"),
     (514,"conductive tube"),(516,"permanent magnet array"),(518,"hydrostatic pad"),(520,"mid restrictor"),(522,"air-vessel gas spring"),(524,"shorted or regenerative coil load"),(526,"energy store")],
 6: [(600,"input field"),(602,"canal-lock admission room"),(604,"entry gate"),(606,"exit gate"),(608,"first channel"),(610,"second channel"),(612,"third channel"),(614,"fourth channel"),(616,"fifth channel"),
     (618,"per-channel iris"),(620,"keyed chaotic schedule generator"),(622,"per-block key store"),(624,"cross-channel consistency check (D1)"),(626,"keyed challenge injector (C2)"),
     (628,"closed-hold step check (C3)"),(630,"constrained hold-trend check (C4)"),(632,"signed outside reference input"),(634,"release controller")],
}
TITLES = {1:"063 one-way optical gate", 2:"064 cargo hull stack", 3:"064 staged canal-lock ballast", 4:"three-way surface rule", 5:"051 skyhook, eddy-current and pad mount", 6:"keyed five-channel gating"}
LW = 1.4
def sheet(n):
    fig = plt.figure(figsize=(8.5, 11))
    ax = fig.add_axes([0.1, 0.12, 0.84, 0.8]); ax.set_xlim(0, 100); ax.set_ylim(0, 100); ax.axis("off"); ax.set_aspect("equal", adjustable="box")
    fig.text(0.5, 0.06, "FIG. %d" % n, ha="center", fontsize=16, fontweight="bold")
    fig.text(0.9, 0.96, "%d/6" % n, ha="right", fontsize=10)
    return fig, ax
def lab(ax, n, x, y, tx, ty):
    ax.plot([x, tx], [y, ty], color="k", lw=0.8)
    ax.text(tx, ty, str(n), fontsize=11, ha="center", va="center", bbox=dict(fc="white", ec="none", pad=0.6))
def rect(ax, x, y, w, h, hatch=None, lw=LW):
    ax.add_patch(Rectangle((x, y), w, h, fill=False, ec="k", lw=lw, hatch=hatch))
def arrow(ax, x, y, dx, dy):
    ax.add_patch(FancyArrow(x, y, dx, dy, width=0.3, head_width=1.8, head_length=2.2, color="k", length_includes_head=True))

def fig1():
    f, ax = sheet(1)
    rect(ax, 8, 30, 80, 40)                                   # 100 housing
    rect(ax, 8, 64, 80, 6, hatch="////")                      # 128 cooled wall
    ax.plot([8, 8], [44, 56], color="k", lw=4)                # 102 entrance
    arrow(ax, 0, 50, 8, 0)
    rect(ax, 14, 45, 8, 10); ax.plot([15, 21], [50, 50], color="k", lw=0.8); arrow(ax, 15, 50, 6, 0)   # 104 diode
    rect(ax, 18, 36, 4, 4)                                    # 126 catcher
    rect(ax, 26, 38, 16, 24)                                  # 106 chamber
    ax.plot([45, 45], [38, 62], color="k", lw=3)              # 110 blade
    rect(ax, 48, 38, 16, 24)                                  # 108 chamber
    xs = np.linspace(26, 64, 20); ys = np.array([31 + (i % 2) * 2 for i in range(20)])
    ax.plot(xs, ys, color="k", lw=1)                          # 112 tiles (stepped)
    xx = np.linspace(68, 84, 60); ax.plot(xx, 34 + 0.12 * (xx - 76) ** 2, color="k", lw=LW)   # 114 well
    ax.add_patch(Circle((76, 39), 0.9, fill=True, color="k"))  # 116 absorber
    rect(ax, 68, 47, 16, 2)                                   # 118 window
    ax.plot([86, 86], [34, 60], color="k", lw=3)              # 120 rod
    zz = np.array([[86, 34], [86, 31], [85, 30], [87, 29], [85, 28], [87, 27], [86, 26], [86, 22]])
    ax.plot(zz[:, 0], zz[:, 1], color="k", lw=1)              # 122 resistor
    for i, w in enumerate([4, 2.6, 1.2]): ax.plot([86 - w / 2, 86 + w / 2], [22 - i, 22 - i], color="k", lw=1)
    ax.plot([64, 92], [50, 50], color="k", lw=1, ls="--"); ax.plot([92, 99], [50, 50], color="k", lw=2.5)  # 124 fiber
    for n, x, y, tx, ty in [(100, 10, 32, 4, 20), (102, 8, 54, 3, 62), (104, 18, 55, 16, 78), (106, 34, 61, 30, 78), (108, 56, 61, 56, 78), (110, 45, 60, 45, 82),
                            (112, 40, 32, 40, 14), (114, 70, 37, 64, 16), (116, 76, 39, 74, 24), (118, 80, 48, 74, 56), (120, 86, 58, 94, 64), (122, 86, 28, 94, 28),
                            (124, 96, 50, 97, 42), (126, 20, 38, 22, 22), (128, 70, 67, 72, 86)]:
        lab(ax, n, x, y, tx, ty)
    return f

def fig2():
    f, ax = sheet(2)
    hull = np.array([[5, 60], [5, 40], [10, 34], [70, 34], [82, 40], [88, 52], [90, 62], [5, 62]])
    ax.add_patch(Polygon(hull, closed=True, fill=False, ec="k", lw=LW))   # 200
    ax.add_patch(Circle((88.6, 52.5), 1.6, fill=False, ec="k", lw=1))       # 204
    ax.plot([0, 100], [52, 52], color="k", lw=0.8, ls="-.")                  # waterline
    ax.plot([10, 70, 82], [35.2, 35.2, 41], color="k", lw=1, ls="--")       # 206
    rect(ax, 40, 50.5, 14, 3, hatch="xx")                                    # 212 collar
    rect(ax, 46, 55, 3, 5)                                                   # 214 actuator
    rect(ax, 8, 62, 60, 2, hatch="..")                                       # 216 deck
    rect(ax, 30, 64, 12, 2, hatch="..")                                      # 218 hatch
    rect(ax, 60, 36, 2, 26, hatch="..")                                      # 220 bulkhead
    rect(ax, 20, 34, 8, 3)                                                   # 222 sea chest
    ax.plot([22, 22], [34.5, 36.5], color="k", lw=2); ax.plot([26, 26], [34.5, 36.5], color="k", lw=2)  # 224
    rect(ax, 23, 37.5, 2, 1.5, hatch="||")                                   # 226
    ax.plot([24, 24], [34, 31], color="k", lw=2.5)                           # 228
    rect(ax, 34, 33, 4, 1.5, hatch="\\\\")                                   # 230
    # inset 208: riblets with rounded tips
    rect(ax, 10, 6, 50, 18)
    base = 9; xs = []
    for k in range(6):
        x0 = 14 + k * 7
        t = np.linspace(0, 1, 20)
        ax.plot(x0 + 3.5 * t, base + 9 * t, color="k", lw=1); ax.plot(x0 + 3.5 + 3.5 * t, base + 9 - 9 * t, color="k", lw=1)
    ax.add_patch(Circle((17.5, base + 8.6), 0.6, fill=False, ec="k", lw=0.8))  # 210
    ax.plot([14, 56], [base - 1.2, base - 1.2], color="k", lw=2)              # 232
    ax.annotate("", xy=(21, 20), xytext=(14, 20), arrowprops=dict(arrowstyle="<->", color="k", lw=0.8))
    ax.plot([44, 40], [34, 24], color="k", lw=0.6, ls=":")
    for n, x, y, tx, ty in [(200, 6, 50, 2, 72), (202, 85, 46, 94, 40), (204, 89, 54, 96, 58), (206, 50, 35.2, 50, 28), (208, 60, 18, 66, 22), (210, 17.5, 18, 8, 26),
                            (212, 42, 51, 36, 46), (214, 47.5, 59, 50, 72), (216, 15, 63, 15, 74), (218, 36, 66, 36, 76), (220, 61, 45, 68, 48), (222, 21, 34, 14, 30),
                            (224, 26, 36, 30, 42), (226, 24, 39, 24, 46), (228, 24, 31, 28, 28), (230, 36, 33, 40, 28), (232, 50, 7.8, 66, 8)]:
        lab(ax, n, x, y, tx, ty)
    return f

def fig3():
    f, ax = sheet(3)
    rect(ax, 5, 20, 90, 60)                                                  # 300
    ax.plot([0, 12], [65, 65], color="k", lw=2)                              # 302
    ax.add_patch(Polygon([[12, 62], [12, 68], [16, 65]], closed=True, fill=False, ec="k", lw=1))   # 304
    ax.plot([16, 22, 22, 16], [67, 66, 64, 63], color="k", lw=1)              # 306
    ax.plot([22, 50], [69, 69], color="k", lw=1); ax.plot([22, 50], [61, 61], color="k", lw=1)
    for i, x in enumerate(range(25, 48, 4)):
        y0, y1 = (69, 65.5) if i % 2 == 0 else (61, 64.5)
        ax.plot([x, x + 1.5], [y0, y1], color="k", lw=1.6)                   # 308
    ax.plot([50, 54], [69, 66.5], color="k", lw=1); ax.plot([50, 54], [61, 63.5], color="k", lw=1)   # 310
    ax.plot([54, 62], [66.5, 70], color="k", lw=1); ax.plot([54, 62], [63.5, 60], color="k", lw=1)   # 312
    rect(ax, 10, 24, 22, 28); rect(ax, 36, 24, 22, 28); rect(ax, 62, 24, 22, 28)  # 314 316 318
    ax.plot([34, 34], [24, 52], color="k", lw=3); ax.plot([60, 60], [24, 52], color="k", lw=3)  # 320
    rect(ax, 64, 72, 14, 6)                                                  # 322
    ax.add_patch(Circle((86, 75), 3, fill=False, ec="k", lw=1))              # 324
    ax.add_patch(Ellipse((20, 47), 10, 5, fill=False, ec="k", lw=1))         # 326
    ax.add_patch(Circle((47, 56), 2.5, fill=False, ec="k", lw=1)); ax.plot([45, 49], [56, 56], color="k", lw=1); ax.plot([47, 47], [54, 58], color="k", lw=1)  # 328
    ax.plot([89, 100], [75, 75], color="k", lw=2); arrow(ax, 95, 75, 5, 0)    # 330
    arrow(ax, 0, 65, 6, 0)
    for n, x, y, tx, ty in [(300, 6, 22, 2, 12), (302, 4, 65, 4, 74), (304, 14, 66, 12, 78), (306, 20, 64, 20, 56), (308, 33, 66, 33, 84), (310, 52, 66, 50, 84),
                            (312, 58, 69, 60, 86), (314, 21, 30, 21, 14), (316, 47, 30, 47, 14), (318, 73, 30, 73, 14), (320, 34, 40, 40, 44), (322, 71, 78, 71, 90),
                            (324, 86, 78, 88, 88), (326, 20, 49, 14, 56), (328, 49, 56, 54, 56), (330, 97, 75, 97, 84)]:
        lab(ax, n, x, y, tx, ty)
    return f

def fig4():
    f, ax = sheet(4)
    ax.set_ylim(-14, 114)
    # ---- 400 transport duct wall: oblique extruded strip, flow 420 left-to-right along the strip;
    #      riblets 402 are streamwise: ridges run left-to-right, parallel to the flow; the LEFT end face is the cross-section.
    F0 = np.array([20.0, 84.0])         # front-left bottom corner
    Wv = np.array([-10.0, 7.0])         # width direction, going back-left (across the flow), so the left end face is visible
    Lv = np.array([42.0, 0.0])          # length direction = flow direction
    th = 2.0
    P = lambda u, v, z=0.0: F0 + u * Lv + v * Wv + np.array([0.0, z])
    def poly(pts, lw=LW):
        ax.add_patch(Polygon([tuple(p) for p in pts], closed=True, fill=False, ec="k", lw=lw))
    # bottom slab
    poly([P(0, 0, -th), P(1, 0, -th), P(1, 0), P(0, 0)])                 # front face
    poly([P(1, 0, -th), P(1, 1, -th), P(1, 1), P(1, 0)])                 # right end face
    poly([P(0, 0), P(1, 0), P(1, 1), P(0, 1)])                           # top base plane
    n_g = 5
    ridge_pts = []
    for k in range(n_g):
        va = k / n_g; vm = (k + 0.5) / n_g; vb = (k + 1) / n_g
        h = 3.2
        # left end face cross-section triangle
        ax.plot(*zip(P(0, va), P(0, vm, h), P(0, vb)), color="k", lw=1)
        # ridge crest running along the flow
        ax.plot(*zip(P(0, vm, h), P(1, vm, h)), color="k", lw=1.0)
        # right end face cross-section triangle, closing the ridge
        ax.plot(*zip(P(1, va), P(1, vm, h), P(1, vb)), color="k", lw=1)
        # groove valley line along the flow
        if k > 0:
            ax.plot(*zip(P(0, va), P(1, va)), color="k", lw=0.6)
        ridge_pts.append(P(0.45, vm, h))
    # flow arrow 420 above, parallel to the ridges
    ax.annotate("", xy=(44, 104), xytext=(20, 104), arrowprops=dict(arrowstyle="-|>", color="k", lw=1.8, mutation_scale=16))
    # ---- heat-transfer wall 404 with concave dimples 406
    ax.plot([4, 62], [70, 70], color="k", lw=LW)
    for k in range(6):
        ax.add_patch(Arc((9 + k * 9, 70), 6, 6, theta1=180, theta2=360, ec="k", lw=1))
    # ---- laminar microchannel 408 with smooth wall 410
    rect(ax, 4, 46, 58, 8)
    ax.plot([4, 62], [54, 54], color="k", lw=2.6)
    arrow(ax, 24, 50, 18, 0)
    # ---- manifolds 412, 414 drawn as duct cross-sections (flow along the duct axis), matching 416
    def duct_xs(x, y, w_, h_):
        rect(ax, x, y, w_, h_, lw=LW)
        t = 1.2
        rect(ax, x + t, y + t, w_ - 2 * t, h_ - 2 * t, lw=0.8)
        # riblet teeth on inner walls, pointing inward
        for k in range(8):
            xa = x + t + k * (w_ - 2 * t) / 8; ww = (w_ - 2 * t) / 8
            ax.plot([xa, xa + ww / 2, xa + ww], [y + t, y + t + 1.3, y + t], color="k", lw=0.7)
            ax.plot([xa, xa + ww / 2, xa + ww], [y + h_ - t, y + h_ - t - 1.3, y + h_ - t], color="k", lw=0.7)
        for k in range(3):
            ya = y + t + k * (h_ - 2 * t) / 3; hh = (h_ - 2 * t) / 3
            ax.plot([x + t, x + t + 1.3, x + t], [ya, ya + hh / 2, ya + hh], color="k", lw=0.7)
            ax.plot([x + w_ - t, x + w_ - t - 1.3, x + w_ - t], [ya, ya + hh / 2, ya + hh], color="k", lw=0.7)
    duct_xs(71, 84, 28, 12)
    duct_xs(71, 64, 28, 12)
    # ---- pipe cross-section 416: true circle with inward riblets
    cx, cy, R = 85, 48, 10
    ax.add_patch(Circle((cx, cy), R, fill=False, ec="k", lw=LW))
    n_r = 24; ang = 2 * np.pi / n_r
    for k in range(n_r):
        a0 = k * ang; am = a0 + ang / 2; a1 = (k + 1) * ang
        ax.plot([cx + R * np.cos(a0), cx + (R - 1.6) * np.cos(am), cx + R * np.cos(a1)],
                [cy + R * np.sin(a0), cy + (R - 1.6) * np.sin(am), cy + R * np.sin(a1)], color="k", lw=0.8)
    # ---- ram drive pipe 418
    rect(ax, 72, 26, 26, 5)
    # ---- zoomed insets: A riblets 422, B dimples, C smooth wall
    rect(ax, 4, 0, 28, 20)      # inset A
    ax.plot([6, 30], [4, 4], color="k", lw=LW)
    for k in range(2):
        xa = 6 + k * 12
        ax.plot([xa, xa + 6], [4, 16], color="k", lw=1.2); ax.plot([xa + 6, xa + 12], [16, 4], color="k", lw=1.2)
    ax.add_patch(Arc((12, 15.2), 2.4, 2.4, theta1=0, theta2=180, ec="k", lw=1))
    # peak-to-peak spacing arrow: peaks at x = 12 and x = 24
    ax.annotate("", xy=(24, 18.4), xytext=(12, 18.4), arrowprops=dict(arrowstyle="<->", color="k", lw=0.8))
    ax.plot([12, 12], [16.6, 18.9], color="k", lw=0.5, ls=":")
    ax.plot([24, 24], [16.6, 18.9], color="k", lw=0.5, ls=":")
    ax.text(26.2, 18.4, "s", fontsize=9, ha="center", va="center")
    ax.text(16.0, 12.6, "r_tip", fontsize=8, ha="left", va="center")
    ax.plot([13.1, 15.8], [15.6, 13.2], color="k", lw=0.7)
    ax.annotate("", xy=(40, 84), xytext=(28, 20), arrowprops=dict(arrowstyle="-", color="k", lw=0.6, ls=":"))
    rect(ax, 36, 0, 28, 20)     # inset B
    ax.plot([38, 62], [15, 15], color="k", lw=LW)
    for k in range(3):
        ax.add_patch(Arc((42 + k * 8, 15), 7, 7, theta1=180, theta2=360, ec="k", lw=1.2))
    ax.annotate("", xy=(52, 70), xytext=(52, 20), arrowprops=dict(arrowstyle="-", color="k", lw=0.6, ls=":"))
    rect(ax, 68, 0, 28, 20)     # inset C
    rect(ax, 70, 6, 24, 8)
    ax.plot([70, 94], [14, 14], color="k", lw=2.8)
    ax.annotate("", xy=(46, 46), xytext=(80, 20), arrowprops=dict(arrowstyle="-", color="k", lw=0.6, ls=":"))
    for n, x, y, tx, ty in [(400, 50, 82, 64, 80), (402, F0[0] + 0.1 * Wv[0], F0[1] + 0.1 * Wv[1] + 3.2, 4, 99),
                            (404, 60, 70, 66, 62), (406, 27, 67, 30, 60),
                            (408, 14, 50, 8, 60), (410, 58, 54, 66, 58), (412, 97, 95, 97, 104), (414, 97, 75, 97, 81),
                            (416, 92, 55, 98, 60), (418, 90, 26, 96, 21), (420, 33, 104, 33, 110), (422, 28, 3, 28, -4)]:
        lab(ax, n, x, y, tx, ty)
    for t, x in [("A", 8), ("B", 40), ("C", 72)]:
        ax.text(x, 3, t, fontsize=10, fontweight="bold", ha="center", va="center")
    return f

def fig5():
    f, ax = sheet(5)
    rect(ax, 5, 8, 90, 6, hatch="////")                                       # 502
    rect(ax, 30, 60, 40, 16)                                                  # 500
    rect(ax, 12, 14, 18, 4); rect(ax, 18, 18, 6, 3)                           # 518 pad, 520 restrictor
    ax.plot([21, 21, 30], [21, 60, 60], color="k", lw=0.8)
    rect(ax, 72, 14, 14, 14); ax.plot([79, 79, 70], [28, 64, 64], color="k", lw=0.8)   # 522
    zz = np.array([[48, 76], [48, 79], [46, 80], [50, 82], [46, 84], [48, 85], [48, 88]])
    ax.plot(zz[:, 0], zz[:, 1], color="k", lw=1); rect(ax, 42, 88, 12, 6)    # 504 tuned mass
    rect(ax, 36, 30, 8, 14); ax.plot([40, 40], [14, 30], color="k", lw=1); ax.plot([40, 40], [44, 60], color="k", lw=1)   # 506
    rect(ax, 62, 76, 5, 4)                                                    # 508
    rect(ax, 80, 46, 14, 8)                                                   # 510
    ax.plot([67, 87, 87], [78, 78, 54], color="k", lw=0.8, ls="--"); ax.plot([80, 44], [50, 37], color="k", lw=0.8, ls="--")
    rect(ax, 52, 26, 6, 28)                                                   # 514 tube
    ax.plot([55, 55], [14, 60], color="k", lw=2)                              # 512 rod
    for y in range(30, 52, 5): rect(ax, 53.8, y, 2.4, 2, hatch="||")          # 516
    rect(ax, 8, 32, 10, 6)                                                    # 524
    rect(ax, 8, 44, 10, 8)                                                    # 526
    ax.plot([36, 18], [37, 35], color="k", lw=0.8); ax.plot([13, 13], [38, 44], color="k", lw=0.8)
    for n, x, y, tx, ty in [(500, 34, 70, 22, 72), (502, 90, 10, 96, 20), (504, 48, 92, 34, 94), (506, 38, 40, 28, 46), (508, 65, 80, 66, 88), (510, 92, 52, 96, 60),
                            (512, 55, 18, 62, 20), (514, 57, 52, 64, 56), (516, 56, 40, 64, 40), (518, 14, 16, 6, 24), (520, 22, 20, 28, 24), (522, 84, 20, 92, 32),
                            (524, 10, 34, 4, 30), (526, 10, 50, 4, 56)]:
        lab(ax, n, x, y, tx, ty)
    return f

def fig6():
    f, ax = sheet(6)
    rect(ax, 2, 40, 10, 20)                                                   # 600
    rect(ax, 18, 30, 50, 40)                                                  # 602
    ax.plot([18, 18], [33, 67], color="k", lw=4); ax.plot([68, 68], [33, 67], color="k", lw=4)   # 604 606
    ys = [64, 57, 50, 43, 36]; ws = [0.8, 1.6, 2.6, 1.2, 2.0]
    for y, w in zip(ys, ws):
        ax.plot([12, 68], [50, 50], color="k", lw=0.0)
        ax.plot([12, 18], [50, y], color="k", lw=0.8); ax.plot([18, 68], [y, y], color="k", lw=w)
        ax.plot([42, 42], [y - 1.8, y + 1.8], color="k", lw=1.2)              # irises 618
    rect(ax, 30, 78, 18, 8); rect(ax, 52, 78, 14, 8)                          # 620 622
    ax.plot([39, 39, 42], [78, 66, 66], color="k", lw=0.8, ls="--"); ax.plot([52, 48], [82, 82], color="k", lw=0.8)
    for i, y in enumerate([66, 56, 46, 36]): rect(ax, 74, y, 12, 7)           # 624-630
    rect(ax, 74, 16, 12, 8)                                                   # 632
    rect(ax, 90, 44, 8, 12)                                                   # 634
    ax.plot([68, 74], [50, 50], color="k", lw=0.8); ax.plot([86, 90], [50, 50], color="k", lw=0.8); ax.plot([80, 80], [24, 36], color="k", lw=0.8)
    rect(ax, 22, 14, 14, 8); ax.plot([29, 29], [22, 30], color="k", lw=0.8)    # challenge injector 626 at entry side
    for n, x, y, tx, ty in [(600, 6, 58, 6, 72), (602, 62, 30, 62, 24), (604, 18, 66, 12, 78), (606, 68, 66, 70, 78),
                            (608, 62, 64, 64.5, 67.4), (610, 62, 57, 64.5, 60.4), (612, 62, 50, 64.5, 53.4), (614, 62, 43, 64.5, 46.4),
                            (616, 62, 36, 64.5, 39.4), (618, 42, 65.5, 46, 66.8), (620, 32, 84, 26, 92), (622, 64, 84, 70, 92),
                            (624, 85, 72, 92, 76), (626, 25, 15, 14, 10), (628, 85, 58, 94, 64), (630, 85, 38, 94, 34), (632, 85, 18, 94, 14), (634, 96, 46, 96, 38)]:
        lab(ax, n, x, y, tx, ty)
    return f

FIGS = [fig1, fig2, fig3, fig4, fig5, fig6]
def render_all(outdir):
    import os
    from matplotlib.backends.backend_pdf import PdfPages
    paths = []
    md = {"Creator": "Phase 2 public rebuild", "Producer": "matplotlib", "CreationDate": None, "ModDate": None}
    with PdfPages(os.path.join(outdir, "COMBINED-PROVISIONAL-DRAWINGS.pdf"), metadata=md) as pdf:
        for i, fn in enumerate(FIGS, 1):
            f = fn()
            sv = os.path.join(outdir, "FIG-%d.svg" % i); pn = os.path.join(outdir, "FIG-%d.png" % i)
            f.savefig(sv, format="svg", metadata={"Date": None}); f.savefig(pn, format="png", dpi=150)
            pdf.savefig(f); plt.close(f); paths += [sv, pn]
    return paths

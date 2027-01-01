import math, json, sys
sys.path.insert(0, "/workspace/legal/private-concepts/rev4-precision-cad-2026-12-12")
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Rectangle, Circle, Ellipse, FancyArrowPatch, Arc, Wedge
OUT = "/workspace/legal/private-concepts/rev4-precision-cad-2026-12-12/"
V = json.load(open(OUT + "rev4_precision_verified.json"))
CO = V["coords"]["console"]
S3 = math.sqrt(3.0)
INK, DIM, RED, GRN, GRY = "#111111", "#0a4fa3", "#c0392b", "#1e7b34", "#888888"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9, "axes.linewidth": 0.8})

def dim_h(ax, x0, x1, y, text, off=0.0, fs=9, color=DIM, ext=None):
    ax.annotate("", xy=(x0, y), xytext=(x1, y), arrowprops=dict(arrowstyle="<->", color=color, lw=0.9, shrinkA=0, shrinkB=0))
    ax.text((x0 + x1) / 2, y + off, text, ha="center", va="bottom" if off >= 0 else "top", fontsize=fs, color=color, bbox=dict(fc="white", ec="none", pad=0.8))
    if ext is not None:
        for xx, (ya, yb) in zip((x0, x1), ext): ax.plot([xx, xx], [ya, yb], color=color, lw=0.5)
def dim_v(ax, x, y0, y1, text, off=0.0, fs=9, color=DIM, ext=None, ha="left", rot=90):
    ax.annotate("", xy=(x, y0), xytext=(x, y1), arrowprops=dict(arrowstyle="<->", color=color, lw=0.9, shrinkA=0, shrinkB=0))
    ax.text(x + off, (y0 + y1) / 2, text, ha=ha, va="center", fontsize=fs, color=color, rotation=rot, bbox=dict(fc="white", ec="none", pad=0.8))
    if ext is not None:
        for yy, (xa, xb) in zip((y0, y1), ext): ax.plot([xa, xb], [yy, yy], color=color, lw=0.5)
def a_of(z):
    if z <= CO["waist_z"]: return CO["a0"] + (CO["a_waist"] - CO["a0"]) * z / CO["waist_z"]
    return CO["a_waist"] + (CO["a_top"] - CO["a_waist"]) * (z - CO["waist_z"]) / (CO["height"] - CO["waist_z"])
def hexv(a, cx=0.0, cy=0.0):
    R = a / math.cos(math.radians(30))
    return [(cx + R * math.cos(math.radians(60 * k)), cy + R * math.sin(math.radians(60 * k))) for k in range(6)]
def title_block(fig, title, sub, tags):
    fig.text(0.012, 0.985, title, fontsize=17, fontweight="bold", va="top")
    fig.text(0.012, 0.962, sub, fontsize=10, va="top", color="#333")
    fig.text(0.012, 0.008, tags, fontsize=8, color="#444", va="bottom")

def plate1():
    fig = plt.figure(figsize=(26, 15), dpi=100, facecolor="white")
    title_block(fig, "REV 4 PLATE 1  |  Hex-Base Flare-to-Taper Bipyramid Console (150.0 mm), dimensioned orthographic sheet",
        "Private concept drawing, screening level. All dimensions mm unless noted. Third-angle style views: front elevation, top plan, centre section (x = 0).",
        "Tags: [PUBLISHED] locked spec value  [DERIVED] computed from locked values  [MODELED] sim output  [ASSUMED] design pick.  Scale bar in each view. Private concept, not a filing.")
    gs = fig.add_gridspec(2, 3, left=0.03, right=0.985, top=0.94, bottom=0.04, hspace=0.10, wspace=0.06, height_ratios=[0.8, 1.2], width_ratios=[1.25, 0.95, 0.6])
    # ---------------- front elevation ----------------
    ax = fig.add_subplot(gs[0, 0]); ax.set_aspect("equal"); ax.axis("off")
    ax.set_title("A. FRONT ELEVATION (looking at the front flat)", loc="left", fontsize=11, fontweight="bold")
    Rb, Rw, Rt = [a / math.cos(math.radians(30)) for a in (CO["a0"], CO["a_waist"], CO["a_top"])]
    sil = [(-Rb, 0), (Rb, 0), (Rw, 50), (Rt, 150), (-Rt, 150), (-Rw, 50)]
    ax.add_patch(Polygon(sil, closed=True, fc="#f4f6f8", ec=INK, lw=1.6))
    for z in (0, 50, 150):
        ax.plot([-Rb if z == 0 else -(Rw if z == 50 else Rt), (Rb if z == 0 else (Rw if z == 50 else Rt))], [z, z], color=INK, lw=0.8, ls="-" if z != 50 else "--")
    # front facet edges
    ax.plot([-Rb / 2, -Rw / 2, -Rt / 2], [0, 50, 150], color=GRY, lw=1.0)
    ax.plot([Rb / 2, Rw / 2, Rt / 2], [0, 50, 150], color=GRY, lw=1.0)
    c0, c1 = CO["chin_z"]
    ax.add_patch(Rectangle((-70, c0), 140, c1 - c0, fc="#d9e6f7", ec=DIM, lw=1.3))
    for k in range(9): ax.plot([-66, 66], [c0 + 3 + k * (c1 - c0 - 6) / 8] * 2, color=DIM, lw=0.6)
    l0, l1 = CO["chin_z_locked"]
    ax.add_patch(Rectangle((-70, l0), 140, l1 - l0, fc="none", ec=RED, lw=1.0, ls="--"))
    ax.text(78, 66, "red dashed: locked chin\nz 20.0 to 64.0 crosses\nthe z 50.0 ridge", color=RED, fontsize=8, va="center")
    ax.add_patch(Rectangle((-31, 118), 62, 8, fc="#222", ec=INK, lw=1.0))
    ax.text(36, 122, "cartridge 62.0 x 8.0\nz 118.0 to 126.0", fontsize=8, va="center")
    ax.text(-76, 26, "CHIN 140.0 x 44.0\nz 4.0 to 48.0\n(proposed)", ha="right", va="center", fontsize=8, color=DIM)
    # dims
    xr = Rb + 28
    dim_v(ax, xr, 0, 150, "H = 150.0", off=7, ext=[(Rb, xr + 3), (Rt, xr + 3)])
    dim_v(ax, xr + 38, 0, 50, "waist z = 50.0 (1.969 in)", off=8, ext=[(Rb, xr + 41), (Rw, xr + 41)], fs=8)
    dim_h(ax, -Rb, Rb, -22, "base across corners %.3f [DERIVED]" % (2 * Rb), off=-4, ext=[(0, -19), (0, -19)] if False else None)
    dim_h(ax, -Rw, Rw, -50, "waist across corners %.3f [DERIVED]" % (2 * Rw), off=-4)
    dim_h(ax, -Rt, Rt, 172, "top across corners %.3f [DERIVED]" % (2 * Rt), off=3)
    ax.plot([-Rw, -Rw], [50, -50], color=DIM, lw=0.4); ax.plot([Rw, Rw], [50, -50], color=DIM, lw=0.4)
    ax.plot([-Rb, -Rb], [0, -22], color=DIM, lw=0.4); ax.plot([Rb, Rb], [0, -22], color=DIM, lw=0.4)
    ax.plot([-Rt, -Rt], [150, 172], color=DIM, lw=0.4); ax.plot([Rt, Rt], [150, 172], color=DIM, lw=0.4)
    # angles
    ax.plot([Rb, Rb], [0, 50], color=DIM, lw=0.7, ls=":")
    ax.add_patch(Arc((Rb, 0), 90, 90, theta1=90 - 8, theta2=90, color=DIM, lw=1.0)); ax.text(-Rb - 12, 30, "8.0 deg outward flare", color=DIM, fontsize=8.5, ha="right")
    ax.plot([Rw, Rw], [50, 150], color=DIM, lw=0.7, ls=":")
    ax.add_patch(Arc((Rw, 50), 70, 70, theta1=90, theta2=90 + 35.29, color=DIM, lw=1.0)); ax.text(-Rw - 6, 100, "35.29 deg inward\nfaceted crown", color=DIM, fontsize=8.5, ha="right")
    ax.text(0, 84, "flat hex base foundation 318.697 f2f", ha="center", fontsize=8, color="#444")
    ax.set_xlim(-330, 330); ax.set_ylim(-70, 195)
    ax.plot([-280, -180], [-62, -62], color=INK, lw=2); ax.text(-230, -66, "100 mm", ha="center", va="top", fontsize=8)
    # ---------------- top plan ----------------
    ax = fig.add_subplot(gs[:, 1]); ax.set_aspect("equal"); ax.axis("off")
    ax.set_title("B. TOP PLAN (front toward bottom)", loc="left", fontsize=11, fontweight="bold")
    ax.add_patch(Polygon(hexv(CO["a0"]), closed=True, fc="#f4f6f8", ec=INK, lw=1.6))
    ax.add_patch(Polygon(hexv(CO["a_waist"]), closed=True, fc="none", ec=DIM, lw=1.3, ls="--"))
    ax.add_patch(Polygon(hexv(CO["a_top"]), closed=True, fc="#e9eef3", ec=INK, lw=1.4))
    ax.add_patch(Polygon(hexv(CO["a_top"] - 5.0), closed=True, fc="none", ec=GRY, lw=0.7))
    ax.add_patch(Circle((0, CO["top_fan_y"]), 70, fc="#cfd6dd", ec=INK, lw=1.2))
    for rr in (14, 28, 42, 56, 70): ax.add_patch(Circle((0, CO["top_fan_y"]), rr, fc="none", ec="#555", lw=0.6))
    ax.plot([0, 0], [CO["top_fan_y"] - 4, CO["top_fan_y"] + 4], color=INK, lw=1); ax.plot([-4, 4], [CO["top_fan_y"]] * 2, color=INK, lw=1)
    # rear pods
    sk, pw, pd = CO["rear_pod_plane"], 96.0, 16.446
    for ang in (90, 30, 150):
        t = math.radians(ang); n = np.array([math.cos(t), math.sin(t)]); tg = np.array([-n[1], n[0]])
        pts = [n * sk + tg * pw / 2, n * sk - tg * pw / 2, n * (sk - pd) - tg * pw / 2, n * (sk - pd) + tg * pw / 2]
        ax.add_patch(Polygon(pts, closed=True, fc="#c9d0d8", ec=INK, lw=1.2))
        c = n * (sk - pd / 2); ax.add_patch(Circle(c, 43, fc="none", ec="#444", lw=0.5)) if False else None
        ax.text(*(n * (sk + 18)), "rear 92 mm pod", ha="center", va="center", fontsize=7, rotation=ang - 90 if ang != 90 else 0)
    # chin
    ax.add_patch(Rectangle((-70, -CO["a0"] - 8), 140, 8, fc="#d9e6f7", ec=DIM, lw=1.0))
    ax.text(0, -CO["a0"] - 24, "chin intake (front)", ha="center", fontsize=8, color=DIM)
    ax.annotate("", xy=(0, -CO["a0"] - 40), xytext=(0, -CO["a0"] - 70), arrowprops=dict(arrowstyle="->", color=DIM, lw=1.5))
    dim_v(ax, 215, -CO["a0"], CO["a0"], "base flat-to-flat 318.697", off=8)
    dim_v(ax, 245, -CO["a_waist"], CO["a_waist"], "waist flat-to-flat 332.751", off=8)
    dim_v(ax, -215, -CO["a_top"], CO["a_top"], "top flat-to-flat 191.218", off=-8, ha="right")
    dim_h(ax, -70, 70, CO["top_fan_y"] - 82, "top fan 140.0 ring grille", off=-4)
    dim_v(ax, -150, 0, CO["top_fan_y"], "", off=0)
    ax.text(-148, CO["top_fan_y"] / 2, "15.0\n(10.0 + 5.0\nrear shift)", fontsize=7.5, color=DIM, ha="right", va="center")
    dim_v(ax, 118, CO["a0"], sk, "pod plane 168.0", off=6, fs=8)
    ax.text(0, -CO["a0"] - 88, "waist overhang +7.027 mm per side [DERIVED]; pod plane 168.0 = waist apothem 166.376 + 1.624 [DERIVED]", ha="center", fontsize=8, color="#222")
    ax.set_xlim(-290, 290); ax.set_ylim(-250, 215)
    ax.plot([-270, -170], [-230, -230], color=INK, lw=2); ax.text(-220, -234, "100 mm", ha="center", va="top", fontsize=8)
    # ---------------- info panel ----------------
    ax = fig.add_subplot(gs[0, 2]); ax.axis("off")
    ax.set_title("C. VERIFIED NUMBERS", loc="left", fontsize=11, fontweight="bold")
    F = V["fan_balance"]["adopted_matched_split"]; B = V["fan_balance"]["baseline"]
    g = V["console"]
    lines = [
        ("GEOMETRY [DERIVED]", True),
        ("base %.3f f2f, apothem %.3f" % (g["base_flat_to_flat_mm"], g["base_apothem_mm"]), False),
        ("waist %.3f f2f at z 50.0 (+%.3f/side)" % (g["waist_flat_to_flat_mm"], g["overhang_per_side_mm"]), False),
        ("crown %.4f deg, top f2f %.3f" % (g["crown_deg"], g["top_flat_to_flat_mm"]), False),
        ("envelope %.4f L" % g["envelope_L"], False),
        ("MODELED SCREENING", True),
        ("usable %.4f L (%+.2f%% vs 6.3228 L)" % (g["usable_L"], g["usable_gain_pct"]), False),
        ("tip, mass-weighted %.3f deg" % g["tip_mass_deg"], False),
        ("CG height %.3f mm (mass-wtd)" % g["zcg_mass_mm"], False),
        ("FAN MATCH at <= 30.0 dBA [MODELED]", True),
        ("92 mm x4 (front + 3 rear): ratio %.4f" % F["rf"], False),
        ("   = %.0f RPM [ASSUMED 2500 max]" % (F["rf"] * 2500), False),
        ("140 mm top: ratio %.4f = %.0f RPM" % (F["rt"], F["rt"] * 1400), False),
        ("   [ASSUMED 1400 max]", False),
        ("top %+.2f CFM (was %+.2f)" % (F["Q_top_cfm"], B["Q_top_cfm"]), False),
        ("rear %+.2f CFM each x3" % F["Q_rear_cfm_each"], False),
        ("total %.3f CFM, %.3f Pa static" % (F["Q_cfm"], F["dP_total"]), False),
        ("plenum %.3f Pa" % F["p_pl"], False),
        ("rise 300 W %.3f C, 220 W %.3f C" % (F["dT300"], F["dT220"]), False),
        ("FIT CHECKS [DERIVED]", True),
        ("chin 140.0 x 44.0: 62.205 cm2 slant", False),
        ("cartridge depth margin %+.3f mm" % V["facets"]["cartridge_depth_margin_mm"], False),
        ("(Rev 3 was +2.808 mm)", False),
        ("top 140 mm fan inside crown: %+.3f mm" % V["facets"]["top_fan_circle_overshoot_mm"], False),
        ("FLAG: locked chin z 20.0 to 64.0 crosses", False),
        ("the ridge; moved to z 4.0 to 48.0", False),
        ("FLAG: Rev 3 pod plane 165.986 < ridge", False),
        ("166.376; Rev 4 pod plane 168.0", False),
    ]
    y = 0.99
    for t, hd in lines:
        ax.text(0.0, y, t, fontsize=9.2 if not hd else 9.6, fontweight="bold" if hd else "normal", va="top", color=(RED if t.startswith("FLAG") else INK), transform=ax.transAxes, family="DejaVu Sans Mono" if not hd else "DejaVu Sans")
        y -= 0.034 if not hd else 0.040
    # ---------------- section ----------------
    ax = fig.add_subplot(gs[1, 0]); ax.set_aspect("equal"); ax.axis("off")
    ax.set_title("D. CENTRE SECTION x = 0 (front left): fin stack, matched-fan airflow, centre of gravity and tip triangle", loc="left", fontsize=11, fontweight="bold")
    zs = np.linspace(0, 150, 301)
    outer = [(-a_of(z), z) for z in zs] + [(a_of(z), z) for z in zs[::-1]]
    ax.add_patch(Polygon(outer, closed=True, fc="#f4f6f8", ec=INK, lw=1.6))
    inner = [(-(a_of(z) - 5), z) for z in zs if 20 <= z <= 147] + [((a_of(z) - 5), z) for z in zs[::-1] if 20 <= z <= 147]
    ax.add_patch(Polygon(inner, closed=True, fc="white", ec=GRY, lw=0.8))
    ax.add_patch(Rectangle((-a_of(0), 0), 2 * a_of(0), 20, fc="#e3e7ec", ec=INK, hatch="////", lw=0.8))
    ax.text(0, 9.5, "base slab 20.0 (feet, bay, plate, PCB)", ha="center", va="center", fontsize=7.5, bbox=dict(fc="white", ec="none", pad=0.5))
    for sgn in (-1, 1):
        ax.add_patch(Rectangle((sgn * 60 - 15, CO["fin_z"][0]), 30, CO["fin_z"][1] - CO["fin_z"][0], fc="#cfd8e3", ec=INK, hatch="||", lw=0.8))
    ax.text(-60, CO["fin_z"][1] + 4, "fin ring r 45.0 to 75.0, z 25.6 to 85.34", ha="center", fontsize=7.5)
    ax.add_patch(Rectangle((CO["top_fan_y"] - 70, 110), 140, 40, fc="#e3e7ec", ec=INK, lw=1.0))
    ax.add_patch(Rectangle((CO["top_fan_y"] - 70, 142), 140, 8, fc="#bbb", ec=INK, lw=0.8))
    ax.text(CO["top_fan_y"], 126, "top 140 mm fan\nshifted rear 5.0", ha="center", va="center", fontsize=8)
    ax.add_patch(Rectangle((-104.6, 20), 25, 96, fc="#e3e7ec", ec=INK, lw=1.0, angle=0))
    ax.text(-92, 68, "front 92 mm\nintake fan", ha="center", va="center", fontsize=7.5, rotation=90)
    ax.add_patch(Rectangle((-80 - 0, 117), 0, 0))
    sk = CO["rear_pod_plane"]
    ax.add_patch(Rectangle((sk - 16.446, 12), 16.446, 96, fc="#c9d0d8", ec=INK, lw=1.0))
    ax.text(sk - 8, 60, "rear pod 92 mm", rotation=90, ha="center", va="center", fontsize=8)
    c0, c1 = CO["chin_z"]
    ax.plot([-a_of(c0), -a_of(c1)], [c0, c1], color=DIM, lw=6, solid_capstyle="butt", alpha=0.7)
    ax.text(-a_of(30) - 6, 62, "chin intake z 4.0 to 48.0", ha="right", va="center", fontsize=8, color=DIM)
    ax.add_patch(Polygon([(-a_of(117), 117), (-a_of(127), 127), (-a_of(127) + 46, 127), (-a_of(117) + 46, 117)], closed=True, fc="#222", ec=INK, alpha=0.6))
    ax.text(-a_of(122) - 10, 121, "cartridge pocket z 117.0 to 127.0\ndepth margin +9.593 mm", ha="right", va="center", fontsize=7.5)
    # airflow vectors
    def arr(x0, y0, x1, y1, col="#0a7a3c", lw=2.2): ax.add_patch(FancyArrowPatch((x0, y0), (x1, y1), arrowstyle="-|>", mutation_scale=14, color=col, lw=lw))
    arr(-a_of(25) - 45, 26, -a_of(25) + 8, 26)
    ax.text(-a_of(25) - 50, 36, "in %.2f CFM" % F["Q_cfm"], ha="right", fontsize=8, color="#0a7a3c")
    arr(-80, 30, -60, 20); arr(-62, 24, -62, 52); arr(-30, 40, -30, 100)
    arr(-45, 92, 0, 108); arr(0, 108, 15, 138)
    arr(CO["top_fan_y"], 150, CO["top_fan_y"], 175)
    ax.text(CO["top_fan_y"] + 4, 178, "top %+.2f CFM forward" % F["Q_top_cfm"], ha="center", fontsize=8.5, color="#0a7a3c", fontweight="bold")
    arr(sk - 20, 58, sk + 40, 58)
    ax.text(sk + 30, 70, "rear %+.2f CFM x3" % F["Q_rear_cfm_each"], ha="center", fontsize=8.5, color="#0a7a3c")
    arr(70, 70, sk - 24, 62)
    # CG + tip triangle
    cg = g["zcg_mass_mm"]
    ax.add_patch(Polygon([(-CO["a0"], 0), (0, cg), (0, 0)], closed=True, fc="#fdeccf", ec=RED, lw=1.2, alpha=0.75))
    ax.plot(0, cg, "o", color=RED, ms=7)
    ax.text(6, cg + 6, "CG z %.3f [MODELED]" % cg, color=RED, fontsize=8.5)
    ax.text(-CO["a0"] - 4, -9, "tip pivot at base edge (apothem 159.349): %.3f deg weighted tip" % g["tip_mass_deg"], color=RED, fontsize=8, va="top")
    ax.add_patch(Arc((-CO["a0"], 0), 70, 70, theta1=0, theta2=77.095, color=RED, lw=1.2))
    ax.text(-CO["a0"] + 44, 8, "%.3f" % g["tip_mass_deg"], color=RED, fontsize=8.5)
    ax.plot([-215, 215], [0, 0], color=INK, lw=2.2)
    dim_h(ax, -CO["a0"], CO["a0"], -26, "318.697 base flat-to-flat", off=-3)
    dim_h(ax, -CO["a_waist"], CO["a_waist"], -46, "332.751 at waist (z 50.0)", off=-3)
    dim_v(ax, 238, 0, 150, "150.0", off=6)
    ax.set_xlim(-250, 262); ax.set_ylim(-62, 195)
    # ---------------- table of 3 layers ----------------
    ax = fig.add_subplot(gs[1, 2]); ax.axis("off")
    ax.set_title("E. RPM / P-Q DETAIL", loc="left", fontsize=11, fontweight="bold")
    A = V["fan_balance"]["adopted_matched_split"]; T3 = V["fan_balance"]["three_variable_best"]
    rows = [("", "baseline", "adopted"),
            ("92 mm ratio", "%.4f" % B["rf"], "%.4f" % A["rf"]), ("140 mm ratio", "%.4f" % B["rt"], "%.4f" % A["rt"]),
            ("noise dBA", "%.3f" % B["noise"], "%.3f" % A["noise"]), ("top CFM", "%+.2f" % B["Q_top_cfm"], "%+.2f" % A["Q_top_cfm"]),
            ("rear CFM ea", "%.2f" % B["Q_rear_cfm_each"], "%.2f" % A["Q_rear_cfm_each"]), ("total CFM", "%.3f" % B["Q_cfm"], "%.3f" % A["Q_cfm"]),
            ("plenum Pa", "%.3f" % B["p_pl"], "%.3f" % A["p_pl"]), ("dP total Pa", "%.3f" % B["dP_total"], "%.3f" % A["dP_total"]),
            ("dT 300 W C", "%.3f" % B["dT300"], "%.3f" % A["dT300"]), ("dT 220 W C", "%.3f" % B["dT220"], "%.3f" % A["dT220"])]
    y = 0.97
    for r_ in rows:
        ax.text(0.0, y, r_[0], fontsize=9, va="top", transform=ax.transAxes, family="DejaVu Sans Mono"); ax.text(0.52, y, r_[1], fontsize=9, va="top", transform=ax.transAxes, family="DejaVu Sans Mono"); ax.text(0.78, y, r_[2], fontsize=9, va="top", transform=ax.transAxes, family="DejaVu Sans Mono")
        y -= 0.052
    ax.text(0.0, y - 0.01, "3-variable leftover (front intake 92 mm\nseparate): front/rear ratio %.4f, top %.4f,\ndT 300 W %.3f C, total %.2f CFM\n(grid edge 0.98, keep as leftover to watch)" % (T3["rf"], T3["rt"], T3["dT300"], T3["Q_cfm"]), fontsize=8.5, va="top", transform=ax.transAxes)
    fig.savefig(OUT + "rev4_cad_plate1_flared_hex_console.png", dpi=100, facecolor="white")
    plt.close(fig)

if __name__ == "__main__":
    plate1()
    print("plate1 done")
